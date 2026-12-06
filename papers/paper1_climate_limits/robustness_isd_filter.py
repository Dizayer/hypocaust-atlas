"""Sensitivity of the hub classes to the quality filter on the ISD station reports.

    python papers/paper1_climate_limits/robustness_isd_filter.py [--workers 5] [--hubs a,b]

Why this test exists
--------------------
isd_stations.build_station leaves out every dry bulb and dew point that the ISD quality control codes
as suspect or erroneous (codes 2, 3, 6 and 7; isd_stations.GOOD_Q), in the fit of the station basis and
in the observed basis, which then takes those hours from the station basis (Section 3.3). A read-only
check found that the filter drops true errors but also real heat (London Heathrow, 13 reports in a row
from 38.0 to 40.2 degC on 19 July 2022, all coded 2), and that it keeps some clear errors (Paris,
8.0 degC at 16:00 UTC on 9 August 2020, two hours after 38.0 degC, coded 1). The paper's own series
and every published number stay as they are; this script rebuilds the station series three other
ways and classes each one.

The variants (every site with a station; the station_first_year of a hub still applies)
---------------------------------------------------------------------------------------
- baseline: the paper's series (run_hubs.weather_bases), as in robustness_stations.py.
- keep_suspect: the reports coded suspect (2 and 6) are kept, for the dry bulb and the dew point;
  those coded erroneous (3 and 7) are still left out. Nothing else changes: same hourly pick (the
  report nearest the full hour within 30 minutes, then the first in the file).
- outlier_rule: the paper's codes, then the outlier rule below on the hourly dry bulb.
- keep_suspect_outlier: both.

The outlier rule (an assumption of this test; no source gives these thresholds)
-------------------------------------------------------------------------------
An hourly dry bulb is left out, with its dew point (the hour is then missing, as when the dry bulb is
missing in isd_stations.build_station), when either
(a) it differs by more than SPIKE_K (8 degC) from both the nearest earlier and the nearest later
    reading of the series within SPIKE_WINDOW_H (3) hours, in the same direction (a spike out and
    back), or
(b) it differs by more than ERA_K (15 degC) from ERA5-Land at the hub in the same hour.
Rule (b) is there because (a) cannot see a bad reading with no neighbor on one side, or two bad
readings in a row, which is how the clear errors at Paris look (9 August 2020: no dry bulb between
13:00 and 16:00 UTC nor after 16:00; 31 July 2020: 2.0 degC at 18:00 and 19:00 UTC). The thresholds
were chosen before any class was computed, from a scan of the hourly series with codes 2
and 6 kept (scratch, not results): at 8 degC the spike rule leaves the whole-degree and tenths report
streams of Queretaro and Mumbai almost alone (11 readings at Queretaro over 2016-2024, none at Mumbai),
whereas this same rule at 6 degC removes 189 at Queretaro, 79 of them at 12:00 UTC, and 28 at Mumbai, and at
5 degC 513 and 191 (recounted after the run, when a check found that the first scan had used
the immediate neighbors only); and at 15 degC no reading that the read-only check identified as real
heat is near the line (London's 40.2 degC is 5.8 degC above ERA5-Land). The dew point gets no outlier
rule of its own: its jumps include real sea-breeze fronts, and the pad's limit at Dubai hangs on them.
keep_suspect, the same series with no outlier rule at all, is the bracket on the other side.
Limits found after the run, not changed, since the rule was fixed before any class: it makes
one pass, so a good reading between two bad ones is removed and the bad ones stay (Paris, Marseille);
rule (b) also removes fast changes that ERA5-Land follows hours later (cold fronts at Cheyenne and
Dallas); and the ERA5-Land files have no 29 February, so rule (b) does not test those hours. No hour of
the paper's series at or above a hub's ceiling is removed (column hot_removed).

What every row holds
--------------------
robustness_stations.evaluate on the rebuilt bases: class B (water) and class R (the paper's realistic
coolant) on the station basis in its P90 warm year, the observed check, the final classes; plus the
observed years (a year can cross the 90 % coverage line when reports are kept or left out, which moves
the observed P90 year for a reason that is not heat), the peak deficit of B with water on the observed
basis and on the station basis over the observed years (Section 6.3), the hours of B with water above
the ceiling summed over the observed years on both bases (Section 6.1), the hottest observed hour, the
bias of the yearly maximum of tail_check.py's current mapping (qm100, fitted on 2016-2020, scored on
2021-2024; Section 6.1), the summer daytime readings of 9 degC or less with no dew point (the crude
sign of the Paris errors), and what the variant adds and removes against the
paper's series.

Guards: the series rebuilt here with the paper's codes must equal data/processed/isd/<hub>.parquet bit
for bit (builder_check), and the baseline must equal results/hub_summary.csv for classes B and R
(matches_hub_summary, matches_hub_summary_R).

Dubai's one hour (added after the run)
--------------------------------------
The run found one class change: Dubai, II-B to III-A, when the reports coded suspect are kept. The
observed check moves because the pad falls short for more hours on 25 August 2023, in the observed P90
warm year, where the paper fills two dew points coded suspect (09:00 and 10:00 UTC) from the station
basis. A check of the run found that the class turns on 09:00 alone, and on which of two reports of that
same minute the hourly pick keeps (Section 3.3: the first in the station's file). dubai_one_hour()
rebuilds Dubai's classes from the paper's own bases, with only those reports put back, one case at a
time, and writes results/robustness_isd_filter_dubai.csv. Guards: the paper case equals
results/hub_summary.csv, and the case with both hours put back from the first report equals the
keep_suspect row of the main table.

Writes results/robustness_isd_filter.csv (one row per site and variant),
results/robustness_isd_filter_flags.csv (every hour the outlier rule leaves out, with its neighbors
and ERA5-Land) and results/robustness_isd_filter_dubai.csv. --dubai-only reruns the last alone (about a
minute). Run from PowerShell or cmd (robustness_stations.py: the process pool died under Git Bash with
piped output).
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
import robustness_stations as rs  # noqa: E402
import run_hubs as rh  # noqa: E402
import tail_check as tc  # noqa: E402
from hypocaust_atlas.config import load_hubs  # noqa: E402

RES = HERE / "results"
OUT = RES / "robustness_isd_filter.csv"
FLAGS = RES / "robustness_isd_filter_flags.csv"
DUBAI = RES / "robustness_isd_filter_dubai.csv"

SUSPECT = {"2", "6"}          # ISD format document, quality codes: 2 and 6 suspect, 3 and 7 erroneous
SPIKE_K = 8.0                 # degC, assumption (docstring)
SPIKE_WINDOW_H = 3            # hours, assumption
ERA_K = 15.0                  # degC, assumption
CEIL = {"water": 33.5, "pg35": 30.6}   # nominal ceilings of B (Section 2), for the counts of added hot hours only
VARIANTS = ["baseline", "keep_suspect", "outlier_rule", "keep_suspect_outlier"]
SPEC = {"keep_suspect": (True, False), "outlier_rule": (False, True), "keep_suspect_outlier": (True, True)}


# ----------------------------------------------------------------------------------- station series
def parse_field(series: pd.Series, good: set[str]) -> np.ndarray:
    """isd_stations._parse_field with a given set of kept quality codes."""
    parts = series.astype(str).str.split(",", n=1, expand=True)
    val = pd.to_numeric(parts[0], errors="coerce").to_numpy(dtype=float)
    q = parts[1].fillna("9").str[0].to_numpy()
    bad = (np.abs(val) >= 9999) | ~np.isin(q, list(good))
    val = val / 10.0
    val[bad] = np.nan
    return val


def build_station(station: str, good: set[str]) -> pd.DataFrame:
    """isd_stations.build_station with a given set of kept quality codes (same hourly pick)."""
    frames = [pd.read_csv(p, usecols=["DATE", "TMP", "DEW", "REPORT_TYPE"], dtype=str, low_memory=False)
              for y in isd.YEARS if (p := isd.RAW / str(y) / f"{station}.csv").exists()]
    df = pd.concat(frames, ignore_index=True)
    t = pd.to_datetime(df["DATE"], utc=True)
    out = pd.DataFrame({"time": t, "t_c": parse_field(df["TMP"], good), "td_c": parse_field(df["DEW"], good)})
    out = out.dropna(subset=["t_c"])
    out["hour"] = out["time"].dt.round("h")
    out["offset"] = (out["time"] - out["hour"]).abs()
    out = out[out["offset"] <= pd.Timedelta(minutes=30)].sort_values(["hour", "offset"])
    out = out.drop_duplicates("hour").set_index("hour")[["t_c", "td_c"]]
    out.index.name = "timestamp_utc"
    return out


def neighbours(x: pd.Series, window: int) -> tuple[pd.Series, pd.Series]:
    """The nearest earlier and the nearest later reading of an hourly series within `window` hours."""
    full = x.reindex(pd.date_range(x.index.min(), x.index.max(), freq="h"))
    prev = pd.Series(np.nan, index=full.index)
    nxt = pd.Series(np.nan, index=full.index)
    for k in range(window, 0, -1):            # nearest last, so it wins
        p = full.shift(k)
        n = full.shift(-k)
        prev = prev.where(p.isna(), p)
        nxt = nxt.where(n.isna(), n)
    return prev.reindex(x.index), nxt.reindex(x.index)


def outlier_flags(sta: pd.DataFrame, era: pd.DataFrame) -> pd.DataFrame:
    """The hours the outlier rule leaves out, with the reason and the values beside them."""
    x = sta["t_c"]
    prev, nxt = neighbours(x, SPIKE_WINDOW_H)
    d1, d2 = x - prev, x - nxt
    spike = (np.sign(d1) == np.sign(d2)) & (d1.abs() > SPIKE_K) & (d2.abs() > SPIKE_K)
    e = era["t_amb_c"].copy()
    e.index = e.index.tz_convert("UTC")
    xi = x.copy()
    if xi.index.tz is None:
        xi.index = xi.index.tz_localize("UTC")
    ev = e.reindex(xi.index).to_numpy()
    far = pd.Series(np.abs(xi.to_numpy() - ev) > ERA_K, index=x.index)
    flag = spike.fillna(False) | far
    out = pd.DataFrame({"t_c": x, "prev_c": prev, "next_c": nxt, "era5land_c": ev, "spike": spike.fillna(False), "era": far})
    return out[flag]


def variant_series(hub_id: str, station: str, era: pd.DataFrame, keep_suspect: bool, outlier: bool):
    good = set(isd.GOOD_Q) | (SUSPECT if keep_suspect else set())
    full = build_station(station, good)
    flags = pd.DataFrame()
    if outlier:
        flags = outlier_flags(full, era)
        full = full.drop(index=flags.index)
    first = rh.station_years(hub_id)[0]
    sta = full[full.index.year >= first] if first > rh.FIT_YEARS[0] else full
    return full, sta, flags


# ----------------------------------------------------------------------------------- diagnostics
def peaks(m: pd.DataFrame, bases: dict) -> dict:
    """Section 6.3 and 6.1 quantities of B with water: peak deficit over the observed years on the observed and
    the station basis, and the hours above the ceiling summed over the observed years on both."""
    if "observed" not in bases:
        return {}
    b = m[(m.case == "B_water") & (m["mode"] == "dry")]
    o = b[b.basis == "observed"]
    st = b[(b.basis == "station") & b.year.isin(o.year)]
    return {"obs_year_list": " ".join(str(int(y)) for y in sorted(o.year)),
            "ptdf_B_obs_max_pct": o.ptdf_max_pct.max(), "ptdf_B_st_max_obsyears_pct": st.ptdf_max_pct.max(),
            "aeh_B_obs_sum_h": o.aeh_h.sum(), "aeh_B_st_sum_obsyears_h": st.aeh_h.sum(),
            "t_max_obs_c": float(bases["observed"]["t_amb_c"].max()),
            "t_max_obs_time": str(bases["observed"]["t_amb_c"].idxmax())}


def pad_short_hours(bases: dict, sta: pd.DataFrame, year, fluid: str) -> dict:
    """The hours of the observed P90 warm year in which B with a wetted pad falls short (f_cool_max_ad < 1), with
    water and with the realistic coolant: time, dry bulb, dew point, and whether the dew point is the station's own
    report (the observed basis fills a missing one from the station basis)."""
    if "observed" not in bases or not isinstance(year, (int, np.integer)):
        return {}
    o = bases["observed"]
    s = sta.copy()
    if s.index.tz is None:
        s.index = s.index.tz_localize("UTC")
    out = {}
    for tag, kw in (("B", {}), ("R", {"fws_fluid": fluid})):
        r = rs.simulate(o, rs.PlantOptions(adiabatic=rs.AdiabaticMode.WETTED_PAD, **kw))
        hrs = r.index[(r.index.year == year) & (r["f_cool_max_ad"] < 1.0)]
        items = []
        for ts in hrs:
            u = ts.tz_convert("UTC")
            own = bool(u in s.index and pd.notna(s.at[u, "td_c"]))
            items.append(f"{u:%Y-%m-%d %H:%M} t {o.at[ts, 't_amb_c']:.1f} td {o.at[ts, 't_dp_c']:.1f} "
                         f"{'station' if own else 'filled'}")
        out[f"pad_short_obs_p90_{tag}"] = "; ".join(items)
        my = rs.metrics_by_year(r, "ad").loc[year]
        out[f"aeh_{tag}pad_obs_p90_check_h"] = my.aeh_h          # must equal aeh_Bpad_obs_p90_h / aeh_Rpad_obs_p90_h
        out[f"ptdf_{tag}pad_obs_p90_pct"] = my.ptdf_max_pct     # the peak deficit that sets the 5 % line of class II
    return out


def cold_summer(sta: pd.DataFrame, lat: float) -> int:
    """Summer daytime readings of 9 degC or less with no dew point, 2016-2024."""
    p = sta[(sta.index.year >= 2016) & (sta.index.year <= 2024)]
    months = [12, 1, 2] if lat < 0 else [6, 7, 8]
    day = p[p.index.month.isin(months) & p.index.hour.isin(range(10, 19))]
    return int(((day.t_c <= 9) & day.td_c.isna()).sum())


def tail_bias(era: pd.DataFrame, sta_full: pd.DataFrame) -> float:
    """tail_check.py's score of the current mapping (qm100) on its own test years, for this station series."""
    return tc.score(tc.adjust(era, sta_full, "qm100"), era, sta_full)["yearmax_bias_k"]


