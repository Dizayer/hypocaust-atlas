"""Robustness of the classes to plant assumptions the main runs hold fixed.

    python papers/paper1_climate_limits/robustness_plant.py [--workers 6]

Some sites have a final class that sits on a threshold for an
assumption the paper did not vary. This script varies each of them, one at a time, around the central
value of configs/canonical_defaults.yaml, and recomputes the classes exactly as summarize_hubs.py does
(the station basis, or raw ERA5-Land where a site has no station, in its P90 warm year, and the observed
check in the observed P90 warm year; the final class is the stricter of the two):

- pad effectiveness 0.70 and 0.90 (central 0.85): B with a wetted pad, with water
  (class B) and with the realistic coolant (class R); and 0.65, the pads Franco et al. (2014)
  tested in a wind tunnel for greenhouse cooling, 0.64 to 0.70. The 0.65 run is reported on its own
  (changes_B_thin, changes_R_thin) and does not enter the robustness marks, which keep the range of
  0.70 to 0.90;
- FWS flow 0.95 and 0.90 of the water design (central 1.0: the pumps keep their volume flow with
  glycol): the realistic coolant at the sites that need glycol, and B with
  35 % propylene glycol everywhere;
- the hot side's share of the CDU's thermal resistance, 0.4 and 0.6 (central 0.5, no source): same cases
  as the flow; and 0.3 and 0.7, a wider range, reported on
  its own (changes_B_cdu_wide, changes_R_cdu_wide) like the thin pad;
- the fan sound law, 60 dB per decade of speed (central 50): the night
  cuts of 5 and 10 dB in the station P90 warm year.

The P90 warm years are those of the central case (chosen on the CDDH of B with water, dry, which none of
these inputs changes), so only those years are simulated again. Every site of the configuration gets
rows, with its in_paper1 flag; claims.py keeps the 30 hubs.

Writes results/robustness_plant.csv (one row per site, variant, case and basis, P90 year) and
results/robustness_plant_classes.csv (one row per site: the final classes B and R of each variant).
"""
from __future__ import annotations

import argparse
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import AdiabaticMode, load_defaults, load_hubs  # noqa: E402
from hypocaust_atlas.module1_classify import classify  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from run_hubs import realistic_fluid, weather_bases  # noqa: E402
from summarize_hubs import ORDER, closest_year, load_bws  # noqa: E402

RES = HERE / "results"
PAD = AdiabaticMode.WETTED_PAD

# variant: (overrides of the chain or pad, sound law in dB per decade or None)
VARIANTS = {
    "central": ({}, None),
    "pad_eps_0.65": ({"eps_ad_max": 0.65}, None),
    "pad_eps_0.70": ({"eps_ad_max": 0.70}, None),
    "pad_eps_0.90": ({"eps_ad_max": 0.90}, None),
    "fws_flow_0.95": ({"fws_flow_frac": 0.95}, None),
    "fws_flow_0.90": ({"fws_flow_frac": 0.90}, None),
    "cdu_share_0.4": ({"cdu_hot_side_share_frac": 0.4}, None),
    "cdu_share_0.6": ({"cdu_hot_side_share_frac": 0.6}, None),
    "cdu_share_0.3": ({"cdu_hot_side_share_frac": 0.3}, None),
    "cdu_share_0.7": ({"cdu_hot_side_share_frac": 0.7}, None),
    "sound_law_60": ({}, 60.0),
}
PAD_ONLY = {"eps_ad_max"}                       # applies to pad cases only
GLYCOL_ONLY = {"fws_flow_frac"}                 # the pumps lose flow with glycol only


def defaults_with_sound_law(db: float):
    d = load_defaults()
    return d.model_copy(update={"fans": d.fans.model_copy(update={"sound_law_db_per_decade": db})})


def year_of(w: pd.DataFrame, y: int) -> pd.DataFrame:
    return w[w.index.year == y]


def one(w: pd.DataFrame, y: int, opt: PlantOptions, mode: str, d=None) -> pd.Series:
    r = simulate(year_of(w, y), opt, d)
    return metrics_by_year(r, mode).loc[y]


