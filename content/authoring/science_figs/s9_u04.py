# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 4 The Periodic Table – question pictures (Dec 2026): an atom with the given protons and '?' neutrons
for counting neutrons; a plain atom (no charges, no numbers) for particle questions; the gold-foil experiment; Group 1 metals
in water and the melting-point chart (from the Read page); a plain Periodic Table. No electronic structure that is asked is drawn."""
from science_figs.s7_u01 import CARD, CARDS

_SH = {9: [2, 7], 13: [2, 8, 3], 17: [2, 8, 7], 19: [2, 8, 8, 1], 20: [2, 8, 8, 2]}
ATOMQ = lambda p: {"kind": "atom", "p": p, "n": "?", "shells": _SH[p]}
PLAIN = {"kind": "atom", "shells": [2, 8, 1], "plain": True}
GOLD = {"kind": "sciGoldFoil"}
WATER = CARD("beaker", "Lithium, sodium and potassium dropped into water")
TABLE = {"kind": "sciPeriodic", "plain": True}
MELT = {"kind": "barchart", "labels": ["lithium", "sodium", "potassium", "rubidium", "caesium"], "values": [181, 98, 64, 39, 28.5], "ymax": 200, "step": 40, "ylabel": "melting point (°C)"}
MELT3 = {"kind": "barchart", "labels": ["lithium", "sodium", "potassium"], "values": [181, 98, 63], "ymax": 200, "step": 40, "ylabel": "melting point (°C)"}   # no rubidium: it is predicted
OIL = CARD("oil", "Sodium kept under oil")
FIGS = {}
for ids, f in [
    ("s9u04v1k1q s9u04s1r04 s9u04s1a03 s9u04s1p05 s9u04v3Aq03", GOLD), ("s9u04v1k4q s9u04v3Bq02", ATOMQ(13)), ("s9u04s1p16 s9u04v3Aq02", ATOMQ(9)),
    ("s9u04r11", ATOMQ(19)), ("s9u04s1a01 s9u04v3Bq22", ATOMQ(17)),
    ("s9u04s1r05 s9u04s1r06 s9u04s1r07 s9u04s1p01 s9u04s1p04 s9u04s1p09 s9u04s1p14 s9u04v3Aq01 s9u04v3Bq03", PLAIN),
    ("s9u04s1p10 s9u04v1k5q", CARD("magnifier", "An electron microscope")), ("s9u04s1p15", CARD("car", "A hydrogen-powered car")),
    ("s9u04v2k3q s9u04v2k4q s9u04v2k5q s9u04v2k6q s9u04s2r07 s9u04s2p07 s9u04s2p16 s9u04s2a01 s9u04s2a04 s9u04v3Aq15 s9u04v3Aq16 s9u04v3Aq17 s9u04v3Aq18 s9u04v3Aq24", WATER),
    ("s9u04s2r05 s9u04s2r06 s9u04s2p13 v2_s9u04_4_2_04 s9u04v3Aq07 s9u04v3Bq20 s9u04s1p07", TABLE), ("s9u04v3Bq18 s9u04v3Bq19", CARD("book", "Element cards sorted by properties")),
    ("s9u04s2r02 s9u04s2p04 s9u04v2k7q s9u04s2a05", MELT), ("s9u04s2h01 s9u04v3Aq09 s9u04v3Aq10 s9u04v3Aq11", MELT3), ("s9u04s2p14 s9u04v3Aq08", OIL),
    ("s9u04v3Bq09 s9u04v3Bq10 s9u04v3Bq11", WATER), ("s9u04v3Bq23", WATER),
    ("s9u04s2r08 s9u04s2p08 s9u04s2p06 s9u04s2p05", WATER), ("s9u04s2p09 s9u04s2p10 s9u04s2r04 v2_s9u04_4_2_03 s9u04s2p11 s9u04s2p12", TABLE),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u04s1p10", {"kind": "sciCards", "cards": [{"icon": "coin", "t": "The atoms in a metal"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u04s1p08", {"kind": "scene", "h": 210, "boxes": [[170, 16, 140, 180, "#DCE8FB", "#0B2545"]], "text": [["11", 196, 44, 20], ["Na", 240, 92, 46], ["sodium", 240, 132, 18], ["?", 240, 168, 24]]}),
    ("s9u04v3Aq22", {"kind": "scene", "h": 230, "boxes": [[24, 84, 92, 48, "#B0BEC5", "#0B2545"], [250, 24, 8, 168, "#F3BF69", "#B8860B"], [430, 24, 6, 168, "#6B7A90"]], "arrows": [[120, 96, 240, 96, "#1F6FEB"], [120, 108, 240, 108, "#1F6FEB"], [120, 120, 240, 120, "#1F6FEB"]], "text": [["source of", 70, 152, 14], ["alpha particles", 70, 170, 14], ["thin gold foil", 254, 212, 14], ["screen", 433, 212, 14]]}),
]:
    for i in ids.split(): FIGS[i] = f
