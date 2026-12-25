# -*- coding: utf-8 -*-
"""Stage 9 · Unit 13 Position and transformation – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import pt, bg

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
P = lambda pts, l=None, c=None: dict({"pts": pts}, **({"l": l} if l else {}), **({"c": c} if c else {}))
BR = lambda a, b, deg, **k: dict({"kind": "bearing", "from": a, "to": b, "bearing": deg}, **k)

# =====================================================================================================
# 13.1 Bearings and scale drawings
# =====================================================================================================
NOTES[(13, "13.1")] = L(
    H("Search and rescue",
      "A lifeboat station receives a call: a yacht is **12 km** away on a bearing of **130°**. A helicopter base is 8 km due east of the station.",
      "How can a scale drawing help the crew find the yacht's distance and bearing from the helicopter base? Think about it before you read on."),
    R("Scales and bearings",
      "1 : 200 000 means 1 cm represents 2 km. Bearings: clockwise from north, three figures.",
      qq=bg("m9u13s1t01", "The bearing of B from A is 070°. Bearing of A from B?", 250, "± 180.", "250.")),
    I("Scales three ways",
      "A scale can be written as '1 cm represents 2 km', '1 to 200 000' or **1 : 200 000** (same units, no units written).",
      table=[["Scale", "Map", "Real"], ["1 : 200 000", "1 cm", "200 000 cm = 2 km"], ["1 : 200 000", "6 cm", "12 km"], ["1 : 200 000", "4 cm", "8 km"]],
      then=["For the rescue: draw the station S, a 4 cm line due east to the base B, and a 6 cm line from S on a bearing of 130° to the yacht Y."],
      fig=BR("S", "Y", 130)),
    I("Reading from the drawing",
      "Measure BY with a ruler and convert with the scale; draw north at B and measure the bearing clockwise.",
      "In an accurate drawing BY ≈ 3.9 cm → about **8 km**, on a bearing of about **171°** from the base.",
      "Accuracy matters: 1 mm on the map is 200 m in real life."),
    Y("Scale",
      num("m9u13s1t02", "Scale 1 : 50 000. 7 cm on the map is how many km?", 3.5, "7 × 50 000 cm.", "3.5 km.")),
    M("How do I solve problems with bearings and scale drawings?",
      "Choose or read the scale; convert real distances to map lengths.",
      "Draw north lines at every point you measure from.",
      "Measure bearings clockwise with a protractor; draw lines to scale.",
      "Measure the answer and convert back with the scale."),
    W("Map length",
      "A real distance of 4.5 km on a 1 : 25 000 map.",
      [("4.5 km = 450 000 cm", ""), ("÷ 25 000 = 18 cm", "")],
      "18 cm"),
    W("Write a scale",
      "5 cm represents 1 km. Write as 1 : n.",
      [("1 km = 100 000 cm", ""), ("5 : 100 000 = 1 : 20 000", "")],
      "1 : 20 000"),
    W("Back bearing",
      "Bearing of Y from S is 130°. Bearing of S from Y?",
      [("130 + 180 = 310", "")],
      "310°"),
    W("Plan",
      "A room plan at 1 : 50. A wall is 9.2 cm on the plan.",
      [("9.2 × 50 = 460 cm", "")],
      "4.6 m"),
    Y("Back bearing",
      bg("m9u13s1t03", "Bearing of P from Q is 305°. Bearing of Q from P?", 125, "", "125.")),
    ER("Mixed units in a ratio scale",
       "1 cm represents 5 km. Write as a ratio.",
       ["1 : 5"],
       0,
       "Ratio scales use the same units: 5 km = 500 000 cm, so 1 : 500 000.",
       [("1 : 500 000", "")],
       "Find the first wrong line.", id="m9u13s1t04"),
    X("Ratio scales with different units",
      "Convert so both parts are in the same unit."),
    T("Real life",
      "Rescue teams, pilots and orienteers combine bearings with scale maps."),
    K("What to remember",
      "Scales: 'represents', 'to', or 1 : n (same units).",
      "Map length = real ÷ n; real = map × n.",
      "North line at each point; clockwise; three figures.",
      "Measure carefully – small errors grow."),
    stops=[
        (0, mcq("m9u13s1k01", "Before you go on: a scale drawing lets you …", [("measure distances and bearings you can't measure directly", True, ""), ("avoid using a protractor", False, "")], "", "")),
        (4, num("m9u13s1k02", "1 : 200 000. 12 km = ? cm on the map", 6, "", "")),
        (9, num("m9u13s1k03", "BY = 4 cm at 1 : 200 000. Real km?", 8, "", "")),
        (14, num("m9u13s1k04", "Quick check: a plan has a scale of 1 : 50. A line on the plan is 3 cm long. How many metres is that in real life?", 1.5, "Multiply by 50. Then change centimetres into metres.", "3 × 50 = 150 cm = 1.5 m.", errs=[(150, "Those are centimetres. 100 cm make 1 m.")])),
    ],
    practice={
        "req": [
            num("m9u13s1r01", "1 : 100 000. 3 cm = ? km", 3, "", "", obj="O1"),
            num("m9u13s1r02", "1 : 20 000. 1.6 km = ? cm", 8, "", "", obj="O1"),
            bg("m9u13s1r03", "Back bearing of 060°?", 240, "", "", obj="O1"),
            bg("m9u13s1r04", "Back bearing of 200°?", 20, "", "", obj="O1"),
            num("m9u13s1r05", "1 : 250. 4 cm on a plan = ? m", 10, "", "", obj="O1"),
            mcq("m9u13s1r06", "'1 cm represents 1 km' as a ratio?", [("1 : 100 000", True, ""), ("1 : 1000", False, "")], "", "", obj="O1"),
            bg("m9u13s1r07", "South-west as a bearing?", 225, "", "", obj="O1"),
            num("m9u13s1r08", "1 : 500 000. 25 km = ? cm", 5, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u13s1p01", "A plan 1 : 40. A table 3.5 cm long on the plan. Real (cm)?", 140, "", "", obj="O1"),
            bg("m9u13s1p02", "A ship sails 050°, then turns 90° clockwise. New bearing?", 140, "", "", obj="O1"),
            num("m9u13s1p03", "Two towns 7.5 km apart; the map shows 15 cm. Scale 1 : n. n?", 50000, "", "", obj="O1"),
            explain("m9u13s1p04", "Explain how you would find the bearing of a point C from B on a scale drawing.", [("north line at B", ["north"]), ("measure clockwise", ["clockwise|protractor|measure"])], 2, "Draw a north line at B, join B to C, and measure the angle clockwise from north to BC.", "", obj="O1"),
            mcq("m9u13s1p05", "Which scale shows more detail?", [("1 : 10 000", True, ""), ("1 : 1 000 000", False, "")], "", "", obj="O1"),
            num("m9u13s1p06", "A 1 mm error on a 1 : 200 000 map is how many metres?", 200, "", "", obj="O1"),
            bg("m9u13s1p07", "A is due north of B. Bearing of A from B?", 0, "", "000.", obj="O1"),
            num("m9u13s1p08", "1 : 75 000. Real 6 km. Map length (cm)?", 8, "", "", obj="O1"),
        ],
        "adv": [
            num("m9u13s1a01", "* Advanced. Walk 3 km on 090° then 4 km on 180°. Straight-line distance back (km)?", 5, "Pythagoras.", "", diff="H", obj="O1"),
            mcq("m9u13s1a02", "* Advanced. In Question 1, use a scale drawing (1 cm : 1 km) to estimate the bearing from the start to the end.", [("about 143°", True, "Measured clockwise from north."), ("about 053°", False, "That points north-east."), ("about 217°", False, "That is the bearing back.")], "", "", diff="VH", obj="O1"),
            explain("m9u13s1a03", "* Advanced. Why do pilots prefer bearings to 'north-east' or 'south-south-west'?", [("more precise", ["precise|exact|accurate|any angle|degree"])], 1, "Bearings give an exact angle (any of 360°), not just 16 rough compass directions.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u13s1m01", "1 : 1000. 5 cm = ? m", 50, "", "", obj="O1"),
            bg("m9u13s1m02", "Back bearing of 100°?", 280, "", "", obj="O1"),
            bg("m9u13s1m03", "East as a bearing?", 90, "", "", obj="O1"),
            num("m9u13s1m04", "1 : 100 000. 2 km = ? cm", 2, "", "", obj="O1"),
            bg("m9u13s1m05", "Back bearing of 330°?", 150, "", "", obj="O1"),
            mcq("m9u13s1m06", "Bearings are measured …", [("clockwise from north", True, ""), ("anticlockwise from east", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 13.2 Points on a line segment
# =====================================================================================================
NOTES[(13, "13.2")] = L(
    H("Charging stations",
      "A motorway runs straight from town A (1, 2) to town B (13, 8) on a grid (km). Planners want charging stations **one third** and **two thirds** of the way along.",
      "Where should they go? Try it before you read on."),
    R("Midpoints",
      "Midpoint of (2, 4) and (8, 10) = (5, 7).",
      qq=pt("m9u13s2t01", "Midpoint of (1, 2) and (13, 8)?", 7, 5, "", "(7, 5).")),
    I("Fractions of the way along",
      "Find the **step** from A to B: across 13 − 1 = **12**, up 8 − 2 = **6**.",
      "A fraction f of the way: start at A and add f of each step.",
      table=[["Fraction", "Across", "Up", "Point"], ["1/3", "+4", "+2", "(5, 4)"], ["1/2", "+6", "+3", "(7, 5)"], ["2/3", "+8", "+4", "(9, 6)"], ["3/4", "+9", "+4.5", "(10, 6.5)"]],
      fig=CO([0, 14], [0, 9], points=[{"x": 1, "y": 2, "l": "A"}, {"x": 13, "y": 8, "l": "B"}, {"x": 5, "y": 4, "l": "⅓"}, {"x": 9, "y": 6, "l": "⅔"}], segs=[[1, 2, 13, 8]])),
    I("Dividing in a ratio",
      "A point dividing AB in the ratio **1 : 3** is 1/4 of the way from A (1 + 3 = 4 parts).",
      "With negative coordinates, be careful with signs: from (−4, 6) to (8, −2) the step is (+12, −8).",
      "Check: the point should lie on the line, between A and B."),
    Y("Quarter",
      pt("m9u13s2t02", "One quarter of the way from (0, 0) to (8, 12)?", 2, 3, "", "(2, 3).")),
    M("How do I find a point a fraction of the way along?",
      "Step = (x_B − x_A, y_B − y_A).",
      "Multiply the step by the fraction (ratio m : n → m/(m + n)).",
      "Add to the coordinates of A.",
      "Check it lies between A and B."),
    W("Negatives",
      "Two thirds of the way from (−4, 6) to (8, −2).",
      [("step (12, −8)", ""), ("2/3 of step: (8, −16/3)", ""), ("(4, 2/3)", "")],
      "(4, ⅔)"),
    W("Ratio",
      "P divides AB in 2 : 3, A(0, 5), B(10, 0).",
      [("2/5 of the way", ""), ("step (10, −5) → (4, −2)", ""), ("P = (4, 3)", "")],
      "(4, 3)"),
    W("From B",
      "One fifth of the way from B(10, 10) to A(0, 0).",
      [("step (−10, −10) × 1/5 = (−2, −2)", ""), ("(8, 8)", "")],
      "(8, 8)"),
    W("Find the end",
      "M(5, 4) is one third of the way from A(2, 1) to B. Find B.",
      [("1/3 step = (3, 3)", ""), ("full step (9, 9)", ""), ("B = (11, 10)", "")],
      "(11, 10)"),
    Y("Two thirds",
      pt("m9u13s2t03", "Two thirds of the way from (3, 0) to (9, 6)?", 7, 4, "", "(7, 4).")),
    ER("Fraction of the end point",
       "One third of the way from (3, 3) to (9, 12).",
       ["⅓ of (9, 12) = (3, 4)"],
       0,
       "Take ⅓ of the STEP (6, 9) = (2, 3), then add to A: (5, 6).",
       [("step (6, 9)", ""), ("(3 + 2, 3 + 3) = (5, 6)", "")],
       "Find the first wrong line.", id="m9u13s2t04"),
    X("Taking a fraction of B's coordinates",
      "Use the step from A to B."),
    T("Real life",
      "Animation software places in-between frames at fractions along a path; planners divide routes evenly."),
    K("What to remember",
      "Step = B − A.",
      "Point = A + fraction × step.",
      "Ratio m : n → m/(m + n).",
      "Midpoint is the ½ case."),
    stops=[
        (0, pt("m9u13s2k01", "A straight road runs from town A at (1, 2) to town B at (13, 8). Which point is one third of the way from A to B?", 5, 4, "How far across and how far up does the road go?", "It goes 12 across and 6 up. A third is 4 across and 2 up: from (1, 2) to (5, 4).", mis=[[["(4, 2)"], "That is how far you go. Start at A, at (1, 2)."], [["(9, 6)"], "That is one third of the way from B."]])),
        (4, pt("m9u13s2k02", "A straight road runs from town A at (1, 2) to town B at (13, 8). Which point is two thirds of the way from A to B?", 9, 6, "How far across and how far up does the road go?", "It goes 12 across and 6 up. Two thirds are 8 across and 4 up: from (1, 2) to (9, 6).", mis=[[["(8, 4)"], "That is how far you go. Start at A, at (1, 2)."], [["(5, 4)"], "That is only one third of the way."]])),
        (9, mcq("m9u13s2k03", "Ratio 1 : 3 from A means …", [("¼ of the way", True, ""), ("⅓ of the way", False, "")], "", "")),
        (14, pt("m9u13s2k04", "Quick check: ¾ of the way from (0, 0) to (4, 8)?", 3, 6, "Find 3/4 of 4 and 3/4 of 8.", "3/4 of 4 is 3 and 3/4 of 8 is 6: (3, 6).")),
    ],
    practice={
        "req": [
            pt("m9u13s2r01", "⅓ of the way from (0, 0) to (6, 9)?", 2, 3, "", "", obj="O2"),
            pt("m9u13s2r02", "¼ of the way from (2, 2) to (10, 6)?", 4, 3, "", "", obj="O2"),
            pt("m9u13s2r03", "¾ of the way from (0, 4) to (8, 0)?", 6, 1, "", "", obj="O2"),
            pt("m9u13s2r04", "⅔ of the way from (1, 1) to (7, 10)?", 5, 7, "", "", obj="O2"),
            pt("m9u13s2r05", "Divide (0, 0)–(10, 5) in 2 : 3. Point?", 4, 2, "", "", obj="O2"),
            pt("m9u13s2r06", "⅕ of the way from (5, 5) to (15, 0)?", 7, 4, "", "", obj="O2"),
            pt("m9u13s2r07", "½ of the way from (−6, 2) to (2, 8)?", -2, 5, "", "", obj="O2"),
            pt("m9u13s2r08", "⅓ of the way from (−3, −3) to (6, 3)?", 0, -1, "", "", obj="O2"),
        ],
        "prac": [
            pt("m9u13s2p01", "Divide (−2, 7) to (10, −1) in 3 : 1. Point?", 7, 1, "¾ of step (12, −8).", "", obj="O2"),
            pt("m9u13s2p02", "P is ¼ of the way from A(4, 1) to B; P = (6, 3). B?", 12, 9, "", "", obj="O2"),
            pt("m9u13s2p03", "Points dividing (0, 0)–(9, 12) into 3 equal parts: the first one?", 3, 4, "", "", obj="O2"),
            explain("m9u13s2p04", "Explain why dividing AB in 1 : 2 and in 2 : 1 give different points.", [("1/3 vs 2/3", ["1/3|2/3|third"]), ("measured from A", ["from a|nearer|closer|start"])], 2, "1 : 2 is ⅓ of the way from A; 2 : 1 is ⅔ of the way – nearer B.", "", obj="O2"),
            pt("m9u13s2p05", "⅖ of the way from (10, 0) to (0, 10)?", 6, 4, "", "", obj="O2"),
            pt("m9u13s2p06", "Divide (1, −4) to (9, 8) in 1 : 3. Point?", 3, -1, "", "", obj="O2"),
            mcq("m9u13s2p07", "A point ⅔ of the way from A is nearer to …", [("B", True, ""), ("A", False, "")], "", "", obj="O2"),
            pt("m9u13s2p08", "⅙ of the way from (0, 6) to (12, 0)?", 2, 5, "", "", obj="O2"),
        ],
        "adv": [
            pt("m9u13s2a01", "* Advanced. AB has A(2, 3) and B(14, 11). C divides AB in 1 : 3 and D divides it in 3 : 1. Midpoint of CD?", 8, 7, "It is the midpoint of AB.", "", diff="VH", obj="O2"),
            num("m9u13s2a02", "* Advanced. P(5, k) lies ⅓ of the way from (2, 1) to (11, 13). k?", 5, "", "", diff="H", obj="O2"),
            explain("m9u13s2a03", "* Advanced. Is the point (6, 5) on the segment from (0, 2) to (12, 8)? Explain.", [("yes", ["\\byes\\b|on it|lies"]), ("half way / step (6, 3)", ["half|midpoint|1/2|6, ?3"])], 2, "Yes: the step is (12, 6), and half of it, (6, 3), added to (0, 2) gives (6, 5) – the midpoint.", "", diff="H", obj="O2"),
        ],
        "more": [
            pt("m9u13s2m01", "½ of the way from (0, 0) to (4, 6)?", 2, 3, "", "", obj="O2"),
            pt("m9u13s2m02", "⅓ of the way from (0, 0) to (3, 9)?", 1, 3, "", "", obj="O2"),
            pt("m9u13s2m03", "¼ of the way from (0, 0) to (8, 4)?", 2, 1, "", "", obj="O2"),
            pt("m9u13s2m04", "⅔ of the way from (0, 0) to (6, 3)?", 4, 2, "", "", obj="O2"),
            pt("m9u13s2m05", "Divide (0, 0)–(5, 10) in 1 : 4?", 1, 2, "", "", obj="O2"),
            pt("m9u13s2m06", "½ of the way from (2, 2) to (6, 6)?", 4, 4, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 13.3 Transformations
# =====================================================================================================
TRI = [[1, 1], [3, 1], [1, 4]]
NOTES[(13, "13.3")] = L(
    H("Puzzle game",
      "In a puzzle app, a tile must be moved from its start position into a slot. The player may only **reflect**, **rotate** or **translate** it – possibly more than once.",
      "If two moves are used, can one single move do the same job? Does the tile ever change size? Think about it before you read on."),
    R("Describing transformations",
      "Reflection: mirror line. Rotation: angle, direction, centre. Translation: vector.",
      qq=mcq("m9u13s3t01", "To describe a rotation you need …", [("angle, direction and centre", True, ""), ("just the angle", False, "")], "", "")),
    I("Combining transformations",
      "Carry out the first transformation, then apply the second to the **image**.",
      "Example: triangle A (1, 1), (3, 1), (1, 4) is reflected in the y-axis to B, then B is rotated 180° about (0, 0) to C.",
      fig=CO([-4, 4], [-5, 5], polys=[P(TRI, "A"), P([[-x, y] for x, y in TRI], "B"), P([[x, -y] for x, y in TRI], "C")])),
    I("Single equivalent transformations",
      "C is (1, −1), (3, −1), (1, −4): the same as reflecting A in the **x-axis** – one transformation does the job of two.",
      "Two reflections in **parallel** lines = a translation; two reflections in **perpendicular** lines through a point = a 180° rotation about that point.",
      "Reflections, rotations and translations keep the shape **congruent** – same size and shape – whatever combination you use."),
    Y("Combine",
      pt("m9u13s3t02", "Reflect (2, 5) in the x-axis, then translate by (3 over 1). Image?", 5, -4, "(2, −5) → (5, −4).", "(5, −4).")),
    M("How do I combine and describe transformations?",
      "Do the first transformation carefully; label the image.",
      "Apply the second transformation to that image.",
      "Compare the final image with the original: is it flipped, turned, or just moved?",
      "Describe a single transformation fully (line / angle-direction-centre / vector)."),
    W("Two translations",
      "Translate by (2 over −1), then (−5 over 4).",
      [("add vectors: (−3 over 3)", "")],
      "translation (−3 over 3)"),
    W("Two parallel reflections",
      "Reflect in x = 1, then in x = 4.",
      [("each point moves 2 × 3 = 6 right", "")],
      "translation (6 over 0)"),
    W("Identify",
      "(1, 2) → (−2, 1) and (3, 0) → (0, 3).",
      [("(x, y) → (−y, x)", "")],
      "rotation 90° anticlockwise about (0, 0)"),
    W("Order matters",
      "Point (2, 0): rotate 90° clockwise about (0, 0), then reflect in y = x. Compare with the other order.",
      [("rotate: (0, −2); reflect: (−2, 0)", ""), ("other order: reflect (0, 2); rotate (2, 0)", "")],
      "different – order matters"),
    Y("Single",
      mcq("m9u13s3t03", "Reflect in the y-axis, then in the x-axis. Same as …", [("rotation 180° about (0, 0)", True, ""), ("translation", False, "")], "", "")),
    ER("Incomplete description",
       "Describe the single transformation (x, y) → (x + 4, y − 2).",
       ["a translation"],
       0,
       "Give the vector: translation (4 over −2).",
       [("translation by the vector (4 over −2)", "")],
       "Find the first wrong line.", id="m9u13s3t04"),
    X("Half-described transformations",
      "Always give all the details needed."),
    T("Real life",
      "Game engines and robot arms combine rotations and translations; designers repeat patterns with reflections."),
    K("What to remember",
      "Apply the second transformation to the image.",
      "Combinations can equal a single transformation.",
      "Order can matter.",
      "Images stay congruent."),
    stops=[
        (0, mcq("m9u13s3k01", "Before you go on: does the tile change size?", [("No – it stays congruent", True, ""), ("Yes", False, "")], "", "")),
        (4, pt("m9u13s3k02", "Triangle A has a corner at (3, 1). A is reflected in the y-axis to make B. Then B is rotated 180° about the origin to make C. Where is this corner in C?", 3, -1, "Do one move at a time. Where is the corner in B?", "In B it is at (−3, 1). A rotation of 180° changes both signs: (3, −1).", mis=[[["(-3, 1)"], "That is the corner in B. Now rotate it by 180°."], [["(-3, -1)"], "That is only the rotation. Reflect in the y-axis first."]])),
        (9, mcq("m9u13s3k03", "Two reflections in parallel lines = …", [("a translation", True, ""), ("a rotation of 90°", False, "")], "", "")),
        (14, mcq("m9u13s3k04", "Quick check: images are always …", [("congruent", True, ""), ("bigger", False, "")], "", "")),
    ],
    practice={
        "req": [
            pt("m9u13s3r01", "(3, 2): reflect in the y-axis, then translate (1 over 1).", -2, 3, "", "", obj="O3"),
            pt("m9u13s3r02", "(4, 1): rotate 180° about (0, 0), then reflect in the x-axis.", -4, 1, "", "", obj="O3"),
            pt("m9u13s3r03", "(0, 5): translate (2 over −3), then (−2 over 3).", 0, 5, "", "", obj="O3"),
            mcq("m9u13s3r04", "Translation (3 over 4) then (1 over −1) is one translation …", [("(4 over 3)", True, ""), ("(2 over 5)", False, "")], "", "", obj="O3"),
            pt("m9u13s3r05", "(2, 3): reflect in y = x, then in the x-axis.", 3, -2, "", "", obj="O3"),
            mcq("m9u13s3r06", "Reflect in x = 0 then x = 2 →", [("translation (4 over 0)", True, ""), ("translation (2 over 0)", False, "")], "", "", obj="O3"),
            mcq("m9u13s3r07", "(x, y) → (−x, −y) is …", [("rotation 180° about (0, 0)", True, ""), ("reflection in the x-axis", False, "")], "", "", obj="O3"),
            mcq("m9u13s3r08", "After any combination of these moves the image is …", [("congruent", True, ""), ("similar but larger", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            pt("m9u13s3p01", "(1, 4): rotate 90° clockwise about (0, 0), then translate (−2 over 3).", 2, 2, "(4, −1) → (2, 2).", "", obj="O3"),
            mcq("m9u13s3p02", "Reflect in y = 1, then y = 4 →", [("translation (0 over 6)", True, ""), ("translation (0 over 3)", False, "")], "", "", obj="O3"),
            mcq("m9u13s3p03", "(x, y) → (y, x) is …", [("reflection in y = x", True, ""), ("rotation 90°", False, "")], "", "", obj="O3"),
            explain("m9u13s3p04", "Show with a point that the order of 'rotate 90° clockwise about (0, 0)' and 'reflect in the x-axis' matters.", [("example coordinates", ["\\(\\s*[-−]?\\d"]), ("different results", ["different|not the same|differ"])], 2, "(1, 2): rotate → (2, −1), reflect → (2, 1). Reflect first → (1, −2), rotate → (−2, −1). Different images.", "", obj="O3"),
            pt("m9u13s3p05", "(−3, 2): reflect in x = −1, then translate (0 over −4).", 1, -2, "", "", obj="O3"),
            mcq("m9u13s3p06", "Two rotations of 90° clockwise about the same centre = …", [("rotation 180°", True, ""), ("reflection", False, "")], "", "", obj="O3"),
            pt("m9u13s3p07", "(5, 0): rotate 90° anticlockwise about (0, 0), twice.", -5, 0, "", "", obj="O3"),
            mcq("m9u13s3p08", "Reflect in the x-axis then in the y-axis is …", [("rotation 180° about (0, 0)", True, ""), ("reflection in y = x", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            mcq("m9u13s3a01", "* Advanced. Reflect in y = x then in y = −x. Single transformation?", [("rotation 180° about (0, 0)", True, ""), ("translation", False, "")], "", "", diff="VH", obj="O3"),
            explain("m9u13s3a02", "* Advanced. Why can no combination of reflections, rotations and translations make a shape bigger?", [("lengths preserved", ["length|distance|same size|preserve|congruent"])], 1, "Each of these transformations keeps all lengths the same, so any combination does too – images are congruent.", "", diff="H", obj="O3"),
            pt("m9u13s3a03", "* Advanced. (2, 1): rotate 90° anticlockwise about (1, 1), then reflect in y = 3.", 1, 4, "(1, 2) → (1, 4).", "", diff="VH", obj="O3"),
        ],
        "more": [
            pt("m9u13s3m01", "(1, 1): translate (1 over 0) then (0 over 1).", 2, 2, "", "", obj="O3"),
            pt("m9u13s3m02", "(2, 3): reflect in the x-axis.", 2, -3, "", "", obj="O3"),
            pt("m9u13s3m03", "(2, 3): reflect in the y-axis.", -2, 3, "", "", obj="O3"),
            pt("m9u13s3m04", "(2, 3): rotate 180° about (0, 0).", -2, -3, "", "", obj="O3"),
            mcq("m9u13s3m05", "A translation needs …", [("a vector", True, ""), ("a centre", False, "")], "", "", obj="O3"),
            mcq("m9u13s3m06", "A reflection needs …", [("a mirror line", True, ""), ("an angle", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 13.4 Enlarging shapes
# =====================================================================================================
NOTES[(13, "13.4")] = L(
    H("Bigger poster",
      "A rectangular photo 10 cm by 15 cm is enlarged by **scale factor 3** for a poster.",
      "How much longer is the perimeter? How many times more paper does the area need – 3 times? Try it before you read on."),
    R("Enlargement",
      "Lengths × scale factor; angles unchanged; distances from the centre × scale factor.",
      qq=pt("m9u13s4t01", "Enlarge (2, 3) by scale factor 2, centre (0, 0).", 4, 6, "", "(4, 6).")),
    I("Perimeter and area",
      "When lengths are multiplied by k: the **perimeter is multiplied by k** but the **area by k²**.",
      table=[["", "Photo", "Poster (k = 3)", "Change"], ["Sides", "10 × 15 cm", "30 × 45 cm", "× 3"], ["Perimeter", "50 cm", "150 cm", "× 3"], ["Area", "150 cm²", "1350 cm²", "× 9"]],
      then=["The poster needs **9 times** as much paper."]),
    I("Identifying an enlargement",
      "**Scale factor** = image length ÷ object length.",
      "**Centre**: draw **ray lines** through corresponding vertices (object vertex → image vertex) and extend them; they meet at the centre.",
      fig=CO([-1, 9], [-1, 7], polys=[P([[2, 1], [4, 1], [2, 3]], "A"), P([[2, 1], [8, 1], [2, 7]], "B")], points=[{"x": 2, "y": 1, "l": "centre (2, 1)"}])),
    Y("Area",
      num("m9u13s4t02", "A square of area 5 cm² is enlarged by scale factor 4. New area?", 80, "× 4².", "80 cm².")),
    M("How do I work with enlargements?",
      "For a drawing: multiply each vertex's distance from the centre by k.",
      "To identify: k = image ÷ object length; centre where ray lines meet.",
      "Perimeter × k; area × k².",
      "Describe fully: 'enlargement, scale factor k, centre (a, b)'."),
    W("From a centre",
      "Enlarge (4, 2) by scale factor 3, centre (1, 1).",
      [("from centre: (3, 1)", ""), ("× 3: (9, 3)", ""), ("image (10, 4)", "")],
      "(10, 4)"),
    W("Identify",
      "Triangle A (2, 1), (4, 1), (2, 3) → B (2, 1), (8, 1), (2, 7).",
      [("base 2 → 6: k = 3", ""), ("(2, 1) is fixed → centre", "")],
      "enlargement, scale factor 3, centre (2, 1)"),
    W("Find the area",
      "A rectangle 4 cm × 6 cm, scale factor 2.5. New area?",
      [("24 × 2.5² = 24 × 6.25", "")],
      "150 cm²"),
    W("Find k from areas",
      "Areas 12 cm² and 108 cm². Scale factor?",
      [("area factor 9", ""), ("k = 3", "")],
      "3"),
    Y("Perimeter",
      num("m9u13s4t03", "Perimeter 18 cm, scale factor 5. New perimeter?", 90, "", "90 cm.")),
    ER("Area × k",
       "A 3 cm × 5 cm rectangle is enlarged by scale factor 2. New area?",
       ["15 × 2 = 30 cm²"],
       0,
       "Both lengths double: 6 × 10 = 60 cm² (× 4 = 2²).",
       [("6 cm × 10 cm = 60 cm²", "")],
       "Find the first wrong line.", id="m9u13s4t04"),
    X("Multiplying area by k",
      "Area grows by k²."),
    T("Real life",
      "Printing, maps and model-making: doubling a photo's size uses four times the ink."),
    K("What to remember",
      "Lengths and perimeter × k.",
      "Area × k².",
      "k = image length ÷ object length.",
      "Ray lines meet at the centre."),
    stops=[
        (0, mcq("m9u13s4k01", "A photo is 10 cm by 15 cm. It is enlarged by scale factor 3 to make a poster. How does the area change?", [("9 times bigger", True, ""), ("3 times bigger", False, "The poster is 3 times as long, but it is 3 times as wide, too.")], "Both the length and the width are multiplied by 3.", "3 × 3 = 9: the area goes from 150 cm² to 1350 cm².")),
        (4, num("m9u13s4k02", "A photo is 10 cm by 15 cm. It is enlarged by scale factor 3 to make a poster. What is the area of the poster, in cm²?", 1350, "How long and how wide is the poster?", "30 × 45 = 1350 cm².", errs=[(450, "That is 150 × 3. Both the length and the width are 3 times as long."), (150, "That is the area of the photo.")])),
        (9, pt("m9u13s4k03", "Enlarge (4, 2) by scale factor 3, centre (1, 1).", 10, 4, "How far across and up is the point from the centre? Multiply these steps by 3.", "From (1, 1) it is 3 across and 1 up. Times 3: 9 across and 3 up, to (10, 4).")),
        (14, num("m9u13s4k04", "Quick check: two similar shapes have areas of 12 cm² and 108 cm². What is the scale factor from the small shape to the large one?", 3, "How many times as large is the area? That is k².", "108 ÷ 12 = 9 = k², so k = 3.", errs=[(9, "That is for the area. The scale factor is for the lengths.")])),
    ],
    practice={
        "req": [
            num("m9u13s4r01", "Square side 3, k = 4. New perimeter?", 48, "", "", obj="O4"),
            num("m9u13s4r02", "Square side 3, k = 4. New area?", 144, "", "", obj="O4"),
            num("m9u13s4r03", "Area 7 cm², k = 3. New area?", 63, "", "", obj="O4"),
            num("m9u13s4r04", "Lengths 5 → 20. k?", 4, "", "", obj="O4"),
            pt("m9u13s4r05", "Enlarge (3, 1) by 2, centre (1, 1).", 5, 1, "", "", obj="O4"),
            pt("m9u13s4r06", "Enlarge (0, 2) by 3, centre (0, 0).", 0, 6, "", "", obj="O4"),
            num("m9u13s4r07", "Area factor 25. Length factor?", 5, "", "", obj="O4"),
            num("m9u13s4r08", "Rectangle 2 × 5, k = 3. New area?", 90, "", "", obj="O4"),
        ],
        "prac": [
            pt("m9u13s4p01", "Enlarge (5, 4) by 2, centre (3, 2).", 7, 6, "", "", obj="O4"),
            pt("m9u13s4p02", "(1, 1) → (3, 3) and (2, 1) → (6, 3), scale factor 4? No – find the centre (k = 2? check).", 0, 0, "", "", obj="O4"),
            num("m9u13s4p03", "A garden plan at scale factor 50 (plan → real). Plan area 30 cm². Real area (m²)?", 7.5, "30 × 2500 = 75 000 cm².", "", obj="O4"),
            explain("m9u13s4p04", "Explain why the area of an enlarged rectangle is multiplied by k² and not k.", [("both length and width × k", ["both|length and width|each side|two"]), ("k × k", ["k ?× ?k|k²|k\\^2|squared"])], 2, "Both the length and the width are multiplied by k, so the area (length × width) is multiplied by k × k = k².", "", obj="O4"),
            num("m9u13s4p05", "Perimeter 40 → 100. Area 60 → ?", 375, "k = 2.5, × 6.25.", "", obj="O4"),
            mcq("m9u13s4p06", "Describe fully: (1, 1),(2, 1),(1, 2) → (3, 3),(6, 3),(3, 6).", [("enlargement, scale factor 3, centre (0, 0)", True, ""), ("enlargement, scale factor 3", False, "Missing the centre.")], "", "", obj="O4"),
            num("m9u13s4p07", "A photo 6 × 4 enlarged so its area is 216. k?", 3, "24 × 9.", "", obj="O4"),
            pt("m9u13s4p08", "Enlarge (2, 4) by 3, centre (2, 1).", 2, 10, "", "", obj="O4"),
        ],
        "adv": [
            pt("m9u13s4a01", "* Advanced. (3, 2) → (7, 4) and (5, 2) → (11, 4) under an enlargement. Centre?", -1, 0, "Gap 2 → 4, so k = 2: image = 2P − C.", "", diff="VH", obj="O4"),
            num("m9u13s4a02", "* Advanced. Enlarge by 2 then by 3 (same centre). Area factor overall?", 36, "k = 6.", "", diff="H", obj="O4"),
            explain("m9u13s4a03", "* Advanced. A cube is enlarged with scale factor 2. What happens to its volume? Explain.", [("× 8", ["8|eight|2³|2\\^3"])], 1, "All three dimensions double, so volume × 2 × 2 × 2 = 8.", "", diff="VH", obj="O4"),
        ],
        "more": [
            num("m9u13s4m01", "Side 2, k = 5. New side?", 10, "", "", obj="O4"),
            num("m9u13s4m02", "Area 4, k = 2. New area?", 16, "", "", obj="O4"),
            num("m9u13s4m03", "Perimeter 12, k = 3?", 36, "", "", obj="O4"),
            pt("m9u13s4m04", "Enlarge (1, 2) by 3, centre (0, 0).", 3, 6, "", "", obj="O4"),
            num("m9u13s4m05", "Lengths 4 → 12. k?", 3, "", "", obj="O4"),
            num("m9u13s4m06", "Area factor 4. k?", 2, "", "", obj="O4"),
        ],
    },
)
NOTES[(13, "13.4")]["practice"]["prac"][1] = pt("m9u13s4p02", "(1, 1) → (3, 3) and (2, 1) → (6, 3) under an enlargement. Find the centre.", 0, 0, "Gap 1 → 3, so k = 3; image = 3P − 2C.", "(0, 0).", obj="O4")

# ---- question pictures (Dec 2026): double number lines for map scales, the given bearing drawn (the back bearing is the
# learner's), the two end points of a segment on a grid (the dividing point is not drawn), the starting point and any centre
# of a transformation (no image), and squares or rectangles before an enlargement ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_FRU = {"½": "1/2", "⅓": "1/3", "⅔": "2/3", "¼": "1/4", "¾": "3/4", "⅕": "1/5", "⅖": "2/5", "⅙": "1/6"}
n_ = lambda t: int(t.replace("−", "-"))


def GRID(pts, pad=1):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    return {"kind": "coord", "x": [min(-1, min(xs) - pad), max(1, max(xs) + pad)], "y": [min(-1, min(ys) - pad), max(1, max(ys) + pad)],
            "points": [{"x": x, "y": y, "l": l} for x, y, l in pts]}


def SYM(pts, ext=0):
    """a grid wide enough for the image of a reflection, rotation or translation (or an enlargement of reach ext)"""
    r = max(max(abs(x), abs(y)) for x, y, _ in pts) + 2
    r = max(r, ext)
    return {"kind": "coord", "x": [-r, r], "y": [-r, r], "points": [{"x": x, "y": y, "l": l} for x, y, l in pts]}


def MAP(scale, known, kunit, ask_real=True):
    s = scale.replace(" ", "")
    if ask_real: return {"kind": "dnl", "max": float(known) * 1.15, "top": [[0, "0"], [1, f"{scale} cm"], [float(known), "?"]], "bot": [[0, "0"], [1, "1 cm"], [float(known), f"{known} cm"]], "names": ["real", "map"]}
    return {"kind": "dnl", "max": 1.6, "top": [[0, "0"], [0.5, f"{scale} cm"], [1.4, f"{known} {kunit}"]], "bot": [[0, "0"], [0.5, "1 cm"], [1.4, "?"]], "names": ["real", "map"]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^1 : ([\d ]+)\. ([\d.]+) cm(?: on a plan)? = \? (k?m)$", p)
    if m: return MAP(m[1], m[2], m[3])
    m = _re.match(r"^1 : ([\d ]+)\. ([\d.]+) (k?m) = \? cm$", p) or _re.match(r"^1 : ([\d ]+)\. Real ([\d.]+) (k?m)\. Map length", p)
    if m: return MAP(m[1], m[2], m[3], ask_real=False)
    m = _re.match(r"^Back bearing of (\d+)°\?", p)
    if m: return {"kind": "bearing", "from": "A", "to": "B", "bearing": int(m[1]), "angleLabel": f"{int(m[1]):03d}°"}
    m = _re.match(r"^([⅓¼¾⅔⅕½⅖⅙]) of the way from \((−?\d+), (−?\d+)\) to \((−?\d+), (−?\d+)\)\?$", p) or _re.match(r"^Divide \((−?\d+), (−?\d+)\)(?:–| to )\((−?\d+), (−?\d+)\) in (\d+ : \d+)", p)
    if m:
        g = m.groups(); a, b, c, d = (g[1:5] if len(g) == 5 and not g[0].lstrip("−").isdigit() else g[0:4])
        return GRID([(n_(a), n_(b), "A"), (n_(c), n_(d), "B")])
    m = _re.match(r"^\((−?\d+), (−?\d+)\): (.+)", p)
    if m:
        pts = [(n_(m[1]), n_(m[2]), "P")]
        c = _re.search(r"(?:about|centre) \((−?\d+), (−?\d+)\)", m[3])
        if c and (c[1], c[2]) != ("0", "0"): pts.append((n_(c[1]), n_(c[2]), "centre"))
        return SYM(pts)
    m = _re.match(r"^Enlarge \((−?\d+), (−?\d+)\) by (\d+), centre \((−?\d+), (−?\d+)\)\.$", p)
    if m:
        P, k, C = (n_(m[1]), n_(m[2])), int(m[3]), (n_(m[4]), n_(m[5]))
        reach = max(abs(C[0] + k * (P[0] - C[0])), abs(C[1] + k * (P[1] - C[1]))) + 1
        return SYM([(P[0], P[1], "P"), (C[0], C[1], "centre")], reach)
    m = _re.match(r"^Square side (\d+), k = (\d+)\.", p) or _re.match(r"^Side (\d+), k = (\d+)\.", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [3, 0], [3, 3], [0, 3]], "s": [m[1], "", "", ""], "right": [0, 1, 2, 3], "note": f"scale factor {m[2]}"}
    m = _re.match(r"^Rectangle (\d+) × (\d+), k = (\d+)\.", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 2], [0, 2]], "s": [m[2], m[1], "", ""], "right": [0, 1, 2, 3], "note": f"scale factor {m[3]}"}
    return None


add_figs(NOTES, {
    "m9u13s1p02": {"kind": "bearing", "from": "start", "to": "ship", "bearing": 50, "angleLabel": "050°"},
    "m9u13s1a01": {"kind": "shape", "pts": [[0, 0], [3, 0], [3, -4]], "s": ["3 km east", "4 km south", "?"], "right": [1]},
    "m9u13s1p01": {"kind": "dnl", "max": 4.2, "top": [[0, "0"], [1, "40 cm"], [3.5, "?"]], "bot": [[0, "0"], [1, "1 cm"], [3.5, "3.5 cm"]], "names": ["real", "plan"]},
    "m9u13s1p03": {"kind": "dnl", "max": 17, "top": [[0, "0"], [15, "7.5 km"]], "bot": [[0, "0"], [15, "15 cm"]], "names": ["real", "map"]},
    "m9u13s2p02": GRID([(4, 1, "A"), (6, 3, "P")]), "m9u13s2p03": GRID([(0, 0, "A"), (9, 12, "B")]), "m9u13s2a01": GRID([(2, 3, "A"), (14, 11, "B")]),
    "m9u13s2a02": GRID([(2, 1, "A"), (11, 13, "B")]), "m9u13s2a03": GRID([(0, 2, "A"), (12, 8, "B")]),
    "m9u13s4p02": GRID([(1, 1, "A"), (3, 3, "A′"), (2, 1, "B"), (6, 3, "B′")]), "m9u13s4a01": GRID([(3, 2, "A"), (7, 4, "A′"), (5, 2, "B"), (11, 4, "B′")]),
    "m9u13s4p06": GRID([(1, 1, ""), (2, 1, ""), (1, 2, ""), (3, 3, ""), (6, 3, ""), (3, 6, "")]),
    "m9u13s4p07": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [0, 4]], "s": ["6", "4", "", ""], "right": [0, 1, 2, 3], "note": "enlarged area 216"},
    "m9u13s4r03": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 2], [0, 2]], "s": ["", "", "", ""], "right": [0, 1, 2, 3], "note": "area 7 cm², scale factor 3"},
})
auto_figs(NOTES, _pic)
_P = r"\((−?\d+), (−?\d+)\)"


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"The point " + _P + r" is (?:rotated|translated|reflected)(?:.*?about the point " + _P + r")?", p)
    if m:
        pts = [(n_(m[1]), n_(m[2]), "P")] + ([(n_(m[3]), n_(m[4]), "centre")] if m[3] else [])
        return SYM(pts)
    m = _re.search(r"(?:line segment|line) from " + _P + r" to " + _P, p) or _re.search(r"midpoint of " + _P + r" and " + _P, p) or _re.search(r"maps " + _P + r" to " + _P, p)
    if m: return GRID([(n_(m[1]), n_(m[2]), "A"), (n_(m[3]), n_(m[4]), "B")])
    m = _re.search(r"M" + _P + r" is the midpoint of AB\. A is " + _P, p)
    if m: return GRID([(n_(m[3]), n_(m[4]), "A"), (n_(m[1]), n_(m[2]), "M")])
    m = _re.search(r"A" + _P + r", B" + _P, p)
    if m: return GRID([(n_(m[1]), n_(m[2]), "A"), (n_(m[3]), n_(m[4]), "B")])
    m = _re.search(r"Enlarge " + _P + r" by scale factor (\d+), centre " + _P, p)
    if m: return _pic(dict(q, prompt=f"Enlarge ({m[1]}, {m[2]}) by {m[3]}, centre ({m[4]}, {m[5]})."))
    m = _re.search(r"Town B is (\d+) km due east of A\. Town C is due north of B and on a bearing of 045°", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4]], "v": ["A", "B", "C"], "s": [f"{m[1]} km", "", "?"], "right": [1]}
    m = _re.search(r"bearing of (\d+)°\. Which direction", p)
    if m: return {"kind": "bearing", "from": "start", "to": "ship", "bearing": int(m[1]), "angleLabel": f"{int(m[1]):03d}°"}
    m = _re.search(r"scale 1 cm : (\d+) (km|m)\. Two points are ([\d.]+) cm apart", p)
    if m: return {"kind": "dnl", "max": float(m[3]) * 1.15, "top": [[0, "0"], [1, f"{m[1]} {m[2]}"], [float(m[3]), "?"]], "bot": [[0, "0"], [1, "1 cm"], [float(m[3]), f"{m[3]} cm"]], "names": ["real", "map"]}
    m = _re.search(r"uses 1 cm : (\d+) m\. A field is ([\d.]+) m long", p)
    if m: return {"kind": "dnl", "max": 1.6, "top": [[0, "0"], [0.5, f"{m[1]} m"], [1.4, f"{m[2]} m"]], "bot": [[0, "0"], [0.5, "1 cm"], [1.4, "?"]], "names": ["real", "drawing"]}
    m = _re.search(r"rectangle (\d+) cm by (\d+) cm is enlarged to (\d+) cm by (\d+) cm", p)
    if m: return {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [4, 0], [4, 2], [0, 2]], "s": [f"{m[1]} cm", f"{m[2]} cm", "", ""], "right": [0, 1, 2, 3]}, {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 4], [0, 4]], "s": [f"{m[3]} cm", f"{m[4]} cm", "", ""], "right": [0, 1, 2, 3]}]}
    m = _re.search(r"(?:triangle|shape)(?: with)? (?:has )?(area|perimeter) (\d+) cm²?\.? (?:It )?is enlarged by scale factor (\d+)", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [5, 0], [2, 3]] if "triangle" in p else [[0, 0], [5, 0], [5, 3], [0, 3]], "s": ["", "", ""] if "triangle" in p else ["", "", "", ""], "note": f"{m[1]} {m[2]} cm{'²' if m[1] == 'area' else ''}, scale factor {m[3]}"}
    return _pic(q)


test_pic = _tpic
