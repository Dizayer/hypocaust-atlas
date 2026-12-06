"""Daily bias-adjusted CMIP6 series at each hub from ISIMIP3b (Lange 2019; W5E5 reference),
extracted on the ISIMIP server (files API v2, operation select_point), so no global file is downloaded.

    python pipelines/isimip_futures.py download [--hubs paris]
    python pipelines/isimip_futures.py build

Models: the five primary ISIMIP3b models (GFDL-ESM4, IPSL-CM6A-LR, MPI-ESM1-2-HR, MRI-ESM2-0,
UKESM1-0-LL). Scenarios: SSP2-4.5 (central, chosen for this study), SSP1-2.6 and SSP5-8.5 (bracket).
SSP1-2.6 and SSP5-8.5 are in the ISIMIP3b protocol data (InputData; Lange and Buechner 2021,
doi:10.48364/ISIMIP.842396.1). SSP2-4.5 is in the ISIMIP3b secondary input data (SecondaryInputData;
Lange and Buechner 2022, doi:10.48364/ISIMIP.581124.1), same method (ISIMIP3BASD v2.5.0) and reference
(W5E5 v2.0); folder listing checked on 27 Nov 2026.
These series are already bias-adjusted to W5E5, so the study uses them only as change factors
(future minus 2001-2025 in the same model), never as absolute temperatures.
Variables: tasmax, tasmin (K), huss (kg/kg). Years 2001-2050 (historical to 2014, SSP from 2015).
"""
from __future__ import annotations

import argparse
import io
import json
import sys
import time
import zipfile
from pathlib import Path

import pandas as pd
import requests
import yaml

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "isimip3b"
OUT = ROOT / "data" / "processed" / "isimip3b"
API = "https://files.isimip.org/api/v2"
BASE = "ISIMIP3b/InputData/climate/atmosphere/bias-adjusted/global/daily"
BASE_SECONDARY = "ISIMIP3b/SecondaryInputData/climate/atmosphere/bias-adjusted/global/daily"
MODELS = {"GFDL-ESM4": "gfdl-esm4_r1i1p1f1", "IPSL-CM6A-LR": "ipsl-cm6a-lr_r1i1p1f1",
          "MPI-ESM1-2-HR": "mpi-esm1-2-hr_r1i1p1f1", "MRI-ESM2-0": "mri-esm2-0_r1i1p1f1",
          "UKESM1-0-LL": "ukesm1-0-ll_r1i1p1f2"}
SCENARIOS = {"ssp245": BASE_SECONDARY, "ssp126": BASE, "ssp585": BASE}
VARIABLES = ["tasmax", "tasmin", "huss"]
HIST_CHUNKS = ["2001_2010", "2011_2014"]
SSP_CHUNKS = ["2015_2020", "2021_2030", "2031_2040", "2041_2050"]


def paths_for(var: str) -> list[str]:
    out = []
    for model, stem in MODELS.items():
        for ch in HIST_CHUNKS:
            out.append(f"{BASE}/historical/{model}/{stem}_w5e5_historical_{var}_global_daily_{ch}.nc")
        for s, base in SCENARIOS.items():
            for ch in SSP_CHUNKS:
                out.append(f"{base}/{s}/{model}/{stem}_w5e5_{s}_{var}_global_daily_{ch}.nc")
    return out


def run_job(paths: list[str], lat: float, lon: float, target: Path, poll_s: int = 20, max_wait_s: int = 7200) -> str:
    body = {"paths": paths, "operations": [{"operation": "select_point", "point": [lat, lon], "output_csv": True}]}
    t0 = time.time()
    while True:
        r = requests.post(API, json=body, timeout=120)
        r.raise_for_status()
        job = r.json()
        status = job.get("status")
        if status == "finished":
            z = requests.get(job["file_url"], timeout=600)
            z.raise_for_status()
            target.write_bytes(z.content)
            return f"ok {len(z.content) / 1e6:.1f} MB in {time.time() - t0:.0f} s"
        if status == "failed":
            return f"FAILED {json.dumps(job)[:300]}"
        if time.time() - t0 > max_wait_s:
            return "TIMEOUT"
        time.sleep(poll_s)


def download(hub_ids: set[str] | None) -> None:
    hubs = yaml.safe_load((ROOT / "configs" / "benchmark_hubs.yaml").read_text(encoding="utf-8"))["hubs"]
    RAW.mkdir(parents=True, exist_ok=True)
    for hub in hubs:
        if hub_ids and hub["id"] not in hub_ids:
            continue
        for var in VARIABLES:
            target = RAW / f"{hub['id']}_{var}.zip"
            if target.exists():
                continue
            msg = run_job(paths_for(var), hub["lat"], hub["lon"], target)
            print(hub["id"], var, msg, flush=True)


def build() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    by_hub: dict[str, list[pd.DataFrame]] = {}
    for z in sorted(RAW.glob("*.zip")):
        hub, var = z.stem.rsplit("_", 1)
        with zipfile.ZipFile(z) as zz:
            for name in zz.namelist():
                if not name.endswith(".csv"):
                    continue
                parts = Path(name).stem.split("_")
                # <model>_<member>_w5e5_<scenario>_<var>_global_daily_<y0>_<y1>[_suffix]
                model = parts[0].upper()
                scen = parts[3]
                df = pd.read_csv(io.BytesIO(zz.read(name)))
                tcol = [c for c in df.columns if "time" in c.lower()][0]
                vcol = [c for c in df.columns if c.lower().startswith(var)][0]
                by_hub.setdefault(hub, []).append(pd.DataFrame({
                    "date": pd.to_datetime(df[tcol]).dt.date, "model": model, "scenario": scen,
                    "var": var, "value": df[vcol].astype(float)}))
    for hub, frames in by_hub.items():
        long = pd.concat(frames, ignore_index=True)
        long.to_parquet(OUT / f"{hub}.parquet")
        print(hub, len(long), sorted(long["model"].unique()), sorted(long["scenario"].unique()))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("action", choices=["download", "build", "test"])
    ap.add_argument("--hubs", default="")
    a = ap.parse_args()
    if a.action == "download":
        download(set(a.hubs.split(",")) if a.hubs else None)
    elif a.action == "test":
        RAW.mkdir(parents=True, exist_ok=True)
        print(run_job(paths_for("tasmax")[:2], 48.93, 2.35, RAW / "_test.zip"))
    else:
        build()
