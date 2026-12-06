"""SiteHourlyContract: the 8,760-hour hand-off from Module 1 to Modules 2 and 3.

A contract file is a Parquet table with one row per hour (29 February removed) and the columns below,
plus metadata (hub, archetype, options, weather epoch and year kind) in the Parquet key-value metadata.
`validate_frame` checks names, length, ranges and the order of temperatures along the chain.
"""
from __future__ import annotations

from enum import Enum
from typing import Literal

import numpy as np
import pandas as pd
from pydantic import BaseModel, ConfigDict

HOURS_PER_YEAR = 8760

# column -> (unit, lower bound, upper bound); None = unbounded
COLUMNS: dict[str, tuple[str, float | None, float | None]] = {
    "local_hour": ("h", 0, 23),
    "t_amb_site_c": ("degC", -80.0, 65.0),
    "t_wb_site_c": ("degC", -80.0, 40.0),
    "p_baro_pa": ("Pa", 50_000.0, 110_000.0),
    "ghi_wm2": ("W/m2", 0.0, 1_500.0),
    "f_cool_max_dry": ("-", 0.0, 1.0),
    "f_cool_max_ad": ("-", 0.0, 1.0),
    "p_cool_kw_per_mw": ("kW_e/MW_IT", 0.0, 1_000.0),
    "water_m3_per_mw": ("m3/h/MW_IT", 0.0, 50.0),
    "q_fws_avail_kw_per_mw": ("kW_th/MW_IT", 0.0, 1_000.0),
    "t_fws_sup_c": ("degC", -60.0, 60.0),
    "t_fws_ret_c": ("degC", -60.0, 80.0),
}


class YearKind(str, Enum):
    TYPICAL_MEDIAN = "TYPICAL_MEDIAN"
    WARM_DESIGN_P90 = "WARM_DESIGN_P90"
    EXTREME_MAX = "EXTREME_MAX"


class SiteHourlyMeta(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    contract_version: Literal["1.0"] = "1.0"
    package_version: str
    hub_id: str
    lat: float
    lon: float
    grid_lat: float
    grid_lon: float
    archetype: str
    fws_fluid: str
    uhi_class: str
    curfew_db: float
    adiabatic: str
    setpoint: str
    epoch: str            # e.g. "ERA5-Land 2000-2025" or "ISIMIP3b ssp585 2041-2050"
    year_kind: YearKind
    source_year: int      # the weather year the 8,760 hours come from


def validate_frame(df: pd.DataFrame) -> None:
    if len(df) != HOURS_PER_YEAR:
        raise ValueError(f"expected {HOURS_PER_YEAR} rows, got {len(df)}")
    if df.index.name != "timestamp_utc" or str(df.index.tz) != "UTC":
        raise ValueError("index must be 'timestamp_utc' in UTC")
    missing = [c for c in COLUMNS if c not in df.columns]
    if missing:
        raise ValueError(f"missing columns: {missing}")
    for c, (_, lo, hi) in COLUMNS.items():
        v = df[c].to_numpy(dtype=float)
        if np.isnan(v).any():
            raise ValueError(f"NaN in {c}")
        if lo is not None and v.min() < lo - 1e-9:
            raise ValueError(f"{c} below {lo}: {v.min()}")
        if hi is not None and v.max() > hi + 1e-9:
            raise ValueError(f"{c} above {hi}: {v.max()}")
    if ((df.index.month == 2) & (df.index.day == 29)).any():
        raise ValueError("29 February must be removed")
    # second-law order along the chain (whenever heat flows)
    flowing = df["q_fws_avail_kw_per_mw"].to_numpy() > 0
    if (df["t_fws_ret_c"].to_numpy()[flowing] < df["t_fws_sup_c"].to_numpy()[flowing] - 1e-6).any():
        raise ValueError("FWS return colder than supply")
    if (df["t_fws_sup_c"].to_numpy()[flowing] < df["t_wb_site_c"].to_numpy()[flowing] - 1e-6).any():
        raise ValueError("FWS supply below the wet-bulb temperature")


def write_contract(df: pd.DataFrame, meta: SiteHourlyMeta, path: str) -> None:
    import pyarrow as pa
    import pyarrow.parquet as pq
    cols = list(COLUMNS)
    out = df[cols].copy()
    validate_frame(out)
    table = pa.Table.from_pandas(out)
    md = dict(table.schema.metadata or {})
    md[b"hypocaust_atlas.site_hourly"] = meta.model_dump_json().encode()
    md[b"hypocaust_atlas.units"] = str({c: u for c, (u, _, _) in COLUMNS.items()}).encode()
    pq.write_table(table.replace_schema_metadata(md), path)


def read_contract(path: str) -> tuple[pd.DataFrame, SiteHourlyMeta]:
    import pyarrow.parquet as pq
    t = pq.read_table(path)
    meta = SiteHourlyMeta.model_validate_json(t.schema.metadata[b"hypocaust_atlas.site_hourly"])
    df = t.to_pandas()
    validate_frame(df)
    return df, meta
