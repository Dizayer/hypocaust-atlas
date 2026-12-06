"""Station robustness of the hub classes of Paper 1: other stations, fit windows, report streams, and
the spread of whole-degree reports.

    python papers/paper1_climate_limits/robustness_stations.py [--workers 5] [--hubs a,b] [--no-windows]

Why this test exists
--------------------
The station basis of a hub is ERA5-Land quantile-mapped, month by month, to one ISD station (run_hubs.py,
weather_bases). Its class (Table 2) can therefore rest on one station, one fit window and one way of
reading that station's reports. The points below ask how much of the class is the station's and how
much is the site's:

- the station pick truncates the candidates to three before it checks coverage, so Johannesburg gets
  Pretoria/Irene (46 % coverage, no observed check) although Lanseria is within 60 km; the baseline
  rule is kept and tested here, with the stations of Johannesburg, Hyderabad, Sydney, Ashburn and
  Frankfurt disclosed;
- Singapore's station basis, fitted on 2016-2024, overcounts the hours above the ceiling. The cause is
  a step in Seletar's record in October 2018 inside that fit window (Seletar's afternoons fall by about
  1 degC against Changi and Paya Lebar), plus whole-degree rounding;
- Singapore's mapping is fitted on 2019 onwards (station_first_year in configs/benchmark_hubs.yaml).

This script runs the plant code with its moist-air heat capacity, pad outlet and pad modulation fix,
spreads the dew point as well as the dry bulb, and classes each variant exactly as summarize_hubs.py
does.

What every row computes
-----------------------
For one weather basis built as in run_hubs.weather_bases (dry bulb and dew point quantile-mapped,
the dew point only when the station has at least 5,000 dew points and kept at or below the dry bulb;
the observed basis from the station's own hours in years with at least 90 % coverage): archetype B
with water, dry (B_water) and with a wetted pad (B_wetted_pad), metrics_by_year, the P90 warm year on
the CDDH of B_water (metrics.design_year, tie "warmer"), the class (module1_classify.classify, water
stress from summarize_hubs.load_bws), the observed check on the observed basis's own P90 year, and the
final class, the stricter of the two (summarize_hubs.ORDER). The classing calls summarize_hubs.pick,
closest_year and class_for on a table of the same shape as hub_year_metrics.parquet, so the rule is
the same code.

The realistic coolant (class R, added because the weather tests had run
for B with water only): B_realistic dry and B_realistic_pad, with the hub's realistic coolant held at
the paper's choice (run_hubs.realistic_fluid on the hub's own weather_bases: water where the site never
freezes, 35 % propylene glycol otherwise), classed as summarize_hubs does: on the same P90 warm year
and observed P90 year as class B (both chosen on the CDDH of B_water), final class the stricter of the
two. fluid_own_rule says which coolant the rule would pick on the variant's own weather (a variant can
move the coldest hour); the class R of every row still uses the paper's coolant. The baseline's class
R must equal class_R_final in results/hub_summary.csv (matches_hub_summary_R).

The variants
------------
1. baseline: the paper's station, through run_hubs.weather_bases itself. The guard column
   builder_check says whether this script's own builder (used by every other variant) gives the same
   arrays, to the last bit, on the station and observed bases; matches_hub_summary compares with
   results/hub_summary.csv as it is when this script runs (only meaningful once run_hubs and
   summarize_hubs have been rerun on the same code).
2. alt_station: another station near the hub, built in memory with isd_stations.build_station, fitted
   on 2016-2024 (no station_first_year: Seletar's step is Seletar's own), no change of elevation:
   Johannesburg, Lanseria; Hyderabad, Rajiv Gandhi International; Sydney, Sydney International;
   Ashburn, Leesburg (the best-scored station, passed over for Washington Dulles; isd_stations.PREFER);
   Frankfurt, Wiesbaden Army Airfield; Singapore, Changi and Paya Lebar.
   station_lapse_to_hub (extra rows, clearly an assumption): the same mapping, then the mapped and the
   observed series shifted from the station's elevation to the hub's (elev_m_blueprint), by 6.5 K/km
   for the dry bulb (standard atmosphere) and 1.8 K/km for the dew point (an unsaturated parcel at
   constant mixing ratio; textbook value), at Irene and Lanseria (Johannesburg, hub above both) and
   at Rajiv Gandhi International (Hyderabad, hub below it). The shift is applied after the mapping, so
   the spread of whole-degree reports sees the reports as they are.
3. fit windows: Singapore with Seletar fitted on 2016-2024, every Seletar year kept (no
   station_first_year), against the default of 2019-2024. fit_2016_2020 and fit_2021_2024: every hub with a
   station fitted on each half of the record (a hub's station_first_year still applies, so Singapore's
   first half is 2019-2020).
4. report streams, at Queretaro, Mumbai and Hyderabad, whose stations mix SYNOP (FM-12, tenths, every
   3 h) and METAR or SPECI (FM-15, FM-16, whole degrees): stream_synop_only and stream_metar_only
   rebuild the station from one stream (same hourly rule as build_station: the report nearest the full
   hour, within 30 minutes). A stream with too few reports for a monthly mapping gets a row with a note.
   A SYNOP-only series covers about a third of the hours, so it has no observed check.
5. notch_whole_types_only, at every station whose reports mix whole degrees and tenths (reporting
   step 1 degC with the whole-degree spread, and fewer than 98 % whole values in the fit window, on
   the dry bulb or the dew point): today every value on x.0 is spread across +-0.5 degC, including the
   tenths reports that happen to land on x.0, which thins the mapped series at whole degrees (the
   "notch"). The variant spreads only the x.0 values of the report types that report whole degrees
   (90 % or more x.0 values in the fit window), on the dry bulb and the dew point. The observed basis
   stays as measured. Guards: the series rebuilt with report types must equal load_station, and this
   script's mapping under the current rule must equal station_adjust and station_adjust_dewpoint
   (builder_check).

Months with fewer than 200 joined hours keep raw ERA5-Land (station_adjust does the same): the columns
t_months_fit and td_months_fit say how many months were mapped, and td_mapped whether the dew point
was mapped at all.

pad_bad_years counts years where the pad shows hours above the ceiling with a zero pad deficit (the
symptom of the modulation artifact, now fixed); it must be 0.

coverage is the share of the fit window's hours with a dry bulb report in the series used;
coverage_2016_2024 is the same share over 2016-2024 for the whole station record (before any
station_first_year trim), or for the one report stream of a stream row.

Writes results/robustness_stations.csv (one row per hub and variant). Uses NOAA ISD hourly files in
data/raw/isd (public; isd_stations.py downloads them, including Sydney International, 94767099999).
Run from PowerShell or cmd: under Git Bash with piped output the process pool died at
start (WinError 6, not diagnosed). 128 rows in 491 to 711 s with 3 workers on the author's PC, beside
other jobs.
"""
from __future__ import annotations

