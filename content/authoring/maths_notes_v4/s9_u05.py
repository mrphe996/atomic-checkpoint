# -*- coding: utf-8 -*-
"""Stage 9 · Unit 5 Angles – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
PAR = lambda **lab: {"kind": "parallel", "labels": lab}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)

# =====================================================================================================
# 5.1 Calculating angles
# =====================================================================================================
NOTES[(5, "5.1")] = L(
    H("Roof truss",
      "A carpenter builds a roof truss: two parallel beams are joined by a sloping strut. One angle is marked **64°**, and the truss also contains an isosceles triangle.",
      "Which angle facts would you need to find all the other angles? Think about it before you read on."),
    R("Angle facts",
      "Straight line 180°; around a point 360°; vertically opposite angles are equal; triangle 180°; quadrilateral 360°.",
      qq=num("m9u05s1t01", "Two angles of a triangle are 48° and 77°. The third?", 55, "", "55°.")),
    I("Parallel lines",
      "Where a line crosses two parallel lines: **corresponding** angles are equal (F shape), **alternate** angles are equal (Z shape), and **co-interior** angles add to 180° (C shape).",
      fig=PAR(a="64°", e="?", f="", d="")),
    I("Using several facts together",
      "Real problems need a **chain** of facts. Write the reason for each step, e.g. 'alternate angles', 'angles in a triangle', 'base angles of an isosceles triangle'.",
      "In an isosceles triangle the two base angles are equal; in a parallelogram opposite angles are equal and neighbouring angles add to 180°."),
    Y("Co-interior",
      num("m9u05s1t02", "Co-interior angles: one is 64°. The other?", 116, "", "116°.")),
    M("How do I find missing angles?",
      "Mark the angles you know on the diagram.",
      "Look for parallel lines, straight lines, triangles and isosceles shapes.",
      "Find one new angle at a time, giving a reason.",
      "Continue until you reach the angle you need."),
    W("Two facts",
      "Parallel lines cut by a transversal; one angle is 72°. Triangle formed with another angle 50°. Find the third angle of the triangle.",
      [("alternate angle = 72°", "alternate angles"), ("180 − 72 − 50 = 58°", "angles in a triangle")],
      "58°"),
    W("Isosceles",
      "An isosceles triangle has apex angle 40°. Base angles?",
      [("(180 − 40) ÷ 2 = 70", "")],
      "70° each"),
    W("Parallelogram",
      "A parallelogram has one angle 3x and the neighbouring angle 2x + 20. Find x and the angles.",
      [("3x + 2x + 20 = 180", "co-interior"), ("5x = 160, x = 32", ""), ("angles 96° and 84°", "")],
      "x = 32; 96° and 84°"),
    W("Algebra on a line",
      "Angles on a straight line are 2y + 10 and 3y − 5. Find y.",
      [("5y + 5 = 180", ""), ("y = 35", "")],
      "35"),
    Y("Isosceles",
      num("m9u05s1t03", "Isosceles triangle with base angles 52°. Apex angle?", 76, "", "76°.")),
    ER("Wrong pair",
       "Two angles between parallel lines on the same side of the transversal (co-interior). One is 110°.",
       ["they are equal, so the other is 110°"],
       0,
       "Co-interior angles ADD to 180°: the other is 70°.",
       [("180 − 110 = 70°", "")],
       "Find the first wrong line.", id="m9u05s1t04"),
    X("Mixing up equal and supplementary pairs",
      "Corresponding and alternate are equal; co-interior add to 180°."),
    T("Real life",
      "Carpenters and surveyors use parallel-line angle facts to cut joints and lay out roads."),
    K("What to remember",
      "Corresponding (F) and alternate (Z) are equal.",
      "Co-interior (C) add to 180°.",
      "Chain facts, one step at a time, with reasons.",
      "Isosceles base angles are equal."),
    stops=[
        (0, mcq("m9u05s1k01", "Before you read on: useful facts include …", [("parallel-line and triangle facts", True, ""), ("only Pythagoras", False, "")], "", "")),
        (4, mcq("m9u05s1k02", "Z-shaped pair:", [("alternate – equal", True, ""), ("co-interior – sum 180°", False, "")], "", "")),
        (9, num("m9u05s1k03", "Isosceles apex 40°. Base angle?", 70, "", "")),
        (14, num("m9u05s1k04", "Quick check: angles on a line 2y + 10 and 3y − 5. y?", 35, "", "")),
    ],
    practice={
        "req": [
            num("m9u05s1r01", "Corresponding angle to 83°?", 83, "", "", obj="O1"),
            num("m9u05s1r02", "Alternate angle to 125°?", 125, "", "", obj="O1"),
            num("m9u05s1r03", "Co-interior with 95°?", 85, "", "", obj="O1"),
            num("m9u05s1r04", "Vertically opposite 47°?", 47, "", "", obj="O1"),
            num("m9u05s1r05", "Quadrilateral angles 90°, 85°, 110°. Fourth?", 75, "", "", obj="O1"),
            num("m9u05s1r06", "Isosceles triangle, apex 100°. Base angle?", 40, "", "", obj="O1"),
            num("m9u05s1r07", "Parallelogram angle 65°. Neighbouring angle?", 115, "", "", obj="O1"),
            num("m9u05s1r08", "Angles around a point: 120°, 95°, x, 70°. x?", 75, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u05s1p01", "Triangle angles x, 2x, 3x. Largest?", 90, "", "", obj="O1"),
            num("m9u05s1p02", "Kite angles 110°, 110°, 4y, 2y. y?", 140 / 6, "6y = 140.", "", tol=0.01, obj="O1"),
            num("m9u05s1p03", "An isosceles triangle has one angle 30° at the base. The largest angle?", 120, "", "", obj="O1"),
            explain("m9u05s1p04", "Explain why the angles in a triangle add to 180°, using parallel lines.", [("line parallel to a side through a vertex", ["parallel"]), ("alternate angles equal, straight line 180", ["alternate|straight line|180"])], 2, "Draw a line through the top vertex parallel to the base; the alternate angles equal the base angles, and the three angles at the top make a straight line (180°).", "", obj="O1"),
            num("m9u05s1p05", "Co-interior angles 3a − 10 and 2a + 15. a?", 35, "", "", obj="O1"),
            num("m9u05s1p06", "Trapezium with parallel sides: bottom angles 70° and 55°. Top angle above the 55° angle?", 125, "", "", obj="O1"),
            num("m9u05s1p07", "Exterior angle of a triangle is 130°; one opposite interior angle is 48°. The other?", 82, "", "", obj="O1"),
            num("m9u05s1p08", "Alternate angles 4k + 6 and 6k − 20. k?", 13, "", "", obj="O1"),
        ],
        "adv": [
            num("m9u05s1a01", "* Advanced. In triangle ABC, AB = AC and angle A = 2 × angle B. Angle A?", 90, "2B + B + B = 180.", "", diff="H", obj="O1"),
            explain("m9u05s1a02", "* Advanced. Prove that the opposite angles of a parallelogram are equal.", [("co-interior angles 180", ["co-interior|180"]), ("both equal 180 − same", ["equal|same"])], 2, "Neighbouring angles are co-interior, so each adds to 180° with the same angle; hence opposite angles are equal.", "", diff="VH", obj="O1"),
            num("m9u05s1a03", "* Advanced. An exterior angle of an isosceles triangle at the apex is 110°. Base angles?", 55, "", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u05s1m01", "Straight line: 128° and x. x?", 52, "", "", obj="O1"),
            num("m9u05s1m02", "Triangle 60°, 60°. Third?", 60, "", "", obj="O1"),
            num("m9u05s1m03", "Co-interior with 140°?", 40, "", "", obj="O1"),
            num("m9u05s1m04", "Alternate to 31°?", 31, "", "", obj="O1"),
            num("m9u05s1m05", "Quadrilateral 100°, 100°, 80°. Fourth?", 80, "", "", obj="O1"),
            num("m9u05s1m06", "Isosceles base 45°. Apex?", 90, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 5.2 Interior angles of polygons
# =====================================================================================================
NOTES[(5, "5.2")] = L(
    H("Tiles",
      "A floor designer wants to use **regular octagons** for tiles. To know how they fit together, she needs the size of each interior angle.",
      "How could you find the sum of the angles inside an octagon? Think about it before you read on."),
    R("Triangles and quadrilaterals",
      "Triangle 180°; quadrilateral 360°.",
      qq=num("m9u05s2t01", "How many triangles does a diagonal split a quadrilateral into?", 2, "", "2.")),
    I("The interior angle sum",
      "From one vertex, diagonals split a polygon with **n sides** into **n − 2 triangles**. So the sum of the interior angles is **(n − 2) × 180°**.",
      table=[["Polygon", "n", "Triangles", "Angle sum"], ["pentagon", "5", "3", "540°"], ["hexagon", "6", "4", "720°"], ["octagon", "8", "6", "1080°"], ["decagon", "10", "8", "1440°"]]),
    I("Regular polygons",
      "In a **regular** polygon every angle is equal, so each interior angle = **(n − 2) × 180° ÷ n**.",
      "Octagon: 1080 ÷ 8 = **135°**. Two octagons meet with 270° at a point, leaving 90° – a square fills the gap."),
    Y("Sum",
      num("m9u05s2t02", "Sum of interior angles of a heptagon (7 sides)?", 900, "", "900°.")),
    M("How do I find interior angles?",
      "Count the sides, n.",
      "Angle sum = (n − 2) × 180°.",
      "For a regular polygon, divide by n.",
      "For an irregular polygon, subtract the known angles from the sum."),
    W("Missing angle",
      "A pentagon has angles 100°, 120°, 95°, 110° and x. Find x.",
      [("sum = 540°", ""), ("x = 540 − 425 = 115", "")],
      "115°"),
    W("Regular",
      "Each interior angle of a regular 12-sided polygon.",
      [("(12 − 2) × 180 = 1800", ""), ("1800 ÷ 12 = 150", "")],
      "150°"),
    W("Number of sides",
      "The interior angles of a polygon add to 2520°. How many sides?",
      [("(n − 2) × 180 = 2520", ""), ("n − 2 = 14, n = 16", "")],
      "16"),
    W("Is it possible?",
      "Can a regular polygon have interior angles of 130°?",
      [("180n − 360 = 130n", ""), ("50n = 360, n = 7.2", "not whole")],
      "no"),
    Y("Regular",
      num("m9u05s2t03", "Each interior angle of a regular hexagon?", 120, "", "120°.")),
    ER("Wrong number of triangles",
       "Angle sum of a hexagon.",
       ["6 triangles × 180 = 1080°"],
       0,
       "From one vertex a hexagon splits into 6 − 2 = 4 triangles: 720°.",
       [("4 × 180 = 720°", "")],
       "Find the first wrong line.", id="m9u05s2t04"),
    X("Using n triangles instead of n − 2",
      "Diagonals from ONE vertex give n − 2 triangles."),
    T("Real life",
      "Bees' honeycomb uses regular hexagons (120°): three meet exactly at a point."),
    K("What to remember",
      "Sum = (n − 2) × 180°.",
      "Regular: each = sum ÷ n.",
      "Missing angle = sum − known angles.",
      "Rearrange to find n."),
    stops=[
        (0, mcq("m9u05s2k01", "Before you read on: split into …", [("triangles", True, ""), ("circles", False, "")], "", "")),
        (4, num("m9u05s2k02", "Octagon angle sum?", 1080, "", "")),
        (9, num("m9u05s2k03", "Regular octagon interior angle?", 135, "", "")),
        (14, num("m9u05s2k04", "Quick check: what is the angle sum of a decagon, a polygon with 10 sides?", 1440, "Into how many triangles can you cut it from one corner?", "(10 − 2) × 180 = 1440°.", errs=[(1800, "That is 10 × 180. From one corner you get fewer than 10 triangles.")])),
    ],
    practice={
        "req": [
            num("m9u05s2r01", "Pentagon sum?", 540, "", "", obj="O2"),
            num("m9u05s2r02", "Nonagon (9) sum?", 1260, "", "", obj="O2"),
            num("m9u05s2r03", "Regular pentagon interior angle?", 108, "", "", obj="O2"),
            num("m9u05s2r04", "Regular decagon interior angle?", 144, "", "", obj="O2"),
            num("m9u05s2r05", "Hexagon angles 110, 130, 125, 120, 115, x. x?", 120, "", "", obj="O2"),
            num("m9u05s2r06", "Sum 1800°. Sides?", 12, "", "", obj="O2"),
            num("m9u05s2r07", "Triangles from one vertex of a 20-gon?", 18, "", "", obj="O2"),
            num("m9u05s2r08", "Regular 18-gon interior angle?", 160, "", "", obj="O2"),
        ],
        "prac": [
            num("m9u05s2p01", "Regular polygon interior angle 156°. Sides?", 15, "", "", obj="O2"),
            mcq("m9u05s2p02", "Possible interior angle of a regular polygon?", [("140°", True, "n = 9."), ("125°", False, "")], "", "", obj="O2"),
            num("m9u05s2p03", "A pentagon has angles 2x, 2x, 3x, 3x, 2x. x?", 45, "12x = 540.", "", obj="O2"),
            explain("m9u05s2p04", "Explain why the angle sum of an n-sided polygon is (n − 2) × 180°.", [("n − 2 triangles", ["n ?[-−] ?2 triangles|n-2|triangles"]), ("each 180", ["180"])], 2, "Diagonals from one vertex split it into n − 2 triangles, each with angles adding to 180°.", "", obj="O2"),
            num("m9u05s2p05", "Can regular hexagons tile? Angle at a point from 3 hexagons?", 360, "", "", obj="O2"),
            num("m9u05s2p06", "A hexagon has 4 angles of 130°. The other two are equal. Each?", 100, "", "", obj="O2"),
            num("m9u05s2p07", "Difference between interior angles of regular hexagon and regular octagon?", 15, "", "", obj="O2"),
            num("m9u05s2p08", "Angle sum of a 25-sided polygon?", 4140, "", "", obj="O2"),
        ],
        "adv": [
            num("m9u05s2a01", "* Advanced. Interior angle of a regular polygon is 4 times its exterior angle. Sides?", 10, "x + 4x = 180.", "", diff="VH", obj="O2"),
            explain("m9u05s2a02", "* Advanced. Explain why regular pentagons cannot tile a floor on their own.", [("108", ["108"]), ("360 not multiple", ["360|not divide|multiple|gap"])], 2, "Each angle is 108°, and 360 ÷ 108 is not a whole number, so gaps or overlaps occur.", "", diff="H", obj="O2"),
            num("m9u05s2a03", "* Advanced. Two regular polygons and a square meet at a point; one is an octagon. Sides of the other?", 8, "135 + 90 + x = 360.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m9u05s2m01", "Quadrilateral sum?", 360, "", "", obj="O2"),
            num("m9u05s2m02", "Hexagon sum?", 720, "", "", obj="O2"),
            num("m9u05s2m03", "Regular hexagon angle?", 120, "", "", obj="O2"),
            num("m9u05s2m04", "Regular quadrilateral angle?", 90, "", "", obj="O2"),
            num("m9u05s2m05", "Sum 540°. Sides?", 5, "", "", obj="O2"),
            num("m9u05s2m06", "Regular 20-gon angle?", 162, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 5.3 Exterior angles of polygons
# =====================================================================================================
NOTES[(5, "5.3")] = L(
    H("Robot walk",
      "A robot vacuum walks round the edge of a regular hexagonal room, turning at each corner, until it faces its starting direction again.",
      "How far has it turned in total? How much at each corner? Think about it before you read on."),
    R("Angles on a line",
      "Angles on a straight line add to 180°.",
      qq=num("m9u05s3t01", "An interior angle is 135°. The angle beside it on the extended side?", 45, "", "45°.")),
    I("Exterior angles",
      "Extend one side at each vertex: the **exterior angle** is between the extension and the next side. Interior + exterior = **180°**.",
      "Walking all the way round any polygon you turn through one full turn, so the **exterior angles of any polygon add to 360°**.",
      "Regular polygon: each exterior angle = **360° ÷ n**. Hexagon: 360 ÷ 6 = **60°** per corner."),
    I("Using exterior angles",
      "Number of sides of a regular polygon: n = 360 ÷ exterior angle.",
      table=[["n", "Exterior", "Interior"], ["5", "72°", "108°"], ["8", "45°", "135°"], ["9", "40°", "140°"], ["12", "30°", "150°"]]),
    Y("Exterior",
      num("m9u05s3t02", "Exterior angle of a regular decagon?", 36, "", "36°.")),
    M("How do I use exterior angles?",
      "Remember: exterior angles sum to 360°.",
      "Regular: exterior = 360 ÷ n, or n = 360 ÷ exterior.",
      "Interior = 180 − exterior.",
      "For irregular polygons, use the 360° total."),
    W("Number of sides",
      "A regular polygon has exterior angle 24°.",
      [("n = 360 ÷ 24 = 15", "")],
      "15 sides"),
    W("Interior from exterior",
      "Interior angle of a regular 20-gon.",
      [("exterior 360 ÷ 20 = 18", ""), ("interior 180 − 18 = 162", "")],
      "162°"),
    W("Irregular",
      "A pentagon's exterior angles are 70°, 80°, 65°, 75° and x.",
      [("sum = 360", ""), ("x = 70", "")],
      "70°"),
    W("Impossible",
      "Can a regular polygon have exterior angle 50°?",
      [("360 ÷ 50 = 7.2", "not whole")],
      "no"),
    Y("Sides",
      num("m9u05s3t03", "Regular polygon, exterior 20°. Sides?", 18, "", "18.")),
    ER("Exterior sum depends on n",
       "Exterior angle sum of an octagon.",
       ["(8 − 2) × 180 = 1080°"],
       0,
       "That is the INTERIOR sum. Exterior angles always total 360°.",
       [("360°", "")],
       "Find the first wrong line.", id="m9u05s3t04"),
    X("Mixing interior and exterior sums",
      "Interior sum grows with n; exterior sum is always 360°."),
    T("Real life",
      "Programmers draw regular polygons with turtle graphics by turning 360 ÷ n at each corner."),
    K("What to remember",
      "Exterior angles total 360°.",
      "Regular: 360 ÷ n each.",
      "Interior + exterior = 180°.",
      "n = 360 ÷ exterior."),
    stops=[
        (0, num("m9u05s3k01", "A robot goes once round the edge of a room shaped like a regular hexagon. It turns at each corner, until it faces the way it started. How many degrees has it turned altogether?", 360, "Which way does it face at the end?", "It faces the same way again: one full turn, 360°.", errs=[(720, "That is the sum of the angles inside the hexagon. How far does the robot turn?")])),
        (4, num("m9u05s3k02", "A robot goes once round the edge of a room shaped like a regular hexagon. How many degrees does it turn at each corner?", 60, "It turns 360° altogether. How many corners are there?", "360 ÷ 6 = 60°.", errs=[(120, "That is the angle inside the room. The robot turns through the exterior angle.")])),
        (9, num("m9u05s3k03", "How big is each exterior angle of a regular polygon with 9 sides, in degrees?", 40, "What do the exterior angles of a polygon add up to?", "360 ÷ 9 = 40°.", errs=[(140, "That is the interior angle.")])),
        (14, num("m9u05s3k04", "Quick check: exterior 45°. Interior?", 135, "", "")),
    ],
    practice={
        "req": [
            num("m9u05s3r01", "Regular pentagon exterior?", 72, "", "", obj="O3"),
            num("m9u05s3r02", "Regular 12-gon exterior?", 30, "", "", obj="O3"),
            num("m9u05s3r03", "Exterior 40°. Sides?", 9, "", "", obj="O3"),
            num("m9u05s3r04", "Exterior 10°. Interior?", 170, "", "", obj="O3"),
            num("m9u05s3r05", "Quadrilateral exterior angles 90, 85, 100, x. x?", 85, "", "", obj="O3"),
            num("m9u05s3r06", "Exterior sum of a 30-gon?", 360, "", "", obj="O3"),
            num("m9u05s3r07", "Regular triangle exterior?", 120, "", "", obj="O3"),
            num("m9u05s3r08", "Interior 168°. Sides?", 30, "", "", obj="O3"),
        ],
        "prac": [
            mcq("m9u05s3p01", "Which exterior angle gives a regular polygon?", [("36°", True, ""), ("25°", False, "")], "", "", obj="O3"),
            num("m9u05s3p02", "Hexagon exterior angles x, 2x, x, 2x, x, 3x. x?", 36, "10x = 360.", "", obj="O3"),
            num("m9u05s3p03", "Regular polygon: interior is 140° more than exterior. Exterior?", 20, "e + e + 140 = 180.", "", obj="O3"),
            explain("m9u05s3p04", "Explain why the exterior angles of any polygon add to 360°.", [("walk round / full turn", ["walk|turn|full turn|round|rotate"])], 1, "Walking round the polygon you turn at each corner by the exterior angle and finish facing the start direction – one full turn, 360°.", "", obj="O3"),
            num("m9u05s3p05", "Regular polygon has interior angle 3 times the exterior. Sides?", 8, "", "", obj="O3"),
            num("m9u05s3p06", "A robot turns 15° at each corner of a regular path. Sides?", 24, "", "", obj="O3"),
            num("m9u05s3p07", "Exterior of a regular polygon with 72 sides?", 5, "", "", obj="O3"),
            mcq("m9u05s3p08", "As n increases, the exterior angle …", [("decreases", True, ""), ("increases", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            num("m9u05s3a01", "* Advanced. A regular polygon's interior angle sum is 1440°. Exterior angle?", 36, "n = 10.", "", diff="H", obj="O3"),
            explain("m9u05s3a02", "* Advanced. Can a regular polygon have an exterior angle of 7°? Explain.", [("no", ["\\bno\\b|not|can't|cannot"]), ("360 ÷ 7 not whole", ["360|whole|51"])], 2, "No: 360 ÷ 7 ≈ 51.4, not a whole number of sides.", "", diff="H", obj="O3"),
            num("m9u05s3a03", "* Advanced. Two regular polygons have exterior angles differing by 6°; one has 12 sides. The other (more sides)?", 15, "30 − 6 = 24.", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m9u05s3m01", "Regular hexagon exterior?", 60, "", "", obj="O3"),
            num("m9u05s3m02", "Square exterior?", 90, "", "", obj="O3"),
            num("m9u05s3m03", "Exterior 60°. Sides?", 6, "", "", obj="O3"),
            num("m9u05s3m04", "Exterior 30°. Interior?", 150, "", "", obj="O3"),
            num("m9u05s3m05", "Exterior sum of a pentagon?", 360, "", "", obj="O3"),
            num("m9u05s3m06", "Regular octagon exterior?", 45, "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 5.4 Constructions
# =====================================================================================================
NOTES[(5, "5.4")] = L(
    H("Logo design",
      "A design student must draw a **regular hexagon** logo and some **60°, 30° and 45°** guide lines – using only a ruler and compasses (no protractor).",
      "How could circles help you make exact angles? Think about it before you read on."),
    R("Bisectors",
      "An angle bisector splits an angle in half; a perpendicular bisector meets a line at 90° through its midpoint.",
      qq=num("m9u05s4t01", "Bisecting a 90° angle gives …", 45, "", "45°.")),
    I("Constructing 60°, 30° and 45°",
      "**60°**: draw a line AB. With compasses at A, draw an arc crossing AB at C. With the same radius at C, draw an arc crossing the first arc at D. Angle DAC = 60° (triangle ACD is equilateral).",
      "**30°**: bisect the 60° angle.",
      "**45°**: construct a perpendicular (90°), then bisect it.",
      "Leave all construction arcs visible – they show your method."),
    I("Regular polygons in a circle",
      "**Hexagon**: draw a circle. Keep the compasses at the same radius and step round the circle, marking 6 points. Join them. (Each side equals the radius.)",
      "**Square**: draw a diameter, construct its perpendicular bisector (another diameter). The 4 ends are the vertices.",
      "**Octagon**: bisect the right angles between the square's diameters to get 8 points.",
      "Drawing a polygon with its vertices on a circle is called **inscribing** it."),
    Y("Equilateral",
      mcq("m9u05s4t02", "Why is the constructed angle exactly 60°?", [("triangle ACD is equilateral", True, ""), ("because the arc is curved", False, "")], "", "")),
    M("How do I construct with ruler and compasses?",
      "Keep the compass width fixed where the method says 'same radius'.",
      "Make arcs long enough to cross.",
      "Join intersections with a ruler.",
      "Leave arcs visible; check with a protractor afterwards."),
    W("120°",
      "How can you construct 120°?",
      [("construct 60° on a straight line", ""), ("the angle on the other side is 180 − 60 = 120", "")],
      "the supplement of a 60° angle"),
    W("Equilateral triangle in a circle",
      "Inscribe an equilateral triangle.",
      [("mark 6 points as for a hexagon", ""), ("join every other point", "")],
      "join alternate hexagon vertices"),
    W("15°",
      "Construct 15°.",
      [("60° → bisect → 30° → bisect → 15°", "")],
      "bisect twice"),
    W("Check",
      "A hexagon drawn by stepping round a circle of radius 5 cm. Perimeter?",
      [("each side = radius = 5 cm", ""), ("6 × 5 = 30", "")],
      "30 cm"),
    Y("45°",
      mcq("m9u05s4t03", "To construct 45° …", [("bisect a right angle", True, ""), ("bisect a 60° angle", False, "")], "", "")),
    ER("Changed the radius",
       "Construct 60°.",
       ["arc from A with radius 4 cm", "arc from C with radius 6 cm"],
       1,
       "The radius must stay the SAME so that AC = AD = CD (equilateral).",
       [("arc from C with radius 4 cm", "")],
       "Find the first wrong line.", id="m9u05s4t04"),
    X("Changing the compass width",
      "Equilateral-triangle constructions need one fixed radius."),
    T("Real life",
      "Architects and engineers used compass constructions for centuries; CAD software uses the same geometry."),
    K("What to remember",
      "60° from an equilateral triangle.",
      "30° and 45° by bisecting 60° and 90°.",
      "Hexagon: step the radius round a circle.",
      "Square and octagon from perpendicular diameters."),
    stops=[
        (0, mcq("m9u05s4k01", "Before you read on: a protractor is …", [("not allowed – use compasses", True, ""), ("needed", False, "")], "", "")),
        (4, num("m9u05s4k02", "Bisect 60° gives?", 30, "", "")),
        (9, num("m9u05s4k03", "You step the radius round a circle with your compasses. How many points do you mark?", 6, "The points are the corners of a regular polygon. Which one?", "They are the corners of a regular hexagon: 6 points.")),
        (14, num("m9u05s4k04", "Quick check: bisect 45°?", 22.5, "", "")),
    ],
    practice={
        "req": [
            num("m9u05s4r01", "Angles in an equilateral triangle?", 60, "", "", obj="O4"),
            num("m9u05s4r02", "Bisect 30°?", 15, "", "", obj="O4"),
            num("m9u05s4r03", "Perpendicular means an angle of?", 90, "", "", obj="O4"),
            num("m9u05s4r04", "Hexagon in a circle radius 3 cm. Side?", 3, "", "", obj="O4"),
            mcq("m9u05s4r05", "Square in a circle uses …", [("two perpendicular diameters", True, ""), ("stepping the radius", False, "")], "", "", obj="O4"),
            mcq("m9u05s4r06", "Octagon from a square by …", [("bisecting the right angles at the centre", True, ""), ("doubling the radius", False, "")], "", "", obj="O4"),
            num("m9u05s4r07", "Angle at the centre between neighbouring hexagon vertices?", 60, "", "", obj="O4"),
            mcq("m9u05s4r08", "Construction arcs should be …", [("left visible", True, ""), ("rubbed out", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            num("m9u05s4p01", "Angle at the centre for a regular octagon's neighbouring vertices?", 45, "", "", obj="O4"),
            num("m9u05s4p02", "Construct 60° then extend the line: angle on the other side?", 120, "", "", obj="O4"),
            mcq("m9u05s4p03", "How to construct 75°?", [("60° + half of 30° (60 + 15)", True, ""), ("bisect 150° only", False, "")], "", "", obj="O4"),
            explain("m9u05s4p04", "Explain why stepping the radius round a circle gives exactly 6 points.", [("equilateral triangles", ["equilateral"]), ("6 × 60 = 360", ["60|360"])], 2, "Each step makes an equilateral triangle with the centre, so each centre angle is 60°, and 360 ÷ 60 = 6.", "", obj="O4"),
            num("m9u05s4p05", "Inscribed square in a circle of radius 5 cm: diagonal of the square (cm)?", 10, "", "", obj="O4"),
            mcq("m9u05s4p06", "An equilateral triangle in a circle joins …", [("every other hexagon point", True, ""), ("every hexagon point", False, "")], "", "", obj="O4"),
            num("m9u05s4p07", "Regular 12-gon in a circle: centre angle?", 30, "", "", obj="O4"),
            mcq("m9u05s4p08", "Which angle CANNOT be made just by bisecting 60° and 90° repeatedly?", [("40°", True, ""), ("22.5°", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            explain("m9u05s4a01", "* Advanced. Describe how to construct an angle of 105°.", [("90 + 15 or 60 + 45", ["90.*15|60.*45|45.*60|15.*90"])], 1, "For example construct 90°, then add 15° (bisect 60° twice) next to it; or 60° + 45°.", "", diff="VH", obj="O4"),
            num("m9u05s4a02", "* Advanced. A regular hexagon is inscribed in a circle of radius 4 cm. Perimeter (cm)?", 24, "", "", diff="H", obj="O4"),
            num("m9u05s4a03", "* Advanced. Angle between a hexagon side and the radius to one of its ends?", 60, "", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m9u05s4m01", "Bisect 90°?", 45, "", "", obj="O4"),
            num("m9u05s4m02", "Bisect 120°?", 60, "", "", obj="O4"),
            num("m9u05s4m03", "Hexagon vertices?", 6, "", "", obj="O4"),
            num("m9u05s4m04", "Square centre angle?", 90, "", "", obj="O4"),
            num("m9u05s4m05", "Octagon vertices?", 8, "", "", obj="O4"),
            mcq("m9u05s4m06", "Inscribed means …", [("vertices on the circle", True, ""), ("outside the circle", False, "")], "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 5.5 Pythagoras' theorem
# =====================================================================================================
NOTES[(5, "5.5")] = L(
    H("Ladder",
      "A **5 m** ladder leans against a wall with its foot **1.4 m** from the wall.",
      "How high up the wall does it reach? Think about how the three lengths might be linked before you read on."),
    R("Squares and roots",
      "6² = 36; √49 = 7.",
      qq=num("m9u05s5t01", "√(9 + 16) = ?", 5, "", "5.")),
    I("Pythagoras' theorem",
      "In a right-angled triangle, the longest side (opposite the right angle) is the **hypotenuse**, c. The other sides are a and b.",
      "**Pythagoras' theorem**: **a² + b² = c²**. Check with 3, 4, 5: 9 + 16 = 25 ✓.",
      fig=SH([[0, 0], [4, 0], [0, 3]], s=["a = 4", "c = 5", "b = 3"], right=[0])),
    I("Finding a shorter side",
      "Rearrange: a² = c² − b².",
      "Ladder: height² = 5² − 1.4² = 25 − 1.96 = 23.04, so height = √23.04 = **4.8 m**.",
      "Builders use the **3-4-5 rule** to check a right angle: if the sides are 3, 4 and 5 units, the corner is exactly 90°."),
    Y("Hypotenuse",
      num("m9u05s5t02", "Shorter sides 6 cm and 8 cm. Hypotenuse?", 10, "", "10 cm.")),
    M("How do I use Pythagoras' theorem?",
      "Check there is a right angle and identify the hypotenuse.",
      "Hypotenuse: square, ADD, square root.",
      "Shorter side: square, SUBTRACT (c² − known²), square root.",
      "Check: the hypotenuse must be the longest side."),
    W("Hypotenuse",
      "Sides 5 cm and 12 cm.",
      [("25 + 144 = 169", ""), ("√169 = 13", "")],
      "13 cm"),
    W("Shorter side",
      "Hypotenuse 17 m, one side 8 m.",
      [("289 − 64 = 225", ""), ("√225 = 15", "")],
      "15 m"),
    W("Not a whole number",
      "Sides 4 cm and 7 cm. Hypotenuse to 1 d.p.",
      [("16 + 49 = 65", ""), ("√65 ≈ 8.06", "")],
      "8.1 cm"),
    W("Is it right-angled?",
      "A triangle has sides 7, 24, 25.",
      [("49 + 576 = 625 = 25²", "")],
      "yes"),
    Y("Shorter",
      num("m9u05s5t03", "Hypotenuse 10, one side 6. Other side?", 8, "", "8.")),
    ER("Added for a shorter side",
       "Hypotenuse 13 cm, one side 5 cm. Find the other.",
       ["13² + 5² = 194", "√194 ≈ 13.9 cm"],
       0,
       "For a shorter side SUBTRACT: 169 − 25 = 144, √144 = 12 cm. (13.9 is longer than the hypotenuse!)",
       [("169 − 25 = 144", ""), ("12 cm", "")],
       "Find the first wrong line.", id="m9u05s5t04"),
    X("Adding when finding a shorter side",
      "Only add to find the hypotenuse."),
    T("Real life",
      "Builders, TV sizes (diagonal) and sat-nav straight-line distances all use Pythagoras."),
    K("What to remember",
      "a² + b² = c² (c = hypotenuse).",
      "Hypotenuse: add; shorter side: subtract.",
      "Hypotenuse is the longest side.",
      "Converse: if a² + b² = c², the angle is 90°."),
    stops=[
        (0, num("m9u05s5k01", "A 5-metre ladder leans against a wall. Its foot is 1.4 metres from the wall. How many metres up the wall does the ladder reach?", 4.8, "The ladder is the longest side of a right-angled triangle.", "5² − 1.4² = 23.04, and √23.04 = 4.8 m.", errs=[(3.6, "That is 5 − 1.4. Square the lengths first.")])),
        (4, mcq("m9u05s5k02", "The hypotenuse is …", [("opposite the right angle", True, ""), ("the shortest side", False, "")], "", "")),
        (9, num("m9u05s5k03", "Sides 9 and 12. Hypotenuse?", 15, "", "")),
        (14, mcq("m9u05s5k04", "Quick check: 5, 6, 8 is right-angled?", [("No", True, "25 + 36 ≠ 64."), ("Yes", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u05s5r01", "Sides 8 and 15. Hypotenuse?", 17, "", "", obj="O5"),
            num("m9u05s5r02", "Sides 9 and 40. Hypotenuse?", 41, "", "", obj="O5"),
            num("m9u05s5r03", "Hypotenuse 25, side 7. Other?", 24, "", "", obj="O5"),
            num("m9u05s5r04", "Hypotenuse 26, side 10. Other?", 24, "", "", obj="O5"),
            num("m9u05s5r05", "Sides 2 and 3. Hypotenuse (1 d.p.)?", 3.6, "", "", tol=0.05, obj="O5"),
            num("m9u05s5r06", "Hypotenuse 9, side 4. Other (1 d.p.)?", 8.1, "√65.", "", tol=0.05, obj="O5"),
            mcq("m9u05s5r07", "Right-angled?", [("6, 8, 10", True, ""), ("6, 7, 9", False, "")], "", "", obj="O5"),
            num("m9u05s5r08", "Diagonal of a 30 cm by 40 cm rectangle?", 50, "", "", obj="O5"),
        ],
        "prac": [
            num("m9u05s5p01", "A TV screen is 48 cm by 36 cm. Diagonal?", 60, "", "", obj="O5"),
            num("m9u05s5p02", "Walk 7 km north then 4 km east. Straight-line distance (1 d.p.)?", 8.1, "", "", tol=0.05, obj="O5"),
            num("m9u05s5p03", "Isosceles triangle: equal sides 13, base 10. Height?", 12, "Half base 5.", "", obj="O5"),
            explain("m9u05s5p04", "Explain how the 3-4-5 rule helps a builder check a right angle.", [("measure 3 and 4", ["3.*4|three.*four"]), ("diagonal 5 means 90", ["5|five"])], 2, "Mark 3 units along one wall and 4 along the other; if the diagonal between the marks is exactly 5 units, the corner is 90°.", "", obj="O5"),
            num("m9u05s5p05", "Distance between (1, 2) and (7, 10)?", 10, "6 and 8.", "", obj="O5"),
            num("m9u05s5p06", "Square with diagonal 10 cm. Side (1 d.p.)?", 7.1, "2s² = 100.", "", tol=0.05, obj="O5"),
            num("m9u05s5p07", "A 6.5 m ladder reaches 6 m up a wall. Foot from wall (m)?", 2.5, "", "", obj="O5"),
            mcq("m9u05s5p08", "Sides 10, 24, 26 – right angle opposite …", [("26", True, ""), ("10", False, "")], "", "", obj="O5"),
        ],
        "adv": [
            num("m9u05s5a01", "* Advanced. Perimeter of a right-angled triangle with legs 20 and 21?", 70, "Hypotenuse 29.", "", diff="H", obj="O5"),
            num("m9u05s5a02", "* Advanced. Area of an equilateral triangle with side 6 (1 d.p.)?", 15.6, "Height √27.", "", tol=0.05, diff="VH", obj="O5"),
            explain("m9u05s5a03", "* Advanced. Can a right-angled triangle have sides 5, 5 and 7? Explain.", [("25 + 25 = 50", ["50"]), ("not 49 / no", ["49|\\bno\\b|not"])], 2, "No: 5² + 5² = 50 but 7² = 49, so it is not exactly right-angled.", "", diff="H", obj="O5"),
        ],
        "more": [
            num("m9u05s5m01", "Sides 3 and 4. Hypotenuse?", 5, "", "", obj="O5"),
            num("m9u05s5m02", "Hypotenuse 5, side 3. Other?", 4, "", "", obj="O5"),
            num("m9u05s5m03", "Sides 12 and 16. Hypotenuse?", 20, "", "", obj="O5"),
            num("m9u05s5m04", "Hypotenuse 15, side 9. Other?", 12, "", "", obj="O5"),
            num("m9u05s5m05", "Sides 1 and 1. Hypotenuse (2 d.p.)?", 1.41, "", "", tol=0.005, obj="O5"),
            mcq("m9u05s5m06", "Right-angled?", [("9, 12, 15", True, ""), ("9, 12, 16", False, "")], "", "", obj="O5"),
        ],
    },
)

# ---- question pictures (Dec 2026): parallel lines with the given angle and a '?' where the asked one sits, triangles and
# quadrilaterals drawn with their given angles, regular polygons with the asked angle marked, split angles for bisecting,
# and right-angled triangles with the given sides for Pythagoras (the asked length is '?') ----
import re as _re
from math import sqrt
from maths_notes_v4.kit4 import auto_figs, add_figs, tri_pts, quad_pts, reg_pts, tri_sides
PAR = lambda **lab: {"kind": "parallel", "labels": lab}
_N = {"triangle": 3, "quadrilateral": 4, "square": 4, "pentagon": 5, "hexagon": 6, "heptagon": 7, "octagon": 8, "nonagon": 9, "decagon": 10}


def POLY(n, ang="", ext=False):
    f = {"kind": "shape", "pts": reg_pts(n), "ang": [ang] + [""] * (n - 1)}
    if ext: f["ang"] = [""] * n; f["ext"] = {"side": [n - 1, 0], "v": "", "ang": "?"}
    return f


def RIGHT(a, b, c=None, sa="", sb="", sc="?"):
    """right angle at the origin, legs a (along the bottom) and b (up); labels sa, sb and the hypotenuse sc"""
    return {"kind": "shape", "pts": [[0, 0], [a, 0], [0, b]], "s": [sa, sc, sb], "right": [0]}


def _ngon(t):
    m = _re.match(r"(\d+)-gon", t)
    return int(m[1]) if m else _N.get(t.lower().split(" ")[0])


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(Corresponding|Alternate|Co-interior|Vertically opposite)(?: angle)? (?:to |with )?(\d+)°\?$", p)
    if m: return PAR(**{"Corresponding": {"b": f"{m[2]}°", "f": "?"}, "Alternate": {"c": f"{m[2]}°", "e": "?"}, "Co-interior": {"c": f"{m[2]}°", "f": "?"}, "Vertically opposite": {"a": f"{m[2]}°", "c": "?"}}[m[1]])
    m = _re.match(r"^(Co-interior|Alternate) angles (.+) and (.+)\. ([a-z])\?$", p)
    if m: return PAR(**({"c": m[2], "f": m[3]} if m[1] == "Co-interior" else {"c": m[2], "e": m[3]}))
    m = _re.match(r"^Quadrilateral(?: angles)? (\d+)°?, (\d+)°?, (\d+)°?\. Fourth\?$", p)
    if m:
        a, b, c = int(m[1]), int(m[2]), int(m[3])
        try: return {"kind": "shape", "pts": quad_pts(a, b, c, 360 - a - b - c), "ang": [f"{a}°", f"{b}°", f"{c}°", "?"]}
        except Exception: return None
    m = _re.match(r"^Isosceles triangle, apex (\d+)°\. Base angle\?$", p)
    if m: b = (180 - int(m[1])) / 2; return {"kind": "shape", "pts": tri_pts(b, b), "ang": ["?", "", f"{m[1]}°"]}
    m = _re.match(r"^Isosceles base (\d+)°\. Apex\?$", p) or _re.search(r"isosceles triangle has one angle (\d+)° at the base", p)
    if m: b = int(m[1]); return {"kind": "shape", "pts": tri_pts(b, b), "ang": [f"{b}°", "", "?"]}
    m = _re.match(r"^Parallelogram angle (\d+)°\. Neighbouring angle\?$", p)
    if m: return {"kind": "shape", "pts": quad_pts(int(m[1]), 180 - int(m[1]), int(m[1]), 180 - int(m[1])), "ang": [f"{m[1]}°", "?", "", ""]}
    m = _re.match(r"^Angles around a point: (.+)\. x\?$", p)
    if m:
        ts = [t.strip() for t in m[1].split(",")]; known = sum(int(t[:-1]) for t in ts if t.endswith("°")); xv = 360 - known
        return {"kind": "anglept", "angles": [int(t[:-1]) if t.endswith("°") else xv for t in ts], "labels": ts}
    m = _re.match(r"^Straight line: (\d+)° and x\. x\?$", p)
    if m: return {"kind": "anglept", "angles": [int(m[1]), 180 - int(m[1])], "labels": [f"{m[1]}°", "x"]}
    m = _re.match(r"^Triangle (\d+)°, (\d+)°\. Third\?$", p)
    if m: return {"kind": "shape", "pts": tri_pts(int(m[1]), int(m[2])), "ang": [f"{m[1]}°", f"{m[2]}°", "?"]}
    m = _re.match(r"^Triangle angles x, 2x, 3x\.", p)
    if m: return {"kind": "shape", "pts": tri_pts(30, 60), "ang": ["x", "2x", "3x"]}
    m = _re.match(r"^Bisect (\d+)°\?$", p)
    if m: a = int(m[1]); return {"kind": "anglept", "angles": [a / 2, a / 2], "labels": ["?", "?"]}
    m = _re.match(r"^Regular ([\w-]+) (interior )?(?:angle|exterior)\?$", p) or _re.match(r"^Regular ([\w-]+) (interior )?angle\?$", p)
    if m and _ngon(m[1]) and _ngon(m[1]) <= 12: return POLY(_ngon(m[1]), "?", ext="exterior" in p)
    m = _re.match(r"^(Pentagon|Hexagon|Quadrilateral|Nonagon \(9\)) sum\?$", p) or _re.match(r"^Exterior sum of a (pentagon)\?$", p)
    if m: return POLY(_ngon(m[1]), "", ext="Exterior" in p)
    m = _re.match(r"^Square (exterior|centre angle)\?$", p)
    if m: return POLY(4, "", ext=m[1] == "exterior")
    m = _re.match(r"^Hexagon angles (.+), x\. x\?$", p)
    if m:
        ts = [f"{t.strip()}°" for t in m[1].split(",")] + ["x"]; return {"kind": "shape", "pts": reg_pts(6), "ang": ts}
    m = _re.match(r"^Sides (\d+(?:\.\d+)?) and (\d+(?:\.\d+)?)\. Hypotenuse", p)
    if m: a, b = float(m[1]), float(m[2]); return RIGHT(b, a, sa=m[2], sb=m[1])
    m = _re.match(r"^Hypotenuse (\d+), side (\d+)\. Other", p)
    if m: h, a = int(m[1]), int(m[2]); b = sqrt(h * h - a * a); return RIGHT(max(a, b), min(a, b), sa=(m[2] if a >= b else "?"), sb=("?" if a >= b else m[2]), sc=m[1])
    m = _re.search(r"Diagonal of a (\d+) cm by (\d+) cm rectangle|screen is (\d+) cm by (\d+) cm", p)
    if m:
        w, h = (m[1], m[2]) if m[1] else (m[3], m[4])
        return {"kind": "shape", "pts": [[0, 0], [int(w), 0], [int(w), int(h)]], "s": [f"{w} cm", f"{h} cm", "? (diagonal)"], "right": [1]}
    return None


add_figs(NOTES, {
    "m9u05s1p02": {"kind": "shape", "pts": [[0, 0], [3, -2.2], [6, 0], [3, 4]], "ang": ["110°", "4y", "110°", "2y"]},
    "m9u05s1p06": {"kind": "shape", "pts": [[0, 0], [8, 0], [6.4, 2.8], [1.0, 2.8]], "ang": ["70°", "55°", "?", ""]},
    "m9u05s1p07": {"kind": "shape", "pts": tri_pts(50, 48), "ang": ["", "48°", ""], "ext": {"side": [1, 0], "v": "D", "ang": "130°"}},
    "m9u05s1p05": PAR(c="3a − 10", f="2a + 15"), "m9u05s1p08": PAR(c="4k + 6", e="6k − 20"),
    "m9u05s1a01": {"kind": "shape", "pts": tri_pts(45, 45), "v": ["B", "C", "A"], "ang": ["", "", "?"]},
    "m9u05s1a03": {"kind": "shape", "pts": tri_pts(55, 55), "ang": ["?", "?", ""]},
    "m9u05s2p06": {"kind": "shape", "pts": reg_pts(6), "ang": ["130°", "130°", "130°", "130°", "?", "?"]},
    "m9u05s2p03": {"kind": "shape", "pts": reg_pts(5), "ang": ["2x", "2x", "3x", "3x", "2x"]},
    "m9u05s3p02": {"kind": "shape", "pts": reg_pts(6), "ang": [""] * 6, "note": "exterior angles x, 2x, x, 2x, x, 3x"},
    "m9u05s3r05": {"kind": "shape", "pts": quad_pts(90, 95, 80, 95), "ang": [""] * 4, "note": "exterior angles 90°, 85°, 100°, x"},
    "m9u05s2p05": {"kind": "anglept", "angles": [120, 120, 120], "labels": ["?", "?", "?"]}, "m9u05s2p07": {"kind": "row", "items": [POLY(6, "?"), POLY(8, "?")]},
    "m9u05s3r04": {"kind": "anglept", "angles": [10, 170], "labels": ["10°", "?"]}, "m9u05s3m04": {"kind": "anglept", "angles": [30, 150], "labels": ["30°", "?"]},
    "m9u05s4p02": {"kind": "anglept", "angles": [60, 120], "labels": ["60°", "?"]}, "m9u05s4r01": POLY(3, "?"), "m9u05s4a03": dict(POLY(6), note="radius drawn to a corner"),
    "m9u05s4r07": POLY(6), "m9u05s4p01": POLY(8), "m9u05s4p07": POLY(12), "m9u05s4m04": POLY(4), "m9u05s4r04": dict(POLY(6), note="in a circle of radius 3 cm"),
    "m9u05s4a02": dict(POLY(6), note="in a circle of radius 4 cm"), "m9u05s4p05": dict(POLY(4), note="in a circle of radius 5 cm"),
    "m9u05s5p02": {"kind": "shape", "pts": [[0, 0], [0, 7], [4, 7]], "s": ["7 km north", "4 km east", "?"], "right": [1]},
    "m9u05s5p03": {"kind": "shape", "pts": [[0, 0], [10, 0], [5, 12]], "s": ["10", "13", "13"], "alt": {"v": 2, "t": "?"}},
    "m9u05s5p05": {"kind": "coord", "x": [0, 8], "y": [0, 11], "points": [{"x": 1, "y": 2, "l": "A"}, {"x": 7, "y": 10, "l": "B"}]},
    "m9u05s5p06": {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 5]], "s": ["?", "?", "10 cm (diagonal)"], "right": [1]},
    "m9u05s5p07": {"kind": "shape", "pts": [[0, 0], [2.5, 0], [0, 6]], "s": ["?", "6.5 m", "6 m"], "right": [0]},
    "m9u05s5a01": RIGHT(21, 20, sa="21", sb="20", sc=""), "m9u05s5a02": {"kind": "shape", "pts": tri_pts(60, 60, 6), "s": ["6", "6", "6"], "alt": {"v": 2, "t": "h"}},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"angles of a (triangle|quadrilateral|pentagon) are (.+?)\. Find x", p)
    if m:
        ts = [t.strip().replace("°", "") for t in _re.split(r",| and ", m[2]) if t.strip()]
        ts = [t if _re.search(r"[a-z]", t) else f"{t}°" for t in ts]
        pts = {"triangle": tri_pts(60, 60), "quadrilateral": quad_pts(80, 100, 80, 100), "pentagon": reg_pts(5)}[m[1]]
        if len(ts) == len(pts): return {"kind": "shape", "pts": pts, "ang": ts}
    m = _re.search(r"hypotenuse (\d+) cm and one shorter side (\d+) cm", p) or _re.search(r"ladder (\d+) m long leans against a wall\. Its foot is (\d+) m", p)
    if m: h, a = int(m[1]), int(m[2]); b = sqrt(h * h - a * a); return RIGHT(a, b, sa=m[2], sb="?", sc=m[1])
    m = _re.search(r"diagonal of a rectangle (\d+) cm by (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 8 * int(m[1]) / int(m[2])]], "s": [f"{m[2]} cm", f"{m[1]} cm", "? (diagonal)"], "right": [1]}
    m = _re.search(r"(?:exterior angles of an? |exterior angles of a )(hexagon|pentagon) are (.+?)\. Find", p)
    if m: return dict(POLY(_N[m[1]]), note=f"exterior angles {m[2]}")
    m = _re.search(r"interior angle of a regular polygon with (\d+) sides", p)
    if m: return POLY(int(m[1]), "?")
    m = _re.search(r"sum of the interior angles of an? (\w+)", p)
    if m and _N.get(m[1]): return POLY(_N[m[1]])
    m = _re.search(r"(?:Four|Three) angles around a point are (.+?)\. Find x", p)
    if m: return _pic(dict(q, prompt=f"Angles around a point: {m[1].replace(' and ', ', ')}. x?"))
    m = _re.search(r"Angles on a straight line are (.+?) and (\d+)°", p)
    if m: return {"kind": "anglept", "angles": [180 - int(m[2]), int(m[2])], "labels": [m[1].strip(), f"{m[2]}°"]}
    m = _re.search(r"An angle of (\d+)° is bisected", p)
    if m: return _pic(dict(q, prompt=f"Bisect {m[1]}°?"))
    m = _re.search(r"sides (\d+(?:\.\d+)?) cm, (\d+(?:\.\d+)?) cm and (\d+(?:\.\d+)?) cm", p) or _re.search(r"XY = ([\d.]+) cm, YZ = ([\d.]+) cm and XZ = ([\d.]+) cm", p)
    if m:
        a, b, c = (float(x) for x in m.groups())
        return {"kind": "shape", "pts": tri_sides(a, b, c), "s": [f"{m[1]} cm", f"{m[2]} cm", f"{m[3]} cm"]}
    m = _re.search(r"PQ = PR and angle QPR = (\d+)°", p)
    if m: b = (180 - int(m[1])) / 2; return {"kind": "shape", "pts": tri_pts(b, b), "v": ["Q", "R", "P"], "ang": ["", "", f"{m[1]}°"], "ext": {"side": [0, 1], "v": "S", "ang": "?"}}
    return _pic(q)


test_pic = _tpic
