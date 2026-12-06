"""Phase 3 input/output schemas (stub). Filled in Phase 3.

Phase 3 imports the site-specific ceiling and the hourly FWS temperatures from Phase 1 contracts;
it never hard-codes a dry-cooler ceiling.
"""
from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field


class HeatReuseInputs(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)
    site_hourly_path: str
    phi_liq: float = Field(gt=0, le=1)                  # canonical name for the liquid capture fraction
    eta_hx_loss_frac: float = Field(gt=0.9, le=1.0)
    pod_size_mw_it: float = Field(gt=0, le=50)
    sink_max_kw_th: float = Field(ge=0)
