"""Mid-century (2036-2055) limits at every hub: the observed 2000-2025 hourly weather (station basis
where a station exists, else raw ERA5-Land) moved by each model's change factors (NEX-GDDP-CMIP6;
baseline 2000-2025 = historical 2000-2014 + the scenario's 2015-2025; future 2036-2055), for SSP2-4.5
and SSP5-8.5. Relative humidity moves by the model's hurs change; the wetted pad is also run with the
observed relative humidity kept (case B_wetted_pad_rh_keep), the sensitivity case of morphing.py, and
with the realistic coolant (case B_realistic_pad: 35 % propylene glycol where the baseline weather
freezes, run_hubs.realistic_fluid, chosen on the baseline and kept in the futures).

    python papers/paper1_climate_limits/run_futures.py [--hubs paris] [--workers 6]

Writes results/futures_year_metrics.parquet: one row per hub, case, model, scenario, year and mode,
plus the unmorphed baseline (model = "observed", scenario = "baseline") of the same cases.
"""
from __future__ import annotations

import argparse
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import AdiabaticMode, load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.morphing import change_factors, morph  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from run_hubs import realistic_fluid, weather_bases  # noqa: E402

NEX = ROOT / "data" / "processed" / "nex"
RES = HERE / "results"
SCENARIOS = ["ssp245", "ssp585"]
FUT_CASES = {
    "B_water": {},
    "A_water": {"archetype": "A_compact"},
    "C_water": {"archetype": "C_oversized"},
    "B_curfew10": {"curfew_db": 10.0},
    "B_wetted_pad": {"adiabatic": AdiabaticMode.WETTED_PAD},
}


def _metrics(w: pd.DataFrame, cases: dict) -> list[pd.DataFrame]:
    rows = []
    for name, kw in cases.items():
        opt = PlantOptions(**kw)
        r = simulate(w, opt)
        for mode in (["dry", "ad"] if opt.adiabatic != AdiabaticMode.NONE else ["dry"]):
            m = metrics_by_year(r, mode).reset_index()
            m["case"], m["mode"] = name, mode
            rows.append(m)
    return rows


def run_hub(hub_id: str) -> pd.DataFrame:
    bases = weather_bases(hub_id)
    basis = "station" if "station" in bases else "era5land"
    w0 = bases[basis]
    cases = dict(FUT_CASES)
    fluid = realistic_fluid(w0)
    cases["B_realistic"] = {"fws_fluid": fluid}
    cases["B_realistic_pad"] = {"fws_fluid": fluid, "adiabatic": AdiabaticMode.WETTED_PAD}
    nex = pd.read_parquet(NEX / f"{hub_id}.parquet")
    frames = []
    for m in _metrics(w0, cases):
        m["model"], m["scenario"] = "observed", "baseline"
        frames.append(m)
    for model, g in nex.groupby("model"):
        for scen in SCENARIOS:
            cf = change_factors(g, scen)
            wf = morph(w0, cf, rh="nex")
            wk = morph(w0, cf, rh="keep")
            runs = [(wf, cases), (wk, {"B_wetted_pad_rh_keep": FUT_CASES["B_wetted_pad"]})]
            for w_run, cs in runs:
                for m in _metrics(w_run, cs):
                    m["model"], m["scenario"] = model, scen
                    m["mean_shift_k"] = w_run.attrs["morph_shift_mean_k"]
                    m["guarded_days"] = w_run.attrs["guarded_days"]
                    m["d_hurs_jul_pp"] = float(cf[("hurs", 7)][0])
                    frames.append(m)
    out = pd.concat(frames, ignore_index=True)
    out["hub"], out["basis"] = hub_id, basis
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hubs", default="")
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args(argv)
    hubs = [h.id for h in load_hubs() if (NEX / f"{h.id}.parquet").exists()]
    if a.hubs:
        hubs = [h for h in hubs if h in set(a.hubs.split(","))]
    t0 = time.time()
    frames = []
    with ProcessPoolExecutor(a.workers) as ex:
        for h, df in zip(hubs, ex.map(run_hub, hubs)):
            frames.append(df)
            print(h, f"{time.time() - t0:.0f} s", flush=True)
    df = pd.concat(frames, ignore_index=True)
    RES.mkdir(parents=True, exist_ok=True)
    target = RES / ("futures_year_metrics.parquet" if not a.hubs else f"futures_year_metrics_{a.hubs.replace(',', '_')}.parquet")
    df.to_parquet(target)
    print("written", target, len(df))
    return 0


if __name__ == "__main__":
    sys.exit(main())
