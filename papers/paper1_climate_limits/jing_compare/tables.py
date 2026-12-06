"""Write markdown tables from the CSVs made by compare.py and variance.py."""
import sys
from pathlib import Path
import pandas as pd

SP = Path(sys.argv[1])
T = pd.read_csv(SP / "temps.csv")
C = pd.read_csv(SP / "ours.csv")
H = pd.read_csv(SP / "jing.csv")
E = pd.read_csv(SP / "trim_equiv.csv").set_index(["hub", "case"])
out = []


def f(x, n=1):
    if pd.isna(x):
        return "n/a"
    return f"{x:.{n}f}"


out.append("TABLE_T")
out.append("| Hub | Jing site (tier) | Jing station / ours | Jing max 2013-24 | Our ISD max 2016-24 | Our station-basis max 2013-24 | Our ERA5-Land max 2013-24 | Jing p99.6 2013-24 | Our ISD p99.6 2016-24 | Our station-basis p99.6 2013-24 | Our ERA5-Land p99.6 2013-24 |")
out.append("|---|---|---|---|---|---|---|---|---|---|---|")
for _, r in T.iterrows():
    out.append(f"| {r.hub} | {r.jing_site} ({r.tier}) | {r.jing_station} / {r.our_station} | {f(r.jing_tmax_qc)} | {f(r.isd_max_16_24)} | "
               f"{f(r.stn_basis_max_13_24)} | {f(r.era_max_13_24)} | {f(r.jing_p996_qc)} | {f(r.isd_p996_16_24)} | "
               f"{f(r.stn_basis_p996_13_24)} | {f(r.era_p996_13_24)} |")

# peak: Jing S41 and S44 at eps .60/.72/.85 vs ours
out.append("TABLE_PEAK")
out.append("| Hub | Jing liq_cap max, S 41: eps .60 / .72 / .85 | Jing liq_cap max, S 44: eps .60 / .72 / .85 | Our ptdf_max A / B / C | Our B as trim share (derived) | Jing formula, S 41 eps .60, on our station-basis max |")
out.append("|---|---|---|---|---|---|")
for _, r in T.iterrows():
    h = H[(H.hub == r.hub) & (H.jing_site == r.jing_site)]
    a = " / ".join(f(v, 0) for v in h[h.S == 41].sort_values("eps").jing_liq_cap_max)
    b = " / ".join(f(v, 0) for v in h[h.S == 44].sort_values("eps").jing_liq_cap_max)
    c = C[(C.hub == r.hub) & (C.jing_site == r.jing_site) & (C.basis == "station")].set_index("case")
    o = " / ".join(f(c.loc[k, "ptdf_max_pct"], 0) for k in ["A_water", "B_water", "C_water"])
    te = f(E.loc[(r.hub, "B_water"), "trim_equiv_pct"], 0)
    jf = f(h[(h.S == 41) & (h.eps == 0.6)].jingformula_on_stn_basis_tmax.iloc[0], 0)
    out.append(f"| {r.hub} | {r.jing_site} | {a} | {b} | {o} | {te} | {jf} |")
# fix header: insert site column
out[out.index("TABLE_PEAK") + 1] = ("| Hub | Jing site | Jing liq_cap max, S 41: eps .60 / .72 / .85 | Jing liq_cap max, S 44: eps .60 / .72 / .85 | "
                                    "Our ptdf_max A / B / C | Our B as trim share (derived) | Jing formula, S 41 eps .60, on our station-basis max |")
out[out.index("TABLE_PEAK") + 2] = "|---|---|---|---|---|---|---|"

out.append("TABLE_HOURS")
out.append("| Hub | Jing site | Our ceiling (min, 2013-24) A / B / C | Our aeh, h/yr A / B / C | Jing hours/yr proxy, S 41: eps .60 / .72 / .85 | Jing formula on our station basis, S 41 eps .60, h/yr | Jing formula on our ISD obs., S 41 eps .60, h/yr | Our ISD obs. above B ceiling, h/yr |")
out.append("|---|---|---|---|---|---|---|---|")
for _, r in T.iterrows():
    h = H[(H.hub == r.hub) & (H.jing_site == r.jing_site) & (H.S == 41)].sort_values("eps")
    c = C[(C.hub == r.hub) & (C.jing_site == r.jing_site) & (C.basis == "station")].set_index("case")
    ce = " / ".join(f(c.loc[k, "ceiling_min_c"]) for k in ["A_water", "B_water", "C_water"])
    ae = " / ".join(f(c.loc[k, "aeh_mean_h_per_yr"], 0) for k in ["A_water", "B_water", "C_water"])
    hp = " / ".join(f(float(str(v).strip("[]")), 0) for v in h.jing_hours_per_yr_proxy)
    h6 = h[h.eps == 0.6].iloc[0]
    out.append(f"| {r.hub} | {r.jing_site} | {ce} | {ae} | {hp} | {f(h6.jingformula_hours_per_yr_stn_basis, 0)} | "
               f"{f(h6.jingformula_hours_per_yr_isd, 0)} | {f(r.isd_hours_per_yr_above_B_ceiling_p50, 0)} |")

out.append("TABLE_ANN")
out.append("| Hub | Jing site | Jing liq_ann, S 41: eps .60 / .72 / .85 (% of liquid heat) | Jing liq_ann, S 44: eps .60 / .72 / .85 | Our unrejected share A / B / C (% of liquid heat) | Jing unmet h, S 41, c 0, eta .85, eps .60 / .72 / .85 (12 yr) | Our B_wetted_pad ad aeh, total 2013-24 |")
out.append("|---|---|---|---|---|---|---|")
for _, r in T.iterrows():
    h = H[(H.hub == r.hub) & (H.jing_site == r.jing_site)]
    a = " / ".join(f(v, 2) for v in h[h.S == 41].sort_values("eps").jing_liq_ann)
    b = " / ".join(f(v, 2) for v in h[h.S == 44].sort_values("eps").jing_liq_ann)
    c = C[(C.hub == r.hub) & (C.jing_site == r.jing_site) & (C.basis == "station")].set_index("case")
    o = " / ".join(f(c.loc[k, "e_def_share_pct"], 2) for k in ["A_water", "B_water", "C_water"])
    u = " / ".join(str(int(v)) for v in h[h.S == 41].sort_values("eps").jing_unmet_h_eta85_12yr)
    out.append(f"| {r.hub} | {r.jing_site} | {a} | {b} | {o} | {u} | {int(r.our_B_wetted_pad_ad_aeh_total_13_24)} |")

(SP / "tables.md").write_text("\n".join(out), encoding="utf-8")
print("\n".join(out))
