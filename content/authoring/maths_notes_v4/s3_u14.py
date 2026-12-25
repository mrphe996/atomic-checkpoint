# -*- coding: utf-8 -*-
"""Stage 3 · Unit 14 Angles and movement – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain
from maths_notes_v4.s4_u08 import CMP
from maths_notes_v4.s4_u18 import DIR

NOTES = {}
PT = lambda angles, labels=None: dict({"kind": "anglept", "angles": angles, "start": 0}, **({"labels": labels} if labels else {}))
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
TURN = lambda id, prompt, right, **kw: mcq(id, prompt, [(t, t == right, "") for t in ["quarter turn", "half turn", "three-quarter turn", "whole turn"]], "", "", fixed=True, **kw)

# =====================================================================================================
# 14.1 Angles and turns
# =====================================================================================================
NOTES[(14, "14.1")] = L(
    H("Spinning round",
      "In PE you face the board, then turn until you face the door on your right.",
      "How much of a full turn did you make? Think before you read on."),
    R("Clockwise",
      "Clock hands turn clockwise.",
      qq=mcq("m3u14s1t01", "Which way do clock hands turn?", [("clockwise", True, ""), ("anticlockwise", False, "")], "", "")),
    I("Turns",
      table=[["Turn", "Right angles", "Example"], ["quarter turn", "1", "face the board → face the right wall"], ["half turn", "2", "face the board → face the back"], ["three-quarter turn", "3", "board → left wall (clockwise)"], ["whole turn", "4", "back to the board"]],
      then=["A **quarter turn** is a **right angle**."]),
    I("Comparing angles with a right angle",
      "An angle is the amount of turn between two lines. Use a right-angle checker (the corner of paper): angles are **smaller than**, **equal to** or **bigger than** a right angle.",
      fig=PT([90], ["right angle"])),
    Y("Turn",
      TURN("m3u14s1t02", "Turning from facing front to facing back is a…", "half turn")),
    M("How do I describe turns and angles?",
      "Count right angles: 1 quarter, 2 half, 3 three-quarters, 4 whole.",
      "Say clockwise or anticlockwise.",
      "Check angles with a right-angle checker.",
      "Smaller, equal or bigger than a right angle."),
    W("Clock",
      "Minute hand from 12 to 3.",
      [("one right angle", "")],
      "quarter turn"),
    W("Clock",
      "Minute hand from 12 to 6.",
      [("two right angles", "")],
      "half turn"),
    W("Angle",
      "The corner of a book.",
      [("fits the checker", "")],
      "a right angle"),
    W("Angle",
      "A slice of pizza tip.",
      [("narrower than the checker", "")],
      "smaller than a right angle"),
    Y("Clock",
      TURN("m3u14s1t03", "Minute hand from 12 to 9 (clockwise):", "three-quarter turn")),
    ER("Counting a half turn as a quarter",
       "Face front, turn to face back.",
       ["quarter turn"],
       0,
       "That is 2 right angles – a half turn.",
       [("half turn", "")],
       "Find the first wrong line.", id="m3u14s1t04"),
    X("Mixing up quarter and half turns",
      "Count the right angles."),
    T("Real life",
      "Turning a key, a steering wheel or a door handle; dance moves."),
    K("What to remember",
      "Quarter turn = right angle.",
      "Half = 2, three-quarter = 3, whole = 4 right angles.",
      "Compare angles with a right angle."),
    stops=[
        (0, mcq("m3u14s1k01", "You face the board. You turn to the right until you face the wall on your right. How much of a full turn is that?", [("quarter turn", True, ""), ("half turn", False, "After a half turn the board is behind you."), ("three-quarter turn", False, "After a three-quarter turn to the right you face the wall on your left."), ("whole turn", False, "After a whole turn you face the board again.")], "Try it: stand up, look at one wall and turn to the wall on your right.", "From the board to the wall on your right is 1 right angle: a quarter turn.", fixed=True)),
        (4, num("m3u14s1k02", "Right angles in a whole turn?", 4, "", "")),
        (9, TURN("m3u14s1k03", "Minute hand 12 to 6:", "half turn")),
        (14, TURN("m3u14s1k04", "Quick check: front to back:", "half turn")),
    ],
    practice={
        "req": [
            TURN("m3u14s1r01", "1 right angle:", "quarter turn", obj="O1"),
            TURN("m3u14s1r02", "2 right angles:", "half turn", obj="O1"),
            TURN("m3u14s1r03", "4 right angles:", "whole turn", obj="O1"),
            TURN("m3u14s1r04", "Minute hand 12 to 3:", "quarter turn", obj="O1"),
            CMP("m3u14s1r05", "Corner of a door:", "a right angle", obj="O1"),
            CMP("m3u14s1r06", "Open scissors, a little:", "smaller than a right angle", obj="O1"),
            CMP("m3u14s1r07", "A wide-open book:", "bigger than a right angle", obj="O1"),
            num("m3u14s1r08", "Right angles in a square?", 4, "", "", obj="O1"),
        ],
        "prac": [
            TURN("m3u14s1p01", "Minute hand 3 to 9:", "half turn", obj="O1"),
            TURN("m3u14s1p02", "Minute hand 6 to 9:", "quarter turn", obj="O1"),
            num("m3u14s1p03", "Right angles in a three-quarter turn?", 3, "", "", obj="O1"),
            explain("m3u14s1p04", "Explain how to check if an angle is a right angle.", [("corner / checker", ["corner|checker|paper|square"])], 1, "Put a right-angle checker (paper corner) on it – if it fits exactly, it is a right angle.", "", obj="O1"),
            num("m3u14s1p05", "Right angles in a rectangle?", 4, "", "", obj="O1"),
            mcq("m3u14s1p06", "Anticlockwise is…", [("the opposite way to clock hands", True, ""), ("the same way as clock hands", False, "")], "", "", obj="O1"),
            TURN("m3u14s1p07", "Two quarter turns make a…", "half turn", obj="O1"),
            CMP("m3u14s1p08", "Clock hands at 2 o'clock:", "smaller than a right angle", obj="O1"),
        ],
        "adv": [
            TURN("m3u14s1a01", "* Advanced. A quarter turn then a half turn, same direction:", "three-quarter turn", diff="H", obj="O1"),
            explain("m3u14s1a02", "* Advanced. A three-quarter turn clockwise ends in the same place as which anticlockwise turn?", [("quarter anticlockwise", ["quarter"])], 1, "A quarter turn anticlockwise.", "", diff="VH", obj="O1"),
            num("m3u14s1a03", "* Advanced. How many right angles in 2 whole turns?", 8, "", "", diff="H", obj="O1"),
        ],
        "more": [
            TURN("m3u14s1m01", "3 right angles:", "three-quarter turn", obj="O1"),
            num("m3u14s1m02", "Right angles in a half turn?", 2, "", "", obj="O1"),
            CMP("m3u14s1m03", "Corner of a book:", "a right angle", obj="O1"),
            mcq("m3u14s1m04", "A quarter turn is a…", [("right angle", True, ""), ("whole turn", False, "")], "", "", obj="O1"),
            TURN("m3u14s1m05", "Turn all the way round:", "whole turn", obj="O1"),
            num("m3u14s1m06", "Quarter turns in a whole turn?", 4, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 14.2 Direction, position and movement
# =====================================================================================================
NOTES[(14, "14.2")] = L(
    H("Treasure grid",
      "On a treasure map grid, a pirate starts at the palm tree, walks **3 squares east** and **2 squares north**.",
      "Where does he end up? How would you describe it? Think before you read on."),
    R("Left and right",
      "Right is east on a map with north at the top.",
      qq=mcq("m3u14s2t01", "Which is the opposite of north?", [("south", True, ""), ("east", False, "")], "", "")),
    I("Compass directions",
      "**North** is up, **south** is down, **east** is right, **west** is left (with north at the top of the map).",
      "Remember: **N**ever **E**at **S**oggy **W**affles, clockwise from north."),
    I("Position on a grid",
      "Describe a position by counting **across**, then **up**: the palm tree is at (1, 1). 3 east and 2 north → **(4, 3)**.",
      fig=CO([0, 6], [0, 5], points=[{"x": 1, "y": 1, "l": "palm"}, {"x": 4, "y": 3, "l": "X"}])),
    Y("Direction",
      DIR("m3u14s2t02", "Moving to the right on the map is…", "east")),
    M("How do I describe position and movement?",
      "North up, south down, east right, west left.",
      "Count the squares moved in each direction.",
      "Position: across, then up.",
      "Describe moves: '3 east, 2 north'."),
    W("Move",
      "From (2, 2), go 3 north.",
      [("up 3", "")],
      "(2, 5)"),
    W("Move",
      "From (5, 4), go 2 west.",
      [("left 2", "")],
      "(3, 4)"),
    W("Describe",
      "From (1, 1) to (1, 4).",
      [("up 3", "")],
      "3 north"),
    W("Turn",
      "Facing north, quarter turn clockwise.",
      [("N → E", "")],
      "facing east"),
    Y("Turn",
      DIR("m3u14s2t03", "Facing east, quarter turn clockwise. Now facing…", "south")),
    ER("Mixing east and west",
       "Move right 2 squares on the map.",
       ["2 west"],
       0,
       "Right is east: 2 east.",
       [("2 east", "")],
       "Find the first wrong line.", id="m3u14s2t04"),
    X("Mixing up east and west",
      "Clockwise from north: N, E, S, W."),
    T("Real life",
      "Maps, compasses, video-game characters and robot toys use directions."),
    K("What to remember",
      "N up, E right, S down, W left.",
      "Position: across then up.",
      "Describe moves by squares and direction."),
    stops=[
        (0, mcq("m3u14s2k01", "A pirate starts at a palm tree. He walks 3 squares east and then 2 squares north. Is he further east than the palm tree now?", [("yes", True, ""), ("no", False, "He walked 3 squares east. Going north does not take him back.")], "Does walking north take him back to the west?", "He is 3 squares east of the palm tree. Going north does not change that.")),
        (4, DIR("m3u14s2k02", "Down the map is…", "south")),
        (9, mcq("m3u14s2k03", "From (2, 2), 3 north is…", [("(2, 5)", True, ""), ("(5, 2)", False, "")], "", "")),
        (14, DIR("m3u14s2k04", "Quick check: right on the map is…", "east")),
    ],
    practice={
        "req": [
            DIR("m3u14s2r01", "Up the map:", "north", obj="O2"),
            DIR("m3u14s2r02", "Left on the map:", "west", obj="O2"),
            DIR("m3u14s2r03", "Opposite of east:", "west", obj="O2"),
            DIR("m3u14s2r04", "Facing north, half turn:", "south", obj="O2"),
            mcq("m3u14s2r05", "From (3, 1), go 2 north.", [("(3, 3)", True, ""), ("(5, 1)", False, "")], "", "", obj="O2"),
            mcq("m3u14s2r06", "From (4, 4), go 1 south.", [("(4, 3)", True, ""), ("(4, 5)", False, "")], "", "", obj="O2"),
            mcq("m3u14s2r07", "From (2, 3), go 2 east.", [("(4, 3)", True, ""), ("(0, 3)", False, "")], "", "", obj="O2"),
            mcq("m3u14s2r08", "(1, 2) → (1, 5) is…", [("3 north", True, ""), ("3 east", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            mcq("m3u14s2p01", "From (1, 1), 3 east and 2 north:", [("(4, 3)", True, ""), ("(3, 4)", False, "")], "", "", obj="O2"),
            mcq("m3u14s2p02", "(5, 5) → (2, 5) is…", [("3 west", True, ""), ("3 east", False, "")], "", "", obj="O2"),
            DIR("m3u14s2p03", "Facing south, quarter turn clockwise:", "west", obj="O2"),
            explain("m3u14s2p04", "Describe the route from (2, 1) to (5, 4).", [("3 east", ["3 ?(east|right)"]), ("3 north", ["3 ?(north|up)"])], 2, "3 east and 3 north.", "", obj="O2"),
            DIR("m3u14s2p05", "Facing west, quarter turn anticlockwise:", "south", obj="O2"),
            mcq("m3u14s2p06", "From (4, 2), 1 west and 3 north:", [("(3, 5)", True, ""), ("(5, 5)", False, "")], "", "", obj="O2"),
            DIR("m3u14s2p07", "Facing north, three-quarter turn clockwise:", "west", obj="O2"),
            mcq("m3u14s2p08", "First number in a position is…", [("across", True, ""), ("up", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            mcq("m3u14s2a01", "* Advanced. A robot at (0, 0): 4 N, 3 E, 1 S. Where?", [("(3, 3)", True, ""), ("(4, 3)", False, "")], "", "", diff="H", obj="O2"),
            explain("m3u14s2a02", "* Advanced. Give two different routes from (1, 1) to (3, 4).", [("2 east 3 north", ["2 ?e|east"]), ("3 north", ["3 ?n|north"])], 2, "e.g. 2 east then 3 north, or 3 north then 2 east.", "", diff="H", obj="O2"),
            DIR("m3u14s2a03", "* Advanced. Facing east, turn a half turn then a quarter turn clockwise:", "north", diff="VH", obj="O2"),
        ],
        "more": [
            DIR("m3u14s2m01", "Opposite of north:", "south", obj="O2"),
            DIR("m3u14s2m02", "Opposite of west:", "east", obj="O2"),
            mcq("m3u14s2m03", "From (2, 2), 1 east:", [("(3, 2)", True, ""), ("(2, 3)", False, "")], "", "", obj="O2"),
            mcq("m3u14s2m04", "From (2, 2), 1 north:", [("(2, 3)", True, ""), ("(3, 2)", False, "")], "", "", obj="O2"),
            DIR("m3u14s2m05", "Facing north, quarter turn clockwise:", "east", obj="O2"),
            mcq("m3u14s2m06", "A compass shows…", [("directions", True, ""), ("temperature", False, "")], "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the clock at the start of the turn ----
from maths_notes_v4.pic_primary import hand
hand(NOTES, {"s1r04": {"kind": "clock", "h": 12, "m": 0}, "s1p01": {"kind": "clock", "h": 12, "m": 15}, "s1p02": {"kind": "clock", "h": 12, "m": 30}})
