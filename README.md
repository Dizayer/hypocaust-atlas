# hypocaust-atlas

Code for the Hypocaust Atlas, a three-part study of warm-water liquid-cooled modular AI data centers:

1. **Phase 1, climate limits** (this release): where, and how many hours a year, a dry cooler alone can
   reject the liquid heat of racks whose coolant supply may reach 45 °C, and what wetted pads, glycol,
   urban heat and night fan-noise limits change.
2. Phase 2, chillers against curtailment (not started).
3. Phase 3, heat reuse in the EU (not started).

Author and owner: Yazid Kaced. Status: **version 0.1.0, the code and results of the Phase 1 preprint**.

## What Phase 1 computes

For each of the 34 sites of `configs/benchmark_hubs.yaml` (30 data center hubs and 4 sites chosen for heat
reuse) and each hour of 2000-2025, the plant model (`module1_climate/plant.py`)
asks what share of the design liquid heat the chain rack loop → CDU → facility loop → dry cooler → air
can reject while the rack supply stays at or below 45 °C minus a 0.5 °C control margin. From those hours it
gives yearly metrics (`module1_climate/metrics.py`): exceedance hours (AEH), degree-hours above the ceiling
(CDDH), unrejected heat (E_def), the deepest deficit (PTDF), consecutive hot days (CHP) and pad water.
A rule set (`module1_classify.py`) turns the P90 warm year of a hub into a class (I, II-A, II-B, III-A, III-B).

Weather, three bases per hub:

| Basis | What it is | Used for |
|---|---|---|
| `era5land` | ERA5-Land hourly at the hub, 2000-2025 (Copernicus CDS) | raw reference, and hubs with no station |
| `station` | the same, dry bulb and dew point each quantile-mapped month by month to a NOAA ISD station within 60 km, not always the nearest (ranked by distance and height difference, kept by its share of reported hours, and chosen by hand at Chicago and Ashburn: `pipelines/isd_stations.py`) | energy-like metrics, the classes |
| `observed` | the ISD station's own hours, years with at least 90 % coverage (2016-2024), gaps filled from `station` | peak metrics (hottest hour, PTDF) |

Futures: NASA NEX-GDDP-CMIP6 daily maximum and minimum temperature and relative humidity (five models,
SSP2-4.5 and SSP5-8.5), change factors from 2000-2025 (historical run, then the scenario) to 2036-2055,
applied to the hub's hourly series (`module1_climate/morphing.py`). A hub's final class is the stricter of
its class on the `station` basis and on the `observed` basis (`summarize_hubs.py`). A global screen at 0.25° streams ERA5 from the
public ARCO-ERA5 copy (`pipelines/global_era5_stream.py`); it stores no global field.

## Layout

```
configs/          canonical_defaults.yaml (every design value, with its source), benchmark_hubs.yaml
src/hypocaust_atlas/
  core_physics/   psychrometrics, fluids (CoolProp), heat exchangers, container air side
  module1_climate/ plant model, metrics, station adjustment, future morphing
  module1_classify.py
  contracts/      hourly hand-off files for Phases 2 and 3
pipelines/        data downloads and builds (ERA5-Land, ISD, NEX-GDDP-CMIP6, ARCO-ERA5, Aqueduct)
papers/paper1_climate_limits/   one script per result, table or figure of the Phase 1 paper
tests/            physics, plant, metrics, morphing and classifier tests
data/             not tracked (about 7.5 GB): rebuilt by the pipelines and run_all.py, not deposited (LICENSE-DATA.md)
```

`pipelines/isimip_futures.py` is kept for the record: ISIMIP3b was the source first chosen for this
study, but its point extraction queue did not run a test job within 50 minutes, so the futures use NEX-GDDP-CMIP6.

## Run it

Python 3.12 or later.

```
python -m venv .venv
.venv\Scripts\python -m pip install -e .[dev,aqueduct]
.venv\Scripts\python -m pytest
```

Data (each step writes under `data/`). Run the commands below with the Python of `.venv`: activate it first
with `.venv\Scripts\activate`, or write `.venv\Scripts\python` in place of `python`.

```
python pipelines/era5land_hubs.py download   # needs your own CDS key in ~/.cdsapirc
python pipelines/era5land_hubs.py build
python pipelines/isd_stations.py select
python pipelines/isd_stations.py download
python pipelines/isd_stations.py build
python pipelines/nex_futures.py download
python pipelines/nex_futures.py build
python -I pipelines/aqueduct_bws.py download
python -I pipelines/aqueduct_bws.py build
python pipelines/global_era5_stream.py --years 2016-2025
python pipelines/fetch_jing2026.py
```

The station check also needs the two invariant files of ERA5-Land (surface height and land-sea mask, 0.1 degree),
which no pipeline downloads. ECMWF attaches them to its page "ERA5-Land: data documentation" as
`geo_1279l4_0.1x0.1.grib2_v4_unpack.nc` and `lsm_1279l4_0.1x0.1.grb_v4_unpack.nc`; save them as
`data/raw/era5land_static/geo_era5land.nc` and `lsm_era5land.nc`.

Every result, table, figure and claim of the Phase 1 paper, in order (about an hour and a half on the author's PC, once the data are built; the
script lists its steps, and each step writes its log to `results/logs/`):

```
python papers/paper1_climate_limits/run_all.py
```

The comparison with Jing (2026) is in `papers/paper1_climate_limits/jing_compare/` (its README gives the order).

## Sources of design values

Values in `configs/canonical_defaults.yaml` are commented with their source or marked as assumptions (a comment on archetype A applies to the same field of B and C); Table 1 of the paper gives the design values of the three archetypes, and `papers/paper1_climate_limits/table1_parameters.py` writes every value of the file, with its comment, to that folder's `results/table1_parameters.csv`. The
45 °C rack supply follows NVIDIA's public DSX reference design (the TCS supply design point at the rack).
No ASHRAE publication is a source of this work: ASHRAE's W and S classes are cited from the Open Compute Project and
an ACEEE paper.

## AI tools

The research idea, the hypotheses and every decision are Yazid Kaced's. Claude (Anthropic) was used to
write and run code, to search for and check sources, and to draft text. The author checks the results before any
release and takes responsibility for them.

## License

- Code: MIT (`LICENSE`).
- Results, tables and figures, `CLAIMS.md` and the text of the Phase 1 paper: CC BY 4.0 (`LICENSE-DATA.md`).
- The input data keep their own terms, listed in `LICENSE-DATA.md`. NOAA's hourly station data, and the hourly
  series corrected to the stations, are not in this repository: the pipelines download and rebuild them. Two
  result files that list station hours are not here either
  (`papers/paper1_climate_limits/results/robustness_isd_filter_flags.csv` and
  `papers/paper1_climate_limits/figures/out/fig4_heat_events_data.csv`); their scripts rebuild them, and `claims.py`, which writes
  `CLAIMS.md`, needs them.
