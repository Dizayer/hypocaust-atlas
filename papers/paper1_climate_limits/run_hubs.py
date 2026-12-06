"""Run the Phase 1 scenario matrix on every hub with ERA5-Land 2000-2025 and write yearly metrics.

    python papers/paper1_climate_limits/run_hubs.py [--hubs paris,dubai]

Writes results/hub_year_metrics.parquet (one row per hub, case, year and mode) and
results/hub_cases.json (the case list). Each case changes one thing from the baseline
(archetype B, water, rural, no curfew, dry), except the "realistic" case.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hypocaust_atlas.config import AdiabaticMode, load_defaults, load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.validation import FIT_YEARS  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from hypocaust_atlas.module1_climate.validation import station_adjust, station_adjust_dewpoint  # noqa: E402

ERA = ROOT / "data" / "processed" / "era5land_hourly"
ISD = ROOT / "data" / "processed" / "isd"
RES = HERE / "results"

CASES: dict[str, dict] = {
    "B_water": {},
    "A_water": {"archetype": "A_compact"},
    "C_water": {"archetype": "C_oversized"},
    "B_pg35": {"fws_fluid": "pg35"},
    "B_eg35": {"fws_fluid": "eg35"},
    "B_suburban": {"uhi_class": "suburban"},
    "B_dense_urban": {"uhi_class": "dense_urban"},
    "B_curfew5": {"curfew_db": 5.0},
    "B_curfew10": {"curfew_db": 10.0},
    "B_ro_misting": {"adiabatic": AdiabaticMode.RO_MISTING},
    # the misting effectiveness has no source: two sensitivity cases around 0.70.
    # Not in the main matrix: run with --cases B_ro_misting_e50,B_ro_misting_e80 (separate output file).
    "B_wetted_pad": {"adiabatic": AdiabaticMode.WETTED_PAD},
    "C_wetted_pad": {"archetype": "C_oversized", "adiabatic": AdiabaticMode.WETTED_PAD},
    # dry cooler sized at the catalogue rating approach of 10 K (EN 1048 SC15)
    "B_catalog_dc": {"overrides": {"dc_approach_des_k": 10.0}},
    # unfavourable layout: 3.5 K of recirculation at design (field data 2.8-3.9 K)
    "B_recirc_layout": {"overrides": {"recirc_des_k": 3.5}},
}


EXTRA_CASES: dict[str, dict] = {
    "B_ro_misting_e50": {"adiabatic": AdiabaticMode.RO_MISTING, "overrides": {"eps_ad_max": 0.50}},
    "B_ro_misting_e80": {"adiabatic": AdiabaticMode.RO_MISTING, "overrides": {"eps_ad_max": 0.80}},
}


def realistic_fluid(weather: pd.DataFrame) -> str:
    """Water when the site never freezes, propylene glycol 35 % otherwise."""
    return "water" if weather["t_amb_c"].min() > 0.0 else "pg35"


def station_years(hub_id: str) -> tuple[int, int]:
    """Fit years of the station mapping: 2016-2024, or from the hub's station_first_year (a step in the
    station record before it; benchmark_hubs.yaml)."""
    first = next((h.station_first_year for h in load_hubs() if h.id == hub_id), None)
    return (max(FIT_YEARS[0], first or FIT_YEARS[0]), FIT_YEARS[1])


def load_station(hub_id: str) -> pd.DataFrame | None:
    """The hub's ISD station hours, without the years before its station_first_year."""
    sta_path = ISD / f"{hub_id}.parquet"
    if not sta_path.exists():
        return None
    sta = pd.read_parquet(sta_path)
    first = station_years(hub_id)[0]
    if first > FIT_YEARS[0]:
        sta = sta[sta.index.year >= first]
    return sta


def weather_bases(hub_id: str) -> dict[str, pd.DataFrame]:
    """The weather bases of a hub: raw ERA5-Land; ERA5-Land quantile-mapped to the hub's ISD
    station, not always the nearest (dry bulb and dew point, each month by month, fitted on 2016-2024, or on the hub's later
    first station year, and applied to every year; the dew point is kept at or below the adjusted dry
    bulb); and the station's own hours (observed_basis). Hubs without a usable station have only the
    first."""
    w = pd.read_parquet(ERA / f"{hub_id}.parquet")
    out = {"era5land": w}
    sta = load_station(hub_id)
    if sta is not None:
        yrs = station_years(hub_id)
        w2 = w.copy()
        w2["t_amb_c"] = station_adjust(w, sta, years=yrs).to_numpy()
        td = (station_adjust_dewpoint(w, sta, years=yrs).to_numpy() if sta["td_c"].notna().sum() >= 5000
              else w["t_dp_c"].to_numpy())
        w2["t_dp_c"] = np.minimum(td, w2["t_amb_c"].to_numpy())
        out["station"] = w2
        obs = observed_basis(w2, sta)
        if obs is not None:
            out["observed"] = obs
    return out


