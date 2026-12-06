"""Plant simulation, metrics and contract tests on synthetic weather."""
import numpy as np
import pandas as pd
import pytest

from hypocaust_atlas.config import AdiabaticMode, load_defaults
from hypocaust_atlas.contracts.site_hourly import SiteHourlyMeta, YearKind, read_contract, write_contract
from hypocaust_atlas.module1_climate.metrics import _chp_days, year_metrics
from hypocaust_atlas.module1_climate.plant import PlantOptions, simulate

D = load_defaults()


def synthetic_year(t_mean=15.0, amp_day=6.0, amp_year=10.0, dp_dep=8.0, p=101325.0, year=2021):
    idx = pd.date_range(f"{year}-01-01", f"{year}-12-31 23:00", freq="h", tz="UTC")
    h = idx.hour.to_numpy()
    doy = idx.day_of_year.to_numpy()
    t = t_mean + amp_year * np.sin(2 * np.pi * (doy - 110) / 365) + amp_day * np.sin(2 * np.pi * (h - 9) / 24)
    w = pd.DataFrame(index=idx)
    w.index.name = "timestamp_utc"
    w["t_amb_c"] = t
    w["t_dp_c"] = t - dp_dep
    w["p_baro_pa"] = p
    w["ghi_wm2"] = np.clip(800 * np.sin(np.pi * (h - 6) / 12), 0, None)
    w["local_hour"] = h
    w["local_date"] = idx.date
    return w


def test_cool_site_has_no_exceedance():
    r = simulate(synthetic_year(t_mean=8.0))
    m = year_metrics(r, "dry")
    assert m["aeh_h"] == 0 and m["cddh_kh"] == 0 and m["chp_days"] == 0


def test_hot_site_metrics_consistent():
    r = simulate(synthetic_year(t_mean=24.0, amp_year=8.0))
    m = year_metrics(r, "dry")
    assert m["aeh_h"] > 0
    # each exceedance hour is an hour with f < 1, and CDDH / stack bounds the deficit
    f = r["f_cool_max_dry"].to_numpy()
    assert ((r["t_amb_site_c"] > r["ceiling_dry_c"]).to_numpy() == (f < 1 - 1e-9)).all()
    assert m["e_def_mwh_per_mw"] == pytest.approx(((1 - f) * 0.95).sum(), rel=1e-9)
    # second law along the chain
    flowing = r["q_liq_kw_per_mw"] > 0
    assert (r.loc[flowing, "t_tcs_sup_c"] > r.loc[flowing, "t_fws_sup_c"]).all()
    assert (r.loc[flowing, "t_fws_sup_c"] > r.loc[flowing, "t_amb_site_c"]).all()
    assert (r["t_tcs_sup_c"] <= D.rack.t_tcs_max_c - D.rack.dT_ctrl_k + 1e-6).all()


def test_uhi_counted_once():
    w = synthetic_year(t_mean=24.0, amp_year=8.0)
    r0 = simulate(w)
    r1 = simulate(w, PlantOptions(uhi_class="suburban"))
    # with a +1/+2 K offset, CDDH must grow by at most (offset x hours above the ceiling)
    m0, m1 = year_metrics(r0), year_metrics(r1)
    assert m1["cddh_kh"] > m0["cddh_kh"]
    assert m1["cddh_kh"] - m0["cddh_kh"] <= 2.0 * m1["aeh_h"] + 1e-6


def test_adiabatic_never_worse_and_uses_water_only_when_needed():
    w = synthetic_year(t_mean=24.0, amp_year=8.0, dp_dep=15.0)
    rd = simulate(w)
    ra = simulate(w, PlantOptions(adiabatic=AdiabaticMode.RO_MISTING))
    assert (ra["f_cool_max_ad"] >= ra["f_cool_max_dry"] - 1e-12).all()
    assert (ra.loc[ra["f_cool_max_dry"] >= 1, "water_m3_per_mw"] == 0).all()
    assert (ra["dep_ad_k"] <= 0.70 * (ra["t_amb_site_c"] - ra["t_wb_site_c"]) + 1e-9).all()
    assert year_metrics(ra, "ad")["aeh_h"] <= year_metrics(rd, "dry")["aeh_h"]


