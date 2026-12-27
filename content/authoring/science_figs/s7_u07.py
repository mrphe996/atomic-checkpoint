# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 7 Properties of Materials – question pictures (Dec 2026).
Hardness is drawn as bars of the materials the question names; density as a labelled block; alloys as atom layers."""
from science_figs.s7_u01 import CARD, CARDS, BARS, HZ
from science_figs.s7_u06 import PT, TEMPS

ALLOY = {"kind": "sciAlloy"}
RUST = {"kind": "sciRust", "after": True}
RUST0 = {"kind": "sciRust"}
UTENSIL = CARDS(("pan", "a hot pan"), ("hands", "a handle you hold"))
PLUG = CARDS(("plug", "plug pins"), ("bolt", "electricity"))


def MOHS(*pairs):
    return BARS([p[0] for p in pairs], [p[1] for p in pairs], 10, 2, "Hardness (Mohs scale)")


def BLOCK(m, l, w, h, unit="cm"):
    return {"kind": "cuboid", "l": l, "w": w, "h": h, "unit": unit, "mass": m}


FIGS = {}
for ids, f in [
    # 7.1 Physical properties
    ("u7s1r4", MOHS(("steel nail", 6.5), ("glass", 5.5))), ("s7u07s1f5", MOHS(("talc", 1), ("quartz", 7))),
    ("u7s1p17", MOHS(("drill bit", 8.5), ("glass", 5.5), ("steel", 6.5), ("diamond", 10))),
    ("u7s1p08", CARDS(("", "plastic bowl: scratched"), ("", "metal bowl: not scratched"))),
    ("u7s1r5 s7u07s1a3 u7s1a1", UTENSIL), ("s7u07s1a1 u7s1p06", PLUG),
    ("u7s1r7 u7s1p13 u7s1a5", CARD("ship", "A steel ship floats; a steel nail sinks")),
    ("u7s1r8 u7s1p16", TEMPS(-210, -196, 20, -240, 40)),
    ("u7s1p14", BLOCK("27 g", 2.5, 2, 2)), ("u7s1p23", CARD("scales", "A stone: 52 g, volume 20 cm³")),
    ("u7s1a2", BLOCK("?", 2.5, 2, 1)), ("u7s1a4", CARDS(("beaker", "floats in water"), ("beaker", "sinks in oil"))),
    ("v2_s7u07_7_1_01", CARD("", "Weights hung on threads until each breaks")),
    ("u7s1p04", CARD("hands", "Aluminium rolled into foil")), ("u7s1p05", CARD("plug", "Copper wires in a cable")),
    ("u7s1p07", CARDS(("jug", "glass jug"), ("jug", "metal jug"))), ("u7s1p11", CARDS(("plug", "metal wire"), ("", "glass rod"), ("", "wooden stick"))),
    ("u7s1p12", BLOCK("?", 1, 1, 1)), ("u7s1a3", CARD("plane", "Aircraft: early wood and fabric; modern alloys")),
    ("s7u07s1a2", CARD("hammer", "A hammer head must take hard knocks")),
    # 7.2 Chemical properties
    ("s7u07s2a3 u7s2r8 u7s2p09 s7u07s2m2 u7s2a1 u7s2a2", RUST),
    ("u7s2r5 s7u07s2a1", CARD("ring", "A gold ring stays shiny for centuries")),
    ("u7s2r7 u7s2p18 s7u07s2f2", CARD("flask", "A small piece of sodium dropped into water")),
    ("u7s2p02", HZ("flammable")), ("u7s2p07", HZ("corrosive")), ("u7s2p06", HZ("toxic")), ("u7s2a5", HZ("corrosive", "toxic")),
    ("u7s2p03 u7s2p11 u7s2p17", CARD("flame", "Wood burning")),
    ("u7s2p08", CARD("wheat", "Crops sprayed with pesticide")),
    ("u7s2p10 s7u07s2f5", CARD("bulb", "A lamp filled with an unreactive gas")),
    ("u7s2a4", {"kind": "phchart", "marks": [{"ph": 2, "label": "pH 2"}, {"ph": 4, "label": "pH 4"}]}),
    ("u7s2a3", CARD("flask", "A tank for storing chemicals")),
    # 7.3 Metals and non-metals
    ("u7s3r2 s7u07s3f1 u7s3a4", PT()), ("s7u07s3m1 u7s3p10", PT()),
    ("u7s3r4 u7s3p04", CARD("pencil", "A pencil 'lead' is graphite")),
    ("u7s3r3 u7s3p11", CARD("", "A diamond on the tip of a drill")),
    ("u7s3r5 s7u07s3a3 u7s3p23", CARDS(("magnifier", "diamond"), ("pencil", "graphite in a pencil"))),
    ("u7s3p07", CARD("pan", "A saucepan on a cooker")), ("u7s3p16", CARD("plug", "Copper wire with a plastic coat")),
    ("u7s3p17", CARD("phone", "Computer chips are made of silicon")), ("u7s3p09", CARD("", "Living things respiring")),
    ("u7s3p12", {"kind": "row", "items": [BLOCK("", 1, 1, 1), BLOCK("", 1, 1, 1)], "caps": ["1 cm³ of sulfur", "1 cm³ of iron"]}),
    ("u7s3a2", BLOCK("0.97 g", 1, 1, 1)),
    # 7.4 Alloys
    ("u7s4r2 s7u07s4a2 u7s4a4 u7s4p14", ALLOY),
    ("u7s4r5 u7s4p18", CARD("person", "A hip implant made of titanium alloy")),
    ("u7s4p12", CARD("spoon", "Stainless steel cutlery")),
    ("u7s4p10", CARD("plane", "An aircraft frame")), ("u7s4a1", CARD("bike", "A bicycle frame")),
    ("u7s4p21", BARS(["pure aluminium", "aluminium alloy"], [90, 470], 500, 100, "Strength (MPa)")),
    ("u7s4a2", {"kind": "pie", "labels": ["silver 92.5%", "copper 7.5%"], "values": [92.5, 7.5]}),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

TESTER = {"kind": "circuit", "top": ["cell"], "right": ["lamp"], "bottom": ["gap"], "left": []}
for ids, f in [   # Unit Tests A and B
    ("s7u07v3Aq01", CARD("hammer", "Hammering a metal into a thin sheet")), ("s7u07v3Aq02", CARD("plug", "Copper drawn out into wires")),
    ("s7u07v3Aq04", HZ("flammable")), ("s7u07v3Aq05", CARD("ring", "Gold jewellery, centuries old")),
    ("s7u07v3Aq07", CARD("", "Carbon brushes in an electric motor")), ("s7u07v3Aq08", ALLOY),
    ("s7u07v3Aq15 s7u07v3Aq16 s7u07v3Aq17", CARDS(("nail", "iron nail"), ("coin", "copper coin"), ("hands", "fingernail"))),
    ("s7u07v3Aq18 s7u07v3Aq19 s7u07v3Aq20 s7u07v3Bq24", TESTER),
    ("s7u07v3Aq22", CARD("", "A kitchen sink")), ("s7u07v3Aq23", HZ("corrosive")), ("s7u07v3Aq24", UTENSIL), ("s7u07v3Aq25", CARD("plug", "Electrical wires")),
    ("s7u07v3Bq03", {"kind": "cuboid", "l": 5, "w": 3, "h": 2, "unit": "cm", "mass": "?"}), ("s7u07v3Bq04", RUST0), ("s7u07v3Bq05", HZ("toxic")),
    ("s7u07v3Bq06", TEMPS(-39, 357, 20, -100, 400)), ("s7u07v3Bq07", CARD("", "A diamond")),
    ("s7u07v3Bq08", CARD("flame", "Tin melted into copper")),
    ("s7u07v3Bq15 s7u07v3Bq16 s7u07v3Bq17", CARD("pan", "Pans with handles of different materials, each with a thermometer")),
    ("s7u07v3Bq18 s7u07v3Bq19 s7u07v3Bq20", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "dry air"}, {"icon": "beaker", "t": "boiled water + oil"}, {"icon": "beaker", "t": "salty water"}, {"icon": "beaker", "t": "tap water"}]}),
    ("s7u07v3Bq21", CARD("bike", "Racing bicycles")), ("s7u07v3Bq23", CARD("flask", "Sodium stored under oil")),
    ("s7u07v3Bq25", CARD("pylon", "Electricity cables on pylons")),
]:
    for i in ids.split(): FIGS[i] = f
FIGS["s7u07s1a1"] = {"kind": "scene", "h": 230, "art": [["@plug", 240, 98, 160]], "text": [["An electrical plug: brass pins, plastic case", 240, 206, 18]]}
FIGS["u7s1p06"] = {"kind": "scene", "h": 230, "art": [["@wire", 240, 98, 160]], "text": [["An electric wire covered in plastic", 240, 206, 18]]}
FIGS["s7u07s1a2"] = {"kind": "scene", "h": 190, "boxes": [[42, 26, 36, 46, "#9AA8B8", "#222222"], [408, 18, 24, 70, "#B0BEC5", "#222222"], [412, 88, 16, 36, "#D64545", "#222222"]], "lines": [[50, 72, 60, 122, "#222222", 5], [70, 72, 60, 122, "#222222", 5], [49, 80, 70, 88, "#222222", 4], [52, 94, 68, 101, "#222222", 4], [411, 34, 429, 28, "#5B6478", 3], [411, 48, 429, 42, "#5B6478", 3], [411, 62, 429, 56, "#5B6478", 3], [411, 76, 429, 70, "#5B6478", 3]], "art": [["@phone", 180, 76, 100], ["@hammer", 300, 76, 100]], "text": [["drill tip", 60, 156, 16], ["phone screen", 180, 156, 16], ["hammer head", 300, 156, 16], ["nail file", 420, 156, 16]]}
FIGS["v2_s7u07_7_1_01"] = {"kind": "scene", "h": 190, "art": [["@thread", 80, 78, 92], ["@thread", 240, 78, 92], ["@thread", 400, 78, 92]], "text": [["thread 1", 80, 154, 17], ["thread 2", 240, 154, 17], ["thread 3", 400, 154, 17]]}
FIGS["u7s1a5"] = {"kind": "scene", "h": 230, "boxes": [[50, 76, 380, 112, "#BFE3F7"], [110, 50, 220, 52, "#A1744B", "#5B3A1E"]], "ovals": [[330, 76, 13, 25, "#5B3A1E"], [330, 76, 10, 22, "#E0BE91"], [330, 76, 5, 11, "#C49A6C"]], "lines": [[354, 180, 392, 180, "#5B6478", 5], [354, 173, 354, 186, "#5B6478", 5]], "text": [["a large log", 212, 34, 18], ["a small steel nail", 240, 212, 18]]}
FIGS["u7s1p11"] = {"kind": "scene", "h": 190, "boxes": [[290, 34, 20, 90, "#D6ECFF", "#5B6478"]], "art": [["@wire", 60, 78, 96], ["@pencil", 180, 78, 96], ["@chalk", 420, 78, 96]], "text": [["metal wire", 60, 156, 17], ["pencil", 180, 156, 17], ["glass rod", 300, 156, 17], ["chalk", 420, 156, 17]]}
FIGS["u7s2p18"] = {"kind": "scene", "h": 230, "art": [["@jar", 240, 98, 160]], "text": [["Sodium is stored under oil", 240, 206, 18]]}
FIGS["u7s2p10"] = CARD("bulb", "A lamp filled with an inert gas")
FIGS["u7s2p17"] = {"kind": "sciMatter", "boxes": [{"t": "oxygen gas, O₂", "kind": "mol", "a": "#D64545"}]}
FIGS["u7s2a3"] = CARDS(("flame", "does not burn"), ("flask", "does not react with acids"), ("leaf", "non-toxic"))
FIGS["s7u07s2a1"] = CARD("ring", "A gold wedding ring")
FIGS["s7u07s3a3"] = CARDS(("ring", "diamond in a ring"), ("pencil", "graphite in a pencil"))
FIGS["u7s3p23"] = CARDS(("ring", "diamond in a ring"), ("pencil", "graphite in a pencil"))
FIGS["u7s3p04"] = {"kind": "scene", "h": 230, "art": [["@rock", 240, 98, 160]], "text": [["A lump of graphite", 240, 206, 18]]}
FIGS["u7s3p16"] = {"kind": "scene", "h": 230, "art": [["@wire", 240, 98, 160]], "text": [["Copper wire with a plastic coat", 240, 206, 18]]}
FIGS["u7s3p09"] = {"kind": "sciCards", "title": "Living things respire", "cards": [{"icon": "person", "t": "person"}, {"icon": "dog", "t": "dog"}, {"icon": "plant", "t": "plant"}]}
FIGS["u7s3p11"] = {"kind": "scene", "h": 230, "boxes": [[200, 16, 80, 50, "#9AA8B8", "#222222"], [222, 66, 36, 18, "#7A8796", "#222222"]], "lines": [[240, 84, 240, 128, "#5B6478", 16], [232, 94, 248, 88, "#C9D4E3", 3], [232, 106, 248, 100, "#C9D4E3", 3], [232, 118, 248, 112, "#C9D4E3", 3]], "art": [["@diamondblue", 240, 148, 52]], "text": [["A diamond on the tip of a drill", 240, 206, 18]]}
FIGS["s7u07v3Aq02"] = {"kind": "scene", "h": 200, "boxes": [[50, 54, 96, 60, "#C77B3B", "#6B3E1D"]], "lines": [[146, 84, 430, 84, "#C77B3B", 6]], "text": [["copper", 98, 140, 17], ["drawn out into long thin wires", 300, 120, 17]]}
FIGS["s7u07v3Aq07"] = {"kind": "scene", "h": 230, "boxes": [[150, 78, 36, 34, "#3A3A3A", "#222222"], [294, 78, 36, 34, "#3A3A3A", "#222222"]], "ovals": [[240, 95, 54, 54, "#222222"], [240, 95, 51, 51, "#E0A070"], [240, 95, 36, 36, "#222222"], [240, 95, 33, 33, "#C9D4E3"], [240, 95, 6, 6, "#222222"]], "lines": [[150, 95, 96, 95, "#D64545", 5], [330, 95, 384, 95, "#3B7DD8", 5]], "text": [["carbon brush", 108, 142, 16], ["carbon brush", 372, 142, 16], ["spinning part", 240, 176, 16], ["Carbon brushes in an electric motor", 240, 212, 18]]}
FIGS["s7u07v3Aq22"] = {"kind": "scene", "h": 230, "boxes": [[70, 86, 340, 16, "#C9A66B", "#5B3A1E"], [160, 92, 160, 72, "#D5DDE8", "#5B6478"], [172, 92, 136, 8, "#AEBBCB"]], "lines": [[240, 86, 240, 34, "#7A8796", 9], [240, 34, 280, 34, "#7A8796", 9], [280, 34, 280, 52, "#7A8796", 9], [222, 66, 258, 66, "#7A8796", 7]], "text": [["A kitchen sink", 240, 206, 18]]}
FIGS["s7u07v3Aq25"] = {"kind": "scene", "h": 230, "art": [["@wire", 240, 98, 160]], "text": [["An electric cable", 240, 206, 18]]}
FIGS["s7u07v3Bq07"] = CARD("ring", "A diamond in a ring")
FIGS["s7u07v3Bq15"] = CARDS(("pan", "handle A"), ("pan", "handle B"), ("pan", "handle C"), ("thermo", "on each handle"))
FIGS["s7u07v3Bq16"] = CARDS(("pan", "handle A"), ("pan", "handle B"), ("pan", "handle C"), ("thermo", "on each handle"))
FIGS["s7u07v3Bq17"] = CARDS(("pan", "handle A"), ("pan", "handle B"), ("pan", "handle C"), ("thermo", "on each handle"))
FIGS["s7u07v3Bq18"] = {"kind": "scene", "h": 200, "boxes": [[37, 24, 46, 124, "#FFFFFF", "#222222"], [157, 24, 46, 124, "#FFFFFF", "#222222"], [160, 72, 40, 73, "#BFE3F7"], [160, 54, 40, 20, "#F2C94C"], [277, 24, 46, 124, "#FFFFFF", "#222222"], [280, 66, 40, 79, "#BFE3F7"], [397, 24, 46, 124, "#FFFFFF", "#222222"], [400, 66, 40, 79, "#BFE3F7"]], "lines": [[60, 88, 60, 138, "#7A8796", 6], [51, 88, 69, 88, "#7A8796", 5], [180, 88, 180, 138, "#7A8796", 6], [171, 88, 189, 88, "#7A8796", 5], [300, 88, 300, 138, "#7A8796", 6], [291, 88, 309, 88, "#7A8796", 5], [420, 88, 420, 138, "#7A8796", 6], [411, 88, 429, 88, "#7A8796", 5]], "text": [["dry air", 60, 170, 16], ["boiled water", 180, 170, 16], ["+ oil layer", 180, 188, 14], ["salty water", 300, 170, 16], ["tap water", 420, 170, 16]]}
FIGS["s7u07v3Bq19"] = {"kind": "scene", "h": 200, "boxes": [[37, 24, 46, 124, "#FFFFFF", "#222222"], [157, 24, 46, 124, "#FFFFFF", "#222222"], [160, 72, 40, 73, "#BFE3F7"], [160, 54, 40, 20, "#F2C94C"], [277, 24, 46, 124, "#FFFFFF", "#222222"], [280, 66, 40, 79, "#BFE3F7"], [397, 24, 46, 124, "#FFFFFF", "#222222"], [400, 66, 40, 79, "#BFE3F7"]], "lines": [[60, 88, 60, 138, "#7A8796", 6], [51, 88, 69, 88, "#7A8796", 5], [180, 88, 180, 138, "#7A8796", 6], [171, 88, 189, 88, "#7A8796", 5], [300, 88, 300, 138, "#7A8796", 6], [291, 88, 309, 88, "#7A8796", 5], [420, 88, 420, 138, "#7A8796", 6], [411, 88, 429, 88, "#7A8796", 5]], "text": [["dry air", 60, 170, 16], ["boiled water", 180, 170, 16], ["+ oil layer", 180, 188, 14], ["salty water", 300, 170, 16], ["tap water", 420, 170, 16]]}
FIGS["s7u07v3Bq20"] = {"kind": "scene", "h": 200, "boxes": [[37, 24, 46, 124, "#FFFFFF", "#222222"], [157, 24, 46, 124, "#FFFFFF", "#222222"], [160, 72, 40, 73, "#BFE3F7"], [160, 54, 40, 20, "#F2C94C"], [277, 24, 46, 124, "#FFFFFF", "#222222"], [280, 66, 40, 79, "#BFE3F7"], [397, 24, 46, 124, "#FFFFFF", "#222222"], [400, 66, 40, 79, "#BFE3F7"]], "lines": [[60, 88, 60, 138, "#7A8796", 6], [51, 88, 69, 88, "#7A8796", 5], [180, 88, 180, 138, "#7A8796", 6], [171, 88, 189, 88, "#7A8796", 5], [300, 88, 300, 138, "#7A8796", 6], [291, 88, 309, 88, "#7A8796", 5], [420, 88, 420, 138, "#7A8796", 6], [411, 88, 429, 88, "#7A8796", 5]], "text": [["dry air", 60, 170, 16], ["boiled water", 180, 170, 16], ["+ oil layer", 180, 188, 14], ["salty water", 300, 170, 16], ["tap water", 420, 170, 16]]}
FIGS["s7u07v3Bq23"] = {"kind": "scene", "h": 230, "art": [["@jar", 240, 98, 160]], "text": [["Sodium stored under oil", 240, 206, 18]]}
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u7s2p07", {"kind": "sciCards", "cards": [{"icon": "battery", "t": "an old battery"}]}),
    ("u7s4r1 u7s4r8 s7u07s4a1 v2_s7u07_7_4_04 u7s4p06 u7s4p16 s7u07s4a3 u7s4p05 u7s4p09 u7s4p23 u7s4a3 s7u07v3Aq21 s7u07v3Bq14 s7u07v3Bq22", {"kind": "row", "h": 212, "items": [{"kind": "sciAlloy", "vb": "0 6 480 212"}]}),
    ("u7s3p12", {"kind": "scene", "h": 230, "boxes": [[80, 66, 96, 96, "#F6D84A"], [300, 66, 96, 96, "#9AA6B8"]], "lines": [[80, 66, 176, 66, "#0B2545", 3], [176, 66, 176, 162, "#0B2545", 3], [176, 162, 80, 162, "#0B2545", 3], [80, 162, 80, 66, "#0B2545", 3], [80, 66, 116, 30, "#0B2545", 3], [116, 30, 212, 30, "#0B2545", 3], [212, 30, 176, 66, "#0B2545", 3], [212, 30, 212, 126, "#0B2545", 3], [212, 126, 176, 162, "#0B2545", 3], [300, 66, 396, 66, "#0B2545", 3], [396, 66, 396, 162, "#0B2545", 3], [396, 162, 300, 162, "#0B2545", 3], [300, 162, 300, 66, "#0B2545", 3], [300, 66, 336, 30, "#0B2545", 3], [336, 30, 432, 30, "#0B2545", 3], [432, 30, 396, 66, "#0B2545", 3], [432, 30, 432, 126, "#0B2545", 3], [432, 126, 396, 162, "#0B2545", 3]], "text": [["1 cm³ of sulfur", 146, 200, 17], ["1 cm³ of iron", 366, 200, 17]]}),
]:
    for i in ids.split(): FIGS[i] = f
