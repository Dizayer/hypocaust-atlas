"""Figure 6: mid-century hours above the ceiling. For each of the 30 data center hubs (in_paper1; the
four heat-reuse sites are left out), the hours of archetype B with water
(dry, no pre-cooling) in today's P90 warm year, now (the 2000-2025 series) and under the 2036-2055
change factors of SSP2-4.5 and SSP5-8.5: ensemble median of the five models (marker) and their range
(line). The same calendar year is read in every series (summarize_futures.py). Hubs are sorted by
today's hours. The x axis is log(1 + hours), so zero is drawn.

    python papers/paper1_climate_limits/figures/fig6_futures.py [--summary results/futures_summary.csv]

Reads results/futures_summary.csv (summarize_futures.py), results/hub_summary.csv (today's P90 year, for
the log) and the names of names.py. The script prints what is plotted.
Writes figures/out/fig6_futures.png/.pdf and fig6_futures_data.csv.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import style  # noqa: E402
from names import names, paper_hubs  # noqa: E402

RES = HERE.parent / "results"
OUT = HERE / "out"
SCEN = {"ssp245": ("SSP2-4.5", style.SEQ_BLUE[6], "o"), "ssp585": ("SSP5-8.5", style.SEQ_BLUE[11], "D")}
COL = "B_water_dry_aeh_h_p90"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--summary", default=str(RES / "futures_summary.csv"))
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    s = pd.read_csv(a.summary)
    nm = names()
    s = s[s.hub.isin(paper_hubs())].reset_index(drop=True).copy()   # the 30 hubs of Paper 1
    s = s.assign(name=s.hub.map(nm))
    now = s.groupby("hub")[f"{COL}__now"].first()
    order = now.sort_values(kind="stable").index.tolist()
    ypos = {h: i for i, h in enumerate(order)}
    f = lambda x: np.log10(1 + np.asarray(x, dtype=float))  # noqa: E731

    style.apply()
    fig, ax = plt.subplots(figsize=(6.4, 0.17 * len(order) + 1.2))
    for h in order:
        ax.scatter(f(now[h]), ypos[h], s=22, facecolor="white", edgecolor=style.INK2, linewidth=0.9, zorder=4)
    for k, (scen, (lab, col, mk)) in enumerate(SCEN.items()):
        d = s[s.scenario == scen]
        dy = -0.18 + 0.36 * k
        for _, r in d.iterrows():
            y = ypos[r.hub] + dy
            ax.plot([f(r[f"{COL}__min"]), f(r[f"{COL}__max"])], [y, y], color=col, lw=1.0, alpha=0.8, zorder=2,
                    solid_capstyle="round")
        ax.scatter(f(d[f"{COL}__med"]), [ypos[h] + dy for h in d.hub], s=16, color=col, marker=mk,
                   edgecolor="white", linewidth=0.6, zorder=3, label=f"{lab}, 2036 to 2055 change (median and range of {int(d.n_models.max())} models)")
    ax.scatter([], [], s=22, facecolor="white", edgecolor=style.INK2, linewidth=0.9, label="Today, P90 warm year")
    ticks = [0, 1, 10, 100, 1000, 5000]  # 50 and 500 ran into 100 and 1,000 at print size
    ax.set_xticks(f(ticks), [f"{t:,}" for t in ticks])
    ax.set_xlim(-0.05, f(8760) + 0.05)
    ax.set_yticks(range(len(order)), [nm[h] for h in order], fontsize=7)
    ax.set_ylim(-0.7, len(order) - 0.3)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Hours above the ceiling of archetype B in today's P90 warm year (axis: log(1 + hours))")
    h, l = ax.get_legend_handles_labels()
    lo = [len(h) - 1] + list(range(len(h) - 1))  # today first, then the scenarios in order
    ax.legend([h[i] for i in lo], [l[i] for i in lo], loc="upper center", bbox_to_anchor=(0.5, -0.07), ncol=1,
              fontsize=7, frameon=True, edgecolor="#999999")  # below the axes: inside, the markers read as data
    fig.tight_layout()
    od = Path(a.out)
    od.mkdir(parents=True, exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(od / f"fig6_futures.{ext}")
    keep = ["hub", "name", "scenario", f"{COL}__now", f"{COL}__med", f"{COL}__min", f"{COL}__max"]
    s[[c for c in keep if c in s]].to_csv(od / "fig6_futures_data.csv", index=False, float_format="%.1f")
    hs = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    nmod = sorted(s.n_models.unique().astype(int).tolist())
    print(f"plotted: {len(order)} hubs (in_paper1), sorted by today's hours")
    print("x axis: log10(1 + hours), ticks labelled in hours; the hours are the AEH of archetype B with water, "
          "dry, no pre-cooling, in today's P90 warm year")
    print("open circle: today (the 2000-2025 series, station basis); filled markers: the median of "
          f"{'/'.join(map(str, nmod))} models under the 2036 to 2055 change factors of "
          + " and ".join(v[0] for v in SCEN.values()) + "; line: the range (min to max) of those models")
    print("the same calendar year (today's P90 warm year) is read in every series; it is not the P90 year "
          "of the mid-century series")
    print("today's P90 warm year per hub:", ", ".join(f"{nm[h]} {int(hs.loc[h, 'p90_year'])}" for h in order))
    gap = [h for h in order if abs(float(now[h]) - float(hs.loc[h, "aeh_B_p90_h"])) > 0.5]
    print("today's hours equal hub_summary aeh_B_p90_h at every hub" if not gap else
          "today's hours differ from hub_summary aeh_B_p90_h at: "
          + ", ".join(f"{nm[h]} ({now[h]:.0f} vs {hs.loc[h, 'aeh_B_p90_h']:.0f})" for h in gap))
    return 0


if __name__ == "__main__":
    sys.exit(main())
