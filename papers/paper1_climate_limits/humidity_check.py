"""Does the station basis get the humid hours right? An out-of-sample test of the dew point and the
wet bulb, at every hub with an ISD station that reports dew points. The wetted pad's limit is set by
the wet bulb, so this decides how far the pad results can be trusted.

    python papers/paper1_climate_limits/humidity_check.py

This check chose the method of the station basis (run_hubs.weather_bases): that basis quantile-maps
both the dry bulb and the dew point (t_and_td below), fitted on 2016-2024, rather than the dry bulb
alone with ERA5-Land's dew point (t_only). Here each variant is fitted on 2016-2020 only and scored on
2021-2024 against the station's own hours (dry bulb and dew point both reported), so that the test
years are not used in the fit:
- raw:      ERA5-Land dry bulb and dew point;
- t_only:   dry bulb quantile-mapped, ERA5-Land dew point;
- t_and_td: dry bulb and dew point each quantile-mapped, month by month, 100 quantiles, the same
            method as the dry bulb; dew point then capped at the dry bulb (the station basis).
Scores: bias of the yearly maximum wet bulb, mean wet-bulb bias over the station's top 1 % of hours,
and the hours a year when the air leaving a wetted pad would be warmer than 32.8 degC. That is about
archetype B's adiabatic ceiling at sea level (results: ceiling_ad_c, 32.6-33.1 degC); the pad
outlet is T - 0.85 (T - Twb) (configs: wetted_pad eps_max). It is an index for comparing the variants,
not the plant's exceedance hours.

Writes results/humidity_check.csv and results/humidity_check_summary.csv.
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
from hypocaust_atlas.core_physics import psychrometrics as psy  # noqa: E402
from hypocaust_atlas.module1_climate.validation import QUANTILES, dequantize, reporting_resolution  # noqa: E402

ERA = ROOT / "data" / "processed" / "era5land_hourly"
ISD = ROOT / "data" / "processed" / "isd"
RES = HERE / "results"
FIT, TEST = (2016, 2020), (2021, 2024)
PAD_EPS, PAD_CEIL = 0.85, 32.8


def joined(era: pd.DataFrame, sta: pd.DataFrame) -> pd.DataFrame:
    e = era[["t_amb_c", "t_dp_c", "p_baro_pa"]].copy()
    e.index = e.index.tz_convert("UTC")
    s = sta[["t_c", "td_c"]].copy()
    if s.index.tz is None:
        s.index = s.index.tz_localize("UTC")
    return e.join(s, how="inner").dropna()


def qmap(x_all: pd.Series, fit: pd.DataFrame, col_e: str, col_s: str) -> np.ndarray:
    out = x_all.to_numpy().copy()
    months = x_all.index.month
    step, whole_only = reporting_resolution(fit[col_s])  # as validation.station_adjust
    for m in range(1, 13):
        fm = fit[fit.index.month == m]
        if len(fm) < 200:
            continue
        qe, qs = np.quantile(fm[col_e], QUANTILES), np.quantile(dequantize(fm[col_s], step, whole_only), QUANTILES)
        sel = months == m
        out[sel] = out[sel] + np.interp(out[sel], qe, qs - qe)
    return out


def wet_bulb(t, td, p) -> np.ndarray:
    td = np.minimum(td, t)
    return psy.wet_bulb_c(t, psy.humidity_ratio_from_dewpoint(td, p), p)


def score(j: pd.DataFrame, t: np.ndarray, td: np.ndarray) -> dict:
    p = j["p_baro_pa"].to_numpy()
    wb = wet_bulb(t, td, p)
    wb_s = wet_bulb(j["t_c"].to_numpy(), j["td_c"].to_numpy(), p)
    yrs = j.index.year
    d = pd.DataFrame({"wb": wb, "wb_s": wb_s, "y": yrs})
    ym = d.groupby("y").max()
    hot = wb_s >= np.quantile(wb_s, 0.99)
    pad = t - PAD_EPS * (t - wb)
    pad_s = j["t_c"].to_numpy() - PAD_EPS * (j["t_c"].to_numpy() - wb_s)
    n_y = len(np.unique(yrs))
    return {"wb_yearmax_bias_k": float((ym.wb - ym.wb_s).mean()),
            "wb_hot99_bias_k": float((wb - wb_s)[hot].mean()),
            "td_hot99_bias_k": float((td - j["td_c"].to_numpy())[hot].mean()),
            "pad_hours_per_year": float((pad > PAD_CEIL).sum() / n_y),
            "pad_hours_per_year_station": float((pad_s > PAD_CEIL).sum() / n_y),
            "wb_max_c": float(wb.max()), "wb_max_station_c": float(wb_s.max()), "test_years": n_y}


def main() -> int:
    rows = []
    for hub in load_hubs():
        e, s = ERA / f"{hub.id}.parquet", ISD / f"{hub.id}.parquet"
        if not (e.exists() and s.exists()):
            continue
        era, sta = pd.read_parquet(e), pd.read_parquet(s)
        if era["t_amb_c"].isna().all() or "td_c" not in sta or sta["td_c"].notna().sum() < 5000:
            continue
        j = joined(era, sta)
        fit = j[(j.index.year >= FIT[0]) & (j.index.year <= FIT[1])]
        test = j[(j.index.year >= TEST[0]) & (j.index.year <= TEST[1])]
        if len(test) < 5000 or len(fit) < 5000:
            continue
        t_qm = qmap(test["t_amb_c"], fit, "t_amb_c", "t_c")
        td_qm = qmap(test["t_dp_c"], fit, "t_dp_c", "td_c")
        for name, t, td in (("raw", test["t_amb_c"].to_numpy(), test["t_dp_c"].to_numpy()),
                            ("t_only", t_qm, test["t_dp_c"].to_numpy()),
                            ("t_and_td", t_qm, td_qm)):
            rows.append({"hub": hub.id, "variant": name, "n_test_hours": len(test), **score(test, t, td)})
    df = pd.DataFrame(rows)
    # six decimals, so that claims.py rounds once, half away from zero (a mean stored as -0.125 cannot be rounded to two decimals)
    df.to_csv(RES / "humidity_check.csv", index=False, float_format="%.6f")
    df["pad_err"] = df["pad_hours_per_year"] - df["pad_hours_per_year_station"]
    # the summary covers the 30 hubs of Paper 1 only; humidity_check.csv keeps every site
    df = df[df.hub.isin({h.id for h in load_hubs() if h.in_paper1})]
    summ = df.groupby("variant").agg(
        hubs=("hub", "size"), wb_yearmax_bias_k=("wb_yearmax_bias_k", "mean"),
        wb_yearmax_worst_k=("wb_yearmax_bias_k", "min"), wb_hot99_bias_k=("wb_hot99_bias_k", "mean"),
        td_hot99_bias_k=("td_hot99_bias_k", "mean"), pad_err_mean=("pad_err", "mean"),
        pad_abs_err_mean=("pad_err", lambda v: v.abs().mean()))
    summ.to_csv(RES / "humidity_check_summary.csv", float_format="%.6f")
    print(summ.round(2).to_string())
    piv = df.pivot(index="hub", columns="variant", values=["wb_yearmax_bias_k", "pad_hours_per_year"]).round(1)
    piv["pad_station"] = df[df.variant == "raw"].set_index("hub")["pad_hours_per_year_station"].round(1)
    print(piv.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
