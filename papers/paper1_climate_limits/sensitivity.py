"""Global sensitivity (Sobol indices, Saltelli/Sobol sampling with SALib 1.5.1; Herman and Usher 2017)
of the dry-cooling limit to the design inputs, on each hub's P90 warm year.

    python papers/paper1_climate_limits/sensitivity.py [--n 1024]

Fast path: the dry limit only. For each sample the chain is built, the full-load stack S(rho, omega)
is computed for every hour of the year (omega = 1 by day, the curfew speed by night), and
f = clip((T_lim - T_site) / S, 0, 1). Outputs per sample: AEH (h), E_def (MWh per MW of IT, that is
phi_liq times the deficit summed over the hours, as in metrics.py), peak
deficit PTDF (% of design liquid load). The air capacity rate uses the heat capacity of moist air, as
in plant.py.

Two analyses:
1. per hub (four climate types: Paris, Madrid, Phoenix, Singapore): which design inputs matter;
2. pooled over the 30 hubs of Paper 1 (in_paper1), with the hub as one more
   (discrete) input: how much of the variance comes
   from the site and how much from the design of a liquid-only, dry-cooled chain at one rack limit.
   It is not comparable with the "loop design 0.70, climate 0.11" split of Jing (2026), whose loop
   design factor is mostly the choice between a single 22 degC plant and a dual plant (absent here),
   and whose output is the design chiller capacity of the whole plant (see jing_compare/).

Weather: station basis (ERA5-Land quantile-mapped to the station) where a station exists. The P90
year is the year at the 90th percentile of CDDH of archetype B with water (metrics.design_year).
Writes results/sobol_per_hub.csv, results/sobol_pooled.csv and results/sobol_meta.json (sample
counts and the hubs of the pooled run; --with-tlim writes sobol_pooled_tlim.csv and sobol_meta_tlim.json).

--water-only repeats the per-hub analysis with water in the loop (the glycol content left out of the
inputs), because the glycol content is a design choice sampled at every hub, also where the loop never
freezes: results/sobol_per_hub_water.csv and sobol_meta_water.json.
"""
from __future__ import annotations

import argparse
import dataclasses
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from SALib.analyze import sobol as sobol_analyze
from SALib.sample import sobol as sobol_sample
import SALib.util as _salib_util


def _extract_group_names(p):
    """SALib 1.5.1 calls pd.unique on a list, which pandas 3 refuses; same result, order kept."""
    groups = p.get("groups") or p["names"]
    names = list(dict.fromkeys(groups))
    return names, len(names)


_salib_util.extract_group_names = _extract_group_names
sobol_analyze.extract_group_names = _extract_group_names

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(HERE))

from hypocaust_atlas.config import chain_spec, load_defaults, load_hubs  # noqa: E402
from hypocaust_atlas.core_physics import container_dx  # noqa: E402
from hypocaust_atlas.core_physics import psychrometrics as psy  # noqa: E402
from hypocaust_atlas.core_physics.heat_exchangers import Chain, FluidSpec  # noqa: E402
from hypocaust_atlas.module1_climate.metrics import design_year  # noqa: E402
from hypocaust_atlas.module1_climate.plant import curfew_mask  # noqa: E402
from run_hubs import weather_bases  # noqa: E402

RES = HERE / "results"
# name: (low, high, why)
INPUTS = {
    "cdu_approach_des_k": (2.5, 5.0, "vendor CDU ratings 3-5 K, state of the art 2-4 K"),
    "dc_approach_des_k": (4.0, 10.0, "archetypes 4.5-8 K; catalog rating point 10 K"),
    "recirc_des_k": (0.5, 3.9, "assumed 0.5-1.5 K; field data 2.8-3.9 K"),
    "dT_air_des_k": (8.0, 12.0, "archetype range (assumption)"),
    "dc_beta_air_frac": (0.60, 0.90, "air side dominant, no sourced share"),
    "dc_m_air": (0.50, 0.65, "0.52-0.59 derived for wavy fins, 0.62 assumed"),
    "dc_tube_v_m_s": (0.6, 1.5, "assumption: usual coil-tube velocities"),
    "pg_mass_frac": (0.0, 0.40, "water to 40 % propylene glycol"),
    "curfew_db": (0.0, 10.0, "night fan-sound cut"),
    "site_offset_k": (0.0, 1.5, "local siting / urban offset above the station-basis weather"),
    "dT_ctrl_k": (0.25, 1.5, "control margin below 45 degC (assumption)"),
}
HUBS_PER = ["paris", "madrid", "phoenix", "singapore"]


class Year:
    """Hourly inputs of one hub-year that do not depend on the design."""

    def __init__(self, w: pd.DataFrame, d):
        self.t = w["t_amb_c"].to_numpy(float)
        self.p = w["p_baro_pa"].to_numpy(float)
        self.wr = psy.humidity_ratio_from_dewpoint(w["t_dp_c"].to_numpy(float), self.p)
        self.night = curfew_mask(w["local_hour"].to_numpy(), d)


