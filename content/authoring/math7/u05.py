# -*- coding: utf-8 -*-
"""Stage 7 Mathematics · Unit 5 Angles and constructions (5.1 A sum of 360°, 5.2 Intersecting lines, 5.3 Drawing lines and
quadrilaterals). Upgraded lesson (v2): why each method works, paired examples that differ in one condition, prediction checks before the reveal,
and Practice built from decisions (test a claim, find all, spot the error, work backwards) rather than repeated routines.
Written by the Camday teaching team."""
from kit import *

U = Unit(5, "Angles and Constructions", "Geometry and measure",
         "Angles at a point, angles on a straight line, vertically opposite angles, angles in a triangle and quadrilateral, and accurate drawing of lines and quadrilaterals.",
         {"O1": {"code": "7Gg.01", "sec": "5.1", "codeNote": "", "t": "Know that angles at a point add up to 360° and use this to find missing angles."},
          "O2": {"code": "7Gg.02", "sec": "5.2", "codeNote": "", "t": "Recognise angles on a straight line, vertically opposite angles and the angles of a triangle, and find missing angles."},
          "O3": {"code": "7Gg.03", "sec": "5.3", "codeNote": "", "t": "Draw parallel and perpendicular lines and construct quadrilaterals accurately with a ruler and protractor."}})
TRI = lambda a, b, c: {"kind": "shape", "pts": [[0, 0], [8, 0], [3, 5]], "ang": [a, b, c]}
# Dec 2026: Unit Test pictures drawn to scale from each question's own numbers
from maths_notes_v4.kit4 import tri_pts, quad_pts
PT = lambda angles, labels, start=0, line=False: dict({"kind": "anglept", "angles": angles, "labels": labels, "start": start}, **({"line": True} if line else {}))
TRIS = lambda A, B, ang, **k: dict({"kind": "shape", "pts": tri_pts(A, B), "ang": ang}, **k)
QUAD = lambda a, b, c, d, ang: {"kind": "shape", "pts": quad_pts(a, b, c, d), "ang": ang}
X4 = lambda a, labels: PT([a, 180 - a, a, 180 - a], labels, start=15)
EXT = lambda A, B, ang, ext, hl=None: dict({"kind": "shape", "pts": tri_pts(A, B), "v": ["A", "B", "C"], "ang": ang, "ext": {"side": [1, 2], "v": "D", "ang": ext}}, **({"hl": hl} if hl is not None else {}))

# ================================================================== 5.1
s = U.section("5.1", "A sum of 360°", ["O1"])
s.idea("Angles at a point", ["A full turn is **360°**. Angles that meet at a point and fill the full turn **add up to 360°**.",
       "The angles inside any **quadrilateral** also add up to 360° (it splits into two triangles of 180°)."], fig={"kind": "shape", "pts": [[0, 0], [7, 0], [8, 4], [1, 5]], "ang": ["75°", "105°", "80°", "100°"]})
s.example("Missing angle at a point", "Three angles at a point are 120°, 95° and x. Find x.", [("120 + 95 = 215", ""), ("360 − 215 = 145", "")], "x = 145°")
s.check(N("Angles at a point are 90°, 150° and x. Find x.", 120, "°", units=["°"], o="O1"))
s.idea("Why a quadrilateral makes 360°", ["Draw one diagonal: the quadrilateral splits into two triangles. Each triangle's angles add up to 180°, and together they make exactly the four angles of the quadrilateral.",
       "So 180° + 180° = 360°. This works for every quadrilateral, even one that does not look regular."], table={"head": ["", "Triangle 1", "Triangle 2", "Quadrilateral"], "rows": [["Angle total", "180°", "180°", "360°"]]})
s.check(MC("Before you read on: a quadrilateral has three right angles. What is the fourth angle?", "90°", [("180°", "90 + 90 + 90 = 270, and 360 − 270 = 90."), ("270°", "That is the total of the three right angles.")], o="O1"))
s.example("Equal angles at a point", "Four equal angles meet at a point with an angle of 100°. Find each of the equal angles.", [("360 − 100 = 260", "what the four equal angles share"), ("260 ÷ 4 = 65", "")], "65°",
          p=["Check: 4 × 65 + 100 = 360."])
