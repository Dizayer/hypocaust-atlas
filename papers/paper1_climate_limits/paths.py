"""Paths shared by the scripts of Paper 1 (one place for each).

Jing (2026), the dataset compared in Section 6.8: Zenodo record 23102260 (doi:10.5281/zenodo.23102260),
version 1.0.0, data CC BY 4.0, code MIT. pipelines/fetch_jing2026.py downloads it, checks its MD5 and
unpacks it under data/raw/jing2026/ (not tracked, like all of data/). The comparison writes its tables
to results/jing/.
"""
from __future__ import annotations

from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

JING_RECORD = 23102260
JING_FILE = "ibarapascal/dc-chiller-capacity-dataset-v1.0.0.zip"
JING_MD5 = "46faf2472b3f0f250d5a3be4d10fe32e"   # the checksum Zenodo publishes for that file
JING_RAW = ROOT / "data" / "raw" / "jing2026"
JING_X = JING_RAW / "ibarapascal-dc-chiller-capacity-dataset-b69e55f"
JING_OUT = HERE / "results" / "jing"
