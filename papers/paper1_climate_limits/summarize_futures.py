"""Mid-century summary per hub: the metrics of today's P90 and median warm years, now (the unmorphed
baseline) and under the 2036-2055 change factors of each model and scenario, then the ensemble median,
minimum and maximum over the five models.

    python papers/paper1_climate_limits/summarize_futures.py [--input results/futures_year_metrics.parquet]

Every model and scenario is read in today's warm years: the P90 and median years of the baseline
series, picked as in summarize_hubs.py (metrics.design_year: the year whose CDDH of B with water, dry,
is closest to the 90th or 50th percentile of the 26 years; of two tied years the warmer, then the
earliest). The change factors keep each year's sequence of days, so a year under a scenario is the
same year made warmer, and the comparison is paired. This is "today's P90 warm year under mid-century
change factors", not the P90 year of the mid-century series: the ranks of the years can change. The
year each series would pick on its own is kept as p90_year_repick, with the hours of B in that year,
as a sensitivity case. The median of the yearly hours over the 26 years is given beside it.

Writes results/futures_by_model.csv (one row per hub, model, scenario) and results/futures_summary.csv
(one row per hub and scenario: baseline, ensemble median, min and max).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from summarize_hubs import closest_year  # noqa: E402

RES = HERE / "results"
# (case, mode, metrics read in the warm years)
READ = [
    ("B_water", "dry", ["aeh_h", "cddh_kh", "e_def_mwh_per_mw", "ptdf_max_pct", "chp_days", "t_site_max_c"]),
    ("A_water", "dry", ["aeh_h"]),
    ("C_water", "dry", ["aeh_h"]),
    ("B_curfew10", "dry", ["aeh_h"]),
    ("B_realistic", "dry", ["aeh_h"]),
    ("B_wetted_pad", "ad", ["aeh_h", "ptdf_max_pct", "chp_days", "water_l_per_mwh_it"]),
    ("B_wetted_pad_rh_keep", "ad", ["aeh_h", "ptdf_max_pct", "water_l_per_mwh_it"]),
    ("B_realistic_pad", "ad", ["aeh_h", "ptdf_max_pct", "water_l_per_mwh_it"]),
]


def base_years(m: pd.DataFrame) -> dict:
    """Today's P90 and median warm years of each hub, from its baseline series."""
    out = {}
    b = m[(m.scenario == "baseline") & (m.case == "B_water") & (m["mode"] == "dry")]
    for hub, g in b.groupby("hub"):
        s = g.set_index("year").sort_index().cddh_kh
        out[hub] = (closest_year(s, 0.9), closest_year(s, 0.5))
    missing = sorted(set(m.hub) - set(out))
    if missing:
        raise ValueError(f"no baseline B_water dry rows for {missing}")
    return out


def by_model(m: pd.DataFrame) -> pd.DataFrame:
    rows = []
    years = base_years(m)
    for (hub, model, scen), g in m.groupby(["hub", "model", "scenario"], sort=True):
        bw = g[(g.case == "B_water") & (g["mode"] == "dry")].set_index("year").sort_index()
        if bw.empty:
            raise ValueError(f"{hub} {model} {scen}: no B_water dry rows")
        y90, y50 = years[hub]
        r90 = closest_year(bw.cddh_kh, 0.9)
        r = {"hub": hub, "model": model, "scenario": scen, "basis": g.basis.iloc[0], "p90_year": y90,
             "median_year": y50, "n_years": len(bw), "p90_year_repick": r90,
             "B_water_dry_aeh_h_p90_repick": float(bw.loc[r90, "aeh_h"])}
        if "mean_shift_k" in g and g["mean_shift_k"].notna().any():
            r["mean_shift_k"] = float(g["mean_shift_k"].dropna().iloc[0])
            r["guarded_days"] = int(g["guarded_days"].dropna().iloc[0])
            r["d_hurs_jul_pp"] = float(g["d_hurs_jul_pp"].dropna().iloc[0])
        for case, mode, cols in READ:
            s = g[(g.case == case) & (g["mode"] == mode)].set_index("year").sort_index()
            if s.empty:
                continue
            for c in cols:
                r[f"{case}_{mode}_{c}_p90"] = float(s.loc[y90, c])
            r[f"{case}_{mode}_aeh_h_median_of_years"] = float(s["aeh_h"].median())
            r[f"{case}_{mode}_aeh_h_max"] = float(s["aeh_h"].max())
        rows.append(r)
    return pd.DataFrame(rows)


def ensemble(bm: pd.DataFrame) -> pd.DataFrame:
    num = [c for c in bm.columns if c not in ("hub", "model", "scenario", "basis", "p90_year", "median_year",
                                               "p90_year_repick")]
    base = bm[bm.scenario == "baseline"].set_index("hub")
    out = []
    for (hub, scen), g in bm[bm.scenario != "baseline"].groupby(["hub", "scenario"]):
        r = {"hub": hub, "scenario": scen, "n_models": g.model.nunique(), "basis": g.basis.iloc[0]}
        for c in num:
            if c in base.columns:
                r[f"{c}__now"] = base.loc[hub, c]
            v = g[c].to_numpy(dtype=float)
            if np.all(np.isnan(v)):
                continue
            r[f"{c}__med"], r[f"{c}__min"], r[f"{c}__max"] = np.nanmedian(v), np.nanmin(v), np.nanmax(v)
        out.append(r)
    return pd.DataFrame(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", default=str(RES / "futures_year_metrics.parquet"))
    ap.add_argument("--outdir", default=str(RES))
    a = ap.parse_args(argv)
    m = pd.read_parquet(a.input)
    bm = by_model(m)
    ens = ensemble(bm)
    od = Path(a.outdir)
    od.mkdir(parents=True, exist_ok=True)
    bm.to_csv(od / "futures_by_model.csv", index=False, float_format="%.4g")
    ens.to_csv(od / "futures_summary.csv", index=False, float_format="%.4g")
    cols = ["hub", "scenario", "B_water_dry_aeh_h_p90__now", "B_water_dry_aeh_h_p90__med",
            "B_water_dry_aeh_h_p90__min", "B_water_dry_aeh_h_p90__max", "mean_shift_k__med"]
    print(ens[[c for c in cols if c in ens]].to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
