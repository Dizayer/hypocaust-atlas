"""Tables 1 to 4 of the Phase 1 manuscript, as Markdown (pandoc pipe tables), from the result files.

    python papers/paper1_climate_limits/tables.py

Writes results/tables/table1.md to table4.md, which the manuscript's build script (build.py) fills into
the {{table1}} to {{table4}} placeholders (the tables are results; Table 5, the climate model runs and
their citations, is part of the manuscript's text). Run claims.py first (Table 1 reads the model ceilings from
results/claims.json).

Table 2 lists the 30 data center hubs, then the four heat-reuse sites of Phase 3 apart.
Its class carries a mark where a robustness variant changes the final class
(robustness_plant.py, robustness_stations.py, robustness_isd_filter.py). Table 4 sets the dry-only deficit
beside the load of a series trim chiller.
"""
from __future__ import annotations

import json
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import pandas as pd
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent / "figures"))
from names import display_name  # noqa: E402  one map of display names for every figure and table

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
RES = HERE / "results"
OUT = RES / "tables"
MINUS = "−"


def num(x, nd=0) -> str:
    """The rule of claims.py for every printed number: half away from zero on the decimal value, rounded once
    (Python's format rounds half to even on the binary value)."""
    if pd.isna(x):
        return "–"
    r = float(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))
    t = f"{r:,.{nd}f}"
    if r == 0:
        t = t.lstrip("-")
    return t.replace("-", MINUS)


HOURS_2016_2024 = len(pd.date_range("2016-01-01", "2025-01-01", freq="h", inclusive="left"))  # 78,912: three leap years
HOURS_8766 = 9 * 8766  # the divisor of isd_stations.build and station_check.csv (8,766 hours a year)


def cov_full(hub: str) -> float:
    """Share of the 78,912 hours of 2016-2024 with a dry-bulb report at the hub's station, at full precision.
    station_check.csv keeps the selection formula of isd_stations.build, rows / (9 x 8,766), to 3 decimals; with that
    divisor Columbus came out above 100 %."""
    s = pd.read_parquet(ROOT / "data" / "processed" / "isd" / f"{hub}.parquet")
    return float(((s.index.year >= 2016) & (s.index.year <= 2024)).sum() / HOURS_2016_2024)


def table1() -> str:
    d = yaml.safe_load((ROOT / "configs" / "canonical_defaults.yaml").read_text(encoding="utf-8"))
    c = json.loads((RES / "claims.json").read_text(encoding="utf-8"))
    t_lim = d["rack"]["t_tcs_max_c"] - d["rack"]["dT_ctrl_k"]
    rows = [("CDU approach at design (°C)", "cdu_approach_des_k", 1),
            ("Dry-cooler approach at design (°C)", "dc_approach_des_k", 1),
            ("Recirculation at design (°C)", "recirc_des_k", 1),
            ("Air temperature rise at design (°C)", "dT_air_des_k", 0),
            ("Facility-loop temperature rise (°C)", "dT_fws_des_k", 0),
            ("Liquid share of the IT heat, $\\phi_{liq}$", "phi_liq", 2)]
    arch = (("A", "A_compact"), ("B", "B_baseline"), ("C", "C_oversized"))
    out = ["| | A, compact | B, baseline | C, oversized |", "|:--------------------------------------------|-----------:|-----------:|-----------:|"]
    for label, key, nd in rows:
        out.append(f"| {label} | " + " | ".join(num(d["archetypes"][a][key], nd) for _, a in arch) + " |")
    nominal = [t_lim - sum(d["archetypes"][a][k] for k in ("cdu_approach_des_k", "dc_approach_des_k", "recirc_des_k"))
               for _, a in arch]
    out.append("| Nominal ceiling, $T_{lim}$ minus the three approaches (°C) | " + " | ".join(num(x, 1) for x in nominal) + " |")
    for label, suf in (("Model ceiling, sea level, water (°C)", "0"), ("Model ceiling, 1,850 m, water (°C)", "1850"),
                       ("Model ceiling, sea level, 35 % propylene glycol (°C)", "pg35"),
                       ("Model ceiling, sea level, 35 % ethylene glycol (°C)", "eg35")):
        out.append(f"| {label} | " + " | ".join(c[f"ceiling_{a}_{suf}"]["text"] for a, _ in arch) + " |")
    out.append("")
    out.append(f"Table: The three design archetypes. $T_{{lim}}$ = {num(t_lim, 1)} °C. Model ceilings in dry air, "
               "fans at full speed, standard-atmosphere pressure. The source or reason for each value is in the "
               "configuration file published with the code.")
    return "\n".join(out) + "\n"