import argparse
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "pipelines"))

import isd_stations as isd  # noqa: E402
import run_hubs as rh  # noqa: E402
import summarize_hubs as sh  # noqa: E402
from hypocaust_atlas.config import AdiabaticMode, load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import metrics_by_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from hypocaust_atlas.module1_climate.validation import (FIT_YEARS, QUANTILES, dequantize,  # noqa: E402
                                                         reporting_resolution)

RES = HERE / "results"
OUT = RES / "robustness_stations.csv"

ALT_STATIONS = {   # hub: alternative ISD stations (USAF + WBAN), from isd-history.csv
    "johannesburg": ["68263599999"],          # LANSERIA
    "hyderabad": ["43128599999"],             # RAJIV GANDHI INTERNATIONAL
    "sydney": ["94767099999"],                # SYDNEY INTL
    "ashburn": ["72405503714"],               # LEESBURG ("LESSBURG" in ISD); the paper's station is Dulles
    "frankfurt": ["10633099999"],             # WIESBADEN AAF
    "singapore": ["48698099999", "48694099999"],   # CHANGI, PAYA LEBAR
}
LAPSE_ROWS = [("johannesburg", None), ("johannesburg", "68263599999"), ("hyderabad", "43128599999")]  # None: the paper's station
LAPSE_T_K_PER_KM = 6.5     # standard atmosphere (assumption for these rows only)
LAPSE_TD_K_PER_KM = 1.8    # dew point of an unsaturated parcel at constant mixing ratio (assumption)
STREAM_HUBS = ["queretaro", "mumbai", "hyderabad"]
STREAMS = {"stream_synop_only": ["FM-12"], "stream_metar_only": ["FM-15", "FM-16"]}
WINDOWS = [(2016, 2020), (2021, 2024)]
WHOLE_TYPE_SHARE = 0.9     # a report type with at least this share of x.0 values reports whole degrees
MIXED_MAX_SHARE = 0.98     # below this share of x.0 values, a whole-degree station also reports tenths
MIN_MONTH = 200            # as in station_adjust
TD_MIN = 5000              # as in run_hubs.weather_bases
HOURS_PER_YEAR = 8766

VARIANT_ORDER = ["baseline", "alt_station", "station_lapse_to_hub", "fit_2016_2024_untrimmed", "fit_2016_2020",
                 "fit_2021_2024", "stream_synop_only", "stream_metar_only", "notch_whole_types_only"]


# ----------------------------------------------------------------------------------------- helpers
def hub_obj(hub_id: str):
    return next(h for h in load_hubs() if h.id == hub_id)


def stations_used() -> pd.DataFrame:
    return pd.read_csv(isd.OUT / "stations_used.csv", dtype={"station": str}).set_index("hub")


def station_meta(station: str) -> dict:
    """Name, latitude, longitude and elevation of an ISD station from isd-history.csv."""
    h = pd.read_csv(isd.RAW / "isd-history.csv", dtype={"USAF": str, "WBAN": str})
    r = h[(h["USAF"] + h["WBAN"]) == station]
    if r.empty:
        return {"name": "", "lat": np.nan, "lon": np.nan, "elev_m": np.nan}
    r = r.iloc[0]
    return {"name": str(r["STATION NAME"]), "lat": float(r["LAT"]), "lon": float(r["LON"]), "elev_m": float(r["ELEV(M)"])}


