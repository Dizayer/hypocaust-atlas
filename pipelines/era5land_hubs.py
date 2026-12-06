"""Download hourly ERA5-Land point series for every benchmark hub from the Copernicus CDS
("reanalysis-era5-land-timeseries", Munoz-Sabater et al. 2021), then build one Parquet file per hub.

    python pipelines/era5land_hubs.py download [--hubs paris,dubai] [--start 2000-01-01 --end 2025-12-31]
    python pipelines/era5land_hubs.py build

Needs a CDS account and key in ~/.cdsapirc. The raw ZIP files are kept as downloaded
(data/raw/era5land/<hub>.zip) with a JSON note of the request; nothing is edited by hand.

The build step:
- reads t2m, d2m (K), sp (Pa), ssrd (J/m2 over the hour ending at valid_time), u10, v10 (m/s);
- converts to degC, W/m2 (ssrd / 3600) and wind speed;
- drops 29 February (every year has 8,760 hours);
- adds local_hour from the IANA time zone of the point (timezonefinder + zoneinfo);
- stores the grid point the CDS returned (lat/lon of the ERA5-Land cell).
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import io
import json
import sys
import time
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "era5land"
OUT = ROOT / "data" / "processed" / "era5land_hourly"
DATASET = "reanalysis-era5-land-timeseries"
VARIABLES = ["2m_temperature", "2m_dewpoint_temperature", "surface_pressure",
             "surface_solar_radiation_downwards", "10m_u_component_of_wind", "10m_v_component_of_wind"]


def load_hubs() -> list[dict]:
    return yaml.safe_load((ROOT / "configs" / "benchmark_hubs.yaml").read_text(encoding="utf-8"))["hubs"]


def download_one(hub: dict, start: str, end: str, force: bool = False) -> str:
    import cdsapi
    RAW.mkdir(parents=True, exist_ok=True)
    target = RAW / f"{hub['id']}.zip"
    if target.exists() and not force:
        return f"{hub['id']}: exists"
    request = {"variable": VARIABLES,
               "location": {"longitude": hub.get("era5land_lon") or hub["lon"],
                            "latitude": hub.get("era5land_lat") or hub["lat"]},
               "date": [f"{start}/{end}"], "data_format": "csv"}
    t0 = time.time()
    for attempt in range(3):
        try:
            c = cdsapi.Client(quiet=True, progress=False)
            c.retrieve(DATASET, request).download(str(target) + ".part")
            Path(str(target) + ".part").replace(target)
            break
        except Exception as exc:  # network or queue failure: retry
            if attempt == 2:
                return f"{hub['id']}: FAILED {exc!r}"
            time.sleep(30 * (attempt + 1))
    note = {"dataset": DATASET, "request": request,
            "downloaded_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
            "seconds": round(time.time() - t0, 1)}
    (RAW / f"{hub['id']}.request.json").write_text(json.dumps(note, indent=1), encoding="utf-8")
    return f"{hub['id']}: ok in {note['seconds']} s"


def _read_zip(path: Path) -> pd.DataFrame:
    frames = []
    grid = None
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith(".csv"):
                continue
            df = pd.read_csv(io.BytesIO(z.read(name)), parse_dates=["valid_time"])
            grid = (float(df["latitude"].iloc[0]), float(df["longitude"].iloc[0]))
            frames.append(df.drop(columns=["latitude", "longitude"]).set_index("valid_time"))
    out = pd.concat(frames, axis=1).sort_index()
    out.attrs["grid"] = grid
    return out


def build_one(hub: dict) -> dict:
    from timezonefinder import TimezoneFinder
    raw = _read_zip(RAW / f"{hub['id']}.zip")
    grid = raw.attrs["grid"]
    df = pd.DataFrame(index=raw.index.tz_localize("UTC"))
    df["t_amb_c"] = raw["t2m"].to_numpy() - 273.15
    df["t_dp_c"] = raw["d2m"].to_numpy() - 273.15
    df["p_baro_pa"] = raw["sp"].to_numpy()
    df["ghi_wm2"] = np.clip(raw["ssrd"].to_numpy() / 3600.0, 0.0, None)
    df["wind_ms"] = np.hypot(raw["u10"].to_numpy(), raw["v10"].to_numpy())
    n_missing = int(df.isna().any(axis=1).sum())
    df = df[~((df.index.month == 2) & (df.index.day == 29))]
    tzname = TimezoneFinder().timezone_at(lng=hub["lon"], lat=hub["lat"])
    local = df.index.tz_convert(ZoneInfo(tzname))
    df["local_hour"] = local.hour.astype("int8")
    df["local_date"] = local.date
    df.index.name = "timestamp_utc"
    OUT.mkdir(parents=True, exist_ok=True)
    df.to_parquet(OUT / f"{hub['id']}.parquet")
    years = sorted(set(df.index.year))
    full = [y for y in years if (df.index.year == y).sum() == 8760]
    return {"hub": hub["id"], "grid_lat": grid[0], "grid_lon": grid[1], "tz": tzname,
            "rows": len(df), "first": str(df.index[0]), "last": str(df.index[-1]),
            "full_years": f"{full[0]}-{full[-1]}" if full else "", "n_full_years": len(full),
            "rows_with_missing": n_missing,
            "t_max_c": round(float(df["t_amb_c"].max()), 2),
            "p_mean_pa": round(float(df["p_baro_pa"].mean()), 0)}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["download", "build"])
    ap.add_argument("--hubs", default="")
    ap.add_argument("--start", default="2000-01-01")
    ap.add_argument("--end", default="2025-12-31")
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--force", action="store_true")
    a = ap.parse_args(argv)
    hubs = load_hubs()
    if a.hubs:
        wanted = set(a.hubs.split(","))
        hubs = [h for h in hubs if h["id"] in wanted]
    if a.action == "download":
        with cf.ThreadPoolExecutor(a.workers) as ex:
            for msg in ex.map(lambda h: download_one(h, a.start, a.end, a.force), hubs):
                print(msg, flush=True)
    else:
        rows = [build_one(h) for h in hubs if (RAW / f"{h['id']}.zip").exists()]
        summary = pd.DataFrame(rows)
        OUT.mkdir(parents=True, exist_ok=True)
        old = OUT / "_summary.csv"
        if old.exists() and len(summary):   # a partial build updates its own rows only
            prev = pd.read_csv(old)
            summary = pd.concat([prev[~prev[prev.columns[0]].isin(summary[summary.columns[0]])], summary])
        summary.to_csv(OUT / "_summary.csv", index=False)
        print(summary.to_string(index=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