def test_curfew_only_hurts_at_night():
    w = synthetic_year(t_mean=26.0, amp_year=8.0)
    r0 = simulate(w)
    r1 = simulate(w, PlantOptions(curfew_db=10.0))
    day = (r0["local_hour"] >= 6) & (r0["local_hour"] < 22)
    assert np.allclose(r0.loc[day, "f_cool_max_dry"], r1.loc[day, "f_cool_max_dry"])
    assert (r1.loc[~day, "f_cool_max_dry"] <= r0.loc[~day, "f_cool_max_dry"] + 1e-12).all()


def test_chp_counts_consecutive_stress_days():
    # build 10 days: hot days 3-6 with nights that cannot recover, day 8 hot alone
    idx = pd.date_range("2021-07-01", periods=240, freq="h", tz="UTC")
    h = idx.hour.to_numpy()
    day_no = (idx.day - 1).to_numpy()
    f = np.ones(240)
    fu = np.full(240, 1.2)
    hot = np.isin(day_no, [3, 4, 5, 6, 8]) & (h >= 12) & (h < 18)
    f[hot] = 0.7
    fu[hot] = 0.7
    warm_night = np.isin(day_no, [3, 4, 5, 6, 7]) & ((h >= 22) | (h < 6))
    fu[warm_night] = 1.0            # no spare capacity those nights
    df = pd.DataFrame({"local_hour": h, "local_date": idx.date, "f": f, "fu": fu}, index=idx)
    chp, flags = _chp_days(df, "f", "fu", 950.0, D)
    assert chp == 4
    # day 8: deficit 0.3 * 950 kW * 6 h = 1,710 kWh against a spare of 0.2 * 950 kW * 8 h = 1,520 kWh
    assert flags.sum() == 5


def test_contract_round_trip(tmp_path):
    w = synthetic_year(t_mean=20.0)
    w = w[~((w.index.month == 2) & (w.index.day == 29))]
    r = simulate(w, PlantOptions(adiabatic=AdiabaticMode.WETTED_PAD))
    meta = SiteHourlyMeta(package_version="test", hub_id="synthetic", lat=0, lon=0, grid_lat=0, grid_lon=0,
                          archetype="B_baseline", fws_fluid="water", uhi_class="rural", curfew_db=0,
                          adiabatic="wetted_pad", setpoint="pinned", epoch="synthetic",
                          year_kind=YearKind.TYPICAL_MEDIAN, source_year=2021)
    p = tmp_path / "c.parquet"
    write_contract(r, meta, str(p))
    df, m2 = read_contract(str(p))
    assert m2 == meta and len(df) == 8760


def test_partial_day_at_block_edge_is_not_stress():
    # the last day of a block has no night after it: it must not count as a stress day
    idx = pd.date_range("2021-07-01", periods=24 * 3 - 4, freq="h", tz="UTC")   # ends at 20:00 on day 3
    h = idx.hour.to_numpy()
    f = np.where((h >= 12) & (h < 18), 0.7, 1.0)
    fu = np.where((h >= 12) & (h < 18), 0.7, 1.2)
    df = pd.DataFrame({"local_hour": h, "local_date": idx.date, "f": f, "fu": fu}, index=idx)
    _, flags = _chp_days(df, "f", "fu", 950.0, D)
    assert not flags.iloc[-1]


def test_phi_liq_is_required():
    r = simulate(synthetic_year(t_mean=20.0))
    r.attrs = {}
    with pytest.raises(ValueError):
        year_metrics(r, "dry")


