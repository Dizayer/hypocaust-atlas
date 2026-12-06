"""The global stream (pipelines/global_era5_stream.py) computes the dry metrics with its own hourly
accumulators. This test feeds the same synthetic years through it and through the plant model
(simulate + metrics_by_year) and requires the two to agree. The air is made very dry and the pressure
standard, because the stream uses dry-air density and the standard-atmosphere pressure."""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hypocaust_atlas.config import load_defaults  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402

spec = importlib.util.spec_from_file_location("gstream", ROOT / "pipelines" / "global_era5_stream.py")
gs = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(gs)
except ImportError as e:  # numcodecs / requests missing
    pytest.skip(f"stream dependencies missing: {e}", allow_module_level=True)

D = load_defaults()


def year(t_mean, amp_day, amp_year, p=101325.0, y=2021, noise=0.0):
    idx = pd.date_range(f"{y}-01-01", f"{y}-12-31 23:00", freq="h", tz="UTC")
    h = idx.hour.to_numpy()
    doy = idx.day_of_year.to_numpy()
    t = t_mean + amp_year * np.sin(2 * np.pi * (doy - 110) / 365) + amp_day * np.sin(2 * np.pi * (h - 9) / 24)
    if noise:
        t = t + noise * np.random.default_rng(1).standard_normal(t.size)
    w = pd.DataFrame(index=idx)
    w.index.name = "timestamp_utc"
    w["t_amb_c"] = t
    w["t_dp_c"] = t - 45.0          # very dry air
    w["p_baro_pa"] = p
    w["ghi_wm2"] = 0.0
    w["local_hour"] = h
    w["local_date"] = idx.date
    return w


SITES = {"hot": (27.0, 8.0, 10.0, 0.0), "mild": (19.0, 7.0, 9.0, 1.5), "very_hot": (33.0, 7.0, 6.0, 1.0)}
CASES = {"B_water": ("B_baseline", "water"), "A_water": ("A_compact", "water"),
         "C_water": ("C_oversized", "water"), "B_pg35": ("B_baseline", "pg35")}


def stream_metrics(w: pd.DataFrame, case: str) -> dict:
    rho_grid, tables = gs.stack_tables(D)
    t_lim = D.rack.t_tcs_max_c - D.rack.dT_ctrl_k
    a = gs.Accumulator(1, tables[case], rho_grid, t_lim, D.archetypes[CASES[case][0]].phi_liq, D.metrics)
    for tc, p, hl in zip(w.t_amb_c.to_numpy(), w.p_baro_pa.to_numpy(), w.local_hour.to_numpy()):
        tcv = np.array([tc])
        a.update(tcv, p / (287.058 * (tcv + 273.15)), np.array([hl]))
    return {k: float(v[0]) for k, v in a.result().items()}


@pytest.mark.parametrize("site", SITES)
@pytest.mark.parametrize("case", CASES)
def test_stream_matches_plant_model(site, case):
    t_mean, amp_day, amp_year, noise = SITES[site]
    w = year(t_mean, amp_day, amp_year, noise=noise)
    arch, fluid = CASES[case]
    r = simulate(w, PlantOptions(archetype=arch, fws_fluid=fluid))
    ref = metrics_by_year(r, "dry").iloc[0]
    got = stream_metrics(w, case)
    assert ref["aeh_h"] > 0 or site == "mild"
    # hours exactly at the ceiling can flip with the tiny density difference (dry vs moist air)
    assert got["aeh_h"] == pytest.approx(ref["aeh_h"], abs=max(2.0, 0.002 * ref["aeh_h"]))
    # the stream uses dry-air density; even this dry air holds some vapor, which makes the model's air
    # lighter and its ceiling a little lower, so the stream is low by 0.1 to 0.7 %
    assert got["cddh_kh"] <= ref["cddh_kh"] + 1e-6
    assert got["cddh_kh"] == pytest.approx(ref["cddh_kh"], rel=0.01, abs=0.5)
    assert got["edef_mwh"] == pytest.approx(ref["e_def_mwh_per_mw"], rel=0.01, abs=0.05)
    assert got["ptdf_max_pct"] == pytest.approx(ref["ptdf_max_pct"], abs=0.2)
    assert got["chp_days"] == pytest.approx(ref["chp_days"], abs=1)
