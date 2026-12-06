"""Surface height and land fraction of an ERA5-Land cell, from the two invariant files ECMWF
publishes for ERA5-Land (0.1 degree; ECMWF Confluence page "ERA5-Land: data documentation",
attachments geo_1279l4_0.1x0.1.grib2_v4_unpack.nc and lsm_1279l4_0.1x0.1.grb_v4_unpack.nc),
stored in data/raw/era5land_static/.

Used to correct the station comparison for the height difference between the station and the
grid cell (lapse rate) and to flag coastal cells.
"""
from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import h5py
import numpy as np

G0 = 9.80665  # m/s2, standard gravity (geopotential to height)
STATIC = Path(__file__).resolve().parents[3] / "data" / "raw" / "era5land_static"


@lru_cache(maxsize=2)
def _field(name: str, var: str) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    with h5py.File(STATIC / name, "r") as f:
        return f["latitude"][:], f["longitude"][:], f[var][0]


def _nearest_lon(lo: np.ndarray, lon: float) -> int:
    """Index of the nearest longitude on a 0-360 grid, wrapping at 0/360."""
    d = np.abs(lo - (lon % 360.0))
    return int(np.argmin(np.minimum(d, 360.0 - d)))


def cell_static(lat: float, lon: float) -> dict:
    """Height (m) and land fraction of the ERA5-Land cell nearest to (lat, lon)."""
    la, lo, z = _field("geo_era5land.nc", "z")
    _, _, lsm = _field("lsm_era5land.nc", "lsm")
    i = int(np.argmin(np.abs(la - lat)))
    j = _nearest_lon(lo, lon)
    return {"cell_lat": float(la[i]), "cell_lon": float(lo[j]) if lo[j] <= 180 else float(lo[j] - 360),
            "z_cell_m": float(z[i, j] / G0), "land_frac": float(lsm[i, j])}


LAND_RULE_FRAC = 0.85  # at 0.90 the Singapore point would move to Johor, Malaysia (20 km)


def nearest_land_cell(lat: float, lon: float, min_frac: float = LAND_RULE_FRAC, max_km: float = 50.0) -> dict | None:
    """Nearest ERA5-Land cell whose land fraction is at least min_frac (rule used when the hub's own
    cell is less than half land), within max_km. Returns cell_static() plus the distance."""
    la, lo, lsm = _field("lsm_era5land.nc", "lsm")
    i0 = int(np.argmin(np.abs(la - lat)))
    j0 = _nearest_lon(lo, lon)
    best = None
    for di in range(-6, 7):
        for dj in range(-6, 7):
            i, j = i0 + di, (j0 + dj) % lo.size
            if lsm[i, j] < min_frac:
                continue
            clon = lo[j] if lo[j] <= 180 else lo[j] - 360
            dkm = 6371.0 * np.radians(1.0) * np.hypot(la[i] - lat, (clon - lon) * np.cos(np.radians(lat)))
            if dkm <= max_km and (best is None or dkm < best[0]):
                best = (dkm, float(la[i]), float(clon))
    if best is None:
        return None
    out = cell_static(best[1], best[2])
    out["dist_km"] = round(best[0], 1)
    return out
