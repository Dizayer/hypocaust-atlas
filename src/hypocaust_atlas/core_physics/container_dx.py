"""Residual air-side load of the module and its direct-expansion (DX) cooling, plus fan acoustics.

Air-side heat = (1 - phi_liq) * P_IT + UA_env * max(0, T_sol-air - T_indoor),
T_sol-air = T_amb,site + alpha_sol * GHI / h_ext (horizontal roof, long-wave exchange neglected).
DX power = air-side heat / COP(T_amb,site), with COP from the configured curve.
"""
from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

F64 = NDArray[np.float64]


def sol_air_c(t_site_c: ArrayLike, ghi_wm2: ArrayLike, alpha_sol: float, h_ext_w_m2k: float) -> F64:
    return np.asarray(t_site_c, dtype=float) + alpha_sol * np.asarray(ghi_wm2, dtype=float) / h_ext_w_m2k


def dx_cop(t_site_c: ArrayLike, a: float, b: float, c: float, t0_c: float, floor: float) -> F64:
    x = np.maximum(0.0, np.asarray(t_site_c, dtype=float) - t0_c)
    return np.maximum(floor, a - b * x - c * x * x)


def air_side_load_kw(p_it_kw: ArrayLike, phi_liq: float, t_site_c: ArrayLike, ghi_wm2: ArrayLike,
                     ua_env_kw_per_k: float, t_indoor_c: float, alpha_sol: float, h_ext: float) -> F64:
    t_sa = sol_air_c(t_site_c, ghi_wm2, alpha_sol, h_ext)
    return (1.0 - phi_liq) * np.asarray(p_it_kw, dtype=float) + ua_env_kw_per_k * np.maximum(0.0, t_sa - t_indoor_c)


def fan_speed_limit(dL_w_db: float, db_per_decade: float = 50.0) -> float:
    """Highest fan speed ratio that lowers the fan sound power by dL_w_db: L_W ~ k log10(N)."""
    if dL_w_db < 0:
        raise ValueError("dL_w_db must be >= 0")
    return float(10.0 ** (-dL_w_db / db_per_decade))
