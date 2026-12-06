"""Sensitivity of the observed basis to the stations' reporting step.

The observed basis keeps the station's reports as measured: at many stations they come in whole degrees
Celsius or Fahrenheit (validation.reporting_resolution). Here the same series is rebuilt with the tied
reports spread across their rounding interval (validation.dequantize, the warmer hour of the station
basis taking the higher value inside a tie), and archetype B is run dry with water and with a wetted pad
on both. The paper keeps the measured series; this file only says how much the step moves the figures.

    python papers/paper1_climate_limits/obs_spread_check.py

Writes results/obs_spread_check.csv: per hub with an observed basis and a reporting step, the step,
the observed P90 warm year (chosen on the measured series, as in summarize_hubs.py) and the hours above
the ceiling in that year and in the worst year, measured and spread, and the peak deficit with the pad
in that year (class II also needs it at 5 % or less).
"""
from __future__ import annotations

import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import AdiabaticMode, load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from hypocaust_atlas.module1_climate.validation import dequantize, reporting_resolution  # noqa: E402
from run_hubs import load_station, observed_basis, weather_bases  # noqa: E402
from summarize_hubs import closest_year  # noqa: E402

RES = HERE / "results"


def spread_basis(hub_id: str):
    bases = weather_bases(hub_id)
    if "observed" not in bases:
        return None
    # the station record as the pipeline reads it, without the years before station_first_year (Singapore: from
    # 2019); the untrimmed file keeps Seletar's 2018
    sta = load_station(hub_id)
    s16 = sta[(sta.index.year >= 2016) & (sta.index.year <= 2024)]
    st_t, wo_t = reporting_resolution(s16["t_c"].dropna())
    st_d, wo_d = reporting_resolution(s16["td_c"].dropna())
    if st_t == 0 and st_d == 0:
        return None
    w2 = bases["station"]
    s = sta.reindex(w2.index)  # as observed_basis does
    sp = s.copy()
    sp["t_c"] = dequantize(s["t_c"].to_numpy(), st_t, wo_t, order_by=w2["t_amb_c"].to_numpy())
    sp["td_c"] = dequantize(s["td_c"].to_numpy(), st_d, wo_d, order_by=w2["t_dp_c"].to_numpy())
    return bases["observed"], observed_basis(w2, sp), st_t, st_d


def run(hub_id: str) -> dict | None:
    r = spread_basis(hub_id)
    if r is None:
        return None
    measured, spread, st_t, st_d = r
    assert sorted(set(measured.index.year)) == sorted(set(spread.index.year)),         f"{hub_id}: the spread observed basis must cover the years of the measured observed basis"
    out = {"hub": hub_id, "step_t_c": round(st_t, 3), "step_td_c": round(st_d, 3)}
    mets = {}
    for name, w in (("measured", measured), ("spread", spread)):
        dry = metrics_by_year(simulate(w, PlantOptions()), "dry")
        pad = metrics_by_year(simulate(w, PlantOptions(adiabatic=AdiabaticMode.WETTED_PAD)), "ad")
        mets[name] = (dry, pad)
    y90 = closest_year(mets["measured"][0].cddh_kh, 0.9)
    out["obs_p90_year"] = int(y90)
    for name, (dry, pad) in mets.items():
        out[f"aeh_B_{name}_p90_h"] = float(dry.loc[y90, "aeh_h"])
        out[f"aeh_B_{name}_max_h"] = float(dry.aeh_h.max())
        out[f"aeh_Bpad_{name}_p90_h"] = float(pad.loc[y90, "aeh_h"])
        out[f"aeh_Bpad_{name}_max_h"] = float(pad.aeh_h.max())
        out[f"ptdf_Bpad_{name}_max_pct"] = float(pad.ptdf_max_pct.max())
        out[f"ptdf_Bpad_{name}_p90_pct"] = float(pad.loc[y90, "ptdf_max_pct"])  # class II needs <= 5 % too
    return out


def main() -> int:
    hubs = [h.id for h in load_hubs()]
    with ProcessPoolExecutor(6) as ex:
        rows = [r for r in ex.map(run, hubs) if r is not None]
    df = pd.DataFrame(rows)
    RES.mkdir(parents=True, exist_ok=True)
    df.to_csv(RES / "obs_spread_check.csv", index=False)
    print(df.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
