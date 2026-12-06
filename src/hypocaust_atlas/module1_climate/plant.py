"""Hour-by-hour simulation of one modular plant on one weather series.

The plant runs its IT at full design load (1 MW_IT) every hour: Phase 1 asks how much of that load
the chain can reject, not how a real load profile would use it. Results are per MW_IT.

Capacity. With the fans at their highest allowed speed omega_cap(t) (1, or the curfew limit at
night, times the airflow derate of wetted pads when they are installed), the full-load approach
stack S(t) = q_des (R_CDU + R_DC + R_recirc) gives

    f_unc(t) = (T_lim - T_in(t)) / S(t),     f(t) = clip(f_unc, 0, 1),     T_lim = T_TCS,max - dT_ctrl

T_in is the air temperature the coil would see without recirculation: the site temperature
(gridded temperature + UHI) for dry operation, or that temperature less the adiabatic depression.
The local "ceiling" is T_lim - S(t): the highest site temperature at which the full load is rejected.

Adiabatic assist is modulated: depression = min(eps_max (T_site - T_wb), max(0, T_site - ceiling)),
and it acts on the ambient air only: the re-entrained exhaust enters the coil without crossing the pad
(conservative for the hours).

Air properties. The capacity rate of
the air uses the heat capacity of moist air, and with a pad the density and humidity of the air after
the pad (a short fixed point, since the depression depends on the ceiling). That density stands in for
the density at the fan, which moves a fixed volume.

Series trim chiller. f is the share of the design liquid heat the dry
cooler alone can carry at the rack limit; 1 - f is the heat that would have to be shed. A trim chiller
in series after the dry cooler, holding the facility supply at full load, leaves the dry cooler a warmer
inlet and carries only (1 - f_unc) S / (S + dT_FWS - dT_CDU) of the design heat (clipped to [0, 1]),
with dT_FWS = q_des / C_FWS and dT_CDU = q_des R_CDU at full load. The plant records S and the two
differences; metrics.py computes the trim metrics.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum

import numpy as np
import pandas as pd

from ..config import AdiabaticMode, Defaults, build_chain, load_defaults
from ..core_physics import container_dx, psychrometrics as psy


class SetpointPolicy(str, Enum):
    # rack supply held at T_lim while the fans can still slow down; once they reach omega_min the
    # supply falls below T_lim in cold weather (no bypass or valve is modeled)
    HEAT_RECOVERY_PINNED_45C = "pinned"
    FLOATING_EFFICIENCY = "floating"         # fans work to hold the supply at setpoint.floating_target_c


@dataclass(frozen=True)
class PlantOptions:
    archetype: str = "B_baseline"
    fws_fluid: str = "water"
    uhi_class: str = "rural"
    curfew_db: float = 0.0
    adiabatic: AdiabaticMode = AdiabaticMode.NONE
    setpoint: SetpointPolicy = SetpointPolicy.HEAT_RECOVERY_PINNED_45C
    overrides: dict = field(default_factory=dict)   # chain/archetype overrides (sensitivity analysis)


def uhi_offset_k(local_hour: np.ndarray, d: Defaults, uhi_class: str) -> np.ndarray:
    u = d.uhi_classes[uhi_class]
    h0, h1 = d.uhi_day_hours           # both ends included: [8, 19] is 12 day hours
    day = (local_hour >= h0) & (local_hour <= h1)
    return np.where(day, u.day_k, u.night_k)


def curfew_mask(local_hour: np.ndarray, d: Defaults) -> np.ndarray:
    s, e = d.curfew.start_local_hour, d.curfew.end_local_hour
    if s > e:                          # wraps midnight, e.g. 22 to 6
        return (local_hour >= s) | (local_hour < e)
    return (local_hour >= s) & (local_hour < e)


def simulate(weather: pd.DataFrame, opt: PlantOptions = PlantOptions(), d: Defaults | None = None) -> pd.DataFrame:
    d = d or load_defaults()
    ov = dict(opt.overrides)
    t_ctrl = ov.pop("dT_ctrl_k", d.rack.dT_ctrl_k)
    uhi_scale = ov.pop("uhi_scale", 1.0)
    eps_override = ov.pop("eps_ad_max", None)
    chain = build_chain(d, opt.archetype, opt.fws_fluid, **ov)
    phi = chain.q / 1.0e6
    q_des = chain.q

    hour = weather["local_hour"].to_numpy()
    t_amb = weather["t_amb_c"].to_numpy(dtype=float)
    p = weather["p_baro_pa"].to_numpy(dtype=float)
    w = psy.humidity_ratio_from_dewpoint(weather["t_dp_c"].to_numpy(dtype=float), p)
    t_site = t_amb + uhi_scale * uhi_offset_k(hour, d, opt.uhi_class)
    rho = psy.moist_air_density(t_site, w, p)
    cpf = psy.moist_cp_factor(w)

    night = curfew_mask(hour, d)
    om_curfew = container_dx.fan_speed_limit(opt.curfew_db, d.fans.sound_law_db_per_decade)
    om_cap_dry = np.where(night, om_curfew, 1.0)
    ad = None if opt.adiabatic == AdiabaticMode.NONE else d.adiabatic[opt.adiabatic.value]
    # a pad cuts the airflow at a given fan speed (~4 %); it does not cut fan power,
    # so omega below is the airflow ratio and the fan runs at omega / derate
    derate = ad.airflow_derate_frac if ad else 1.0
    om_cap = om_cap_dry * derate

    t_lim = d.rack.t_tcs_max_c - t_ctrl
    s_dry = chain.stack_k(rho, om_cap_dry, cpf)
    f_unc_dry = (t_lim - t_site) / s_dry
    f_dry = np.clip(f_unc_dry, 0.0, 1.0)
    ceiling_dry = t_lim - s_dry

    out = pd.DataFrame(index=weather.index)
    out["local_hour"] = hour
    out["local_date"] = weather["local_date"].to_numpy()
    out["t_amb_site_c"] = t_site
    out["p_baro_pa"] = p
    out["ghi_wm2"] = weather["ghi_wm2"].to_numpy(dtype=float)
    t_wb = psy.wet_bulb_c(t_site, w, p)
    out["t_wb_site_c"] = t_wb
    out["ceiling_dry_c"] = ceiling_dry
    out["stack_dry_k"] = s_dry
    out["f_unc_dry"] = f_unc_dry
    out["f_cool_max_dry"] = f_dry

    if ad is not None:
        eps = eps_override if eps_override is not None else ad.eps_max
        dep_max = eps * np.maximum(0.0, t_site - t_wb)

        def after_pad(dep_k):
            w_out = psy.pad_outlet_humidity_ratio(w, dep_k, t_wb)
            return psy.moist_air_density(t_site - dep_k, w_out, p), psy.moist_cp_factor(w_out)

        # full wetting: the capacity the pad can give (f_unc_ad)
        rho_full, cpf_full = after_pad(dep_max)
        s_full = chain.stack_k(rho_full, om_cap, cpf_full)
        f_unc_ad = (t_lim - (t_site - dep_max)) / s_full
        # modulated pad: the depression that brings the coil to its ceiling, with the air it makes
        rho_ad, cpf_ad = rho, cpf
        dep = np.zeros_like(t_site)
        for _ in range(12):
            s_ad = chain.stack_k(rho_ad, om_cap, cpf_ad)
            dep_new = np.minimum(dep_max, np.maximum(0.0, t_site - (t_lim - s_ad)))
            change = float(np.max(np.abs(dep_new - dep))) if len(dep) else 0.0
            dep = dep_new
            rho_ad, cpf_ad = after_pad(dep)
            if change < 1e-6:
                break
        s_ad = chain.stack_k(rho_ad, om_cap, cpf_ad)
        ceiling_ad = t_lim - s_ad
        t_in = t_site - dep
        # a modulating pad holds the coil at its ceiling (f = 1); only at full wetting can the coil be
        # warmer than the ceiling. Without this, the stopping tolerance of the fixed point leaves f a few
        # 1e-8 below 1 in modulated hours, and they would count as hours above the ceiling.
        full = dep >= dep_max
        f_ad = np.where(full, np.clip((t_lim - t_in) / s_ad, 0.0, 1.0), 1.0)
        c_air = chain.c_air(rho_ad, om_cap, cpf_ad)            # W/K
        # water evaporated = sensible heat removed / latent heat. The depression acts on the ambient
        # stream only, which carries (1 - alpha) C_air = C_air / (1 + kappa) of the coil flow; the
        # recirculated share is already warm exhaust. c_air is taken at the pad outlet, while
        # pad_outlet_humidity_ratio uses the inlet heat capacity: a small difference in the water
        # evaporated, beside the blowdown factor k_water
        evap_kg_s = c_air / (1.0 + chain.kappa) * dep / psy.latent_heat_j_kg(t_wb)
        out["dep_ad_k"] = dep
        out["f_unc_ad"] = f_unc_ad
        out["f_cool_max_ad"] = f_ad
        out["ceiling_ad_c"] = ceiling_ad
        out["stack_ad_k"] = s_full
        out["water_evap_m3_per_mw"] = evap_kg_s * 3600.0 / 1000.0
        out["water_m3_per_mw"] = out["water_evap_m3_per_mw"] * ad.k_water
        f_used = f_ad
        t_eff = t_in
        om_hi = om_cap
        rho_eff, cpf_eff = rho_ad, cpf_ad
    else:
        out["f_cool_max_ad"] = f_dry
        out["f_unc_ad"] = f_unc_dry
        out["dep_ad_k"] = 0.0
        out["water_evap_m3_per_mw"] = 0.0
        out["water_m3_per_mw"] = 0.0
        f_used = f_dry
        t_eff = t_site
        om_hi = om_cap_dry
        rho_eff, cpf_eff = rho, cpf

    # ---- operating point: heat actually rejected and fan speed needed for the set point
    q_liq = q_des * np.minimum(1.0, f_used)
    target = t_lim if opt.setpoint == SetpointPolicy.HEAT_RECOVERY_PINNED_45C else d.setpoint.floating_target_c
    lo = np.full_like(t_site, d.fans.omega_min_frac * derate)
    hi = np.asarray(om_hi, dtype=float).copy()

    def t_sup(om: np.ndarray) -> np.ndarray:
        r_cdu, r_dc, r_rec = chain.resistances(rho_eff, om, cpf_eff)
        return t_eff + q_liq * (r_cdu + r_dc + r_rec)

    ok_at_min = t_sup(lo) <= target + 1e-9
    for _ in range(30):
        mid = 0.5 * (lo + hi)
        good = t_sup(mid) <= target + 1e-9
        hi = np.where(good, mid, hi)
        lo = np.where(good, lo, mid)
    omega = np.where(ok_at_min, d.fans.omega_min_frac * derate, hi)     # airflow ratio
    t_tcs_sup = np.minimum(t_sup(omega), t_lim) if opt.setpoint == SetpointPolicy.HEAT_RECOVERY_PINNED_45C else t_sup(omega)
    r_cdu, _, _ = chain.resistances(rho_eff, omega, cpf_eff)
    t_fws_sup = t_tcs_sup - q_liq * r_cdu
    t_fws_ret = t_fws_sup + q_liq / chain.c_fws

    # ---- electrical loads (kW per MW_IT)
    p_it_kw = 1000.0 * np.ones_like(t_site)
    q_air_kw = container_dx.air_side_load_kw(p_it_kw, phi, t_site, out["ghi_wm2"].to_numpy(),
                                             d.container.ua_env_kw_per_k_per_mw, d.container.t_indoor_c,
                                             d.container.alpha_sol, d.container.h_ext_w_m2k)
    c = d.container.dx_cop
    cop = container_dx.dx_cop(t_site, c.a, c.b, c.c, c.t0_c, c.floor)
    # fan power in a fixed system scales with rho * omega^3
    omega_fan = omega / derate                                          # fan speed ratio
    p_fan_kw = (d.fans.p_fan_des_kw_per_mw_th * (q_des / 1.0e6) * omega_fan ** 3
                * rho_eff / chain.spec.dc.rated_air_density)
    p_pump_kw = d.pumps.p_pump_kw_per_mw_it * np.ones_like(t_site)
    out["omega_fan"] = omega_fan
    out["omega_air"] = omega
    out["q_liq_kw_per_mw"] = q_liq / 1000.0
    out["q_air_kw_per_mw"] = q_air_kw
    out["cop_dx"] = cop
    out["p_fan_kw_per_mw"] = p_fan_kw
    out["p_dx_kw_per_mw"] = q_air_kw / cop
    out["p_pump_kw_per_mw"] = p_pump_kw
    out["p_cool_kw_per_mw"] = p_fan_kw + q_air_kw / cop + p_pump_kw
    out["t_tcs_sup_c"] = t_tcs_sup
    out["t_fws_sup_c"] = t_fws_sup
    out["t_fws_ret_c"] = t_fws_ret
    out["q_fws_avail_kw_per_mw"] = d.heat_export.eta_hx_loss_frac * q_liq / 1000.0
    out.attrs["design"] = dict(chain.design, phi_liq=phi, t_lim_c=t_lim,
                               dt_cdu_full_k=q_des * chain.r_cdu, dt_fws_full_k=q_des / chain.c_fws)
    return out
