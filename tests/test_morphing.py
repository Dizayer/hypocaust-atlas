"""Future-weather morphing (change factors on daily extremes, spread over the day's hours)."""
import numpy as np
import pandas as pd
import pytest

from hypocaust_atlas.core_physics import psychrometrics as psy
from hypocaust_atlas.module1_climate.morphing import PCT, change_factors, morph
from tests.test_plant_metrics import synthetic_year


def constant_cf(dmax, dmin, dhurs=0.0):
    cf = {(v, m): np.full(PCT.size, d) for v, d in (("tasmax", dmax), ("tasmin", dmin)) for m in range(1, 13)}
    cf.update({("hurs", m): np.array([dhurs]) for m in range(1, 13)})
    return cf


def test_uniform_shift_moves_every_hour_and_keeps_rh():
    w = synthetic_year()
    f = morph(w, constant_cf(2.0, 2.0), rh="keep")
    assert np.allclose(f["t_amb_c"] - w["t_amb_c"], 2.0)
    p = w["p_baro_pa"].to_numpy()
    rh0 = psy.p_sat_pa(w["t_dp_c"].to_numpy(), p) / psy.p_sat_pa(w["t_amb_c"].to_numpy(), p)
    rh1 = psy.p_sat_pa(f["t_dp_c"].to_numpy(), p) / psy.p_sat_pa(f["t_amb_c"].to_numpy(), p)
    assert np.allclose(rh0, rh1, atol=2e-3)


def test_hottest_hour_takes_dmax_and_coldest_takes_dmin():
    w = synthetic_year()
    f = morph(w, constant_cf(3.0, 1.0))
    d = pd.DataFrame({"t": w["t_amb_c"].to_numpy(), "s": (f["t_amb_c"] - w["t_amb_c"]).to_numpy(),
                      "day": w["local_date"].to_numpy()})
    hot = d.loc[d.groupby("day")["t"].idxmax(), "s"]
    cold = d.loc[d.groupby("day")["t"].idxmin(), "s"]
    assert np.allclose(hot, 3.0) and np.allclose(cold, 1.0)
    assert (f["t_dp_c"] <= f["t_amb_c"] + 1e-9).all()


def _model_table(add_fut, add_hurs=0.0, seed=0):
    rng = np.random.default_rng(seed)
    rows = []
    runs = (("historical", range(2000, 2015)), ("ssp245", list(range(2015, 2026)) + list(range(2036, 2056))))
    for exp, years in runs:
        for y in years:
            fut = y >= 2036
            for var in ("tasmax", "tasmin", "hurs"):
                base, add = (60.0, add_hurs) if var == "hurs" else (20.0, add_fut)
                for m in range(1, 13):
                    v = rng.normal(base, 3, 30) + (add if fut else 0.0)
                    rows.append(pd.DataFrame({"experiment": exp, "year": y, "var": var, "month": m, "value": v}))
    return pd.concat(rows, ignore_index=True)


def test_change_factors_use_both_windows_and_hurs():
    cf = change_factors(_model_table(1.5, add_hurs=-3.0), "ssp245")
    assert np.median(cf[("tasmax", 7)]) == pytest.approx(1.5, abs=0.2)
    assert cf[("hurs", 7)][0] == pytest.approx(-3.0, abs=0.3)


def test_change_factors_refuse_a_missing_window():
    t = _model_table(1.0)
    with pytest.raises(ValueError):
        change_factors(t[t["year"] < 2030], "ssp245")


def test_additive_shift_keeps_the_model_mean_change():
    # Additive quantile delta change: the mean change of the daily maxima equals the mean of the
    # percentile changes, up to sampling.
    w = synthetic_year()
    pct_shift = 1.0 + 2.0 * PCT
    cf = {(v, m): pct_shift for v in ("tasmax", "tasmin") for m in range(1, 13)}
    cf.update({("hurs", m): np.array([0.0]) for m in range(1, 13)})
    f = morph(w, cf)
    dmax = (f.groupby("local_date")["t_amb_c"].max() - w.groupby("local_date")["t_amb_c"].max()).mean()
    assert dmax == pytest.approx(float(pct_shift.mean()), abs=0.05)


def test_crossed_range_moves_the_day_as_a_block():
    w = synthetic_year()
    f = morph(w, constant_cf(0.0, 30.0))
    assert f.attrs["guarded_days"] > 300
    assert np.allclose((f["t_amb_c"] - w["t_amb_c"]).to_numpy(), 15.0)


def test_humidity_change_lowers_dew_point():
    w = synthetic_year()
    keep = morph(w, constant_cf(2.0, 2.0, -5.0), rh="keep")
    nex = morph(w, constant_cf(2.0, 2.0, -5.0), rh="nex")
    assert (nex["t_dp_c"] <= keep["t_dp_c"] + 1e-9).all()
    assert (nex["t_dp_c"] < keep["t_dp_c"]).mean() > 0.9
