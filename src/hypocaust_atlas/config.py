"""Load and validate configs/canonical_defaults.yaml and configs/benchmark_hubs.yaml (Pydantic v2)."""
from __future__ import annotations

from enum import Enum
from functools import lru_cache
from pathlib import Path
from typing import Optional

import yaml
from pydantic import BaseModel, ConfigDict, Field

from .core_physics.heat_exchangers import CDUSpec, Chain, ChainSpec, DryCoolerSpec, FluidSpec

ROOT = Path(__file__).resolve().parents[2]
CONFIGS = ROOT / "configs"


class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class Rack(Strict):
    t_tcs_max_c: float
    dT_ctrl_k: float
    dT_tcs_des_k: float


class Archetype(Strict):
    label: str
    phi_liq: float = Field(gt=0.5, le=1.0)
    cdu_approach_des_k: float = Field(gt=0)
    dc_approach_des_k: float = Field(gt=0)
    dT_fws_des_k: float = Field(gt=0)
    dT_air_des_k: float = Field(gt=0)
    recirc_des_k: float = Field(ge=0)


class FluidCfg(Strict):
    name: str
    mass_fraction: float = Field(ge=0, le=0.6)


class ChainCfg(Strict):
    cdu_hot_side_share_frac: float
    cdu_plate_re_exponent: float
    dc_beta_air_frac: float
    dc_foul_share_frac: float
    dc_m_air: float
    dc_tube_d_in_m: float
    dc_tube_v_m_s: float
    fws_flow_frac: float = Field(default=1.0, gt=0.0, le=1.5)
    t_tcs_mean_c: float
    t_fws_mean_c: float
    tcs_fluid: FluidCfg
    fws_fluids: dict[str, FluidCfg]


class Fans(Strict):
    p_fan_des_kw_per_mw_th: float
    omega_min_frac: float
    sound_law_db_per_decade: float


class Curfew(Strict):
    start_local_hour: int
    end_local_hour: int
    dL_w_db: float = Field(ge=0)


class UHI(Strict):
    day_k: float
    night_k: float


class AdiabaticMode(str, Enum):
    NONE = "none"
    RO_MISTING = "ro_misting"
    WETTED_PAD = "wetted_pad"


class AdiabaticCfg(Strict):
    eps_max: float = Field(gt=0, lt=1)
    airflow_derate_frac: float = Field(gt=0, le=1)
    k_water: float = Field(ge=1)


class DXCop(Strict):
    a: float
    b: float
    c: float
    t0_c: float
    floor: float


class Container(Strict):
    t_indoor_c: float
    ua_env_kw_per_k_per_mw: float
    alpha_sol: float
    h_ext_w_m2k: float
    dx_cop: DXCop


class Pumps(Strict):
    p_pump_kw_per_mw_it: float


class HeatExport(Strict):
    eta_hx_loss_frac: float


class MetricsCfg(Strict):
    severe_deficit_f: float
    severe_hours_per_day: int
    day_start_local_hour: int
    day_end_local_hour: int


class Setpoint(Strict):
    floating_target_c: float


class Defaults(Strict):
    version: str
    rack: Rack
    archetypes: dict[str, Archetype]
    chain: ChainCfg
    fans: Fans
    curfew: Curfew
    uhi_classes: dict[str, UHI]
    uhi_day_hours: tuple[int, int]
    adiabatic: dict[str, AdiabaticCfg]
    container: Container
    pumps: Pumps
    heat_export: HeatExport
    metrics: MetricsCfg
    classes: dict[str, dict[str, float]]
    setpoint: Setpoint


class Hub(Strict):
    id: str
    name: str
    region: str
    lat: float = Field(ge=-90, le=90)
    lon: float = Field(ge=-180, le=180)
    elev_m_blueprint: Optional[float]
    koppen_blueprint: Optional[str]
    in_paper1: bool
    in_paper2: bool
    in_paper3: bool
    # weather point when the hub's own ERA5-Land cell is sea (no land data); the reason goes in the note
    era5land_lat: Optional[float] = None
    era5land_lon: Optional[float] = None
    era5land_note: Optional[str] = None
    # first year of the station record that is used (a step in the record before it); the reason goes
    # in station_note
    station_first_year: Optional[int] = None
    station_note: Optional[str] = None


@lru_cache(maxsize=4)
def load_defaults(path: str | None = None) -> Defaults:
    p = Path(path) if path else CONFIGS / "canonical_defaults.yaml"
    return Defaults.model_validate(yaml.safe_load(p.read_text(encoding="utf-8")))


@lru_cache(maxsize=2)
def load_hubs(path: str | None = None) -> tuple[Hub, ...]:
    p = Path(path) if path else CONFIGS / "benchmark_hubs.yaml"
    return tuple(Hub.model_validate(h) for h in yaml.safe_load(p.read_text(encoding="utf-8"))["hubs"])


def chain_spec(d: Defaults, archetype: str, fws_fluid: str = "water", **override: float) -> ChainSpec:
    """Build the ChainSpec of an archetype. `override` replaces any field by its config name
    (e.g. dc_beta_air_frac=0.7, cdu_approach_des_k=3.5), for the sensitivity analysis."""
    a = d.archetypes[archetype].model_dump()
    c = d.chain.model_dump()
    for k, v in override.items():
        if k in a:
            a[k] = v
        elif k in c:
            c[k] = v
        else:
            raise KeyError(k)
    fl = d.chain.fws_fluids[fws_fluid]
    return ChainSpec(
        cdu=CDUSpec(approach_des_k=a["cdu_approach_des_k"], dT_tcs_des_k=d.rack.dT_tcs_des_k,
                    hot_side_share=c["cdu_hot_side_share_frac"], plate_re_exponent=c["cdu_plate_re_exponent"]),
        dc=DryCoolerSpec(approach_des_k=a["dc_approach_des_k"], dT_fws_des_k=a["dT_fws_des_k"],
                         dT_air_des_k=a["dT_air_des_k"], recirc_des_k=a["recirc_des_k"],
                         beta_air=c["dc_beta_air_frac"], foul_share=c["dc_foul_share_frac"], m_air=c["dc_m_air"],
                         tube_d_in_m=c["dc_tube_d_in_m"], tube_v_m_s=c["dc_tube_v_m_s"]),
        tcs_fluid=FluidSpec(d.chain.tcs_fluid.name, d.chain.tcs_fluid.mass_fraction),
        fws_fluid=FluidSpec(fl.name, fl.mass_fraction),
        t_tcs_mean_c=c["t_tcs_mean_c"], t_fws_mean_c=c["t_fws_mean_c"], fws_flow_frac=c["fws_flow_frac"],
    )


def build_chain(d: Defaults, archetype: str, fws_fluid: str = "water", **override: float) -> Chain:
    a = d.archetypes[archetype]
    phi = override.pop("phi_liq", a.phi_liq)
    return Chain(chain_spec(d, archetype, fws_fluid, **override), q_des_w=phi * 1.0e6)
