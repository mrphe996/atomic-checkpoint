# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 9 Pressure and particles – question pictures (Dec 2026): weights and areas as the question gives them,
a bottle with holes A–C (no jets drawn), tanks, a depth scale with divers and a dam (sciDepth), particle boxes for 'explain'
questions, and everyday objects (tyres, balls, aerosol cans, skis). Not drawn where the picture would pick the answer."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import ONE
from science_figs.s8_u01 import ART, SCENE
from science_figs.s8_u07 import OVEN

def LOAD(obj, w, area=None, shape="box"):
    f = {"kind": "sciForce", "obj": obj, "shape": shape, "ground": True, "forces": [{"dir": "down", "t": f"weight {w} N", "n": 3}]}
    if area: f["note"] = f"area in contact: {area} m²"
    return f
def SEA(*marks, max=40, step=None):
    f = {"kind": "sciDepth", "max": max, "marks": [{"d": d, "t": t} for d, t in marks]}
    if step: f["step"] = step
    return f
BOTTLE = {"kind": "sciDepth", "mode": "bottle"}
DAM = {"kind": "sciDepth", "dam": True}
LG = {"kind": "particles", "boxes": [{"state": "liquid", "label": "liquid"}, {"state": "gas", "label": "gas"}]}
SLG = {"kind": "particles", "boxes": [{"state": "solid", "label": "solid"}, {"state": "liquid", "label": "liquid"}, {"state": "gas", "label": "gas"}]}
W0 = {"kind": "sciForce", "obj": "box", "shape": "box", "ground": True, "forces": [{"dir": "down", "t": "weight", "n": 3}]}
SNOW = ART("snow", "deep snow")
GLASS = lambda words, dye: SCENE([], [[words, 240, 206, 18]], 226, boxes=[[176, 56, 128, 118, "#DDF0FF"]], ovals=[dye], lines=[[176, 28, 176, 174, "#222", 4], [176, 174, 304, 174, "#222", 4], [304, 174, 304, 28, "#222", 4]])
GAUGE = SCENE([], [["a sealed metal flask of air with a", 240, 212, 18], ["pressure gauge, in warm water", 240, 234, 18]], 248, boxes=[[110, 118, 260, 66, "#BFE3F7", "#222"], [190, 72, 100, 104, "#AEB8C4", "#222"], [228, 48, 24, 26, "#AEB8C4", "#222"]],
              ovals=[[240, 30, 24, 24, "#222"], [240, 30, 20, 20, "#fff"]], lines=[[240, 30, 252, 18, "#E5484D", 4]])
SPRAY = SCENE([], [["spraying perfume", 240, 206, 18]], 226, boxes=[[220, 88, 70, 86, "#F3B6D6", "#222"], [242, 62, 26, 26, "#D9DEE4", "#222"]],
              ovals=[[x, y, 4, 4, "#8E24AA"] for x, y in ((226, 74), (206, 64), (206, 84), (184, 54), (184, 74), (184, 94), (160, 44), (160, 64), (160, 84), (160, 104))])
TYRE, BALL = CARD("bike", "A bicycle tyre"), CARD("football", "A pumped-up ball")
CAN = SCENE([], [["a sealed aerosol can", 240, 206, 18]], 226, boxes=[[204, 66, 72, 112, "#E5484D", "#222"], [214, 48, 52, 18, "#D9DEE4", "#222"], [230, 28, 20, 20, "#fff", "#222"], [204, 100, 72, 34, "#FFF1B8"]])
FROZEN = SCENE([["@girl", 240, 84, 112]], [["standing on a frozen lake", 240, 214, 18]], 234, boxes=[[60, 138, 360, 22, "#CFEFFF", "#222"], [60, 160, 360, 28, "#7CC0F0", "#222"]])
PANE = lambda x, y: [x, y, 28, 22, "#BFE6FF", "#222"]
TANK = SCENE([], [["a water tank on the roof", 240, 214, 18]], 236, lines=[[160, 106, 320, 106, "#222", 2], [160, 146, 320, 146, "#222", 2]],   # a house of three floors, the tank on top
             boxes=[[160, 62, 160, 126, "#FFF4D6", "#222"], [204, 20, 72, 42, "#7CC0F0", "#222"], PANE(182, 76), PANE(226, 76), PANE(270, 76), PANE(182, 118), PANE(226, 118), PANE(270, 118), PANE(182, 158), [228, 154, 26, 34, "#8B5A2B", "#222"], PANE(270, 158)])
