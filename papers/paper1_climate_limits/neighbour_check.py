"""Steps in the station records of Paper 1: each hub's station against its neighbors (descriptive).

    python papers/paper1_climate_limits/neighbour_check.py

Why this check exists
---------------------
Seletar, the station of the Singapore hub, has a step in 2018 (seletar_step.py). Other stations may
have steps too, and a step inside the fit window biases the mapped series. This script looks, in the
same way at every hub; it refits nothing. A step found here is reported in the paper; only the author
decides whether a mapping is refitted.

What it computes
----------------
For each hub with a station (data/processed/isd/stations_used.csv) and each neighbor on disk (the
other stations that isd_stations.py select ranked for the hub, within 60 km of it, plus the alternative
stations of robustness_stations.ALT_STATIONS), both hourly series are rebuilt from the raw ISD files with
the rule of the paper stations (robustness_stations.rebuild). On the hours both report, in the afternoon
(the five hours whose rounded local solar time is 12 to 16, from the hub's longitude), the difference of
the dry bulb (hub station minus neighbor) is averaged over two fixed halves of the record, 2016 to 2020
and 2021 to 2024. The step is the second mean minus the first. The same difference is also averaged
year by year (years with at least 300 common afternoon hours; results/neighbour_check_yearly.csv), so a
step inside a half shows as well: the range of the yearly means, their standard deviation, and the
largest change from one year to the next (with the later year). A pair needs 1,500 common afternoon
hours in each half (enough_hours); otherwise its step and its yearly figures are not read.

What it cannot say
------------------
A step in a difference belongs to one of the two stations, or to both; with two or more neighbors the
pattern points to the station that moved, but the check does not decide it. Halves are fixed, so a step
inside a half shows only in part (Seletar's step of October 2018 falls in the first half).

Output: results/neighbour_check.csv (one row per pair) and results/neighbour_check_yearly.csv (one row
per pair and year). Read by claims.py. Column role: "used" for the hub's station (stations_used.csv), the
rows every count of the paper reads; "passed_over" for a better-ranked station that isd_stations.PREFER
passed over (Chicago's lake-shore station, and Leesburg at Ashburn), against its own neighbors, so the
reason for that choice is computed here as well.
"""
from __future__ import annotations

import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "pipelines"))

import isd_stations as isd  # noqa: E402
import robustness_stations as rs  # noqa: E402
from hypocaust_atlas.config import load_hubs  # noqa: E402

OUT = HERE / "results" / "neighbour_check.csv"
OUT_Y = HERE / "results" / "neighbour_check_yearly.csv"
HALVES = {"h1": (2016, 2020), "h2": (2021, 2024)}
AFTERNOON = range(12, 17)      # rounded local solar hour
MIN_HALF = 1500                # common afternoon hours needed in each half
MIN_YEAR = 300                 # common afternoon hours needed for a yearly mean


def km(lat1, lon1, lat2, lon2) -> float:
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp, dl = p2 - p1, math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * 6371.0 * math.asin(math.sqrt(a))


def on_disk() -> set[str]:
    s: set[str] = set()
    for y in isd.YEARS:
        d = isd.RAW / str(y)
        if d.exists():
            s |= {p.stem for p in d.glob("*.csv")}
    return s


def main() -> int:
    used = pd.read_csv(isd.OUT / "stations_used.csv", dtype={"station": str}).set_index("hub")
    cand = pd.read_csv(isd.OUT / "stations.csv", dtype={"station": str})
    disk = on_disk()
    hubs = {h.id: h for h in load_hubs()}
    cache: dict[str, pd.Series] = {}

    def series(sid: str) -> pd.Series:
        if sid not in cache:
            cache[sid] = rs.rebuild(sid)["t_c"]
        return cache[sid]

    rows, yrows = [], []
    for hub_id, h in hubs.items():
        if hub_id not in used.index or pd.isna(used.loc[hub_id, "station"]):
            continue
        sid = used.loc[hub_id, "station"]
        hc = cand[cand["hub"] == hub_id]
        # role "used": the hub's station against its neighbors (every figure of the paper reads these rows).
        # role "passed_over": where isd_stations.PREFER overrides the ranking (Chicago, Ashburn), each
        # better-ranked station that was passed over, against its own neighbors, so the reason for the
        # choice is computed here too (Section 3.3).
        centres = [(sid, "used")]
        if hub_id in isd.PREFER and (hc["station"] == sid).any():
            r_used = int(hc.loc[hc["station"] == sid, "rank"].iloc[0])
            centres += [(s, "passed_over") for s in hc.loc[hc["rank"] < r_used, "station"] if s in disk]
        for csid, role in centres:
            pair_rows(hub_id, h, csid, role, hc, disk, series, rows, yrows)
        print(hub_id, sid, flush=True)
    out = pd.DataFrame(rows)
    out["abs_step_c"] = out["step_c"].abs()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, float_format="%.4f")
    pd.DataFrame(yrows).to_csv(OUT_Y, index=False, float_format="%.4f")
    show = out[out["neighbour"] != ""].sort_values("abs_step_c", ascending=False)
    print(show[["hub", "role", "station_name", "neighbour_name", "dist_km", "hours_h1", "hours_h2", "step_c",
                "sd_yearly_c", "yearly_min_c", "yearly_max_c", "max_year_jump_c", "max_year_jump_year"]]
          .to_string(index=False))
    return 0