def water(x) -> str:
    """Pad water in L/MWh: two decimals below 1, so that 0 means no water."""
    if pd.isna(x):
        return "–"
    return "0" if x == 0 else num(x, 2) if x < 1 else num(x)


def _realistic_changes(paper1: set[str]) -> list[str]:
    """Display names of the hubs whose final class with the realistic coolant changes under a plant variant."""
    f = RES / "robustness_plant_classes.csv"
    if not f.exists():
        return []
    c = pd.read_csv(f).fillna("")
    s = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    out = []
    for _, r in c.iterrows():
        if r.hub in paper1:
            assert not r.changes_R_cdu_wide, f"{r.hub}: the caption says no CDU split moves a hub's class, got {r.changes_R_cdu_wide}"
        if r.changes_R and r.hub in paper1:
            assert all(p.startswith("pad_eps_0.70") for p in r.changes_R.split("; ")), \
                f"{r.hub}: the caption says only a pad of 0.70 moves the class with the realistic coolant, got {r.changes_R}"
            out.append(display_name(s.loc[r.hub, "name"]))
    return out


def _and(xs: list[str]) -> str:
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


def _marks() -> dict[str, str]:
    """Robustness marks of the final class of B with water: * a plant variant changes it (pad
    effectiveness 0.70 or 0.90; the CDU split and the FWS flow act only when the loop holds glycol, so they
    cannot move this class), † a station variant changes it (another station, fit years, report
    stream, rounding of the reports), ‡ a change of the quality filter on the ISD reports changes it."""
    out: dict[str, str] = {}
    f = RES / "robustness_plant_classes.csv"
    if f.exists():
        c = pd.read_csv(f).fillna("")
        for _, r in c.iterrows():
            if r.changes_B:
                assert all(p.startswith("pad_eps") for p in r.changes_B.split("; ")), \
                    f"{r.hub}: the * mark of B with water should come from the pad only, got {r.changes_B}"
                out[r.hub] = out.get(r.hub, "") + "*"
    f = RES / "robustness_stations.csv"
    if f.exists():
        st = pd.read_csv(f)
        if {"hub", "variant", "class_B_final"} <= set(st.columns):
            for hub, g in st.groupby("hub"):
                base = g[g.variant == "baseline"].class_B_final
                if len(base) and (g.class_B_final.dropna() != base.iloc[0]).any():
                    out[hub] = out.get(hub, "") + "†"
    # ‡ the quality filter on the ISD reports (robustness_isd_filter.py)
    f = RES / "robustness_isd_filter.csv"
    if f.exists():
        q = pd.read_csv(f)
        if {"hub", "variant", "class_B_final"} <= set(q.columns):
            for hub, g in q.groupby("hub"):
                base = g[g.variant == "baseline"].class_B_final
                if len(base) and (g.class_B_final.dropna() != base.iloc[0]).any():
                    out[hub] = out.get(hub, "") + "‡"
    return out


