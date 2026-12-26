# -*- coding: utf-8 -*-
"""Stage 6 · Unit 11 3D shapes – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SOLID = lambda s, **k: dict({"kind": "solid", "solid": s}, **k)
CELLS = lambda cells, cols, rows, **k: dict({"kind": "cells", "cells": cells, "cols": cols, "rows": rows, "grid": True}, **k)

# =====================================================================================================
# 11.1 Shapes and nets
# =====================================================================================================
NOTES[(11, "11.1")] = L(
    H("Gift box",
      "You want to make a box for a present by cutting **one flat piece of card** and folding it up.",
      "What shape should the flat piece be? Is there only one way? Think about it before you read on."),
    R("3D shapes",
      "A cube has 6 square faces, 12 edges and 8 vertices.",
      qq=num("m6u11s1t01", "How many faces does a cuboid have?", 6, "", "6.")),
    I("Nets",
      "A **net** is a flat shape that folds up to make a 3D shape. A cube has **11 different nets** – for example a cross shape.",
      fig=CELLS([[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], 4, 3),
      table=[["Shape", "Faces in the net"], ["cube", "6 squares"], ["cuboid", "6 rectangles (3 pairs)"], ["triangular prism", "2 triangles + 3 rectangles"], ["square-based pyramid", "1 square + 4 triangles"]]),
    I("Nets and surface area",
      "The **surface area** of a 3D shape is the total area of its net.",
      "A cube with edges 3 cm: each face 9 cm², 6 faces → **54 cm²** of card.",
      "**Compound** 3D shapes are made by joining simple ones (e.g. a cuboid with a pyramid on top, like a house)."),
    Y("Net",
      mcq("m6u11s1t02", "A net with 1 square and 4 triangles makes a …", [("square-based pyramid", True, ""), ("cube", False, "")], "", "")),
    M("How do I check a net?",
      "Count the faces – does it match the 3D shape?",
      "Check opposite faces will not overlap when folded.",
      "Imagine folding one face at a time around a base.",
      "Surface area = total area of all faces in the net."),
    W("Cuboid surface area",
      "Cuboid 4 cm × 3 cm × 2 cm.",
      [("2 × (12 + 8 + 6)", ""), ("2 × 26 = 52", "")],
      "52 cm²"),
    W("Not a net",
      "Six squares in a 2 × 3 rectangle.",
      [("folding makes faces overlap; no lid/base pair", "")],
      "not a net of a cube"),
    W("Prism",
      "A triangular prism net has how many faces?",
      [("2 triangles + 3 rectangles", "")],
      "5"),
    W("Compound shape",
      "A cube with a square-based pyramid on top: number of faces?",
      [("cube's top face is hidden", ""), ("5 squares + 4 triangles = 9", "")],
      "9"),
    Y("Surface area",
      num("m6u11s1t03", "Surface area of a cube with edge 2 cm (cm²)?", 24, "", "24.")),
    ER("Counted only visible faces",
       "Surface area of a 5 cm cube.",
       ["you can see 3 faces: 3 × 25 = 75 cm²"],
       0,
       "Include all 6 faces: 6 × 25 = 150 cm².",
       [("6 × 25 = 150", "")],
       "Find the first wrong line.", id="m6u11s1t04"),
    X("Forgetting hidden faces",
      "The net shows every face."),
    T("Real life",
      "Packaging designers draw nets to cut boxes from card with as little waste as possible."),
    K("What to remember",
      "A net folds into a 3D shape.",
      "Count faces and check for overlaps.",
      "Surface area = area of the net.",
      "Compound shapes join simple shapes."),
    stops=[
        (0, mcq("m6u11s1k01", "Before you go on: is there only one net of a cube?", [("No – there are 11", True, ""), ("Yes", False, "")], "", "")),
        (4, num("m6u11s1k02", "Faces in a triangular prism net?", 5, "", "")),
        (9, num("m6u11s1k03", "A cube has edges of 3 cm. What is its surface area, in cm²?", 54, "A cube has 6 equal faces. How big is one of them?", "One face is 3 × 3 = 9 cm², and 6 × 9 = 54 cm².", errs=[(9, "That is only one face. A cube has 6."), (27, "That is 3 × 3 × 3, the volume. Add the areas of the 6 faces.")])),
        (14, num("m6u11s1k04", "Quick check: square pyramid faces?", 5, "", "")),
    ],
    practice={
        "req": [
            num("m6u11s1r01", "Vertices of a cube?", 8, "", "", obj="O1"),
            num("m6u11s1r02", "Edges of a cube?", 12, "", "", obj="O1"),
            num("m6u11s1r03", "Faces of a triangular prism?", 5, "", "", obj="O1"),
            num("m6u11s1r04", "Triangles in a square-based pyramid net?", 4, "", "", obj="O1"),
            num("m6u11s1r05", "Surface area of a cube with edge 4 cm?", 96, "", "", obj="O1"),
            num("m6u11s1r06", "Cuboid 2 × 2 × 5. Surface area?", 48, "8 + 20 + 20.", "", obj="O1"),
            mcq("m6u11s1r07", "A net of a cuboid has …", [("6 rectangles", True, ""), ("4 rectangles", False, "")], "", "", obj="O1"),
            mcq("m6u11s1r08", "A net is …", [("a flat shape that folds into a 3D shape", True, ""), ("a 3D shape", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m6u11s1p01", "Cuboid 5 × 3 × 2. Surface area?", 62, "2 × (15 + 10 + 6).", "", obj="O1"),
            num("m6u11s1p02", "Two cubes (edge 1) side by side make a cuboid. Surface area?", 10, "", "", obj="O1"),
            mcq("m6u11s1p03", "Which is a net of a cube?", [("a cross of 6 squares", True, ""), ("a straight row of 6 squares", False, "")], "", "", obj="O1"),
            explain("m6u11s1p04", "Explain why a row of 6 squares in a line is not a net of a cube.", [("overlap / wrap round", ["overlap|wrap|go round|same place"]), ("no top and bottom", ["top|bottom|lid|base"])], 2, "Folding a straight row wraps round so faces overlap; there are no squares to make the top and bottom.", "", obj="O1"),
            num("m6u11s1p05", "A house shape: cuboid with a triangular prism roof. Faces in total? (prism sits on the top face)", 9, "5 + 4.", "", obj="O1"),
            num("m6u11s1p06", "Card for a cube box with edge 10 cm (cm²)?", 600, "", "", obj="O1"),
            mcq("m6u11s1p07", "Faces opposite each other in a cube net are …", [("never next to each other in the net", True, ""), ("always touching", False, "")], "", "", obj="O1"),
            num("m6u11s1p08", "Surface area of an open box (no lid) 4 × 4 × 2?", 48, "16 + 4 × 8.", "", obj="O1"),
        ],
        "adv": [
            num("m6u11s1a01", "* Advanced. A cube has surface area 150 cm². Edge length?", 5, "", "", diff="H", obj="O1"),
            num("m6u11s1a02", "* Advanced. 8 small cubes (edge 1) make a 2 × 2 × 2 cube. Surface area of the big cube?", 24, "", "", diff="H", obj="O1"),
            explain("m6u11s1a03", "* Advanced. Two cuboids have the same volume. Can they have different surface areas? Give an example.", [("yes", ["\\byes\\b"]), ("example", ["\\d"])], 2, "Yes: 1 × 1 × 8 (surface 34) and 2 × 2 × 2 (surface 24) both have volume 8.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m6u11s1m01", "Faces of a cube?", 6, "", "", obj="O1"),
            num("m6u11s1m02", "Faces of a square pyramid?", 5, "", "", obj="O1"),
            num("m6u11s1m03", "Cube edge 1. Surface area?", 6, "", "", obj="O1"),
            num("m6u11s1m04", "Different nets of a cube?", 11, "", "", obj="O1"),
            mcq("m6u11s1m05", "Triangular prism net has … triangles", [("2", True, ""), ("3", False, "")], "", "", obj="O1"),
            num("m6u11s1m06", "Cube edge 3. Area of one face?", 9, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 11.2 Capacity and volume
# =====================================================================================================
NOTES[(11, "11.2")] = L(
    H("Fish tank",
      "A fish tank is a cuboid **50 cm long, 30 cm wide and 40 cm tall**. It is filled with water to **30 cm** deep.",
      "How much space does the tank take up? How much water is in it? Are these the same thing? Think about it before you read on."),
    R("Litres and millilitres",
      "1 litre = 1000 mL.",
      qq=num("m6u11s2t01", "2.5 L in mL?", 2500, "", "2500.")),
    I("Volume",
      "**Volume** is the amount of **space a 3D shape takes up**, measured in cubes: cm³, m³.",
      "Cuboid: **volume = length × width × height**. Tank: 50 × 30 × 40 = **60 000 cm³**.",
      fig=SOLID("cuboid", a="50 cm", b="30 cm", c="40 cm")),
    I("Capacity",
      "**Capacity** is **how much a container can hold** (usually liquid), measured in mL and L.",
      "Link: **1 cm³ = 1 mL**, so 1000 cm³ = 1 L. The tank's capacity is 60 000 cm³ = **60 L**.",
      "Water 30 cm deep: 50 × 30 × 30 = 45 000 cm³ = **45 L** – that's the volume of water, not the capacity of the tank."),
    Y("Volume",
      num("m6u11s2t02", "Volume of a cuboid 6 cm × 4 cm × 5 cm (cm³)?", 120, "", "120.")),
    M("How do I work with volume and capacity?",
      "Volume of a cuboid = l × w × h (in cubes).",
      "Capacity = how much it holds (mL, L).",
      "1 cm³ = 1 mL; 1000 cm³ = 1 L.",
      "Read questions carefully: full container or part-filled?"),
    W("Counting cubes",
      "A cuboid of cubes: 5 long, 3 wide, 2 high.",
      [("5 × 3 = 15 per layer", ""), ("2 layers → 30", "")],
      "30 cubes"),
    W("Capacity in litres",
      "A box 20 cm × 10 cm × 10 cm. Capacity?",
      [("2000 cm³", ""), ("2 L", "")],
      "2 L"),
    W("Missing length",
      "Volume 72 cm³, length 6 cm, width 3 cm. Height?",
      [("6 × 3 = 18", ""), ("72 ÷ 18 = 4", "")],
      "4 cm"),
    W("Part full",
      "A 2 L jug is ¾ full. How many mL?",
      [("¾ of 2000 = 1500", "")],
      "1500 mL"),
    Y("Capacity",
      num("m6u11s2t03", "A container holds 3500 cm³. Capacity in litres?", 3.5, "", "3.5.")),
    ER("Confused capacity and contents",
       "The tank (60 L) has water 30 cm deep (of 40 cm).",
       ["the tank's capacity is now 45 L"],
       0,
       "Capacity doesn't change – it is still 60 L. 45 L is the volume of water in it.",
       [("capacity 60 L; water 45 L", "")],
       "Find the first wrong line.", id="m6u11s2t04"),
    X("Mixing up capacity and the amount inside",
      "Capacity = how much it CAN hold."),
    T("Real life",
      "Fuel tanks, bottles and swimming pools have capacities; boxes and rooms have volumes."),
    K("What to remember",
      "Volume = space taken up (cm³, m³).",
      "Capacity = amount a container can hold (mL, L).",
      "Cuboid volume = l × w × h.",
      "1 cm³ = 1 mL."),
    stops=[
        (0, mcq("m6u11s2k01", "Before you go on: are space taken up and water inside the same?", [("No", True, ""), ("Yes", False, "")], "", "")),
        (4, num("m6u11s2k02", "A fish tank is 50 cm long, 40 cm wide and 30 cm high. What is its volume, in cm³?", 60000, "Volume = length × width × height.", "50 × 40 × 30 = 60 000 cm³.", errs=[(120, "That is 50 + 40 + 30. Multiply the three lengths."), (2000, "That is only the bottom of the tank. Multiply by the height, too.")])),
        (9, num("m6u11s2k03", "The water in a fish tank is 50 cm long, 40 cm wide and 22.5 cm high. That is 45 000 cm³. How many litres is it?", 45, "1 litre is 1000 cm³.", "45 000 ÷ 1000 = 45 litres.", errs=[(45000, "Those are cm³. 1000 cm³ make 1 litre."), (450, "Divide by 1000, not by 100.")])),
        (14, num("m6u11s2k04", "Quick check: how many litres is 1000 cm³?", 1, "1000 cm³ is the same as 1000 ml. How many litres is that?", "1000 cm³ holds 1000 ml, and that is 1 litre.", errs=[(1000, "That is the number of millilitres. How many litres is it?")])),
    ],
    practice={
        "req": [
            num("m6u11s2r01", "Cuboid 3 × 4 × 5. Volume?", 60, "", "", obj="O2"),
            num("m6u11s2r02", "Cube edge 6 cm. Volume?", 216, "", "", obj="O2"),
            num("m6u11s2r03", "500 cm³ in mL?", 500, "", "", obj="O2"),
            num("m6u11s2r04", "4000 cm³ in L?", 4, "", "", obj="O2"),
            num("m6u11s2r05", "Layers of 12 cubes, 4 layers. Cubes?", 48, "", "", obj="O2"),
            mcq("m6u11s2r06", "Unit for capacity?", [("litres", True, ""), ("cm²", False, "")], "", "", obj="O2"),
            num("m6u11s2r07", "Volume 40, length 5, width 2. Height?", 4, "", "", obj="O2"),
            num("m6u11s2r08", "Half of a 1.5 L bottle in mL?", 750, "", "", obj="O2"),
        ],
        "prac": [
            num("m6u11s2p01", "Box 25 cm × 20 cm × 10 cm. Capacity (L)?", 5, "", "", obj="O2"),
            num("m6u11s2p02", "A pool 10 m × 5 m × 2 m. Volume (m³)?", 100, "", "", obj="O2"),
            num("m6u11s2p03", "How many 250 mL cups fill a 3 L jug?", 12, "", "", obj="O2"),
            explain("m6u11s2p04", "Explain the difference between the volume of a box and its capacity.", [("volume = space it takes up", ["space|takes up|size"]), ("capacity = how much it holds", ["hold|inside|contain"])], 2, "Volume is how much space the box takes up; capacity is how much it can hold inside.", "", obj="O2"),
            num("m6u11s2p05", "A tank 40 × 30 × 50 cm is filled to 20 cm. Water (L)?", 24, "40 × 30 × 20 = 24 000 cm³.", "", obj="O2"),
            num("m6u11s2p06", "How many 1 cm cubes fit in a box 5 × 5 × 4?", 100, "", "", obj="O2"),
            mcq("m6u11s2p07", "Larger?", [("2 L", True, ""), ("1900 cm³", False, "")], "", "", obj="O2"),
            num("m6u11s2p08", "A cuboid 8 × 5 × h has volume 120. h?", 3, "", "", obj="O2"),
        ],
        "adv": [
            num("m6u11s2a01", "* Advanced. A cube has volume 64 cm³. Edge?", 4, "", "", diff="H", obj="O2"),
            num("m6u11s2a02", "* Advanced. A 60 L tank (50 × 30 × 40 cm) has 45 L in it. A 3 L bucket is added. New depth (cm)?", 32, "48 000 ÷ 1500.", "", diff="VH", obj="O2"),
            explain("m6u11s2a03", "* Advanced. Give two different cuboids with volume 24 cm³.", [("two triples", ["\\d.*\\d.*\\d"])], 1, "e.g. 2 × 3 × 4 and 1 × 4 × 6.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m6u11s2m01", "Cube edge 2. Volume?", 8, "", "", obj="O2"),
            num("m6u11s2m02", "Cuboid 2 × 3 × 4?", 24, "", "", obj="O2"),
            num("m6u11s2m03", "1 L in mL?", 1000, "", "", obj="O2"),
            num("m6u11s2m04", "2000 mL in L?", 2, "", "", obj="O2"),
            num("m6u11s2m05", "1 cm³ in mL?", 1, "", "", obj="O2"),
            num("m6u11s2m06", "Cuboid 10 × 10 × 10 cm in L?", 1, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): cuboids labelled with the given edges ('?' for the one asked) ----
from maths_notes_v4.pic_primary import hand, BARS, S
_cb = lambda a, b, c: {"kind": "solid", "solid": "cuboid", "labels": {"a": a, "b": b, "c": c}}
hand(NOTES, {
    "s1p02": _cb("2", "1", "1"), "s1m03": _cb("1", "1", "1"), "s1m06": _cb("3", "3", "3"), "s2r02": _cb("6 cm", "6 cm", "6 cm"),
    "s2r07": _cb("5", "2", "?"), "s2p01": _cb("25 cm", "20 cm", "10 cm"), "s2p08": _cb("8", "5", "h"), "s2m02": _cb("2", "3", "4"),
    "s2m06": _cb("10 cm", "10 cm", "10 cm"), "s2a01": _cb("?", "?", "?"), "s1a02": _cb("2", "2", "2"), "s1a01": _cb("?", "?", "?"),
    "s2a02": _cb("50 cm", "30 cm", "40 cm"),
    "s2p03": BARS([{"label": "groups of 250 mL", "segs": [S("250 mL", 1), S("250 mL", 1), S("…", 3, 1)], "total": "3 L"}]),
    "s2r08": BARS([{"label": "", "segs": [S("?", 1, 1), S("", 1)], "total": "1.5 L"}]),
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps, tri_pts
add_figs(NOTES, {"m6u11s2p08": steps("m6u11s2p08", "A cuboid measures 8 cm by 5 cm by h cm. Its volume is 120 cm³. Find h. Show your working.", 3, [[40, 3]],
    ["8 × 5 = 40", "120 ÷ 40 = 3"], "Volume = length × width × height. Find the area of the base first.", "The base is 8 × 5 = 40 cm², so h = 120 ÷ 40 = 3 cm.",
    traps=[(107, "Volume is found by multiplying, so undo it by dividing, not subtracting.")], unit="cm", diff="M", obj="O2",
    fig={"kind": "solid", "solid": "cuboid", "labels": {"a": "8 cm", "b": "5 cm", "c": "h"}}),
  "m6u11s2p01": steps("m6u11s2p01", "A box measures 25 cm by 20 cm by 10 cm. What is its capacity in litres? Show your working.", 5, [[500, 5000, 5], [250, 5000, 5], [200, 5000, 5]],
    ["25 × 20 = 500", "500 × 10 = 5000 cm³", "5000 ÷ 1000 = 5 litres"], "Find the volume in cm³, then use 1000 cm³ = 1 litre.", "25 × 20 × 10 = 5000 cm³ = 5 litres.",
    traps=[(5000, "That is the volume in cm³. Change it to litres (1000 cm³ = 1 litre)."), (50, "Check: 1 litre is 1000 cm³, not 100 cm³.")], unit="L", diff="M", obj="O2",
    fig={"kind": "solid", "solid": "cuboid", "labels": {"a": "25 cm", "b": "20 cm", "c": "10 cm"}})})
