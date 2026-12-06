"""Every design value of configs/canonical_defaults.yaml with its comment (source or "assumption"), read line
by line from the file so the list cannot drift from the code. Table 1 of Paper 1 gives the design values of
the three archetypes; this list holds them all.

    python papers/paper1_climate_limits/table1_parameters.py

A comment on a field of archetype A applies to the same field of B and C (the file writes it once).
Writes results/table1_parameters.csv.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
LINE = re.compile(r"^(?P<ind>\s*)(?P<key>[A-Za-z_][\w]*):\s*(?P<val>[^#]*?)\s*(?:#\s*(?P<com>.*))?$")


def main() -> int:
    stack: list[tuple[int, str]] = []
    rows, arch_comment = [], {}
    for raw in (ROOT / "configs" / "canonical_defaults.yaml").read_text(encoding="utf-8").splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            if rows and raw.lstrip().startswith("#") and len(raw) - len(raw.lstrip()) > 20:
                rows[-1]["comment"] = (rows[-1]["comment"] + " " + raw.strip().lstrip("#").strip()).strip()
            continue
        mt = LINE.match(raw)
        if not mt:
            continue
        ind = len(mt["ind"])
        while stack and stack[-1][0] >= ind:
            stack.pop()
        path = ".".join([k for _, k in stack] + [mt["key"]])
        val, com = mt["val"].strip(), (mt["com"] or "").strip()
        if val == "":
            stack.append((ind, mt["key"]))
            if com:
                rows.append({"field": path, "value": "", "comment": com})
            continue
        if path.startswith("archetypes."):
            fld = path.split(".")[-1]
            if com:
                arch_comment.setdefault(fld, com)
            elif fld in arch_comment:
                com = "as archetype A: " + arch_comment[fld]
        rows.append({"field": path, "value": val.strip('"'), "comment": com})
    out = pd.DataFrame(rows)
    out.to_csv(HERE / "results" / "table1_parameters.csv", index=False)
    print(len(out), "rows;", int((out.comment == "").sum()), "without a comment:")
    print(out[out.comment == ""].field.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
