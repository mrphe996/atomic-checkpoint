# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 10 Forces – question pictures (Dec 2026): force arrows (unknown force as '?'), force meters, orbits,
skydivers, planets and astronauts. A force's name is not written on the arrow when the question asks for it."""
from science_figs.s7_u01 import CARD, CARDS, BARS


def FD(obj, *forces, ground=False, shape=None, title=None):
    o = {"kind": "sciForce", "obj": obj, "forces": [{"dir": d, "t": t, "n": n} for d, t, n in forces]}
    if ground: o["ground"] = True
    if shape: o["shape"] = shape
    if title: o["title"] = title
    return o


NM = lambda v, mx=10: {"kind": "newtonmeter", "value": v, "max": mx}
ORB = lambda c="Earth", b="Moon", **k: dict({"kind": "sciOrbit", "centre": {"t": c, "r": 38, "c": "#F3BF69"} if c == "Sun" else {"t": c}, "body": {"t": b, "r": 14, "c": "#3A7BD5"} if b == "Earth" else {"t": b}}, **k)
CHUTE = lambda open_, up=None, down=None: dict({"kind": "sciChute", "open": open_}, **({"up": {"t": up[0], "n": up[1]}} if up else {}), **({"down": {"t": down[0], "n": down[1]}} if down else {}))
MOON = CARD("planet", "On the Moon")
PLANETS = BARS(["Moon", "Mars", "Earth", "Jupiter"], [1.6, 3.7, 9.8, 23.1], 25, 5, "Weight of 1 kg (N)")
BOOK = FD("book", ("down", "weight", 3), ("up", "?", 3), ground=True)
BOOK2 = FD("book", ("down", "?", 3), ("up", "?", 3), ground=True)
FALL = CARDS(("paper", "a flat sheet of paper"), ("paper", "a crumpled paper ball"))

