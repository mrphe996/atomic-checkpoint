# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 6 Reactions – question pictures (Dec 2026): metals standing in salt solutions before any change
(the result is never drawn when it is asked), potassium and sodium atoms, the burning and crucible set-ups as cards, and
the temperature results the question already gives. The reactivity series is not drawn where an order or prediction is asked."""
from science_figs.s7_u01 import CARD, CARDS

SOL = {"copper sulfate": "#4FA3E0", "silver nitrate": "#EEF4F8", "zinc sulfate": "#EEF4F8", "iron sulfate": "#CFE8C0",
       "calcium chloride": "#EEF4F8", "copper nitrate": "#8EC5EE", "zinc chloride": "#EEF4F8", "cold water": "#DCEBFA"}
MET = {"copper": "#C46A3A", "iron": "#7D8590", "gold": "#D4AF37", "silver": "#C9CED6", "zinc": "#A9B3BE", "magnesium": "#B8C0C8",
       "calcium": "#D9D9D0", "X": "#9AA7B5"}
TUBES = lambda *pairs: {"kind": "tubes", "items": [{"label": m, "colour": SOL[s], "metal": s, "metalColour": MET[m]} for m, s in pairs]}  # tubes prints `metal` under the label, so it carries the solution name
A = lambda p, n, sh, title: {"kind": "atom", "p": p, "n": n, "shells": sh, "title": title}
K_NA = {"kind": "row", "items": [A(11, 12, [2, 8, 1], "sodium"), A(19, 20, [2, 8, 8, 1], "potassium")]}
NA = A(11, 12, [2, 8, 1], "sodium")
WATER = CARDS(("flame", "hydrogen + oxygen"), ("cup", "water"))
CRUCIBLE = CARD("flame", "Magnesium heated in a crucible")
THERMITE = CARD("flame", "Thermite welding a railway line")
MINE = CARD("factory", "Scrap iron added to mine waste water")
GOLD = CARD("ring", "Gold jewellery")
NAIL = TUBES(("iron", "copper sulfate"))
AG = TUBES(("copper", "silver nitrate"))
TEMPS = {"kind": "barchart", "labels": ["magnesium", "zinc", "silver"], "values": [25, 12, 0], "ymax": 30, "step": 5,
         "ylabel": "temperature rise (°C)", "xlabel": "metal added to copper sulfate"}
FIGS = {}
for ids, f in [
    # 6.1 Describing chemical reactions
    ("s1r01 s1r02 s1p21 s1r08 s1p03 s1p06 s1p10 v1k4q v3Aq02 s1p05 s1p04", WATER), ("s1p15", CARDS(("flame", "hydrogen + chlorine"), ("beaker", "hydrogen chloride"))),
    ("v1k5q v1k6q v1k7q s1a01 v2__6_1_01", CRUCIBLE), ("s1p22 xq02a xq02b xq02c", CARD("flame", "Iron wool heated on a balance")),
    ("s1p12 s1p13", CARD("flame", "Carbon burning in oxygen")), ("s1p18 s1a02 r11", CARD("flame", "Methane burning on a gas cooker")),
    ("s1r04 v3Aq01", CARD("beaker", "Atoms rearranging in a reaction")),
    # 6.2 Displacement reactions
    ("v2k2q s2r07 v3Aq21", K_NA), ("s2p04 v3Aq05 v3Bq05", NA),
    ("v2k6q s2a02 v3Aq22 v1k1q s2p13", MINE), ("s2p09 s2p10 r22 s2a05 s2h03 v3Aq07 v3Aq24 v2k3q", THERMITE),
    ("s2r06 s2p03 v3Bq04 v3Aq25 v2k1q", GOLD),
    ("s2r03 v2__6_2_02 v3Aq19 v3Aq20 s2p08", NAIL), ("s2p14 s2p07 s2r04 v3Bq07", AG),
    ("v2__6_2_03", TUBES(("copper", "zinc sulfate"))), ("v2k7q", TUBES(("copper", "iron sulfate"))),
    ("s2r02", TUBES(("copper", "silver nitrate"), ("silver", "copper nitrate"), ("magnesium", "copper sulfate"), ("zinc", "calcium chloride"))),   # the four rows of the question
    ("r21", TUBES(("magnesium", "copper sulfate"), ("zinc", "calcium chloride"), ("iron", "silver nitrate"), ("copper", "iron sulfate"))),
    ("v2k4q s2p17", TUBES(("iron", "copper sulfate"), ("copper", "silver nitrate"), ("silver", "copper nitrate"))),
    ("v3Aq08", TUBES(("copper", "zinc sulfate"), ("zinc", "copper sulfate"), ("magnesium", "iron sulfate"), ("iron", "copper sulfate"))),
    ("v3Bq08", TUBES(("copper", "zinc chloride"), ("magnesium", "zinc chloride"), ("iron", "zinc chloride"), ("silver", "zinc chloride"))),
    ("s2p16 s2p11", CARD("beaker", "Metals added to copper sulfate solution")), ("s2p12", CARD("beaker", "Metals added to iron sulfate solution")),
    ("v3Aq04 s2p02", TUBES(("calcium", "cold water"), ("zinc", "cold water"), ("iron", "cold water"), ("silver", "cold water"))),
    ("s2a01", TEMPS), ("s2a03 v3Aq15 v3Aq16 v3Aq17 v3Aq18", CARD("beaker", "Metal X tested in different salt solutions")),
    ("v3Bq15 v3Bq16 v3Bq17 v3Bq18", CARD("cup", "Zinc powder added to copper sulfate in a polystyrene cup")),
    ("v3Bq22", CARD("beaker", "Magnesium in hydrochloric acid")), ("v3Bq23", CARD("", "Aluminium window frames")),
    ("v3Bq24", TUBES(("iron", "copper sulfate"))), ("v3Bq25 s2h02", CARD("flame", "Heating a metal oxide with carbon")),
]:
    for i in ids.split(): FIGS["s9u06" + i if not i.startswith("v2__") else "v2_s9u06_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u06s1p15", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "hydrogen + chlorine"}, {"icon": "smoke", "t": "hydrogen chloride"}]}),
    ("s9u06xq02a", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "Aluminium powder and iron oxide"}]}),
    ("s9u06s2p09", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "Thermite welding"}]}),
    ("s9u06s2p13", {"kind": "sciCards", "cards": [{"icon": "factory", "t": "Toxic waste from a factory"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u06s2r07", {"kind": "row", "items": [{"kind": "atom", "p": 11, "n": 12, "shells": [2, 8, 1]}, {"kind": "atom", "p": 19, "n": 20, "shells": [2, 8, 8, 1]}], "caps": ["sodium", "potassium"]}),
    ("s9u06v3Aq21", {"kind": "row", "items": [{"kind": "atom", "p": 12, "n": 12, "shells": [2, 8, 2]}, {"kind": "atom", "p": 19, "n": 20, "shells": [2, 8, 8, 1]}], "caps": ["magnesium", "potassium"]}),
]:
    for i in ids.split(): FIGS[i] = f
