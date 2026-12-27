# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 2 Excretion – question pictures (Dec 2026): the excretory system with letters (never names), the water
loss chart r11 uses (from the Read page), the mirror and dialysis set-ups, context cards. No picture names an organ asked for."""
from science_figs.s7_u01 import CARD, CARDS

SYS = {"kind": "excretory"}
WATER = {"kind": "barchart", "labels": ["urine", "sweat", "breathed out", "faeces"], "values": [1.5, 0.5, 0.4, 0.1], "ymax": 2, "step": 0.5, "ylabel": "water lost (litres per day)", "xlabel": "route"}
HOT = CARD("track", "Running on a hot day")
DIALYSIS = CARD("scanner", "A dialysis machine")
FIGS = {}
for ids, f in [
    ("s9u02v1k3q s9u02v1k4q", CARD("", "Breathing out onto a cold mirror")), ("s9u02v1k5q s9u02r11", WATER), ("s9u02v1k6q s9u02v1k7q s9u02s1r03 s9u02s1p24 s9u02r12", SYS),
    ("s9u02s1r04 v2_s9u02_2_1_02 s9u02s1a04", HOT), ("s9u02s1r08 s9u02s1a03", DIALYSIS), ("s9u02s1p09", CARD("cup", "Drinking lots of water")),
    ("s9u02s1p07", CARD("meat", "A high-protein meal")), ("s9u02s1a02", CARD("cup", "1.5 litres of urine a day")), ("s9u02s1a01", CARD("river", "A wetland")),
    ("s9u02s1h01", CARD("heart", "Blood plasma and urine")), ("s9u02s1p14", CARD("heart", "Blood filtered by the kidneys")), ("s9u02s1p04 s9u02s1r05", CARD("person", "The human body")), ("v2_s9u02_2_1_01", SYS),
    # Unit Tests
    ("s9u02v3Aq21 s9u02v3Aq23 s9u02v3Bq25", DIALYSIS), ("s9u02v3Aq24", HOT), ("s9u02v3Aq18 s9u02v3Aq19 s9u02v3Aq20", CARD("hands", "Dissecting a sheep kidney with gloves on")),
    ("s9u02v3Bq04", CARD("cup", "Drinking lots of water")), ("s9u02v3Bq15 s9u02v3Bq16 s9u02v3Bq17 s9u02v3Bq18", CARD("beaker", "A membrane bag in water")),
    ("s9u02v3Bq19 s9u02v3Bq20", CARD("cup", "Water drunk and urine made in 24 hours")), ("s9u02v3Bq21 s9u02v3Bq22", SYS), ("s9u02v3Bq24", CARD("meat", "A high-protein diet")),
    ("s9u02v3Aq15 s9u02v3Aq16 s9u02v3Aq17", CARD("beaker", "Samples of artificial urine")),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u02s1r08", {"kind": "sciCards", "cards": [{"icon": "bed", "t": "A patient in hospital"}]}),
    ("s9u02v3Aq18 s9u02v3Aq19", {"kind": "sciCards", "cards": [{"icon": "hands", "t": "Dissecting a sheep kidney"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("v2_s9u02_2_1_01", {"kind": "excretory", "letters": False}),
]:
    for i in ids.split(): FIGS[i] = f
