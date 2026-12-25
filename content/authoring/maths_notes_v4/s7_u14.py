# -*- coding: utf-8 -*-
"""Stage 7 · Unit 14 Position and transformation – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
P = lambda pts, l=None, c=None: dict({"pts": pts}, **({"l": l} if l else {}), **({"c": c} if c else {}))

# =====================================================================================================
# 14.1 Maps and plans
# =====================================================================================================
NOTES[(14, "14.1")] = L(
    H("Planning a walk",
      "On a hiking map, the scale says **1 : 25 000**. The path from the car park to a waterfall measures **12 cm** on the map.",
      "How far is the real walk, in kilometres? Try it before you read on."),
    R("Converting lengths",
      "100 cm = 1 m and 1000 m = 1 km, so 100 000 cm = 1 km.",
      qq=num("m7u14s1t01", "Change 300 000 cm to km.", 3, "÷ 100 000.", "3 km.")),
    I("Scales",
      "A **scale** tells you how distances on a map or plan relate to real distances. It can be written in two ways:",
      table=[["Type", "Example", "Meaning"], ["in words", "1 cm represents 2 km", "every 1 cm on the map is 2 km in real life"], ["as a ratio", "1 : 25 000", "every 1 unit on the map is 25 000 of the same units in real life"]],
      then=["Map → real: **multiply** by the scale. Real → map: **divide**.",
            "Walk: 12 cm × 25 000 = 300 000 cm = **3 km**."]),
    I("Plans",
      "Architects draw **plans** of rooms and buildings to scale, e.g. 1 : 50 (1 cm on the plan = 50 cm = 0.5 m in real life).",
      "A room 10 cm by 7 cm on a 1 : 50 plan is 500 cm by 350 cm = **5 m by 3.5 m**."),
    Y("Map to real",
      num("m7u14s1t02", "Scale 1 cm represents 5 km. Two towns are 6.5 cm apart on the map. Real distance (km)?", 32.5, "Multiply.", "32.5 km.", errs=[(1.3, "Map → real: multiply by 5.")])),
    M("How do I use a scale?",
      "Measure on the map accurately (to the nearest mm).",
      "Map → real: multiply by the scale; real → map: divide.",
      "With a ratio scale, the answer is in the SAME units as the map – then convert to m or km.",
      "Check that the answer is sensible (a room is not 300 km long!)."),
    W("Ratio scale to km",
      "Scale 1 : 50 000. A road is 7 cm on the map. Real length?",
      [("7 × 50 000 = 350 000 cm", ""), ("÷ 100 → 3500 m", ""), ("÷ 1000 → 3.5 km", "")],
      "3.5 km"),
    W("Real to map",
      "A park is 600 m long. How long is it on a 1 : 10 000 map?",
      [("600 m = 60 000 cm", "same units"), ("60 000 ÷ 10 000 = 6 cm", "real → map: divide")],
      "6 cm"),
    W("A floor plan",
      "A plan uses 1 cm to represent 0.5 m. A kitchen is 4.4 m long. How long on the plan?",
      [("4.4 ÷ 0.5 = 8.8", "")],
      "8.8 cm"),
    W("Finding the scale",
      "A 2 km road is 4 cm on a map. Write the scale as a ratio 1 : n.",
      [("2 km = 200 000 cm", ""), ("4 cm : 200 000 cm", ""), ("÷ 4 → 1 : 50 000", "")],
      "1 : 50 000"),
    Y("Real to map",
      num("m7u14s1t03", "Scale 1 cm represents 20 m. A field is 150 m long. Length on the plan (cm)?", 7.5, "Divide.", "7.5 cm.", errs=[(3000, "Real → map: divide.")])),
    ER("Forgetting units",
       "Scale 1 : 20 000. 5 cm on the map. Real distance?",
       ["5 × 20 000 = 100 000", "So the distance is 100 000 km"],
       1,
       "With a ratio scale the answer is in cm (the map units): 100 000 cm = 1 km.",
       [("100 000 cm = 1000 m = 1 km", "")],
       "Find the first wrong line.", id="m7u14s1t04"),
    X("Mixing units",
      "Ratio scales use the same units: convert the answer from cm to m or km."),
    T("Real life",
      "Digital maps show a scale bar that changes as you zoom in and out."),
    K("What to remember",
      "Map → real: multiply by the scale; real → map: divide.",
      "1 : n means 1 unit represents n of the same unit.",
      "100 cm = 1 m; 100 000 cm = 1 km.",
      "Check that answers are sensible."),
    stops=[
        (0, num("m7u14s1k01", "Before you go on: 12 cm on a 1 : 25 000 map. Real distance (km)?", 3, "12 × 25 000 cm, then convert.", "3 km.")),
        (4, num("m7u14s1k02", "1 cm represents 4 km. 9 cm represents ? km", 36, "", "36.")),
        (9, num("m7u14s1k03", "1 : 100 plan. A wall is 3.6 cm on the plan. Real length (m)?", 3.6, "360 cm.", "3.6 m.")),
        (14, num("m7u14s1k04", "Quick check: 1 : 50 000. 2.5 km is ? cm on the map", 5, "", "5 cm.")),
    ],
    practice={
        "req": [
            num("m7u14s1r01", "1 cm represents 3 km. 8 cm represents ? km", 24, "", "24.", obj="O1"),
            num("m7u14s1r02", "1 cm represents 10 m. 4.5 cm represents ? m", 45, "", "45.", obj="O1"),
            num("m7u14s1r03", "1 cm represents 2 km. 15 km is ? cm on the map", 7.5, "", "7.5.", obj="O1"),
            num("m7u14s1r04", "1 : 100 000. 6 cm represents ? km", 6, "", "6.", obj="O1"),
            num("m7u14s1r05", "1 : 200 plan. 3 cm represents ? m", 6, "", "6.", obj="O1"),
            num("m7u14s1r06", "1 : 25 000. 4 cm represents ? km", 1, "", "1.", obj="O1"),
            num("m7u14s1r07", "1 cm represents 50 km. 375 km is ? cm", 7.5, "", "7.5.", obj="O1"),
            mcq("m7u14s1r08", "Which scale shows MORE detail?", [("1 : 1000", True, ""), ("1 : 100 000", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m7u14s1p01", "1 : 50 000. A lake is 3.2 km long. Length on the map (cm)?", 6.4, "", "6.4.", obj="O1"),
            num("m7u14s1p02", "A room is 8 cm × 6 cm on a 1 : 50 plan. Real area (m²)?", 12, "4 m × 3 m.", "12.", obj="O1"),
            num("m7u14s1p03", "A 450 m street is 9 cm on a plan. The scale is 1 cm represents ? m", 50, "", "50.", obj="O1"),
            num("m7u14s1p04", "1 : 20 000. A runner's loop is 18 cm on the map. Real length (km)?", 3.6, "", "3.6.", obj="O1"),
            explain("m7u14s1p05", "Explain what the scale 1 : 500 means on a plan.", [("1 unit on plan = 500 units real", ["500"]), ("e.g. 1 cm = 5 m", ["5 ?m|500 ?cm"])], 2, "1 cm on the plan represents 500 cm = 5 m in real life (any unit works the same way).", "", obj="O1"),
            num("m7u14s1p06", "A model car is built 1 : 18. The real car is 4.5 m long. Model length (cm)?", 25, "450 ÷ 18.", "25 cm.", obj="O1"),
            num("m7u14s1p07", "Two cities are 240 km apart. On a map they are 12 cm apart. 1 cm represents ? km", 20, "", "20.", obj="O1"),
            mcq("m7u14s1p08", "Write 1 cm represents 1 km as a ratio.", [("1 : 100 000", True, ""), ("1 : 1000", False, "1 km = 100 000 cm.")], "", "", obj="O1"),
        ],
        "adv": [
            num("m7u14s1a01", "* Advanced. On a 1 : 25 000 map a field is 2 cm × 4 cm. Real area in hectares (1 ha = 10 000 m²)?", 50, "500 m × 1000 m.", "500 000 m² = 50 ha.", diff="VH", obj="O1"),
            mcq("m7u14s1a02", "* Advanced. A plan at 1 : 100 is enlarged to 1 : 50. Lengths on the plan …", [("double", True, ""), ("halve", False, "")], "", "", diff="H", obj="O1"),
            num("m7u14s1a03", "* Advanced. Walking at 5 km/h, how many minutes to walk a route 10 cm long on a 1 : 25 000 map?", 30, "2.5 km.", "30 minutes.", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u14s1m01", "1 cm represents 5 km. 3 cm = ? km", 15, "", "15.", obj="O1"),
            num("m7u14s1m02", "1 cm represents 2 m. 7 cm = ? m", 14, "", "14.", obj="O1"),
            num("m7u14s1m03", "1 : 10 000. 4 cm = ? m", 400, "", "400.", obj="O1"),
            num("m7u14s1m04", "1 cm represents 25 km. 100 km = ? cm", 4, "", "4.", obj="O1"),
            num("m7u14s1m05", "1 : 50. 6 cm = ? m", 3, "", "3.", obj="O1"),
            num("m7u14s1m06", "1 : 200 000. 3 cm = ? km", 6, "", "6.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 14.2 Distance between two points
# =====================================================================================================
NOTES[(14, "14.2")] = L(
    H("A delivery robot",
      "A delivery robot in a warehouse can only move along the grid lines. It starts at **(−3, 2)** and must reach **(5, 2)**.",
      "How far does it travel? What if it then goes to (5, −4)? Try it before you read on.",
      fig=CO([-5, 6], [-5, 4], points=[{"x": -3, "y": 2, "l": "A"}, {"x": 5, "y": 2, "l": "B"}, {"x": 5, "y": -4, "l": "C"}], segs=[[-3, 2, 5, 2], [5, 2, 5, -4]])),
    R("Coordinates in four quadrants",
      "(x, y): x across (left is negative), y up (down is negative).",
      qq=mcq("m7u14s2t01", "In which quadrant is (−4, −1)?", [("bottom left", True, "Both negative."), ("top left", False, ""), ("bottom right", False, "")], "", "")),
    I("Points on a horizontal line",
      "If two points have the **same y-coordinate**, they lie on a horizontal line. The distance between them is the **difference of the x-coordinates**.",
      "A(−3, 2) to B(5, 2): 5 − (−3) = **8** units. Count it on the grid: 3 to the axis, then 5 more."),
    I("Points on a vertical line",
      "If two points have the **same x-coordinate**, the distance is the **difference of the y-coordinates**.",
      "B(5, 2) to C(5, −4): 2 − (−4) = **6** units. Total robot journey: 8 + 6 = **14** units.",
      "Always subtract the smaller from the larger, so the distance is positive."),
    Y("Horizontal",
      num("m7u14s2t02", "Find the distance from (−6, 1) to (2, 1).", 8, "Same y: subtract the x's.", "2 − (−6) = 8.", errs=[(4, "2 − (−6) = 2 + 6 = 8.")])),
    M("How do I find the distance between two points on a line parallel to an axis?",
      "Check which coordinate is the same: same y → horizontal; same x → vertical.",
      "Subtract the other coordinates: larger − smaller.",
      "Remember: subtracting a negative means adding.",
      "Check by counting squares on a sketch."),
    W("Vertical distance",
      "Find the distance from P(4, −7) to Q(4, 3).",
      [("same x = 4 → vertical", ""), ("3 − (−7) = 10", "")],
      "10 units"),
    W("A missing coordinate",
      "R is at (−2, 5). S is 9 units to the right of R. Find S.",
      [("to the right: add to x", ""), ("−2 + 9 = 7", ""), ("S = (7, 5)", "")],
      "(7, 5)"),
    W("A rectangle",
      "A rectangle has corners (−3, −2), (4, −2), (4, 3) and (−3, 3). Find its perimeter and area.",
      [("width: 4 − (−3) = 7", ""), ("height: 3 − (−2) = 5", ""), ("perimeter = 2(7 + 5) = 24", ""), ("area = 7 × 5 = 35", "")],
      "perimeter 24, area 35",
      fig=CO([-5, 5], [-4, 4], polys=[P([[-3, -2], [4, -2], [4, 3], [-3, 3]])])),
    W("Midpoint on a line",
      "Find the point halfway between (−5, 1) and (3, 1).",
      [("distance = 8", ""), ("half = 4", ""), ("−5 + 4 = −1 → (−1, 1)", "")],
      "(−1, 1)"),
    Y("Vertical",
      num("m7u14s2t03", "Find the distance from (−2, −8) to (−2, −1).", 7, "", "−1 − (−8) = 7.", errs=[(9, "−1 − (−8) = −1 + 8 = 7.")])),
    ER("Subtracting the wrong way with negatives",
       "Find the distance from (−4, 3) to (6, 3).",
       ["6 − 4 = 2", "Distance = 2"],
       0,
       "The first x is −4, not 4. 6 − (−4) = 10. Counting on the grid also gives 10.",
       [("6 − (−4) = 10", "")],
       "Find the first wrong line.", id="m7u14s2t04"),
    X("Ignoring the negative sign",
      "Distances across the axis are the sum of the two sizes: −4 to 6 is 4 + 6 = 10."),
    T("Sketch",
      "A quick sketch of the two points shows at once whether the line crosses an axis."),
    K("What to remember",
      "Same y → horizontal: distance = difference in x.",
      "Same x → vertical: distance = difference in y.",
      "Larger − smaller (subtracting a negative = adding).",
      "Distances are never negative."),
    stops=[
        (0, num("m7u14s2k01", "Before you go on: a robot moves along the grid lines from (−3, 2) to (5, 2). How many units does it travel?", 8, "How far is it from −3 to 0? And from 0 to 5?", "3 units to 0 and 5 more: 8 units.", errs=[(2, "That is 5 − 3. The robot starts on the other side of 0.")])),
        (4, num("m7u14s2k02", "What is the distance from (1, 4) to (1, −5), in units?", 9, "The x-coordinates are the same. Subtract the y-coordinates.", "4 − (−5) = 9 units.", errs=[(1, "That is 5 − 4. One point is above the x-axis, the other one is below it.")])),
        (9, num("m7u14s2k03", "T is 6 units below (3, 2). What is T's y-coordinate?", -4, "", "Going down makes y smaller: 2 − 6 = −4.")),
        (14, num("m7u14s2k04", "Quick check: what is the distance from (−7, 0) to (−2, 0), in units?", 5, "Subtract the smaller x-coordinate from the larger one.", "−2 − (−7) = 5 units.", errs=[(9, "That is 7 + 2. Both points are on the same side of 0.")])),
    ],
    practice={
        "req": [
            num("m7u14s2r01", "Distance from (2, 5) to (9, 5)?", 7, "", "7.", obj="O2"),
            num("m7u14s2r02", "Distance from (−3, 1) to (4, 1)?", 7, "", "7.", obj="O2"),
            num("m7u14s2r03", "Distance from (0, −6) to (0, 2)?", 8, "", "8.", obj="O2"),
            num("m7u14s2r04", "Distance from (−5, −2) to (−1, −2)?", 4, "", "4.", obj="O2"),
            num("m7u14s2r05", "Distance from (3, −4) to (3, −9)?", 5, "", "5.", obj="O2"),
            mcq("m7u14s2r06", "Which pair is on a vertical line?", [("(2, 5) and (2, −1)", True, ""), ("(2, 5) and (5, 2)", False, "")], "", "", obj="O2"),
            num("m7u14s2r07", "A is (−1, 3). B is 6 units left of A. B's x-coordinate?", -7, "", "−7.", obj="O2"),
            num("m7u14s2r08", "Distance from (−8, 4) to (8, 4)?", 16, "", "16.", obj="O2"),
        ],
        "prac": [
            num("m7u14s2p01", "A square has corners (−2, −2) and (3, −2) on one side. Area?", 25, "", "Side 5 → 25.", obj="O2"),
            num("m7u14s2p02", "Rectangle corners (−4, 1), (2, 1), (2, 5), (−4, 5). Perimeter?", 20, "", "2(6 + 4) = 20.", obj="O2"),
            num("m7u14s2p03", "The midpoint of (−6, 3) and (2, 3) has x-coordinate?", -2, "", "−2.", obj="O2"),
            num("m7u14s2p04", "A robot goes (0, 0) → (0, 5) → (−3, 5) → (−3, −2). Total distance?", 15, "5 + 3 + 7.", "15.", obj="O2"),
            mcq("m7u14s2p05", "Which point is 4 units from (1, −2)?", [("(1, 2)", True, ""), ("(4, −2)", False, "3 units."), ("(1, −4)", False, "2 units.")], "", "", obj="O2"),
            explain("m7u14s2p06", "Explain how to find the distance between (−5, 2) and (3, 2) without a grid.", [("same y → horizontal", ["same y|horizontal|y.?coordinate"]), ("3 − (−5) = 8", ["\\b8\\b"])], 2, "They have the same y, so the distance is the difference in x: 3 − (−5) = 8.", "", obj="O2"),
            num("m7u14s2p07", "Two corners of a square are (−1, 4) and (−1, −2). Side length?", 6, "", "6.", obj="O2"),
            num("m7u14s2p08", "A is (2, −3). B is 7 units above A. B's y-coordinate?", 4, "", "4.", obj="O2"),
        ],
        "adv": [
            num("m7u14s2a01", "* Advanced. A rectangle has corners (−3, −1) and (5, 4) opposite each other. Area?", 40, "Width 8, height 5.", "40.", diff="H", obj="O2"),
            num("m7u14s2a02", "* Advanced. A square has corners (−2, 1) and (4, 1). The other corners have positive y. What is the largest y-coordinate?", 7, "Side 6.", "7.", diff="H", obj="O2"),
            num("m7u14s2a03", "* Advanced. Points (a, 3) and (5, 3) are 9 units apart, a < 5. Find a.", -4, "", "−4.", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u14s2m01", "Distance (1, 1) to (6, 1)?", 5, "", "5.", obj="O2"),
            num("m7u14s2m02", "Distance (−2, 3) to (5, 3)?", 7, "", "7.", obj="O2"),
            num("m7u14s2m03", "Distance (4, −1) to (4, 6)?", 7, "", "7.", obj="O2"),
            num("m7u14s2m04", "Distance (−6, −3) to (−6, −8)?", 5, "", "5.", obj="O2"),
            num("m7u14s2m05", "Distance (−9, 0) to (0, 0)?", 9, "", "9.", obj="O2"),
            num("m7u14s2m06", "Distance (3, −5) to (3, 5)?", 10, "", "10.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 14.3 Translating 2D shapes
# =====================================================================================================
TRI = [[1, 1], [3, 1], [1, 4]]
NOTES[(14, "14.3")] = L(
    H("Sliding furniture",
      "In a room-planning app you drag a sofa **4 squares right and 2 squares down**. It doesn't turn or change size – it just slides.",
      "If one corner of the sofa started at (1, 3), where is that corner now? Try it before you read on."),
    R("Moving on a grid",
      "Right and left change x; up and down change y.",
      qq=mcq("m7u14s3t01", "(2, 5) moved 3 left is …", [("(−1, 5)", True, ""), ("(5, 5)", False, "Left subtracts from x."), ("(2, 2)", False, "")], "", "")),
    I("Translation",
      "A **translation** slides a shape without turning or flipping it. Every point moves the same distance in the same direction. The new shape is the **image**; it is **congruent** to the original (the **object**).",
      fig=CO([-1, 7], [-3, 5], polys=[P(TRI, "A"), P([[x + 4, y - 3] for x, y in TRI], "B")]),
      then=["Triangle A has been translated **4 right, 3 down** to give triangle B."]),
    I("Describing a translation",
      "Describe it as 'n squares left/right and m squares up/down'. Pick one corner of the object and its matching corner on the image and count.",
      "For coordinates: right adds to x, left subtracts; up adds to y, down subtracts. (1, 4) moved 4 right, 3 down → (5, 1)."),
    Y("Translate a point",
      mcq("m7u14s3t02", "(−2, 3) is translated 5 right and 4 down. Where does it go?", [("(3, −1)", True, ""), ("(−7, 7)", False, "Right adds, down subtracts."), ("(3, 7)", False, "Down subtracts from y.")], "", "")),
    M("How do I translate a shape?",
      "Read the translation: how far left/right, how far up/down.",
      "Move each corner of the shape that many squares (or change its coordinates).",
      "Join the new corners in the same order.",
      "Check the image is the same size and the same way round."),
    W("Translating a triangle",
      "Translate triangle (1, 1), (3, 1), (1, 4) by 2 left and 1 up.",
      [("(1, 1) → (−1, 2)", "x − 2, y + 1"), ("(3, 1) → (1, 2)", ""), ("(1, 4) → (−1, 5)", "")],
      "(−1, 2), (1, 2), (−1, 5)"),
    W("Describing a translation",
      "A square's corner moves from (−3, 2) to (1, −1). Describe the translation.",
      [("x: −3 → 1, change +4", "right 4"), ("y: 2 → −1, change −3", "down 3")],
      "4 right and 3 down"),
    W("Going back",
      "Shape B is shape A translated 6 left and 2 up. Describe the translation from B to A.",
      [("reverse each direction", "")],
      "6 right and 2 down"),
    W("Two translations",
      "A point is translated 3 right and 5 up, then 7 left and 1 down. Describe the single translation.",
      [("x: +3 − 7 = −4 → 4 left", ""), ("y: +5 − 1 = +4 → 4 up", "")],
      "4 left and 4 up"),
    Y("Describe",
      mcq("m7u14s3t03", "(4, −2) → (−1, 3). The translation is …", [("5 left and 5 up", True, ""), ("5 right and 5 down", False, ""), ("3 left and 1 up", False, "")], "", "")),
    ER("Counting the gap",
       "Triangle A has corner (1, 1); triangle B has the matching corner at (6, 1). Describe the translation.",
       ["The gap between the triangles is 3 squares", "So the translation is 3 right"],
       0,
       "Measure from a corner to its MATCHING corner, not the gap between shapes: 6 − 1 = 5 right.",
       [("matching corners: (1, 1) → (6, 1)", ""), ("5 right", "")],
       "Find the first wrong line.", id="m7u14s3t04"),
    X("Counting the gap",
      "Always count from a corner of the object to the same corner of the image."),
    T("Real life",
      "Moving icons on a screen, sliding doors and patterns on wallpaper are translations."),
    K("What to remember",
      "A translation slides a shape: no turning, no flipping, same size.",
      "Describe it as left/right then up/down.",
      "Right/left changes x; up/down changes y.",
      "Count between matching corners."),
    stops=[
        (0, mcq("m7u14s3k01", "Before you go on: (1, 3) moved 4 right, 2 down is …", [("(5, 1)", True, ""), ("(−3, 5)", False, ""), ("(5, 5)", False, "")], "", "")),
        (4, mcq("m7u14s3k02", "The image of a translation is … the object.", [("congruent to", True, ""), ("bigger than", False, "")], "", "")),
        (9, mcq("m7u14s3k03", "(0, 0) → (−3, 4) is …", [("3 left, 4 up", True, ""), ("3 right, 4 down", False, "")], "", "")),
        (14, mcq("m7u14s3k04", "Quick check: 2 right then 2 left gives …", [("no movement", True, ""), ("4 right", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u14s3r01", "(3, 2) translated 4 right is …", [("(7, 2)", True, ""), ("(3, 6)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r02", "(3, 2) translated 5 down is …", [("(3, −3)", True, ""), ("(−2, 2)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r03", "(−1, −1) translated 2 left and 3 up is …", [("(−3, 2)", True, ""), ("(1, −4)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r04", "(2, 6) → (2, 1). The translation is …", [("5 down", True, ""), ("5 up", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r05", "(−4, 0) → (1, 0). The translation is …", [("5 right", True, ""), ("3 right", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r06", "A translation changes …", [("position only", True, ""), ("size", False, ""), ("shape", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r07", "(5, −2) → (−1, 4). The translation is …", [("6 left, 6 up", True, ""), ("6 right, 6 down", False, "")], "", "", obj="O3"),
            mcq("m7u14s3r08", "The reverse of '3 right, 1 down' is …", [("3 left, 1 up", True, ""), ("3 right, 1 up", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            mcq("m7u14s3p01", "Triangle (0, 0), (2, 0), (0, 3) moved 3 left, 2 down. New corners?", [("(−3, −2), (−1, −2), (−3, 1)", True, ""), ("(3, 2), (5, 2), (3, 5)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3p02", "Two translations: 4 right 1 up, then 1 left 6 down. Single translation?", [("3 right, 5 down", True, ""), ("5 right, 7 down", False, "")], "", "", obj="O3"),
            num("m7u14s3p03", "A point moves 7 right. Its x-coordinate becomes 2. What was it?", -5, "", "−5.", obj="O3"),
            explain("m7u14s3p04", "How can you tell an image is a translation and not a reflection?", [("same way round / not flipped", ["same way|not flip|orientation|same direction|not mirror"])], 1, "In a translation the shape stays the same way round; a reflection flips it.", "", obj="O3"),
            mcq("m7u14s3p05", "Which translation takes (−2, −3) to the origin?", [("2 right, 3 up", True, ""), ("2 left, 3 down", False, "")], "", "", obj="O3"),
            num("m7u14s3p06", "A square with corner (1, 1) is translated so the corner is at (−4, 6). How many squares up did it move?", 5, "", "5.", obj="O3"),
            mcq("m7u14s3p07", "After a translation the area of a shape …", [("stays the same", True, ""), ("doubles", False, "")], "", "", obj="O3"),
            mcq("m7u14s3p08", "(a, b) translated 3 left and 2 up is …", [("(a − 3, b + 2)", True, ""), ("(a + 3, b − 2)", False, "")], "", "", diff="H", obj="O3"),
        ],
        "adv": [
            mcq("m7u14s3a01", "* Advanced. A shape is translated 2 right 1 up, five times. Single translation?", [("10 right, 5 up", True, ""), ("7 right, 6 up", False, "")], "", "", diff="H", obj="O3"),
            num("m7u14s3a02", "* Advanced. A translation moves (3, 5) to (−1, 9). Where does it move (0, 0)? Give the y-coordinate.", 4, "4 left, 4 up.", "(−4, 4).", diff="H", obj="O3"),
            explain("m7u14s3a03", "* Advanced. A wallpaper pattern repeats by translating a motif 3 right. Describe how to find the 10th motif from the 1st.", [("9 translations", ["9|nine"]), ("27 right", ["27"])], 2, "The 10th motif is 9 translations along: 9 × 3 = 27 squares right.", "", diff="H", obj="O3"),
        ],
        "more": [
            mcq("m7u14s3m01", "(1, 1) 2 right?", [("(3, 1)", True, ""), ("(1, 3)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3m02", "(1, 1) 2 up?", [("(1, 3)", True, ""), ("(3, 1)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3m03", "(0, 4) → (0, −1)?", [("5 down", True, ""), ("5 up", False, "")], "", "", obj="O3"),
            mcq("m7u14s3m04", "(−2, 2) 4 right 4 down?", [("(2, −2)", True, ""), ("(−6, 6)", False, "")], "", "", obj="O3"),
            mcq("m7u14s3m05", "Translation = …", [("slide", True, ""), ("flip", False, "")], "", "", obj="O3"),
            mcq("m7u14s3m06", "(6, 1) → (2, 3)?", [("4 left, 2 up", True, ""), ("4 right, 2 down", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 14.4 Reflecting shapes
# =====================================================================================================
NOTES[(14, "14.4")] = L(
    H("Reflections in a lake",
      "On a still day a tree on the bank of a lake appears upside down in the water. The top of the tree is **8 m above** the water line.",
      "Where does the top of the tree appear in the reflection? Think about it before you read on."),
    R("Lines on a grid",
      "x = a is vertical; y = b is horizontal.",
      qq=mcq("m7u14s4t01", "The line y = 1 is …", [("horizontal", True, ""), ("vertical", False, "")], "", "")),
    I("Reflection",
      "A **reflection** flips a shape over a **mirror line**. Each point of the image is the **same distance** from the mirror line as the object point, on the **opposite side**, measured at right angles to the line.",
      fig=CO([-5, 5], [-1, 5], lines=[{"x": 0, "label": "mirror"}], polys=[P([[1, 1], [4, 1], [1, 3]], "A"), P([[-1, 1], [-4, 1], [-1, 3]], "B")]),
      then=["The tree top 8 m above the water appears 8 m below it.",
            "The image is congruent to the object but 'flipped' (it faces the other way)."]),
    I("Reflecting with coordinates",
      table=[["Mirror line", "What happens", "Example: (3, 2)"], ["y-axis (x = 0)", "x changes sign", "(−3, 2)"], ["x-axis (y = 0)", "y changes sign", "(3, −2)"], ["x = 1", "same distance either side of x = 1", "2 right of 1 → 2 left: (−1, 2)"], ["y = −1", "same distance either side of y = −1", "3 above → 3 below: (3, −4)"]],
      then=["Points ON the mirror line stay where they are."]),
    Y("Reflect a point",
      mcq("m7u14s4t02", "Reflect (4, −3) in the x-axis.", [("(4, 3)", True, "y changes sign."), ("(−4, −3)", False, "That is the y-axis."), ("(−4, 3)", False, "")], "", "")),
    M("How do I reflect a shape?",
      "Draw or find the mirror line.",
      "For each corner, count the squares to the line at right angles.",
      "Count the same number on the other side and mark the image corner.",
      "Join the image corners; check it is the same size and flipped."),
    W("In the y-axis",
      "Reflect triangle (1, 1), (4, 1), (1, 3) in the y-axis.",
      [("change the sign of each x", ""), ("(−1, 1), (−4, 1), (−1, 3)", "")],
      "(−1, 1), (−4, 1), (−1, 3)"),
    W("In x = 2",
      "Reflect the point (5, 4) in the line x = 2.",
      [("5 is 3 right of the line", ""), ("go 3 left of the line: 2 − 3 = −1", ""), ("(−1, 4)", "y stays the same")],
      "(−1, 4)"),
    W("In y = 1",
      "Reflect (−2, −3) in the line y = 1.",
      [("−3 is 4 below the line", ""), ("go 4 above: 1 + 4 = 5", ""), ("(−2, 5)", "")],
      "(−2, 5)"),
    W("Finding the mirror line",
      "A is (−3, 2) and its image is (5, 2). Find the mirror line.",
      [("halfway between x = −3 and x = 5", ""), ("(−3 + 5) ÷ 2 = 1", "")],
      "x = 1"),
    Y("Mirror line",
      mcq("m7u14s4t03", "(2, 6) reflects to (2, −2). The mirror line is …", [("y = 2", True, "Halfway between 6 and −2."), ("x = 2", False, ""), ("y = 0", False, "")], "", "")),
    ER("Measuring along the wrong direction",
       "Reflect (3, 4) in the line y = 2.",
       ["The point is 1 square right of the line x = 2", "Image: (1, 4)"],
       0,
       "y = 2 is HORIZONTAL. Measure vertically: (3, 4) is 2 above y = 2, so the image is 2 below: (3, 0).",
       [("(3, 4) is 2 above y = 2", ""), ("Image: (3, 0)", "")],
       "Find the first wrong line.", id="m7u14s4t04"),
    X("Reflecting in the wrong axis",
      "In the x-axis, y changes sign; in the y-axis, x changes sign."),
    T("Tracing paper",
      "Trace the shape and the mirror line, flip the paper over and line up the mirror line again."),
    K("What to remember",
      "A reflection flips a shape over a mirror line.",
      "Image points are the same distance from the line, on the other side, at right angles.",
      "In the x-axis: (x, y) → (x, −y); in the y-axis: (x, y) → (−x, y).",
      "Points on the mirror line don't move."),
    stops=[
        (0, mcq("m7u14s4k01", "Before you go on: the tree top 8 m above the water appears …", [("8 m below the water line", True, ""), ("16 m below", False, ""), ("at the water line", False, "")], "", "")),
        (4, mcq("m7u14s4k02", "Reflect (−5, 1) in the y-axis.", [("(5, 1)", True, ""), ("(−5, −1)", False, "")], "", "")),
        (9, mcq("m7u14s4k03", "Reflect (0, 3) in y = 1.", [("(0, −1)", True, ""), ("(0, 1)", False, "")], "", "")),
        (14, mcq("m7u14s4k04", "Quick check: a point on the mirror line …", [("stays where it is", True, ""), ("moves twice as far", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u14s4r01", "Reflect (2, 5) in the x-axis.", [("(2, −5)", True, ""), ("(−2, 5)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r02", "Reflect (−3, 4) in the y-axis.", [("(3, 4)", True, ""), ("(−3, −4)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r03", "Reflect (1, 1) in x = 3.", [("(5, 1)", True, ""), ("(1, 5)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r04", "Reflect (4, 2) in y = −1.", [("(4, −4)", True, ""), ("(4, −3)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r05", "Reflect (0, 0) in x = 2.", [("(4, 0)", True, ""), ("(2, 0)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r06", "A reflection keeps …", [("size and shape", True, ""), ("the direction it faces", False, "It flips.")], "", "", obj="O4"),
            mcq("m7u14s4r07", "(6, 3) → (−2, 3). Mirror line?", [("x = 2", True, ""), ("y = 3", False, "")], "", "", obj="O4"),
            mcq("m7u14s4r08", "Reflect (−1, −6) in the x-axis.", [("(−1, 6)", True, ""), ("(1, −6)", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            mcq("m7u14s4p01", "Reflect triangle (1, 2), (3, 2), (1, 5) in y = 0.", [("(1, −2), (3, −2), (1, −5)", True, ""), ("(−1, 2), (−3, 2), (−1, 5)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4p02", "(−4, 3) → (−4, −7). Mirror line?", [("y = −2", True, ""), ("y = −5", False, "")], "", "", obj="O4"),
            mcq("m7u14s4p03", "Reflect (5, −1) in x = −1.", [("(−7, −1)", True, ""), ("(−5, −1)", False, "")], "", "", obj="O4"),
            explain("m7u14s4p04", "Explain how to reflect (2, 7) in the line y = 4.", [("3 above the line", ["3 above|3 up|7 ?− ?4|three"]), ("3 below → (2, 1)", ["\\(2, ?1\\)|y = 1|1"])], 2, "(2, 7) is 3 above y = 4, so the image is 3 below: (2, 1).", "", obj="O4"),
            mcq("m7u14s4p05", "Which capital letter looks the same after reflecting in a vertical mirror?", [("M", True, ""), ("R", False, ""), ("F", False, "")], "", "", obj="O4"),
            num("m7u14s4p06", "Reflect (−3, 2) in the y-axis, then in the x-axis. What is the final y-coordinate?", -2, "(3, 2) then (3, −2).", "−2.", obj="O4"),
            mcq("m7u14s4p07", "A point and its image are 10 units apart, mirror line vertical. Each is … from the line.", [("5 units", True, ""), ("10 units", False, "")], "", "", obj="O4"),
            mcq("m7u14s4p08", "Reflect (a, b) in the y-axis.", [("(−a, b)", True, ""), ("(a, −b)", False, "")], "", "", diff="H", obj="O4"),
        ],
        "adv": [
            mcq("m7u14s4a01", "* Advanced. Reflect (2, 5) in y = x.", [("(5, 2)", True, "x and y swap."), ("(−2, −5)", False, "")], "", "", diff="VH", obj="O4"),
            mcq("m7u14s4a02", "* Advanced. Reflecting in the x-axis then the y-axis is the same as …", [("a half turn about (0, 0)", True, ""), ("a translation", False, "")], "", "", diff="VH", obj="O4"),
            num("m7u14s4a03", "* Advanced. (3, k) reflects in y = 2 to (3, −5). Find k.", 9, "", "9.", diff="H", obj="O4"),
        ],
        "more": [
            mcq("m7u14s4m01", "(1, 4) in x-axis?", [("(1, −4)", True, ""), ("(−1, 4)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4m02", "(1, 4) in y-axis?", [("(−1, 4)", True, ""), ("(1, −4)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4m03", "(3, 0) in x = 1?", [("(−1, 0)", True, ""), ("(1, 0)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4m04", "(0, 5) in y = 3?", [("(0, 1)", True, ""), ("(0, 3)", False, "")], "", "", obj="O4"),
            mcq("m7u14s4m05", "Reflection = …", [("flip", True, ""), ("turn", False, "")], "", "", obj="O4"),
            mcq("m7u14s4m06", "(4, 1) → (−2, 1). Mirror?", [("x = 1", True, ""), ("x = 0", False, "")], "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 14.5 Rotating shapes
# =====================================================================================================
NOTES[(14, "14.5")] = L(
    H("Turning a key",
      "You turn a key a **quarter turn clockwise** to unlock a door. The key turns about a point in the lock.",
      "If the key pointed straight up before, where does it point after a quarter turn clockwise? After a half turn? Try it before you read on."),
    R("Turns and degrees",
      "Quarter turn = 90°; half turn = 180°; full turn = 360°. Clockwise is the way the hands of a clock go.",
      qq=num("m7u14s5t01", "How many degrees is three-quarters of a turn?", 270, "", "270°.")),
    I("Rotation",
      "A **rotation** turns a shape about a fixed point called the **centre of rotation**. To describe a rotation give: the **angle**, the **direction** (clockwise or anticlockwise) and the **centre**.",
      fig=CO([-4, 4], [-4, 4], polys=[P([[0, 0], [3, 0], [0, 2]], "A"), P([[0, 0], [0, -3], [-2, 0]], "B")]),
      then=["Triangle A is rotated **90° clockwise about (0, 0)** to give B. Every point stays the same distance from the centre.",
            "A 180° rotation is the same clockwise or anticlockwise."]),
    I("Rotating with tracing paper",
      "1. Trace the shape and mark the centre. 2. Put your pencil point on the centre. 3. Turn the tracing paper through the angle (check with a corner of the paper for 90°). 4. Mark the new corners.",
      table=[["About (0, 0)", "(x, y) becomes", "(3, 1) →"], ["90° clockwise", "(y, −x)", "(1, −3)"], ["180°", "(−x, −y)", "(−3, −1)"], ["90° anticlockwise", "(−y, x)", "(−1, 3)"]]),
    Y("Half turn",
      mcq("m7u14s5t02", "Rotate (2, 5) through 180° about (0, 0).", [("(−2, −5)", True, ""), ("(5, −2)", False, "That is 90° clockwise."), ("(−2, 5)", False, "That is a reflection.")], "", "")),
    M("How do I rotate a shape?",
      "Find the centre, angle and direction.",
      "Trace the shape and the centre.",
      "Hold the centre with a pencil and turn the tracing through the angle.",
      "Mark the image; check it is the same size and every point is the same distance from the centre."),
    W("Quarter turn about a vertex",
      "Rotate the rectangle with corners (0, 0), (4, 0), (4, 2), (0, 2) through 90° anticlockwise about (0, 0).",
      [("(x, y) → (−y, x)", ""), ("(4, 0) → (0, 4); (4, 2) → (−2, 4); (0, 2) → (−2, 0)", ""), ("(0, 0) stays", "it is the centre")],
      "(0, 0), (0, 4), (−2, 4), (−2, 0)"),
    W("Half turn about a corner",
      "Rotate triangle (1, 1), (4, 1), (1, 3) through 180° about (1, 1).",
      [("(4, 1) is 3 right of (1, 1) → 3 left: (−2, 1)", ""), ("(1, 3) is 2 above → 2 below: (1, −1)", ""), ("(1, 1) stays", "")],
      "(1, 1), (−2, 1), (1, −1)"),
    W("Describing a rotation",
      "A flag pointing up is turned to point right. Describe the rotation.",
      [("up → right is a quarter turn", ""), ("the way a clock goes", "")],
      "90° clockwise"),
    W("Different descriptions",
      "Is 90° clockwise the same as 270° anticlockwise?",
      [("90 + 270 = 360", "together a full turn")],
      "Yes"),
    Y("Quarter turn",
      mcq("m7u14s5t03", "Rotate (4, 0) through 90° clockwise about (0, 0).", [("(0, −4)", True, ""), ("(0, 4)", False, "That is anticlockwise."), ("(−4, 0)", False, "That is 180°.")], "", "")),
    ER("Forgetting the direction",
       "Describe the rotation that takes a shape pointing up to pointing left.",
       ["It is a quarter turn", "Answer: rotation 90°"],
       1,
       "A rotation needs a direction (and a centre). Up → left is 90° ANTICLOCKWISE.",
       [("Answer: 90° anticlockwise (about the given centre)", "")],
       "Find the first wrong line.", id="m7u14s5t04"),
    X("Incomplete descriptions",
      "A rotation needs angle, direction AND centre."),
    T("Real life",
      "Wheels, clock hands, fans and revolving doors all rotate about a centre."),
    K("What to remember",
      "A rotation turns a shape about a centre: give angle, direction and centre.",
      "Every point stays the same distance from the centre.",
      "Use tracing paper; 180° is the same either way.",
      "About (0, 0): 180° sends (x, y) to (−x, −y)."),
    stops=[
        (0, mcq("m7u14s5k01", "Before you go on: up, then a quarter turn clockwise, points …", [("right", True, ""), ("left", False, ""), ("down", False, "That is a half turn.")], "", "")),
        (4, mcq("m7u14s5k02", "The centre of rotation …", [("does not move", True, ""), ("moves the furthest", False, "")], "", "")),
        (9, mcq("m7u14s5k03", "Rotate (0, 3) through 180° about (0, 0).", [("(0, −3)", True, ""), ("(3, 0)", False, "")], "", "")),
        (14, mcq("m7u14s5k04", "Quick check: 90° anticlockwise is the same as …", [("270° clockwise", True, ""), ("90° clockwise", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u14s5r01", "Rotate (3, 4) 180° about (0, 0).", [("(−3, −4)", True, ""), ("(4, −3)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5r02", "Rotate (5, 0) 90° anticlockwise about (0, 0).", [("(0, 5)", True, ""), ("(0, −5)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5r03", "Rotate (0, 2) 90° clockwise about (0, 0).", [("(2, 0)", True, ""), ("(−2, 0)", False, "")], "", "", obj="O5"),
            num("m7u14s5r04", "How many degrees in a half turn?", 180, "", "180.", obj="O5"),
            mcq("m7u14s5r05", "A rotation keeps …", [("size and shape", True, ""), ("position", False, "")], "", "", obj="O5"),
            mcq("m7u14s5r06", "Arrow pointing right → pointing down. Rotation?", [("90° clockwise", True, ""), ("90° anticlockwise", False, "")], "", "", obj="O5"),
            mcq("m7u14s5r07", "Rotate (−2, 1) 180° about (0, 0).", [("(2, −1)", True, ""), ("(−2, −1)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5r08", "To describe a rotation you need …", [("angle, direction and centre", True, ""), ("only the angle", False, "")], "", "", obj="O5"),
        ],
        "prac": [
            mcq("m7u14s5p01", "Rotate (3, 1) 90° clockwise about (0, 0).", [("(1, −3)", True, ""), ("(−1, 3)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5p02", "Rotate (4, 3) 180° about (2, 3).", [("(0, 3)", True, ""), ("(−4, −3)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5p03", "Rotate (1, 5) 90° anticlockwise about (1, 1).", [("(−3, 1)", True, "4 up → 4 left."), ("(5, 1)", False, "")], "", "", diff="H", obj="O5"),
            explain("m7u14s5p04", "Why is a 180° rotation the same clockwise or anticlockwise?", [("half of 360", ["half|360"]), ("both end in the same place", ["same|both"])], 1, "180° is half a turn: turning either way by half of 360° ends in the same position.", "", obj="O5"),
            mcq("m7u14s5p05", "Which is the same as 270° clockwise?", [("90° anticlockwise", True, ""), ("90° clockwise", False, "")], "", "", obj="O5"),
            num("m7u14s5p06", "A clock's minute hand turns from 12 to 4. How many degrees?", 120, "", "120.", obj="O5"),
            mcq("m7u14s5p07", "Rotating (a, b) 180° about (0, 0) gives …", [("(−a, −b)", True, ""), ("(b, a)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5p08", "Which shape looks the same after a 90° rotation about its centre?", [("square", True, ""), ("rectangle", False, "")], "", "", obj="O5"),
        ],
        "adv": [
            mcq("m7u14s5a01", "* Advanced. Rotate (2, −3) 90° anticlockwise about (0, 0).", [("(3, 2)", True, "(−y, x)."), ("(−3, −2)", False, "")], "", "", diff="VH", obj="O5"),
            num("m7u14s5a02", "* Advanced. A wheel rotates 90° clockwise 7 times. What single rotation (degrees clockwise, less than 360) is the same?", 270, "630 − 360.", "270.", diff="H", obj="O5"),
            explain("m7u14s5a03", "* Advanced. A triangle and its image after a rotation are given. Describe how you could find the centre.", [("tracing / trial", ["trac|try|test"]), ("point equidistant / doesn't move", ["same distance|equidistant|doesn.?t move|fixed"])], 1, "Try points with tracing paper: the centre is the point that doesn't move; it is the same distance from each point and its image.", "", diff="VH", obj="O5"),
        ],
        "more": [
            mcq("m7u14s5m01", "Rotate (1, 2) 180° about (0, 0).", [("(−1, −2)", True, ""), ("(2, −1)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5m02", "Up → right is …", [("90° clockwise", True, ""), ("90° anticlockwise", False, "")], "", "", obj="O5"),
            num("m7u14s5m03", "Quarter turn in degrees?", 90, "", "90.", obj="O5"),
            mcq("m7u14s5m04", "Rotate (0, −4) 180° about (0, 0).", [("(0, 4)", True, ""), ("(4, 0)", False, "")], "", "", obj="O5"),
            mcq("m7u14s5m05", "Rotation = …", [("turn", True, ""), ("slide", False, "")], "", "", obj="O5"),
            mcq("m7u14s5m06", "Rotate (6, 0) 90° clockwise about (0, 0).", [("(0, −6)", True, ""), ("(0, 6)", False, "")], "", "", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 14.6 Enlarging shapes
# =====================================================================================================
NOTES[(14, "14.6")] = L(
    H("Printing a photo",
      "A phone photo is **4 cm wide and 3 cm tall**. You print it **3 times as big** for a frame.",
      "How wide and how tall is the print? Does the shape change? Try it before you read on."),
    R("Multiplying lengths",
      "Three times as long means × 3.",
      qq=num("m7u14s6t01", "A 2.5 cm line is made 4 times as long. New length (cm)?", 10, "", "10.")),
    I("Enlargement and scale factor",
      "An **enlargement** changes the size of a shape but **not its shape**. Every length is multiplied by the same **scale factor**; all angles stay the same.",
      fig=CO([0, 10], [0, 7], polys=[P([[1, 1], [3, 1], [3, 2], [1, 2]], "A"), P([[4, 2], [10, 2], [10, 5], [4, 5]], "B")]),
      then=["Rectangle A (2 × 1) is enlarged by scale factor 3 to give B (6 × 3).",
            "Photo: 4 × 3 = 12 cm wide, 3 × 3 = 9 cm tall – the same shape."]),
    I("Finding the scale factor",
      "Scale factor = image length ÷ matching object length. Use any pair of matching sides – they all give the same answer.",
      "An enlarged shape is **similar** to the original (same shape), but not congruent (different size)."),
    Y("Enlarge",
      num("m7u14s6t02", "A triangle has sides 3 cm, 4 cm and 5 cm. It is enlarged by scale factor 2. Length of the longest side (cm)?", 10, "", "10.", errs=[(7, "Multiply by 2, don't add 2.")])),
    M("How do I enlarge a shape on a grid?",
      "Multiply each length (counted in squares) by the scale factor.",
      "Start at one corner and draw each side, multiplying its length.",
      "Keep all the angles the same; slanted sides go across AND up multiplied.",
      "Check: each image side ÷ object side = scale factor."),
    W("On a grid",
      "Enlarge an L-shape with sides 2, 1, 1, 2, 3, 3 squares by scale factor 2.",
      [("multiply each side by 2: 4, 2, 2, 4, 6, 6", ""), ("draw them in the same order", "")],
      "sides 4, 2, 2, 4, 6, 6 squares"),
    W("Finding the scale factor",
      "A rectangle 5 cm by 2 cm is enlarged to 20 cm by 8 cm. Find the scale factor.",
      [("20 ÷ 5 = 4", ""), ("8 ÷ 2 = 4", "same, so it is an enlargement")],
      "4"),
    W("Slanted sides",
      "A side goes 1 right and 2 up. After enlargement by scale factor 3?",
      [("3 right and 6 up", "multiply both moves")],
      "3 right, 6 up"),
    W("Not an enlargement",
      "A 4 × 2 rectangle becomes 8 × 6. Is it an enlargement?",
      [("8 ÷ 4 = 2 but 6 ÷ 2 = 3", "different factors")],
      "No – the shape has changed"),
    Y("Scale factor",
      num("m7u14s6t03", "A 3 cm side becomes 15 cm. Scale factor?", 5, "", "15 ÷ 3 = 5.", errs=[(12, "Divide: 15 ÷ 3.")])),
    ER("Adding instead of multiplying",
       "Enlarge a 2 × 5 rectangle by scale factor 3.",
       ["2 + 3 = 5 and 5 + 3 = 8", "New rectangle: 5 × 8"],
       0,
       "Scale factor means MULTIPLY every length: 6 × 15. Adding changes the shape.",
       [("2 × 3 = 6 and 5 × 3 = 15", ""), ("New rectangle: 6 × 15", "")],
       "Find the first wrong line.", id="m7u14s6t04"),
    X("Adding the scale factor",
      "Enlarging multiplies lengths; angles stay the same."),
    T("Real life",
      "Projectors, maps and model kits all use enlargement or reduction by a scale factor."),
    K("What to remember",
      "Enlargement multiplies every length by the scale factor.",
      "Angles do not change; the shape stays the same (similar).",
      "Scale factor = image length ÷ object length.",
      "On a grid, multiply both the across and up moves."),
    stops=[
        (0, num("m7u14s6k01", "Before you go on: a 4 cm wide photo printed 3 times as big. Width (cm)?", 12, "", "12.")),
        (4, mcq("m7u14s6k02", "In an enlargement, angles …", [("stay the same", True, ""), ("are multiplied", False, "")], "", "")),
        (9, num("m7u14s6k03", "Sides 2 → 7. Scale factor?", 3.5, "", "3.5.")),
        (14, mcq("m7u14s6k04", "Quick check: 3 × 4 → 9 × 16 is …", [("not an enlargement", True, "Factors 3 and 4."), ("an enlargement", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u14s6r01", "A 6 cm line is enlarged by scale factor 2. New length (cm)?", 12, "", "12.", obj="O6"),
            num("m7u14s6r02", "A square of side 3 is enlarged by scale factor 4. New side?", 12, "", "12.", obj="O6"),
            num("m7u14s6r03", "4 cm → 20 cm. Scale factor?", 5, "", "5.", obj="O6"),
            num("m7u14s6r04", "A triangle has an angle of 40°. After enlargement by 3, that angle is?", 40, "", "40°.", obj="O6"),
            mcq("m7u14s6r05", "2 × 3 → 6 × 9 is …", [("an enlargement, scale factor 3", True, ""), ("not an enlargement", False, "")], "", "", obj="O6"),
            num("m7u14s6r06", "A 1.5 cm side, scale factor 4. New length (cm)?", 6, "", "6.", obj="O6"),
            mcq("m7u14s6r07", "A side 2 right, 1 up, scale factor 2 becomes …", [("4 right, 2 up", True, ""), ("4 right, 1 up", False, "")], "", "", obj="O6"),
            num("m7u14s6r08", "A rectangle 5 by 1 is enlarged to 25 by ?", 5, "Scale factor 5.", "5.", obj="O6"),
        ],
        "prac": [
            num("m7u14s6p01", "A 3 × 4 rectangle is enlarged by scale factor 2. New perimeter?", 28, "6 × 8.", "28.", obj="O6"),
            num("m7u14s6p02", "A 3 × 4 rectangle is enlarged by scale factor 2. New area?", 48, "", "48.", obj="O6"),
            mcq("m7u14s6p03", "How many times bigger is the area when lengths are doubled?", [("4 times", True, ""), ("2 times", False, "")], "", "", diff="H", obj="O6"),
            num("m7u14s6p04", "A triangle with sides 5, 6, 7 is enlarged so the shortest side is 15. Longest side?", 21, "Scale factor 3.", "21.", obj="O6"),
            explain("m7u14s6p05", "Is a 2 × 5 rectangle an enlargement of a 4 × 8 rectangle? Explain.", [("no", ["\\bno\\b|not"]), ("factors differ 2 and 1.6", ["2|1\\.6|different|same factor"])], 2, "No: 4 ÷ 2 = 2 but 8 ÷ 5 = 1.6, so the lengths are not multiplied by the same scale factor.", "", obj="O6"),
            num("m7u14s6p06", "A photo 10 cm × 15 cm is enlarged to width 25 cm. New height (cm)?", 37.5, "Scale factor 2.5.", "37.5.", obj="O6"),
            mcq("m7u14s6p07", "An enlarged shape is … to the original.", [("similar", True, ""), ("congruent", False, "")], "", "", obj="O6"),
            num("m7u14s6p08", "A model plane is enlarged by scale factor 50 to make the real plane. The model wing is 30 cm. Real wing (m)?", 15, "1500 cm.", "15 m.", obj="O6"),
        ],
        "adv": [
            num("m7u14s6a01", "* Advanced. A square's area goes from 9 cm² to 81 cm² after enlargement. Scale factor?", 3, "Side 3 → 9.", "3.", diff="VH", obj="O6"),
            num("m7u14s6a02", "* Advanced. A cube of side 2 cm is enlarged by scale factor 3. New volume (cm³)?", 216, "Side 6.", "216.", diff="VH", obj="O6"),
            explain("m7u14s6a03", "* Advanced. What happens to a shape enlarged by scale factor 1?", [("stays the same size / congruent", ["same|congruent|unchanged|no change"])], 1, "Every length is × 1, so the image is exactly the same size – it is congruent to the original.", "", diff="H", obj="O6"),
        ],
        "more": [
            num("m7u14s6m01", "5 cm, scale factor 3?", 15, "", "15.", obj="O6"),
            num("m7u14s6m02", "2 → 8. Scale factor?", 4, "", "4.", obj="O6"),
            num("m7u14s6m03", "An angle of 75° after enlargement?", 75, "", "75.", obj="O6"),
            num("m7u14s6m04", "3.5 cm, scale factor 2?", 7, "", "7.", obj="O6"),
            mcq("m7u14s6m05", "1 × 2 → 3 × 6?", [("enlargement, sf 3", True, ""), ("not an enlargement", False, "")], "", "", obj="O6"),
            num("m7u14s6m06", "6 → 18. Scale factor?", 3, "", "3.", obj="O6"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): map scales as double number lines; points (and mirror lines or the centre of
# turn) on a coordinate grid – the image is left for the learner; shapes and their enlargements side by side.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_P = r"\((−?\d+), (−?\d+)\)"
N_ = lambda t: int(t.replace("−", "-"))


def GRID(points, lines=(), pad=2):
    xs = [p[0] for p in points] + [l["x"] for l in lines if "x" in l]; ys = [p[1] for p in points] + [l["y"] for l in lines if "y" in l]
    lo_x, hi_x, lo_y, hi_y = min(xs + [0]) - pad, max(xs + [0]) + pad, min(ys + [0]) - pad, max(ys + [0]) + pad
    return {"kind": "coord", "x": [lo_x, hi_x], "y": [lo_y, hi_y], "points": [{"x": p[0], "y": p[1], "l": p[2]} for p in points], "lines": [dict(l, dash=True, col="#D62F4B") for l in lines]}


def SCALE(a, b, ua, ub, ask="real"):
    """map lengths a (given scale) and b (asked) against real lengths"""
    mx = max(a, b) * 1.15
    return {"kind": "dnl", "max": mx, "top": [[0, "0"], [a, f"{a:g} cm"], [b, f"{b:g} cm" if ask == "real" else "?"]], "bot": [[0, "0"], [a, ua], [b, "?" if ask == "real" else ub]], "names": ["map", "real"]}


def _pic(q):
    p = q["prompt"]
    m = _re.match(rf"^Distance (?:from )?{_P} to {_P}\??$", p)
    if m: a, b, c, d = map(N_, m.groups()); return GRID([(a, b, f"({m[1]}, {m[2]})"), (c, d, f"({m[3]}, {m[4]})")])
    m = _re.match(rf"^{_P} (?:translated |→ |in )", p)
    if m and "a" not in m.groups():
        a, b = N_(m[1]), N_(m[2]); m2 = _re.search(rf"→ {_P}", p)
        pts = [(a, b, f"({m[1]}, {m[2]})")] + ([(N_(m2[1]), N_(m2[2]), f"({m2[1]}, {m2[2]})")] if m2 else [])
        lines = []
        m3 = _re.search(r"in (x|y) = (−?\d+)|in the (x|y)-axis", p)
        if m3: lines = [{"y": 0} if m3[3] == "x" else {"x": 0}] if m3[3] else [{m3[1]: N_(m3[2])}]
        return GRID(pts, lines)
    m = _re.match(rf"^Reflect {_P} in (?:the (x|y)-axis|(x|y) = (−?\d+))\.", p)
    if m: a, b = N_(m[1]), N_(m[2]); line = ({"y": 0} if m[3] == "x" else {"x": 0}) if m[3] else {m[4]: N_(m[5])}; return GRID([(a, b, f"({m[1]}, {m[2]})")], [line])
    m = _re.match(rf"^Rotate {_P} (\d+)° (?:(anti)?clockwise )?about {_P}\.", p)
    if m: a, b, c, d = N_(m[1]), N_(m[2]), N_(m[5]), N_(m[6]); return GRID([(a, b, f"({m[1]}, {m[2]})"), (c, d, "centre")])
    m = _re.match(r"^1 cm represents ([\d.]+) (km|m)\. ([\d.]+) (km|m) is \? cm", p) or _re.match(r"^1 cm represents ([\d.]+) (km|m)\. ([\d.]+) (km|m) = \? cm", p)
    if m: return SCALE(1, float(m[3]) / float(m[1]), f"{m[1]} {m[2]}", f"{m[3]} {m[4]}", ask="map")
    m = _re.match(r"^1 cm represents ([\d.]+) (km|m)\. ([\d.]+) cm (?:represents|=) \? (km|m)", p)
    if m: return SCALE(1, float(m[3]), f"{m[1]} {m[2]}", "")
    m = _re.match(r"^1 : ([\d  ]+)(?: plan)?\. ([\d.]+) cm (?:represents|=) \? (km|m)", p)
    if m: n = int(m[1].replace(" ", "").replace(" ", "")); return SCALE(1, float(m[2]), f"{n:,} cm".replace(",", " "), "")
    m = _re.match(r"^A ([\d.]+) cm (?:line|side) is enlarged by scale factor (\d+)|^([\d.]+) cm, scale factor (\d+)\?|^A ([\d.]+) cm side, scale factor (\d+)", p)
    if m:
        g = [x for x in m.groups() if x]; L = float(g[0]); k = int(g[1])
        return {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [2, 0], [2, 2], [0, 2]], "s": [f"{g[0]} cm", "", "", ""]}, {"kind": "shape", "pts": [[0, 0], [2 * k, 0], [2 * k, 2 * k], [0, 2 * k]], "s": ["?", "", "", ""]}], "caps": ["shape", f"× {k}"]}
    m = _re.match(r"^([\d.]+) (?:cm )?→ ([\d.]+)(?: cm)?\. Scale factor\?$", p)
    if m: return {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [2, 0], [2, 1.2], [0, 1.2]], "s": [m[1], "", "", ""]}, {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3.6], [0, 3.6]], "s": [m[2], "", "", ""]}]}
    return None


add_figs(NOTES, {
    "m7u14s1p02": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 6], [0, 6]], "s": ["8 cm", "6 cm", "", ""], "right": [0, 1, 2, 3], "note": "plan 1 : 50"},
    "m7u14s1p03": SCALE(9, 1, "450 m", "?", ask="map") if False else {"kind": "dnl", "max": 10.4, "top": [[0, "0"], [1, "1 cm"], [9, "9 cm"]], "bot": [[0, "0"], [1, "?"], [9, "450 m"]], "names": ["plan", "real"]},
    "m7u14s1p07": {"kind": "dnl", "max": 13.8, "top": [[0, "0"], [1, "1 cm"], [12, "12 cm"]], "bot": [[0, "0"], [1, "?"], [12, "240 km"]], "names": ["map", "real"]},
    "m7u14s1p06": {"kind": "row", "items": [{"kind": "solid", "solid": "cuboid", "labels": {"a": "4.5 m"}}, {"kind": "solid", "solid": "cuboid", "labels": {"a": "?"}}], "caps": ["real car", "model 1 : 18"]},
    "m7u14s2p01": GRID([(-2, -2, "(−2, −2)"), (3, -2, "(3, −2)")]),
    "m7u14s2p02": {"kind": "coord", "x": [-6, 4], "y": [-1, 7], "polys": [{"pts": [[-4, 1], [2, 1], [2, 5], [-4, 5]]}]},
    "m7u14s2p03": GRID([(-6, 3, "(−6, 3)"), (2, 3, "(2, 3)")]),
    "m7u14s2p04": {"kind": "coord", "x": [-5, 2], "y": [-4, 7], "segs": [[0, 0, 0, 5], [0, 5, -3, 5], [-3, 5, -3, -2]], "points": [{"x": 0, "y": 0, "l": "start"}, {"x": -3, "y": -2, "l": "end"}]},
    "m7u14s2p07": GRID([(-1, 4, "(−1, 4)"), (-1, -2, "(−1, −2)")]),
    "m7u14s2a01": GRID([(-3, -1, "(−3, −1)"), (5, 4, "(5, 4)")]),
    "m7u14s2r07": GRID([(-1, 3, "A (−1, 3)")], pad=8) if False else {"kind": "coord", "x": [-9, 2], "y": [-1, 5], "points": [{"x": -1, "y": 3, "l": "A"}]},
    "m7u14s2p08": {"kind": "coord", "x": [-1, 5], "y": [-5, 6], "points": [{"x": 2, "y": -3, "l": "A"}]},
    "m7u14s3p01": {"kind": "coord", "x": [-5, 4], "y": [-4, 4], "polys": [{"pts": [[0, 0], [2, 0], [0, 3]]}]},
    "m7u14s3p06": {"kind": "coord", "x": [-6, 3], "y": [-1, 8], "points": [{"x": 1, "y": 1, "l": "(1, 1)"}, {"x": -4, "y": 6, "l": "(−4, 6)"}]},
    "m7u14s4p01": {"kind": "coord", "x": [-1, 5], "y": [-6, 6], "polys": [{"pts": [[1, 2], [3, 2], [1, 5]]}], "lines": [{"y": 0, "dash": True, "col": "#D62F4B"}]},
    "m7u14s4p04": GRID([(2, 7, "(2, 7)")], [{"y": 4}]),
    "m7u14s4p06": GRID([(-3, 2, "(−3, 2)")]),
    "m7u14s4a01": {"kind": "coord", "x": [-1, 7], "y": [-1, 7], "points": [{"x": 2, "y": 5, "l": "(2, 5)"}], "lines": [{"m": 1, "c": 0, "dash": True, "col": "#D62F4B", "label": "y = x"}]},
    "m7u14s4a03": GRID([(3, -5, "(3, −5)")], [{"y": 2}]),
    "m7u14s5r06": {"kind": "row", "items": [{"kind": "flow", "nodes": [{"x": 240, "y": 160, "t": "→"}], "edges": []}, {"kind": "flow", "nodes": [{"x": 240, "y": 160, "t": "↓"}], "edges": []}], "caps": ["before", "after"]},
    "m7u14s5p06": {"kind": "clock", "h": 12, "m": 20},
    "m7u14s6p01": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 3], [0, 3]], "s": ["4", "3", "", ""], "right": [0, 1, 2, 3]},
    "m7u14s6p02": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 3], [0, 3]], "s": ["4", "3", "", ""], "right": [0, 1, 2, 3]},
    "m7u14s6p04": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [5, 0], [2.6, 4.6]], "s": ["5", "6", "7"]}, {"kind": "shape", "pts": [[0, 0], [15, 0], [7.8, 13.8]], "s": ["15", "", "?"]}]},
    "m7u14s6p05": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [5, 0], [5, 2], [0, 2]], "s": ["5", "2", "", ""]}, {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 4], [0, 4]], "s": ["8", "4", "", ""]}]},
    "m7u14s6p06": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [10, 0], [10, 15], [0, 15]], "s": ["10 cm", "15 cm", "", ""]}, {"kind": "shape", "pts": [[0, 0], [25, 0], [25, 37.5], [0, 37.5]], "s": ["25 cm", "?", "", ""]}]},
    "m7u14s6a01": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [3, 0], [3, 3], [0, 3]], "note": "9 cm²"}, {"kind": "shape", "pts": [[0, 0], [9, 0], [9, 9], [0, 9]], "note": "81 cm²"}]},
    "m7u14s6a02": {"kind": "solid", "solid": "cuboid", "labels": {"a": "2 cm", "b": "2 cm", "c": "2 cm"}},
    "m7u14s6r08": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [5, 0], [5, 1], [0, 1]], "s": ["5", "1", "", ""]}, {"kind": "shape", "pts": [[0, 0], [25, 0], [25, 5], [0, 5]], "s": ["25", "?", "", ""]}]},
})
auto_figs(NOTES, _pic)
test_pic = _pic


def _tpic(q):
    """Unit Test prompts: the given points on a grid (never the image), map scales as double number lines, the shape and its enlargement with the asked side left as ?"""
    p = q["prompt"]; pts = [(N_(a), N_(b), f"({a}, {b})") for a, b in _re.findall(_P, p)]
    if "rectangle are" in p: return GRID(pts)
    m = _re.search(r"in the line (x|y) = (−?\d+)|mirror line (x|y) = (−?\d+)", p)
    if m and pts: return GRID(pts, [{m[1]: N_(m[2])}])
    if m: return {"kind": "coord", "x": [-1, 9], "y": [-1, 5], "lines": [{m[3]: N_(m[4]), "dash": True, "col": "#D62F4B"}], "points": [{"x": N_(m[4]) + 5, "y": 2, "l": "P"}]}
    if pts and _re.search(r"^(Reflect|Rotate|Translate|Find the distance|In which quadrant|Point B)", p):
        lines = [{"y": 0}] if "x-axis" in p else [{"x": 0}] if "y-axis" in p else []
        if "about the origin" in p: pts.append((0, 0, "O"))
        return GRID(pts, lines)
    m = _re.search(r"1 cm represents (\d+) (km|m)\..*? (\d+) cm (?:long )?on the (?:map|plan)|1 cm represents (\d+) (km|m)\. Two towns are (\d+) cm", p)
    if m: g = [x for x in m.groups() if x]; return SCALE(1, float(g[2]), f"{g[0]} {g[1]}", "")
    m = _re.search(r"1 cm represents (\d+) (m|km)\. A real wall is (\d+) m", p)
    if m: return SCALE(1, int(m[3]) / int(m[1]), f"{m[1]} {m[2]}", f"{m[3]} {m[2]}", ask="map")
    m = _re.search(r"scale 1 : (\d+)\. A garden is (\d+) cm", p)
    if m: return SCALE(1, float(m[2]), f"{int(m[1])} cm", "")
    m = _re.search(r"side of (\d+) cm becomes (\d+) cm", p)
    if m:
        m2 = _re.search(r"Another side was (\d+) cm", p)
        if m2: return {"kind": "shape", "pts": [[0, 0], [int(m[1]), 0], [int(m[1]), int(m2[1])], [0, int(m2[1])]], "s": [f"{m[1]} cm", f"{m2[1]} cm", "", ""], "right": [0, 1, 2, 3], "note": f"{m[1]} cm → {m[2]} cm"}
        return {"kind": "dnl", "max": int(m[2]) * 1.15, "top": [[0, "0"], [int(m[1]), f"{m[1]} cm"]], "bot": [[0, "0"], [int(m[2]), f"{m[2]} cm"]], "names": ["shape", "image"]}
    m = _re.search(r"rectangle (\d+) cm by (\d+) cm is enlarged by scale factor (\d+)", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [int(m[2]), 0], [int(m[2]), int(m[1])], [0, int(m[1])]], "s": [f"{m[2]} cm", f"{m[1]} cm", "", ""], "right": [0, 1, 2, 3]}
    m = _re.search(r"triangle with an angle of (\d+)°", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [5, 0], [1.6, 3.2]], "a": [f"{m[1]}°", "", ""]}
    return _pic(q)


test_pic = _tpic