s.mistake("180 or 360?", ["Angles on a straight line make 180°; angles all the way round a point make 360°."])


def p1(r):
    a, b = r.randint(40, 150), r.randint(40, 150)
    if a + b >= 340: return None
    return N(f"Three angles meet at a point. Two are {a}° and {b}°. Find the third angle, c.", 360 - a - b, "°", units=["°"], o="O1", fig=PT([a, b, 360 - a - b], [f"{a}°", f"{b}°", "c"], start=20))
def p2(r):
    a, b, c = r.randint(60, 120), r.randint(60, 120), r.randint(60, 120); d = 360 - a - b - c
    if d <= 20: return None
    if max(a, b, c, d) >= 175: return None
    return N("Find the missing angle x in the quadrilateral.", d, "°", units=["°"], o="O1", fig=QUAD(a, b, c, d, [f"{a}°", f"{b}°", f"{c}°", "x"]))
def p3(r):
    n = pick(r, [3, 4, 5, 6, 8, 9, 10, 12])
    return N(f"{n} equal angles meet at a point. How big is each angle?", 360 / n, "°", units=["°"], o="O1", fig=PT([360 / n] * n, ["?"] + [""] * (n - 1), start=90))
def p4(r):
    x = r.randint(30, 80); k = r.randint(2, 3)
    rest = 360 - (k + 1) * x
    if rest <= 0: return None
    return N(f"Angles at a point are x, {k}x and {rest}°. Find x.", x, "°", units=["°"], o="O1", d="H", reason=f"{k + 1}x + {rest} = 360 → x = {x}.", fig=PT([x, k * x, rest], ["x", f"{k}x", f"{rest}°"], start=10))
def p5(r):
    a = r.randint(60, 120); b = r.randint(60, 120); c = 360 - a - b
    if not 40 < c < 200: return None
    return TB("Two angles of a kite-shaped quadrilateral are known. Complete the table.", ["Angle", "Size (°)"], [["Sum of all four angles", B(360)], ["Sum of the other two angles", B(c)]], o="O1", data={"head": ["Angle", "A", "B"], "rows": [["Size", f"{a}°", f"{b}°"]]})
def p6(r):
    t = pick(r, [90, 180, 270, 360, 45])
    names = {90: "a quarter turn", 180: "a half turn", 270: "three quarters of a turn", 360: "a full turn", 45: "an eighth of a turn"}
    return N(f"How many degrees are in {names[t]}?", t, "°", units=["°"], o="O1")
def p7(r):
    rows = [("Angles at a point", "360°"), ("Angles on a straight line", "180°"), ("Angles in a triangle", "180°"), ("Angles in a quadrilateral", "360°")]
    return GD("What do the angles add up to?", "Total", rows, o="O1", extra=["90°"])
def p8(r):
    a = r.randint(70, 120)
    return N(f"A quadrilateral has three equal angles of {a}°. Find the fourth angle.", 360 - 3 * a, "°", units=["°"], o="O1", d="H", fig=QUAD(a, a, a, 360 - 3 * a, [f"{a}°", f"{a}°", f"{a}°", "?"])) if 360 - 3 * a > 25 and 360 - 3 * a < 175 else None


def a1(r):   # could these be the angles of a quadrilateral?
    good = r.sample([(90, 90, 100, 80), (120, 60, 120, 60), (70, 110, 85, 95), (100, 100, 80, 80)], 2)
    bad = r.sample([(90, 90, 90, 100), (120, 120, 60, 70), (80, 80, 80, 80), (100, 110, 90, 80)], 2)
    f = lambda t: ", ".join(f"{x}°" for x in t)
    return MS("Select ALL the sets of angles that could be the four angles of a quadrilateral.", [f(t) for t in good], [f(t) for t in bad], o="O1", d="H", reason="The four angles must add up to exactly 360°.")
def a2(r):   # algebra at a point
    k = r.randint(2, 4); rest = r.randint(100, 200); x = (360 - rest) / (k + 1)
    if x != int(x): return None
    return N(f"At a point there are angles of {rest}°, x and {k}x. Find x.", int(x), "°", units=["°"], o="O1", d="H", reason=f"x + {k}x = {k + 1}x = 360 − {rest} = {360 - rest}, so x = {int(x)}°.", fig=PT([rest, int(x), k * int(x)], [f"{rest}°", "x", f"{k}x"], start=0))
