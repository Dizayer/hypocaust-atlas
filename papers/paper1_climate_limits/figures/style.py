"""Shared figure style for Paper 1: thin marks, recessive axes, one categorical order.

Categorical slots (validated reference palette, light mode): archetype A blue, B orange, C aqua.
Sequential magnitude: one blue ramp, light to dark. Text in ink colors, never series colors.
"""
from __future__ import annotations

import matplotlib as mpl

ARCH = {"A": "#2a78d6", "B": "#eb6834", "C": "#1baf7a"}
INK, INK2, MUTED, GRID = "#0b0b0b", "#52514e", "#8a8984", "#e4e3df"
SEQ_BLUE = ["#cde2fb", "#b7d3f6", "#9ec5f4", "#86b6ef", "#6da7ec", "#5598e7", "#3987e5", "#2a78d6",
            "#256abf", "#1c5cab", "#184f95", "#104281", "#0d366b"]
SURFACE = "#fcfcfb"


def apply() -> None:
    mpl.rcParams.update({
        "figure.dpi": 150, "savefig.dpi": 300, "savefig.bbox": "tight",
        "font.family": "DejaVu Sans", "font.size": 8.5,
        "axes.edgecolor": MUTED, "axes.labelcolor": INK2, "axes.titlesize": 9, "axes.titlecolor": INK,
        "axes.linewidth": 0.6, "axes.spines.top": False, "axes.spines.right": False,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5,
        "xtick.color": INK2, "ytick.color": INK2, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
        "lines.linewidth": 1.6, "legend.frameon": False, "legend.fontsize": 8, "axes.axisbelow": True,
        "figure.facecolor": "white", "axes.facecolor": "white",
    })


def seq_cmap(name: str = "atlas_blue"):
    return mpl.colors.LinearSegmentedColormap.from_list(name, SEQ_BLUE)
