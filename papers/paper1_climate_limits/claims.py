"""Every number printed in the Phase 1 manuscript, computed from the result files.

    python papers/paper1_climate_limits/claims.py

Writes results/claims.json ({key: {"text": printed text, "value": number, "source": where it comes
from}}) and CLAIMS.md beside this script. The manuscript's build script (build.py) fills its
{{key}} placeholders from claims.json only, so no number is typed by hand.

Scope: every statistic over sites is over the 30 data center hubs
of Paper 1 (in_paper1: true in configs/benchmark_hubs.yaml). Result tables with a row per hub are read through rcsv()
or rpq(), which keep the rows of those hubs only unless all_sites=True. all_sites=True serves the pooled Sobol
rows, checks that read every row, and the four heat-reuse sites of Phase 3, which are reported only in keys that
name the site or cover the four sites as a group (hr_..., futhr_..., olk_..., fut245_chicago_... and the like). Five result files are read with
pd.read_csv directly: the two Seletar step files and Dubai's file concern one hub each, the ISD filter flags are
cut to the 30 hubs by hand, and global_hub_compare.csv (read through rcsv() elsewhere) is read directly only in
two checks at Mumbai, Johor and Singapore.

Rounding: one rule for every printed number, half away from zero on the decimal value (_round).

A missing result file or a failed check stops the script with a non-zero exit:
no section is skipped.
"""
from __future__ import annotations

import json
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
RES = HERE / "results"
FIG = HERE / "figures" / "out"
CLAIMS: dict[str, dict] = {}
MINUS = "−"
sys.path.insert(0, str(HERE.parents[1] / "src"))
sys.path.insert(0, str(HERE))
from hypocaust_atlas.config import load_hubs  # noqa: E402
from paths import JING_OUT, JING_X  # noqa: E402
sys.path.insert(0, str(HERE / "figures"))
from names import display_name  # noqa: E402  the display names of the figures and tables

AQ = pd.read_csv(HERE.parents[1] / "data" / "processed" / "aqueduct" / "hub_bws.csv").set_index("hub")
P1 = frozenset(h.id for h in load_hubs() if h.in_paper1)          # the 30 data center hubs
HEAT_REUSE = tuple(h.id for h in load_hubs() if not h.in_paper1)  # the four sites of Phase 3
assert len(P1) == 30 and len(HEAT_REUSE) == 4, (len(P1), HEAT_REUSE)


def _scope(df: pd.DataFrame, all_sites: bool) -> pd.DataFrame:
    if all_sites or "hub" not in df.columns:
        return df
    return df[df.hub.isin(P1)].reset_index(drop=True)


def rcsv(path, all_sites: bool = False, **kw) -> pd.DataFrame:
    """A result table, reduced to the 30 hubs unless all_sites (see the module docstring)."""
    return _scope(pd.read_csv(path, **kw), all_sites)


def rpq(path, all_sites: bool = False) -> pd.DataFrame:
    return _scope(pd.read_parquet(path), all_sites)


def _round(x: float, nd: int) -> float:
    """Half away from zero on the shortest decimal form of x (130.5 -> 131, 2.675 -> 2.68, -0.25 -> -0.3)."""
    return float(Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP))


def fmt(x: float, nd: int = 1) -> str:
    r = _round(x, nd)
    s = f"{r:,.{nd}f}"
    if r == 0:
        s = s.lstrip("-")
    return s.replace("-", MINUS)


def put(key: str, value, source: str, nd: int = 1, text: str | None = None) -> None:
    if text is None:
        text = fmt(float(value), nd) if isinstance(value, (int, float, np.floating, np.integer)) else str(value)
    CLAIMS[key] = {"text": text, "value": value if isinstance(value, (str, int)) else float(value), "source": source}


def weather() -> None:
    s = rcsv(RES / "station_check.csv").dropna(subset=["raw_bias_k"])
    src = "results/station_check.csv"
    put("n_station_hubs", int(len(s)), src + ": hubs with a station", text=str(len(s)))
    assert len(s) == len(P1), "Section 1 says the weather of every hub is corrected to a nearby station"
    put("raw_bias_mean", s.raw_bias_k.mean(), src + ": mean raw_bias_k")
    put("raw_hot99_mean", s.raw_bias_hot99_k.mean(), src + ": mean raw_bias_hot99_k")
    put("raw_hot99_min", s.raw_bias_hot99_k.min(), src + ": min raw_bias_hot99_k (2016-2024, the station's whole record)")
    put("raw_hot99_max", s.raw_bias_hot99_k.max(), src + ": max raw_bias_hot99_k (2016-2024)")
    # 6.1 names the hub of the low end and says its record has a step inside these years
    assert s.loc[s.raw_bias_hot99_k.idxmin(), "hub"] == "singapore", \
        "6.1 says the most negative raw hot-hour bias is Singapore's, read across the step in Seletar's record"
    put("raw_yearmax_mean", s.raw_bias_yearmax_k.mean(), src + ": mean raw_bias_yearmax_k")
    put("lapse_hot99_mean", s.lapse_bias_hot99_k.mean(), src + ": mean lapse_bias_hot99_k")
    put("adj_hot99_mean", s.test_adj_bias_hot99_k.mean(), src + ": mean test_adj_bias_hot99_k (fit 2016-2020, test 2021-2024)")
    put("test_raw_hot99_mean", s.test_raw_bias_hot99_k.mean(), src + ": mean test_raw_bias_hot99_k")
    put("adj_yearmax_mean", s.test_adj_bias_yearmax_k.mean(), src + ": mean test_adj_bias_yearmax_k")
    put("test_raw_yearmax_mean", s.test_raw_bias_yearmax_k.mean(), src + ": mean test_raw_bias_yearmax_k")
    for hub in ("singapore", "marseille", "sydney"):
        r = s[s.hub == hub].iloc[0]
        for c in ("test_hours_station", "test_hours_raw", "test_hours_adj"):
            put(f"{hub}_{c}", int(r[c]), f"{src}: {hub} {c} (hours above 33.5 degC, 2021-2024)", text=f"{int(r[c]):,}")
    t = rcsv(RES / "tail_check_summary.csv").set_index("method")
    src = "results/tail_check_summary.csv"
    put("tail_qm_hours_err", t.loc["qm100", "hours_abs_err_mean"], src + ": qm100 hours_abs_err_mean", nd=0)
    put("tail_raw_hours_err", t.loc["raw", "hours_abs_err_mean"], src + ": raw hours_abs_err_mean", nd=0)
    put("tail_qm_yearmax_mae", t.loc["qm100", "yearmax_mae_k"], src + ": qm100 yearmax_mae_k")
    put("tail_best_yearmax_mae", t.drop(index="raw")["yearmax_mae_k"].min(), src + ": smallest yearmax_mae_k of the mapped variants")
    h = rcsv(RES / "humidity_check_summary.csv").set_index("variant")
    src = "results/humidity_check_summary.csv"
    put("n_humidity_hubs", int(h.loc["raw", "hubs"]), src + ": hubs", text=str(int(h.loc["raw", "hubs"])))
    assert int(h.loc["raw", "hubs"]) == len(P1) and int(t.loc["qm100", "hubs"]) == len(P1), "the weather checks must cover the 30 hubs"
    for v in ("raw", "t_only", "t_and_td"):
        put(f"wb_yearmax_bias_{v}", h.loc[v, "wb_yearmax_bias_k"], f"{src}: {v} wb_yearmax_bias_k", nd=2)
    hd = rcsv(RES / "humidity_check.csv")
    src = "results/humidity_check.csv"
    for hub in ("cairo", "dubai", "hyderabad", "sydney"):
        for v in ("raw", "t_and_td"):
            x = hd[(hd.hub == hub) & (hd.variant == v)].wb_yearmax_bias_k.iloc[0]
            put(f"wb_bias_{hub}_{v}", x, f"{src}: {hub} {v} wb_yearmax_bias_k")
    d = hd[(hd.hub == "dubai") & (hd.variant == "t_and_td")].iloc[0]
    put("dubai_pad_idx_station", d.pad_hours_per_year_station, src + ": dubai pad_hours_per_year_station (mean of the test years 2021-2024)")
    put("dubai_pad_idx_mapped", d.pad_hours_per_year, src + ": dubai t_and_td pad_hours_per_year (fit 2016-2020, test 2021-2024)")
    # the stations of the 30 hubs other than Johannesburg (flagged, described on its own in Section 3.3)
    sc = rcsv(RES / "station_check.csv").dropna(subset=["coverage"])
    # Section 3.3 says how a station hour is built: each report with a valid dry bulb goes to its nearest full hour
    # within 30 minutes (pandas rounds half to even), each hour keeps its nearest report, the first in the file on a
    # tie (stable sort); values coded suspect or erroneous (ISD codes 2, 3, 6, 7) left out
    _isd = (HERE.parents[1] / "pipelines" / "isd_stations.py").read_text(encoding="utf-8")
    assert all(x in _isd for x in ('GOOD_Q = set("01459ACIMPRU")', 'out = out.dropna(subset=["t_c"])', 'dt.round("h")',
                                    "pd.Timedelta(minutes=30)", 'sort_values(["hour", "offset"])', 'drop_duplicates("hour")')),         "Section 3.3 describes the ISD quality filter and the hourly pick of isd_stations.py (nearest hour, half past to the even hour, first of a tie): check it"
    o = sc[sc.hub != "johannesburg"]
    src = "results/station_check.csv: hubs with a station other than johannesburg"
    _n("st_n_other", len(o), src + ", count")
    cov = o.hub.map(_cov_full)
    assert (o.hub.map(_cov_8766) - o.coverage).abs().max() < 5e-4, "the share of hours recomputed from the ISD files differs from station_check.csv"
    _n("st_cov_min", 100 * cov.min(), src + ", smallest share of hours reported 2016-2024, % (full precision, _cov_full)")
    _n("st_cov_max", 100 * cov.max(), src + ", largest share of hours reported 2016-2024, % (full precision, _cov_full)")
    put("st_km_min", o.dist_km.min(), src + ", shortest distance, km")
    put("st_km_max", o.dist_km.max(), src + ", longest distance, km")


def chain() -> None:
    """Ceilings from the model itself (dry air, fans at full speed): T = T_lim - S(rho(T)), solved by
    fixed-point iteration, at sea level and at 1,850 m (standard-atmosphere pressure, as in Figure 1)."""
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from hypocaust_atlas.config import build_chain, load_defaults
    from hypocaust_atlas.core_physics import psychrometrics as psy
    d = load_defaults()
    t_lim = d.rack.t_tcs_max_c - d.rack.dT_ctrl_k
    src = "model: config.build_chain, stack_k at omega 1, dry air, standard-atmosphere pressure"
    for arch, name in (("A", "A_compact"), ("B", "B_baseline"), ("C", "C_oversized")):
        ch = build_chain(d, name, "water")
        for z in (0.0, 1850.0):
            p = 101325.0 * (1.0 - 2.25577e-5 * z) ** 5.25588
            t = 33.0
            for _ in range(50):
                rho = psy.moist_air_density(np.array([t]), np.array([0.0]), np.array([p]))
                t = t_lim - float(ch.stack_k(rho, np.array([1.0]))[0])
            put(f"ceiling_{arch}_{int(z)}", t, f"{src}, z = {z:.0f} m", nd=2 if z == 0 else 1)
        for fl in ("pg35", "eg35"):
            ch = build_chain(d, name, fl)
            t = 33.0
            for _ in range(50):
                rho = psy.moist_air_density(np.array([t]), np.array([0.0]), np.array([101325.0]))
                t = t_lim - float(ch.stack_k(rho, np.array([1.0]))[0])
            put(f"ceiling_{arch}_{fl}", t, f"{src}, sea level, FWS {fl}")
    # robustness of the glycol ceiling of B
    for tag, ov in (("flow095", {"fws_flow_frac": 0.95}), ("flow090", {"fws_flow_frac": 0.90}),
                    ("cdu04", {"cdu_hot_side_share_frac": 0.4}), ("cdu06", {"cdu_hot_side_share_frac": 0.6})):
        ch = build_chain(d, "B_baseline", "pg35", **ov)
        t = 33.0
        for _ in range(50):
            rho = psy.moist_air_density(np.array([t]), np.array([0.0]), np.array([101325.0]))
            t = t_lim - float(ch.stack_k(rho, np.array([1.0]))[0])
        put(f"ceiling_B_pg35_{tag}", t, f"{src}, sea level, FWS pg35, {ov}")
        put(f"ceiling_B_pg35_{tag}_delta", t - CLAIMS["ceiling_B_pg35"]["value"], f"{src}: ceiling_B_pg35_{tag} minus ceiling_B_pg35", nd=2)
    # Reynolds number in the dry-cooler tubes (Section 2.4): fixed property temperature, design velocity
    from hypocaust_atlas.core_physics.fluids import RE_TURB, liquid_props
    c = d.chain
    src = "model: fluids.liquid_props at t_fws_mean_c, Re = rho v d / mu with dc_tube_v_m_s and dc_tube_d_in_m"
    def re_(fl, x, v):
        pr = liquid_props(fl, x, c.t_fws_mean_c)
        return pr.rho_kg_m3 * v * c.dc_tube_d_in_m / pr.mu_pa_s
    put("tube_d_mm", 1000 * c.dc_tube_d_in_m, "configs/canonical_defaults.yaml: dc_tube_d_in_m, mm")
    put("tube_v", c.dc_tube_v_m_s, "configs/canonical_defaults.yaml: dc_tube_v_m_s, m/s")
    put("tube_t_prop", c.t_fws_mean_c, "configs/canonical_defaults.yaml: t_fws_mean_c, degC", nd=0)
    _n("re_tube_water", re_("water", 0.0, c.dc_tube_v_m_s), src + ", water")
    _n("re_tube_pg35", re_("pg", 0.35, c.dc_tube_v_m_s), src + ", 35 % propylene glycol")
    _n("re_tube_pg35_flow090", re_("pg", 0.35, 0.90 * c.dc_tube_v_m_s), src + ", 35 % propylene glycol at 0.9 of the design flow")
    _n("re_tube_sobol_min", re_("pg", 0.40, 0.6), src + ", 40 % propylene glycol at 0.6 m/s (the low corner of Table 3)")
    _n("re_turb", RE_TURB, "src/hypocaust_atlas/core_physics/fluids.py: RE_TURB")
    assert CLAIMS["re_tube_pg35_flow090"]["value"] > RE_TURB, "Section 2.4 says the tube flow is turbulent in every case of Section 6"
    assert CLAIMS["re_tube_sobol_min"]["value"] < RE_TURB, "Section 2.4 says the low corner of Table 3 reaches the transition range"
    # the day of the urban cases: local hours h0 to h1, both included, so from h0:00 to (h1 + 1):00
    from hypocaust_atlas.module1_climate.plant import uhi_offset_k
    h0, h1 = d.uhi_day_hours
    put("uhi_day_from", h0, "configs/canonical_defaults.yaml: uhi_day_hours[0], local hour, included", text=f"{h0:02d}:00")
    put("uhi_day_to", h1 + 1, "configs/canonical_defaults.yaml: uhi_day_hours[1] + 1 (the last day hour is included)",
        text=f"{(h1 + 1) % 24:02d}:00")
    hrs = np.arange(24)
    for cls, day_k, night_k in (("suburban", 1.0, 2.0), ("dense_urban", 1.8, 3.5)):
        off = uhi_offset_k(hrs, d, cls)
        assert np.allclose(off[h0:h1 + 1], day_k) and np.allclose(np.delete(off, range(h0, h1 + 1)), night_k), \
            f"Section 2.4 gives the {cls} offsets as {day_k} degC by day and {night_k} degC in the other hours"
    assert (h1 + 1 - h0) < 16, "Section 2.4 says the day of the urban cases is shorter than the 06:00 to 22:00 of Section 4.1"


def _n(key: str, n, source: str) -> None:
    """A count or a number of hours: rounded half away from zero, thousands separator, Unicode minus."""
    r = int(_round(float(n), 0))
    put(key, r, source, text=fmt(r, 0))


_COV: dict[str, float] = {}


_HOURS_2016_2024 = len(pd.date_range("2016-01-01", "2025-01-01", freq="h", inclusive="left"))  # 78,912: three leap years


def _cov_full(hub: str) -> float:
    """Share of the 78,912 hours of 2016-2024 with a dry-bulb report at the hub's station, at full precision, on the
    whole record. station_check.csv and robustness_stations.csv keep the selection formula of isd_stations.build,
    rows / (9 x 8,766), to 3 decimals, which rounded twice gave 82 % for 81.48 % at Sydney;
    compare with them through _cov_8766. _cov_full itself divides by the true hours, so that no share exceeds
    100 %."""
    if hub not in _COV:
        s = pd.read_parquet(HERE.parents[1] / "data" / "processed" / "isd" / f"{hub}.parquet")
        _COV[hub] = float(((s.index.year >= 2016) & (s.index.year <= 2024)).sum() / _HOURS_2016_2024)
    return _COV[hub]


def _cov_8766(hub: str) -> float:
    """The same share with the divisor of the CSVs, 9 x 8,766 hours, to compare with them."""
    return _cov_full(hub) * _HOURS_2016_2024 / (9 * 8766)


def _names(hubs, s: pd.DataFrame) -> str:
    names = [display_name(x) for x in s.set_index("hub").loc[list(hubs), "name"]]
    if not names:
        return "none"
    return names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]


HUB_KEYS = ("paris", "frankfurt", "london", "amsterdam", "madrid", "milan", "ashburn", "dallas", "phoenix", "riyadh",
            "dubai", "cairo", "hyderabad", "mumbai", "singapore", "johor", "sydney", "saltlake")


def hubs() -> None:
    s = rcsv(RES / "hub_summary.csv")
    src = "results/hub_summary.csv"
    _n("n_hubs", len(s), src + ": rows")
    for c, k in (("I", "I"), ("II-A", "IIA"), ("II-B", "IIB"), ("III-A", "IIIA"), ("III-B", "IIIB")):
        _n(f"n_final_{k}", (s.class_B_final == c).sum(), f"{src}: class_B_final == {c}")
        _n(f"n_station_{k}", (s.class_B == c).sum(), f"{src}: class_B == {c} (station basis, era5land for Olkaria)")
        _n(f"n_classC_{k}", (s.class_C == c).sum(), f"{src}: class_C == {c}")
    obs = s.dropna(subset=["class_B_observed_check"])
    _n("n_obs_hubs", len(obs), src + ": hubs with an observed-basis class")
    no_obs = s[s.class_B_observed_check.isna()].hub
    put("no_obs_hubs", _names(no_obs, s), src + ": hubs without an observed-basis class")
    chg = s[s.class_B_final != s.class_B]
    _n("n_obs_changed", len(chg), src + ": class_B_final != class_B")
    put("obs_changed_hubs", _names(chg.hub, s), src + ": hubs whose final class differs from the station class")
    fin_iib = s[s.class_B_final == "II-B"]
    vol = fin_iib[fin_iib.water_Bpad_p90_l_per_mwh > 150]
    _n("n_iib_volume", len(vol), src + ": final II-B with water_Bpad_p90 > 150 L/MWh")
    put("iib_volume_hubs", _names(vol.hub, s), src + ": final II-B by water volume")
    _n("n_iib_basin_only", len(fin_iib) - len(vol), src + ": final II-B with water <= 150 L/MWh (basin stress only)")
    over = s[s.water_Bpad_p90_l_per_mwh > 150]
    _n("n_water_over150", len(over), src + ": water_Bpad_p90 > 150 L/MWh, any class")
    put("water_over150_hubs", _names(over.hub, s), src + ": hubs above 150 L/MWh")
    b1 = s[(s.bws_ratio > 1.0)]
    _n("n_bws_raw_above1", len(b1), src + ": bws_ratio > 1 (raw Aqueduct ratio, arid basins set to 1.0 excluded)")
    _n("n_bws_high", (s.bws_ratio >= 0.40).sum(), src + ": bws_ratio >= 0.40")
    a = s.aeh_B_p90_h
    _n("n_aeh_zero", (a == 0).sum(), src + ": aeh_B_p90_h == 0")
    put("aeh_zero_hubs", _names(s[a == 0].hub, s), src + ": hubs with aeh_B_p90_h == 0")
    _n("n_aeh_le5", (a <= 5).sum(), src + ": aeh_B_p90_h <= 5")
    _n("n_aeh_ge1000", (a >= 1000).sum(), src + ": aeh_B_p90_h >= 1000")
    put("aeh_ge1000_hubs", _names(s[a >= 1000].hub, s), src + ": hubs with aeh_B_p90_h >= 1000")
    _n("n_aeh_100_1000", ((a > 100) & (a < 1000)).sum(), src + ": 100 < aeh_B_p90_h < 1000")
    _n("aeh_B_p90_median_hubs", a.median(), src + ": median over hubs of aeh_B_p90_h")
    # the dry-only peak deficit against the peak of a series trim chiller
    t = s.ptdf_trim_B_p90_pct
    act_t = s[s.ptdf_B_p90_pct > 0]
    put("trim_over_ptdf_min", (act_t.ptdf_trim_B_p90_pct / act_t.ptdf_B_p90_pct).min(), src + ": min over hubs with a deficit of ptdf_trim_B_p90_pct / ptdf_B_p90_pct", nd=2)
    put("trim_over_ptdf_max", (act_t.ptdf_trim_B_p90_pct / act_t.ptdf_B_p90_pct).max(), src + ": max of that ratio", nd=2)
    _n("trim_B_p90_max", t.max(), src + ": largest ptdf_trim_B_p90_pct, %")
    put("trim_B_p90_max_hub", _names([s.loc[t.idxmax(), "hub"]], s), src + ": its hub")
    put("etrim_over_edef_median", (act_t.etrim_B_p90_mwh_per_mw / act_t.edef_B_p90_mwh_per_mw).median(), src + ": median over hubs with a deficit of etrim / edef, P90 year", nd=2)
    _n("n_ptdf100", (s.ptdf_B_p90_pct >= 99.95).sum(), src + ": ptdf_B_p90_pct = 100")
    put("ptdf100_hubs", _names(s[s.ptdf_B_p90_pct >= 99.95].hub, s), src + ": hubs with ptdf_B_p90_pct = 100")
    _n("n_C_le5", (s.aeh_C_p90_h <= 5).sum(), src + ": aeh_C_p90_h <= 5")
    _n("n_A_le5", (s.aeh_A_p90_h <= 5).sum(), src + ": aeh_A_p90_h <= 5")
    _n("n_chp_any", (s.chp_Bpad_p90_days > 0).sum(), src + ": chp_Bpad_p90_days > 0")
    for hub in HUB_KEYS:
        r = s[s.hub == hub].iloc[0]
        for col, k, nd in (("aeh_B_p90_h", "aehB", 0), ("aeh_B_median_h", "aehBmed", 0), ("aeh_B_max_h", "aehBmax", 0),
                           ("aeh_A_p90_h", "aehA", 0), ("aeh_C_p90_h", "aehC", 0), ("ptdf_B_p90_pct", "ptdfB", 0),
                           ("edef_B_p90_mwh_per_mw", "edefB", 1), ("water_Bpad_p90_l_per_mwh", "waterpad", 0),
                           ("t_wb_max_c", "twbmax", 1), ("bws_ratio", "bws", 2)):
            put(f"{hub}_{k}", float(r[col]), f"{src}: {hub} {col}", nd=nd)
        # BWS at full precision from Aqueduct (hub_summary.csv keeps 3 decimals: Amsterdam's 0.0751547 was stored as
        # 0.075)
        if pd.notna(r.bws_ratio) and pd.notna(AQ.loc[hub, "bws_raw"]):   # arid basins (flag) keep hub_summary's value
            bw_full = float(AQ.loc[hub, "bws_raw"])
            assert abs(bw_full - r.bws_ratio) < 5e-4, f"{hub}: hub_summary bws_ratio differs from Aqueduct"
            put(f"{hub}_bws", bw_full, f"data/processed/aqueduct/hub_bws.csv: {hub} bws_raw (full precision)", nd=2)
        put(f"{hub}_p90year", int(r.p90_year), f"{src}: {hub} p90_year", text=str(int(r.p90_year)))
        for col, k, nd in (("ptdf_trim_B_p90_pct", "trimB", 0), ("etrim_B_p90_mwh_per_mw", "etrimB", 1)):
            put(f"{hub}_{k}", float(r[col]), f"{src}: {hub} {col}", nd=nd)
        put(f"{hub}_class", r.class_B_final, f"{src}: {hub} class_B_final")
        if pd.notna(r.class_B_observed_check):
            for col, k, nd in (("t_max_obs_c", "tmaxobs", 1), ("aeh_B_obs_max_h", "aehBobsmax", 0),
                               ("ptdf_B_obs_max_pct", "ptdfBobsmax", 0), ("aeh_Bpad_obs_p90_h", "aehpadobs", 0),
                               ("aeh_Bpad_obs_max_h", "aehpadobsmax", 0), ("ptdf_Bpad_obs_max_pct", "ptdfpadobsmax", 1),
                               ("t_wb_max_obs_c", "twbmaxobs", 1)):
                put(f"{hub}_{k}", float(r[col]), f"{src}: {hub} {col}", nd=nd)
            put(f"{hub}_obsyears", str(r.obs_years), f"{src}: {hub} obs_years")
    # case effects, station basis, each hub's P90 year, dry plant
    m = rpq(RES / "hub_year_metrics.parquet")
    src = "results/hub_year_metrics.parquet (station basis, each hub's P90 year from hub_summary.csv)"
    st = m[(m.basis == "station")].merge(s[["hub", "p90_year"]], on="hub")
    st = st[st.year == st.p90_year]
    dry = st[st["mode"] == "dry"].pivot_table(index="hub", columns="case", values="aeh_h")
    base = dry["B_water"]
    act = base[base >= 1].index
    _n("n_case_hubs", len(act), src + ": hubs with B_water AEH >= 1 h (case effects are medians over these)")
    _n("n_case_hubs50", (base >= 50).sum(), src + ": hubs with B_water AEH >= 50 h (ratios are medians over these)")
    for case in ("A_water", "C_water", "B_pg35", "B_eg35", "B_catalog_dc", "B_recirc_layout", "B_curfew5", "B_curfew10",
                 "B_suburban", "B_dense_urban", "B_realistic"):
        d = (dry.loc[act, case] - base[act])
        _n(f"case_{case}_med_add", d.median(), f"{src}: median over hubs of AEH({case}) - AEH(B_water), dry")
        big_base = base[base >= 50].index
        rel = (dry.loc[big_base, case] / base[big_base])
        put(f"case_{case}_med_ratio", rel.median(),
            f"{src}: median over the hubs with AEH(B_water) >= 50 h of AEH({case}) / AEH(B_water), dry",
            nd=2 if rel.median() < 0.5 else 1)   # two decimals for a small ratio (C: 0.15, not 0.1)
        big = d.idxmax()
        _n(f"case_{case}_max_add", d.max(), f"{src}: largest AEH({case}) - AEH(B_water), at {big}")
        put(f"case_{case}_max_hub", _names([big], s), f"{src}: hub with the largest increase for {case}")
    # 6.3 names the cases whose largest increases are at the humid tropical hubs
    for case in ("A_water", "B_catalog_dc", "B_pg35", "B_eg35", "B_recirc_layout"):
        assert set((dry[case] - base).nlargest(2).index) == {"mumbai", "singapore"}, \
            f"6.3 says the largest increases in hours with {case} are at the humid tropical hubs (Mumbai and Singapore)"
    big_base = base[base >= 50].index
    fl = s.set_index("hub").loc[big_base, "fluid_realistic"]
    _n("n_case50_water", (fl == "water").sum(), src + ": hubs with AEH(B_water) >= 50 h whose realistic coolant is water")
    assert (dry.loc[fl[fl == "water"].index, "B_realistic"] == base[fl[fl == "water"].index]).all(), \
        "6.3 says the realistic case keeps water at those hubs (factor 1)"
    for hub in ("singapore", "mumbai", "johor", "paris", "madrid", "phoenix", "hyderabad"):
        for case in ("B_curfew10", "B_dense_urban", "B_suburban", "B_catalog_dc", "B_pg35", "B_recirc_layout"):
            _n(f"{hub}_{case}", dry.loc[hub, case], f"{src}: {hub} AEH {case}, dry")
    _n("n_realistic_glycol", (dry.loc[act, "B_realistic"] != base[act]).sum(),
       src + ": hubs where B_realistic (glycol where Tmin <= 0 degC) differs from B_water")
    ad = st[st["mode"] == "ad"].pivot_table(index="hub", columns="case", values="aeh_h")
    for case in ("B_wetted_pad", "B_ro_misting", "C_wetted_pad"):
        _n(f"pad_{case}_n_nonzero_p90", (ad[case] > 0).sum(), f"{src}: hubs with AEH > 0 with {case}, P90 year")
    allad = m[(m.basis == "station") & (m["mode"] == "ad")]
    src2 = "results/hub_year_metrics.parquet (station basis, all years 2000-2025, pre-cooler on)"
    for case, k in (("B_wetted_pad", "pad"), ("B_ro_misting", "mist")):
        g = allad[allad.case == case]
        _n(f"{k}_aeh_max_any", g.aeh_h.max(), f"{src2}: max AEH with {case}, at {g.loc[g.aeh_h.idxmax(), 'hub']}")
        _n(f"{k}_years_nonzero", (g.aeh_h > 0).sum(), f"{src2}: hub-years with AEH > 0 with {case}")
    wm = st[(st["mode"] == "ad")].pivot_table(index="hub", columns="case", values="water_l_per_mwh_it")
    for hub in ("phoenix", "riyadh", "dubai", "hyderabad", "madrid", "dallas", "cairo"):
        _n(f"{hub}_watermist", wm.loc[hub, "B_ro_misting"], f"{src}: {hub} water with B_ro_misting, P90 year")
        _n(f"{hub}_waterCpad", wm.loc[hub, "C_wetted_pad"], f"{src}: {hub} water with C_wetted_pad, P90 year")


