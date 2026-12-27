# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 9 Density – question pictures (Dec 2026): measuring cylinders at the readings the question gives
(no volume written on them), cuboids with the given sides, unlabelled particle boxes for the states, the density chart the
question quotes, and the objects as cards. No convection arrows or upthrust labels: those would give the answers away."""
from science_figs.s7_u01 import CARD, CARDS

DISP = lambda b, a, m: {"kind": "displacement", "before": b, "after": a, "max": m}
BOX = {"kind": "solid", "solid": "cuboid", "labels": {"a": "5 cm", "b": "4 cm", "c": "2 cm"}}
STATES = {"kind": "particles"}
CHART = {"kind": "barchart", "labels": ["cork", "ice", "water", "aluminium", "iron", "lead"], "values": [0.24, 0.92, 1.0, 2.7, 7.9, 11.3], "ymax": 12, "step": 2,
         "ylabel": "density (g/cm³)", "xlabel": "material"}
STONE = DISP(50, 68, 100)
BALLOON = CARD("flame", "A hot-air balloon")
SHIP = CARDS(("ship", "a steel ship"), ("nail", "a steel nail"))
FIGS = {}
for ids, f in [
    # 9.1 What is density?
    ("v1k1q", DISP(30, 38, 50)), ("v1k3q", DISP(50, 74, 100)), ("s1p11", DISP(30, 45, 50)), ("s1a2 s1a04 s1p02 v3Aq03 s1r03", DISP(45, 57, 60)),
    ("v3Aq15 v3Aq16 v3Aq17 v3Aq18 s1p12", STONE), ("v3Bq15 v3Bq16 v3Bq17 v3Bq18", DISP(50, 55, 100)), ("v3Bq24", CARD("", "A cork floating in water")),
    ("s1r07 s1f2 s1p23 v3Aq04", BOX), ("v3Aq19 v3Aq20 s1r04 s1m2", CARD("beaker", "Oil in a beaker on a balance")),
    ("s1a1 s1a03 v3Aq01", CARD("ring", "A gold ring")), ("v1k2q", CARD("", "A box of sand")), ("s1r06", CARDS(("", "a box of stones"), ("", "a box of feathers"))),
    ("v1k4q s1p15 v3Bq08", CARDS(("", "block A"), ("", "block B"))), ("s1a3", CARDS(("", "a large log"), ("nail", "a small iron nail"))),
    ("v2__9_1_02", CARDS(("", "a big log"), ("", "a small stone"))), ("s1p08 s1p09 s3p07 s3a05 v3Aq23 s3r04", CARD("ice", "An iceberg")),
    ("v1k5q s1a01 s1a02", CARD("", "A metal block")), ("s1p06", CARD("factory", "Checking materials in a factory")),
    # 9.2 Densities of solids, liquids and gases
    ("s2r01 s2f1 s2p09 s2p10 v3Aq05 s2m1 s2r04 s2a3 v2__9_2_03 s2p21 v3Aq24 v3Bq05 v2k1q s2p01 s2p02 s2p03", STATES),
    ("v2k2q v2k7q s2f4 s2r08", CHART), ("v2k4q s2r02 s2r05 s2p07 s2p12", CARDS(("", "pumice"), ("", "granite"))),
    ("v2k3q s2r07 s2p13 s2p22 v3Bq21 s2p14", BALLOON), ("s2p06 s2a01 v3Aq22", CARD("sun", "A beach on a sunny day")),
    ("s2a03", CARD("plane", "An aircraft")), ("s2a04 s2p11", CARD("flame", "A metal rod being heated")), ("s2a1", CARD("beaker", "Hot water poured onto cold blue water")),
    ("v2k5q", CARD("", "Five rocks dropped into water")), ("s2a2", CARD("", "Three metals dropped into water")), ("v3Bq04", CARD("bread", "Bread dough before and after baking")),
    ("v3Bq25", CARD("flame", "Soup heated in a pan")),
    # 9.3 Why objects float or sink
    ("v3k4q s3p05 s3p06 s3p04", CARDS(("bottle", "honey"), ("cup", "water"), ("bottle", "oil"))), ("v3k2q v3Bq07", CARD("egg", "An egg in very salty water")),
    ("s3r07 s3a2 s3p11", CARD("sun", "Swimming in the sea")), ("v3Aq08", CARD("ship", "A ship sailing from a river into the ocean")),
    ("v3k5q s3a3 s3p12 s3p22 s3a01", SHIP), ("s3a1 v3Bq22", CARD("ship", "A submarine")), ("s3r08 v3Aq25", CARD("", "A helium balloon")),
    ("v3k1q", CARD("candle", "A wax candle")), ("v3k6q", CARD("", "A heavy log")), ("s3f3 v3Bq19 v3Bq20", CARD("apple", "An apple in water")),
    ("s3a04", CARD("fish", "Fish under a frozen lake")), ("v3Aq21", CARD("", "A life jacket")), ("v3k3q s3p15 v3Aq20", CARDS(("cup", "water"), ("bottle", "cooking oil"))),
    ("s3p01", CARD("", "A stone in a pond")), ("s3p02", CARD("", "A piece of wood in a pond")),
]:
    for i in ids.split(): FIGS["s9u09" + i if not i.startswith("v2__") else "v2_s9u09_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u09s3a1 s9u09v3Bq22", {"kind": "scene", "h": 230, "boxes": [[60, 16, 360, 162, "#BFE0FA"], [220, 60, 40, 30, "#6B7A90"]], "ovals": [[240, 110, 96, 30, "#6B7A90"], [200, 108, 7, 7, "#FFFFFF"], [240, 108, 7, 7, "#FFFFFF"], [280, 108, 7, 7, "#FFFFFF"]], "lines": [[240, 60, 240, 38, "#6B7A90", 5], [240, 38, 256, 38, "#6B7A90", 5], [338, 96, 338, 124, "#6B7A90", 5]], "text": [["a submarine", 240, 206, 18]]}),
    ("s9u09s3p15 s9u09v3Aq20", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "water"}, {"icon": "oil", "t": "cooking oil"}]}),
    ("s9u09v3Bq04", {"kind": "vfig", "f": "sc6/48438a4251c3"}),
    ("s9u09s1p06", {"kind": "sciCards", "cards": [{"icon": "factory", "t": "Materials in a factory"}]}),
    ("s9u09s2r07 s9u09s2p13 s9u09s2p14 s9u09s2p22 s9u09v3Bq21", {"kind": "scene", "h": 230, "boxes": [[220, 162, 40, 24, "#A1887F", "#222"]], "ovals": [[240, 72, 64, 62, "#F08A4B"], [240, 72, 38, 62, "#F6B26B"], [240, 72, 13, 62, "#F08A4B"], [240, 150, 6, 9, "#E5484D"]], "lines": [[198, 120, 222, 162, "#222", 3], [282, 120, 258, 162, "#222", 3]], "text": [["a hot-air balloon", 240, 216, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
