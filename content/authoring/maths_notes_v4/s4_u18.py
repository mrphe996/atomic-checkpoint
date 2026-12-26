# -*- coding: utf-8 -*-
"""Stage 4 · Unit 18 Position, direction and movement – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain
from maths_notes_v4.s9_common import pt

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
P = lambda pts, l=None: dict({"pts": pts}, **({"l": l} if l else {}))
CELLS = lambda cells, cols, rows, **k: dict({"kind": "cells", "cells": cells, "cols": cols, "rows": rows, "grid": True}, **k)
DIR = lambda id, prompt, right, **kw: mcq(id, prompt, [(d, d == right, "") for d in ["north", "east", "south", "west"]], "", "", fixed=True, **kw)

# =====================================================================================================
# 18.1 Position and movement
# =====================================================================================================
NOTES[(18, "18.1")] = L(
    H("Park map",
      "On a park map the café is at **(2, 5)** and the playground at **(6, 1)**. North is at the top.",
      "Which direction do you walk from the café to the playground? Think before you read on."),
    R("Grids",
      "Across first, then up.",
      qq=num("m4u18s1t01", "In (2, 5), how far across?", 2, "", "2.")),
    I("Coordinates",
      "A point on a grid is written **(across, up)**. Start at (0, 0), go **across** the x-axis, then **up** the y-axis.",
      fig=CO([0, 7], [0, 6], points=[{"x": 2, "y": 5, "l": "café"}, {"x": 6, "y": 1, "l": "play"}])),
    I("Compass directions and translations",
      "The four compass directions: **north** (up), **east** (right), **south** (down), **west** (left).",
      "Moving a point or shape without turning it is a **translation**: café (2, 5) → playground (6, 1) is **4 east and 4 south** (4 right, 4 down)."),
    Y("Read",
      pt("m4u18s1t02", "Point 3 across and 4 up?", 3, 4, "", "(3, 4).")),
    M("How do I use coordinates and directions?",
      "Read across (x) first, then up (y).",
      "Right = east, left = west, up = north, down = south.",
      "Count squares to describe a move.",
      "In a translation every point moves the same way."),
    W("Plot",
      "Plot (4, 0).",
      [("4 across, 0 up", "")],
      "on the x-axis"),
    W("Direction",
      "From (1, 1) to (1, 5).",
      [("x the same, y up 4", "")],
      "4 north"),
    W("Translate",
      "(3, 2) moves 2 east and 3 north.",
      [("x + 2 = 5", ""), ("y + 3 = 5", "")],
      "(5, 5)"),
    W("Describe",
      "(6, 4) → (2, 4).",
      [("x down by 4", "")],
      "4 west"),
    Y("Translate",
      pt("m4u18s1t03", "(1, 3) moves 3 east?", 4, 3, "", "(4, 3).")),
    ER("Up before across",
       "Point 2 across and 5 up.",
       ["(5, 2)"],
       0,
       "Across comes first: (2, 5).",
       [("(2, 5)", "")],
       "Find the first wrong line.", id="m4u18s1t04"),
    X("Writing (up, across)",
      "Along the corridor, then up the stairs."),
    T("Real life",
      "Maps, treasure hunts, board games and robots use coordinates and compass directions."),
    K("What to remember",
      "(across, up).",
      "N up, E right, S down, W left.",
      "Translation: slide, no turning."),
    stops=[
        (0, mcq("m4u18s1k01", "On a park map, north is at the top. The café is at (2, 5) and the playground is at (6, 1). Which way do you walk from the café to the playground?", [("east and south", True, ""), ("west and north", False, "That is the way back, from the playground to the café.")], "From 2 to 6 across: is that right or left?", "From 2 to 6 is right: east. From 5 to 1 is down: south.")),
        (4, DIR("m4u18s1k02", "Right on a map (north at the top) is…", "east")),
        (9, pt("m4u18s1k03", "The point (3, 2) moves 2 east and 3 north. Where does it land? Write it like (4, 1).", 5, 5, "East is across: the first number. North is up: the second number.", "3 + 2 = 5 and 2 + 3 = 5: (5, 5).")),
        (14, pt("m4u18s1k04", "Quick check: which point is 2 across and 5 up? Write it like (4, 1).", 2, 5, "Across comes first, then up.", "2 across and 5 up: (2, 5).")),
    ],
    practice={
        "req": [
            pt("m4u18s1r01", "4 across, 1 up?", 4, 1, "", "", obj="O1"),
            pt("m4u18s1r02", "0 across, 3 up?", 0, 3, "", "", obj="O1"),
            DIR("m4u18s1r03", "Down the map is…", "south", obj="O1"),
            DIR("m4u18s1r04", "Left on the map is…", "west", obj="O1"),
            pt("m4u18s1r05", "(2, 2) moves 3 north?", 2, 5, "", "", obj="O1"),
            pt("m4u18s1r06", "(5, 4) moves 2 west?", 3, 4, "", "", obj="O1"),
            pt("m4u18s1r07", "(6, 6) moves 4 south?", 6, 2, "", "", obj="O1"),
            DIR("m4u18s1r08", "(1, 1) → (5, 1) is a move…", "east", obj="O1"),
        ],
        "prac": [
            pt("m4u18s1p01", "(3, 1) moves 2 east and 4 north?", 5, 5, "", "", obj="O1"),
            mcq("m4u18s1p02", "(5, 6) → (2, 3) is…", [("3 west, 3 south", True, ""), ("3 east, 3 north", False, "")], "", "", obj="O1"),
            pt("m4u18s1p03", "A square has corners (1, 1), (3, 1), (3, 3). Fourth?", 1, 3, "", "", obj="O1"),
            explain("m4u18s1p04", "Explain how to get from (2, 5) to (6, 1).", [("4 east/right", ["4 ?(east|right)"]), ("4 south/down", ["4 ?(south|down)"])], 2, "Move 4 east (right) and 4 south (down).", "", obj="O1"),
            DIR("m4u18s1p05", "Facing north, turn a half turn. Now facing…", "south", obj="O1"),
            DIR("m4u18s1p06", "Facing east, turn a quarter turn clockwise. Now facing…", "south", obj="O1"),
            pt("m4u18s1p07", "Triangle (1, 1), (3, 1), (1, 4) moves 2 east. New position of (1, 4)?", 3, 4, "", "", obj="O1"),
            mcq("m4u18s1p08", "In a translation the shape…", [("does not turn", True, ""), ("turns", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            pt("m4u18s1a01", "* Advanced. A robot at (0, 0) goes 3 N, 5 E, 1 S, 2 W. Where is it?", 3, 2, "", "", diff="H", obj="O1"),
            DIR("m4u18s1a02", "* Advanced. Facing west, turn three quarter turns clockwise. Now facing…", "south", diff="VH", obj="O1"),
            explain("m4u18s1a03", "* Advanced. Give directions for a robot from (1, 1) to (4, 6) using only N and E.", [("3 E", ["3 ?e"]), ("5 N", ["5 ?n"])], 2, "3 east and 5 north (in any order).", "", diff="H", obj="O1"),
        ],
        "more": [
            pt("m4u18s1m01", "1 across, 2 up?", 1, 2, "", "", obj="O1"),
            pt("m4u18s1m02", "5 across, 5 up?", 5, 5, "", "", obj="O1"),
            DIR("m4u18s1m03", "Up the map is…", "north", obj="O1"),
            pt("m4u18s1m04", "(1, 1) moves 1 east?", 2, 1, "", "", obj="O1"),
            pt("m4u18s1m05", "(3, 3) moves 1 south?", 3, 2, "", "", obj="O1"),
            mcq("m4u18s1m06", "First number in a coordinate is…", [("across", True, ""), ("up", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 18.2 Reflecting 2D shapes
# =====================================================================================================
NOTES[(18, "18.2")] = L(
    H("Mirror writing",
      "Hold a picture of a shape against a mirror. The reflection looks flipped.",
      "How far behind the mirror does each corner seem to be? Think before you read on."),
    R("Symmetry",
      "A line of symmetry splits a shape into matching halves.",
      qq=num("m4u18s2t01", "Lines of symmetry in a square?", 4, "", "4.")),
    I("Reflection",
      "A **reflection** flips a shape over a **mirror line**. Each point of the image is the **same distance** from the mirror line as the original, on the **other side**.",
      fig=CELLS([[0, 0], [1, 0], [0, 1], [0, 2], [5, 0], [4, 0], [5, 1], [5, 2]], 6, 3, mirror={"x": 3}),
      then=["The L-shape on the left is reflected in the vertical line to make the shape on the right."]),
    I("Horizontal mirror lines",
      "With a **horizontal** mirror line, squares above move the same distance **below** the line (and vice versa).",
      "The reflected shape is the same size but faces the opposite way."),
    Y("Distance",
      num("m4u18s2t02", "A corner is 3 squares left of a vertical mirror line. How far right is its image?", 3, "", "3.")),
    M("How do I reflect a shape?",
      "Reflect one corner at a time.",
      "Count squares from the corner to the mirror line.",
      "Count the same number on the other side.",
      "Join the new corners; check the shape is flipped."),
    W("Vertical line",
      "A square 1 square left of the line.",
      [("same distance on the right", "")],
      "1 square right of the line"),
    W("Touching the line",
      "A corner on the mirror line.",
      [("distance 0", "")],
      "stays on the line"),
    W("Horizontal line",
      "A point 2 squares above the line.",
      [("2 squares below", "")],
      "2 below"),
    W("Check",
      "Does the image face the same way?",
      [("flipped", "")],
      "no – it faces the opposite way"),
    Y("Horizontal",
      num("m4u18s2t03", "A point 4 squares below a horizontal mirror line. How far above is its image?", 4, "", "4.")),
    ER("Sliding instead of flipping",
       "Reflect an arrow pointing right in a vertical mirror line.",
       ["The image points right too."],
       0,
       "A reflection flips it: the image points left.",
       [("points left", "")],
       "Find the first wrong line.", id="m4u18s2t04"),
    X("Sliding the shape instead of flipping it",
      "Measure each point's distance to the line."),
    T("Real life",
      "Lakes reflect mountains; the word AMBULANCE is printed backwards so drivers read it in their mirror."),
    K("What to remember",
      "Same distance from the mirror line, other side.",
      "Reflect corner by corner.",
      "The image is flipped."),
    stops=[
        (0, mcq("m4u18s2k01", "Before you go on: the reflection is…", [("the same distance behind", True, ""), ("twice as far", False, "")], "", "")),
        (4, mcq("m4u18s2k02", "Is the reflected shape the same size?", [("yes", True, ""), ("no", False, "")], "", "")),
        (9, mcq("m4u18s2k03", "A corner on the mirror line…", [("stays on the line", True, ""), ("moves 1 square", False, "")], "", "")),
        (14, mcq("m4u18s2k04", "Quick check: an arrow pointing right reflected in a vertical line points…", [("left", True, ""), ("right", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m4u18s2r01", "2 squares left of a vertical line → image how far right?", 2, "", "", obj="O2"),
            num("m4u18s2r02", "5 squares right → image how far left?", 5, "", "", obj="O2"),
            num("m4u18s2r03", "1 square above a horizontal line → image how far below?", 1, "", "", obj="O2"),
            num("m4u18s2r04", "On the line → image distance from the line?", 0, "", "", obj="O2"),
            mcq("m4u18s2r05", "An arrow pointing up, horizontal mirror line. Image points…", [("down", True, ""), ("up", False, "")], "", "", obj="O2"),
            mcq("m4u18s2r06", "An arrow pointing up, vertical mirror line. Image points…", [("up", True, ""), ("down", False, "")], "", "", obj="O2"),
            mcq("m4u18s2r07", "Reflection changes a shape's…", [("direction it faces", True, ""), ("size", False, "")], "", "", obj="O2"),
            mcq("m4u18s2r08", "A mirror line going up and down is…", [("vertical", True, ""), ("horizontal", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            pt("m4u18s2p01", "Mirror line x = 4 (vertical). Reflect (2, 3).", 6, 3, "2 left → 2 right.", "", obj="O2"),
            pt("m4u18s2p02", "Mirror line x = 4. Reflect (5, 1).", 3, 1, "", "", obj="O2"),
            pt("m4u18s2p03", "Mirror line y = 3 (horizontal). Reflect (2, 5).", 2, 1, "", "", obj="O2"),
            explain("m4u18s2p04", "Explain how to reflect a point that is 3 squares left of a vertical mirror line.", [("3 squares", ["3|three"]), ("other side / right", ["right|other side"])], 2, "Count 3 squares to the line, then 3 more on the other side (right).", "", obj="O2"),
            pt("m4u18s2p05", "Mirror line x = 4. Reflect (4, 2).", 4, 2, "On the line.", "", obj="O2"),
            mcq("m4u18s2p06", "Which capital letter looks the same after reflecting in a vertical line?", [("A", True, ""), ("F", False, "")], "", "", obj="O2"),
            pt("m4u18s2p07", "Mirror line y = 3. Reflect (5, 0).", 5, 6, "", "", obj="O2"),
            mcq("m4u18s2p08", "Reflecting twice in the same line gives…", [("the original shape", True, ""), ("a bigger shape", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            pt("m4u18s2a01", "* Advanced. Mirror line x = 5. A point's image is (8, 2). The point?", 2, 2, "", "", diff="H", obj="O2"),
            explain("m4u18s2a02", "* Advanced. A triangle (1, 1), (3, 1), (1, 3) is reflected in x = 4. Give the image corners.", [("7,1", ["7, ?1"]), ("5,1", ["5, ?1"]), ("7,3", ["7, ?3"])], 3, "(7, 1), (5, 1), (7, 3).", "", diff="VH", obj="O2"),
            mcq("m4u18s2a03", "* Advanced. Write 'MOM' and reflect it in a vertical line. It reads…", [("MOM", True, ""), ("WOW", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m4u18s2m01", "1 square left → image how far right?", 1, "", "", obj="O2"),
            num("m4u18s2m02", "3 squares above → image how far below?", 3, "", "", obj="O2"),
            mcq("m4u18s2m03", "A reflection…", [("flips", True, ""), ("slides only", False, "")], "", "", obj="O2"),
            mcq("m4u18s2m04", "A flat line across the page is…", [("horizontal", True, ""), ("vertical", False, "")], "", "", obj="O2"),
            mcq("m4u18s2m05", "The image is…", [("the same size", True, ""), ("bigger", False, "")], "", "", obj="O2"),
            num("m4u18s2m06", "4 squares right → image how far left?", 4, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the square and the mirror line, never the image ----
from maths_notes_v4.pic_primary import hand
def _sq(side, d):
    C = 2 * d + 2
    if side in "LR": return {"kind": "cells", "cells": [[0 if side == "L" else C - 1, 0]], "cols": C, "rows": 1, "grid": True, "mirror": {"x": d + 1}}
    return {"kind": "cells", "cells": [[0, 0 if side == "U" else C - 1]], "cols": 1, "rows": C, "grid": True, "mirror": {"y": d + 1}}
hand(NOTES, {
    "s2r01": _sq("L", 2), "s2r02": _sq("R", 5), "s2r03": _sq("U", 1), "s2m01": _sq("L", 1), "s2m02": _sq("U", 3), "s2m06": _sq("R", 4),
    "s2a01": {"kind": "coord", "x": [0, 10], "y": [0, 6], "points": [{"x": 8, "y": 2, "l": "image (8, 2)"}], "lines": [{"x": 5, "label": "x = 5"}]},
    "s1a01": {"kind": "coord", "x": [0, 8], "y": [0, 6], "points": [{"x": 0, "y": 0, "l": "start"}]},
})