def table2() -> str:
    s = pd.read_csv(RES / "hub_summary.csv")
    s = pd.concat([s[s.in_paper1], s[~s.in_paper1]], ignore_index=True)
    marks = _marks()
    st = pd.read_csv(RES / "station_check.csv").set_index("hub")
    m = pd.read_parquet(RES / "hub_year_metrics.parquet")
    aq = pd.read_csv(ROOT / "data" / "processed" / "aqueduct" / "hub_bws.csv").set_index("hub")
    arid = set(aq.index[aq.bws_raw.isna() & (aq.bws_cat == 4)])
    ob = m[(m.basis == "observed") & (m.case == "B_water") & (m["mode"] == "dry")].groupby("hub").ptdf_max_pct.max()
    padw = m[(m.case == "B_wetted_pad") & (m["mode"] == "ad")]
    out = ["| Site | Lat., lon. | Station: km, share of hours | P90 year | AEH (h) | PTDF obs. max (%) | Pad water (L/MWh) | BWS | Class |",
           "|:---------------|:-------------|:---------------------------|-----:|-----:|------:|-------:|------:|:-----|"]
    first_hr = True
    for _, r in s.iterrows():
        if not r.in_paper1 and first_hr:
            out.append("| *Heat-reuse sites (Phase 3), not in the statistics* | | | | | | | | |")
            first_hr = False
        name = display_name(r["name"])
        if r.hub in st.index and pd.notna(st.loc[r.hub, "coverage"]):
            x = st.loc[r.hub]
            # the ISD list spells Leesburg "LESSBURG"; since Ashburn uses Dulles, no
            # station of the table carries it, and the caption no longer mentions the correction
            assert "LESSBURG" not in str(x.station_name).upper(), "a station named LESSBURG is back in Table 2: restore the caption's note"
            cov = cov_full(r.hub)   # full precision, rounded once
            assert abs(cov * HOURS_2016_2024 / HOURS_8766 - x.coverage) < 5e-4, f"{r.hub}: the share of hours of the ISD file differs from station_check.csv"
            sta = f"{str(x.station_name).title()}:{num(x.dist_km, 1)}, {num(100 * cov, 0)} %"
        else:
            sta = "none (ERA5-Land)"
        bws_full = aq.loc[r.hub, "bws_raw"] if r.hub in aq.index else float("nan")   # full precision (hub_summary keeps 3 decimals)
        if pd.notna(r.bws_ratio) and pd.notna(bws_full):
            assert abs(bws_full - r.bws_ratio) < 5e-4, f"{r.hub}: hub_summary bws_ratio differs from Aqueduct"
        bws = "flag" if r.hub in arid else "–" if pd.isna(r.bws_ratio) else (">1" if r.bws_ratio > 1 else num(bws_full, 2))
        # pad water of the P90 year at full precision from the yearly metrics (hub_summary keeps 3 decimals)
        pw = padw[(padw.hub == r.hub) & (padw.basis == r.basis) & (padw.year == int(r.p90_year))].water_l_per_mwh_it
        assert len(pw) == 1 and abs(pw.iloc[0] - r.water_Bpad_p90_l_per_mwh) < 5e-4, f"{r.hub}: pad water of the P90 year differs from hub_summary"
        out.append(f"| {name} | {num(r.lat, 2)}, {num(r.lon, 2)} | {sta} | {"–" if r.cddh_B_p90_kh == 0 else int(r.p90_year)} | {num(r.aeh_B_p90_h)} | "
                   f"{num(ob.get(r.hub))} | {water(pw.iloc[0])} | {bws} | {r.class_B_final}{marks.get(r.hub, '')} |")
    out.append("")
    n1 = int(s.in_paper1.sum())
    real = _realistic_changes(set(s.hub[s.in_paper1]))
    chi = pd.read_csv(RES / "robustness_plant_classes.csv", dtype=str, keep_default_na=False).set_index("hub").loc["chicago"]
    chi_moves = dict(p.split(": ") for p in chi.changes_R.split("; "))
    assert chi_moves == {"cdu_share_0.4": "III-A", "fws_flow_0.90": "III-A", "pad_eps_0.70": "III-A"} \
        and chi.changes_R_cdu_wide == "cdu_share_0.3: III-A" and chi.changes_R_thin == "III-A", \
        f"the caption says Chicago moves to III-A with a pad of 0.70 or 0.65, 10 % less glycol flow or a CDU share of 0.4 or 0.3, got {chi.changes_R} / {chi.changes_R_cdu_wide} / {chi.changes_R_thin}"
    real_txt = (f" At the 30 hubs, with the realistic coolant (Section 6.3), a pad effectiveness of 0.70 also changes the final "
                f"class at {_and(real)}, and the CDU splits and the lower glycol pump flows change none; Chicago, a "
                f"heat-reuse site, moves to III-A with a pad of 0.70 or 0.65, 10 % less glycol flow or a CDU rack-side share of "
                f"0.4 or 0.3 (Section 6.9)."
                if real else "")
    dagger = any("†" in v for v in marks.values())
    st_ = pd.read_csv(RES / "robustness_stations.csv")
    st_r = st_[st_.in_paper1.astype(bool)] if "in_paper1" in st_ else st_
    r_moves = any((g.class_R_final.dropna() != g[g.variant == "baseline"].class_R_final.iloc[0]).any()
                  for _, g in st_r.groupby("hub"))
    assert not r_moves, "the caption says no weather variant changes a final class with the realistic coolant either"
    station_mark = ("Mark †: its class with water changes with another nearby station, other fit years, one report stream or another treatment of "
                    "whole-degree reports (Section 6.9)." if dagger else
                    "No final class of B, with water or with the realistic coolant, changes with another nearby station, other fit years, "
                    "one report stream or another treatment of whole-degree reports (Section 6.9).")
    # ‡ keep the filter, mark the class that rests on it
    qhubs = sorted(h for h, v in marks.items() if "‡" in v)
    assert qhubs in ([], ["dubai"]), f"the caption's ‡ sentence is written for Dubai alone, got {qhubs}"
    filter_mark = ("Mark ‡: its class changes to III-A when the reports coded as suspect by the ISD are kept, and one dew point "
                   "decides it (Section 6.9)." if qhubs else
                   "No final class changes when the reports coded as suspect by the ISD are kept (Section 6.9).")
    out.append(f"Table: The {n1} data center hubs, and below them the four sites chosen for heat reuse, which the "
               "statistics over the hubs leave out. Archetype B with water and no pre-cooling, station basis, P90 warm year, except PTDF obs. max "
               "(largest peak deficit on the observed basis of Section 3.3, the station's own hours with the missing ones taken "
               "from the station basis, over the years of 2016 to 2024 when the station "
               "reports at least 90 % of the hours, from 2019 at Singapore; \"–\": no such year), the pad water (B with water and the wetted "
               "pad, same basis and year) and the class (stricter of the station and "
               "observed classes, Section 4.3). AEH: hours above the ceiling without pre-cooling in the year; PTDF: peak thermal deficit, in % of "
               "the design liquid heat (Section 4.1); station and observed bases: Section 3.3. Pad water: water withdrawn by the "
               "wetted pad (effectiveness 0.85, Sections 2.5 and 4.1) in the P90 warm year, in L per MWh of IT "
               "energy, with two decimals below 1. Station names from the list of NOAA's Integrated Surface Database (ISD); "
               "share of hours over 2016 to 2024. Hyderabad's station is "
               "Begumpet, the former airport, not the Rajiv Gandhi International station tested in Section 6.9. "
               "Olkaria has no usable station and uses raw ERA5-Land. "
               "P90 year \"–\": no deficit in the P90 year, so the year is only a tie-break (Section 4.2). "
               "BWS: Aqueduct 4.0 baseline water stress as a ratio; \"flag\": Aqueduct stores the flag 9999 instead of a "
               "ratio and places the basin in its highest category (counted as 100 % in the classes); \">1\": annual "
               "ratio of demand to renewable supply above 1. Mark *: the final class of B with water changes when "
               "one plant assumption is varied (pad effectiveness 0.70 or 0.90; the CDU split and the glycol pump flow act "
               "only when the loop holds glycol, so they cannot move this class; a pad of 0.65 and a CDU split of 0.3 or 0.7 are "
               "reported separately in Section 6.9)." + real_txt
               + " " + station_mark + " " + filter_mark)
    return "\n".join(out) + "\n"


