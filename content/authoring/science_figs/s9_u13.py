# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 13 Earth and climate – question pictures (Dec 2026): plate boundaries where the movement is given,
the carbon cycle with its processes lettered (never named), the temperature graph where its values are read, and the
evidence and climate situations as cards. The labelled Earth and convection diagrams are left out where they answer the question."""
from science_figs.s7_u01 import CARD, CARDS

PUSH, APART = {"kind": "plates", "boundary": "convergent"}, {"kind": "plates", "boundary": "divergent"}
CYCLE = {"kind": "carboncycle"}
TEMP = {"kind": "linegraph", "x": {"min": 1880, "max": 2020, "step": 20, "label": "year"}, "y": {"min": -0.4, "max": 1.2, "step": 0.2, "label": "difference (°C)"},
        "series": [{"pts": [[1880, -0.2], [1900, -0.2], [1920, -0.25], [1940, 0.05], [1960, 0.0], [1980, 0.2], [2000, 0.45], [2020, 1.0]]}]}
MODEL = CARD("beaker", "Water heated from below, with card pieces floating on top")
MAP = CARD("", "South America and Africa on a world map")
FOSSIL = CARD("", "A Mesosaurus fossil")
STRIPES = CARD("", "Magnetic stripes either side of the Mid-Atlantic Ridge")
QUAKES = CARD("", "A map of earthquakes and volcanoes")
SEA = CARD("", "Rising sea level at a coast")
FIGS = {}
for ids, f in [
    # 13.1 Movement of tectonic plates
    ("v1k6q s1p15 s1a04 v3Aq02", PUSH), ("s1a01 s1a02 v3Bq02 v3Bq25", APART), ("s1a03", {"kind": "sciEarth"}),
    ("v3Aq15 v3Aq16 v3Aq17 v3Aq18 v1k2q v1k4q", MODEL), ("s1r08 s1p09 s1r03 v3Aq01", CARD("", "India drifting north")),
    ("s1p14", SEA), ("s1p06 s1p13", QUAKES),
    # 13.2 Evidence for tectonic plates
    ("v2k1q s2p01 v3Aq03 v3Bq19 v3Bq20", MAP), ("v2k5q s2r04 s2p22 r21 v2__13_2_02 s2p02 s2a04 v3Aq04 s2p09", FOSSIL),
    ("s2r03 s2r08 s2p05 s2p10 s2p18 v2k6q v3Aq19 v3Aq20 s2a02", STRIPES), ("s2p04 s2p12 s2r02 s2p21 s2p06", APART),
    ("v2k3q s2r06 v3Aq21 s2a03 s2h01", QUAKES), ("s2p07 v3Bq04", CARD("", "Matching rock layers on two continents")),
    ("s2r07 v3Aq25 s2p08 s2p14 s2a01", CARD("", "Alfred Wegener's map of joined continents")),
    # 13.3 The carbon cycle
    ("v3k2q v3k3q v3k4q v3k5q v3k6q s3r01 s3r04 s3r05 s3r06 s3r07 s3p02 s3p04 v2__13_3_03 s3p08 s3p10 s3p12 s3p14 s3p16 s3p17 s3p18 r31 s3p01 s3p05 "
     "v3Aq05 v3Aq06 v3Aq22 v3Bq01 v4k8q s3p11 s3p13 s3p06 v3k7q", CYCLE),
    ("s3a01 s3a02", CARD("car", "A car on the road")), ("s3h01", CARD("leaf", "A green plant sealed in a jar")), ("v3Bq15 v3Bq16 v3Bq17 v3Bq18", CARD("beaker", "Carbon dioxide dissolving in water at different temperatures")),
    ("s3a04 v3Bq06", CARD("fish", "The ocean")), ("s3a03 s3p15", CARD("leaf", "Planting trees")), ("s3r08 s3p03 v3Bq05", CARD("", "Coal from plants that lived long ago")),
    # 13.4 What is climate change?
    ("r41 s4r07 s4a01 v4k6q v3Aq08", TEMP), ("s4r03 s4a02 s4p04 s4p07 s4r04 s4p22 v4k4q", SEA), ("s4r08 v3Aq23 s4a04", CARD("house", "A low-lying coastal city")),
    ("v4k1q s4r06 v3Aq07 v3Bq24", CARD("", "An asteroid impact")), ("v2__13_4_04 s3p07 v3Bq23", CARD("leaf", "Cutting down a rainforest")),
    ("s4p12", CARD("fish", "A coral reef")), ("s4p11", CARD("sun", "A drought")), ("s4p02 v3Bq07", CARD("ice", "An ice age")), ("v3Bq08", CARD("", "Cattle and rice paddies")),
    ("s4p10 s4p14 s4a03 s4p05", {"kind": "sciGreenhouse"}), ("s4p13 s4p03", CARD("", "A flooded street")),
]:
    for i in ids.split(): FIGS["s9u13" + i if not i.startswith("v2__") else "v2_s9u13_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u13s1p06 s9u13s1p13 s9u13s2r06 s9u13s2a03 s9u13v3Aq21", {"kind": "sciCards", "cards": [{"icon": "volcano", "t": "Earthquakes and volcanoes"}]}),
    ("s9u13s2h01", {"kind": "sciCards", "cards": [{"icon": "map", "t": "A map of earthquakes and volcanoes"}]}),
    ("s9u13s1p14", {"kind": "scene", "h": 230, "art": [["@sea", 240, 98, 160]], "text": [["rising seas", 240, 206, 18]]}),
    ("s9u13s4p07", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "Melting ice sheets"}]}),
    ("s9u13s2r07 s9u13s2p08 s9u13s2p14 s9u13s2a01 s9u13v3Aq25", {"kind": "sciCards", "cards": [{"icon": "map", "t": "Alfred Wegener's map of joined continents"}]}),
    ("s9u13s2p09", {"kind": "sciCards", "cards": [{"icon": "leaf", "t": "Glossopteris fossils"}]}),
    ("s9u13s3p03", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "Burning a fuel"}]}),
    ("s9u13s3a04", {"kind": "scene", "h": 230, "art": [["@sea", 240, 98, 160]], "text": [["the ocean", 240, 206, 18]]}),
    ("s9u13s4p03", {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "A warming climate"}]}),
    ("s9u13s4a04", {"kind": "scene", "h": 230, "art": [["@island", 240, 98, 160]], "text": [["a low-lying island", 240, 206, 18]]}),
    ("s9u13v3Bq19 s9u13v3Bq20", {"kind": "sciCards", "cards": [{"icon": "map", "t": "South America and Africa on a world map"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u13v3Bq25 s9u13s1a01", {"kind": "sciCards", "cards": [{"icon": "globe", "t": "the Atlantic Ocean gets wider every year"}]}),
    ("s9u13s3r06 s9u13s3r07 s9u13s3p08 s9u13s3p14 s9u13s3p04 v2_s9u13_13_3_03 s9u13s3p06 s9u13s3p11 s9u13s3p12 s9u13s3p13 s9u13s3p17 s9u13v3Aq05 s9u13s3n02", {"kind": "flow", "w": 112, "nodes": [{"t": "CO₂ in the air", "x": 240, "y": 30, "c": "#D9EEF9"}, {"t": "plants", "x": 72, "y": 150, "c": "#CDEBC5"}, {"t": "animals", "x": 240, "y": 150, "c": "#FBE3B3"}, {"t": "fossil fuels", "x": 408, "y": 150, "c": "#D7DBE6"}, {"t": "dead matter", "x": 240, "y": 280, "c": "#E7DCCB"}], "edges": [[0, 1], [1, 0], [1, 2], [2, 0], [3, 0], [1, 4], [2, 4], [4, 3]]}),
    ("s9u13s3p10 s9u13v3Bq01", {"kind": "scene", "h": 230, "lines": [[60, 170, 420, 170, "#5E8A33", 6], [70, 170, 66, 152, "#5E8A33", 3], [70, 170, 74, 152, "#5E8A33", 3], [84, 170, 80, 152, "#5E8A33", 3], [84, 170, 88, 152, "#5E8A33", 3], [98, 170, 94, 152, "#5E8A33", 3], [98, 170, 102, 152, "#5E8A33", 3], [112, 170, 108, 152, "#5E8A33", 3], [112, 170, 116, 152, "#5E8A33", 3], [126, 170, 122, 152, "#5E8A33", 3], [126, 170, 130, 152, "#5E8A33", 3], [140, 170, 136, 152, "#5E8A33", 3], [140, 170, 144, 152, "#5E8A33", 3], [154, 170, 150, 152, "#5E8A33", 3], [154, 170, 158, 152, "#5E8A33", 3], [168, 170, 164, 152, "#5E8A33", 3], [168, 170, 172, 152, "#5E8A33", 3], [182, 170, 178, 152, "#5E8A33", 3], [182, 170, 186, 152, "#5E8A33", 3], [196, 170, 192, 152, "#5E8A33", 3], [196, 170, 200, 152, "#5E8A33", 3], [210, 170, 206, 152, "#5E8A33", 3], [210, 170, 214, 152, "#5E8A33", 3], [224, 170, 220, 152, "#5E8A33", 3], [224, 170, 228, 152, "#5E8A33", 3], [238, 170, 234, 152, "#5E8A33", 3], [238, 170, 242, 152, "#5E8A33", 3], [252, 170, 248, 152, "#5E8A33", 3], [252, 170, 256, 152, "#5E8A33", 3], [266, 170, 262, 152, "#5E8A33", 3], [266, 170, 270, 152, "#5E8A33", 3], [280, 170, 276, 152, "#5E8A33", 3], [280, 170, 284, 152, "#5E8A33", 3], [294, 170, 290, 152, "#5E8A33", 3], [294, 170, 298, 152, "#5E8A33", 3], [308, 170, 304, 152, "#5E8A33", 3], [308, 170, 312, 152, "#5E8A33", 3], [322, 170, 318, 152, "#5E8A33", 3], [322, 170, 326, 152, "#5E8A33", 3], [336, 170, 332, 152, "#5E8A33", 3], [336, 170, 340, 152, "#5E8A33", 3], [350, 170, 346, 152, "#5E8A33", 3], [350, 170, 354, 152, "#5E8A33", 3], [364, 170, 360, 152, "#5E8A33", 3], [364, 170, 368, 152, "#5E8A33", 3], [378, 170, 374, 152, "#5E8A33", 3], [378, 170, 382, 152, "#5E8A33", 3], [392, 170, 388, 152, "#5E8A33", 3], [392, 170, 396, 152, "#5E8A33", 3], [406, 170, 402, 152, "#5E8A33", 3], [406, 170, 410, 152, "#5E8A33", 3]], "art": [["@cow", 240, 96, 140]], "text": [["a cow and the grass it eats", 240, 206, 18]]}),
    ("s9u13s3p02 s9u13v3Aq06", {"kind": "sciLife", "items": [{"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}], "title": "Decomposers"}),
    ("s9u13v3Aq22", {"kind": "sciLife", "items": [{"a": "rabbit", "t": "a rabbit"}]}),
    ("s9u13s1a04", {"kind": "scene", "h": 230, "art": [["@mountain", 240, 98, 170]], "text": [["Mount Everest", 240, 206, 18]]}),
    ("s9u13v3Aq02", {"kind": "scene", "h": 230, "art": [["@mountain", 240, 98, 170]], "text": [["the Alps", 240, 206, 18]]}),
    ("s9u13s4n03", {"kind": "sciFlow", "steps": [{"icon": "factory", "t": "extra carbon dioxide"}, {"icon": "question", "t": "how?"}, {"icon": "globe", "t": "Earth gets warmer"}]}),
]:
    for i in ids.split(): FIGS[i] = f