def realistic() -> None:
    s = rcsv(RES / "hub_summary.csv")
    if "class_R_final" not in s:
        raise FileNotFoundError(2, "no class_R_final", "results/hub_summary.csv (class_R_final)")
    src = "results/hub_summary.csv (B_realistic and B_realistic_pad)"
    _n("n_glycol_hubs", (s.fluid_realistic == "pg35").sum(), src + ": fluid_realistic == pg35")
    _n("n_R_class_changed", (s.class_R_final != s.class_B_final).sum(), src + ": class_R_final != class_B_final")
    _n("n_R_water_over150", (s.water_Rpad_p90_l_per_mwh > 150).sum(), src + ": water_Rpad_p90 > 150 L/MWh")
    put("R_water_over150_hubs", _names(s[s.water_Rpad_p90_l_per_mwh > 150].hub, s), src + ": hubs above 150 L/MWh")
    _n("n_R_pad_aeh_p90_nonzero", (s.aeh_Rpad_p90_h > 0).sum(), src + ": aeh_Rpad_p90_h > 0")
    r = s[s.aeh_Rpad_p90_h > 0]
    if len(r):
        put("R_pad_aeh_p90_hubs", _names(r.hub, s), src + ": hubs with aeh_Rpad_p90_h > 0")
        _n("R_pad_aeh_p90_max", r.aeh_Rpad_p90_h.max(), src + ": max aeh_Rpad_p90_h")
        put("R_pad_ptdf_p90_max", r.ptdf_Rpad_p90_pct.max(), src + ": max ptdf_Rpad_p90_pct")
    for hub in ("phoenix", "riyadh", "dubai", "dallas", "madrid", "hyderabad", "saltlake", "cairo", "paris"):
        x = s[s.hub == hub].iloc[0]
        _n(f"{hub}_waterRpad", x.water_Rpad_p90_l_per_mwh, f"{src}: {hub} water_Rpad_p90_l_per_mwh ({x.fluid_realistic})")
        put(f"{hub}_fluid", "35 % propylene glycol" if x.fluid_realistic == "pg35" else "water", f"{src}: {hub} fluid_realistic")
    x = rpq(RES / "hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet")
    src2 = "results/hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet"
    for basis in ("station", "observed"):
        g = x[(x.basis == basis) & (x.case == "B_realistic_pad") & (x["mode"] == "ad")]
        i = g.aeh_h.idxmax()
        _n(f"R_pad_aeh_max_any_{basis}", g.aeh_h.max(), f"{src2}: {basis}, max AEH with B_realistic_pad over all years, at {g.loc[i, 'hub']} {g.loc[i, 'year']}")
        put(f"R_pad_aeh_max_any_{basis}_hub", _names([g.loc[i, "hub"]], s), f"{src2}: hub of that maximum")
        _n(f"R_pad_hubs_nonzero_{basis}", g[g.aeh_h > 0].hub.nunique(), f"{src2}: {basis}, hubs with any year AEH > 0 with B_realistic_pad")


def peaks() -> None:
    """Peak deficit, like for like: the station basis and the observed basis over the same years."""
    m = rpq(RES / "hub_year_metrics.parquet")
    s = rcsv(RES / "hub_summary.csv")
    src = "results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over the observed years"
    b = m[(m.case == "B_water") & (m["mode"] == "dry")]
    rows = []
    for hub, g in b.groupby("hub"):
        ob = g[g.basis == "observed"]
        if ob.empty:
            continue
        st = g[(g.basis == "station") & g.year.isin(ob.year)]
        rows.append({"hub": hub, "st": st.ptdf_max_pct.max(), "ob": ob.ptdf_max_pct.max(),
                     "st_aeh": st.aeh_h.max(), "ob_aeh": ob.aeh_h.max(), "st_t": st.t_site_max_c.max(), "ob_t": ob.t_site_max_c.max()})
    d = pd.DataFrame(rows).set_index("hub")
    act = d[d.ob > 0]
    _n("n_peak_hubs", len(act), src + ": hubs with an observed deficit")
    put("peak_ob_minus_st_median", (act.ob - act.st).median(), src + ": median over those hubs of observed minus station PTDF, points", nd=0)
    _n("n_peak_ob_higher", (act.ob > act.st + 0.5).sum(), src + ": hubs where the observed PTDF is higher by more than 0.5 point")
    put("tmax_ob_minus_st_median", (d.ob_t - d.st_t).median(), src + ": median over hubs of observed minus station yearly-maximum dry bulb, same years")
    for hub in ("paris", "frankfurt", "london", "ashburn", "madrid", "milan", "singapore"):
        put(f"{hub}_ptdf_st_obsyears", d.loc[hub, "st"], f"{src}: {hub}, station basis", nd=0)
        put(f"{hub}_ptdf_ob", d.loc[hub, "ob"], f"{src}: {hub}, observed basis", nd=0)
        _n(f"{hub}_aeh_st_obsyears_max", d.loc[hub, "st_aeh"], f"{src}: {hub}, station basis max AEH over the observed years")


SOBOL_HUBS = ("paris", "madrid", "phoenix", "singapore")
DESIGN = ("cdu_approach_des_k", "dc_approach_des_k", "recirc_des_k", "dT_air_des_k", "dc_beta_air_frac", "dc_m_air",
          "dc_tube_v_m_s", "pg_mass_frac", "curfew_db", "dT_ctrl_k")
SHORT = {"cdu_approach_des_k": "cdu", "dc_approach_des_k": "dc", "recirc_des_k": "recirc", "dT_air_des_k": "dtair",
         "dc_beta_air_frac": "beta", "dc_m_air": "mair", "dc_tube_v_m_s": "tubev", "pg_mass_frac": "pg",
         "curfew_db": "curfew", "site_offset_k": "offset", "dT_ctrl_k": "ctrl", "hub": "hub", "t_lim_c": "tlim"}
MSHORT = {"aeh_h": "aeh", "e_def": "edef", "ptdf_pct": "ptdf", "log1p_aeh": "logaeh", "rank_e_def": "rankedef"}


def sobol() -> None:
    meta = json.loads((RES / "sobol_meta.json").read_text(encoding="utf-8"))
    n, n_per_hub = int(meta["n"]), int(meta["samples_per_hub"])
    assert n * (meta["d"] + 2) == n_per_hub and meta["d"] == 11, "sample count is not N (D + 2) with D = 11"
    assert sorted(meta["pooled_hubs"]) == sorted(P1), "the pooled Sobol run is not over the 30 hubs"
    _n("sobol_n", n, f"results/sobol_meta.json: {n_per_hub} samples per hub = N (D + 2), D = 11 inputs")
    _n("sobol_runs_per_hub", n_per_hub, "results/sobol_meta.json: samples per hub")
    _n("sobol_pooled_n_hubs", len(meta["pooled_hubs"]), "results/sobol_meta.json: hubs of the pooled runs")
    d = rcsv(RES / "sobol_per_hub.csv")
    src = "results/sobol_per_hub.csv"
    for (hub, metric), g in d.groupby(["hub", "metric"]):
        if hub not in SOBOL_HUBS or g.ST.isna().all():
            continue
        for _, r in g.iterrows():
            put(f"st_{hub}_{MSHORT[metric]}_{SHORT[r.input]}", r.ST, f"{src}: {hub} {metric} ST of {r.input}", nd=2)
        put(f"st_{hub}_{MSHORT[metric]}_maxconf", g.ST_conf.max(), f"{src}: {hub} {metric} largest 95 % half-width of ST", nd=2)
    ph = d[(d.hub == "phoenix") & (d.metric == "ptdf_pct")]
    put("phoenix_ptdf_constant", str(ph.note.dropna().iloc[0]) if ph.note.notna().any() else "",
        f"{src}: phoenix ptdf_pct note")
    a = d[d.metric == "aeh_h"].dropna(subset=["ST"])
    top = a.loc[a.groupby("hub").ST.idxmax()]
    _n("n_sobol_hubs_dc_top", (top.input == "dc_approach_des_k").sum(), f"{src}: hubs where dc_approach has the largest ST of AEH")
    _n("n_sobol_hubs", a.hub.nunique(), f"{src}: hubs")
    sub = a[a.input == "dc_approach_des_k"]
    put("st_aeh_dc_min", sub.ST.min(), f"{src}: min over hubs of ST(AEH) of dc_approach", nd=2)
    put("st_aeh_dc_max", sub.ST.max(), f"{src}: max over hubs of ST(AEH) of dc_approach", nd=2)
    for inp in ("dT_air_des_k", "dc_m_air", "dc_tube_v_m_s"):
        put(f"st_aeh_{SHORT[inp]}_max", a[a.input == inp].ST.max(), f"{src}: max over hubs of ST(AEH) of {inp}", nd=3)
    mt = json.loads((RES / "sobol_meta_tlim.json").read_text(encoding="utf-8"))
    assert sorted(mt["pooled_hubs"]) == sorted(P1), "the pooled Sobol run with T_lim is not over the 30 hubs"
    assert int(mt["n"]) == n, "the pooled Sobol run with T_lim has another base sample count than Section 5 states"
    for f, tag in (("sobol_pooled.csv", "pool"), ("sobol_pooled_tlim.csv", "tlim")):
        p = rcsv(RES / f, all_sites=True)   # one pooled row set over the 30 hubs ("hub" holds "pooled"); not a per-hub table
        assert set(p.hub) == {{"pool": "pooled", "tlim": "pooled_tlim"}[tag]}, f"{f}: unexpected rows"
        src = f"results/{f}"
        for _, r in p.iterrows():
            put(f"{tag}_{MSHORT[r.metric]}_{SHORT[r.input]}_st", r.ST, f"{src}: {r.metric} ST of {r.input}", nd=2)
            put(f"{tag}_{MSHORT[r.metric]}_{SHORT[r.input]}_s1", r.S1, f"{src}: {r.metric} S1 of {r.input}", nd=2)
            put(f"{tag}_{MSHORT[r.metric]}_{SHORT[r.input]}_conf", r.ST_conf, f"{src}: {r.metric} ST 95 % half-width of {r.input}", nd=2)


def jing() -> None:
    """Comparison with Jing (2026): outputs of jing_compare/ (written to literature/jing2026/compare_out)
    and Jing's own loop_design_sobol.csv."""
    out = JING_OUT
    o = rcsv(out / "ours.csv")
    j = rcsv(out / "jing.csv")
    v = rcsv(out / "variance.csv")
    src = "results/jing/ours.csv"
    _n("jing_n_hubs", o.hub.nunique(), src + ": our hubs matched to a Jing site")
    _n("jing_n_sites", o.jing_site.nunique(), src + ": Jing sites matched")
    b = o[(o.case == "B_water") & (o.basis == "station")]
    put("jing_ceilB_min", b.ceiling_min_c.min(), src + ": min ceiling_min_c of B_water, station basis")
    put("jing_ceilB_max", b.ceiling_min_c.max(), src + ": max ceiling_min_c of B_water, station basis")
    s41 = j[(j.S == 41) & (j.eps == 0.6)]
    src = "results/jing/jing.csv"
    for eps in (0.6, 0.72, 0.85):
        put(f"jing_thr_41_{int(eps * 100)}", j[(j.S == 41) & (j.eps == eps)].threshold_c.iloc[0],
            f"{src}: threshold_c at S 41, eps {eps} (S + 10 - 10/eps)")
    for hub in ("phoenix", "saltlake", "cheyenne", "johor", "frankfurt", "tokyo"):
        r = b[b.hub == hub].iloc[0]
        _n(f"jing_{hub}_ours_h", r.aeh_mean_h_per_yr, f"results/jing/ours.csv: {hub} B_water station aeh_mean_h_per_yr (2013-2024)")
        x = s41[s41.hub == hub].iloc[0]
        _n(f"jing_{hub}_his_h", float(str(x.jing_hours_per_yr_proxy).strip("[]")),
           f"{src}: {hub} jing_hours_per_yr_proxy at S 41, eps 0.60 (the study's own weather)")
        _n(f"jing_{hub}_hisformula_ourweather_h", x.jingformula_hours_per_yr_stn_basis,
           f"{src}: {hub} hours above the study's threshold on our station-basis weather, S 41, eps 0.60")
    src = "results/jing/variance.csv"
    r = v[v.output == "ptdf (station 2013-2024)"].iloc[0]
    put("jing_ours_clim_s1", r.climate_S1, src + ": ours ptdf station climate_S1", nd=2)
    put("jing_ours_clim_st", r.climate_ST, src + ": ours ptdf station climate_ST", nd=2)
    put("jing_ours_des_s1", r.design_S1, src + ": ours ptdf station design_S1 (archetype)", nd=2)
    _n("jing_ours_n", r.n_sites, src + ": ours ptdf station n_sites")
    r = v[v.output.str.contains("S = 41 only")].iloc[0]
    put("jing_own41_clim_s1", r.climate_S1, src + ": the study's liquid loop at S 41 only, climate_S1 (our calculation)", nd=2)
    put("jing_own41_eps_s1", r.design_S1, src + ": the study's liquid loop at S 41 only, eps S1 (our calculation)", nd=2)
    _n("jing_own_n", r.n_sites, src + ": Jing's equal-weight (z) sites")
    zs = rcsv(list(JING_X.rglob("plant_sites.csv"))[0])
    zs = zs[zs.w_z > 0]
    assert len(zs) == r.n_sites, "variance.csv and Jing's plant_sites.csv disagree on the z sites"
    hubz = zs.site.str.startswith("Hub ")
    _n("jing_own_n_hubs", hubz.sum(), "Jing (2026) data/derived/plant/plant_sites.csv: w_z > 0 and site named 'Hub ...' (data-center hubs)")
    _n("jing_own_n_zone", (~hubz).sum(), "Jing (2026) data/derived/plant/plant_sites.csv: w_z > 0, climate-zone cities")
    ld = list(JING_X.rglob("loop_design_sobol.csv"))[0]
    g = rcsv(ld)
    g = g[(g.group == "op") & (g.weights == "base") & (g.S_levels == "S35-44")].iloc[0]
    src = "Jing (2026) data/derived/analysis/loop_design_sobol.csv, group op, base, S35-44"
    put("jing_own_loop_s1", g["G_S1_loop design"], src + ": G_S1_loop design", nd=2)
    put("jing_own_clim_s1", g["G_S1_climate"], src + ": G_S1_climate", nd=2)


EVENT_HUBS = ("paris", "ashburn", "phoenix", "dubai")
TZ = {"paris": "Europe/Paris", "ashburn": "America/New_York", "phoenix": "America/Phoenix", "dubai": "Asia/Dubai"}


def events() -> None:
    f = rcsv(FIG / "fig4_heat_events_data.csv", parse_dates=["timestamp_utc"])
    src = "figures/out/fig4_heat_events_data.csv (observed basis, 14 days around the hottest hour of 2016-2024)"
    for hub in EVENT_HUBS:
        g = f[f.hub == hub]
        i = g.t_amb_c.idxmax()
        ts = g.loc[i, "timestamp_utc"].tz_convert(TZ[hub])
        put(f"ev_{hub}_date", f"{ts.day} {ts.strftime('%B %Y')}", f"{src}: {hub} local date of the hottest hour")
        put(f"ev_{hub}_tmax", g.t_amb_c.max(), f"{src}: {hub} max t_amb_c")
        put(f"ev_{hub}_twb_at_max", g.loc[i, "t_wb_c"], f"{src}: {hub} t_wb_c at the hottest hour")
        put(f"ev_{hub}_ceil_at_max", g.loc[i, "ceiling_c"], f"{src}: {hub} ceiling_c at the hottest hour")
        put(f"ev_{hub}_fmin", g.f_pct.min(), f"{src}: {hub} min f_pct", nd=0)
        _n(f"ev_{hub}_hours", (g.f_pct < 100).sum(), f"{src}: {hub} hours with f_pct < 100 in the window")
        _n(f"ev_{hub}_hours_curfew", (g.f_curfew10_pct < 100).sum(), f"{src}: {hub} hours with f_curfew10_pct < 100")
        put(f"ev_{hub}_twbmax", g.t_wb_c.max(), f"{src}: {hub} max t_wb_c in the window")
        lt = g.timestamp_utc.dt.tz_convert(TZ[hub])
        night = (lt.dt.hour >= 22) | (lt.dt.hour < 6)
        short = g.f_pct < 100
        _n(f"ev_{hub}_days", lt[short].dt.date.nunique(), f"{src}: {hub} local days with f_pct < 100")
        _n(f"ev_{hub}_night_short", (short & night).sum(), f"{src}: {hub} hours 22:00-06:00 local with f_pct < 100")
        _n(f"ev_{hub}_night_hours", night.sum(), f"{src}: {hub} hours 22:00-06:00 local in the window")
        _n(f"ev_{hub}_curfew_extra_night", ((g.f_curfew10_pct < 100) & ~short & night).sum(),
           f"{src}: {hub} hours added by the 10 dB cut that fall 22:00-06:00")
    m = rpq(RES / "hub_year_metrics.parquet")
    o = m[(m.basis == "observed") & (m.case == "B_water") & (m["mode"] == "dry")]
    src = "results/hub_year_metrics.parquet (observed basis, B_water, dry): max chp_days over 2016-2024"
    for hub in EVENT_HUBS:
        oh = o[o.hub == hub]
        _n(f"ev_{hub}_chp_dry", oh.chp_days.max(), f"{src}: {hub}")
        # the year(s) of that longest run, which need not be the year of Figure 4
        put(f"ev_{hub}_chp_years", _years(oh[oh.chp_days == oh.chp_days.max()].year), f"{src}: {hub}, observed years with that longest run")
    # 6.4: "the same maximum was reached in two years at {{ev_tie_text}}; we show the first" (same rule as
    # ev_tie_text: years within 0.05 degC of the observed maximum).
    for hub in EVENT_HUBS:
        yearly = o[o.hub == hub].set_index("year").t_site_max_c
        t = sorted(int(y) for y in yearly[yearly >= yearly.max() - 0.05].index)
        assert len(t) <= 2, f"the text says a tied maximum falls in two years, found {t} at {hub}"
        peak = f.loc[f[f.hub == hub].t_amb_c.idxmax(), "timestamp_utc"]
        assert peak.year == t[0], f"the text says Figure 4 shows the first year of the maximum, not so at {hub}"


def global_screen() -> None:
    """The global 0.25-degree screen: only from results/global_summary.json, which global_summary.py
    writes only when all ten years 2016-2025 are present."""
    g = json.loads((RES / "global_summary.json").read_text(encoding="utf-8"))
    if g["n_years"] != 10:
        raise SystemExit("global_summary.json is not the full 2016-2025 run")
    src = "results/global_summary.json"
    put("global_n_cells", g["n_cells"], src + ": n_cells", text=f"{g['n_cells']:,}")
    for c in ("B_water", "A_water", "C_water", "B_pg35"):
        for k in ("share_aeh_eq0", "share_aeh_le5", "share_aeh_le44", "share_aeh_100_1000", "share_aeh_gt1000",
                  "share_ptdf100_anyyear", "share_aeh_worst_le5"):
            put(f"g_{c}_{k}", g[f"{c}_{k}"], f"{src}: {c}_{k} (% of screened land area)", nd=0)
    for b in ("era5land", "station"):
        for k in ("n", "n_active", "n_global_lower", "n_global_higher", "n_ptdf_lower"):
            v = int(g[f"cmp_{b}_{k}"])
            put(f"gcmp_{b}_{k}", v, f"{src}: cmp_{b}_{k}", text=str(v))
        put(f"gcmp_{b}_ratio", g[f"cmp_{b}_ratio_median"], f"{src}: cmp_{b}_ratio_median ((global+1)/(hub+1))", nd=2)
    put("gcmp_dist_med", g["cmp_dist_km_median"], src + ": cmp_dist_km_median", nd=0)
    put("gcmp_dist_max", g["cmp_dist_km_max"], src + ": cmp_dist_km_max", nd=0)
    c = rcsv(RES / "global_hub_compare.csv").set_index("hub")
    src = "results/global_hub_compare.csv"
    for hub in ("mumbai", "singapore", "johor", "sydney", "marseille", "phoenix", "paris", "dubai"):
        for col in ("global_aeh_med", "era5land_aeh_med", "station_aeh_med"):
            if pd.notna(c.loc[hub, col]):
                put(f"g_{hub}_{col}", c.loc[hub, col], f"{src}: {hub} {col} (B water dry, median 2016-2025)", nd=0)


def freshness() -> None:
    """The weather checks must be newer than the ERA5-Land files they read."""
    era = HERE.parents[1] / "data" / "processed" / "era5land_hourly"
    newest = max(p.stat().st_mtime for p in era.glob("*.parquet"))
    for f in ("station_check.csv", "tail_check_summary.csv", "humidity_check_summary.csv", "humidity_check.csv",
              "hub_year_metrics.parquet", "hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet",
              "hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet", "hub_summary.csv",
              "sobol_per_hub.csv", "sobol_pooled.csv", "sobol_pooled_tlim.csv", "global_hub_compare.csv",
              "futures_year_metrics.parquet", "robustness_plant.csv", "robustness_plant_classes.csv",
              "sobol_meta.json", "sobol_meta_tlim.json", "robustness_stations.csv", "seletar_step.csv", "seletar_step_monthly.csv",
              "sobol_per_hub_water.csv", "sobol_meta_water.json", "robustness_isd_filter.csv",
              "robustness_isd_filter_dubai.csv"):
        if (RES / f).stat().st_mtime < newest:
            raise SystemExit(f"results/{f} is older than the newest ERA5-Land hub file: rerun its script first")
    # the simulated results must also be newer than the model code
    code = max(p.stat().st_mtime for p in (HERE.parents[1] / "src" / "hypocaust_atlas").rglob("*.py"))
    for f in ("hub_year_metrics.parquet", "hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet",
              "hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet", "hub_summary.csv", "sobol_per_hub.csv",
              "sobol_pooled.csv", "sobol_pooled_tlim.csv", "futures_year_metrics.parquet", "robustness_plant.csv",
              "global_hub_compare.csv", "sobol_per_hub_water.csv", "robustness_plant_classes.csv", "robustness_stations.csv",
              "robustness_isd_filter.csv", "robustness_isd_filter_dubai.csv"):
        if (RES / f).stat().st_mtime < code:
            raise SystemExit(f"results/{f} is older than the model code in src/: rerun its script first")


def _span(hours: list[int]) -> str:
    """'22:00 and 03:00' for the local hours 22, 23, 0, 1, 2 (start of the first, end of the last)."""
    h = sorted(set(hours), key=lambda x: (x - 12) % 24)
    return f"{h[0]:02d}:00 and {(h[-1] + 1) % 24:02d}:00"


def _years(ys) -> str:
    ys = [str(int(y)) for y in sorted(ys)]
    return ys[0] if len(ys) == 1 else ", ".join(ys[:-1]) + " and " + ys[-1]


