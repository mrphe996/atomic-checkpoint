# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 7 Properties of Materials – question pictures (Dec 2026).
Hardness is drawn as bars of the materials the question names; density as a labelled block; alloys as atom layers."""
from science_figs.s7_u01 import CARD, CARDS, BARS, HZ
from science_figs.s7_u06 import PT, TEMPS

ALLOY = {"kind": "sciAlloy"}
RUST = {"kind": "sciRust", "after": True}
RUST0 = {"kind": "sciRust"}
UTENSIL = CARDS(("flame", "a hot pan"), ("hands", "a handle you hold"))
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
    ("u7s1p08", CARDS(("cup", "plastic bowl: scratched"), ("cup", "metal bowl: not scratched"))),
    ("u7s1r5 s7u07s1a3 u7s1a1", UTENSIL), ("s7u07s1a1 u7s1p06", PLUG),
    ("u7s1r7 u7s1p13 u7s1a5", CARD("car2", "A steel ship floats; a steel nail sinks")),
    ("u7s1r8 u7s1p16", TEMPS(-210, -196, 20, -240, 40)),
    ("u7s1p14", BLOCK("27 g", 2.5, 2, 2)), ("u7s1p23", CARD("scales", "A stone: 52 g, volume 20 cm³")),
    ("u7s1a2", BLOCK("?", 2.5, 2, 1)), ("u7s1a4", CARDS(("beaker", "floats in water"), ("beaker", "sinks in oil"))),
    ("v2_s7u07_7_1_01", CARD("scales", "Weights hung on threads until each breaks")),
    ("u7s1p04", CARD("hands", "Aluminium rolled into foil")), ("u7s1p05", CARD("plug", "Copper wires in a cable")),
    ("u7s1p07", CARDS(("cup", "glass jug"), ("cup", "metal jug"))), ("u7s1p11", CARDS(("bolt", "metal wire"), ("cup", "glass rod"), ("ruler", "wooden stick"))),
    ("u7s1p12", BLOCK("?", 1, 1, 1)), ("u7s1a3", CARD("satellite", "Aircraft: early wood and fabric; modern alloys")),
    ("s7u07s1a2", CARD("hands", "A hammer head must take hard knocks")),
    # 7.2 Chemical properties
    ("s7u07s2a3 u7s2r8 u7s2p09 s7u07s2m2 u7s2a1 u7s2a2", RUST),
    ("u7s2r5 s7u07s2a1", CARD("magnifier", "A gold ring stays shiny for centuries")),
    ("u7s2r7 u7s2p18 s7u07s2f2", CARD("flask", "A small piece of sodium dropped into water")),
    ("u7s2p02", HZ("flammable")), ("u7s2p07", HZ("corrosive")), ("u7s2p06", HZ("toxic")), ("u7s2a5", HZ("corrosive", "toxic")),
    ("u7s2p03 u7s2p11 u7s2p17", CARD("flame", "Wood burning")),
    ("u7s2p08", CARD("wheat", "Crops sprayed with pesticide")),
    ("u7s2p10 s7u07s2f5", CARD("bolt", "A lamp filled with an unreactive gas")),
    ("u7s2a4", {"kind": "phchart", "marks": [{"ph": 2, "label": "pH 2"}, {"ph": 4, "label": "pH 4"}]}),
    ("u7s2a3", CARD("flask", "A tank for storing chemicals")),
    # 7.3 Metals and non-metals
    ("u7s3r2 s7u07s3f1 u7s3a4", PT()), ("s7u07s3m1 u7s3p10", PT()),
    ("u7s3r4 u7s3p04", CARD("ruler", "A pencil 'lead' is graphite")),
    ("u7s3r3 u7s3p11", CARD("magnifier", "A diamond on the tip of a drill")),
    ("u7s3r5 s7u07s3a3 u7s3p23", CARDS(("magnifier", "diamond"), ("ruler", "graphite in a pencil"))),
    ("u7s3p07", CARD("flame", "A saucepan on a cooker")), ("u7s3p16", CARD("plug", "Copper wire with a plastic coat")),
    ("u7s3p17", CARD("phone", "Computer chips are made of silicon")), ("u7s3p09", CARD("leaf", "Living things respiring")),
    ("u7s3p12", {"kind": "row", "items": [BLOCK("", 1, 1, 1), BLOCK("", 1, 1, 1)], "caps": ["1 cm³ of sulfur", "1 cm³ of iron"]}),
    ("u7s3a2", BLOCK("0.97 g", 1, 1, 1)),
    # 7.4 Alloys
    ("u7s4r1 u7s4r2 u7s4r8 s7u07s4a2 s7u07s4a3 u7s4p05 u7s4p06 u7s4p09 u7s4p16 u7s4a4 s7u07s4a1 u7s4a3 u7s4p23 v2_s7u07_7_4_04 u7s4p14", ALLOY),
    ("u7s4r5 u7s4p18", CARD("person", "A hip implant made of titanium alloy")),
    ("u7s4p12", CARD("cup", "Stainless steel cutlery")),
    ("u7s4p10", CARD("satellite", "An aircraft frame")), ("u7s4a1", CARD("car", "A bicycle frame")),
    ("u7s4p21", BARS(["pure aluminium", "aluminium alloy"], [90, 470], 500, 100, "Strength (MPa)")),
    ("u7s4a2", {"kind": "pie", "labels": ["silver 92.5%", "copper 7.5%"], "values": [92.5, 7.5]}),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

TESTER = {"kind": "circuit", "top": ["cell"], "right": ["lamp"], "bottom": ["gap"], "left": []}
for ids, f in [   # Unit Tests A and B
    ("s7u07v3Aq01", CARD("hands", "Hammering a metal into a thin sheet")), ("s7u07v3Aq02", CARD("plug", "Copper drawn out into wires")),
    ("s7u07v3Aq04", HZ("flammable")), ("s7u07v3Aq05", CARD("magnifier", "Gold jewellery, centuries old")),
    ("s7u07v3Aq07", CARD("bolt", "Carbon brushes in an electric motor")), ("s7u07v3Aq08 s7u07v3Aq21 s7u07v3Bq14 s7u07v3Bq22", ALLOY),
    ("s7u07v3Aq15 s7u07v3Aq16 s7u07v3Aq17", CARDS(("ruler", "iron nail"), ("scales", "copper coin"), ("hands", "fingernail"))),
    ("s7u07v3Aq18 s7u07v3Aq19 s7u07v3Aq20 s7u07v3Bq24", TESTER),
    ("s7u07v3Aq22", CARD("cup", "A kitchen sink")), ("s7u07v3Aq23", HZ("corrosive")), ("s7u07v3Aq24", UTENSIL), ("s7u07v3Aq25", CARD("plug", "Electrical wires")),
    ("s7u07v3Bq03", BLOCK("?", 1, 1, 1)), ("s7u07v3Bq04", RUST0), ("s7u07v3Bq05", HZ("toxic")),
    ("s7u07v3Bq06", TEMPS(-39, 357, 20, -100, 400)), ("s7u07v3Bq07", CARD("magnifier", "A diamond")),
    ("s7u07v3Bq08", CARD("flame", "Tin melted into copper")),
    ("s7u07v3Bq15 s7u07v3Bq16 s7u07v3Bq17", CARD("flame", "Pans with handles of different materials, each with a thermometer")),
    ("s7u07v3Bq18 s7u07v3Bq19 s7u07v3Bq20", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "dry air"}, {"icon": "beaker", "t": "boiled water + oil"}, {"icon": "beaker", "t": "salty water"}, {"icon": "beaker", "t": "tap water"}]}),
    ("s7u07v3Bq21", CARD("car", "Racing bicycles")), ("s7u07v3Bq23", CARD("flask", "Sodium stored under oil")),
    ("s7u07v3Bq25", CARD("bolt", "Electricity cables on pylons")),
]:
    for i in ids.split(): FIGS[i] = f
