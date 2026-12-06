"""Fetch the dataset of Jing (2026) for the comparison of Paper 1, Section 6.8.

    python pipelines/fetch_jing2026.py                    # download from Zenodo
    python pipelines/fetch_jing2026.py --from-zip FILE    # use a copy already on disk

Zenodo record 23102260 (doi:10.5281/zenodo.23102260), version 1.0.0; data CC BY 4.0, code MIT. The
archive is checked against the MD5 that Zenodo publishes for it, then unpacked under data/raw/jing2026/
(papers/paper1_climate_limits/paths.py). Nothing of Jing's code is run: the comparison reads the derived
tables only.
"""
from __future__ import annotations

import argparse
import hashlib
import shutil
import sys
import zipfile
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "papers" / "paper1_climate_limits"))
from paths import JING_FILE, JING_MD5, JING_RAW, JING_RECORD, JING_X  # noqa: E402

URL = f"https://zenodo.org/api/records/{JING_RECORD}/files/{JING_FILE}/content"


def md5(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--from-zip", type=Path, default=None, help="a local copy of the archive")
    a = ap.parse_args(argv)
    JING_RAW.mkdir(parents=True, exist_ok=True)
    zpath = JING_RAW / "dataset.zip"
    if a.from_zip is not None:
        shutil.copyfile(a.from_zip, zpath)
    elif not zpath.exists() or md5(zpath) != JING_MD5:
        with requests.get(URL, stream=True, timeout=120) as r:
            r.raise_for_status()
            with open(zpath, "wb") as f:
                for chunk in r.iter_content(1 << 20):
                    f.write(chunk)
    got = md5(zpath)
    if got != JING_MD5:
        print(f"MD5 mismatch: {got}, expected {JING_MD5} (Zenodo record {JING_RECORD})")
        return 1
    with zipfile.ZipFile(zpath) as z:
        z.extractall(JING_RAW)
    if not JING_X.is_dir():
        print(f"unpacked, but {JING_X.name} is not there")
        return 1
    print(f"Jing (2026) v1.0.0, MD5 {got}, unpacked to {JING_X.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
