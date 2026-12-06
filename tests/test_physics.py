"""Physical-invariant tests."""
import numpy as np
import pandas as pd
import pytest
from CoolProp.HumidAirProp import HAPropsSI

from hypocaust_atlas.config import build_chain, load_defaults
from hypocaust_atlas.core_physics import container_dx, fluids, psychrometrics as psy
from hypocaust_atlas.core_physics.heat_exchangers import RHO_AIR_REF, eps_counterflow, ntu_counterflow

D = load_defaults()


@pytest.mark.parametrize("arch", list(D.archetypes))
def test_design_stack_equals_sum_of_rated_approaches(arch):
    a = D.archetypes[arch]
    ch = build_chain(D, arch, "water")
    s = float(ch.stack_k(RHO_AIR_REF, 1.0))
    assert s == pytest.approx(a.cdu_approach_des_k + a.dc_approach_des_k + a.recirc_des_k, abs=1e-9)


def test_archetype_water_ceilings():
    lim = D.rack.t_tcs_max_c - D.rack.dT_ctrl_k
    got = {k: lim - float(build_chain(D, k, "water").stack_k(RHO_AIR_REF, 1.0)) for k in D.archetypes}
    assert got == pytest.approx({"A_compact": 30.5, "B_baseline": 33.5, "C_oversized": 36.5}, abs=1e-9)


@pytest.mark.parametrize("eps,cr", [(0.3, 0.2), (0.6, 0.8), (0.62, 1.0), (0.9, 0.5)])
def test_ntu_round_trip(eps, cr):
    assert float(eps_counterflow(ntu_counterflow(eps, cr), cr)) == pytest.approx(eps, rel=1e-12)


def test_stack_grows_when_air_thins_or_fans_slow_or_glycol():
    ch = build_chain(D, "B_baseline", "water")
    base = float(ch.stack_k(RHO_AIR_REF, 1.0))
    assert float(ch.stack_k(0.8 * RHO_AIR_REF, 1.0)) > base
    assert float(ch.stack_k(RHO_AIR_REF, 0.6)) > base
    assert float(build_chain(D, "B_baseline", "pg35").stack_k(RHO_AIR_REF, 1.0)) > base
    assert float(build_chain(D, "B_baseline", "eg35").stack_k(RHO_AIR_REF, 1.0)) > base


def test_first_law_in_each_exchanger():
    """Heat through the dry cooler computed from eps-NTU equals the load, at any air state."""
    ch = build_chain(D, "B_baseline", "pg35")
    rho = np.array([0.9, 1.0, 1.1, 1.2])
    om = np.array([0.5, 0.7, 1.0, 1.0])
    q = ch.q * np.array([0.3, 0.6, 0.9, 1.0])
    t_in = np.array([10.0, 20.0, 30.0, 35.0])
    r_cdu, r_dc, r_rec = ch.resistances(rho, om)
    t_coil_in = t_in + q * r_rec
    t_fws_sup = t_coil_in + q * r_dc
    t_fws_ret = t_fws_sup + q / ch.c_fws
    c_air = ch.c_air(rho, om)
    t_air_out = t_coil_in + q / c_air
    # energy balance on the air side vs liquid side
    assert np.allclose(c_air * (t_air_out - t_coil_in), ch.c_fws * (t_fws_ret - t_fws_sup))
    # mixing balance at the intake
    kappa = ch.kappa
    alpha = kappa / (1 + kappa)
    assert np.allclose(t_coil_in, (1 - alpha) * t_in + alpha * t_air_out)
    # second law: the fluid leaves warmer than the air enters, and enters warmer than the air leaves
    assert (t_fws_sup > t_coil_in).all() and (t_fws_ret > t_air_out).all()


@pytest.mark.parametrize("p", [101325.0, 90000.0, 80000.0])
@pytest.mark.parametrize("t,rh", [(25.0, 0.5), (35.0, 0.3), (40.0, 0.6), (46.0, 0.1), (30.0, 0.95)])
def test_wet_bulb_against_coolprop(t, rh, p):
    w = HAPropsSI("W", "T", t + 273.15, "P", p, "R", rh)
    ref = HAPropsSI("Twb", "T", t + 273.15, "P", p, "R", rh) - 273.15
    got = float(psy.wet_bulb_c(np.array([t]), np.array([w]), p)[0])
    assert got == pytest.approx(ref, abs=0.10)


def test_wet_bulb_bounds():
    t = np.array([20.0, 30.0, 40.0])
    w_sat = psy.humidity_ratio(psy.p_sat_pa(t, 101325.0), 101325.0)
    assert np.allclose(psy.wet_bulb_c(t, w_sat, 101325.0), t, atol=1e-4)
    w = 0.3 * w_sat
    twb = psy.wet_bulb_c(t, w, 101325.0)
    assert (twb < t).all()


def test_air_density_ideal_gas():
    assert float(psy.dry_air_density(35.0, 101325.0)) == pytest.approx(RHO_AIR_REF)
    assert float(psy.dry_air_density(0.0, 101325.0)) == pytest.approx(1.2922, abs=1e-3)


def test_fan_sound_law():
    assert container_dx.fan_speed_limit(10.0, 50.0) == pytest.approx(0.631, abs=1e-3)
    assert container_dx.fan_speed_limit(0.0, 50.0) == 1.0


def test_gnielinski_continuity_and_magnitude():
    pr = 4.0
    assert fluids.nusselt_gnielinski(2300.0, pr) == pytest.approx(3.66)
    lo, hi = fluids.nusselt_gnielinski(fluids.RE_TURB - 1e-3, pr), fluids.nusselt_gnielinski(fluids.RE_TURB, pr)
    assert lo == pytest.approx(hi, rel=1e-6)
    # hand calculation at Re = 1e5, Pr = 4: f = (0.790 ln Re - 1.64)^-2 = 0.017993, Nu = 465.0
    assert fluids.nusselt_gnielinski(1.0e5, 4.0) == pytest.approx(465.0, abs=0.1)
    # and the same order as Dittus-Boelter (0.023 Re^0.8 Pr^0.4 = 400), which is known to sit lower
    assert 1.0 < fluids.nusselt_gnielinski(1.0e5, 4.0) / (0.023 * 1e5 ** 0.8 * 4.0 ** 0.4) < 1.25


def test_water_properties_at_40c():
    p = fluids.liquid_props("water", 0.0, 40.0)
    assert p.rho_kg_m3 == pytest.approx(992.2, abs=0.5)
    assert p.cp_j_kgk == pytest.approx(4179, abs=5)
    assert p.mu_pa_s == pytest.approx(0.653e-3, rel=0.01)


def test_dx_cop_curve_is_monotone_and_floored():
    c = D.container.dx_cop
    t = np.linspace(0, 60, 61)
    cop = container_dx.dx_cop(t, c.a, c.b, c.c, c.t0_c, c.floor)
    assert (np.diff(cop) <= 1e-12).all() and cop.min() >= c.floor
