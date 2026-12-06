"""Compare ERA5-Land hourly temperature with ISD station observations, and build the
station-adjusted series used as a sensitivity case.

Statistics on the hours where both exist (2016-2024):
- bias and RMSE of hourly temperature (ERA5-Land minus station);
- bias in the hot tail: mean of ERA5-Land minus station over the hours when the station is at or
  above its own 95th and 99th percentiles (the hours that decide exceedance);
- bias of the yearly maxima;
- exceedance hours above the archetype-B ceiling (dry, water) from each series, on the same hours.

Station adjustment: empirical quantile mapping by calendar month (100 quantiles, 2016-2024), applied
to every ERA5-Land hour: T_adj = T + [Q_station(p) - Q_era5(p)] at the hour's percentile p in its month.
station_adjust maps the dry bulb; station_adjust_dewpoint maps the dew point the same way
(see humidity_check.py). run_hubs.weather_bases uses both and caps the dew point at
the adjusted dry bulb; the wet bulb is recomputed from the two.

Reporting resolution. Many stations report whole degrees Celsius (METAR) or
whole degrees Fahrenheit, so their quantiles are steps and the mapped series would pile up on whole
degrees. Before the station quantiles are taken, reporting_resolution() finds the step of each station
and dequantize() lays the reports tied at one value evenly across their rounding interval, with no
random draw. The observed series themselves (station_check.py) are left as measured.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

QUANTILES = np.linspace(0.005, 0.995, 100)
FIT_YEARS = (2016, 2024)  # default fit years of the station mapping
WHOLE_F_SHARE = 0.9   # share of reports on the whole-degF grid above which a station reports in degF
WHOLE_C_SHARE = 0.3   # share of whole-degC reports above which those reports are spread (0.1 if tenths)


def reporting_resolution(x) -> tuple[float, bool]:
    """Step of a station's reports (degC) and whether only the whole-degC reports are spread.

    Whole degF (share of values on the degF grid above WHOLE_F_SHARE): step 5/9 degC, every report.
    Whole degC, all or in part (share of whole-degC values at or above WHOLE_C_SHARE; tenths would give
    about 0.1): step 1 degC, the whole-degC reports only, since the others come in tenths.
    Otherwise: no step (0.0)."""
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    if len(x) == 0:
        return 0.0, False
    f = x * 9.0 / 5.0 + 32.0
    if (np.abs(f - np.round(f)) < 0.1).mean() > WHOLE_F_SHARE:
        return 5.0 / 9.0, False
    if (np.round(x * 10).astype(np.int64) % 10 == 0).mean() >= WHOLE_C_SHARE:
        return 1.0, True
    return 0.0, False


def dequantize(x, step: float, whole_only: bool, order_by=None) -> np.ndarray:
    """Lay the reports tied at one value evenly across [v - step/2, v + step/2] (deterministic).

    With n reports at v, the k-th (k = 0 .. n-1) becomes v + step * ((k + 0.5) / n - 0.5). Only the
    set of values matters for a quantile, so the order inside a tie is free. whole_only limits the
    spread to whole-degC values. For an hourly series (obs_spread_check.py), order_by sets the order
    inside a tie (the hour that is warmer in order_by gets the higher value)."""
    x = np.asarray(x, dtype=float).copy()
    if step <= 0 or len(x) == 0:
        return x
    key = np.round(np.where(np.isfinite(x), x, 0.0) * 10).astype(np.int64)
    sel = np.isfinite(x) & ((key % 10 == 0) if whole_only else True)
    idx = np.flatnonzero(sel)
    if len(idx) == 0:
        return x
    if order_by is None:
        order = idx[np.argsort(key[idx], kind="stable")]
    else:
        order = idx[np.lexsort((np.asarray(order_by, dtype=float)[idx], key[idx]))]
    ks = key[order]
    _, start, count = np.unique(ks, return_index=True, return_counts=True)
    rank = np.arange(len(order)) - np.repeat(start, count)
    n = np.repeat(count, count)
    x[order] = ks / 10.0 + step * ((rank + 0.5) / n - 0.5)
    return x


def overlap(era: pd.DataFrame, sta: pd.DataFrame, years=(2016, 2024)) -> pd.DataFrame:
    e = era[["t_amb_c"]].copy()
    e.index = e.index.tz_convert("UTC")
    s = sta[["t_c"]].copy()
    if s.index.tz is None:
        s.index = s.index.tz_localize("UTC")
    j = e.join(s, how="inner").dropna()
    j = j[(j.index.year >= years[0]) & (j.index.year <= years[1])]
    return j


def stats(j: pd.DataFrame, ceiling_c: float | None = None) -> dict:
    d = j["t_amb_c"] - j["t_c"]
    p95, p99 = j["t_c"].quantile([0.95, 0.99])
    yearly = j.groupby(j.index.year).max()
    out = {
        "n_hours": int(len(j)),
        "bias_k": float(d.mean()),
        "rmse_k": float(np.sqrt((d ** 2).mean())),
        "bias_hot95_k": float(d[j["t_c"] >= p95].mean()),
        "bias_hot99_k": float(d[j["t_c"] >= p99].mean()),
        "bias_yearmax_k": float((yearly["t_amb_c"] - yearly["t_c"]).mean()),
        "station_p99_c": float(p99),
        "era5_p99_c": float(j["t_amb_c"].quantile(0.99)),
    }
    if ceiling_c is not None:
        out["hours_above_ceiling_era5"] = int((j["t_amb_c"] > ceiling_c).sum())
        out["hours_above_ceiling_station"] = int((j["t_c"] > ceiling_c).sum())
    return out


def station_adjust(era: pd.DataFrame, sta: pd.DataFrame, years=(2016, 2024)) -> pd.Series:
    """Quantile-mapped ERA5-Land dry bulb (degC), month by month, on dequantized station reports."""
    j = overlap(era, sta, years)
    step, whole_only = reporting_resolution(j["t_c"])
    t = era["t_amb_c"].copy()
    adj = t.copy()
    months = era.index.month
    for m in range(1, 13):
        jm = j[j.index.month == m]
        if len(jm) < 200:
            continue
        qe = np.quantile(jm["t_amb_c"], QUANTILES)
        qs = np.quantile(dequantize(jm["t_c"], step, whole_only), QUANTILES)
        sel = months == m
        x = t[sel].to_numpy()
        # delta at the hour's quantile; constant beyond the end quantiles
        adj[sel] = x + np.interp(x, qe, qs - qe)
    return adj


def station_adjust_dewpoint(era: pd.DataFrame, sta: pd.DataFrame, years=(2016, 2024)) -> pd.Series:
    """Quantile-mapped ERA5-Land dew point (degC), month by month, the same method as station_adjust,
    on the hours where the station reports a dew point. ERA5-Land's dew point is kept in months with
    fewer than 200 such hours. humidity_check.py tests it out of sample: the bias of the yearly
    maximum wet bulb falls from -0.33 to -0.12 degC on average over 33 hubs (Cairo -3.1 to -1.0; values
    with the spread of whole-degree reports)."""
    e = era[["t_dp_c"]].copy()
    e.index = e.index.tz_convert("UTC")
    s = sta[["td_c"]].copy()
    if s.index.tz is None:
        s.index = s.index.tz_localize("UTC")
    j = e.join(s, how="inner").dropna()
    j = j[(j.index.year >= years[0]) & (j.index.year <= years[1])]
    step, whole_only = reporting_resolution(j["td_c"])
    td = era["t_dp_c"].copy()
    adj = td.copy()
    months = era.index.month
    for m in range(1, 13):
        jm = j[j.index.month == m]
        if len(jm) < 200:
            continue
        qe = np.quantile(jm["t_dp_c"], QUANTILES)
        qs = np.quantile(dequantize(jm["td_c"], step, whole_only), QUANTILES)
        sel = months == m
        x = td[sel].to_numpy()
        adj[sel] = x + np.interp(x, qe, qs - qe)
    return adj
