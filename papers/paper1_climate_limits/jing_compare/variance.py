"""First-order variance shares (exact, full grid, uniform weights) for an illustration.
Ours: hub x archetype (A, B, C water, dry). Jing: liquid-loop-only liq_cap, cities group z, by climate x S x eps.
Also: our 'trim-chiller equivalent' of the peak deficit. Usage: python -I variance.py <jing_root> <atlas_root> <out_dir>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

J, A, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
D = J / "data" / "derived"


def s1(y):
    """y: full grid array, uniform weights. Returns first-order and total indices per axis."""
    mu, var = y.mean(), y.var()
    out = []
    for ax in range(y.ndim):
        others = tuple(a for a in range(y.ndim) if a != ax)
        first = y.mean(axis=others).var() / var
        total = y.var(axis=ax).mean() / var
        out.append((round(float(first), 3), round(float(total), 3)))
    return mu, np.sqrt(var), out


rows = []
import yaml
P1 = {h["id"] for h in yaml.safe_load(open(A / "configs/benchmark_hubs.yaml", encoding="utf-8"))["hubs"] if h["in_paper1"]}
hm = pd.read_parquet(A / "papers/paper1_climate_limits/results/hub_year_metrics.parquet")
hm = hm[(hm["mode"] == "dry") & hm.case.isin(["A_water", "B_water", "C_water"]) & hm.hub.isin(P1)]  # the 30 hubs
for basis, yrs in [("station", (2013, 2024)), ("era5land", (2013, 2024)), ("era5land", (2000, 2025))]:
    g = hm[(hm.basis == basis) & (hm.year >= yrs[0]) & (hm.year <= yrs[1])]
    agg = g.groupby(["hub", "case"]).agg(ptdf=("ptdf_max_pct", "max"), aeh=("aeh_h", "mean"))
    for metric in ["ptdf", "aeh"]:
        y = agg[metric].unstack("case")[["A_water", "B_water", "C_water"]].dropna().to_numpy()
        mu, sd, out = s1(y)
        rows.append(dict(source="ours", output=f"{metric} ({basis} {yrs[0]}-{yrs[1]})", n_sites=y.shape[0],
                         mean=round(mu, 1), sd=round(sd, 1), climate_S1=out[0][0], climate_ST=out[0][1],
                         design_S1=out[1][0], design_ST=out[1][1], design_levels="archetype A, B, C"))

z = np.load(D / "plant" / "design_grid.npz", allow_pickle=False)
ps = pd.read_csv(D / "plant" / "plant_sites.csv")
sel = ps.w_z.to_numpy() > 0
Q = list(z["Q"])
lc = z["liq_cap"][sel][:, :, Q.index(100.0), :]          # site x S(35..44) x eps
mu, sd, out = s1(lc)
rows.append(dict(source="Jing liq_cap (our calc.)", output="liquid loop, basis max, z cities", n_sites=lc.shape[0],
                 mean=round(mu, 1), sd=round(sd, 1), climate_S1=out[0][0], climate_ST=out[0][1],
                 design_S1=None, design_ST=None, design_levels=f"S S1={out[1][0]} ST={out[1][1]}; eps S1={out[2][0]} ST={out[2][1]}"))
# design as one grouped factor (S x eps = 12 levels)
lc2 = lc.reshape(lc.shape[0], -1)
mu, sd, out = s1(lc2)
rows.append(dict(source="Jing liq_cap (our calc.)", output="liquid loop, basis max, z cities; S x eps grouped", n_sites=lc.shape[0],
                 mean=round(mu, 1), sd=round(sd, 1), climate_S1=out[0][0], climate_ST=out[0][1],
                 design_S1=out[1][0], design_ST=out[1][1], design_levels="12 cells S 35-44 x eps .60-.85"))
lc3 = z["liq_cap"][sel][:, 2, Q.index(100.0), :]       # S = 41 only, x eps
mu, sd, out = s1(lc3)
rows.append(dict(source="Jing liq_cap (our calc.)", output="liquid loop, basis max, z cities, S = 41 only", n_sites=lc3.shape[0],
                 mean=round(mu, 1), sd=round(sd, 1), climate_S1=out[0][0], climate_ST=out[0][1],
                 design_S1=out[1][0], design_ST=out[1][1], design_levels="eps .60, .72, .85"))
V = pd.DataFrame(rows)
V.to_csv(OUT / "variance.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 20); pd.set_option("display.max_colwidth", 70)
print(V.to_string())

# trim-chiller equivalent of our peak deficit (archetype design CDU approaches)
CDU = {"A_water": 4.5, "B_water": 4.0, "C_water": 3.0}
C = pd.read_csv(OUT / "ours.csv")
C = C[(C.basis == "station")]
T = pd.read_csv(OUT / "temps.csv").drop_duplicates("hub").set_index("hub")
out = []
for _, r in C.iterrows():
    stack = 44.5 - r.ceiling_min_c
    eps_eq = 10.0 / (10.0 + stack - CDU[r.case])
    tmax = T.loc[r.hub, "stn_basis_max_13_24"]
    out.append(dict(hub=r.hub, case=r.case, stack_k=round(stack, 2), eps_eq=round(eps_eq, 3),
                    ptdf_max_pct=round(r.ptdf_max_pct, 1),
                    trim_equiv_pct=round(100 * min(1, max(0, (tmax - r.ceiling_min_c) * eps_eq / 10)), 1)))
E = pd.DataFrame(out).drop_duplicates(["hub", "case"])
E.to_csv(OUT / "trim_equiv.csv", index=False)
print(E.to_string())
