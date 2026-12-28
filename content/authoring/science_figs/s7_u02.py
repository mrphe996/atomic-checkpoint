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
    "u2s1r2": TOOLS, "u2s1p14": {"kind": "vfig", "f": "sc7/f6d148f08cee"}, "u2s1p23": {"kind": "vfig", "f": "sc7/f6d148f08cee"},
    "u2s1r4": {"kind": "scene", "h": 190, "boxes": [[92, 58, 276, 40, "#F2C9A0"]], "ovals": [[92, 78, 24, 24, "#F2C9A0"], [372, 78, 26, 20, "#F2C9A0"]], "lines": [[92, 58, 372, 58, "#222", 3], [92, 98, 372, 98, "#222", 3], [92, 128, 397, 128, "#E0483E", 4], [92, 118, 92, 138, "#E0483E", 4], [397, 118, 397, 138, "#E0483E", 4]], "text": [["elbow", 92, 36, 17], ["fingertip", 384, 36, 17], ["1 cubit", 245, 160, 20]]},
    "u2s1p01": CARDS(("plant", "a tall, green plant"), ("ruler", "a plant 12 cm tall")),
    "u2s1p02": CARDS(("plant", "a tall, green plant"), ("ruler", "a plant 12 cm tall")),
    "u2s1p11": CARD("plant", "A plant in a pot"),
    "u2s1p13": CARD("factory", "Smoke from a factory"),
    "u2s1p17": CARD("pencil", "'The pencil is long'"),
    "u2s1a1": CARD("clock", "Timing a race"),
    "u2s1a2": {"kind": "thermometer", "min": -20, "max": 40, "minor": 2, "major": 10, "value": 22},
    "u2s1a3": {"kind": "scene", "h": 190, "boxes": [[92, 58, 276, 40, "#F2C9A0"]], "ovals": [[92, 78, 24, 24, "#F2C9A0"], [372, 78, 26, 20, "#F2C9A0"]], "lines": [[92, 58, 372, 58, "#222", 3], [92, 98, 372, 98, "#222", 3], [92, 128, 397, 128, "#E0483E", 4], [92, 118, 92, 138, "#E0483E", 4], [397, 118, 397, 138, "#E0483E", 4]], "text": [["elbow", 92, 36, 17], ["fingertip", 384, 36, 17], ["1 cubit ≈ 45 cm", 245, 160, 20]]},
    # 2.2 Measuring length
    "u2s2r1": LADDER_L, "u2s2r2": LADDER_L, "u2s2p03": LADDER_L, "u2s2p04": LADDER_L, "u2s2p06": LADDER_L,
    "u2s2r3": CARDS(("ruler", "Ruler"), ("ruler", "Tape measure"), ("ruler", "Measuring wheel")),
    "u2s2r4": PARALLAX, "v2_s7u02_2_2_02": {"kind": "sciParallax", "cm": 12.1, "obj": "pencil"},
        "u2s2r8": {"kind": "sciParallax", "cm": 9, "obj": "eraser"},
    "v2_s7u02_2_2_03": {"kind": "sciParallax", "cm": 14.3, "obj": "pencil"},
    "u2s2p13": BARS(["1st", "2nd", "3rd"], [12.4, 12.6, 12.5], 14, 2, "Length (cm)"),
    "u2s2p17": {"kind": "scene", "h": 230, "art": [["@paperclip", 240, 88, 140]], "text": [["A paper clip", 240, 180, 18], ["measured as 26.8 cm", 240, 208, 16]]},
    "u2s2p21": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [3, 0], [3, 8.5], [0, 8.5]], "s": ["", "85 mm", "", ""]}], "caps": ["a stack of 50 coins"]},
    "u2s2a2": BARS(["1", "2", "3", "4"], [15.1, 15.2, 18.7, 15.0], 20, 5, "Length (cm)", "Measurement"),
    "u2s2a3": {"kind": "sciCards", "cards": [{"icon": "ruler", "t": "A ruler with a worn end", "d": "every reading is 2 mm too long"}]},
    "u2s2a4": CARD("track", "A 400 m running track"),
    "u2s2a5": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [9, 0], [9, 3], [0, 3]], "s": ["9 mm", "", "", ""]}], "caps": ["20 turns of wire, side by side"]},
    # 2.3 Area
    "u2s3r1": RECT("12 cm", "7 cm"), "u2s3r3": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["1 m", "1 m", "", ""], "right": [0, 1, 2, 3]}, "u2s3r6": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["1 m", "1 m", "", ""], "right": [0, 1, 2, 3]}, "u2s3p04": CUBE_M, "u2s3p05": CUBE_M, "u2s3p14": CUBE_M,
    "u2s3r7": {"kind": "fracgrid", "c": 10, "r": 10},
    "u2s3r8": RECT("8 m", "6 m"),
    "u2s3p01": SQ("3 cm"), "u2s3p03": RECT("6 cm", "?"), "u2s3p08": RECT("20 cm", "5 cm", 8, 2),
    "v2_s7u02_2_3_04": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [5, 0], [5, 5], [0, 5]], "s": ["5 cm", "5 cm", "", ""], "box": [102, 96, 230, 224], "vb": "40 40 320 270"}, {"kind": "shape", "pts": [[0, 0], [9, 0], [9, 1], [0, 1]], "s": ["9 cm", "1 cm", "", ""], "box": [60, 60, 290, 260], "vb": "40 40 320 270"}], "caps": ["perimeter 20 cm", "perimeter 20 cm"]},
    "u2s3p10": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [9, 0], [9, 4], [0, 4]], "s": ["9 cm", "4 cm", "", ""], "right": [0, 1, 2, 3], "box": [60, 60, 290, 260], "vb": "40 40 320 270"}, {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 6], [0, 6]], "s": ["6 cm", "6 cm", "", ""], "right": [0, 1, 2, 3], "box": [100, 83, 254, 237], "vb": "40 40 320 270"}], "caps": ["A", "B"]},
    "u2s3p11": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": "area 49 cm²"},
    "u2s3p13": RECT("b", "h"),
    "u2s3p17": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 3], [0, 3]], "s": ["5 m", "3 m", "", ""], "right": [0, 1, 2, 3], "note": "a window 2 m × 1 m"},
    "u2s3p18": RECT("", "", 4, 5.6),
    "u2s3p21": {"kind": "row", "items": [{"kind": "cells", "cols": 10, "rows": 8, "grid": True, "cells": [[4, 1, "#3FA34D"], [5, 1, "#3FA34D"], [3, 1, "#C5E8B7"], [6, 1, "#C5E8B7"], [3, 2, "#3FA34D"], [4, 2, "#3FA34D"], [5, 2, "#3FA34D"], [6, 2, "#3FA34D"], [2, 2, "#C5E8B7"], [7, 2, "#C5E8B7"], [2, 3, "#3FA34D"], [3, 3, "#3FA34D"], [4, 3, "#3FA34D"], [5, 3, "#3FA34D"], [6, 3, "#3FA34D"], [7, 3, "#3FA34D"], [8, 3, "#C5E8B7"], [2, 4, "#3FA34D"], [3, 4, "#3FA34D"], [4, 4, "#3FA34D"], [5, 4, "#3FA34D"], [6, 4, "#3FA34D"], [7, 4, "#3FA34D"], [8, 4, "#3FA34D"], [3, 5, "#3FA34D"], [4, 5, "#3FA34D"], [5, 5, "#3FA34D"], [6, 5, "#3FA34D"], [7, 5, "#3FA34D"], [2, 5, "#C5E8B7"], [8, 5, "#C5E8B7"], [4, 6, "#3FA34D"], [5, 6, "#3FA34D"], [3, 6, "#C5E8B7"], [6, 6, "#C5E8B7"]]}], "caps": ["dark: whole squares · light: more than half covered"]}, "u2s3p23": {"kind": "sciLeafGrid"}, "u2s3a3": {"kind": "scene", "h": 262, "ovals": [[232, 116, 88, 54, "#1F6B2C"], [232, 116, 85, 51, "#66BB6A"]], "lines": [[96, 20, 96, 212, "#8FA1B8", 1.2], [120, 20, 120, 212, "#8FA1B8", 1.2], [144, 20, 144, 212, "#8FA1B8", 1.2], [168, 20, 168, 212, "#8FA1B8", 1.2], [192, 20, 192, 212, "#8FA1B8", 1.2], [216, 20, 216, 212, "#8FA1B8", 1.2], [240, 20, 240, 212, "#8FA1B8", 1.2], [264, 20, 264, 212, "#8FA1B8", 1.2], [288, 20, 288, 212, "#8FA1B8", 1.2], [312, 20, 312, 212, "#8FA1B8", 1.2], [336, 20, 336, 212, "#8FA1B8", 1.2], [360, 20, 360, 212, "#8FA1B8", 1.2], [384, 20, 384, 212, "#8FA1B8", 1.2], [96, 20, 384, 20, "#8FA1B8", 1.2], [96, 44, 384, 44, "#8FA1B8", 1.2], [96, 68, 384, 68, "#8FA1B8", 1.2], [96, 92, 384, 92, "#8FA1B8", 1.2], [96, 116, 384, 116, "#8FA1B8", 1.2], [96, 140, 384, 140, "#8FA1B8", 1.2], [96, 164, 384, 164, "#8FA1B8", 1.2], [96, 188, 384, 188, "#8FA1B8", 1.2], [96, 212, 384, 212, "#8FA1B8", 1.2], [150, 116, 348, 116, "#1F6B2C", 3]], "text": [["a leaf on 1 cm squared paper", 240, 240, 18]]},
    "u2s3p22": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [3, 4], [3, 6], [0, 6]], "s": ["6 m", "4 m", "", "2 m", "3 m", ""], "right": [0, 1, 4, 5]},
    "u2s3a1": RECT("100 m", "64 m"), "u2s3a2": RECT("2 m", "1 m", 6, 3),
    # 2.4 Volume
        "u2s4r5": DISP(30, 42), "u2s4r6": DISP(30, 42), "u2s4r7": DISP(30, 42), "v2_s7u02_2_4_05": DISP(30, 42), "u2s4p12": DISP(30, 42), "u2s4p23": DISP(30, 42),
    "u2s4r8": BOX("10 cm", "5 cm", "4 cm"), "u2s4p09": BOX("3 cm", "3 cm", "3 cm"), "u2s4p13": BOX("50 cm", "20 cm", "30 cm"),
    "u2s4p06": DISP(20, 27, 40), "u2s4p15": {"kind": "row", "items": [{"kind": "cylinder", "min": 0, "max": 60, "major": 10, "minor": 2, "value": 42, "unit": "cm³", "vb": "130 0 220 320"}, {"kind": "cylinder", "min": 0, "max": 60, "major": 10, "minor": 2, "value": 48, "unit": "cm³", "vb": "130 0 220 320"}], "caps": ["start", "with three marbles"]}, "u2s4a2": DISP(120, 155, 200),
    "u2s4p11": CARD("jug", "250 mL cups and a 2 L jug"),
    "u2s4a3": CYL(36.5),
    "u2s4a1": CARD("", "A cork floats on water"),
    "u2s4a4": BOX("1 m", "1 m", "1 m"),
    # 2.5 Mass
    "u2s5r4": TARE(12.8), "u2s5r6": TARE(12.8), "u2s5p21": dict(TARE(12.8), beaker=64.5),
    "u2s5r8": CARD("scales", "Nothing on the balance", "the display shows 2.0 g"),
            "u2s5p11": {"kind": "scene", "h": 236, "boxes": [[68, 156, 124, 42, "#ECEFF1", "#0B2545"], [60, 146, 140, 10, "#6B7A90"], [88, 164, 84, 26, "#C8F7C5", "#0B2545"], [288, 156, 124, 42, "#ECEFF1", "#0B2545"], [280, 146, 140, 10, "#6B7A90"], [308, 164, 84, 26, "#C8F7C5", "#0B2545"], [319, 88, 62, 56, "#9BC5F2"]], "lines": [[97, 56, 97, 144, "#0B2545", 3], [97, 144, 163, 144, "#0B2545", 3], [163, 144, 163, 56, "#0B2545", 3], [317, 56, 317, 144, "#0B2545", 3], [317, 144, 383, 144, "#0B2545", 3], [383, 144, 383, 56, "#0B2545", 3]], "text": [["50 g", 130, 178, 17], ["empty beaker", 130, 226, 16], ["175 g", 350, 178, 17], ["with water", 350, 226, 16]]},
    "u2s5p14": {"kind": "flaskbalance", "reading": "175 g", "cotton": False, "fill": "#9BC5F2"},
    "u2s5p18": {"kind": "flaskbalance", "reading": "?", "cotton": False, "fill": "#F7FBFF"},
    "u2s5p22": CARD("bottle", "A sealed bottle of water: 520 g", "then frozen solid"),
    "v2_s7u02_2_5_06": CARD("planet", "An astronaut on the Moon"), "u2s5a3": {"kind": "scene", "h": 230, "art": [["@astronaut", 240, 98, 160]], "text": [["An astronaut on the Moon", 240, 206, 18]]},
    "u2s5a1": CARD("scales", "50 paper clips: 25 g"),
    "u2s5a2": CARD("scales", "One grain of rice", "too light for the balance"),
    "u2s5p08": CARD("scales", "A pet cat on a balance"),
    # 2.6 Time
    "u2s6r5": {"kind": "scene", "h": 190, "ovals": [[80, 97, 54, 18, "#9C8F73"], [80, 90, 54, 18, "#E6DCC4"]], "lines": [[80, 90, 106, 44, "#8A5A3B", 5], [106, 44, 112, 88, "#8A5A3B", 5], [80, 90, 112, 88, "#8A5A3B", 5], [32, 90, 40, 90, "#6B6150", 3], [44, 80, 50, 83, "#6B6150", 3], [80, 73, 80, 78, "#6B6150", 3]], "art": [["@hourglass", 240, 78, 96], ["@stopwatch", 400, 78, 96]], "text": [["Sundial", 80, 154, 18], ["Hourglass", 240, 154, 18], ["Stopwatch", 400, 154, 18]]},
    "u2s6r6": CARD("clock", "Timing a falling ball"), "u2s6r8": CARD("clock", "Hand timing"),
    "u2s6p07": {"kind": "row", "items": [CLOCK(10, 15), CLOCK(10, 52)], "caps": ["start", "end"]},
    "u2s6p09": {"kind": "scene", "h": 230, "ovals": [[240, 140, 104, 36, "#9C8F73"], [240, 126, 104, 36, "#E6DCC4"]], "lines": [[240, 126, 290, 38, "#8A5A3B", 8], [290, 38, 302, 122, "#8A5A3B", 8], [240, 126, 302, 122, "#8A5A3B", 8], [146, 126, 162, 126, "#6B6150", 4], [168, 106, 180, 111, "#6B6150", 4], [200, 96, 206, 103, "#6B6150", 4], [240, 92, 240, 101, "#6B6150", 4], [168, 146, 180, 141, "#6B6150", 4], [200, 156, 206, 149, "#6B6150", 4]], "text": [["A sundial in the garden", 240, 206, 18]]},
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
    "s7u02v3Aq03": {"kind": "scene", "h": 230, "boxes": [[80, 14, 320, 160, "#6CBF6C", "#FFFFFF"], [80, 58, 44, 72, "#6CBF6C", "#FFFFFF"], [356, 58, 44, 72, "#6CBF6C", "#FFFFFF"]], "ovals": [[240, 94, 30, 30, "#FFFFFF"], [240, 94, 27, 27, "#6CBF6C"], [240, 94, 4, 4, "#FFFFFF"]], "lines": [[240, 16, 240, 172, "#FFFFFF", 3]], "text": [["A football pitch", 240, 206, 18]]},
    "s7u02v3Aq04": LADDER_L,
    "s7u02v3Aq06": {"kind": "sciCards", "cards": [{"icon": "milk", "t": "1 litre of milk"}]},
    "s7u02v3Aq12": RECT("3 m", "2 m"), "s7u02v3Aq13": RECT("3 m", "2 m"),
    "s7u02v3Aq14": DISP(40, 55, 60),
    "s7u02v3Aq15": CARD("paper", "One sheet of paper", "too thin to measure with a ruler"),
    "s7u02v3Aq16": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [6, 0], [6, 1.2], [0, 1.2]], "s": ["", "1.2 cm", "", ""]}], "caps": ["a pile of 100 sheets"]},
    "s7u02v3Aq18": CARD("clock", "Timing a ball falling 2 m"), "s7u02v3Aq19": CARD("clock", "Timing a ball falling 2 m"),
    "s7u02v3Aq21": {"kind": "thermometer", "min": 0, "max": 50, "minor": 1, "major": 10, "value": 24},
    "s7u02v3Aq22": {"kind": "scene", "h": 236, "boxes": [[68, 156, 124, 42, "#ECEFF1", "#0B2545"], [60, 146, 140, 10, "#6B7A90"], [88, 164, 84, 26, "#C8F7C5", "#0B2545"], [288, 156, 124, 42, "#ECEFF1", "#0B2545"], [280, 146, 140, 10, "#6B7A90"], [308, 164, 84, 26, "#C8F7C5", "#0B2545"]], "ovals": [[350, 136, 29, 9, "#C9CFD9"]], "lines": [[97, 56, 97, 144, "#0B2545", 3], [97, 144, 163, 144, "#0B2545", 3], [163, 144, 163, 56, "#0B2545", 3], [317, 56, 317, 144, "#0B2545", 3], [317, 144, 383, 144, "#0B2545", 3], [383, 144, 383, 56, "#0B2545", 3]], "text": [["85 g", 130, 178, 17], ["empty beaker", 130, 226, 16], ["112 g", 350, 178, 17], ["with salt", 350, 226, 16]]},
    "s7u02v3Aq23": DISP(30, 42),
    "s7u02v3Aq25": {"kind": "sciCards", "cards": [{"icon": "ruler", "t": "One length, measured many times"}]},
    "s7u02v3Bq01": CARD("beaker", "Observing a liquid"),
    "s7u02v3Bq03": LADDER_L,
    "s7u02v3Bq06": CARD("scales", "A 2.5 kg bag of rice"),
    "s7u02v3Bq08": CARD("clock", "A film: 1.5 hours"),
    "s7u02v3Bq12": {"kind": "shape", "pts": [[0, 0], [4, 0], [0, 5]], "s": ["4 m", "", "5 m"], "right": [0]},
    "s7u02v3Bq15": CARD("car", "A small toy car", "too big for a measuring cylinder"),
    "s7u02v3Bq17": CARD("car", "Lowering the car into water"),
    "s7u02v3Bq18": CARD("ruler", "Catching a falling ruler"), "s7u02v3Bq19": CARD("ruler", "Catching a falling ruler"), "s7u02v3Bq20": CARD("ruler", "Catching a falling ruler"),
    "s7u02v3Bq21": {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "20 cm³ of acid in a 250 cm³ beaker"}]},
    "s7u02v3Bq22": SQ("10 cm"),
    "s7u02v3Bq23": {"kind": "flaskbalance", "reading": "?", "cotton": False, "fill": "#9BC5F2"},
    "s7u02v3Bq25": CARD("track", "A 100 m race"),
})
