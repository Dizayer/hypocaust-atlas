"""Summary of the global 0.25-degree screen (pipelines/global_era5_stream.py), 2016-2025.

    python papers/paper1_climate_limits/global_summary.py            # needs all ten years
    python papers/paper1_climate_limits/global_summary.py --partial  # preview, writes *_partial files

Per land cell (land fraction >= 0.5, 60 S to 75 N), the yearly metrics of each dry case are reduced
over the ten years to the median year (per metric) and the worst year. Land shares are weighted by
cos(latitude), so they are shares of the land area in the screen, not of the cell count.

The hub check compares, at each of the 34 sites, the nearest screened land cell with the site's own
results for 2016-2025 (B with water, dry): raw ERA5-Land and the station basis.

Outputs: results/global_summary.json, results/global_hub_compare.csv, results/global_cells.npz
(the per-cell reductions used by Figure 2).
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
from hypocaust_atlas.config import load_hubs  # noqa: E402

GLOB = ROOT / "data" / "processed" / "global"
RES = HERE / "results"
YEARS = list(range(2016, 2026))
CASES = ("B_water", "A_water", "C_water", "B_pg35")
METRICS = ("aeh_h", "cddh_kh", "edef_mwh", "ptdf_max_pct", "chp_days")
AEH_BINS = [(0, 0), (0, 5), (5, 44), (44, 100), (100, 1000), (1000, 8760)]   # (lo, hi]; first = exactly 0


def load(years):
    z0 = np.load(GLOB / f"era5_025_{years[0]}.npz")
    idx, lat, lon = z0["idx"], z0["lat"], z0["lon"]
    data = {f"{c}_{m}": [] for c in CASES for m in METRICS}
    data["t_max_c"] = []
    for y in years:
        z = np.load(GLOB / f"era5_025_{y}.npz")
        if not np.array_equal(z["idx"], idx):
            raise SystemExit(f"{y}: cell list differs")
        for k in data:
            data[k].append(z[k].astype(float))
    return idx, lat, lon, z0["z_m"], {k: np.vstack(v) for k, v in data.items()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--partial", action="store_true")
    a = ap.parse_args(argv)
    have = [y for y in YEARS if (GLOB / f"era5_025_{y}.npz").exists()]
    if have != YEARS and not a.partial:
        raise SystemExit(f"missing years: {sorted(set(YEARS) - set(have))} (use --partial for a preview)")
    tag = "" if have == YEARS else "_partial"
    idx, lat, lon, z_m, d = load(have)
    ny = len(have)
    ii, jj = np.unravel_index(idx, (lat.size, lon.size))
    clat, clon = lat[ii], lon[jj]
    w = np.cos(np.radians(clat))
    w = w / w.sum()

    cells = {"idx": idx, "lat": lat, "lon": lon, "z_m": z_m}
    for c in CASES:
        for m in METRICS:
            v = d[f"{c}_{m}"]
            cells[f"{c}_{m}_med"] = np.median(v, axis=0)
            cells[f"{c}_{m}_max"] = v.max(axis=0)
    cells["t_max_c_max"] = d["t_max_c"].max(axis=0)
    np.savez_compressed(RES / f"global_cells{tag}.npz", **cells)

    out = {"years": f"{have[0]}-{have[-1]}", "n_years": ny, "n_cells": int(idx.size),
           "land_area_note": "cos(lat)-weighted share of land cells (land fraction >= 0.5, 60S-75N)"}
    for c in CASES:
        med = cells[f"{c}_aeh_h_med"]
        for lo, hi in AEH_BINS:
            key = f"{c}_share_aeh_eq0" if hi == 0 else f"{c}_share_aeh_{lo}_{hi}"
            sel = (med == 0) if hi == 0 else (med > lo) & (med <= hi)
            out[key] = float(100 * w[sel].sum())
        out[f"{c}_share_aeh_le5"] = float(100 * w[med <= 5].sum())
        out[f"{c}_share_aeh_le44"] = float(100 * w[med <= 44].sum())
        out[f"{c}_share_aeh_gt1000"] = float(100 * w[med > 1000].sum())
        out[f"{c}_share_ptdf100_anyyear"] = float(100 * w[cells[f"{c}_ptdf_max_pct_max"] >= 99.999].sum())
        out[f"{c}_share_aeh_worst_le5"] = float(100 * w[cells[f"{c}_aeh_h_max"] <= 5].sum())

    # hub check: nearest screened land cell, great-circle distance
    m = pd.read_parquet(RES / "hub_year_metrics.parquet")
    m = m[(m.case == "B_water") & (m["mode"] == "dry") & m.year.isin(have)]
    rows = []
    R = 6371.0
    for h in load_hubs():
        dlat, dlon = np.radians(clat - h.lat), np.radians(((clon - h.lon + 180) % 360) - 180)
        a2 = np.sin(dlat / 2) ** 2 + np.cos(np.radians(h.lat)) * np.cos(np.radians(clat)) * np.sin(dlon / 2) ** 2
        dist = 2 * R * np.arcsin(np.sqrt(a2))
        k = int(np.argmin(dist))
        r = {"hub": h.id, "in_paper1": h.in_paper1, "cell_lat": float(clat[k]), "cell_lon": float(((clon[k] + 180) % 360) - 180),
             "dist_km": float(dist[k]), "cell_z_m": float(z_m[k]),
             "global_aeh_med": float(cells["B_water_aeh_h_med"][k]),
             "global_ptdf_max": float(cells["B_water_ptdf_max_pct_max"][k]),
             "global_tmax": float(cells["t_max_c_max"][k])}
        for basis in ("era5land", "station"):
            s = m[(m.hub == h.id) & (m.basis == basis)]
            if len(s) == ny:
                r[f"{basis}_aeh_med"] = float(s.aeh_h.median())
                r[f"{basis}_ptdf_max"] = float(s.ptdf_max_pct.max())
        rows.append(r)
    cmp_all = pd.DataFrame(rows)
    cmp_all.to_csv(RES / f"global_hub_compare{tag}.csv", index=False)
    cmp_ = cmp_all[cmp_all.in_paper1]      # statistics over the 30 hubs of Paper 1
    for basis in ("era5land", "station"):
        c2 = cmp_.dropna(subset=[f"{basis}_aeh_med"])
        act = c2[(c2.global_aeh_med > 0) | (c2[f"{basis}_aeh_med"] > 0)]
        out[f"cmp_{basis}_n"] = int(len(c2))
        out[f"cmp_{basis}_n_active"] = int(len(act))
        out[f"cmp_{basis}_n_global_lower"] = int((act.global_aeh_med < act[f"{basis}_aeh_med"]).sum())
        out[f"cmp_{basis}_n_global_higher"] = int((act.global_aeh_med > act[f"{basis}_aeh_med"]).sum())
        ratio = (act.global_aeh_med + 1) / (act[f"{basis}_aeh_med"] + 1)
        out[f"cmp_{basis}_ratio_median"] = float(ratio.median())
        out[f"cmp_{basis}_n_ptdf_lower"] = int((c2.global_ptdf_max < c2[f"{basis}_ptdf_max"] - 0.5).sum())
    out["cmp_dist_km_median"] = float(cmp_.dist_km.median())
    out["cmp_dist_km_max"] = float(cmp_.dist_km.max())
    (RES / f"global_summary{tag}.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(json.dumps(out, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