def a3(r):   # spot the error
    a, b, c = r.randint(60, 110), r.randint(60, 110), r.randint(60, 110)
    if a + b + c >= 350: return None
    return MC(f"A quadrilateral has angles {a}°, {b}° and {c}°. Nia takes {a + b + c}° away from 180° and says the fourth angle is {abs(180 - a - b - c)}°. What is the right answer?", f"{360 - a - b - c}°",
              [(f"{abs(180 - a - b - c)}°", "180° is the total for a triangle, not a quadrilateral."), (f"{a + b + c}°", "That is the total of the three angles.")], o="O1", d="H",
              reason=f"{a} + {b} + {c} = {a + b + c}; 360 − {a + b + c} = {360 - a - b - c}°.", fig=QUAD(a, b, c, 360 - a - b - c, [f"{a}°", f"{b}°", f"{c}°", "?"]) if 360 - a - b - c < 175 else None)
def a4(r):   # reflex angle decision
    a = r.randint(40, 140)
    return N(f"The smaller angle between two lines from a point is {a}°. What is the reflex angle on the other side?", 360 - a, "°", units=["°"], o="O1", d="H", reason=f"The two angles fill the full turn: 360 − {a} = {360 - a}°.", fig=PT([a, 360 - a], [f"{a}°", "?"], start=30))


s.std([p2, p7, p1, p3, p4, p5, p6, p8], EX("Explain why the angles in a quadrilateral add up to 360°.", [("a diagonal splits it into two triangles", ["two triangles|2 triangles|diagonal"]), ("2 × 180° = 360°", ["2 ?× ?180|180 ?\\+ ?180|360"])], "A diagonal splits a quadrilateral into two triangles. The angles of each triangle add to 180°, so the total is 2 × 180° = 360°.", o="O1"),
      deep=[a1, a2, a3, a4])

# ================================================================== 5.2
s = U.section("5.2", "Intersecting lines", ["O2"])
s.idea("Straight lines", ["Angles on a **straight line** add up to **180°**.",
       "When two lines cross, the opposite angles are equal: these are **vertically opposite angles**.", "The angles in a **triangle** add up to **180°**."], fig=TRI("60°", "50°", "70°"))
s.check(N("Two angles on a straight line are 65° and x. Find x.", 115, "°", units=["°"], o="O2"))
s.check(N("A triangle has angles 40° and 75°. Find the third angle.", 65, "°", units=["°"], o="O2"))
s.idea("Why vertically opposite angles are equal", ["When two lines cross, the angles a and b sit on one straight line, so a + b = 180°. The angles b and c also sit on a straight line, so b + c = 180°.",
       "Both a and c are '180° take away b', so a = c. No measuring needed – the reason works for every crossing."])
s.check(MC("Before you read on: two lines cross and one angle is 130°. What is the angle next to it?", "50°", [("130°", "That is the opposite angle, not the one next to it."), ("230°", "Next-door angles on a line add to 180°.")], o="O2"))
s.example("One angle gives all four", "Two lines cross. One angle is 72°. Find the other three angles.", [("next to it: 180 − 72 = 108°", "angles on a straight line"), ("opposite: 72°", "vertically opposite"), ("the last one: 108°", "opposite the 108°")], "72°, 108°, 72°, 108°")
s.mistake("Opposite, not next to", ["Vertically opposite angles are across the crossing point, not next to each other (those add to 180°)."])


def l1(r):
    a = r.randint(20, 160)
    return N(f"Two angles on a straight line are {a}° and x. Find x.", 180 - a, "°", units=["°"], o="O2", fig=PT([a, 180 - a], [f"{a}°", "x"], line=True))
def l2(r):
    a, b = r.randint(25, 90), r.randint(25, 90)
    return N("Find the missing angle in the triangle.", 180 - a - b, "°", units=["°"], o="O2", fig=TRI(f"{a}°", f"{b}°", "x"))
def l3(r):
    a = r.randint(25, 85)
    return N(f"Two straight lines cross. One angle is {a}°. Find the angle vertically opposite it.", a, "°", units=["°"], o="O2", fig={"kind": "parallel", "labels": {"a": f"{a}°", "c": "x"}})