def against_paper(paper: pd.DataFrame, var: pd.DataFrame, ceil: float) -> dict:
    """Hours of 2016-2024 the variant adds or removes against the paper's series, and the hot ones."""
    p = paper[(paper.index.year >= 2016) & (paper.index.year <= 2024)]
    v = var[(var.index.year >= 2016) & (var.index.year <= 2024)]
    added = v.index.difference(p.index)
    removed = p.index.difference(v.index)
    both = v.index.intersection(p.index)
    changed = both[~np.isclose(v.loc[both, "t_c"].to_numpy(), p.loc[both, "t_c"].to_numpy())]
    hot_new = v.loc[added, "t_c"] >= ceil
    hot_up = (v.loc[changed, "t_c"] >= ceil) & (p.loc[changed, "t_c"] < ceil)
    return {"hours_added": len(added), "hours_removed": len(removed), "hours_value_changed": len(changed),
            "hot_hours_added": int(hot_new.sum()), "hot_hours_raised": int(hot_up.sum()),
            "hot_removed": int((p.loc[removed, "t_c"] >= ceil).sum())}


# ------------------------------------------------------------------------------------ Dubai's one hour
DUBAI_DAY = "2023-08-25"
DUBAI_HOURS = ("09:00", "10:00")   # UTC; the hours of that day whose dew point the paper fills (found by this run)


