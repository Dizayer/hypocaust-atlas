"""The step in Seletar's record in 2018.

Seletar (48699099999), the station of the Singapore hub, is compared with its two neighbors,
Changi (48698099999) and Paya Lebar (48694099999), on the hours all three report. Each pair's mean
difference of the dry bulb is taken over the afternoon (12:00 to 16:00 local time, 04:00 to 08:00 UTC),
before the step (January 2016 to August 2018) and after it (January 2019 to December 2024); September to
December 2018 is left out as the transition. The hourly series are built from the raw ISD files with the
same rule as the paper stations (robustness_stations.rebuild: the report closest to the hour, within
30 minutes).

Output: results/seletar_step.csv (pair, period, hours, mean difference in degC) and
results/seletar_step_monthly.csv (Seletar - Changi, afternoon, by month, July 2017 to June 2019).
Read by claims.py; the hub configuration fits Singapore's mapping on 2019 onwards (station_first_year).
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import robustness_stations as rs  # noqa: E402

OUT = HERE / "results" / "seletar_step.csv"
OUT_M = HERE / "results" / "seletar_step_monthly.csv"
STATIONS = {"Seletar": "48699099999", "Changi": "48698099999", "Paya Lebar": "48694099999"}
PERIODS = {"before": ("2016-01-01", "2018-09-01"), "after": ("2019-01-01", "2025-01-01")}
PAIRS = (("Seletar", "Changi"), ("Seletar", "Paya Lebar"), ("Paya Lebar", "Changi"))


def main() -> int:
    t = {name: rs.rebuild(sid)["t_c"] for name, sid in STATIONS.items()}
    common = t["Seletar"].index.intersection(t["Changi"].index).intersection(t["Paya Lebar"].index)
    common = common[(common.hour >= 4) & (common.hour <= 8)]
    rows = []
    for a, b in PAIRS:
        d = (t[a] - t[b]).loc[common]
        for period, (lo, hi) in PERIODS.items():
            x = d[(d.index >= pd.Timestamp(lo, tz="UTC")) & (d.index < pd.Timestamp(hi, tz="UTC"))]
            rows.append({"pair": f"{a} - {b}", "period": period, "first": lo, "last_excl": hi,
                         "hours": int(x.size), "mean_diff_c": float(x.mean())})
    out = pd.DataFrame(rows)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    out.to_csv(OUT, index=False, float_format="%.4f")
    print(out.to_string(index=False))
    d = (t["Seletar"] - t["Changi"]).loc[common]
    d = d[(d.index >= pd.Timestamp("2017-07-01", tz="UTC")) & (d.index < pd.Timestamp("2019-07-01", tz="UTC"))]
    m = d.groupby(d.index.strftime("%Y-%m")).agg(["size", "mean"]).rename(columns={"size": "hours", "mean": "mean_diff_c"})
    m.index.name = "month"
    m.to_csv(OUT_M, float_format="%.4f")
    print(m.to_string())
    return 0


if __name__ == "__main__":
    sys.exit(main())
