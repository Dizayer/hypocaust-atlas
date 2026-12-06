"""Stress metrics of one simulated year (or more), per MW_IT.

AEH   annual exceedance hours: hours with f < 1.
CDDH  cooling-deficit degree-hours (K h): sum of max(0, T_amb,site - ceiling). The site temperature
      already holds the UHI offset and the ceiling does not, so the UHI is counted once.
E_def unrejected liquid heat (MWh_th per MW_IT): sum of q_des (1 - f) over the hours.
PTDF  peak thermal deficit (% of the design liquid heat): 100 max(1 - f), and its 99.9th percentile.
      E_def and PTDF are metrics of the plant without a chiller: the heat the dry cooler alone cannot
      carry at the rack limit, that is the IT heat that would have to be shed. A chiller that replaced
      the dry cooler in those hours (switchover) would carry the whole load, not this share; a trim
      chiller in series carries the share g below.
Trim  a trim chiller in series after the dry cooler, holding the facility supply at full load, carries
      the share g = (1 - f_unc) S / (S + dT_FWS - dT_CDU), clipped to [0, 1] (plant.py docstring).
      PTDF_trim = 100 max(g); E_trim = sum of q_des g (MWh_th per MW_IT).
CHP   compound heat persistence (days): longest run of consecutive local days such that
      (a) at least N hours between day_start and day_end have f < severe_f, and
      (b) the spare capacity of the following night, sum of max(0, f_unc - 1) q_des over
          day_end..day_start(next day), is smaller than the deficit of the day, sum of max(0, 1 - f) q_des.
      f_unc is the unclipped capacity ratio (the clipped one would make the night spare capacity
      always zero).
Water intensity: litres of water withdrawn per MWh of IT energy.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from ..config import Defaults, load_defaults


def _chp_days(df: pd.DataFrame, f_col: str, func_col: str, q_des_kw: float, d: Defaults) -> tuple[int, pd.Series]:
    m = d.metrics
    h = df["local_hour"].to_numpy()
    f = df[f_col].to_numpy()
    fu = df[func_col].to_numpy()
    dates = pd.to_datetime(df["local_date"])
    is_day = (h >= m.day_start_local_hour) & (h < m.day_end_local_hour)
    # night after day D runs from day_end on D to day_start on D+1: label those hours with D
    night_label = np.where(h >= m.day_end_local_hour, dates, dates - pd.Timedelta(days=1))
    deficit = np.maximum(0.0, 1.0 - f) * q_des_kw
    spare = np.maximum(0.0, fu - 1.0) * q_des_kw
    severe = (f < m.severe_deficit_f) & is_day
    day_df = pd.DataFrame({"date": dates[is_day], "deficit": deficit[is_day], "severe": severe[is_day]})
    g = day_df.groupby("date").agg(deficit=("deficit", "sum"), severe_h=("severe", "sum"))
    night_s = pd.Series(spare[~is_day], index=pd.DatetimeIndex(night_label[~is_day])).groupby(level=0)
    night, night_n = night_s.sum(), night_s.size()
    g["spare_next_night"] = night.reindex(g.index).fillna(0.0)
    # only complete local days and nights count (a block edge or the dropped 29 February leaves a
    # partial day whose missing night would read as zero spare). A change of
    # summer time moves one night hour, hence the margin of one.
    day_n = day_df.groupby("date").size()
    full_day = day_n.reindex(g.index) == (m.day_end_local_hour - m.day_start_local_hour)
    full_night = night_n.reindex(g.index).fillna(0) >= (24 - m.day_end_local_hour + m.day_start_local_hour) - 1
    g["stress_day"] = ((g["severe_h"] >= m.severe_hours_per_day) & (g["spare_next_night"] < g["deficit"])
                       & full_day & full_night)
    # longest run of consecutive calendar days
    best = run = 0
    prev = None
    for day, flag in g["stress_day"].items():
        if flag and prev is not None and (day - prev).days == 1 and run > 0:
            run += 1
        elif flag:
            run = 1
        else:
            run = 0
        best = max(best, run)
        prev = day
    return best, g["stress_day"]


def year_metrics(df: pd.DataFrame, mode: str = "dry", d: Defaults | None = None) -> dict:
    """Metrics of one block of hours (usually one year). mode: 'dry' or 'ad'."""
    d = d or load_defaults()
    f_col, func_col = (f"f_cool_max_{mode}", f"f_unc_{mode}")
    ceiling_col = "ceiling_dry_c" if mode == "dry" else "ceiling_ad_c"
    if "phi_liq" not in df.attrs.get("design", {}):
        raise ValueError("the frame has lost its design attributes (phi_liq); pass the frame from simulate()")
    phi = df.attrs["design"]["phi_liq"]
    q_des_kw = phi * 1000.0
    f = df[f_col].to_numpy()
    deficit = 1.0 - f
    ceiling = df[ceiling_col].to_numpy() if ceiling_col in df else df["ceiling_dry_c"].to_numpy()
    t_in = df["t_amb_site_c"].to_numpy() - (df["dep_ad_k"].to_numpy() if mode == "ad" else 0.0)
    chp, _ = _chp_days(df, f_col, func_col, q_des_kw, d)
    stack_col = "stack_dry_k" if mode == "dry" else "stack_ad_k"
    des = df.attrs["design"]
    if stack_col in df and "dt_cdu_full_k" in des:
        s_k = df[stack_col].to_numpy()
        f_unc = df[func_col].to_numpy()
        g = np.clip((1.0 - f_unc) * s_k / (s_k + des["dt_fws_full_k"] - des["dt_cdu_full_k"]), 0.0, 1.0)
        g = np.where(f_unc < 1.0, g, 0.0)
    else:
        g = np.full(len(df), np.nan)
    n_h = len(df)
    water_l = float(df["water_m3_per_mw"].sum()) * 1000.0 if mode == "ad" else 0.0
    return {
        "hours": n_h,
        "aeh_h": int((f < 1.0 - 1e-9).sum()),
        "cddh_kh": float(np.maximum(0.0, df["t_amb_site_c"].to_numpy() - ceiling).sum()) if mode == "dry"
        else float(np.maximum(0.0, t_in - ceiling).sum()),
        "e_def_mwh_per_mw": float(deficit.sum() * q_des_kw / 1000.0),
        "ptdf_max_pct": float(100.0 * deficit.max()),
        "ptdf_999_pct": float(100.0 * np.quantile(deficit, 0.999)),
        "ptdf_trim_pct": float(100.0 * np.max(g)) if len(g) else float("nan"),
        "e_trim_mwh_per_mw": float(np.sum(g) * q_des_kw / 1000.0),
        "chp_days": int(chp),
        "water_l_per_mwh_it": water_l / (n_h * 1.0),   # IT at 1 MW for n_h hours = n_h MWh
        "t_site_max_c": float(df["t_amb_site_c"].max()),
        "ceiling_min_c": float(np.min(ceiling)),
        "ceiling_p50_c": float(np.median(ceiling)),
        "p_cool_mean_kw_per_mw": float(df["p_cool_kw_per_mw"].mean()),
    }


def metrics_by_year(df: pd.DataFrame, mode: str = "dry", d: Defaults | None = None) -> pd.DataFrame:
    years = df.index.year
    rows = []
    for y in sorted(set(years)):
        sub = df[years == y]
        sub.attrs = df.attrs
        r = year_metrics(sub, mode, d)
        r["year"] = int(y)
        rows.append(r)
    return pd.DataFrame(rows).set_index("year")


def design_year(by_year: pd.DataFrame, q: float = 0.9, col: str = "cddh_kh", tie: str = "warmer") -> int:
    """The year whose `col` is closest to its q-quantile across years (P90 warm year by default).

    Ties: the linear quantile of an even number of years often falls exactly halfway between two
    ranked years (with 26 years, the 0.9 quantile lies between the 23rd and the 24th), so two years are
    equally close. The warmer one (higher `col`) is taken, and among years of equal `col` (for example
    all zero) the earliest. Distances within 1e-9 (relative) count as equal, so the pick does not
    depend on floating-point rounding. tie="cooler" takes the cooler of the
    tied years instead (sensitivity of the results to the rule)."""
    if tie not in ("warmer", "cooler"):
        raise ValueError(f"tie must be 'warmer' or 'cooler', not {tie!r}")
    s = by_year[col].astype(float)
    d = (s - s.quantile(q)).abs()
    tol = 1e-9 * max(1.0, float(s.abs().max()))
    cand = s[d <= d.min() + tol]
    top = cand[cand >= cand.max() - tol] if tie == "warmer" else cand[cand <= cand.min() + tol]
    return int(min(top.index))