def raw_reports(station: str, times_utc: list) -> pd.DataFrame:
    """Every raw ISD report of a station at the given UTC minutes, in file order, with the dry bulb and the dew
    point read as keep_suspect reads them, and the quality code of the dew point."""
    frames = [pd.read_csv(p, usecols=["DATE", "TMP", "DEW", "REPORT_TYPE"], dtype=str, low_memory=False)
              for y in sorted({t.year for t in times_utc}) if (p := isd.RAW / str(y) / f"{station}.csv").exists()]
    df = pd.concat(frames, ignore_index=True)       # the index is the order in the file
    df["time"] = pd.to_datetime(df["DATE"], utc=True)
    df = df[df["time"].isin(times_utc)].copy()
    good = set(isd.GOOD_Q) | SUSPECT
    df["t_c"] = parse_field(df["TMP"], good)
    df["td_c"] = parse_field(df["DEW"], good)
    df["td_code"] = df["DEW"].astype(str).str.split(",", n=1).str[1]
    return df.sort_index()


def dubai_one_hour() -> pd.DataFrame:
    """Dubai's classes with the paper's bases and only the reports of DUBAI_HOURS put back, case by case."""
    hub = "dubai"
    fluid = rs.paper_fluid(hub)
    station = rs.stations_used().loc[hub, "station"]
    bases = rh.weather_bases(hub)
    sta = rh.load_station(hub)
    times = [pd.Timestamp(f"{DUBAI_DAY} {h}", tz="UTC") for h in DUBAI_HOURS]
    raw = raw_reports(station, times)
    first = raw.drop_duplicates("time").set_index("time")      # the pick of Section 3.3 on a tie: first in the file
    t09, t10 = times
    at09 = raw[raw["time"] == t09]
    assert len(at09) == 2, f"two reports carry {t09}, found {len(at09)}"
    other = at09.iloc[1]
    o0 = bases["observed"]
    loc = {t: t.tz_convert(o0.index.tz) for t in times}
    sidx = sta.index if sta.index.tz is not None else sta.index.tz_localize("UTC")
    s_utc = sta.set_axis(sidx)
    for t in times:   # the paper keeps the first report's dry bulb and fills its dew point
        assert np.isclose(o0.at[loc[t], "t_amb_c"], first.at[t, "t_c"]), f"the paper's dry bulb at {t} is not the first report's"
        assert pd.isna(s_utc.at[t, "td_c"]), f"the paper has a dew point at {t}"
        assert first.at[t, "td_code"] in SUSPECT, f"the dew point picked at {t} is not coded suspect"
    assert other["td_code"] in SUSPECT, "the other report at 09:00 is not coded suspect"
    cases = [("paper: both dew points filled", {}),
             ("10:00 put back", {t10: (first.at[t10, "t_c"], first.at[t10, "td_c"])}),
             ("09:00 put back, first report", {t09: (first.at[t09, "t_c"], first.at[t09, "td_c"])}),
             ("both put back, first report at 09:00", {t: (first.at[t, "t_c"], first.at[t, "td_c"]) for t in times}),
             ("both put back, other report at 09:00", {t09: (other["t_c"], other["td_c"]),
                                                       t10: (first.at[t10, "t_c"], first.at[t10, "td_c"])})]
    rows = []
    for name, put in cases:
        o = o0.copy()
        for t, (tc, td) in put.items():
            o.at[loc[t], "t_amb_c"] = tc
            o.at[loc[t], "t_dp_c"] = min(td, tc)
        b = dict(bases, observed=o)
        r = rs.evaluate(hub, b, fluid)
        r.pop("_m")
        r.pop("_aeh_by_year", None)
        pad = pad_short_hours(b, sta, r["obs_p90_year"], fluid)
        rows.append({"case": name, "obs_p90_year": r["obs_p90_year"],
                     "t_09_c": o.at[loc[t09], "t_amb_c"], "td_09_c": o.at[loc[t09], "t_dp_c"],
                     "t_10_c": o.at[loc[t10], "t_amb_c"], "td_10_c": o.at[loc[t10], "t_dp_c"],
                     "aeh_Bpad_obs_p90_h": r["aeh_Bpad_obs_p90_h"], "ptdf_Bpad_obs_p90_pct": pad["ptdf_Bpad_obs_p90_pct"],
                     "pad_short_obs_p90": pad["pad_short_obs_p90_B"], "class_B": r["class_B"],
                     "class_B_observed_check": r["class_B_observed_check"], "class_B_final": r["class_B_final"],
                     "class_R_final": r["class_R_final"], "fluid_realistic": fluid})
    d = pd.DataFrame(rows)
    d["reports_0900"] = "; ".join(f"{r.REPORT_TYPE.strip()} TMP {r.TMP} DEW {r.DEW}" for r in at09.itertuples())
    hs = pd.read_csv(RES / "hub_summary.csv").set_index("hub").loc[hub]
    p0 = d.iloc[0]
    assert p0.class_B_final == hs.class_B_final and p0.aeh_Bpad_obs_p90_h == hs.aeh_Bpad_obs_p90_h \
        and p0.obs_p90_year == hs.obs_p90_year, "the paper case differs from hub_summary.csv"
    d.to_csv(DUBAI, index=False, float_format="%.3f")
    with pd.option_context("display.width", 250, "display.max_columns", 20):
        print(d.drop(columns=["pad_short_obs_p90", "reports_0900"]).to_string(index=False))
        print("reports at 09:00:", d.reports_0900.iloc[0])
    return d


