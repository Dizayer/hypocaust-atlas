"""Rebuild every result, table and figure of Paper 1 from the processed data, in order.

    python papers/paper1_climate_limits/run_all.py [--skip-heavy] [--from STEP]

The data pipelines (pipelines/*.py) must have run first (README, "Run it"). run_futures also needs the
NEX-GDDP-CMIP6 series: pipelines/nex_futures.py download, then build; the comparison with Jing (2026)
needs pipelines/fetch_jing2026.py. Heavy steps: run_hubs (about 25 minutes with 6 workers on the
author's PC), sensitivity (about 4 minutes at N = 4096) and sensitivity_tlim (about 1 minute),
run_futures, robustness_plant (the P90 warm years only, a few minutes) and robustness_stations.
--skip-heavy reruns only the steps that read their results. Each step's output goes to results/ or
figures/out/; the log of each step to results/logs/<step>.log, with paths relative to the repository
root.
"""
from __future__ import annotations

import argparse
import os
import re
import subprocess
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOGS = HERE / "results" / "logs"
sys.path.insert(0, str(HERE))
from paths import JING_OUT as _JO, JING_X as _JX, ROOT  # noqa: E402

JING_X = _JX.relative_to(ROOT).as_posix()       # run from the repository root
JING_OUT = _JO.relative_to(ROOT).as_posix()
STEPS = [  # (name, script and arguments, heavy); run from the repository root
    ("station_check", ["station_check.py"], False),
    ("tail_check", ["tail_check.py"], False),
    ("humidity_check", ["humidity_check.py"], False),
    ("station_candidates", ["station_candidates.py"], False),
    ("run_hubs", ["run_hubs.py", "--workers", "6"], True),
    ("run_hubs_realistic_pad", ["run_hubs.py", "--workers", "6", "--cases", "B_realistic_pad,C_realistic_pad"], True),
    ("run_hubs_misting", ["run_hubs.py", "--workers", "6", "--cases", "B_ro_misting_e50,B_ro_misting_e80"], True),
    ("summarize_hubs", ["summarize_hubs.py"], False),
    ("summarize_hubs_tie_cooler", ["summarize_hubs.py", "--tie", "cooler"], False),
    ("obs_spread_check", ["obs_spread_check.py"], False),
    # robustness of the classes to plant assumptions held fixed
    ("robustness_plant", ["robustness_plant.py", "--workers", "6"], True),
    ("table1", ["table1_parameters.py"], False),
    ("sensitivity", ["sensitivity.py", "--n", "4096"], True),
    ("sensitivity_tlim", ["sensitivity.py", "--n", "4096", "--with-tlim"], True),
    ("sensitivity_water", ["sensitivity.py", "--n", "4096", "--water-only"], True),
    ("run_futures", ["run_futures.py", "--workers", "6"], True),
    ("summarize_futures", ["summarize_futures.py"], False),
    ("export_contracts", ["export_contracts.py"], True),
    ("fig1", ["figures/fig1_chain.py"], False),
    ("fig3", ["figures/fig3_hub_cases.py"], False),
    ("fig4", ["figures/fig4_heat_events.py"], False),
    ("fig5", ["figures/fig5_water_classes.py"], False),
    ("fig6", ["figures/fig6_futures.py"], False),
    # the global screen: pipelines/global_era5_stream.py must have run for all of 2016-2025 (hours of streaming)
    ("global_summary", ["global_summary.py"], False),
    ("fig2", ["figures/fig2_global.py"], False),
    # comparison with Jing (2026): the derived tables of that study, local copy not tracked (jing_compare/README.md)
    ("jing_match", ["jing_compare/match.py", JING_X, ".", JING_OUT + "/matches.csv"], False),
    ("jing_compare", ["jing_compare/compare.py", JING_X, ".", JING_OUT], False),
    ("jing_variance", ["jing_compare/variance.py", JING_X, ".", JING_OUT], False),
    ("jing_tables", ["jing_compare/tables.py", JING_OUT], False),
    # robustness of the classes to the station record (other stations, fit years, report streams)
    ("seletar_step", ["seletar_step.py"], True),
    ("neighbour_check", ["neighbour_check.py"], True),
    ("robustness_stations", ["robustness_stations.py"], True),
    # sensitivity to the ISD quality filter: reports coded suspect kept, an outlier rule
    ("robustness_isd_filter", ["robustness_isd_filter.py"], True),
    ("claims", ["claims.py"], False),
    ("tables", ["tables.py"], False),
]


def clean_log(path: Path) -> None:
    """Rewrite a step's log with paths relative to the repository root, and the home folder as ~."""
    text = path.read_text(encoding="utf-8", errors="replace")
    root, home = HERE.parents[1], Path.home()
    for full, short in ((str(root), "."), (root.as_posix(), "."), (str(home), "~"), (home.as_posix(), "~")):
        text = re.sub(re.escape(full), lambda _m, s=short: s, text, flags=re.IGNORECASE)
    path.write_text(text, encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-heavy", action="store_true")
    ap.add_argument("--from", dest="start", default=None, help="first step to run")
    a = ap.parse_args()
    LOGS.mkdir(parents=True, exist_ok=True)
    if not (HERE.parents[1] / JING_X).is_dir():
        print(f"MISSING the dataset of Jing (2026) at {JING_X}: run pipelines/fetch_jing2026.py first")
        return 1
    (HERE.parents[1] / JING_OUT).mkdir(parents=True, exist_ok=True)
    names = [s[0] for s in STEPS]
    first = names.index(a.start) if a.start else 0
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    for name, cmd, heavy in STEPS[first:]:
        if heavy and a.skip_heavy:
            print(f"skip  {name}")
            continue
        script = HERE / cmd[0]
        if not script.exists():
            print(f"MISSING {name}: {script.name}")
            return 1
        t0 = time.time()
        with open(LOGS / f"{name}.log", "w", encoding="utf-8") as log:
            r = subprocess.run([sys.executable, str(script), *cmd[1:]], stdout=log, stderr=subprocess.STDOUT,
                               env=env, cwd=HERE.parents[1])
        clean_log(LOGS / f"{name}.log")
        print(f"{'ok' if r.returncode == 0 else 'FAILED'}  {name}  {time.time() - t0:.0f} s", flush=True)
        if r.returncode:
            return r.returncode
    return 0


if __name__ == "__main__":
    sys.exit(main())
