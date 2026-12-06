"""Cascaded heat-rejection chain: rack loop (TCS) -> CDU -> facility loop (FWS) -> dry cooler -> air.

At fixed flows, every temperature difference of the chain is proportional to the heat load, so

    T_TCS,sup - T_amb,site = Q_liq * (R_CDU + R_DC + R_recirc)                                (1)

with, for a counterflow exchanger whose hot stream leaves at the cold end,

    cold-end approach = Q * (1 / (eps * C_min) - 1 / C_hot)                                     (2)

(derivation in the paper, Section 2). R_recirc = kappa / C_air, kappa = alpha / (1 - alpha), comes
from a mixing balance at the coil intake when a fraction alpha of the exhaust air is drawn back in.

The design point is a catalogue rating with water in both loops, sea-level air and fans at full
speed. Off design, the code changes:
- the air side: mass velocity G = rho * omega * V_des (fans move volume); air-film resistance
  scales as G^-m, and C_air = G * cp, with the heat capacity of moist air per kg of moist air,
  cp_da (1 + 1.849 w) / (1 + w), passed as cp_factor;
- the liquids: C = rho * cp * V at the design volume flow; tube-side (dry cooler) and plate-side
  (CDU) film coefficients scale with the fluid as computed in fluids.py.
"""
from __future__ import annotations

from dataclasses import dataclass, field

import numpy as np
from numpy.typing import ArrayLike, NDArray

from . import fluids

F64 = NDArray[np.float64]
RHO_AIR_REF = 101325.0 / (287.058 * (35.0 + 273.15))  # dry air at 101.325 kPa and 35 degC (rating air)
# The rating is for dry air. An hour of moist air has a lower density but a higher heat capacity per
# kg; with both (cp_factor from psychrometrics.moist_cp_factor) a humid hour at 35 degC rates within
# 0.01 degC of dry air. The moist density with the dry-air heat capacity would put humid hours
# 0.04-0.13 degC below the rating.


# ---------------------------------------------------------------- effectiveness relations
def eps_counterflow(ntu: ArrayLike, cr: ArrayLike) -> F64:
    ntu = np.asarray(ntu, dtype=float)
    cr = np.asarray(cr, dtype=float)
    out = np.empty(np.broadcast(ntu, cr).shape)
    ntu_b, cr_b = np.broadcast_arrays(ntu, cr)
    one = np.isclose(cr_b, 1.0, atol=1e-9)
    out[one] = ntu_b[one] / (1.0 + ntu_b[one])
    nb, cb = ntu_b[~one], cr_b[~one]
    e = np.exp(-nb * (1.0 - cb))
    out[~one] = (1.0 - e) / (1.0 - cb * e)
    return out


def ntu_counterflow(eps: float, cr: float) -> float:
    if not 0.0 < eps < 1.0:
        raise ValueError("effectiveness must be in (0, 1)")
    if abs(cr - 1.0) < 1e-9:
        return eps / (1.0 - eps)
    return float(np.log((1.0 - eps * cr) / (1.0 - eps)) / (1.0 - cr))


# ---------------------------------------------------------------- specifications
@dataclass(frozen=True)
class FluidSpec:
    name: str = "water"          # water | pg | eg
    mass_fraction: float = 0.0


@dataclass(frozen=True)
class CDUSpec:
    approach_des_k: float = 4.0       # TCS supply - FWS supply at design load, water/water
    dT_tcs_des_k: float = 10.0
    hot_side_share: float = 0.5       # share of 1/UA on the TCS side at design
    plate_re_exponent: float = 0.7


@dataclass(frozen=True)
class DryCoolerSpec:
    approach_des_k: float = 6.0       # FWS supply - coil air inlet at design load, water, sea level
    dT_fws_des_k: float = 10.0
    dT_air_des_k: float = 10.0
    recirc_des_k: float = 1.0         # intake rise from exhaust re-entrainment at design
    beta_air: float = 0.78            # air-side share of 1/UA at design
    foul_share: float = 0.03          # fouling + wall share of 1/UA at design
    m_air: float = 0.62               # air film h ~ G^m
    tube_d_in_m: float = 0.0116
    tube_v_m_s: float = 1.0           # tube velocity at design volume flow
    rated_air_density: float = RHO_AIR_REF


