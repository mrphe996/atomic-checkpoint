# -*- coding: utf-8 -*-
"""Stage 5 · Unit 14 Area and perimeter – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain

NOTES = {}
# L-shape on a grid: 4 × 2 rectangle with a 2 × 2 block on top-left
LSHAPE = {"kind": "cells", "cells": [[i, j] for i in range(4) for j in (2, 3)] + [[i, j] for i in range(2) for j in (0, 1)], "cols": 4, "rows": 4, "grid": True}
RECT = {"kind": "cells", "cells": [[i, j] for i in range(5) for j in range(3)], "cols": 5, "rows": 3, "grid": True}

# =====================================================================================================
# 14.1 Perimeter
# =====================================================================================================
NOTES[(14, "14.1")] = L(
    H("Garden fence",
      "A rectangular vegetable garden is **6 m long** and **4 m wide**. Fencing is sold by the metre.",
      "How much fencing goes all the way round? Try it before you read on."),
    R("Rectangles",
      "Opposite sides of a rectangle are equal.",
      qq=num("m5u14s1t01", "A rectangle is 6 m by 4 m. Length of the other long side?", 6, "", "6 m.")),
    I("Perimeter",
      "The **perimeter** is the total distance around the outside of a shape. Add all the sides.",
      "Rectangle: P = length + width + length + width = **2 × (length + width)**.",
      then=["Garden: 2 × (6 + 4) = **20 m** of fencing."]),
    I("Compound shapes",
      "A **compound shape** is made of rectangles. Find any missing sides first, then add **all** the sides.",
      fig=LSHAPE,
      then=["Each square is 1 cm. Sides: 2, 2, 2, 2, 4, 4 → perimeter **16 cm**."]),
    Y("Rectangle",
      num("m5u14s1t02", "Perimeter of a 7 cm by 3 cm rectangle (cm)?", 20, "2 × (7 + 3).", "20 cm.")),
    M("How do I find a perimeter?",
      "Label every side, finding any missing lengths.",
      "Start at one corner and go round.",
      "Add all the sides (rectangle: 2 × (l + w)).",
      "Give the units."),
    W("Rectangle",
      "A rectangle 12 cm by 5 cm.",
      [("12 + 5 = 17", ""), ("× 2", "")],
      "34 cm"),
    W("Square",
      "A square with side 9 m.",
      [("4 × 9", "")],
      "36 m"),
    W("Missing side",
      "Rectangle perimeter 30 cm, length 10 cm. Width?",
      [("30 ÷ 2 = 15", ""), ("15 − 10", "")],
      "5 cm"),
    W("Compound",
      "An L-shape: sides 8, 3, 5, 4, 3, 7 (m).",
      [("8 + 3 + 5 + 4 + 3 + 7", "")],
      "30 m"),
    Y("Square",
      num("m5u14s1t03", "Perimeter of a square with side 6 cm?", 24, "", "24 cm.")),
    ER("Adding only two sides",
       "Perimeter of a 6 m by 4 m rectangle.",
       ["6 + 4 = 10 m"],
       0,
       "There are four sides: 6 + 4 + 6 + 4 = 20 m.",
       [("20 m", "")],
       "Find the first wrong line.", id="m5u14s1t04"),
    X("Adding only the two labelled sides",
      "Go all the way round – every side counts."),
    T("Real life",
      "Fences, picture frames, skirting boards and running tracks are all perimeters."),
    K("What to remember",
      "Perimeter = distance around.",
      "Rectangle: 2 × (l + w); square: 4 × side.",
      "Find missing sides in compound shapes.",
      "Units: cm, m."),
    stops=[
        (0, num("m5u14s1k01", "Before you go on: fencing for 6 m by 4 m (m)?", 20, "", "")),
        (4, num("m5u14s1k02", "Each side of a small square is 1 cm. What is the perimeter of the L-shape, in centimetres?", 16, "Go all the way round the outside. The shape has 6 sides.", "2 + 2 + 2 + 2 + 4 + 4 = 16 cm.", errs=[(12, "That is the area. Go round the outside edge.")], fig={'kind': 'cells', 'cells': [[0, 2], [0, 3], [1, 2], [1, 3], [2, 2], [2, 3], [3, 2], [3, 3], [0, 0], [0, 1], [1, 0], [1, 1]], 'cols': 4, 'rows': 4, 'grid': True})),
        (9, num("m5u14s1k03", "Perimeter of 12 cm by 5 cm (cm)?", 34, "", "")),
        (14, num("m5u14s1k04", "Quick check: square side 9 m – perimeter?", 36, "", "")),
    ],
    practice={
        "req": [
            num("m5u14s1r01", "Rectangle 5 cm by 2 cm. Perimeter?", 14, "", "", obj="O1"),
            num("m5u14s1r02", "Rectangle 10 m by 6 m. Perimeter?", 32, "", "", obj="O1"),
            num("m5u14s1r03", "Square side 8 cm. Perimeter?", 32, "", "", obj="O1"),
            num("m5u14s1r04", "Triangle sides 5, 6, 7 cm. Perimeter?", 18, "", "", obj="O1"),
            num("m5u14s1r05", "Rectangle 15 cm by 1 cm. Perimeter?", 32, "", "", obj="O1"),
            num("m5u14s1r06", "Square perimeter 20 cm. Side?", 5, "", "", obj="O1"),
            num("m5u14s1r07", "Rectangle 2.5 m by 1 m. Perimeter?", 7, "", "", obj="O1"),
            num("m5u14s1r08", "Regular hexagon side 3 cm. Perimeter?", 18, "", "", obj="O1"),
        ],
        "prac": [
            num("m5u14s1p01", "Rectangle perimeter 26 cm, length 8 cm. Width?", 5, "", "", obj="O1"),
            num("m5u14s1p02", "L-shape sides 6, 2, 4, 3, 2, 5 (cm). Perimeter?", 22, "", "", obj="O1"),
            num("m5u14s1p03", "Fence costs $4 per metre. Garden 9 m by 6 m. Cost?", 120, "Perimeter 30 m.", "", obj="O1"),
            explain("m5u14s1p04", "Two rectangles: 6 × 2 and 4 × 4. Do they have the same perimeter? Explain.", [("yes", ["\\byes\\b|same"]), ("16", ["16"])], 2, "Yes – 2 × (6 + 2) = 16 and 2 × (4 + 4) = 16.", "", obj="O1"),
            num("m5u14s1p05", "A square photo frame has perimeter 64 cm. Side?", 16, "", "", obj="O1"),
            num("m5u14s1p06", "A field 100 m by 50 m. Twice round – how far (m)?", 600, "", "", obj="O1"),
            mcq("m5u14s1p07", "Rectangle with perimeter 12 cm?", [("4 cm by 2 cm", True, ""), ("4 cm by 3 cm", False, "")], "", "", obj="O1"),
            num("m5u14s1p08", "Two 3 cm × 1 cm rectangles side by side make a 3 × 2 rectangle. Perimeter?", 10, "", "", obj="O1"),
        ],
        "adv": [
            num("m5u14s1a01", "* Advanced. A rectangle's length is twice its width; perimeter 24 cm. Length?", 8, "6 widths = 24.", "", diff="H", obj="O1"),
            explain("m5u14s1a02", "* Advanced. Find three different rectangles with whole-number sides and perimeter 16 cm.", [("three", ["1.{0,6}7|2.{0,6}6|3.{0,6}5|4.{0,6}4"])], 1, "1 × 7, 2 × 6, 3 × 5 (and 4 × 4).", "", diff="H", obj="O1"),
            num("m5u14s1a03", "* Advanced. A square of side 4 cm has a 1 cm square cut from one corner. New perimeter?", 16, "Cutting a corner square doesn't change it.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m5u14s1m01", "Rectangle 4 by 3. Perimeter?", 14, "", "", obj="O1"),
            num("m5u14s1m02", "Square side 5. Perimeter?", 20, "", "", obj="O1"),
            num("m5u14s1m03", "Triangle sides 3, 4, 5. Perimeter?", 12, "", "", obj="O1"),
            num("m5u14s1m04", "Rectangle 10 by 1. Perimeter?", 22, "", "", obj="O1"),
            num("m5u14s1m05", "Square side 10. Perimeter?", 40, "", "", obj="O1"),
            num("m5u14s1m06", "Rectangle 7 by 7. Perimeter?", 28, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 14.2 Area
# =====================================================================================================
NOTES[(14, "14.2")] = L(
    H("Carpet tiles",
      "A bedroom floor is **5 m by 3 m**. Carpet tiles are **1 m by 1 m**.",
      "How many tiles cover the floor? Is there a faster way than counting? Try it before you read on."),
    R("Arrays",
      "5 columns of 3 = 15.",
      qq=num("m5u14s2t01", "4 rows of 6?", 24, "", "24.")),
    I("Area",
      "**Area** is the amount of surface a shape covers, measured in **square units**: cm², m².",
      fig=RECT,
      then=["A 5 by 3 rectangle holds 5 × 3 = 15 squares. Rectangle: **Area = length × width**. The floor needs **15 tiles** (15 m²)."]),
    I("Shapes made from rectangles",
      "Split a compound shape into rectangles, find each area, then **add**.",
      fig=LSHAPE,
      then=["Top 2 × 2 = 4, bottom 4 × 2 = 8 → area **12 cm²**."]),
    Y("Rectangle",
      num("m5u14s2t02", "Area of 8 cm by 4 cm (cm²)?", 32, "", "32 cm².")),
    M("How do I find an area?",
      "Rectangle: length × width.",
      "Compound: split into rectangles (find missing sides).",
      "Find each area and add.",
      "Write square units: cm² or m²."),
    W("Rectangle",
      "A rug 3 m by 2 m.",
      [("3 × 2", "")],
      "6 m²"),
    W("Square",
      "A tile 9 cm by 9 cm.",
      [("9 × 9", "")],
      "81 cm²"),
    W("Missing side",
      "A rectangle has area 42 cm² and width 6 cm. Length?",
      [("42 ÷ 6", "")],
      "7 cm"),
    W("Compound",
      "An L-shape split into 6 × 2 and 3 × 4 rectangles.",
      [("12 + 12", "")],
      "24 cm²"),
    Y("Missing",
      num("m5u14s2t03", "Area 36 m², length 9 m. Width (m)?", 4, "", "4 m.")),
    ER("Mixing up area and perimeter",
       "Area of a 5 m by 3 m floor.",
       ["5 + 3 + 5 + 3 = 16 m²"],
       0,
       "That is the perimeter. Area = 5 × 3 = 15 m².",
       [("15 m²", "")],
       "Find the first wrong line.", id="m5u14s2t04"),
    X("Confusing area with perimeter",
      "Area covers the inside (×); perimeter goes round the edge (+)."),
    T("Real life",
      "Painters, carpet fitters and farmers work out areas to buy the right amount."),
    K("What to remember",
      "Area = surface covered, in square units.",
      "Rectangle: length × width.",
      "Compound shapes: split, then add.",
      "Missing side = area ÷ known side."),
    stops=[
        (0, num("m5u14s2k01", "A bedroom floor is 5 m long and 3 m wide. Each carpet tile is 1 m by 1 m. How many tiles cover the floor?", 15, "How many tiles are in one row? How many rows are there?", "3 rows of 5 tiles: 3 × 5 = 15.", errs=[(8, "That is 5 + 3. Think of rows of tiles."), (16, "That is the way round the floor. How many tiles lie on it?")])),
        (4, num("m5u14s2k02", "Each small square is 1 cm². What is the area of the L-shape, in cm²?", 12, "Cut the shape into two rectangles.", "2 × 2 = 4 and 4 × 2 = 8: 12 cm².", errs=[(16, "That is the way round the edge, or the whole grid. Count only the coloured squares.")], fig={'kind': 'cells', 'cells': [[0, 2], [0, 3], [1, 2], [1, 3], [2, 2], [2, 3], [3, 2], [3, 3], [0, 0], [0, 1], [1, 0], [1, 1]], 'cols': 4, 'rows': 4, 'grid': True})),
        (9, num("m5u14s2k03", "A square is 9 cm by 9 cm. What is its area, in cm²?", 81, "Length times width.", "9 × 9 = 81 cm².", errs=[(36, "That is 4 × 9, the perimeter."), (18, "That is 9 + 9. Multiply the length by the width.")])),
        (14, num("m5u14s2k04", "Quick check: area 42, width 6. Length?", 7, "", "")),
    ],
    practice={
        "req": [
            num("m5u14s2r01", "Area 6 cm by 4 cm?", 24, "", "", obj="O2"),
            num("m5u14s2r02", "Area 10 m by 7 m?", 70, "", "", obj="O2"),
            num("m5u14s2r03", "Area of a square side 5 cm?", 25, "", "", obj="O2"),
            num("m5u14s2r04", "Area 12 cm by 3 cm?", 36, "", "", obj="O2"),
            num("m5u14s2r05", "Area 48 cm², length 8 cm. Width?", 6, "", "", obj="O2"),
            num("m5u14s2r06", "Area of a square side 10 m?", 100, "", "", obj="O2"),
            mcq("m5u14s2r07", "Units for area:", [("cm²", True, ""), ("cm", False, "")], "", "", obj="O2"),
            num("m5u14s2r08", "Area 20 m by 5 m?", 100, "", "", obj="O2"),
        ],
        "prac": [
            num("m5u14s2p01", "L-shape: 5 × 2 and 3 × 3 rectangles. Area?", 19, "", "", obj="O2"),
            num("m5u14s2p02", "A wall 4 m by 3 m with a 1 m by 2 m door. Area to paint?", 10, "12 − 2.", "", obj="O2"),
            num("m5u14s2p03", "Square area 49 cm². Side?", 7, "", "", obj="O2"),
            explain("m5u14s2p04", "A 6 × 2 and a 4 × 3 rectangle. Which has the bigger area?", [("same 12", ["same|equal|12"])], 1, "Both have area 12 – they are equal.", "", obj="O2"),
            num("m5u14s2p05", "Floor 8 m by 5 m. Tiles 1 m² cost $3 each. Cost?", 120, "", "", obj="O2"),
            num("m5u14s2p06", "Rectangle 7 cm by 6 cm. Area?", 42, "", "", obj="O2"),
            mcq("m5u14s2p07", "Same area as 4 × 6?", [("3 × 8", True, ""), ("5 × 5", False, "")], "", "", obj="O2"),
            num("m5u14s2p08", "A garden 10 m by 6 m has a 4 m by 3 m pond. Grass area?", 48, "", "", obj="O2"),
        ],
        "adv": [
            num("m5u14s2a01", "* Advanced. A rectangle has perimeter 20 cm and length 6 cm. Area?", 24, "Width 4.", "", diff="H", obj="O2"),
            explain("m5u14s2a02", "* Advanced. Find two rectangles with area 24 cm² but different perimeters.", [("two pairs", ["1.{0,6}24|2.{0,6}12|3.{0,6}8|4.{0,6}6"])], 1, "e.g. 3 × 8 (P 22) and 4 × 6 (P 20).", "", diff="H", obj="O2"),
            num("m5u14s2a03", "* Advanced. A square's perimeter is 32 cm. Area?", 64, "Side 8.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m5u14s2m01", "Area 3 by 4?", 12, "", "", obj="O2"),
            num("m5u14s2m02", "Area 2 by 9?", 18, "", "", obj="O2"),
            num("m5u14s2m03", "Area square side 6?", 36, "", "", obj="O2"),
            num("m5u14s2m04", "Area 20, width 4. Length?", 5, "", "", obj="O2"),
            num("m5u14s2m05", "Area 1 by 15?", 15, "", "", obj="O2"),
            num("m5u14s2m06", "Area square side 3?", 9, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): shapes with the given lengths, '?' for the asked one (no counting grid) ----
from maths_notes_v4.pic_primary import hand, RECT
from maths_notes_v4.kit4 import tri_sides, reg_pts
_rc = lambda a, b, note=None: dict({"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3.5], [0, 3.5]], "s": [a, b, "", ""], "right": [0, 1, 2, 3]}, **({"note": note} if note else {}))
_sqr = lambda lab, note=None: dict({"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [lab, "", "", ""], "right": [0, 1, 2, 3]}, **({"note": note} if note else {}))
hand(NOTES, {
    "s1r04": {"kind": "shape", "pts": tri_sides(7, 6, 5), "s": ["7 cm", "6 cm", "5 cm"]}, "s1m03": {"kind": "shape", "pts": tri_sides(5, 4, 3), "s": ["5", "4", "3"]},
    "s1r08": {"kind": "shape", "pts": reg_pts(6), "s": ["3 cm"] * 6},
    "s1p01": _rc("8 cm", "?", "perimeter 26 cm"), "s1p03": RECT("9", "6", " m"), "s1p05": _sqr("?", "perimeter 64 cm"),
    "s1p08": {"kind": "shape", "pts": [[0, 0], [3, 0], [3, 1], [3, 2], [0, 2], [0, 1]], "s": ["3 cm", "1 cm", "1 cm", "3 cm", "1 cm", "1 cm"]},
    "s1a01": _rc("2w", "w", "perimeter 24 cm"), "s1a03": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 3], [3, 3], [3, 4], [0, 4]], "s": ["4 cm", "", "", "1 cm", "", "4 cm"]},
    "s1p02": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 2], [2, 2], [2, 5], [0, 5]], "s": ["6", "2", "4", "3", "2", "5"]},
    "s2r06": _sqr("10 m"), "s2p03": _sqr("?", "area 49 cm²"), "s2p06": RECT("7", "6", " cm"), "s2a01": _rc("6 cm", "?", "perimeter 20 cm"),
    "s2a03": _sqr("?", "perimeter 32 cm"), "s2m04": _rc("?", "4", "area 20"),
    "s2p01": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 2], [3, 2], [3, 5], [0, 5]], "s": ["5", "2", "", "3", "3", ""]},
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps
_fig = lambda i: next(q.get("fig") for les in NOTES.values() for l in les["practice"].values() for q in l if q["id"] == i)
add_figs(NOTES, {
  "m5u14s1p03": steps("m5u14s1p03", "Fence costs $4 per metre. A garden is 9 m by 6 m. How much does it cost to fence all the way round, in dollars? Show your working.", 120, [[30, 120], [15, 30, 120]],
    ["perimeter = 9 + 6 + 9 + 6 = 30 m", "30 × 4 = 120"], "Find the perimeter first, then multiply by the cost of 1 metre.", "The perimeter is 30 m, so the fence costs 30 × $4 = $120.",
    traps=[(216, "That uses the area (54). A fence goes round the edge: use the perimeter."), (60, "That is only two sides. Add all four sides.")], unit="$", diff="M", obj="O1", fig=_fig("m5u14s1p03")),
  "m5u14s2a01": steps("m5u14s2a01", "* Advanced. A rectangle has perimeter 20 cm and length 6 cm. What is its area (cm²)? Show your working.", 24, [[4, 24], [8, 4, 24]],
    ["20 − 12 = 8", "8 ÷ 2 = 4 (width)", "6 × 4 = 24"], "Use the perimeter to find the width first.", "The two lengths make 12 cm, so the two widths make 8 cm and each is 4 cm. Area = 6 × 4 = 24 cm².",
    traps=[(14, "14 is the length added to the width: multiply them for the area."), (84, "Find the width first: it is not 14 cm.")], unit="cm²", diff="H", obj="O2", fig=_fig("m5u14s2a01"))})
