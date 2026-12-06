# Comparison with Jing (2026)

Scripts behind the comparison with Jing (2026) in Section 6.8 of the Phase 1 paper. They are kept here so that each number of the comparison has a script behind it. None of them runs Jing's code; they read the published derived tables only.

Jing, J. (2026). *Design chiller capacity of dry-cooler plants for liquid-cooled data centres.* Dataset v1.0.0, Zenodo, doi:10.5281/zenodo.23102260. Data CC BY 4.0, code MIT. `pipelines/fetch_jing2026.py` downloads it and unpacks it under `data/raw/jing2026/` (not tracked).

Run from the repository root, in this order (`J` = Jing's extracted folder, `A` = this repository, `OUT` = an output folder):

```
.venv/Scripts/python -I papers/paper1_climate_limits/jing_compare/match.py    J A OUT/matches.csv
.venv/Scripts/python -I papers/paper1_climate_limits/jing_compare/compare.py  J A OUT
.venv/Scripts/python -I papers/paper1_climate_limits/jing_compare/variance.py J A OUT
.venv/Scripts/python -I papers/paper1_climate_limits/jing_compare/tables.py   OUT
```

Outputs: `matches.csv`, `temps.csv`, `ours.csv`, `jing.csv`, `check_closed_form.csv`, `variance.csv`, `trim_equiv.csv`, `tables.md`.

`compare.py` and `variance.py` read the hub results of the bases `era5land` and `station`. Run the four scripts again after any rerun of `run_hubs.py`; `run_all.py` runs them after it, in this order.
