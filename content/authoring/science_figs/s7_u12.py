# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 12 Electricity – question pictures (Dec 2026): circuit diagrams with standard symbols (an unknown
ammeter reading is left blank), the conductivity tester, materials. Symbols are not named when the question asks what they are."""
from science_figs.s7_u01 import CARD, CARDS, BARS


def CIRC(top, right=(), bottom=(), left=()):
    return {"kind": "circuit", "top": list(top), "right": list(right), "bottom": list(bottom), "left": list(left)}


A = lambda l: {"k": "ammeter", "l": l}
TESTER = CIRC(["cell"], ["lamp"], ["gap"])
ONE = CIRC(["cell"], ["lamp"], ["closed"])
OPENSW = CIRC(["cell"], ["lamp"], ["switch"])
TWO = CIRC(["cell"], ["lamp", "lamp"], ["closed"])
TWOCELL = CIRC(["cell", "cell"], ["lamp"], ["closed"])
AMM = CIRC(["cell", A("A1")], ["lamp"], [A("A2"), "closed"])
AMM3 = CIRC(["cell", A("A1")], ["lamp", A("A2")], ["lamp", A("A3")])
AMM4 = CIRC(["cell", A("A4")], [A("A3")], ["lamp", A("A2"), "lamp"], [A("A1")])
BELL = CIRC(["cell"], ["buzzer"], ["switch"])
MATS = CARDS(("plug", "copper wire"), ("", "plastic ruler"), ("pencil", "pencil lead"), ("", "rubber band"))
SYMS = {"kind": "symbols", "parts": ["cell", "battery", "lamp", "switch", "buzzer", "ammeter"]}
ATOM = {"kind": "atom", "p": 3, "n": 4, "e": [2, 1]}

FIGS = {}
for ids, f in [
    # 12.1 Conductors and insulators
    ("u12s1r1 u12s1p09 u12s1p14", MATS), ("u12s1r4 s7u12s1h01 u12s1r2 u12s1r3 u12s1p06", ATOM) if False else ("u12s1r4 s7u12s1h01", CARD("plug", "A copper wire")),
    ("u12s1r6", CARD("pylon", "Glass insulators on a pylon")), ("u12s1r7", CARD("pylon", "Long overhead cables")),
    ("u12s1r8 u12s1p16", CARD("plug", "A damaged cable")), ("u12s1p03", CARDS(("plug", "copper"), ("", "wood"), ("", "glass"), ("", "plastic"))),
    ("u12s1p04 v2_s7u12_12_1_01 u12s1p12", CARD("plug", "A plug and its cord")), ("u12s1p05 u12s1p23", CARD("hands", "An electrician at work")),
    ("u12s1p07 u12s1p17", TESTER), ("u12s1p08 u12s1a2", TESTER), ("u12s1p10", CARD("plug", "Wiring in a building")), ("u12s1p13", CARD("pencil", "Pencil lead (graphite)")),
    ("u12s1a1", CARD("plug", "An extension cable")), ("u12s1a3", {"kind": "sciLife", "items": [{"a": "bird", "t": "a bird on a power line"}]}),
    ("u12s1a4", {"kind": "pie", "labels": ["conductors: 12", "insulators"], "values": [12, 18]}),
    # 12.2 Electrical circuits
    ("u12s2r1", OPENSW), ("u12s2r2 u12s2p17", SYMS), ("u12s2r5", CIRC(["cell"], ["buzzer"], [])),
    ("u12s2r8", SYMS), ("u12s2p02 u12s2p18", OPENSW), ("v2_s7u12_12_2_02 u12s2p05 u12s2p07", TWO), ("u12s2p12", OPENSW),
    ("u12s2p11", ONE), ("u12s2p13", ONE), ("u12s2p14", BELL), ("u12s2p15", CARD("battery", "A torch with a new cell")), ("u12s2p22", CARD("battery", "A torch")),
    ("u12s2a1", ONE), ("u12s2a2", OPENSW), ("u12s2a3", BELL), ("u12s2a4", CARDS(("battery", "1.5 V"), ("battery", "1.5 V"), ("battery", "1.5 V"), ("battery", "1.5 V"))),
    # 12.3 Measuring current
    ("u12s3r3 v2_s7u12_12_3_03 u12s3p11", ONE), ("u12s3r5 u12s3r8 u12s3p07 u12s3p18 u12s3a2", AMM), ("u12s3r6 u12s3r7 u12s3p13 u12s3p08", ONE),
    ("u12s3p05", {"kind": "meter", "max": 1, "minor": 0.05, "major": 0.2, "unit": "A", "value": 0.35}),
    ("u12s3p15", ONE), ("u12s3p23", AMM4), ("u12s3a1", AMM), ("u12s3a3", {"kind": "meter", "max": 3, "minor": 0.1, "major": 1, "unit": "A", "value": 2}),
    ("u12s3p10", CARD("bulb", "A lamp")), ("u12s3a4", ONE),
    # 12.4 Changing the current
    ("u12s4r1 v2_s7u12_12_4_04 u12s4p05 u12s4r6", TWOCELL), ("u12s4r2 u12s4r5 u12s4p06", TWO), ("u12s4p22", CIRC(["cell", "cell"], ["lamp", "lamp"], ["closed"])),
    ("u12s4r8 u12s4p15 u12s4a5", CARD("satellite", "The International Space Station")), ("u12s4p03", TWO), ("u12s4p11", CARD("battery", "A dim torch")),
    ("u12s4p12", TWO), ("u12s4p13", CARDS(("battery", "1 cell, 3 lamps"), ("battery", "3 cells, 1 lamp"), ("battery", "2 cells, 2 lamps"))), ("u12s4p16", ONE),
    ("u12s4p17", CIRC(["cell", "cell", "cell"], ["lamp"], ["closed"])),
    ("u12s4a1", TWO), ("u12s4a2", {"kind": "linegraph", "x": {"min": 0, "max": 4, "step": 1, "label": "Number of cells"}, "y": {"min": 0, "max": 1.2, "step": 0.2, "label": "Current (A)"}, "series": [{"pts": [[0, 0], [1, 0.3], [2, 0.6], [3, 0.9], [4, 1.2]]}]}),
    ("u12s4a3", CIRC(["cell", "cell"], ["lamp", "lamp", "lamp"], ["closed"])), ("u12s4p07 u12s4p08 u12s4p10 u12s4a4", CARD("flex", "Muscles")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u12v3Aq02", CARD("plug", "A plug")), ("s7u12v3Aq03", CARD("battery", "A torch switched off")), ("s7u12v3Aq07", TWOCELL), ("s7u12v3Aq08", TWO),
    ("s7u12v3Aq12 s7u12v3Aq13 s7u12v3Aq14", AMM3), ("s7u12v3Aq19 s7u12v3Aq20", CIRC(["cell"], ["buzzer"], ["closed"])),
    ("s7u12v3Aq21", CARDS(("plug", "metal"), ("", "plastic"))), ("s7u12v3Aq22", CARD("battery", "A torch getting dimmer")), ("s7u12v3Aq23", CIRC(["cell"], ["buzzer"], ["closed"])),
    ("s7u12v3Aq24", CARD("hands", "An electrician at work")), ("s7u12v3Aq25", TWO),
    ("s7u12v3Bq01", MATS), ("s7u12v3Bq02", CARD("plug", "A metal wire")),
    ("s7u12v3Bq05", ONE), ("s7u12v3Bq07", TWO), ("s7u12v3Bq08", CARD("flex", "Muscles")),
    ("s7u12v3Bq19 s7u12v3Bq20", CIRC(["cell"], ["lamp"], [{"k": "wire", "l": "pencil line"}])), ("s7u12v3Bq21", CIRC(["cell"], ["lamp", "lamp", "lamp"], ["closed"])),
    ("s7u12v3Bq22", TWO), ("s7u12v3Bq23", CARD("plug", "An electrical cable")), ("s7u12v3Bq24", AMM), ("s7u12v3Bq25", CARD("satellite", "A space station")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f
FIGS["u12s1p16"] = CARDS(("hands", "wet hands"), ("bolt", "electricity"))
FIGS["u12s1p12"] = {"kind": "scene", "h": 230, "art": [["@plug", 240, 98, 160]], "text": [["A plug and its cord", 240, 206, 18]]}
FIGS["u12s1p14"] = {"kind": "scene", "h": 170, "art": [["@rubberband", 48, 74, 80], ["@ironnail", 240, 74, 80], ["@plasticbottle", 336, 74, 80]], "text": [["rubber", 48, 142, 16], ["copper", 144, 142, 16], ["iron", 240, 142, 16], ["plastic", 336, 142, 16], ["glass", 432, 142, 16]], "lines": [[100, 88, 122, 58, "#C77B3B", 7], [122, 58, 144, 88, "#C77B3B", 7], [144, 88, 166, 58, "#C77B3B", 7], [166, 58, 188, 88, "#C77B3B", 7]], "boxes": [[410, 40, 44, 66, "#E6F4FB", "#5B6478"]]}
FIGS["u12s1p23"] = {"kind": "scene", "h": 180, "art": [["@glove", 120, 74, 100], ["@boots", 360, 74, 100]], "text": [["rubber gloves", 120, 142, 16], ["rubber-soled shoes", 360, 142, 16]]}
FIGS["s7u12v3Aq24"] = {"kind": "scene", "h": 180, "art": [["@glove", 120, 74, 100], ["@builder", 360, 44, 78]], "text": [["rubber gloves", 120, 142, 16], ["rubber mat", 360, 142, 16]], "boxes": [[290, 86, 140, 16, "#3A3F4B", "#222222"]]}
FIGS["u12s1a1"] = {"kind": "scene", "h": 200, "lines": [[143, 104, 186, 140, "#222222", 5], [186, 140, 292, 140, "#222222", 5], [292, 140, 336, 98, "#222222", 5]], "art": [["@socket", 362, 72, 92], ["@plug", 118, 72, 92]], "text": [["An extension cable", 240, 180, 18]]}
FIGS["s7u12s1h01"] = {"kind": "scene", "h": 170, "art": [], "text": [["copper wire", 120, 142, 17], ["glass rod", 360, 142, 17]], "lines": [[76, 88, 98, 58, "#C77B3B", 7], [98, 58, 120, 88, "#C77B3B", 7], [120, 88, 142, 58, "#C77B3B", 7], [142, 58, 164, 88, "#C77B3B", 7]], "boxes": [[348, 28, 24, 92, "#D6ECFF", "#5B6478"]]}
FIGS["u12s2p22"] = {"kind": "scene", "h": 230, "art": [["@torch", 240, 98, 160]], "text": [["A torch", 240, 206, 18]]}
FIGS["u12s4r8"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["The International Space Station", 240, 206, 18]]}
FIGS["u12s4a5"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["The International Space Station", 240, 206, 18]]}
FIGS["u12s4p15"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["The International Space Station", 240, 206, 18]]}
FIGS["u12s4p08"] = {"kind": "scene", "h": 230, "art": [["@muscle", 240, 98, 160]], "text": [["Muscles", 240, 206, 18]]}
FIGS["u12s4p07"] = {"kind": "scene", "h": 230, "art": [["@muscle", 240, 98, 160]], "text": [["Muscles", 240, 206, 18]]}
FIGS["u12s4p10"] = {"kind": "scene", "h": 230, "art": [["@muscle", 240, 98, 160]], "text": [["Muscles", 240, 206, 18]]}
FIGS["u12s4a4"] = {"kind": "scene", "h": 230, "art": [["@muscle", 240, 98, 160]], "text": [["Muscles", 240, 206, 18]]}
FIGS["s7u12v3Aq02"] = {"kind": "scene", "h": 230, "art": [["@plug", 240, 98, 160]], "text": [["An electrical plug", 240, 206, 18]]}
FIGS["s7u12v3Aq22"] = {"kind": "scene", "h": 230, "art": [["@torch", 240, 98, 160]], "text": [["A torch getting dimmer", 240, 206, 18]]}
FIGS["s7u12v3Bq01"] = {"kind": "scene", "h": 190, "art": [["@pencil", 400, 74, 88]], "text": [["copper wire", 80, 142, 16], ["glass marble", 240, 142, 16], ["pencil lead", 400, 142, 16], ["(graphite)", 400, 159, 16]], "lines": [[36, 88, 58, 58, "#C77B3B", 7], [58, 58, 80, 88, "#C77B3B", 7], [80, 88, 102, 58, "#C77B3B", 7], [102, 58, 124, 88, "#C77B3B", 7]], "ovals": [[240, 74, 34, 34, "#5B6478"], [240, 74, 31, 31, "#BFE3F7"], [230, 62, 9, 6, "#FFFFFF"]]}
FIGS["s7u12v3Bq23"] = {"kind": "scene", "h": 230, "art": [["@wire", 240, 98, 160]], "text": [["An electrical cable", 240, 206, 18]]}
FIGS["s7u12v3Bq25"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["A space station", 240, 206, 18]]}
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u12s1a3", {"kind": "scene", "h": 220, "lines": [[0, 146, 480, 146, "#444444", 4]], "art": [["@bird", 240, 100, 100]], "text": [["a bird on one power line", 240, 190, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