def keys_for_text_1() -> None:
    """Keys added so that sentences of the text print computed values."""
    s = rcsv(RES / "station_check.csv").dropna(subset=["raw_bias_k"])
    src = "results/station_check.csv"
    _n("n_raw_hot99_cold", (s.raw_bias_hot99_k < 0).sum(), src + ": hubs with raw_bias_hot99_k < 0")
    _n("n_raw_mean_warm", (s.raw_bias_k > 0).sum(), src + ": hubs with raw_bias_k > 0 (mean bias warm)")
    put("raw_yearmax_low", -s.raw_bias_yearmax_k.mean(), src + ": minus the mean raw_bias_yearmax_k")
    t = rcsv(RES / "tail_check_summary.csv").set_index("method")
    src = "results/tail_check_summary.csv"
    for m, k in (("qm100", "qm"), ("qm_max", "qmmax")):
        put(f"tail_{k}_yearmax_mae2", t.loc[m, "yearmax_mae_k"], f"{src}: {m} yearmax_mae_k", nd=2)
        put(f"tail_{k}_yearmax_bias", t.loc[m, "yearmax_bias_k"], f"{src}: {m} yearmax_bias_k")
    hd = rcsv(RES / "humidity_check.csv")
    src = "results/humidity_check.csv"
    for hub in ("london", "saltlake"):
        for v in ("raw", "t_and_td"):
            put(f"wb_bias_{hub}_{v}", hd[(hd.hub == hub) & (hd.variant == v)].wb_yearmax_bias_k.iloc[0],
                f"{src}: {hub} {v} wb_yearmax_bias_k")
    raw = hd[hd.variant == "raw"].set_index("hub").wb_yearmax_bias_k.abs().sort_values(ascending=False)
    put("wb_top3_raw", ", ".join(raw.index[:3]), src + ": three largest |raw wb_yearmax_bias_k| (check of the text)")

    sm = rcsv(RES / "hub_summary.csv")
    src = "results/hub_summary.csv"
    _n("n_p90_tie_zero", (sm.cddh_B_p90_kh == 0).sum(), src + ": hubs with cddh_B_p90_kh == 0 (P90 year is a tie-break)")
    # Section 5 names them (their Sobol year is the tie-break year, not a warm year)
    tie = sm[sm.cddh_B_p90_kh == 0].hub
    put("p90_tiebreak_hubs", _names(tie, sm), src + ": hubs whose P90 year is a tie-break (cddh_B_p90_kh == 0)")
    m0 = rpq(RES / "hub_year_metrics.parquet")
    z = m0[(m0.basis == "station") & (m0.case == "B_water") & (m0["mode"] == "dry") & m0.hub.isin(tie)]
    assert len(z) == 26 * len(tie) and (z.cddh_kh == 0).all(), \
        "Section 5 says the tie-break hubs have no deficit with B and water in any year"
    x = sm.set_index("hub")
    put("london_waterpad2", x.loc["london", "water_Bpad_p90_l_per_mwh"], src + ": london water_Bpad_p90_l_per_mwh", nd=2)
    _n("marseille_aehB", x.loc["marseille", "aeh_B_p90_h"], src + ": marseille aeh_B_p90_h")
    _n("marseille_aehBobsmax", x.loc["marseille", "aeh_B_obs_max_h"], src + ": marseille aeh_B_obs_max_h")
    iib = sm[sm.class_B_final == "II-B"]
    _n("n_iib_all", len(iib), src + ": final II-B")
    _n("n_iib_by_basin", iib.iib_by_basin.astype(bool).sum(), src + ": final II-B with iib_by_basin")

    m = rpq(RES / "hub_year_metrics.parquet")
    src = "results/hub_year_metrics.parquet"
    ob = m[(m.basis == "observed") & (m.case == "B_water") & (m["mode"] == "dry")]
    st = m[(m.basis == "station") & (m.case == "B_water") & (m["mode"] == "dry")]
    for hub in ("singapore", "marseille"):
        o = ob[ob.hub == hub].set_index("year")
        t2 = st[(st.hub == hub) & st.year.isin(o.index)].set_index("year")
        put(f"{hub}_obsyears_text", f"{o.index.min()} to {o.index.max()}", f"{src}: {hub} observed years")
        _n(f"{hub}_aeh_obs_sum", o.aeh_h.sum(), f"{src}: {hub} sum of observed AEH over its observed years")
        _n(f"{hub}_aeh_st_sum_obsyears", t2.aeh_h.sum(), f"{src}: {hub} sum of station-basis AEH over the observed years")
        _n(f"{hub}_n_obs_years_higher", (o.aeh_h > t2.aeh_h).sum(), f"{src}: {hub} observed years with more AEH than the station basis")
        put(f"{hub}_st_obs_ratio", t2.aeh_h.sum() / o.aeh_h.sum(), f"{src}: {hub} station-basis AEH over observed AEH, observed years", nd=1)
        # 6.1 says these years run without a gap and are also fit years (an in-sample check)
        from run_hubs import station_years
        f0, f1 = station_years(hub)
        assert list(o.index) == list(range(o.index.min(), o.index.max() + 1)), f"6.1 prints {hub}'s observed years as one span"
        assert f0 <= o.index.min() and o.index.max() <= f1, f"6.1 says {hub}'s observed years are fit years of its mapping"
    sg_o = ob[ob.hub == "singapore"].set_index("year").aeh_h
    sg_s = st[st.hub == "singapore"].set_index("year").aeh_h
    yr = int((sg_o - sg_s.reindex(sg_o.index)).idxmax())
    put("singapore_obs_upyear", str(yr), f"{src}: singapore year with the largest observed excess over the station basis")
    _n("singapore_obs_upyear_obs", sg_o[yr], f"{src}: singapore observed AEH in that year")
    _n("singapore_obs_upyear_st", sg_s[yr], f"{src}: singapore station-basis AEH in that year")
    a = x.loc["amsterdam"]
    oy = int(a.obs_p90_year)
    am = ob[ob.hub == "amsterdam"].set_index("year")
    put("amsterdam_obs_p90year", str(oy), src + ": amsterdam obs_p90_year (hub_summary)")
    _n("amsterdam_aeh_obs_p90", am.loc[oy, "aeh_h"], f"{src}: amsterdam observed AEH in {oy}")
    _n("amsterdam_ptdf_obs_p90", am.loc[oy, "ptdf_max_pct"], f"{src}: amsterdam observed PTDF in {oy}")
    # the two bases in the same year (the observed P90 year)
    ast = st[st.hub == "amsterdam"].set_index("year")
    _n("amsterdam_aeh_st_obsp90", ast.loc[oy, "aeh_h"], f"{src}: amsterdam station-basis AEH in the observed P90 year {oy}")
    _n("amsterdam_ptdf_st_obsp90", ast.loc[oy, "ptdf_max_pct"], f"{src}: amsterdam station-basis PTDF in the observed P90 year {oy}")
    assert ast.loc[oy, "aeh_h"] >= am.loc[oy, "aeh_h"], \
        "6.5 says the station basis gives at least as many hours as the station's own hours in Amsterdam's observed P90 year"
    assert _round(ast.loc[oy, "ptdf_max_pct"], 0) < _round(am.loc[oy, "ptdf_max_pct"], 0), \
        "6.5 says the station basis gives a smaller peak deficit in that year"
    assert a.aeh_B_p90_h < am.loc[oy, "aeh_h"],         "6.5 says the gap in hours at Amsterdam comes from the choice of the warm year (station P90 year below the observed P90 year)"
    ym = int(am.aeh_h.idxmax())
    put("amsterdam_obs_maxyear", str(ym), f"{src}: amsterdam observed year with the most AEH")
    pad = m[(m.basis == "observed") & (m.case == "B_wetted_pad") & (m["mode"] == "ad") & (m.hub == "dubai")].set_index("year")
    dy = int(x.loc["dubai", "obs_p90_year"])
    put("dubai_obs_p90year", str(dy), src + ": dubai obs_p90_year")
    put("dubai_padobs_maxyear", str(int(pad.aeh_h.idxmax())), f"{src}: dubai observed year with the most AEH with the pad")
    _n("dubai_padobs_years_le7", (pad.aeh_h <= 7).sum(), f"{src}: dubai observed years with at most 7 h with the pad")
    _n("dubai_padobs_n_years", len(pad), f"{src}: dubai observed years")

    assert int((sm.class_B_final == "II-B").sum()) == int(iib.iib_by_basin.astype(bool).sum()),         "the text says every II-B site is II-B by basin stress"


def misting() -> None:
    """Misting effectiveness cases (run_hubs.py --cases B_ro_misting_e50,B_ro_misting_e80)."""
    sm = rcsv(RES / "hub_summary.csv")
    m = rpq(RES / "hub_year_metrics.parquet")
    e = rpq(RES / "hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet")
    e_src = "results/hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet (pre-cooler on)"
    srcs = {"e50": e_src, "e70": "results/hub_year_metrics.parquet (case B_ro_misting, pre-cooler on)", "e80": e_src}
    base = m[(m.case == "B_ro_misting") & (m["mode"] == "ad")]
    for tag, g in (("e50", e[(e.case == "B_ro_misting_e50") & (e["mode"] == "ad")]),
                   ("e70", base), ("e80", e[(e.case == "B_ro_misting_e80") & (e["mode"] == "ad")])):
        src = srcs[tag]   # each key names its own file
        for basis in ("station", "observed"):
            b = g[g.basis == basis]
            i = b.aeh_h.idxmax()
            _n(f"mist_{tag}_{basis}_aeh_max", b.aeh_h.max(), f"{src}: {basis}, max AEH over all hub-years, at {b.loc[i, 'hub']} {b.loc[i, 'year']}")
            _n(f"mist_{tag}_{basis}_hubs_nonzero", b[b.aeh_h > 0].hub.nunique(), f"{src}: {basis}, hubs with any year AEH > 0")
        p90 = g[g.basis == "station"].merge(sm[["hub", "p90_year"]], on="hub")
        p90 = p90[p90.year == p90.p90_year].set_index("hub")
        _n(f"mist_{tag}_p90_hubs_nonzero", (p90.aeh_h > 0).sum(), f"{src}: station basis, hubs with AEH > 0 in the P90 year")
        for hub in ("dubai", "phoenix", "riyadh"):
            _n(f"mist_{tag}_{hub}_water", p90.loc[hub, "water_l_per_mwh_it"], f"{src}: {hub} water, P90 year, station basis")
            _n(f"mist_{tag}_{hub}_aeh", p90.loc[hub, "aeh_h"], f"{src}: {hub} AEH, P90 year, station basis")


def keys_for_text_2() -> None:
    """More keys: peaks, Sobol ranges, Jing indices, heat events."""
    m = rpq(RES / "hub_year_metrics.parquet")
    ob = m[(m.basis == "observed") & (m.case == "B_water") & (m["mode"] == "dry")]
    # peak deficits: medians with one decimal and over the sites where the observed peak is higher
    b = m[(m.case == "B_water") & (m["mode"] == "dry")]
    rows = []
    for hub, g in b.groupby("hub"):
        o = g[g.basis == "observed"]
        if o.empty:
            continue
        rows.append({"hub": hub, "st": g[(g.basis == "station") & g.year.isin(o.year)].ptdf_max_pct.max(), "ob": o.ptdf_max_pct.max()})
    d = pd.DataFrame(rows).set_index("hub")
    act = d[d.ob > 0]
    src = "results/hub_year_metrics.parquet (B_water, dry): max ptdf_max_pct over each hub's observed years"
    hi = act[act.ob > act.st + 0.5]
    put("peak_ob_minus_st_median1", (act.ob - act.st).median(), src + ": median over all hubs with a deficit, points", nd=1)
    put("peak_ob_minus_st_median_higher", (hi.ob - hi.st).median(), src + ": median over the hubs where observed is higher, points", nd=1)
    _n("n_peak_ob_lower", (act.ob < act.st - 0.5).sum(), src + ": hubs where the observed PTDF is lower by more than 0.5 point")
    _n("n_peak_ob_same", ((act.ob - act.st).abs() <= 0.5).sum(), src + ": hubs where the two differ by 0.5 point or less")
    # how many of those agree only because both peaks are capped at 100 %
    both = (act.ob >= 99.95) & (act.st >= 99.95)
    _n("n_peak_both100", both.sum(), src + ": hubs where both peaks are 100 % (printed as 100)")
    assert ((act.ob - act.st).abs() <= 0.5)[both].all() and 0 < both.sum() < CLAIMS["n_peak_ob_same"]["value"], \
        "6.3 says some, not all, of the hubs within half a point are at 100 % on both bases"

    # Sobol: ranges over the four sites
    so = rcsv(RES / "sobol_per_hub.csv")
    so = so[(so.metric == "aeh_h") & so.hub.isin(SOBOL_HUBS)].dropna(subset=["ST"])
    for inp in ("cdu_approach_des_k", "recirc_des_k"):
        z = so[so.input == inp].ST
        put(f"st_aeh_{SHORT[inp]}_min", z.min(), f"results/sobol_per_hub.csv: min over the four hubs of ST(AEH) of {inp}", nd=2)
        put(f"st_aeh_{SHORT[inp]}_max4", z.max(), f"results/sobol_per_hub.csv: max over the four hubs of ST(AEH) of {inp}", nd=2)
        lo, hi_ = fmt(z.min(), 2), fmt(z.max(), 2)
        put(f"st_aeh_{SHORT[inp]}_range", 0, f"results/sobol_per_hub.csv: range over the four hubs of ST(AEH) of {inp}",
            text=f"{lo} at each of the four sites" if lo == hi_ else f"{lo} to {hi_}")

    # Jing: the study's indices over its climate-zone cities; its liquid loop over all S
    ld = list(JING_X.rglob("loop_design_sobol.csv"))[0]
    g = rcsv(ld)
    z = g[(g.group == "z") & (g.weights == "base") & (g.S_levels == "S35-44")].iloc[0]
    src = "Jing (2026) data/derived/analysis/loop_design_sobol.csv, group z, base, S35-44"
    put("jing_own_loop_s1_z", z["G_S1_loop design"], src + ": G_S1_loop design", nd=2)
    put("jing_own_clim_s1_z", z["G_S1_climate"], src + ": G_S1_climate", nd=2)
    v = rcsv(JING_OUT / "variance.csv")
    r = v[v.output == "liquid loop, basis max, z cities"].iloc[0]
    put("jing_own_all_clim_s1", r.climate_S1, "results/jing/variance.csv: the study's liquid loop, all S, climate_S1 (our calculation)", nd=2)

    # heat events
    f = rcsv(FIG / "fig4_heat_events_data.csv", parse_dates=["timestamp_utc"])
    src = "figures/out/fig4_heat_events_data.csv"
    g = f[f.hub == "ashburn"]
    put("ev_ashburn_fmin1", g.f_pct.min(), f"{src}: ashburn min f_pct", nd=1)
    # Ashburn (Dulles): the hours of shortfall run from late morning to evening
    sh_a = g.timestamp_utc.dt.tz_convert(TZ["ashburn"])[g.f_pct < 100].dt.hour
    assert sh_a.min() >= 6 and sh_a.max() <= 20, "6.4 says every hour of shortfall at Ashburn falls by day"
    put("ev_ashburn_short_span", f"{sh_a.min():02d}:00 and {sh_a.max() + 1:02d}:00",
        f"{src}: ashburn, local hours with f_pct < 100 (start of the first, end of the last)")
    g = f[f.hub == "paris"]
    lt = g.timestamp_utc.dt.tz_convert(TZ["paris"])
    add = (g.f_curfew10_pct < 100) & ~(g.f_pct < 100)
    put("ev_paris_curfew_span", _span(lt[add].dt.hour.tolist()), f"{src}: paris local hours added by the 10 dB cut")
    g = f[f.hub == "dubai"].reset_index(drop=True)
    i = g.t_amb_c.idxmax()
    w = g[g.t_wb_c >= g.t_wb_c.max() - 0.01]
    j = w.index.min()
    _n("ev_dubai_twbmax_after_h", j - i, f"{src}: dubai hours from the hottest hour to the first hour within 0.01 degC of the max wet bulb")
    put("ev_dubai_twbmax_tair", g.loc[j, "t_amb_c"], f"{src}: dubai air temperature at that hour")
    other = w[(w.index - j).map(abs) > 24]
    if len(other):
        ts = other.timestamp_utc.iloc[0].tz_convert(TZ["dubai"])
        put("ev_dubai_twbmax_other_date", f"{ts.day} {ts.strftime('%B')}", f"{src}: dubai another day with the same max wet bulb (local)")
    out = g.t_amb_c - 0.85 * (g.t_amb_c - g.t_wb_c)
    _n("ev_dubai_pad_out_above", (out > g.ceiling_c).sum(), f"{src}: dubai hours with air leaving a 0.85 pad above the dry ceiling")
    assert int((out > g.ceiling_c).sum()) == 0, "the text says the air leaving a pad stays below the dry ceiling in every hour"
    yearly = ob[ob.hub == "phoenix"].set_index("year").t_site_max_c
    tie = yearly[yearly >= yearly.max() - 0.05].index
    put("ev_phoenix_tie_years", _years(tie), "results/hub_year_metrics.parquet: phoenix observed years at the maximum dry bulb")


def station_candidates() -> None:
    """All ISD candidates within 60 km of Johannesburg and Olkaria (station_candidates.py)."""
    c = rcsv(RES / "station_candidates.csv", all_sites=True, dtype={"station": str})
    src = "results/station_candidates.csv"
    j = c[c.hub == "johannesburg"]
    _n("jnb_n_candidates", len(j), src + ": johannesburg candidates within 60 km spanning 2016-2024")
    _n("jnb_n_ge70", (j.coverage_2016_2024 >= 0.70).sum(), src + ": johannesburg candidates with coverage >= 0.70")
    for key, name in (("lanseria", "LANSERIA"), ("irene", "PRETORIA/IRENE"), ("baragwanath", "JOHANNESBURG BARAGWANATH")):
        r = j[j.name == name].iloc[0]
        _n(f"jnb_{key}_cov", 100 * r.coverage_2016_2024, f"{src}: {name} coverage, %")
        _n(f"jnb_{key}_km", r.dist_km, f"{src}: {name} distance, km")
        _n(f"jnb_{key}_dh", -r.dh_m, f"{src}: {name} height below the hub, m")
    o = c[c.hub == "olkaria"]
    _n("olk_n_candidates", len(o), src + ": olkaria candidates")
    _n("olk_narok_km", o.dist_km.iloc[0], src + ": olkaria only candidate distance, km")
    _n("olk_narok_cov", 100 * o.coverage_2016_2024.iloc[0], src + ": olkaria only candidate coverage, %")


def keys_for_text_3() -> None:
    sm = rcsv(RES / "hub_summary.csv")
    x = sm.set_index("hub")
    nm = lambda h: x.loc[h, "name"].split(" (")[0].split(" /")[0] if h in x.index else h  # noqa: E731
    src = "results/hub_summary.csv"
    # warm-year tie rule: the year used by the Sobol runs must be the year of hub_summary
    sy = rcsv(RES / "sobol_years.csv").set_index("hub").year
    bad = [h for h in sy.index if int(sy[h]) != int(x.loc[h, "p90_year"])]
    assert not bad, f"sensitivity.py used another P90 year than hub_summary.csv at {bad}: rerun sensitivity.py"
    co = rcsv(RES / "hub_summary_tie_cooler.csv").set_index("hub")
    if (RES / "hub_summary_tie_cooler.csv").stat().st_mtime < (RES / "hub_summary.csv").stat().st_mtime - 600:
        raise SystemExit("hub_summary_tie_cooler.csv is older than hub_summary.csv: rerun summarize_hubs.py --tie cooler")
    _n("tie_n_p90_diff", (co.p90_year != x.loc[co.index, "p90_year"]).sum(), "results/hub_summary_tie_cooler.csv: hubs whose P90 year differs with the cooler tie rule")
    _n("tie_n_class_diff", (co.class_B_final != x.loc[co.index, "class_B_final"]).sum(), "results/hub_summary_tie_cooler.csv: hubs whose final class differs with the cooler tie rule")
    nc = int((co.class_B_final != x.loc[co.index, "class_B_final"]).sum())
    dst = co.index[co.class_B != x.loc[co.index, "class_B"]]
    put("tie_station_class_text", " and ".join(x.loc[h, "name"].split(" (")[0] for h in dst) if len(dst) else "none", "results/hub_summary_tie_cooler.csv: hubs whose station-basis class of B differs with the cooler tie rule")
    _n("tie_n_station_class_diff", len(dst), "results/hub_summary_tie_cooler.csv: hubs whose station-basis class of B differs")
    _n("tie_n_classC_diff", (co.class_C != x.loc[co.index, "class_C"]).sum(), "results/hub_summary_tie_cooler.csv: hubs whose class with archetype C differs")
    _n("tie_n_classC_I_cooler", (co.class_C == "I").sum(), "results/hub_summary_tie_cooler.csv: hubs of class I with archetype C (station basis)")
    dd = (co.aeh_B_p90_h - x.loc[co.index, "aeh_B_p90_h"]).abs()
    _n("tie_aeh_maxabs_diff", dd.max(), "results/hub_summary_tie_cooler.csv: largest change of aeh_B_p90_h at one hub")
    put("tie_aeh_maxabs_hub", x.loc[dd.idxmax(), "name"].split(" (")[0].split(" /")[0], "results/hub_summary_tie_cooler.csv: that hub")
    put("tie_class_diff_text", "at no hub" if nc == 0 else f"at {nc} hub{'s' if nc > 1 else ''}", "results/hub_summary_tie_cooler.csv: hubs whose final class differs with the cooler tie rule, in words")
    _n("tie_aeh_median_cooler", co.aeh_B_p90_h.median(), "results/hub_summary_tie_cooler.csv: median over hubs of aeh_B_p90_h with the cooler tie rule")
    # hubs whose P90 year (ranked by degree-hours) has fewer hours above the ceiling than the median year
    lt = sm[sm.aeh_B_p90_h < sm.aeh_B_median_h]
    _n("n_p90_lt_med", len(lt), src + ": hubs with aeh_B_p90_h < aeh_B_median_h")
    put("p90_lt_med_hubs", _names(lt.hub, sm), src + ": those hubs")
    # no hub is in that case; 6.3 says so in one sentence
    assert len(lt) == 0, f"results_hubs.md says no hub's P90 year has fewer hours than its median year; now {list(lt.hub)}"
    # P90 year with a peak deficit of 100 %: the air at or above the supply limit of 44.5 degC
    p100 = sm[sm.ptdf_B_p90_pct >= 99.999]
    _n("n_ptdf100_p90", len(p100), src + ": hubs with ptdf_B_p90_pct = 100 (air >= 44.5 degC in the P90 year)")
    put("ptdf100_p90_hubs", _names(p100.hub, sm), src + ": those hubs")
    m = rpq(RES / "hub_year_metrics.parquet")
    bw = m[(m.case == "B_water") & (m["mode"] == "dry")]
    st = bw.merge(sm[["hub", "basis", "p90_year"]], on=["hub", "basis"])
    st = st[st.year == st.p90_year].set_index("hub")
    # Section 4.3: where a station has six complete years or fewer, the observed
    # P90 year chosen by the same rule is its warmest observed year
    obw = bw[bw.basis == "observed"]
    warm = []
    for hub, g in obw.groupby("hub"):
        if g.cddh_kh.max() <= 0:
            continue
        ny = g.year.nunique()
        is_warmest = int(x.loc[hub, "obs_p90_year"]) in set(g[g.cddh_kh == g.cddh_kh.max()].year)
        assert is_warmest == (ny <= 6), f"Section 4.3 says the observed P90 year is the warmest exactly where a station has six years or fewer ({hub}: {ny} years)"
        if is_warmest:
            warm.append(hub)
    assert warm, "Section 4.3 names the hubs whose observed P90 year is their warmest"
    put("obs_p90_warmest_hubs", _names(sorted(warm, key=lambda h: list(sm.hub).index(h)), sm),
        "results/hub_year_metrics.parquet (observed, B_water, dry) and hub_summary.csv obs_p90_year: hubs whose observed P90 year is the year of their largest CDDH (six observed years or fewer)")
    over45 = st[st.t_site_max_c >= 45.0].index
    _n("n_t45_p90", len(over45), "results/hub_year_metrics.parquet: hubs whose site air reaches 45 degC in the P90 year")
    put("t45_p90_hubs", _names(over45, sm), "results/hub_year_metrics.parquet: those hubs")
    for h in ("cairo",):
        put(f"{h}_tmax_p90", st.loc[h, "t_site_max_c"], f"results/hub_year_metrics.parquet: {h} t_site_max_c in the P90 year")
        put(f"{h}_ptdf_p90", x.loc[h, "ptdf_B_p90_pct"], src + f": {h} ptdf_B_p90_pct", nd=0)
    # heat events: years that share the maximum dry bulb (observed basis)
    ob = bw[bw.basis == "observed"]
    ties = []
    for hub in EVENT_HUBS:
        yearly = ob[ob.hub == hub].set_index("year").t_site_max_c
        t = yearly[yearly >= yearly.max() - 0.05].index
        put(f"ev_{hub}_tie_years", _years(t), f"results/hub_year_metrics.parquet: {hub} observed years at the maximum dry bulb")
        if len(t) > 1:
            ties.append(f"{nm(hub)} ({_years(t)})")
    put("ev_tie_text", " and ".join(ties), "results/hub_year_metrics.parquet: event hubs whose maximum was reached in more than one year")
    # misting at an effectiveness of 0.5: every hub short in its P90 year
    e = rpq(RES / "hub_year_metrics_B_ro_misting_e50_B_ro_misting_e80.parquet")
    g = e[(e.case == "B_ro_misting_e50") & (e["mode"] == "ad") & (e.basis == "station")].merge(sm[["hub", "p90_year"]], on="hub")
    g = g[(g.year == g.p90_year) & (g.aeh_h > 0)].sort_values("aeh_h", ascending=False)
    put("mist_e50_p90_list", ", ".join(f"{nm(r.hub)} {int(r.aeh_h)}" for r in g.itertuples()),
        "results/hub_year_metrics_B_ro_misting_e50_*.parquet: hubs short in the P90 year at eps 0.5, hours")
    _n("mist_e50_p90_n_gt5", (g.aeh_h > 5).sum(), "same: hubs above 5 h")
    # realistic coolant on the station basis alone
    chg = sm[sm.class_R != sm.class_B]
    _n("n_R_station_class_changed", len(chg), src + ": class_R != class_B (station basis)")
    put("R_station_class_changed", "; ".join(f"{nm(r.hub)} from {r.class_B} to {r.class_R}" for r in chg.itertuples()), src + ": those hubs")
    # humidity: sites where mapping the dew point makes the yearly-max wet-bulb error larger
    hd = rcsv(RES / "humidity_check.csv")
    piv = hd.pivot(index="hub", columns="variant", values="wb_yearmax_bias_k")
    grow = piv[piv["t_and_td"].abs() > piv["raw"].abs() + 0.05]
    put("wb_grow_tol", 0.05, "claims.py: tolerance of wb_n_grow, degC (a growth of the error must exceed it)", nd=2)
    _n("wb_n_grow", len(grow), "results/humidity_check.csv: hubs where |t_and_td| > |raw| + 0.05 (yearly max wet bulb)")
    _n("wb_n_hubs", len(piv), "results/humidity_check.csv: hubs checked")
    put("wb_bias_sydney_t_only", piv.loc["sydney", "t_only"], "results/humidity_check.csv: sydney t_only")
    # global screen against the station basis: sites where the screen gives more hours
    gc = rcsv(RES / "global_hub_compare.csv")
    hi = gc[gc.global_aeh_med > gc.station_aeh_med].sort_values("hub")
    _n("g_n_higher_station", len(hi), "results/global_hub_compare.csv: hubs with global_aeh_med > station_aeh_med")
    put("g_higher_station_hubs", _names(hi.hub, sm), "results/global_hub_compare.csv: those hubs")
    # say where the gap comes from, site by site
    coast = {"sydney", "marseille"}  # the text gives these two as inland cells of a coastal site
    hr = hi[hi.era5land_aeh_med >= hi.global_aeh_med]
    assert list(hr.hub) == ["queretaro"], f"the text says raw ERA5-Land is above the screen at Querétaro alone, found {list(hr.hub)}"
    put("g_higher_raw_too_hubs", _names(hr.hub, sm), "results/global_hub_compare.csv: of those, hubs where raw ERA5-Land is at or above the screen (the station correction makes the gap)")
    # raw ERA5-Land and the station basis agree within 1 h at Ashburn
    hc = hi[((hi.era5land_aeh_med - hi.station_aeh_med).abs() <= 1.0) & (hi.global_aeh_med - hi.era5land_aeh_med > 5) & ~hi.hub.isin(coast)]
    assert list(hc.hub) == ["ashburn"], f"the text says raw ERA5-Land and the station basis agree at Ashburn alone, found {list(hc.hub)}"
    put("g_higher_cell_hubs", _names(hc.hub, sm), "results/global_hub_compare.csv: hubs (coastal pair left out) where raw ERA5-Land is within 1 h of the station basis and the screen is more than 5 h above it")
    rest = hi[~hi.hub.isin(coast | set(hr.hub) | set(hc.hub))]
    assert sorted(rest.hub) == ["milan", "saopaulo"], f"the text names Milan and Sao Paulo as the other hubs, found {sorted(rest.hub)}"
    assert ((rest.era5land_aeh_med < rest.station_aeh_med) & (rest.era5land_aeh_med < rest.global_aeh_med)).all(), "the text says raw ERA5-Land gives fewer hours than both at Milan and Sao Paulo"
    for h in ("queretaro", "ashburn", "saopaulo", "milan"):
        _n(f"g_{h}_global_aeh_med", gc.set_index("hub").loc[h, "global_aeh_med"], f"results/global_hub_compare.csv: {h} global_aeh_med")
        _n(f"g_{h}_station_aeh_med", gc.set_index("hub").loc[h, "station_aeh_med"], f"results/global_hub_compare.csv: {h} station_aeh_med")
    for h in ("queretaro", "ashburn", "saopaulo", "milan"):
        v = gc.set_index("hub").loc[h, "era5land_aeh_med"]
        # whole hours, like the other medians of the paragraph
        _n(f"g_{h}_era5land_aeh_med_x", v, f"results/global_hub_compare.csv: {h} era5land_aeh_med")
    # Jing: the pairs, their weather stations and how much of the gap our weather explains
    out = JING_OUT
    o = rcsv(out / "ours.csv")[["hub", "jing_site"]].drop_duplicates()
    mt = rcsv(out / "matches.csv", dtype={"jstation": str, "our_station": str})
    pr = o.merge(mt, left_on=["hub", "jing_site"], right_on=["hub", "jsite"], how="left")
    sys.path.insert(0, str(HERE.parents[1] / "pipelines"))
    import isd_stations as isd  # noqa: PLC0415
    hist = rcsv(isd.RAW / "isd-history.csv", dtype={"USAF": str, "WBAN": str})
    hist["id"] = hist.USAF + hist.WBAN
    ll = hist.drop_duplicates("id").set_index("id")[["LAT", "LON"]]
    def sta_km(a: str, b: str) -> float:
        a, b = a.replace("-", ""), b.replace("-", "")
        if a not in ll.index or b not in ll.index:
            return float("nan")
        return float(isd.haversine_km(ll.loc[a, "LAT"], ll.loc[a, "LON"], np.array([ll.loc[b, "LAT"]]), np.array([ll.loc[b, "LON"]]))[0])
    pr["sta_km"] = [sta_km(r.jstation, r.our_station) for r in pr.itertuples()]
    same = pr.same_station_usaf.astype(str) == "True"
    src = "results/jing/matches.csv and ours.csv; station distances from isd-history.csv"
    _n("jing_n_pairs", len(pr), src + ": matched pairs")
    _n("jing_n_same_station", same.sum(), src + ": pairs whose weather station is ours")
    _n("jing_other_sta_km_min", pr.loc[~same, "sta_km"].min(), src + ": other pairs, min distance between Jing's station and ours, km")
    _n("jing_other_sta_km_max", pr.loc[~same, "sta_km"].max(), src + ": other pairs, max distance between the stations, km")
    zset = set(mt.loc[mt.jset == "Z", "jsite"])
    _n("jing_n_z_shared", pr.jing_site.isin(zset).sum(), src + ": pairs whose Jing site is one of Jing's equal-weight (z) sites")
    j = rcsv(out / "jing.csv")
    j = j[(j.S == 41) & (j.eps == 0.6)].copy()
    j["jing_h"] = j.jing_hours_per_yr_proxy.astype(str).str.strip("[]").astype(float)
    oo = rcsv(out / "ours.csv")
    oo = oo[(oo.case == "B_water") & (oo.basis == "station")][["hub", "jing_site", "aeh_mean_h_per_yr"]]
    j = j.merge(oo, left_on=["hub", "jing_site"], right_on=["hub", "jing_site"])
    j["frac"] = (j.jingformula_hours_per_yr_stn_basis - j.jing_h) / (j.aeh_mean_h_per_yr - j.jing_h)
    jf = j.groupby("hub").frac.first()
    for h in ("frankfurt", "tokyo"):
        _n(f"jing_gapfrac_{h}", 100 * jf[h], f"results/jing/jing.csv and ours.csv: {h}, share of the gap explained by our weather, %")
    _n("jing_n_gapfrac_lt20", (jf < 0.20).sum(), "same: hubs where our weather explains less than 20 % of the gap")
    _n("jing_n_gap_hubs", len(jf), "same: hubs compared")


