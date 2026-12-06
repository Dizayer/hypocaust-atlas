"""Per-hub summary and topology class (Table 2 of Paper 1) from results/hub_year_metrics.parquet.

    python papers/paper1_climate_limits/summarize_hubs.py [--metrics path]

Which basis gives which number:
- energy-like metrics (AEH, CDDH, E_def, water): the station basis, 2000-2025 (raw ERA5-Land where the
  hub has no usable ISD station). Reported for the median year and for the P90 warm year;
- peak metrics (PTDF, the hottest hour): the observed basis, 2016-2024 (the station's own hours), as
  the largest value over its years; the station basis smooths the hottest hours (tail_check.py);
- the class (module1_classify) on the P90 warm year of the station basis, chosen on
  the CDDH of B with water, dry. Dry metrics from B_water dry, adiabatic metrics and water from
  B_wetted_pad. A second class with archetype C (C_water, C_wetted_pad) shows how much a larger dry
  cooler moves a site. A third, "observed check", classes B on the observed basis's P90 year.
- the final class (class_B_final) is the stricter of the station class and the observed check (order
  I < II-A < II (BWS unknown) < II-B < III-A < III-B). Reason: no quantile mapping reproduces the hours
  when the air is both hot and humid, which set the pad's limit (humidity_check.py: at Dubai, about
  7 pad-exceedance hours a year at the station against about 0 on any mapped series). Hubs with no
  observed basis keep the station class.
- water reason: a II-B site is flagged by volume (pad water above 150 L/MWh_IT) and/or by basin stress
  (Aqueduct BWS at or above 40 %); both are reported.
- the realistic coolant (B_realistic: water where the site never freezes, 35 % propylene glycol
  otherwise) lowers the ceiling, so the pad must do more. When the metrics of B_realistic_pad exist
  (run_hubs.py --cases B_realistic_pad,C_realistic_pad, read from results/hub_year_metrics_*realistic_pad*.parquet),
  a fourth class (class_R, its observed check and class_R_final) uses B_realistic dry and
  B_realistic_pad on the same P90 year.
- the median and P90 years are chosen on CDDH, so the AEH of the P90 year could be below that of the
  median year: AEH and CDDH do not rank years in the same order (no hub of the 30 is in that case;
  claims.py checks it).

Water stress (BWS) is read from data/processed/aqueduct/hub_bws.csv (WRI Aqueduct 4.0 baseline, as a
ratio) when that file exists; otherwise every hub gets "BWS unknown" where it matters.

Scope: every site of configs/benchmark_hubs.yaml gets a row, with its in_paper1 flag; statistics over
sites use the 30 hubs with in_paper1 true (claims.py).

Trim chiller: ptdf_trim_B_p90_pct and etrim_B_p90_mwh_per_mw are the
peak and energy of a series trim chiller that holds the facility supply at full load (metrics.py), for
B with water in the P90 warm year; the dry-only PTDF and E_def stay beside them.

Writes results/hub_summary.csv (one row per hub) and results/hub_classes_long.csv.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import load_hubs  # noqa: E402
from hypocaust_atlas.core_physics import psychrometrics as psy  # noqa: E402
from hypocaust_atlas.module1_classify import classify  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import design_year  # noqa: E402
from run_hubs import weather_bases  # noqa: E402

RES = HERE / "results"
BWS_FILE = ROOT / "data" / "processed" / "aqueduct" / "hub_bws.csv"


def pick(m: pd.DataFrame, hub: str, case: str, mode: str, basis: str) -> pd.DataFrame:
    s = m[(m.hub == hub) & (m.case == case) & (m["mode"] == mode) & (m.basis == basis)]
    return s.set_index("year").sort_index()


TIE = "warmer"   # set by --tie; "cooler" only for the sensitivity of the results to the tie rule


def closest_year(by_year: pd.Series, q: float) -> int:
    """metrics.design_year on a series (same tie rule everywhere: the warmer year, then the earliest)."""
    return design_year(by_year.rename("v").to_frame(), q, "v", tie=TIE)


def wb_peak(w: pd.DataFrame) -> tuple[float, float]:
    """Highest hourly wet bulb (degC) and its 99.9th percentile, outdoor air, no urban offset."""
    wr = psy.humidity_ratio_from_dewpoint(w["t_dp_c"].to_numpy(), w["p_baro_pa"].to_numpy())
    wb = psy.wet_bulb_c(w["t_amb_c"].to_numpy(), wr, w["p_baro_pa"].to_numpy())
    return float(np.nanmax(wb)), float(np.nanquantile(wb, 0.999))


def load_bws() -> dict[str, float]:
    if not BWS_FILE.exists():
        return {}
    b = pd.read_csv(BWS_FILE)
    # bws_raw is empty where Aqueduct stores its arid flag (9999: Riyadh, Dubai); the category is then
    # used: category 4 ("Extremely High (>80%)") counts as at least 0.40, the class threshold.
    out = {}
    for _, r in b.iterrows():
        if pd.notna(r["bws_raw"]):
            out[r["hub"]] = float(r["bws_raw"])
        elif r["bws_cat"] >= 3:
            out[r["hub"]] = 1.0 if r["bws_cat"] == 4 else 0.40
    return out


ORDER = {"I": 0, "II-A": 1, "II (BWS unknown)": 2, "II-B": 3, "III-A": 4, "III-B": 5}


def class_for(m, hub, basis, year, dry_case, ad_case, bws):
    d = pick(m, hub, dry_case, "dry", basis).loc[year]
    a = pick(m, hub, ad_case, "ad", basis).loc[year]
    return classify(d.aeh_h, d.ptdf_max_pct, a.aeh_h, a.ptdf_max_pct, a.chp_days, a.water_l_per_mwh_it, bws), d, a


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--metrics", default=str(RES / "hub_year_metrics.parquet"))
    ap.add_argument("--tie", choices=["warmer", "cooler"], default="warmer",
                    help="tie rule for the warm years; 'cooler' writes hub_summary_tie_cooler.csv only")
    a = ap.parse_args(argv)
    global TIE
    TIE = a.tie
    m = pd.read_parquet(a.metrics)
    extra = sorted(RES.glob("hub_year_metrics_*realistic_pad*.parquet"))
    if extra:
        # the main run holds the realistic-pad cases too: add only the cases it lacks
        add = [x[~x.case.isin(set(m.case))] for x in (pd.read_parquet(f) for f in extra)]
        m = pd.concat([m] + add, ignore_index=True)
    dup = m.duplicated(["hub", "basis", "case", "mode", "year"])
    if dup.any():
        raise ValueError(f"{dup.sum()} duplicate rows of hub, basis, case, mode and year")
    has_r = "B_realistic_pad" in set(m.case)
    bws_map = load_bws()
    rows, long = [], []
    for hub in load_hubs():
        if hub.id not in set(m.hub):
            continue
        bases = set(m[m.hub == hub.id].basis)
        basis = "station" if "station" in bases else "era5land"
        bw = pick(m, hub.id, "B_water", "dry", basis)
        y50, y90 = closest_year(bw.cddh_kh, 0.5), closest_year(bw.cddh_kh, 0.9)
        bws = bws_map.get(hub.id)
        wx = weather_bases(hub.id)
        wb_max, wb_999 = wb_peak(wx[basis])
        cls_b, d90, a90 = class_for(m, hub.id, basis, y90, "B_water", "B_wetted_pad", bws)
        cls_c, _, _ = class_for(m, hub.id, basis, y90, "C_water", "C_wetted_pad", bws)
        row = {"hub": hub.id, "in_paper1": hub.in_paper1, "name": hub.name, "region": hub.region, "lat": hub.lat, "lon": hub.lon,
               "basis": basis, "years": f"{bw.index.min()}-{bw.index.max()}", "median_year": y50, "p90_year": y90,
               "aeh_B_median_h": bw.loc[y50, "aeh_h"], "aeh_B_p90_h": bw.loc[y90, "aeh_h"],
               "aeh_B_max_h": bw.aeh_h.max(), "cddh_B_p90_kh": bw.loc[y90, "cddh_kh"],
               "edef_B_p90_mwh_per_mw": bw.loc[y90, "e_def_mwh_per_mw"],
               "ptdf_trim_B_p90_pct": bw.loc[y90, "ptdf_trim_pct"],
               "etrim_B_p90_mwh_per_mw": bw.loc[y90, "e_trim_mwh_per_mw"],
               "aeh_A_p90_h": pick(m, hub.id, "A_water", "dry", basis).loc[y90, "aeh_h"],
               "aeh_C_p90_h": pick(m, hub.id, "C_water", "dry", basis).loc[y90, "aeh_h"],
               "aeh_Bpad_p90_h": a90.aeh_h, "chp_Bpad_p90_days": a90.chp_days,
               "water_Bpad_p90_l_per_mwh": a90.water_l_per_mwh_it, "ptdf_B_p90_pct": d90.ptdf_max_pct,
               "t_wb_max_c": wb_max, "t_wb_p999_c": wb_999,
               "bws_ratio": np.nan if bws is None else bws, "class_B": cls_b, "class_C": cls_c}
        if "observed" in bases:
            ob = pick(m, hub.id, "B_water", "dry", "observed")
            oy90 = closest_year(ob.cddh_kh, 0.9)
            cls_obs, _, _ = class_for(m, hub.id, "observed", oy90, "B_water", "B_wetted_pad", bws)
            oa = pick(m, hub.id, "B_wetted_pad", "ad", "observed")
            row.update({"obs_years": f"{ob.index.min()}-{ob.index.max()} ({len(ob)})", "obs_p90_year": oy90,
                        "aeh_Bpad_obs_p90_h": oa.loc[oy90, "aeh_h"], "aeh_Bpad_obs_max_h": oa.aeh_h.max(),
                        "ptdf_Bpad_obs_max_pct": oa.ptdf_max_pct.max(),
                        "t_max_obs_c": ob.t_site_max_c.max(), "ptdf_B_obs_max_pct": ob.ptdf_max_pct.max(),
                        "ptdf_trim_B_obs_max_pct": ob.ptdf_trim_pct.max(),
                        "aeh_B_obs_max_h": ob.aeh_h.max(), "class_B_observed_check": cls_obs,
                        "t_wb_max_obs_c": wb_peak(wx["observed"])[0]})
        obs_cls = row.get("class_B_observed_check")
        row["class_B_final"] = (max(cls_b, obs_cls, key=ORDER.get) if isinstance(obs_cls, str) else cls_b)
        if has_r:
            cls_r, dr, ar = class_for(m, hub.id, basis, y90, "B_realistic", "B_realistic_pad", bws)
            row.update({"fluid_realistic": pick(m, hub.id, "B_realistic", "dry", basis).realistic_fluid.iloc[0],
                        "aeh_R_p90_h": dr.aeh_h, "ptdf_R_p90_pct": dr.ptdf_max_pct, "aeh_Rpad_p90_h": ar.aeh_h,
                        "ptdf_Rpad_p90_pct": ar.ptdf_max_pct, "water_Rpad_p90_l_per_mwh": ar.water_l_per_mwh_it,
                        "class_R": cls_r})
            cls_r_obs = None
            if "observed" in bases:
                cls_r_obs, _, aro = class_for(m, hub.id, "observed", row["obs_p90_year"], "B_realistic", "B_realistic_pad", bws)
                oar = pick(m, hub.id, "B_realistic_pad", "ad", "observed")
                row.update({"class_R_observed_check": cls_r_obs, "aeh_Rpad_obs_max_h": oar.aeh_h.max(),
                            "ptdf_Rpad_obs_max_pct": oar.ptdf_max_pct.max()})
            row["class_R_final"] = max(cls_r, cls_r_obs, key=ORDER.get) if isinstance(cls_r_obs, str) else cls_r
        row["iib_by_volume"] = bool(a90.water_l_per_mwh_it > 150.0)
        row["iib_by_basin"] = bool(bws is not None and bws >= 0.40)
        rows.append(row)
        for y in bw.index:
            cb, _, _ = class_for(m, hub.id, basis, y, "B_water", "B_wetted_pad", bws)
            long.append({"hub": hub.id, "basis": basis, "year": int(y), "class_B": cb})
    out = pd.DataFrame(rows)
    if TIE == "cooler":
        out.to_csv(RES / "hub_summary_tie_cooler.csv", index=False, float_format="%.3f")
        print("written results/hub_summary_tie_cooler.csv (sensitivity to the tie rule)")
        return 0
    out.to_csv(RES / "hub_summary.csv", index=False, float_format="%.3f")
    lg = pd.DataFrame(long)
    lg.to_csv(RES / "hub_classes_long.csv", index=False)
    with pd.option_context("display.width", 200, "display.max_columns", 30):
        print(out[["hub", "basis", "p90_year", "t_wb_max_c"] + (["t_wb_max_obs_c"] if "t_wb_max_obs_c" in out else []) + [ "aeh_B_median_h", "aeh_B_p90_h", "aeh_Bpad_p90_h",
                   "chp_Bpad_p90_days", "water_Bpad_p90_l_per_mwh", "class_B", "class_C"]
                  + (["class_B_observed_check"] if "class_B_observed_check" in out else [])
                  + ["class_B_final"]].round(1).to_string())
        print("final classes over the 30 hubs:")
        print(out[out.in_paper1].class_B_final.value_counts().to_string())
        print("heat-reuse sites:", out[~out.in_paper1][["hub", "class_B_final"]].to_dict("records"))
        if has_r:
            print(out[["hub", "fluid_realistic", "aeh_R_p90_h", "aeh_Rpad_p90_h", "water_Rpad_p90_l_per_mwh", "class_R",
                       "class_R_observed_check", "class_R_final", "class_B_final"]].round(1).to_string())
        cols = [c for c in ("aeh_Bpad_obs_p90_h", "aeh_Bpad_obs_max_h", "ptdf_Bpad_obs_max_pct") if c in out]
        print(out.loc[out[cols].fillna(0).max(axis=1) > 1e-6, ["hub"] + cols].to_string())
        print("II-B by volume:", int((out.class_B_final.eq("II-B") & out.iib_by_volume).sum()),
              "by basin:", int((out.class_B_final.eq("II-B") & out.iib_by_basin).sum()),
              "basin only:", int((out.class_B_final.eq("II-B") & out.iib_by_basin & ~out.iib_by_volume).sum()))
        share = lg.groupby("hub").class_B.agg(lambda s: s.value_counts(normalize=True).round(2).to_dict())
        print(share.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