# ------------------------------------------------------------------------------------------ tasks
def run_task(task) -> tuple[dict, pd.DataFrame]:
    hub_id, variant = task
    t0 = time.time()
    h = rs.hub_obj(hub_id)
    flags = pd.DataFrame()
    try:
        era = pd.read_parquet(rh.ERA / f"{hub_id}.parquet")
        fluid = rs.paper_fluid(hub_id)
        ceil = CEIL[fluid]
        used = rs.stations_used()
        station = used.loc[hub_id, "station"]
        paper_full = pd.read_parquet(rh.ISD / f"{hub_id}.parquet")
        if variant == "baseline":
            bases = rh.weather_bases(hub_id)
            sta, sta_full = rh.load_station(hub_id), paper_full
            mine, _ = rs.bases_for(era, sta, rh.station_years(hub_id))
            check = build_station(station, set(isd.GOOD_Q))
            same_series = (check.index.equals(paper_full.index)
                           and np.array_equal(check["t_c"].to_numpy(), paper_full["t_c"].to_numpy(), equal_nan=True)
                           and np.array_equal(check["td_c"].to_numpy(), paper_full["td_c"].to_numpy(), equal_nan=True))
            same_bases = rs.same_bases({k: v for k, v in bases.items() if k != "era5land"}, mine)
            row = rs.evaluate(hub_id, bases, fluid)
            row["builder_check"] = "identical" if (same_series and same_bases) else \
                f"DIFFERENT (series {same_series}, bases {same_bases})"
        else:
            ks, ol = SPEC[variant]
            sta_full, sta, flags = variant_series(hub_id, station, era, ks, ol)
            bases, _ = rs.bases_for(era, sta, rh.station_years(hub_id))
            row = rs.evaluate(hub_id, bases, fluid)
            row.update(against_paper(paper_full, sta_full, ceil))
            row["rule_spike_n"] = int(flags["spike"].sum()) if len(flags) else 0
            row["rule_era_n"] = int(flags["era"].sum()) if len(flags) else 0
        row.update(peaks(row.pop("_m"), bases))
        row.update(pad_short_hours(bases, sta, row.get("obs_p90_year"), fluid))
        row["cold_summer_n"] = cold_summer(sta_full, h.lat)
        row["tail_yearmax_bias_k"] = tail_bias(era, sta_full)
        row["station_id"] = station
        row["ceiling_c"] = ceil
    except Exception as e:  # a variant that fails gets a row that says why
        row = {"note": f"not computed: {type(e).__name__}: {e}"}
    row.update({"hub": hub_id, "variant": variant, "seconds": round(time.time() - t0, 1)})
    if len(flags):
        flags = flags.reset_index().rename(columns={"index": "timestamp_utc"})
        flags.insert(0, "variant", variant)
        flags.insert(0, "hub", hub_id)
    return row, flags


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--hubs", default="")
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--dubai-only", action="store_true", help="rerun dubai_one_hour() alone")
    a = ap.parse_args(argv)
    if a.dubai_only:
        dubai_one_hour()
        return 0
    hubs = [h.id for h in load_hubs() if rh.load_station(h.id) is not None]
    if a.hubs:
        hubs = [h for h in hubs if h in set(a.hubs.split(","))]
    tasks = [(h, v) for h in hubs for v in VARIANTS]
    print(f"{len(tasks)} tasks, {a.workers} workers", flush=True)
    t0 = time.time()
    rows, flags = [], []
    with ProcessPoolExecutor(a.workers) as ex:
        for task, (row, fl) in zip(tasks, ex.map(run_task, tasks)):
            rows.append(row)
            if len(fl):
                flags.append(fl)
            print(f"{time.time() - t0:5.0f} s  {task[0]:13s} {task[1]:22s} B {row.get('class_B_final', '-')!s:6s} "
                  f"R {row.get('class_R_final', '-')!s:6s} AEH {row.get('aeh_B_p90_h', np.nan):6.0f} h  "
                  f"obs {row.get('obs_year_list', '')}", flush=True)
    df = pd.DataFrame(rows)
    df["in_paper1"] = df.hub.map({h.id: h.in_paper1 for h in load_hubs()})
    df["is_baseline"] = df.variant.eq("baseline")
    base = df[df.is_baseline].set_index("hub")
    for k in ("class_B_final", "class_R_final", "class_B", "class_R", "class_B_observed_check", "class_R_observed_check",
              "p90_year", "obs_p90_year", "obs_year_list", "aeh_B_p90_h", "aeh_R_p90_h", "aeh_B_obs_p90_h",
              "aeh_Rpad_p90_h", "aeh_Rpad_obs_p90_h", "ptdf_B_obs_max_pct", "t_max_obs_c"):
        if k in df:
            df[f"base_{k}"] = df.hub.map(base[k]) if k in base else np.nan
    df["class_B_final_changed"] = ~df.is_baseline & (df.class_B_final != df.base_class_B_final)
    df["class_R_final_changed"] = ~df.is_baseline & (df.class_R_final != df.base_class_R_final)
    df["obs_years_changed"] = ~df.is_baseline & (df.obs_year_list.fillna("") != df.base_obs_year_list.fillna(""))

    hs = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    df["matches_hub_summary"] = pd.NA
    df["matches_hub_summary_R"] = pd.NA
    for i in df.index[df.is_baseline]:
        hh = df.at[i, "hub"]
        if hh in hs.index and isinstance(df.at[i, "class_B_final"], str):
            df.at[i, "matches_hub_summary"] = bool(
                int(hs.at[hh, "p90_year"]) == int(df.at[i, "p90_year"])
                and abs(float(hs.at[hh, "aeh_B_p90_h"]) - float(df.at[i, "aeh_B_p90_h"])) < 0.5
                and hs.at[hh, "class_B_final"] == df.at[i, "class_B_final"]
                and (pd.isna(hs.at[hh, "ptdf_B_obs_max_pct"])
                     or abs(float(hs.at[hh, "ptdf_B_obs_max_pct"]) - float(df.at[i, "ptdf_B_obs_max_pct"])) < 0.05))
            df.at[i, "matches_hub_summary_R"] = bool(
                hs.at[hh, "fluid_realistic"] == df.at[i, "fluid_realistic"]
                and abs(float(hs.at[hh, "aeh_R_p90_h"]) - float(df.at[i, "aeh_R_p90_h"])) < 0.5
                and hs.at[hh, "class_R_final"] == df.at[i, "class_R_final"])
    df["vorder"] = df.variant.map({v: i for i, v in enumerate(VARIANTS)})
    df = df.sort_values(["hub", "vorder"]).drop(columns=["vorder"])
    first = ["hub", "in_paper1", "variant", "is_baseline", "station_id", "fluid_realistic", "ceiling_c",
             "p90_year", "aeh_B_p90_h", "class_B", "obs_year_list", "obs_p90_year", "aeh_B_obs_p90_h",
             "class_B_observed_check", "class_B_final", "class_B_final_changed", "aeh_R_p90_h", "aeh_Rpad_p90_h",
             "class_R", "aeh_R_obs_p90_h", "aeh_Rpad_obs_p90_h", "class_R_observed_check", "class_R_final",
             "class_R_final_changed", "obs_years_changed", "ptdf_B_obs_max_pct", "ptdf_B_st_max_obsyears_pct",
             "aeh_B_obs_sum_h", "aeh_B_st_sum_obsyears_h", "t_max_obs_c", "t_max_obs_time", "tail_yearmax_bias_k",
             "cold_summer_n", "hours_added", "hours_removed", "hours_value_changed", "hot_hours_added",
             "hot_hours_raised", "hot_removed", "rule_spike_n", "rule_era_n", "builder_check", "matches_hub_summary",
             "matches_hub_summary_R", "pad_bad_years"]
    cols = [c for c in first if c in df] + [c for c in df if c not in first and c not in ("note", "seconds")]
    cols += [c for c in ("note", "seconds") if c in df]
    df = df[cols]
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(a.out, index=False, float_format="%.3f")
    fl = pd.concat(flags, ignore_index=True) if flags else pd.DataFrame()
    fl.to_csv(FLAGS if a.out == str(OUT) else Path(a.out).with_name(Path(a.out).stem + "_flags.csv"),
              index=False, float_format="%.2f")

    with pd.option_context("display.width", 250, "display.max_columns", 30, "display.max_colwidth", 50):
        show = ["hub", "variant", "fluid_realistic", "p90_year", "aeh_B_p90_h", "obs_year_list", "obs_p90_year",
                "class_B_final", "class_R_final", "ptdf_B_obs_max_pct", "t_max_obs_c", "hot_hours_added",
                "rule_spike_n", "rule_era_n", "cold_summer_n"]
        print(df[[c for c in show if c in df]].round(1).to_string(index=False))
        for k in ("class_B_final_changed", "class_R_final_changed", "obs_years_changed"):
            ch = df[df[k].astype(bool)]
            print(f"\n{k} ({len(ch)}):")
            print(ch[["hub", "variant", "base_class_B_final", "class_B_final", "base_class_R_final", "class_R_final",
                      "base_obs_year_list", "obs_year_list"]].to_string(index=False) if len(ch) else "none")
        print("\nbuilder check:", df[df.is_baseline].builder_check.value_counts().to_dict())
        print("baseline matches hub_summary B:", bool(df[df.is_baseline].matches_hub_summary.fillna(False).all()),
              " R:", bool(df[df.is_baseline].matches_hub_summary_R.fillna(False).all()))
        print("pad rows with hours above the ceiling at zero deficit:", int(df.pad_bad_years.fillna(0).sum()))
        nc = df[df.get("note", pd.Series("", index=df.index)).astype(str).str.startswith("not computed")]
        if len(nc):
            print("not computed:\n" + nc[["hub", "variant", "note"]].to_string(index=False))
    print(f"written {a.out} ({len(df)} rows) and the flags ({len(fl)} hours) in {time.time() - t0:.0f} s")
    if a.out == str(OUT) and "dubai" in hubs:
        dd = dubai_one_hour()
        ks = df[(df.hub == "dubai") & (df.variant == "keep_suspect")].iloc[0]
        both = dd[dd.case == "both put back, first report at 09:00"].iloc[0]
        assert both.class_B_final == ks.class_B_final and both.aeh_Bpad_obs_p90_h == ks.aeh_Bpad_obs_p90_h \
            and abs(both.ptdf_Bpad_obs_p90_pct - ks.ptdf_Bpad_obs_p90_pct) < 0.01, \
            "the case with both hours put back differs from the keep_suspect row"
        print(f"written {DUBAI}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
