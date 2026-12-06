"""Hourly hand-off files (SiteHourlyContract 1.0) for Modules 2 and 3: three weather years per hub,
on the station basis (ERA5-Land 2000-2025 quantile-mapped to the hub's ISD station; raw ERA5-Land
where no station exists).

    python papers/paper1_climate_limits/export_contracts.py [--hubs paris,dubai]

Year kinds, chosen on the CDDH of archetype B with water, dry, of that basis:
- TYPICAL_MEDIAN: the year closest to the median CDDH;
- WARM_DESIGN_P90: the year closest to the 90th percentile (metrics.design_year);
- EXTREME_MAX: the year with the largest CDDH.
For cool hubs where CDDH is zero in most years, the median and P90 years are ties; the earliest of
the tied years closest to the target is taken (pandas idxmin), and the file says which year it is.

Plants: archetypes A, B and C with water, dry only; B and C with wetted pads; and B with the realistic
coolant (water where the site never freezes, 35 % propylene glycol otherwise, run_hubs.realistic_fluid),
dry and with the pad. The P90 year must be the one of results/hub_summary.csv (checked). Files go to data/contracts/<hub>/ (not tracked,
and not deposited: they are corrected to the stations, LICENSE-DATA.md), with an index in results/contracts_index.csv.
"""
from __future__ import annotations

import argparse
import sys
from importlib.metadata import version
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import AdiabaticMode, load_hubs  # noqa: E402
from hypocaust_atlas.contracts.site_hourly import SiteHourlyMeta, YearKind, write_contract  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import design_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate  # noqa: E402
from run_hubs import realistic_fluid, weather_bases  # noqa: E402

RES = HERE / "results"
OUT = ROOT / "data" / "contracts"
PLANTS = {
    "A_water_dry": PlantOptions(archetype="A_compact"),
    "B_water_dry": PlantOptions(),
    "C_water_dry": PlantOptions(archetype="C_oversized"),
    "B_water_pad": PlantOptions(adiabatic=AdiabaticMode.WETTED_PAD),
    "C_water_pad": PlantOptions(archetype="C_oversized", adiabatic=AdiabaticMode.WETTED_PAD),
}


def pick_years(by_year: pd.Series) -> dict[YearKind, int]:
    """The same rule as summarize_hubs.closest_year (metrics.design_year: of two tied years, the warmer,
    then the earliest)."""
    def closest(q: float) -> int:
        return design_year(by_year.rename("v").to_frame(), q, "v")
    return {YearKind.TYPICAL_MEDIAN: closest(0.5), YearKind.WARM_DESIGN_P90: closest(0.9),
            YearKind.EXTREME_MAX: int(by_year.idxmax())}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--hubs", default="")
    a = ap.parse_args(argv)
    m = pd.read_parquet(RES / "hub_year_metrics.parquet")
    sta = pd.read_csv(ROOT / "data" / "processed" / "isd" / "stations_used.csv", dtype={"station": str}).set_index("hub")
    pkg = version("hypocaust-atlas")
    summary = pd.read_csv(RES / "hub_summary.csv").set_index("hub")
    rows = []
    for hub in load_hubs():
        if a.hubs and hub.id not in a.hubs.split(","):
            continue
        bases = weather_bases(hub.id)
        basis = "station" if "station" in bases else "era5land"
        w = bases[basis]
        sel = m[(m.hub == hub.id) & (m.case == "B_water") & (m["mode"] == "dry") & (m.basis == basis)]
        years = pick_years(sel.set_index("year")["cddh_kh"])
        if basis == "station":
            p90 = int(summary.loc[hub.id, "p90_year"])
            if years[YearKind.WARM_DESIGN_P90] != p90:
                raise SystemExit(f"{hub.id}: P90 year {years[YearKind.WARM_DESIGN_P90]} differs from hub_summary {p90}")
        fluid = realistic_fluid(w)
        plants = dict(PLANTS)
        plants["B_realistic_dry"] = PlantOptions(fws_fluid=fluid)
        plants["B_realistic_pad"] = PlantOptions(fws_fluid=fluid, adiabatic=AdiabaticMode.WETTED_PAD)
        epoch = ("ERA5-Land 2000-2025, dry bulb and dew point quantile-mapped to ISD station " + sta.loc[hub.id, "station"]
                 if basis == "station" else "ERA5-Land 2000-2025")
        (OUT / hub.id).mkdir(parents=True, exist_ok=True)
        for kind, y in years.items():
            wy = w[w.index.year == y]
            for name, opt in plants.items():
                r = simulate(wy, opt)
                meta = SiteHourlyMeta(
                    package_version=pkg, hub_id=hub.id, lat=hub.lat, lon=hub.lon,
                    grid_lat=hub.era5land_lat or hub.lat, grid_lon=hub.era5land_lon or hub.lon,
                    archetype=opt.archetype, fws_fluid=opt.fws_fluid, uhi_class=opt.uhi_class,
                    curfew_db=opt.curfew_db, adiabatic=opt.adiabatic.value, setpoint=opt.setpoint.value,
                    epoch=epoch, year_kind=kind, source_year=y)
                path = OUT / hub.id / f"{name}_{kind.value}.parquet"
                write_contract(r, meta, str(path))
                rows.append({"hub": hub.id, "plant": name, "year_kind": kind.value, "source_year": y,
                             "basis": basis, "file": str(path.relative_to(ROOT)).replace("\\", "/")})
        print(hub.id, {k.value: v for k, v in years.items()}, flush=True)
    idx = pd.DataFrame(rows)
    target = RES / ("contracts_index.csv" if not a.hubs else "contracts_index_partial.csv")
    idx.to_csv(target, index=False)
    print("written", len(idx), "files; index", target)
    return 0


if __name__ == "__main__":
    sys.exit(main())
