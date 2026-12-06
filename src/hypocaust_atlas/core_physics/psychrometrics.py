"""Moist-air relations at the local barometric pressure. Vectorized over NumPy arrays.

Temperatures in degC, pressures in Pa, humidity ratio in kg water per kg dry air.

Saturation vapour pressure over water: the Arden Buck equation with the coefficients 6.1121 hPa,
18.678, 257.14 and 234.5, as printed in the Buck Research CR-1A hygrometer manual, Appendix 1 (revised
July 1996; opened 29 Nov 2026), which gives them as variations on Buck (1981), "New equations for
computing vapor pressure and enhancement factor", J. Appl. Meteorol. 20, 1527-1532. The enhancement
factor of moist air f = 1.0007 + 3.46e-6 P(hPa) is attributed to Buck (1981), which could not be
opened; the CR-1A manual gives another form, which differs from it by 0.03 to 0.07 % at 30 to 40 degC
and 1,013 hPa. The values were also checked against CoolProp HAPropsSI (tests: wet bulb within
0.1 degC over 15 states). Over ice below 0 degC the water formula is still used:
the model only needs wet-bulb temperatures in warm weather, where adiabatic assist can run.

The wet-bulb temperature is the thermodynamic one, solved from the enthalpy balance of adiabatic
saturation at the local pressure (no sea-level fit).
"""
from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

EPS = 0.621945          # ratio of molar masses water / dry air (18.01528 / 28.9645)
R_DRY = 287.058         # J/(kg K), specific gas constant of dry air
CP_DRY = 1006.0         # J/(kg K), dry air near 20-40 degC
CP_VAP = 1860.0         # J/(kg K), water vapour
CP_LIQ = 4186.0         # J/(kg K), liquid water
H_FG0 = 2.501e6         # J/kg, latent heat of vaporisation at 0 degC

F64 = NDArray[np.float64]


def p_sat_pa(t_c: ArrayLike, p_pa: ArrayLike | None = None) -> F64:
    """Saturation vapour pressure of water in moist air (Pa): Buck equation (1996 coefficients) with
    the enhancement factor of Buck (1981). See the module docstring."""
    t = np.asarray(t_c, dtype=float)
    ew = 611.21 * np.exp((18.678 - t / 234.5) * t / (257.14 + t))
    if p_pa is None:
        return ew
    p_hpa = np.asarray(p_pa, dtype=float) / 100.0
    f = 1.0007 + 3.46e-6 * p_hpa
    return f * ew


def humidity_ratio(p_vap_pa: ArrayLike, p_pa: ArrayLike) -> F64:
    pv = np.asarray(p_vap_pa, dtype=float)
    return EPS * pv / (np.asarray(p_pa, dtype=float) - pv)


def humidity_ratio_from_dewpoint(t_dp_c: ArrayLike, p_pa: ArrayLike) -> F64:
    return humidity_ratio(p_sat_pa(t_dp_c, p_pa), p_pa)


def enthalpy_j_kg(t_c: ArrayLike, w: ArrayLike) -> F64:
    """Specific enthalpy of moist air per kg of dry air, reference 0 degC dry air and liquid water."""
    t = np.asarray(t_c, dtype=float)
    return CP_DRY * t + np.asarray(w, dtype=float) * (H_FG0 + CP_VAP * t)


def latent_heat_j_kg(t_c: ArrayLike) -> F64:
    """Latent heat of vaporisation of water, linear in temperature (2.501 MJ/kg at 0 degC)."""
    return H_FG0 - 2369.0 * np.asarray(t_c, dtype=float)


def wet_bulb_c(t_c: ArrayLike, w: ArrayLike, p_pa: ArrayLike, n_iter: int = 30) -> F64:
    """Thermodynamic wet-bulb temperature (degC) at local pressure.

    Solves h(T, W) + (Ws(Twb) - W) cp_liq Twb = h(Twb, Ws(Twb)) for Twb by Newton iteration with a
    numerical derivative, starting from the dew point / dry-bulb midpoint and bounded to [Tdp, T].
    """
    t = np.asarray(t_c, dtype=float)
    w = np.asarray(w, dtype=float)
    p = np.broadcast_to(np.asarray(p_pa, dtype=float), t.shape)
    h_in = enthalpy_j_kg(t, w)

    def resid(tw: F64) -> F64:
        ws = humidity_ratio(p_sat_pa(tw, p), p)
        return h_in + (ws - w) * CP_LIQ * tw - enthalpy_j_kg(tw, ws)

    # bounds: the dew point (lower) and the dry bulb (upper)
    pv = w * p / (EPS + w)
    lo = dew_point_from_pv(pv, p)
    hi = t.copy()
    tw = 0.5 * (lo + hi)
    for _ in range(n_iter):
        r = resid(tw)
        d = (resid(tw + 1e-3) - r) / 1e-3
        step = np.where(d != 0.0, r / d, 0.0)
        tw = np.clip(tw - step, lo, hi)
        if np.all(np.abs(step) < 1e-6):
            break
    return tw


def dew_point_from_pv(p_vap_pa: ArrayLike, p_pa: ArrayLike, n_iter: int = 20) -> F64:
    """Inverse of p_sat_pa (with enhancement factor) by Newton iteration."""
    pv = np.asarray(p_vap_pa, dtype=float)
    p = np.broadcast_to(np.asarray(p_pa, dtype=float), pv.shape)
    # Magnus start
    a, b = 17.62, 243.12
    g = np.log(np.maximum(pv, 1e-6) / 611.2)
    td = b * g / (a - g)
    for _ in range(n_iter):
        f = p_sat_pa(td, p) - pv
        d = (p_sat_pa(td + 1e-3, p) - p_sat_pa(td, p)) / 1e-3
        step = f / d
        td = td - step
        if np.all(np.abs(step) < 1e-7):
            break
    return td


def moist_cp_factor(w: ArrayLike) -> F64:
    """Heat capacity of moist air per kg of moist air, relative to dry air:
    (cp_dry + w cp_vap) / (1 + w) / cp_dry = (1 + 1.849 w) / (1 + w)."""
    w = np.asarray(w, dtype=float)
    return (1.0 + w * CP_VAP / CP_DRY) / (1.0 + w)


def pad_outlet_humidity_ratio(w: ArrayLike, depression_k: ArrayLike, t_wb_c: ArrayLike) -> F64:
    """Humidity ratio after an adiabatic pad that cools the air by depression_k: the sensible heat
    given up, (cp_dry + w cp_vap) * depression, evaporates water at the latent heat of the wet bulb."""
    w = np.asarray(w, dtype=float)
    return w + (CP_DRY + w * CP_VAP) * np.asarray(depression_k, dtype=float) / latent_heat_j_kg(t_wb_c)


def moist_air_density(t_c: ArrayLike, w: ArrayLike, p_pa: ArrayLike) -> F64:
    """Density of moist air (kg of moist air per m3)."""
    t_k = np.asarray(t_c, dtype=float) + 273.15
    w = np.asarray(w, dtype=float)
    rho_dry_part = np.asarray(p_pa, dtype=float) / (R_DRY * t_k * (1.0 + w / EPS))
    return rho_dry_part * (1.0 + w)


def dry_air_density(t_c: ArrayLike, p_pa: ArrayLike) -> F64:
    return np.asarray(p_pa, dtype=float) / (R_DRY * (np.asarray(t_c, dtype=float) + 273.15))