def l4(r):
    a = r.randint(25, 85)
    return TB(f"Two straight lines cross. One angle is {a}°. Find the other three angles.", ["Angle", "Size (°)"], [["vertically opposite", B(a)], ["next to it (one side)", B(180 - a)], ["next to it (other side)", B(180 - a)]], o="O2", d="H")
def l5(r):
    a = r.randint(30, 80)
    return N(f"An isosceles triangle has two equal angles of {a}°. Find the third angle.", 180 - 2 * a, "°", units=["°"], o="O2", fig=TRI(f"{a}°", f"{a}°", "x"))
def l6(r):
    a = r.randint(20, 160); b = r.randint(10, 170 - a)
    return N(f"Three angles on a straight line are {a}°, {b}° and x. Find x.", 180 - a - b, "°", units=["°"], o="O2", fig=PT([a, b, 180 - a - b], [f"{a}°", f"{b}°", "x"], line=True)) if 180 - a - b >= 15 else None
def l7(r):
    a = r.randint(30, 70)
    return N(f"A right-angled triangle has one angle of {a}°. Find the other acute angle.", 90 - a, "°", units=["°"], o="O2", fig={"kind": "shape", "pts": [[0, 0], [7, 0], [0, 5]], "ang": ["", f"{a}°", "x"], "right": [0]})
def l8(r):
    x = r.randint(20, 50)
    return N(f"The angles of a triangle are x, 2x and {180 - 3 * x}°. Find x.", x, "°", units=["°"], o="O2", d="H", fig=TRIS(x, 2 * x, ["x", "2x", f"{180 - 3 * x}°"]))
def l9(r):
    a = r.randint(40, 80)
    return MC("Why are the angles in an equilateral triangle each 60°?", "they are equal and add to 180°", ["they are all right angles", "a full turn is 360°", "the sides are 60 cm"], o="O2")


def b1(r):   # reason choice
    rows = r.sample([("a = 180° − 65° because they are on a straight line", "Angles on a straight line"), ("the angle opposite 40° is 40°", "Vertically opposite angles"),
                     ("x = 180° − 50° − 60°", "Angles in a triangle"), ("y = 360° − 250°", "Angles at a point")], 4)
    return GD("Which reason goes with each step?", "Reason", rows, o="O2", d="H", extra=["Angles at a point"],
              reason="Name the fact you use: line 180°, triangle 180°, point 360°, vertically opposite angles are equal.")
def b2(r):   # isosceles decision
    t = r.randint(30, 100)
    return N(f"An isosceles triangle has a top angle of {t}°. The other two angles are equal. Find one of them.", (180 - t) / 2, "°", units=["°"], o="O2", d="H",
             fig={"kind": "shape", "pts": [[0, 0], [8, 0], [4, 6]], "ang": ["x", "x", f"{t}°"]}, reason=f"(180 − {t}) ÷ 2 = {(180 - t) / 2}°.")
def b3(r):   # always/sometimes/never
    rows = r.sample([("A triangle can have two obtuse angles", "Never true"), ("A triangle with a right angle has two acute angles", "Always true"),
                     ("Vertically opposite angles add to 180°", "Sometimes true"), ("The angles of a triangle are all 60°", "Sometimes true")], 4)
    return GD("Is each statement always true, sometimes true or never true?", "Always / sometimes / never", rows, o="O2", d="VH", extra=["Always true", "Sometimes true", "Never true"],
              reason="Two obtuse angles already make more than 180°. Vertically opposite angles add to 180° only if both are 90°.")
