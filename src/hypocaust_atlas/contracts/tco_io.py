"""Phase 2 input/output schemas (stub). Filled in Phase 2; frozen names only.

Phase 2 reads SiteHourlyContract files and never re-implements thermodynamics.
"""
from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class Money(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    amount: float
    currency_code: Literal["USD", "EUR"]


class TCOInputs(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    site_hourly_paths: list[str]
    horizon_years: int = Field(ge=1, le=30)
    discount_rate_frac: float = Field(ge=0, le=0.5)
    fx_eur_to_usd: float = Field(gt=0)
    pod_size_mw_it: float = Field(gt=0, le=50)