def table4() -> str:
    """Deficit of the dry cooler alone and series trim chiller, P90 warm year, station basis, the 30 hubs."""
    s = pd.read_csv(RES / "hub_summary.csv")
    s = s[s.in_paper1]
    m = pd.read_parquet(RES / "hub_year_metrics.parquet")
    m = m[(m["mode"] == "dry") & m.hub.isin(s.hub)]
    st = m.merge(s[["hub", "basis", "p90_year"]], on=["hub", "basis"])
    st = st[st.year == st.p90_year]
    rows = [("A, water", "A_water"), ("B, water", "B_water"), ("C, water", "C_water"), ("B, 35 % propylene glycol", "B_pg35")]
    out = ["| Plant and coolant | Hubs short | PTDF, dry cooler alone (%) | Trim-chiller peak (%) | $E_{def}$, dry cooler alone | Trim-chiller energy |",
           "|:-------------------------|-----:|------------:|------------:|------------:|------------:|"]
    for label, case in rows:
        g = st[(st.case == case) & (st.aeh_h > 0)]
        assert len(st[st.case == case]) == len(s), case
        def mm(col, nd):
            return f"{num(g[col].median(), nd)} ({num(g[col].max(), nd)})"
        out.append(f"| {label} | {len(g)} | {mm('ptdf_max_pct', 0)} | {mm('ptdf_trim_pct', 0)} | "
                   f"{mm('e_def_mwh_per_mw', 1)} | {mm('e_trim_mwh_per_mw', 1)} |")
    out.append("")
    out.append("Table: What the dry cooler alone leaves, and what a trim chiller in series after it would carry, in the "
               "P90 warm year of each hub (station basis): median over the hubs where the dry cooler falls short, and in "
               "parentheses the largest. PTDF and the trim-chiller peak in % of the design liquid heat; energies in MWh of heat "
               "per MW of IT in the year. The trim chiller holds the facility supply at full load and leaves the dry cooler "
               "a warmer inlet (Section 4.1).")
    return "\n".join(out) + "\n"