def x1(r):   # show your working: exterior angle of a triangle
    A, B = r.randint(35, 75), r.randint(40, 80)
    if A + B > 150 or A == B: return None
    C = 180 - A - B
    if r.random() < 0.5:   # find the exterior angle
        return ST(f"In triangle ABC, angle A = {A}° and angle B = {B}°. The side BC is extended to D. Find the exterior angle x = angle ACD. Show your working.", A + B, [[A + B], [C, A + B]],
                  [f"x = {A} + {B}", f"x = {A + B}"], o="O2", d="H", hint="An exterior angle and the interior angle next to it make a straight line.",
                  reason=f"The exterior angle equals the two opposite interior angles added: {A} + {B} = {A + B}°. Or: angle ACB = 180 − {A} − {B} = {C}°, so x = 180 − {C} = {A + B}°.",
                  traps=[(C, "That is the angle inside the triangle at C. Which angle have you found: the interior angle or the exterior angle?", EXT(A, B, [f"{A}°", f"{B}°", f"{C}°"], "x", hl=2))],
                  fig=EXT(A, B, [f"{A}°", f"{B}°", ""], "x"))
    return ST(f"In triangle ABC, the side BC is extended to D. The exterior angle ACD is {A + B}° and angle A = {A}°. Find angle B. Show your working.", B, [[B], [C, B]],
              [f"angle B = {A + B} − {A}", f"angle B = {B}"], o="O2", d="H", hint="Use the exterior angle rule, or the straight line at C first.",
              reason=f"Exterior angle = A + B, so B = {A + B} − {A} = {B}°. Or: angle ACB = 180 − {A + B} = {C}°, then B = 180 − {A} − {C} = {B}°.",
              traps=[(C, "That is the angle inside the triangle at C, next to the exterior angle. The question asks for angle B.", EXT(A, B, [f"{A}°", "?", f"{C}°"], f"{A + B}°", hl=2))],
              fig=EXT(A, B, [f"{A}°", "?", ""], f"{A + B}°"))
def b4(r):   # algebra triangle
    k = r.randint(2, 3); x = r.randint(15, 35); t = 180 - (k + 1) * x
    if t <= 0: return None
    return N(f"A triangle has angles x, {k}x and {t}°. Find x.", x, "°", units=["°"], o="O2", d="H", reason=f"x + {k}x + {t} = 180, so {k + 1}x = {180 - t} and x = {x}°.", fig=TRIS(x, k * x, ["x", f"{k}x", f"{t}°"]))


s.std([l2, l4, l1, l3, l5, l6, l7, l8, l9], EX("Explain why vertically opposite angles are equal.", [("each makes 180° with the same angle between them", ["180|straight line"]), ("so they must be the same size", ["same|equal"])], "Each of the two opposite angles lies on a straight line with the same angle between them, so each equals 180° minus that angle. So they are equal.", o="O2"),
      deep=[b1, b2, b3, b4, x1])

# ================================================================== 5.3
s = U.section("5.3", "Drawing lines and quadrilaterals", ["O3"])
s.idea("Parallel and perpendicular", ["**Parallel** lines stay the same distance apart and never meet (marked with arrows). **Perpendicular** lines meet at a **right angle** (90°).",
       "To draw a quadrilateral accurately, use a ruler for lengths (to the nearest mm) and a protractor for angles (to the nearest degree)."], fig={"kind": "shape", "pts": [[0, 0], [8, 0], [8, 4], [0, 4]], "s": ["8 cm", "4 cm", "", ""], "right": [0, 1, 2, 3]})
s.check(MC("Which angle do perpendicular lines make?", "90°", ["180°", "45°", "60°"], o="O3"))
s.idea("Checking a drawing", ["An accurate drawing can be checked: opposite sides of a rectangle should measure the same, and the diagonals of a rectangle should be equal.",
       "If your last side does not meet the start, one length or angle was measured wrongly – check each one again."])
s.check(MC("Before you read on: you draw a quadrilateral with angles 90°, 90°, 90°. What must the fourth angle be?", "90°", [("180°", "The four angles add to 360°."), ("Any angle", "The total is always 360°.")], o="O3"))
s.mistake("Read the right scale", ["A protractor has two scales. Start from 0° on the line you are measuring from."])


def c1(r):
    rows = [("Square", "4 right angles, 4 equal sides"), ("Rectangle", "4 right angles, opposite sides equal"), ("Rhombus", "4 equal sides, no right angles"), ("Parallelogram", "opposite sides equal and parallel"), ("Trapezium", "one pair of parallel sides"), ("Kite", "two pairs of equal adjacent sides")]
    return GD("Match each shape to its description.", "Description", r.sample(rows, 4), o="O3")
