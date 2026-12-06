"""Which station adjustment reproduces the hottest hours? An out-of-sample test of three variants of
the monthly quantile mapping, at every hub with a station.

    python papers/paper1_climate_limits/tail_check.py

The current mapping (validation.station_adjust) holds the correction constant above its top
quantile (99.5 %). ERA5-Land under-reads the hottest hours more than the 99.5 % hour, so the top of
the adjusted series can stay too low. Variants, each fitted on 2016-2020 and tested on 2021-2024
(hours where both series exist):

- qm100: the current method (100 quantiles, 0.5 % to 99.5 %, constant beyond);
- qm_tail: qm100, plus a correction for the top tail taken from the three-month window around each
  month (month - 1, month, month + 1), on quantiles 99.5 % to 99.9 %, constant beyond 99.9 %;
- qm_max: qm100, with the correction above the 99.5 % quantile ramped linearly up to the median
  gap between the station and ERA5-Land monthly maxima of the fit years, reached at the ERA5-Land
  fit-period monthly maximum, constant beyond.

Scores on the test years: bias of the yearly maximum (adjusted minus station, mean over years),
mean absolute error of the yearly maximum, bias in the station's hottest 1 % of hours, and the
hours above 33.5 degC (archetype B, water, sea level) against the station's.
Writes results/tail_check.csv and results/tail_check_summary.csv.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hypocaust_atlas.config import load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.validation import QUANTILES, dequantize, overlap, reporting_resolution  # noqa: E402

ERA = ROOT / "data" / "processed" / "era5land_hourly"
ISD = ROOT / "data" / "processed" / "isd"
RES = HERE / "results"
FIT, TEST = (2016, 2020), (2021, 2024)
CEIL = 33.5
TAIL_Q = np.linspace(0.995, 0.999, 9)


def _base(t: np.ndarray, jm: pd.DataFrame, res=(0.0, False)) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    qe = np.quantile(jm["t_amb_c"], QUANTILES)
    qs = np.quantile(dequantize(jm["t_c"], *res), QUANTILES)  # as validation.station_adjust
    return t + np.interp(t, qe, qs - qe), qe, qs


def adjust(era: pd.DataFrame, sta: pd.DataFrame, method: str, years=FIT) -> pd.Series:
    j = overlap(era, sta, years)
    res = reporting_resolution(j["t_c"])
    t = era["t_amb_c"]
    adj = t.copy()
    months = era.index.month
    jmon = j.index.month
    for m in range(1, 13):
        jm = j[jmon == m]
        if len(jm) < 200:
            continue
        sel = months == m
        x = t[sel].to_numpy()
        y, qe, qs = _base(x, jm, res)
        top = x > qe[-1]
        if method == "qm_tail":
            win = {(m - 2) % 12 + 1, m, m % 12 + 1}
            jw = j[np.isin(jmon, list(win))]
            # tail correction at the hour's tail quantile within the three-month window
            qe_t = np.quantile(jw["t_amb_c"], TAIL_Q)
            qs_t = np.quantile(dequantize(jw["t_c"], *res), TAIL_Q)
            d_end = qs[-1] - qe[-1]
            d_t = qs_t - qe_t
            # join smoothly: the window's tail correction is shifted to start at this month's 99.5 % one
            d_t = d_t - d_t[0] + d_end
            x_t = qe[-1] + (qe_t - qe_t[0])      # tail positions above this month's 99.5 % value
            y[top] = x[top] + np.interp(x[top], x_t, d_t)
        elif method == "qm_max":
            g = jm.groupby(jm.index.year)
            gap = float(np.median(g["t_c"].max() - g["t_amb_c"].max()))
            e_max = float(jm["t_amb_c"].max())
            d_end = qs[-1] - qe[-1]
            if e_max > qe[-1]:
                w = np.clip((x[top] - qe[-1]) / (e_max - qe[-1]), 0.0, 1.0)
                y[top] = x[top] + d_end + w * (gap - d_end)
        adj[sel] = y
    return adj


def score(adj: pd.Series, era: pd.DataFrame, sta: pd.DataFrame) -> dict:
    a = era[["t_amb_c"]].copy()
    a["t_amb_c"] = adj.to_numpy()
    j = overlap(a, sta, TEST)
    ym = j.groupby(j.index.year).max()
    d = ym["t_amb_c"] - ym["t_c"]
    p99 = j["t_c"].quantile(0.99)
    hot = j["t_c"] >= p99
    return {"yearmax_bias_k": float(d.mean()), "yearmax_mae_k": float(d.abs().mean()),
            "hot99_bias_k": float((j["t_amb_c"] - j["t_c"])[hot].mean()),
            "hours_adj": int((j["t_amb_c"] > CEIL).sum()), "hours_station": int((j["t_c"] > CEIL).sum())}


def main() -> int:
    rows = []
    for hub in load_hubs():
        e, s = ERA / f"{hub.id}.parquet", ISD / f"{hub.id}.parquet"
        if not (e.exists() and s.exists()):
            continue
        era, sta = pd.read_parquet(e), pd.read_parquet(s)
        if era["t_amb_c"].isna().all():
            continue
        rows.append({"hub": hub.id, "method": "raw", **score(era["t_amb_c"], era, sta)})
        for mth in ("qm100", "qm_tail", "qm_max"):
            rows.append({"hub": hub.id, "method": mth, **score(adjust(era, sta, mth), era, sta)})
    df = pd.DataFrame(rows)
    RES.mkdir(parents=True, exist_ok=True)
    df.to_csv(RES / "tail_check.csv", index=False, float_format="%.3f")
    df["hours_err"] = df["hours_adj"] - df["hours_station"]
    # the summary covers the 30 hubs of Paper 1 only; tail_check.csv keeps every site
    df = df[df.hub.isin({h.id for h in load_hubs() if h.in_paper1})]
    summ = df.groupby("method").agg(
        hubs=("hub", "size"), yearmax_bias_k=("yearmax_bias_k", "mean"),
        yearmax_bias_worst_k=("yearmax_bias_k", "min"), yearmax_mae_k=("yearmax_mae_k", "mean"),
        hot99_bias_k=("hot99_bias_k", "mean"), hours_abs_err_mean=("hours_err", lambda v: v.abs().mean()))
    summ.to_csv(RES / "tail_check_summary.csv", float_format="%.3f")
    print(summ.round(2).to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
