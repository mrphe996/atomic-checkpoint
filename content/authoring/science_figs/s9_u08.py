# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 8 Rates of reaction – question pictures (Dec 2026): the marble-chip gas graph and the powder/lumps
graph from the reading (only where the question reads values from them, never where it asks to plot them), the gas syringe
where the apparatus is not the answer, the fizzing-tablet times, and the everyday situations as cards."""
from science_figs.s7_u01 import CARD, CARDS

MARBLE = {"kind": "linegraph", "x": {"min": 0, "max": 180, "step": 30, "label": "time (s)"}, "y": {"min": 0, "max": 70, "step": 10, "label": "volume of CO₂ (cm³)"},
          "series": [{"pts": [[0, 0], [30, 27], [60, 44], [90, 54], [120, 59], [150, 61], [180, 61]]}]}
TWO = {"kind": "linegraph", "x": {"min": 0, "max": 120, "step": 20, "label": "time (s)"}, "y": {"min": 0, "max": 60, "step": 10, "label": "volume of gas (cm³)"},
       "series": [{"pts": [[0, 0], [20, 36], [40, 50], [60, 55], [80, 56], [120, 56]], "label": "A: powder"},
                  {"pts": [[0, 0], [20, 16], [40, 29], [60, 39], [80, 46], [100, 52], [120, 55]], "label": "B: lumps"}]}
TEMPS = {"kind": "barchart", "labels": ["10 °C", "20 °C", "40 °C", "60 °C"], "values": [95, 62, 32, 18], "ymax": 100, "step": 20,
         "ylabel": "time to stop fizzing (s)", "xlabel": "water temperature"}
SYR = {"kind": "gassyringe"}
FLASK = CARD("beaker", "A tablet fizzing in a flask on a balance")
MG = CARD("flame", "Magnesium burning in oxygen")
RIBBON = {"kind": "tubes", "items": [{"label": "magnesium", "colour": "#EEF4F8", "metal": a, "metalColour": "#B8C0C8"} for a in ("dilute acid", "concentrated acid")]}
CHIPS = CARDS(("", "marble chips"), ("", "marble powder"))
CROSS = CARD("beaker", "The disappearing cross experiment")
FIGS = {}
for ids, f in [
    # 8.1 Chemical reactions
    ("v1k3q v1k4q s1p09 s1p21 s1a03 v3Aq01 s1a01 s1p11 s1f1 s1f3", FLASK), ("s1r02 v1k7q s1f4 s1a02 s1p10", MG),
    ("v1k6q r11", CARD("candle", "A candle burning on a balance")), ("s1a1 s1p04 s1p06", CARD("nail", "A rusty iron nail")),
    ("s1r04 s1a3 s1p17 s1p08", CARD("flame", "Wood burning on a campfire")), ("s1p05", CARD("", "Fireworks")), ("s1p07", CARD("leaf", "A leaf in sunlight")),
    ("s1p13", CARD("cup", "Sugar stirred into tea")), ("s1a04", CARD("egg", "Frying an egg")), ("v3Aq02", CARD("flame", "Iron and sulfur heated together")),
    ("v3Aq19 v3Aq20 s1a2", CARD("flame", "Limestone heated in an open crucible")), ("v1k2q s1r08 s1p12 s1r06", CARDS(("flame", "hydrogen + oxygen"), ("cup", "water"))),
    ("v3Bq03", CARD("", "A hand warmer")), ("v3Aq24 s1p15 s1r07", CARD("flame", "Methane burning on a gas cooker")), ("v3Bq23", CARD("ice", "Ice melting in a glass")),
    # 8.2 What is rate of reaction?
    ("r21 s2r02 v2k3q v2k6q v2k7q s2a2 s2r08 v2__8_2_02 s2m1 s2p05 v3Aq04 v3Aq25", MARBLE),
    ("s2f2 s2a02 v3k1q s2a04 s2p11 s2p15 s2h01 s2h02 s2a01 v3Bq05 s2r05 s2p12", SYR),
    ("s2p01", CARD("car", "A car airbag")), ("s2p02", CARD("bread", "Bread going mouldy")), ("s2a03 v3Aq05 v3Bq22", CARD("match", "Striking a match")),
    ("s2p10", CARD("pill", "Medicine tablets")), ("s2r07 s2p09 s2p14", CARD("beaker", "Vinegar and baking soda")),
    ("s2f4 s2r03 v3Bq04", CARD("beaker", "A flask on a balance losing gas")),
    # 8.3 What factors affect the rate of reaction?
    ("s3p01 v3k2q s3r03", CARD("tablet", "An effervescent tablet in water")), ("v3k7q s3r04 s3p05 s3a02 v3Aq07", TEMPS),
    ("v2__8_3_04 s3r06 s3p04 s3p03 s3a03 s3m1", CHIPS), ("s3h01", CARDS(("", "zinc lumps"), ("", "zinc powder"))),
    ("v3Aq22", CARDS(("flame", "a burning log"), ("flame", "burning wood shavings"))), ("s3r07 s3p15 s3a2 v3Bq25", TWO),
    ("s3p09 v3Aq21", CARD("apple", "Food kept in a fridge")), ("s3p12", CARD("apple", "Chewing food")), ("s3a1 s3p13", CARD("factory", "Flour dust in a factory")),
    ("v3Bq24", CARD("wheat", "Powdered limestone spread on a field")), ("v3Aq08", CARD("bottle", "Descaler on a kettle")),
    ("v3Bq15 v3Bq16 v3Bq17 v3Bq18 s3a05", CROSS), ("v3Aq15 v3Aq16 v3Aq17 v3Aq18 r31 s3a01 s3p11 s3r05 v3Bq21", RIBBON),
    ("v3Bq19 v3Bq20", CARDS(("", "magnesium ribbon"), ("", "magnesium powder"))), ("s3p14 s3m2", CARD("beaker", "Testing how temperature affects rate")),
]:
    for i in ids.split(): FIGS["s9u08" + i if not i.startswith("v2__") else "v2_s9u08_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u08s1a1 s9u08s1p04 s9u08s1p06", {"kind": "sciCards", "cards": [{"icon": "rustynail", "t": "A rusty iron nail"}]}),
    ("s9u08s1p21", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "Vinegar and baking soda in an open beaker"}]}),
    ("s9u08s1a01", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "Two solutions on a balance"}]}),
    ("s9u08s1a03", {"kind": "sciCards", "cards": [{"icon": "flask", "t": "Chalk and acid in a flask with a balloon on top"}]}),
    ("s9u08s1f3 s9u08v3Aq01", {"kind": "flaskbalance", "bung": True, "reading": "?"}),
    ("s9u08v3Bq04", {"kind": "flaskbalance", "cotton": False, "reading": "?"}),
    ("s9u08s2p10", {"kind": "sciCards", "cards": [{"icon": "tablet", "t": "Medicine tablets"}]}),
    ("s9u08s3a03", {"kind": "sciCards", "cards": [{"icon": "", "t": "a 1 cm cube"}, {"icon": "", "t": "the same cube cut into 1 mm cubes"}]}),
    ("s9u08v3Bq24", {"kind": "sciCards", "cards": [{"icon": "", "t": "large limestone pieces"}, {"icon": "", "t": "powdered limestone"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u08s2a01", {"kind": "linegraph", "x": {"min": 0, "max": 20, "step": 10, "label": "time (s)"}, "y": {"min": 0, "max": 50, "step": 10, "label": "volume of gas (cm³)"}, "series": [{"pts": [[0, 0], [10, 25], [20, 40]], "names": ["", "25", "40"]}]}),
]:
    for i in ids.split(): FIGS[i] = f