def c2(r):
    return MC(pick(r, ["Which shape has exactly one pair of parallel sides?", "Which quadrilateral has only one pair of parallel sides?"]), "trapezium", ["rectangle", "rhombus", "parallelogram"], o="O3")
def c3(r):
    l = r.randint(30, 120)
    return N(f"A line is {l} mm long. How long is it in centimetres?", l / 10, "cm", units=["cm"], o="O3")
def c4(r):
    a = r.randint(55, 85)
    return N(f"A parallelogram has an angle of {a}°. What is the size of the angle next to it?", 180 - a, "°", units=["°"], o="O3", fig={"kind": "shape", "pts": [[0, 0], [7, 0], [9, 4], [2, 4]], "ang": [f"{a}°", "?", "", ""]})
def c5(r):
    rows = [("A rectangle", "Yes"), ("A kite", "No"), ("A square", "Yes"), ("A rhombus (not a square)", "No")]
    return GD("Do the sides meet at right angles (perpendicular)?", "Right angles?", rows, o="O3")
def c6(r):
    l, w = r.randint(3, 12), r.randint(2, 9)
    return N(f"A student draws a rectangle {l} cm by {w} cm. What is its perimeter?", 2 * (l + w), "cm", units=["cm"], o="O3", fig={"kind": "shape", "pts": [[0, 0], [9, 0], [9, 4], [0, 4]], "s": [f"{l} cm", f"{w} cm", "", ""], "right": [0, 1, 2, 3]})
def c7(r):
    steps = ["Draw the base with a ruler", "Measure the angle at one end with a protractor", "Draw the second side to the right length", "Complete the shape and check the last side and angle"]
    return OD("Put the steps for drawing a quadrilateral in order.", steps, o="O3")
def c8(r):
    a = r.randint(60, 120)
    return N(f"A kite has angles of {a}°, {a}°, 70° and x. Find x.", 290 - 2 * a, "°", units=["°"], o="O3", d="H", fig=QUAD(70, a, 290 - 2 * a, a, ["70°", f"{a}°", "x", f"{a}°"])) if 25 < 290 - 2 * a < 175 else None


def e1(r):   # which shape from description
    rows = r.sample([("4 right angles, all sides equal", "Square"), ("4 right angles, opposite sides equal", "Rectangle"), ("one pair of parallel sides", "Trapezium"),
                     ("two pairs of parallel sides, no right angle", "Parallelogram"), ("all sides equal, no right angle", "Rhombus")], 4)
    return GD("Name each quadrilateral.", "Shape", rows, o="O3", d="H", extra=["Kite"], reason="Use the properties: parallel sides, equal sides and right angles.")
def e2(r):   # spot the error: perpendicular
    return MC("Ali says two lines that cross are always perpendicular. Is he right?", "No – only if they meet at 90°", [("Yes", "Lines can cross at any angle."), ("No – perpendicular lines never meet", "That describes parallel lines.")], o="O3", d="H",
              reason="Perpendicular means meeting at a right angle. Most crossing lines do not.")
def e3(r):   # protractor reading
    a = r.randint(20, 80)
    return MC(f"Kai measures an obtuse angle and reads {a}° from the protractor. What is the angle?", f"{180 - a}°", [(f"{a}°", f"An obtuse angle is bigger than 90°, so {a}° cannot be right – he used the wrong scale."), (f"{360 - a}°", "That is a reflex angle.")], o="O3", d="H",
              reason=f"The two scales add to 180°: 180 − {a} = {180 - a}°.")


s.std([c1, c4, c2, c3, c5, c6, c7, c8], EX("Explain the difference between parallel and perpendicular lines.", [("parallel lines never meet / stay the same distance apart", ["never meet|same distance|don't meet|do not meet"]), ("perpendicular lines meet at a right angle", ["right angle|90"])], "Parallel lines stay the same distance apart and never meet. Perpendicular lines meet (or cross) at a right angle, 90°.", o="O3"),
      deep=[e1, e2, e3])

U.mindmap(("360°", "Angles at a point • quadrilateral", "O1", "5.1"), ("180°", "Straight line • triangle • vertically opposite are equal", "O2", "5.2"),
          ("Drawing", "Parallel • perpendicular • ruler and protractor", "O3", "5.3"))