def test_curfew_mask_with_and_without_midnight_wrap():
    from hypocaust_atlas.module1_climate.plant import curfew_mask
    h = np.arange(24)
    assert curfew_mask(h, D).sum() == (24 - D.curfew.start_local_hour) + D.curfew.end_local_hour
    d = D.model_copy(update={"curfew": D.curfew.model_copy(update={"start_local_hour": 0, "end_local_hour": 6})})
    assert curfew_mask(h, d).sum() == 6


def test_wetted_pad_water_and_fan_power():
    w = synthetic_year(t_mean=30.0, amp_year=6.0, dp_dep=15.0)
    dry = simulate(w, PlantOptions())
    pad = simulate(w, PlantOptions(adiabatic=AdiabaticMode.WETTED_PAD))
    derate = D.adiabatic["wetted_pad"].airflow_derate_frac
    # a pad never lowers fan power at the same airflow
    same_air = np.isclose(pad["omega_air"], dry["omega_air"]) & (pad["dep_ad_k"] == 0)
    assert (pad.loc[same_air, "p_fan_kw_per_mw"] >= dry.loc[same_air, "p_fan_kw_per_mw"] - 1e-9).all()
    assert np.allclose(pad["omega_fan"] * derate, pad["omega_air"])
    # water: only the ambient share, (1 - alpha) C_air = C_air / (1 + kappa), is cooled
    from hypocaust_atlas.config import build_chain
    from hypocaust_atlas.core_physics import psychrometrics as psy
    ch = build_chain(D, "B_baseline", "water")
    wet = pad["dep_ad_k"] > 0
    assert wet.any()
    pp = w["p_baro_pa"].to_numpy()[wet.to_numpy()]
    # the air after the pad: its density and heat capacity
    dep = pad.loc[wet, "dep_ad_k"].to_numpy()
    twb = pad.loc[wet, "t_wb_site_c"].to_numpy()
    w_in = psy.humidity_ratio_from_dewpoint(w["t_dp_c"].to_numpy()[wet.to_numpy()], pp)
    w_out = psy.pad_outlet_humidity_ratio(w_in, dep, twb)
    rho = psy.moist_air_density(pad.loc[wet, "t_amb_site_c"].to_numpy() - dep, w_out, pp)
    om_cap = derate * np.ones(int(wet.sum()))
    expect = ch.c_air(rho, om_cap, psy.moist_cp_factor(w_out)) / (1 + ch.kappa) * dep / psy.latent_heat_j_kg(twb) * 3.6
    assert np.allclose(pad.loc[wet, "water_evap_m3_per_mw"].to_numpy(), expect, rtol=1e-9)
    # a modulated pad brings the coil exactly to the ceiling of the air it makes (fixed point)
    mod = wet & (pad["f_cool_max_ad"] >= 1.0 - 1e-12) & (pad["dep_ad_k"] < pad["dep_ad_k"].max())
    gap = (pad.loc[mod, "t_amb_site_c"] - pad.loc[mod, "dep_ad_k"]) - pad.loc[mod, "ceiling_ad_c"]
    assert mod.any() and np.abs(gap).max() < 1e-4
    # and it carries the full heat there: no hour is short by a residue of the fixed point
    short = 1.0 - pad["f_cool_max_ad"]
    assert not ((short > 0) & (short < 1e-6)).any()


def test_moist_air_heat_capacity_and_pad_outlet():
    from hypocaust_atlas.core_physics import psychrometrics as psy
    assert np.isclose(psy.moist_cp_factor(0.0), 1.0)
    w = 0.02
    assert np.isclose(psy.moist_cp_factor(w), (1006.0 + w * 1860.0) / (1.0 + w) / 1006.0)
    # an adiabatic pad keeps the enthalpy (within the small liquid-water term)
    t, dep, p = 40.0, 10.0, 101325.0
    w0 = psy.humidity_ratio_from_dewpoint(15.0, p)
    twb = float(psy.wet_bulb_c(t, w0, p))
    w1 = psy.pad_outlet_humidity_ratio(w0, dep, twb)
    h0, h1 = psy.enthalpy_j_kg(t, w0), psy.enthalpy_j_kg(t - dep, w1)
    assert abs(h1 - h0) / h0 < 0.01
    # air after a pad is cooler and denser
    assert psy.moist_air_density(t - dep, w1, p) > psy.moist_air_density(t, w0, p)


