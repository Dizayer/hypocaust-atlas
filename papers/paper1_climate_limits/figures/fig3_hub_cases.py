"""Figure 3: exceedance hours (AEH, hours with less than the full design liquid heat rejected) for every
site and case in each site's P90 warm year (results/hub_summary.csv: p90_year, picked on the CDDH of B
with water, dry), on the station basis (raw ERA5-Land at Olkaria / Naivasha). Each case changes one
thing from archetype B with water, rural, no night limit, dry. Pad and mist columns are in adiabatic
mode. The B column therefore equals the AEH of Table 2.

The 30 data center hubs come first, sorted by the hours of B; the four heat-reuse sites of Phase 3 follow
below a line. A dagger marks the sites whose P90 year has no deficit with B
(cddh_B_p90_kh = 0): the year is then only a tie-break (Section 4.2), so the other columns are read in
that year too. Shading: linear up to 10 h, logarithmic above; white: zero (no colorbar; the caption says it).

    python papers/paper1_climate_limits/figures/fig3_hub_cases.py [--metrics path]

Writes figures/out/fig3_hub_cases.png/.pdf and fig3_hub_cases_data.csv (the plotted P90-year hours, plus
the median over 2000-2025 and the largest year of each cell).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import style  # noqa: E402
from names import heat_reuse_sites, names, paper_hubs  # noqa: E402

OUT = HERE / "out"
RES = HERE.parent / "results"
COLS = [  # (case, mode, column label); night N = fans held N dB quieter 22:00-06:00; PG/EG 35 = 35 % glycol
    ("A_water", "dry", "A"),
    ("B_water", "dry", "B"),
    ("C_water", "dry", "C"),
    ("B_catalog_dc", "dry", "B\nDC 10 °C"),
    ("B_recirc_layout", "dry", "B\nlayout"),
    ("B_pg35", "dry", "B\nPG 35"),
    ("B_eg35", "dry", "B\nEG 35"),
    ("B_suburban", "dry", "B\nsuburb"),
    ("B_dense_urban", "dry", "B\nurban"),
    ("B_curfew5", "dry", "B\nnight 5"),
    ("B_curfew10", "dry", "B\nnight 10"),
    ("B_realistic", "dry", "B\nrealistic"),
    ("B_ro_misting", "ad", "B\nmist"),
    ("B_wetted_pad", "ad", "B\npad"),
    ("C_wetted_pad", "ad", "C\npad"),
]
DAGGER = "†"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metrics", default=str(RES / "hub_year_metrics.parquet"))
    a = ap.parse_args(argv)
    m = pd.read_parquet(a.metrics)
    s = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    nm = names()
    m = m.merge(s[["basis", "p90_year"]].rename(columns={"basis": "sum_basis"}), left_on="hub", right_index=True)
    m = m[m.basis == m.sum_basis]
    rows = []
    for case, mode, lab in COLS:
        for hub, g in m[(m.case == case) & (m["mode"] == mode)].groupby("hub"):
            v = g.set_index("year").aeh_h
            y = int(s.loc[hub, "p90_year"])
            rows.append({"hub": hub, "case": case, "mode": mode, "label": lab, "basis": s.loc[hub, "basis"],
                         "p90_year": y, "aeh_p90year_h": float(v.loc[y]), "aeh_median_h": float(v.median()),
                         "aeh_max_h": float(v.max())})
    d = pd.DataFrame(rows)
    piv = d.pivot(index="hub", columns="label", values="aeh_p90year_h")[[c[2] for c in COLS]]
    gap = (piv["B"] - s.loc[piv.index, "aeh_B_p90_h"]).abs()
    assert (gap < 1e-6).all(), f"Figure 3 B column differs from hub_summary.csv at {list(gap[gap >= 1e-6].index)}"
    p1 = [h for h in paper_hubs() if h in piv.index]
    hr = [h for h in heat_reuse_sites() if h in piv.index]
    order = (piv.loc[p1, "B"].sort_values(kind="stable").index.tolist()
             + piv.loc[hr, "B"].sort_values(kind="stable").index.tolist())
    piv = piv.loc[order]
    tie = [h for h in order if s.loc[h, "cddh_B_p90_kh"] == 0]

    style.apply()
    fig, ax = plt.subplots(figsize=(7.4, 7.9))
    norm = mpl.colors.SymLogNorm(linthresh=10, vmin=0, vmax=8760, base=10)
    cmap = style.seq_cmap()
    vals = piv.to_numpy()
    ax.imshow(np.ma.masked_where(vals == 0, vals), cmap=cmap, norm=norm, aspect="auto")
    ax.set_facecolor("white")
    for i in range(piv.shape[0]):
        for j in range(piv.shape[1]):
            v = piv.iat[i, j]
            if np.isnan(v):
                continue
            txt = "0" if v == 0 else (f"{v:.0f}" if v >= 1 else "<1")
            dark = norm(v) > 0.45
            ax.text(j, i, txt, ha="center", va="center", fontsize=6.2,
                    color="white" if dark else (style.MUTED if v == 0 else style.INK))
    ax.set_xticks(range(piv.shape[1]), piv.columns, fontsize=6.3, linespacing=1.1)
    ax.xaxis.tick_top()
    ylab = [nm[h] + (f" {DAGGER}" if h in tie else "") for h in piv.index]
    ax.set_yticks(range(piv.shape[0]), ylab, fontsize=7)
    for t, h in zip(ax.get_yticklabels(), piv.index):
        if h in hr:
            t.set_color(style.INK2)
    ax.grid(False)
    for sp in ax.spines.values():
        sp.set_visible(False)
    ax.set_xticks(np.arange(-0.5, piv.shape[1]), minor=True)
    ax.set_yticks(np.arange(-0.5, piv.shape[0]), minor=True)
    ax.grid(which="minor", color="white", linewidth=1.0)
    ax.tick_params(which="both", length=0)
    ax.axvline(11.5, color=style.INK2, lw=0.8)
    if hr:
        ax.axhline(len(p1) - 0.5, color=style.INK2, lw=0.9)
        ax.text(piv.shape[1] - 0.45, len(p1) + (len(hr) - 1) / 2, "heat-reuse\nsites", rotation=90,
                ha="left", va="center", fontsize=6.3, color=style.INK2, linespacing=1.0)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig3_hub_cases.{ext}")
    d.to_csv(OUT / "fig3_hub_cases_data.csv", index=False, float_format="%.2f")
    print(piv.round(0).to_string())
    print(f"values: AEH in each site's P90 warm year; {len(p1)} hubs above the line, {len(hr)} heat-reuse sites below")
    print("tie-break P90 years (no deficit with B in that year):",
          ", ".join(f"{nm[h]} ({int(s.loc[h, 'p90_year'])})" for h in tie) or "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
