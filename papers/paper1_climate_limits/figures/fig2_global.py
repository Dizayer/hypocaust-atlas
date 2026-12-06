"""Figure 2: the global screen (ERA5 0.25 deg, 2016-2025, dry bulb only, archetype B with water, dry).
(a) the median of each cell's yearly hours above the ceiling (not the hours of one median year); (b) the largest peak deficit of the ten
years. Filled dots: the 30 data center hubs; open circles: the four heat-reuse sites of Phase 3.
Cells that are sea, under 50 % land or outside 60 S to 75 N are blank.
Equirectangular (plate carree) axes: one degree of longitude is drawn as long as one of latitude.
The thin coastline is the 0.5 contour of the ERA5 land-sea mask, the same mask that selects the cells.

    python papers/paper1_climate_limits/figures/fig2_global.py [--partial] [--write-coast]

Reads results/global_cells.npz (global_summary.py) and figures/coast_era5_lsm050.npz (the land mask of
the screened band, 60 S to 75 N, as packed bits; tracked so the coastline does not need the gitignored
cell file). --write-coast rebuilds that file from results/global_cells.npz.
Writes figures/out/fig2_global.png/.pdf.
Classes, not a continuous scale: the bins are the thresholds the paper uses (5 h, 44 h = 0.5 % of the
hours, 250 h, 1,000 h), so a reader can match a color to a sentence.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import BoundaryNorm, ListedColormap
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[2] / "src"))
import style  # noqa: E402
from hypocaust_atlas.config import load_hubs  # noqa: E402
from names import names  # noqa: E402

OUT = HERE / "out"
RES = HERE.parent / "results"
NODATA = "#f0efec"
RAMP6 = [style.SEQ_BLUE[i] for i in (0, 3, 5, 7, 10, 12)]
COAST = HERE / "coast_era5_lsm050.npz"
HUB_PT = 3.2 + 0.6       # filled hub dot: marker size plus its white edge (points)
REUSE_PT = 3.4 + 0.8     # open heat-reuse circle: marker size plus its edge (points)


def write_coast(cells) -> None:
    """The land mask of the screened band (lsm >= 0.5, 60 S to 75 N), from the cell index, as bits."""
    lat, lon = cells["lat"], cells["lon"]
    m = np.zeros(lat.size * lon.size, dtype=bool)
    m[cells["idx"]] = True
    m = m.reshape(lat.size, lon.size)
    rows = (lat <= 75) & (lat >= -60)
    band = np.roll(m[rows], lon.size // 2, axis=1)        # 0..360 -> -180..180, as grid()
    np.savez_compressed(COAST, bits=np.packbits(band, axis=None), shape=np.array(band.shape),
                        lat=lat[rows].astype("f4"), lon=(np.arange(lon.size) * 0.25 - 180.0).astype("f4"))
    print("written", COAST, COAST.stat().st_size, "bytes")


def coastline(ax) -> None:
    c = np.load(COAST)
    band = np.unpackbits(c["bits"], count=int(np.prod(c["shape"]))).reshape(c["shape"]).astype(float)
    lat, lon = c["lat"].astype(float), c["lon"].astype(float)
    # edge rows repeated and columns wrapped, so the contour does not close along the frame
    z = np.pad(band, ((2, 2), (0, 0)), mode="edge")
    z = np.concatenate([z[:, -2:], z, z[:, :2]], axis=1)
    y = np.concatenate([lat[:1] + [0.5, 0.25], lat, lat[-1:] - [0.25, 0.5]])
    x = np.concatenate([lon[-2:] - 360.0, lon, lon[:2] + 360.0])
    ax.contour(x, y, z, levels=[0.5], colors=[style.INK2], linewidths=0.25, zorder=2)


def grid(cells, key):
    lat, lon = cells["lat"], cells["lon"]
    g = np.full(lat.size * lon.size, np.nan)
    g[cells["idx"]] = cells[key]
    g = g.reshape(lat.size, lon.size)
    shift = lon.size // 2                      # 0..360 -> -180..180
    return np.roll(g, shift, axis=1), lat


def panel(ax, g, lat, bounds, labels, title):
    cmap = ListedColormap(RAMP6)
    cmap.set_bad(NODATA)
    norm = BoundaryNorm(bounds, cmap.N)
    rows = (lat <= 75) & (lat >= -60)
    ax.imshow(np.ma.masked_invalid(g[rows]), cmap=cmap, norm=norm, interpolation="nearest",
              extent=(-180.125, 179.875, lat[rows].min() - 0.125, lat[rows].max() + 0.125), origin="upper",
              aspect="equal")
    coastline(ax)
    for h in load_hubs():
        if h.in_paper1:
            ax.plot(h.lon, h.lat, "o", ms=3.2, mfc=style.INK, mec="white", mew=0.6, zorder=4)   # hubs on top
        else:
            ax.plot(h.lon, h.lat, "o", ms=3.4, mfc="white", mec=style.INK, mew=0.8, zorder=3.5)
    ax.set_xlim(-180, 180)
    ax.set_ylim(-60, 75)
    ax.set_xticks(range(-150, 181, 50))
    ax.set_yticks([-60, -30, 0, 30, 60])
    ax.grid(False)
    ax.set_title(title, loc="left")
    handles = [Patch(facecolor=c, edgecolor="none", label=l) for c, l in zip(RAMP6, labels)]
    handles += [Line2D([], [], ls="none", marker="o", ms=3.2, mfc=style.INK, mec="white", mew=0.6,
                       label="data center hub (30)"),
                Line2D([], [], ls="none", marker="o", ms=3.4, mfc="white", mec=style.INK, mew=0.8,
                       label="heat-reuse site (4)")]
    ax.legend(handles=handles, loc="lower left", fontsize=6.5, ncol=1, handlelength=1.2,
              borderaxespad=0.4, frameon=True, framealpha=0.9, edgecolor="none")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--partial", action="store_true")
    ap.add_argument("--write-coast", action="store_true", help="rebuild figures/coast_era5_lsm050.npz first")
    a = ap.parse_args(argv)
    tag = "_partial" if a.partial else ""
    cells = dict(np.load(RES / f"global_cells{tag}.npz"))
    if a.write_coast or not COAST.exists():
        write_coast(cells)
    style.apply()
    fig, axs = plt.subplots(2, 1, figsize=(7.0, 6.0))
    g, lat = grid(cells, "B_water_aeh_h_med")
    panel(axs[0], g, lat, [-0.5, 0.5, 5.5, 44.5, 250.5, 1000.5, 9000],
          ["0 h", "1 to 5 h", "6 to 44 h", "45 to 250 h", "251 to 1,000 h", "over 1,000 h"],
          "(a) Hours above the ceiling, median of the yearly hours, 2016 to 2025")
    g, lat = grid(cells, "B_water_ptdf_max_pct_max")
    panel(axs[1], g, lat, [-0.01, 0.01, 25, 50, 75, 99.99, 101],
          ["0 %", "up to 25 %", "25 to 50 %", "50 to 75 %", "75 to 99 %", "100 %"],
          "(b) Peak thermal deficit, largest yearly value, 2016 to 2025")
    fig.tight_layout(h_pad=1.2)
    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig2_global{tag}.{ext}")
    print("written", OUT / f"fig2_global{tag}.png")
    print("axes: equirectangular (plate carree), equal aspect; coastline: ERA5 land-sea mask, 0.5 contour")
    print("filled hub dots are drawn above the open heat-reuse circles")
    # sites whose markers touch or overlap at print size: centers closer than the sum of the two radii,
    # with the degrees per point taken from the drawn axes
    deg_per_pt = 360.0 / (axs[0].get_window_extent().width * 72.0 / fig.dpi)
    hs, nm = load_hubs(), names()
    size = {h.id: (HUB_PT if h.in_paper1 else REUSE_PT) for h in hs}
    print(f"markers: {HUB_PT:.1f} pt (hub) and {REUSE_PT:.1f} pt (heat-reuse site) across, "
          f"{deg_per_pt * HUB_PT:.2f} and {deg_per_pt * REUSE_PT:.2f} deg at print size")
    for i, a_ in enumerate(hs):
        for b_ in hs[i + 1:]:
            dlon = (a_.lon - b_.lon + 180.0) % 360.0 - 180.0
            d = float(np.hypot(dlon, a_.lat - b_.lat))
            if d < deg_per_pt * (size[a_.id] + size[b_.id]) / 2:
                print(f"overlapping markers: {nm[a_.id]} and {nm[b_.id]} ({d:.2f} deg apart; "
                      f"{a_.region} / {b_.region})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
