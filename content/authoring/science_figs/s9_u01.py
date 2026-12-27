# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 1 Plants – question pictures (Dec 2026): the pondweed and lamp set-up, a leaf half covered with foil or
variegated (before the iodine test, so no result is shown), the leaf cross-section for adaptations, root hair cells, plants in
context cards, the bubbles graph that r11 uses (from the Read page). No picture names a part that is the answer."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u05 import CHAIN

POND = {"kind": "pondweed"}
FOIL, VAR = {"kind": "leaf", "mode": "covered"}, {"kind": "leaf", "mode": "variegated"}
LEAFX, ROOT, PATH = {"kind": "leafsection"}, {"kind": "roothair"}, {"kind": "rootpath"}
BUBBLES = {"kind": "linegraph", "x": {"min": 0, "max": 50, "step": 10, "label": "distance from lamp (cm)"}, "y": {"min": 0, "max": 50, "step": 10, "label": "bubbles per minute"},
           "series": [{"pts": [[10, 44], [20, 28], [30, 17], [40, 11], [50, 7]]}]}
FOOD = CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox"))
ETHANOL = CARD("beaker", "A leaf in hot ethanol, in a water bath")
YELLOW = CARD("plant", "A plant with pale, yellow leaves")
WILT = CARD("plant", "A plant that has not been watered")
POTTED = CARD("plant", "A potted plant, soil covered with plastic")
CELERY = CARD("jug", "Celery in red-coloured water")
FIGS = {}
for ids, f in [
    # 1.1 Photosynthesis
    ("s9u01v1k1q", CARDS(("sun", "light"), ("plant", "a green plant"))), ("s9u01v1k2q s9u01v1k3q s9u01v1k4q s9u01s1h01 s9u01s1h01f s9u01s1a05", POND),
    ("s9u01r11", BUBBLES), ("v2_s9u01_1_1_02 s9u01s1a03 v2_s9u01_1_1_01", FOIL), ("s9u01s1a02", VAR), ("s9u01s1r04 s9u01r12", ETHANOL),
    ("s9u01s1r07 s9u01s1p13", LEAFX), ("s9u01s1p01 s9u01s1a04", FOOD), ("s9u01s1a01", CARD("tree", "Cutting down forests")),
    # 1.2 Water and mineral salts
    ("s9u01v2k4q s9u01v2k5q v2_s9u01_1_2_04 s9u01s2a04", CELERY), ("s9u01s2r06 v2_s9u01_1_2_03 s9u01s2p08", ROOT), ("s9u01s2r03 s9u01v2k7q", PATH),
    ("s9u01s2r04 s9u01s2p03", CARD("plant", "Water evaporating from leaves")), ("s9u01s2a01", CARD("plant", "A plant on a hot, windy day")),
    ("s9u01s2h01", POTTED), ("s9u01s2a02", CARD("plant", "18 g of water lost in 6 hours")), ("s9u01s2r05 s9u01r22 s9u01s2a03", YELLOW),
    ("s9u01s2r08", CARD("wheat", "Fertiliser on a field")), ("s9u01s2p04", WILT), ("s9u01s2p02", CARD("seeds", "Seeds")),
    # Unit Tests
    ("s9u01v3Aq02 s9u01v3Bq21", FOOD), ("s9u01v3Aq05 s9u01v3Bq06 s9u01v3Bq23", YELLOW), ("s9u01v3Aq09 s9u01v3Aq10 s9u01v3Aq11 s9u01v3Aq12 s9u01v3Bq15 s9u01v3Bq16 s9u01v3Bq17 s9u01v3Bq18", POND),
    ("s9u01v3Aq15 s9u01v3Aq16", ETHANOL), ("s9u01v3Aq20", FOIL), ("s9u01v3Bq25", VAR), ("s9u01v3Aq21", CARD("tree", "A tall tree")),
    ("s9u01v3Bq22", LEAFX), ("s9u01v3Aq23", WILT), ("s9u01v3Aq24", CARD("flame", "A paraffin heater in a greenhouse at night")),
    ("s9u01v3Bq02", CARD("leaf", "Leaves crushed in ethanol")), ("s9u01v3Bq05", CARD("wheat", "Fertiliser on a field")), ("s9u01v3Bq07", ROOT),
    ("s9u01v3Bq12 s9u01v3Bq13 s9u01v3Bq14", POTTED), ("s9u01v3Bq19 s9u01v3Bq20", CARD("plant", "A leafy shoot in a potometer, with and without a fan")),
    ("s9u01s1r05 s9u01s2p01", CARDS(("sun", "light"), ("plant", "a green plant"))), ("s9u01s1p10", CARD("leaf", "Green leaves")), ("s9u01s2p05", YELLOW),
    ("s9u01s2p06", CARD("wheat", "Crops given fertiliser")), ("s9u01s2p16", CARD("plant", "A growing plant")),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u01s1r04", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "A leaf boiled in water"}]}),
    ("s9u01s2a03 s9u01v3Aq05 s9u01v3Bq06 s9u01v3Bq23", {"kind": "scene", "h": 230, "boxes": [[212, 128, 56, 42, "#A1887F", "#0B2545"]], "ovals": [[214, 94, 25, 10, "#EBD766"], [266, 80, 25, 10, "#EBD766"], [215, 64, 23, 9, "#EBD766"], [264, 50, 21, 9, "#EBD766"]], "lines": [[240, 126, 240, 46, "#9AA23C", 5]], "text": [["a plant with pale, yellow leaves", 240, 206, 18]]}),
    ("s9u01v3Bq19 s9u01v3Bq20", {"kind": "sciCards", "cards": [{"icon": "leafAsh", "t": "A leafy shoot in a potometer, with and without a fan"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u01v3Bq24 s9u01v3Aq22", {"kind": "row", "h": 276, "items": [{"kind": "leafsection", "vb": "5 0 470 270"}]}),
    ("s9u01s1r08 s9u01v3Aq18 s9u01v3Aq19 s9u01v3Aq20", {"kind": "leaf", "mode": "covered", "cover": "black foil"}),
]:
    for i in ids.split(): FIGS[i] = f
