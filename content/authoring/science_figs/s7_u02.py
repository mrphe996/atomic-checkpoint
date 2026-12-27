# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 2 Measurements – question pictures (Dec 2026): the instrument with its scale, the object with its
measures, the before/after readings. The asked value is never drawn."""
from science_figs.s7_u01 import CARD, CARDS, BARS


def RECT(a, b, w=5, h=3.2):
    return {"kind": "shape", "pts": [[0, 0], [w, 0], [w, h], [0, h]], "s": [a, b, "", ""], "right": [0, 1, 2, 3]}


def SQ(a):
    return RECT(a, a, 4, 4)


def CYL(v, mx=50, minor=1, major=10, unit="cm³"):
    return {"kind": "cylinder", "min": 0, "max": mx, "minor": minor, "major": major, "value": v, "unit": unit}


def DISP(a, b, mx=50):
    return {"kind": "displacement", "before": a, "after": b, "max": mx}


def BOX(l, w, h):
    return {"kind": "solid", "solid": "cuboid", "labels": {"a": l, "b": w, "c": h}}


def TARE(g):
    return {"kind": "sciTare", "g": g}


def CLOCK(h, m):
    return {"kind": "clock", "h": h, "m": m}


TOOLS = CARDS(("ruler", "Ruler"), ("thermo", "Thermometer"), ("scales", "Balance"), ("clock", "Stopwatch"))
PARALLAX = {"kind": "sciParallax", "cm": 20, "obj": "pencil"}
TARGETS = {"kind": "sciTargets"}
MENISCUS = {"kind": "sciMeniscus", "v": 36}
LADDER_L = {"kind": "ctable", "rows": [["1 km", "1000 m"], ["1 m", "100 cm"], ["1 cm", "10 mm"]], "side": True}
CUBE_M = {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "right": [0, 1, 2, 3]}], "caps": ["1 m × 1 m = 100 cm × 100 cm"]}

FIGS = {
    # 2.1 Physical quantities
    "u2s1r1": CARDS(("plant", "The plant is green"), ("ruler", "The plant is 12 cm tall")),
    "u2s1r2": TOOLS, "u2s1p14": TOOLS, "u2s1p23": TOOLS,
    "u2s1r4": CARD("flex", "A cubit", "from the elbow to the tip of the middle finger"),
    "u2s1p01": CARDS(("plant", "a tall, green plant"), ("ruler", "a plant 12 cm tall")),
    "u2s1p02": CARDS(("plant", "a tall, green plant"), ("ruler", "a plant 12 cm tall")),
    "u2s1p11": CARD("plant", "A plant in a pot"),
    "u2s1p13": CARD("factory", "Measuring air pollution"),
    "u2s1p17": CARD("ruler", "'The pencil is long'"),
    "u2s1a1": CARD("clock", "Timing a race"),
    "u2s1a2": {"kind": "thermometer", "min": -20, "max": 40, "minor": 2, "major": 10, "value": 22},
    "u2s1a3": CARD("flex", "1 cubit ≈ 45 cm"),
    # 2.2 Measuring length
    "u2s2r1": LADDER_L, "u2s2r2": LADDER_L, "u2s2p03": LADDER_L, "u2s2p04": LADDER_L, "u2s2p06": LADDER_L,
    "u2s2r3": CARDS(("ruler", "Ruler"), ("ruler", "Tape measure"), ("ruler", "Trundle wheel")),
    "u2s2r4": PARALLAX, "v2_s7u02_2_2_02": {"kind": "sciParallax", "cm": 12.1, "obj": "pencil"},
        "u2s2r8": {"kind": "sciParallax", "cm": 9, "obj": "eraser"},
    "v2_s7u02_2_2_03": {"kind": "sciParallax", "cm": 14.3, "obj": "pencil"},
    "u2s2p13": BARS(["1st", "2nd", "3rd"], [12.4, 12.6, 12.5], 14, 2, "Length (cm)"),
    "u2s2p17": CARD("", "A paper clip", "measured as 26.8 cm"),
    "u2s2p21": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [3, 0], [3, 8.5], [0, 8.5]], "s": ["", "85 mm", "", ""]}], "caps": ["a stack of 50 coins"]},
    "u2s2a2": BARS(["1", "2", "3", "4"], [15.1, 15.2, 18.7, 15.0], 20, 5, "Length (cm)", "Measurement"),
    "u2s2a3": {"kind": "sciParallax", "cm": 10, "obj": "pin"},
    "u2s2a4": CARD("track", "A 400 m running track"),
    "u2s2a5": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [9, 0], [9, 3], [0, 3]], "s": ["9 mm", "", "", ""]}], "caps": ["20 turns of wire, side by side"]},
    # 2.3 Area
    "u2s3r1": RECT("12 cm", "7 cm"), "u2s3r3": CUBE_M, "u2s3r6": CUBE_M, "u2s3p04": CUBE_M, "u2s3p05": CUBE_M, "u2s3p14": CUBE_M,
    "u2s3r7": {"kind": "fracgrid", "c": 10, "r": 10},
    "u2s3r8": RECT("8 m", "6 m"),
    "u2s3p01": SQ("3 cm"), "u2s3p03": RECT("6 cm", "?"), "u2s3p08": RECT("20 cm", "5 cm", 8, 2),
    "v2_s7u02_2_3_04": {"kind": "row", "items": [RECT("6 cm", "4 cm"), RECT("9 cm", "1 cm", 6, 1)], "caps": ["perimeter 20 cm", "perimeter 20 cm"]},
    "u2s3p10": {"kind": "row", "items": [RECT("9 cm", "4 cm", 6, 2.7), SQ("6 cm")], "caps": ["A", "B"]},
    "u2s3p11": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": "area 49 cm²"},
    "u2s3p13": RECT("b", "h"),
    "u2s3p17": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 3], [0, 3]], "s": ["5 m", "3 m", "", ""], "right": [0, 1, 2, 3], "note": "a window 2 m × 1 m"},
    "u2s3p18": RECT("", "", 4, 5.6),
    "u2s3p21": {"kind": "sciLeafGrid"}, "u2s3p23": {"kind": "sciLeafGrid"}, "u2s3a3": {"kind": "sciLeafGrid"},
    "u2s3p22": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [3, 4], [3, 6], [0, 6]], "s": ["6 m", "4 m", "", "2 m", "3 m", ""], "right": [0, 1, 4, 5]},
    "u2s3a1": RECT("100 m", "64 m"), "u2s3a2": RECT("2 m", "1 m", 6, 3),
    # 2.4 Volume
        "u2s4r5": DISP(30, 42), "u2s4r6": DISP(30, 42), "u2s4r7": DISP(30, 42), "v2_s7u02_2_4_05": DISP(30, 42), "u2s4p12": DISP(30, 42), "u2s4p23": DISP(30, 42),
    "u2s4r8": BOX("10 cm", "5 cm", "4 cm"), "u2s4p09": BOX("3 cm", "3 cm", "3 cm"), "u2s4p13": BOX("50 cm", "20 cm", "30 cm"),
    "u2s4p06": DISP(20, 27, 40), "u2s4p15": DISP(42, 48, 60), "u2s4a2": DISP(120, 155, 200),
    "u2s4p11": CARD("jug", "250 mL cups and a 2 L jug"),
    "u2s4a3": CYL(36.5),
    "u2s4a1": CARD("", "A cork floats on water"),
    "u2s4a4": BOX("1 m", "1 m", "1 m"),
    # 2.5 Mass
    "u2s5r4": TARE(12.8), "u2s5r6": TARE(12.8), "u2s5p21": dict(TARE(12.8), beaker=64.5),
    "u2s5r8": CARD("scales", "Nothing on the balance", "the display shows 2.0 g"),
            "u2s5p11": {"kind": "row", "items": [{"kind": "flaskbalance", "reading": "50 g", "cotton": False, "fill": "#F7FBFF"}, {"kind": "flaskbalance", "reading": "175 g", "cotton": False, "fill": "#9BC5F2"}], "caps": ["empty", "with water"]},
    "u2s5p14": {"kind": "flaskbalance", "reading": "175 g", "cotton": False, "fill": "#9BC5F2"},
    "u2s5p18": {"kind": "flaskbalance", "reading": "?", "cotton": False, "fill": "#F7FBFF"},
    "u2s5p22": CARD("bottle", "A sealed bottle of water: 520 g", "then frozen solid"),
    "v2_s7u02_2_5_06": CARD("planet", "An astronaut on the Moon"), "u2s5a3": CARD("planet", "An astronaut on the Moon"),
    "u2s5a1": CARD("scales", "50 paper clips: 25 g"),
    "u2s5a2": CARD("seeds", "One grain of rice"),
    "u2s5p08": CARD("scales", "A pet cat on a balance"),
    # 2.6 Time
    "u2s6r5": CARDS(("sun", "Sundial"), ("clock", "Clock"), ("", "Hourglass")),
    "u2s6r6": CARD("clock", "Timing a falling ball"), "u2s6r8": CARD("clock", "Hand timing"),
    "u2s6p07": {"kind": "row", "items": [CLOCK(10, 15), CLOCK(10, 52)], "caps": ["start", "end"]},
    "u2s6p09": CARD("sun", "A sundial in the garden"),
    "u2s6p12": CARD("clock", "Stopwatch: 01:05.4"),
    "u2s6p13": CARD("clock", "Timing the same thing again"),
    "u2s6p15": CARD("track", "A 100 m race"),
    "u2s6p16": BARS(["1st", "2nd", "3rd"], [4.2, 4.4, 4.3], 5, 1, "Time (s)"),
    "v2_s7u02_2_6_07": CARD("clock", "Timing a swinging pendulum"), "u2s6p23": CARD("clock", "20 swings take 31 s"),
    "u2s6a1": CARD("clock", "Timing a swinging pendulum"), "u2s6a2": CARD("clock", "20 swings take 36 s"),
    "u2s6a3": CARD("track", "A 100 m world record"),
    "u2s6a4": CARD("car", "120 m in 8 s"),
    "u2s6a5": BARS(["1", "2", "3", "4"], [12, 14, 13, 25], 30, 5, "Distance the ruler fell (cm)", "Catch"),
}

FIGS.update({   # Unit Tests A and B
    "s7u02v3Aq01": CARD("leaf", "Observing a leaf"),
    "s7u02v3Aq03": CARD("", "A football pitch"),
    "s7u02v3Aq04": LADDER_L,
    "s7u02v3Aq06": BOX("10 cm", "10 cm", "10 cm") | {"note": "1 litre"},
    "s7u02v3Aq12": RECT("3 m", "2 m"), "s7u02v3Aq13": RECT("3 m", "2 m"),
    "s7u02v3Aq14": DISP(40, 55, 60),
    "s7u02v3Aq15": CARD("paper", "One sheet of paper", "too thin to measure with a ruler"),
    "s7u02v3Aq16": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [6, 0], [6, 1.2], [0, 1.2]], "s": ["", "1.2 cm", "", ""]}], "caps": ["a pile of 100 sheets"]},
    "s7u02v3Aq18": CARD("clock", "Timing a ball falling 2 m"), "s7u02v3Aq19": CARD("clock", "Timing a ball falling 2 m"),
    "s7u02v3Aq21": {"kind": "thermometer", "min": 0, "max": 50, "minor": 1, "major": 10, "value": 24},
    "s7u02v3Aq22": {"kind": "row", "items": [{"kind": "flaskbalance", "reading": "85 g", "cotton": False, "fill": "#F7FBFF"}, {"kind": "flaskbalance", "reading": "112 g", "cotton": False, "fill": "#F7FBFF", "solid": "#ECEFF1"}], "caps": ["empty", "with salt"]},
    "s7u02v3Aq23": DISP(30, 42),
    "s7u02v3Aq25": {"kind": "sciParallax", "cm": 10, "obj": "pin"},
    "s7u02v3Bq01": CARD("beaker", "Observing a liquid"),
    "s7u02v3Bq03": LADDER_L,
    "s7u02v3Bq06": CARD("scales", "A 2.5 kg bag of rice"),
    "s7u02v3Bq08": CARD("clock", "A film: 1.5 hours"),
    "s7u02v3Bq12": {"kind": "shape", "pts": [[0, 0], [4, 0], [0, 5]], "s": ["4 m", "", "5 m"], "right": [0]},
    "s7u02v3Bq15": CARD("car", "A small toy car", "too big for a measuring cylinder"),
    "s7u02v3Bq17": CARD("car", "Lowering the car into water"),
    "s7u02v3Bq18": CARD("ruler", "Catching a falling ruler"), "s7u02v3Bq19": CARD("ruler", "Catching a falling ruler"), "s7u02v3Bq20": CARD("ruler", "Catching a falling ruler"),
    "s7u02v3Bq21": {"kind": "sciChoose"},
    "s7u02v3Bq22": SQ("10 cm"),
    "s7u02v3Bq23": {"kind": "flaskbalance", "reading": "?", "cotton": False, "fill": "#9BC5F2"},
    "s7u02v3Bq25": CARD("track", "A 100 m race"),
})
