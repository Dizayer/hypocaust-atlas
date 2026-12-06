"""Global 0.25-degree dry-cooling stress maps, streamed hour by hour from the public ERA5 copy on
Google Cloud (ARCO-ERA5, Carver et al. 2023; gs://gcp-public-data-arco-era5), 2016-2025.

    python pipelines/global_era5_stream.py [--years 2016-2025] [--workers 24]

Nothing global is stored: each hourly 2 m temperature field (2.3 MB) is read, decoded and folded
into per-cell yearly accumulators, then dropped. Output: data/processed/global/era5_025_<year>.npz.

Simplifications, stated in the paper:
- ERA5 (0.25 deg, about 28 km), not ERA5-Land (0.1 deg): the maps are a global screen; the hub
  results use ERA5-Land and stations.
- Surface pressure is the standard-atmosphere pressure at the ERA5 surface height (geopotential /
  g0); air density then follows the hourly temperature. The hourly weather swing of pressure
  (about +/- 2 %) is ignored.
- Dry cooling only (no humidity is read), no UHI, no curfew.
- Local time is solar time, round(lon / 15) hours from UTC (only CHP uses it).
- Land cells between 60 S and 75 N with land fraction >= 0.5.
"""
from __future__ import annotations

import argparse
import concurrent.futures as cf
import sys
import time
from datetime import datetime, timedelta
from pathlib import Path

import numcodecs
import numpy as np
import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hypocaust_atlas.config import build_chain, load_defaults  # noqa: E402

BASE = "https://storage.googleapis.com/gcp-public-data-arco-era5/ar/full_37-1h-0p25deg-chunk-1.zarr-v3"
OUT = ROOT / "data" / "processed" / "global"
EPOCH = datetime(1900, 1, 1)
CASES = {"B_water": ("B_baseline", "water"), "A_water": ("A_compact", "water"),
         "C_water": ("C_oversized", "water"), "B_pg35": ("B_baseline", "pg35")}
_blosc = numcodecs.Blosc()
_session = requests.Session()


def fetch(var: str, key: str, shape: tuple[int, ...]) -> np.ndarray:
    for attempt in range(5):
        try:
            r = _session.get(f"{BASE}/{var}/{key}", timeout=60)
            r.raise_for_status()
            return np.frombuffer(_blosc.decode(r.content), dtype="<f4").reshape(shape)
        except Exception:
            if attempt == 4:
                raise
            time.sleep(2 * (attempt + 1))
    raise RuntimeError


def statics():
    lat = fetch("latitude", "0", (721,))
    lon = fetch("longitude", "0", (1440,))
    k = f"{int((datetime(2020, 1, 1) - EPOCH).total_seconds() // 3600)}.0.0"   # time-invariant fields
    z = fetch("geopotential_at_surface", k, (1, 721, 1440))[0] / 9.80665
    lsm = fetch("land_sea_mask", k, (1, 721, 1440))[0]
    lat2 = np.repeat(lat[:, None], 1440, axis=1)
    land = (lsm >= 0.5) & (lat2 >= -60) & (lat2 <= 75)
    return lat, lon, z, lsm, land


def stack_tables(d):
    """Full-load approach stack S(rho) for each case, tabulated on a density grid."""
    rho = np.linspace(0.55, 1.55, 401)
    return rho, {k: build_chain(d, a, f).stack_k(rho, 1.0) for k, (a, f) in CASES.items()}


