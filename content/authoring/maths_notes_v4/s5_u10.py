# -*- coding: utf-8 -*-
"""Stage 5 · Unit 10 Angles – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, explain

NOTES = {}
PT = lambda angles, labels=None, line=False: dict({"kind": "anglept", "angles": angles, "start": 0}, **({"labels": labels} if labels else {}), **({"line": True} if line else {}))


def ty(id, prompt, right, **kw):
    return mcq(id, prompt, [(w, w == right, "") for w in ["acute", "right", "obtuse", "straight"]], "", "", fixed=True, **kw)


# =====================================================================================================
# 10.1 Estimating and measuring angles
# =====================================================================================================
NOTES[(10, "10.1")] = L(
    H("Laptop screen",
      "You open a laptop a little, then wider, then flat on the table.",
      "How could you describe how far it is open using numbers? Think about it before you read on."),
    R("Right angles",
      "A square corner is a right angle.",
      qq=num("m5u10s1t01", "How many right angles make a full turn?", 4, "", "4.")),
    I("Degrees and types of angle",
      "Angles are measured in **degrees (°)**. A full turn is 360°, a right angle is 90°.",
      table=[["Type", "Size", "Example"], ["acute", "less than 90°", "a slightly open laptop (30°)"], ["right", "exactly 90°", "corner of a book"], ["obtuse", "between 90° and 180°", "a laptop opened wide (120°)"], ["straight", "180°", "the laptop flat"]],
      fig=PT([40], ["40°"])),
    I("Estimating and measuring",
      "**Estimate** first: compare with a right angle. Is it smaller (acute) or bigger (obtuse)? About half a right angle is 45°.",
      "**Measure** with a **protractor**: put the centre on the vertex, line 0° up with one arm, read the scale that starts at 0° on that arm."),
    Y("Type",
      ty("m5u10s1t02", "An angle of 135° is…", "obtuse")),
    M("How do I measure an angle?",
      "Estimate: acute or obtuse?",
      "Place the protractor centre on the vertex.",
      "Line 0° up with one arm.",
      "Read the scale starting from that 0°; check against your estimate."),
    W("Classify",
      "Classify 72°, 90°, 150°.",
      [("72 < 90", ""), ("90 exactly", ""), ("150 between 90 and 180", "")],
      "acute, right, obtuse"),
    W("Estimate",
      "An angle looks a little bigger than half a right angle.",
      [("half a right angle = 45°", "")],
      "about 50°"),
    W("Which scale?",
      "One arm is on 0° of the inner scale; the other arm crosses 65 (inner) and 115 (outer).",
      [("start from inner 0°", ""), ("acute angle", "")],
      "65°"),
    W("Turning",
      "A clock's minute hand moves from 12 to 3.",
      [("¼ turn", "")],
      "90°"),
    Y("Estimate",
      mcq("m5u10s1t03", "Best estimate for an angle a bit less than a right angle:", [("80°", True, ""), ("120°", False, ""), ("30°", False, "")], "", "")),
    ER("Reading the wrong scale",
       "An obtuse angle is measured.",
       ["The protractor shows 60 and 120; the answer is 60°."],
       0,
       "An obtuse angle is more than 90°, so it is 120°.",
       [("120°", "")],
       "Find the first wrong line.", id="m5u10s1t04"),
    X("Reading the wrong scale",
      "Estimate first – it tells you which number is sensible."),
    T("Real life",
      "Skateboard ramps, ladders against walls and road signs all depend on angles."),
    K("What to remember",
      "acute < 90°; right = 90°; obtuse 90°–180°; straight = 180°.",
      "Estimate before measuring.",
      "Protractor: centre on vertex, 0° on one arm."),
    stops=[
        (0, mcq("m5u10s1k01", "Before you read on: angles are measured in…", [("degrees", True, ""), ("centimetres", False, "")], "", "")),
        (4, ty("m5u10s1k02", "40° is…", "acute")),
        (9, ty("m5u10s1k03", "180° is…", "straight")),
        (14, num("m5u10s1k04", "Quick check: degrees in a full turn?", 360, "", "")),
    ],
    practice={
        "req": [
            ty("m5u10s1r01", "25° is…", "acute", obj="O1"),
            ty("m5u10s1r02", "90° is…", "right", obj="O1"),
            ty("m5u10s1r03", "110° is…", "obtuse", obj="O1"),
            ty("m5u10s1r04", "89° is…", "acute", obj="O1"),
            ty("m5u10s1r05", "175° is…", "obtuse", obj="O1"),
            num("m5u10s1r06", "Half a right angle?", 45, "", "", obj="O1"),
            num("m5u10s1r07", "Degrees in a half turn?", 180, "", "", obj="O1"),
            mcq("m5u10s1r08", "The corner of a door is…", [("a right angle", True, ""), ("acute", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m5u10s1p01", "Minute hand from 12 to 6. Degrees?", 180, "", "", obj="O1"),
            num("m5u10s1p02", "Minute hand from 12 to 1. Degrees?", 30, "360 ÷ 12.", "", obj="O1"),
            mcq("m5u10s1p03", "Protractor reads 50 and 130 for an obtuse angle. The angle?", [("130°", True, ""), ("50°", False, "")], "", "", obj="O1"),
            explain("m5u10s1p04", "Explain why estimating first helps when using a protractor.", [("choose the right scale / check", ["scale|check|sensible|which number|right number"])], 1, "It tells you whether the angle is acute or obtuse, so you read the correct scale and can check the answer.", "", obj="O1"),
            mcq("m5u10s1p05", "Order smallest first: obtuse, acute, right", [("acute, right, obtuse", True, ""), ("right, acute, obtuse", False, "")], "", "", obj="O1"),
            num("m5u10s1p06", "How many 30° angles make a right angle?", 3, "", "", obj="O1"),
            mcq("m5u10s1p07", "Best estimate for a wide-open door (just under straight):", [("160°", True, ""), ("100°", False, "")], "", "", obj="O1"),
            ty("m5u10s1p08", "The angle between clock hands at 4 o'clock (120°) is…", "obtuse", obj="O1"),
        ],
        "adv": [
            num("m5u10s1a01", "* Advanced. Angle between clock hands at 2 o'clock?", 60, "", "", diff="H", obj="O1"),
            num("m5u10s1a02", "* Advanced. Smaller angle between clock hands at 5 o'clock?", 150, "", "", diff="H", obj="O1"),
            explain("m5u10s1a03", "* Advanced. Can a triangle have two obtuse angles? Explain.", [("no", ["\\bno\\b|cannot|can't"]), ("over 180", ["180|too big|more than"])], 2, "No – two obtuse angles already add to more than 180°, and a triangle's angles total 180°.", "", diff="VH", obj="O1"),
        ],
        "more": [
            ty("m5u10s1m01", "60° is…", "acute", obj="O1"),
            ty("m5u10s1m02", "100° is…", "obtuse", obj="O1"),
            num("m5u10s1m03", "Degrees in a right angle?", 90, "", "", obj="O1"),
            num("m5u10s1m04", "Two right angles?", 180, "", "", obj="O1"),
            ty("m5u10s1m05", "An angle of 10° is…", "acute", obj="O1"),
            mcq("m5u10s1m06", "We measure angles with a…", [("protractor", True, ""), ("ruler", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 10.2 Angles on a straight line
# =====================================================================================================
NOTES[(10, "10.2")] = L(
    H("Bent straw",
      "A straight straw is bent so one part makes a **65°** angle with the table.",
      "What is the other angle on the table side? Think about it before you read on."),
    R("Straight angle",
      "A straight line is a half turn.",
      qq=num("m5u10s2t01", "Degrees on a straight line?", 180, "", "180°.")),
    I("Angles on a straight line add to 180°",
      "Angles that meet at a point on a straight line **add up to 180°**.",
      fig=PT([65, 115], ["65°", "?"], line=True),
      then=["Straw: 180° − 65° = **115°**."]),
    I("More than two angles",
      "With three angles on a line, add the known ones and subtract from 180°: 40° + 70° + ? = 180° → ? = 70°."),
    Y("Missing",
      num("m5u10s2t02", "One angle on a straight line is 30°. The other?", 150, "", "150°.")),
    M("How do I find a missing angle on a straight line?",
      "Check the angles are on one straight line.",
      "Add the known angles.",
      "Subtract from 180°.",
      "Check: all angles add to 180°."),
    W("Two angles",
      "One angle is 108°.",
      [("180 − 108", "")],
      "72°"),
    W("Three angles",
      "Angles 35°, 90° and ?.",
      [("35 + 90 = 125", ""), ("180 − 125", "")],
      "55°"),
    W("Equal angles",
      "Two equal angles on a straight line.",
      [("180 ÷ 2", "")],
      "90° each"),
    W("Check",
      "Do 75°, 50°, 60° lie on a straight line?",
      [("75 + 50 + 60 = 185", "")],
      "no (not 180°)"),
    Y("Three",
      num("m5u10s2t03", "Angles 20°, 100°, ? on a straight line.", 60, "", "60°.")),
    ER("Subtracting from 360°",
       "One angle on a straight line is 140°.",
       ["360 − 140 = 220°"],
       0,
       "A straight line is 180°: 180 − 140 = 40°.",
       [("40°", "")],
       "Find the first wrong line.", id="m5u10s2t04"),
    X("Using 360° instead of 180°",
      "Straight line = half turn = 180°."),
    T("Real life",
      "Carpenters check cuts on a straight plank: the two angles must make 180°."),
    K("What to remember",
      "Angles on a straight line add to 180°.",
      "Missing angle = 180° − known angles.",
      "Check your total."),
    stops=[
        (0, num("m5u10s2k01", "A straight straw is bent. One part makes an angle of 65° with the table. How big is the angle on the other side, in degrees?", 115, "The two angles lie on a straight line.", "180 − 65 = 115°.", errs=[(25, "That makes 90° together. A straight line is 180°."), (295, "That makes a full turn. A straight line is only half a turn.")], fig={'kind': 'anglept', 'angles': [65, 115], 'start': 0, 'labels': ['65°', '?'], 'line': True})),
        (4, num("m5u10s2k02", "180 − 65?", 115, "", "")),
        (9, num("m5u10s2k03", "180 − 108?", 72, "", "")),
        (14, num("m5u10s2k04", "Quick check: 90° and ? on a straight line.", 90, "", "")),
    ],
    practice={
        "req": [
            num("m5u10s2r01", "One angle 50°. Other?", 130, "", "", obj="O2"),
            num("m5u10s2r02", "One angle 120°. Other?", 60, "", "", obj="O2"),
            num("m5u10s2r03", "One angle 45°. Other?", 135, "", "", obj="O2"),
            num("m5u10s2r04", "One angle 90°. Other?", 90, "", "", obj="O2"),
            num("m5u10s2r05", "One angle 17°. Other?", 163, "", "", obj="O2"),
            num("m5u10s2r06", "30°, 60°, ?", 90, "", "", obj="O2"),
            num("m5u10s2r07", "45°, 45°, ?", 90, "", "", obj="O2"),
            num("m5u10s2r08", "Two equal angles on a line. Each?", 90, "", "", obj="O2"),
        ],
        "prac": [
            num("m5u10s2p01", "25°, 80°, ?", 75, "", "", obj="O2"),
            num("m5u10s2p02", "Three equal angles on a line. Each?", 60, "", "", obj="O2"),
            mcq("m5u10s2p03", "Can 100°, 50°, 40° be on a straight line?", [("no – total 190°", True, ""), ("yes", False, "")], "", "", obj="O2"),
            explain("m5u10s2p04", "Explain how to find the missing angle when 64° is on a straight line.", [("180", ["180"]), ("116", ["116"])], 2, "180° − 64° = 116°.", "", obj="O2"),
            num("m5u10s2p05", "One angle is twice the other on a straight line. The smaller?", 60, "3 parts = 180.", "", obj="O2"),
            num("m5u10s2p06", "10°, 20°, 30°, ?", 120, "", "", obj="O2"),
            ty("m5u10s2p07", "One angle is 70°. The other is…", "obtuse", obj="O2"),
            num("m5u10s2p08", "A door opens 35° from a straight wall line. Angle on the other side?", 145, "", "", obj="O2"),
        ],
        "adv": [
            num("m5u10s2a01", "* Advanced. Angles x, x and 40° lie on a straight line. x?", 70, "", "", diff="H", obj="O2"),
            num("m5u10s2a02", "* Advanced. One angle is 30° more than the other on a straight line. The bigger?", 105, "", "", diff="H", obj="O2"),
            explain("m5u10s2a03", "* Advanced. Explain why two acute angles cannot make a straight line.", [("less than 90 each", ["90|less"]), ("total less than 180", ["180"])], 2, "Each acute angle is less than 90°, so together they are less than 180°.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m5u10s2m01", "One angle 100°. Other?", 80, "", "", obj="O2"),
            num("m5u10s2m02", "One angle 150°. Other?", 30, "", "", obj="O2"),
            num("m5u10s2m03", "One angle 60°. Other?", 120, "", "", obj="O2"),
            num("m5u10s2m04", "One angle 135°. Other?", 45, "", "", obj="O2"),
            num("m5u10s2m05", "40°, 40°, ?", 100, "", "", obj="O2"),
            num("m5u10s2m06", "One angle 1°. Other?", 179, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)


def _line(q):   # section 2: angles on a straight line
    import re
    m = re.match(r"^One angle (\d+)°\. Other\?$", q["prompt"])
    if m and "s2" in q["id"]: a = int(m[1]); return {"kind": "anglept", "angles": [a, 180 - a], "labels": [f"{a}°", "?"]}
    return None


auto_figs(NOTES, _line)
test_pic = lambda q: _line(q) or __import__("maths_notes_v4.pic_primary", fromlist=["pic"]).pic(q)

# ---- hand-drawn pictures (Dec 2026): angles on a straight line (algebra ones not drawn to scale) ----
from maths_notes_v4.pic_primary import hand
_ln = lambda a, labs, ns=False: dict({"kind": "anglept", "angles": a, "labels": labs, "line": True}, **({"note": "not drawn to scale"} if ns else {}))
hand(NOTES, {
    "s2p05": _ln([75, 105], ["x", "2x"], True), "s2p08": _ln([35, 145], ["35°", "?"]),
    "s2a01": _ln([60, 70, 50], ["x", "x", "40°"], True), "s2a02": _ln([80, 100], ["x", "x + 30°"], True),
})
