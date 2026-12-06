"""Display names and scope of the sites, one map for every figure and table of Paper 1.

A display name is the configuration name (configs/benchmark_hubs.yaml) without its parenthesis and
without a trailing description of the area ("corridor", "greenhouse belt"): "Dubai / Abu Dhabi",
"Cheyenne / Denver", "South Holland", "Chicago", "Olkaria / Naivasha".

Scope: the 30 data center hubs have in_paper1 true; the four sites
added for heat reuse (Phase 3) have in_paper1 false and are shown apart, never pooled with the hubs.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "src"))
from hypocaust_atlas.config import load_hubs  # noqa: E402

SUFFIXES = (" industrial corridor", " greenhouse belt", " corridor")   # longest first


def display_name(name: str) -> str:
    """'Cheyenne / Denver corridor' -> 'Cheyenne / Denver'; 'Paris (Saint-Denis)' -> 'Paris'."""
    s = re.sub(r"\s*\(.*\)", "", name).strip()
    for suf in SUFFIXES:
        if s.endswith(suf):
            return s[: -len(suf)].strip()
    return s


def names() -> dict[str, str]:
    """{hub id: display name}, in the order of the configuration."""
    return {h.id: display_name(h.name) for h in load_hubs()}


def paper_hubs() -> list[str]:
    """The 30 data center hubs (in_paper1 true), in the order of the configuration."""
    return [h.id for h in load_hubs() if h.in_paper1]


def heat_reuse_sites() -> list[str]:
    """The four heat-reuse sites of Phase 3 (in_paper1 false)."""
    return [h.id for h in load_hubs() if not h.in_paper1]


if __name__ == "__main__":
    for k, v in names().items():
        print(f"{k:13s} {v}")