class Accumulator:
    """Yearly dry metrics of one plant on many cells, folded in one hour at a time (no hourly storage).
    Same definitions as module1_climate.metrics (tests/test_global_stream.py checks the two agree):
    AEH, CDDH (K h, reported as kh by the caller's naming), E_def (MWh per MW of IT), PTDF and CHP."""

    def __init__(self, n: int, stack_table: np.ndarray, rho_grid: np.ndarray, t_lim: float, phi: float, m):
        self.tab, self.rho_grid, self.t_lim, self.phi, self.m = stack_table, rho_grid, t_lim, phi, m
        self.aeh = np.zeros(n, np.int32)
        self.cddh, self.edef, self.ptdf = np.zeros(n), np.zeros(n), np.zeros(n)
        self.day_def, self.night_sp = np.zeros(n), np.zeros(n)
        self.day_sev, self.run, self.chp = np.zeros(n, np.int16), np.zeros(n, np.int16), np.zeros(n, np.int16)
        self.have_day = np.zeros(n, bool)

    def update(self, tc: np.ndarray, rho: np.ndarray, h_loc: np.ndarray) -> None:
        m = self.m
        is_day = (h_loc >= m.day_start_local_hour) & (h_loc < m.day_end_local_hour)
        new_day = h_loc == m.day_start_local_hour
        s = np.interp(rho, self.rho_grid, self.tab)
        fu = (self.t_lim - tc) / s
        f = np.clip(fu, 0.0, 1.0)
        deficit = 1.0 - f
        self.aeh += f < 1.0 - 1e-9
        self.cddh += np.maximum(0.0, tc - (self.t_lim - s))
        self.edef += deficit * self.phi
        self.ptdf = np.maximum(self.ptdf, deficit)
        # close the previous day+night where the local day starts
        close = new_day & self.have_day
        stress = close & (self.day_sev >= m.severe_hours_per_day) & (self.night_sp < self.day_def)
        self.run = np.where(close, np.where(stress, self.run + 1, 0), self.run)
        self.chp = np.maximum(self.chp, self.run)
        self.day_def = np.where(new_day, 0.0, self.day_def)
        self.night_sp = np.where(new_day, 0.0, self.night_sp)
        self.day_sev = np.where(new_day, 0, self.day_sev)
        self.have_day |= new_day
        self.day_def += np.where(is_day, deficit * self.phi, 0.0)
        self.day_sev += (is_day & (f < m.severe_deficit_f)).astype(np.int16)
        self.night_sp += np.where(~is_day, np.maximum(0.0, fu - 1.0) * self.phi, 0.0)

    def result(self) -> dict[str, np.ndarray]:
        return {"aeh_h": self.aeh, "cddh_kh": self.cddh, "edef_mwh": self.edef,
                "ptdf_max_pct": 100.0 * self.ptdf, "chp_days": self.chp}


def run_year(year: int, workers: int, st, d, start: datetime | None = None, max_hours: int | None = None,
             tag: str = "") -> None:
    lat, lon, z, lsm, land = st
    idx = np.flatnonzero(land.ravel())
    zc = z.ravel()[idx]
    p = 101325.0 * (1.0 - 2.25577e-5 * zc) ** 5.25588
    lonc = np.repeat(lon[None, :], 721, axis=0).ravel()[idx]
    off = np.round(np.where(lonc > 180, lonc - 360, lonc) / 15.0).astype(int)
    rho_grid, tables = stack_tables(d)
    t_lim = d.rack.t_tcs_max_c - d.rack.dT_ctrl_k
    phi = {k: d.archetypes[a].phi_liq for k, (a, _) in CASES.items()}
    n = idx.size
    accs = {k: Accumulator(n, tables[k], rho_grid, t_lim, phi[k], d.metrics) for k in CASES}
    tmax = np.full(n, -np.inf)
    hours = []
    t = start or datetime(year, 1, 1)
    while t.year == year and (max_hours is None or len(hours) < max_hours):
        if not (t.month == 2 and t.day == 29):
            hours.append(t)
        t += timedelta(hours=1)
    keys = [f"{int((h - EPOCH).total_seconds() // 3600)}.0.0" for h in hours]
    t0 = time.time()
    with cf.ThreadPoolExecutor(workers) as ex:
        for h, field in zip(hours, ex.map(lambda k: fetch("2m_temperature", k, (721, 1440)), keys)):
            tc = field.ravel()[idx] - 273.15
            tmax = np.maximum(tmax, tc)
            rho = p / (287.058 * (tc + 273.15))
            h_loc = (h.hour + off) % 24
            for k in CASES:
                accs[k].update(tc, rho, h_loc)
            if h.hour == 0 and h.day == 1:
                print(year, h.month, f"{time.time() - t0:.0f} s", flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    out = {"idx": idx, "lat": lat, "lon": lon, "z_m": zc, "t_max_c": tmax}
    for k in CASES:
        for name, v in accs[k].result().items():
            out[f"{k}_{name}"] = v
    np.savez_compressed(OUT / f"era5_025_{year}{tag}.npz", **out)
    print(year, "done", f"{time.time() - t0:.0f} s", flush=True)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", default="2016-2025")
    ap.add_argument("--workers", type=int, default=24)
    a = ap.parse_args(argv)
    y0, y1 = (int(x) for x in a.years.split("-"))
    d = load_defaults()
    st = statics()
    for y in range(y0, y1 + 1):
        if (OUT / f"era5_025_{y}.npz").exists():
            print(y, "exists")
            continue
        run_year(y, a.workers, st, d)
    return 0


if __name__ == "__main__":
    sys.exit(main())
