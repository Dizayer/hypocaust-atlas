"""Figure 4: fourteen days around the hottest observed hour of 2016-2024 at four hubs (observed basis:
the ISD station's own hours, gaps filled from the station basis). Archetype B, water.
Top row: outdoor dry bulb, wet bulb and the dry ceiling. Bottom row: share of the design liquid heat
the dry chain can reject: without a night limit as a pale band, and with a 10 dB night fan-sound cut
(22:00-06:00 local) as a line on top, so the hours the cut costs show as band above the line.
Panel names come from names.py.

    python papers/paper1_climate_limits/figures/fig4_heat_events.py

Writes figures/out/fig4_heat_events.png/.pdf and fig4_heat_events_data.csv. The curves are drawn as an image
(300 dpi) inside the PDF, so that the PDF holds no list of station hours (LICENSE-DATA.md); axes and text stay vector.
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent))

import style  # noqa: E402
from names import names  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from run_hubs import weather_bases  # noqa: E402

OUT = HERE / "out"
HUBS = ["paris", "ashburn", "phoenix", "dubai"]
TZ = {"paris": "Europe/Paris", "ashburn": "America/New_York", "phoenix": "America/Phoenix", "dubai": "Asia/Dubai"}


def main() -> int:
    style.apply()
    fig, axes = plt.subplots(2, 4, figsize=(7.4, 4.5), sharex="col", gridspec_kw={"height_ratios": [1.2, 1]})
    rows = []
    nm = names()
    for k, hub in enumerate(HUBS):
        label = nm[hub]
        w = weather_bases(hub)["observed"]
        t0 = w["t_amb_c"].idxmax()
        win = w[(w.index >= t0 - pd.Timedelta(days=7)) & (w.index < t0 + pd.Timedelta(days=7))]
        r = simulate(win, PlantOptions())
        rc = simulate(win, PlantOptions(curfew_db=10.0))
        x = win.index.tz_convert(TZ[hub]).tz_localize(None)   # local time, as in the text
        a, b = axes[0, k], axes[1, k]
        a.plot(x, r["t_amb_site_c"], color=style.INK, lw=1.1, label="dry bulb", rasterized=True)
        a.plot(x, r["t_wb_site_c"], color=style.MUTED, lw=0.9, label="wet bulb", rasterized=True)
        a.plot(x, r["ceiling_dry_c"], color=style.ARCH["B"], lw=1.4, ls=":", label="dry ceiling (B)", rasterized=True)
        a.set_title(f"{label}\n{t0.tz_convert(TZ[hub]):%d %b %Y}", loc="left", fontsize=8.0, linespacing=1.1)
        f0, f10 = 100 * r["f_cool_max_dry"].to_numpy(), 100 * rc["f_cool_max_dry"].to_numpy()
        b.fill_between(x, 0, f0, color=style.ARCH["B"], alpha=0.22, lw=0, label="no night limit", zorder=1, rasterized=True)
        b.plot(x, f0, color=style.ARCH["B"], lw=0.5, alpha=0.8, zorder=2, rasterized=True)
        b.plot(x, f10, color=style.ARCH["A"], lw=1.0, label="10 dB night cut", zorder=3, rasterized=True)
        b.set_ylim(-3, 105)
        b.xaxis.set_major_locator(mdates.DayLocator(interval=5))
        b.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
        for lab in b.get_xticklabels():
            lab.set_rotation(0)
            lab.set_fontsize(6.5)
        rows.append(pd.DataFrame({"hub": hub, "timestamp_utc": win.index, "t_amb_c": r["t_amb_site_c"].to_numpy(),
                                  "t_wb_c": r["t_wb_site_c"].to_numpy(), "ceiling_c": r["ceiling_dry_c"].to_numpy(),
                                  "f_pct": 100 * r["f_cool_max_dry"].to_numpy(),
                                  "f_curfew10_pct": 100 * rc["f_cool_max_dry"].to_numpy()}))
        if k == 0:
            a.set_ylabel("Temperature (°C)")
            b.set_ylabel("Deliverable liquid heat (%)")
    h1, l1 = axes[0, 0].get_legend_handles_labels()
    h2, l2 = axes[1, 0].get_legend_handles_labels()
    fig.legend(h1 + h2, l1 + ["deliverable, " + x for x in l2], loc="lower center", ncol=5, fontsize=7,
               handlelength=1.6, bbox_to_anchor=(0.5, 0.0))
    fig.tight_layout(w_pad=0.6, h_pad=0.4, rect=(0, 0.06, 1, 1))
    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig4_heat_events.{ext}")
    df = pd.concat(rows, ignore_index=True)
    df.to_csv(OUT / "fig4_heat_events_data.csv", index=False, float_format="%.3f")
    print(df.groupby("hub").agg(t_max=("t_amb_c", "max"), f_min=("f_pct", "min"),
                                hours_below_100=("f_pct", lambda v: int((v < 99.999).sum()))).round(1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
