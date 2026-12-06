# Data and results: licenses and sources

The code is under the MIT License (`LICENSE`). This note covers the rest of the repository and of its Zenodo
deposit. Sources were read on 1 and 2 December 2026; licenses change, so check them again before reuse.

## Results, tables, figures and text

The files in `papers/*/results/` and `papers/*/figures/out/`, the table of numbers
`papers/paper1_climate_limits/CLAIMS.md`, the text of the paper and its reference list (`manuscript.src.md`, `text/` and `references.json` in
`papers/paper1_climate_limits/manuscript/`) and the land mask
`papers/paper1_climate_limits/figures/coast_era5_lsm050.npz` (built from ERA5) are under the Creative Commons
Attribution 4.0 license (CC BY 4.0, https://creativecommons.org/licenses/by/4.0/).

Please cite the repository (Kaced, Y., 2026, Hypocaust Atlas, version and DOI on its Zenodo record) and the
Phase 1 paper.

## Inputs, with their own terms

- **ERA5 and ERA5-Land** (Copernicus Climate Change Service, ECMWF), CC BY 4.0. Contains modified Copernicus
  Climate Change Service information 2026. Neither the European Commission nor ECMWF is responsible for any use
  that may be made of the Copernicus information or data it contains. ERA5 hourly data on single levels:
  doi:10.24381/cds.adbb2d47. ERA5-Land hourly time-series data (the entry the pipeline downloads): doi:10.24381/ee82e357. The global screen reads ERA5 from
  the public ARCO-ERA5 copy.
- **NOAA Integrated Surface Database** (NCEI, Global Hourly). The station data are not in this repository or
  in its deposit: the database's readme says that its data from stations outside the United States fall under
  WMO Resolution 40 and may not be passed on to other users. We apply the same rule to the stations in the
  United States. The pipeline `pipelines/isd_stations.py` downloads the data from NOAA's public copy. The hourly
  series corrected to the stations (`data/`, including the hourly contracts) also stay out, until NCEI confirms
  in writing that such derived series may be shared. Two result files list station hours and are not in this
  repository either: `papers/paper1_climate_limits/results/robustness_isd_filter_flags.csv` and
  `papers/paper1_climate_limits/figures/out/fig4_heat_events_data.csv`. Once the pipelines have run,
  `robustness_isd_filter.py` and `figures/fig4_heat_events.py` rebuild them; `claims.py` needs both. The curves
  of Figure 4 are drawn as an image inside its PDF. The results hold yearly statistics, classes, figures and the
  few single station reports that the Phase 1 paper quotes to explain a result (Dubai International on 25 August
  2023, Paris on 9 August 2020 and Milan on 3 January 2018).
- **NEX-GDDP-CMIP6 v2.0** (NASA). NASA's registry page (https://registry.opendata.aws/nex-gddp-cmip6/) says
  that all NEX-GDDP-CMIP6 outputs have been under CC0 since September 2022, and that the CC BY-SA 4.0 named in
  the metadata of each file was the initial license. The files we checked (daily maximum temperature, one year
  of each run used: historical, SSP2-4.5 and SSP5-8.5 of the five models) still carry it. The CMIP6 terms of
  use ask for CC BY 4.0, and the CMIP6 license page lists the output of the five models under CC BY 4.0. NASA's
  technical note says that the dataset is intended for scientific research only, and it does not recommend
  commercial applications or engineering or design studies without consulting a qualified expert. Cite
  Thrasher et al. (2022), Scientific Data 9, 262, doi:10.1038/s41597-022-01393-4, and the dataset,
  doi:10.7917/OFSG3345. Climate scenarios used were from the NEX-GDDP-CMIP6 dataset, prepared by the Climate
  Analytics Group and NASA Ames Research Center using the NASA Earth eXchange (NEX) and distributed by the NASA
  Center for Climate Simulation (NCCS). The CMIP6 model output behind it, with the citation of each model's
  output, is listed in Table 5 of the Phase 1 paper.
- **WRI Aqueduct 4.0**, CC BY 4.0. Source: WRI Aqueduct, https://www.wri.org/data/aqueduct-global-maps-40-data
  (accessed on 27 November 2026).
- **Jing (2026)**, dataset v1.0.0, doi:10.5281/zenodo.23102260, data CC BY 4.0. Only its published derived
  tables are read (`papers/paper1_climate_limits/jing_compare/`); `pipelines/fetch_jing2026.py` downloads it,
  and it is not tracked.
