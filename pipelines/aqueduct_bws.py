"""Baseline annual water stress (BWS) of WRI Aqueduct 4.0 at each benchmark hub.

    python -I pipelines/aqueduct_bws.py download   # official archive + data dictionary -> data/raw/aqueduct/
    python -I pipelines/aqueduct_bws.py build      # point-in-polygon per hub -> data/processed/aqueduct/hub_bws.csv

Source: World Resources Institute, Aqueduct 4.0 water risk data, from the data page
https://www.wri.org/data/aqueduct-global-maps-40-data (link "aqueduct-4-0-water-risk-data.zip").
    URL           https://files.wri.org/aqueduct/aqueduct-4-0-water-risk-data.zip
    file          aqueduct-4-0-water-risk-data.zip, 261,527,511 bytes,
                  SHA256 bd3ed2bce88d6ff1b89191632ad134a2436e1e1d49599382f23a04d513624fc3
                  (server Last-Modified: 7 Aug 2023); downloaded 27 Nov 2026.
    version       folder Aqueduct40_waterrisk_download_Y2023M07D05, geodatabase Aq40_Y2023D07M05.gdb
    citation      Kuzma, S., et al. 2023. "Aqueduct 4.0: Updated decision-relevant global water risk
                  indicators." Technical Note. WRI. doi.org/10.46830/writn.23.00061 (Version 1.0, Aug 2023).
Licence: the wri.org data page says only "Creative Commons". WRI's data dictionary (GitHub, wri/Aqueduct40,
data_dictionary_water-risk-atlas.md) says: "licensed in accordance with the terms of a creative commons
license (CC BY 4.0)". The archive itself holds no licence text.

Data dictionary: the archive's Aqueduct40_README.xlsx points to data_dictionary_country-rankings.md, but the
file that describes these fields is data_dictionary_water-risk-atlas.md (same repository); `download` saves a
copy of both, and of data_FAQ.md, next to the archive. Fields used, from layer `baseline_annual` of the geodatabase (68,506
polygons, EPSG:4326; each polygon is the union of a HydroBASINS level-6 sub-basin, a GADM level-1 province
and a WHYMAP aquifer, so one basin is split into several polygons):
    string_id  pfaf_id-gid_1-aqid of the polygon
    pfaf_id    six-digit Pfafstetter code of the HydroBASINS level-6 sub-basin (-9999: no sub-basin)
    gid_0, name_0, name_1   country and province (GADM)
    bws_raw    baseline water stress, raw value: annual ratio of gross water demand to available renewable
               blue water, 1979-2019, demand-weighted mean of the monthly ratios (technical note, p. 11)
    bws_score  the raw value mapped to 0-5
    bws_cat    integer category: -1 arid and low water use, 0 low (<10 %), 1 low-medium (10-20 %),
               2 medium-high (20-40 %), 3 high (40-80 %), 4 extremely high (>80 %); -9999 no data
    bws_label  the dataset's text for the category
BWS is the same in every polygon of one pfaf_id (checked: 16,397 pfaf_id values, none with two values).

What is done: the baseline_annual polygons around each hub are read (bbox) and the one that covers the hub's
`lat`/`lon` (the site point of configs/benchmark_hubs.yaml, not the ERA5-Land cell) gives the hub its basin
and its BWS. Values are written as the dataset gives them, with three exceptions, each stated in `note`:
  - no data (bws_cat -9999, or no polygon at the point): bws_raw, bws_score and bws_cat are left empty;
  - arid and low water use (bws_cat -1): the dataset stores bws_raw = 1.0 and bws_score = 5.0 for every such
    basin (68,506-row check: 8,053 polygons, all 1.0 and 5.0). The technical note gives the score 5 for this
    class (p. 11; masked when available water < 0.03 m/yr and gross withdrawal < 0.012 m/yr, p. 8), so
    bws_score and bws_cat are kept, but bws_raw is left empty: 1.0 is a flag, not a computed ratio;
  - bws_raw = 9999 (bws_cat 4, score 5): WRI's FAQ (data_FAQ.md, "What does a raw value of 9999 mean?")
    says it is assigned when supply stays below half the monthly arid threshold (0.001 m/month) for at least
    six months; it is a flag, not a ratio, so bws_raw is left empty and the score, category and label kept.
    To keep the 9999 instead, delete the line `row["bws_raw"] = np.nan` under that case in build().
For no data and arid only, the nearest basin with a computed value (bws_cat 0 to 4) is given in the separate
columns bws_nearest_* with its distance in km (distance from the hub to the polygon edge, in an azimuthal
equidistant projection centred on the hub). It is never copied into the bws_* columns. The 9999 basins get
no nearest basin: the dataset does classify them (382 of 16,396 basins).
Other raw values above 1 are written as given (787 basins lie between 1 and 9999), although the technical
note (p. 11) says the monthly raw values are limited to 0-1; the annual field is not limited in the data.
A polygon with no GADM province (gid_1 None, name_0 empty: outside GADM's provinces, e.g. coast or water)
still carries its basin's BWS; `note` says so.
`build` also checks each hub's polygon against the CSV copy in the same archive
(CVS/Aqueduct40_baseline_annual_y2023m07d05.csv): an internal consistency check, not an independent one.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
import zipfile
from pathlib import Path

import geopandas as gpd
import numpy as np
import pandas as pd
import pyogrio
import requests
import yaml
from pyproj import CRS
from shapely.geometry import Point

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "aqueduct"
OUT = ROOT / "data" / "processed" / "aqueduct"
ZIP_URL = "https://files.wri.org/aqueduct/aqueduct-4-0-water-risk-data.zip"
ZIP_NAME = "aqueduct-4-0-water-risk-data.zip"
ZIP_SIZE = 261_527_511
ZIP_SHA256 = "bd3ed2bce88d6ff1b89191632ad134a2436e1e1d49599382f23a04d513624fc3"
MAX_BYTES = 3 * 1024**3  # refuse anything larger than 3 GB
DICT_URLS = {
    "data_dictionary_water-risk-atlas.md":
        "https://raw.githubusercontent.com/wri/Aqueduct40/master/data_dictionary_water-risk-atlas.md",
    "data_dictionary_country-rankings.md":
        "https://raw.githubusercontent.com/wri/Aqueduct40/master/data_dictionary_country-rankings.md",
    "data_FAQ.md": "https://raw.githubusercontent.com/wri/Aqueduct40/master/data_FAQ.md",
}
VERSION = "Aqueduct40_waterrisk_download_Y2023M07D05"
GDB = RAW / VERSION / "GDB" / "Aq40_Y2023D07M05.gdb"
CSV = RAW / VERSION / "CVS" / "Aqueduct40_baseline_annual_y2023m07d05.csv"
LAYER = "baseline_annual"
FIELDS = ["string_id", "pfaf_id", "gid_0", "name_0", "name_1", "bws_raw", "bws_score", "bws_cat", "bws_label"]
NODATA = -9999
ARID = -1
SEARCH_DEG = (0.5, 1.0, 2.0, 4.0, 8.0)  # growing boxes for the nearest basin with data


def hubs() -> list[dict]:
    h = yaml.safe_load((ROOT / "configs" / "benchmark_hubs.yaml").read_text(encoding="utf-8"))["hubs"]
    assert len(h) == 34, f"expected 34 hubs, found {len(h)}"
    return h


def sha256(path: Path) -> str:
    d = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            d.update(chunk)
    return d.hexdigest()


def download() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    target = RAW / ZIP_NAME
    if target.exists() and target.stat().st_size == ZIP_SIZE:
        print(f"{ZIP_NAME}: present ({ZIP_SIZE:,} bytes)")
    else:
        head = requests.head(ZIP_URL, allow_redirects=True, timeout=60)
        head.raise_for_status()
        size = int(head.headers.get("Content-Length", "0"))
        print(f"{ZIP_URL}: {size:,} bytes, Last-Modified {head.headers.get('Last-Modified')}")
        if size > MAX_BYTES:
            sys.exit(f"archive is {size / 1e9:.2f} GB, above the 3 GB limit: stopped")
        tmp = target.with_suffix(".part")
        with requests.get(ZIP_URL, stream=True, timeout=600) as r:
            r.raise_for_status()
            with tmp.open("wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
        tmp.replace(target)
    digest = sha256(target)
    if digest != ZIP_SHA256:
        sys.exit(f"SHA256 {digest} differs from the one recorded ({ZIP_SHA256}): WRI changed the archive; "
                 "check the source and update this script")
    print(f"SHA256 ok ({digest})")
    if not GDB.exists():
        with zipfile.ZipFile(target) as z:
            z.extractall(RAW)
        print(f"extracted to {RAW / VERSION}")
    for name, url in DICT_URLS.items():
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        (RAW / name).write_bytes(r.content)
        print(f"{name}: {len(r.content):,} bytes")


def _read(lon: float, lat: float, half_deg: float) -> gpd.GeoDataFrame:
    bbox = (lon - half_deg, lat - half_deg, lon + half_deg, lat + half_deg)
    return pyogrio.read_dataframe(GDB, layer=LAYER, columns=FIELDS, bbox=bbox)


def _nearest_with_data(lon: float, lat: float) -> dict:
    """Nearest polygon with a computed BWS (bws_cat 0 to 4), distance in km to its edge."""
    aeqd = CRS.from_proj4(f"+proj=aeqd +lat_0={lat} +lon_0={lon} +datum=WGS84 +units=m")
    for half in SEARCH_DEG:
        g = _read(lon, lat, half)
        g = g[(g["bws_cat"] >= 0) & (g["pfaf_id"] != NODATA)]
        if g.empty:
            continue
        d_km = g.to_crs(aeqd).distance(Point(0.0, 0.0)) / 1000.0
        i = d_km.idxmin()
        # a nearer polygon could sit just outside this box only if the best one is farther than the box
        if d_km[i] <= half * 111.0 * np.cos(np.radians(min(abs(lat) + half, 89.0))):
            row = g.loc[i]
            raw = float(row["bws_raw"])
            return {"bws_nearest_pfaf_id": int(row["pfaf_id"]), "bws_nearest_name_1": row["name_1"],
                    "bws_nearest": np.nan if raw == 9999 else raw, "bws_nearest_cat": int(row["bws_cat"]),
                    "bws_nearest_label": row["bws_label"], "bws_nearest_km": round(float(d_km[i]), 1)}
    return {"bws_nearest_km": np.nan}


def build() -> pd.DataFrame:
    if not GDB.exists():
        sys.exit(f"{GDB} not found: run `download` first")
    rows = []
    for hub in hubs():
        lat, lon = float(hub["lat"]), float(hub["lon"])
        pt = Point(lon, lat)
        g = _read(lon, lat, 0.05)
        hit = g[g.geometry.covers(pt)]
        row = {"hub": hub["id"], "name": hub["name"], "region": hub["region"], "lat": lat, "lon": lon}
        notes = []
        if hit.empty:
            notes.append("no Aqueduct polygon covers the point (outside the dataset's land polygons)")
            row.update({"string_id": None, "pfaf_id": None, "gid_0": None, "name_0": None, "name_1": None,
                        "bws_raw": np.nan, "bws_score": np.nan, "bws_cat": np.nan, "bws_label": None})
            no_value = True
        else:
            if hit["pfaf_id"].nunique() > 1:
                sys.exit(f"{hub['id']}: point on the edge of basins {sorted(hit['pfaf_id'].unique())}; "
                         "decide by hand")
            if hit[["bws_raw", "bws_cat"]].drop_duplicates().shape[0] > 1:
                sys.exit(f"{hub['id']}: polygons at the point disagree on BWS")
            h = hit.iloc[0]
            cat = int(h["bws_cat"])
            row.update({"string_id": h["string_id"], "pfaf_id": int(h["pfaf_id"]), "gid_0": h["gid_0"],
                        "name_0": h["name_0"], "name_1": h["name_1"], "bws_raw": float(h["bws_raw"]),
                        "bws_score": float(h["bws_score"]), "bws_cat": cat, "bws_label": h["bws_label"]})
            if len(hit) > 1:
                notes.append(f"point on the edge of {len(hit)} polygons of the same basin")
            no_value = cat in (NODATA, ARID) or int(h["pfaf_id"]) == NODATA
            if cat == NODATA or int(h["pfaf_id"]) == NODATA:
                notes.append("dataset gives No Data here (pfaf_id -9999 = no HydroBASINS sub-basin, or "
                             "bws -9999); bws_raw, bws_score, bws_cat left empty")
                row.update({"bws_raw": np.nan, "bws_score": np.nan, "bws_cat": np.nan})
                if int(h["pfaf_id"]) == NODATA:
                    row["pfaf_id"] = None
            elif cat == ARID:
                notes.append(f"Arid and Low Water Use: the dataset stores bws_raw={h['bws_raw']:g} and "
                             f"bws_score={h['bws_score']:g} for every such basin (a flag, not a computed "
                             "ratio); bws_raw left empty, score and category kept")
                row["bws_raw"] = np.nan
            elif h["bws_raw"] == 9999:
                notes.append("dataset stores bws_raw=9999: supply below half the monthly arid threshold for "
                             ">= 6 months (WRI FAQ), a flag, not a ratio; bws_raw left empty, score, category "
                             "and label kept")
                row["bws_raw"] = np.nan
            if pd.isna(h["gid_0"]):
                notes.append("the polygon at the point has no GADM province (gid_1 None: outside GADM's "
                             "provinces, e.g. coast or water); its basin's value is used")
        if no_value:
            row.update(_nearest_with_data(lon, lat))
            notes.append("nearest basin with a computed value given in bws_nearest_* only"
                         + (" (its raw value is the 9999 flag, left empty)"
                            if pd.isna(row.get("bws_nearest")) and pd.notna(row.get("bws_nearest_km")) else ""))
        row["note"] = "; ".join(notes)
        row["dataset_version"] = VERSION
        rows.append(row)
        print(f"{hub['id']:13s} {row.get('name_0')!s:22s} pfaf {row['pfaf_id']!s:7s} "
              f"{row['bws_label']!s:24s} {row['note'][:60]}", flush=True)

    out = pd.DataFrame(rows)
    for c in ("pfaf_id", "bws_cat", "bws_nearest_pfaf_id", "bws_nearest_cat"):
        if c in out:
            out[c] = out[c].astype("Int64")
    cols = ["hub", "name", "region", "lat", "lon", "name_0", "name_1", "string_id", "pfaf_id",
            "bws_raw", "bws_score", "bws_cat", "bws_label", "note",
            "bws_nearest", "bws_nearest_cat", "bws_nearest_label", "bws_nearest_pfaf_id", "bws_nearest_name_1",
            "bws_nearest_km", "dataset_version"]
    out = out.reindex(columns=cols)
    _check_against_csv(out)
    OUT.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT / "hub_bws.csv", index=False)
    print(f"wrote {OUT / 'hub_bws.csv'} ({len(out)} hubs)")
    return out


def _check_against_csv(out: pd.DataFrame) -> None:
    """The CSV in the same archive must give the same BWS for each hub's polygon (internal check)."""
    csv = pd.read_csv(CSV, usecols=["string_id", "pfaf_id", "bws_raw", "bws_cat", "bws_label"],
                      dtype={"string_id": str})
    m = out.dropna(subset=["string_id"]).merge(csv, on="string_id", how="left", suffixes=("", "_csv"))
    bad = []
    for _, r in m.iterrows():
        if pd.isna(r["bws_label_csv"]):
            bad.append(f"{r['hub']}: string_id {r['string_id']} not in the CSV")
        elif r["bws_label"] != r["bws_label_csv"]:
            bad.append(f"{r['hub']}: label {r['bws_label']} vs CSV {r['bws_label_csv']}")
        elif pd.notna(r["bws_raw"]) and not np.isclose(r["bws_raw"], r["bws_raw_csv"]):
            bad.append(f"{r['hub']}: bws_raw {r['bws_raw']} vs CSV {r['bws_raw_csv']}")
    if bad:
        sys.exit("GDB and CSV disagree:\n" + "\n".join(bad))
    print(f"CSV check: {len(m)} hub polygons, same label and raw value in the archive's CSV")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("action", choices=["download", "build"])
    a = ap.parse_args()
    {"download": download, "build": build}[a.action]()
