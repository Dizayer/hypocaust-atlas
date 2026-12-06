"""Future hourly weather by change factors (quantile delta change, additive form, applied to daily
extremes; Cannon, Sobie and Murdock 2015) on top of the observed hourly series.

For one hub, one model and one scenario:

1. Change factors. For each calendar month m and for daily maximum (tasmax) and minimum (tasmin)
   temperature, take the model's daily values in the baseline window (2000-2025: historical to 2014,
   then the scenario's own run, so the baseline matches the years of the observed series) and in the
   future window (2036-2055), pooled over months m-1, m, m+1 (more days, smoother quantiles). The
   change at percentile p is delta_m(p) = Q_future(p) - Q_baseline(p), on 99 percentiles (1 to 99);
   outside them it is held at the end values. With 20 or more years and three months, each set of
   percentiles rests on at least 1,800 days per model. For relative humidity (hurs) the change is
   that of the pooled mean, in percentage points.
2. Daily shift. For each local day of the observed series, its own Tmax and Tmin are placed at their
   percentile p within the observed days of that calendar month (all years), and shifted by
   delta_m(p) of tasmax and tasmin respectively.
3. Hourly shift. Each hour moves by dmin + w (dmax - dmin), where w = (T - Tmin) / (Tmax - Tmin) of
   that day, clipped to [0, 1] (w = 0.5 when Tmax = Tmin). The hottest hour moves by dmax, the
   coldest by dmin. If the shifted daily range would fall below MIN_RANGE_K (Tmin and Tmax shifted
   independently can cross), the whole day moves by the mean of dmin and dmax; the number of such
   days is returned in attrs["guarded_days"].
4. Humidity. By default (rh="nex") the hourly relative humidity moves by the model's monthly change
   in hurs (percentage points), clipped to 1-100 %; with rh="keep" it is held at its observed value,
   so the dew point follows the new temperature. "keep" is a sensitivity case: CMIP6 models project
   lower relative humidity over most land (IPCC AR6 WGI, 8.4.1), so keeping it raises the future
   wet bulb there. It is not pessimistic everywhere: where a model raises the relative humidity
   (Dubai / Abu Dhabi in some models), keeping it lowers the wet bulb.

Only the dry bulb and the dew point change; pressure and radiation are kept. The observed sequence of
days is kept: hot spells get hotter, not longer.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from hypocaust_atlas.core_physics import psychrometrics as psy

PCT = np.arange(1, 100) / 100.0
MIN_RANGE_K = 0.5
BASE_YEARS = range(2000, 2026)
FUTURE_YEARS = range(2036, 2056)


def change_factors(model_daily: pd.DataFrame, scenario: str, base_years=BASE_YEARS,
                   fut_years=FUTURE_YEARS) -> dict[tuple[str, int], np.ndarray]:
    """model_daily: long table with columns experiment, year, var, month, value (one model; degC for
    tasmax and tasmin, % for hurs). The baseline takes the historical run and the scenario's run for
    base_years; the future, the scenario's run for fut_years.

    Returns {(var, month): delta at the 99 percentiles PCT} for tasmax and tasmin, and
    {("hurs", month): array of one value} (change of the pooled mean) when hurs is present."""
    d = model_daily
    base = d[d["year"].isin(list(base_years)) & d["experiment"].isin(["historical", scenario])]
    fut = d[d["year"].isin(list(fut_years)) & (d["experiment"] == scenario)]
    out: dict[tuple[str, int], np.ndarray] = {}
    for var in ("tasmax", "tasmin", "hurs"):
        b, f = base[base["var"] == var], fut[fut["var"] == var]
        if b.empty or f.empty:
            if var == "hurs":
                continue
            raise ValueError(f"no {var} data in the baseline or the future window ({scenario})")
        for m in range(1, 13):
            win = {(m - 2) % 12 + 1, m, m % 12 + 1}
            vb, vf = b.loc[b["month"].isin(win), "value"], f.loc[f["month"].isin(win), "value"]
            if var == "hurs":
                out[(var, m)] = np.array([vf.mean() - vb.mean()])
            else:
                out[(var, m)] = np.quantile(vf, PCT) - np.quantile(vb, PCT)
    return out


def _percentile_in_month(values: pd.Series, months: pd.Series) -> np.ndarray:
    """Empirical percentile (0-1, mid-rank) of each value among the values of its calendar month."""
    p = np.empty(len(values))
    for m in range(1, 13):
        sel = (months == m).to_numpy()
        x = values.to_numpy()[sel]
        ranks = pd.Series(x).rank(method="average").to_numpy()
        p[sel] = (ranks - 0.5) / len(x)
    return p


def morph(weather: pd.DataFrame, cf: dict[tuple[str, int], np.ndarray], rh: str = "nex") -> pd.DataFrame:
    """Return a copy of the hourly weather with t_amb_c and t_dp_c moved to the future climate.
    weather needs t_amb_c, t_dp_c, p_baro_pa and local_date. rh: "nex" (needs ("hurs", m) in cf) or
    "keep"."""
    if rh not in ("nex", "keep"):
        raise ValueError(f"rh must be 'nex' or 'keep', not {rh!r}")
    w = weather.copy()
    t = w["t_amb_c"].to_numpy()
    day = pd.to_datetime(w["local_date"])
    g = pd.DataFrame({"t": t, "day": day.to_numpy()}).groupby("day")["t"]
    daily = pd.DataFrame({"tmax": g.max(), "tmin": g.min()})
    months = pd.Series(pd.DatetimeIndex(daily.index).month, index=daily.index)
    dmax = np.empty(len(daily))
    dmin = np.empty(len(daily))
    pmax = _percentile_in_month(daily["tmax"], months)
    pmin = _percentile_in_month(daily["tmin"], months)
    mo = months.to_numpy()
    for m in range(1, 13):
        sel = mo == m
        dmax[sel] = np.interp(pmax[sel], PCT, cf[("tasmax", m)])
        dmin[sel] = np.interp(pmin[sel], PCT, cf[("tasmin", m)])
    crossed = (daily["tmax"].to_numpy() + dmax) - (daily["tmin"].to_numpy() + dmin) < MIN_RANGE_K
    mean_d = 0.5 * (dmax + dmin)
    daily["dmax"] = np.where(crossed, mean_d, dmax)
    daily["dmin"] = np.where(crossed, mean_d, dmin)
    per_hour = daily.reindex(day.to_numpy())
    span = (per_hour["tmax"] - per_hour["tmin"]).to_numpy()
    wgt = np.where(span > 1e-6, (t - per_hour["tmin"].to_numpy()) / np.where(span > 1e-6, span, 1.0), 0.5)
    wgt = np.clip(wgt, 0.0, 1.0)
    shift = per_hour["dmin"].to_numpy() + wgt * (per_hour["dmax"].to_numpy() - per_hour["dmin"].to_numpy())
    t_new = t + shift
    p = w["p_baro_pa"].to_numpy()
    rh0 = np.clip(psy.p_sat_pa(w["t_dp_c"].to_numpy(), p) / psy.p_sat_pa(t, p), 0.0, 1.0)
    if rh == "nex":
        hour_month = pd.DatetimeIndex(day).month.to_numpy()
        d_rh = np.array([cf[("hurs", m)][0] for m in range(1, 13)])[hour_month - 1] / 100.0
        rh1 = np.clip(rh0 + d_rh, 0.01, 1.0)
    else:
        rh1 = rh0
    pv_new = rh1 * psy.p_sat_pa(t_new, p)
    w["t_amb_c"] = t_new
    w["t_dp_c"] = np.minimum(psy.dew_point_from_pv(pv_new, p), t_new)
    w.attrs["morph_shift_mean_k"] = float(shift.mean())
    w.attrs["guarded_days"] = int(crossed.sum())
    w.attrs["rh_mode"] = rh
    return w