def test_series_trim_chiller_share_against_effectiveness_solve():
    """The trim share of metrics.py against a direct solve: dry cooler fed at the full-load return
    temperature of a chiller that holds the facility supply, coil inlet raised by recirculation."""
    from hypocaust_atlas.config import build_chain
    from hypocaust_atlas.core_physics import psychrometrics as psy
    from hypocaust_atlas.core_physics.heat_exchangers import eps_counterflow
    for arch, fluid in (("B_baseline", "water"), ("A_compact", "water"), ("B_baseline", "pg35")):
        ch = build_chain(D, arch, fluid)
        q = ch.q
        t_lim = D.rack.t_tcs_max_c - D.rack.dT_ctrl_k
        for t_site in (30.0, 36.0, 44.5, 49.0):
            w = psy.humidity_ratio_from_dewpoint(10.0, 101325.0)
            rho = float(psy.moist_air_density(t_site, w, 101325.0))
            cpf = float(psy.moist_cp_factor(w))
            s_k = float(ch.stack_k(rho, 1.0, cpf))
            f_unc = (t_lim - t_site) / s_k
            dt_cdu, dt_fws = q * ch.r_cdu, q / ch.c_fws
            g_metric = 0.0 if f_unc >= 1 else min(1.0, max(0.0, (1 - f_unc) * s_k / (s_k + dt_fws - dt_cdu)))
            # direct: fixed point on the dry-cooler duty
            c_air = float(ch.c_air(rho, 1.0, cpf))
            g_air = rho / ch.rho_ref
            ua = 1.0 / (ch.r_air0 * g_air ** (-ch.m) + ch.r_tube + ch.r_foul)
            cmin, cmax = min(c_air, ch.c_fws), max(c_air, ch.c_fws)
            eps = float(eps_counterflow(ua / cmin, cmin / cmax))
            t_ret = t_lim - dt_cdu + dt_fws
            qdc = 0.0
            for _ in range(200):
                t_coil = t_site + ch.kappa * qdc / c_air
                qdc = max(0.0, eps * cmin * (t_ret - t_coil))
            g_direct = max(0.0, 1.0 - qdc / q) if f_unc < 1 else 0.0
            assert abs(g_metric - g_direct) < 1e-6, (arch, fluid, t_site, g_metric, g_direct)
    # archetype B with water at the rack limit: about 11/17 of the design heat, not all of it
    ch = build_chain(D, "B_baseline", "water")
    s_rated = float(ch.stack_k(ch.rho_ref, 1.0))
    assert abs(s_rated / (s_rated + 10.0 - 4.0) - 11.0 / 17.0) < 0.01


def test_design_year_tie_rule():
    """26 years: the 0.9 quantile sits halfway between ranks 22 and 23, so two years tie.
    The default takes the warmer one; tie="cooler" the other; float noise must not decide."""
    import pandas as pd
    from hypocaust_atlas.module1_climate.metrics import design_year
    vals = [float(i) for i in range(26)]
    vals[3], vals[17] = vals[17], vals[3]  # put the tied years out of order
    df = pd.DataFrame({"cddh_kh": vals}, index=range(2000, 2026))
    q = df.cddh_kh.quantile(0.9)  # 22.5
    lo = int(df.index[df.cddh_kh == 22.0][0])
    hi = int(df.index[df.cddh_kh == 23.0][0])
    assert design_year(df) == hi
    assert design_year(df, tie="cooler") == lo
    df2 = df.copy()
    df2.loc[hi, "cddh_kh"] = 23.0 + 1e-12  # rounding noise
    assert design_year(df2) == hi and design_year(df2, tie="cooler") == lo
    assert abs(q - 22.5) < 1e-12