def rebuild(station: str, types: list[str] | None = None) -> pd.DataFrame:
    """isd_stations.build_station with the report type kept (column rt), optionally from some types only."""
    frames = [pd.read_csv(p, usecols=["DATE", "TMP", "DEW", "REPORT_TYPE"], dtype=str, low_memory=False)
              for y in isd.YEARS if (p := isd.RAW / str(y) / f"{station}.csv").exists()]
    df = pd.concat(frames, ignore_index=True)
    if types:
        df = df[df["REPORT_TYPE"].str.strip().isin(types)]
    t = pd.to_datetime(df["DATE"], utc=True)
    out = pd.DataFrame({"time": t, "t_c": isd._parse_field(df["TMP"]), "td_c": isd._parse_field(df["DEW"]),
                        "rt": df["REPORT_TYPE"].str.strip().to_numpy()})
    out = out.dropna(subset=["t_c"])
    out["hour"] = out["time"].dt.round("h")
    out["offset"] = (out["time"] - out["hour"]).abs()
    out = out[out["offset"] <= pd.Timedelta(minutes=30)].sort_values(["hour", "offset"])
    out = out.drop_duplicates("hour").set_index("hour")[["t_c", "td_c", "rt"]]
    out.index.name = "timestamp_utc"
    return out


def in_years(idx: pd.DatetimeIndex, years) -> np.ndarray:
    return (idx.year >= years[0]) & (idx.year <= years[1])


def coverage(sta: pd.DataFrame, years) -> float:
    """Share of the hours of `years` with a dry bulb report (the formula of isd_stations.build)."""
    return float(in_years(sta.index, years).sum() / ((years[1] - years[0] + 1) * HOURS_PER_YEAR))


def whole_share(x) -> float:
    x = np.asarray(x, dtype=float)
    x = x[np.isfinite(x)]
    return float((np.round(x * 10).astype(np.int64) % 10 == 0).mean()) if len(x) else np.nan


def qmap(era: pd.DataFrame, col: str, s: pd.Series, years, spread: pd.Series | None = None):
    """station_adjust (col t_amb_c) or station_adjust_dewpoint (col t_dp_c) on the station series s.
    spread=None: the current rule. Otherwise a boolean series on s's index: only those reports are spread
    (their x.0 values, when the station's step is whole degrees). Returns the mapped series and the number
    of months mapped."""
    e = era[[col]].copy()
    e.index = e.index.tz_convert("UTC")
    v = s.rename("v").to_frame()
    if v.index.tz is None:
        v.index = v.index.tz_localize("UTC")
    j = e.join(v, how="inner").dropna()
    j = j[in_years(j.index, years)]
    step, whole_only = reporting_resolution(j["v"])
    mask = None
    if spread is not None:
        sp = spread.copy()
        if sp.index.tz is None:
            sp.index = sp.index.tz_localize("UTC")
        mask = sp.reindex(j.index).fillna(False).to_numpy(dtype=bool)
    x0 = era[col].copy()
    adj = x0.copy()
    months = era.index.month
    n_fit = 0
    for m in range(1, 13):
        selj = j.index.month == m
        jm = j[selj]
        if len(jm) < MIN_MONTH:
            continue
        vals = jm["v"].to_numpy()
        if mask is None:
            vs = dequantize(vals, step, whole_only)
        else:
            vs = vals.copy()
            mk = mask[selj]
            vs[mk] = dequantize(vals[mk], step, whole_only)
        qe = np.quantile(jm[col], QUANTILES)
        qs = np.quantile(vs, QUANTILES)
        sel = months == m
        x = x0[sel].to_numpy()
        adj[sel] = x + np.interp(x, qe, qs - qe)
        n_fit += 1
    return adj, n_fit


def bases_for(era: pd.DataFrame, sta: pd.DataFrame, years, spread_t=None, spread_td=None, shift=(0.0, 0.0)):
    """run_hubs.weather_bases for any station series and fit window; spread_* for the notch variant;
    shift (dry bulb, dew point, K) moves the mapped and the observed series (lapse rows)."""
    w2 = era.copy()
    t_adj, nt = qmap(era, "t_amb_c", sta["t_c"], years, spread_t)
    t_new = t_adj.to_numpy() + shift[0]
    td_mapped = bool(sta["td_c"].notna().sum() >= TD_MIN)
    if td_mapped:
        td_adj, ntd = qmap(era, "t_dp_c", sta["td_c"], years, spread_td)
        td_new = td_adj.to_numpy() + shift[1]
    else:
        td_new, ntd = era["t_dp_c"].to_numpy() + shift[1], 0
    w2["t_amb_c"] = t_new
    w2["t_dp_c"] = np.minimum(td_new, t_new)
    out = {"station": w2}
    s_obs = sta
    if shift != (0.0, 0.0):
        s_obs = sta.copy()
        s_obs["t_c"] = s_obs["t_c"] + shift[0]
        s_obs["td_c"] = s_obs["td_c"] + shift[1]
    obs = rh.observed_basis(w2, s_obs)
    if obs is not None:
        out["observed"] = obs
    return out, {"t_months_fit": nt, "td_months_fit": ntd, "td_mapped": td_mapped}


def same_bases(a: dict, b: dict) -> bool:
    for k in ("station", "observed"):
        if (k in a) != (k in b):
            return False
        if k in a:
            x, y = a[k], b[k]
            if not x.index.equals(y.index):
                return False
            for c in ("t_amb_c", "t_dp_c"):
                if not np.array_equal(x[c].to_numpy(), y[c].to_numpy(), equal_nan=True):
                    return False
    return True


