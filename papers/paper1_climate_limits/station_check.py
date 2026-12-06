"""How far ERA5-Land is from the NOAA ISD station kept at each hub, with the weight on the hot
tail that decides the limits.

    python papers/paper1_climate_limits/station_check.py

Three comparisons per hub, each on the hours both series have:
1. raw ERA5-Land against the station, 2016-2024;
2. the same after a lapse-rate correction for the height difference between the station and the
   ERA5-Land cell (6.5 K/km, the standard-atmosphere lapse rate; near-surface lapse rates vary, so
   this only shows how much of the gap height can explain);
3. the station adjustment (monthly quantile mapping, validation.station_adjust) fitted on 2016-2020
   and tested on 2021-2024, so the test hours were not used in the fit.

Flags: station farther than 20 km, |height difference| above 100 m, ERA5-Land cell with a land
fraction below 0.9 (coast), station coverage below 0.7.

The ceiling for the exceedance counts is the dry, water, archetype-B ceiling at sea level (33.5 degC),
used only to compare the series. Writes results/station_check.csv.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))

from hypocaust_atlas.config import load_hubs  # noqa: E402
from hypocaust_atlas.module1_climate.statics import cell_static  # noqa: E402
from hypocaust_atlas.module1_climate.validation import overlap, station_adjust, stats  # noqa: E402

ERA = ROOT / "data" / "processed" / "era5land_hourly"
ISD = ROOT / "data" / "processed" / "isd"
CEILING_B_WATER_C = 33.5
LAPSE_K_PER_M = 0.0065
FIT, TEST = (2016, 2020), (2021, 2024)


def main() -> int:
    used = pd.read_csv(ISD / "stations_used.csv", dtype={"station": str}).set_index("hub")
    rows = []
    for hub in load_hubs():
        e, s = ERA / f"{hub.id}.parquet", ISD / f"{hub.id}.parquet"
        if not (e.exists() and s.exists()):
            rows.append({"hub": hub.id, "note": "no ERA5-Land file" if not e.exists() else "no station"})
            continue
        era, sta = pd.read_parquet(e), pd.read_parquet(s)
        if era["t_amb_c"].isna().all():
            rows.append({"hub": hub.id, "note": "ERA5-Land cell has no land data"})
            continue
        u = used.loc[hub.id]
        cs = cell_static(hub.era5land_lat or hub.lat, hub.era5land_lon or hub.lon)
        dz = float(u["elev_m"]) - cs["z_cell_m"]          # station minus cell, m
        r = {"hub": hub.id, "station": u["station"], "station_name": u["name"], "dist_km": u["dist_km"],
             "z_station_m": u["elev_m"], **cs, "dz_station_minus_cell_m": round(dz, 1),
             "coverage": u["coverage_2016_2024"]}
        # 1. raw
        j = overlap(era, sta)
        r.update({f"raw_{k}": v for k, v in stats(j, CEILING_B_WATER_C).items()})
        # 2. lapse-corrected (ERA5-Land moved to the station height)
        jl = j.copy()
        jl["t_amb_c"] = jl["t_amb_c"] - LAPSE_K_PER_M * dz
        r.update({f"lapse_{k}": v for k, v in stats(jl, CEILING_B_WATER_C).items()
                  if k in ("bias_k", "bias_hot99_k", "bias_yearmax_k", "hours_above_ceiling_era5")})
        # 3. station adjustment, fitted on FIT, tested on TEST
        adj = era.copy()
        adj["t_amb_c"] = station_adjust(era, sta, years=FIT).to_numpy()
        jt_raw = overlap(era, sta, years=TEST)
        jt_adj = overlap(adj, sta, years=TEST)
        st_raw, st_adj = stats(jt_raw, CEILING_B_WATER_C), stats(jt_adj, CEILING_B_WATER_C)
        r.update({"test_raw_bias_hot99_k": st_raw["bias_hot99_k"], "test_adj_bias_hot99_k": st_adj["bias_hot99_k"],
                  "test_raw_bias_yearmax_k": st_raw["bias_yearmax_k"], "test_adj_bias_yearmax_k": st_adj["bias_yearmax_k"],
                  "test_hours_station": st_adj["hours_above_ceiling_station"],
                  "test_hours_raw": st_raw["hours_above_ceiling_era5"],
                  "test_hours_adj": st_adj["hours_above_ceiling_era5"],
                  "test_adj_rmse_k": st_adj["rmse_k"]})
        r["flag_far"] = bool(u["dist_km"] > 20)
        r["flag_dz"] = bool(abs(dz) > 100)
        r["flag_coast"] = bool(cs["land_frac"] < 0.9)
        r["flag_low_coverage"] = bool(u["coverage_2016_2024"] < 0.7)
        rows.append(r)
    out = pd.DataFrame(rows)
    target = HERE / "results" / "station_check.csv"
    target.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(target, index=False, float_format="%.3f")
    show = ["hub", "dist_km", "dz_station_minus_cell_m", "land_frac", "raw_bias_hot99_k", "lapse_bias_hot99_k",
            "raw_hours_above_ceiling_era5", "lapse_hours_above_ceiling_era5", "raw_hours_above_ceiling_station",
            "test_hours_raw", "test_hours_adj", "test_hours_station", "test_raw_bias_yearmax_k",
            "test_adj_bias_yearmax_k"]
    with pd.option_context("display.width", 250, "display.max_columns", 30):
        print(out[[c for c in show if c in out]].round(2).to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