FIGS = {}
for ids, f in [
    # 10.1 Forces around us
    ("u10s1r1 u10s1p11", CARDS(("hands", "pushing a door"), ("magnifier", "a magnet pulling a pin"), ("track", "a ball rolling to a stop"), ("planet", "an apple falling"))),
    ("u10s1r7 u10s1p09", NM(4)), ("u10s1a2", NM(4.5)), ("u10s1p14", NM(None, 50)),
    ("u10s1a3", FD("box", ("right", "push 40 N", 4), ("left", "friction 10 N", 1))),
    ("u10s1r8", FD("knot in the rope", ("left", "50 N", 3), ("right", "50 N", 3))),
    ("u10s1p02", FD("box", ("down", "weight", 3), ("up", "?", 3), ground=True)), ("u10s1p03", FD("rope", ("left", "pull", 3), ("right", "pull", 3))),
    ("v2_s7u10_10_1_01 u10s1a1", BOOK2),
    ("u10s1p07 u10s1p08", CARD("ship", "A windsurfer moving forwards")), ("u10s1p12", FD("sliding box", ("right", "moving →", 2), ground=True)),
    ("u10s1p10", {"kind": "scene", "h": 280, "boxes": [[150, 106, 180, 12, "#8A94A6"], [130, 206, 220, 14, "#C99A5B"]], "lines": [[240, 120, 280, 125, "#0B2545", 4], [280, 125, 200, 134, "#0B2545", 4], [200, 134, 280, 143, "#0B2545", 4], [280, 143, 200, 152, "#0B2545", 4], [200, 152, 280, 161, "#0B2545", 4], [280, 161, 200, 170, "#0B2545", 4], [200, 170, 280, 179, "#0B2545", 4], [280, 179, 200, 188, "#0B2545", 4], [200, 188, 280, 197, "#0B2545", 4], [280, 197, 240, 206, "#0B2545", 4]], "arrows": [[240, 24, 240, 98]], "text": [["push", 286, 60, 17], ["a squashed spring", 240, 254, 18]]}), ("u10s1p13", {"kind": "barmagnet"}),
    ("u10s1p15", CARD("track", "A football being stopped")), ("u10s1p17", CARD("bike", "Cycling into the wind")),
    ("u10s1p23", CARDS(("ruler", "carpet"), ("ruler", "wood"), ("ruler", "ice"), ("ruler", "sandpaper"))) if False else ("u10s1p23", None),
    ("u10s1a4", FD("box", ("right", "push 30 N", 4), ("left", "friction 12 N", 2), ground=True)),
    ("u10s1p05", CARDS(("question", "+ and +"), ("question", "+ and −"))) if False else ("u10s1p05", None),
    # 10.2 Gravity
    ("u10s2r4 u10s2p16", ORB("Earth", "Moon")), ("u10s2p11", ORB("Earth", "satellite")),
    ("u10s2r1 u10s2p09 u10s2r8 u10s2p15 u10s2p23", CARDS(("person", "you"), ("person", "a friend"))) if False else ("u10s2p15 u10s2p23", CARD("satellite", "Two spacecraft drifting apart")),
    ("u10s2r5", CARD("planet", "An astronaut far out in space")), ("u10s2p12 u10s2p13", MOON),
    ("v2_s7u10_10_2_02 u10s4a3 u10s4a5", CARDS(("hammer", "a hammer"), ("leaf", "a feather"))),
    ("u10s2p14", {"kind": "sciLife", "items": [{"a": "tree", "t": "an apple tree"}]}),
    ("u10s2a1", ORB("Sun", "Earth")), ("u10s2a2", CARD("satellite", "A rocket travelling from Earth to the Moon")), ("u10s2a3", PLANETS),
    # 10.3 Mass and weight
    ("u10s3r5 u10s3p04 u10s3p11 u10s3p14 u10s3p15 u10s3p23 u10s3a1 u10s3a3", MOON),
    ("u10s3r6", CARD("scales", "A 5 kg bag")), ("u10s3p06", CARD("scales", "A 20 kg object")), ("u10s3p18", NM(49, 100)), ("u10s3r8 v2_s7u10_10_3_03", CARD("scales", "A bag of flour: 2 kg")),
    ("u10s3p05", CARD("planet", "Deep space")), ("u10s3p12", CARD("car", "A 50 kg rover on the Moon")),
    ("u10s3a5", PLANETS), ("u10s3a2", CARD("satellite", "A space probe")), ("u10s3a4 s7u10s3h01", PLANETS),
    # 10.4 Air resistance
    ("u10s4r1", CHUTE(False, ("?", 2), ("weight", 4))), ("u10s4r2 u10s4p15", CHUTE(True)),
    ("u10s4r3 u10s4p13", FALL), ("u10s4p05", CHUTE(False)), ("u10s4p14", MOON),
    ("u10s4r4", CARDS(("leaf", "a feather"), ("", "a bowling ball"))), ("u10s4r7", CARD("satellite", "A spacecraft with its engine off")),
    ("u10s4r8 u10s4p12", CARD("car", "A car in a wind tunnel")), ("u10s4p03", CARD("bike", "A racing cyclist")),
    ("v2_s7u10_10_4_04 u10s4p23 u10s4a1", CHUTE(True)), ("u10s4p09", CARDS(("bike", "a cyclist sitting up"), ("bike", "a cyclist crouching"))),
    ("u10s4p10", CARD("leaf", "A feather falling")), ("u10s4p18", {"kind": "sciLife", "items": [{"a": "fish", "t": "a fish"}, {"a": "shark", "t": "a shark"}]}),
    ("s7u10s4h01", CHUTE(True)),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u10v3Aq02", {"kind": "barmagnet", "compass": True}), ("s7u10v3Aq05", ORB("Earth", "satellite", move=True)),
    ("s7u10v3Aq06", CARD("scales", "A bag of rice on a balance")), ("s7u10v3Aq07", CHUTE(True, ("?", 3), ("weight", 3))),
    ("s7u10v3Aq15 s7u10v3Aq16 s7u10v3Aq17 s7u10v3Aq18", CARDS(("question", "small cone"), ("question", "medium cone"), ("question", "large cone"))) if False else ("s7u10v3Aq15", None),
    ("s7u10v3Aq19 s7u10v3Aq20", FD("block", ("right", "force meter pull", 3), ground=True)),
    ("s7u10v3Aq21", MOON), ("s7u10v3Aq22", CARDS(("hammer", "a hammer"), ("leaf", "a feather"))), ("s7u10v3Aq23", ORB("Sun", "Earth")),
    ("s7u10v3Aq24", CARD("bike", "A racing cyclist")), ("s7u10v3Aq25", BOOK2),
    ("s7u10v3Bq02", FD("sliding box", ("right", "moving →", 2), ground=True)), ("s7u10v3Bq04", CARD("satellite", "Two objects moving apart")),
    ("s7u10v3Bq06", MOON), ("s7u10v3Bq07", CARD("planet", "Space")),
    ("s7u10v3Bq19", NM(None)), ("s7u10v3Bq20", NM(1.5, 5)),
    ("s7u10v3Bq21", FD("boat", ("down", "weight", 3), ("up", "?", 3))), ("s7u10v3Bq22", ORB("Earth", "space station")),
    ("s7u10v3Bq24", CARD("car", "A car in a wind tunnel")), ("s7u10v3Bq25", NM(None, 100)),
]:
    if f:
        for i in ids.split(): FIGS[i] = f
