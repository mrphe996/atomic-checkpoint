# -*- coding: utf-8 -*-
"""Stage 6 · Unit 13 Angles – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
PT = lambda angles, labels=None, line=False: dict({"kind": "anglept", "angles": angles, "start": 0}, **({"labels": labels} if labels else {}), **({"line": True} if line else {}))

# =====================================================================================================
# 13.1 Measuring and drawing angles
# =====================================================================================================
NOTES[(13, "13.1")] = L(
    H("Ramp angle",
      "A skateboard ramp must not be steeper than **35°**. A builder measures the angle between the ramp and the ground with a protractor.",
      "How do you read a protractor correctly – the inner or the outer numbers? Think about it before you read on."),
    R("Types of angle",
      "Acute < 90°; right = 90°; obtuse between 90° and 180°; reflex > 180°.",
      qq=mcq("m6u13s1t01", "An angle of 125° is …", [("obtuse", True, ""), ("acute", False, "")], "", "")),
    I("Measuring with a protractor",
      "1. Put the centre cross on the **vertex** (the corner).",
      "2. Line up the **zero line** with one arm of the angle.",
      "3. Read from the scale that **starts at 0** on that arm, counting round to the other arm.",
      "**Estimate first**: is it acute or obtuse? A 35° ramp angle is acute – if you read 145° you used the wrong scale.",
      fig=PT([35, 145], ["35°", ""], line=True)),
    I("Drawing an angle",
      "Draw one arm with a ruler; mark the vertex. Place the protractor on the vertex with 0 along the arm.",
      "Count round to the angle and make a dot; join the vertex to the dot. Label the angle.",
      "Reflex angles: draw 360° − the angle as the inside angle, then mark the outside (e.g. 250° → draw 110°)."),
    Y("Scale",
      mcq("m6u13s1t02", "A protractor shows 50 on one scale and 130 on the other for an acute angle. The angle is …", [("50°", True, ""), ("130°", False, "")], "", "")),
    M("How do I measure or draw an angle?",
      "Estimate first (acute, obtuse or reflex?).",
      "Centre on the vertex; zero line along one arm.",
      "Read the scale that starts at 0 on that arm.",
      "Check against your estimate."),
    W("Obtuse",
      "An angle reads 70 and 110 on the two scales and is wider than a right angle.",
      [("obtuse → 110°", "")],
      "110°"),
    W("Reflex",
      "Draw an angle of 300°.",
      [("360 − 300 = 60", ""), ("draw 60° and mark the outside angle", "")],
      "draw 60°, mark the reflex angle"),
    W("Around a point",
      "Angles around a point are 120°, 95° and x.",
      [("360 − 215 = 145", "")],
      "145°"),
    W("On a straight line",
      "Two angles on a line: 62° and x.",
      [("180 − 62 = 118", "")],
      "118°"),
    Y("Line",
      num("m6u13s1t03", "Angles on a straight line: 47° and x. x?", 133, "", "133°.")),
    ER("Wrong scale",
       "A ramp angle is clearly acute.",
       ["the protractor reads 145°", "so the ramp is 145°"],
       1,
       "An acute angle is less than 90°: the other scale gives 35°.",
       [("use the scale starting at 0 → 35°", "")],
       "Find the first wrong line.", id="m6u13s1t04"),
    X("Reading the wrong scale",
      "Estimate first and start from 0."),
    T("Real life",
      "Builders, designers and sports coaches (e.g. a kick angle) measure angles."),
    K("What to remember",
      "Estimate: acute, right, obtuse, reflex.",
      "Centre on the vertex, zero on one arm.",
      "Read from 0.",
      "Line 180°, point 360°."),
    stops=[
        (0, mcq("m6u13s1k01", "Before you read on: a 35° ramp is …", [("acute", True, ""), ("obtuse", False, "")], "", "")),
        (4, mcq("m6u13s1k02", "Put the protractor's centre on the …", [("vertex", True, ""), ("end of an arm", False, "")], "", "")),
        (9, num("m6u13s1k03", "To draw 250°, draw an inside angle of?", 110, "", "")),
        (14, num("m6u13s1k04", "Quick check: around a point 120°, 95°, x. x?", 145, "", "")),
    ],
    practice={
        "req": [
            mcq("m6u13s1r01", "75° is …", [("acute", True, ""), ("obtuse", False, "")], "", "", obj="O1"),
            mcq("m6u13s1r02", "200° is …", [("reflex", True, ""), ("obtuse", False, "")], "", "", obj="O1"),
            num("m6u13s1r03", "Line: 110° and x. x?", 70, "", "", obj="O1"),
            num("m6u13s1r04", "Point: 90°, 90°, 100°, x. x?", 80, "", "", obj="O1"),
            num("m6u13s1r05", "Reflex 330°: inside angle to draw?", 30, "", "", obj="O1"),
            mcq("m6u13s1r06", "Readings 40 and 140, obtuse angle:", [("140°", True, ""), ("40°", False, "")], "", "", obj="O1"),
            num("m6u13s1r07", "A right angle (degrees)?", 90, "", "", obj="O1"),
            num("m6u13s1r08", "Angle in a quarter turn (degrees)?", 90, "", "", obj="O1"),
        ],
        "prac": [
            num("m6u13s1p01", "Three equal angles around a point. Each?", 120, "", "", obj="O1"),
            num("m6u13s1p02", "Line: x, x and 40°. x?", 70, "", "", obj="O1"),
            mcq("m6u13s1p03", "The hands of a clock at 3:00 make …", [("a right angle", True, ""), ("an obtuse angle", False, "")], "", "", obj="O1"),
            explain("m6u13s1p04", "Explain how to measure a reflex angle with a 180° protractor.", [("measure inside angle", ["inside|smaller|other angle"]), ("subtract from 360", ["360"])], 2, "Measure the inside (smaller) angle, then subtract it from 360°.", "", obj="O1"),
            num("m6u13s1p05", "Angle between clock hands at 1:00?", 30, "", "", obj="O1"),
            num("m6u13s1p06", "Point: 135°, 2x, x. x?", 75, "3x = 225.", "", obj="O1"),
            mcq("m6u13s1p07", "Estimate an angle a bit bigger than a right angle:", [("about 100°", True, ""), ("about 60°", False, "")], "", "", obj="O1"),
            num("m6u13s1p08", "Reflex angle when the inside angle is 85°?", 275, "", "", obj="O1"),
        ],
        "adv": [
            num("m6u13s1a01", "* Advanced. Angle between clock hands at 4:00 (smaller angle)?", 120, "", "", diff="H", obj="O1"),
            num("m6u13s1a02", "* Advanced. Five equal angles around a point. Each?", 72, "", "", diff="H", obj="O1"),
            explain("m6u13s1a03", "* Advanced. Why should you estimate before measuring an angle?", [("check / catch wrong scale", ["check|scale|mistake|wrong|sense"])], 1, "An estimate tells you if the angle is acute or obtuse, so you notice if you read the wrong scale.", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m6u13s1m01", "45° is …", [("acute", True, ""), ("reflex", False, "")], "", "", obj="O1"),
            mcq("m6u13s1m02", "170° is …", [("obtuse", True, ""), ("acute", False, "")], "", "", obj="O1"),
            num("m6u13s1m03", "Line: 90° and x?", 90, "", "", obj="O1"),
            num("m6u13s1m04", "Full turn?", 360, "", "", obj="O1"),
            num("m6u13s1m05", "Half turn?", 180, "", "", obj="O1"),
            num("m6u13s1m06", "Line: 30° and x?", 150, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 13.2 Angles in a triangle
# =====================================================================================================
NOTES[(13, "13.2")] = L(
    H("Paper triangle trick",
      "Draw any triangle on paper, tear off its three corners and put them together, points touching.",
      "What do you notice about the three angles? Try it before you read on."),
    R("Angles on a line",
      "Angles on a straight line add to 180°.",
      qq=num("m6u13s2t01", "Line: 65° and x. x?", 115, "", "115°.")),
    I("The angle sum",
      "The three torn corners always fit together to make a **straight line**. So the angles in any triangle **add to 180°**.",
      fig=SH([[0, 0], [7, 0], [2, 4]], ang=["58°", "39°", "?"])),
    I("Finding a missing angle",
      "Subtract the known angles from 180°: 180 − 58 − 39 = **83°**.",
      "Special triangles: an **equilateral** triangle has three 60° angles; an **isosceles** triangle has two equal angles; a **right-angled** triangle has one 90° angle.",
      table=[["Triangle", "Angles"], ["equilateral", "60°, 60°, 60°"], ["isosceles, top 40°", "40°, 70°, 70°"], ["right-angled with 35°", "90°, 35°, 55°"]]),
    Y("Missing",
      num("m6u13s2t02", "Triangle angles 72° and 48°. Third?", 60, "", "60°.")),
    M("How do I find a missing angle in a triangle?",
      "Add the known angles.",
      "Subtract from 180°.",
      "Use special facts (right angle 90°, isosceles equal angles).",
      "Check: all three add to 180°."),
    W("Right-angled",
      "A right-angled triangle has an angle of 27°.",
      [("180 − 90 − 27 = 63", "")],
      "63°"),
    W("Isosceles",
      "An isosceles triangle has a top angle of 50°.",
      [("180 − 50 = 130", ""), ("130 ÷ 2 = 65", "")],
      "65° and 65°"),
    W("Isosceles base given",
      "An isosceles triangle has two angles of 35°.",
      [("180 − 70 = 110", "")],
      "110°"),
    W("Is it possible?",
      "Can a triangle have angles 100°, 50° and 40°?",
      [("100 + 50 + 40 = 190", "not 180")],
      "no"),
    Y("Isosceles",
      num("m6u13s2t03", "Isosceles triangle, top angle 80°. Each base angle?", 50, "", "50°.")),
    ER("Used 360°",
       "Triangle angles 70° and 60°. Third?",
       ["360 − 130 = 230°"],
       0,
       "Triangles add to 180°: 180 − 130 = 50°.",
       [("180 − 130 = 50°", "")],
       "Find the first wrong line.", id="m6u13s2t04"),
    X("Using 360° for a triangle",
      "Triangle 180°; quadrilateral 360°."),
    T("Real life",
      "Roof trusses, bridges and bike frames are built from triangles; engineers calculate their angles."),
    K("What to remember",
      "Angles in a triangle add to 180°.",
      "Missing angle = 180 − the others.",
      "Equilateral: 60° each.",
      "Isosceles: two equal angles."),
    stops=[
        (0, mcq("m6u13s2k01", "Before you read on: the corners make …", [("a straight line", True, ""), ("a full circle", False, "")], "", "")),
        (4, num("m6u13s2k02", "Angles in a triangle add to?", 180, "", "")),
        (9, num("m6u13s2k03", "Missing angle 180 − 58 − 39?", 83, "", "")),
        (14, num("m6u13s2k04", "Quick check: how big is each angle of an equilateral triangle, in degrees?", 60, "The three angles are equal. What do they add up to?", "180 ÷ 3 = 60°.", errs=[(180, "That is all three angles together."), (90, "Three right angles are more than a triangle has.")])),
    ],
    practice={
        "req": [
            num("m6u13s2r01", "Angles 50°, 60°, x. x?", 70, "", "", obj="O2"),
            num("m6u13s2r02", "Angles 90°, 45°, x. x?", 45, "", "", obj="O2"),
            num("m6u13s2r03", "Angles 110°, 35°, x. x?", 35, "", "", obj="O2"),
            num("m6u13s2r04", "Right-angled with 52°. Third?", 38, "", "", obj="O2"),
            num("m6u13s2r05", "Isosceles top 30°. Base angle?", 75, "", "", obj="O2"),
            num("m6u13s2r06", "Isosceles base angles 40°. Top?", 100, "", "", obj="O2"),
            mcq("m6u13s2r07", "Possible triangle?", [("60°, 70°, 50°", True, ""), ("90°, 90°, 10°", False, "")], "", "", obj="O2"),
            num("m6u13s2r08", "Angles 25°, 25°, x. x?", 130, "", "", obj="O2"),
        ],
        "prac": [
            num("m6u13s2p01", "Angles x, 2x, 3x. Smallest?", 30, "6x = 180.", "", obj="O2"),
            num("m6u13s2p02", "Angles x, x, 2x. Largest?", 90, "", "", obj="O2"),
            mcq("m6u13s2p03", "Can a triangle have two obtuse angles?", [("No", True, "They'd add to more than 180°."), ("Yes", False, "")], "", "", obj="O2"),
            explain("m6u13s2p04", "Explain why each angle of an equilateral triangle is 60°.", [("all equal", ["equal|same"]), ("180 ÷ 3", ["180|÷ ?3|three"])], 2, "All three angles are equal and add to 180°, so each is 180 ÷ 3 = 60°.", "", obj="O2"),
            num("m6u13s2p05", "A triangle has angles 47° and 68°. Third?", 65, "", "", obj="O2"),
            num("m6u13s2p06", "Right-angled isosceles triangle: each other angle?", 45, "", "", obj="O2"),
            mcq("m6u13s2p07", "A triangle with angles 30°, 60°, 90° is …", [("right-angled", True, ""), ("isosceles", False, "")], "", "", obj="O2"),
            num("m6u13s2p08", "Angles 3x, 4x, 5x. Largest?", 75, "12x = 180.", "", obj="O2"),
        ],
        "adv": [
            num("m6u13s2a01", "* Advanced. A triangle's angles are in the ratio 1 : 2 : 6. Largest?", 120, "", "", diff="VH", obj="O2"),
            explain("m6u13s2a02", "* Advanced. Use the triangle fact to explain why a quadrilateral's angles add to 360°.", [("split into two triangles", ["two triangles|2 triangles|diagonal"]), ("2 × 180", ["2 ?× ?180|360|180 ?\\+ ?180"])], 2, "A diagonal splits a quadrilateral into two triangles: 2 × 180° = 360°.", "", diff="H", obj="O2"),
            num("m6u13s2a03", "* Advanced. An isosceles triangle has one angle of 100°. Each of the others?", 40, "100° must be the top.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m6u13s2m01", "Angles 60°, 60°, x?", 60, "", "", obj="O2"),
            num("m6u13s2m02", "Angles 90°, 30°, x?", 60, "", "", obj="O2"),
            num("m6u13s2m03", "Angles 100°, 40°, x?", 40, "", "", obj="O2"),
            num("m6u13s2m04", "Angles 80°, 80°, x?", 20, "", "", obj="O2"),
            num("m6u13s2m05", "Angles 45°, 45°, x?", 90, "", "", obj="O2"),
            num("m6u13s2m06", "Angles 120°, 30°, x?", 30, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): triangles drawn to the true angles, the asked angle marked '?' ----
from maths_notes_v4.pic_primary import hand
from maths_notes_v4.kit4 import tri_pts
_ns = lambda f: dict(f, note="not drawn to scale")
_tri = lambda A, B, la, lb, lc: {"kind": "shape", "pts": tri_pts(A, B), "ang": [la, lb, lc]}
hand(NOTES, {
    "s1r05": {"kind": "anglept", "angles": [330, 30], "labels": ["330°", "?"]},
    "s1p08": {"kind": "anglept", "angles": [85, 275], "labels": ["85°", "?"]},
    "s1m03": {"kind": "anglept", "angles": [90, 90], "labels": ["90°", "x"]},
    "s1m06": {"kind": "anglept", "angles": [30, 150], "labels": ["30°", "x"]},
    "s2r04": _tri(90, 52, "90°", "52°", "?"), "s2r05": _tri(75, 75, "?", "?", "30°"),
    "s2p01": _ns(_tri(52, 63, "x", "2x", "3x")), "s2p02": _ns(_tri(52, 63, "x", "x", "2x")), "s2p08": _ns(_tri(52, 63, "3x", "4x", "5x")),
    "s2p05": _tri(47, 68, "47°", "68°", "?"), "s2p06": _tri(45, 45, "?", "?", "90°"), "s2a01": _ns(_tri(52, 63, "1 part", "2 parts", "6 parts")),
    "s2a03": _tri(40, 40, "?", "?", "100°"),
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps, tri_pts
add_figs(NOTES, {"m6u13s2p05": steps("m6u13s2p05", "A triangle has angles of 47° and 68°. Find the third angle. Show your working.", 65, [[115, 65]],
    ["47 + 68 = 115", "180 − 115 = 65"], "The angles in a triangle add up to 180°.", "47 + 68 = 115, so the third angle is 180 − 115 = 65°.",
    traps=[(115, "That is the two given angles added. Take it away from 180°.")], diff="M", obj="O2", fig={"kind": "shape", "pts": tri_pts(47, 68), "ang": ["47°", "68°", "?"]}),
  "m6u13s2a03": steps("m6u13s2a03", "* Advanced. An isosceles triangle has one angle of 100°. Find each of the other two angles. Show your working.", 40, [[80, 40]],
    ["180 − 100 = 80", "80 ÷ 2 = 40"], "The other two angles are equal and share what is left of 180°.", "180 − 100 = 80 is shared equally: 80 ÷ 2 = 40°.",
    traps=[(80, "80° is for both angles together. Share it between the two equal angles."), (100, "Two angles of 100° would already be more than 180°.")], diff="H", obj="O2",
    fig={"kind": "shape", "pts": tri_pts(40, 40), "ang": ["?", "?", "100°"]})})
