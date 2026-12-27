# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 5 Bonding and structure – question pictures (Dec 2026): atoms drawn with the electron arrangement the
question gives (never one that is asked), sodium and chlorine atoms before they react, diamond and graphite, salt and the
conductivity test, a dot-and-cross diagram only where its bond count is not the answer."""
from science_figs.s7_u01 import CARD, CARDS

A = lambda p, n, sh, title="": dict({"kind": "atom", "p": p, "n": n, "shells": sh}, **({"title": title} if title else {}))
NE, NA, MG, CL = A(10, 10, [2, 8], "neon"), A(11, 12, [2, 8, 1], "sodium"), A(12, 12, [2, 8, 2], "magnesium"), A(17, 18, [2, 8, 7], "chlorine")
O, CA, F, AL = A(8, 8, [2, 6], "oxygen"), A(20, 20, [2, 8, 8, 2], "calcium"), A(9, 10, [2, 7], "fluorine"), A(13, 14, [2, 8, 3], "aluminium")
PAIR = lambda a, b: {"kind": "row", "items": [a, b]}
NACL = PAIR(NA, CL)
CARBON = CARDS(("ring", "diamond"), ("pencil", "graphite"))
SALT = CARD("bulb", "Testing salt for conductivity")
H2O = {"kind": "dotcross", "mol": "H2O"}
FIGS = {}
for ids, f in [
    # 5.1 Chemical bonding
    ("s9u05s1r04 s9u05v1k4q s9u05s1a02 s9u05v1k3q s9u05v3Aq25", NE), ("s9u05s1r07", NA), ("s9u05s1a01", MG), ("s9u05s1r08 s9u05v1k1q s9u05s1p11", CARBON),
    ("s9u05s1p15 s9u05s1p22", CARD("bulb", "Argon inside a light bulb")),
    ("s9u05s1r05 s9u05s1r06 s9u05s1p03 v2_s9u05_5_1_01 s9u05s1p09 s9u05s1p14 s9u05s1p10", NA), ("s9u05s1p02", NE), ("s9u05s1p13", CL),   # a full outer shell, a nearly full one
    # 5.2 Covalent bonding
    ("s9u05v2k2q s9u05s2p03", H2O), ("s9u05s2r04 s9u05v3Aq24", CARD("cup", "Water, H₂O")), ("s9u05s2a03", NE),
    # 5.3 Ionic bonding
    ("s9u05s3r04 s9u05v3Aq21 s9u05s3p22 v2_s9u05_5_3_03", NACL), ("s9u05s3r08 s9u05s3h01", PAIR(MG, CL)), ("s9u05s3a01", PAIR(CA, F)), ("s9u05s3a03", AL),
    ("s9u05s3r05 s9u05s3r06 s9u05s3p03 s9u05s3p04 s9u05s3p11 s9u05s3p10 s9u05s3p15 s9u05v3k4q s9u05s3r07", NACL), ("s9u05s3p18 s9u05v3Bq22", PAIR(MG, O)),
    ("s9u05s3p07", CARD("", "Table salt")),
    # 5.4 Structures and properties
    ("s9u05s4r04 s9u05s4p02 s9u05s4p03 s9u05s4p09 s9u05s4p10 s9u05s4p13 s9u05s4p17 s9u05s4a03 s9u05s4a04 s9u05s4h01 s9u05v3Aq22 s9u05v3Bq23 s9u05v3Aq08", CARBON),
    ("s9u05s4r06 s9u05s4r07 s9u05s4p06 s9u05s4p12 s9u05s4p14 v2_s9u05_5_4_04 s9u05s4a01 s9u05v4k1q s9u05v4k2q s9u05v4k3q s9u05v4k5q s9u05v3Bq21", SALT),
    ("s9u05v3Aq15 s9u05v3Aq16 s9u05v3Aq17 s9u05v3Aq18", SALT), ("s9u05v3Aq19 s9u05v3Aq20", CARDS(("candle", "wax"), ("", "salt"))), ("s9u05v3Aq07", CARD("car", "Petrol")),
    ("s9u05v3Bq15 s9u05v3Bq16 s9u05v3Bq17", CARD("beaker", "Three solids: dissolving and conducting")), ("s9u05v3Bq18 s9u05v3Bq19 s9u05v3Bq20", CARD("", "A ball-and-stick model of methane")),
    ("s9u05s4a05 s9u05s4r08", CARD("flame", "A substance with a very high melting point")), ("s9u05s4p15", CARDS(("cup", "water"), ("", "salt"))),
    ("s9u05s1p01", NE), ("s9u05v2k5q s9u05s2p22 s9u05s2p07", A(6, 6, [2, 4], "carbon")), ("s9u05s3p01 s9u05s3p02 s9u05s3p14 s9u05v3k1q s9u05v3k2q s9u05v3k3q s9u05v3k7q", NACL),
    ("s9u05s3a02", NA), ("s9u05v3k6q", PAIR(MG, CL)), ("s9u05s4r05 s9u05s4p07 s9u05s4p11 s9u05s4a02", CARD("cup", "Water: made of small molecules")),
    ("s9u05v4k4q", CARBON), ("s9u05v4k7q", CARD("", "Sulfur melts at 115 °C")),
]:
    for i in ids.split(): FIGS[i] = f
# top-up (Dec 2026): atoms whose shells the question already states or only asks to explain
for ids, f in [("s9u05v1k1q", CARDS(("ring", "diamond"), ("", "coal"))), ("s9u05v1k2q", NA), ("v2_s9u05_5_2_02", PAIR(A(1, 0, [1], "hydrogen"), A(1, 0, [1], "hydrogen"))),
               ("s9u05v2k5q s9u05s2r07", A(6, 6, [2, 4], "carbon")), ("s9u05s2a01 s9u05r21", A(7, 7, [2, 5], "nitrogen"))]:
    for i in ids.split(): FIGS[i] = f
FIGS["s9u05s2p12"] = PAIR(CL, CL)
FIGS["s9u05s2r08"] = PAIR(A(1, 0, [1], "hydrogen"), CL)
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u05s4r06", {"kind": "vfig", "f": "sc9/7cc7051c35c4"}),
]:
    for i in ids.split(): FIGS[i] = f