def run_site(hub_id: str) -> pd.DataFrame:
    bases = weather_bases(hub_id)
    main_basis = "station" if "station" in bases else "era5land"
    fluid = realistic_fluid(bases[main_basis])
    years = {}
    for basis in (main_basis, "observed"):
        if basis in bases:
            bw = metrics_by_year(simulate(bases[basis], PlantOptions()), "dry")
            years[basis] = closest_year(bw.cddh_kh, 0.9)
    rows = []
    for var, (ov, law) in VARIANTS.items():
        d = defaults_with_sound_law(law) if law else None
        for basis, y in years.items():
            w = bases[basis]
            cases = {}
            if law is not None:          # the sound law changes only the night cuts
                if basis != main_basis:
                    continue
                cases = {"B_water": ("water", False, {}), "B_curfew5": ("water", False, {"curfew_db": 5.0}),
                         "B_curfew10": ("water", False, {"curfew_db": 10.0})}
            else:
                pad_ov = dict(ov)
                dry_ov = {k: v for k, v in ov.items() if k not in PAD_ONLY}
                cases = {"B_water": ("water", False, {"overrides": {k: v for k, v in dry_ov.items() if k not in GLYCOL_ONLY}}),
                         "B_wetted_pad": ("water", True, {"overrides": {k: v for k, v in pad_ov.items() if k not in GLYCOL_ONLY}}),
                         "B_pg35": ("pg35", False, {"overrides": dry_ov}),
                         "B_realistic": (fluid, False, {"overrides": dry_ov if fluid != "water" else {k: v for k, v in dry_ov.items() if k not in GLYCOL_ONLY}}),
                         "B_realistic_pad": (fluid, True, {"overrides": pad_ov if fluid != "water" else {k: v for k, v in pad_ov.items() if k not in GLYCOL_ONLY}})}
            for case, (fl, pad, kw) in cases.items():
                opt = PlantOptions(fws_fluid=fl, adiabatic=PAD if pad else AdiabaticMode.NONE, **kw)
                m = one(w, y, opt, "ad" if pad else "dry", d)
                rows.append({"hub": hub_id, "variant": var, "case": case, "basis": "station" if basis == main_basis else basis,
                             "weather": basis, "year": y, "fluid_realistic": fluid, "aeh_h": m.aeh_h,
                             "ptdf_max_pct": m.ptdf_max_pct, "chp_days": m.chp_days,
                             "water_l_per_mwh_it": m.get("water_l_per_mwh_it", 0.0)})
    return pd.DataFrame(rows)


def classes(df: pd.DataFrame, bws: dict[str, float]) -> pd.DataFrame:
    out = []
    for (hub, var), g in df[df.variant != "sound_law_60"].groupby(["hub", "variant"], sort=False):
        r = {"hub": hub, "variant": var}
        for tag, dry_case, ad_case in (("B", "B_water", "B_wetted_pad"), ("R", "B_realistic", "B_realistic_pad")):
            cl = {}
            for basis, gb in g.groupby("basis"):
                dd = gb[gb.case == dry_case].iloc[0]
                aa = gb[gb.case == ad_case].iloc[0]
                cl[basis] = classify(dd.aeh_h, dd.ptdf_max_pct, aa.aeh_h, aa.ptdf_max_pct, aa.chp_days,
                                     aa.water_l_per_mwh_it, bws.get(hub))
                if basis == "station":
                    r[f"water_{tag}pad_p90_l_per_mwh"] = aa.water_l_per_mwh_it
                    r[f"aeh_{tag}pad_p90_h"] = aa.aeh_h
            r[f"class_{tag}"] = cl["station"]
            r[f"class_{tag}_final"] = max(cl.values(), key=ORDER.get)
        out.append(r)
    return pd.DataFrame(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=6)
    a = ap.parse_args(argv)
    hubs = load_hubs()
    t0 = time.time()
    with ProcessPoolExecutor(a.workers) as ex:
        frames = list(ex.map(run_site, [h.id for h in hubs]))
    df = pd.concat(frames, ignore_index=True)
    df["in_paper1"] = df.hub.map({h.id: h.in_paper1 for h in hubs})
    df.to_csv(RES / "robustness_plant.csv", index=False, float_format="%.4f")
    c = classes(df, load_bws())
    wide = c.pivot(index="hub", columns="variant", values=["class_B_final", "class_R_final"])
    wide.columns = [f"{a_}__{b}" for a_, b in wide.columns]
    wide = wide.reset_index()
    wide["in_paper1"] = wide.hub.map({h.id: h.in_paper1 for h in hubs})
    thin = "pad_eps_0.65"     # outside the marked range (0.70 to 0.90): reported apart, no robustness mark
    cdu_wide = ("cdu_share_0.3", "cdu_share_0.7")   # wider than the marked range: reported apart, no mark
    apart = (thin, *cdu_wide)
    for tag in ("B", "R"):
        cols = [col for col in wide.columns if col.startswith(f"class_{tag}_final__")
                and not col.endswith("__central") and col.split("__")[1] not in apart]
        wide[f"changes_{tag}"] = wide.apply(lambda r: "; ".join(f"{col.split('__')[1]}: {r[col]}" for col in cols
                                                                 if r[col] != r[f"class_{tag}_final__central"]), axis=1)
        tc = f"class_{tag}_final__{thin}"
        wide[f"changes_{tag}_thin"] = wide.apply(lambda r: r[tc] if r[tc] != r[f"class_{tag}_final__central"] else "", axis=1)
        wc = [f"class_{tag}_final__{v}" for v in cdu_wide]
        wide[f"changes_{tag}_cdu_wide"] = wide.apply(lambda r: "; ".join(f"{col.split('__')[1]}: {r[col]}" for col in wc
                                                                         if r[col] != r[f"class_{tag}_final__central"]), axis=1)
    c.to_csv(RES / "robustness_plant_classes_long.csv", index=False, float_format="%.4f")
    wide.to_csv(RES / "robustness_plant_classes.csv", index=False)
    with pd.option_context("display.width", 220, "display.max_columns", 40, "display.max_colwidth", 80):
        print(wide[["hub", "in_paper1", "class_B_final__central", "changes_B", "changes_B_thin", "class_R_final__central",
                    "changes_R", "changes_R_thin", "changes_B_cdu_wide", "changes_R_cdu_wide"]].to_string())
    print(f"done {time.time() - t0:.0f} s, {len(df)} rows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
