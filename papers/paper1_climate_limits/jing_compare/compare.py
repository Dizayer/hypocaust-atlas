"""Comparison of Jing (2026) dataset tables with Hypocaust Atlas Phase 1 hub results.
Reads only. Usage: python -I compare.py <jing_root> <atlas_root> <out_dir>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd

J, A, OUT = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
D = J / "data" / "derived"
sys.path.insert(0, str(A / "src"))
from hypocaust_atlas.module1_climate.validation import station_adjust  # our own code, read-only use
sys.path.insert(0, str(A / "papers" / "paper1_climate_limits"))
from run_hubs import load_station, station_years  # the hub's station record and fit years, as the hub results use them

# hub -> (Jing site, tier)
PAIRS = [
    ("phoenix", "Phoenix AZ", "1 same station"),
    ("dubai", "0B Dubai", "1 same station"),
    ("frankfurt", "Hub Frankfurt", "1 same station"),
    ("johor", "Hub Johor", "1 same station"),
    ("cheyenne", "Cheyenne WY", "1 same station"),
    ("saltlake", "Salt Lake City UT", "1 same station"),
    ("columbus", "Meta Prometheus", "1 same station"),
    ("ashburn", "Google Arcola", "1 same station"),  # the hub's station is Dulles; with Leesburg the tier would be "2 <30 km, other station"
    ("columbus", "Google Columbus", "2 <30 km, other station"),  # 24.4 km (one site per hub and station within 30 km)
    ("dublin", "Hub Dublin", "2 <30 km, other station"),
    ("singapore", "DayOne Nusajaya", "2 <30 km, other station"),
    ("singapore", "Hub Singapore", "3 same city, 32 km"),
    ("tokyo", "Hub Tokyo", "3 same city, 44 km"),
]
T_LIM = 44.5
PHI = {"A_water": 0.93, "B_water": 0.95, "C_water": 0.96}
YRS = (2013, 2024)

tq = pd.read_csv(D / "qc" / "design_tq.csv", dtype={"station": str})
z = np.load(D / "plant" / "design_grid.npz", allow_pickle=False)
ps = pd.read_csv(D / "plant" / "plant_sites.csv")
assert list(ps.site) == list(z["sites"])
S = list(z["S"]); Q = list(z["Q"]); EPS = list(z["eps"])
ws = pd.read_csv(D / "plant" / "water_sites.csv")
hm = pd.read_parquet(A / "papers/paper1_climate_limits/results/hub_year_metrics.parquet")
hm = hm[(hm.year >= YRS[0]) & (hm.year <= YRS[1])]
sc = pd.read_csv(A / "papers/paper1_climate_limits/results/station_check.csv", dtype={"station": str}).set_index("hub")


def jing_share(t, s, eps):
    return np.clip((s + 10 - eps * (s + 10 - t) - s) / 10.0, 0, 1)


def thr(s, eps):
    return s + 10 - 10 / eps


rows_t, rows_c, rows_h, checks = [], [], [], []
cache = {}
for hub, js, tier in PAIRS:
    r = tq[tq.site == js].iloc[0]
    # the typed tier must agree with the hub stations in use (Ashburn: Dulles)
    assert (tier == "1 same station") == (str(r.station).replace("-", "") == str(sc.loc[hub, "station"]).replace("-", "")), (hub, js, tier)
    i = list(ps.site).index(js)
    if hub not in cache:
        era = pd.read_parquet(A / "data/processed/era5land_hourly" / f"{hub}.parquet")
        # the station record and fit years of the hub results: at Singapore, Seletar from
        # 2019 only, not the whole record on 2016-2024
        isd = load_station(hub)
        adj = station_adjust(era, isd, years=station_years(hub)) if isd is not None else None
        cache[hub] = (era, isd, adj)
    era, isd, adj = cache[hub]
    era13 = era[(era.index.year >= YRS[0]) & (era.index.year <= YRS[1])]
    adj13 = adj[(adj.index.year >= YRS[0]) & (adj.index.year <= YRS[1])].dropna()
    o = isd[(isd.index.year >= 2016) & (isd.index.year <= 2024)]["t_c"].dropna()
    hb = hm[(hm.hub == hub) & (hm["mode"] == "dry")]
    gB = hb[(hb.case == "B_water") & (hb.basis == "station")]
    gpad = hm[(hm.hub == hub) & (hm.case == "B_wetted_pad") & (hm["mode"] == "ad") & (hm.basis == "station")]
    rows_t.append(dict(
        hub=hub, jing_site=js, tier=tier, jing_station=r.station, our_station=sc.loc[hub, "station"],
        jing_n_hours_qc=int(r.n_hours_qc), jing_tmax_qc=r.tq_max_qc, jing_tmax_time=r.tmax_time_qc,
        jing_p996_qc=r.tq_p996_qc, jing_p99_qc=r.tq_p99_qc, jing_n20_qc=r.tq_n20_qc,
        isd_n_hours_16_24=len(o), isd_max_16_24=o.max(), isd_tmax_time=str(o.idxmax()),
        isd_p996_16_24=np.percentile(o, 99.6), isd_p99_16_24=np.percentile(o, 99.0),
        stn_basis_max_13_24=gB.t_site_max_c.max(), stn_basis_p996_13_24=np.percentile(adj13, 99.6),
        era_max_13_24=hb[(hb.case == "B_water") & (hb.basis == "era5land")].t_site_max_c.max(),
        era_p996_13_24=np.percentile(era13.t_amb_c.dropna(), 99.6),
        isd_hours_per_yr_above_B_ceiling_p50=float((o > gB.ceiling_p50_c.median()).sum()) / (len(o) / 8766),
        our_B_wetted_pad_ad_aeh_total_13_24=int(gpad.aeh_h.sum()),
    ))
    for case in ["A_water", "B_water", "C_water"]:
        for basis in ["station", "era5land"]:
            g = hm[(hm.hub == hub) & (hm.case == case) & (hm.basis == basis) & (hm["mode"] == "dry")]
            ceil_min = g.ceiling_min_c.min(); ceil_p50 = g.ceiling_p50_c.median()
            stack = T_LIM - ceil_min
            tmax = g.t_site_max_c.max()
            rows_c.append(dict(hub=hub, jing_site=js, case=case, basis=basis, n_years=len(g),
                               ceiling_min_c=ceil_min, ceiling_p50_c=ceil_p50,
                               aeh_mean_h_per_yr=g.aeh_h.mean(), aeh_total_h=g.aeh_h.sum(),
                               ptdf_max_pct=g.ptdf_max_pct.max(),
                               e_def_share_pct=100 * g.e_def_mwh_per_mw.sum() / (PHI[case] * g.hours.sum()),
                               our_formula_ptdf_at_our_tmax=100 * np.clip((tmax - ceil_min) / stack, 0, 1),
                               our_formula_ptdf_at_jing_tmax=100 * np.clip((r.tq_max_qc - ceil_min) / stack, 0, 1)))
    for s in (41.0, 44.0):
        j = S.index(s)
        for k, e in enumerate(EPS):
            pub_max = z["liq_cap"][i, j, Q.index(100.0), k]
            pub_996 = z["liq_cap"][i, j, Q.index(99.6), k]
            cf = 100 * jing_share(r.tq_max_qc, s, e)
            cf996 = 100 * jing_share(r.tq_p996_qc, s, e)
            checks.append(dict(hub=hub, site=js, S=s, eps=e, published_max=pub_max, closed_form_max=cf,
                               published_p996=pub_996, closed_form_p996=cf996))
            hrs = eta85 = None
            if s == 41.0:
                w = ws[(ws.site == js) & (ws.S == s) & (ws.eps == e) & (ws.c == 0.0)]
                hrs = sorted(set(np.round(w.adiabatic_h_per_yr, 3)))
                eta85 = int(w[w.eta == 0.85].unmet_hours.iloc[0])
            rows_h.append(dict(
                hub=hub, jing_site=js, S=s, eps=e, threshold_c=thr(s, e),
                jing_liq_cap_max=pub_max, jing_liq_cap_p996=pub_996, jing_liq_ann=z["liq_ann"][i, j, k],
                jing_hours_per_yr_proxy=hrs, jing_unmet_h_eta85_12yr=eta85,
                jingformula_on_stn_basis_tmax=100 * jing_share(rows_t[-1]["stn_basis_max_13_24"], s, e),
                jingformula_on_isd_tmax=100 * jing_share(rows_t[-1]["isd_max_16_24"], s, e),
                jingformula_hours_per_yr_stn_basis=float((jing_share(adj13.to_numpy(), s, e) > 0).sum()) / 12,
                jingformula_hours_per_yr_isd=float((jing_share(o.to_numpy(), s, e) > 0).sum()) / (len(o) / 8766),
            ))

pd.set_option("display.width", 320); pd.set_option("display.max_columns", 40); pd.set_option("display.max_colwidth", 50)
T = pd.DataFrame(rows_t); C = pd.DataFrame(rows_c); H = pd.DataFrame(rows_h); K = pd.DataFrame(checks)
for name, df in [("temps", T), ("ours", C), ("jing", H), ("check_closed_form", K)]:
    df.to_csv(OUT / f"{name}.csv", index=False)
print(T.round(2).T.to_string())
print(C.round(2).to_string())
print(H.round(2).to_string())
print("closed-form check max |diff| max:", (K.published_max - K.closed_form_max).abs().max(),
      " p996:", (K.published_p996 - K.closed_form_p996).abs().max())
