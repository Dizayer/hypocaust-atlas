"""The five-class rules, one case per class and the edges."""
import math

from hypocaust_atlas.module1_classify import classify


def c(aeh_dry=0, ptdf_dry=0, aeh_ad=0, ptdf_ad=0, chp=0, water=0, bws=0.1):
    return classify(aeh_dry, ptdf_dry, aeh_ad, ptdf_ad, chp, water, bws)


def test_each_class():
    assert c() == "I"
    assert c(aeh_dry=5, ptdf_dry=5) == "I"
    assert c(aeh_dry=6, aeh_ad=5, ptdf_ad=5, water=150, bws=0.39) == "II-A"
    assert c(aeh_dry=6, aeh_ad=0, water=151, bws=0.1) == "II-B"
    assert c(aeh_dry=6, aeh_ad=0, water=10, bws=0.40) == "II-B"
    assert c(aeh_dry=6, aeh_ad=0, water=10, bws=None) == "II (BWS unknown)"
    assert c(aeh_dry=6, aeh_ad=0, water=10, bws=math.nan) == "II (BWS unknown)"
    assert c(aeh_dry=6, aeh_ad=6) == "III-A"
    assert c(aeh_dry=6, aeh_ad=250) == "III-A"
    assert c(aeh_dry=6, aeh_ad=251) == "III-B"
    assert c(aeh_dry=6, aeh_ad=10, chp=5) == "III-B"


def test_deep_single_hour_is_not_class_ii():
    # <= 5 adiabatic exceedance hours, but one hour with a 30 % deficit
    assert c(aeh_dry=50, ptdf_dry=40, aeh_ad=2, ptdf_ad=30) == "III-A"


def test_dry_peak_alone_breaks_class_i():
    assert c(aeh_dry=3, ptdf_dry=12, aeh_ad=0, ptdf_ad=0) == "II-A"