_BWS = None


def bws_of(hub_id: str):
    global _BWS
    if _BWS is None:
        _BWS = sh.load_bws()
    return _BWS.get(hub_id)


_FLUID: dict[str, str] = {}


def paper_fluid(hub_id: str) -> str:
    """The hub's realistic coolant as run_hubs.run_hub picks it (on the hub's own weather_bases)."""
    if hub_id not in _FLUID:
        b = rh.weather_bases(hub_id)
        _FLUID[hub_id] = rh.realistic_fluid(b.get("station", b["era5land"]))
    return _FLUID[hub_id]


def evaluate(hub_id: str, bases: dict, fluid: str | None = None) -> dict:
    """B_water dry and B_wetted_pad on the station (or era5land) basis and on the observed basis, classed
    exactly as summarize_hubs.main does; and B_realistic dry and B_realistic_pad with the paper's
    realistic coolant (paper_fluid), classed as summarize_hubs does for class R."""
    fluid = fluid or paper_fluid(hub_id)
    basis = "station" if "station" in bases else "era5land"
    names = [basis] + (["observed"] if "observed" in bases else [])
    frames = []
    for b in names:
        for case, kw, modes in (("B_water", {}, ("dry",)),
                                ("B_wetted_pad", {"adiabatic": AdiabaticMode.WETTED_PAD}, ("ad",)),
                                ("B_realistic", {"fws_fluid": fluid}, ("dry",)),
                                ("B_realistic_pad", {"fws_fluid": fluid, "adiabatic": AdiabaticMode.WETTED_PAD}, ("ad",))):
            r = simulate(bases[b], PlantOptions(**kw))
            for mode in modes:
                mm = metrics_by_year(r, mode).reset_index()
                mm["case"], mm["mode"], mm["basis"], mm["hub"] = case, mode, b, hub_id
                frames.append(mm)
    m = pd.concat(frames, ignore_index=True)
    bws = bws_of(hub_id)
    bw = sh.pick(m, hub_id, "B_water", "dry", basis)
    y50, y90 = sh.closest_year(bw.cddh_kh, 0.5), sh.closest_year(bw.cddh_kh, 0.9)
    cls_b, d90, a90 = sh.class_for(m, hub_id, basis, y90, "B_water", "B_wetted_pad", bws)
    pad = sh.pick(m, hub_id, "B_wetted_pad", "ad", basis)
    bad = int(((pad.aeh_h > 0) & (pad.ptdf_max_pct <= 0)).sum())
    row = {"basis": basis, "years": f"{bw.index.min()}-{bw.index.max()}", "median_year": y50, "p90_year": y90,
           "aeh_B_median_h": bw.loc[y50, "aeh_h"], "aeh_B_p90_h": d90.aeh_h, "aeh_B_max_h": bw.aeh_h.max(),
           "cddh_B_p90_kh": d90.cddh_kh, "ptdf_B_p90_pct": d90.ptdf_max_pct,
           "aeh_Bpad_p90_h": a90.aeh_h, "ptdf_Bpad_p90_pct": a90.ptdf_max_pct, "chp_Bpad_p90_days": a90.chp_days,
           "water_Bpad_p90_l_per_mwh": a90.water_l_per_mwh_it, "bws_ratio": np.nan if bws is None else bws,
           "class_B": cls_b, "_aeh_by_year": bw.aeh_h.to_dict()}
    cls_obs = None
    if "observed" in bases:
        ob = sh.pick(m, hub_id, "B_water", "dry", "observed")
        oy90 = sh.closest_year(ob.cddh_kh, 0.9)
        cls_obs, od, oa = sh.class_for(m, hub_id, "observed", oy90, "B_water", "B_wetted_pad", bws)
        opad = sh.pick(m, hub_id, "B_wetted_pad", "ad", "observed")
        bad += int(((opad.aeh_h > 0) & (opad.ptdf_max_pct <= 0)).sum())
        row.update({"obs_years": f"{ob.index.min()}-{ob.index.max()} ({len(ob)})", "obs_p90_year": oy90,
                    "aeh_B_obs_p90_h": od.aeh_h, "aeh_Bpad_obs_p90_h": oa.aeh_h, "class_B_observed_check": cls_obs})
    row["class_B_final"] = max(cls_b, cls_obs, key=sh.ORDER.get) if isinstance(cls_obs, str) else cls_b
    # class R (summarize_hubs: same P90 year and observed P90 year as class B)
    cls_r, dr, ar = sh.class_for(m, hub_id, basis, y90, "B_realistic", "B_realistic_pad", bws)
    row.update({"fluid_realistic": fluid, "fluid_own_rule": rh.realistic_fluid(bases[basis]),
                "aeh_R_p90_h": dr.aeh_h, "ptdf_R_p90_pct": dr.ptdf_max_pct, "aeh_Rpad_p90_h": ar.aeh_h,
                "water_Rpad_p90_l_per_mwh": ar.water_l_per_mwh_it, "class_R": cls_r})
    cls_r_obs = None
    if "observed" in bases:
        cls_r_obs, dro, aro = sh.class_for(m, hub_id, "observed", row["obs_p90_year"], "B_realistic", "B_realistic_pad", bws)
        rpad = sh.pick(m, hub_id, "B_realistic_pad", "ad", "observed")
        bad += int(((rpad.aeh_h > 0) & (rpad.ptdf_max_pct <= 0)).sum())
        row.update({"aeh_R_obs_p90_h": dro.aeh_h, "aeh_Rpad_obs_p90_h": aro.aeh_h, "class_R_observed_check": cls_r_obs})
    row["class_R_final"] = max(cls_r, cls_r_obs, key=sh.ORDER.get) if isinstance(cls_r_obs, str) else cls_r
    rpad_s = sh.pick(m, hub_id, "B_realistic_pad", "ad", basis)
    bad += int(((rpad_s.aeh_h > 0) & (rpad_s.ptdf_max_pct <= 0)).sum())
    row["pad_bad_years"] = bad
    row["_m"] = m
    return row


