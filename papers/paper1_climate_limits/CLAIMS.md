# Numbers quoted in the Phase 1 manuscript

Made by `claims.py`. Do not edit by hand. Each row: the placeholder used in the sources of the paper, the text printed and where it comes from.

| Key | Printed | Source |
|:---|---:|:---|
| `jnb_n_candidates` | 11 | results/station_candidates.csv: johannesburg candidates within 60 km spanning 2016-2024 |
| `jnb_n_ge70` | 1 | results/station_candidates.csv: johannesburg candidates with coverage >= 0.70 |
| `jnb_lanseria_cov` | 94 | results/station_candidates.csv: LANSERIA coverage, % |
| `jnb_lanseria_km` | 21 | results/station_candidates.csv: LANSERIA distance, km |
| `jnb_lanseria_dh` | 313 | results/station_candidates.csv: LANSERIA height below the hub, m |
| `jnb_irene_cov` | 46 | results/station_candidates.csv: PRETORIA/IRENE coverage, % |
| `jnb_irene_km` | 12 | results/station_candidates.csv: PRETORIA/IRENE distance, km |
| `jnb_irene_dh` | 190 | results/station_candidates.csv: PRETORIA/IRENE height below the hub, m |
| `jnb_baragwanath_cov` | 68 | results/station_candidates.csv: JOHANNESBURG BARAGWANATH coverage, % |
| `jnb_baragwanath_km` | 53 | results/station_candidates.csv: JOHANNESBURG BARAGWANATH distance, km |
| `jnb_baragwanath_dh` | 64 | results/station_candidates.csv: JOHANNESBURG BARAGWANATH height below the hub, m |
| `olk_n_candidates` | 1 | results/station_candidates.csv: olkaria candidates |
| `olk_narok_km` | 55 | results/station_candidates.csv: olkaria only candidate distance, km |
| `olk_narok_cov` | 12 | results/station_candidates.csv: olkaria only candidate coverage, % |
| `n_station_hubs` | 30 | results/station_check.csv: hubs with a station |
| `raw_bias_mean` | −0.7 | results/station_check.csv: mean raw_bias_k |
| `raw_hot99_mean` | −1.6 | results/station_check.csv: mean raw_bias_hot99_k |
| `raw_hot99_min` | −4.6 | results/station_check.csv: min raw_bias_hot99_k (2016-2024, the station's whole record) |
| `raw_hot99_max` | −0.4 | results/station_check.csv: max raw_bias_hot99_k (2016-2024) |
| `raw_yearmax_mean` | −1.6 | results/station_check.csv: mean raw_bias_yearmax_k |
| `lapse_hot99_mean` | −1.5 | results/station_check.csv: mean lapse_bias_hot99_k |
| `adj_hot99_mean` | −0.6 | results/station_check.csv: mean test_adj_bias_hot99_k (fit 2016-2020, test 2021-2024) |
| `test_raw_hot99_mean` | −1.6 | results/station_check.csv: mean test_raw_bias_hot99_k |
| `adj_yearmax_mean` | −0.5 | results/station_check.csv: mean test_adj_bias_yearmax_k |
| `test_raw_yearmax_mean` | −1.7 | results/station_check.csv: mean test_raw_bias_yearmax_k |
| `singapore_test_hours_station` | 196 | results/station_check.csv: singapore test_hours_station (hours above 33.5 degC, 2021-2024) |
| `singapore_test_hours_raw` | 0 | results/station_check.csv: singapore test_hours_raw (hours above 33.5 degC, 2021-2024) |
| `singapore_test_hours_adj` | 979 | results/station_check.csv: singapore test_hours_adj (hours above 33.5 degC, 2021-2024) |
| `marseille_test_hours_station` | 255 | results/station_check.csv: marseille test_hours_station (hours above 33.5 degC, 2021-2024) |
| `marseille_test_hours_raw` | 18 | results/station_check.csv: marseille test_hours_raw (hours above 33.5 degC, 2021-2024) |
| `marseille_test_hours_adj` | 457 | results/station_check.csv: marseille test_hours_adj (hours above 33.5 degC, 2021-2024) |
| `sydney_test_hours_station` | 53 | results/station_check.csv: sydney test_hours_station (hours above 33.5 degC, 2021-2024) |
| `sydney_test_hours_raw` | 51 | results/station_check.csv: sydney test_hours_raw (hours above 33.5 degC, 2021-2024) |
| `sydney_test_hours_adj` | 32 | results/station_check.csv: sydney test_hours_adj (hours above 33.5 degC, 2021-2024) |
| `tail_qm_hours_err` | 131 | results/tail_check_summary.csv: qm100 hours_abs_err_mean |
| `tail_raw_hours_err` | 262 | results/tail_check_summary.csv: raw hours_abs_err_mean |
| `tail_qm_yearmax_mae` | 0.8 | results/tail_check_summary.csv: qm100 yearmax_mae_k |
| `tail_best_yearmax_mae` | 0.8 | results/tail_check_summary.csv: smallest yearmax_mae_k of the mapped variants |
| `n_humidity_hubs` | 30 | results/humidity_check_summary.csv: hubs |
| `wb_yearmax_bias_raw` | −0.65 | results/humidity_check_summary.csv: raw wb_yearmax_bias_k |
| `wb_yearmax_bias_t_only` | −0.33 | results/humidity_check_summary.csv: t_only wb_yearmax_bias_k |
| `wb_yearmax_bias_t_and_td` | −0.13 | results/humidity_check_summary.csv: t_and_td wb_yearmax_bias_k |
| `wb_bias_cairo_raw` | −3.5 | results/humidity_check.csv: cairo raw wb_yearmax_bias_k |
| `wb_bias_cairo_t_and_td` | −1.0 | results/humidity_check.csv: cairo t_and_td wb_yearmax_bias_k |
| `wb_bias_dubai_raw` | −1.6 | results/humidity_check.csv: dubai raw wb_yearmax_bias_k |
| `wb_bias_dubai_t_and_td` | −0.5 | results/humidity_check.csv: dubai t_and_td wb_yearmax_bias_k |
| `wb_bias_hyderabad_raw` | −2.1 | results/humidity_check.csv: hyderabad raw wb_yearmax_bias_k |
| `wb_bias_hyderabad_t_and_td` | 0.4 | results/humidity_check.csv: hyderabad t_and_td wb_yearmax_bias_k |
| `wb_bias_sydney_raw` | −2.2 | results/humidity_check.csv: sydney raw wb_yearmax_bias_k |
| `wb_bias_sydney_t_and_td` | −2.8 | results/humidity_check.csv: sydney t_and_td wb_yearmax_bias_k |
| `dubai_pad_idx_station` | 6.8 | results/humidity_check.csv: dubai pad_hours_per_year_station (mean of the test years 2021-2024) |
| `dubai_pad_idx_mapped` | 0.8 | results/humidity_check.csv: dubai t_and_td pad_hours_per_year (fit 2016-2020, test 2021-2024) |
| `st_n_other` | 29 | results/station_check.csv: hubs with a station other than johannesburg, count |
| `st_cov_min` | 73 | results/station_check.csv: hubs with a station other than johannesburg, smallest share of hours reported 2016-2024, % (full precision, _cov_full) |
| `st_cov_max` | 100 | results/station_check.csv: hubs with a station other than johannesburg, largest share of hours reported 2016-2024, % (full precision, _cov_full) |
| `st_km_min` | 0.6 | results/station_check.csv: hubs with a station other than johannesburg, shortest distance, km |
| `st_km_max` | 34.5 | results/station_check.csv: hubs with a station other than johannesburg, longest distance, km |
| `ceiling_A_0` | 30.66 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 0 m |
| `ceiling_A_1850` | 27.9 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 1850 m |
| `ceiling_A_pg35` | 27.4 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35 |
| `ceiling_A_eg35` | 28.2 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS eg35 |
| `ceiling_B_0` | 33.54 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 0 m |
| `ceiling_B_1850` | 31.4 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 1850 m |
| `ceiling_B_pg35` | 30.6 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35 |
| `ceiling_B_eg35` | 31.3 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS eg35 |
| `ceiling_C_0` | 36.47 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 0 m |
| `ceiling_C_1850` | 34.8 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 1850 m |
| `ceiling_C_pg35` | 34.0 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35 |
| `ceiling_C_eg35` | 34.6 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS eg35 |
| `ceiling_B_pg35_flow095` | 30.3 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35, {'fws_flow_frac': 0.95} |
| `ceiling_B_pg35_flow095_delta` | −0.28 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure: ceiling_B_pg35_flow095 minus ceiling_B_pg35 |
| `ceiling_B_pg35_flow090` | 30.0 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35, {'fws_flow_frac': 0.9} |
| `ceiling_B_pg35_flow090_delta` | −0.61 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure: ceiling_B_pg35_flow090 minus ceiling_B_pg35 |
| `ceiling_B_pg35_cdu04` | 30.3 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35, {'cdu_hot_side_share_frac': 0.4} |
| `ceiling_B_pg35_cdu04_delta` | −0.33 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure: ceiling_B_pg35_cdu04 minus ceiling_B_pg35 |
| `ceiling_B_pg35_cdu06` | 30.9 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, sea level, FWS pg35, {'cdu_hot_side_share_frac': 0.6} |
| `ceiling_B_pg35_cdu06_delta` | 0.33 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure: ceiling_B_pg35_cdu06 minus ceiling_B_pg35 |
| `tube_d_mm` | 11.6 | configs/canonical_defaults.yaml: dc_tube_d_in_m, mm |
| `tube_v` | 1.0 | configs/canonical_defaults.yaml: dc_tube_v_m_s, m/s |
| `tube_t_prop` | 45 | configs/canonical_defaults.yaml: t_fws_mean_c, degC |
| `re_tube_water` | 19,280 | model: fluids.liquid_props at t_fws_mean_c, Re = rho v d / mu with dc_tube_v_m_s and dc_tube_d_in_m, water |
| `re_tube_pg35` | 7,347 | model: fluids.liquid_props at t_fws_mean_c, Re = rho v d / mu with dc_tube_v_m_s and dc_tube_d_in_m, 35 % propylene glycol |
| `re_tube_pg35_flow090` | 6,613 | model: fluids.liquid_props at t_fws_mean_c, Re = rho v d / mu with dc_tube_v_m_s and dc_tube_d_in_m, 35 % propylene glycol at 0.9 of the design flow |
| `re_tube_sobol_min` | 3,819 | model: fluids.liquid_props at t_fws_mean_c, Re = rho v d / mu with dc_tube_v_m_s and dc_tube_d_in_m, 40 % propylene glycol at 0.6 m/s (the low corner of Table 3) |
| `re_turb` | 4,000 | src/hypocaust_atlas/core_physics/fluids.py: RE_TURB |
| `uhi_day_from` | 08:00 | configs/canonical_defaults.yaml: uhi_day_hours[0], local hour, included |
| `uhi_day_to` | 20:00 | configs/canonical_defaults.yaml: uhi_day_hours[1] + 1 (the last day hour is included) |
| `n_hubs` | 30 | results/hub_summary.csv: rows |
| `n_final_I` | 2 | results/hub_summary.csv: class_B_final == I |
| `n_station_I` | 2 | results/hub_summary.csv: class_B == I (station basis, era5land for Olkaria) |
| `n_classC_I` | 10 | results/hub_summary.csv: class_C == I |
| `n_final_IIA` | 12 | results/hub_summary.csv: class_B_final == II-A |
| `n_station_IIA` | 12 | results/hub_summary.csv: class_B == II-A (station basis, era5land for Olkaria) |
| `n_classC_IIA` | 7 | results/hub_summary.csv: class_C == II-A |
| `n_final_IIB` | 16 | results/hub_summary.csv: class_B_final == II-B |
| `n_station_IIB` | 16 | results/hub_summary.csv: class_B == II-B (station basis, era5land for Olkaria) |
| `n_classC_IIB` | 13 | results/hub_summary.csv: class_C == II-B |
| `n_final_IIIA` | 0 | results/hub_summary.csv: class_B_final == III-A |
| `n_station_IIIA` | 0 | results/hub_summary.csv: class_B == III-A (station basis, era5land for Olkaria) |
| `n_classC_IIIA` | 0 | results/hub_summary.csv: class_C == III-A |
| `n_final_IIIB` | 0 | results/hub_summary.csv: class_B_final == III-B |
| `n_station_IIIB` | 0 | results/hub_summary.csv: class_B == III-B (station basis, era5land for Olkaria) |
| `n_classC_IIIB` | 0 | results/hub_summary.csv: class_C == III-B |
| `n_obs_hubs` | 28 | results/hub_summary.csv: hubs with an observed-basis class |
| `no_obs_hubs` | Johannesburg and Hyderabad | results/hub_summary.csv: hubs without an observed-basis class |
| `n_obs_changed` | 0 | results/hub_summary.csv: class_B_final != class_B |
| `obs_changed_hubs` | none | results/hub_summary.csv: hubs whose final class differs from the station class |
| `n_iib_volume` | 3 | results/hub_summary.csv: final II-B with water_Bpad_p90 > 150 L/MWh |
| `iib_volume_hubs` | Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_summary.csv: final II-B by water volume |
| `n_iib_basin_only` | 13 | results/hub_summary.csv: final II-B with water <= 150 L/MWh (basin stress only) |
| `n_water_over150` | 3 | results/hub_summary.csv: water_Bpad_p90 > 150 L/MWh, any class |
| `water_over150_hubs` | Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_summary.csv: hubs above 150 L/MWh |
| `n_bws_raw_above1` | 8 | results/hub_summary.csv: bws_ratio > 1 (raw Aqueduct ratio, arid basins set to 1.0 excluded) |
| `n_bws_high` | 16 | results/hub_summary.csv: bws_ratio >= 0.40 |
| `n_aeh_zero` | 2 | results/hub_summary.csv: aeh_B_p90_h == 0 |
| `aeh_zero_hubs` | Luleå and Dublin | results/hub_summary.csv: hubs with aeh_B_p90_h == 0 |
| `n_aeh_le5` | 3 | results/hub_summary.csv: aeh_B_p90_h <= 5 |
| `n_aeh_ge1000` | 4 | results/hub_summary.csv: aeh_B_p90_h >= 1000 |
| `aeh_ge1000_hubs` | Phoenix, Riyadh, Dubai / Abu Dhabi and Hyderabad | results/hub_summary.csv: hubs with aeh_B_p90_h >= 1000 |
| `n_aeh_100_1000` | 13 | results/hub_summary.csv: 100 < aeh_B_p90_h < 1000 |
| `aeh_B_p90_median_hubs` | 112 | results/hub_summary.csv: median over hubs of aeh_B_p90_h |
| `trim_over_ptdf_min` | 0.65 | results/hub_summary.csv: min over hubs with a deficit of ptdf_trim_B_p90_pct / ptdf_B_p90_pct |
| `trim_over_ptdf_max` | 0.85 | results/hub_summary.csv: max of that ratio |
| `trim_B_p90_max` | 85 | results/hub_summary.csv: largest ptdf_trim_B_p90_pct, % |
| `trim_B_p90_max_hub` | Riyadh | results/hub_summary.csv: its hub |
| `etrim_over_edef_median` | 0.65 | results/hub_summary.csv: median over hubs with a deficit of etrim / edef, P90 year |
| `n_ptdf100` | 3 | results/hub_summary.csv: ptdf_B_p90_pct = 100 |
| `ptdf100_hubs` | Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_summary.csv: hubs with ptdf_B_p90_pct = 100 |
| `n_C_le5` | 13 | results/hub_summary.csv: aeh_C_p90_h <= 5 |
| `n_A_le5` | 2 | results/hub_summary.csv: aeh_A_p90_h <= 5 |
| `n_chp_any` | 0 | results/hub_summary.csv: chp_Bpad_p90_days > 0 |
| `paris_aehB` | 53 | results/hub_summary.csv: paris aeh_B_p90_h |
| `paris_aehBmed` | 6 | results/hub_summary.csv: paris aeh_B_median_h |
| `paris_aehBmax` | 76 | results/hub_summary.csv: paris aeh_B_max_h |
| `paris_aehA` | 122 | results/hub_summary.csv: paris aeh_A_p90_h |
| `paris_aehC` | 10 | results/hub_summary.csv: paris aeh_C_p90_h |
| `paris_ptdfB` | 41 | results/hub_summary.csv: paris ptdf_B_p90_pct |
| `paris_edefB` | 8.5 | results/hub_summary.csv: paris edef_B_p90_mwh_per_mw |
| `paris_waterpad` | 3 | results/hub_summary.csv: paris water_Bpad_p90_l_per_mwh |
| `paris_twbmax` | 24.9 | results/hub_summary.csv: paris t_wb_max_c |
| `paris_bws` | 0.13 | data/processed/aqueduct/hub_bws.csv: paris bws_raw (full precision) |
| `paris_p90year` | 2020 | results/hub_summary.csv: paris p90_year |
| `paris_trimB` | 27 | results/hub_summary.csv: paris ptdf_trim_B_p90_pct |
| `paris_etrimB` | 5.5 | results/hub_summary.csv: paris etrim_B_p90_mwh_per_mw |
| `paris_class` | II-A | results/hub_summary.csv: paris class_B_final |
| `paris_tmaxobs` | 41.8 | results/hub_summary.csv: paris t_max_obs_c |
| `paris_aehBobsmax` | 52 | results/hub_summary.csv: paris aeh_B_obs_max_h |
| `paris_ptdfBobsmax` | 76 | results/hub_summary.csv: paris ptdf_B_obs_max_pct |
| `paris_aehpadobs` | 0 | results/hub_summary.csv: paris aeh_Bpad_obs_p90_h |
| `paris_aehpadobsmax` | 0 | results/hub_summary.csv: paris aeh_Bpad_obs_max_h |
| `paris_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: paris ptdf_Bpad_obs_max_pct |
| `paris_twbmaxobs` | 24.7 | results/hub_summary.csv: paris t_wb_max_obs_c |
| `paris_obsyears` | 2016-2024 (9) | results/hub_summary.csv: paris obs_years |
| `frankfurt_aehB` | 74 | results/hub_summary.csv: frankfurt aeh_B_p90_h |
| `frankfurt_aehBmed` | 6 | results/hub_summary.csv: frankfurt aeh_B_median_h |
| `frankfurt_aehBmax` | 102 | results/hub_summary.csv: frankfurt aeh_B_max_h |
| `frankfurt_aehA` | 173 | results/hub_summary.csv: frankfurt aeh_A_p90_h |
| `frankfurt_aehC` | 19 | results/hub_summary.csv: frankfurt aeh_C_p90_h |
| `frankfurt_ptdfB` | 51 | results/hub_summary.csv: frankfurt ptdf_B_p90_pct |
| `frankfurt_edefB` | 14.8 | results/hub_summary.csv: frankfurt edef_B_p90_mwh_per_mw |
| `frankfurt_waterpad` | 4 | results/hub_summary.csv: frankfurt water_Bpad_p90_l_per_mwh |
| `frankfurt_twbmax` | 26.1 | results/hub_summary.csv: frankfurt t_wb_max_c |
| `frankfurt_bws` | 0.55 | data/processed/aqueduct/hub_bws.csv: frankfurt bws_raw (full precision) |
| `frankfurt_p90year` | 2015 | results/hub_summary.csv: frankfurt p90_year |
| `frankfurt_trimB` | 33 | results/hub_summary.csv: frankfurt ptdf_trim_B_p90_pct |
| `frankfurt_etrimB` | 9.6 | results/hub_summary.csv: frankfurt etrim_B_p90_mwh_per_mw |
| `frankfurt_class` | II-B | results/hub_summary.csv: frankfurt class_B_final |
| `frankfurt_tmaxobs` | 40.0 | results/hub_summary.csv: frankfurt t_max_obs_c |
| `frankfurt_aehBobsmax` | 56 | results/hub_summary.csv: frankfurt aeh_B_obs_max_h |
| `frankfurt_ptdfBobsmax` | 60 | results/hub_summary.csv: frankfurt ptdf_B_obs_max_pct |
| `frankfurt_aehpadobs` | 0 | results/hub_summary.csv: frankfurt aeh_Bpad_obs_p90_h |
| `frankfurt_aehpadobsmax` | 0 | results/hub_summary.csv: frankfurt aeh_Bpad_obs_max_h |
| `frankfurt_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: frankfurt ptdf_Bpad_obs_max_pct |
| `frankfurt_twbmaxobs` | 24.2 | results/hub_summary.csv: frankfurt t_wb_max_obs_c |
| `frankfurt_obsyears` | 2016-2024 (9) | results/hub_summary.csv: frankfurt obs_years |
| `london_aehB` | 8 | results/hub_summary.csv: london aeh_B_p90_h |
| `london_aehBmed` | 0 | results/hub_summary.csv: london aeh_B_median_h |
| `london_aehBmax` | 22 | results/hub_summary.csv: london aeh_B_max_h |
| `london_aehA` | 36 | results/hub_summary.csv: london aeh_A_p90_h |
| `london_aehC` | 0 | results/hub_summary.csv: london aeh_C_p90_h |
| `london_ptdfB` | 23 | results/hub_summary.csv: london ptdf_B_p90_pct |
| `london_edefB` | 1.1 | results/hub_summary.csv: london edef_B_p90_mwh_per_mw |
| `london_waterpad` | 0 | results/hub_summary.csv: london water_Bpad_p90_l_per_mwh |
| `london_twbmax` | 24.5 | results/hub_summary.csv: london t_wb_max_c |
| `london_bws` | 0.52 | data/processed/aqueduct/hub_bws.csv: london bws_raw (full precision) |
| `london_p90year` | 2003 | results/hub_summary.csv: london p90_year |
| `london_trimB` | 15 | results/hub_summary.csv: london ptdf_trim_B_p90_pct |
| `london_etrimB` | 0.7 | results/hub_summary.csv: london etrim_B_p90_mwh_per_mw |
| `london_class` | II-B | results/hub_summary.csv: london class_B_final |
| `london_tmaxobs` | 38.5 | results/hub_summary.csv: london t_max_obs_c |
| `london_aehBobsmax` | 21 | results/hub_summary.csv: london aeh_B_obs_max_h |
| `london_ptdfBobsmax` | 46 | results/hub_summary.csv: london ptdf_B_obs_max_pct |
| `london_aehpadobs` | 0 | results/hub_summary.csv: london aeh_Bpad_obs_p90_h |
| `london_aehpadobsmax` | 0 | results/hub_summary.csv: london aeh_Bpad_obs_max_h |
| `london_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: london ptdf_Bpad_obs_max_pct |
| `london_twbmaxobs` | 24.4 | results/hub_summary.csv: london t_wb_max_obs_c |
| `london_obsyears` | 2016-2024 (9) | results/hub_summary.csv: london obs_years |
| `amsterdam_aehB` | 5 | results/hub_summary.csv: amsterdam aeh_B_p90_h |
| `amsterdam_aehBmed` | 0 | results/hub_summary.csv: amsterdam aeh_B_median_h |
| `amsterdam_aehBmax` | 14 | results/hub_summary.csv: amsterdam aeh_B_max_h |
| `amsterdam_aehA` | 14 | results/hub_summary.csv: amsterdam aeh_A_p90_h |
| `amsterdam_aehC` | 0 | results/hub_summary.csv: amsterdam aeh_C_p90_h |
| `amsterdam_ptdfB` | 10 | results/hub_summary.csv: amsterdam ptdf_B_p90_pct |
| `amsterdam_edefB` | 0.3 | results/hub_summary.csv: amsterdam edef_B_p90_mwh_per_mw |
| `amsterdam_waterpad` | 0 | results/hub_summary.csv: amsterdam water_Bpad_p90_l_per_mwh |
| `amsterdam_twbmax` | 25.2 | results/hub_summary.csv: amsterdam t_wb_max_c |
| `amsterdam_bws` | 0.08 | data/processed/aqueduct/hub_bws.csv: amsterdam bws_raw (full precision) |
| `amsterdam_p90year` | 2022 | results/hub_summary.csv: amsterdam p90_year |
| `amsterdam_trimB` | 7 | results/hub_summary.csv: amsterdam ptdf_trim_B_p90_pct |
| `amsterdam_etrimB` | 0.2 | results/hub_summary.csv: amsterdam etrim_B_p90_mwh_per_mw |
| `amsterdam_class` | II-A | results/hub_summary.csv: amsterdam class_B_final |
| `amsterdam_tmaxobs` | 36.1 | results/hub_summary.csv: amsterdam t_max_obs_c |
| `amsterdam_aehBobsmax` | 13 | results/hub_summary.csv: amsterdam aeh_B_obs_max_h |
| `amsterdam_ptdfBobsmax` | 24 | results/hub_summary.csv: amsterdam ptdf_B_obs_max_pct |
| `amsterdam_aehpadobs` | 0 | results/hub_summary.csv: amsterdam aeh_Bpad_obs_p90_h |
| `amsterdam_aehpadobsmax` | 0 | results/hub_summary.csv: amsterdam aeh_Bpad_obs_max_h |
| `amsterdam_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: amsterdam ptdf_Bpad_obs_max_pct |
| `amsterdam_twbmaxobs` | 25.4 | results/hub_summary.csv: amsterdam t_wb_max_obs_c |
| `amsterdam_obsyears` | 2016-2024 (9) | results/hub_summary.csv: amsterdam obs_years |
| `madrid_aehB` | 437 | results/hub_summary.csv: madrid aeh_B_p90_h |
| `madrid_aehBmed` | 338 | results/hub_summary.csv: madrid aeh_B_median_h |
| `madrid_aehBmax` | 528 | results/hub_summary.csv: madrid aeh_B_max_h |
| `madrid_aehA` | 800 | results/hub_summary.csv: madrid aeh_A_p90_h |
| `madrid_aehC` | 185 | results/hub_summary.csv: madrid aeh_C_p90_h |
| `madrid_ptdfB` | 60 | results/hub_summary.csv: madrid ptdf_B_p90_pct |
| `madrid_edefB` | 101.7 | results/hub_summary.csv: madrid edef_B_p90_mwh_per_mw |
| `madrid_waterpad` | 29 | results/hub_summary.csv: madrid water_Bpad_p90_l_per_mwh |
| `madrid_twbmax` | 23.6 | results/hub_summary.csv: madrid t_wb_max_c |
| `madrid_bws` | 3.03 | data/processed/aqueduct/hub_bws.csv: madrid bws_raw (full precision) |
| `madrid_p90year` | 2015 | results/hub_summary.csv: madrid p90_year |
| `madrid_trimB` | 40 | results/hub_summary.csv: madrid ptdf_trim_B_p90_pct |
| `madrid_etrimB` | 67.4 | results/hub_summary.csv: madrid etrim_B_p90_mwh_per_mw |
| `madrid_class` | II-B | results/hub_summary.csv: madrid class_B_final |
| `madrid_tmaxobs` | 42.0 | results/hub_summary.csv: madrid t_max_obs_c |
| `madrid_aehBobsmax` | 550 | results/hub_summary.csv: madrid aeh_B_obs_max_h |
| `madrid_ptdfBobsmax` | 79 | results/hub_summary.csv: madrid ptdf_B_obs_max_pct |
| `madrid_aehpadobs` | 0 | results/hub_summary.csv: madrid aeh_Bpad_obs_p90_h |
| `madrid_aehpadobsmax` | 0 | results/hub_summary.csv: madrid aeh_Bpad_obs_max_h |
| `madrid_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: madrid ptdf_Bpad_obs_max_pct |
| `madrid_twbmaxobs` | 22.1 | results/hub_summary.csv: madrid t_wb_max_obs_c |
| `madrid_obsyears` | 2016-2024 (9) | results/hub_summary.csv: madrid obs_years |
| `milan_aehB` | 89 | results/hub_summary.csv: milan aeh_B_p90_h |
| `milan_aehBmed` | 51 | results/hub_summary.csv: milan aeh_B_median_h |
| `milan_aehBmax` | 263 | results/hub_summary.csv: milan aeh_B_max_h |
| `milan_aehA` | 324 | results/hub_summary.csv: milan aeh_A_p90_h |
| `milan_aehC` | 14 | results/hub_summary.csv: milan aeh_C_p90_h |
| `milan_ptdfB` | 40 | results/hub_summary.csv: milan ptdf_B_p90_pct |
| `milan_edefB` | 12.5 | results/hub_summary.csv: milan edef_B_p90_mwh_per_mw |
| `milan_waterpad` | 4 | results/hub_summary.csv: milan water_Bpad_p90_l_per_mwh |
| `milan_twbmax` | 28.5 | results/hub_summary.csv: milan t_wb_max_c |
| `milan_bws` | 0.13 | data/processed/aqueduct/hub_bws.csv: milan bws_raw (full precision) |
| `milan_p90year` | 2023 | results/hub_summary.csv: milan p90_year |
| `milan_trimB` | 26 | results/hub_summary.csv: milan ptdf_trim_B_p90_pct |
| `milan_etrimB` | 8.1 | results/hub_summary.csv: milan etrim_B_p90_mwh_per_mw |
| `milan_class` | II-A | results/hub_summary.csv: milan class_B_final |
| `milan_tmaxobs` | 37.2 | results/hub_summary.csv: milan t_max_obs_c |
| `milan_aehBobsmax` | 104 | results/hub_summary.csv: milan aeh_B_obs_max_h |
| `milan_ptdfBobsmax` | 35 | results/hub_summary.csv: milan ptdf_B_obs_max_pct |
| `milan_aehpadobs` | 0 | results/hub_summary.csv: milan aeh_Bpad_obs_p90_h |
| `milan_aehpadobsmax` | 0 | results/hub_summary.csv: milan aeh_Bpad_obs_max_h |
| `milan_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: milan ptdf_Bpad_obs_max_pct |
| `milan_twbmaxobs` | 26.5 | results/hub_summary.csv: milan t_wb_max_obs_c |
| `milan_obsyears` | 2016-2024 (8) | results/hub_summary.csv: milan obs_years |
| `ashburn_aehB` | 149 | results/hub_summary.csv: ashburn aeh_B_p90_h |
| `ashburn_aehBmed` | 72 | results/hub_summary.csv: ashburn aeh_B_median_h |
| `ashburn_aehBmax` | 203 | results/hub_summary.csv: ashburn aeh_B_max_h |
| `ashburn_aehA` | 451 | results/hub_summary.csv: ashburn aeh_A_p90_h |
| `ashburn_aehC` | 8 | results/hub_summary.csv: ashburn aeh_C_p90_h |
| `ashburn_ptdfB` | 36 | results/hub_summary.csv: ashburn ptdf_B_p90_pct |
| `ashburn_edefB` | 16.0 | results/hub_summary.csv: ashburn edef_B_p90_mwh_per_mw |
| `ashburn_waterpad` | 5 | results/hub_summary.csv: ashburn water_Bpad_p90_l_per_mwh |
| `ashburn_twbmax` | 27.5 | results/hub_summary.csv: ashburn t_wb_max_c |
| `ashburn_bws` | 0.06 | data/processed/aqueduct/hub_bws.csv: ashburn bws_raw (full precision) |
| `ashburn_p90year` | 2002 | results/hub_summary.csv: ashburn p90_year |
| `ashburn_trimB` | 23 | results/hub_summary.csv: ashburn ptdf_trim_B_p90_pct |
| `ashburn_etrimB` | 10.4 | results/hub_summary.csv: ashburn etrim_B_p90_mwh_per_mw |
| `ashburn_class` | II-A | results/hub_summary.csv: ashburn class_B_final |
| `ashburn_tmaxobs` | 37.8 | results/hub_summary.csv: ashburn t_max_obs_c |
| `ashburn_aehBobsmax` | 136 | results/hub_summary.csv: ashburn aeh_B_obs_max_h |
| `ashburn_ptdfBobsmax` | 40 | results/hub_summary.csv: ashburn ptdf_B_obs_max_pct |
| `ashburn_aehpadobs` | 0 | results/hub_summary.csv: ashburn aeh_Bpad_obs_p90_h |
| `ashburn_aehpadobsmax` | 0 | results/hub_summary.csv: ashburn aeh_Bpad_obs_max_h |
| `ashburn_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: ashburn ptdf_Bpad_obs_max_pct |
| `ashburn_twbmaxobs` | 27.1 | results/hub_summary.csv: ashburn t_wb_max_obs_c |
| `ashburn_obsyears` | 2016-2024 (9) | results/hub_summary.csv: ashburn obs_years |
| `dallas_aehB` | 910 | results/hub_summary.csv: dallas aeh_B_p90_h |
| `dallas_aehBmed` | 574 | results/hub_summary.csv: dallas aeh_B_median_h |
| `dallas_aehBmax` | 1,243 | results/hub_summary.csv: dallas aeh_B_max_h |
| `dallas_aehA` | 1,715 | results/hub_summary.csv: dallas aeh_A_p90_h |
| `dallas_aehC` | 363 | results/hub_summary.csv: dallas aeh_C_p90_h |
| `dallas_ptdfB` | 78 | results/hub_summary.csv: dallas ptdf_B_p90_pct |
| `dallas_edefB` | 209.6 | results/hub_summary.csv: dallas edef_B_p90_mwh_per_mw |
| `dallas_waterpad` | 60 | results/hub_summary.csv: dallas water_Bpad_p90_l_per_mwh |
| `dallas_twbmax` | 28.7 | results/hub_summary.csv: dallas t_wb_max_c |
| `dallas_bws` | 0.93 | data/processed/aqueduct/hub_bws.csv: dallas bws_raw (full precision) |
| `dallas_p90year` | 2022 | results/hub_summary.csv: dallas p90_year |
| `dallas_trimB` | 51 | results/hub_summary.csv: dallas ptdf_trim_B_p90_pct |
| `dallas_etrimB` | 136.7 | results/hub_summary.csv: dallas etrim_B_p90_mwh_per_mw |
| `dallas_class` | II-B | results/hub_summary.csv: dallas class_B_final |
| `dallas_tmaxobs` | 42.8 | results/hub_summary.csv: dallas t_max_obs_c |
| `dallas_aehBobsmax` | 899 | results/hub_summary.csv: dallas aeh_B_obs_max_h |
| `dallas_ptdfBobsmax` | 85 | results/hub_summary.csv: dallas ptdf_B_obs_max_pct |
| `dallas_aehpadobs` | 0 | results/hub_summary.csv: dallas aeh_Bpad_obs_p90_h |
| `dallas_aehpadobsmax` | 0 | results/hub_summary.csv: dallas aeh_Bpad_obs_max_h |
| `dallas_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: dallas ptdf_Bpad_obs_max_pct |
| `dallas_twbmaxobs` | 28.5 | results/hub_summary.csv: dallas t_wb_max_obs_c |
| `dallas_obsyears` | 2016-2024 (9) | results/hub_summary.csv: dallas obs_years |
| `phoenix_aehB` | 2,197 | results/hub_summary.csv: phoenix aeh_B_p90_h |
| `phoenix_aehBmed` | 1,955 | results/hub_summary.csv: phoenix aeh_B_median_h |
| `phoenix_aehBmax` | 2,538 | results/hub_summary.csv: phoenix aeh_B_max_h |
| `phoenix_aehA` | 2,951 | results/hub_summary.csv: phoenix aeh_A_p90_h |
| `phoenix_aehC` | 1,358 | results/hub_summary.csv: phoenix aeh_C_p90_h |
| `phoenix_ptdfB` | 100 | results/hub_summary.csv: phoenix ptdf_B_p90_pct |
| `phoenix_edefB` | 868.2 | results/hub_summary.csv: phoenix edef_B_p90_mwh_per_mw |
| `phoenix_waterpad` | 238 | results/hub_summary.csv: phoenix water_Bpad_p90_l_per_mwh |
| `phoenix_twbmax` | 26.1 | results/hub_summary.csv: phoenix t_wb_max_c |
| `phoenix_bws` | 2.48 | data/processed/aqueduct/hub_bws.csv: phoenix bws_raw (full precision) |
| `phoenix_p90year` | 2023 | results/hub_summary.csv: phoenix p90_year |
| `phoenix_trimB` | 84 | results/hub_summary.csv: phoenix ptdf_trim_B_p90_pct |
| `phoenix_etrimB` | 578.2 | results/hub_summary.csv: phoenix etrim_B_p90_mwh_per_mw |
| `phoenix_class` | II-B | results/hub_summary.csv: phoenix class_B_final |
| `phoenix_tmaxobs` | 48.3 | results/hub_summary.csv: phoenix t_max_obs_c |
| `phoenix_aehBobsmax` | 2,668 | results/hub_summary.csv: phoenix aeh_B_obs_max_h |
| `phoenix_ptdfBobsmax` | 100 | results/hub_summary.csv: phoenix ptdf_B_obs_max_pct |
| `phoenix_aehpadobs` | 0 | results/hub_summary.csv: phoenix aeh_Bpad_obs_p90_h |
| `phoenix_aehpadobsmax` | 0 | results/hub_summary.csv: phoenix aeh_Bpad_obs_max_h |
| `phoenix_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: phoenix ptdf_Bpad_obs_max_pct |
| `phoenix_twbmaxobs` | 25.5 | results/hub_summary.csv: phoenix t_wb_max_obs_c |
| `phoenix_obsyears` | 2016-2024 (9) | results/hub_summary.csv: phoenix obs_years |
| `riyadh_aehB` | 2,780 | results/hub_summary.csv: riyadh aeh_B_p90_h |
| `riyadh_aehBmed` | 2,559 | results/hub_summary.csv: riyadh aeh_B_median_h |
| `riyadh_aehBmax` | 2,895 | results/hub_summary.csv: riyadh aeh_B_max_h |
| `riyadh_aehA` | 3,767 | results/hub_summary.csv: riyadh aeh_A_p90_h |
| `riyadh_aehC` | 1,957 | results/hub_summary.csv: riyadh aeh_C_p90_h |
| `riyadh_ptdfB` | 100 | results/hub_summary.csv: riyadh ptdf_B_p90_pct |
| `riyadh_edefB` | 1,291.6 | results/hub_summary.csv: riyadh edef_B_p90_mwh_per_mw |
| `riyadh_waterpad` | 346 | results/hub_summary.csv: riyadh water_Bpad_p90_l_per_mwh |
| `riyadh_twbmax` | 25.2 | results/hub_summary.csv: riyadh t_wb_max_c |
| `riyadh_bws` | 1.00 | results/hub_summary.csv: riyadh bws_ratio |
| `riyadh_p90year` | 2010 | results/hub_summary.csv: riyadh p90_year |
| `riyadh_trimB` | 85 | results/hub_summary.csv: riyadh ptdf_trim_B_p90_pct |
| `riyadh_etrimB` | 866.1 | results/hub_summary.csv: riyadh etrim_B_p90_mwh_per_mw |
| `riyadh_class` | II-B | results/hub_summary.csv: riyadh class_B_final |
| `riyadh_tmaxobs` | 48.0 | results/hub_summary.csv: riyadh t_max_obs_c |
| `riyadh_aehBobsmax` | 3,046 | results/hub_summary.csv: riyadh aeh_B_obs_max_h |
| `riyadh_ptdfBobsmax` | 100 | results/hub_summary.csv: riyadh ptdf_B_obs_max_pct |
| `riyadh_aehpadobs` | 0 | results/hub_summary.csv: riyadh aeh_Bpad_obs_p90_h |
| `riyadh_aehpadobsmax` | 0 | results/hub_summary.csv: riyadh aeh_Bpad_obs_max_h |
| `riyadh_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: riyadh ptdf_Bpad_obs_max_pct |
| `riyadh_twbmaxobs` | 25.8 | results/hub_summary.csv: riyadh t_wb_max_obs_c |
| `riyadh_obsyears` | 2016-2024 (9) | results/hub_summary.csv: riyadh obs_years |
| `dubai_aehB` | 2,938 | results/hub_summary.csv: dubai aeh_B_p90_h |
| `dubai_aehBmed` | 2,860 | results/hub_summary.csv: dubai aeh_B_median_h |
| `dubai_aehBmax` | 3,096 | results/hub_summary.csv: dubai aeh_B_max_h |
| `dubai_aehA` | 4,173 | results/hub_summary.csv: dubai aeh_A_p90_h |
| `dubai_aehC` | 1,672 | results/hub_summary.csv: dubai aeh_C_p90_h |
| `dubai_ptdfB` | 100 | results/hub_summary.csv: dubai ptdf_B_p90_pct |
| `dubai_edefB` | 1,004.5 | results/hub_summary.csv: dubai edef_B_p90_mwh_per_mw |
| `dubai_waterpad` | 278 | results/hub_summary.csv: dubai water_Bpad_p90_l_per_mwh |
| `dubai_twbmax` | 32.4 | results/hub_summary.csv: dubai t_wb_max_c |
| `dubai_bws` | 1.00 | results/hub_summary.csv: dubai bws_ratio |
| `dubai_p90year` | 2012 | results/hub_summary.csv: dubai p90_year |
| `dubai_trimB` | 78 | results/hub_summary.csv: dubai ptdf_trim_B_p90_pct |
| `dubai_etrimB` | 657.8 | results/hub_summary.csv: dubai etrim_B_p90_mwh_per_mw |
| `dubai_class` | II-B | results/hub_summary.csv: dubai class_B_final |
| `dubai_tmaxobs` | 49.0 | results/hub_summary.csv: dubai t_max_obs_c |
| `dubai_aehBobsmax` | 3,114 | results/hub_summary.csv: dubai aeh_B_obs_max_h |
| `dubai_ptdfBobsmax` | 100 | results/hub_summary.csv: dubai ptdf_B_obs_max_pct |
| `dubai_aehpadobs` | 1 | results/hub_summary.csv: dubai aeh_Bpad_obs_p90_h |
| `dubai_aehpadobsmax` | 12 | results/hub_summary.csv: dubai aeh_Bpad_obs_max_h |
| `dubai_ptdfpadobsmax` | 4.8 | results/hub_summary.csv: dubai ptdf_Bpad_obs_max_pct |
| `dubai_twbmaxobs` | 32.5 | results/hub_summary.csv: dubai t_wb_max_obs_c |
| `dubai_obsyears` | 2016-2024 (9) | results/hub_summary.csv: dubai obs_years |
| `cairo_aehB` | 764 | results/hub_summary.csv: cairo aeh_B_p90_h |
| `cairo_aehBmed` | 723 | results/hub_summary.csv: cairo aeh_B_median_h |
| `cairo_aehBmax` | 965 | results/hub_summary.csv: cairo aeh_B_max_h |
| `cairo_aehA` | 1,618 | results/hub_summary.csv: cairo aeh_A_p90_h |
| `cairo_aehC` | 223 | results/hub_summary.csv: cairo aeh_C_p90_h |
| `cairo_ptdfB` | 96 | results/hub_summary.csv: cairo ptdf_B_p90_pct |
| `cairo_edefB` | 154.9 | results/hub_summary.csv: cairo edef_B_p90_mwh_per_mw |
| `cairo_waterpad` | 45 | results/hub_summary.csv: cairo water_Bpad_p90_l_per_mwh |
| `cairo_twbmax` | 27.2 | results/hub_summary.csv: cairo t_wb_max_c |
| `cairo_bws` | 1.91 | data/processed/aqueduct/hub_bws.csv: cairo bws_raw (full precision) |
| `cairo_p90year` | 2016 | results/hub_summary.csv: cairo p90_year |
| `cairo_trimB` | 63 | results/hub_summary.csv: cairo ptdf_trim_B_p90_pct |
| `cairo_etrimB` | 101.6 | results/hub_summary.csv: cairo etrim_B_p90_mwh_per_mw |
| `cairo_class` | II-B | results/hub_summary.csv: cairo class_B_final |
| `cairo_tmaxobs` | 45.0 | results/hub_summary.csv: cairo t_max_obs_c |
| `cairo_aehBobsmax` | 916 | results/hub_summary.csv: cairo aeh_B_obs_max_h |
| `cairo_ptdfBobsmax` | 100 | results/hub_summary.csv: cairo ptdf_B_obs_max_pct |
| `cairo_aehpadobs` | 0 | results/hub_summary.csv: cairo aeh_Bpad_obs_p90_h |
| `cairo_aehpadobsmax` | 0 | results/hub_summary.csv: cairo aeh_Bpad_obs_max_h |
| `cairo_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: cairo ptdf_Bpad_obs_max_pct |
| `cairo_twbmaxobs` | 28.1 | results/hub_summary.csv: cairo t_wb_max_obs_c |
| `cairo_obsyears` | 2016-2024 (9) | results/hub_summary.csv: cairo obs_years |
| `hyderabad_aehB` | 1,114 | results/hub_summary.csv: hyderabad aeh_B_p90_h |
| `hyderabad_aehBmed` | 848 | results/hub_summary.csv: hyderabad aeh_B_median_h |
| `hyderabad_aehBmax` | 1,343 | results/hub_summary.csv: hyderabad aeh_B_max_h |
| `hyderabad_aehA` | 2,164 | results/hub_summary.csv: hyderabad aeh_A_p90_h |
| `hyderabad_aehC` | 605 | results/hub_summary.csv: hyderabad aeh_C_p90_h |
| `hyderabad_ptdfB` | 91 | results/hub_summary.csv: hyderabad ptdf_B_p90_pct |
| `hyderabad_edefB` | 370.2 | results/hub_summary.csv: hyderabad edef_B_p90_mwh_per_mw |
| `hyderabad_waterpad` | 101 | results/hub_summary.csv: hyderabad water_Bpad_p90_l_per_mwh |
| `hyderabad_twbmax` | 28.2 | results/hub_summary.csv: hyderabad t_wb_max_c |
| `hyderabad_bws` | 6.82 | data/processed/aqueduct/hub_bws.csv: hyderabad bws_raw (full precision) |
| `hyderabad_p90year` | 2003 | results/hub_summary.csv: hyderabad p90_year |
| `hyderabad_trimB` | 60 | results/hub_summary.csv: hyderabad ptdf_trim_B_p90_pct |
| `hyderabad_etrimB` | 245.4 | results/hub_summary.csv: hyderabad etrim_B_p90_mwh_per_mw |
| `hyderabad_class` | II-B | results/hub_summary.csv: hyderabad class_B_final |
| `mumbai_aehB` | 542 | results/hub_summary.csv: mumbai aeh_B_p90_h |
| `mumbai_aehBmed` | 435 | results/hub_summary.csv: mumbai aeh_B_median_h |
| `mumbai_aehBmax` | 695 | results/hub_summary.csv: mumbai aeh_B_max_h |
| `mumbai_aehA` | 2,198 | results/hub_summary.csv: mumbai aeh_A_p90_h |
| `mumbai_aehC` | 34 | results/hub_summary.csv: mumbai aeh_C_p90_h |
| `mumbai_ptdfB` | 47 | results/hub_summary.csv: mumbai ptdf_B_p90_pct |
| `mumbai_edefB` | 62.2 | results/hub_summary.csv: mumbai edef_B_p90_mwh_per_mw |
| `mumbai_waterpad` | 20 | results/hub_summary.csv: mumbai water_Bpad_p90_l_per_mwh |
| `mumbai_twbmax` | 29.9 | results/hub_summary.csv: mumbai t_wb_max_c |
| `mumbai_bws` | 0.13 | data/processed/aqueduct/hub_bws.csv: mumbai bws_raw (full precision) |
| `mumbai_p90year` | 2002 | results/hub_summary.csv: mumbai p90_year |
| `mumbai_trimB` | 31 | results/hub_summary.csv: mumbai ptdf_trim_B_p90_pct |
| `mumbai_etrimB` | 40.4 | results/hub_summary.csv: mumbai etrim_B_p90_mwh_per_mw |
| `mumbai_class` | II-A | results/hub_summary.csv: mumbai class_B_final |
| `mumbai_tmaxobs` | 41.0 | results/hub_summary.csv: mumbai t_max_obs_c |
| `mumbai_aehBobsmax` | 581 | results/hub_summary.csv: mumbai aeh_B_obs_max_h |
| `mumbai_ptdfBobsmax` | 69 | results/hub_summary.csv: mumbai ptdf_B_obs_max_pct |
| `mumbai_aehpadobs` | 0 | results/hub_summary.csv: mumbai aeh_Bpad_obs_p90_h |
| `mumbai_aehpadobsmax` | 0 | results/hub_summary.csv: mumbai aeh_Bpad_obs_max_h |
| `mumbai_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: mumbai ptdf_Bpad_obs_max_pct |
| `mumbai_twbmaxobs` | 31.0 | results/hub_summary.csv: mumbai t_wb_max_obs_c |
| `mumbai_obsyears` | 2016-2024 (9) | results/hub_summary.csv: mumbai obs_years |
| `singapore_aehB` | 102 | results/hub_summary.csv: singapore aeh_B_p90_h |
| `singapore_aehBmed` | 21 | results/hub_summary.csv: singapore aeh_B_median_h |
| `singapore_aehBmax` | 105 | results/hub_summary.csv: singapore aeh_B_max_h |
| `singapore_aehA` | 1,592 | results/hub_summary.csv: singapore aeh_A_p90_h |
| `singapore_aehC` | 0 | results/hub_summary.csv: singapore aeh_C_p90_h |
| `singapore_ptdfB` | 14 | results/hub_summary.csv: singapore ptdf_B_p90_pct |
| `singapore_edefB` | 3.2 | results/hub_summary.csv: singapore edef_B_p90_mwh_per_mw |
| `singapore_waterpad` | 2 | results/hub_summary.csv: singapore water_Bpad_p90_l_per_mwh |
| `singapore_twbmax` | 29.3 | results/hub_summary.csv: singapore t_wb_max_c |
| `singapore_bws` | 0.04 | data/processed/aqueduct/hub_bws.csv: singapore bws_raw (full precision) |
| `singapore_p90year` | 2025 | results/hub_summary.csv: singapore p90_year |
| `singapore_trimB` | 9 | results/hub_summary.csv: singapore ptdf_trim_B_p90_pct |
| `singapore_etrimB` | 2.1 | results/hub_summary.csv: singapore etrim_B_p90_mwh_per_mw |
| `singapore_class` | II-A | results/hub_summary.csv: singapore class_B_final |
| `singapore_tmaxobs` | 36.0 | results/hub_summary.csv: singapore t_max_obs_c |
| `singapore_aehBobsmax` | 100 | results/hub_summary.csv: singapore aeh_B_obs_max_h |
| `singapore_ptdfBobsmax` | 23 | results/hub_summary.csv: singapore ptdf_B_obs_max_pct |
| `singapore_aehpadobs` | 0 | results/hub_summary.csv: singapore aeh_Bpad_obs_p90_h |
| `singapore_aehpadobsmax` | 0 | results/hub_summary.csv: singapore aeh_Bpad_obs_max_h |
| `singapore_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: singapore ptdf_Bpad_obs_max_pct |
| `singapore_twbmaxobs` | 30.0 | results/hub_summary.csv: singapore t_wb_max_obs_c |
| `singapore_obsyears` | 2019-2024 (6) | results/hub_summary.csv: singapore obs_years |
| `johor_aehB` | 278 | results/hub_summary.csv: johor aeh_B_p90_h |
| `johor_aehBmed` | 129 | results/hub_summary.csv: johor aeh_B_median_h |
| `johor_aehBmax` | 309 | results/hub_summary.csv: johor aeh_B_max_h |
| `johor_aehA` | 1,522 | results/hub_summary.csv: johor aeh_A_p90_h |
| `johor_aehC` | 0 | results/hub_summary.csv: johor aeh_C_p90_h |
| `johor_ptdfB` | 26 | results/hub_summary.csv: johor ptdf_B_p90_pct |
| `johor_edefB` | 17.1 | results/hub_summary.csv: johor edef_B_p90_mwh_per_mw |
| `johor_waterpad` | 7 | results/hub_summary.csv: johor water_Bpad_p90_l_per_mwh |
| `johor_twbmax` | 30.1 | results/hub_summary.csv: johor t_wb_max_c |
| `johor_bws` | 0.04 | data/processed/aqueduct/hub_bws.csv: johor bws_raw (full precision) |
| `johor_p90year` | 2014 | results/hub_summary.csv: johor p90_year |
| `johor_trimB` | 17 | results/hub_summary.csv: johor ptdf_trim_B_p90_pct |
| `johor_etrimB` | 11.1 | results/hub_summary.csv: johor etrim_B_p90_mwh_per_mw |
| `johor_class` | II-A | results/hub_summary.csv: johor class_B_final |
| `johor_tmaxobs` | 37.0 | results/hub_summary.csv: johor t_max_obs_c |
| `johor_aehBobsmax` | 279 | results/hub_summary.csv: johor aeh_B_obs_max_h |
| `johor_ptdfBobsmax` | 33 | results/hub_summary.csv: johor ptdf_B_obs_max_pct |
| `johor_aehpadobs` | 0 | results/hub_summary.csv: johor aeh_Bpad_obs_p90_h |
| `johor_aehpadobsmax` | 0 | results/hub_summary.csv: johor aeh_Bpad_obs_max_h |
| `johor_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: johor ptdf_Bpad_obs_max_pct |
| `johor_twbmaxobs` | 30.5 | results/hub_summary.csv: johor t_wb_max_obs_c |
| `johor_obsyears` | 2016-2024 (9) | results/hub_summary.csv: johor obs_years |
| `sydney_aehB` | 42 | results/hub_summary.csv: sydney aeh_B_p90_h |
| `sydney_aehBmed` | 25 | results/hub_summary.csv: sydney aeh_B_median_h |
| `sydney_aehBmax` | 62 | results/hub_summary.csv: sydney aeh_B_max_h |
| `sydney_aehA` | 102 | results/hub_summary.csv: sydney aeh_A_p90_h |
| `sydney_aehC` | 8 | results/hub_summary.csv: sydney aeh_C_p90_h |
| `sydney_ptdfB` | 55 | results/hub_summary.csv: sydney ptdf_B_p90_pct |
| `sydney_edefB` | 8.7 | results/hub_summary.csv: sydney edef_B_p90_mwh_per_mw |
| `sydney_waterpad` | 3 | results/hub_summary.csv: sydney water_Bpad_p90_l_per_mwh |
| `sydney_twbmax` | 26.1 | results/hub_summary.csv: sydney t_wb_max_c |
| `sydney_bws` | 0.63 | data/processed/aqueduct/hub_bws.csv: sydney bws_raw (full precision) |
| `sydney_p90year` | 2009 | results/hub_summary.csv: sydney p90_year |
| `sydney_trimB` | 36 | results/hub_summary.csv: sydney ptdf_trim_B_p90_pct |
| `sydney_etrimB` | 5.7 | results/hub_summary.csv: sydney etrim_B_p90_mwh_per_mw |
| `sydney_class` | II-B | results/hub_summary.csv: sydney class_B_final |
| `sydney_tmaxobs` | 38.9 | results/hub_summary.csv: sydney t_max_obs_c |
| `sydney_aehBobsmax` | 33 | results/hub_summary.csv: sydney aeh_B_obs_max_h |
| `sydney_ptdfBobsmax` | 50 | results/hub_summary.csv: sydney ptdf_B_obs_max_pct |
| `sydney_aehpadobs` | 0 | results/hub_summary.csv: sydney aeh_Bpad_obs_p90_h |
| `sydney_aehpadobsmax` | 0 | results/hub_summary.csv: sydney aeh_Bpad_obs_max_h |
| `sydney_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: sydney ptdf_Bpad_obs_max_pct |
| `sydney_twbmaxobs` | 26.7 | results/hub_summary.csv: sydney t_wb_max_obs_c |
| `sydney_obsyears` | 2021-2024 (4) | results/hub_summary.csv: sydney obs_years |
| `saltlake_aehB` | 555 | results/hub_summary.csv: saltlake aeh_B_p90_h |
| `saltlake_aehBmed` | 500 | results/hub_summary.csv: saltlake aeh_B_median_h |
| `saltlake_aehBmax` | 615 | results/hub_summary.csv: saltlake aeh_B_max_h |
| `saltlake_aehA` | 957 | results/hub_summary.csv: saltlake aeh_A_p90_h |
| `saltlake_aehC` | 250 | results/hub_summary.csv: saltlake aeh_C_p90_h |
| `saltlake_ptdfB` | 64 | results/hub_summary.csv: saltlake ptdf_B_p90_pct |
| `saltlake_edefB` | 134.4 | results/hub_summary.csv: saltlake edef_B_p90_mwh_per_mw |
| `saltlake_waterpad` | 37 | results/hub_summary.csv: saltlake water_Bpad_p90_l_per_mwh |
| `saltlake_twbmax` | 20.9 | results/hub_summary.csv: saltlake t_wb_max_c |
| `saltlake_bws` | 0.47 | data/processed/aqueduct/hub_bws.csv: saltlake bws_raw (full precision) |
| `saltlake_p90year` | 2003 | results/hub_summary.csv: saltlake p90_year |
| `saltlake_trimB` | 43 | results/hub_summary.csv: saltlake ptdf_trim_B_p90_pct |
| `saltlake_etrimB` | 91.0 | results/hub_summary.csv: saltlake etrim_B_p90_mwh_per_mw |
| `saltlake_class` | II-B | results/hub_summary.csv: saltlake class_B_final |
| `saltlake_tmaxobs` | 41.1 | results/hub_summary.csv: saltlake t_max_obs_c |
| `saltlake_aehBobsmax` | 654 | results/hub_summary.csv: saltlake aeh_B_obs_max_h |
| `saltlake_ptdfBobsmax` | 73 | results/hub_summary.csv: saltlake ptdf_B_obs_max_pct |
| `saltlake_aehpadobs` | 0 | results/hub_summary.csv: saltlake aeh_Bpad_obs_p90_h |
| `saltlake_aehpadobsmax` | 0 | results/hub_summary.csv: saltlake aeh_Bpad_obs_max_h |
| `saltlake_ptdfpadobsmax` | 0.0 | results/hub_summary.csv: saltlake ptdf_Bpad_obs_max_pct |
| `saltlake_twbmaxobs` | 22.0 | results/hub_summary.csv: saltlake t_wb_max_obs_c |
| `saltlake_obsyears` | 2016-2024 (9) | results/hub_summary.csv: saltlake obs_years |
| `n_case_hubs` | 28 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with B_water AEH >= 1 h (case effects are medians over these) |
| `n_case_hubs50` | 23 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with B_water AEH >= 50 h (ratios are medians over these) |
| `case_A_water_med_add` | 360 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(A_water) - AEH(B_water), dry |
| `case_A_water_med_ratio` | 3.2 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(A_water) / AEH(B_water), dry |
| `case_A_water_max_add` | 1,656 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(A_water) - AEH(B_water), at mumbai |
| `case_A_water_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for A_water |
| `case_C_water_med_add` | −116 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(C_water) - AEH(B_water), dry |
| `case_C_water_med_ratio` | 0.15 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(C_water) / AEH(B_water), dry |
| `case_C_water_max_add` | −5 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(C_water) - AEH(B_water), at amsterdam |
| `case_C_water_max_hub` | Amsterdam | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for C_water |
| `case_B_pg35_med_add` | 325 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_pg35) - AEH(B_water), dry |
| `case_B_pg35_med_ratio` | 3.0 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_pg35) / AEH(B_water), dry |
| `case_B_pg35_max_add` | 1,688 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_pg35) - AEH(B_water), at mumbai |
| `case_B_pg35_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_pg35 |
| `case_B_eg35_med_add` | 224 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_eg35) - AEH(B_water), dry |
| `case_B_eg35_med_ratio` | 2.4 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_eg35) / AEH(B_water), dry |
| `case_B_eg35_max_add` | 1,130 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_eg35) - AEH(B_water), at mumbai |
| `case_B_eg35_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_eg35 |
| `case_B_catalog_dc_med_add` | 518 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_catalog_dc) - AEH(B_water), dry |
| `case_B_catalog_dc_med_ratio` | 3.8 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_catalog_dc) / AEH(B_water), dry |
| `case_B_catalog_dc_max_add` | 2,733 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_catalog_dc) - AEH(B_water), at mumbai |
| `case_B_catalog_dc_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_catalog_dc |
| `case_B_recirc_layout_med_add` | 303 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_recirc_layout) - AEH(B_water), dry |
| `case_B_recirc_layout_med_ratio` | 2.7 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_recirc_layout) / AEH(B_water), dry |
| `case_B_recirc_layout_max_add` | 1,288 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_recirc_layout) - AEH(B_water), at mumbai |
| `case_B_recirc_layout_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_recirc_layout |
| `case_B_curfew5_med_add` | 1 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_curfew5) - AEH(B_water), dry |
| `case_B_curfew5_med_ratio` | 1.0 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_curfew5) / AEH(B_water), dry |
| `case_B_curfew5_max_add` | 396 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_curfew5) - AEH(B_water), at dubai |
| `case_B_curfew5_max_hub` | Dubai / Abu Dhabi | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_curfew5 |
| `case_B_curfew10_med_add` | 28 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_curfew10) - AEH(B_water), dry |
| `case_B_curfew10_med_ratio` | 1.3 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_curfew10) / AEH(B_water), dry |
| `case_B_curfew10_max_add` | 823 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_curfew10) - AEH(B_water), at dubai |
| `case_B_curfew10_max_hub` | Dubai / Abu Dhabi | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_curfew10 |
| `case_B_suburban_med_add` | 102 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_suburban) - AEH(B_water), dry |
| `case_B_suburban_med_ratio` | 1.7 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_suburban) / AEH(B_water), dry |
| `case_B_suburban_max_add` | 689 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_suburban) - AEH(B_water), at dubai |
| `case_B_suburban_max_hub` | Dubai / Abu Dhabi | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_suburban |
| `case_B_dense_urban_med_add` | 211 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_dense_urban) - AEH(B_water), dry |
| `case_B_dense_urban_med_ratio` | 2.3 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_dense_urban) / AEH(B_water), dry |
| `case_B_dense_urban_max_add` | 1,200 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_dense_urban) - AEH(B_water), at mumbai |
| `case_B_dense_urban_max_hub` | Mumbai | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_dense_urban |
| `case_B_realistic_med_add` | 151 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over hubs of AEH(B_realistic) - AEH(B_water), dry |
| `case_B_realistic_med_ratio` | 1.9 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): median over the hubs with AEH(B_water) >= 50 h of AEH(B_realistic) / AEH(B_water), dry |
| `case_B_realistic_max_add` | 954 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): largest AEH(B_realistic) - AEH(B_water), at riyadh |
| `case_B_realistic_max_hub` | Riyadh | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hub with the largest increase for B_realistic |
| `n_case50_water` | 7 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with AEH(B_water) >= 50 h whose realistic coolant is water |
| `singapore_B_curfew10` | 458 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_curfew10, dry |
| `singapore_B_dense_urban` | 981 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_dense_urban, dry |
| `singapore_B_suburban` | 456 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_suburban, dry |
| `singapore_B_catalog_dc` | 2,352 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_catalog_dc, dry |
| `singapore_B_pg35` | 1,612 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_pg35, dry |
| `singapore_B_recirc_layout` | 1,289 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): singapore AEH B_recirc_layout, dry |
| `mumbai_B_curfew10` | 1,156 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_curfew10, dry |
| `mumbai_B_dense_urban` | 1,742 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_dense_urban, dry |
| `mumbai_B_suburban` | 942 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_suburban, dry |
| `mumbai_B_catalog_dc` | 3,275 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_catalog_dc, dry |
| `mumbai_B_pg35` | 2,230 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_pg35, dry |
| `mumbai_B_recirc_layout` | 1,830 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): mumbai AEH B_recirc_layout, dry |
| `johor_B_curfew10` | 278 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_curfew10, dry |
| `johor_B_dense_urban` | 1,008 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_dense_urban, dry |
| `johor_B_suburban` | 631 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_suburban, dry |
| `johor_B_catalog_dc` | 2,027 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_catalog_dc, dry |
| `johor_B_pg35` | 1,536 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_pg35, dry |
| `johor_B_recirc_layout` | 1,295 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): johor AEH B_recirc_layout, dry |
| `paris_B_curfew10` | 65 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_curfew10, dry |
| `paris_B_dense_urban` | 109 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_dense_urban, dry |
| `paris_B_suburban` | 84 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_suburban, dry |
| `paris_B_catalog_dc` | 152 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_catalog_dc, dry |
| `paris_B_pg35` | 122 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_pg35, dry |
| `paris_B_recirc_layout` | 113 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): paris AEH B_recirc_layout, dry |
| `madrid_B_curfew10` | 607 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_curfew10, dry |
| `madrid_B_dense_urban` | 726 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_dense_urban, dry |
| `madrid_B_suburban` | 578 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_suburban, dry |
| `madrid_B_catalog_dc` | 937 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_catalog_dc, dry |
| `madrid_B_pg35` | 782 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_pg35, dry |
| `madrid_B_recirc_layout` | 750 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid AEH B_recirc_layout, dry |
| `phoenix_B_curfew10` | 2,665 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_curfew10, dry |
| `phoenix_B_dense_urban` | 2,876 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_dense_urban, dry |
| `phoenix_B_suburban` | 2,573 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_suburban, dry |
| `phoenix_B_catalog_dc` | 3,180 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_catalog_dc, dry |
| `phoenix_B_pg35` | 2,936 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_pg35, dry |
| `phoenix_B_recirc_layout` | 2,847 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix AEH B_recirc_layout, dry |
| `hyderabad_B_curfew10` | 1,582 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_curfew10, dry |
| `hyderabad_B_dense_urban` | 1,890 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_dense_urban, dry |
| `hyderabad_B_suburban` | 1,435 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_suburban, dry |
| `hyderabad_B_catalog_dc` | 2,705 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_catalog_dc, dry |
| `hyderabad_B_pg35` | 2,114 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_pg35, dry |
| `hyderabad_B_recirc_layout` | 1,959 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad AEH B_recirc_layout, dry |
| `n_realistic_glycol` | 20 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs where B_realistic (glycol where Tmin <= 0 degC) differs from B_water |
| `pad_B_wetted_pad_n_nonzero_p90` | 0 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with AEH > 0 with B_wetted_pad, P90 year |
| `pad_B_ro_misting_n_nonzero_p90` | 0 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with AEH > 0 with B_ro_misting, P90 year |
| `pad_C_wetted_pad_n_nonzero_p90` | 0 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hubs with AEH > 0 with C_wetted_pad, P90 year |
| `pad_aeh_max_any` | 2 | results/hub_year_metrics.parquet (station basis, all years 2000-2025, pre-cooler on): max AEH with B_wetted_pad, at dubai |
| `pad_years_nonzero` | 1 | results/hub_year_metrics.parquet (station basis, all years 2000-2025, pre-cooler on): hub-years with AEH > 0 with B_wetted_pad |
| `mist_aeh_max_any` | 14 | results/hub_year_metrics.parquet (station basis, all years 2000-2025, pre-cooler on): max AEH with B_ro_misting, at dubai |
| `mist_years_nonzero` | 4 | results/hub_year_metrics.parquet (station basis, all years 2000-2025, pre-cooler on): hub-years with AEH > 0 with B_ro_misting |
| `phoenix_watermist` | 225 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix water with B_ro_misting, P90 year |
| `phoenix_waterCpad` | 149 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): phoenix water with C_wetted_pad, P90 year |
| `riyadh_watermist` | 331 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): riyadh water with B_ro_misting, P90 year |
| `riyadh_waterCpad` | 242 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): riyadh water with C_wetted_pad, P90 year |
| `dubai_watermist` | 260 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): dubai water with B_ro_misting, P90 year |
| `dubai_waterCpad` | 152 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): dubai water with C_wetted_pad, P90 year |
| `hyderabad_watermist` | 94 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad water with B_ro_misting, P90 year |
| `hyderabad_waterCpad` | 56 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): hyderabad water with C_wetted_pad, P90 year |
| `madrid_watermist` | 26 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid water with B_ro_misting, P90 year |
| `madrid_waterCpad` | 9 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): madrid water with C_wetted_pad, P90 year |
| `dallas_watermist` | 54 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): dallas water with B_ro_misting, P90 year |
| `dallas_waterCpad` | 19 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): dallas water with C_wetted_pad, P90 year |
| `cairo_watermist` | 39 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): cairo water with B_ro_misting, P90 year |
| `cairo_waterCpad` | 15 | results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv): cairo water with C_wetted_pad, P90 year |
| `n_glycol_hubs` | 22 | results/hub_summary.csv (B_realistic and B_realistic_pad): fluid_realistic == pg35 |
| `n_R_class_changed` | 0 | results/hub_summary.csv (B_realistic and B_realistic_pad): class_R_final != class_B_final |
| `n_R_water_over150` | 4 | results/hub_summary.csv (B_realistic and B_realistic_pad): water_Rpad_p90 > 150 L/MWh |
| `R_water_over150_hubs` | Dallas-Fort Worth, Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_summary.csv (B_realistic and B_realistic_pad): hubs above 150 L/MWh |
| `n_R_pad_aeh_p90_nonzero` | 0 | results/hub_summary.csv (B_realistic and B_realistic_pad): aeh_Rpad_p90_h > 0 |
| `phoenix_waterRpad` | 406 | results/hub_summary.csv (B_realistic and B_realistic_pad): phoenix water_Rpad_p90_l_per_mwh (pg35) |
| `phoenix_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): phoenix fluid_realistic |
| `riyadh_waterRpad` | 552 | results/hub_summary.csv (B_realistic and B_realistic_pad): riyadh water_Rpad_p90_l_per_mwh (pg35) |
| `riyadh_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): riyadh fluid_realistic |
| `dubai_waterRpad` | 278 | results/hub_summary.csv (B_realistic and B_realistic_pad): dubai water_Rpad_p90_l_per_mwh (water) |
| `dubai_fluid` | water | results/hub_summary.csv (B_realistic and B_realistic_pad): dubai fluid_realistic |
| `dallas_waterRpad` | 150 | results/hub_summary.csv (B_realistic and B_realistic_pad): dallas water_Rpad_p90_l_per_mwh (pg35) |
| `dallas_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): dallas fluid_realistic |
| `madrid_waterRpad` | 68 | results/hub_summary.csv (B_realistic and B_realistic_pad): madrid water_Rpad_p90_l_per_mwh (pg35) |
| `madrid_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): madrid fluid_realistic |
| `hyderabad_waterRpad` | 101 | results/hub_summary.csv (B_realistic and B_realistic_pad): hyderabad water_Rpad_p90_l_per_mwh (water) |
| `hyderabad_fluid` | water | results/hub_summary.csv (B_realistic and B_realistic_pad): hyderabad fluid_realistic |
| `saltlake_waterRpad` | 80 | results/hub_summary.csv (B_realistic and B_realistic_pad): saltlake water_Rpad_p90_l_per_mwh (pg35) |
| `saltlake_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): saltlake fluid_realistic |
| `cairo_waterRpad` | 45 | results/hub_summary.csv (B_realistic and B_realistic_pad): cairo water_Rpad_p90_l_per_mwh (water) |
| `cairo_fluid` | water | results/hub_summary.csv (B_realistic and B_realistic_pad): cairo fluid_realistic |
| `paris_waterRpad` | 9 | results/hub_summary.csv (B_realistic and B_realistic_pad): paris water_Rpad_p90_l_per_mwh (pg35) |
| `paris_fluid` | 35 % propylene glycol | results/hub_summary.csv (B_realistic and B_realistic_pad): paris fluid_realistic |
| `R_pad_aeh_max_any_station` | 2 | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: station, max AEH with B_realistic_pad over all years, at dubai 2024 |
| `R_pad_aeh_max_any_station_hub` | Dubai / Abu Dhabi | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: hub of that maximum |
| `R_pad_hubs_nonzero_station` | 1 | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: station, hubs with any year AEH > 0 with B_realistic_pad |
| `R_pad_aeh_max_any_observed` | 12 | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: observed, max AEH with B_realistic_pad over all years, at dubai 2024 |
| `R_pad_aeh_max_any_observed_hub` | Dubai / Abu Dhabi | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: hub of that maximum |
| `R_pad_hubs_nonzero_observed` | 2 | results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet: observed, hubs with any year AEH > 0 with B_realistic_pad |
| `n_peak_hubs` | 26 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: hubs with an observed deficit |
| `peak_ob_minus_st_median` | 2 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: median over those hubs of observed minus station PTDF, points |
| `n_peak_ob_higher` | 14 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: hubs where the observed PTDF is higher by more than 0.5 point |
| `tmax_ob_minus_st_median` | 0.4 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: median over hubs of observed minus station yearly-maximum dry bulb, same years |
| `paris_ptdf_st_obsyears` | 66 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: paris, station basis |
| `paris_ptdf_ob` | 76 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: paris, observed basis |
| `paris_aeh_st_obsyears_max` | 53 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: paris, station basis max AEH over the observed years |
| `frankfurt_ptdf_st_obsyears` | 56 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: frankfurt, station basis |
| `frankfurt_ptdf_ob` | 60 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: frankfurt, observed basis |
| `frankfurt_aeh_st_obsyears_max` | 70 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: frankfurt, station basis max AEH over the observed years |
| `london_ptdf_st_obsyears` | 46 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: london, station basis |
| `london_ptdf_ob` | 46 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: london, observed basis |
| `london_aeh_st_obsyears_max` | 22 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: london, station basis max AEH over the observed years |
| `ashburn_ptdf_st_obsyears` | 40 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: ashburn, station basis |
| `ashburn_ptdf_ob` | 40 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: ashburn, observed basis |
| `ashburn_aeh_st_obsyears_max` | 101 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: ashburn, station basis max AEH over the observed years |
| `madrid_ptdf_st_obsyears` | 75 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: madrid, station basis |
| `madrid_ptdf_ob` | 79 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: madrid, observed basis |
| `madrid_aeh_st_obsyears_max` | 528 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: madrid, station basis max AEH over the observed years |
| `milan_ptdf_st_obsyears` | 40 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: milan, station basis |
| `milan_ptdf_ob` | 35 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: milan, observed basis |
| `milan_aeh_st_obsyears_max` | 139 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: milan, station basis max AEH over the observed years |
| `singapore_ptdf_st_obsyears` | 15 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: singapore, station basis |
| `singapore_ptdf_ob` | 23 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: singapore, observed basis |
| `singapore_aeh_st_obsyears_max` | 105 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years: singapore, station basis max AEH over the observed years |
| `ev_paris_date` | 25 July 2019 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris local date of the hottest hour |
| `ev_paris_tmax` | 41.8 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris max t_amb_c |
| `ev_paris_twb_at_max` | 21.3 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris t_wb_c at the hottest hour |
| `ev_paris_ceil_at_max` | 33.2 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris ceiling_c at the hottest hour |
| `ev_paris_fmin` | 24 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris min f_pct |
| `ev_paris_hours` | 28 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris hours with f_pct < 100 in the window |
| `ev_paris_hours_curfew` | 36 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris hours with f_curfew10_pct < 100 |
| `ev_paris_twbmax` | 22.3 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris max t_wb_c in the window |
| `ev_paris_days` | 3 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris local days with f_pct < 100 |
| `ev_paris_night_short` | 2 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris hours 22:00-06:00 local with f_pct < 100 |
| `ev_paris_night_hours` | 112 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris hours 22:00-06:00 local in the window |
| `ev_paris_curfew_extra_night` | 8 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): paris hours added by the 10 dB cut that fall 22:00-06:00 |
| `ev_ashburn_date` | 16 July 2024 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn local date of the hottest hour |
| `ev_ashburn_tmax` | 37.8 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn max t_amb_c |
| `ev_ashburn_twb_at_max` | 25.0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn t_wb_c at the hottest hour |
| `ev_ashburn_ceil_at_max` | 33.3 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn ceiling_c at the hottest hour |
| `ev_ashburn_fmin` | 60 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn min f_pct |
| `ev_ashburn_hours` | 35 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn hours with f_pct < 100 in the window |
| `ev_ashburn_hours_curfew` | 43 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn hours with f_curfew10_pct < 100 |
| `ev_ashburn_twbmax` | 26.9 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn max t_wb_c in the window |
| `ev_ashburn_days` | 6 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn local days with f_pct < 100 |
| `ev_ashburn_night_short` | 0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn hours 22:00-06:00 local with f_pct < 100 |
| `ev_ashburn_night_hours` | 112 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn hours 22:00-06:00 local in the window |
| `ev_ashburn_curfew_extra_night` | 8 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): ashburn hours added by the 10 dB cut that fall 22:00-06:00 |
| `ev_phoenix_date` | 20 June 2017 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix local date of the hottest hour |
| `ev_phoenix_tmax` | 48.3 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix max t_amb_c |
| `ev_phoenix_twb_at_max` | 20.6 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix t_wb_c at the hottest hour |
| `ev_phoenix_ceil_at_max` | 32.6 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix ceiling_c at the hottest hour |
| `ev_phoenix_fmin` | 0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix min f_pct |
| `ev_phoenix_hours` | 259 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix hours with f_pct < 100 in the window |
| `ev_phoenix_hours_curfew` | 282 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix hours with f_curfew10_pct < 100 |
| `ev_phoenix_twbmax` | 22.0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix max t_wb_c in the window |
| `ev_phoenix_days` | 15 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix local days with f_pct < 100 |
| `ev_phoenix_night_short` | 72 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix hours 22:00-06:00 local with f_pct < 100 |
| `ev_phoenix_night_hours` | 112 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix hours 22:00-06:00 local in the window |
| `ev_phoenix_curfew_extra_night` | 23 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): phoenix hours added by the 10 dB cut that fall 22:00-06:00 |
| `ev_dubai_date` | 3 August 2016 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai local date of the hottest hour |
| `ev_dubai_tmax` | 49.0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai max t_amb_c |
| `ev_dubai_twb_at_max` | 22.2 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai t_wb_c at the hottest hour |
| `ev_dubai_ceil_at_max` | 32.9 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai ceiling_c at the hottest hour |
| `ev_dubai_fmin` | 0 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai min f_pct |
| `ev_dubai_hours` | 313 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai hours with f_pct < 100 in the window |
| `ev_dubai_hours_curfew` | 327 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai hours with f_curfew10_pct < 100 |
| `ev_dubai_twbmax` | 29.5 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai max t_wb_c in the window |
| `ev_dubai_days` | 15 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai local days with f_pct < 100 |
| `ev_dubai_night_short` | 98 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai hours 22:00-06:00 local with f_pct < 100 |
| `ev_dubai_night_hours` | 112 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai hours 22:00-06:00 local in the window |
| `ev_dubai_curfew_extra_night` | 14 | figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024): dubai hours added by the 10 dB cut that fall 22:00-06:00 |
| `ev_paris_chp_dry` | 1 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: paris |
| `ev_paris_chp_years` | 2019 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: paris, observed years with that longest run |
| `ev_ashburn_chp_dry` | 0 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: ashburn |
| `ev_ashburn_chp_years` | 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023 and 2024 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: ashburn, observed years with that longest run |
| `ev_phoenix_chp_dry` | 111 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: phoenix |
| `ev_phoenix_chp_years` | 2024 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: phoenix, observed years with that longest run |
| `ev_dubai_chp_dry` | 133 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: dubai |
| `ev_dubai_chp_years` | 2019, 2020 and 2024 | results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024: dubai, observed years with that longest run |
| `sobol_n` | 4,096 | results/sobol_meta.json: 53248 samples per hub = N (D + 2), D = 11 inputs |
| `sobol_runs_per_hub` | 53,248 | results/sobol_meta.json: samples per hub |
| `sobol_pooled_n_hubs` | 30 | results/sobol_meta.json: hubs of the pooled runs |
| `st_madrid_aeh_cdu` | 0.09 | results/sobol_per_hub.csv: madrid aeh_h ST of cdu_approach_des_k |
| `st_madrid_aeh_dc` | 0.49 | results/sobol_per_hub.csv: madrid aeh_h ST of dc_approach_des_k |
| `st_madrid_aeh_recirc` | 0.15 | results/sobol_per_hub.csv: madrid aeh_h ST of recirc_des_k |
| `st_madrid_aeh_dtair` | 0.00 | results/sobol_per_hub.csv: madrid aeh_h ST of dT_air_des_k |
| `st_madrid_aeh_beta` | 0.02 | results/sobol_per_hub.csv: madrid aeh_h ST of dc_beta_air_frac |
| `st_madrid_aeh_mair` | 0.00 | results/sobol_per_hub.csv: madrid aeh_h ST of dc_m_air |
| `st_madrid_aeh_tubev` | 0.00 | results/sobol_per_hub.csv: madrid aeh_h ST of dc_tube_v_m_s |
| `st_madrid_aeh_pg` | 0.19 | results/sobol_per_hub.csv: madrid aeh_h ST of pg_mass_frac |
| `st_madrid_aeh_curfew` | 0.05 | results/sobol_per_hub.csv: madrid aeh_h ST of curfew_db |
| `st_madrid_aeh_offset` | 0.02 | results/sobol_per_hub.csv: madrid aeh_h ST of site_offset_k |
| `st_madrid_aeh_ctrl` | 0.02 | results/sobol_per_hub.csv: madrid aeh_h ST of dT_ctrl_k |
| `st_madrid_aeh_maxconf` | 0.02 | results/sobol_per_hub.csv: madrid aeh_h largest 95 % half-width of ST |
| `st_madrid_edef_cdu` | 0.09 | results/sobol_per_hub.csv: madrid e_def ST of cdu_approach_des_k |
| `st_madrid_edef_dc` | 0.48 | results/sobol_per_hub.csv: madrid e_def ST of dc_approach_des_k |
| `st_madrid_edef_recirc` | 0.14 | results/sobol_per_hub.csv: madrid e_def ST of recirc_des_k |
| `st_madrid_edef_dtair` | 0.00 | results/sobol_per_hub.csv: madrid e_def ST of dT_air_des_k |
| `st_madrid_edef_beta` | 0.02 | results/sobol_per_hub.csv: madrid e_def ST of dc_beta_air_frac |
| `st_madrid_edef_mair` | 0.00 | results/sobol_per_hub.csv: madrid e_def ST of dc_m_air |
| `st_madrid_edef_tubev` | 0.00 | results/sobol_per_hub.csv: madrid e_def ST of dc_tube_v_m_s |
| `st_madrid_edef_pg` | 0.19 | results/sobol_per_hub.csv: madrid e_def ST of pg_mass_frac |
| `st_madrid_edef_curfew` | 0.03 | results/sobol_per_hub.csv: madrid e_def ST of curfew_db |
| `st_madrid_edef_offset` | 0.04 | results/sobol_per_hub.csv: madrid e_def ST of site_offset_k |
| `st_madrid_edef_ctrl` | 0.03 | results/sobol_per_hub.csv: madrid e_def ST of dT_ctrl_k |
| `st_madrid_edef_maxconf` | 0.02 | results/sobol_per_hub.csv: madrid e_def largest 95 % half-width of ST |
| `st_madrid_ptdf_cdu` | 0.07 | results/sobol_per_hub.csv: madrid ptdf_pct ST of cdu_approach_des_k |
| `st_madrid_ptdf_dc` | 0.33 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dc_approach_des_k |
| `st_madrid_ptdf_recirc` | 0.10 | results/sobol_per_hub.csv: madrid ptdf_pct ST of recirc_des_k |
| `st_madrid_ptdf_dtair` | 0.00 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dT_air_des_k |
| `st_madrid_ptdf_beta` | 0.01 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dc_beta_air_frac |
| `st_madrid_ptdf_mair` | 0.00 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dc_m_air |
| `st_madrid_ptdf_tubev` | 0.00 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dc_tube_v_m_s |
| `st_madrid_ptdf_pg` | 0.10 | results/sobol_per_hub.csv: madrid ptdf_pct ST of pg_mass_frac |
| `st_madrid_ptdf_curfew` | 0.00 | results/sobol_per_hub.csv: madrid ptdf_pct ST of curfew_db |
| `st_madrid_ptdf_offset` | 0.26 | results/sobol_per_hub.csv: madrid ptdf_pct ST of site_offset_k |
| `st_madrid_ptdf_ctrl` | 0.17 | results/sobol_per_hub.csv: madrid ptdf_pct ST of dT_ctrl_k |
| `st_madrid_ptdf_maxconf` | 0.02 | results/sobol_per_hub.csv: madrid ptdf_pct largest 95 % half-width of ST |
| `st_paris_aeh_cdu` | 0.13 | results/sobol_per_hub.csv: paris aeh_h ST of cdu_approach_des_k |
| `st_paris_aeh_dc` | 0.52 | results/sobol_per_hub.csv: paris aeh_h ST of dc_approach_des_k |
| `st_paris_aeh_recirc` | 0.15 | results/sobol_per_hub.csv: paris aeh_h ST of recirc_des_k |
| `st_paris_aeh_dtair` | 0.00 | results/sobol_per_hub.csv: paris aeh_h ST of dT_air_des_k |
| `st_paris_aeh_beta` | 0.07 | results/sobol_per_hub.csv: paris aeh_h ST of dc_beta_air_frac |
| `st_paris_aeh_mair` | 0.00 | results/sobol_per_hub.csv: paris aeh_h ST of dc_m_air |
| `st_paris_aeh_tubev` | 0.00 | results/sobol_per_hub.csv: paris aeh_h ST of dc_tube_v_m_s |
| `st_paris_aeh_pg` | 0.34 | results/sobol_per_hub.csv: paris aeh_h ST of pg_mass_frac |
| `st_paris_aeh_curfew` | 0.04 | results/sobol_per_hub.csv: paris aeh_h ST of curfew_db |
| `st_paris_aeh_offset` | 0.03 | results/sobol_per_hub.csv: paris aeh_h ST of site_offset_k |
| `st_paris_aeh_ctrl` | 0.02 | results/sobol_per_hub.csv: paris aeh_h ST of dT_ctrl_k |
| `st_paris_aeh_maxconf` | 0.05 | results/sobol_per_hub.csv: paris aeh_h largest 95 % half-width of ST |
| `st_paris_edef_cdu` | 0.12 | results/sobol_per_hub.csv: paris e_def ST of cdu_approach_des_k |
| `st_paris_edef_dc` | 0.51 | results/sobol_per_hub.csv: paris e_def ST of dc_approach_des_k |
| `st_paris_edef_recirc` | 0.14 | results/sobol_per_hub.csv: paris e_def ST of recirc_des_k |
| `st_paris_edef_dtair` | 0.00 | results/sobol_per_hub.csv: paris e_def ST of dT_air_des_k |
| `st_paris_edef_beta` | 0.06 | results/sobol_per_hub.csv: paris e_def ST of dc_beta_air_frac |
| `st_paris_edef_mair` | 0.00 | results/sobol_per_hub.csv: paris e_def ST of dc_m_air |
| `st_paris_edef_tubev` | 0.00 | results/sobol_per_hub.csv: paris e_def ST of dc_tube_v_m_s |
| `st_paris_edef_pg` | 0.30 | results/sobol_per_hub.csv: paris e_def ST of pg_mass_frac |
| `st_paris_edef_curfew` | 0.02 | results/sobol_per_hub.csv: paris e_def ST of curfew_db |
| `st_paris_edef_offset` | 0.04 | results/sobol_per_hub.csv: paris e_def ST of site_offset_k |
| `st_paris_edef_ctrl` | 0.03 | results/sobol_per_hub.csv: paris e_def ST of dT_ctrl_k |
| `st_paris_edef_maxconf` | 0.05 | results/sobol_per_hub.csv: paris e_def largest 95 % half-width of ST |
| `st_paris_ptdf_cdu` | 0.09 | results/sobol_per_hub.csv: paris ptdf_pct ST of cdu_approach_des_k |
| `st_paris_ptdf_dc` | 0.43 | results/sobol_per_hub.csv: paris ptdf_pct ST of dc_approach_des_k |
| `st_paris_ptdf_recirc` | 0.12 | results/sobol_per_hub.csv: paris ptdf_pct ST of recirc_des_k |
| `st_paris_ptdf_dtair` | 0.00 | results/sobol_per_hub.csv: paris ptdf_pct ST of dT_air_des_k |
| `st_paris_ptdf_beta` | 0.01 | results/sobol_per_hub.csv: paris ptdf_pct ST of dc_beta_air_frac |
| `st_paris_ptdf_mair` | 0.00 | results/sobol_per_hub.csv: paris ptdf_pct ST of dc_m_air |
| `st_paris_ptdf_tubev` | 0.00 | results/sobol_per_hub.csv: paris ptdf_pct ST of dc_tube_v_m_s |
| `st_paris_ptdf_pg` | 0.14 | results/sobol_per_hub.csv: paris ptdf_pct ST of pg_mass_frac |
| `st_paris_ptdf_curfew` | 0.00 | results/sobol_per_hub.csv: paris ptdf_pct ST of curfew_db |
| `st_paris_ptdf_offset` | 0.14 | results/sobol_per_hub.csv: paris ptdf_pct ST of site_offset_k |
| `st_paris_ptdf_ctrl` | 0.10 | results/sobol_per_hub.csv: paris ptdf_pct ST of dT_ctrl_k |
| `st_paris_ptdf_maxconf` | 0.02 | results/sobol_per_hub.csv: paris ptdf_pct largest 95 % half-width of ST |
| `st_phoenix_aeh_cdu` | 0.09 | results/sobol_per_hub.csv: phoenix aeh_h ST of cdu_approach_des_k |
| `st_phoenix_aeh_dc` | 0.49 | results/sobol_per_hub.csv: phoenix aeh_h ST of dc_approach_des_k |
| `st_phoenix_aeh_recirc` | 0.14 | results/sobol_per_hub.csv: phoenix aeh_h ST of recirc_des_k |
| `st_phoenix_aeh_dtair` | 0.00 | results/sobol_per_hub.csv: phoenix aeh_h ST of dT_air_des_k |
| `st_phoenix_aeh_beta` | 0.02 | results/sobol_per_hub.csv: phoenix aeh_h ST of dc_beta_air_frac |
| `st_phoenix_aeh_mair` | 0.00 | results/sobol_per_hub.csv: phoenix aeh_h ST of dc_m_air |
| `st_phoenix_aeh_tubev` | 0.00 | results/sobol_per_hub.csv: phoenix aeh_h ST of dc_tube_v_m_s |
| `st_phoenix_aeh_pg` | 0.17 | results/sobol_per_hub.csv: phoenix aeh_h ST of pg_mass_frac |
| `st_phoenix_aeh_curfew` | 0.05 | results/sobol_per_hub.csv: phoenix aeh_h ST of curfew_db |
| `st_phoenix_aeh_offset` | 0.02 | results/sobol_per_hub.csv: phoenix aeh_h ST of site_offset_k |
| `st_phoenix_aeh_ctrl` | 0.02 | results/sobol_per_hub.csv: phoenix aeh_h ST of dT_ctrl_k |
| `st_phoenix_aeh_maxconf` | 0.02 | results/sobol_per_hub.csv: phoenix aeh_h largest 95 % half-width of ST |
| `st_phoenix_edef_cdu` | 0.09 | results/sobol_per_hub.csv: phoenix e_def ST of cdu_approach_des_k |
| `st_phoenix_edef_dc` | 0.46 | results/sobol_per_hub.csv: phoenix e_def ST of dc_approach_des_k |
| `st_phoenix_edef_recirc` | 0.14 | results/sobol_per_hub.csv: phoenix e_def ST of recirc_des_k |
| `st_phoenix_edef_dtair` | 0.00 | results/sobol_per_hub.csv: phoenix e_def ST of dT_air_des_k |
| `st_phoenix_edef_beta` | 0.02 | results/sobol_per_hub.csv: phoenix e_def ST of dc_beta_air_frac |
| `st_phoenix_edef_mair` | 0.00 | results/sobol_per_hub.csv: phoenix e_def ST of dc_m_air |
| `st_phoenix_edef_tubev` | 0.00 | results/sobol_per_hub.csv: phoenix e_def ST of dc_tube_v_m_s |
| `st_phoenix_edef_pg` | 0.16 | results/sobol_per_hub.csv: phoenix e_def ST of pg_mass_frac |
| `st_phoenix_edef_curfew` | 0.04 | results/sobol_per_hub.csv: phoenix e_def ST of curfew_db |
| `st_phoenix_edef_offset` | 0.07 | results/sobol_per_hub.csv: phoenix e_def ST of site_offset_k |
| `st_phoenix_edef_ctrl` | 0.04 | results/sobol_per_hub.csv: phoenix e_def ST of dT_ctrl_k |
| `st_phoenix_edef_maxconf` | 0.02 | results/sobol_per_hub.csv: phoenix e_def largest 95 % half-width of ST |
| `st_singapore_aeh_cdu` | 0.11 | results/sobol_per_hub.csv: singapore aeh_h ST of cdu_approach_des_k |
| `st_singapore_aeh_dc` | 0.54 | results/sobol_per_hub.csv: singapore aeh_h ST of dc_approach_des_k |
| `st_singapore_aeh_recirc` | 0.15 | results/sobol_per_hub.csv: singapore aeh_h ST of recirc_des_k |
| `st_singapore_aeh_dtair` | 0.00 | results/sobol_per_hub.csv: singapore aeh_h ST of dT_air_des_k |
| `st_singapore_aeh_beta` | 0.02 | results/sobol_per_hub.csv: singapore aeh_h ST of dc_beta_air_frac |
| `st_singapore_aeh_mair` | 0.00 | results/sobol_per_hub.csv: singapore aeh_h ST of dc_m_air |
| `st_singapore_aeh_tubev` | 0.00 | results/sobol_per_hub.csv: singapore aeh_h ST of dc_tube_v_m_s |
| `st_singapore_aeh_pg` | 0.19 | results/sobol_per_hub.csv: singapore aeh_h ST of pg_mass_frac |
| `st_singapore_aeh_curfew` | 0.06 | results/sobol_per_hub.csv: singapore aeh_h ST of curfew_db |
| `st_singapore_aeh_offset` | 0.03 | results/sobol_per_hub.csv: singapore aeh_h ST of site_offset_k |
| `st_singapore_aeh_ctrl` | 0.02 | results/sobol_per_hub.csv: singapore aeh_h ST of dT_ctrl_k |
| `st_singapore_aeh_maxconf` | 0.02 | results/sobol_per_hub.csv: singapore aeh_h largest 95 % half-width of ST |
| `st_singapore_edef_cdu` | 0.10 | results/sobol_per_hub.csv: singapore e_def ST of cdu_approach_des_k |
| `st_singapore_edef_dc` | 0.50 | results/sobol_per_hub.csv: singapore e_def ST of dc_approach_des_k |
| `st_singapore_edef_recirc` | 0.14 | results/sobol_per_hub.csv: singapore e_def ST of recirc_des_k |
| `st_singapore_edef_dtair` | 0.00 | results/sobol_per_hub.csv: singapore e_def ST of dT_air_des_k |
| `st_singapore_edef_beta` | 0.03 | results/sobol_per_hub.csv: singapore e_def ST of dc_beta_air_frac |
| `st_singapore_edef_mair` | 0.00 | results/sobol_per_hub.csv: singapore e_def ST of dc_m_air |
| `st_singapore_edef_tubev` | 0.00 | results/sobol_per_hub.csv: singapore e_def ST of dc_tube_v_m_s |
| `st_singapore_edef_pg` | 0.22 | results/sobol_per_hub.csv: singapore e_def ST of pg_mass_frac |
| `st_singapore_edef_curfew` | 0.05 | results/sobol_per_hub.csv: singapore e_def ST of curfew_db |
| `st_singapore_edef_offset` | 0.04 | results/sobol_per_hub.csv: singapore e_def ST of site_offset_k |
| `st_singapore_edef_ctrl` | 0.02 | results/sobol_per_hub.csv: singapore e_def ST of dT_ctrl_k |
| `st_singapore_edef_maxconf` | 0.02 | results/sobol_per_hub.csv: singapore e_def largest 95 % half-width of ST |
| `st_singapore_ptdf_cdu` | 0.10 | results/sobol_per_hub.csv: singapore ptdf_pct ST of cdu_approach_des_k |
| `st_singapore_ptdf_dc` | 0.49 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dc_approach_des_k |
| `st_singapore_ptdf_recirc` | 0.15 | results/sobol_per_hub.csv: singapore ptdf_pct ST of recirc_des_k |
| `st_singapore_ptdf_dtair` | 0.00 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dT_air_des_k |
| `st_singapore_ptdf_beta` | 0.01 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dc_beta_air_frac |
| `st_singapore_ptdf_mair` | 0.00 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dc_m_air |
| `st_singapore_ptdf_tubev` | 0.00 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dc_tube_v_m_s |
| `st_singapore_ptdf_pg` | 0.16 | results/sobol_per_hub.csv: singapore ptdf_pct ST of pg_mass_frac |
| `st_singapore_ptdf_curfew` | 0.01 | results/sobol_per_hub.csv: singapore ptdf_pct ST of curfew_db |
| `st_singapore_ptdf_offset` | 0.07 | results/sobol_per_hub.csv: singapore ptdf_pct ST of site_offset_k |
| `st_singapore_ptdf_ctrl` | 0.05 | results/sobol_per_hub.csv: singapore ptdf_pct ST of dT_ctrl_k |
| `st_singapore_ptdf_maxconf` | 0.02 | results/sobol_per_hub.csv: singapore ptdf_pct largest 95 % half-width of ST |
| `phoenix_ptdf_constant` | no variance (output constant) | results/sobol_per_hub.csv: phoenix ptdf_pct note |
| `n_sobol_hubs_dc_top` | 4 | results/sobol_per_hub.csv: hubs where dc_approach has the largest ST of AEH |
| `n_sobol_hubs` | 4 | results/sobol_per_hub.csv: hubs |
| `st_aeh_dc_min` | 0.49 | results/sobol_per_hub.csv: min over hubs of ST(AEH) of dc_approach |
| `st_aeh_dc_max` | 0.54 | results/sobol_per_hub.csv: max over hubs of ST(AEH) of dc_approach |
| `st_aeh_dtair_max` | 0.003 | results/sobol_per_hub.csv: max over hubs of ST(AEH) of dT_air_des_k |
| `st_aeh_mair_max` | 0.000 | results/sobol_per_hub.csv: max over hubs of ST(AEH) of dc_m_air |
| `st_aeh_tubev_max` | 0.002 | results/sobol_per_hub.csv: max over hubs of ST(AEH) of dc_tube_v_m_s |
| `pool_aeh_cdu_st` | 0.03 | results/sobol_pooled.csv: aeh_h ST of cdu_approach_des_k |
| `pool_aeh_cdu_s1` | 0.02 | results/sobol_pooled.csv: aeh_h S1 of cdu_approach_des_k |
| `pool_aeh_cdu_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of cdu_approach_des_k |
| `pool_aeh_dc_st` | 0.16 | results/sobol_pooled.csv: aeh_h ST of dc_approach_des_k |
| `pool_aeh_dc_s1` | 0.08 | results/sobol_pooled.csv: aeh_h S1 of dc_approach_des_k |
| `pool_aeh_dc_conf` | 0.01 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dc_approach_des_k |
| `pool_aeh_recirc_st` | 0.05 | results/sobol_pooled.csv: aeh_h ST of recirc_des_k |
| `pool_aeh_recirc_s1` | 0.02 | results/sobol_pooled.csv: aeh_h S1 of recirc_des_k |
| `pool_aeh_recirc_conf` | 0.01 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of recirc_des_k |
| `pool_aeh_dtair_st` | 0.00 | results/sobol_pooled.csv: aeh_h ST of dT_air_des_k |
| `pool_aeh_dtair_s1` | 0.00 | results/sobol_pooled.csv: aeh_h S1 of dT_air_des_k |
| `pool_aeh_dtair_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dT_air_des_k |
| `pool_aeh_beta_st` | 0.01 | results/sobol_pooled.csv: aeh_h ST of dc_beta_air_frac |
| `pool_aeh_beta_s1` | 0.01 | results/sobol_pooled.csv: aeh_h S1 of dc_beta_air_frac |
| `pool_aeh_beta_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dc_beta_air_frac |
| `pool_aeh_mair_st` | 0.00 | results/sobol_pooled.csv: aeh_h ST of dc_m_air |
| `pool_aeh_mair_s1` | 0.00 | results/sobol_pooled.csv: aeh_h S1 of dc_m_air |
| `pool_aeh_mair_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dc_m_air |
| `pool_aeh_tubev_st` | 0.00 | results/sobol_pooled.csv: aeh_h ST of dc_tube_v_m_s |
| `pool_aeh_tubev_s1` | 0.00 | results/sobol_pooled.csv: aeh_h S1 of dc_tube_v_m_s |
| `pool_aeh_tubev_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dc_tube_v_m_s |
| `pool_aeh_pg_st` | 0.06 | results/sobol_pooled.csv: aeh_h ST of pg_mass_frac |
| `pool_aeh_pg_s1` | 0.03 | results/sobol_pooled.csv: aeh_h S1 of pg_mass_frac |
| `pool_aeh_pg_conf` | 0.01 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of pg_mass_frac |
| `pool_aeh_curfew_st` | 0.02 | results/sobol_pooled.csv: aeh_h ST of curfew_db |
| `pool_aeh_curfew_s1` | 0.01 | results/sobol_pooled.csv: aeh_h S1 of curfew_db |
| `pool_aeh_curfew_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of curfew_db |
| `pool_aeh_offset_st` | 0.01 | results/sobol_pooled.csv: aeh_h ST of site_offset_k |
| `pool_aeh_offset_s1` | 0.00 | results/sobol_pooled.csv: aeh_h S1 of site_offset_k |
| `pool_aeh_offset_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of site_offset_k |
| `pool_aeh_ctrl_st` | 0.00 | results/sobol_pooled.csv: aeh_h ST of dT_ctrl_k |
| `pool_aeh_ctrl_s1` | 0.00 | results/sobol_pooled.csv: aeh_h S1 of dT_ctrl_k |
| `pool_aeh_ctrl_conf` | 0.00 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of dT_ctrl_k |
| `pool_aeh_hub_st` | 0.82 | results/sobol_pooled.csv: aeh_h ST of hub |
| `pool_aeh_hub_s1` | 0.70 | results/sobol_pooled.csv: aeh_h S1 of hub |
| `pool_aeh_hub_conf` | 0.04 | results/sobol_pooled.csv: aeh_h ST 95 % half-width of hub |
| `pool_edef_cdu_st` | 0.02 | results/sobol_pooled.csv: e_def ST of cdu_approach_des_k |
| `pool_edef_cdu_s1` | 0.01 | results/sobol_pooled.csv: e_def S1 of cdu_approach_des_k |
| `pool_edef_cdu_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of cdu_approach_des_k |
| `pool_edef_dc_st` | 0.09 | results/sobol_pooled.csv: e_def ST of dc_approach_des_k |
| `pool_edef_dc_s1` | 0.04 | results/sobol_pooled.csv: e_def S1 of dc_approach_des_k |
| `pool_edef_dc_conf` | 0.01 | results/sobol_pooled.csv: e_def ST 95 % half-width of dc_approach_des_k |
| `pool_edef_recirc_st` | 0.03 | results/sobol_pooled.csv: e_def ST of recirc_des_k |
| `pool_edef_recirc_s1` | 0.01 | results/sobol_pooled.csv: e_def S1 of recirc_des_k |
| `pool_edef_recirc_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of recirc_des_k |
| `pool_edef_dtair_st` | 0.00 | results/sobol_pooled.csv: e_def ST of dT_air_des_k |
| `pool_edef_dtair_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of dT_air_des_k |
| `pool_edef_dtair_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of dT_air_des_k |
| `pool_edef_beta_st` | 0.01 | results/sobol_pooled.csv: e_def ST of dc_beta_air_frac |
| `pool_edef_beta_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of dc_beta_air_frac |
| `pool_edef_beta_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of dc_beta_air_frac |
| `pool_edef_mair_st` | 0.00 | results/sobol_pooled.csv: e_def ST of dc_m_air |
| `pool_edef_mair_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of dc_m_air |
| `pool_edef_mair_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of dc_m_air |
| `pool_edef_tubev_st` | 0.00 | results/sobol_pooled.csv: e_def ST of dc_tube_v_m_s |
| `pool_edef_tubev_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of dc_tube_v_m_s |
| `pool_edef_tubev_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of dc_tube_v_m_s |
| `pool_edef_pg_st` | 0.04 | results/sobol_pooled.csv: e_def ST of pg_mass_frac |
| `pool_edef_pg_s1` | 0.02 | results/sobol_pooled.csv: e_def S1 of pg_mass_frac |
| `pool_edef_pg_conf` | 0.01 | results/sobol_pooled.csv: e_def ST 95 % half-width of pg_mass_frac |
| `pool_edef_curfew_st` | 0.01 | results/sobol_pooled.csv: e_def ST of curfew_db |
| `pool_edef_curfew_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of curfew_db |
| `pool_edef_curfew_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of curfew_db |
| `pool_edef_offset_st` | 0.01 | results/sobol_pooled.csv: e_def ST of site_offset_k |
| `pool_edef_offset_s1` | 0.01 | results/sobol_pooled.csv: e_def S1 of site_offset_k |
| `pool_edef_offset_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of site_offset_k |
| `pool_edef_ctrl_st` | 0.01 | results/sobol_pooled.csv: e_def ST of dT_ctrl_k |
| `pool_edef_ctrl_s1` | 0.00 | results/sobol_pooled.csv: e_def S1 of dT_ctrl_k |
| `pool_edef_ctrl_conf` | 0.00 | results/sobol_pooled.csv: e_def ST 95 % half-width of dT_ctrl_k |
| `pool_edef_hub_st` | 0.90 | results/sobol_pooled.csv: e_def ST of hub |
| `pool_edef_hub_s1` | 0.81 | results/sobol_pooled.csv: e_def S1 of hub |
| `pool_edef_hub_conf` | 0.04 | results/sobol_pooled.csv: e_def ST 95 % half-width of hub |
| `pool_ptdf_cdu_st` | 0.01 | results/sobol_pooled.csv: ptdf_pct ST of cdu_approach_des_k |
| `pool_ptdf_cdu_s1` | 0.01 | results/sobol_pooled.csv: ptdf_pct S1 of cdu_approach_des_k |
| `pool_ptdf_cdu_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of cdu_approach_des_k |
| `pool_ptdf_dc_st` | 0.04 | results/sobol_pooled.csv: ptdf_pct ST of dc_approach_des_k |
| `pool_ptdf_dc_s1` | 0.03 | results/sobol_pooled.csv: ptdf_pct S1 of dc_approach_des_k |
| `pool_ptdf_dc_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dc_approach_des_k |
| `pool_ptdf_recirc_st` | 0.01 | results/sobol_pooled.csv: ptdf_pct ST of recirc_des_k |
| `pool_ptdf_recirc_s1` | 0.01 | results/sobol_pooled.csv: ptdf_pct S1 of recirc_des_k |
| `pool_ptdf_recirc_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of recirc_des_k |
| `pool_ptdf_dtair_st` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST of dT_air_des_k |
| `pool_ptdf_dtair_s1` | 0.00 | results/sobol_pooled.csv: ptdf_pct S1 of dT_air_des_k |
| `pool_ptdf_dtair_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dT_air_des_k |
| `pool_ptdf_beta_st` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST of dc_beta_air_frac |
| `pool_ptdf_beta_s1` | 0.00 | results/sobol_pooled.csv: ptdf_pct S1 of dc_beta_air_frac |
| `pool_ptdf_beta_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dc_beta_air_frac |
| `pool_ptdf_mair_st` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST of dc_m_air |
| `pool_ptdf_mair_s1` | 0.00 | results/sobol_pooled.csv: ptdf_pct S1 of dc_m_air |
| `pool_ptdf_mair_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dc_m_air |
| `pool_ptdf_tubev_st` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST of dc_tube_v_m_s |
| `pool_ptdf_tubev_s1` | 0.00 | results/sobol_pooled.csv: ptdf_pct S1 of dc_tube_v_m_s |
| `pool_ptdf_tubev_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dc_tube_v_m_s |
| `pool_ptdf_pg_st` | 0.01 | results/sobol_pooled.csv: ptdf_pct ST of pg_mass_frac |
| `pool_ptdf_pg_s1` | 0.01 | results/sobol_pooled.csv: ptdf_pct S1 of pg_mass_frac |
| `pool_ptdf_pg_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of pg_mass_frac |
| `pool_ptdf_curfew_st` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST of curfew_db |
| `pool_ptdf_curfew_s1` | 0.00 | results/sobol_pooled.csv: ptdf_pct S1 of curfew_db |
| `pool_ptdf_curfew_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of curfew_db |
| `pool_ptdf_offset_st` | 0.01 | results/sobol_pooled.csv: ptdf_pct ST of site_offset_k |
| `pool_ptdf_offset_s1` | 0.01 | results/sobol_pooled.csv: ptdf_pct S1 of site_offset_k |
| `pool_ptdf_offset_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of site_offset_k |
| `pool_ptdf_ctrl_st` | 0.01 | results/sobol_pooled.csv: ptdf_pct ST of dT_ctrl_k |
| `pool_ptdf_ctrl_s1` | 0.01 | results/sobol_pooled.csv: ptdf_pct S1 of dT_ctrl_k |
| `pool_ptdf_ctrl_conf` | 0.00 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of dT_ctrl_k |
| `pool_ptdf_hub_st` | 0.93 | results/sobol_pooled.csv: ptdf_pct ST of hub |
| `pool_ptdf_hub_s1` | 0.91 | results/sobol_pooled.csv: ptdf_pct S1 of hub |
| `pool_ptdf_hub_conf` | 0.03 | results/sobol_pooled.csv: ptdf_pct ST 95 % half-width of hub |
| `pool_logaeh_cdu_st` | 0.02 | results/sobol_pooled.csv: log1p_aeh ST of cdu_approach_des_k |
| `pool_logaeh_cdu_s1` | 0.01 | results/sobol_pooled.csv: log1p_aeh S1 of cdu_approach_des_k |
| `pool_logaeh_cdu_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of cdu_approach_des_k |
| `pool_logaeh_dc_st` | 0.08 | results/sobol_pooled.csv: log1p_aeh ST of dc_approach_des_k |
| `pool_logaeh_dc_s1` | 0.06 | results/sobol_pooled.csv: log1p_aeh S1 of dc_approach_des_k |
| `pool_logaeh_dc_conf` | 0.01 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dc_approach_des_k |
| `pool_logaeh_recirc_st` | 0.02 | results/sobol_pooled.csv: log1p_aeh ST of recirc_des_k |
| `pool_logaeh_recirc_s1` | 0.01 | results/sobol_pooled.csv: log1p_aeh S1 of recirc_des_k |
| `pool_logaeh_recirc_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of recirc_des_k |
| `pool_logaeh_dtair_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of dT_air_des_k |
| `pool_logaeh_dtair_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of dT_air_des_k |
| `pool_logaeh_dtair_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dT_air_des_k |
| `pool_logaeh_beta_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of dc_beta_air_frac |
| `pool_logaeh_beta_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of dc_beta_air_frac |
| `pool_logaeh_beta_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dc_beta_air_frac |
| `pool_logaeh_mair_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of dc_m_air |
| `pool_logaeh_mair_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of dc_m_air |
| `pool_logaeh_mair_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dc_m_air |
| `pool_logaeh_tubev_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of dc_tube_v_m_s |
| `pool_logaeh_tubev_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of dc_tube_v_m_s |
| `pool_logaeh_tubev_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dc_tube_v_m_s |
| `pool_logaeh_pg_st` | 0.03 | results/sobol_pooled.csv: log1p_aeh ST of pg_mass_frac |
| `pool_logaeh_pg_s1` | 0.02 | results/sobol_pooled.csv: log1p_aeh S1 of pg_mass_frac |
| `pool_logaeh_pg_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of pg_mass_frac |
| `pool_logaeh_curfew_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of curfew_db |
| `pool_logaeh_curfew_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of curfew_db |
| `pool_logaeh_curfew_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of curfew_db |
| `pool_logaeh_offset_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of site_offset_k |
| `pool_logaeh_offset_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of site_offset_k |
| `pool_logaeh_offset_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of site_offset_k |
| `pool_logaeh_ctrl_st` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST of dT_ctrl_k |
| `pool_logaeh_ctrl_s1` | 0.00 | results/sobol_pooled.csv: log1p_aeh S1 of dT_ctrl_k |
| `pool_logaeh_ctrl_conf` | 0.00 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of dT_ctrl_k |
| `pool_logaeh_hub_st` | 0.88 | results/sobol_pooled.csv: log1p_aeh ST of hub |
| `pool_logaeh_hub_s1` | 0.86 | results/sobol_pooled.csv: log1p_aeh S1 of hub |
| `pool_logaeh_hub_conf` | 0.03 | results/sobol_pooled.csv: log1p_aeh ST 95 % half-width of hub |
| `pool_rankedef_cdu_st` | 0.02 | results/sobol_pooled.csv: rank_e_def ST of cdu_approach_des_k |
| `pool_rankedef_cdu_s1` | 0.02 | results/sobol_pooled.csv: rank_e_def S1 of cdu_approach_des_k |
| `pool_rankedef_cdu_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of cdu_approach_des_k |
| `pool_rankedef_dc_st` | 0.11 | results/sobol_pooled.csv: rank_e_def ST of dc_approach_des_k |
| `pool_rankedef_dc_s1` | 0.09 | results/sobol_pooled.csv: rank_e_def S1 of dc_approach_des_k |
| `pool_rankedef_dc_conf` | 0.01 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dc_approach_des_k |
| `pool_rankedef_recirc_st` | 0.03 | results/sobol_pooled.csv: rank_e_def ST of recirc_des_k |
| `pool_rankedef_recirc_s1` | 0.02 | results/sobol_pooled.csv: rank_e_def S1 of recirc_des_k |
| `pool_rankedef_recirc_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of recirc_des_k |
| `pool_rankedef_dtair_st` | 0.00 | results/sobol_pooled.csv: rank_e_def ST of dT_air_des_k |
| `pool_rankedef_dtair_s1` | 0.00 | results/sobol_pooled.csv: rank_e_def S1 of dT_air_des_k |
| `pool_rankedef_dtair_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dT_air_des_k |
| `pool_rankedef_beta_st` | 0.00 | results/sobol_pooled.csv: rank_e_def ST of dc_beta_air_frac |
| `pool_rankedef_beta_s1` | 0.00 | results/sobol_pooled.csv: rank_e_def S1 of dc_beta_air_frac |
| `pool_rankedef_beta_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dc_beta_air_frac |
| `pool_rankedef_mair_st` | 0.00 | results/sobol_pooled.csv: rank_e_def ST of dc_m_air |
| `pool_rankedef_mair_s1` | 0.00 | results/sobol_pooled.csv: rank_e_def S1 of dc_m_air |
| `pool_rankedef_mair_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dc_m_air |
| `pool_rankedef_tubev_st` | 0.00 | results/sobol_pooled.csv: rank_e_def ST of dc_tube_v_m_s |
| `pool_rankedef_tubev_s1` | 0.00 | results/sobol_pooled.csv: rank_e_def S1 of dc_tube_v_m_s |
| `pool_rankedef_tubev_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dc_tube_v_m_s |
| `pool_rankedef_pg_st` | 0.04 | results/sobol_pooled.csv: rank_e_def ST of pg_mass_frac |
| `pool_rankedef_pg_s1` | 0.03 | results/sobol_pooled.csv: rank_e_def S1 of pg_mass_frac |
| `pool_rankedef_pg_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of pg_mass_frac |
| `pool_rankedef_curfew_st` | 0.00 | results/sobol_pooled.csv: rank_e_def ST of curfew_db |
| `pool_rankedef_curfew_s1` | 0.00 | results/sobol_pooled.csv: rank_e_def S1 of curfew_db |
| `pool_rankedef_curfew_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of curfew_db |
| `pool_rankedef_offset_st` | 0.01 | results/sobol_pooled.csv: rank_e_def ST of site_offset_k |
| `pool_rankedef_offset_s1` | 0.01 | results/sobol_pooled.csv: rank_e_def S1 of site_offset_k |
| `pool_rankedef_offset_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of site_offset_k |
| `pool_rankedef_ctrl_st` | 0.01 | results/sobol_pooled.csv: rank_e_def ST of dT_ctrl_k |
| `pool_rankedef_ctrl_s1` | 0.01 | results/sobol_pooled.csv: rank_e_def S1 of dT_ctrl_k |
| `pool_rankedef_ctrl_conf` | 0.00 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of dT_ctrl_k |
| `pool_rankedef_hub_st` | 0.84 | results/sobol_pooled.csv: rank_e_def ST of hub |
| `pool_rankedef_hub_s1` | 0.80 | results/sobol_pooled.csv: rank_e_def S1 of hub |
| `pool_rankedef_hub_conf` | 0.03 | results/sobol_pooled.csv: rank_e_def ST 95 % half-width of hub |
| `tlim_aeh_cdu_st` | 0.02 | results/sobol_pooled_tlim.csv: aeh_h ST of cdu_approach_des_k |
| `tlim_aeh_cdu_s1` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h S1 of cdu_approach_des_k |
| `tlim_aeh_cdu_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of cdu_approach_des_k |
| `tlim_aeh_dc_st` | 0.11 | results/sobol_pooled_tlim.csv: aeh_h ST of dc_approach_des_k |
| `tlim_aeh_dc_s1` | 0.06 | results/sobol_pooled_tlim.csv: aeh_h S1 of dc_approach_des_k |
| `tlim_aeh_dc_conf` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dc_approach_des_k |
| `tlim_aeh_recirc_st` | 0.03 | results/sobol_pooled_tlim.csv: aeh_h ST of recirc_des_k |
| `tlim_aeh_recirc_s1` | 0.02 | results/sobol_pooled_tlim.csv: aeh_h S1 of recirc_des_k |
| `tlim_aeh_recirc_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of recirc_des_k |
| `tlim_aeh_dtair_st` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST of dT_air_des_k |
| `tlim_aeh_dtair_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of dT_air_des_k |
| `tlim_aeh_dtair_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dT_air_des_k |
| `tlim_aeh_beta_st` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h ST of dc_beta_air_frac |
| `tlim_aeh_beta_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of dc_beta_air_frac |
| `tlim_aeh_beta_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dc_beta_air_frac |
| `tlim_aeh_mair_st` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST of dc_m_air |
| `tlim_aeh_mair_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of dc_m_air |
| `tlim_aeh_mair_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dc_m_air |
| `tlim_aeh_tubev_st` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST of dc_tube_v_m_s |
| `tlim_aeh_tubev_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of dc_tube_v_m_s |
| `tlim_aeh_tubev_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dc_tube_v_m_s |
| `tlim_aeh_pg_st` | 0.04 | results/sobol_pooled_tlim.csv: aeh_h ST of pg_mass_frac |
| `tlim_aeh_pg_s1` | 0.02 | results/sobol_pooled_tlim.csv: aeh_h S1 of pg_mass_frac |
| `tlim_aeh_pg_conf` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of pg_mass_frac |
| `tlim_aeh_curfew_st` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h ST of curfew_db |
| `tlim_aeh_curfew_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of curfew_db |
| `tlim_aeh_curfew_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of curfew_db |
| `tlim_aeh_offset_st` | 0.01 | results/sobol_pooled_tlim.csv: aeh_h ST of site_offset_k |
| `tlim_aeh_offset_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of site_offset_k |
| `tlim_aeh_offset_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of site_offset_k |
| `tlim_aeh_ctrl_st` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST of dT_ctrl_k |
| `tlim_aeh_ctrl_s1` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h S1 of dT_ctrl_k |
| `tlim_aeh_ctrl_conf` | 0.00 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of dT_ctrl_k |
| `tlim_aeh_tlim_st` | 0.24 | results/sobol_pooled_tlim.csv: aeh_h ST of t_lim_c |
| `tlim_aeh_tlim_s1` | 0.12 | results/sobol_pooled_tlim.csv: aeh_h S1 of t_lim_c |
| `tlim_aeh_tlim_conf` | 0.02 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of t_lim_c |
| `tlim_aeh_hub_st` | 0.74 | results/sobol_pooled_tlim.csv: aeh_h ST of hub |
| `tlim_aeh_hub_s1` | 0.56 | results/sobol_pooled_tlim.csv: aeh_h S1 of hub |
| `tlim_aeh_hub_conf` | 0.04 | results/sobol_pooled_tlim.csv: aeh_h ST 95 % half-width of hub |
| `tlim_edef_cdu_st` | 0.01 | results/sobol_pooled_tlim.csv: e_def ST of cdu_approach_des_k |
| `tlim_edef_cdu_s1` | 0.01 | results/sobol_pooled_tlim.csv: e_def S1 of cdu_approach_des_k |
| `tlim_edef_cdu_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of cdu_approach_des_k |
| `tlim_edef_dc_st` | 0.07 | results/sobol_pooled_tlim.csv: e_def ST of dc_approach_des_k |
| `tlim_edef_dc_s1` | 0.03 | results/sobol_pooled_tlim.csv: e_def S1 of dc_approach_des_k |
| `tlim_edef_dc_conf` | 0.01 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dc_approach_des_k |
| `tlim_edef_recirc_st` | 0.02 | results/sobol_pooled_tlim.csv: e_def ST of recirc_des_k |
| `tlim_edef_recirc_s1` | 0.01 | results/sobol_pooled_tlim.csv: e_def S1 of recirc_des_k |
| `tlim_edef_recirc_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of recirc_des_k |
| `tlim_edef_dtair_st` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST of dT_air_des_k |
| `tlim_edef_dtair_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of dT_air_des_k |
| `tlim_edef_dtair_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dT_air_des_k |
| `tlim_edef_beta_st` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST of dc_beta_air_frac |
| `tlim_edef_beta_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of dc_beta_air_frac |
| `tlim_edef_beta_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dc_beta_air_frac |
| `tlim_edef_mair_st` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST of dc_m_air |
| `tlim_edef_mair_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of dc_m_air |
| `tlim_edef_mair_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dc_m_air |
| `tlim_edef_tubev_st` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST of dc_tube_v_m_s |
| `tlim_edef_tubev_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of dc_tube_v_m_s |
| `tlim_edef_tubev_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dc_tube_v_m_s |
| `tlim_edef_pg_st` | 0.03 | results/sobol_pooled_tlim.csv: e_def ST of pg_mass_frac |
| `tlim_edef_pg_s1` | 0.01 | results/sobol_pooled_tlim.csv: e_def S1 of pg_mass_frac |
| `tlim_edef_pg_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of pg_mass_frac |
| `tlim_edef_curfew_st` | 0.01 | results/sobol_pooled_tlim.csv: e_def ST of curfew_db |
| `tlim_edef_curfew_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of curfew_db |
| `tlim_edef_curfew_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of curfew_db |
| `tlim_edef_offset_st` | 0.01 | results/sobol_pooled_tlim.csv: e_def ST of site_offset_k |
| `tlim_edef_offset_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of site_offset_k |
| `tlim_edef_offset_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of site_offset_k |
| `tlim_edef_ctrl_st` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST of dT_ctrl_k |
| `tlim_edef_ctrl_s1` | 0.00 | results/sobol_pooled_tlim.csv: e_def S1 of dT_ctrl_k |
| `tlim_edef_ctrl_conf` | 0.00 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of dT_ctrl_k |
| `tlim_edef_tlim_st` | 0.29 | results/sobol_pooled_tlim.csv: e_def ST of t_lim_c |
| `tlim_edef_tlim_s1` | 0.13 | results/sobol_pooled_tlim.csv: e_def S1 of t_lim_c |
| `tlim_edef_tlim_conf` | 0.02 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of t_lim_c |
| `tlim_edef_hub_st` | 0.79 | results/sobol_pooled_tlim.csv: e_def ST of hub |
| `tlim_edef_hub_s1` | 0.62 | results/sobol_pooled_tlim.csv: e_def S1 of hub |
| `tlim_edef_hub_conf` | 0.05 | results/sobol_pooled_tlim.csv: e_def ST 95 % half-width of hub |
| `tlim_ptdf_cdu_st` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct ST of cdu_approach_des_k |
| `tlim_ptdf_cdu_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of cdu_approach_des_k |
| `tlim_ptdf_cdu_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of cdu_approach_des_k |
| `tlim_ptdf_dc_st` | 0.04 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dc_approach_des_k |
| `tlim_ptdf_dc_s1` | 0.02 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dc_approach_des_k |
| `tlim_ptdf_dc_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dc_approach_des_k |
| `tlim_ptdf_recirc_st` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct ST of recirc_des_k |
| `tlim_ptdf_recirc_s1` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of recirc_des_k |
| `tlim_ptdf_recirc_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of recirc_des_k |
| `tlim_ptdf_dtair_st` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dT_air_des_k |
| `tlim_ptdf_dtair_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dT_air_des_k |
| `tlim_ptdf_dtair_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dT_air_des_k |
| `tlim_ptdf_beta_st` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dc_beta_air_frac |
| `tlim_ptdf_beta_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dc_beta_air_frac |
| `tlim_ptdf_beta_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dc_beta_air_frac |
| `tlim_ptdf_mair_st` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dc_m_air |
| `tlim_ptdf_mair_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dc_m_air |
| `tlim_ptdf_mair_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dc_m_air |
| `tlim_ptdf_tubev_st` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dc_tube_v_m_s |
| `tlim_ptdf_tubev_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dc_tube_v_m_s |
| `tlim_ptdf_tubev_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dc_tube_v_m_s |
| `tlim_ptdf_pg_st` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct ST of pg_mass_frac |
| `tlim_ptdf_pg_s1` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of pg_mass_frac |
| `tlim_ptdf_pg_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of pg_mass_frac |
| `tlim_ptdf_curfew_st` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST of curfew_db |
| `tlim_ptdf_curfew_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of curfew_db |
| `tlim_ptdf_curfew_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of curfew_db |
| `tlim_ptdf_offset_st` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct ST of site_offset_k |
| `tlim_ptdf_offset_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of site_offset_k |
| `tlim_ptdf_offset_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of site_offset_k |
| `tlim_ptdf_ctrl_st` | 0.01 | results/sobol_pooled_tlim.csv: ptdf_pct ST of dT_ctrl_k |
| `tlim_ptdf_ctrl_s1` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of dT_ctrl_k |
| `tlim_ptdf_ctrl_conf` | 0.00 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of dT_ctrl_k |
| `tlim_ptdf_tlim_st` | 0.33 | results/sobol_pooled_tlim.csv: ptdf_pct ST of t_lim_c |
| `tlim_ptdf_tlim_s1` | 0.26 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of t_lim_c |
| `tlim_ptdf_tlim_conf` | 0.02 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of t_lim_c |
| `tlim_ptdf_hub_st` | 0.70 | results/sobol_pooled_tlim.csv: ptdf_pct ST of hub |
| `tlim_ptdf_hub_s1` | 0.61 | results/sobol_pooled_tlim.csv: ptdf_pct S1 of hub |
| `tlim_ptdf_hub_conf` | 0.04 | results/sobol_pooled_tlim.csv: ptdf_pct ST 95 % half-width of hub |
| `jing_n_hubs` | 11 | results/jing/ours.csv: our hubs matched to a Jing site |
| `jing_n_sites` | 13 | results/jing/ours.csv: Jing sites matched |
| `jing_ceilB_min` | 31.1 | results/jing/ours.csv: min ceiling_min_c of B_water, station basis |
| `jing_ceilB_max` | 33.5 | results/jing/ours.csv: max ceiling_min_c of B_water, station basis |
| `jing_thr_41_60` | 34.3 | results/jing/jing.csv: threshold_c at S 41, eps 0.6 (S + 10 - 10/eps) |
| `jing_thr_41_72` | 37.1 | results/jing/jing.csv: threshold_c at S 41, eps 0.72 (S + 10 - 10/eps) |
| `jing_thr_41_85` | 39.2 | results/jing/jing.csv: threshold_c at S 41, eps 0.85 (S + 10 - 10/eps) |
| `jing_phoenix_ours_h` | 2,057 | results/jing/ours.csv: phoenix B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_phoenix_his_h` | 1,761 | results/jing/jing.csv: phoenix jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_phoenix_hisformula_ourweather_h` | 1,704 | results/jing/jing.csv: phoenix hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_saltlake_ours_h` | 472 | results/jing/ours.csv: saltlake B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_saltlake_his_h` | 251 | results/jing/jing.csv: saltlake jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_saltlake_hisformula_ourweather_h` | 238 | results/jing/jing.csv: saltlake hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_cheyenne_ours_h` | 76 | results/jing/ours.csv: cheyenne B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_cheyenne_his_h` | 4 | results/jing/jing.csv: cheyenne jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_cheyenne_hisformula_ourweather_h` | 3 | results/jing/jing.csv: cheyenne hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_johor_ours_h` | 186 | results/jing/ours.csv: johor B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_johor_his_h` | 26 | results/jing/jing.csv: johor jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_johor_hisformula_ourweather_h` | 42 | results/jing/jing.csv: johor hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_frankfurt_ours_h` | 29 | results/jing/ours.csv: frankfurt B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_frankfurt_his_h` | 16 | results/jing/jing.csv: frankfurt jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_frankfurt_hisformula_ourweather_h` | 18 | results/jing/jing.csv: frankfurt hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_tokyo_ours_h` | 66 | results/jing/ours.csv: tokyo B_water station aeh_mean_h_per_yr (2013-2024) |
| `jing_tokyo_his_h` | 9 | results/jing/jing.csv: tokyo jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather) |
| `jing_tokyo_hisformula_ourweather_h` | 31 | results/jing/jing.csv: tokyo hours above the study's threshold on our station-basis weather, S 41, eps 0.60 |
| `jing_ours_clim_s1` | 0.87 | results/jing/variance.csv: ours ptdf station climate_S1 |
| `jing_ours_clim_st` | 0.91 | results/jing/variance.csv: ours ptdf station climate_ST |
| `jing_ours_des_s1` | 0.09 | results/jing/variance.csv: ours ptdf station design_S1 (archetype) |
| `jing_ours_n` | 30 | results/jing/variance.csv: ours ptdf station n_sites |
| `jing_own41_clim_s1` | 0.91 | results/jing/variance.csv: the study's liquid loop at S 41 only, climate_S1 (our calculation) |
| `jing_own41_eps_s1` | 0.07 | results/jing/variance.csv: the study's liquid loop at S 41 only, eps S1 (our calculation) |
| `jing_own_n` | 27 | results/jing/variance.csv: Jing's equal-weight (z) sites |
| `jing_own_n_hubs` | 8 | Jing (2026) data/derived/plant/plant_sites.csv: w_z > 0 and site named 'Hub ...' (data-center hubs) |
| `jing_own_n_zone` | 19 | Jing (2026) data/derived/plant/plant_sites.csv: w_z > 0, climate-zone cities |
| `jing_own_loop_s1` | 0.70 | Jing (2026) data/derived/analysis/loop_design_sobol.csv, group op, base, S35-44: G_S1_loop design |
| `jing_own_clim_s1` | 0.11 | Jing (2026) data/derived/analysis/loop_design_sobol.csv, group op, base, S35-44: G_S1_climate |
| `global_n_cells` | 234,295 | results/global_summary.json: n_cells |
| `g_B_water_share_aeh_eq0` | 31 | results/global_summary.json: B_water_share_aeh_eq0 (% of screened land area) |
| `g_B_water_share_aeh_le5` | 36 | results/global_summary.json: B_water_share_aeh_le5 (% of screened land area) |
| `g_B_water_share_aeh_le44` | 45 | results/global_summary.json: B_water_share_aeh_le44 (% of screened land area) |
| `g_B_water_share_aeh_100_1000` | 30 | results/global_summary.json: B_water_share_aeh_100_1000 (% of screened land area) |
| `g_B_water_share_aeh_gt1000` | 20 | results/global_summary.json: B_water_share_aeh_gt1000 (% of screened land area) |
| `g_B_water_share_ptdf100_anyyear` | 17 | results/global_summary.json: B_water_share_ptdf100_anyyear (% of screened land area) |
| `g_B_water_share_aeh_worst_le5` | 25 | results/global_summary.json: B_water_share_aeh_worst_le5 (% of screened land area) |
| `g_A_water_share_aeh_eq0` | 18 | results/global_summary.json: A_water_share_aeh_eq0 (% of screened land area) |
| `g_A_water_share_aeh_le5` | 22 | results/global_summary.json: A_water_share_aeh_le5 (% of screened land area) |
| `g_A_water_share_aeh_le44` | 31 | results/global_summary.json: A_water_share_aeh_le44 (% of screened land area) |
| `g_A_water_share_aeh_100_1000` | 27 | results/global_summary.json: A_water_share_aeh_100_1000 (% of screened land area) |
| `g_A_water_share_aeh_gt1000` | 38 | results/global_summary.json: A_water_share_aeh_gt1000 (% of screened land area) |
| `g_A_water_share_ptdf100_anyyear` | 17 | results/global_summary.json: A_water_share_ptdf100_anyyear (% of screened land area) |
| `g_A_water_share_aeh_worst_le5` | 13 | results/global_summary.json: A_water_share_aeh_worst_le5 (% of screened land area) |
| `g_C_water_share_aeh_eq0` | 49 | results/global_summary.json: C_water_share_aeh_eq0 (% of screened land area) |
| `g_C_water_share_aeh_le5` | 55 | results/global_summary.json: C_water_share_aeh_le5 (% of screened land area) |
| `g_C_water_share_aeh_le44` | 65 | results/global_summary.json: C_water_share_aeh_le44 (% of screened land area) |
| `g_C_water_share_aeh_100_1000` | 21 | results/global_summary.json: C_water_share_aeh_100_1000 (% of screened land area) |
| `g_C_water_share_aeh_gt1000` | 9 | results/global_summary.json: C_water_share_aeh_gt1000 (% of screened land area) |
| `g_C_water_share_ptdf100_anyyear` | 17 | results/global_summary.json: C_water_share_ptdf100_anyyear (% of screened land area) |
| `g_C_water_share_aeh_worst_le5` | 42 | results/global_summary.json: C_water_share_aeh_worst_le5 (% of screened land area) |
| `g_B_pg35_share_aeh_eq0` | 16 | results/global_summary.json: B_pg35_share_aeh_eq0 (% of screened land area) |
| `g_B_pg35_share_aeh_le5` | 20 | results/global_summary.json: B_pg35_share_aeh_le5 (% of screened land area) |
| `g_B_pg35_share_aeh_le44` | 30 | results/global_summary.json: B_pg35_share_aeh_le44 (% of screened land area) |
| `g_B_pg35_share_aeh_100_1000` | 24 | results/global_summary.json: B_pg35_share_aeh_100_1000 (% of screened land area) |
| `g_B_pg35_share_aeh_gt1000` | 42 | results/global_summary.json: B_pg35_share_aeh_gt1000 (% of screened land area) |
| `g_B_pg35_share_ptdf100_anyyear` | 17 | results/global_summary.json: B_pg35_share_ptdf100_anyyear (% of screened land area) |
| `g_B_pg35_share_aeh_worst_le5` | 12 | results/global_summary.json: B_pg35_share_aeh_worst_le5 (% of screened land area) |
| `gcmp_era5land_n` | 30 | results/global_summary.json: cmp_era5land_n |
| `gcmp_era5land_n_active` | 24 | results/global_summary.json: cmp_era5land_n_active |
| `gcmp_era5land_n_global_lower` | 4 | results/global_summary.json: cmp_era5land_n_global_lower |
| `gcmp_era5land_n_global_higher` | 20 | results/global_summary.json: cmp_era5land_n_global_higher |
| `gcmp_era5land_n_ptdf_lower` | 6 | results/global_summary.json: cmp_era5land_n_ptdf_lower |
| `gcmp_era5land_ratio` | 1.41 | results/global_summary.json: cmp_era5land_ratio_median ((global+1)/(hub+1)) |
| `gcmp_station_n` | 30 | results/global_summary.json: cmp_station_n |
| `gcmp_station_n_active` | 26 | results/global_summary.json: cmp_station_n_active |
| `gcmp_station_n_global_lower` | 20 | results/global_summary.json: cmp_station_n_global_lower |
| `gcmp_station_n_global_higher` | 6 | results/global_summary.json: cmp_station_n_global_higher |
| `gcmp_station_n_ptdf_lower` | 18 | results/global_summary.json: cmp_station_n_ptdf_lower |
| `gcmp_station_ratio` | 0.84 | results/global_summary.json: cmp_station_ratio_median ((global+1)/(hub+1)) |
| `gcmp_dist_med` | 11 | results/global_summary.json: cmp_dist_km_median |
| `gcmp_dist_max` | 23 | results/global_summary.json: cmp_dist_km_max |
| `g_mumbai_global_aeh_med` | 66 | results/global_hub_compare.csv: mumbai global_aeh_med (B water dry, median 2016-2025) |
| `g_mumbai_era5land_aeh_med` | 293 | results/global_hub_compare.csv: mumbai era5land_aeh_med (B water dry, median 2016-2025) |
| `g_mumbai_station_aeh_med` | 346 | results/global_hub_compare.csv: mumbai station_aeh_med (B water dry, median 2016-2025) |
| `g_singapore_global_aeh_med` | 0 | results/global_hub_compare.csv: singapore global_aeh_med (B water dry, median 2016-2025) |
| `g_singapore_era5land_aeh_med` | 0 | results/global_hub_compare.csv: singapore era5land_aeh_med (B water dry, median 2016-2025) |
| `g_singapore_station_aeh_med` | 62 | results/global_hub_compare.csv: singapore station_aeh_med (B water dry, median 2016-2025) |
| `g_johor_global_aeh_med` | 9 | results/global_hub_compare.csv: johor global_aeh_med (B water dry, median 2016-2025) |
| `g_johor_era5land_aeh_med` | 0 | results/global_hub_compare.csv: johor era5land_aeh_med (B water dry, median 2016-2025) |
| `g_johor_station_aeh_med` | 208 | results/global_hub_compare.csv: johor station_aeh_med (B water dry, median 2016-2025) |
| `g_sydney_global_aeh_med` | 87 | results/global_hub_compare.csv: sydney global_aeh_med (B water dry, median 2016-2025) |
| `g_sydney_era5land_aeh_med` | 37 | results/global_hub_compare.csv: sydney era5land_aeh_med (B water dry, median 2016-2025) |
| `g_sydney_station_aeh_med` | 22 | results/global_hub_compare.csv: sydney station_aeh_med (B water dry, median 2016-2025) |
| `g_marseille_global_aeh_med` | 77 | results/global_hub_compare.csv: marseille global_aeh_med (B water dry, median 2016-2025) |
| `g_marseille_era5land_aeh_med` | 4 | results/global_hub_compare.csv: marseille era5land_aeh_med (B water dry, median 2016-2025) |
| `g_marseille_station_aeh_med` | 54 | results/global_hub_compare.csv: marseille station_aeh_med (B water dry, median 2016-2025) |
| `g_phoenix_global_aeh_med` | 1,862 | results/global_hub_compare.csv: phoenix global_aeh_med (B water dry, median 2016-2025) |
| `g_phoenix_era5land_aeh_med` | 1,828 | results/global_hub_compare.csv: phoenix era5land_aeh_med (B water dry, median 2016-2025) |
| `g_phoenix_station_aeh_med` | 2,076 | results/global_hub_compare.csv: phoenix station_aeh_med (B water dry, median 2016-2025) |
| `g_paris_global_aeh_med` | 15 | results/global_hub_compare.csv: paris global_aeh_med (B water dry, median 2016-2025) |
| `g_paris_era5land_aeh_med` | 10 | results/global_hub_compare.csv: paris era5land_aeh_med (B water dry, median 2016-2025) |
| `g_paris_station_aeh_med` | 22 | results/global_hub_compare.csv: paris station_aeh_med (B water dry, median 2016-2025) |
| `g_dubai_global_aeh_med` | 2,522 | results/global_hub_compare.csv: dubai global_aeh_med (B water dry, median 2016-2025) |
| `g_dubai_era5land_aeh_med` | 2,349 | results/global_hub_compare.csv: dubai era5land_aeh_med (B water dry, median 2016-2025) |
| `g_dubai_station_aeh_med` | 3,038 | results/global_hub_compare.csv: dubai station_aeh_med (B water dry, median 2016-2025) |
| `n_raw_hot99_cold` | 30 | results/station_check.csv: hubs with raw_bias_hot99_k < 0 |
| `n_raw_mean_warm` | 3 | results/station_check.csv: hubs with raw_bias_k > 0 (mean bias warm) |
| `raw_yearmax_low` | 1.6 | results/station_check.csv: minus the mean raw_bias_yearmax_k |
| `tail_qm_yearmax_mae2` | 0.85 | results/tail_check_summary.csv: qm100 yearmax_mae_k |
| `tail_qm_yearmax_bias` | −0.5 | results/tail_check_summary.csv: qm100 yearmax_bias_k |
| `tail_qmmax_yearmax_mae2` | 0.83 | results/tail_check_summary.csv: qm_max yearmax_mae_k |
| `tail_qmmax_yearmax_bias` | −0.3 | results/tail_check_summary.csv: qm_max yearmax_bias_k |
| `wb_bias_london_raw` | 0.4 | results/humidity_check.csv: london raw wb_yearmax_bias_k |
| `wb_bias_london_t_and_td` | 1.2 | results/humidity_check.csv: london t_and_td wb_yearmax_bias_k |
| `wb_bias_saltlake_raw` | 0.3 | results/humidity_check.csv: saltlake raw wb_yearmax_bias_k |
| `wb_bias_saltlake_t_and_td` | −0.6 | results/humidity_check.csv: saltlake t_and_td wb_yearmax_bias_k |
| `wb_top3_raw` | cairo, sydney, hyderabad | results/humidity_check.csv: three largest |raw wb_yearmax_bias_k| (check of the text) |
| `n_p90_tie_zero` | 2 | results/hub_summary.csv: hubs with cddh_B_p90_kh == 0 (P90 year is a tie-break) |
| `p90_tiebreak_hubs` | Luleå and Dublin | results/hub_summary.csv: hubs whose P90 year is a tie-break (cddh_B_p90_kh == 0) |
| `london_waterpad2` | 0.33 | results/hub_summary.csv: london water_Bpad_p90_l_per_mwh |
| `marseille_aehB` | 151 | results/hub_summary.csv: marseille aeh_B_p90_h |
| `marseille_aehBobsmax` | 104 | results/hub_summary.csv: marseille aeh_B_obs_max_h |
| `n_iib_all` | 16 | results/hub_summary.csv: final II-B |
| `n_iib_by_basin` | 16 | results/hub_summary.csv: final II-B with iib_by_basin |
| `singapore_obsyears_text` | 2019 to 2024 | results/hub_year_metrics.parquet: singapore observed years |
| `singapore_aeh_obs_sum` | 316 | results/hub_year_metrics.parquet: singapore sum of observed AEH over its observed years |
| `singapore_aeh_st_sum_obsyears` | 378 | results/hub_year_metrics.parquet: singapore sum of station-basis AEH over the observed years |
| `singapore_n_obs_years_higher` | 2 | results/hub_year_metrics.parquet: singapore observed years with more AEH than the station basis |
| `singapore_st_obs_ratio` | 1.2 | results/hub_year_metrics.parquet: singapore station-basis AEH over observed AEH, observed years |
| `marseille_obsyears_text` | 2016 to 2024 | results/hub_year_metrics.parquet: marseille observed years |
| `marseille_aeh_obs_sum` | 521 | results/hub_year_metrics.parquet: marseille sum of observed AEH over its observed years |
| `marseille_aeh_st_sum_obsyears` | 523 | results/hub_year_metrics.parquet: marseille sum of station-basis AEH over the observed years |
| `marseille_n_obs_years_higher` | 6 | results/hub_year_metrics.parquet: marseille observed years with more AEH than the station basis |
| `marseille_st_obs_ratio` | 1.0 | results/hub_year_metrics.parquet: marseille station-basis AEH over observed AEH, observed years |
| `singapore_obs_upyear` | 2020 | results/hub_year_metrics.parquet: singapore year with the largest observed excess over the station basis |
| `singapore_obs_upyear_obs` | 51 | results/hub_year_metrics.parquet: singapore observed AEH in that year |
| `singapore_obs_upyear_st` | 45 | results/hub_year_metrics.parquet: singapore station-basis AEH in that year |
| `amsterdam_obs_p90year` | 2018 | results/hub_year_metrics.parquet: amsterdam obs_p90_year (hub_summary) |
| `amsterdam_aeh_obs_p90` | 10 | results/hub_year_metrics.parquet: amsterdam observed AEH in 2018 |
| `amsterdam_ptdf_obs_p90` | 16 | results/hub_year_metrics.parquet: amsterdam observed PTDF in 2018 |
| `amsterdam_aeh_st_obsp90` | 11 | results/hub_year_metrics.parquet: amsterdam station-basis AEH in the observed P90 year 2018 |
| `amsterdam_ptdf_st_obsp90` | 11 | results/hub_year_metrics.parquet: amsterdam station-basis PTDF in the observed P90 year 2018 |
| `amsterdam_obs_maxyear` | 2019 | results/hub_year_metrics.parquet: amsterdam observed year with the most AEH |
| `dubai_obs_p90year` | 2023 | results/hub_year_metrics.parquet: dubai obs_p90_year |
| `dubai_padobs_maxyear` | 2024 | results/hub_year_metrics.parquet: dubai observed year with the most AEH with the pad |
| `dubai_padobs_years_le7` | 8 | results/hub_year_metrics.parquet: dubai observed years with at most 7 h with the pad |
| `dubai_padobs_n_years` | 9 | results/hub_year_metrics.parquet: dubai observed years |
| `mist_e50_station_aeh_max` | 384 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station, max AEH over all hub-years, at dubai 2024 |
| `mist_e50_station_hubs_nonzero` | 5 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station, hubs with any year AEH > 0 |
| `mist_e50_observed_aeh_max` | 581 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): observed, max AEH over all hub-years, at dubai 2023 |
| `mist_e50_observed_hubs_nonzero` | 6 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): observed, hubs with any year AEH > 0 |
| `mist_e50_p90_hubs_nonzero` | 3 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station basis, hubs with AEH > 0 in the P90 year |
| `mist_e50_dubai_water` | 258 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): dubai water, P90 year, station basis |
| `mist_e50_dubai_aeh` | 185 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): dubai AEH, P90 year, station basis |
| `mist_e50_phoenix_water` | 223 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): phoenix water, P90 year, station basis |
| `mist_e50_phoenix_aeh` | 108 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): phoenix AEH, P90 year, station basis |
| `mist_e50_riyadh_water` | 330 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): riyadh water, P90 year, station basis |
| `mist_e50_riyadh_aeh` | 33 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): riyadh AEH, P90 year, station basis |
| `mist_e70_station_aeh_max` | 14 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): station, max AEH over all hub-years, at dubai 2024 |
| `mist_e70_station_hubs_nonzero` | 1 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): station, hubs with any year AEH > 0 |
| `mist_e70_observed_aeh_max` | 71 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): observed, max AEH over all hub-years, at dubai 2024 |
| `mist_e70_observed_hubs_nonzero` | 1 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): observed, hubs with any year AEH > 0 |
| `mist_e70_p90_hubs_nonzero` | 0 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): station basis, hubs with AEH > 0 in the P90 year |
| `mist_e70_dubai_water` | 260 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): dubai water, P90 year, station basis |
| `mist_e70_dubai_aeh` | 0 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): dubai AEH, P90 year, station basis |
| `mist_e70_phoenix_water` | 225 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): phoenix water, P90 year, station basis |
| `mist_e70_phoenix_aeh` | 0 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): phoenix AEH, P90 year, station basis |
| `mist_e70_riyadh_water` | 331 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): riyadh water, P90 year, station basis |
| `mist_e70_riyadh_aeh` | 0 | results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on): riyadh AEH, P90 year, station basis |
| `mist_e80_station_aeh_max` | 2 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station, max AEH over all hub-years, at dubai 2024 |
| `mist_e80_station_hubs_nonzero` | 1 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station, hubs with any year AEH > 0 |
| `mist_e80_observed_aeh_max` | 11 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): observed, max AEH over all hub-years, at dubai 2024 |
| `mist_e80_observed_hubs_nonzero` | 1 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): observed, hubs with any year AEH > 0 |
| `mist_e80_p90_hubs_nonzero` | 0 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): station basis, hubs with AEH > 0 in the P90 year |
| `mist_e80_dubai_water` | 260 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): dubai water, P90 year, station basis |
| `mist_e80_dubai_aeh` | 0 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): dubai AEH, P90 year, station basis |
| `mist_e80_phoenix_water` | 225 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): phoenix water, P90 year, station basis |
| `mist_e80_phoenix_aeh` | 0 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): phoenix AEH, P90 year, station basis |
| `mist_e80_riyadh_water` | 331 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): riyadh water, P90 year, station basis |
| `mist_e80_riyadh_aeh` | 0 | results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on): riyadh AEH, P90 year, station basis |
| `peak_ob_minus_st_median1` | 1.7 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years: median over all hubs with a deficit, points |
| `peak_ob_minus_st_median_higher` | 6.4 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years: median over the hubs where observed is higher, points |
| `n_peak_ob_lower` | 5 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years: hubs where the observed PTDF is lower by more than 0.5 point |
| `n_peak_ob_same` | 7 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years: hubs where the two differ by 0.5 point or less |
| `n_peak_both100` | 4 | results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years: hubs where both peaks are 100 % (printed as 100) |
| `st_aeh_cdu_min` | 0.09 | results/sobol_per_hub.csv: min over the four hubs of ST(AEH) of cdu_approach_des_k |
| `st_aeh_cdu_max4` | 0.13 | results/sobol_per_hub.csv: max over the four hubs of ST(AEH) of cdu_approach_des_k |
| `st_aeh_cdu_range` | 0.09 to 0.13 | results/sobol_per_hub.csv: range over the four hubs of ST(AEH) of cdu_approach_des_k |
| `st_aeh_recirc_min` | 0.14 | results/sobol_per_hub.csv: min over the four hubs of ST(AEH) of recirc_des_k |
| `st_aeh_recirc_max4` | 0.15 | results/sobol_per_hub.csv: max over the four hubs of ST(AEH) of recirc_des_k |
| `st_aeh_recirc_range` | 0.14 to 0.15 | results/sobol_per_hub.csv: range over the four hubs of ST(AEH) of recirc_des_k |
| `jing_own_loop_s1_z` | 0.59 | Jing (2026) data/derived/analysis/loop_design_sobol.csv, group z, base, S35-44: G_S1_loop design |
| `jing_own_clim_s1_z` | 0.23 | Jing (2026) data/derived/analysis/loop_design_sobol.csv, group z, base, S35-44: G_S1_climate |
| `jing_own_all_clim_s1` | 0.60 | results/jing/variance.csv: the study's liquid loop, all S, climate_S1 (our calculation) |
| `ev_ashburn_fmin1` | 59.7 | figures/out/fig4_heat_events_data.csv: ashburn min f_pct |
| `ev_ashburn_short_span` | 11:00 and 21:00 | figures/out/fig4_heat_events_data.csv: ashburn, local hours with f_pct < 100 (start of the first, end of the last) |
| `ev_paris_curfew_span` | 22:00 and 03:00 | figures/out/fig4_heat_events_data.csv: paris local hours added by the 10 dB cut |
| `ev_dubai_twbmax_after_h` | 3 | figures/out/fig4_heat_events_data.csv: dubai hours from the hottest hour to the first hour within 0.01 degC of the max wet bulb |
| `ev_dubai_twbmax_tair` | 39.1 | figures/out/fig4_heat_events_data.csv: dubai air temperature at that hour |
| `ev_dubai_twbmax_other_date` | 9 August | figures/out/fig4_heat_events_data.csv: dubai another day with the same max wet bulb (local) |
| `ev_dubai_pad_out_above` | 0 | figures/out/fig4_heat_events_data.csv: dubai hours with air leaving a 0.85 pad above the dry ceiling |
| `ev_phoenix_tie_years` | 2017 and 2023 | results/hub_year_metrics.parquet: phoenix observed years at the maximum dry bulb |
| `tie_n_p90_diff` | 28 | results/hub_summary_tie_cooler.csv: hubs whose P90 year differs with the cooler tie rule |
| `tie_n_class_diff` | 0 | results/hub_summary_tie_cooler.csv: hubs whose final class differs with the cooler tie rule |
| `tie_station_class_text` | Amsterdam | results/hub_summary_tie_cooler.csv: hubs whose station-basis class of B differs with the cooler tie rule |
| `tie_n_station_class_diff` | 1 | results/hub_summary_tie_cooler.csv: hubs whose station-basis class of B differs |
| `tie_n_classC_diff` | 5 | results/hub_summary_tie_cooler.csv: hubs whose class with archetype C differs |
| `tie_n_classC_I_cooler` | 13 | results/hub_summary_tie_cooler.csv: hubs of class I with archetype C (station basis) |
| `tie_aeh_maxabs_diff` | 127 | results/hub_summary_tie_cooler.csv: largest change of aeh_B_p90_h at one hub |
| `tie_aeh_maxabs_hub` | Dallas-Fort Worth | results/hub_summary_tie_cooler.csv: that hub |
| `tie_class_diff_text` | at no hub | results/hub_summary_tie_cooler.csv: hubs whose final class differs with the cooler tie rule, in words |
| `tie_aeh_median_cooler` | 103 | results/hub_summary_tie_cooler.csv: median over hubs of aeh_B_p90_h with the cooler tie rule |
| `n_p90_lt_med` | 0 | results/hub_summary.csv: hubs with aeh_B_p90_h < aeh_B_median_h |
| `p90_lt_med_hubs` | none | results/hub_summary.csv: those hubs |
| `n_ptdf100_p90` | 3 | results/hub_summary.csv: hubs with ptdf_B_p90_pct = 100 (air >= 44.5 degC in the P90 year) |
| `ptdf100_p90_hubs` | Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_summary.csv: those hubs |
| `obs_p90_warmest_hubs` | Querétaro, Singapore and Sydney | results/hub_year_metrics.parquet (observed, B_water, dry) and hub_summary.csv obs_p90_year: hubs whose observed P90 year is the year of their largest CDDH (six observed years or fewer) |
| `n_t45_p90` | 3 | results/hub_year_metrics.parquet: hubs whose site air reaches 45 degC in the P90 year |
| `t45_p90_hubs` | Phoenix, Riyadh and Dubai / Abu Dhabi | results/hub_year_metrics.parquet: those hubs |
| `cairo_tmax_p90` | 44.0 | results/hub_year_metrics.parquet: cairo t_site_max_c in the P90 year |
| `cairo_ptdf_p90` | 96 | results/hub_summary.csv: cairo ptdf_B_p90_pct |
| `ev_paris_tie_years` | 2019 | results/hub_year_metrics.parquet: paris observed years at the maximum dry bulb |
| `ev_ashburn_tie_years` | 2024 | results/hub_year_metrics.parquet: ashburn observed years at the maximum dry bulb |
| `ev_dubai_tie_years` | 2016 | results/hub_year_metrics.parquet: dubai observed years at the maximum dry bulb |
| `ev_tie_text` | Phoenix (2017 and 2023) | results/hub_year_metrics.parquet: event hubs whose maximum was reached in more than one year |
| `mist_e50_p90_list` | Dubai 185, Phoenix 108, Riyadh 33 | results/hub_year_metrics_B_ro_misting_e50_*.parquet: hubs short in the P90 year at eps 0.5, hours |
| `mist_e50_p90_n_gt5` | 3 | same: hubs above 5 h |
| `n_R_station_class_changed` | 0 | results/hub_summary.csv: class_R != class_B (station basis) |
| `R_station_class_changed` |  | results/hub_summary.csv: those hubs |
| `wb_grow_tol` | 0.05 | claims.py: tolerance of wb_n_grow, degC (a growth of the error must exceed it) |
| `wb_n_grow` | 9 | results/humidity_check.csv: hubs where |t_and_td| > |raw| + 0.05 (yearly max wet bulb) |
| `wb_n_hubs` | 30 | results/humidity_check.csv: hubs checked |
| `wb_bias_sydney_t_only` | −2.5 | results/humidity_check.csv: sydney t_only |
| `g_n_higher_station` | 6 | results/global_hub_compare.csv: hubs with global_aeh_med > station_aeh_med |
| `g_higher_station_hubs` | Ashburn, Marseille, Milan, Querétaro, São Paulo and Sydney | results/global_hub_compare.csv: those hubs |
| `g_higher_raw_too_hubs` | Querétaro | results/global_hub_compare.csv: of those, hubs where raw ERA5-Land is at or above the screen (the station correction makes the gap) |
| `g_higher_cell_hubs` | Ashburn | results/global_hub_compare.csv: hubs (coastal pair left out) where raw ERA5-Land is within 1 h of the station basis and the screen is more than 5 h above it |
| `g_queretaro_global_aeh_med` | 109 | results/global_hub_compare.csv: queretaro global_aeh_med |
| `g_queretaro_station_aeh_med` | 73 | results/global_hub_compare.csv: queretaro station_aeh_med |
| `g_ashburn_global_aeh_med` | 85 | results/global_hub_compare.csv: ashburn global_aeh_med |
| `g_ashburn_station_aeh_med` | 71 | results/global_hub_compare.csv: ashburn station_aeh_med |
| `g_saopaulo_global_aeh_med` | 21 | results/global_hub_compare.csv: saopaulo global_aeh_med |
| `g_saopaulo_station_aeh_med` | 14 | results/global_hub_compare.csv: saopaulo station_aeh_med |
| `g_milan_global_aeh_med` | 39 | results/global_hub_compare.csv: milan global_aeh_med |
| `g_milan_station_aeh_med` | 38 | results/global_hub_compare.csv: milan station_aeh_med |
| `g_queretaro_era5land_aeh_med_x` | 124 | results/global_hub_compare.csv: queretaro era5land_aeh_med |
| `g_ashburn_era5land_aeh_med_x` | 72 | results/global_hub_compare.csv: ashburn era5land_aeh_med |
| `g_saopaulo_era5land_aeh_med_x` | 6 | results/global_hub_compare.csv: saopaulo era5land_aeh_med |
| `g_milan_era5land_aeh_med_x` | 20 | results/global_hub_compare.csv: milan era5land_aeh_med |
| `jing_n_pairs` | 13 | results/jing/matches.csv and ours.csv; station distances from isd-history.csv: matched pairs |
| `jing_n_same_station` | 8 | results/jing/matches.csv and ours.csv; station distances from isd-history.csv: pairs whose weather station is ours |
| `jing_other_sta_km_min` | 16 | results/jing/matches.csv and ours.csv; station distances from isd-history.csv: other pairs, min distance between Jing's station and ours, km |
| `jing_other_sta_km_max` | 34 | results/jing/matches.csv and ours.csv; station distances from isd-history.csv: other pairs, max distance between the stations, km |
| `jing_n_z_shared` | 6 | results/jing/matches.csv and ours.csv; station distances from isd-history.csv: pairs whose Jing site is one of Jing's equal-weight (z) sites |
| `jing_gapfrac_frankfurt` | 15 | results/jing/jing.csv and ours.csv: frankfurt, share of the gap explained by our weather, % |
| `jing_gapfrac_tokyo` | 39 | results/jing/jing.csv and ours.csv: tokyo, share of the gap explained by our weather, % |
| `jing_n_gapfrac_lt20` | 8 | same: hubs where our weather explains less than 20 % of the gap |
| `jing_n_gap_hubs` | 11 | same: hubs compared |
| `phoenix_pad_aeh_max_any` | 0 | results/hub_year_metrics.parquet and the realistic-pad parquet: phoenix B with a pad, largest yearly AEH over all years and bases |
| `dublin_catdc_aeh_max` | 4 | results/hub_year_metrics.parquet: dublin B_catalog_dc dry, largest yearly AEH, station and observed bases |
| `dublin_catdc_aeh_year` | 2022 | results/hub_year_metrics.parquet: dublin B_catalog_dc dry, year of that largest AEH |
| `curfew10_ratio_mumbai` | 2.1 | results/hub_year_metrics.parquet (station basis, P90 year, dry, hubs with B_water >= 50 h): mumbai AEH(B_curfew10) / AEH(B_water) |
| `curfew10_ratio_singapore` | 4.5 | results/hub_year_metrics.parquet (station basis, P90 year, dry, hubs with B_water >= 50 h): singapore AEH(B_curfew10) / AEH(B_water) |
| `curfew10_ratio_dubai` | 1.3 | results/hub_year_metrics.parquet (station basis, P90 year, dry, hubs with B_water >= 50 h): dubai AEH(B_curfew10) / AEH(B_water) |
| `curfew5_ratio_max` | 1.2 | results/hub_year_metrics.parquet (station basis, P90 year, dry, hubs with B_water >= 50 h): largest AEH(B_curfew5) / AEH(B_water) |
| `curfew5_ratio_max_hub` | Dallas-Fort Worth | results/hub_year_metrics.parquet (station basis, P90 year, dry, hubs with B_water >= 50 h): hub of that largest ratio |
| `curfew10_ratio_singapore_obs_min` | 4 | results/hub_year_metrics.parquet: singapore observed basis, smallest yearly AEH(B_curfew10)/AEH(B_water) |
| `curfew10_ratio_singapore_obs_max` | 9 | results/hub_year_metrics.parquet: singapore observed basis, largest yearly ratio |
| `tie_n_classC_into_I` | 4 | results/hub_summary_tie_cooler.csv: hubs that move into class I with C and the cooler tie rule |
| `tie_classC_out_of_I` | Johannesburg | same: hubs that leave class I with C |
| `tie_n_classC_out_of_I` | 1 | same: number of hubs that leave class I with C |
| `n_no_obs_check` | 2 | results/hub_summary.csv: hubs with no observed check (class_B_observed_check empty) |
| `no_obs_check_hubs` | Johannesburg and Hyderabad | same: their names |
| `johannesburg_aehB_p90` | 135 | results/hub_summary.csv: johannesburg aeh_B_p90_h |
| `jing_phoenix_his_h_72` | 1,067 | results/jing/jing.csv: phoenix, S 41, eps 0.72, jing_hours_per_yr_proxy |
| `jing_own_n_op` | 69 | Jing (2026) data/derived/plant/plant_sites.csv: operating sites (w_op > 0) |
| `jing_singapore_hub_km` | 32 | results/jing/matches.csv: singapore to Hub Singapore, km |
| `jing_tokyo_hub_km` | 44 | results/jing/matches.csv: tokyo to Hub Tokyo, km |
| `ceiling_B_0_1d` | 33.5 | model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure, z = 0 m (one decimal) |
| `final_I_hubs` | Luleå and Dublin | results/hub_summary.csv: hubs of final class I |
| `singapore_class_obs` | II-A | results/hub_summary.csv: singapore class_B_observed_check |
| `singapore_aeh_obs_min` | 19 | results/hub_year_metrics.parquet: singapore B_water dry, observed basis, smallest yearly AEH |
| `phoenix_aeh_min_any` | 1,534 | results/hub_year_metrics.parquet: phoenix B_water dry, smallest yearly AEH over all years and bases |
| `chp_long_obs_text` | Riyadh (136 days), Dubai / Abu Dhabi (133), Phoenix (111) and Dallas-Fort Worth (21) | results/hub_year_metrics.parquet: B_water dry, observed basis, hubs whose longest CHP run exceeds 20 days |
| `hyderabad_chp_station` | 41 | results/hub_year_metrics.parquet: hyderabad B_water dry, station basis, longest CHP run, days |
| `hyderabad_pad_hours_station` | 0 | results/humidity_check.csv (variant t_and_td, test years): hyderabad, station hours a year when the air leaving a pad of 0.85 exceeds the fixed index of 32.8 degC (humidity_check.PAD_CEIL), test years 2021-2024 |
| `hyderabad_wbmax_station` | 28.0 | results/humidity_check.csv (variant t_and_td, test years): hyderabad, largest wet bulb of the station, degC |
| `dubai_wbmax_station` | 32.5 | results/humidity_check.csv (variant t_and_td, test years): dubai, largest wet bulb of the station, degC |
| `hyderabad_station_cov_pct` | 73 | data/processed/isd/hyderabad.parquet: share of hours 2016-2024, % (full precision, _cov_full) |
| `pad_ptdf_max_all` | 4.8 | results/hub_year_metrics.parquet: B_wetted_pad ad, largest yearly peak deficit over all hubs, years and bases, % |
| `pad_ptdf_max_station` | 2.1 | results/hub_year_metrics.parquet: B_wetted_pad ad, largest yearly peak deficit, station basis, % |
| `n_pad_p90_zero` | 30 | results/hub_year_metrics.parquet: hubs where B with a wetted pad has no hour above the ceiling in the P90 year (station basis) |
| `n_basin_stressed` | 16 | results/hub_summary.csv: hubs whose river basin is under high water stress (iib_by_basin) |
| `n_basin_stressed_IIB` | 16 | results/hub_summary.csv: of those, final class II-B |
| `ceiling_C_0_1d` | 36.5 | = ceiling_C_0, one decimal |
| `dc_approach_B` | 6 | configs/canonical_defaults.yaml: archetypes.B_baseline.dc_approach_des_k, °C |
| `dc_approach_catalog` | 10 | run_hubs.py: case B_catalog_dc, dc_approach_des_k, °C |
| `n_res_stations` | 30 | data/processed/isd/*.parquet (2016-2024), validation.reporting_resolution of the dry bulb: stations |
| `n_res_C` | 14 | data/processed/isd/*.parquet (2016-2024), validation.reporting_resolution of the dry bulb: stations with whole-degC reports, all or most (step 1 degC) |
| `n_res_F` | 6 | data/processed/isd/*.parquet (2016-2024), validation.reporting_resolution of the dry bulb: stations reporting whole degF (step 5/9 degC) |
| `n_res_none` | 10 | data/processed/isd/*.parquet (2016-2024), validation.reporting_resolution of the dry bulb: stations reporting in tenths or finer |
| `obsspread_dubai_aeh_B_measured` | 3,100 | results/obs_spread_check.csv: dubai, aeh_B, observed P90 year, measured |
| `obsspread_dubai_aeh_B_spread` | 3,114 | results/obs_spread_check.csv: dubai, aeh_B, observed P90 year, spread |
| `obsspread_dubai_aeh_Bpad_measured` | 1 | results/obs_spread_check.csv: dubai, aeh_Bpad, observed P90 year, measured |
| `obsspread_dubai_aeh_Bpad_spread` | 1 | results/obs_spread_check.csv: dubai, aeh_Bpad, observed P90 year, spread |
| `obsspread_singapore_aeh_B_measured` | 100 | results/obs_spread_check.csv: singapore, aeh_B, observed P90 year, measured |
| `obsspread_singapore_aeh_B_spread` | 108 | results/obs_spread_check.csv: singapore, aeh_B, observed P90 year, spread |
| `obsspread_singapore_aeh_Bpad_measured` | 0 | results/obs_spread_check.csv: singapore, aeh_Bpad, observed P90 year, measured |
| `obsspread_singapore_aeh_Bpad_spread` | 0 | results/obs_spread_check.csv: singapore, aeh_Bpad, observed P90 year, spread |
| `n_obsres_C` | 13 | results/obs_spread_check.csv: stations of the observed basis with whole-degC reports |
| `n_obsres_F` | 6 | results/obs_spread_check.csv: stations of the observed basis reporting whole degF |
| `dubai_ptdfpadobs_p90` | 4.5 | results/obs_spread_check.csv: dubai, pad, observed P90 year, peak deficit, % |
| `obsspread_dubai_ptdf_Bpad_spread` | 3.2 | results/obs_spread_check.csv: dubai, pad, observed P90 year, spread, peak deficit, % |
| `dubai_ptdfpadobs_max_measured` | 4.8 | results/obs_spread_check.csv: dubai, pad, largest observed peak deficit, % |
| `obsspread_dubai_aeh_Bpad_spread_max` | 15 | results/obs_spread_check.csv: dubai, pad, worst observed year, spread |
| `obsspread_dubai_ptdf_Bpad_spread_max` | 5.0 | results/obs_spread_check.csv: dubai, pad, worst observed year, spread, peak deficit, % |
| `obsspread_aehB_maxabs` | 81 | results/obs_spread_check.csv: largest |spread - measured| hours of B in the observed P90 year, at riyadh |
| `obsspread_aehB_maxabs_hub` | Riyadh | results/obs_spread_check.csv: its hub |
| `fut_n_hubs` | 30 | results/futures_summary.csv: hubs |
| `fut_n_models` | 5 | results/futures_summary.csv: models per hub and scenario (minimum) |
| `fut_guarded_days_max` | 211 | results/futures_by_model.csv: largest number of days moved as a whole (shifted range below 0.5 °C) |
| `fut_guarded_days_max_hub` | Luleå | same: its hub |
| `fut245_n_combos` | 150 | results/futures_by_model.csv: ssp245, hub-model pairs |
| `fut245_n_fall` | 0 | results/futures_by_model.csv: ssp245, hub-model pairs whose hours in today's P90 year fall |
| `fut245_n_rise` | 137 | results/futures_by_model.csv: ssp245, hub-model pairs whose hours in today's P90 year rise |
| `fut245_n_repick_diff` | 63 | results/futures_by_model.csv: ssp245, hub-model pairs whose own P90 year differs from today's |
| `fut245_medyears_median_hubs` | 93 | results/futures_summary.csv: ssp245, median over hubs of the ensemble-median of the median yearly hours |
| `fut_medyears_median_hubs_now` | 30 | results/futures_summary.csv: median over hubs of today's median yearly hours |
| `fut245_shift_med` | 1.0 | results/futures_summary.csv: ssp245, median over hubs of the ensemble-median mean shift of the hourly air temperature, °C |
| `fut245_shift_min` | 0.2 | results/futures_summary.csv: ssp245, smallest hub (ensemble median), °C |
| `fut245_shift_max` | 1.7 | results/futures_summary.csv: ssp245, largest hub (ensemble median), °C |
| `fut245_dhurs_jul_med` | −0.6 | results/futures_summary.csv: ssp245, median over hubs of the July change of relative humidity, points |
| `fut245_n_zero_now` | 2 | results/futures_summary.csv: hubs with no hour above the ceiling of B in the P90 year now |
| `fut245_n_zero_fut` | 2 | results/futures_summary.csv: ssp245, hubs with an ensemble-median of zero hours |
| `fut245_n_le5_now` | 3 | results/futures_summary.csv: hubs at 5 h or fewer now |
| `fut245_n_le5_fut` | 2 | results/futures_summary.csv: ssp245, hubs at 5 h or fewer (ensemble median) |
| `fut245_n_le5_fut_allmodels` | 2 | results/futures_summary.csv: ssp245, hubs at 5 h or fewer in all five models |
| `fut245_ratio_med50` | 1.6 | results/futures_summary.csv: ssp245, median ratio future/now over hubs with at least 50 h now |
| `fut245_n_hubs50` | 23 | results/futures_summary.csv: hubs with at least 50 h now |
| `fut245_aeh_median_hubs` | 212 | results/futures_summary.csv: ssp245, median over hubs of the ensemble-median hours |
| `fut_aeh_median_hubs_now` | 112 | results/futures_summary.csv: median over hubs of today's P90 hours |
| `fut245_paris_aeh_now` | 53 | results/futures_summary.csv: paris, B dry, P90 hours now |
| `fut245_paris_aeh_med` | 98 | results/futures_summary.csv: paris, ssp245, ensemble median |
| `fut245_paris_aeh_min` | 74 | results/futures_summary.csv: paris, ssp245, lowest model |
| `fut245_paris_aeh_max` | 116 | results/futures_summary.csv: paris, ssp245, highest model |
| `fut245_madrid_aeh_now` | 437 | results/futures_summary.csv: madrid, B dry, P90 hours now |
| `fut245_madrid_aeh_med` | 599 | results/futures_summary.csv: madrid, ssp245, ensemble median |
| `fut245_madrid_aeh_min` | 587 | results/futures_summary.csv: madrid, ssp245, lowest model |
| `fut245_madrid_aeh_max` | 691 | results/futures_summary.csv: madrid, ssp245, highest model |
| `fut245_frankfurt_aeh_now` | 74 | results/futures_summary.csv: frankfurt, B dry, P90 hours now |
| `fut245_frankfurt_aeh_med` | 109 | results/futures_summary.csv: frankfurt, ssp245, ensemble median |
| `fut245_frankfurt_aeh_min` | 83 | results/futures_summary.csv: frankfurt, ssp245, lowest model |
| `fut245_frankfurt_aeh_max` | 171 | results/futures_summary.csv: frankfurt, ssp245, highest model |
| `fut245_london_aeh_now` | 8 | results/futures_summary.csv: london, B dry, P90 hours now |
| `fut245_london_aeh_med` | 13 | results/futures_summary.csv: london, ssp245, ensemble median |
| `fut245_london_aeh_min` | 8 | results/futures_summary.csv: london, ssp245, lowest model |
| `fut245_london_aeh_max` | 21 | results/futures_summary.csv: london, ssp245, highest model |
| `fut245_phoenix_aeh_now` | 2,197 | results/futures_summary.csv: phoenix, B dry, P90 hours now |
| `fut245_phoenix_aeh_med` | 2,540 | results/futures_summary.csv: phoenix, ssp245, ensemble median |
| `fut245_phoenix_aeh_min` | 2,341 | results/futures_summary.csv: phoenix, ssp245, lowest model |
| `fut245_phoenix_aeh_max` | 2,712 | results/futures_summary.csv: phoenix, ssp245, highest model |
| `fut245_dubai_aeh_now` | 2,938 | results/futures_summary.csv: dubai, B dry, P90 hours now |
| `fut245_dubai_aeh_med` | 3,447 | results/futures_summary.csv: dubai, ssp245, ensemble median |
| `fut245_dubai_aeh_min` | 3,275 | results/futures_summary.csv: dubai, ssp245, lowest model |
| `fut245_dubai_aeh_max` | 3,658 | results/futures_summary.csv: dubai, ssp245, highest model |
| `fut245_singapore_aeh_now` | 102 | results/futures_summary.csv: singapore, B dry, P90 hours now |
| `fut245_singapore_aeh_med` | 318 | results/futures_summary.csv: singapore, ssp245, ensemble median |
| `fut245_singapore_aeh_min` | 159 | results/futures_summary.csv: singapore, ssp245, lowest model |
| `fut245_singapore_aeh_max` | 561 | results/futures_summary.csv: singapore, ssp245, highest model |
| `fut245_lulea_aeh_now` | 0 | results/futures_summary.csv: lulea, B dry, P90 hours now |
| `fut245_lulea_aeh_med` | 0 | results/futures_summary.csv: lulea, ssp245, ensemble median |
| `fut245_lulea_aeh_min` | 0 | results/futures_summary.csv: lulea, ssp245, lowest model |
| `fut245_lulea_aeh_max` | 0 | results/futures_summary.csv: lulea, ssp245, highest model |
| `fut245_n_spread` | 28 | results/futures_by_model.csv: ssp245, hubs whose five models differ |
| `fut245_n_top_ukesm` | 25 | results/futures_by_model.csv: ssp245, of those, hubs where UKESM1-0-LL gives the most hours (ties included) |
| `fut245_pad_n_short` | 0 | results/futures_summary.csv: ssp245, hubs where the pad falls short in the P90 year (ensemble median) |
| `fut245_pad_n_short_any` | 1 | results/futures_summary.csv: ssp245, hubs where the pad falls short in at least one model |
| `fut245_pad_aeh_max` | 23 | results/futures_summary.csv: ssp245, largest pad hours over hubs and models, at dubai |
| `fut245_pad_aeh_max_hub` | Dubai | results/futures_summary.csv |
| `fut245_padkeep_n_short` | 0 | results/futures_summary.csv: ssp245, hubs where the pad falls short in the P90 year (ensemble median) |
| `fut245_padkeep_n_short_any` | 1 | results/futures_summary.csv: ssp245, hubs where the pad falls short in at least one model |
| `fut245_padkeep_aeh_max` | 24 | results/futures_summary.csv: ssp245, largest pad hours over hubs and models, at dubai |
| `fut245_padkeep_aeh_max_hub` | Dubai | results/futures_summary.csv |
| `fut245_n_same` | 13 | results/futures_by_model.csv: ssp245, hub-model pairs whose hours do not change |
| `fut245_repick_median_hubs` | 227 | results/futures_summary.csv: ssp245, median over hubs of the ensemble-median hours when each series picks its own P90 year |
| `fut245_repick_maxabs` | 415 | results/futures_by_model.csv: ssp245, largest |re-picked - fixed-year| hours over hub-model pairs |
| `fut245_repick_maxabs_hub` | Hyderabad | same: its hub |
| `fut245_shift_min_hub` | Dublin | results/futures_summary.csv: ssp245, hub with the smallest shift |
| `fut245_shift_max_hub` | Ashburn | results/futures_summary.csv: ssp245, hub with the largest shift |
| `fut245_le5_leave` | Amsterdam | results/futures_summary.csv: ssp245, hubs at 5 h or fewer now but not in the ensemble median |
| `fut245_pad_aeh_max_anyyear` | 135 | results/futures_year_metrics.parquet: ssp245, B_wetted_pad, largest yearly AEH over hubs, models and the 26 years |
| `fut245_pad_ptdf_max_anyyear` | 16.2 | same: ssp245, B_wetted_pad, largest yearly peak deficit, % |
| `fut245_pad_chp_max_anyyear` | 1 | same: ssp245, B_wetted_pad, longest CHP run, days |
| `fut245_pad_hubs_anyyear` | Dubai / Abu Dhabi | same: ssp245, B_wetted_pad, hubs with any hour above the ceiling in any year |
| `fut245_padkeep_aeh_max_anyyear` | 143 | results/futures_year_metrics.parquet: ssp245, B_wetted_pad_rh_keep, largest yearly AEH over hubs, models and the 26 years |
| `fut245_padkeep_ptdf_max_anyyear` | 16.3 | same: ssp245, B_wetted_pad_rh_keep, largest yearly peak deficit, % |
| `fut245_padkeep_chp_max_anyyear` | 1 | same: ssp245, B_wetted_pad_rh_keep, longest CHP run, days |
| `fut245_padkeep_hubs_anyyear` | Dubai / Abu Dhabi | same: ssp245, B_wetted_pad_rh_keep, hubs with any hour above the ceiling in any year |
| `fut245_ratio_max_hub` | Singapore | results/futures_summary.csv: ssp245, hub with the largest ensemble-median ratio among hubs with >= 50 h now |
| `fut245_ratio_max` | 3.1 | results/futures_summary.csv: ssp245, that ratio |
| `fut245_ratio_max_now` | 102 | results/futures_summary.csv: singapore, P90 hours now |
| `fut245_ratio_max_med` | 318 | results/futures_summary.csv: singapore, ssp245, ensemble median |
| `fut245_ratio_2nd_hub` | Milan | results/futures_summary.csv: ssp245, hub with the second largest ensemble-median ratio among hubs with >= 50 h now |
| `fut245_ratio_2nd` | 2.3 | results/futures_summary.csv: ssp245, that ratio |
| `fut245_ratio_2nd_now` | 89 | results/futures_summary.csv: milan, P90 hours now |
| `fut245_ratio_2nd_med` | 201 | results/futures_summary.csv: milan, ssp245, ensemble median |
| `fut245_padkeep_short_any_hubs` | Dubai / Abu Dhabi | results/futures_summary.csv: ssp245, hubs where the pad with humidity kept falls short in the P90 year in at least one model |
| `fut245_water_over150` | 3 | results/futures_summary.csv: ssp245, hubs whose pad water exceeds 150 L/MWh (ensemble median) |
| `fut245_paris_water_med` | 6 | results/futures_summary.csv: paris, ssp245, pad water, ensemble median, L/MWh |
| `fut245_madrid_water_med` | 50 | results/futures_summary.csv: madrid, ssp245, pad water, ensemble median, L/MWh |
| `fut245_dubai_water_med` | 357 | results/futures_summary.csv: dubai, ssp245, pad water, ensemble median, L/MWh |
| `fut245_n_repick_lower` | 28 | results/futures_by_model.csv: ssp245, hub-model pairs whose re-picked P90 year gives fewer hours than today's P90 year |
| `fut245_n_repick_higher` | 35 | results/futures_by_model.csv: ssp245, hub-model pairs whose re-picked P90 year gives more hours |
| `fut245_dublin_shift_lo` | −0.1 | results/futures_by_model.csv: dublin, ssp245, smallest model mean shift, °C |
| `fut245_dublin_shift_hi` | 1.1 | results/futures_by_model.csv: dublin, ssp245, largest model mean shift, °C |
| `fut245_dubai_pad_n_short` | 1 | results/futures_by_model.csv: dubai, ssp245, models where the pad falls short in today's P90 year |
| `fut245_dubai_pad_med` | 0 | results/futures_summary.csv: dubai, ssp245, pad hours, ensemble median |
| `fut245_dubai_padkeep_med` | 0 | results/futures_summary.csv: dubai, ssp245, pad hours with humidity kept, ensemble median |
| `fut245_dubai_padkeep_n_lower` | 0 | results/futures_by_model.csv: dubai, ssp245, models where keeping the humidity gives fewer pad hours |
| `fut245_le5_leave_now` | 5 | results/futures_summary.csv: amsterdam, P90 hours today |
| `fut245_le5_leave_med` | 7 | results/futures_summary.csv: amsterdam, ssp245, ensemble median |
| `fut245_dubai_pad_anyyear_lo` | 27 | results/futures_year_metrics.parquet: dubai, ssp245, B_wetted_pad, lowest model of the largest yearly AEH |
| `fut245_dubai_pad_anyyear_hi` | 135 | same: highest model |
| `fut245_dubai_pad_ptdf_anyyear_lo` | 7.3 | same: lowest model of the largest yearly peak deficit, % |
| `fut245_dubai_pad_ptdf_anyyear_hi` | 16.2 | same: highest model, % |
| `fut245_dubai_pad_n_ptdf_over10` | 3 | results/futures_year_metrics.parquet: dubai, ssp245, B_wetted_pad, models whose largest yearly peak deficit exceeds 10 % |
| `fut245_padkeep_short_any_hubs_xdubai` | none | results/futures_summary.csv: ssp245, pad with humidity kept, short in the P90 year in at least one model, Dubai left out |
| `fut245_padkeep_hubs_otheryear` | none | results/futures_year_metrics.parquet: ssp245, pad with humidity kept, short in some year but not in the P90 year |
| `fut245_Rpad_n_short` | 0 | results/futures_summary.csv: ssp245, hubs where the pad with the realistic coolant falls short in the P90 year (ensemble median) |
| `fut245_Rpad_short_any_hubs` | Dubai / Abu Dhabi and Tokyo | results/futures_summary.csv: ssp245, hubs where it falls short in at least one model |
| `fut245_Rpad_aeh_max` | 23 | results/futures_summary.csv: ssp245, largest hours with the realistic pad over hubs and models |
| `fut245_Rpad_aeh_max_hub` | Dubai / Abu Dhabi | results/futures_summary.csv: ssp245, its hub |
| `fut245_Rpad_short_med_hubs` | none | results/futures_summary.csv: ssp245, hubs short with the realistic pad at the ensemble median |
| `fut245_Rpad_short_med_glycol_hubs` | none | results/futures_summary.csv: ssp245, glycol hubs (fluid_realistic pg35) short with the realistic pad at the ensemble median |
| `fut245_Rpad_aeh_now_max` | 0 | results/futures_summary.csv: largest hours with the realistic pad today (P90 year) |
| `fut245_hyderabad_water_med` | 132 | results/futures_summary.csv: hyderabad, ssp245, pad water, ensemble median, L/MWh |
| `fut245_hyderabad_water_max` | 146 | results/futures_summary.csv: hyderabad, ssp245, highest model, L/MWh |
| `fut245_hyderabad_water_n_over150` | 0 | results/futures_by_model.csv: hyderabad, ssp245, models above 150 L/MWh |
| `fut585_n_combos` | 150 | results/futures_by_model.csv: ssp585, hub-model pairs |
| `fut585_n_fall` | 0 | results/futures_by_model.csv: ssp585, hub-model pairs whose hours in today's P90 year fall |
| `fut585_n_rise` | 140 | results/futures_by_model.csv: ssp585, hub-model pairs whose hours in today's P90 year rise |
| `fut585_n_repick_diff` | 70 | results/futures_by_model.csv: ssp585, hub-model pairs whose own P90 year differs from today's |
| `fut585_medyears_median_hubs` | 124 | results/futures_summary.csv: ssp585, median over hubs of the ensemble-median of the median yearly hours |
| `fut585_shift_med` | 1.4 | results/futures_summary.csv: ssp585, median over hubs of the ensemble-median mean shift of the hourly air temperature, °C |
| `fut585_shift_min` | 0.7 | results/futures_summary.csv: ssp585, smallest hub (ensemble median), °C |
| `fut585_shift_max` | 2.0 | results/futures_summary.csv: ssp585, largest hub (ensemble median), °C |
| `fut585_dhurs_jul_med` | −1.1 | results/futures_summary.csv: ssp585, median over hubs of the July change of relative humidity, points |
| `fut585_n_zero_now` | 2 | results/futures_summary.csv: hubs with no hour above the ceiling of B in the P90 year now |
| `fut585_n_zero_fut` | 2 | results/futures_summary.csv: ssp585, hubs with an ensemble-median of zero hours |
| `fut585_n_le5_now` | 3 | results/futures_summary.csv: hubs at 5 h or fewer now |
| `fut585_n_le5_fut` | 2 | results/futures_summary.csv: ssp585, hubs at 5 h or fewer (ensemble median) |
| `fut585_n_le5_fut_allmodels` | 2 | results/futures_summary.csv: ssp585, hubs at 5 h or fewer in all five models |
| `fut585_ratio_med50` | 1.9 | results/futures_summary.csv: ssp585, median ratio future/now over hubs with at least 50 h now |
| `fut585_n_hubs50` | 23 | results/futures_summary.csv: hubs with at least 50 h now |
| `fut585_aeh_median_hubs` | 265 | results/futures_summary.csv: ssp585, median over hubs of the ensemble-median hours |
| `fut585_paris_aeh_now` | 53 | results/futures_summary.csv: paris, B dry, P90 hours now |
| `fut585_paris_aeh_med` | 108 | results/futures_summary.csv: paris, ssp585, ensemble median |
| `fut585_paris_aeh_min` | 85 | results/futures_summary.csv: paris, ssp585, lowest model |
| `fut585_paris_aeh_max` | 174 | results/futures_summary.csv: paris, ssp585, highest model |
| `fut585_madrid_aeh_now` | 437 | results/futures_summary.csv: madrid, B dry, P90 hours now |
| `fut585_madrid_aeh_med` | 736 | results/futures_summary.csv: madrid, ssp585, ensemble median |
| `fut585_madrid_aeh_min` | 716 | results/futures_summary.csv: madrid, ssp585, lowest model |
| `fut585_madrid_aeh_max` | 878 | results/futures_summary.csv: madrid, ssp585, highest model |
| `fut585_frankfurt_aeh_now` | 74 | results/futures_summary.csv: frankfurt, B dry, P90 hours now |
| `fut585_frankfurt_aeh_med` | 129 | results/futures_summary.csv: frankfurt, ssp585, ensemble median |
| `fut585_frankfurt_aeh_min` | 96 | results/futures_summary.csv: frankfurt, ssp585, lowest model |
| `fut585_frankfurt_aeh_max` | 261 | results/futures_summary.csv: frankfurt, ssp585, highest model |
| `fut585_london_aeh_now` | 8 | results/futures_summary.csv: london, B dry, P90 hours now |
| `fut585_london_aeh_med` | 30 | results/futures_summary.csv: london, ssp585, ensemble median |
| `fut585_london_aeh_min` | 26 | results/futures_summary.csv: london, ssp585, lowest model |
| `fut585_london_aeh_max` | 39 | results/futures_summary.csv: london, ssp585, highest model |
| `fut585_phoenix_aeh_now` | 2,197 | results/futures_summary.csv: phoenix, B dry, P90 hours now |
| `fut585_phoenix_aeh_med` | 2,690 | results/futures_summary.csv: phoenix, ssp585, ensemble median |
| `fut585_phoenix_aeh_min` | 2,485 | results/futures_summary.csv: phoenix, ssp585, lowest model |
| `fut585_phoenix_aeh_max` | 2,839 | results/futures_summary.csv: phoenix, ssp585, highest model |
| `fut585_dubai_aeh_now` | 2,938 | results/futures_summary.csv: dubai, B dry, P90 hours now |
| `fut585_dubai_aeh_med` | 3,602 | results/futures_summary.csv: dubai, ssp585, ensemble median |
| `fut585_dubai_aeh_min` | 3,394 | results/futures_summary.csv: dubai, ssp585, lowest model |
| `fut585_dubai_aeh_max` | 3,915 | results/futures_summary.csv: dubai, ssp585, highest model |
| `fut585_singapore_aeh_now` | 102 | results/futures_summary.csv: singapore, B dry, P90 hours now |
| `fut585_singapore_aeh_med` | 506 | results/futures_summary.csv: singapore, ssp585, ensemble median |
| `fut585_singapore_aeh_min` | 365 | results/futures_summary.csv: singapore, ssp585, lowest model |
| `fut585_singapore_aeh_max` | 904 | results/futures_summary.csv: singapore, ssp585, highest model |
| `fut585_lulea_aeh_now` | 0 | results/futures_summary.csv: lulea, B dry, P90 hours now |
| `fut585_lulea_aeh_med` | 0 | results/futures_summary.csv: lulea, ssp585, ensemble median |
| `fut585_lulea_aeh_min` | 0 | results/futures_summary.csv: lulea, ssp585, lowest model |
| `fut585_lulea_aeh_max` | 0 | results/futures_summary.csv: lulea, ssp585, highest model |
| `fut585_n_spread` | 28 | results/futures_by_model.csv: ssp585, hubs whose five models differ |
| `fut585_n_top_ukesm` | 27 | results/futures_by_model.csv: ssp585, of those, hubs where UKESM1-0-LL gives the most hours (ties included) |
| `fut585_pad_n_short` | 1 | results/futures_summary.csv: ssp585, hubs where the pad falls short in the P90 year (ensemble median) |
| `fut585_pad_n_short_any` | 1 | results/futures_summary.csv: ssp585, hubs where the pad falls short in at least one model |
| `fut585_pad_aeh_max` | 53 | results/futures_summary.csv: ssp585, largest pad hours over hubs and models, at dubai |
| `fut585_pad_aeh_max_hub` | Dubai | results/futures_summary.csv |
| `fut585_padkeep_n_short` | 0 | results/futures_summary.csv: ssp585, hubs where the pad falls short in the P90 year (ensemble median) |
| `fut585_padkeep_n_short_any` | 1 | results/futures_summary.csv: ssp585, hubs where the pad falls short in at least one model |
| `fut585_padkeep_aeh_max` | 68 | results/futures_summary.csv: ssp585, largest pad hours over hubs and models, at dubai |
| `fut585_padkeep_aeh_max_hub` | Dubai | results/futures_summary.csv |
| `fut585_n_same` | 10 | results/futures_by_model.csv: ssp585, hub-model pairs whose hours do not change |
| `fut585_repick_median_hubs` | 287 | results/futures_summary.csv: ssp585, median over hubs of the ensemble-median hours when each series picks its own P90 year |
| `fut585_repick_maxabs` | 390 | results/futures_by_model.csv: ssp585, largest |re-picked - fixed-year| hours over hub-model pairs |
| `fut585_repick_maxabs_hub` | Hyderabad | same: its hub |
| `fut585_shift_min_hub` | Dublin | results/futures_summary.csv: ssp585, hub with the smallest shift |
| `fut585_shift_max_hub` | Montreal | results/futures_summary.csv: ssp585, hub with the largest shift |
| `fut585_le5_leave` | Amsterdam | results/futures_summary.csv: ssp585, hubs at 5 h or fewer now but not in the ensemble median |
| `fut585_pad_aeh_max_anyyear` | 215 | results/futures_year_metrics.parquet: ssp585, B_wetted_pad, largest yearly AEH over hubs, models and the 26 years |
| `fut585_pad_ptdf_max_anyyear` | 19.9 | same: ssp585, B_wetted_pad, largest yearly peak deficit, % |
| `fut585_pad_chp_max_anyyear` | 1 | same: ssp585, B_wetted_pad, longest CHP run, days |
| `fut585_pad_hubs_anyyear` | Dubai / Abu Dhabi | same: ssp585, B_wetted_pad, hubs with any hour above the ceiling in any year |
| `fut585_padkeep_aeh_max_anyyear` | 245 | results/futures_year_metrics.parquet: ssp585, B_wetted_pad_rh_keep, largest yearly AEH over hubs, models and the 26 years |
| `fut585_padkeep_ptdf_max_anyyear` | 21.4 | same: ssp585, B_wetted_pad_rh_keep, largest yearly peak deficit, % |
| `fut585_padkeep_chp_max_anyyear` | 3 | same: ssp585, B_wetted_pad_rh_keep, longest CHP run, days |
| `fut585_padkeep_hubs_anyyear` | Columbus, Dubai / Abu Dhabi and Milan | same: ssp585, B_wetted_pad_rh_keep, hubs with any hour above the ceiling in any year |
| `fut585_ratio_max_hub` | Singapore | results/futures_summary.csv: ssp585, hub with the largest ensemble-median ratio among hubs with >= 50 h now |
| `fut585_ratio_max` | 5.0 | results/futures_summary.csv: ssp585, that ratio |
| `fut585_ratio_max_now` | 102 | results/futures_summary.csv: singapore, P90 hours now |
| `fut585_ratio_max_med` | 506 | results/futures_summary.csv: singapore, ssp585, ensemble median |
| `fut585_ratio_2nd_hub` | Milan | results/futures_summary.csv: ssp585, hub with the second largest ensemble-median ratio among hubs with >= 50 h now |
| `fut585_ratio_2nd` | 3.0 | results/futures_summary.csv: ssp585, that ratio |
| `fut585_ratio_2nd_now` | 89 | results/futures_summary.csv: milan, P90 hours now |
| `fut585_ratio_2nd_med` | 269 | results/futures_summary.csv: milan, ssp585, ensemble median |
| `fut585_padkeep_short_any_hubs` | Dubai / Abu Dhabi | results/futures_summary.csv: ssp585, hubs where the pad with humidity kept falls short in the P90 year in at least one model |
| `fut585_water_over150` | 3 | results/futures_summary.csv: ssp585, hubs whose pad water exceeds 150 L/MWh (ensemble median) |
| `fut585_paris_water_med` | 8 | results/futures_summary.csv: paris, ssp585, pad water, ensemble median, L/MWh |
| `fut585_madrid_water_med` | 60 | results/futures_summary.csv: madrid, ssp585, pad water, ensemble median, L/MWh |
| `fut585_dubai_water_med` | 383 | results/futures_summary.csv: dubai, ssp585, pad water, ensemble median, L/MWh |
| `fut585_n_repick_lower` | 25 | results/futures_by_model.csv: ssp585, hub-model pairs whose re-picked P90 year gives fewer hours than today's P90 year |
| `fut585_n_repick_higher` | 45 | results/futures_by_model.csv: ssp585, hub-model pairs whose re-picked P90 year gives more hours |
| `fut585_dublin_shift_lo` | 0.4 | results/futures_by_model.csv: dublin, ssp585, smallest model mean shift, °C |
| `fut585_dublin_shift_hi` | 1.2 | results/futures_by_model.csv: dublin, ssp585, largest model mean shift, °C |
| `fut585_dubai_pad_n_short` | 3 | results/futures_by_model.csv: dubai, ssp585, models where the pad falls short in today's P90 year |
| `fut585_dubai_pad_med` | 8 | results/futures_summary.csv: dubai, ssp585, pad hours, ensemble median |
| `fut585_dubai_padkeep_med` | 0 | results/futures_summary.csv: dubai, ssp585, pad hours with humidity kept, ensemble median |
| `fut585_dubai_padkeep_n_lower` | 1 | results/futures_by_model.csv: dubai, ssp585, models where keeping the humidity gives fewer pad hours |
| `fut585_dubai_pad_medmodel` | IPSL-CM6A-LR | results/futures_by_model.csv: dubai, ssp585, the model whose pad hours are the ensemble median |
| `fut585_dubai_pad_medmodel_h` | 8 | results/futures_by_model.csv: dubai, ssp585, that model, pad hours |
| `fut585_dubai_pad_medmodel_keep_h` | 0 | results/futures_by_model.csv: dubai, ssp585, that model, pad hours with humidity kept |
| `fut585_le5_leave_now` | 5 | results/futures_summary.csv: amsterdam, P90 hours today |
| `fut585_le5_leave_med` | 7 | results/futures_summary.csv: amsterdam, ssp585, ensemble median |
| `fut585_dubai_pad_anyyear_lo` | 58 | results/futures_year_metrics.parquet: dubai, ssp585, B_wetted_pad, lowest model of the largest yearly AEH |
| `fut585_dubai_pad_anyyear_hi` | 215 | same: highest model |
| `fut585_dubai_pad_ptdf_anyyear_lo` | 9.6 | same: lowest model of the largest yearly peak deficit, % |
| `fut585_dubai_pad_ptdf_anyyear_hi` | 19.9 | same: highest model, % |
| `fut585_dubai_pad_n_ptdf_over10` | 4 | results/futures_year_metrics.parquet: dubai, ssp585, B_wetted_pad, models whose largest yearly peak deficit exceeds 10 % |
| `fut585_padkeep_short_any_hubs_xdubai` | none | results/futures_summary.csv: ssp585, pad with humidity kept, short in the P90 year in at least one model, Dubai left out |
| `fut585_padkeep_otheryear_aeh_max` | 6 | results/futures_year_metrics.parquet: ssp585, pad with humidity kept, largest yearly AEH at those hubs |
| `fut585_padkeep_otheryear_n_years_max` | 1 | same: most years short at one of those hubs in one model |
| `fut585_padkeep_hubs_otheryear` | Columbus and Milan | results/futures_year_metrics.parquet: ssp585, pad with humidity kept, short in some year but not in the P90 year |
| `fut585_Rpad_n_short` | 3 | results/futures_summary.csv: ssp585, hubs where the pad with the realistic coolant falls short in the P90 year (ensemble median) |
| `fut585_Rpad_short_any_hubs` | Dallas-Fort Worth, Dubai / Abu Dhabi, Milan, Montreal and Tokyo | results/futures_summary.csv: ssp585, hubs where it falls short in at least one model |
| `fut585_Rpad_aeh_max` | 139 | results/futures_summary.csv: ssp585, largest hours with the realistic pad over hubs and models |
| `fut585_Rpad_aeh_max_hub` | Tokyo | results/futures_summary.csv: ssp585, its hub |
| `fut585_Rpad_short_med_hubs` | Dubai / Abu Dhabi, Milan and Tokyo | results/futures_summary.csv: ssp585, hubs short with the realistic pad at the ensemble median |
| `fut585_Rpad_short_med_glycol_hubs` | Milan and Tokyo | results/futures_summary.csv: ssp585, glycol hubs (fluid_realistic pg35) short with the realistic pad at the ensemble median |
| `fut585_Rpad_aeh_now_max` | 0 | results/futures_summary.csv: largest hours with the realistic pad today (P90 year) |
| `fut585_hyderabad_water_med` | 139 | results/futures_summary.csv: hyderabad, ssp585, pad water, ensemble median, L/MWh |
| `fut585_hyderabad_water_max` | 157 | results/futures_summary.csv: hyderabad, ssp585, highest model, L/MWh |
| `fut585_hyderabad_water_n_over150` | 2 | results/futures_by_model.csv: hyderabad, ssp585, models above 150 L/MWh |
| `rob_B_thin_n` | 1 | results/robustness_plant_classes.csv: hubs whose final class B changes with a pad effectiveness of 0.65 (outside the marks) |
| `rob_B_n_changed` | 1 | results/robustness_plant_classes.csv: hubs whose final class B changes under at least one plant variant |
| `rob_B_changed_hubs` | Dubai / Abu Dhabi | results/robustness_plant_classes.csv: those hubs |
| `rob_B_eps065_n` | 1 | results/robustness_plant_classes.csv: hubs whose final class B changes with a pad effectiveness of 0.65 |
| `rob_B_eps065_text` | Dubai / Abu Dhabi II-B to III-A | results/robustness_plant_classes.csv: those changes |
| `rob_B_eps070_n` | 1 | results/robustness_plant_classes.csv: hubs whose final class B changes with a pad effectiveness of 0.70 |
| `rob_B_eps070_text` | Dubai / Abu Dhabi II-B to III-A | results/robustness_plant_classes.csv: those changes |
| `rob_B_eps090_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with a pad effectiveness of 0.90 |
| `rob_B_eps090_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_B_flow095_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with 5 % less glycol flow |
| `rob_B_flow095_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_B_flow090_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with 10 % less glycol flow |
| `rob_B_flow090_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_B_cdu04_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with a CDU rack-side (hot-side) share of 0.4 |
| `rob_B_cdu04_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_B_cdu06_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with a CDU rack-side (hot-side) share of 0.6 |
| `rob_B_cdu06_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_R_thin_n` | 5 | results/robustness_plant_classes.csv: hubs whose final class R changes with a pad effectiveness of 0.65 (outside the marks) |
| `rob_R_n_changed` | 2 | results/robustness_plant_classes.csv: hubs whose final class R changes under at least one plant variant |
| `rob_R_changed_hubs` | Dubai / Abu Dhabi and Phoenix | results/robustness_plant_classes.csv: those hubs |
| `rob_R_eps065_n` | 5 | results/robustness_plant_classes.csv: hubs whose final class R changes with a pad effectiveness of 0.65 |
| `rob_R_eps065_text` | Dallas-Fort Worth II-B to III-A; Dubai / Abu Dhabi II-B to III-A; Phoenix II-B to III-A; Riyadh II-B to III-A; Tokyo II-A to III-A | results/robustness_plant_classes.csv: those changes |
| `rob_R_eps070_n` | 2 | results/robustness_plant_classes.csv: hubs whose final class R changes with a pad effectiveness of 0.70 |
| `rob_R_eps070_text` | Dubai / Abu Dhabi II-B to III-A; Phoenix II-B to III-A | results/robustness_plant_classes.csv: those changes |
| `rob_R_eps090_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with a pad effectiveness of 0.90 |
| `rob_R_eps090_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_R_flow095_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with 5 % less glycol flow |
| `rob_R_flow095_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_R_flow090_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with 10 % less glycol flow |
| `rob_R_flow090_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_R_cdu04_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with a CDU rack-side (hot-side) share of 0.4 |
| `rob_R_cdu04_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_R_cdu06_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with a CDU rack-side (hot-side) share of 0.6 |
| `rob_R_cdu06_text` | none | results/robustness_plant_classes.csv: those changes |
| `rob_pg35_n50` | 26 | results/robustness_plant.csv (station basis, P90 warm year): hubs with >= 50 h of B_pg35 in the P90 warm year |
| `rob_pg35_flow095_ratio_med` | 1.09 | results/robustness_plant.csv (station basis, P90 warm year): median over hubs with >= 50 h of AEH(B_pg35, fws_flow_0.95) / AEH(B_pg35) |
| `rob_pg35_flow090_ratio_med` | 1.19 | results/robustness_plant.csv (station basis, P90 warm year): median over hubs with >= 50 h of AEH(B_pg35, fws_flow_0.90) / AEH(B_pg35) |
| `rob_pg35_cdu04_ratio_med` | 1.11 | results/robustness_plant.csv (station basis, P90 warm year): median over hubs with >= 50 h of AEH(B_pg35, cdu_share_0.4) / AEH(B_pg35) |
| `rob_pg35_cdu06_ratio_med` | 0.92 | results/robustness_plant.csv (station basis, P90 warm year): median over hubs with >= 50 h of AEH(B_pg35, cdu_share_0.6) / AEH(B_pg35) |
| `rob_water_near150_hubs` | Dallas-Fort Worth | results/robustness_plant.csv (station basis, P90 warm year): hubs whose realistic pad water is within 5 L/MWh of 150 |
| `rob_dallas_waterRpad` | 150.0 | results/robustness_plant.csv (station basis, P90 warm year): dallas realistic pad water, central |
| `curfew10_ratio60_singapore` | 1.74 | results/robustness_plant.csv (station basis, P90 warm year): singapore AEH(B_curfew10) / AEH(B_water) with a 60 dB-per-decade sound law |
| `curfew10_ratio60_mumbai` | 1.66 | results/robustness_plant.csv (station basis, P90 warm year): mumbai AEH(B_curfew10) / AEH(B_water) with a 60 dB-per-decade sound law |
| `curfew10_ratio60_dubai` | 1.24 | results/robustness_plant.csv (station basis, P90 warm year): dubai AEH(B_curfew10) / AEH(B_water) with a 60 dB-per-decade sound law |
| `curfew5_ratio60_max` | 1.15 | results/robustness_plant.csv (station basis, P90 warm year): largest AEH(B_curfew5) / AEH(B_water), 60 dB per decade |
| `rst_n_rows` | 88 | results/robustness_stations.csv: variant rows (not baseline), 30 hubs |
| `rst_n_hubs` | 30 | results/robustness_stations.csv: hubs with at least one variant |
| `rst_n_changed` | 0 | results/robustness_stations.csv: variant rows whose final class B differs from the baseline |
| `rst_changed_text` | no final class changes | results/robustness_stations.csv: summary of the class changes |
| `rst_fit1_ratio_min` | 0.72 | results/robustness_stations.csv: min over hubs with >= 50 h of AEH(fit_2016_2020) / AEH(baseline) |
| `rst_fit1_ratio_max` | 1.59 | results/robustness_stations.csv: max of that ratio |
| `rst_fit2_ratio_min` | 0.57 | results/robustness_stations.csv: min over hubs with >= 50 h of AEH(fit_2021_2024) / AEH(baseline) |
| `rst_fit2_ratio_max` | 1.40 | results/robustness_stations.csv: max of that ratio |
| `rst_notch_n` | 11 | results/robustness_stations.csv: hubs with mixed report types (notch variant) |
| `rst_notch_maxabs` | 4 | results/robustness_stations.csv: largest |AEH change|, notch |
| `lapse_t_c_per_km` | 6.5 | results/robustness_stations.csv: station_lapse_to_hub rows, dry-bulb lapse rate, degC per km (robustness_stations.LAPSE_T_K_PER_KM) |
| `lapse_td_c_per_km` | 1.8 | results/robustness_stations.csv: station_lapse_to_hub rows, dew-point lapse rate, degC per km (robustness_stations.LAPSE_TD_K_PER_KM) |
| `rst_sg_fit_years` | 2019 to 2024 | results/robustness_stations.csv: singapore baseline fit years |
| `rst_sg_base` | 102 | results/robustness_stations.csv: singapore baseline AEH B |
| `rst_sg_changi` | 37 | results/robustness_stations.csv: singapore alt_station SINGAPORE CHANGI INTL AEH B |
| `rst_sg_changi_km` | 32.9 | results/robustness_stations.csv: singapore SINGAPORE CHANGI INTL distance, km |
| `rst_sg_payalebar` | 219 | results/robustness_stations.csv: singapore alt_station PAYA LEBAR AEH B |
| `rst_sg_payalebar_km` | 23.8 | results/robustness_stations.csv: singapore PAYA LEBAR distance, km |
| `rst_sg_untrimmed` | 217 | results/robustness_stations.csv: singapore, every Seletar year kept |
| `rst_sg_alt_fit_years` | 2016 to 2024 | results/robustness_stations.csv: singapore, fit years of Changi, Paya Lebar and Seletar's whole record |
| `rst_sg_fit1` | 162 | results/robustness_stations.csv: singapore fit_2016_2020 AEH B |
| `rst_sg_fit1_years` | 2019 to 2020 | results/robustness_stations.csv: singapore fit_2016_2020 fit years |
| `rst_sg_fit2` | 87 | results/robustness_stations.csv: singapore fit_2021_2024 AEH B |
| `rst_sg_fit2_years` | 2021 to 2024 | results/robustness_stations.csv: singapore fit_2021_2024 fit years |
| `rst_jnb_base` | 135 | results/robustness_stations.csv: johannesburg baseline (Irene) AEH B |
| `rst_jnb_lanseria` | 160 | results/robustness_stations.csv: johannesburg Lanseria AEH B |
| `rst_jnb_lanseria_cov` | 94 | results/robustness_stations.csv: Lanseria coverage, % |
| `rst_jnb_lapse_irene` | 66 | results/robustness_stations.csv: johannesburg Irene shifted to the hub height |
| `rst_jnb_lapse_lanseria` | 51 | results/robustness_stations.csv: johannesburg Lanseria shifted to the hub height |
| `rst_jnb_lapse_irene_k` | 1.2 | results/robustness_stations.csv: shift of the dry bulb at Irene, K (as a cooling) |
| `rst_jnb_lapse_lanseria_k` | 2.0 | results/robustness_stations.csv: shift of the dry bulb at Lanseria, K (as a cooling) |
| `rst_hyd_base` | 1,114 | results/robustness_stations.csv: hyderabad baseline AEH B |
| `rst_hyd_alt` | 1,000 | results/robustness_stations.csv: hyderabad Rajiv Gandhi airport AEH B |
| `rst_jnb_hub_elev` | 1,690 | configs/benchmark_hubs.yaml: johannesburg elev_m_blueprint (the project's site list, not checked) |
| `rst_n_changed_R` | 0 | results/robustness_stations.csv: variant rows whose final class R (realistic coolant) differs from the baseline |
| `rst_changed_R_text` | no final class changes | results/robustness_stations.csv: summary of the class R changes |
| `rst_n_rows_glycol` | 56 | results/robustness_stations.csv: variant rows at hubs whose realistic coolant is 35 % propylene glycol |
| `rst_n_hubs_glycol` | 22 | results/robustness_stations.csv: hubs with glycol among the variant rows |
| `rst_n_fluid_flip` | 1 | results/robustness_stations.csv: variant rows whose own weather would pick another coolant (fluid_own_rule) |
| `sg_step_chg` | 0.8 | results/seletar_step.csv: afternoon mean difference, Jan 2016-Aug 2018 minus 2019-2024, Seletar - Changi |
| `sg_step_pl` | 0.6 | results/seletar_step.csv: afternoon mean difference, Jan 2016-Aug 2018 minus 2019-2024, Seletar - Paya Lebar |
| `sg_step_plchg` | 0.3 | results/seletar_step.csv: afternoon mean difference, Jan 2016-Aug 2018 minus 2019-2024, Paya Lebar - Changi |
| `isd_n_rows` | 90 | results/robustness_isd_filter.csv: variant rows at the 30 hubs |
| `isd_or_maxabs` | 2 | results/robustness_isd_filter.csv: outlier_rule, largest |change| of the hours above the ceiling in the P90 warm year, B and R |
| `isd_or_n_removed` | 127 | results/robustness_isd_filter.csv: outlier_rule, hours of 2016-2024 left out, 30 hubs |
| `isd_spike_k` | 8 | robustness_isd_filter.SPIKE_K (assumption), degC |
| `isd_spike_h` | 3 | robustness_isd_filter.SPIKE_WINDOW_H (assumption), hours |
| `isd_era_k` | 15 | robustness_isd_filter.ERA_K (assumption), degC |
| `isd_cold_paris` | 60 | results/robustness_isd_filter.csv: paris, summer daytime readings of 9 degC or less with no dew point, 2016-2024 |
| `isd_cold_paris_or_removed` | 19 | results/robustness_isd_filter.csv: paris, of those, left out by the outlier rule |
| `isd_cold_marseille` | 15 | results/robustness_isd_filter.csv: marseille, summer daytime readings of 9 degC or less with no dew point, 2016-2024 |
| `isd_cold_marseille_or_removed` | 6 | results/robustness_isd_filter.csv: marseille, of those, left out by the outlier rule |
| `isd_paris_cold_t` | 8.0 | data/processed/isd/paris.parquet: 2020-08-09 16:00 UTC, degC |
| `isd_paris_cold_prev` | 38.0 | data/processed/isd/paris.parquet: 2020-08-09 14:00 UTC, degC |
| `isd_paris_cold_gapmin` | 8.0 | data/processed/isd/paris.parquet and ERA5-Land: the 60 cold readings, smallest ERA5-Land minus reading, degC |
| `isd_paris_cold_gapmax` | 27.4 | the same, largest, degC |
| `isd_or_n_agree` | 9 | results/robustness_isd_filter_flags.csv: outlier_rule, readings left out within 2.5 degC of ERA5-Land |
| `isd_or_n_cd` | 7 | results/robustness_isd_filter_flags.csv: outlier_rule, readings left out at Cheyenne and Dallas |
| `isd_cd_n_follow` | 6 | results/robustness_isd_filter_flags.csv and ERA5-Land: Cheyenne and Dallas readings that ERA5-Land comes within 5 degC of within the next 6 hours |
| `isd_ks_maxabs_exsp` | 4 | results/robustness_isd_filter.csv: keep_suspect, largest |change| of the hours above the ceiling in the P90 warm year, B and R, Sao Paulo aside |
| `isd_sp_base` | 67 | results/robustness_isd_filter.csv: saopaulo baseline AEH B, P90 warm year |
| `isd_sp_ks` | 48 | results/robustness_isd_filter.csv: saopaulo keep_suspect AEH B, its own P90 warm year |
| `isd_sp_y_base` | 2023 | results/robustness_isd_filter.csv: saopaulo baseline p90_year |
| `isd_sp_y_ks` | 2020 | results/robustness_isd_filter.csv: saopaulo keep_suspect p90_year |
| `isd_sp_year_maxabs` | 3 | results/robustness_isd_filter.csv: saopaulo, largest |change| of a year's own hours |
| `isd_london_tmax_ks` | 40.2 | results/robustness_isd_filter.csv: london keep_suspect, hottest hour of the observed basis, degC |
| `isd_london_tmax_base` | 38.5 | results/robustness_isd_filter.csv: london baseline, hottest hour of the observed basis, degC |
| `isd_london_ptdf_ks` | 62 | results/robustness_isd_filter.csv: london keep_suspect, PTDF obs. max of B with water, % |
| `isd_dublin_tmax_ks` | 31.2 | results/robustness_isd_filter.csv: dublin keep_suspect, hottest hour of the observed basis, degC |
| `isd_dublin_tmax_base` | 30.0 | results/robustness_isd_filter.csv: dublin baseline, hottest hour of the observed basis, degC |
| `isd_ks_tail_bias` | −0.6 | results/robustness_isd_filter.csv: keep_suspect, mean over the 30 hubs of the bias of the yearly maximum (tail_check qm100), degC |
| `isd_base_tail_bias2` | −0.50 | results/robustness_isd_filter.csv: baseline, mean over the 30 hubs of the bias of the yearly maximum, degC |
| `isd_ks_tail_bias2` | −0.57 | results/robustness_isd_filter.csv: keep_suspect, the same, degC |
| `isd_milan_t` | 35.0 | results/robustness_isd_filter_flags.csv: milan, 3 Jan 2018, degC |
| `isd_milan_era` | 7.8 | results/robustness_isd_filter_flags.csv: milan, 3 Jan 2018, ERA5-Land, degC |
| `isd_dubai_aeh_ks` | 3 | results/robustness_isd_filter_dubai.csv: both dew points put back, pad hours short in the observed P90 year |
| `isd_dubai_ptdf_first` | 6.0 | results/robustness_isd_filter_dubai.csv: both put back, first report at 09:00, peak deficit, % |
| `isd_dubai_ptdf_other` | 4.6 | results/robustness_isd_filter_dubai.csv: both put back, other report at 09:00, peak deficit, % |
| `isd_dubai_td09` | 31.3 | results/robustness_isd_filter_dubai.csv: dew point reported at 09:00 UTC, first report, degC |
| `isd_dubai_td10` | 31.0 | results/robustness_isd_filter_dubai.csv: dew point reported at 10:00 UTC, degC |
| `isd_dubai_fill09` | 12.5 | results/robustness_isd_filter_dubai.csv: dew point the paper fills at 09:00 UTC, degC |
| `isd_dubai_fill10` | 17.7 | results/robustness_isd_filter_dubai.csv: dew point the paper fills at 10:00 UTC, degC |
| `isd_dubai_t09_other` | 39.0 | results/robustness_isd_filter_dubai.csv: dry bulb of the other report at 09:00 UTC, degC |
| `isd_dubai_td09_other` | 31.0 | results/robustness_isd_filter_dubai.csv: dew point of the other report at 09:00 UTC, degC |
| `isd_dubai_t09` | 38.9 | results/robustness_isd_filter_dubai.csv: dry bulb of the first report at 09:00 UTC (FM-12), degC |
| `isd_dubai_td08` | 31.0 | data/processed/isd/dubai.parquet: dew point kept at 08:00 UTC on 25 Aug 2023, degC |
| `isd_dubai_td11` | 30.0 | data/processed/isd/dubai.parquet: dew point kept at 11:00 UTC on 25 Aug 2023, degC |
| `hr_n_sites` | 4 | configs/benchmark_hubs.yaml: sites with in_paper1 false |
| `hr_sites` | Stockholm, South Holland, Chicago and Olkaria / Naivasha | results/hub_summary.csv (heat-reuse sites): names, in the order of the configuration |
| `hr_stockholm_aehB` | 0 | results/hub_summary.csv (heat-reuse sites): stockholm aeh_B_p90_h |
| `hr_stockholm_ptdfB` | 0 | results/hub_summary.csv (heat-reuse sites): stockholm ptdf_B_p90_pct |
| `hr_stockholm_waterpad` | 0 | results/hub_summary.csv (heat-reuse sites): stockholm water_Bpad_p90_l_per_mwh |
| `hr_stockholm_aehBmax` | 0 | results/hub_summary.csv (heat-reuse sites): stockholm aeh_B_max_h |
| `hr_stockholm_class` | I | results/hub_summary.csv (heat-reuse sites): stockholm class_B_final |
| `hr_southholland_aehB` | 12 | results/hub_summary.csv (heat-reuse sites): southholland aeh_B_p90_h |
| `hr_southholland_ptdfB` | 26 | results/hub_summary.csv (heat-reuse sites): southholland ptdf_B_p90_pct |
| `hr_southholland_waterpad` | 1 | results/hub_summary.csv (heat-reuse sites): southholland water_Bpad_p90_l_per_mwh |
| `hr_southholland_aehBmax` | 12 | results/hub_summary.csv (heat-reuse sites): southholland aeh_B_max_h |
| `hr_southholland_class` | II-A | results/hub_summary.csv (heat-reuse sites): southholland class_B_final |
| `hr_chicago_aehB` | 156 | results/hub_summary.csv (heat-reuse sites): chicago aeh_B_p90_h |
| `hr_chicago_ptdfB` | 53 | results/hub_summary.csv (heat-reuse sites): chicago ptdf_B_p90_pct |
| `hr_chicago_waterpad` | 7 | results/hub_summary.csv (heat-reuse sites): chicago water_Bpad_p90_l_per_mwh |
| `hr_chicago_aehBmax` | 352 | results/hub_summary.csv (heat-reuse sites): chicago aeh_B_max_h |
| `hr_chicago_class` | II-B | results/hub_summary.csv (heat-reuse sites): chicago class_B_final |
| `hr_olkaria_aehB` | 0 | results/hub_summary.csv (heat-reuse sites): olkaria aeh_B_p90_h |
| `hr_olkaria_ptdfB` | 0 | results/hub_summary.csv (heat-reuse sites): olkaria ptdf_B_p90_pct |
| `hr_olkaria_waterpad` | 0 | results/hub_summary.csv (heat-reuse sites): olkaria water_Bpad_p90_l_per_mwh |
| `hr_olkaria_aehBmax` | 3 | results/hub_summary.csv (heat-reuse sites): olkaria aeh_B_max_h |
| `hr_olkaria_class` | I | results/hub_summary.csv (heat-reuse sites): olkaria class_B_final |
| `hr_n_final_I` | 2 | results/hub_summary.csv (heat-reuse sites): class_B_final == I |
| `hr_n_final_IIA` | 1 | results/hub_summary.csv (heat-reuse sites): class_B_final == II-A |
| `hr_n_final_IIB` | 1 | results/hub_summary.csv (heat-reuse sites): class_B_final == II-B |
| `hr_n_final_IIIA` | 0 | results/hub_summary.csv (heat-reuse sites): class_B_final == III-A |
| `hr_n_final_IIIB` | 0 | results/hub_summary.csv (heat-reuse sites): class_B_final == III-B |
| `fut245_olkaria_aeh_max` | 7 | results/futures_summary.csv: olkaria, ssp245, highest model (raw ERA5-Land basis) |
| `fut245_olkaria_n_models` | 1 | results/futures_by_model.csv: olkaria, ssp245, models with any hour above the ceiling of B |
| `fut245_olkaria_anyyear_max` | 42 | results/futures_summary.csv: olkaria, ssp245, highest model, worst of the 26 years (raw ERA5-Land basis) |
| `fut585_olkaria_aeh_max` | 32 | results/futures_summary.csv: olkaria, ssp585, highest model (raw ERA5-Land basis) |
| `fut585_olkaria_n_models` | 2 | results/futures_by_model.csv: olkaria, ssp585, models with any hour above the ceiling of B |
| `fut585_olkaria_anyyear_max` | 77 | results/futures_summary.csv: olkaria, ssp585, highest model, worst of the 26 years (raw ERA5-Land basis) |
| `sgopt_median_base` | 112 | results/robustness_stations.csv: median over the 30 hubs of aeh_B_p90_h, baseline |
| `sgopt_median_untrimmed` | 127 | results/robustness_stations.csv: median over the 30 hubs with Singapore's hours from untrimmed |
| `sgopt_median_changi` | 111 | results/robustness_stations.csv: median over the 30 hubs with Singapore's hours from changi |
| `sgopt_median_payalebar` | 127 | results/robustness_stations.csv: median over the 30 hubs with Singapore's hours from payalebar |
| `rst_syd_base` | 42 | results/robustness_stations.csv: sydney baseline AEH B |
| `rst_syd_alt` | 59 | results/robustness_stations.csv: sydney SYDNEY INTL AEH B |
| `rst_syd_alt_cov` | 99 | results/robustness_stations.csv: SYDNEY INTL, share of hours, % |
| `rst_syd_base_cov` | 81 | data/processed/isd/sydney.parquet: baseline station, share of hours 2016-2024, % (full precision, _cov_full) |
| `rst_ash_base` | 149 | results/robustness_stations.csv: ashburn baseline AEH B |
| `rst_ash_alt` | 151 | results/robustness_stations.csv: ashburn LESSBURG EXECUTIVE AIRPORT AEH B |
| `rst_ash_alt_cov` | 99 | results/robustness_stations.csv: LESSBURG EXECUTIVE AIRPORT, share of hours, % |
| `rst_ash_base_cov` | 100 | data/processed/isd/ashburn.parquet: baseline station, share of hours 2016-2024, % (full precision, _cov_full) |
| `rst_fra_base` | 74 | results/robustness_stations.csv: frankfurt baseline AEH B |
| `rst_fra_alt` | 57 | results/robustness_stations.csv: frankfurt WIESBADEN AAF AEH B |
| `rst_fra_alt_cov` | 97 | results/robustness_stations.csv: WIESBADEN AAF, share of hours, % |
| `rst_fra_base_cov` | 99 | data/processed/isd/frankfurt.parquet: baseline station, share of hours 2016-2024, % (full precision, _cov_full) |
| `rst_qro_base` | 96 | results/robustness_stations.csv: queretaro baseline AEH B |
| `rst_qro_base_cov` | 92 | data/processed/isd/queretaro.parquet: baseline, share of hours 2016-2024, % (full precision, _cov_full) |
| `rst_qro_metar` | 55 | results/robustness_stations.csv: queretaro stream_metar_only AEH B |
| `rst_qro_metar_cov` | 90 | results/robustness_stations.csv: queretaro stream_metar_only, share of hours, % |
| `rst_qro_synop` | 192 | results/robustness_stations.csv: queretaro stream_synop_only AEH B |
| `rst_qro_synop_cov` | 32 | results/robustness_stations.csv: queretaro stream_synop_only, share of hours, % |
| `rst_hyd_lapse_alt` | 1,106 | results/robustness_stations.csv: hyderabad, Rajiv Gandhi station shifted to the hub height, AEH B |
| `rst_hyd_lapse_alt_k` | 0.5 | results/robustness_stations.csv: that shift of the dry bulb, degC (a warming) |
| `rst_fit1_ratio_max_exsg` | 1.12 | results/robustness_stations.csv: max over hubs with >= 50 h, Singapore left out, of AEH(fit_2016_2020) / AEH(baseline) |
| `rst_ash_fit1` | 107 | results/robustness_stations.csv: ashburn (Dulles) fit_2016_2020 AEH B |
| `rst_ash_fit1_year` | 2011 | results/robustness_stations.csv: ashburn (Dulles) fit_2016_2020, its own P90 warm year |
| `rst_ash_fit2` | 157 | results/robustness_stations.csv: ashburn (Dulles) fit_2021_2024 AEH B |
| `rst_ash_fit2_year` | 2002 | results/robustness_stations.csv: ashburn (Dulles) fit_2021_2024, its own P90 warm year |
| `rst_fit1_n_yearchg` | 7 | results/robustness_stations.csv: hubs whose P90 warm year under fit_2016_2020 differs from the baseline's |
| `rst_fit2_n_yearchg` | 11 | results/robustness_stations.csv: hubs whose P90 warm year under fit_2021_2024 differs from the baseline's |
| `paris_trim_ob` | 50 | results/hub_year_metrics.parquet: paris B_water dry observed, max ptdf_trim_pct over the observed years |
| `dubai_pad_years_station` | 26 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, station basis: years |
| `dubai_pad_years_short_station` | 1 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, station basis: years with AEH > 0 |
| `dubai_pad_years_obs` | 9 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, observed basis: years |
| `dubai_pad_years_short_obs` | 5 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, observed basis: years with AEH > 0 |
| `dubai_pad_obs_short_min` | 1 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, observed basis: smallest AEH of the years short |
| `dubai_pad_obs_short_max` | 12 | results/hub_year_metrics.parquet: dubai B_wetted_pad ad, observed basis: largest AEH of the years short |
| `vap_B_dT_w10` | 0.003 | model: config.build_chain(B_baseline, water).stack_k, fans at full speed, 101,325 Pa: dry-air ceiling minus moist-air ceiling, w = 0.01 kg/kg, degC |
| `vap_B_dT_w25` | 0.008 | model: config.build_chain(B_baseline, water).stack_k, fans at full speed, 101,325 Pa: dry-air ceiling minus moist-air ceiling, w = 0.025 kg/kg, degC |
| `vap_w_lo_g` | 10 | the humidity ratios of the check above, g of vapor per kg of dry air |
| `vap_w_hi_g` | 25 | same |
| `futhr_chicago_now` | 156 | results/futures_summary.csv: chicago, today's P90 hours |
| `fut245_chicago_min` | 217 | results/futures_summary.csv: chicago, ssp245, lowest model |
| `fut245_chicago_max` | 384 | results/futures_summary.csv: chicago, ssp245, highest model |
| `fut245_chicago_anyyear_max` | 673 | results/futures_summary.csv: chicago, ssp245, highest model, worst of the 26 years |
| `fut585_chicago_min` | 215 | results/futures_summary.csv: chicago, ssp585, lowest model |
| `fut585_chicago_max` | 514 | results/futures_summary.csv: chicago, ssp585, highest model |
| `fut585_chicago_anyyear_max` | 845 | results/futures_summary.csv: chicago, ssp585, highest model, worst of the 26 years |
| `futhr_southholland_now` | 12 | results/futures_summary.csv: southholland, today's P90 hours |
| `fut245_southholland_min` | 13 | results/futures_summary.csv: southholland, ssp245, lowest model |
| `fut245_southholland_max` | 17 | results/futures_summary.csv: southholland, ssp245, highest model |
| `fut245_southholland_anyyear_max` | 17 | results/futures_summary.csv: southholland, ssp245, highest model, worst of the 26 years |
| `fut585_southholland_min` | 15 | results/futures_summary.csv: southholland, ssp585, lowest model |
| `fut585_southholland_max` | 20 | results/futures_summary.csv: southholland, ssp585, highest model |
| `fut585_southholland_anyyear_max` | 29 | results/futures_summary.csv: southholland, ssp585, highest model, worst of the 26 years |
| `futhr_stockholm_now` | 0 | results/futures_summary.csv: stockholm, today's P90 hours |
| `fut245_stockholm_min` | 0 | results/futures_summary.csv: stockholm, ssp245, lowest model |
| `fut245_stockholm_max` | 0 | results/futures_summary.csv: stockholm, ssp245, highest model |
| `fut245_stockholm_anyyear_max` | 6 | results/futures_summary.csv: stockholm, ssp245, highest model, worst of the 26 years |
| `fut585_stockholm_min` | 0 | results/futures_summary.csv: stockholm, ssp585, lowest model |
| `fut585_stockholm_max` | 0 | results/futures_summary.csv: stockholm, ssp585, highest model |
| `fut585_stockholm_anyyear_max` | 35 | results/futures_summary.csv: stockholm, ssp585, highest model, worst of the 26 years |
| `futhr_southholland_max` | 20 | results/futures_summary.csv: southholland, highest model over both scenarios |
| `hr_chicago_rob_R_text` | a pad effectiveness of 0.70, 10 % less glycol flow or a CDU rack-side (hot-side) share of 0.4 | results/robustness_plant_classes.csv: chicago changes_R, the variants |
| `hr_chicago_rob_R_class` | III-A | results/robustness_plant_classes.csv: chicago changes_R, the class |
| `hr_chicago_class_R` | II-B | results/hub_summary.csv: chicago class_R_final |
| `nb_n_hubs_checked` | 25 | results/neighbour_check.csv: hubs with a neighbour of 1,500 common afternoon hours in each half |
| `nb_n_hubs_two` | 18 | results/neighbour_check.csv: hubs with two such neighbours |
| `nb_n_hubs_none` | 5 | results/neighbour_check.csv: hubs without such a neighbour |
| `nb_hubs_none` | Amsterdam, Cairo, Mumbai, Querétaro and Riyadh | results/neighbour_check.csv: those hubs |
| `nb_n_pairs` | 43 | results/neighbour_check.csv: usable pairs |
| `nb_step_median` | 0.2 | results/neighbour_check.csv: median |mean 2021-2024 - mean 2016-2020| of the afternoon difference over the usable pairs, degC |
| `nb_range_median` | 0.8 | results/neighbour_check.csv: median range of the yearly mean afternoon difference over the usable pairs, degC |
| `nb_minrange_max` | 1.0 | results/neighbour_check.csv: over the hubs' own stations with two neighbours, the largest smaller-of-two yearly range (at phoenix), degC |
| `nb_minrange_sg` | 0.8 | results/neighbour_check.csv: singapore (Seletar), the smaller of the two yearly ranges, degC |
| `nb_lees_range_dulles` | 1.8 | results/neighbour_check.csv: ashburn, Leesburg (passed over) against WASHINGTON DULLES INTERNATIONAL AP, range of the yearly means, degC |
| `nb_lees_range_gaith` | 2.0 | results/neighbour_check.csv: ashburn, Leesburg (passed over) against GAITHERSBURG MONTGOMERY COUNTY AIR PARK, range of the yearly means, degC |
| `nb_dul_range_gaith` | 0.8 | results/neighbour_check.csv: ashburn, Dulles against GAITHERSBURG MONTGOMERY COUNTY AIR PARK, range of the yearly means, degC |
| `nb_lees_year_hi` | 2016 | results/neighbour_check_yearly.csv: ashburn, Leesburg (passed over), year of the largest yearly mean difference (both neighbours) |
| `nb_lees_year_lo` | 2020 | results/neighbour_check_yearly.csv: ashburn, Leesburg (passed over), year of the smallest yearly mean difference (both neighbours) |
| `nb_hyd_range` | 1.9 | results/neighbour_check.csv: hyderabad against Rajiv Gandhi, its only usable neighbour, range of the yearly means, degC |
| `rob_B_cduwide_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class B changes with a CDU split of 0.3 or 0.7 |
| `rob_B_cduwide_text` | none | results/robustness_plant_classes.csv: those hubs and variants |
| `rob_R_cduwide_n` | 0 | results/robustness_plant_classes.csv: hubs whose final class R changes with a CDU split of 0.3 or 0.7 |
| `rob_R_cduwide_text` | none | results/robustness_plant_classes.csv: those hubs and variants |
| `rob_pg35_cdu03_ratio_med` | 1.21 | results/robustness_plant.csv: median over hubs with >= 50 h of AEH(B_pg35, cdu_share_0.3) / AEH(B_pg35) |
| `rob_pg35_cdu07_ratio_med` | 0.82 | results/robustness_plant.csv: median over hubs with >= 50 h of AEH(B_pg35, cdu_share_0.7) / AEH(B_pg35) |
| `stw_aeh_dc_min` | 0.56 | results/sobol_per_hub_water.csv: AEH, total index ST of dc_approach_des_k, min over the four hubs |
| `stw_aeh_dc_max` | 0.60 | results/sobol_per_hub_water.csv: AEH, total index ST of dc_approach_des_k, max over the four hubs |
| `stw_aeh_recirc_min` | 0.21 | results/sobol_per_hub_water.csv: AEH, total index ST of recirc_des_k, min over the four hubs |
| `stw_aeh_recirc_max` | 0.25 | results/sobol_per_hub_water.csv: AEH, total index ST of recirc_des_k, max over the four hubs |
| `stw_aeh_cdu_min` | 0.09 | results/sobol_per_hub_water.csv: AEH, total index ST of cdu_approach_des_k, min over the four hubs |
| `stw_aeh_cdu_max` | 0.12 | results/sobol_per_hub_water.csv: AEH, total index ST of cdu_approach_des_k, max over the four hubs |
