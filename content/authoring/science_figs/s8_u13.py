# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 13 Climate – question pictures (Dec 2026): the torch/sunlight-angle model where the question asks how the
model works, the Mauna Loa CO₂ graph (already in s2p23) for the questions that need its data (r21: 354 -> 414 ppm), ice cores,
tree rings, weather stations and places. No picture names an instrument, a zone or a factor that is the answer."""
from science_figs.s7_u01 import CARD, CARDS

MAUNA = {"kind": "linegraph", "x": {"min": 1960, "max": 2020, "step": 10, "label": "Year"}, "y": {"min": 300, "max": 430, "step": 20, "label": "CO₂ (parts per million)"},
         "series": [{"pts": [[1960, 317], [1970, 326], [1980, 339], [1990, 354], [2000, 370], [2010, 390], [2020, 414]], "label": "Mauna Loa"}]}
ICE = CARD("ice", "An ice core drilled in Antarctica")
STATION = CARD("thermo", "A school weather station")
SAT = CARD("satellite", "A weather satellite")
FIGS = {}
for ids, f in [
    # 13.1 Weather and climate
    ("s8u13v1k4q", CARD("city", "A temperate city in January")), ("s8u13v1k5q", {"kind": "sciSunAngle"}), ("s8u13s1r03", CARD("cloudrain", "Monthly rainfall")),
    ("s8u13s1r07", CARD("sun", "Death Valley")), ("v2_s8u13_13_1_02", CARD("ice", "A very cold winter")), ("s8u13s1p15", CARD("thermo", "A record hot day")),
    ("s8u13s1a01", CARDS(("river", "a city on the coast"), ("city", "a city inland"))), ("s8u13s1a02 s8u13v3Aq11 s8u13v3Bq04", CARD("mountain", "Climbing a mountain")),
    ("s8u13s1a03 s8u13v3Bq03 s8u13v3Bq24", SAT), ("s8u13s1h02 s8u13v3Aq16 s8u13v3Aq17", STATION), ("s8u13v3Aq09", CARD("city", "Two cities near the equator")),
    ("s8u13v3Bq09 s8u13v3Bq10 s8u13v3Bq11", CARD("city", "Climate data for a city")),
    # 13.2 Climate change
    ("s8u13v2k4q s8u13r21 s8u13s2a03 s8u13s2a05", MAUNA), ("s8u13v2k5q s8u13v2k6q", CARD("jug", "Two jars under the same lamp")),
    ("s8u13s2r04", CARDS(("factory", "burning fuels"), ("car", "transport"), ("tree", "cutting down forests"))), ("s8u13s2r05", CARD("thermo", "Global temperature over time")),
    ("v2_s8u13_13_2_04", CARD("factory", "Rising carbon dioxide")), ("s8u13s2p08 s8u13s2a01 s8u13v3Aq18 s8u13v3Aq19 s8u13v3Aq20", ICE), ("s8u13s2a02", CARD("mountain", "Mauna Loa observatory")),
    ("s8u13s2a04", CARD("thermo", "Today's warming")), ("s8u13s2h02", CARDS(("ice", "ice cores"), ("tree", "tree rings"))), ("s8u13v3Aq24", CARD("tree", "Cutting down forests")),
    ("s8u13v3Bq15 s8u13v3Bq16 s8u13v3Bq17 s8u13v3Bq18", {"kind": "cans"}), ("s8u13v3Bq19 s8u13v3Bq20", CARD("tree", "Rings in an old tree")), ("s8u13v3Bq25", CARD("house", "A household")),
    ("s8u13s1p01 s8u13v1k1q v2_s8u13_13_1_01", CARD("cloudrain", "Today's weather")), ("s8u13s1r05 s8u13s1r06 s8u13v1k7q s8u13s1p07 s8u13s1p08 s8u13s1p09 s8u13s1p10 s8u13v1k6q s8u13s2p14", CARD("globe", "The Earth")),
    ("s8u13s1p03", SAT), ("s8u13s1r08", CARD("thermo", "A very hot day in the cold season")), ("s8u13s1a04", STATION), ("s8u13s2p15", CARD("factory", "Greenhouse gas emissions")),
]:
    for i in ids.split(): FIGS[i] = f
