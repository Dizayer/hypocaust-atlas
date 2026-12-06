"""Reporting resolution of station series and the deterministic spread of tied reports (validation.py)."""
import numpy as np

from hypocaust_atlas.module1_climate.validation import dequantize, reporting_resolution


def test_whole_celsius_is_detected_and_spread_evenly():
    x = np.repeat([20.0, 21.0, 22.0], 100)
    step, whole_only = reporting_resolution(x)
    assert step == 1.0 and whole_only
    y = dequantize(x, step, whole_only)
    for v in (20.0, 21.0, 22.0):
        g = np.sort(y[x == v])
        assert abs(g.mean() - v) < 1e-12                      # the mean of each tie is kept
        assert g.min() > v - 0.5 and g.max() < v + 0.5        # inside the rounding interval
        assert np.allclose(np.diff(g), 0.01)                  # evenly spaced, step / n
    assert len(np.unique(y)) == len(y)


def test_whole_fahrenheit_is_detected_with_its_step():
    f = np.arange(30, 110)                                    # whole degF
    x = np.round((f - 32) * 5 / 9, 1)                         # stored in tenths of degC, as ISD
    step, whole_only = reporting_resolution(np.repeat(x, 3))
    assert abs(step - 5 / 9) < 1e-12 and not whole_only


def test_tenths_are_left_alone():
    rng = np.random.default_rng(0)
    x = np.round(rng.normal(15, 6, 5000), 1)
    step, whole_only = reporting_resolution(x)
    assert step == 0.0
    assert np.array_equal(dequantize(x, step, whole_only), x)


def test_mixed_station_spreads_only_whole_degrees():
    rng = np.random.default_rng(1)
    tenths = np.round(rng.normal(25, 3, 3000), 1)
    tenths = tenths[np.round(tenths * 10) % 10 != 0]
    whole = np.round(rng.normal(25, 3, 7000))
    x = np.concatenate([whole, tenths])
    step, whole_only = reporting_resolution(x)
    assert step == 1.0 and whole_only
    y = dequantize(x, step, whole_only)
    assert np.array_equal(y[len(whole):], tenths)             # tenths untouched
    assert np.all(np.abs(y[:len(whole)] - whole) < 0.5)


def test_nan_is_kept():
    x = np.array([20.0, np.nan, 20.0, 21.0])
    y = dequantize(x, 1.0, True)
    assert np.isnan(y[1]) and np.isfinite(y[[0, 2, 3]]).all()