def describe(info: dict, bases: dict) -> str:
    s = f"t mapped in {info['t_months_fit']}/12 months; "
    s += (f"td mapped in {info['td_months_fit']}/12 months" if info["td_mapped"]
          else f"td not mapped (fewer than {TD_MIN} dew points): ERA5-Land dew point")
    s += "; observed check: " + (bases["observed"].index.year.unique().size.__str__() + " years"
                                 if "observed" in bases else "none (no year with 90 % coverage)")
    return s


def paper_record(hub_id: str) -> pd.DataFrame:
    """The paper station's whole record (data/processed/isd/<hub>.parquet, before any station_first_year trim)."""
    return pd.read_parquet(rh.ISD / f"{hub_id}.parquet")


def station_cols(hub_id: str, station: str, sta_full: pd.DataFrame, years, meta: dict | None = None,
                 record: pd.DataFrame | None = None) -> dict:
    """record: the whole station record for coverage_2016_2024 (default: sta_full)."""
    h = hub_obj(hub_id)
    record = sta_full if record is None else record
    used = stations_used()
    if meta is None:
        if hub_id in used.index and used.loc[hub_id, "station"] == station:
            u = used.loc[hub_id]
            meta = {"name": u["name"], "lat": u["lat"], "lon": u["lon"], "elev_m": u["elev_m"]}
        else:
            meta = station_meta(station)
    dist = float(isd.haversine_km(h.lat, h.lon, meta["lat"], meta["lon"])) if np.isfinite(meta["lat"]) else np.nan
    return {"station_id": station, "station_name": meta["name"], "station_elev_m": meta["elev_m"],
            "hub_elev_m": h.elev_m_blueprint, "dist_km": round(dist, 1),
            "coverage": round(coverage(sta_full, years), 3), "coverage_2016_2024": round(coverage(record, FIT_YEARS), 3),
            "fit_years": f"{years[0]}-{years[1]}"}


# ------------------------------------------------------------------------------------------ tasks
def task_baseline(hub_id: str, _arg):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    bases = rh.weather_bases(hub_id)
    sta = rh.load_station(hub_id)
    if sta is None:
        row = evaluate(hub_id, {"era5land": bases["era5land"]})
        row.update({"station_id": "", "station_name": "", "fit_years": "", "builder_check": "no station",
                    "note": "no usable ISD station: raw ERA5-Land, no observed check"})
        return row
    yrs = rh.station_years(hub_id)
    mine, info = bases_for(era, sta, yrs)
    ok = same_bases({k: v for k, v in bases.items() if k != "era5land"}, mine)
    row = evaluate(hub_id, bases)
    if not ok:     # report what this script's own builder would give, so a mismatch is visible
        alt = evaluate(hub_id, mine)
        row["builder_check"] = (f"DIFFERENT: own builder gives P90 {alt['p90_year']}, AEH {alt['aeh_B_p90_h']:.0f} h, "
                                f"class {alt['class_B_final']}")
    else:
        row["builder_check"] = "identical"
    st = stations_used().loc[hub_id, "station"]
    row.update(station_cols(hub_id, st, sta, yrs, record=paper_record(hub_id)))
    row["note"] = describe(info, mine)
    return row


def task_alt(hub_id: str, station: str):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    sta = isd.build_station(station)
    yrs = FIT_YEARS
    bases, info = bases_for(era, sta, yrs)
    row = evaluate(hub_id, bases)
    row.update(station_cols(hub_id, station, sta, yrs))
    row["note"] = "alternative station, no elevation shift; " + describe(info, bases)
    return row


def task_lapse(hub_id: str, station: str | None):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    paper = station is None
    if paper:
        station = stations_used().loc[hub_id, "station"]
        sta, yrs = rh.load_station(hub_id), rh.station_years(hub_id)
    else:
        sta, yrs = isd.build_station(station), FIT_YEARS
    cols = station_cols(hub_id, station, sta, yrs, record=paper_record(hub_id) if paper else None)
    dz_km = (float(cols["hub_elev_m"]) - float(cols["station_elev_m"])) / 1000.0
    shift = (-LAPSE_T_K_PER_KM * dz_km, -LAPSE_TD_K_PER_KM * dz_km)
    bases, info = bases_for(era, sta, yrs, shift=shift)
    row = evaluate(hub_id, bases)
    row.update(cols)
    row["lapse_shift_t_k"] = round(shift[0], 2)
    row["note"] = (f"ASSUMPTION: station {cols['station_elev_m']:.0f} m, hub {cols['hub_elev_m']:.0f} m; dry bulb "
                   f"{shift[0]:+.2f} K ({LAPSE_T_K_PER_KM} K/km), dew point {shift[1]:+.2f} K ({LAPSE_TD_K_PER_KM} K/km), "
                   f"after the mapping and on the observed hours; " + describe(info, bases))
    return row


