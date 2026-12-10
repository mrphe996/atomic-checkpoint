# -*- coding: utf-8 -*-
"""Stage 8 · Unit 5 Angles and constructions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
PAR = lambda **lab: {"kind": "parallel", "labels": lab}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)

# =====================================================================================================
# 5.1 Parallel lines
# =====================================================================================================
NOTES[(5, "5.1")] = L(
    H("Railway crossing",
      "Two straight rails are parallel. A road crosses them at an angle, making a **58°** angle with the first rail.",
      "What angles does the road make with the second rail? Which angles are equal, and why? Try it before you read on.",
      fig=PAR(a="58°", e="?")),
    R("Vertically opposite and straight-line angles",
      "Vertically opposite angles are equal; angles on a straight line add to 180°.",
      qq=num("m8u05s1t01", "Two lines cross. One angle is 58°. What is the angle next to it?", 122, "", "122°.")),
    I("Corresponding and alternate angles",
      "A **transversal** crosses two parallel lines and makes eight angles. The matching positions at the two crossings are equal:",
      table=[["Pair", "Shape to look for", "Fact"], ["corresponding", "F shape (same position at each crossing)", "equal"], ["alternate", "Z shape (opposite sides of the transversal, between the lines)", "equal"], ["co-interior (allied)", "C/U shape (same side, between the lines)", "add to 180°"]],
      fig=PAR(a="a", b="b", c="c", d="d", e="e", f="f", g="g", h="h"),
      then=["In the diagram a = e and b = f (corresponding); d = f and c = e (alternate); d + e = 180° and c + f = 180° (co-interior)."]),
    I("Proving lines are parallel",
      "The facts work both ways: if corresponding (or alternate) angles are equal, the lines **are** parallel.",
      "Always give a **reason** for each angle: 'corresponding angles are equal', 'alternate angles are equal', 'angles on a straight line add to 180°'."),
    Y("Alternate",
      num("m8u05s1t02", "A transversal makes a 64° angle with one parallel line. What is the alternate angle?", 64, "", "64°.", errs=[(116, "Alternate angles are equal.")])),
    M("How do I find angles with parallel lines?",
      "Mark the parallel lines (arrows) and the transversal.",
      "Find a known angle and look for F, Z or C shapes linking it to the one you want.",
      "Use: corresponding = alternate (equal); co-interior add to 180°; straight line 180°; vertically opposite equal.",
      "Write the reason next to every angle."),
    W("Two steps with reasons",
      "Parallel lines are cut by a transversal. One angle is 58°. Find the co-interior angle.",
      [("co-interior angles add to 180°", ""), ("180 − 58 = 122°", "")],
      "122°"),
    W("Algebra",
      "Two alternate angles are 3x + 15 and 5x − 25. Find x.",
      [("alternate angles are equal: 3x + 15 = 5x − 25", ""), ("40 = 2x", ""), ("x = 20", "")],
      "x = 20 (each angle 75°)"),
    W("Is it parallel?",
      "Two lines are cut by a transversal. The corresponding angles are 72° and 74°. Are the lines parallel?",
      [("parallel needs corresponding angles equal", ""), ("72 ≠ 74", "")],
      "No"),
    W("A zig-zag",
      "Between two parallel lines a zig-zag path makes angles of 40° at the top line and 35° at the bottom line. Find the angle at the bend.",
      [("draw a third parallel line through the bend", ""), ("alternate angles: 40° and 35°", ""), ("bend = 40 + 35 = 75°", "")],
      "75°"),
    Y("Co-interior",
      num("m8u05s1t03", "Co-interior angles are x and 2x. Find x.", 60, "They add to 180°.", "60.")),
    ER("Wrong angle pair",
       "Parallel lines: an angle of 110° and its co-interior partner y.",
       ["co-interior angles are equal", "y = 110°"],
       0,
       "Co-interior angles ADD to 180°: y = 70°. Only corresponding and alternate angles are equal.",
       [("co-interior angles add to 180°", ""), ("y = 70°", "")],
       "Find the first wrong line.", id="m8u05s1t04"),
    X("Equal or add to 180°?",
      "F and Z → equal; C → add to 180°."),
    T("Real life",
      "Road markings, railway lines and window frames use parallel lines; builders check angles to keep them parallel."),
    K("What to remember",
      "Corresponding angles (F) are equal.",
      "Alternate angles (Z) are equal.",
      "Co-interior angles (C) add to 180°.",
      "Equal corresponding/alternate angles prove lines are parallel; always give reasons."),
    stops=[
        (0, num("m8u05s1k01", "Before you read on: the road makes 58° with the first rail. The corresponding angle at the second rail?", 58, "", "58°.")),
        (4, mcq("m8u05s1k02", "A Z shape shows …", [("alternate angles", True, ""), ("corresponding angles", False, "")], "", "")),
        (9, num("m8u05s1k03", "Alternate angles 2x + 10 and 70. x = ?", 30, "", "30.")),
        (14, num("m8u05s1k04", "Quick check: co-interior to 95°?", 85, "", "85°.")),
    ],
    practice={
        "req": [
            num("m8u05s1r01", "Corresponding to 47°?", 47, "", "47°.", obj="O1"),
            num("m8u05s1r02", "Alternate to 131°?", 131, "", "131°.", obj="O1"),
            num("m8u05s1r03", "Co-interior to 131°?", 49, "", "49°.", obj="O1"),
            num("m8u05s1r04", "Vertically opposite 75°?", 75, "", "75°.", obj="O1"),
            mcq("m8u05s1r05", "Which pair adds to 180°?", [("co-interior", True, ""), ("alternate", False, "")], "", "", obj="O1"),
            num("m8u05s1r06", "Corresponding angles 4x and 100. x?", 25, "", "25.", obj="O1"),
            mcq("m8u05s1r07", "Alternate angles 65° and 68°. The lines are …", [("not parallel", True, ""), ("parallel", False, "")], "", "", obj="O1"),
            num("m8u05s1r08", "An angle on a straight line with a corresponding angle of 52°?", 128, "", "128°.", obj="O1"),
        ],
        "prac": [
            num("m8u05s1p01", "Co-interior angles 3x + 20 and 2x + 10. Find x.", 30, "5x + 30 = 180.", "30.", obj="O1"),
            num("m8u05s1p02", "Alternate angles 7x − 8 and 5x + 22. Find the angle.", 97, "x = 15.", "97°.", obj="O1"),
            num("m8u05s1p03", "Zig-zag between parallel lines: 52° at the top, 41° at the bottom. Angle at the bend?", 93, "", "93°.", obj="O1"),
            explain("m8u05s1p04", "Prove that co-interior angles add to 180°, using corresponding angles.", [("corresponding equal", ["corresponding"]), ("straight line 180", ["straight line|180"])], 2, "The co-interior angle's neighbour on the straight line equals the other angle (corresponding), and angles on a straight line add to 180°.", "", obj="O1"),
            num("m8u05s1p05", "A parallelogram has one angle of 63°. Its neighbouring angle (co-interior)?", 117, "", "117°.", obj="O1"),
            mcq("m8u05s1p06", "Corresponding angles 3y and 2y + 30 – lines parallel when y = …", [("30", True, ""), ("6", False, "")], "", "", obj="O1"),
            num("m8u05s1p07", "In a trapezium with parallel top and bottom, the bottom angles are 70° and 55°. Sum of the top two angles?", 235, "110 + 125.", "235°.", obj="O1"),
            num("m8u05s1p08", "Two transversals cross parallel lines forming a triangle with angles 48° and 67° at one line. Third angle?", 65, "", "65°.", obj="O1"),
        ],
        "adv": [
            num("m8u05s1a01", "* Advanced. A zig-zag between two parallel lines makes a 63° angle with the top line. The angle at the bend is 105°. What angle does it make with the bottom line?", 42, "Draw a third parallel line through the bend: bend = top + bottom.", "105 − 63 = 42°.", diff="VH", obj="O1"),
            explain("m8u05s1a02", "* Advanced. Use alternate angles to prove the angles of a triangle add to 180°.", [("line through vertex parallel to opposite side", ["parallel"]), ("alternate angles equal", ["alternate"]), ("straight line 180", ["straight|180"])], 3, "Draw a line through one vertex parallel to the opposite side. The two base angles equal the alternate angles at that vertex, and the three angles at the vertex lie on a straight line, so they add to 180°.", "", diff="VH", obj="O1"),
            num("m8u05s1a03", "* Advanced. Co-interior angles are in the ratio 2 : 7. Find the smaller.", 40, "", "40°.", diff="H", obj="O1"),
        ],
        "more": [
            num("m8u05s1m01", "Corresponding to 88°?", 88, "", "88.", obj="O1"),
            num("m8u05s1m02", "Alternate to 39°?", 39, "", "39.", obj="O1"),
            num("m8u05s1m03", "Co-interior to 39°?", 141, "", "141.", obj="O1"),
            num("m8u05s1m04", "Alternate angles x + 40 and 100. x?", 60, "", "60.", obj="O1"),
            mcq("m8u05s1m05", "F shape =", [("corresponding", True, ""), ("alternate", False, "")], "", "", obj="O1"),
            num("m8u05s1m06", "Co-interior x and x + 20. x?", 80, "", "80.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 5.2 The exterior angle of a triangle
# =====================================================================================================
NOTES[(5, "5.2")] = L(
    H("A roof truss",
      "A carpenter extends the bottom edge of a triangular roof truss. Inside angles at the two far corners are **35°** and **75°**.",
      "What angle does the roof make with the extended beam outside the third corner? Is there a shortcut? Try it before you read on.",
      fig=SH([[0, 0], [6, 0], [2, 3]], ang=["35°", "", "75°"])),
    R("Angles in a triangle",
      "The angles in a triangle add up to 180°.",
      qq=num("m8u05s2t01", "Two angles are 35° and 75°. Third angle?", 70, "", "70°.")),
    I("Exterior angles",
      "If one side of a triangle is extended, the angle between the extension and the next side is an **exterior angle**.",
      "Interior angles a, b, c: a + b + c = 180°. At C, c + exterior = 180° (straight line). So **exterior angle = a + b** – the sum of the two **interior opposite** angles.",
      then=["Roof: 35 + 75 = **110°** (or 180 − 70)."]),
    I("Using the fact",
      "Find an exterior angle from the two opposite interior angles in one step, or find a missing interior angle: if the exterior angle is 128° and one opposite angle is 50°, the other is 128 − 50 = 78°.",
      "Remember the exterior angle is NOT equal to the angle next to it – they add to 180°."),
    Y("Exterior",
      num("m8u05s2t02", "Interior opposite angles are 48° and 61°. Exterior angle?", 109, "", "109°.", errs=[(71, "That is the interior angle next to it.")])),
    M("How do I use the exterior angle fact?",
      "Identify the exterior angle (between a side and an extended side).",
      "Find the two interior angles NOT next to it.",
      "Exterior = sum of those two; or rearrange to find a missing one.",
      "Check: exterior + adjacent interior = 180°."),
    W("Finding an interior angle",
      "An exterior angle is 140°. One interior opposite angle is 85°. Find the other.",
      [("140 = 85 + x", ""), ("x = 55", "")],
      "55°"),
    W("Algebra",
      "Interior opposite angles are 2x and 3x; the exterior angle is 125°. Find x.",
      [("2x + 3x = 125", ""), ("x = 25", "")],
      "x = 25"),
    W("Isosceles triangle",
      "An isosceles triangle has a top angle of 40°. Find the exterior angle at a base corner.",
      [("base angles: (180 − 40) ÷ 2 = 70°", ""), ("exterior = 40 + 70 = 110°", "")],
      "110°"),
    W("Proof",
      "Prove the exterior angle fact.",
      [("a + b + c = 180 (triangle)", ""), ("c + e = 180 (straight line)", ""), ("so e = a + b", "both equal 180 − c")],
      "e = a + b"),
    Y("Missing interior",
      num("m8u05s2t03", "Exterior angle 98°, one opposite interior angle 37°. The other?", 61, "", "61°.")),
    ER("Using the adjacent angle",
       "Find the exterior angle at C when angle A = 50° and angle B = 60°.",
       ["angle C = 70°", "exterior angle = angle C = 70°"],
       1,
       "The exterior angle and C are on a straight line, so they add to 180°: exterior = 110° = 50 + 60.",
       [("exterior = 180 − 70 = 110° (= 50 + 60)", "")],
       "Find the first wrong line.", id="m8u05s2t04"),
    X("Exterior = adjacent interior",
      "They are supplementary (add to 180°), not equal."),
    T("Shortcut",
      "You don't need the third interior angle: add the two opposite ones."),
    K("What to remember",
      "An exterior angle is formed by extending one side.",
      "Exterior angle = sum of the two interior opposite angles.",
      "Exterior + adjacent interior = 180°.",
      "Prove it using the angle sum and a straight line."),
    stops=[
        (0, num("m8u05s2k01", "Before you read on: outside angle for interior 35° and 75°?", 110, "", "110°.")),
        (4, num("m8u05s2k02", "Opposite interior angles 20° and 90°. Exterior?", 110, "", "110°.")),
        (9, num("m8u05s2k03", "Exterior 150°, opposite interior 72°. Other?", 78, "", "78°.")),
        (14, num("m8u05s2k04", "Quick check: equilateral triangle exterior angle?", 120, "", "120°.")),
    ],
    practice={
        "req": [
            num("m8u05s2r01", "Opposite interior 45° and 65°. Exterior?", 110, "", "110.", obj="O2"),
            num("m8u05s2r02", "Opposite interior 90° and 30°. Exterior?", 120, "", "120.", obj="O2"),
            num("m8u05s2r03", "Exterior 130°, one opposite 70°. Other?", 60, "", "60.", obj="O2"),
            num("m8u05s2r04", "Exterior 100°. Adjacent interior?", 80, "", "80.", obj="O2"),
            num("m8u05s2r05", "Opposite interior x and 2x, exterior 120°. x?", 40, "", "40.", obj="O2"),
            num("m8u05s2r06", "Right-angled triangle with a 35° angle: exterior at the 35° vertex?", 145, "", "145.", obj="O2"),
            mcq("m8u05s2r07", "Exterior angle equals …", [("sum of the two interior opposite angles", True, ""), ("the adjacent interior angle", False, "")], "", "", obj="O2"),
            num("m8u05s2r08", "Opposite interior 58° and 47°. Exterior?", 105, "", "105.", obj="O2"),
        ],
        "prac": [
            num("m8u05s2p01", "Exterior 4x + 10, opposite interior 50° and 3x. Find x.", 40, "4x + 10 = 50 + 3x.", "40.", obj="O2"),
            num("m8u05s2p02", "Isosceles, base angles 52°. Exterior at the top vertex?", 104, "", "104.", obj="O2"),
            num("m8u05s2p03", "Sum of the three exterior angles (one at each vertex) of any triangle?", 360, "", "360.", obj="O2"),
            explain("m8u05s2p04", "Explain why an exterior angle is always bigger than each interior opposite angle.", [("it is their sum", ["sum|add"]), ("both positive", ["positive|more than 0|bigger than 0"])], 2, "The exterior angle is the sum of the two opposite angles, and each is positive, so it is bigger than either one.", "", obj="O2"),
            num("m8u05s2p05", "Exterior 115°, opposite interior angles equal. Each?", 57.5, "", "57.5.", obj="O2"),
            num("m8u05s2p06", "Interior angles in ratio 2 : 3 : 4. Largest exterior angle?", 140, "Smallest interior 40°.", "140.", obj="O2"),
            mcq("m8u05s2p07", "Can an exterior angle of a triangle be 180°?", [("No", True, ""), ("Yes", False, "")], "", "", obj="O2"),
            num("m8u05s2p08", "Exterior 2y, opposite interior y + 10 and 40. y?", 50, "", "50.", obj="O2"),
        ],
        "adv": [
            num("m8u05s2a01", "placeholder", 0, "", "", obj="O2"),
            explain("m8u05s2a02", "* Advanced. Prove the exterior angle fact for a triangle with interior angles p, q, r.", [("p + q + r = 180", ["180"]), ("r + e = 180", ["straight"]), ("e = p + q", ["e ?= ?p ?\\+ ?q|p ?\\+ ?q"])], 3, "p + q + r = 180 and r + e = 180, so e = p + q.", "", diff="H", obj="O2"),
            num("m8u05s2a03", "* Advanced. An exterior angle is 3 times its adjacent interior angle. Exterior?", 135, "", "135.", diff="H", obj="O2"),
        ],
        "more": [
            num("m8u05s2m01", "Opposite 40, 80. Exterior?", 120, "", "120.", obj="O2"),
            num("m8u05s2m02", "Exterior 90, one opposite 30. Other?", 60, "", "60.", obj="O2"),
            num("m8u05s2m03", "Exterior 145. Adjacent interior?", 35, "", "35.", obj="O2"),
            num("m8u05s2m04", "Opposite 25, 95. Exterior?", 120, "", "120.", obj="O2"),
            num("m8u05s2m05", "Opposite x, x. Exterior 140. x?", 70, "", "70.", obj="O2"),
            num("m8u05s2m06", "Opposite 61, 59. Exterior?", 120, "", "120.", obj="O2"),
        ],
    },
)
# replace the flawed advanced question
NOTES[(5, "5.2")]["practice"]["adv"][0] = num("m8u05s2a01", "* Advanced. A triangle's exterior angles (one at each vertex) are in the ratio 3 : 4 : 5. Find the largest interior angle.", 90, "Exterior angles add to 360°.", "Exteriors 90, 120, 150 → interiors 90, 60, 30.", diff="VH", obj="O2")

# =====================================================================================================
# 5.3 Constructions
# =====================================================================================================
NOTES[(5, "5.3")] = L(
    H("Equal distances",
      "Two villages want a new well **exactly the same distance** from both villages, and as close to the river as possible.",
      "Where are all the points that are the same distance from two places? How could you draw them accurately with compasses? Think about it before you read on."),
    R("Drawing with compasses",
      "Compasses draw arcs: every point on an arc is the same distance from the centre.",
      qq=mcq("m8u05s3t01", "An arc of radius 5 cm is drawn from point P. Every point on it is …", [("5 cm from P", True, ""), ("5 cm from each other", False, "")], "", "")),
    I("Constructing triangles",
      table=[["Given", "Method"], ["SSS (3 sides)", "draw one side; arcs from each end with the other two lengths; join to where they cross"], ["SAS (2 sides, angle between)", "draw a side, measure the angle, mark the second side, join"], ["ASA (2 angles, side between)", "draw the side, measure both angles, extend to meet"], ["RHS (right angle, hypotenuse, side)", "draw the side and the right angle; arc of hypotenuse length from the other end"]],
      then=["Leave the construction arcs visible – they show your method."]),
    I("Bisectors",
      "**Perpendicular bisector of AB** (cuts AB in half at 90°): set compasses to more than half of AB; draw arcs from A and from B above and below; join the two crossing points. Every point on it is the same distance from A and B – the well goes on this line!",
      "**Angle bisector** (cuts an angle in half): from the vertex draw an arc cutting both arms; from those two points draw equal arcs that cross; join the vertex to the crossing."),
    Y("Which construction?",
      mcq("m8u05s3t02", "Points the same distance from A and B lie on …", [("the perpendicular bisector of AB", True, ""), ("the angle bisector", False, ""), ("the line AB", False, "")], "", "")),
    M("How do I construct with ruler and compasses?",
      "Make a sketch with the measurements.",
      "Draw the first line accurately with a ruler.",
      "Keep the compass width fixed while drawing matching arcs.",
      "Leave all arcs visible; check by measuring (lengths ±1 mm, angles ±1°)."),
    W("SSS triangle",
      "Construct triangle ABC with AB = 7 cm, BC = 5 cm, AC = 6 cm.",
      [("draw AB = 7 cm", ""), ("arc radius 6 cm centred at A", ""), ("arc radius 5 cm centred at B", ""), ("C is where the arcs cross; join AC and BC", "")],
      "triangle ABC"),
    W("Perpendicular bisector",
      "Construct the perpendicular bisector of a 8 cm line PQ.",
      [("compasses wider than 4 cm", ""), ("arcs above and below from P", ""), ("same arcs from Q", ""), ("join the two crossings", "it meets PQ at 4 cm, at 90°")],
      "a line through the midpoint at 90°"),
    W("Angle bisector",
      "Bisect an angle of 70°.",
      [("arc from the vertex cuts both arms", ""), ("equal arcs from those two points cross", ""), ("join the vertex to the crossing", "each half is 35°")],
      "two 35° angles"),
    W("Using a bisector",
      "A lamp must be equally far from the two walls of a corner. Where?",
      [("equally far from two lines → angle bisector", "")],
      "on the bisector of the corner angle"),
    Y("Check",
      num("m8u05s3t03", "You bisect an angle of 136°. Each part?", 68, "", "68°.")),
    ER("Changing the compass width",
       "Constructing a perpendicular bisector of AB.",
       ["Arc from A with radius 5 cm", "Arc from B with radius 4 cm", "Join the crossing points"],
       1,
       "Both arcs must use the SAME radius, otherwise the line is not at the midpoint or at 90°.",
       [("Arc from B with radius 5 cm (same as from A)", "")],
       "Find the first wrong line.", id="m8u05s3t04"),
    X("Rubbing out arcs",
      "Construction arcs are your working – keep them."),
    T("Real life",
      "Planners use perpendicular bisectors to place masts or wells fairly between towns."),
    K("What to remember",
      "Triangles from SSS, SAS, ASA, RHS.",
      "Perpendicular bisector: equal arcs from both ends.",
      "Angle bisector: arc from the vertex, then equal arcs.",
      "Keep arcs; check by measuring."),
    stops=[
        (0, mcq("m8u05s3k01", "Before you read on: points equally far from two villages form …", [("a straight line between them, at right angles to the line joining them", True, ""), ("a circle", False, "")], "", "")),
        (4, mcq("m8u05s3k02", "Three sides given: …", [("SSS", True, ""), ("ASA", False, "")], "", "")),
        (9, mcq("m8u05s3k03", "Equally far from two lines that meet: …", [("angle bisector", True, ""), ("perpendicular bisector", False, "")], "", "")),
        (14, num("m8u05s3k04", "Quick check: the perpendicular bisector of a 10 cm line crosses it how far from each end (cm)?", 5, "", "5.")),
    ],
    practice={
        "req": [
            mcq("m8u05s3r01", "Two angles and the side between: …", [("ASA", True, ""), ("SAS", False, "")], "", "", obj="O3"),
            mcq("m8u05s3r02", "A perpendicular bisector meets the line at …", [("90°", True, ""), ("45°", False, "")], "", "", obj="O3"),
            num("m8u05s3r03", "Bisect 84°. Each half?", 42, "", "42.", obj="O3"),
            mcq("m8u05s3r04", "Can a triangle have sides 3, 4 and 9 cm?", [("No – 3 + 4 < 9", True, ""), ("Yes", False, "")], "", "", obj="O3"),
            mcq("m8u05s3r05", "Which tool draws arcs?", [("compasses", True, ""), ("protractor", False, "")], "", "", obj="O3"),
            mcq("m8u05s3r06", "Right angle, hypotenuse and one side: …", [("RHS", True, ""), ("SSS", False, "")], "", "", obj="O3"),
            num("m8u05s3r07", "Perpendicular bisector of a 12 cm line: distance from the midpoint to each end?", 6, "", "6.", obj="O3"),
            mcq("m8u05s3r08", "Should construction arcs be rubbed out?", [("No", True, ""), ("Yes", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            mcq("m8u05s3p01", "A point P is on the perpendicular bisector of AB. PA = 7 cm. PB = ?", [("7 cm", True, ""), ("14 cm", False, "")], "", "", obj="O3"),
            explain("m8u05s3p02", "Why must the compass width be more than half of AB for a perpendicular bisector?", [("arcs must cross / meet", ["cross|meet|intersect"])], 1, "If the radius is less than half of AB the arcs from A and B won't meet, so there is no crossing point to join.", "", obj="O3"),
            mcq("m8u05s3p03", "Which information gives TWO possible triangles?", [("two sides and an angle not between them (sometimes)", True, ""), ("three sides", False, "")], "", "", diff="H", obj="O3"),
            num("m8u05s3p04", "Bisecting a right angle, then bisecting one half: smallest angle?", 22.5, "", "22.5.", obj="O3"),
            mcq("m8u05s3p05", "To construct a 60° angle with only ruler and compasses, draw …", [("an equilateral triangle", True, ""), ("a square", False, "")], "", "", obj="O3"),
            explain("m8u05s3p06", "Describe how to construct a triangle with sides 6 cm, 8 cm and 10 cm.", [("draw 10 cm", ["10"]), ("arcs 6 and 8 from the ends", ["arc|6.*8|8.*6"]), ("join at crossing", ["join|cross|meet"])], 3, "Draw the 10 cm side; from one end draw an arc of radius 6 cm, from the other an arc of 8 cm; join both ends to where the arcs cross.", "", obj="O3"),
            mcq("m8u05s3p07", "The angle bisectors of a triangle meet at a point equally far from …", [("all three sides", True, ""), ("all three corners", False, "")], "", "", diff="H", obj="O3"),
            mcq("m8u05s3p08", "The perpendicular bisectors of a triangle meet at a point equally far from …", [("all three corners", True, ""), ("all three sides", False, "")], "", "", diff="H", obj="O3"),
        ],
        "adv": [
            explain("m8u05s3a01", "* Advanced. Explain why every point on the perpendicular bisector of AB is equally far from A and B.", [("congruent triangles / symmetry", ["congruent|symmetr|mirror|reflect"])], 1, "The bisector is a line of symmetry of A and B: reflecting in it swaps A and B, so any point on it is the same distance from both (congruent triangles).", "", diff="VH", obj="O3"),
            mcq("m8u05s3a02", "* Advanced. A circle passing through all three corners of a triangle has its centre at …", [("the meeting point of the perpendicular bisectors", True, ""), ("the meeting point of the angle bisectors", False, "")], "", "", diff="VH", obj="O3"),
            num("m8u05s3a03", "* Advanced. Construct 45° by bisecting which angle?", 90, "", "90°.", diff="H", obj="O3"),
        ],
        "more": [
            mcq("m8u05s3m01", "Halves a line at 90°: …", [("perpendicular bisector", True, ""), ("angle bisector", False, "")], "", "", obj="O3"),
            mcq("m8u05s3m02", "Halves an angle: …", [("angle bisector", True, ""), ("perpendicular bisector", False, "")], "", "", obj="O3"),
            num("m8u05s3m03", "Bisect 50°. Half?", 25, "", "25.", obj="O3"),
            mcq("m8u05s3m04", "SAS means …", [("two sides and the angle between", True, ""), ("three angles", False, "")], "", "", obj="O3"),
            mcq("m8u05s3m05", "Sides 5, 5, 5: …", [("equilateral", True, ""), ("isosceles only", False, "")], "", "", obj="O3"),
            num("m8u05s3m06", "Bisect 150°. Half?", 75, "", "75.", obj="O3"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): parallel lines with the given angle and the asked one ('?') at the right positions (acute angles
# at a, c, e, g of the figure); triangles drawn to their real angles with the exterior angle marked; angles to bisect.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, tri_pts
_A = r"(\d+)°?"


def _pair(kind, given, asked="?", acute=None):
    """parallel-lines picture: kind corr/alt/co/vert; 'acute' says whether the GIVEN angle is acute"""
    if acute is None:
        try: acute = int(str(given).rstrip("°")) < 90
        except ValueError: acute = True
    pos = {("corr", True): ("a", "e"), ("corr", False): ("b", "f"), ("alt", True): ("c", "e"), ("alt", False): ("d", "f"),
           ("co", True): ("e", "d"), ("co", False): ("d", "e"), ("vert", True): ("a", "c"), ("vert", False): ("b", "d")}[(kind, acute)]
    return PAR(**{pos[0]: given, pos[1]: asked})


def EXT(A, B, la, lb, lc, ext, at=2):
    """triangle with interior angles A, B (C = 180 − A − B) drawn to size; exterior angle at vertex 'at' (2 = C, 0 = A)"""
    side = [0, 2] if at == 2 else [2, 0]
    return {"kind": "shape", "pts": tri_pts(A, B), "ang": [la, lb, lc], "ext": {"side": side, "v": "D", "ang": ext}}


_KIND = {"Corresponding": "corr", "Alternate": "alt", "Co-interior": "co", "Vertically opposite": "vert"}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(Corresponding|Alternate|Co-interior|Vertically opposite)(?: to)? (\d+)°\?$", p)
    if m: return _pair(_KIND[m[1]], f"{m[2]}°")
    m = _re.match(r"^(Corresponding|Alternate|Co-interior) angles ([^.]+?) and ([^.]+?)\. ", p)
    if m:
        g = m[3].strip(); g = g + "°" if g.isdigit() else g
        return _pair(_KIND[m[1]], m[2].strip(), g, acute=(int(g[:-1]) < 90) if g[:-1].isdigit() else True)
    m = _re.match(r"^Opposite(?: interior)? (\d+)°?,? (?:and )?(\d+)°?\. Exterior\?$", p)
    if m:
        a, b = int(m[1]), int(m[2])
        if a + b < 175: return EXT(a, b, f"{a}°", f"{b}°", "", "?")
    m = _re.match(r"^Exterior (\d+)°?, one opposite (\d+)°?\. Other\?$", p)
    if m: e, a = int(m[1]), int(m[2]); return EXT(a, e - a, f"{a}°", "?", "", f"{e}°")
    m = _re.match(r"^Exterior (\d+)°?\. Adjacent interior\?$", p)
    if m: e = int(m[1]); return EXT(e / 2, e / 2, "", "", "?", f"{e}°")
    m = _re.match(r"^Opposite(?: interior)? x(?: and|,) (\d?)x[,.] [Ee]xterior (\d+)°?\. x\?$", p)
    if m: k, e = int(m[1] or 1), int(m[2]); x = e / (1 + k); return EXT(x, k * x, "x", f"{m[1]}x", "", f"{e}°")
    m = _re.match(r"^Exterior (\d+)°?, opposite interior angles equal\. Each\?$", p)
    if m: e = int(m[1]); return EXT(e / 2, e / 2, "?", "?", "", f"{e}°")
    if p.startswith("Right-angled triangle with a 35° angle"): return EXT(35, 90, "35°", "90°", "", "?", at=0)
    if p.startswith("Isosceles, base angles 52°"): return EXT(52, 52, "52°", "52°", "", "?")
    m = _re.match(r"^Bisect (\d+)°\. (?:Each half|Half)\?$", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a / 2, a / 2], "labels": ["?", "?"]}
    return None


add_figs(NOTES, {
    "m8u05s1r08": PAR(e="52°", h="?"), "m8u05s1p03": {"kind": "parallel", "labels": {"c": "52°", "g": "41°"}},
    "m8u05s1p05": {"kind": "shape", "pts": [[0, 0], [5, 0], [6.5, 3], [1.5, 3]], "ang": ["63°", "?", "", ""]},
    "m8u05s1p07": {"kind": "shape", "pts": [[0, 0], [7, 0], [5.6, 3], [1.1, 3]], "ang": ["70°", "55°", "?", "?"]},
    "m8u05s2p01": EXT(50, 50, "50°", "3x", "", "4x + 10"), "m8u05s2p08": EXT(40, 50, "40°", "y + 10", "", "2y"),
    "m8u05s2p03": {"kind": "shape", "pts": tri_pts(60, 70), "ang": ["", "", ""], "ext": {"side": [0, 2], "v": "D", "ang": "?"}},
    "m8u05s3r07": {"kind": "shape", "pts": [[0, 0], [8, 0]], "s": ["12 cm"]},
    "m8u05s1p04": PAR(c="x", f="?", b="y"), "m8u05s1m06": PAR(d="x + 20", e="x"), "m8u05s1p06": PAR(a="3y", e="2y + 30"), "m8u05s1a03": PAR(d="7k", e="2k"),
    "m8u05s2p06": EXT(40, 60, "2k", "3k", "4k", "?", at=0), "m8u05s2a03": EXT(67.5, 67.5, "", "", "x", "3x"),
    "m8u05s2a02": EXT(55, 65, "p", "q", "r", "?"), "m8u05s2p04": EXT(55, 65, "a", "b", "", "e"), "m8u05s2r07": EXT(55, 65, "", "", "", "?"),
    "m8u05s3p04": {"kind": "anglept", "angles": [22.5, 22.5, 45], "labels": ["?", "", ""]},
    "m8u05s3p06": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 6]], "s": ["8 cm", "6 cm", "10 cm"]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"PQ = PR\. QRS is a straight line and angle PRS = (\d+)°", p)
    if m: e = int(m[1]); c = 180 - e; return {"kind": "shape", "pts": tri_pts(c, c), "v": ["Q", "R", "P"], "ang": ["", "?", ""], "ext": {"side": [0, 1], "v": "S", "ang": f"{e}°"}}
    m = _re.search(r"crosses PQ at an angle of (\d+)° and crosses RS at angle x, which is corresponding", p) or _re.search(r"corresponding to an angle of (\d+)° on parallel", p)
    if m: return _pair("corr", f"{m[1]}°", "x")
    m = _re.search(r"Each half measures (\d+)°", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a, a], "labels": [f"{a}°", f"{a}°"]}
    m = _re.search(r"An angle of (\d+)° is bisected", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a / 2, a / 2], "labels": ["?", "?"]}
    m = _re.search(r"exterior angle of a triangle is (\d+)°\. One interior opposite angle is (\d+)°", p)
    if m: e, a = int(m[1]), int(m[2]); return EXT(a, e - a, f"{a}°", "?", "", f"{e}°")
    m = _re.search(r"An exterior angle of a triangle is (\d+)°\. Find the interior angle next to it", p)
    if m: e = int(m[1]); return EXT(e / 2, e / 2, "", "", "?", f"{e}°")
    m = _re.search(r"exterior angle of (\d+)°\. Explain why the two interior opposite", p)
    if m: e = int(m[1]); return EXT(e / 2 - 5, e / 2 + 5, "", "", "", f"{e}°")
    m = _re.search(r"Two straight lines cross\. One of the angles is (\d+)°", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a, 180 - a, a, 180 - a], "labels": [f"{a}°", "b", "a", ""]}
    m = _re.search(r"Four angles meet at a point\. They are (\d+)°, x°, (\d)x° and (\d+)°", p)
    if m:
        a, k, c = int(m[1]), int(m[2]), int(m[3]); x = (360 - a - c) / (1 + k)
        return {"kind": "anglept", "angles": [a, x, k * x, c], "labels": [f"{a}°", "x°", f"{k}x°", f"{c}°"]}
    m = _re.search(r"angles of a quadrilateral are (\d)x°, (\d)x°, (\d+)° and (\d+)°", p)
    if m:
        from maths_notes_v4.kit4 import quad_pts
        k1, k2, c, d = int(m[1]), int(m[2]), int(m[3]), int(m[4]); x = (360 - c - d) / (k1 + k2)
        try: return {"kind": "shape", "pts": quad_pts(k1 * x, k2 * x, c, d), "ang": [f"{k1}x°", f"{k2}x°", f"{c}°", f"{d}°"]}
        except ValueError: return None
    m = _re.search(r"perpendicular bisector meets it at M\. How far is M from each end|Line AB is (\d+) cm long\. You construct its perpendicular", p)
    if m:
        L = _re.search(r"(\d+) cm long", p)[1]
        return {"kind": "shape", "pts": [[0, 0], [8, 0]], "s": [f"{L} cm"], "v": ["A", "B"]}
    m = _re.search(r"Angle p = (\d+)°\. Angle t is corresponding to p", p)
    if m: return PAR(b="p", f="t")
    m = _re.search(r"A road crosses two parallel railway lines\. The angle between the road and the first line is (\d+)°", p)
    if m: return PAR(a=f"{m[1]}°")
    return None


test_pic = _tpic
