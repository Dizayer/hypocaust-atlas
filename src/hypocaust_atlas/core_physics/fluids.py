"""Liquid properties and tube-side heat transfer.

Properties come from CoolProp (Bell et al. 2014). Water is CoolProp's IAPWS-95 water; the glycol
mixtures are CoolProp's incompressible mixtures MPG (propylene glycol) and MEG (ethylene glycol),
given by mass fraction. CoolProp documents these mixtures as fits of Melinder (2010).

No ASHRAE property tables are used.
"""
from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache
import math

import CoolProp.CoolProp as CP

P_LIQ_PA = 2.0e5  # loop pressure used for property calls (properties of liquids barely depend on it)


@dataclass(frozen=True)
class LiquidProps:
    """Properties of a liquid at one temperature. SI units."""
    rho_kg_m3: float
    cp_j_kgk: float
    k_w_mk: float
    mu_pa_s: float

    @property
    def pr(self) -> float:
        return self.cp_j_kgk * self.mu_pa_s / self.k_w_mk

    @property
    def nu_m2_s(self) -> float:
        return self.mu_pa_s / self.rho_kg_m3


def _coolprop_name(fluid: str, mass_fraction: float) -> str:
    fluid = fluid.lower()
    if fluid == "water" or mass_fraction == 0.0:
        return "Water"
    if fluid in ("pg", "propylene_glycol", "mpg"):
        return f"INCOMP::MPG[{mass_fraction:.4f}]"
    if fluid in ("eg", "ethylene_glycol", "meg"):
        return f"INCOMP::MEG[{mass_fraction:.4f}]"
    raise ValueError(f"unknown fluid {fluid!r}")


@lru_cache(maxsize=512)
def liquid_props(fluid: str, mass_fraction: float, t_c: float) -> LiquidProps:
    """Properties of water or a water-glycol mixture at t_c (degC)."""
    if not 0.0 <= mass_fraction <= 0.6:
        raise ValueError("mass fraction must be in [0, 0.6]")
    name = _coolprop_name(fluid, mass_fraction)
    t_k = t_c + 273.15
    rho = CP.PropsSI("D", "T", t_k, "P", P_LIQ_PA, name)
    cp = CP.PropsSI("C", "T", t_k, "P", P_LIQ_PA, name)
    k = CP.PropsSI("L", "T", t_k, "P", P_LIQ_PA, name)
    mu = CP.PropsSI("V", "T", t_k, "P", P_LIQ_PA, name)
    return LiquidProps(float(rho), float(cp), float(k), float(mu))


def freezing_point_c(fluid: str, mass_fraction: float) -> float:
    """Freezing temperature from CoolProp (T_freeze of the incompressible fit); 0 degC for water."""
    name = _coolprop_name(fluid, mass_fraction)
    if name == "Water":
        return 0.0
    return float(CP.PropsSI("T_freeze", "T", 300.0, "P", P_LIQ_PA, name)) - 273.15


RE_TURB = 4000.0  # start of the turbulent Gnielinski equation (Gnielinski 2013)


def friction_factor_petukhov(re: float) -> float:
    """Darcy friction factor for smooth tubes, f = (0.790 ln Re - 1.64)^-2 (Petukhov 1970)."""
    return (0.790 * math.log(re) - 1.64) ** -2


def nusselt_gnielinski(re: float, pr: float) -> float:
    """Mean Nusselt number in a smooth tube, fully developed flow.

    Turbulent (Re >= 4000): Gnielinski (1975/1976). Laminar (Re <= 2300): constant-wall-temperature
    value 3.66. In between: the linear interpolation of Gnielinski (2013), as reported by Meyer et al.
    (2019): Nu = (1 - g) Nu_lam(2300) + g Nu_turb(4000), g = (Re - 2300) / (4000 - 2300).
    Entrance effects are ignored (long coil circuits).
    """
    if re <= 0 or pr <= 0:
        raise ValueError("Re and Pr must be positive")

    def turb(r: float) -> float:
        f = friction_factor_petukhov(r)
        return (f / 8.0) * (r - 1000.0) * pr / (1.0 + 12.7 * math.sqrt(f / 8.0) * (pr ** (2.0 / 3.0) - 1.0))

    if re >= RE_TURB:
        return turb(re)
    nu_lam = 3.66
    if re <= 2300.0:
        return nu_lam
    g = (re - 2300.0) / (RE_TURB - 2300.0)
    return (1.0 - g) * nu_lam + g * turb(RE_TURB)


def tube_h_ratio(fluid: str, mass_fraction: float, t_c: float, velocity_m_s: float, d_in_m: float,
                 ref: tuple[str, float] = ("water", 0.0), ref_velocity_m_s: float | None = None) -> float:
    """Ratio h(fluid at velocity) / h(reference fluid at ref_velocity) in the same tube. By default both
    at the same velocity (fixed pump volume flow); ref_velocity_m_s compares with the design velocity
    when the pump delivers less with glycol."""
    def h(fl: str, x: float, v: float) -> float:
        p = liquid_props(fl, x, t_c)
        re = p.rho_kg_m3 * v * d_in_m / p.mu_pa_s
        return nusselt_gnielinski(re, p.pr) * p.k_w_mk / d_in_m

    v_ref = velocity_m_s if ref_velocity_m_s is None else ref_velocity_m_s
    return h(fluid, mass_fraction, velocity_m_s) / h(*ref, v_ref)


def plate_h_ratio(fluid: str, mass_fraction: float, t_c: float, exponent_re: float = 0.7,
                  ref: tuple[str, float] = ("water", 0.0)) -> float:
    """Ratio h(fluid) / h(reference) in a plate heat exchanger channel at the same volume flow.

    Uses the usual power-law form Nu = C Re^n Pr^(1/3) of chevron-plate correlations, so that
    h ratio = (k/k0) (Re/Re0)^n (Pr/Pr0)^(1/3), with Re/Re0 = (rho/mu)/(rho0/mu0).
    """
    p = liquid_props(fluid, mass_fraction, t_c)
    p0 = liquid_props(*ref, t_c)
    re_ratio = (p.rho_kg_m3 / p.mu_pa_s) / (p0.rho_kg_m3 / p0.mu_pa_s)
    return (p.k_w_mk / p0.k_w_mk) * re_ratio ** exponent_re * (p.pr / p0.pr) ** (1.0 / 3.0)