def task_window(hub_id: str, window):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    if window == "untrimmed":       # Singapore with no station_first_year: every Seletar year, fit 2016-2024
        sta = pd.read_parquet(rh.ISD / f"{hub_id}.parquet")
        yrs = FIT_YEARS
        what = "every station year kept (the step of 2018 included); "
    else:
        sta = rh.load_station(hub_id)
        first = rh.station_years(hub_id)[0]
        yrs = (max(window[0], first), window[1])
        what = f"fit window {yrs[0]}-{yrs[1]} (default {rh.station_years(hub_id)[0]}-{FIT_YEARS[1]}); "
    bases, info = bases_for(era, sta, yrs)
    row = evaluate(hub_id, bases)
    row.update(station_cols(hub_id, stations_used().loc[hub_id, "station"], sta, yrs, record=paper_record(hub_id)))
    row["note"] = what + describe(info, bases)
    return row


def task_stream(hub_id: str, name: str):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    station = stations_used().loc[hub_id, "station"]
    yrs = rh.station_years(hub_id)
    sta = rebuild(station, STREAMS[name])[["t_c", "td_c"]]
    base = {"station_id": station, "fit_years": f"{yrs[0]}-{yrs[1]}"}
    n_fit = in_years(sta.index, yrs).sum()
    if n_fit < 12 * MIN_MONTH:
        base.update({"coverage": round(coverage(sta, yrs), 3),
                     "note": f"not computed: only {n_fit} hourly reports of {'/'.join(STREAMS[name])} in the fit window"})
        return base
    bases, info = bases_for(era, sta, yrs)
    row = evaluate(hub_id, bases)
    row.update(station_cols(hub_id, station, sta, yrs))
    row["note"] = (f"{'/'.join(STREAMS[name])} reports only ({len(sta)} hours, step "
                   f"{reporting_resolution(sta.loc[in_years(sta.index, yrs), 't_c'])[0]:.2f} degC); " + describe(info, bases))
    return row


def whole_types(rb: pd.DataFrame, col: str, years) -> list[str]:
    s = rb[in_years(rb.index, years)]
    out = []
    for rt, g in s.groupby("rt"):
        x = g[col].dropna()
        if len(x) >= 100 and whole_share(x) >= WHOLE_TYPE_SHARE:
            out.append(rt)
    return sorted(out)


def task_notch(hub_id: str, _arg):
    era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
    station = stations_used().loc[hub_id, "station"]
    sta = rh.load_station(hub_id)
    yrs = rh.station_years(hub_id)
    rb = rebuild(station)
    rb = rb[rb.index.year >= yrs[0]] if yrs[0] > FIT_YEARS[0] else rb
    match = (rb.index.equals(sta.index)
             and np.array_equal(rb["t_c"].to_numpy(), sta["t_c"].to_numpy(), equal_nan=True)
             and np.array_equal(rb["td_c"].to_numpy(), sta["td_c"].to_numpy(), equal_nan=True))
    if not match:
        return {"station_id": station, "fit_years": f"{yrs[0]}-{yrs[1]}",
                "note": "not computed: the series rebuilt with report types differs from load_station"}
    wt_t, wt_td = whole_types(rb, "t_c", yrs), whole_types(rb, "td_c", yrs)
    spread_t = rb["rt"].isin(wt_t)
    spread_td = rb["rt"].isin(wt_td)
    cur, _ = bases_for(era, sta, yrs)
    ref = {k: v for k, v in rh.weather_bases(hub_id).items() if k != "era5land"}
    bases, info = bases_for(era, sta, yrs, spread_t=spread_t, spread_td=spread_td)
    row = evaluate(hub_id, bases)
    row.update(station_cols(hub_id, station, sta, yrs, record=paper_record(hub_id)))
    s = rb[in_years(rb.index, yrs)]
    row["builder_check"] = "identical" if same_bases(cur, ref) else "DIFFERENT"
    row["note"] = (f"spread only the x.0 values of {','.join(wt_t) or 'no type'} (t) and {','.join(wt_td) or 'no type'} (td); "
                   f"x.0 share t {whole_share(s.t_c):.2f}, td {whole_share(s.td_c):.2f}; rebuilt series equals load_station; "
                   + describe(info, bases))
    return row


TASKS = {"baseline": task_baseline, "alt_station": task_alt, "station_lapse_to_hub": task_lapse,
         "fit_2016_2024_untrimmed": task_window, "fit_2016_2020": task_window, "fit_2021_2024": task_window,
         "stream_synop_only": task_stream, "stream_metar_only": task_stream, "notch_whole_types_only": task_notch}


