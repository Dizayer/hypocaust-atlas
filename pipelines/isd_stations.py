"""Station ground truth from the NOAA Integrated Surface Database (ISD, "global-hourly"), read from
NOAA's public copy on AWS (s3://noaa-global-hourly-pds, no account needed).

    python pipelines/isd_stations.py select     # three best-scored stations per hub with 2016-2024 records
    python pipelines/isd_stations.py download   # one CSV per station and year
    python pipelines/isd_stations.py build      # hourly Parquet per hub (TMP, DEW, quality-filtered)

Selection: stations from isd-history.csv whose record covers 2016-01-01 to 2024-12-31 (the ISD history file stops in August 2025, when NOAA moved hourly station data to GHCNh), within
MAX_KM of the hub. Each is scored by its distance plus its elevation difference to the hub (1 km of
distance = 10 m of elevation, when the hub elevation is known), and the three best-scored are written
to data/processed/isd/stations.csv with their rank. build then keeps, per hub, the first of them in rank
order (a station in PREFER first) whose 2016-2024 hourly coverage reaches min_coverage (0.7); if none
does, the best-covered one if it reaches FALLBACK_COVERAGE, flagged low_coverage; otherwise none. So the
station kept is not always the nearest one. The choice is written to data/processed/isd/stations_used.csv.

Parsing: TMP and DEW are "+dddd,q" in tenths of degC; values 9999 are missing; quality codes kept:
0, 1, 4, 5, 9, A, C, I, M, P, R, U (the passed / estimated / unchecked codes of the ISD manual);
2, 3, 6, 7 (suspect, erroneous) are dropped. Reports of any type are used; for each UTC hour the
report closest to the full hour within +/- 30 minutes is kept.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import io
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "isd"
OUT = ROOT / "data" / "processed" / "isd"
HISTORY_URL = "https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv"
# NCEI planned to stop its own ISD downloads (NESDIS notice of 23 Jun 2026); a copy of the station list is at
# https://noaa-isd-pds.s3.amazonaws.com/isd-history.csv (both answered on 1 Dec 2026)
BUCKET_URL = "https://noaa-global-hourly-pds.s3.amazonaws.com/{year}/{station}.csv"
YEARS = range(2016, 2026)
MAX_KM = 60.0  # beyond this no station is used
GOOD_Q = set("01459ACIMPRU")
FALLBACK_COVERAGE = 0.4  # a hub whose stations all cover less than this has no station check
# Stations tried first, by hand, with the reason (the automatic pick is not representative).
PREFER = {
    "chicago": ("72534014819", "the nearest station, Northerly Island, stands on the Lake Michigan shore; "
                               "Midway airport is 15 km inland"),
    "ashburn": ("72403093738", "Leesburg, the best-scored station, drifts against both its neighbors, Washington "
                               "Dulles and Gaithersburg (neighbour_check.py); Dulles, the second, is used instead"),
}


def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = np.radians(lat1), np.radians(lat2)
    dphi = p2 - p1
    dl = np.radians(lon2 - lon1)
    a = np.sin(dphi / 2) ** 2 + np.cos(p1) * np.cos(p2) * np.sin(dl / 2) ** 2
    return 2 * r * np.arcsin(np.sqrt(a))


def hubs() -> list[dict]:
    return yaml.safe_load((ROOT / "configs" / "benchmark_hubs.yaml").read_text(encoding="utf-8"))["hubs"]


def select() -> pd.DataFrame:
    RAW.mkdir(parents=True, exist_ok=True)
    hist_path = RAW / "isd-history.csv"
    if not hist_path.exists():
        hist_path.write_bytes(requests.get(HISTORY_URL, timeout=120).content)
    h = pd.read_csv(hist_path, dtype={"USAF": str, "WBAN": str})
    h = h.dropna(subset=["LAT", "LON"])
    h = h[(h["BEGIN"] <= 20160101) & (h["END"] >= 20241231)]
    h = h[~((h["LAT"] == 0) & (h["LON"] == 0))]
    rows = []
    for hub in hubs():
        dist = haversine_km(hub["lat"], hub["lon"], h["LAT"].to_numpy(), h["LON"].to_numpy())
        cand = h.assign(dist_km=dist)
        cand = cand[cand["dist_km"] <= MAX_KM].copy()
        # score: 1 km of distance = 10 m of elevation difference (when the hub elevation is known)
        if hub.get("elev_m_blueprint") is not None:
            cand["score"] = cand["dist_km"] + (cand["ELEV(M)"] - hub["elev_m_blueprint"]).abs() / 10.0
        else:
            cand["score"] = cand["dist_km"]
        cand = cand.sort_values("score").head(3)
        for rank, (_, c) in enumerate(cand.iterrows()):
            rows.append({"hub": hub["id"], "rank": rank, "station": c["USAF"] + c["WBAN"], "name": c["STATION NAME"],
                         "lat": c["LAT"], "lon": c["LON"], "elev_m": c["ELEV(M)"],
                         "hub_elev_m": hub.get("elev_m_blueprint"),
                         "dist_km": round(float(c["dist_km"]), 1), "score": round(float(c["score"]), 1)})
    out = pd.DataFrame(rows)
    OUT.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT / "stations.csv", index=False)
    return out


def _download(station: str, year: int) -> str:
    target = RAW / str(year) / f"{station}.csv"
    if target.exists() and target.stat().st_size > 0:
        return "exists"
    target.parent.mkdir(parents=True, exist_ok=True)
    r = requests.get(BUCKET_URL.format(year=year, station=station), timeout=300)
    if r.status_code != 200:
        return f"{station} {year}: HTTP {r.status_code}"
    target.write_bytes(r.content)
    return "ok"


def download() -> None:
    st = pd.read_csv(OUT / "stations.csv", dtype={"station": str})
    jobs = [(s, y) for s in st.loc[st["rank"] <= 2, "station"].dropna() for y in YEARS]
    with cf.ThreadPoolExecutor(8) as ex:
        for msg in ex.map(lambda j: _download(*j), jobs):
            if msg not in ("ok", "exists"):
                print(msg, flush=True)


def _parse_field(series: pd.Series) -> np.ndarray:
    parts = series.astype(str).str.split(",", n=1, expand=True)
    val = pd.to_numeric(parts[0], errors="coerce").to_numpy(dtype=float)
    q = parts[1].fillna("9").str[0].to_numpy()
    bad = (np.abs(val) >= 9999) | ~np.isin(q, list(GOOD_Q))
    val = val / 10.0
    val[bad] = np.nan
    return val


def build_station(station: str) -> pd.DataFrame:
    frames = []
    for y in YEARS:
        p = RAW / str(y) / f"{station}.csv"
        if not p.exists():
            continue
        df = pd.read_csv(p, usecols=["DATE", "TMP", "DEW", "REPORT_TYPE"], dtype=str, low_memory=False)
        frames.append(df)
    df = pd.concat(frames, ignore_index=True)
    t = pd.to_datetime(df["DATE"], utc=True)
    out = pd.DataFrame({"time": t, "t_c": _parse_field(df["TMP"]), "td_c": _parse_field(df["DEW"])})
    out = out.dropna(subset=["t_c"])
    out["hour"] = out["time"].dt.round("h")
    out["offset"] = (out["time"] - out["hour"]).abs()
    out = out[out["offset"] <= pd.Timedelta(minutes=30)].sort_values(["hour", "offset"])
    out = out.drop_duplicates("hour").set_index("hour")[["t_c", "td_c"]]
    out.index.name = "timestamp_utc"
    return out


def build(min_coverage: float = 0.7) -> None:
    """Keep, per hub, the best-scored station whose 2016-2024 hourly coverage is at least min_coverage."""
    st = pd.read_csv(OUT / "stations.csv", dtype={"station": str})
    chosen = []
    for hub, grp in st[st["rank"] <= 2].groupby("hub", sort=False):
        tried = []
        grp = grp.sort_values("rank")
        if hub in PREFER:
            grp = pd.concat([grp[grp["station"] == PREFER[hub][0]], grp[grp["station"] != PREFER[hub][0]]])
        for _, r in grp.iterrows():
            if not any((RAW / str(y) / f"{r['station']}.csv").exists() for y in YEARS):
                continue
            df = build_station(r["station"])
            n_ref = int(((df.index.year >= 2016) & (df.index.year <= 2024)).sum())
            cov = n_ref / (9 * 8766)
            tried.append((cov, r, df))
            if cov >= min_coverage:
                break
        good = [t for t in tried if t[0] >= min_coverage]
        # fallback: no candidate reaches min_coverage -> best coverage if at least FALLBACK_COVERAGE (flagged)
        pick = good[0] if good else (max(tried, key=lambda t: t[0]) if tried else None)
        if pick is None or pick[0] < FALLBACK_COVERAGE:
            chosen.append({"hub": hub, "station": None})
            continue
        cov, r, df = pick
        df.to_parquet(OUT / f"{hub}.parquet")
        chosen.append(dict(r, hours=len(df), coverage_2016_2024=round(cov, 3), low_coverage=not good,
                           t_max_c=float(df["t_c"].max()), note=PREFER.get(hub, ("", ""))[1]))
    out = pd.DataFrame(chosen)
    out.to_csv(OUT / "stations_used.csv", index=False)
    print(out.to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["select", "download", "build"])
    a = ap.parse_args()
    if a.action == "select":
        print(select().to_string(index=False))
    elif a.action == "download":
        download()
    else:
        build()