def evaluate(x: dict, yr: Year, d) -> tuple[float, float, float]:
    base = chain_spec(d, "B_baseline", "water",
                      **{k: x[k] for k in ("cdu_approach_des_k", "dc_approach_des_k", "recirc_des_k",
                                           "dc_beta_air_frac", "dc_m_air", "dc_tube_v_m_s")})
    dc = dataclasses.replace(base.dc, dT_air_des_k=x["dT_air_des_k"])
    fl = FluidSpec("pg", float(x["pg_mass_frac"])) if x["pg_mass_frac"] >= 0.01 else FluidSpec("water", 0.0)
    spec = dataclasses.replace(base, dc=dc, fws_fluid=fl)
    phi = d.archetypes["B_baseline"].phi_liq
    chain = Chain(spec, phi * 1.0e6)
    t_site = yr.t + x["site_offset_k"]
    rho = psy.moist_air_density(t_site, yr.wr, yr.p)
    om = np.where(yr.night, container_dx.fan_speed_limit(x["curfew_db"], d.fans.sound_law_db_per_decade), 1.0)
    s = chain.stack_k(rho, om, psy.moist_cp_factor(yr.wr))
    t_lim = x.get("t_lim_c", d.rack.t_tcs_max_c)
    f = np.clip((t_lim - x["dT_ctrl_k"] - t_site) / s, 0.0, 1.0)
    deficit = 1.0 - f
    return float((f < 1 - 1e-9).sum()), float(phi * deficit.sum()), float(100.0 * deficit.max())


def p90_year(hub: str, w: pd.DataFrame) -> pd.DataFrame:
    m = pd.read_parquet(RES / "hub_year_metrics.parquet")
    basis = "station" if (m[(m.hub == hub) & (m.basis == "station")].size) else "era5land"
    by = m[(m.hub == hub) & (m.case == "B_water") & (m["mode"] == "dry") & (m.basis == basis)].set_index("year")
    y = design_year(by, 0.9, "cddh_kh")
    return w[w.index.year == y], y


def problem(names: list[str], extra: dict | None = None) -> dict:
    b = [[INPUTS[n][0], INPUTS[n][1]] for n in names]
    names = list(names)
    if extra:
        for k, v in extra.items():
            names.append(k)
            b.append(v)
    return {"num_vars": len(names), "names": names, "bounds": b}


def analyse(prob: dict, Y: np.ndarray, label: dict, out: list) -> None:
    for j, metric in enumerate(("aeh_h", "e_def", "ptdf_pct")):
        y = Y[:, j]
        if np.var(y) <= 1e-12:
            for n in prob["names"]:
                out.append({**label, "metric": metric, "input": n, "S1": np.nan, "ST": np.nan,
                            "note": "no variance (output constant)"})
            continue
        si = sobol_analyze.analyze(prob, y, calc_second_order=False, seed=7)
        for i, n in enumerate(prob["names"]):
            out.append({**label, "metric": metric, "input": n, "S1": si["S1"][i], "S1_conf": si["S1_conf"][i],
                        "ST": si["ST"][i], "ST_conf": si["ST_conf"][i], "mean": float(y.mean()),
                        "std": float(y.std())})


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--n", type=int, default=1024)
    ap.add_argument("--with-tlim", action="store_true",
                    help="pooled run only, with the coolant limit as one more design input (40-50 degC)")
    ap.add_argument("--water-only", action="store_true",
                    help="per-hub run only, water in the loop (glycol content not sampled)")
    a = ap.parse_args(argv)
    d = load_defaults()
    names = list(INPUTS)
    t0 = time.time()

    if a.with_tlim:
        return pooled_tlim(a.n, d)
    if a.water_only:
        return per_hub_water(a.n, d)

    # 1. per hub
    rows = []
    prob = problem(names)
    X = sobol_sample.sample(prob, a.n, calc_second_order=False, seed=11)
    for hub in HUBS_PER:
        bases = weather_bases(hub)
        w, y = p90_year(hub, bases.get("station", bases["era5land"]))
        yr = Year(w, d)
        Y = np.array([evaluate(dict(zip(names, x)), yr, d) for x in X])
        analyse(prob, Y, {"hub": hub, "year": y}, rows)
        print(hub, y, f"{time.time() - t0:.0f} s", flush=True)
    RES.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(RES / "sobol_per_hub.csv", index=False, float_format="%.4f")

    # 2. pooled, the hub as a discrete input (uniform index), over the 30 hubs of Paper 1
    hubs = [h.id for h in load_hubs() if h.in_paper1]
    years = {}
    for hub in hubs:
        bases = weather_bases(hub)
        w, y = p90_year(hub, bases.get("station", bases["era5land"]))
        years[hub] = (Year(w, d), y)
    prob2 = problem(names, {"hub": [0.0, float(len(hubs))]})
    X2 = sobol_sample.sample(prob2, a.n, calc_second_order=False, seed=13)
    Y2 = []
    for x in X2:
        hub = hubs[min(int(x[-1]), len(hubs) - 1)]
        Y2.append(evaluate(dict(zip(names, x[:-1])), years[hub][0], d))
    Y2 = np.array(Y2)
    rows2 = []
    analyse(prob2, Y2, {"hub": "pooled", "year": "P90 of each hub"}, rows2)
    # same on log(1 + AEH) and rank: AEH is very skewed across hubs
    for j, (metric, tr) in enumerate((("log1p_aeh", np.log1p), ("rank_e_def", None))):
        y = np.log1p(Y2[:, 0]) if tr is not None else pd.Series(Y2[:, 1]).rank().to_numpy()
        si = sobol_analyze.analyze(prob2, y, calc_second_order=False, seed=7)
        for i, n in enumerate(prob2["names"]):
            rows2.append({"hub": "pooled", "year": "P90 of each hub", "metric": metric, "input": n,
                          "S1": si["S1"][i], "S1_conf": si["S1_conf"][i], "ST": si["ST"][i],
                          "ST_conf": si["ST_conf"][i]})
    pd.DataFrame(rows2).to_csv(RES / "sobol_pooled.csv", index=False, float_format="%.4f")
    # the warm year of each hub, so claims.py can check it is the year of hub_summary.csv
    pd.DataFrame({"hub": hubs, "year": [years[h][1] for h in hubs]}).to_csv(RES / "sobol_years.csv", index=False)
    pd.DataFrame({"name": list(INPUTS), "low": [v[0] for v in INPUTS.values()],
                  "high": [v[1] for v in INPUTS.values()], "why": [v[2] for v in INPUTS.values()]}).to_csv(
        RES / "sobol_inputs.csv", index=False)
    (RES / "sobol_meta.json").write_text(json.dumps({"n": a.n, "d": len(names), "samples_per_hub": len(X),
                                                     "pooled_samples": len(X2), "pooled_hubs": hubs}, indent=1),
                                         encoding="utf-8")
    print("done", f"{time.time() - t0:.0f} s", len(X), len(X2))
    return 0


