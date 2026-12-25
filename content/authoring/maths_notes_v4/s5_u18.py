# -*- coding: utf-8 -*-
"""Stage 5 · Unit 18 Position and direction – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain
from maths_notes_v4.s9_common import pt

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
P = lambda pts, l=None, c=None: dict({"pts": pts}, **({"l": l} if l else {}), **({"c": c} if c else {}))

# =====================================================================================================
# 18.1 Coordinates
# =====================================================================================================
NOTES[(18, "18.1")] = L(
    H("Treasure map",
      "A treasure map has a grid. The treasure is **5 squares across** and **3 squares up** from the corner.",
      "How could you write its position in a short, exact way? Think about it before you read on."),
    R("Number lines",
      "Count along from 0.",
      qq=num("m5u18s1t01", "What number is 4 steps right of 0?", 4, "", "4.")),
    I("Coordinates",
      "**Coordinates** give a position on a grid as **(x, y)**: go **across** first (x-axis), then **up** (y-axis). The corner (0, 0) is the **origin**.",
      fig=CO([0, 8], [0, 6], points=[{"x": 5, "y": 3, "l": "T (5, 3)"}, {"x": 2, "y": 4, "l": "A (2, 4)"}]),
      then=["Treasure: **(5, 3)**. 'Along the corridor, then up the stairs.'"]),
    I("Vertices of shapes",
      "Plot the vertices and join them. A rectangle with vertices (1, 1), (5, 1), (5, 4) has its fourth vertex at **(1, 4)** – same x as (1, 1), same y as (5, 4)."),
    Y("Read",
      pt("m5u18s1t02", "Point A on the grid?", 2, 4, "", "(2, 4).")),
    M("How do I read and plot coordinates?",
      "Start at the origin (0, 0).",
      "Go across to the x-value.",
      "Then go up to the y-value.",
      "Write (x, y) with brackets and a comma."),
    W("Plot",
      "Plot (6, 2).",
      [("6 across", ""), ("2 up", "")],
      "the point (6, 2)"),
    W("On an axis",
      "Where is (0, 5)?",
      [("0 across", ""), ("5 up", "")],
      "on the y-axis"),
    W("Fourth vertex",
      "A square has vertices (2, 1), (5, 1), (5, 4). Fourth?",
      [("same x as (2, 1), same y as (5, 4)", "")],
      "(2, 4)"),
    W("Order matters",
      "(3, 1) and (1, 3) are…",
      [("3 across 1 up vs 1 across 3 up", "")],
      "different points"),
    Y("Vertex",
      pt("m5u18s1t03", "Rectangle (0, 0), (4, 0), (4, 2). Fourth vertex?", 0, 2, "", "(0, 2).")),
    ER("Swapping x and y",
       "Point 5 across and 3 up.",
       ["(3, 5)"],
       0,
       "Across comes first: (5, 3).",
       [("(5, 3)", "")],
       "Find the first wrong line.", id="m5u18s1t04"),
    X("Going up before across",
      "x then y: 'along the corridor, then up the stairs'."),
    T("Real life",
      "Maps, computer screens (pixels) and board games like chess use coordinates."),
    K("What to remember",
      "(x, y): across, then up.",
      "Origin = (0, 0).",
      "Order matters.",
      "Use coordinates to find missing vertices."),
    stops=[
        (0, pt("m5u18s1k01", "The treasure T is 5 squares across and 3 squares up from the corner. Write its position as coordinates.", 5, 3, "Across comes first, then up. Put the two numbers in brackets with a comma between them.", "5 across and 3 up: (5, 3).", mis=[[["(3, 5)"], "Across comes first, then up."]], fig={'kind': 'coord', 'x': [0, 8], 'y': [0, 6], 'points': [{'x': 5, 'y': 3, 'l': 'T'}]})),
        (4, mcq("m5u18s1k02", "First number in (x, y) is…", [("across", True, ""), ("up", False, "")], "", "")),
        (9, mcq("m5u18s1k03", "(0, 5) is on the…", [("y-axis", True, ""), ("x-axis", False, "")], "", "")),
        (14, pt("m5u18s1k04", "Quick check: a square has corners at (2, 1), (5, 1) and (5, 4). Where is the fourth corner? Write it like (3, 6).", 2, 4, "Draw the three corners. Which corner of the square is missing?", "It is above (2, 1) and as high as (5, 4): (2, 4).")),
    ],
    practice={
        "req": [
            pt("m5u18s1r01", "3 across, 7 up?", 3, 7, "", "", obj="O1"),
            pt("m5u18s1r02", "6 across, 0 up?", 6, 0, "", "", obj="O1"),
            mcq("m5u18s1r03", "(4, 1): how far up?", [("1", True, ""), ("4", False, "")], "", "", obj="O1"),
            pt("m5u18s1r04", "The origin?", 0, 0, "", "", obj="O1"),
            mcq("m5u18s1r05", "(7, 0) is on the…", [("x-axis", True, ""), ("y-axis", False, "")], "", "", obj="O1"),
            pt("m5u18s1r06", "Rectangle (1, 2), (6, 2), (6, 5). Fourth?", 1, 5, "", "", obj="O1"),
            mcq("m5u18s1r07", "Are (2, 6) and (6, 2) the same point?", [("no", True, ""), ("yes", False, "")], "", "", obj="O1"),
            pt("m5u18s1r08", "Square (0, 0), (3, 0), (0, 3). Fourth?", 3, 3, "", "", obj="O1"),
        ],
        "prac": [
            pt("m5u18s1p01", "Midpoint of (2, 4) and (6, 4)?", 4, 4, "", "", obj="O1"),
            num("m5u18s1p02", "Distance from (1, 3) to (8, 3) in squares?", 7, "", "", obj="O1"),
            pt("m5u18s1p03", "Square (1, 1), (4, 1), (4, 4). Fourth?", 1, 4, "", "", obj="O1"),
            explain("m5u18s1p04", "Explain how to plot (3, 5).", [("across 3 first", ["across|along|x|right"]), ("up 5", ["up|y"])], 2, "Start at (0, 0), go 3 across, then 5 up.", "", obj="O1"),
            num("m5u18s1p05", "Side length of the square (1, 1), (4, 1), (4, 4), (1, 4)?", 3, "", "", obj="O1"),
            num("m5u18s1p06", "Perimeter of rectangle (0, 0), (5, 0), (5, 2), (0, 2)?", 14, "", "", obj="O1"),
            mcq("m5u18s1p07", "Which point is on the line through (0, 3) and (6, 3)?", [("(4, 3)", True, ""), ("(3, 4)", False, "")], "", "", obj="O1"),
            pt("m5u18s1p08", "A is (2, 2). B is 4 right of A. B?", 6, 2, "", "", obj="O1"),
        ],
        "adv": [
            pt("m5u18s1a01", "* Advanced. Parallelogram (0, 0), (4, 0), (5, 2). Fourth vertex to the left?", 1, 2, "", "", diff="VH", obj="O1"),
            num("m5u18s1a02", "* Advanced. Area of rectangle (2, 1), (7, 1), (7, 4), (2, 4)?", 15, "5 × 3.", "", diff="H", obj="O1"),
            explain("m5u18s1a03", "* Advanced. Points (1, 1), (3, 3), (5, 5) – what do you notice? Give the next point.", [("same x and y / diagonal", ["same|equal|diagonal|line"]), ("(7, 7)", ["7, ?7"])], 2, "x = y, they lie on a straight diagonal line; next (7, 7).", "", diff="H", obj="O1"),
        ],
        "more": [
            pt("m5u18s1m01", "1 across, 1 up?", 1, 1, "", "", obj="O1"),
            pt("m5u18s1m02", "4 across, 2 up?", 4, 2, "", "", obj="O1"),
            pt("m5u18s1m03", "0 across, 3 up?", 0, 3, "", "", obj="O1"),
            mcq("m5u18s1m04", "(5, 2): how far across?", [("5", True, ""), ("2", False, "")], "", "", obj="O1"),
            pt("m5u18s1m05", "8 across, 8 up?", 8, 8, "", "", obj="O1"),
            mcq("m5u18s1m06", "Coordinates are written…", [("(x, y)", True, ""), ("(y, x)", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 18.2 Translation
# =====================================================================================================
NOTES[(18, "18.2")] = L(
    H("Moving a game piece",
      "In a computer game a block slides **3 squares right** and **2 squares down**. It does not turn or flip.",
      "Where does each corner end up? Think about it before you read on."),
    R("Coordinates",
      "(x, y): across then up.",
      qq=pt("m5u18s2t01", "3 right of (1, 4)?", 4, 4, "", "(4, 4).")),
    I("Translation",
      "A **translation** slides a shape. Every point moves the **same distance in the same direction**. The shape stays the same size and the same way round.",
      fig=CO([0, 9], [0, 7], polys=[P([[1, 4], [3, 4], [3, 6], [1, 6]], "A"), P([[4, 2], [6, 2], [6, 4], [4, 4]], "B")]),
      then=["Square A moves **3 right, 2 down** to square B: (1, 4) → (4, 2)."]),
    I("Translating coordinates",
      table=[["Move", "Change", "Example: (2, 5)"], ["right", "add to x", "3 right → (5, 5)"], ["left", "subtract from x", "1 left → (1, 5)"], ["up", "add to y", "2 up → (2, 7)"], ["down", "subtract from y", "4 down → (2, 1)"]]),
    Y("Translate",
      pt("m5u18s2t02", "Translate (2, 5) 1 right and 3 down.", 3, 2, "", "(3, 2).")),
    M("How do I translate a shape?",
      "Translate one vertex at a time.",
      "Right/left changes x; up/down changes y.",
      "Plot the new vertices and join them.",
      "Check the shape has not turned or changed size."),
    W("A point",
      "(4, 1) moves 2 left, 5 up.",
      [("x: 4 − 2 = 2", ""), ("y: 1 + 5 = 6", "")],
      "(2, 6)"),
    W("A triangle",
      "Triangle (1, 1), (3, 1), (1, 4) moves 4 right.",
      [("add 4 to each x", "")],
      "(5, 1), (7, 1), (5, 4)"),
    W("Describe",
      "(2, 3) moves to (6, 1).",
      [("x +4 → 4 right", ""), ("y −2 → 2 down", "")],
      "4 right, 2 down"),
    W("Is it a translation?",
      "A shape is flipped over a line.",
      [("not same way round", "")],
      "no – that is a reflection"),
    Y("Describe",
      mcq("m5u18s2t03", "(1, 1) moves to (1, 5). The translation?", [("4 up", True, ""), ("4 right", False, "")], "", "")),
    ER("Adding when moving down",
       "(3, 6) moves 2 down.",
       ["(3, 8)"],
       0,
       "Down subtracts from y: (3, 4).",
       [("(3, 4)", "")],
       "Find the first wrong line.", id="m5u18s2t04"),
    X("Mixing up the direction of change",
      "Down → y gets smaller; left → x gets smaller."),
    T("Real life",
      "Animations, video games and tiling patterns (wallpaper, floors) use translations."),
    K("What to remember",
      "Translation = slide; same size, same way round.",
      "Right +x, left −x, up +y, down −y.",
      "Translate each vertex."),
    stops=[
        (0, mcq("m5u18s2k01", "Before you go on: does the block change size?", [("no", True, ""), ("yes", False, "")], "", "")),
        (4, pt("m5u18s2k02", "The point (1, 4) moves 3 right and 2 down. Where does it go?", 4, 2, "Right changes the first number, down changes the second number.", "1 + 3 = 4 and 4 − 2 = 2: (4, 2).")),
        (9, pt("m5u18s2k03", "The point (4, 1) moves 2 left and 5 up. Where does it go?", 2, 6, "Left takes away from x. Up adds to y.", "4 − 2 = 2 and 1 + 5 = 6: (2, 6).")),
        (14, pt("m5u18s2k04", "Quick check: the point (3, 6) moves 2 down. Where does it go?", 3, 4, "Does y get bigger or smaller when a point moves down?", "x stays 3, and 6 − 2 = 4: (3, 4).")),
    ],
    practice={
        "req": [
            pt("m5u18s2r01", "(2, 2) moves 3 right?", 5, 2, "", "", obj="O2"),
            pt("m5u18s2r02", "(5, 4) moves 2 left?", 3, 4, "", "", obj="O2"),
            pt("m5u18s2r03", "(1, 1) moves 4 up?", 1, 5, "", "", obj="O2"),
            pt("m5u18s2r04", "(6, 7) moves 3 down?", 6, 4, "", "", obj="O2"),
            pt("m5u18s2r05", "(3, 2) moves 1 right, 1 up?", 4, 3, "", "", obj="O2"),
            pt("m5u18s2r06", "(8, 5) moves 5 left, 5 down?", 3, 0, "", "", obj="O2"),
            mcq("m5u18s2r07", "In a translation the shape…", [("slides without turning", True, ""), ("turns", False, "")], "", "", obj="O2"),
            mcq("m5u18s2r08", "(2, 3) → (2, 7) is…", [("4 up", True, ""), ("4 down", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            mcq("m5u18s2p01", "(5, 6) → (1, 4) is…", [("4 left, 2 down", True, ""), ("4 right, 2 up", False, "")], "", "", obj="O2"),
            pt("m5u18s2p02", "A square vertex (2, 3) moves 3 right, 1 down. New vertex?", 5, 2, "", "", obj="O2"),
            pt("m5u18s2p03", "Triangle (0, 0), (2, 0), (0, 3) moves 2 up. New position of (0, 3)?", 0, 5, "", "", obj="O2"),
            explain("m5u18s2p04", "Explain how you know (1, 2) → (4, 2) is a translation of 3 right.", [("x up by 3", ["x|3|across"]), ("y same", ["same|no change|y"])], 2, "x increases by 3 and y stays the same, so it moved 3 right.", "", obj="O2"),
            pt("m5u18s2p05", "After moving 2 right and 3 up a point is at (5, 6). Where was it?", 3, 3, "Undo the move.", "", obj="O2"),
            mcq("m5u18s2p06", "Which can a translation change?", [("position", True, ""), ("size", False, ""), ("angles", False, "")], "", "", obj="O2"),
            num("m5u18s2p07", "A shape is translated 4 right. How far does each vertex move (squares)?", 4, "", "", obj="O2"),
            pt("m5u18s2p08", "(7, 1) moves 6 left, 6 up?", 1, 7, "", "", obj="O2"),
        ],
        "adv": [
            mcq("m5u18s2a01", "* Advanced. 3 right then 2 down, then 1 left then 4 up. One translation?", [("2 right, 2 up", True, ""), ("4 right, 6 up", False, "")], "", "", diff="H", obj="O2"),
            pt("m5u18s2a02", "* Advanced. Rectangle (1, 1), (4, 1), (4, 3), (1, 3) moves so (1, 1) goes to (3, 4). New position of (4, 3)?", 6, 6, "2 right, 3 up.", "", diff="H", obj="O2"),
            explain("m5u18s2a03", "* Advanced. Can a translation move (2, 3) to (3, 2) and (4, 3) to (5, 3) at the same time? Explain.", [("no", ["\\bno\\b|not|can't|cannot"]), ("different moves", ["different|same|move"])], 2, "No – the first moves 1 right 1 down, the second only 1 right; in a translation every point moves the same.", "", diff="VH", obj="O2"),
        ],
        "more": [
            pt("m5u18s2m01", "(1, 1) moves 1 right?", 2, 1, "", "", obj="O2"),
            pt("m5u18s2m02", "(3, 3) moves 1 up?", 3, 4, "", "", obj="O2"),
            pt("m5u18s2m03", "(5, 5) moves 2 left?", 3, 5, "", "", obj="O2"),
            pt("m5u18s2m04", "(4, 4) moves 4 down?", 4, 0, "", "", obj="O2"),
            mcq("m5u18s2m05", "Up changes the…", [("y-coordinate", True, ""), ("x-coordinate", False, "")], "", "", obj="O2"),
            mcq("m5u18s2m06", "A translation keeps the shape the same…", [("size", True, ""), ("place", False, "")], "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the given points only ----
from maths_notes_v4.pic_primary import hand
_g = lambda pts, X=8, Y=7, poly=None: dict({"kind": "coord", "x": [0, X], "y": [0, Y], "points": [{"x": x, "y": y, "l": l} for x, y, l in pts]}, **({"polys": [{"pts": poly}]} if poly else {}))
hand(NOTES, {
    "s1p08": _g([(2, 2, "A")]), "s2p02": _g([(2, 3, "(2, 3)")]), "s2p05": _g([(5, 6, "(5, 6)")]),
    "s1a01": _g([(0, 0, ""), (4, 0, ""), (5, 2, "")]), "s1p07": _g([(0, 3, "(0, 3)"), (6, 3, "(6, 3)")]),
    "s2a02": _g([(3, 4, "(3, 4)")], 8, 7, [[1, 1], [4, 1], [4, 3], [1, 3]]),
})
