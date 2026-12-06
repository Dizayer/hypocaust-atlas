"""Every ISD station within 60 km of the hubs whose chosen station is weak, not only the three best-scored.

    python papers/paper1_climate_limits/station_candidates.py [--hubs johannesburg,olkaria]

pipelines/isd_stations.py tries only the three best-scored candidates of each hub. For the hubs with
no station reaching 70 % of the hours, this script lists all candidates whose record spans 2016-2024,
downloads their 2016-2024 files (same source and parsing as the pipeline) and gives each one's coverage,
distance and height difference. Writes results/station_candidates.csv. Without it, "Johannesburg has
no such station" would rest on the top three candidates only.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "pipelines"))
import isd_stations as isd  # noqa: E402

RES = HERE / "results"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hubs", default="johannesburg,olkaria")
    a = ap.parse_args(argv)
    want = set(a.hubs.split(","))
    h = pd.read_csv(isd.RAW / "isd-history.csv", dtype={"USAF": str, "WBAN": str}).dropna(subset=["LAT", "LON"])
    h = h[(h["BEGIN"] <= 20160101) & (h["END"] >= 20241231) & ~((h["LAT"] == 0) & (h["LON"] == 0))]
    rows = []
    for hub in isd.hubs():
        if hub["id"] not in want:
            continue
        dist = isd.haversine_km(hub["lat"], hub["lon"], h["LAT"].to_numpy(), h["LON"].to_numpy())
        cand = h.assign(dist_km=dist)
        cand = cand[cand["dist_km"] <= isd.MAX_KM]
        for _, c in cand.iterrows():
            st = c["USAF"] + c["WBAN"]
            for y in range(2016, 2025):
                isd._download(st, y)
            try:
                df = isd.build_station(st)
                n_ref = int(((df.index.year >= 2016) & (df.index.year <= 2024)).sum())
            except ValueError:            # no file could be read
                n_ref = 0
            elev = hub.get("elev_m_blueprint")
            rows.append({"hub": hub["id"], "station": st, "name": c["STATION NAME"], "dist_km": round(float(c["dist_km"]), 1),
                         "elev_m": c["ELEV(M)"], "hub_elev_m": elev,
                         "dh_m": None if elev is None else round(float(c["ELEV(M)"] - elev), 0),
                         "hours_2016_2024": n_ref, "coverage_2016_2024": round(n_ref / (9 * 8766), 3)})
    out = pd.DataFrame(rows).sort_values(["hub", "dist_km"])
    RES.mkdir(exist_ok=True)
    out.to_csv(RES / "station_candidates.csv", index=False)
    print(out.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
