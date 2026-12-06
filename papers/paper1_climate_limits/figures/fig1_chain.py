"""Figure 1: (a) the temperature stack from the 45 degC rack limit down to the outdoor ceiling, per
archetype, water, sea level, design air density; (b) the share of the design liquid heat the dry
chain can reject, f = clip((T_lim - T_site) / S, 0, 1), against outdoor temperature, at sea level and
at 1,850 m (Cheyenne), dry air, full fan.

    python papers/paper1_climate_limits/figures/fig1_chain.py

Writes figures/out/fig1_chain.png and .pdf, and figures/out/fig1_chain_data.csv (every plotted value).
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

import style  # noqa: E402
from hypocaust_atlas.config import build_chain, load_defaults  # noqa: E402
from hypocaust_atlas.core_physics import psychrometrics as psy  # noqa: E402

OUT = HERE / "out"
ARCHS = {"A": "A_compact", "B": "B_baseline", "C": "C_oversized"}


def pressure_at(z_m: float) -> float:
    """US Standard Atmosphere 1976, troposphere: p = 101,325 (1 - 2.25577e-5 z)^5.25588 Pa."""
    return 101325.0 * (1.0 - 2.25577e-5 * z_m) ** 5.25588


def main() -> int:
    style.apply()
    d = load_defaults()
    t_lim = d.rack.t_tcs_max_c - d.rack.dT_ctrl_k
    rows = []
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.0), gridspec_kw={"width_ratios": [1, 1.25]})

    # (a) stack at the rating air density
    for i, (k, name) in enumerate(ARCHS.items()):
        a = d.archetypes[name]
        parts = [("control margin", d.rack.dT_ctrl_k), ("CDU approach", a.cdu_approach_des_k),
                 ("dry-cooler approach", a.dc_approach_des_k), ("recirculation", a.recirc_des_k)]
        top = d.rack.t_tcs_max_c
        for j, (lab, dk) in enumerate(parts):
            shade = ["#d9d8d3", "#b8b7b1", style.ARCH[k], "#8a8984"][j]
            ax1.barh(i, -dk, left=top, height=0.62, color=shade, edgecolor="white", linewidth=1.0)
            rows.append({"panel": "a", "archetype": k, "item": lab, "value_c": dk, "from_c": top, "to_c": top - dk})
            top -= dk
        ax1.text(top - 0.4, i, f"{top:.1f} °C", va="center", ha="right", color=style.INK, fontsize=8)
        rows.append({"panel": "a", "archetype": k, "item": "ceiling", "value_c": top})
    ax1.set_yticks(range(3), [f"Archetype {k}" for k in ARCHS])
    ax1.set_axisbelow(True)
    ax1.set_xlim(20, 45.5)
    ax1.set_ylim(3.0, -0.6)
    ax1.set_xlabel("Temperature (°C)")
    ax1.grid(axis="y", visible=False)
    ax1.set_title("(a) Temperature stack at the design point", loc="left")
    from matplotlib.patches import Patch
    from matplotlib.legend_handler import HandlerTuple
    dc = tuple(Patch(color=style.ARCH[k]) for k in ARCHS)   # the dry-cooler segment takes the archetype color
    ax1.legend(handles=[Patch(color="#d9d8d3"), Patch(color="#b8b7b1"), dc, Patch(color="#8a8984")],
               labels=["control margin", "CDU approach", "dry-cooler approach (A, B, C)", "recirculation"],
               handler_map={tuple: HandlerTuple(ndivide=None, pad=0)},
               loc="lower left", fontsize=7, handlelength=1.8, borderaxespad=0.2)

    # (b) deliverable share against outdoor temperature
    t = np.linspace(20, 46, 521)
    for k, name in ARCHS.items():
        ch = build_chain(d, name, "water")
        for z, ls in ((0.0, "-"), (1850.0, "--")):
            p = pressure_at(z)
            rho = psy.moist_air_density(t, np.zeros_like(t), p)
            s = ch.stack_k(rho, np.ones_like(t))
            f = np.clip((t_lim - t) / s, 0, 1)
            ax2.plot(t, 100 * f, ls, color=style.ARCH[k], lw=1.6 if z == 0 else 1.3)
            rows += [{"panel": "b", "archetype": k, "z_m": z, "t_amb_c": float(x), "f_pct": float(100 * y)}
                     for x, y in zip(t[::10], f[::10])]
    for k in ARCHS:                      # archetype colors in the legend, so no letter sits between curves
        ax2.plot([], [], "-", color=style.ARCH[k], lw=1.6, label=k)
    ax2.plot([], [], "-", color=style.INK2, label="sea level")
    ax2.plot([], [], "--", color=style.INK2, label="1,850 m")
    ax2.legend(loc="lower left", ncol=2, fontsize=7)
    ax2.set_xlim(26, 46)
    ax2.set_ylim(0, 105)
    ax2.set_xlabel("Site air temperature, dry bulb (°C)")
    ax2.set_ylabel("Share of design liquid heat (%)")
    ax2.set_title("(b) Liquid heat the dry chain can reject", loc="left")
    fig.tight_layout()
    OUT.mkdir(exist_ok=True)
    for ext in ("png", "pdf"):
        fig.savefig(OUT / f"fig1_chain.{ext}")
    pd.DataFrame(rows).to_csv(OUT / "fig1_chain_data.csv", index=False)
    print("fig1 written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