def per_hub_water(n: int, d) -> int:
    """Per-hub indices with water in the loop: the same inputs without the glycol content."""
    t0 = time.time()
    names = [k for k in INPUTS if k != "pg_mass_frac"]
    prob = problem(names)
    X = sobol_sample.sample(prob, n, calc_second_order=False, seed=11)
    rows = []
    for hub in HUBS_PER:
        bases = weather_bases(hub)
        w, y = p90_year(hub, bases.get("station", bases["era5land"]))
        yr = Year(w, d)
        Y = np.array([evaluate({**dict(zip(names, x)), "pg_mass_frac": 0.0}, yr, d) for x in X])
        analyse(prob, Y, {"hub": hub, "year": y}, rows)
        print(hub, y, f"{time.time() - t0:.0f} s", flush=True)
    pd.DataFrame(rows).to_csv(RES / "sobol_per_hub_water.csv", index=False, float_format="%.4f")
    (RES / "sobol_meta_water.json").write_text(json.dumps({"n": n, "d": len(names), "samples_per_hub": len(X),
                                                           "hubs": HUBS_PER}, indent=1), encoding="utf-8")
    print("done", f"{time.time() - t0:.0f} s", len(X))
    return 0


def pooled_tlim(n: int, d) -> int:
    """Pooled run with the TCS supply limit as one more design input (40-50 degC): how much the
    site share falls when the rack limit itself is allowed to vary. It does not test the split of
    Jing (2026), whose large design share comes from the plant topology."""
    names = list(INPUTS)
    hubs = [h.id for h in load_hubs() if h.in_paper1]
    years = {}
    for hub in hubs:
        bases = weather_bases(hub)
        w, _ = p90_year(hub, bases.get("station", bases["era5land"]))
        years[hub] = Year(w, d)
    prob = problem(names, {"t_lim_c": [40.0, 50.0], "hub": [0.0, float(len(hubs))]})
    X = sobol_sample.sample(prob, n, calc_second_order=False, seed=17)
    Y = []
    for x in X:
        hub = hubs[min(int(x[-1]), len(hubs) - 1)]
        xd = dict(zip(names + ["t_lim_c"], x[:-1]))
        Y.append(evaluate(xd, years[hub], d))
    Y = np.array(Y)
    rows = []
    analyse(prob, Y, {"hub": "pooled_tlim", "year": "P90 of each hub"}, rows)
    pd.DataFrame(rows).to_csv(RES / "sobol_pooled_tlim.csv", index=False, float_format="%.4f")
    (RES / "sobol_meta_tlim.json").write_text(json.dumps({"n": n, "pooled_samples": len(X), "pooled_hubs": hubs}, indent=1),
                                              encoding="utf-8")
    print("done", len(X))
    return 0


if __name__ == "__main__":
    sys.exit(main())