def futures() -> None:
    """Mid-century keys (run_futures.py, then summarize_futures.py)."""
    f_ym, f_sum, f_bm = RES / "futures_year_metrics.parquet", RES / "futures_summary.csv", RES / "futures_by_model.csv"
    if f_sum.stat().st_mtime < f_ym.stat().st_mtime or f_bm.stat().st_mtime < f_ym.stat().st_mtime:
        raise SystemExit("results/futures_summary.csv is older than futures_year_metrics.parquet: rerun summarize_futures.py")
    s = rcsv(f_sum)
    bm = rcsv(f_bm)
    hs = rcsv(RES / "hub_summary.csv").set_index("hub")
    src = "results/futures_summary.csv"
    # the unmorphed baseline of run_futures must reproduce the hub results (same weather, same plant)
    base = bm[bm.scenario == "baseline"].set_index("hub")
    diff = (base["B_water_dry_aeh_h_p90"] - hs.loc[base.index, "aeh_B_p90_h"]).abs()
    assert (diff < 0.5).all(), f"futures baseline differs from hub_summary: {diff[diff >= 0.5].to_dict()}"
    assert (base["p90_year"] == hs.loc[base.index, "p90_year"]).all(), "futures baseline P90 year differs from hub_summary"
    _n("fut_n_hubs", s.hub.nunique(), src + ": hubs")
    _n("fut_n_models", int(s.n_models.min()), src + ": models per hub and scenario (minimum)")
    assert s.n_models.min() == s.n_models.max() == 5, "the text says five models at every hub and scenario"
    _n("fut_guarded_days_max", bm.loc[bm.scenario != "baseline", "guarded_days"].max(),
       "results/futures_by_model.csv: largest number of days moved as a whole (shifted range below 0.5 °C)")
    fb = bm[bm.scenario != "baseline"]
    put("fut_guarded_days_max_hub", 0, "same: its hub", text=_names([fb.loc[fb.guarded_days.idxmax(), "hub"]], hs.reset_index()))
    col = "B_water_dry_aeh_h_p90"
    for scen, tag in (("ssp245", "245"), ("ssp585", "585")):
        d = s[s.scenario == scen].set_index("hub")
        # paired by model: the same calendar year (today's P90 warm year) under the change factors
        bs = bm[bm.scenario == scen].copy()
        bs["now"] = bs.hub.map(base[col])
        _n(f"fut{tag}_n_combos", len(bs), "results/futures_by_model.csv: " + f"{scen}, hub-model pairs")
        _n(f"fut{tag}_n_fall", (bs[col] < bs["now"]).sum(), "results/futures_by_model.csv: " + f"{scen}, hub-model pairs whose hours in today's P90 year fall")
        _n(f"fut{tag}_n_rise", (bs[col] > bs["now"]).sum(), "results/futures_by_model.csv: " + f"{scen}, hub-model pairs whose hours in today's P90 year rise")
        assert ((d[col + "__med"] > d[col + "__now"]) | (d[col + "__now"] == 0)).all(),             "Discussion and Conclusion 5 say the hours rise at every hub that has some today, at the median of the models"
        _n(f"fut{tag}_n_repick_diff", (bs.p90_year_repick != bs.p90_year).sum(), "results/futures_by_model.csv: " + f"{scen}, hub-model pairs whose own P90 year differs from today's")
        put(f"fut{tag}_medyears_median_hubs", d["B_water_dry_aeh_h_median_of_years__med"].median(), src + f": {scen}, median over hubs of the ensemble-median of the median yearly hours", nd=0)
        put("fut_medyears_median_hubs_now", d["B_water_dry_aeh_h_median_of_years__now"].median(), src + ": median over hubs of today's median yearly hours", nd=0)
        put(f"fut{tag}_shift_med", d["mean_shift_k__med"].median(), src + f": {scen}, median over hubs of the ensemble-median mean shift of the hourly air temperature, °C")
        put(f"fut{tag}_shift_min", d["mean_shift_k__med"].min(), src + f": {scen}, smallest hub (ensemble median), °C")
        put(f"fut{tag}_shift_max", d["mean_shift_k__med"].max(), src + f": {scen}, largest hub (ensemble median), °C")
        put(f"fut{tag}_dhurs_jul_med", d["d_hurs_jul_pp__med"].median(), src + f": {scen}, median over hubs of the July change of relative humidity, points", nd=1)
        now, med, lo, hi = d[f"{col}__now"], d[f"{col}__med"], d[f"{col}__min"], d[f"{col}__max"]
        _n(f"fut{tag}_n_zero_now", (now == 0).sum(), src + ": hubs with no hour above the ceiling of B in the P90 year now")
        _n(f"fut{tag}_n_zero_fut", (med == 0).sum(), src + f": {scen}, hubs with an ensemble-median of zero hours")
        _n(f"fut{tag}_n_le5_now", (now <= 5).sum(), src + ": hubs at 5 h or fewer now")
        _n(f"fut{tag}_n_le5_fut", (med <= 5).sum(), src + f": {scen}, hubs at 5 h or fewer (ensemble median)")
        _n(f"fut{tag}_n_le5_fut_allmodels", (hi <= 5).sum(), src + f": {scen}, hubs at 5 h or fewer in all five models")
        act = d[now >= 50]
        put(f"fut{tag}_ratio_med50", (act[f"{col}__med"] / act[f"{col}__now"]).median(), src + f": {scen}, median ratio future/now over hubs with at least 50 h now", nd=1)
        _n(f"fut{tag}_n_hubs50", len(act), src + ": hubs with at least 50 h now")
        put(f"fut{tag}_aeh_median_hubs", med.median(), src + f": {scen}, median over hubs of the ensemble-median hours", nd=0)
        put("fut_aeh_median_hubs_now", now.median(), src + ": median over hubs of today's P90 hours", nd=0)
        for hub in ("paris", "madrid", "frankfurt", "london", "phoenix", "dubai", "singapore", "lulea"):
            if hub in d.index:
                _n(f"fut{tag}_{hub}_aeh_now", d.loc[hub, f"{col}__now"], src + f": {hub}, B dry, P90 hours now")
                _n(f"fut{tag}_{hub}_aeh_med", d.loc[hub, f"{col}__med"], src + f": {hub}, {scen}, ensemble median")
                _n(f"fut{tag}_{hub}_aeh_min", d.loc[hub, f"{col}__min"], src + f": {hub}, {scen}, lowest model")
                _n(f"fut{tag}_{hub}_aeh_max", d.loc[hub, f"{col}__max"], src + f": {hub}, {scen}, highest model")
        # which model tops the bar of Figure 6 (Meehl et al. 2020, Table 2)
        spread = bs.groupby("hub")[col].agg(["min", "max"])
        spread = spread[spread["max"] > spread["min"]]
        top = bs[bs.hub.isin(spread.index)]
        top = top[top[col] == top.hub.map(spread["max"])]
        n_uk = top[top.model == "UKESM1-0-LL"].hub.nunique()
        _n(f"fut{tag}_n_spread", len(spread), f"results/futures_by_model.csv: {scen}, hubs whose five models differ")
        _n(f"fut{tag}_n_top_ukesm", n_uk, f"results/futures_by_model.csv: {scen}, of those, hubs where UKESM1-0-LL gives the most hours (ties included)")
        assert n_uk >= 0.8 * len(spread), "results_futures.md says UKESM1-0-LL nearly always tops the bars"
        # wetted pad, with the models' humidity change and with the observed humidity kept
        for c, t in (("B_wetted_pad_ad_aeh_h_p90", "pad"), ("B_wetted_pad_rh_keep_ad_aeh_h_p90", "padkeep")):
            if f"{c}__med" in d:
                _n(f"fut{tag}_{t}_n_short", (d[f"{c}__med"] > 0).sum(), src + f": {scen}, hubs where the pad falls short in the P90 year (ensemble median)")
                _n(f"fut{tag}_{t}_n_short_any", (d[f"{c}__max"] > 0).sum(), src + f": {scen}, hubs where the pad falls short in at least one model")
                i = d[f"{c}__max"].idxmax()
                _n(f"fut{tag}_{t}_aeh_max", d[f"{c}__max"].max(), src + f": {scen}, largest pad hours over hubs and models, at {i}")
                put(f"fut{tag}_{t}_aeh_max_hub", 0, src, text=hs.loc[i, "name"].split(" (")[0].split(" /")[0] if i in hs.index else i)
        # re-pick in hours, unchanged pairs, extremes of the range, the pad in every year
        _n(f"fut{tag}_n_same", (bs[col] == bs["now"]).sum(), "results/futures_by_model.csv: " + f"{scen}, hub-model pairs whose hours do not change")
        put(f"fut{tag}_repick_median_hubs", d["B_water_dry_aeh_h_p90_repick__med"].median(), src + f": {scen}, median over hubs of the ensemble-median hours when each series picks its own P90 year", nd=0)
        assert d["B_water_dry_aeh_h_p90_repick__med"].median() > now.median(), "the text says the re-picked median stays above today's"
        assert d["B_water_dry_aeh_h_p90_repick__med"].median() >= med.median(), "the discussion says the re-picked median is at least the fixed-year one"
        dd = (bs.B_water_dry_aeh_h_p90_repick - bs[col])
        k = dd.abs().idxmax()
        _n(f"fut{tag}_repick_maxabs", dd.abs().max(), "results/futures_by_model.csv: " + f"{scen}, largest |re-picked - fixed-year| hours over hub-model pairs")
        put(f"fut{tag}_repick_maxabs_hub", 0, "same: its hub", text=_names([bs.loc[k, "hub"]], hs.reset_index()))
        put(f"fut{tag}_shift_min_hub", 0, src + f": {scen}, hub with the smallest shift", text=_names([d["mean_shift_k__med"].idxmin()], hs.reset_index()))
        put(f"fut{tag}_shift_max_hub", 0, src + f": {scen}, hub with the largest shift", text=_names([d["mean_shift_k__med"].idxmax()], hs.reset_index()))
        leave = d.index[(now <= 5) & (med > 5)]
        put(f"fut{tag}_le5_leave", 0, src + f": {scen}, hubs at 5 h or fewer now but not in the ensemble median", text=_names(list(leave), hs.reset_index()) if len(leave) else "none")
        assert not ((now > 5) & (med <= 5)).any(), "a hub enters the group of 5 h or fewer"
        ym = rpq(f_ym)
        for c, t2 in (("B_wetted_pad", "pad"), ("B_wetted_pad_rh_keep", "padkeep")):
            pp = ym[(ym.scenario == scen) & (ym.case == c) & (ym["mode"] == "ad")]
            _n(f"fut{tag}_{t2}_aeh_max_anyyear", pp.aeh_h.max(), f"results/futures_year_metrics.parquet: {scen}, {c}, largest yearly AEH over hubs, models and the 26 years")
            put(f"fut{tag}_{t2}_ptdf_max_anyyear", pp.ptdf_max_pct.max(), f"same: {scen}, {c}, largest yearly peak deficit, %")
            _n(f"fut{tag}_{t2}_chp_max_anyyear", pp.chp_days.max(), f"same: {scen}, {c}, longest CHP run, days")
            sh = sorted(pp[pp.aeh_h > 0].hub.unique())
            put(f"fut{tag}_{t2}_hubs_anyyear", 0, f"same: {scen}, {c}, hubs with any hour above the ceiling in any year", text=_names(sh, hs.reset_index()) if sh else "none")
        assert list(d.index[d["B_wetted_pad_ad_aeh_h_p90__max"] > 0]) == ["dubai"], "the text says only Dubai's pad falls short in the P90 year"
        assert set(d.index[med == 0]) == set(d.index[now == 0]), "the text says the sites with no hour today keep none"
        rr = (act[f"{col}__med"] / act[f"{col}__now"])
        hx = rr.idxmax()
        put(f"fut{tag}_ratio_max_hub", 0, src + f": {scen}, hub with the largest ensemble-median ratio among hubs with >= 50 h now", text=_names([hx], hs.reset_index()))
        put(f"fut{tag}_ratio_max", rr.max(), src + f": {scen}, that ratio", nd=1)
        # Singapore, fitted after its station step, has the largest ratio; the text then says
        # its figure is the least firm and names the second hub
        assert hx == "singapore", f"{scen}: the text says Singapore has the largest ratio, found {hx}"
        _n(f"fut{tag}_ratio_max_now", act.loc[hx, f"{col}__now"], src + f": {hx}, P90 hours now")
        _n(f"fut{tag}_ratio_max_med", act.loc[hx, f"{col}__med"], src + f": {hx}, {scen}, ensemble median")
        h2 = rr.sort_values(ascending=False).index[1]
        put(f"fut{tag}_ratio_2nd_hub", 0, src + f": {scen}, hub with the second largest ensemble-median ratio among hubs with >= 50 h now", text=_names([h2], hs.reset_index()))
        put(f"fut{tag}_ratio_2nd", rr[h2], src + f": {scen}, that ratio", nd=1)
        _n(f"fut{tag}_ratio_2nd_now", act.loc[h2, f"{col}__now"], src + f": {h2}, P90 hours now")
        _n(f"fut{tag}_ratio_2nd_med", act.loc[h2, f"{col}__med"], src + f": {h2}, {scen}, ensemble median")
        if tag == "585":
            assert CLAIMS["fut245_ratio_max_hub"]["text"] == CLAIMS["fut585_ratio_max_hub"]["text"], "the text names one hub with the largest ratio under both scenarios"
            assert CLAIMS["fut245_ratio_2nd_hub"]["text"] == CLAIMS["fut585_ratio_2nd_hub"]["text"], "the text names one hub with the second largest ratio under both scenarios"
            # sentences that print one scenario's key for both
            assert CLAIMS["fut245_n_fall"]["value"] == CLAIMS["fut585_n_fall"]["value"] == 0, "the discussion says the hours fall in no pair"
            assert CLAIMS["fut245_shift_min_hub"]["text"] == CLAIMS["fut585_shift_min_hub"]["text"], "6.6 names one hub with the smallest warming under both scenarios"
            assert CLAIMS["fut245_le5_leave"]["text"] == CLAIMS["fut585_le5_leave"]["text"], "6.6 says the same hub leaves the group of 5 h or fewer under both scenarios"
            assert CLAIMS["fut245_repick_maxabs"]["value"] >= CLAIMS["fut585_repick_maxabs"]["value"], "6.6 prints the SSP2-4.5 maximum as 'up to' for both scenarios"
        wcol = "B_wetted_pad_ad_water_l_per_mwh_it_p90"
        if wcol in bs:
            assert (bs[bs.hub == "dubai"][wcol] > base.loc["dubai", wcol]).all(), f"{scen}: the discussion says Dubai's pad water rises in every model"
        ks = d.index[d["B_wetted_pad_rh_keep_ad_aeh_h_p90__max"] > 0]
        put(f"fut{tag}_padkeep_short_any_hubs", 0, src + f": {scen}, hubs where the pad with humidity kept falls short in the P90 year in at least one model", text=_names(list(ks), hs.reset_index()))
        w = "B_wetted_pad_ad_water_l_per_mwh_it_p90"
        if f"{w}__med" in d:
            _n(f"fut{tag}_water_over150", (d[f"{w}__med"] > 150).sum(), src + f": {scen}, hubs whose pad water exceeds 150 L/MWh (ensemble median)")
            assert set(d.index[d[f"{w}__med"] > 150]) == set(d.index[d[f"{w}__now"] > 150]), "the sites above 150 L/MWh change with the futures"
            for hub in [h for h in ("paris", "madrid", "dubai") if h in d.index]:
                _n(f"fut{tag}_{hub}_water_med", d.loc[hub, f"{w}__med"], src + f": {hub}, {scen}, pad water, ensemble median, L/MWh")
        futures_keys_per_scenario(scen, tag, d, bs, ym, hs)


