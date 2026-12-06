"""Five-class topology classification of a site for a 45 degC TCS modular deployment,
from the metrics of its P90 warm year.

Class I    dry only:        AEH_dry <= 5 h and PTDF_dry <= 5 %
Class II-A dry + adiabatic: not I; AEH_ad <= 5 h and PTDF_ad <= 5 %; water <= 150 L/MWh_IT and BWS < 40 %
Class II-B water conflict:  as II-A thermally, but water > 150 L/MWh_IT or BWS >= 40 %
Class III-A hybrid trim:    not I or II; AEH_ad <= 250 h and CHP_ad < 5 days
Class III-B chiller needed: AEH_ad > 250 h or CHP_ad >= 5 days

One choice made for this study: a rule set that lists PTDF_ad > 5 % under III-A but does not
require PTDF_ad <= 5 % for II-A/II-B would put a year with <= 5 adiabatic exceedance hours and
one deep deficit hour in both. Here II needs both AEH_ad <= 5 h and PTDF_ad <= 5 %.

BWS is WRI Aqueduct 4.0 baseline water stress (a ratio: 0.40 = 40 %). When it is unknown, a site
that meets the thermal and water conditions of II-A is labelled "II (BWS unknown)".
"""
from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Thresholds:
    aeh_dry_h: float = 5.0
    ptdf_dry_pct: float = 5.0
    aeh_ad_h: float = 5.0
    ptdf_ad_pct: float = 5.0
    water_l_per_mwh: float = 150.0
    bws_ratio: float = 0.40
    aeh_ad_chronic_h: float = 250.0
    chp_ad_chronic_days: float = 5.0


CLASSES = ("I", "II-A", "II-B", "II (BWS unknown)", "III-A", "III-B")


def classify(aeh_dry_h: float, ptdf_dry_pct: float, aeh_ad_h: float, ptdf_ad_pct: float, chp_ad_days: float,
             water_l_per_mwh: float, bws_ratio: float | None, t: Thresholds = Thresholds()) -> str:
    if aeh_dry_h <= t.aeh_dry_h and ptdf_dry_pct <= t.ptdf_dry_pct:
        return "I"
    if aeh_ad_h > t.aeh_ad_chronic_h or chp_ad_days >= t.chp_ad_chronic_days:
        return "III-B"
    if aeh_ad_h <= t.aeh_ad_h and ptdf_ad_pct <= t.ptdf_ad_pct:
        if water_l_per_mwh > t.water_l_per_mwh:
            return "II-B"
        if bws_ratio is None or (isinstance(bws_ratio, float) and math.isnan(bws_ratio)):
            return "II (BWS unknown)"
        return "II-B" if bws_ratio >= t.bws_ratio else "II-A"
    return "III-A"