def pair_rows(hub_id, h, sid, role, hc, disk, series, rows, yrows) -> None:
    """The rows of one center station (sid) of a hub against each of its neighbors."""
    if True:  # body kept at the indentation of the loop it came from, so the diff stays readable
        neigh = list(dict.fromkeys([s for s in hc["station"] if s != sid]
                                   + [s for s in rs.ALT_STATIONS.get(hub_id, []) if s != sid]))
        neigh = [s for s in neigh if s in disk]
        if not neigh:
            rows.append({"hub": hub_id, "in_paper1": bool(getattr(h, "in_paper1", True)), "role": role,
                         "station": sid, "neighbour": "", "note": "no other station within 60 km on disk"})
            return
        ms = rs.station_meta(sid)
        a = series(sid)
        for nid in neigh:
            mn = rs.station_meta(nid)
            b = series(nid)
            idx = a.index.intersection(b.index)
            solar = np.round(idx.hour + idx.minute / 60 + h.lon / 15.0) % 24
            idx = idx[np.isin(solar, list(AFTERNOON))]
            d = (a.loc[idx] - b.loc[idx]).astype(float)
            row = {"hub": hub_id, "in_paper1": bool(getattr(h, "in_paper1", True)), "role": role, "station": sid,
                   "station_name": ms["name"], "neighbour": nid, "neighbour_name": mn["name"],
                   "dist_km": round(km(ms["lat"], ms["lon"], mn["lat"], mn["lon"]), 1),
                   "elev_diff_m": round(ms["elev_m"] - mn["elev_m"], 1)}
            for k, (y0, y1) in HALVES.items():
                x = d[(d.index.year >= y0) & (d.index.year <= y1)]
                row[f"hours_{k}"] = int(x.size)
                row[f"mean_{k}_c"] = float(x.mean()) if x.size else np.nan
            yr = d[(d.index.year >= 2016) & (d.index.year <= 2024)]
            g = yr.groupby(yr.index.year).agg(["size", "mean"])
            g = g[g["size"] >= MIN_YEAR]
            row["years_with_mean"] = int(len(g))
            row["enough_hours"] = bool(row["hours_h1"] >= MIN_HALF and row["hours_h2"] >= MIN_HALF)
            ok = row["enough_hours"] and len(g) >= 3
            row["step_c"] = row["mean_h2_c"] - row["mean_h1_c"] if row["enough_hours"] else np.nan
            row["sd_yearly_c"] = float(g["mean"].std(ddof=1)) if ok else np.nan
            row["yearly_min_c"] = float(g["mean"].min()) if ok else np.nan
            row["yearly_max_c"] = float(g["mean"].max()) if ok else np.nan
            row["yearly_range_c"] = row["yearly_max_c"] - row["yearly_min_c"] if ok else np.nan
            jumps = g["mean"].diff()
            jumps = jumps[np.diff(np.r_[g.index.min() - 1, g.index]) == 1].dropna()   # consecutive years only
            if ok and len(jumps):
                j = jumps.abs().idxmax()
                row["max_year_jump_c"], row["max_year_jump_year"] = float(jumps.loc[j]), int(j)
            else:
                row["max_year_jump_c"], row["max_year_jump_year"] = np.nan, np.nan
            for y, r in g.iterrows():
                yrows.append({"hub": hub_id, "role": role, "station": sid, "neighbour": nid, "year": int(y),
                              "hours": int(r["size"]), "mean_diff_c": float(r["mean"])})
            row["note"] = ""
            rows.append(row)


if __name__ == "__main__":
    sys.exit(main())
