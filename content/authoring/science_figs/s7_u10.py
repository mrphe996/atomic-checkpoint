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
    ("u10s1p10", {"kind": "spring", "ext": 2}), ("u10s1p13", {"kind": "barmagnet"}),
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