@dataclass(frozen=True)
class ChainSpec:
    cdu: CDUSpec = field(default_factory=CDUSpec)
    dc: DryCoolerSpec = field(default_factory=DryCoolerSpec)
    tcs_fluid: FluidSpec = field(default_factory=FluidSpec)
    fws_fluid: FluidSpec = field(default_factory=FluidSpec)
    t_tcs_mean_c: float = 45.0        # temperatures at which liquid properties are taken
    t_fws_mean_c: float = 45.0
    fws_flow_frac: float = 1.0        # FWS volume flow relative to the water design (pump curve with glycol)


# ---------------------------------------------------------------- the chain
class Chain:
    """Design-point inversion and hourly off-design resistances, per watt of liquid heat at design.

    All conductances are expressed for a design liquid load q_des_w (W). Results are in K/W.
    """

    def __init__(self, spec: ChainSpec, q_des_w: float):
        self.spec = spec
        self.q = float(q_des_w)
        cdu, dc = spec.cdu, spec.dc

        # --- design (catalogue) capacity rates, water in both loops
        c_tcs0 = self.q / cdu.dT_tcs_des_k
        c_fws0 = self.q / dc.dT_fws_des_k
        c_air0 = self.q / dc.dT_air_des_k

        # --- CDU, counterflow, hot = TCS, cold = FWS
        a = cdu.approach_des_k
        cmin, cmax = min(c_tcs0, c_fws0), max(c_tcs0, c_fws0)
        t_tcs_ret_minus_fws_sup = a + self.q / c_tcs0
        eps_cdu = self.q / (cmin * t_tcs_ret_minus_fws_sup)
        ua_cdu0 = ntu_counterflow(eps_cdu, cmin / cmax) * cmin
        # --- dry cooler, counterflow (multi-row cross-counterflow coil), hot = FWS, cold = air
        a = dc.approach_des_k
        cmin, cmax = min(c_fws0, c_air0), max(c_fws0, c_air0)
        if dc.dT_air_des_k > dc.dT_fws_des_k + a:
            raise ValueError("air would leave hotter than the fluid enters: infeasible rating")
        eps_dc = self.q / (cmin * (a + self.q / c_fws0))
        ua_dc0 = ntu_counterflow(eps_dc, cmin / cmax) * cmin

        # --- resistance split at design
        r_dc0 = 1.0 / ua_dc0
        self.r_air0 = dc.beta_air * r_dc0
        self.r_foul = dc.foul_share * r_dc0
        r_tube0 = (1.0 - dc.beta_air - dc.foul_share) * r_dc0
        if r_tube0 <= 0:
            raise ValueError("beta_air + foul_share must be < 1")
        r_cdu0 = 1.0 / ua_cdu0
        r_cdu_hot0 = cdu.hot_side_share * r_cdu0
        r_cdu_cold0 = (1.0 - cdu.hot_side_share) * r_cdu0

        # --- actual fluids (same pumps: the volume flow of the water design, times fws_flow_frac)
        phi_f = spec.fws_flow_frac
        w = fluids.liquid_props("water", 0.0, spec.t_fws_mean_c)
        f = fluids.liquid_props(spec.fws_fluid.name, spec.fws_fluid.mass_fraction, spec.t_fws_mean_c)
        self.c_fws = c_fws0 * (f.rho_kg_m3 * f.cp_j_kgk) / (w.rho_kg_m3 * w.cp_j_kgk) * phi_f
        wt = fluids.liquid_props("water", 0.0, spec.t_tcs_mean_c)
        ft = fluids.liquid_props(spec.tcs_fluid.name, spec.tcs_fluid.mass_fraction, spec.t_tcs_mean_c)
        self.c_tcs = c_tcs0 * (ft.rho_kg_m3 * ft.cp_j_kgk) / (wt.rho_kg_m3 * wt.cp_j_kgk)

        h_tube = fluids.tube_h_ratio(spec.fws_fluid.name, spec.fws_fluid.mass_fraction, spec.t_fws_mean_c,
                                     dc.tube_v_m_s * phi_f, dc.tube_d_in_m, ref_velocity_m_s=dc.tube_v_m_s)
        h_cdu_cold = fluids.plate_h_ratio(spec.fws_fluid.name, spec.fws_fluid.mass_fraction,
                                          spec.t_fws_mean_c, cdu.plate_re_exponent) * phi_f ** cdu.plate_re_exponent
        h_cdu_hot = fluids.plate_h_ratio(spec.tcs_fluid.name, spec.tcs_fluid.mass_fraction,
                                         spec.t_tcs_mean_c, cdu.plate_re_exponent)
        self.r_tube = r_tube0 / h_tube
        ua_cdu = 1.0 / (r_cdu_hot0 / h_cdu_hot + r_cdu_cold0 / h_cdu_cold)
        cmin, cmax = min(self.c_tcs, self.c_fws), max(self.c_tcs, self.c_fws)
        eps = float(eps_counterflow(ua_cdu / cmin, cmin / cmax))
        self.r_cdu = 1.0 / (eps * cmin) - 1.0 / self.c_tcs

        self.c_air0 = c_air0
        self.kappa = dc.recirc_des_k / dc.dT_air_des_k  # alpha / (1 - alpha)
        self.m = dc.m_air
        self.rho_ref = dc.rated_air_density
        self.design = {"eps_cdu": eps_cdu, "ua_cdu0_w_k": ua_cdu0, "eps_dc": eps_dc, "ua_dc0_w_k": ua_dc0,
                       "h_tube_ratio": h_tube, "h_cdu_cold_ratio": h_cdu_cold, "h_cdu_hot_ratio": h_cdu_hot,
                       "c_fws_ratio": self.c_fws / c_fws0, "c_tcs_ratio": self.c_tcs / c_tcs0}

    def c_air(self, rho: ArrayLike, omega: ArrayLike, cp_factor: ArrayLike = 1.0) -> F64:
        """Air capacity rate (W/K). cp_factor: heat capacity of the air relative to dry air."""
        g = np.asarray(rho, dtype=float) / self.rho_ref * np.asarray(omega, dtype=float)
        return self.c_air0 * g * np.asarray(cp_factor, dtype=float)

    def resistances(self, rho: ArrayLike, omega: ArrayLike, cp_factor: ArrayLike = 1.0) -> tuple[F64, F64, F64]:
        """R_CDU, R_DC, R_recirc (K/W) for air density rho (kg/m3), fan speed ratio omega and the
        heat capacity of the air relative to dry air (cp_factor). The air-film coefficient follows the
        mass velocity only; its weak dependence on cp (about cp^(1/3)) is neglected."""
        g = np.asarray(rho, dtype=float) / self.rho_ref * np.asarray(omega, dtype=float)
        c_air = self.c_air0 * g * np.asarray(cp_factor, dtype=float)
        ua = 1.0 / (self.r_air0 * g ** (-self.m) + self.r_tube + self.r_foul)
        cmin = np.minimum(c_air, self.c_fws)
        cmax = np.maximum(c_air, self.c_fws)
        eps = eps_counterflow(ua / cmin, cmin / cmax)
        r_dc = 1.0 / (eps * cmin) - 1.0 / self.c_fws
        r_rec = self.kappa / c_air
        r_cdu = np.full_like(r_dc, self.r_cdu)
        return r_cdu, r_dc, r_rec

    def stack_k(self, rho: ArrayLike, omega: ArrayLike, cp_factor: ArrayLike = 1.0) -> F64:
        """Full-load approach stack (K): T_TCS,sup - T_amb,site at the design liquid load."""
        r_cdu, r_dc, r_rec = self.resistances(rho, omega, cp_factor)
        return self.q * (r_cdu + r_dc + r_rec)
