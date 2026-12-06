"""Daily CMIP6 maximum and minimum temperature at each hub, from NASA NEX-GDDP-CMIP6 v2.0
(Thrasher et al. 2022, Scientific Data 9, 262; doi:10.1038/s41597-022-01393-4), read through the
NetCDF Subset Service of NASA's NCCS THREDDS server, so no global file is downloaded.

    python pipelines/nex_futures.py download [--workers 4]
    python pipelines/nex_futures.py build

Why NEX and not ISIMIP3b: the source first chosen for this study, ISIMIP3b (point extraction on
files.isimip.org), kept a single test job queued for more than an hour on 27 Nov 2026.
NEX-GDDP-CMIP6 has the same five models and SSP2-4.5.

Scope (about 11,500 requests of one regional box and one year each):
- models: GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0, UKESM1-0-LL (the ISIMIP3b primary set);
- baseline 2000-2025, the same years as the observed weather: historical 2000-2014 followed by each
  scenario's own 2015-2025; future 2036-2055 (20 years around 2045), for SSP2-4.5 and SSP5-8.5.
  Windows of 20 years or more, as in Cannon et al. (2015, 30 years) and IPCC AR6 (20-year slices); the
  first plan (2005-2014 against 2041-2050) gave about three days per month above the 99th percentile;
- variables: tasmax, tasmin (daily, K) and hurs (daily near-surface relative humidity, %).
The series are used only as change factors (future minus baseline within the same model and scenario).

Hubs are grouped into regional boxes (each at most 27 deg by 32 deg); one request returns a box,
and the cell nearest to each hub's weather point is kept. NEX files carry a per-file license
attribute (cmip6_license: CC BY-SA 4.0 in the files checked, one year of each run); NASA's registry page
says that all NEX-GDDP-CMIP6 outputs have been under CC0 since September 2022 (LICENSE-DATA.md). The raw values
are not kept in this repository: this pipeline downloads them again.

Calendars differ by model (365-day, Gregorian, 360-day for UKESM1-0-LL); the month of each day is
taken from the model's own calendar.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import io
import sys
import time
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hypocaust_atlas.config import load_hubs  # noqa: E402

RAW = ROOT / "data" / "raw" / "nex"
OUT = ROOT / "data" / "processed" / "nex"
NCSS = "https://ds.nccs.nasa.gov/thredds/ncss/grid/AMES/NEX/GDDP-CMIP6"
MODELS = {"GFDL-ESM4": ("r1i1p1f1", "gr1"), "IPSL-CM6A-LR": ("r1i1p1f1", "gr"),
          "MPI-ESM1-2-HR": ("r1i1p1f1", "gn"), "MRI-ESM2-0": ("r1i1p1f1", "gn"),
          "UKESM1-0-LL": ("r1i1p1f2", "gn")}
BASE_YEARS = range(2000, 2026)
FUTURE_YEARS = range(2036, 2056)
EXPERIMENTS = {"historical": range(2000, 2015),
               "ssp245": list(range(2015, 2026)) + list(FUTURE_YEARS),
               "ssp585": list(range(2015, 2026)) + list(FUTURE_YEARS)}
VARIABLES = ["tasmax", "tasmin", "hurs"]
UNITS_OFFSET = {"tasmax": -273.15, "tasmin": -273.15, "hurs": 0.0}   # K to degC; % kept
MAX_SPAN = (27.0, 32.0)   # deg lat, deg lon of a regional box
PAD = 0.3                 # deg around the hubs of a box


def hub_points() -> list[tuple[str, float, float]]:
    return [(h.id, h.era5land_lat or h.lat, h.era5land_lon or h.lon) for h in load_hubs()]


def groups() -> list[list[tuple[str, float, float]]]:
    gs: list[list] = []
    for p in sorted(hub_points(), key=lambda p: (p[2], p[1])):
        for g in gs:
            la = [x[1] for x in g] + [p[1]]
            lo = [x[2] for x in g] + [p[2]]
            if max(la) - min(la) <= MAX_SPAN[0] and max(lo) - min(lo) <= MAX_SPAN[1]:
                g.append(p)
                break
        else:
            gs.append([p])
    # A box that crosses 0 deg longitude comes back from the server with its longitude axis
    # relabelled from the request's west edge (seen 27 Nov 2026 on the European box: labels
    # -6.71 + 0.25 k instead of the native x.125 / x.375 / ...), so the cell pick cannot be trusted.
    # Split such a box: the west part keeps its index, the east part is added at the end, so the
    # files of the other boxes keep their names.
    extra = []
    for i, g in enumerate(gs):
        lo = [x[2] for x in g]
        if min(lo) < 0 < max(lo):
            gs[i] = [x for x in g if x[2] < 0]
            extra.append([x for x in g if x[2] >= 0])
    return gs + extra


def month_of_day(n_days: int, year: int) -> np.ndarray:
    idx = np.arange(n_days)
    if n_days == 360:
        return idx // 30 + 1
    start = np.datetime64(f"{year}-01-01")
    if n_days == 365:   # no-leap calendar: use a non-leap year
        start = np.datetime64("2001-01-01")
    d = start + idx.astype("timedelta64[D]")
    return d.astype("datetime64[M]").astype(int) % 12 + 1


def url(model: str, exp: str, var: str, year: int, box: tuple[float, float, float, float]) -> str:
    member, grid = MODELS[model]
    f = f"{var}_day_{model}_{exp}_{member}_{grid}_{year}_v2.0.nc"
    n, s, w, e = box
    return (f"{NCSS}/{model}/{exp}/{member}/{var}/{f}?var={var}&north={n:.2f}&south={s:.2f}"
            f"&west={w:.2f}&east={e:.2f}&temporal=all&accept=netcdf4")


def fetch(job: tuple) -> str:
    model, exp, var, year, gi, g = job
    target = RAW / f"{model}_{exp}_{var}_{year}_g{gi:02d}.npz"
    if target.exists():
        return "exists"
    box = (max(x[1] for x in g) + PAD, min(x[1] for x in g) - PAD,
           min(x[2] for x in g) - PAD, max(x[2] for x in g) + PAD)
    for attempt in range(5):
        try:
            r = requests.get(url(model, exp, var, year, box), timeout=600)
            r.raise_for_status()
            with h5py.File(io.BytesIO(r.content), "r") as h:
                lat, lon, v = h["lat"][:], h["lon"][:], h[var]
                lon180 = np.where(lon > 180, lon - 360, lon)
                out = {"month": month_of_day(v.shape[0], year)}
                frac = np.round((lon180 % 0.25) / 0.25, 3)   # native grid: centres at k*0.25 + 0.125
                if not np.all(np.isin(frac, (0.5,))):
                    raise ValueError(f"longitudes are not native NEX cell centres: {lon180[:3]}")
                for hid, la, lo in g:
                    i, j = int(np.argmin(np.abs(lat - la))), int(np.argmin(np.abs(lon180 - lo)))
                    out[hid] = v[:, i, j].astype("float32")
                    out[f"{hid}__cell"] = np.array([lat[i], lon180[j]])
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp = target.with_name(target.stem + ".part.npz")
            np.savez(tmp, **out)
            tmp.replace(target)   # a stopped run never leaves a half-written file under the final name
            return "ok"
        except Exception as ex:  # noqa: BLE001
            if attempt == 4:
                return f"FAILED {target.name}: {ex}"
            time.sleep(10 * (attempt + 1))
    return "FAILED"


def download(workers: int) -> None:
    gs = groups()
    print(f"{len(gs)} regional boxes:", [[x[0] for x in g] for g in gs], flush=True)
    # temperatures first, so the change factors of the main run are complete before the humidity
    jobs = [(m, e, v, y, gi, g) for v in VARIABLES for m in MODELS for e, yrs in EXPERIMENTS.items()
            for y in yrs for gi, g in enumerate(gs)]
    t0, done = time.time(), 0
    with cf.ThreadPoolExecutor(workers) as ex:
        for msg in ex.map(fetch, jobs):
            done += 1
            if msg.startswith("FAILED"):
                print(msg, flush=True)
            if done % 50 == 0:
                print(f"{done}/{len(jobs)} in {time.time() - t0:.0f} s", flush=True)
    print("done", len(jobs), f"{time.time() - t0:.0f} s")


def build() -> None:
    """One long table per hub: model, experiment, year, month, var, value (degC for tasmax and
    tasmin, % for hurs), and the NEX cell in _cells.csv."""
    gs = groups()
    OUT.mkdir(parents=True, exist_ok=True)
    cells = []
    for gi, g in enumerate(gs):
        for hid, _, _ in g:
            frames = []
            for m in MODELS:
                for e, yrs in EXPERIMENTS.items():
                    for v in VARIABLES:
                        for y in yrs:
                            z = np.load(RAW / f"{m}_{e}_{v}_{y}_g{gi:02d}.npz")
                            frames.append(pd.DataFrame({"model": m, "experiment": e, "year": y, "var": v,
                                                        "month": z["month"],
                                                        "value": z[hid] + UNITS_OFFSET[v]}))
            df = pd.concat(frames, ignore_index=True)
            df.to_parquet(OUT / f"{hid}.parquet")
            c = np.load(RAW / f"{next(iter(MODELS))}_historical_tasmax_2005_g{gi:02d}.npz")[f"{hid}__cell"]
            cells.append({"hub": hid, "nex_lat": float(c[0]), "nex_lon": float(c[1]), "rows": len(df)})
    pd.DataFrame(cells).to_csv(OUT / "_cells.csv", index=False)
    print(pd.DataFrame(cells).to_string(index=False))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["download", "build", "groups"])
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    if a.action == "download":
        download(a.workers)
    elif a.action == "build":
        build()
    else:
        for g in groups():
            print([x[0] for x in g])