def run_task(task) -> dict:
    variant, hub_id, arg = task
    t0 = time.time()
    try:
        row = TASKS[variant](hub_id, arg)
        row.pop("_m", None)     # the yearly metrics (robustness_isd_filter.py reads them); not written here
    except Exception as e:  # a variant that fails gets a row that says why
        row = {"note": f"not computed: {type(e).__name__}: {e}"}
    row.update({"hub": hub_id, "variant": variant, "seconds": round(time.time() - t0, 1)})
    return row


def mixed_hubs(hubs: list[str]) -> list[str]:
    """Stations whose fit window mixes whole-degree and tenths reports, on the dry bulb or the dew point."""
    out = []
    for hid in hubs:
        sta = rh.load_station(hid)
        if sta is None:
            continue
        s = sta[in_years(sta.index, rh.station_years(hid))]
        for col in ("t_c", "td_c"):
            x = s[col].dropna()
            if len(x) and reporting_resolution(x) == (1.0, True) and whole_share(x) < MIXED_MAX_SHARE:
                out.append(hid)
                break
    return out


# ------------------------------------------------------------------------------------------- main
def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--hubs", default="", help="comma-separated hub ids (default: every hub)")
    ap.add_argument("--no-windows", action="store_true", help="skip the two half-record fit windows of every hub")
    ap.add_argument("--out", default=str(OUT))
    a = ap.parse_args(argv)
    hubs = [h.id for h in load_hubs()]
    if a.hubs:
        hubs = [h for h in hubs if h in set(a.hubs.split(","))]
    with_sta = [h for h in hubs if rh.load_station(h) is not None]
    tasks = [("baseline", h, None) for h in hubs]
    tasks += [("alt_station", h, s) for h in hubs for s in ALT_STATIONS.get(h, [])]
    tasks += [("station_lapse_to_hub", h, s) for h, s in LAPSE_ROWS if h in hubs]
    if "singapore" in hubs:
        tasks.append(("fit_2016_2024_untrimmed", "singapore", "untrimmed"))
    if not a.no_windows:
        tasks += [(f"fit_{w[0]}_{w[1]}", h, w) for h in with_sta for w in WINDOWS]
    tasks += [(v, h, v) for h in STREAM_HUBS if h in hubs for v in STREAMS]
    mixed = mixed_hubs(with_sta)
    print("mixed whole-degree and tenths stations:", ", ".join(mixed), flush=True)
    tasks += [("notch_whole_types_only", h, None) for h in mixed]
    # heavy first, so the pool ends together
    print(f"{len(tasks)} tasks, {a.workers} workers", flush=True)
    t0 = time.time()
    rows = []
    with ProcessPoolExecutor(a.workers) as ex:
        for task, row in zip(tasks, ex.map(run_task, tasks)):
            rows.append(row)
            print(f"{time.time() - t0:5.0f} s  {task[1]:13s} {task[0]:24s} {row.get('station_id', '')!s:12s} "
                  f"P90 {row.get('p90_year', '')!s:5s} AEH {row.get('aeh_B_p90_h', np.nan):6.0f} h  "
                  f"{row.get('class_B_final', '-')}", flush=True)
    df = pd.DataFrame(rows)
    df["in_paper1"] = df.hub.map({h.id: h.in_paper1 for h in load_hubs()})
    df["is_baseline"] = df.variant.eq("baseline")

    # comparisons with the hub's baseline
    base = df[df.is_baseline].set_index("hub")
    def vs_base(r):
        if r.is_baseline or r.hub not in base.index or not isinstance(r.get("class_B_final"), str):
            return pd.Series({"aeh_B_at_base_p90_year_h": np.nan, "d_aeh_B_p90_h": np.nan, "class_final_changed": False,
                              "changed_component": "", "class_R_final_changed": False, "changed_component_R": ""})
        b = base.loc[r.hub]
        by_year = r["_aeh_by_year"] if isinstance(r["_aeh_by_year"], dict) else {}
        comp = []
        if r.class_B != b.class_B:
            comp.append(f"station class {b.class_B} -> {r.class_B}")
        ro, bo = r.get("class_B_observed_check"), b.get("class_B_observed_check")
        ro, bo = (ro if isinstance(ro, str) else "none"), (bo if isinstance(bo, str) else "none")
        if ro != bo:
            comp.append(f"observed check {bo} -> {ro}")
        comp_r = []
        if r.class_R != b.class_R:
            comp_r.append(f"station class {b.class_R} -> {r.class_R}")
        rro, bro = r.get("class_R_observed_check"), b.get("class_R_observed_check")
        rro, bro = (rro if isinstance(rro, str) else "none"), (bro if isinstance(bro, str) else "none")
        if rro != bro:
            comp_r.append(f"observed check {bro} -> {rro}")
        return pd.Series({"aeh_B_at_base_p90_year_h": by_year.get(b.p90_year, np.nan),
                          "d_aeh_B_p90_h": r.aeh_B_p90_h - b.aeh_B_p90_h,
                          "class_final_changed": r.class_B_final != b.class_B_final, "changed_component": "; ".join(comp),
                          "class_R_final_changed": r.class_R_final != b.class_R_final,
                          "changed_component_R": "; ".join(comp_r)})
    df = pd.concat([df, df.apply(vs_base, axis=1)], axis=1)

    # informational: results/hub_summary.csv as it is now (from the last summarize_hubs run)
    hs_path = RES / "hub_summary.csv"
    df["matches_hub_summary"] = pd.NA
    df["matches_hub_summary_R"] = pd.NA
    if hs_path.exists():
        hs = pd.read_csv(hs_path).set_index("hub")
        for i in df.index[df.is_baseline]:
            h = df.at[i, "hub"]
            if h in hs.index and isinstance(df.at[i, "class_B_final"], str):
                df.at[i, "matches_hub_summary"] = bool(
                    int(hs.at[h, "p90_year"]) == int(df.at[i, "p90_year"])
                    and abs(float(hs.at[h, "aeh_B_p90_h"]) - float(df.at[i, "aeh_B_p90_h"])) < 0.5
                    and hs.at[h, "class_B_final"] == df.at[i, "class_B_final"])
                df.at[i, "matches_hub_summary_R"] = bool(
                    hs.at[h, "fluid_realistic"] == df.at[i, "fluid_realistic"]
                    and abs(float(hs.at[h, "aeh_R_p90_h"]) - float(df.at[i, "aeh_R_p90_h"])) < 0.5
                    and abs(float(hs.at[h, "aeh_Rpad_p90_h"]) - float(df.at[i, "aeh_Rpad_p90_h"])) < 0.5
                    and hs.at[h, "class_R_final"] == df.at[i, "class_R_final"])
        print(f"matches_hub_summary compares with {hs_path.name} of "
              f"{time.strftime('%Y-%m-%d %H:%M', time.localtime(hs_path.stat().st_mtime))}", flush=True)

    df["vorder"] = df.variant.map({v: i for i, v in enumerate(VARIANT_ORDER)})
    df = df.sort_values(["hub", "vorder", "station_id"], na_position="last").drop(columns=["vorder", "_aeh_by_year", "_m"], errors="ignore")
    first = ["hub", "in_paper1", "variant", "is_baseline", "station_id", "station_name", "dist_km", "station_elev_m",
             "hub_elev_m", "coverage", "coverage_2016_2024", "fit_years", "basis", "p90_year", "aeh_B_p90_h",
             "aeh_B_at_base_p90_year_h", "d_aeh_B_p90_h", "aeh_Bpad_p90_h", "ptdf_B_p90_pct", "ptdf_Bpad_p90_pct",
             "chp_Bpad_p90_days", "water_Bpad_p90_l_per_mwh", "bws_ratio", "class_B", "obs_years", "obs_p90_year",
             "aeh_B_obs_p90_h", "aeh_Bpad_obs_p90_h", "class_B_observed_check", "class_B_final", "class_final_changed",
             "changed_component", "builder_check", "matches_hub_summary", "pad_bad_years", "lapse_shift_t_k",
             "fluid_realistic", "fluid_own_rule", "aeh_R_p90_h", "ptdf_R_p90_pct", "aeh_Rpad_p90_h",
             "water_Rpad_p90_l_per_mwh", "class_R", "aeh_R_obs_p90_h", "aeh_Rpad_obs_p90_h", "class_R_observed_check",
             "class_R_final", "class_R_final_changed", "changed_component_R", "matches_hub_summary_R"]
    cols = [c for c in first if c in df] + [c for c in df if c not in first and c not in ("note", "seconds")] + ["note", "seconds"]
    df = df[cols]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False, float_format="%.3f")

    with pd.option_context("display.width", 250, "display.max_columns", 20, "display.max_colwidth", 60):
        show = ["hub", "variant", "station_id", "fit_years", "p90_year", "aeh_B_p90_h", "aeh_B_at_base_p90_year_h",
                "aeh_Bpad_p90_h", "class_B", "class_B_observed_check", "class_B_final"]
        print(df[[c for c in show if c in df]].round(0).to_string(index=False))
        ch = df[df.class_final_changed.astype(bool)]
        print(f"\nfinal class changes against the baseline ({len(ch)}):")
        print(ch[["hub", "variant", "station_id", "fit_years", "class_B_final", "changed_component"]].to_string(index=False)
              if len(ch) else "none")
        chr_ = df[df.class_R_final_changed.astype(bool)]
        print(f"\nfinal class R (realistic coolant) changes against the baseline ({len(chr_)}):")
        print(chr_[["hub", "variant", "station_id", "fit_years", "fluid_realistic", "class_R_final", "changed_component_R"]].to_string(index=False)
              if len(chr_) else "none")
        fl = df[df.fluid_own_rule.notna() & (df.fluid_own_rule != df.fluid_realistic)]
        print("rows whose own weather would pick another coolant:", "none" if fl.empty else "\n" + fl[["hub", "variant", "station_id"]].to_string(index=False))
        print("baseline class R matches hub_summary.csv:", bool(df[df.is_baseline].matches_hub_summary_R.fillna(False).all()))
        bad = df[df.builder_check.astype(str).str.startswith("DIFFERENT")]
        print("\nbuilder check:", "every baseline and notch row identical" if bad.empty else bad[["hub", "variant", "builder_check"]].to_string())
        print("pad rows with hours above the ceiling at zero deficit:", int(df.pad_bad_years.fillna(0).sum()))
        nc = df[df.note.astype(str).str.startswith("not computed")]
        if len(nc):
            print("not computed:\n" + nc[["hub", "variant", "note"]].to_string(index=False))
    print(f"written {a.out} ({len(df)} rows) in {time.time() - t0:.0f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
