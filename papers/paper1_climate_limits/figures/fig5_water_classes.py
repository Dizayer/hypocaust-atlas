"""Figure 5: the water side of the classes. For each of the 30 data center hubs (in_paper1; the four
heat-reuse sites are left out), the wetted-pad water use of archetype B in
its P90 warm year (station basis; x) against the baseline water stress of its basin (WRI Aqueduct 4.0;
y, Aqueduct's category), with the final class (summarize_hubs.py) as the marker. The dashed lines are the class II-B
thresholds: 150 L/MWh_IT and 40 % water stress.

    python papers/paper1_climate_limits/figures/fig5_water_classes.py

The category is plotted, not the raw ratio: Aqueduct stores no ratio for basins it flags as arid
(Riyadh, Dubai; own row), and 787 basins carry raw values above 1 that the technical note (raw values
0 to 1) does not explain. Water below 0.1 L/MWh_IT is drawn at 0.1 (the axis is logarithmic); the
class I hubs drawn there and Amsterdam, the lowest hub above it, are named.
Faint lines separate the stress rows. Names come from names.py.
Writes figures/out/fig5_water_classes.png/.pdf and fig5_water_classes_data.csv.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import style  # noqa: E402
from names import names, paper_hubs  # noqa: E402

OUT = HERE / "out"
RES = HERE.parent / "results"
CLASS_STYLE = {  # ordinal: one blue ramp, light to dark, plus a marker shape so the class is not color alone
    "I": (style.SEQ_BLUE[2], "o"), "II-A": (style.SEQ_BLUE[5], "s"), "II (BWS unknown)": (style.SEQ_BLUE[6], "P"),
    "II-B": (style.SEQ_BLUE[8], "D"), "III-A": (style.SEQ_BLUE[11], "^"), "III-B": (style.SEQ_BLUE[12], "v"),
}
OFFSET = {"hyderabad": (-6, 8, "center"), "cheyenne": (0, 8, "center"), "cairo": (0, 8, "center"),  # labels that collided
          "madrid": (-6, -2, "right"), "dubai": (2, -12, "left"), "lulea": (-6, -1, "right"),
          "amsterdam": (0, 8, "center"),        # long names kept off the dashed 150 L/MWh line
          "johannesburg": (12, -14, "left"), "dallas": (29, -22, "right"), "santiago": (-6, -2, "right")}
LABEL = {"phoenix", "riyadh", "dubai", "madrid", "hyderabad", "cairo", "dallas", "saltlake", "santiago",
         "mumbai", "singapore", "london", "frankfurt", "paris", "cheyenne", "johannesburg", "lulea", "tokyo",
         "dublin", "amsterdam"}


def main() -> int:
    s = pd.read_csv(RES / "hub_summary.csv")
    bws_file = HERE.parents[2] / "data" / "processed" / "aqueduct" / "hub_bws.csv"
    b = pd.read_csv(bws_file)[["hub", "bws_raw", "bws_cat", "bws_label"]]
    s = s.merge(b, on="hub", how="left")
    s = s[s.hub.isin(paper_hubs())].reset_index(drop=True)      # the 30 hubs of Paper 1
    nm = names()
    s["x"] = s["water_Bpad_p90_l_per_mwh"].clip(lower=0.1)
    # y: Aqueduct's own category (0-4), the arid flag on its own row (5); hubs in one row are spread
    # by rank so the markers do not hide each other (the offset carries no meaning)
    s["row"] = np.where(s["bws_raw"].isna() & (s["bws_cat"] == 4), 5, s["bws_cat"]).astype(int)
    rank = s.groupby("row").x.rank(method="first")
    n = s.groupby("row").x.transform("size")
    s["y"] = s["row"] + (rank - (n + 1) / 2) * np.minimum(0.12, 0.8 / n)   # no two markers of a row share a height
    # markers drawn at the clip value (0.1 L/MWh) share one x: spread them over the row so none hides another
    clip = s["water_Bpad_p90_l_per_mwh"] < 0.1
    for row, g in s[clip].groupby("row"):
        if len(g) > 1:
            s.loc[g.index, "y"] = row + np.linspace(-0.36, 0.36, len(g))
    # markers of one row closer than 10 % in x: at least 0.2 apart in y, so neither hides the other
    for row, g in s[~clip].sort_values("x").groupby("row"):
        idx = list(g.index)
        for a, b in zip(idx, idx[1:]):
            if s.loc[b, "x"] / s.loc[a, "x"] < 1.1 and abs(s.loc[b, "y"] - s.loc[a, "y"]) < 0.2:
                s.loc[b, "y"] = s.loc[a, "y"] + (0.2 if s.loc[b, "y"] >= s.loc[a, "y"] else -0.2)
    style.apply()
    fig, ax = plt.subplots(figsize=(7.0, 4.4))
    ax.axvline(150, color=style.INK2, lw=0.8, ls="--")
    ax.axhline(2.5, color=style.INK2, lw=0.8, ls="--")
    for k in (0.5, 1.5, 3.5, 4.5):                                   # faint row separators
        ax.axhline(k, color=style.GRID, lw=0.6, zorder=0)
    for cls, (col, mk) in CLASS_STYLE.items():
        d = s[s.class_B_final == cls]
        if len(d):
            ax.scatter(d.x, d.y, s=36, color=col, marker=mk, edgecolor="white", linewidth=0.8, zorder=3,
                       label=f"class {cls} ({len(d)})")
    for _, r in s.iterrows():
        if r.hub in LABEL:
            dx, dy, ha = OFFSET.get(r.hub, (5, -2, "left"))
            lead = dict(arrowstyle="-", lw=0.4, color=style.INK2, shrinkA=1, shrinkB=3) if abs(dy) > 10 else None
            ax.annotate(nm[r.hub], (r.x, r.y), xytext=(dx, dy), ha=ha,
                        textcoords="offset points", fontsize=6.3, color=style.INK2, va="center", arrowprops=lead)
    ax.set_xscale("log")
    ax.set_xlim(0.03, 1500)          # room left of the 0.1 floor for the names of the hubs drawn there
    ax.set_ylim(-0.6, 5.6)
    ax.set_yticks(range(6), ["Low\n(below 10 %)", "Low-medium\n(10 to 20 %)", "Medium-high\n(20 to 40 %)",
                             "High\n(40 to 80 %)", "Extremely high\n(above 80 %)", "Flag 9999\n(supply near zero)"], fontsize=7)
    ax.grid(axis="y", visible=False)
    ax.set_xlabel("Wetted-pad water, archetype B with water in the loop, P90 warm year (L per MWh of IT energy)")
    ax.set_ylabel("Basin water stress (Aqueduct 4.0)")
    ax.text(165, -0.45, "150 L/MWh", fontsize=7, color=style.INK2)
    ax.text(0.034, 2.58, "40 %", fontsize=7, color=style.INK2)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=4, fontsize=7)
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig5_water_classes.{ext}")
    s[["hub", "name", "water_Bpad_p90_l_per_mwh", "bws_raw", "bws_cat", "bws_label", "class_B_final"]].to_csv(
        OUT / "fig5_water_classes_data.csv", index=False, float_format="%.3f")
    print(f"{len(s)} hubs plotted (in_paper1)")
    print(s.class_B_final.value_counts().to_string())
    floor = s[s.water_Bpad_p90_l_per_mwh < 0.1]
    print("drawn at the 0.1 L/MWh floor:", ", ".join(f"{nm[h]} (class {c})" for h, c in
                                                     zip(floor.hub, floor.class_B_final)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