def futures_keys_per_scenario(scen: str, tag: str, d: pd.DataFrame, bs: pd.DataFrame, ym: pd.DataFrame, hs: pd.DataFrame) -> None:
    """Mid-century keys, per scenario."""
    src, bsrc = "results/futures_summary.csv", "results/futures_by_model.csv"
    col = "B_water_dry_aeh_h_p90"
    _n(f"fut{tag}_n_repick_lower", (bs.B_water_dry_aeh_h_p90_repick < bs[col]).sum(), bsrc + f": {scen}, hub-model pairs whose re-picked P90 year gives fewer hours than today's P90 year")
    _n(f"fut{tag}_n_repick_higher", (bs.B_water_dry_aeh_h_p90_repick > bs[col]).sum(), bsrc + f": {scen}, hub-model pairs whose re-picked P90 year gives more hours")
    assert (bs.B_water_dry_aeh_h_p90_repick > bs[col]).sum() > (bs.B_water_dry_aeh_h_p90_repick < bs[col]).sum(), "the text says more pairs go up than down when the year is re-picked"
    du = bs[bs.hub == "dublin"]
    put(f"fut{tag}_dublin_shift_lo", du.mean_shift_k.min(), bsrc + f": dublin, {scen}, smallest model mean shift, °C", nd=1)
    put(f"fut{tag}_dublin_shift_hi", du.mean_shift_k.max(), bsrc + f": dublin, {scen}, largest model mean shift, °C", nd=1)
    # Dubai with the pad: models short in the P90 year, median, and the humidity-kept case
    db = bs[bs.hub == "dubai"]
    _n(f"fut{tag}_dubai_pad_n_short", (db.B_wetted_pad_ad_aeh_h_p90 > 0).sum(), bsrc + f": dubai, {scen}, models where the pad falls short in today's P90 year")
    _n(f"fut{tag}_dubai_pad_med", d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"], src + f": dubai, {scen}, pad hours, ensemble median")
    # 6.6, the discussion and conclusion 5: at the median of the models the pad at Dubai
    # is short under SSP5-8.5 only; under SSP2-4.5 some models are short but not the median
    if tag == "585":
        assert d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"] > 0, "the text says the pad at Dubai falls short at the median under SSP5-8.5"
    else:
        assert d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"] == 0 and (db.B_wetted_pad_ad_aeh_h_p90 > 0).any(),             "the text says the pad at Dubai is short in some models but not at the median under SSP2-4.5"
    _n(f"fut{tag}_dubai_padkeep_med", d.loc["dubai", "B_wetted_pad_rh_keep_ad_aeh_h_p90__med"], src + f": dubai, {scen}, pad hours with humidity kept, ensemble median")
    low = db[db.B_wetted_pad_rh_keep_ad_aeh_h_p90 < db.B_wetted_pad_ad_aeh_h_p90]
    _n(f"fut{tag}_dubai_padkeep_n_lower", len(low), bsrc + f": dubai, {scen}, models where keeping the humidity gives fewer pad hours")
    assert (low.d_hurs_jul_pp > 0).all(), "a model where keeping the humidity lowers Dubai's pad hours does not raise July humidity"
    if tag == "585":
        assert d.loc["dubai", "B_wetted_pad_rh_keep_ad_aeh_h_p90__med"] < d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"], "the text says Dubai's median falls when the humidity is kept"
        # the median falls because the model at the median makes July more humid and loses hours
        mm = db[db.B_wetted_pad_ad_aeh_h_p90 == d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"]]
        assert len(mm) == 1, "the text names one model at Dubai's median"
        mm = mm.iloc[0]
        assert mm.d_hurs_jul_pp > 0 and mm.B_wetted_pad_rh_keep_ad_aeh_h_p90 < mm.B_wetted_pad_ad_aeh_h_p90, "the median model must raise July humidity and lose hours when it is kept"
        put(f"fut{tag}_dubai_pad_medmodel", str(mm.model), bsrc + f": dubai, {scen}, the model whose pad hours are the ensemble median")
        _n(f"fut{tag}_dubai_pad_medmodel_h", mm.B_wetted_pad_ad_aeh_h_p90, bsrc + f": dubai, {scen}, that model, pad hours")
        _n(f"fut{tag}_dubai_pad_medmodel_keep_h", mm.B_wetted_pad_rh_keep_ad_aeh_h_p90, bsrc + f": dubai, {scen}, that model, pad hours with humidity kept")
    # the sites at 5 h or fewer today that leave that group (the text names one, under both scenarios)
    col_now, col_med = d[f"{col}__now"], d[f"{col}__med"]
    leave = list(d.index[(col_now <= 5) & (col_med > 5)])
    assert len(leave) == 1, f"{scen}: the text names one site leaving the group of 5 h or fewer, found {leave}"
    _n(f"fut{tag}_le5_leave_now", col_now[leave[0]], src + f": {leave[0]}, P90 hours today")
    _n(f"fut{tag}_le5_leave_med", col_med[leave[0]], src + f": {leave[0]}, {scen}, ensemble median")
    # the pad at Dubai in any year, per model: lowest and highest model
    pp = ym[(ym.scenario == scen) & (ym.case == "B_wetted_pad") & (ym["mode"] == "ad") & (ym.hub == "dubai")]
    g = pp.groupby("model").agg(aeh=("aeh_h", "max"), ptdf=("ptdf_max_pct", "max"))
    _n(f"fut{tag}_dubai_pad_anyyear_lo", g.aeh.min(), f"results/futures_year_metrics.parquet: dubai, {scen}, B_wetted_pad, lowest model of the largest yearly AEH")
    _n(f"fut{tag}_dubai_pad_anyyear_hi", g.aeh.max(), "same: highest model")
    put(f"fut{tag}_dubai_pad_ptdf_anyyear_lo", g.ptdf.min(), "same: lowest model of the largest yearly peak deficit, %", nd=1)
    put(f"fut{tag}_dubai_pad_ptdf_anyyear_hi", g.ptdf.max(), "same: highest model, %", nd=1)
    allpad = ym[(ym.scenario == scen) & (ym.case == "B_wetted_pad") & (ym["mode"] == "ad") & (ym.aeh_h > 0)]
    assert set(allpad.hub) <= {"dubai"}, "the text gives the pad's CHP run and deficits as Dubai's, but another site falls short"
    # not every model passes 10 %: the text gives the count
    _n(f"fut{tag}_dubai_pad_n_ptdf_over10", (g.ptdf > 10).sum(), f"results/futures_year_metrics.parquet: dubai, {scen}, B_wetted_pad, models whose largest yearly peak deficit exceeds 10 %")
    # 6.6 gives the count under both scenarios
    assert 0 < (g.ptdf > 10).sum() < len(g), f"{scen}: the text says the pad passes 10 % at Dubai in some models, not all"
    # humidity kept: sites other than Dubai, in the P90 year and in some other year only
    kp = ym[(ym.scenario == scen) & (ym.case == "B_wetted_pad_rh_keep") & (ym["mode"] == "ad") & (ym.aeh_h > 0)]
    p90 = set(d.index[d["B_wetted_pad_rh_keep_ad_aeh_h_p90__max"] > 0])
    put(f"fut{tag}_padkeep_short_any_hubs_xdubai", 0, src + f": {scen}, pad with humidity kept, short in the P90 year in at least one model, Dubai left out",
        text=_names(sorted(p90 - {"dubai"}), hs.reset_index()) if p90 - {"dubai"} else "none")
    other = sorted(set(kp.hub) - p90)
    if tag == "585":
        # no hub but Dubai in the P90 year, a few hours in one year elsewhere
        assert not (p90 - {"dubai"}) and other, "the text says no other hub is short in the P90 year with the humidity kept, and names hubs short in another year"
        ko = kp[kp.hub.isin(other)]
        _n(f"fut{tag}_padkeep_otheryear_aeh_max", ko.aeh_h.max(), f"results/futures_year_metrics.parquet: {scen}, pad with humidity kept, largest yearly AEH at those hubs")
        _n(f"fut{tag}_padkeep_otheryear_n_years_max", ko.groupby(["hub", "model"]).year.nunique().max(), "same: most years short at one of those hubs in one model")
    put(f"fut{tag}_padkeep_hubs_otheryear", 0, f"results/futures_year_metrics.parquet: {scen}, pad with humidity kept, short in some year but not in the P90 year",
        text=_names(other, hs.reset_index()) if other else "none")
    # the pad with the realistic coolant (glycol where the baseline freezes)
    c = "B_realistic_pad_ad_aeh_h_p90"
    if f"{c}__med" in d:
        _n(f"fut{tag}_Rpad_n_short", (d[f"{c}__med"] > 0).sum(), src + f": {scen}, hubs where the pad with the realistic coolant falls short in the P90 year (ensemble median)")
        sh = list(d.index[d[f"{c}__max"] > 0])
        put(f"fut{tag}_Rpad_short_any_hubs", 0, src + f": {scen}, hubs where it falls short in at least one model", text=_names(sh, hs.reset_index()) if sh else "none")
        _n(f"fut{tag}_Rpad_aeh_max", d[f"{c}__max"].max(), src + f": {scen}, largest hours with the realistic pad over hubs and models")
        put(f"fut{tag}_Rpad_aeh_max_hub", 0, src + f": {scen}, its hub", text=_names([d[f"{c}__max"].idxmax()], hs.reset_index()))
        sm_ = list(d.index[d[f"{c}__med"] > 0])
        put(f"fut{tag}_Rpad_short_med_hubs", 0, src + f": {scen}, hubs short with the realistic pad at the ensemble median", text=_names(sm_, hs.reset_index()) if sm_ else "none")
        # the text names the glycol hubs only; a water hub short here is the water pad again.
        # No glycol hub is short at the median under SSP2-4.5, some are under SSP5-8.5.
        gly = [h for h in sm_ if hs.loc[h, "fluid_realistic"] == "pg35"]
        wat = [h for h in sm_ if hs.loc[h, "fluid_realistic"] != "pg35"]
        assert wat in ([], ["dubai"]), f"the text gives Dubai as the only water hub short with the pad, found {wat}"
        if tag == "585":
            assert gly, "6.6 names the glycol hubs where the realistic pad falls short at the median under SSP5-8.5"
        else:
            assert not gly, f"6.6 says no glycol hub falls short at the median under SSP2-4.5, found {gly}"
        assert d.loc["dubai", f"{c}__med"] == d.loc["dubai", "B_wetted_pad_ad_aeh_h_p90__med"], "Dubai keeps water: its realistic pad is the water pad"
        put(f"fut{tag}_Rpad_short_med_glycol_hubs", 0, src + f": {scen}, glycol hubs (fluid_realistic pg35) short with the realistic pad at the ensemble median", text=_names(gly, hs.reset_index()) if gly else "none")
        _n(f"fut{tag}_Rpad_aeh_now_max", d[f"{c}__now"].max(), src + ": largest hours with the realistic pad today (P90 year)")
    # water: Hyderabad, close to 150 L/MWh
    w = "B_wetted_pad_ad_water_l_per_mwh_it"
    _n(f"fut{tag}_hyderabad_water_med", d.loc["hyderabad", f"{w}_p90__med"], src + f": hyderabad, {scen}, pad water, ensemble median, L/MWh")
    _n(f"fut{tag}_hyderabad_water_max", d.loc["hyderabad", f"{w}_p90__max"], src + f": hyderabad, {scen}, highest model, L/MWh")
    _n(f"fut{tag}_hyderabad_water_n_over150", (bs.loc[bs.hub == "hyderabad", f"{w}_p90"] > 150).sum(), bsrc + f": hyderabad, {scen}, models above 150 L/MWh")


def keys_for_text_4() -> None:
    sm = rcsv(RES / "hub_summary.csv")
    x = sm.set_index("hub")
    m = rpq(RES / "hub_year_metrics.parquet")
    mp = "results/hub_year_metrics.parquet"
    # Phoenix with a wetted pad: no hour above the ceiling in any year, on any basis, with water or the realistic coolant
    ph = m[(m.hub == "phoenix") & (m.case == "B_wetted_pad") & (m["mode"] == "ad")]
    rp = rpq(RES / "hub_year_metrics_B_realistic_pad_C_realistic_pad.parquet")
    phr = rp[(rp.hub == "phoenix") & (rp.case == "B_realistic_pad") & (rp["mode"] == "ad")]
    assert len(ph) and len(phr) and ph.aeh_h.max() == 0 and phr.aeh_h.max() == 0, "Phoenix with a pad is no longer at zero hours"
    _n("phoenix_pad_aeh_max_any", 0, mp + " and the realistic-pad parquet: phoenix B with a pad, largest yearly AEH over all years and bases")
    # Dublin with a dry cooler at its catalog approach
    du = m[(m.hub == "dublin") & (m.case == "B_catalog_dc") & (m["mode"] == "dry") & m.basis.isin(["station", "observed"])]
    i = du.aeh_h.idxmax()
    _n("dublin_catdc_aeh_max", du.aeh_h.max(), mp + ": dublin B_catalog_dc dry, largest yearly AEH, station and observed bases")
    put("dublin_catdc_aeh_year", int(du.loc[i, "year"]), mp + ": dublin B_catalog_dc dry, year of that largest AEH", text=str(int(du.loc[i, "year"])))
    # night fan-sound cut: factors per site (station basis, each hub's P90 year, dry), as in hubs()
    st = m[m.basis == "station"].merge(sm[["hub", "p90_year"]], on="hub")
    st = st[(st.year == st.p90_year) & (st["mode"] == "dry")].pivot_table(index="hub", columns="case", values="aeh_h")
    big = st[st.B_water >= 50]
    r10 = big.B_curfew10 / big.B_water
    r5 = big.B_curfew5 / big.B_water
    src = mp + " (station basis, P90 year, dry, hubs with B_water >= 50 h)"
    for h in ("mumbai", "singapore", "dubai"):
        put(f"curfew10_ratio_{h}", r10[h], src + f": {h} AEH(B_curfew10) / AEH(B_water)", nd=1)
    put("curfew5_ratio_max", r5.max(), src + ": largest AEH(B_curfew5) / AEH(B_water)", nd=1)
    put("curfew5_ratio_max_hub", 0, src + ": hub of that largest ratio", text=_names([r5.idxmax()], sm))
    assert r10.idxmax() == "singapore" and r10.drop("singapore").idxmax() == "mumbai", "the two largest 10 dB factors are no longer Singapore and Mumbai"
    so = m[(m.hub == "singapore") & (m.basis == "observed") & (m["mode"] == "dry")].pivot_table(index="year", columns="case", values="aeh_h")
    so = so[so.B_water > 0]
    rs = so.B_curfew10 / so.B_water
    put("curfew10_ratio_singapore_obs_min", rs.min(), mp + ": singapore observed basis, smallest yearly AEH(B_curfew10)/AEH(B_water)", nd=0)
    put("curfew10_ratio_singapore_obs_max", rs.max(), mp + ": singapore observed basis, largest yearly ratio", nd=0)
    # archetype C with the cooler tie rule: moves into and out of class I
    co = rcsv(RES / "hub_summary_tie_cooler.csv").set_index("hub")
    into = co.index[(co.class_C == "I") & (x.loc[co.index, "class_C"] != "I")]
    outof = co.index[(co.class_C != "I") & (x.loc[co.index, "class_C"] == "I")]
    _n("tie_n_classC_into_I", len(into), "results/hub_summary_tie_cooler.csv: hubs that move into class I with C and the cooler tie rule")
    put("tie_classC_out_of_I", 0, "same: hubs that leave class I with C", text=_names(list(outof), sm) if len(outof) else "none")
    _n("tie_n_classC_out_of_I", len(outof), "same: number of hubs that leave class I with C")
    assert len(outof) == 1, "the text says one site leaves class I with C and the cooler tie rule"
    # sites with no observed check
    no = sm[sm.class_B_observed_check.isna()].hub
    _n("n_no_obs_check", len(no), "results/hub_summary.csv: hubs with no observed check (class_B_observed_check empty)")
    put("no_obs_check_hubs", 0, "same: their names", text=_names(list(no), sm))
    a = x.loc[list(no), "aeh_B_p90_h"]
    assert a.idxmax() == "hyderabad", "Hyderabad is no longer the hottest site without an observed check"
    _n("johannesburg_aehB_p90", x.loc["johannesburg", "aeh_B_p90_h"], "results/hub_summary.csv: johannesburg aeh_B_p90_h")
    # Jing: the 0.72 cell at Phoenix and the operating sites
    j = rcsv(JING_OUT / "jing.csv")
    jj = j[(j.S == 41) & (j.hub == "phoenix") & (j.eps == 0.72)]
    _n("jing_phoenix_his_h_72", float(str(jj.jing_hours_per_yr_proxy.iloc[0]).strip("[]")), "results/jing/jing.csv: phoenix, S 41, eps 0.72, jing_hours_per_yr_proxy")
    zs = rcsv(list(JING_X.rglob("plant_sites.csv"))[0])
    _n("jing_own_n_op", (zs.w_op > 0).sum(), "Jing (2026) data/derived/plant/plant_sites.csv: operating sites (w_op > 0)")
    mt = rcsv(JING_OUT / "matches.csv")
    for h, js in (("singapore", "Hub Singapore"), ("tokyo", "Hub Tokyo")):
        _n(f"jing_{h}_hub_km", mt[(mt.hub == h) & (mt.jsite == js)].km.iloc[0], f"results/jing/matches.csv: {h} to {js}, km")
    put("ceiling_B_0_1d", CLAIMS["ceiling_B_0"]["value"], CLAIMS["ceiling_B_0"]["source"] + " (one decimal)", nd=1)


def discussion() -> None:
    """Keys used only in the discussion."""
    sm = rcsv(RES / "hub_summary.csv")
    x = sm.set_index("hub")
    src = "results/hub_summary.csv"
    put("final_I_hubs", _names(sm[sm.class_B_final == "I"].hub, sm), src + ": hubs of final class I")
    # discussion.md names Amsterdam as the one site within 5 hours that is not class I, and Dublin at zero hours
    extra = sorted(set(sm[sm.aeh_B_p90_h <= 5].hub) - set(sm[sm.class_B_final == "I"].hub))
    assert extra == ["amsterdam"], f"discussion.md: sites within 5 hours but not class I are now {extra}"
    assert x.loc["dublin", "aeh_B_p90_h"] == 0, "discussion.md says Dublin has no hour above the ceiling"
    put("singapore_class_obs", x.loc["singapore", "class_B_observed_check"], src + ": singapore class_B_observed_check")
    m = rpq(RES / "hub_year_metrics.parquet")
    ob = m[(m.case == "B_water") & (m["mode"] == "dry") & (m.basis == "observed") & (m.hub == "singapore")]
    put("singapore_aeh_obs_min", ob.aeh_h.min(), "results/hub_year_metrics.parquet: singapore B_water dry, observed basis, smallest yearly AEH", nd=0)
    mp = "results/hub_year_metrics.parquet"
    bw = m[(m.case == "B_water") & (m["mode"] == "dry")]
    # Phoenix and Dublin, against the chip maker's written guidance
    _n("phoenix_aeh_min_any", bw[bw.hub == "phoenix"].aeh_h.min(), mp + ": phoenix B_water dry, smallest yearly AEH over all years and bases")
    dub = m[(m.hub == "dublin") & (m["mode"] == "dry") & m.case.isin(["A_water", "B_water", "C_water"])]
    assert dub.aeh_h.max() == 0, "discussion.md says Dublin has no hour above the ceiling in any year with A, B or C"
    # long runs of days the next night could not make up (CHP), without a pad
    ch = bw.groupby(["hub", "basis"]).chp_days.max().unstack()
    nm = lambda h: x.loc[h, "name"].split(" (")[0] if h in x.index else h  # noqa: E731
    lo = ch["observed"].dropna().sort_values(ascending=False)
    lo = lo[lo > 20]
    parts = [f"{nm(h)} ({int(v)} days)" if i == 0 else f"{nm(h)} ({int(v)})" for i, (h, v) in enumerate(lo.items())]
    put("chp_long_obs_text", ", ".join(parts[:-1]) + " and " + parts[-1], mp + ": B_water dry, observed basis, hubs whose longest CHP run exceeds 20 days")
    no = ch[ch["observed"].isna() & (ch["station"] > 20)]["station"].sort_values(ascending=False)
    assert list(no.index) == ["hyderabad"], f"discussion.md names Hyderabad as the only site without an observed check and a long run: {list(no.index)}"
    _n("hyderabad_chp_station", no.iloc[0], mp + ": hyderabad B_water dry, station basis, longest CHP run, days")
    # Hyderabad has no observed check: what its station's hours show for the pad (humidity_check.csv, test years)
    hc = rcsv(RES / "humidity_check.csv")
    hc = hc[hc.variant == "t_and_td"].set_index("hub")
    hs_ = "results/humidity_check.csv (variant t_and_td, test years)"
    _n("hyderabad_pad_hours_station", hc.loc["hyderabad", "pad_hours_per_year_station"],
       hs_ + ": hyderabad, station hours a year when the air leaving a pad of 0.85 exceeds the fixed index of 32.8 degC (humidity_check.PAD_CEIL), test years 2021-2024")
    assert CLAIMS["hyderabad_pad_hours_station"]["value"] == 0, "the discussion says Hyderabad's station hours show no hour beyond the reach of a pad"
    put("hyderabad_wbmax_station", hc.loc["hyderabad", "wb_max_station_c"], hs_ + ": hyderabad, largest wet bulb of the station, degC")
    put("dubai_wbmax_station", hc.loc["dubai", "wb_max_station_c"], hs_ + ": dubai, largest wet bulb of the station, degC")
    sc = rcsv(RES / "station_check.csv").set_index("hub")
    assert abs(_cov_8766("hyderabad") - sc.loc["hyderabad", "coverage"]) < 5e-4, "hyderabad: station_check.csv coverage differs from the ISD file"
    put("hyderabad_station_cov_pct", 100 * _cov_full("hyderabad"), "data/processed/isd/hyderabad.parquet: share of hours 2016-2024, % (full precision, _cov_full)", nd=0)
    pad = m[(m.case == "B_wetted_pad") & (m["mode"] == "ad")]
    put("pad_ptdf_max_all", pad.ptdf_max_pct.max(), mp + ": B_wetted_pad ad, largest yearly peak deficit over all hubs, years and bases, %")
    put("pad_ptdf_max_station", pad[pad.basis == "station"].ptdf_max_pct.max(), mp + ": B_wetted_pad ad, largest yearly peak deficit, station basis, %")
    assert pad.ptdf_max_pct.max() < 10, "discussion.md says the pad deficit stays below 10 % in every hour"
    assert pad.chp_days.max() == 0, "discussion.md says no site has a CHP above zero with a pad, in any year or basis"
    st = pad.merge(sm[["hub", "basis", "p90_year"]], on=["hub", "basis"])
    st = st[st.year == st.p90_year]
    _n("n_pad_p90_zero", (st.aeh_h <= 0).sum(), "results/hub_year_metrics.parquet: hubs where B with a wetted pad has no hour above the ceiling in the P90 year (station basis)")


def keys_for_abstract() -> None:
    """Keys that read today's results (abstract and conclusions)."""
    sm = rcsv(RES / "hub_summary.csv")
    src = "results/hub_summary.csv"
    _n("n_basin_stressed", sm.iib_by_basin.astype(bool).sum(), src + ": hubs whose river basin is under high water stress (iib_by_basin)")
    st = sm[sm.iib_by_basin.astype(bool)]
    _n("n_basin_stressed_IIB", (st.class_B_final == "II-B").sum(), src + ": of those, final class II-B")
    put("ceiling_C_0_1d", CLAIMS["ceiling_C_0"]["value"], "= ceiling_C_0, one decimal", nd=1)
    sys.path.insert(0, str(HERE.parents[1] / "src"))
    from hypocaust_atlas.config import load_defaults
    from run_hubs import CASES
    put("dc_approach_B", load_defaults().archetypes["B_baseline"].dc_approach_des_k, "configs/canonical_defaults.yaml: archetypes.B_baseline.dc_approach_des_k, °C", nd=0)
    put("dc_approach_catalog", CASES["B_catalog_dc"]["overrides"]["dc_approach_des_k"], "run_hubs.py: case B_catalog_dc, dc_approach_des_k, °C", nd=0)
    assert CLAIMS["n_pad_p90_zero"]["value"] == len(sm), "conclusion 3 says the pad (water in the loop) covers today's warm year at every site"


def reporting_steps() -> None:
    """How the stations report (validation.reporting_resolution on 2016-2024), and the sensitivity of the
    observed basis to it (obs_spread_check.py)."""
    from hypocaust_atlas.module1_climate.validation import reporting_resolution
    isd = HERE.parents[1] / "data" / "processed" / "isd"
    steps = {}
    for f in sorted(isd.glob("*.parquet")):
        if f.stem not in P1:      # the stations of the 30 hubs only
            continue
        s = rpq(f)
        s = s[(s.index.year >= 2016) & (s.index.year <= 2024)]
        steps[f.stem] = reporting_resolution(s["t_c"].dropna())
    src = "data/processed/isd/*.parquet (2016-2024), validation.reporting_resolution of the dry bulb"
    _n("n_res_stations", len(steps), src + ": stations")
    whole_c = [k for k, (st, w) in steps.items() if st == 1.0]
    whole_f = [k for k, (st, w) in steps.items() if abs(st - 5 / 9) < 1e-9]
    _n("n_res_C", len(whole_c), src + ": stations with whole-degC reports, all or most (step 1 degC)")
    _n("n_res_F", len(whole_f), src + ": stations reporting whole degF (step 5/9 degC)")
    _n("n_res_none", len(steps) - len(whole_c) - len(whole_f), src + ": stations reporting in tenths or finer")
    o = rcsv(RES / "obs_spread_check.csv").set_index("hub")
    osrc = "results/obs_spread_check.csv"
    for h in ("dubai", "singapore"):
        for c in ("aeh_B", "aeh_Bpad"):
            for v in ("measured", "spread"):
                _n(f"obsspread_{h}_{c}_{v}", o.loc[h, f"{c}_{v}_p90_h"], osrc + f": {h}, {c}, observed P90 year, {v}")
    # the observed basis has no Hyderabad (no year at 90 % of the hours), so count over its stations
    _n("n_obsres_C", (o.step_t_c == 1.0).sum(), osrc + ": stations of the observed basis with whole-degC reports")
    _n("n_obsres_F", ((o.step_t_c - 5 / 9).abs() < 1e-3).sum(), osrc + ": stations of the observed basis reporting whole degF")
    put("dubai_ptdfpadobs_p90", o.loc["dubai", "ptdf_Bpad_measured_p90_pct"], osrc + ": dubai, pad, observed P90 year, peak deficit, %", nd=1)
    put("obsspread_dubai_ptdf_Bpad_spread", o.loc["dubai", "ptdf_Bpad_spread_p90_pct"], osrc + ": dubai, pad, observed P90 year, spread, peak deficit, %", nd=1)
    put("dubai_ptdfpadobs_max_measured", o.loc["dubai", "ptdf_Bpad_measured_max_pct"], osrc + ": dubai, pad, largest observed peak deficit, %", nd=1)
    _n("obsspread_dubai_aeh_Bpad_spread_max", o.loc["dubai", "aeh_Bpad_spread_max_h"], osrc + ": dubai, pad, worst observed year, spread")
    put("obsspread_dubai_ptdf_Bpad_spread_max", o.loc["dubai", "ptdf_Bpad_spread_max_pct"], osrc + ": dubai, pad, worst observed year, spread, peak deficit, %", nd=1)
    # Dubai sits on the line between II-B and III-A: the text of 6.5 and 7.1 says so
    assert o.loc["dubai", "aeh_Bpad_measured_p90_h"] <= 5 and o.loc["dubai", "ptdf_Bpad_measured_p90_pct"] <= 5,         "6.5 says the pad at Dubai passes both class II tests in the observed P90 year"
    assert o.loc["dubai", "aeh_Bpad_measured_max_h"] > 5, "6.5 says the worst observed year at Dubai exceeds 5 hours with the pad"
    assert o.loc["dubai", "ptdf_Bpad_measured_p90_pct"] > 4, "6.5 calls the margin of Dubai's peak deficit narrow"
    assert 4 < o.loc["dubai", "ptdf_Bpad_measured_max_pct"] and _round(o.loc["dubai", "ptdf_Bpad_measured_max_pct"], 1) < 5, \
        "the discussion says Dubai's peak deficits with the pad are just under 5 % (worst observed year too)"
    assert o.loc["dubai", "aeh_Bpad_spread_p90_h"] <= 5 and o.loc["dubai", "ptdf_Bpad_spread_p90_pct"] <= 5,         "7.1 says the class of Dubai does not change with spread reports"
    hsum = rcsv(RES / "hub_summary.csv").set_index("hub")
    for h in o.index:  # two code paths, one result: the measured run here and summarize_hubs
        assert o.loc[h, "aeh_Bpad_measured_p90_h"] == hsum.loc[h, "aeh_Bpad_obs_p90_h"], f"{h}: obs_spread_check and hub_summary disagree"
        assert o.loc[h, "obs_p90_year"] == hsum.loc[h, "obs_p90_year"], f"{h}: observed P90 year differs"
    d = (o.aeh_B_spread_p90_h - o.aeh_B_measured_p90_h).abs()
    _n("obsspread_aehB_maxabs", d.max(), osrc + f": largest |spread - measured| hours of B in the observed P90 year, at {d.idxmax()}")
    put("obsspread_aehB_maxabs_hub", 0, osrc + ": its hub", text=_names([d.idxmax()], rcsv(RES / "hub_summary.csv")))


VARIANT_TEXT = {"pad_eps_0.65": "a pad effectiveness of 0.65", "pad_eps_0.70": "a pad effectiveness of 0.70", "pad_eps_0.90": "a pad effectiveness of 0.90",
                "fws_flow_0.95": "5 % less glycol flow", "fws_flow_0.90": "10 % less glycol flow",
                "cdu_share_0.4": "a CDU rack-side (hot-side) share of 0.4", "cdu_share_0.6": "a CDU rack-side (hot-side) share of 0.6"}


def robustness_plant() -> None:
    """Classes under the plant variants of robustness_plant.py (the 30 hubs)."""
    c = rcsv(RES / "robustness_plant_classes.csv").fillna("")
    sm = rcsv(RES / "hub_summary.csv").set_index("hub")
    src = "results/robustness_plant_classes.csv"
    x = c.set_index("hub")
    # the central variant must be the pipeline's result (two code paths, one answer)
    bad_b = [h for h in x.index if x.loc[h, "class_B_final__central"] != sm.loc[h, "class_B_final"]]
    bad_r = [h for h in x.index if x.loc[h, "class_R_final__central"] != sm.loc[h, "class_R_final"]]
    assert not bad_b and not bad_r, f"robustness_plant.py central differs from hub_summary.csv: B {bad_b}, R {bad_r}"
    for tag in ("B", "R"):
        th = x[x[f"changes_{tag}_thin"] != ""]
        _n(f"rob_{tag}_thin_n", len(th), f"{src}: hubs whose final class {tag} changes with a pad effectiveness of 0.65 (outside the marks)")
        ch = x[x[f"changes_{tag}"] != ""]
        _n(f"rob_{tag}_n_changed", len(ch), f"{src}: hubs whose final class {tag} changes under at least one plant variant")
        put(f"rob_{tag}_changed_hubs", _names(list(ch.index), sm.reset_index()) if len(ch) else "none", f"{src}: those hubs")
        for v, vt in VARIANT_TEXT.items():
            col = f"class_{tag}_final__{v}"
            moved = x[x[col] != x[f"class_{tag}_final__central"]]
            k = v.replace("pad_eps_", "eps").replace("fws_flow_", "flow").replace("cdu_share_", "cdu").replace(".", "")
            _n(f"rob_{tag}_{k}_n", len(moved), f"{src}: hubs whose final class {tag} changes with {vt}")
            put(f"rob_{tag}_{k}_text", "; ".join(f"{_names([h], sm.reset_index())} {x.loc[h, f'class_{tag}_final__central']} to {x.loc[h, col]}"
                                                 for h in moved.index) if len(moved) else "none", f"{src}: those changes")
    lg = rcsv(RES / "robustness_plant.csv")
    src = "results/robustness_plant.csv (station basis, P90 warm year)"
    st = lg[lg.basis == "station"]
    # B with 35 % propylene glycol: hours above the ceiling, median over the hubs, per variant
    pg = st[st.case == "B_pg35"].pivot_table(index="hub", columns="variant", values="aeh_h")
    act = pg[pg.central >= 50]
    _n("rob_pg35_n50", len(act), f"{src}: hubs with >= 50 h of B_pg35 in the P90 warm year")
    for v in ("fws_flow_0.95", "fws_flow_0.90", "cdu_share_0.4", "cdu_share_0.6"):
        k = v.replace("fws_flow_", "flow").replace("cdu_share_", "cdu").replace(".", "")
        put(f"rob_pg35_{k}_ratio_med", (act[v] / act["central"]).median(), f"{src}: median over hubs with >= 50 h of AEH(B_pg35, {v}) / AEH(B_pg35)", nd=2)
    # pad water near the 150 L/MWh line
    rp = st[st.case == "B_realistic_pad"].pivot_table(index="hub", columns="variant", values="water_l_per_mwh_it")
    near = rp[(rp.central - 150).abs() < 5].index
    put("rob_water_near150_hubs", _names(list(near), sm.reset_index()) if len(near) else "none", f"{src}: hubs whose realistic pad water is within 5 L/MWh of 150")
    for h in near:
        put(f"rob_{h}_waterRpad", rp.loc[h, "central"], f"{src}: {h} realistic pad water, central", nd=1)
    # night cuts with a 60 dB-per-decade sound law
    cu = st[st.variant == "sound_law_60"].pivot_table(index="hub", columns="case", values="aeh_h")
    cu = cu[cu.B_water >= 50]
    for h in ("singapore", "mumbai", "dubai"):
        put(f"curfew10_ratio60_{h}", cu.loc[h, "B_curfew10"] / cu.loc[h, "B_water"], f"{src}: {h} AEH(B_curfew10) / AEH(B_water) with a 60 dB-per-decade sound law", nd=2)
    put("curfew5_ratio60_max", (cu.B_curfew5 / cu.B_water).max(), f"{src}: largest AEH(B_curfew5) / AEH(B_water), 60 dB per decade", nd=2)


def robustness_stations() -> None:
    """Classes under the weather variants of robustness_stations.py: other stations, fit windows,
    report streams, whole-degree spreading and an elevation shift (the 30 hubs)."""
    f = RES / "robustness_stations.csv"
    assert f.stat().st_mtime > (RES / "hub_summary.csv").stat().st_mtime,         "robustness_stations.csv is older than hub_summary.csv: rerun robustness_stations.py after summarize_hubs"
    r = rcsv(f)
    src = "results/robustness_stations.csv"
    base = r[r.is_baseline]
    assert set(base.hub) == set(P1), "a hub has no baseline row in robustness_stations.csv"
    assert base.matches_hub_summary.all(), "a baseline of robustness_stations.py differs from hub_summary.csv"
    assert (base.builder_check == "identical").all(), "the series rebuilt by robustness_stations.py differs from load_station"
    v = r[~r.is_baseline]
    assert set(v[v.variant == "alt_station"].hub) == {"singapore", "johannesburg", "hyderabad", "sydney", "ashburn",
                                                      "frankfurt"}, \
        "Introduction item 6, 3.3 and 6.9 name the six hubs tested with another station"
    assert set(v[v.variant.str.startswith("stream_")].hub) == {"queretaro", "mumbai", "hyderabad"}, \
        "6.9 names the three hubs where one report stream was kept"
    _n("rst_n_rows", len(v), src + ": variant rows (not baseline), 30 hubs")
    _n("rst_n_hubs", v.hub.nunique(), src + ": hubs with at least one variant")
    ch = v[v.class_final_changed.astype(bool)]
    _n("rst_n_changed", len(ch), src + ": variant rows whose final class B differs from the baseline")
    put("rst_changed_text", "no final class changes" if len(ch) == 0 else
        "the final class changes at " + _names(sorted(set(ch.hub)), rcsv(RES / "hub_summary.csv")),
        src + ": summary of the class changes")
    b = base.set_index("hub")
    x = v.set_index(["hub", "variant"])
    # the fit windows: AEH moves, the class does not
    for w, k in (("fit_2016_2020", "fit1"), ("fit_2021_2024", "fit2")):
        sub = v[v.variant == w].set_index("hub")
        act = sub[b.loc[sub.index, "aeh_B_p90_h"] >= 50]
        ratio = act.aeh_B_p90_h / b.loc[act.index, "aeh_B_p90_h"]
        put(f"rst_{k}_ratio_min", ratio.min(), f"{src}: min over hubs with >= 50 h of AEH({w}) / AEH(baseline)", nd=2)
        put(f"rst_{k}_ratio_max", ratio.max(), f"{src}: max of that ratio", nd=2)
    # whole-degree reports spread type by type ("notch")
    no = v[v.variant == "notch_whole_types_only"].set_index("hub")
    _n("rst_notch_n", len(no), src + ": hubs with mixed report types (notch variant)")
    # 6.9: "Of the n_res_C stations that report in whole degrees Celsius (Section 3.3), rst_notch_n ... send most
    # reports in whole degrees and the rest in tenths"
    from hypocaust_atlas.module1_climate.validation import reporting_resolution
    wc = set()
    for fp in sorted((HERE.parents[1] / "data" / "processed" / "isd").glob("*.parquet")):
        if fp.stem in P1:
            s = rpq(fp)
            if reporting_resolution(s[(s.index.year >= 2016) & (s.index.year <= 2024)]["t_c"].dropna())[0] == 1.0:
                wc.add(fp.stem)
    assert set(no.index) <= wc, f"6.9 places the notch stations among the whole-degC stations of 3.3, not {set(no.index) - wc}"
    for h, note in no.note.items():
        m = re.search(r"x\.0 share t ([0-9.]+), td ([0-9.]+)", str(note))
        shares = (float(m.group(1)), float(m.group(2))) if m else (0.0, 0.0)
        assert 0.5 < min(shares) < 0.98, \
            f"6.9 says the notch stations send most reports in whole degrees and the rest in tenths: {h} {note}"
    _n("rst_notch_maxabs", (no.aeh_B_p90_h - b.loc[no.index, "aeh_B_p90_h"]).abs().max(), src + ": largest |AEH change|, notch")
    assert {"queretaro", "mumbai", "hyderabad"} <= set(no.index), "6.9 says the three stream hubs are among the notch stations"
    # the lapse rates of the elevation shift, read from the notes of its rows
    lr = v[v.variant == "station_lapse_to_hub"]
    rates = set()
    for note in lr.note:
        mm = re.search(r"dry bulb [-+0-9.]+ K \(([0-9.]+) K/km\), dew point [-+0-9.]+ K \(([0-9.]+) K/km\), after the mapping and on the observed hours", str(note))
        assert mm, f"a lapse row does not record its rates: {note}"
        rates.add((float(mm.group(1)), float(mm.group(2))))
    assert len(rates) == 1 and len(lr) == 3, f"6.9 gives one pair of lapse rates for three rebuilt series, found {rates} over {len(lr)} rows"
    lt_, ltd_ = rates.pop()
    put("lapse_t_c_per_km", lt_, src + ": station_lapse_to_hub rows, dry-bulb lapse rate, degC per km (robustness_stations.LAPSE_T_K_PER_KM)")
    put("lapse_td_c_per_km", ltd_, src + ": station_lapse_to_hub rows, dew-point lapse rate, degC per km (robustness_stations.LAPSE_TD_K_PER_KM)")
    # Singapore: Seletar refitted on its years after the step, against the other stations
    sg = b.loc["singapore"]
    put("rst_sg_fit_years", str(sg.fit_years).replace("-", " to "), src + ": singapore baseline fit years")
    _n("rst_sg_base", sg.aeh_B_p90_h, src + ": singapore baseline AEH B")
    for (hub, var, name), k in ((("singapore", "alt_station", "SINGAPORE CHANGI INTL"), "rst_sg_changi"),
                                (("singapore", "alt_station", "PAYA LEBAR"), "rst_sg_payalebar")):
        row = v[(v.hub == hub) & (v.variant == var) & (v.station_name == name)]
        assert len(row) == 1, (hub, var, name)
        _n(k, row.aeh_B_p90_h.iloc[0], f"{src}: {hub} {var} {name} AEH B")
        put(k + "_km", row.dist_km.iloc[0], f"{src}: {hub} {name} distance, km", nd=1)
    _n("rst_sg_untrimmed", x.loc[("singapore", "fit_2016_2024_untrimmed"), "aeh_B_p90_h"], src + ": singapore, every Seletar year kept")
    alt_fy = set(v[(v.hub == "singapore") & (v.variant == "alt_station")].fit_years.astype(str))
    assert alt_fy == {str(x.loc[("singapore", "fit_2016_2024_untrimmed"), "fit_years"])}, \
        f"the text says Changi, Paya Lebar and Seletar's whole record are fitted on the same years, got {alt_fy}"
    put("rst_sg_alt_fit_years", alt_fy.pop().replace("-", " to "), src + ": singapore, fit years of Changi, Paya Lebar and Seletar's whole record")
    for w, k in (("fit_2016_2020", "rst_sg_fit1"), ("fit_2021_2024", "rst_sg_fit2")):
        _n(k, x.loc[("singapore", w), "aeh_B_p90_h"], f"{src}: singapore {w} AEH B")
        put(k + "_years", str(x.loc[("singapore", w), "fit_years"]).replace("-", " to "), f"{src}: singapore {w} fit years")
    # Johannesburg: Irene (46 % of hours) against Lanseria, and an assumed shift to the hub's height
    j = v[v.hub == "johannesburg"]
    lan = j[(j.variant == "alt_station") & (j.station_name == "LANSERIA")]
    assert len(lan) == 1
    _n("rst_jnb_base", b.loc["johannesburg", "aeh_B_p90_h"], src + ": johannesburg baseline (Irene) AEH B")
    _n("rst_jnb_lanseria", lan.aeh_B_p90_h.iloc[0], src + ": johannesburg Lanseria AEH B")
    put("rst_jnb_lanseria_cov", 100 * lan.coverage.iloc[0], src + ": Lanseria coverage, %", nd=0)
    lp = j[j.variant == "station_lapse_to_hub"].set_index("station_name")
    _n("rst_jnb_lapse_irene", lp.loc["PRETORIA/IRENE", "aeh_B_p90_h"], src + ": johannesburg Irene shifted to the hub height")
    _n("rst_jnb_lapse_lanseria", lp.loc["LANSERIA", "aeh_B_p90_h"], src + ": johannesburg Lanseria shifted to the hub height")
    put("rst_jnb_lapse_irene_k", -lp.loc["PRETORIA/IRENE", "lapse_shift_t_k"], src + ": shift of the dry bulb at Irene, K (as a cooling)", nd=1)
    put("rst_jnb_lapse_lanseria_k", -lp.loc["LANSERIA", "lapse_shift_t_k"], src + ": shift of the dry bulb at Lanseria, K (as a cooling)", nd=1)
    # Hyderabad: Begumpet (73 %) against the new airport
    hy = v[(v.hub == "hyderabad") & (v.variant == "alt_station")]
    assert len(hy) == 1
    _n("rst_hyd_base", b.loc["hyderabad", "aeh_B_p90_h"], src + ": hyderabad baseline AEH B")
    _n("rst_hyd_alt", hy.aeh_B_p90_h.iloc[0], src + ": hyderabad Rajiv Gandhi airport AEH B")
    jh = next(h for h in load_hubs() if h.id == "johannesburg")
    _n("rst_jnb_hub_elev", jh.elev_m_blueprint, "configs/benchmark_hubs.yaml: johannesburg elev_m_blueprint (the project's site list, not checked)")
    # the same weather variants with the realistic coolant (class R)
    assert base.matches_hub_summary_R.all(), "a baseline class R of robustness_stations.py differs from hub_summary.csv"
    assert (v.fluid_realistic == v.hub.map(b.fluid_realistic)).all(), "every variant row keeps the paper's coolant"
    chr_ = v[v.class_R_final_changed.astype(bool)]
    _n("rst_n_changed_R", len(chr_), src + ": variant rows whose final class R (realistic coolant) differs from the baseline")
    put("rst_changed_R_text", "no final class changes" if len(chr_) == 0 else
        "the final class changes at " + _names(sorted(set(chr_.hub)), rcsv(RES / "hub_summary.csv")),
        src + ": summary of the class R changes")
    gly = v[v.fluid_realistic == "pg35"]
    _n("rst_n_rows_glycol", len(gly), src + ": variant rows at hubs whose realistic coolant is 35 % propylene glycol")
    _n("rst_n_hubs_glycol", gly.hub.nunique(), src + ": hubs with glycol among the variant rows")
    assert (v.aeh_Rpad_p90_h == 0).all() and (base.aeh_Rpad_p90_h == 0).all(), \
        "6.9 says that with the realistic coolant too the pad has no hour above the ceiling in the P90 warm year on any station-basis variant"
    assert len(chr_) == 0, "6.9 says no weather variant changes a final class with the realistic coolant either"
    flip = v[v.fluid_own_rule.notna() & (v.fluid_own_rule != v.fluid_realistic)]
    assert (flip.class_B_final == flip.class_R_final).all() and \
        (flip.class_R_final == flip.hub.map(b.class_R_final)).all(), \
        "6.9 says Queretaro's class with its synoptic reports alone is the same with either coolant"
    _n("rst_n_fluid_flip", len(flip), src + ": variant rows whose own weather would pick another coolant (fluid_own_rule)")
    assert set(zip(flip.hub, flip.variant)) == {("queretaro", "stream_synop_only")}, \
        f"6.9 names Queretaro's synoptic reports as the only variant whose own weather picks another coolant, got {set(zip(flip.hub, flip.variant))}"
    assert (flip.fluid_own_rule == "water").all() and (flip.fluid_realistic == "pg35").all(), \
        "6.9 says the paper keeps glycol at Queretaro and the rule of 6.3 would give water with its synoptic reports alone"
    # what 6.5 and 6.9 say about these variants
    assert len(ch) == 0, "6.9 says no weather variant changes a final class"
    assert (v.aeh_Bpad_p90_h == 0).all() and (base.aeh_Bpad_p90_h == 0).all(),         "6.9 says the pad has no hour above its ceiling in the P90 warm year on any station-basis variant"
    for hub in ("johannesburg", "hyderabad"):
        assert pd.isna(b.loc[hub, "class_B_observed_check"]), f"6.5 says {hub} has no observed check with its paper station"
        alt = v[(v.hub == hub) & (v.variant == "alt_station")]
        assert alt.class_B_observed_check.notna().all() and (alt.class_B_final == b.loc[hub, "class_B_final"]).all(),             f"6.5 says another station near {hub} allows an observed check and gives the same class"
    # the step in Seletar's record (seletar_step.py), the reason Seletar is refitted on its years after the step
    st = pd.read_csv(RES / "seletar_step.csv").set_index(["pair", "period"]).mean_diff_c
    ssrc = "results/seletar_step.csv: afternoon mean difference, Jan 2016-Aug 2018 minus 2019-2024"
    for pair, k in (("Seletar - Changi", "sg_step_chg"), ("Seletar - Paya Lebar", "sg_step_pl"), ("Paya Lebar - Changi", "sg_step_plchg")):
        put(k, st[(pair, "before")] - st[(pair, "after")], f"{ssrc}, {pair}", nd=1)
    assert st[("Seletar - Changi", "before")] - st[("Seletar - Changi", "after")] > 2 * (st[("Paya Lebar - Changi", "before")] - st[("Paya Lebar - Changi", "after")]),         "3.3 says the step is Seletar's: it must be much larger against Changi than Paya Lebar's own change"
    mo = pd.read_csv(RES / "seletar_step_monthly.csv").set_index("month").mean_diff_c
    before3, after3 = mo[["2018-06", "2018-07", "2018-08"]].mean(), mo[["2019-01", "2019-02", "2019-03"]].mean()
    step = st[("Seletar - Changi", "before")] - st[("Seletar - Changi", "after")]
    assert before3 - after3 > 0.8 * step, "3.3 places the step in September to December 2018"


def robustness_isd_filter() -> None:
    """Classes under a changed quality filter of the station reports:
    reports coded suspect kept, an outlier rule of our own, both (robustness_isd_filter.py). The paper keeps
    the filter; Section 6.9 reports the test and Table 2 marks Dubai with a double dagger."""
    import ast
    f, fd, ff = (RES / "robustness_isd_filter.csv", RES / "robustness_isd_filter_dubai.csv",
                 RES / "robustness_isd_filter_flags.csv")
    for x in (f, fd, ff):
        assert x.stat().st_mtime > (RES / "hub_summary.csv").stat().st_mtime, \
            f"{x.name} is older than hub_summary.csv: rerun robustness_isd_filter.py after summarize_hubs"
    src, dsrc = "results/robustness_isd_filter.csv", "results/robustness_isd_filter_dubai.csv"
    allr = rcsv(f, all_sites=True)
    r = rcsv(f)
    base = r[r.is_baseline].set_index("hub")
    assert set(base.index) == set(P1), "a hub has no baseline row in robustness_isd_filter.csv"
    ab = allr[allr.is_baseline]
    assert (ab.builder_check == "identical").all(), "the series rebuilt with the paper's codes differs from the paper's"
    assert ab.matches_hub_summary.astype(bool).all() and ab.matches_hub_summary_R.astype(bool).all(), \
        "a baseline of robustness_isd_filter.py differs from hub_summary.csv"
    assert "note" not in allr or allr.note.isna().all(), "a variant of robustness_isd_filter.py was not computed"
    assert (allr.pad_bad_years.fillna(0) == 0).all()
    v, va = r[~r.is_baseline], allr[~allr.is_baseline]
    assert set(v.variant) == {"keep_suspect", "outlier_rule", "keep_suspect_outlier"}
    assert (r.aeh_Bpad_p90_h == 0).all() and (r.aeh_Rpad_p90_h == 0).all(), \
        "6.9 says that with the pad no change of the filter leaves an hour above the ceiling in the P90 warm year on the station basis, with water or glycol (30 hubs)"
    _n("isd_n_rows", len(v), src + ": variant rows at the 30 hubs")
    # one class changes: Dubai, with the suspect reports kept (at every site with a station, heat-reuse sites included)
    chg = va[va.class_B_final_changed.astype(bool) | va.class_R_final_changed.astype(bool)]
    assert set(zip(chg.hub, chg.variant)) == {("dubai", "keep_suspect"), ("dubai", "keep_suspect_outlier")}, \
        f"6.9 says Dubai alone changes class, and only with the suspect reports kept; got {set(zip(chg.hub, chg.variant))}"
    assert (chg.base_class_B_final == "II-B").all() and (chg.class_B_final == "III-A").all() \
        and (chg.class_R_final == "III-A").all(), "6.9 says Dubai moves from II-B to III-A"
    assert base.loc["dubai", "fluid_realistic"] == "water", "6.9 says water is Dubai's realistic coolant"
    assert (chg.class_B == chg.base_class_B).all() and (chg.class_B_observed_check == "III-A").all(), \
        "6.9 says Dubai moves through its observed check, and its class on the station basis stays"
    assert not va.obs_years_changed.astype(bool).any(), "no observed year crosses the 90 % line in any variant"
    # the outlier rule
    o = v[v.variant == "outlier_rule"]
    d_or = max((o.aeh_B_p90_h - o.base_aeh_B_p90_h).abs().max(), (o.aeh_R_p90_h - o.base_aeh_R_p90_h).abs().max())
    _n("isd_or_maxabs", d_or, src + ": outlier_rule, largest |change| of the hours above the ceiling in the P90 warm year, B and R")
    assert (va.hot_removed == 0).all(), "6.9 says the outlier rule removes no hour of the paper's series at or above a ceiling"
    _n("isd_or_n_removed", o.hours_removed.sum(), src + ": outlier_rule, hours of 2016-2024 left out, 30 hubs")
    put("isd_spike_k", 8.0, "robustness_isd_filter.SPIKE_K (assumption), degC", nd=0)
    put("isd_spike_h", 3, "robustness_isd_filter.SPIKE_WINDOW_H (assumption), hours", text="3")
    put("isd_era_k", 15.0, "robustness_isd_filter.ERA_K (assumption), degC", nd=0)
    import robustness_isd_filter as rif
    assert (rif.SPIKE_K, rif.SPIKE_WINDOW_H, rif.ERA_K) == (8.0, 3, 15.0), "6.9 gives the thresholds of the rule"
    cs = r.pivot(index="hub", columns="variant", values="cold_summer_n")
    assert set(cs.index[cs.baseline > 0]) == {"paris", "marseille"}, "7.1 names Paris and Marseille only"
    for h in ("paris", "marseille"):
        _n(f"isd_cold_{h}", cs.loc[h, "baseline"], src + f": {h}, summer daytime readings of 9 degC or less with no dew point, 2016-2024")
        _n(f"isd_cold_{h}_or_removed", cs.loc[h, "baseline"] - cs.loc[h, "outlier_rule"], src + f": {h}, of those, left out by the outlier rule")
        assert 0 < cs.loc[h, "outlier_rule"] and cs.loc[h, "baseline"] - cs.loc[h, "outlier_rule"] < cs.loc[h, "baseline"] / 2, \
            "6.9 says the rule removes fewer than half of them"
    pa = rpq(HERE.parents[1] / "data" / "processed" / "isd" / "paris.parquet")
    pa = pa.set_axis(pa.index if pa.index.tz is not None else pa.index.tz_localize("UTC"))
    t16, t14 = pd.Timestamp("2020-08-09 16:00", tz="UTC"), pd.Timestamp("2020-08-09 14:00", tz="UTC")
    assert pa.at[t16, "t_c"] <= 9 and pd.isna(pa.at[t16, "td_c"]) and pd.Timestamp("2020-08-09 15:00", tz="UTC") not in pa.index, \
        "6.9 gives 8.0 degC at 16:00 UTC on 9 August 2020 at Paris, with no dew point, two hours after the reading before it"
    put("isd_paris_cold_t", pa.at[t16, "t_c"], "data/processed/isd/paris.parquet: 2020-08-09 16:00 UTC, degC")
    put("isd_paris_cold_prev", pa.at[t14, "t_c"], "data/processed/isd/paris.parquet: 2020-08-09 14:00 UTC, degC")
    # how far the cold readings at Paris lie below ERA5-Land in the same hour
    era_dir = HERE.parents[1] / "data" / "processed" / "era5land_hourly"
    era_pa = rpq(era_dir / "paris.parquet")["t_amb_c"]
    era_pa.index = era_pa.index.tz_convert("UTC")
    pc = pa[(pa.index.year >= 2016) & (pa.index.year <= 2024) & pa.index.month.isin([6, 7, 8]) & pa.index.hour.isin(range(10, 19))]
    pc = pc[(pc.t_c <= 9) & pc.td_c.isna()]
    gap = era_pa.reindex(pc.index) - pc.t_c
    assert len(pc) == CLAIMS["isd_cold_paris"]["value"] and gap.notna().all() and gap.min() >= 7.95, \
        "6.9 says every cold reading at Paris lies 8.0 degC or more below ERA5-Land, and counts the same readings as cold_summer()"
    assert gap.idxmax() == t16, "6.9 names 8.0 degC at 16:00 UTC on 9 August 2020 as the farthest of the cold readings from ERA5-Land"
    put("isd_paris_cold_gapmin", gap.min(), "data/processed/isd/paris.parquet and ERA5-Land: the 60 cold readings, smallest ERA5-Land minus reading, degC")
    put("isd_paris_cold_gapmax", gap.max(), "the same, largest, degC")
    fl = pd.read_csv(ff)
    t = pd.to_datetime(fl.timestamp_utc, utc=True)
    fl = fl[fl.hub.isin(P1) & (t.dt.year >= 2016) & (t.dt.year <= 2024)]
    fo = fl[fl.variant == "outlier_rule"]
    assert len(fo) == o.hours_removed.sum(), "the flags of the outlier rule are the hours it removes"
    agree = fo[(fo.t_c - fo.era5land_c).abs() <= 2.5]
    _n("isd_or_n_agree", len(agree), "results/robustness_isd_filter_flags.csv: outlier_rule, readings left out within 2.5 degC of ERA5-Land")
    assert set(agree.hub) == {"paris", "marseille"} and agree.spike.astype(bool).all() \
        and ((agree.prev_c - agree.era5land_c).abs() > 6).all() and ((agree.next_c - agree.era5land_c).abs() > 6).all(), \
        "6.9 says these readings, at Paris and Marseille, are left out because the readings on either side are far off"
    cd = fo[fo.hub.isin(["cheyenne", "dallas"])]
    assert (cd.era.astype(bool) & ~cd.spike.astype(bool)).all(), "6.9 says the rule removes them on ERA5-Land alone, none a spike"
    _n("isd_or_n_cd", len(cd), "results/robustness_isd_filter_flags.csv: outlier_rule, readings left out at Cheyenne and Dallas")
    # at how many of them ERA5-Land comes within 5 degC of the reading within the next 6 hours
    n_follow = 0
    for hub_, g_ in cd.assign(t_=pd.to_datetime(cd.timestamp_utc, utc=True)).groupby("hub"):
        e_ = rpq(HERE.parents[1] / "data" / "processed" / "era5land_hourly" / f"{hub_}.parquet")["t_amb_c"]
        e_.index = e_.index.tz_convert("UTC")
        for _, row_ in g_.iterrows():
            nxt6 = e_.reindex([row_.t_ + pd.Timedelta(hours=k) for k in range(1, 7)]).dropna()
            assert len(nxt6) > 0
            n_follow += int((nxt6 - row_.t_c).abs().min() < 5)
    assert len(cd) / 2 < n_follow < len(cd), "6.9 says ERA5-Land comes close to most of these readings, not all, within 6 hours"
    _n("isd_cd_n_follow", n_follow, "results/robustness_isd_filter_flags.csv and ERA5-Land: Cheyenne and Dallas readings that ERA5-Land comes within 5 degC of within the next 6 hours")
    assert set(fo.hub) <= {"paris", "marseille", "cheyenne", "dallas", "lulea", "queretaro", "saopaulo"}
    # reports coded suspect kept
    k = v[v.variant == "keep_suspect"].set_index("hub")
    dB = (k.aeh_B_p90_h - k.base_aeh_B_p90_h).abs()
    dR = (k.aeh_R_p90_h - k.base_aeh_R_p90_h).abs()
    assert dB.idxmax() == "saopaulo"
    _n("isd_ks_maxabs_exsp", max(dB.drop("saopaulo").max(), dR.drop("saopaulo").max()),
       src + ": keep_suspect, largest |change| of the hours above the ceiling in the P90 warm year, B and R, Sao Paulo aside")
    sp = k.loc["saopaulo"]
    _n("isd_sp_base", sp.base_aeh_B_p90_h, src + ": saopaulo baseline AEH B, P90 warm year")
    _n("isd_sp_ks", sp.aeh_B_p90_h, src + ": saopaulo keep_suspect AEH B, its own P90 warm year")
    put("isd_sp_y_base", str(int(base.loc["saopaulo", "p90_year"])), src + ": saopaulo baseline p90_year")
    put("isd_sp_y_ks", str(int(sp.p90_year)), src + ": saopaulo keep_suspect p90_year")
    yb, yk = ast.literal_eval(base.loc["saopaulo", "_aeh_by_year"]), ast.literal_eval(sp._aeh_by_year)
    assert set(yb) == set(yk)
    _n("isd_sp_year_maxabs", max(abs(yk[y] - yb[y]) for y in yb), src + ": saopaulo, largest |change| of a year's own hours")
    assert dR.loc["saopaulo"] == dB.loc["saopaulo"], "water is Sao Paulo's realistic coolant"
    lo = k.loc["london"]
    assert str(lo.t_max_obs_time).startswith("2022-07-19"), "6.9 dates London's hottest hour 19 July 2022"
    put("isd_london_tmax_ks", lo.t_max_obs_c, src + ": london keep_suspect, hottest hour of the observed basis, degC")
    put("isd_london_tmax_base", lo.base_t_max_obs_c, src + ": london baseline, hottest hour of the observed basis, degC")
    put("isd_london_ptdf_ks", lo.ptdf_B_obs_max_pct, src + ": london keep_suspect, PTDF obs. max of B with water, %", nd=0)
    assert abs(lo.base_ptdf_B_obs_max_pct - CLAIMS["london_ptdf_ob"]["value"]) < 0.05
    lb = base.loc["london"]
    assert abs(lb.ptdf_B_obs_max_pct - lb.ptdf_B_st_max_obsyears_pct) < 1e-9 and lb.ptdf_B_obs_max_pct < 99.95, \
        "6.3 says London's two peaks agree, below 100 %, because both maxima fall on the same filled hour"
    assert str(lb.t_max_obs_time).startswith("2022-07-19") and str(lb.t_max_obs_time) != str(lo.t_max_obs_time), \
        "6.9 says the paper's hottest observed hour at London is on the same day, at another hour"
    lsta = rpq(HERE.parents[1] / "data" / "processed" / "isd" / "london.parquet")
    lsta = lsta.set_axis(lsta.index if lsta.index.tz is not None else lsta.index.tz_localize("UTC"))
    for tt in (lb.t_max_obs_time, lo.t_max_obs_time):
        u = pd.Timestamp(tt).tz_convert("UTC")
        assert u not in lsta.index or pd.isna(lsta.at[u, "t_c"]), \
            f"6.9 says the paper fills London's dry bulb from the station basis at {u}"
    # Section 6.3's counts with the suspect reports kept: only London changes group
    def groups(ob, st):
        g = pd.Series("none", index=ob.index)
        act = ob > 0
        g[act & (ob > st + 0.5)], g[act & (ob < st - 0.5)] = "higher", "lower"
        g[act & ((ob - st).abs() <= 0.5)] = "same"
        return g
    hb = r[r.is_baseline & r.ptdf_B_obs_max_pct.notna()].set_index("hub")
    gb = groups(hb.ptdf_B_obs_max_pct, hb.ptdf_B_st_max_obsyears_pct)
    assert (gb == "higher").sum() == CLAIMS["n_peak_ob_higher"]["value"] and (gb == "same").sum() == CLAIMS["n_peak_ob_same"]["value"] \
        and (gb == "lower").sum() == CLAIMS["n_peak_ob_lower"]["value"], "the baseline rows give the counts of 6.3"
    hk = k[k.ptdf_B_obs_max_pct.notna()]
    gk = groups(hk.ptdf_B_obs_max_pct, hk.ptdf_B_st_max_obsyears_pct)
    moved = gk[gk != gb.reindex(gk.index)]
    assert list(moved.index) == ["london"] and moved.iloc[0] == "higher" and gb.loc["london"] == "same", \
        f"6.9 says London alone changes group in 6.3, from within half a point to higher, got {moved.to_dict()}"
    du = k.loc["dublin"]
    assert du.fluid_realistic == "pg35" and du.t_max_obs_c > rif.CEIL["pg35"] and str(du.t_max_obs_time).startswith("2022") \
        and int(du.obs_p90_year) != 2022 and du.class_R_final == "I", \
        "6.9 says Dublin's hottest hour passes the glycol ceiling in 2022, outside its observed P90 warm year, and Dublin stays class I"
    put("isd_dublin_tmax_ks", du.t_max_obs_c, src + ": dublin keep_suspect, hottest hour of the observed basis, degC")
    put("isd_dublin_tmax_base", du.base_t_max_obs_c, src + ": dublin baseline, hottest hour of the observed basis, degC")
    assert abs(base.tail_yearmax_bias_k.mean() - CLAIMS["tail_qm_yearmax_bias"]["value"]) < 0.01, \
        "the baseline rows give the bias of the yearly maximum of 6.1"
    put("isd_ks_tail_bias", k.tail_yearmax_bias_k.mean(), src + ": keep_suspect, mean over the 30 hubs of the bias of the yearly maximum (tail_check qm100), degC")
    put("isd_base_tail_bias2", base.tail_yearmax_bias_k.mean(), src + ": baseline, mean over the 30 hubs of the bias of the yearly maximum, degC", nd=2)
    put("isd_ks_tail_bias2", k.tail_yearmax_bias_k.mean(), src + ": keep_suspect, the same, degC", nd=2)
    mi = fl[(fl.hub == "milan") & (fl.variant == "keep_suspect_outlier") & (fl.t_c >= rif.CEIL["pg35"])]
    assert len(mi) == 1 and str(mi.timestamp_utc.iloc[0]).startswith("2018-01-03") and k.loc["milan", "hot_hours_added"] >= 1, \
        "6.9 says keeping the suspect reports lets in 35.0 degC at Milan on 3 January 2018, which the rule removes"
    put("isd_milan_t", mi.t_c.iloc[0], "results/robustness_isd_filter_flags.csv: milan, 3 Jan 2018, degC")
    put("isd_milan_era", mi.era5land_c.iloc[0], "results/robustness_isd_filter_flags.csv: milan, 3 Jan 2018, ERA5-Land, degC")
    # Dubai's one hour (robustness_isd_filter.dubai_one_hour)
    dd = pd.read_csv(fd).set_index("case")
    p0 = dd.loc["paper: both dew points filled"]
    b1 = dd.loc["both put back, first report at 09:00"]
    only9, only10 = dd.loc["09:00 put back, first report"], dd.loc["10:00 put back"]
    oth = dd.loc["both put back, other report at 09:00"]
    hs = rcsv(RES / "hub_summary.csv").set_index("hub").loc["dubai"]
    assert p0.class_B_final == hs.class_B_final == "II-B" and int(p0.obs_p90_year) == int(hs.obs_p90_year)
    assert abs(p0.ptdf_Bpad_obs_p90_pct - CLAIMS["dubai_ptdfpadobs_p90"]["value"]) < 0.01
    ks = k.loc["dubai"]
    assert b1.class_B_final == ks.class_B_final == "III-A" and b1.aeh_Bpad_obs_p90_h == ks.aeh_Bpad_obs_p90_h \
        and abs(b1.ptdf_Bpad_obs_p90_pct - ks.ptdf_Bpad_obs_p90_pct) < 0.01, "the Dubai table and the main table agree"
    assert only9.class_B_final == "III-A" and only10.class_B_final == "II-B" and oth.class_B_final == "II-B", \
        "6.9 says the 09:00 dew point alone moves the class, the 10:00 one does not, and the other 09:00 report keeps II-B"
    assert b1.ptdf_Bpad_obs_p90_pct > 5 > oth.ptdf_Bpad_obs_p90_pct and p0.ptdf_Bpad_obs_p90_pct < 5
    days = {s_.split(" ")[0] for s_ in str(b1.pad_short_obs_p90).split("; ")}
    assert days == {"2023-08-25"} and int(b1.obs_p90_year) == 2023, f"6.9 dates Dubai's hours 25 August 2023, got {days}"
    _n("isd_dubai_aeh_ks", b1.aeh_Bpad_obs_p90_h, dsrc + ": both dew points put back, pad hours short in the observed P90 year")
    put("isd_dubai_ptdf_first", b1.ptdf_Bpad_obs_p90_pct, dsrc + ": both put back, first report at 09:00, peak deficit, %")
    put("isd_dubai_ptdf_other", oth.ptdf_Bpad_obs_p90_pct, dsrc + ": both put back, other report at 09:00, peak deficit, %")
    for key, val, what in (("isd_dubai_td09", b1.td_09_c, "dew point reported at 09:00 UTC, first report"),
                           ("isd_dubai_td10", b1.td_10_c, "dew point reported at 10:00 UTC"),
                           ("isd_dubai_fill09", p0.td_09_c, "dew point the paper fills at 09:00 UTC"),
                           ("isd_dubai_fill10", p0.td_10_c, "dew point the paper fills at 10:00 UTC"),
                           ("isd_dubai_t09_other", oth.t_09_c, "dry bulb of the other report at 09:00 UTC"),
                           ("isd_dubai_td09_other", oth.td_09_c, "dew point of the other report at 09:00 UTC")):
        put(key, val, f"{dsrc}: {what}, degC")
    assert b1.t_09_c == p0.t_09_c and b1.t_10_c == p0.t_10_c, "6.9 says only the dew points differ"
    rep = [x.split() for x in str(p0.reports_0900).split("; ")]
    assert [x[0] for x in rep] == ["FM-12", "FM-15"], f"6.9 says the first report at 09:00 is synoptic and the other hourly, got {rep}"
    tmp1, dew1, tmp2, dew2 = rep[0][2], rep[0][4], rep[1][2], rep[1][4]
    assert tmp1[-3] != "0" or dew1[-3] != "0", "6.9 says the synoptic report is in tenths"
    assert tmp2[-3] == "0" and dew2[-3] == "0", "6.9 says the hourly report is in whole degrees"
    assert round(b1.t_09_c) == oth.t_09_c and round(b1.td_09_c) == oth.td_09_c, "6.9 says the two reports agree to the nearest degree"
    put("isd_dubai_t09", b1.t_09_c, f"{dsrc}: dry bulb of the first report at 09:00 UTC (FM-12), degC")
    sta = rpq(HERE.parents[1] / "data" / "processed" / "isd" / "dubai.parquet")
    si = sta.index if sta.index.tz is not None else sta.index.tz_localize("UTC")
    sta = sta.set_axis(si)
    for hh, key in (("08:00", "isd_dubai_td08"), ("11:00", "isd_dubai_td11")):
        tdv = sta.at[pd.Timestamp(f"2023-08-25 {hh}", tz="UTC"), "td_c"]
        assert pd.notna(tdv) and tdv > 29, f"6.9 says the kept report at {hh} is humid"
        put(key, tdv, f"data/processed/isd/dubai.parquet: dew point kept at {hh} UTC on 25 Aug 2023, degC")
    assert min(CLAIMS["isd_dubai_td08"]["value"], CLAIMS["isd_dubai_td11"]["value"]) - max(p0.td_09_c, p0.td_10_c) > 10, \
        "6.9 says the filled dew points are much drier than the kept reports around them"


def text_guards() -> None:
    """Facts that sentences of the text state in words."""
    s = rcsv(RES / "hub_summary.csv").set_index("hub")
    assert CLAIMS["pad_years_nonzero"]["value"] == 1, "6.5 says the pad (water) falls short in one hub-year only"
    m = rpq(RES / "hub_year_metrics.parquet")
    g = m[(m.basis == "station") & (m.case == "B_wetted_pad") & (m["mode"] == "ad") & (m.aeh_h > 0)]
    assert set(g.hub) == {"dubai"}, "6.5 says that hub-year is at Dubai"
    assert CLAIMS["hr_olkaria_aehB"]["value"] == 0, "6.6 says Olkaria / Naivasha has no hour above the ceiling of B today"
    assert CLAIMS["fut585_pad_chp_max_anyyear"]["value"] == 1, "6.6 says the longest CHP run at Dubai is one day"
    j = rcsv(RES / "station_check.csv").set_index("hub").loc["johannesburg"]
    hub_z = CLAIMS["rst_jnb_hub_elev"]["value"]
    assert j.z_station_m < hub_z and j.z_cell_m < hub_z, "7.1 says the Johannesburg station and cell lie below the hub's listed height"
    g = m[(m.basis == "station") & (m.case == "B_ro_misting") & (m["mode"] == "ad") & (m.aeh_h > 0)]
    assert set(g.hub) <= {"dubai"}, "6.5 says misting falls short at Dubai only"
    assert CLAIMS["n_R_pad_aeh_p90_nonzero"]["value"] == 0, "6.5 says the pad covers the P90 year at every hub with the realistic coolant"
    assert CLAIMS["n_final_IIIA"]["value"] == 0 and CLAIMS["n_final_IIIB"]["value"] == 0, "6.5 says no hub is in class III"
    assert CLAIMS["n_obs_changed"]["value"] == 0, "6.5 says the observed check changes no final class"
    assert s.loc["dubai", "class_B_final"] == "II-B" and bool(s.loc["dubai", "iib_by_volume"]) and bool(s.loc["dubai", "iib_by_basin"]),         "6.5 says Dubai is II-B by its water use and its basin"
    c = rcsv(RES / "robustness_plant_classes.csv").set_index("hub")
    assert c.loc["dubai", "class_B_final__pad_eps_0.70"] == "III-A", "6.5 says Dubai is III-A with a pad of 0.70"
    near = CLAIMS["rob_water_near150_hubs"]["value"]
    assert near == "Dallas-Fort Worth", "6.5 names Dallas-Fort Worth as the hub on the 150 L/MWh line"
    assert s.loc["dallas", "class_R_final"] == "II-B" and bool(s.loc["dallas", "iib_by_basin"]), "6.9 says Dallas is II-B by its basin anyway"
    # 6.3: the 10 dB cut adds the most hours at Dubai
    st = m[(m.basis == "station") & (m["mode"] == "dry")].merge(s[["p90_year"]].reset_index(), on="hub")
    st = st[st.year == st.p90_year].pivot_table(index="hub", columns="case", values="aeh_h")
    assert (st.B_curfew10 - st.B_water).idxmax() == "dubai", "6.3 says the 10 dB cut adds the most hours at Dubai"
    # 6.9: the variants that change no class
    for tag in ("B", "R"):
        for k in ("eps090", "flow095", "flow090", "cdu04", "cdu06"):
            assert CLAIMS[f"rob_{tag}_{k}_n"]["value"] == 0, f"6.9 says {k} changes no class ({tag})"
    assert CLAIMS["rob_B_eps070_text"]["value"] == "Dubai / Abu Dhabi II-B to III-A", "6.9 says only Dubai changes with water at 0.70"
    assert CLAIMS["rob_B_eps065_text"]["value"] == CLAIMS["rob_B_eps070_text"]["value"], "6.9 says the pad of 0.65 moves the same class with water as 0.70"
    assert CLAIMS["rob_R_n_changed"]["value"] == CLAIMS["rob_R_eps070_n"]["value"],         "7 names the hubs changed by any plant variant (rob_R_changed_hubs) as those of the pad at 0.70"
    assert c.loc["phoenix", "class_R_final__pad_eps_0.70"] == "III-A" and s.loc["phoenix", "fluid_realistic"] == "pg35",         "7 says Phoenix, with glycol and a pad of 0.70, moves to class III-A"
    assert int(m[(m.hub == "phoenix") & (m.case == "B_wetted_pad") & (m["mode"] == "ad")].aeh_h.max()) == 0,         "7 says Phoenix with a pad has no hour above the ceiling in any year"


def heat_reuse() -> None:
    """The four sites added for heat reuse (Phase 3): reported in rows of their own, never in the
    statistics over sites."""
    s = rcsv(RES / "hub_summary.csv", all_sites=True)
    assert set(s.loc[~s.in_paper1.astype(bool), "hub"]) == set(HEAT_REUSE), "hub_summary.csv and the configuration disagree on the heat-reuse sites"
    src = "results/hub_summary.csv (heat-reuse sites)"
    x = s.set_index("hub")
    _n("hr_n_sites", len(HEAT_REUSE), "configs/benchmark_hubs.yaml: sites with in_paper1 false")
    put("hr_sites", _names(list(HEAT_REUSE), s), src + ": names, in the order of the configuration")
    for hub in HEAT_REUSE:
        r = x.loc[hub]
        for col, k, nd in (("aeh_B_p90_h", "aehB", 0), ("ptdf_B_p90_pct", "ptdfB", 0), ("water_Bpad_p90_l_per_mwh", "waterpad", 0),
                           ("aeh_B_max_h", "aehBmax", 0)):
            put(f"hr_{hub}_{k}", float(r[col]), f"{src}: {hub} {col}", nd=nd)
        put(f"hr_{hub}_class", r.class_B_final, f"{src}: {hub} class_B_final")
    for c, k in (("I", "I"), ("II-A", "IIA"), ("II-B", "IIB"), ("III-A", "IIIA"), ("III-B", "IIIB")):
        _n(f"hr_n_final_{k}", (x.loc[list(HEAT_REUSE), "class_B_final"] == c).sum(), f"{src}: class_B_final == {c}")
    # futures at Olkaria / Naivasha (raw ERA5-Land, no station)
    fs = rcsv(RES / "futures_summary.csv", all_sites=True)
    fb = rcsv(RES / "futures_by_model.csv", all_sites=True)
    col = "B_water_dry_aeh_h_p90"
    for scen, tag in (("ssp245", "245"), ("ssp585", "585")):
        o = fs[(fs.scenario == scen) & (fs.hub == "olkaria")]
        assert len(o) == 1
        _n(f"fut{tag}_olkaria_aeh_max", o[f"{col}__max"].iloc[0], f"results/futures_summary.csv: olkaria, {scen}, highest model (raw ERA5-Land basis)")
        ob = fb[(fb.scenario == scen) & (fb.hub == "olkaria")]
        assert len(ob) == 5, f"olkaria {scen}: {len(ob)} models"
        _n(f"fut{tag}_olkaria_n_models", (ob[col] > 0).sum(), f"results/futures_by_model.csv: olkaria, {scen}, models with any hour above the ceiling of B")
        # the counts above are read in today's P90 year, a tie-break year there; the worst future year too
        _n(f"fut{tag}_olkaria_anyyear_max", o["B_water_dry_aeh_h_max__max"].iloc[0],
           f"results/futures_summary.csv: olkaria, {scen}, highest model, worst of the 26 years (raw ERA5-Land basis)")
        assert o["B_water_dry_aeh_h_max__max"].iloc[0] > o[f"{col}__max"].iloc[0], "6.6 says the worst future year at Olkaria gives more hours than its P90 year"
    assert x.loc["olkaria", "cddh_B_p90_kh"] == 0 and x.loc["olkaria", "aeh_B_p90_h"] == 0 and x.loc["olkaria", "aeh_B_max_h"] > 0, \
        "6.6 says Olkaria has no hour in today's P90 warm year (a tie-break year) but some in its worst year"


def text_guards_2() -> None:
    s = rcsv(RES / "hub_summary.csv").set_index("hub")
    m = rpq(RES / "hub_year_metrics.parquet")
    # --- Singapore: the median hub under each option for Seletar's record (Section 6.9)
    r = rcsv(RES / "robustness_stations.csv")
    src = "results/robustness_stations.csv"
    base = r[r.is_baseline].set_index("hub").aeh_B_p90_h
    _n("sgopt_median_base", base.median(), src + ": median over the 30 hubs of aeh_B_p90_h, baseline")
    sg = r[r.hub == "singapore"]
    opts = {"untrimmed": sg[sg.variant == "fit_2016_2024_untrimmed"],
            "changi": sg[(sg.variant == "alt_station") & (sg.station_name == "SINGAPORE CHANGI INTL")],
            "payalebar": sg[(sg.variant == "alt_station") & (sg.station_name == "PAYA LEBAR")]}
    for k, row in opts.items():
        assert len(row) == 1, k
        b2 = base.copy()
        b2["singapore"] = row.aeh_B_p90_h.iloc[0]
        _n(f"sgopt_median_{k}", b2.median(), f"{src}: median over the 30 hubs with Singapore's hours from {k}")
    # --- other stations at Sydney, Ashburn and Frankfurt; report streams at Queretaro (Section 6.9)
    bb = r[r.is_baseline].set_index("hub")
    for hub, name, k in (("sydney", "SYDNEY INTL", "syd"), ("ashburn", "LESSBURG EXECUTIVE AIRPORT", "ash"),
                         ("frankfurt", "WIESBADEN AAF", "fra")):
        row = r[(r.hub == hub) & (r.variant == "alt_station") & (r.station_name == name)]
        assert len(row) == 1, (hub, name)
        _n(f"rst_{k}_base", bb.loc[hub, "aeh_B_p90_h"], f"{src}: {hub} baseline AEH B")
        _n(f"rst_{k}_alt", row.aeh_B_p90_h.iloc[0], f"{src}: {hub} {name} AEH B")
        put(f"rst_{k}_alt_cov", 100 * row.coverage.iloc[0], f"{src}: {name}, share of hours, %", nd=0)
        assert abs(_cov_8766(hub) - bb.loc[hub, "coverage"]) < 5e-4, f"{hub}: robustness_stations.csv coverage differs from the ISD file"
        put(f"rst_{k}_base_cov", 100 * _cov_full(hub), f"data/processed/isd/{hub}.parquet: baseline station, share of hours 2016-2024, % (full precision, _cov_full)", nd=0)
        assert row.class_B_final.iloc[0] == bb.loc[hub, "class_B_final"], f"6.9 says the other station at {hub} keeps the class"
    _n("rst_qro_base", bb.loc["queretaro", "aeh_B_p90_h"], src + ": queretaro baseline AEH B")
    assert abs(_cov_8766("queretaro") - bb.loc["queretaro", "coverage"]) < 5e-4, "queretaro: robustness_stations.csv coverage differs from the ISD file"
    put("rst_qro_base_cov", 100 * _cov_full("queretaro"), "data/processed/isd/queretaro.parquet: baseline, share of hours 2016-2024, % (full precision, _cov_full)", nd=0)
    for v, k in (("stream_metar_only", "metar"), ("stream_synop_only", "synop")):
        row = r[(r.hub == "queretaro") & (r.variant == v)]
        assert len(row) == 1
        _n(f"rst_qro_{k}", row.aeh_B_p90_h.iloc[0], f"{src}: queretaro {v} AEH B")
        put(f"rst_qro_{k}_cov", 100 * row.coverage.iloc[0], f"{src}: queretaro {v}, share of hours, %", nd=0)
    o = rcsv(RES / "obs_spread_check.csv").set_index("hub")
    assert o.loc["frankfurt", "step_t_c"] == 1.0, "6.9 says the station of Frankfurt reports whole degrees Celsius"
    assert abs(o.loc["ashburn", "step_t_c"] - 5 / 9) < 1e-3, "6.9 says Dulles, the station of Ashburn, reports whole degrees Fahrenheit"
    hy = r[(r.hub == "hyderabad") & (r.variant == "station_lapse_to_hub")]
    assert len(hy) == 1 and "RAJIV GANDHI" in hy.station_name.iloc[0], "6.9 says only the Rajiv Gandhi station is shifted at Hyderabad"
    _n("rst_hyd_lapse_alt", hy.aeh_B_p90_h.iloc[0], src + ": hyderabad, Rajiv Gandhi station shifted to the hub height, AEH B")
    put("rst_hyd_lapse_alt_k", hy.lapse_shift_t_k.iloc[0], src + ": that shift of the dry bulb, degC (a warming)", nd=1)
    assert hy.lapse_shift_t_k.iloc[0] > 0
    # the fit windows: Singapore's first half is 2019 to 2020
    for w in ("fit_2016_2020", "fit_2021_2024"):
        sub = r[r.variant == w].set_index("hub")
        act = sub[bb.loc[sub.index, "aeh_B_p90_h"] >= 50]
        ratio = act.aeh_B_p90_h / bb.loc[act.index, "aeh_B_p90_h"]
        if w == "fit_2016_2020":
            assert ratio.idxmax() == "singapore", "6.9 says the top of the first-half range is Singapore's"
            put("rst_fit1_ratio_max_exsg", ratio.drop("singapore").max(), f"{src}: max over hubs with >= 50 h, Singapore left out, of AEH({w}) / AEH(baseline)", nd=2)
    for w, k in (("fit_2016_2020", "fit1"), ("fit_2021_2024", "fit2")):
        _n(f"rst_ash_{k}", r[(r.hub == "ashburn") & (r.variant == w)].aeh_B_p90_h.iloc[0], f"{src}: ashburn (Dulles) {w} AEH B")
        put(f"rst_ash_{k}_year", int(r[(r.hub == "ashburn") & (r.variant == w)].p90_year.iloc[0]),
            f"{src}: ashburn (Dulles) {w}, its own P90 warm year", text=str(int(r[(r.hub == "ashburn") & (r.variant == w)].p90_year.iloc[0])))
    assert len(set(r[r.hub == "ashburn"].class_B_final)) == 1, "3.3 says Ashburn stays in one class under every weather variant"
    for w, k in (("fit_2016_2020", "fit1"), ("fit_2021_2024", "fit2")):
        sub = r[r.variant == w].set_index("hub")
        assert len(sub) == len(P1)
        _n(f"rst_{k}_n_yearchg", int((sub.p90_year != bb.loc[sub.index, "p90_year"]).sum()), f"{src}: hubs whose P90 warm year under {w} differs from the baseline's")
    # --- Paris: the observed peak with a series trim chiller, beside the dry-only peak (Section 7, Conclusion 2)
    ob = m[(m.case == "B_water") & (m["mode"] == "dry") & (m.basis == "observed") & (m.hub == "paris")]
    put("paris_trim_ob", ob.ptdf_trim_pct.max(), "results/hub_year_metrics.parquet: paris B_water dry observed, max ptdf_trim_pct over the observed years", nd=0)
    assert abs(ob.ptdf_trim_pct.max() - s.loc["paris", "ptdf_trim_B_obs_max_pct"]) < 1e-3   # the summary CSV keeps 3 decimals
    assert abs(ob.ptdf_max_pct.max() - CLAIMS["paris_ptdf_ob"]["value"]) < 1e-6, "paris_ptdf_ob is the observed maximum"
    # --- Dubai's pad, year by year, on each basis (Section 6.5)
    pad = m[(m.case == "B_wetted_pad") & (m["mode"] == "ad") & (m.hub == "dubai")]
    psrc = "results/hub_year_metrics.parquet: dubai B_wetted_pad ad"
    for b_, k in (("station", "station"), ("observed", "obs")):
        g = pad[pad.basis == b_]
        _n(f"dubai_pad_years_{k}", g.year.nunique(), f"{psrc}, {b_} basis: years")
        _n(f"dubai_pad_years_short_{k}", (g.aeh_h > 0).sum(), f"{psrc}, {b_} basis: years with AEH > 0")
    sh = pad[(pad.basis == "observed") & (pad.aeh_h > 0)].aeh_h
    _n("dubai_pad_obs_short_min", sh.min(), psrc + ", observed basis: smallest AEH of the years short")
    _n("dubai_pad_obs_short_max", sh.max(), psrc + ", observed basis: largest AEH of the years short")
    assert CLAIMS["dubai_pad_years_short_station"]["value"] == 1, "6.5 says the pad falls short in one station-basis year"
    assert CLAIMS["dubai_pad_obs_short_max"]["value"] == CLAIMS["dubai_aehpadobsmax"]["value"]
    # --- vapor and the screen's dry-air ceiling (Sections 3.4 and 6.2): B with water, sea level, fans at full speed
    from hypocaust_atlas.config import build_chain, load_defaults
    from hypocaust_atlas.core_physics import psychrometrics as psy
    d = load_defaults()
    t_lim = d.rack.t_tcs_max_c - d.rack.dT_ctrl_k
    ch = build_chain(d, "B_baseline", "water")
    p0 = np.array([101325.0])

    def ceil(w: float, moist: bool) -> float:
        t = 33.5
        for _ in range(60):
            if moist:
                rho = psy.moist_air_density(np.array([t]), np.array([w]), p0)
                cpf = psy.moist_cp_factor(np.array([w]))
            else:
                rho, cpf = p0 / (287.058 * (t + 273.15)), 1.0     # as pipelines/global_era5_stream.py
            t = t_lim - float(ch.stack_k(rho, np.array([1.0]), cpf)[0])
        return t
    vsrc = "model: config.build_chain(B_baseline, water).stack_k, fans at full speed, 101,325 Pa: dry-air ceiling minus moist-air ceiling"
    for w, k in ((0.010, "w10"), (0.025, "w25")):
        dt = ceil(w, False) - ceil(w, True)
        assert dt > 0, "3.4 says the plant's ceiling in humid air lies below the screen's dry-air ceiling (B)"
        put(f"vap_B_dT_{k}", dt, f"{vsrc}, w = {w} kg/kg, degC", nd=3)
        t = np.array([33.5])
        rho_d = float(p0[0] / (287.058 * (33.5 + 273.15)))
        rho_m = float(psy.moist_air_density(t, np.array([w]), p0)[0])
        assert rho_m < rho_d and rho_m * float(psy.moist_cp_factor(np.array([w]))[0]) > rho_d, \
            "3.4 says vapor makes the air lighter but raises its heat capacity per unit volume"
    _n("vap_w_lo_g", 10, "the humidity ratios of the check above, g of vapor per kg of dry air")
    _n("vap_w_hi_g", 25, "same")
    # --- the heat-reuse sites in the futures (Section 6.6) and Chicago under the plant variants (Section 6.9)
    fs = rcsv(RES / "futures_summary.csv", all_sites=True)
    col = "B_water_dry_aeh_h_p90"
    for hub in ("chicago", "southholland", "stockholm"):
        for scen, tag in (("ssp245", "245"), ("ssp585", "585")):
            x = fs[(fs.scenario == scen) & (fs.hub == hub)]
            assert len(x) == 1, (hub, scen)
            _n(f"futhr_{hub}_now", x[f"{col}__now"].iloc[0], f"results/futures_summary.csv: {hub}, today's P90 hours")
            _n(f"fut{tag}_{hub}_min", x[f"{col}__min"].iloc[0], f"results/futures_summary.csv: {hub}, {scen}, lowest model")
            _n(f"fut{tag}_{hub}_max", x[f"{col}__max"].iloc[0], f"results/futures_summary.csv: {hub}, {scen}, highest model")
            _n(f"fut{tag}_{hub}_anyyear_max", x["B_water_dry_aeh_h_max__max"].iloc[0],
               f"results/futures_summary.csv: {hub}, {scen}, highest model, worst of the 26 years")
    assert CLAIMS["futhr_chicago_now"]["value"] == CLAIMS["hr_chicago_aehB"]["value"]
    _n("futhr_southholland_max", max(CLAIMS["fut245_southholland_max"]["value"], CLAIMS["fut585_southholland_max"]["value"]),
       "results/futures_summary.csv: southholland, highest model over both scenarios")
    assert CLAIMS["futhr_stockholm_now"]["value"] == 0 and CLAIMS["fut245_stockholm_max"]["value"] == 0 \
        and CLAIMS["fut585_stockholm_max"]["value"] == 0, "6.6 says Stockholm has no hour above the ceiling in any model in today's P90 warm year"
    hr_s = rcsv(RES / "hub_summary.csv", all_sites=True).set_index("hub")
    assert hr_s.loc["stockholm", "cddh_B_p90_kh"] == 0, "6.6 says Stockholm's P90 warm year is only a tie-break year"
    assert CLAIMS["fut245_stockholm_anyyear_max"]["value"] > 0 and CLAIMS["fut585_stockholm_anyyear_max"]["value"] > 0, \
        "6.6 says Stockholm has hours in its worst future year in the highest model"
    ca = rcsv(RES / "robustness_plant_classes.csv", all_sites=True).fillna("").set_index("hub")
    chg = [p.split(": ") for p in ca.loc["chicago", "changes_R"].split("; ") if p]
    assert chg and len({c for _, c in chg}) == 1, "6.9 says Chicago moves to one class under the variants it names"
    order = ["pad_eps_0.70", "fws_flow_0.95", "fws_flow_0.90", "cdu_share_0.4", "cdu_share_0.6", "pad_eps_0.90"]
    vs = sorted((v for v, _ in chg), key=order.index)
    put("hr_chicago_rob_R_text", (", ".join(VARIANT_TEXT[v] for v in vs[:-1]) + " or " + VARIANT_TEXT[vs[-1]]) if len(vs) > 1 else VARIANT_TEXT[vs[0]],
        "results/robustness_plant_classes.csv: chicago changes_R, the variants")
    put("hr_chicago_rob_R_class", chg[0][1], "results/robustness_plant_classes.csv: chicago changes_R, the class")
    sa = rcsv(RES / "hub_summary.csv", all_sites=True).set_index("hub")
    assert ca.loc["chicago", "class_R_final__central"] == sa.loc["chicago", "class_R_final"], "robustness_plant.py central differs at Chicago"
    put("hr_chicago_class_R", sa.loc["chicago", "class_R_final"], "results/hub_summary.csv: chicago class_R_final")
    assert sa.loc["chicago", "fluid_realistic"] == "pg35", "6.9 says Chicago needs glycol"
    assert ca.loc["chicago", "changes_R_cdu_wide"] == "cdu_share_0.3: III-A", "6.9 says Chicago also moves with a CDU share of 0.3"
    assert ca.loc["chicago", "changes_R_thin"] == "III-A", "6.9 says Chicago also moves with a pad of 0.65"
    assert ca.loc["chicago", "changes_B"] == "" and ca.loc["chicago", "changes_B_thin"] == "" and ca.loc["chicago", "changes_B_cdu_wide"] == "", \
        "6.9 names Chicago's moves with the realistic coolant only"
    for h in set(HEAT_REUSE) - {"chicago"}:
        assert all(ca.loc[h, c] == "" for c in ("changes_B", "changes_R", "changes_B_thin", "changes_R_thin", "changes_B_cdu_wide", "changes_R_cdu_wide")), \
            f"6.9 says only Chicago moves among the heat-reuse sites ({h})"
    # --- the station records against their neighbours (Section 3.3; neighbour_check.py, descriptive)
    # all_sites: Chicago (a heat-reuse site) is read only for the guard on the stations chosen by hand
    nb_all = rcsv(RES / "neighbour_check.csv", all_sites=True, dtype={"neighbour": str})
    ny_all = rcsv(RES / "neighbour_check_yearly.csv", all_sites=True, dtype={"neighbour": str})
    nsrc = "results/neighbour_check.csv"
    usable = nb_all.neighbour.notna() & nb_all.enough_hours.fillna(False).astype(bool) & nb_all.yearly_range_c.notna()
    # every count of the paper reads the 30 hubs' own stations (role "used"); the stations that isd_stations.PREFER
    # passed over (role "passed_over") give the reason for that choice at Ashburn
    assert set(nb_all.role) == {"used", "passed_over"}
    assert set(nb_all[nb_all.role == "passed_over"].hub) == {"chicago", "ashburn"}, "only Chicago and Ashburn have a station chosen by hand"
    in_p1 = nb_all.hub.isin(P1)
    ok = nb_all[usable & (nb_all.role == "used") & in_p1]
    po = nb_all[usable & (nb_all.role == "passed_over") & in_p1]
    ny = ny_all[(ny_all.role == "used") & ny_all.hub.isin(P1)]
    checked = sorted(set(ok.hub))
    _n("nb_n_hubs_checked", len(checked), nsrc + ": hubs with a neighbour of 1,500 common afternoon hours in each half")
    two = ok.groupby("hub").size()
    two = two[two >= 2].index
    _n("nb_n_hubs_two", len(two), nsrc + ": hubs with two such neighbours")
    none = sorted(P1 - set(checked))
    _n("nb_n_hubs_none", len(none), nsrc + ": hubs without such a neighbour")
    put("nb_hubs_none", _names(none, s.reset_index()), nsrc + ": those hubs")
    _n("nb_n_pairs", len(ok), nsrc + ": usable pairs")
    put("nb_step_median", ok.abs_step_c.median(), nsrc + ": median |mean 2021-2024 - mean 2016-2020| of the afternoon difference over the usable pairs, degC", nd=1)
    put("nb_range_median", ok.yearly_range_c.median(), nsrc + ": median range of the yearly mean afternoon difference over the usable pairs, degC", nd=1)
    mr = ok[ok.hub.isin(two)].groupby("hub").yearly_range_c.min().sort_values(ascending=False)
    put("nb_minrange_max", mr.iloc[0], f"{nsrc}: over the hubs' own stations with two neighbours, the largest smaller-of-two yearly range (at {mr.index[0]}), degC", nd=1)
    put("nb_minrange_sg", mr["singapore"], nsrc + ": singapore (Seletar), the smaller of the two yearly ranges, degC", nd=1)
    assert mr["singapore"] < mr.iloc[0], "3.3 says Seletar does not stand out in the check against two neighbours"
    # Leesburg, the best-ranked station at Ashburn, passed over for Washington Dulles (Section 3.3)
    DUL, GAI, LEE = ("WASHINGTON DULLES INTERNATIONAL AP", "GAITHERSBURG MONTGOMERY COUNTY AIR PARK", "LESSBURG EXECUTIVE AIRPORT")
    lee = po[po.hub == "ashburn"]
    assert set(lee.station_name) == {LEE} and set(lee.neighbour_name) == {DUL, GAI}
    lee = lee.set_index("neighbour_name")
    for nm_, k in ((DUL, "dulles"), (GAI, "gaith")):
        put(f"nb_lees_range_{k}", lee.loc[nm_, "yearly_range_c"], f"{nsrc}: ashburn, Leesburg (passed over) against {nm_}, range of the yearly means, degC", nd=1)
    assert lee.yearly_range_c.min() > mr.iloc[0], "3.3 says Leesburg moves more against both neighbours than any hub's own station"
    dul = ok[ok.hub == "ashburn"]
    assert set(dul.station_name) == {DUL} and set(dul.neighbour_name) == {LEE, GAI}, "Ashburn's station is Dulles, against Leesburg and Gaithersburg"
    dul = dul.set_index("neighbour_name")
    put("nb_dul_range_gaith", dul.loc[GAI, "yearly_range_c"], f"{nsrc}: ashburn, Dulles against {GAI}, range of the yearly means, degC", nd=1)
    assert abs(dul.loc[GAI, "yearly_range_c"] - ok.yearly_range_c.median()) < 0.1, "3.3 says Dulles against Gaithersburg is close to the median of all pairs"
    assert abs(dul.loc[LEE, "yearly_range_c"] - lee.loc[DUL, "yearly_range_c"]) < 1e-9, "the Dulles-Leesburg pair is the same from either side"
    yy = ny_all[(ny_all.hub == "ashburn") & (ny_all.role == "passed_over")]
    hi = yy.loc[yy.groupby("neighbour").mean_diff_c.idxmax()].year
    lo = yy.loc[yy.groupby("neighbour").mean_diff_c.idxmin()].year
    assert hi.nunique() == 1 and lo.nunique() == 1 and hi.iloc[0] < lo.iloc[0], "3.3 says Leesburg is highest and lowest against both neighbours in the same years, falling"
    put("nb_lees_year_hi", int(hi.iloc[0]), text=str(int(hi.iloc[0])), source="results/neighbour_check_yearly.csv: ashburn, Leesburg (passed over), year of the largest yearly mean difference (both neighbours)")
    put("nb_lees_year_lo", int(lo.iloc[0]), text=str(int(lo.iloc[0])), source="results/neighbour_check_yearly.csv: ashburn, Leesburg (passed over), year of the smallest yearly mean difference (both neighbours)")
    # 3.3: the two stations chosen by hand (isd_stations.PREFER): Midway at Chicago over the lake-shore station, the
    # nearest; Dulles at Ashburn, the second of the three best, over Leesburg, the first
    sys.path.insert(0, str(HERE.parents[1] / "pipelines"))
    import isd_stations as isd_sel  # noqa: PLC0415
    cand = pd.read_csv(isd_sel.OUT / "stations.csv", dtype={"station": str})
    usedst = pd.read_csv(isd_sel.OUT / "stations_used.csv", dtype={"station": str}).set_index("hub")
    assert set(isd_sel.PREFER) == {"chicago", "ashburn"}, "3.3 names Chicago and Ashburn as the stations chosen by hand"
    for hub, first_name, used_rank in (("chicago", "NORTHERLY ISLAND", None), ("ashburn", LEE, 1)):
        c_ = cand[cand.hub == hub].set_index("rank")
        assert usedst.loc[hub, "station"] == isd_sel.PREFER[hub][0] and c_.loc[0, "name"] == first_name, hub
        assert c_.loc[0, "dist_km"] == c_.dist_km.min(), f"3.3 says the first-ranked station at {hub} is also the nearest"
        if used_rank is not None:
            assert c_.loc[used_rank, "station"] == usedst.loc[hub, "station"], "3.3 says Dulles is the second of Ashburn's three"
    # hubs with one usable neighbour: the check cannot tell which station moved (Section 3.3)
    cnt = ok.groupby("hub").size()
    one_ = ok[ok.hub.isin(cnt[cnt == 1].index)]
    top1 = one_.loc[one_.yearly_range_c.idxmax()]
    assert top1.hub == "hyderabad" and "RAJIV GANDHI" in str(top1.neighbour_name), \
        "3.3 says the largest span among the hubs with one neighbour is Hyderabad's against Rajiv Gandhi"
    put("nb_hyd_range", top1.yearly_range_c, nsrc + ": hyderabad against Rajiv Gandhi, its only usable neighbour, range of the yearly means, degC", nd=1)
    hyv = r[(r.hub == "hyderabad") & r.variant.isin(["alt_station", "fit_2016_2020", "fit_2021_2024"])]
    assert len(hyv) == 3 and (hyv.class_B_final == bb.loc["hyderabad", "class_B_final"]).all(), \
        "3.3 says Rajiv Gandhi and each half of the fit years give Hyderabad the same class"
    assert "RAJIV GANDHI" in str(hyv[hyv.variant == "alt_station"].station_name.iloc[0])
    mon = ok[ok.hub == "montreal"]
    assert len(mon) == 2 and (mon.dist_km < 1).sum() == 1, "3.3 says one of Montreal's two neighbours is another station at the same airport"
    # --- a wider CDU split, 0.3 and 0.7, reported apart (Section 6.9)
    c = rcsv(RES / "robustness_plant_classes.csv").fillna("").set_index("hub")
    for tag in ("B", "R"):
        wide = c[c[f"changes_{tag}_cdu_wide"] != ""]
        _n(f"rob_{tag}_cduwide_n", len(wide), f"results/robustness_plant_classes.csv: hubs whose final class {tag} changes with a CDU split of 0.3 or 0.7")
        put(f"rob_{tag}_cduwide_text", "; ".join(f"{_names([h], s.reset_index())} ({c.loc[h, f'changes_{tag}_cdu_wide']})" for h in wide.index)
            if len(wide) else "none", "results/robustness_plant_classes.csv: those hubs and variants")
    assert CLAIMS["rob_B_cduwide_n"]["value"] == 0 and CLAIMS["rob_R_cduwide_n"]["value"] == 0,         "6.9 says the CDU splits from 0.3 to 0.7 move no class at the 30 hubs"
    lg = rcsv(RES / "robustness_plant.csv")
    pg = lg[(lg.basis == "station") & (lg.case == "B_pg35")].pivot_table(index="hub", columns="variant", values="aeh_h")
    act = pg[pg.central >= 50]
    for v in ("cdu_share_0.3", "cdu_share_0.7"):
        k = v.replace("cdu_share_", "cdu").replace(".", "")
        put(f"rob_pg35_{k}_ratio_med", (act[v] / act["central"]).median(), f"results/robustness_plant.csv: median over hubs with >= 50 h of AEH(B_pg35, {v}) / AEH(B_pg35)", nd=2)
    # --- the per-hub Sobol analysis with water in the loop (Section 6.7)
    mw = json.loads((RES / "sobol_meta_water.json").read_text(encoding="utf-8"))
    mm = json.loads((RES / "sobol_meta.json").read_text(encoding="utf-8"))
    assert mw["d"] == 10 and mw["n"] == mm["n"] and sorted(mw["hubs"]) == sorted(SOBOL_HUBS), "the water-only Sobol run is not the per-hub run without glycol"
    w = rcsv(RES / "sobol_per_hub_water.csv")
    assert "pg_mass_frac" not in set(w.input)
    yw = w.groupby("hub").year.first()
    y0 = rcsv(RES / "sobol_per_hub.csv").groupby("hub").year.first()
    assert (yw.sort_index() == y0.loc[yw.index].sort_index()).all(), "the water-only Sobol run uses other warm years"
    a = w[w.metric == "aeh_h"].dropna(subset=["ST"])
    wsrc = "results/sobol_per_hub_water.csv: AEH, total index ST"
    for inp, k in (("dc_approach_des_k", "dc"), ("recirc_des_k", "recirc"), ("cdu_approach_des_k", "cdu")):
        sub = a[a.input == inp]
        assert len(sub) == len(SOBOL_HUBS), inp
        put(f"stw_aeh_{k}_min", sub.ST.min(), f"{wsrc} of {inp}, min over the four hubs", nd=2)
        put(f"stw_aeh_{k}_max", sub.ST.max(), f"{wsrc} of {inp}, max over the four hubs", nd=2)
    top = a.loc[a.groupby("hub").ST.idxmax()]
    assert (top.input == "dc_approach_des_k").all(), "6.7 says the dry-cooler approach leads at every hub with water too"
    assert s.loc["singapore", "fluid_realistic"] == "water", "6.7 says Singapore would use water"
    # --- sentences that state a count in words
    assert CLAIMS["mist_e50_p90_n_gt5"]["value"] == CLAIMS["mist_e50_p90_hubs_nonzero"]["value"], "6.5 says all the hubs short with misting at 0.50 are above 5 h"
    assert CLAIMS["n_basin_stressed"]["value"] == CLAIMS["n_basin_stressed_IIB"]["value"], "Conclusion 3 says all the stressed hubs are in class II-B"
    assert CLAIMS["g_johor_era5land_aeh_med"]["value"] == 0 and CLAIMS["g_singapore_era5land_aeh_med"]["value"] == 0, \
        "6.2 says raw ERA5-Land has no hour above the ceiling at Johor or Singapore"
    _ghc = pd.read_csv(RES / "global_hub_compare.csv").set_index("hub")
    assert (_ghc.loc[["johor", "singapore"], "era5land_ptdf_max"] == 0).all(),         "6.2 says raw ERA5-Land has no hour above the ceiling at Johor or Singapore in the ten years (largest deficit 0)"
    _gsc = _ghc.loc[["mumbai", "johor", "singapore"]]
    assert (_gsc.global_aeh_med < 0.5 * _gsc.station_aeh_med).all(),         "6.2 says the screen misses most of the station-basis hours at Mumbai, Johor and Singapore"
    assert CLAIMS["fut585_pad_chp_max_anyyear"]["value"] == 1, "6.6 says the longest CHP run at Dubai is one day (CHP only; days with smaller deficits that the next night cannot cover run longer)"
    assert CLAIMS["n_classC_I"]["value"] > CLAIMS["n_final_I"]["value"], "6.5 says a larger dry cooler moves many hubs into class I"
    fy = rpq(RES / "futures_year_metrics.parquet")
    kk = [c for c in ("scenario", "model", "hub", "year", "basis") if c in fy.columns]
    pd_ = fy[(fy.case == "B_wetted_pad") & (fy["mode"] == "ad")].set_index(kk).aeh_h.rename("d")
    pk_ = fy[(fy.case == "B_wetted_pad_rh_keep") & (fy["mode"] == "ad")].set_index(kk).aeh_h.rename("k")
    jk = pd.concat([pd_, pk_], axis=1).dropna()
    jk = jk[jk.index.get_level_values("hub") != "dubai"]
    assert len(jk) > 0 and (jk.k >= jk.d).all(), "6.6 says the pad hours with the humidity kept do not fall at any hub but Dubai"
    for sc in ("ssp245", "ssp585"):
        dd = fy[(fy.scenario == sc) & (fy.case == "B_wetted_pad") & (fy["mode"] == "ad") & (fy.hub == "dubai")]
        assert len(dd) and dd.chp_days.max() == 1, f"6.6 says the longest CHP run at Dubai is one day under either scenario ({sc})"
    assert CLAIMS["obsspread_dubai_aeh_Bpad_spread"]["value"] == CLAIMS["obsspread_dubai_aeh_Bpad_measured"]["value"], "7.1 says Dubai's pad hours do not change with the spread"


SECTIONS = [freshness, station_candidates, weather, chain, hubs, realistic, peaks, events, sobol, jing, global_screen, keys_for_text_1, misting, keys_for_text_2, keys_for_text_3, keys_for_text_4, discussion, keys_for_abstract, reporting_steps, futures, robustness_plant, robustness_stations, robustness_isd_filter, heat_reuse, text_guards, text_guards_2]


def main() -> int:
    for fn in SECTIONS:
        fn()          # a missing file or a failed check stops here (no section is skipped)
    (RES / "claims.json").write_text(json.dumps(CLAIMS, indent=1, ensure_ascii=False), encoding="utf-8")
    lines = ["# Numbers quoted in the Phase 1 manuscript", "",
             "Made by `claims.py`. Do not edit by hand. Each row: the placeholder used in "
             "the sources of the paper, the text printed and where it comes from.", "",
             "| Key | Printed | Source |", "|:---|---:|:---|"]
    lines += [f"| `{k}` | {v['text']} | {v['source']} |" for k, v in CLAIMS.items()]
    (HERE / "CLAIMS.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(CLAIMS)} claims written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
