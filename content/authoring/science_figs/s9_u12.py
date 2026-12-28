# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 12 Electricity – question pictures (Dec 2026): circuit diagrams of the circuit the question
describes (series or parallel only where that is given, never where it is asked), cells joined as stated, and everyday
situations as cards. Meter-connection questions get no circuit, because a drawn voltmeter shows how it is connected."""
from science_figs.s7_u01 import CARD, CARDS

SER = lambda *parts: {"kind": "circuit", "type": "series", "top": ["cell"], "right": [parts[0]], **({"bottom": [parts[1]]} if len(parts) > 1 else {}), **({"left": [parts[2]]} if len(parts) > 2 else {})}
SIMPLE = {"kind": "circuit", "type": "series", "top": ["cell", "switch"], "right": ["lamp"]}
SER2, SER3 = SER("lamp", "lamp"), SER("lamp", "lamp", "lamp")
PAR = lambda n: {"kind": "circuit", "type": "parallel", "main": ["cell"], "branches": [["lamp"]] * n}
PARM = {"kind": "circuit", "type": "parallel", "main": ["cell", {"k": "ammeter", "l": "A1"}], "branches": [["lamp", {"k": "ammeter", "l": "A2"}], ["lamp", {"k": "ammeter", "l": "A3"}]]}
CELLS = lambda n: {"kind": "circuit", "type": "series", "top": ["cell"] * n, "right": ["lamp"]}
PCELLS = {"kind": "circuit", "type": "parallel", "main": ["lamp"], "branches": [["cell"], ["cell"]]}
RES = {"kind": "circuit", "type": "series", "top": ["battery", {"k": "ammeter", "l": "A"}], "right": ["resistor"]}
PIPES = CARD("", "Water flowing round a loop of pipes")
FIGS = {}
for ids, f in [
    # 12.1 The flow of electric current
    ("s1r08 s1p15 s1a04 s1r06 v1k2q s1p05 v1k1q s1p18 v1k3q s1r05 s1p06 v2__12_1_01 v3Aq02", SIMPLE), ("s1r07", {"kind": "symbols"}),
    ("s1a01", CARD("", "A torch with its battery put in the wrong way round")), ("s1r04 v1k5q s1p11 s1p12 s1p22 s1a03 v3Aq25 v3Aq24", PIPES),
    ("s1a02", CARD("", "A bird standing on a power line")), ("s1p14", SER("buzzer")),
    # 12.2 Series circuits
    ("v2k3q v2k4q s2r01 s2r03 s2r05 s2r06 s2r07 s2p03 s2p06 s2p09 s2p11 s2p12 s2p07 s2p08 v2k5q s2r04 v2__12_2_02 s2a04 s2p10 s2p13 v2k1q v2k2q v2k6q "
     "s2p22 s2a01 s2h01 v3Aq03 v3Bq04 v3Bq25 s2p17", SER2), ("s2p15 r21 s2p21 s2a02", SER3), ("s2a03 v3Aq21", CARD("", "Old-style Christmas lights")),
    # 12.3 Parallel circuits
    ("v3k2q v3k3q s3r03 s3r04 s3r05 s3r06 s3p02 s3p09 s3p11 s3p03 s3p13 s3p14 s3p15 v2__12_3_03 s3a03 s3r07 s3p12 s3p06 s3p07 s3p04 v3Aq05 v3Aq22 v3Bq20 v3Bq24 v3Bq05 s3h01 s3p17", PAR(2)),
    ("v3k7q s3r01 s3p05", PAR(3)), ("s3a02", PAR(4)), ("r31 s3a01 v3Aq13 v3Aq14", PARM), ("s3r08 s3p08 s3a04 v3k6q", CARD("car", "A road with several lanes")),
    # 12.4 Electrical cells and batteries
    ("v4k3q r41 s4p03", CELLS(4)), ("v2__12_4_04 v3Aq06 s4p02 s4p06 s4p17", CELLS(2)), ("s4p21 s4r01 s4a02 s4p12", CELLS(3)), ("s4r03 s4p07 v4k1q s4r05 s4p01 s4p11 s4p15", CELLS(1)),
    ("v4k5q s4r08 s4p04 s4p05 s4a04 v3Bq06", PCELLS), ("v3Aq19 v3Aq20", CARDS(("", "torch A: two cells in series"), ("", "torch B: two cells in parallel"))),
    ("s4r07 s4p10 s4a03", CARD("", "Rechargeable batteries")), ("s4p08", CARD("", "Used batteries")), ("s4p09 v4k2q s4r06", CARD("", "A 9 V battery")),
    ("s4p14 s4p22 s4a01 v3Bq21", CARD("", "Torches and remote controls running on 1.5 V cells")),
    # 12.5 Resistance
    ("v5k2q v5k7q s5r01 s5p05 s5p06 r51 s5p18 s5a01 s5a02 s5h01 v3Aq23 v3Bq22 s5p07 s5p08 s5p01 s5p03 s5p04 s5r08 v3Bq07", RES),
    ("s5r07 s5p11 s5a04 v3Bq08", CARD("", "An electric heater and a toaster")), ("s5p14", CARD("bulb", "A dimmer switch on a lamp")),
    ("s5p09 v2__12_5_05", CARDS(("", "a thin, long wire"), ("", "a thick, short wire"))), ("s5p13", CARD("", "Copper wires")), ("s5a03", CARD("bulb", "A lamp heating up")),
]:
    for i in ids.split(): FIGS["s9u12" + i if not i.startswith("v2__") else "v2_s9u12_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("v2_s9u12_12_5_05", {"kind": "scene", "h": 150, "lines": [[70, 66, 170, 66, "#C46A2B", 8], [225, 66, 445, 66, "#C46A2B", 8]], "text": [["a short wire", 120, 120, 18], ["a longer wire", 335, 120, 18]]}),
    ("s9u12s5p14", {"kind": "circuit", "type": "series", "top": ["cell"], "bottom": ["variable", "lamp"]}),
    ("s9u12s5p11", {"kind": "sciCards", "cards": [{"icon": "", "t": "A kettle and a toaster"}]}),
]:
    for i in ids.split(): FIGS[i] = f