OBS_MIN_COVER = 0.90
OBS_MAX_YEAR = FIT_YEARS[1]   # the observed years end with the fit years (2024): 2025 is a partial year


def observed_basis(station_basis: pd.DataFrame, sta: pd.DataFrame) -> pd.DataFrame | None:
    """The station's own hourly dry bulb and dew point, for the years it reports at least 90 % of
    the hours, within the fit years (2016 to 2024); missing hours are filled from the station basis. Used for the peak
    metrics: a quantile mapping cannot recover a single record hour (tail_check.py: out of sample,
    the yearly maximum is off by 0.9 degC on average, whatever the tail variant)."""
    s = sta.reindex(station_basis.index)
    has_t = s["t_c"].notna()
    cover = has_t.groupby(station_basis.index.year).mean()
    years = cover[(cover >= OBS_MIN_COVER) & (cover.index <= OBS_MAX_YEAR)].index
    if len(years) == 0:
        return None
    keep = np.isin(station_basis.index.year, years)
    o = station_basis[keep].copy()
    s, has_t = s[keep], has_t[keep]
    o["t_amb_c"] = np.where(has_t, s["t_c"], o["t_amb_c"])
    td = np.where(has_t & s["td_c"].notna(), s["td_c"], o["t_dp_c"])
    o["t_dp_c"] = np.minimum(td, o["t_amb_c"].to_numpy())
    o.attrs["filled_share"] = float(1.0 - has_t.mean())
    return o


def run_hub(hub_id: str, only: tuple[str, ...] = ()) -> pd.DataFrame:
    rows = []
    bases = weather_bases(hub_id)
    fluid = realistic_fluid(bases.get("station", bases["era5land"]))
    cases = dict(CASES)
    # no UHI offset: ERA5-Land already holds part of it, and the presets are not supported
    cases["B_realistic"] = {"fws_fluid": fluid}
    # the pad with the realistic coolant: glycol lowers the ceiling, so the pad must do more
    cases["B_realistic_pad"] = {"fws_fluid": fluid, "adiabatic": AdiabaticMode.WETTED_PAD}
    cases["C_realistic_pad"] = {"archetype": "C_oversized", "fws_fluid": fluid, "adiabatic": AdiabaticMode.WETTED_PAD}
    if only:
        cases = {k: v for k, v in (cases | EXTRA_CASES).items() if k in only}
    for basis, w in bases.items():
        for name, kw in cases.items():
            opt = PlantOptions(**kw)
            r = simulate(w, opt)
            modes = ["dry", "ad"] if opt.adiabatic != AdiabaticMode.NONE else ["dry"]
            for mode in modes:
                m = metrics_by_year(r, mode).reset_index()
                m["case"], m["mode"], m["basis"] = name, mode, basis
                rows.append(m)
    out = pd.concat(rows, ignore_index=True)
    out["hub"] = hub_id
    out["realistic_fluid"] = fluid
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hubs", default="")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--cases", default="", help="comma-separated case names; output gets their names as a suffix")
    a = ap.parse_args(argv)
    only = tuple(c for c in a.cases.split(",") if c)
    hubs = [h.id for h in load_hubs()]
    if a.hubs:
        hubs = [h for h in hubs if h in set(a.hubs.split(","))]
    RES.mkdir(parents=True, exist_ok=True)
    hubs = [h for h in hubs if (ERA / f"{h}.parquet").exists() or print(h, "no weather file", flush=True)]
    frames = []
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as ex:
        for h, df in zip(hubs, ex.map(run_hub, hubs, [only] * len(hubs))):
            frames.append(df)
            print(h, f"{time.time() - t0:.0f} s", flush=True)
    df = pd.concat(frames, ignore_index=True)
    suffix = "".join(f"_{x.replace(',', '_')}" for x in (a.hubs, a.cases) if x)
    target = RES / f"hub_year_metrics{suffix}.parquet"
    df.to_parquet(target)
    if suffix:
        print("written", target, len(df))
        return 0
    (RES / "hub_cases.json").write_text(json.dumps({k: {kk: str(vv) for kk, vv in v.items()} for k, v in CASES.items()}
                                                   | {"B_realistic": "water if Tmin > 0 degC else pg35; no UHI offset",
                                                      "B_realistic_pad": "B_realistic with a wetted pad",
                                                      "C_realistic_pad": "C with the realistic fluid and a wetted pad",
                                                      "_bases": "era5land (raw) and station (ERA5-Land quantile-mapped to the ISD station)"},
                                                   indent=1), encoding="utf-8")
    print("written", target, len(df))
    return 0


if __name__ == "__main__":
    sys.exit(main())