ROD = SCENE([], [["a metal rod", 240, 44, 18], ["1000 mm", 240, 142, 18]], 166, boxes=[[70, 62, 340, 24, "#9AA8B8", "#222"]], lines=[[70, 112, 410, 112, "#222", 2], [70, 104, 70, 120, "#222", 2], [410, 104, 410, 120, "#222", 2]])
HOTCOLD = CARDS(("ice", "cold water"), ("thermo", "hot water"))
FIGS = {}
for ids, f in [
    # 9.1 Pressure between solids
    ("s8u09v1k1q", LOAD("crate", 600)), ("s8u09v1k2q s8u09s1p11 s8u09v3Aq09 s8u09v3Aq10 s8u09v3Aq11", LOAD("box", 600)), ("s8u09s1r01", LOAD("rock", 5000, "0.5")),
    ("s8u09s1f2", LOAD("crate", 1500, "0.5")), ("s8u09s1f4", LOAD("box", 200)), ("s8u09s1p16", LOAD("block", 50, "0.01")), ("s8u09r11", LOAD("box", 900, "3")),
    ("s8u09s1a02", LOAD("load", 1200)), ("s8u09s1r07 v2_s8u09_9_1_01 s8u09s1p08 s8u09v3Bq02", SNOW), ("s8u09s1p04", TYRE),
    ("s8u09s1p12 s8u09s1a3 s8u09v3Aq21", ONE("camel", "a camel")), ("s8u09s1p22", CARD("shoe", "600 N on one foot of 0.015 m²")), ("s8u09s1a03", FROZEN),
    ("s8u09s1h01", ART("boots", "boots", 150)), ("s8u09s1p09", CARD("mountain", "A 700 N skier on 1.4 m² of skis")),
    # 9.2 Pressure in liquids
    ("s8u09s2r01 s8u09v2k2q v2_s8u09_9_2_02 s8u09s2p06", BOTTLE), ("s8u09s2a04", {"kind": "sciDepth", "mode": "tanks"}),
    ("s8u09v2k1q", {"kind": "sciDepth", "mode": "tanks", "ha": 160, "hb": 80, "da": "2 m", "db": "1 m"}),
    ("s8u09s2r06", SEA((5, "start"), (15, "end"), max=20, step=5)), ("s8u09s2r07", SEA((10, "diver"), max=20, step=5)), ("s8u09s2a02 s8u09s2p05", SEA((15, "diver"))), ("s8u09v3Aq24", SEA((300, "submarine"), max=400, step=100)),
    ("s8u09s2f3", SEA((25, "diver"))), ("s8u09s2a2", SEA((20, "diver"))), ("s8u09s2p04", SEA((40, "diver"), max=50, step=10)), ("s8u09s2p09", SEA((1, "1 m"), (2, "2 m"), max=4, step=1)),
    ("s8u09s2p10", SEA((100, "fish"), max=120, step=20)), ("s8u09s2p13 s8u09s2a03", SEA((1000, "deep-sea fish"), max=1200, step=400)), ("s8u09s2a01", SEA((25, "diver"))),
    ("s8u09s2p14", SEA((3, "3 m"), max=4, step=1)), ("s8u09s2a05", SEA((10, "10 m"), max=20, step=5)), ("s8u09v3Bq03", SEA((2, "2 m"), (10, "10 m"), max=12, step=2)),
    ("s8u09s2r03", SEA(max=40, step=10)), ("s8u09s2r04", SEA(max=40, step=10)),
    ("s8u09s2r08 s8u09s2a3 s8u09s2p21 s8u09r22 s8u09v3Aq03", DAM), ("s8u09s2a1 s8u09s2p12 s8u09v3Bq24", TANK),
    ("s8u09v3Bq25", CARD("plane", "A plane taking off")),
    # 9.3 Gas pressure
    ("s8u09v3k1q s8u09v3k5q s8u09s3r04 s8u09s3p05", BALL), ("s8u09v3k4q s8u09v3Aq22", CARD("mountain", "A sealed bottle carried down a mountain")),
    ("s8u09s3r03 s8u09s3a03 s8u09s3p14", TYRE), ("s8u09s3r05 s8u09s3p10", CARD("mountain", "Climbing a mountain")), ("s8u09s3r07 s8u09s3p15", {"kind": "lungmodel"}),
    ("s8u09s3f4", CARD("house", "A 2 m² window")), ("s8u09s3a1 s8u09s3a01 s8u09s3p11", CAN), ("s8u09s3a2 s8u09v3Bq09 s8u09v3Bq10 s8u09v3Bq11", CARD("car", "Car tyres")),
    ("s8u09s3a3", CARD("ice", "A balloon in the freezer")), ("s8u09s3a02", CARD("mountain", "A packet of crisps up a mountain")), ("s8u09r32", CARD("cup", "Drinking through a straw")),
    ("s8u09v3Aq19 s8u09v3Aq20", GAUGE), ("s8u09v3Bq19 s8u09v3Bq20", CARD("can", "A can: heat off first, then sealed")),
    # 9.4 Particle model
    ("s8u09s4a3", {"kind": "particles", "boxes": [{"state": "solid", "label": "solid"}, {"state": "gas", "label": "gas"}]}), ("s8u09s4r02 s8u09s4p22 s8u09r41 s8u09v3Aq06 s8u09v3Aq25 s8u09v4k2q", LG), ("s8u09s4r04", SLG),
    ("s8u09s4r05 s8u09s4p07 s8u09s4p08 s8u09s4p09 s8u09s4p10 s8u09s4r07 s8u09v3Aq23", CARD("ring", "A diamond")), ("s8u09s4a03", CARDS(("pencil", "graphite"), ("ring", "diamond"))),
    ("s8u09s4r08 s8u09s4a01 s8u09v4k4q", CARDS(("bottle", "a sealed glass bottle of water"), ("ice", "in a freezer"))), ("s8u09s4f5 s8u09s4a02", CARD("bridge", "A bridge")),
    ("s8u09s4p14", ART("railway", "railway tracks")), ("s8u09s4a2", ART("jar", "a glass jar with a metal lid", 150)), ("s8u09s4a1 s8u09v4k6q", CARD("car", "Car brakes")),
    ("s8u09v4k5q", CARD("factory", "A diamond factory")), ("s8u09s4p15", CARD("thermo", "A liquid thermometer")),
    # 9.5 Diffusion
    ("s8u09v5k1q s8u09s5a3 s8u09v3Bq22", HOTCOLD), ("s8u09v5k2q s8u09s5p08", GLASS("a drop of colour in water", [240, 108, 15, 13, "#8E24AA"])), ("s8u09s5h01", GLASS("a crystal of purple dye in water", [240, 166, 9, 7, "#8E24AA"])), ("s8u09v5k5q", {"kind": "sciAlveolus"}),
    ("s8u09s5r04", LG), ("s8u09s5r07", CARD("cup", "A tea bag in water")), ("s8u09s5a1", OVEN), ("s8u09s5p11 s8u09s5h02", CARD("pan", "Cooking in the kitchen")),
    ("s8u09s5a01 s8u09v3Aq15 s8u09v3Aq16 s8u09v3Aq17 s8u09v3Aq18", CARDS(("beaker", "water at different temperatures"), ("thermo", "a thermometer"))),
    ("s8u09s5a02", CARD("flame", "A gas cooker")), ("s8u09s5p01 v2_s8u09_9_5_05", SPRAY), ("s8u09v3Bq08", ONE("fish", "a fish")),
    # graphs the questions refer to (none was shown): pressure rises 100 kN/m² per 10 m; s5a03's points for s5a04
    ("s8u09v2k3q s8u09r21", {"kind": "linegraph", "x": {"min": 0, "max": 30, "step": 5, "label": "Depth (m)"}, "y": {"min": 0, "max": 300, "step": 50, "label": "Water pressure (kN/m²)"},
                              "series": [{"pts": [[0, 0], [10, 100], [20, 200], [30, 300]]}]}),
    ("s8u09s5a04", {"kind": "linegraph", "x": {"min": 0, "max": 80, "step": 20, "label": "Temperature (°C)"}, "y": {"min": 0, "max": 20, "step": 5, "label": "Time for colour to spread (min)"},
                    "series": [{"pts": [[20, 16], [40, 10], [60, 6], [80, 4]]}]}),
    ("s8u09s1p01 s8u09s1p02 s8u09s1p03 s8u09s1f1 s8u09s1r06 s8u09v1k7q", W0), ("s8u09s1a2", LOAD("brick", 30)), ("s8u09s1r02", CARD("bus", "A truck on soft ground")),
    ("s8u09s2r02 s8u09s2p01 s8u09s2p02 s8u09s2f2 s8u09s2f5 s8u09s2m1 s8u09s2p03", SEA(max=40, step=10)), ("s8u09v2k6q s8u09s2p22", SEA((7, "7 m"), max=10, step=2)),
    ("v2_s8u09_9_3_03", ART("balloon", "a sealed balloon", 150)), ("s8u09s3a04", CARD("map", "A weather map")),
    ("s8u09s4p13 s8u09v4k7q", SLG), ("s8u09s4m2 s8u09s4p16", dict(SLG, n=15)), ("v2_s8u09_9_4_04 s8u09v4k3q", LG), ("s8u09s4a04 s8u09s4r03", ROD),
    ("s8u09v5k6q", CARDS(("hands", "perfume in warm air"), ("beaker", "colouring in cold water"))), ("s8u09s5a2", CARD("beaker", "Dye in a jar of jelly")),
    ("s8u09s3r02 s8u09s3p01 s8u09s3p03 s8u09s3p13 s8u09s3f2 s8u09s3f5", {"kind": "particles", "boxes": [{"state": "gas", "label": "a gas in a sealed box"}]}),
    ("s8u09s5r02 s8u09s5r05 s8u09s5r06 s8u09s5f1 s8u09s5p06 s8u09s5p14", GLASS("a drop of colour in water", [240, 108, 15, 13, "#8E24AA"])),
]:
    for i in ids.split(): FIGS[i] = f
