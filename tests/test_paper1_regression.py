"""Regression tests for Paper 1.

1. Rerun four sites (a cold, a temperate and two hot ones, one dry and one humid) for four cases from the weather files and
   compare every yearly metric with results/hub_year_metrics.parquet, the file the paper's numbers
   come from. Skipped when the hourly weather files in data/ (not in Git) are absent.
2. Check that the numbers quoted in the paper (results/claims.json) still match the summary tables.
3. A frozen synthetic year: the model must give the same metrics as when the paper was computed,
   with no data at all. Update the golden file only on purpose (python -m tests.test_paper1_regression --freeze).
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PAPER = ROOT / "papers" / "paper1_climate_limits"
RES = PAPER / "results"
GOLDEN = Path(__file__).resolve().parent / "golden" / "golden_paper1_synthetic.json"
sys.path.insert(0, str(PAPER))
sys.path.insert(0, str(ROOT / "src"))

from hypocaust_atlas.config import AdiabaticMode  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402

HUBS = ("lulea", "paris", "phoenix", "singapore")   # singapore: a cell moved to land
CASES = ("B_water", "A_water", "B_wetted_pad", "B_realistic")
HAVE_DATA = all((ROOT / "data" / "processed" / "era5land_hourly" / f"{h}.parquet").exists() for h in HUBS)
HAVE_RESULTS = (RES / "hub_year_metrics.parquet").exists()


@pytest.mark.skipif(not (HAVE_DATA and HAVE_RESULTS), reason="weather data or results not present")
@pytest.mark.parametrize("hub", HUBS)
def test_rerun_matches_published_metrics(hub):
    import run_hubs

    new = run_hubs.run_hub(hub, only=CASES)
    old = pd.read_parquet(RES / "hub_year_metrics.parquet")
    old = old[(old.hub == hub) & old.case.isin(CASES)]
    key = ["basis", "case", "mode", "year"]
    assert len(new) == len(old) > 0
    m = new.merge(old, on=key, suffixes=("", "_pub"), validate="one_to_one")
    assert len(m) == len(old)
    num = [c for c in new.columns if c not in key and c + "_pub" in m and pd.api.types.is_numeric_dtype(new[c])]
    assert num, "no numeric metric compared"
    for c in num:
        np.testing.assert_allclose(m[c].to_numpy(float), m[c + "_pub"].to_numpy(float), rtol=1e-9, atol=1e-9,
                                   err_msg=f"{hub} {c}")


@pytest.mark.skipif(not (RES / "claims.json").exists(), reason="claims not built")
def test_claims_match_summary():
    c = json.loads((RES / "claims.json").read_text(encoding="utf-8"))
    s = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    checked = 0
    for hub in s.index:
        k = f"{hub}_aehB"
        if k in c:
            assert c[k]["value"] == pytest.approx(s.loc[hub, "aeh_B_p90_h"], abs=0.5), k
            checked += 1
        k = f"{hub}_class"
        if k in c:
            assert c[k]["text"] == s.loc[hub, "class_B_final"], k
            checked += 1
    assert checked >= 10
    # the statistics run over the 30 data center hubs; the four heat-reuse sites have their own rows
    assert len(s) == 34 and int(s.in_paper1.sum()) == 30
    p1 = s[s.in_paper1]
    n = {cl: int((p1.class_B_final == cl).sum()) for cl in ("I", "II-A", "II-B", "III-A", "III-B")}
    assert sum(n.values()) == len(p1) == 30
    for cl, v in n.items():
        key = "n_final_" + cl.replace("-", "")
        if key in c:
            assert c[key]["value"] == v, key


def synthetic_year(t_mean, amp_day, amp_year, dp_dep, p=101325.0, year=2021):
    idx = pd.date_range(f"{year}-01-01", f"{year}-12-31 23:00", freq="h", tz="UTC")
    h = idx.hour.to_numpy()
    doy = idx.day_of_year.to_numpy()
    t = t_mean + amp_year * np.sin(2 * np.pi * (doy - 110) / 365) + amp_day * np.sin(2 * np.pi * (h - 9) / 24)
    w = pd.DataFrame(index=idx)
    w.index.name = "timestamp_utc"
    w["t_amb_c"] = t
    w["t_dp_c"] = t - dp_dep
    w["p_baro_pa"] = p
    w["ghi_wm2"] = np.clip(800 * np.sin(np.pi * (h - 6) / 12), 0, None)
    w["local_hour"] = h
    w["local_date"] = idx.date
    return w


SYNTH = {
    "hot_dry": dict(t_mean=26.0, amp_day=8.0, amp_year=10.0, dp_dep=18.0),
    "warm_humid": dict(t_mean=27.0, amp_day=4.0, amp_year=3.0, dp_dep=4.0),
    "high_alt": dict(t_mean=18.0, amp_day=9.0, amp_year=12.0, dp_dep=14.0, p=81000.0),
}
SYNTH_CASES = {
    "B_water": {},
    "A_water": {"archetype": "A_compact"},
    "B_pg35": {"fws_fluid": "pg35"},
    "B_wetted_pad": {"adiabatic": AdiabaticMode.WETTED_PAD},
}


def synthetic_metrics() -> dict:
    out = {}
    for sname, kw in SYNTH.items():
        w = synthetic_year(**kw)
        for cname, ckw in SYNTH_CASES.items():
            opt = PlantOptions(**ckw)
            r = simulate(w, opt)
            for mode in (["dry", "ad"] if opt.adiabatic != AdiabaticMode.NONE else ["dry"]):
                m = metrics_by_year(r, mode).iloc[0]
                out[f"{sname}|{cname}|{mode}"] = {k: float(v) for k, v in m.items()
                                                  if isinstance(v, (int, float, np.integer, np.floating))}
    return out


@pytest.mark.skipif(not GOLDEN.exists(), reason="golden file not frozen")
def test_synthetic_golden():
    gold = json.loads(GOLDEN.read_text(encoding="utf-8"))
    now = synthetic_metrics()
    assert set(now) == set(gold)
    for k, row in gold.items():
        for col, v in row.items():
            got = now[k][col]
            if math.isnan(v):
                assert math.isnan(got), f"{k} {col}"
            else:
                assert got == pytest.approx(v, rel=1e-9, abs=1e-9), f"{k} {col}"


if __name__ == "__main__" and "--freeze" in sys.argv:
    GOLDEN.parent.mkdir(exist_ok=True)
    GOLDEN.write_text(json.dumps(synthetic_metrics(), indent=1, sort_keys=True), encoding="utf-8")
    print("frozen", GOLDEN)