FIGS["u10s1p07"] = {"kind": "scene", "h": 230, "boxes": [[50, 150, 380, 30, "#9BD0F5"]], "ovals": [[244, 148, 96, 8, "#F2B84B"], [204, 74, 12, 12, "#F2C9A0"]], "lines": [[204, 86, 206, 118, "#3B7DD8", 13], [206, 118, 198, 142, "#222222", 6], [206, 118, 220, 142, "#222222", 6], [206, 92, 246, 96, "#F2C9A0", 6], [250, 144, 262, 20, "#5B3A1E", 5], [262, 22, 338, 104, "#E5484D", 5], [338, 104, 254, 122, "#E5484D", 5], [262, 44, 318, 98, "#F7B2B2", 8], [260, 64, 300, 102, "#F7B2B2", 8], [258, 84, 282, 106, "#F7B2B2", 8]], "arrows": [[70, 60, 150, 60, "#3B7DD8"]], "text": [["wind", 108, 44, 16], ["A windsurfer", 240, 206, 18]]}
FIGS["u10s1p15"] = CARD("football", "A football lying still")
FIGS["u10s2r5"] = {"kind": "scene", "h": 230, "art": [["@astronaut", 240, 98, 160]], "text": [["An astronaut far out in space", 240, 206, 18]]}
FIGS["u10s2p13"] = {"kind": "scene", "h": 210, "art": [["@globe", 120, 88, 92], ["@moonfull", 360, 88, 92]], "text": [["Earth: 9.8 N", 120, 164, 17], ["Moon: 1.6 N", 360, 164, 17], ["the weight of 1 kg", 240, 192, 15]]}
FIGS["u10s3a3"] = {"kind": "scene", "h": 230, "boxes": [[100, 8, 280, 172, "#1F2840"], [100, 146, 280, 34, "#B9BEC9"]], "ovals": [[150, 166, 22, 5, "#969DAB"], [318, 162, 28, 6, "#969DAB"], [230, 172, 14, 3, "#969DAB"]], "art": [["@astronaut", 240, 86, 120]], "text": [["An astronaut on the Moon", 240, 208, 18]]}
FIGS["u10s3p04"] = {"kind": "scene", "h": 230, "boxes": [[100, 8, 280, 172, "#1F2840"], [100, 146, 280, 34, "#B9BEC9"]], "ovals": [[150, 166, 22, 5, "#969DAB"], [318, 162, 28, 6, "#969DAB"], [230, 172, 14, 3, "#969DAB"]], "art": [["@astronaut", 240, 86, 120]], "text": [["On the Moon", 240, 208, 18]]}
FIGS["u10s3p11"] = {"kind": "scene", "h": 230, "art": [["@astronaut", 240, 98, 160]], "text": [["A 70 kg astronaut floats in space", 240, 206, 18]]}
FIGS["u10s3p23"] = {"kind": "scene", "h": 230, "boxes": [[100, 8, 280, 172, "#1F2840"], [100, 146, 280, 34, "#B9BEC9"]], "ovals": [[150, 166, 22, 5, "#969DAB"], [318, 162, 28, 6, "#969DAB"], [230, 172, 14, 3, "#969DAB"]], "art": [["@astronaut", 240, 86, 120]], "text": [["An astronaut on the Moon", 240, 208, 18]]}
FIGS["u10s3a1"] = {"kind": "scene", "h": 230, "art": [["@astronaut", 240, 98, 160]], "text": [["An astronaut in space", 240, 206, 18]]}
FIGS["u10s4p14"] = {"kind": "scene", "h": 230, "boxes": [[100, 8, 280, 172, "#1F2840"], [100, 146, 280, 34, "#B9BEC9"]], "ovals": [[150, 166, 22, 5, "#969DAB"], [318, 162, 28, 6, "#969DAB"], [230, 172, 14, 3, "#969DAB"]], "art": [["@astronaut", 240, 86, 120]], "text": [["On the Moon", 240, 208, 18]]}
FIGS["s7u10v3Bq06"] = CARD("scales", "Mass and weight")
FIGS["v2_s7u10_10_2_02"] = {"kind": "scene", "h": 190, "art": [["@hammer", 120, 78, 92], ["@feather", 360, 78, 92]], "text": [["a hammer", 120, 154, 17], ["a feather", 360, 154, 17]]}
FIGS["u10s4a3"] = {"kind": "scene", "h": 190, "art": [["@hammer", 120, 78, 92], ["@feather", 360, 78, 92]], "text": [["a hammer", 120, 154, 17], ["a feather", 360, 154, 17]]}
FIGS["u10s2p15"] = {"kind": "scene", "h": 210, "art": [["@satellite", 150, 78, 110], ["@satellite", 330, 78, 110]], "arrows": [[92, 146, 30, 146, "#E5484D"], [388, 146, 450, 146, "#E5484D"]], "text": [["Two spacecraft move further apart", 240, 190, 18]]}
FIGS["u10s2p23"] = {"kind": "scene", "h": 210, "art": [["@satellite", 150, 78, 110], ["@satellite", 330, 78, 110]], "arrows": [[92, 146, 30, 146, "#E5484D"], [388, 146, 450, 146, "#E5484D"]], "text": [["Two spacecraft move further apart", 240, 190, 18]]}
FIGS["u10s2a2"] = {"kind": "scene", "h": 210, "art": [["@globe", 80, 84, 110], ["@rocket", 240, 76, 96], ["@moonfull", 400, 84, 96]], "arrows": [[150, 146, 330, 146, "#E5484D"]], "text": [["Earth", 80, 166, 16], ["Moon", 400, 166, 16], ["A rocket travels from Earth to the Moon", 240, 196, 17]]}
FIGS["u10s3r5"] = {"kind": "scene", "h": 200, "art": [["@panbalance", 120, 78, 92], ["@forcemeter", 360, 78, 92]], "text": [["balance", 120, 154, 17], ["force meter", 360, 154, 17], ["the same bag of rice on Earth and on the Moon", 240, 184, 15]]}
FIGS["v2_s7u10_10_3_03"] = CARD("person", "'I weigh 40 kg'")
FIGS["u10s3p05"] = {"kind": "scene", "h": 230, "boxes": [[90, 8, 300, 170, "#1F2840"], [208, 74, 64, 44, "#C9A66B", "#FFFFFF"]], "ovals": [[118, 30, 2.4, 2.4, "#FFFFFF"], [150, 70, 2.4, 2.4, "#FFFFFF"], [182, 34, 2.4, 2.4, "#FFFFFF"], [120, 120, 2.4, 2.4, "#FFFFFF"], [160, 150, 2.4, 2.4, "#FFFFFF"], [300, 32, 2.4, 2.4, "#FFFFFF"], [340, 62, 2.4, 2.4, "#FFFFFF"], [356, 120, 2.4, 2.4, "#FFFFFF"], [320, 152, 2.4, 2.4, "#FFFFFF"], [250, 24, 2.4, 2.4, "#FFFFFF"], [280, 60, 2.4, 2.4, "#FFFFFF"], [200, 158, 2.4, 2.4, "#FFFFFF"], [370, 30, 2.4, 2.4, "#FFFFFF"], [110, 90, 2.4, 2.4, "#FFFFFF"]], "text": [["10 kg", 240, 97, 17], ["Deep space", 240, 206, 18]]}
FIGS["u10s3p12"] = {"kind": "scene", "h": 230, "boxes": [[100, 8, 280, 172, "#1F2840"], [100, 146, 280, 34, "#B9BEC9"], [196, 100, 88, 22, "#E7EBF2", "#6B7A90"], [204, 82, 52, 9, "#3B7DD8", "#B9BEC9"], [262, 58, 20, 12, "#E7EBF2", "#6B7A90"]], "ovals": [[150, 168, 22, 5, "#969DAB"], [330, 164, 26, 5, "#969DAB"], [210, 134, 13, 13, "#3A3F4B"], [210, 134, 5, 5, "#B9BEC9"], [240, 134, 13, 13, "#3A3F4B"], [240, 134, 5, 5, "#B9BEC9"], [270, 134, 13, 13, "#3A3F4B"], [270, 134, 5, 5, "#B9BEC9"]], "lines": [[272, 98, 272, 72, "#E7EBF2", 4], [230, 98, 230, 92, "#E7EBF2", 4]], "text": [["A 50 kg rover on the Moon", 240, 208, 18]]}
FIGS["u10s3a2"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["A space probe", 240, 206, 18]]}
FIGS["u10s4r3"] = {"kind": "vfig", "f": "sc7/7a51ec1af928"}
FIGS["u10s4r4"] = {"kind": "scene", "h": 190, "art": [["@feather", 120, 78, 92]], "text": [["a feather", 120, 154, 17], ["a bowling ball", 360, 154, 17]], "ovals": [[360, 78, 41, 41, "#1B1D3A"], [360, 78, 38, 38, "#3B4390"], [348, 62, 5, 5, "#14162E"], [363, 57, 5, 5, "#14162E"], [360, 72, 5, 5, "#14162E"]]}
FIGS["u10s4r7"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["A spacecraft with its engine off", 240, 206, 18]]}
FIGS["s7u10v3Bq04"] = {"kind": "scene", "h": 190, "ovals": [[165, 78, 36, 36, "#222222"], [165, 78, 33, 33, "#8A94A6"], [322, 78, 27, 27, "#222222"], [322, 78, 24, 24, "#C77B3B"]], "arrows": [[116, 78, 48, 78, "#3B7DD8"], [362, 78, 434, 78, "#3B7DD8"]], "text": [["Two objects move further apart", 240, 160, 18]]}
FIGS["u10s3r6"] = CARD("scales", "A 12 kg box of books")
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s7u10v3Aq02", {"kind": "scene", "h": 230, "art": [["@compass", 240, 96, 150]], "text": [["a compass", 240, 202, 18]]}),
    ("u10s2p14", {"kind": "scene", "h": 230, "art": [["@tree", 240, 96, 150]], "text": [["an apple tree", 240, 202, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s7u10s4h01", {"kind": "scene", "h": 262, "boxes": [[60, 8, 360, 210, "#1F2840"]], "ovals": [[100, 40, 2, 2, "#FFF6C8"], [140, 110, 2, 2, "#FFF6C8"], [372, 170, 2, 2, "#FFF6C8"], [396, 44, 2, 2, "#FFF6C8"], [116, 186, 2, 2, "#FFF6C8"], [240, 128, 58, 84, "#CBD3DE"], [240, 86, 14, 14, "#5B8DB8"], [240, 180, 92, 38, "#1F2840"], [240, 153, 82, 16, "#F08A4B"], [240, 147, 74, 11, "#FFD166"], [240, 138, 64, 10, "#6B4A35"]], "lines": [[164, 142, 146, 66, "#F08A4B", 5], [316, 142, 334, 66, "#F08A4B", 5], [178, 126, 168, 60, "#FFD166", 3], [302, 126, 312, 60, "#FFD166", 3]], "arrows": [[380, 60, 380, 140, "#FFFFFF"]], "text": [["a space capsule, before its parachutes open", 240, 240, 17]]}),
]:
    for i in ids.split(): FIGS[i] = f