def table3() -> str:
    t = pd.read_csv(RES / "sobol_inputs.csv")
    label = {"cdu_approach_des_k": "CDU approach (°C)", "dc_approach_des_k": "Dry-cooler approach (°C)",
             "recirc_des_k": "Recirculation (°C)", "dT_air_des_k": "Air temperature rise (°C)",
             "dc_beta_air_frac": "Air-side share of the coil resistance", "dc_m_air": "Air-side exponent $m$",
             "dc_tube_v_m_s": "Tube velocity (m/s)", "pg_mass_frac": "Propylene glycol (mass fraction)",
             "curfew_db": "Night fan-sound cut (dB)", "site_offset_k": "Site offset above the weather (°C)",
             "dT_ctrl_k": "Control margin (°C)"}
    # the basis of each range, with its source;
    # the bounds themselves are read from sobol_inputs.csv, which sensitivity.py writes
    basis = {"cdu_approach_des_k": "OCP rating point 5 °C [@Wondimu2024]; \"state of the art\" 2 to 4 °C in one maker's white paper [@TorresArango2025]",
             "dc_approach_des_k": "Archetypes 4.5 to 8 °C; catalog rating point 10 °C [@Euroventnd; @ThermoKey2026]; one selection, 10 °C [@Kelvion2023]",
             "recirc_des_k": "Assumed here, 0.5 to 1.5 °C; one crosswind field test, 2.8 to 3.9 °C [@Gunter1971]",
             "dT_air_des_k": "Range of the archetypes (assumption)",
             "dc_beta_air_frac": "Air side dominant; no source for the share (assumption)",
             "dc_m_air": "Assumed here, 0.62; 0.52 to 0.59 for wavy-louvered fins, our derivation from [@Wang1998] as given in [@ACHPnd]",
             "dc_tube_v_m_s": "Usual coil-tube velocities (assumption)",
             "pg_mass_frac": "From water to 40 % propylene glycol",
             "curfew_db": "From no cut to the stronger of the two night cases",
             "site_offset_k": "Local siting or urban offset above the station-basis weather (assumption)",
             "dT_ctrl_k": "Margin below 45 °C (assumption)"}
    out = ["| Input | Low | High | Basis of the range |", "|:----------------------------|-----:|-----:|:---------------------------------------------|"]
    for _, r in t.iterrows():
        out.append(f"| {label[r['name']]} | {r.low:g} | {r.high:g} | {basis[r['name']]} |")
    out.append("")
    out.append("Table: Inputs of the sensitivity analysis, each sampled uniformly between its bounds.")
    return "\n".join(out) + "\n"


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    for i, f in enumerate((table1, table2, table3, table4), 1):
        text = f()
        low = text.lower()
        assert not any(w in low for w in ("design brief", "blueprint", "audit", "playbook")), \
            f"table {i} holds an internal label"
        (OUT / f"table{i}.md").write_text(text, encoding="utf-8")
        print("written", OUT / f"table{i}.md")
    return 0


if __name__ == "__main__":
    sys.exit(main())
