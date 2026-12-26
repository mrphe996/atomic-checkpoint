# -*- coding: utf-8 -*-
"""Stage 8 · Unit 8 Shapes and symmetry – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
CI = lambda **k: dict({"kind": "circle"}, **k)
SOLID = lambda s, **k: dict({"kind": "solid", "solid": s}, **k)

# =====================================================================================================
# 8.1 Quadrilaterals and polygons
# =====================================================================================================
NOTES[(8, "8.1")] = L(
    H("Family tree of shapes",
      "Someone says: **'A square is a rectangle, and a rectangle is a parallelogram.'**",
      "Is that true? Is every rhombus a square? How could you organise all the quadrilaterals like a family tree? Think about it before you read on."),
    R("Symmetry of regular polygons",
      "A regular polygon with n sides has n lines of symmetry and rotational symmetry of order n.",
      qq=num("m8u08s1t01", "How many lines of symmetry does a regular octagon have?", 8, "", "8.")),
    I("Properties of quadrilaterals",
      table=[["Shape", "Sides", "Angles", "Diagonals", "Symmetry"], ["square", "4 equal, 2 pairs parallel", "all 90°", "equal, bisect at 90°", "4 lines, order 4"], ["rectangle", "opposite equal, 2 pairs parallel", "all 90°", "equal, bisect each other", "2 lines, order 2"], ["rhombus", "4 equal, 2 pairs parallel", "opposite equal", "bisect at 90°", "2 lines, order 2"], ["parallelogram", "opposite equal and parallel", "opposite equal", "bisect each other", "no lines, order 2"], ["kite", "2 pairs of equal adjacent sides", "one pair equal", "cross at 90°", "1 line, order 1"], ["trapezium", "one pair parallel", "–", "–", "no lines, order 1 (isosceles: 1 line)"]]),
    I("The hierarchy",
      "A shape belongs to a family if it has **all** the family's properties. So:",
      "**square ⊂ rectangle ⊂ parallelogram ⊂ trapezium ⊂ quadrilateral**, and **square ⊂ rhombus ⊂ parallelogram**. A rhombus is also a kite.",
      "So yes: a square is a rectangle (4 right angles, opposite sides equal) – but a rectangle is not always a square, and a rhombus is not always a square."),
    Y("Hierarchy",
      mcq("m8u08s1t02", "Which statement is true?", [("Every rhombus is a parallelogram.", True, ""), ("Every parallelogram is a rhombus.", False, "Sides needn't all be equal."), ("Every kite is a rhombus.", False, "")], "", "")),
    M("How do I identify a quadrilateral?",
      "Check sides: equal? parallel?",
      "Check angles: right angles? opposite equal?",
      "Check diagonals: equal? perpendicular? bisecting?",
      "Name the most specific shape; remember it also belongs to the 'parent' families."),
    W("From diagonals",
      "A quadrilateral's diagonals are equal and bisect each other, but are not perpendicular. Name it.",
      [("bisecting diagonals → parallelogram", ""), ("equal diagonals → rectangle", ""), ("not perpendicular → not a square", "")],
      "rectangle"),
    W("Symmetry",
      "State the lines of symmetry and order of rotational symmetry of a rhombus.",
      [("lines: the two diagonals → 2", ""), ("looks the same after 180° → order 2", "")],
      "2 lines, order 2"),
    W("Regular polygon",
      "A regular polygon has rotational symmetry of order 9. How many lines of symmetry?",
      [("regular n-gon: n lines and order n", ""), ("9", "")],
      "9"),
    W("True or false?",
      "'A trapezium can have a line of symmetry.'",
      [("an isosceles trapezium has one line through the midpoints of the parallel sides", "")],
      "True"),
    Y("Name it",
      mcq("m8u08s1t03", "Four equal sides, diagonals not equal. It is a …", [("rhombus (not a square)", True, ""), ("square", False, "A square's diagonals are equal."), ("rectangle", False, "")], "", "")),
    ER("Too general",
       "A shape has exactly one pair of parallel sides.",
       ["It has parallel sides", "so it is a parallelogram"],
       1,
       "A parallelogram needs TWO pairs of parallel sides. One pair makes it a trapezium.",
       [("so it is a trapezium", "")],
       "Find the first wrong line.", id="m8u08s1t04"),
    X("Hierarchy one way only",
      "Every square is a rectangle, but not every rectangle is a square."),
    T("Real life",
      "Engineers choose shapes for their properties: rhombus-shaped scissor lifts, rectangular frames, kite-shaped sails."),
    K("What to remember",
      "Know sides, angles, diagonals and symmetry of each quadrilateral.",
      "Square ⊂ rectangle ⊂ parallelogram; square ⊂ rhombus ⊂ parallelogram.",
      "Regular n-gon: n lines of symmetry, order n.",
      "Name the most specific shape that fits."),
    stops=[
        (0, mcq("m8u08s1k01", "Before you go on: is a square a rectangle?", [("Yes", True, "It has 4 right angles and opposite sides equal."), ("No", False, "")], "", "")),
        (4, mcq("m8u08s1k02", "Diagonals cross at 90° and only one bisects the other: …", [("kite", True, ""), ("rectangle", False, "")], "", "")),
        (9, num("m8u08s1k03", "Order of rotational symmetry of a parallelogram?", 2, "", "2.")),
        (14, mcq("m8u08s1k04", "Quick check: a rhombus with a right angle is a …", [("square", True, ""), ("kite only", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u08s1r01", "Lines of symmetry of a rectangle?", 2, "", "2.", obj="O1"),
            num("m8u08s1r02", "Lines of symmetry of a kite?", 1, "", "1.", obj="O1"),
            num("m8u08s1r03", "Order of rotation of a square?", 4, "", "4.", obj="O1"),
            mcq("m8u08s1r04", "Which has diagonals that are equal and perpendicular?", [("square", True, ""), ("rectangle", False, "")], "", "", obj="O1"),
            mcq("m8u08s1r05", "Every rectangle is a …", [("parallelogram", True, ""), ("square", False, "")], "", "", obj="O1"),
            num("m8u08s1r06", "Lines of symmetry of a regular pentagon?", 5, "", "5.", obj="O1"),
            mcq("m8u08s1r07", "Exactly one pair of parallel sides: …", [("trapezium", True, ""), ("parallelogram", False, "")], "", "", obj="O1"),
            num("m8u08s1r08", "Order of rotation of a regular hexagon?", 6, "", "6.", obj="O1"),
        ],
        "prac": [
            grid("m8u08s1p01", "Always true?", ["yes", "no"], [("a rhombus is a kite", "yes"), ("a parallelogram has a line of symmetry", "no"), ("a square is a rhombus", "yes"), ("a trapezium is a parallelogram", "no")], "", "", obj="O1"),
            mcq("m8u08s1p02", "Diagonals bisect each other at 90° but are not equal: …", [("rhombus", True, ""), ("square", False, "")], "", "", obj="O1"),
            explain("m8u08s1p03", "Explain why every rectangle is a parallelogram.", [("two pairs of parallel sides", ["parallel"]), ("opposite sides equal", ["opposite|equal"])], 1, "A rectangle has two pairs of parallel, equal opposite sides – all the properties of a parallelogram.", "", obj="O1"),
            mcq("m8u08s1p04", "A quadrilateral has rotational symmetry of order 2 and no lines of symmetry: …", [("parallelogram", True, ""), ("rectangle", False, "")], "", "", obj="O1"),
            num("m8u08s1p05", "A regular polygon has 12 lines of symmetry. Order of rotation?", 12, "", "12.", obj="O1"),
            mcq("m8u08s1p06", "Which property does a kite NOT have?", [("two pairs of parallel sides", True, ""), ("perpendicular diagonals", False, "")], "", "", obj="O1"),
            mcq("m8u08s1p07", "Smallest family containing both rectangles and rhombuses:", [("parallelograms", True, ""), ("squares", False, "")], "", "", obj="O1"),
            num("m8u08s1p08", "An isosceles trapezium: lines of symmetry?", 1, "", "1.", obj="O1"),
        ],
        "adv": [
            explain("m8u08s1a01", "* Advanced. Is a square a kite? Explain.", [("yes", ["yes"]), ("two pairs of adjacent equal sides", ["adjacent|next to|two pairs"])], 2, "Yes: a kite has two pairs of equal adjacent sides, and a square has all four sides equal, so it satisfies this.", "", diff="H", obj="O1"),
            mcq("m8u08s1a02", "* Advanced. Which quadrilaterals have diagonals that bisect each other?", [("all parallelograms (incl. rectangles, rhombuses, squares)", True, ""), ("only squares", False, "")], "", "", diff="H", obj="O1"),
            num("m8u08s1a03", "* Advanced. A regular polygon first maps onto itself after a 24° turn. How many sides?", 15, "", "360 ÷ 24 = 15.", diff="H", obj="O1"),
        ],
        "more": [
            num("m8u08s1m01", "Lines of symmetry of a rhombus?", 2, "", "2.", obj="O1"),
            num("m8u08s1m02", "Order of rotation of a kite?", 1, "", "1.", obj="O1"),
            mcq("m8u08s1m03", "Every square is a …", [("rhombus", True, ""), ("trapezium only", False, "")], "", "", obj="O1"),
            num("m8u08s1m04", "Lines of symmetry of a regular decagon?", 10, "", "10.", obj="O1"),
            mcq("m8u08s1m05", "Equal diagonals, all angles 90°: …", [("rectangle", True, ""), ("rhombus", False, "")], "", "", obj="O1"),
            num("m8u08s1m06", "Order of rotation of a rectangle?", 2, "", "2.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 8.2 The circumference of a circle
# =====================================================================================================
NOTES[(8, "8.2")] = L(
    H("How far does a wheel go?",
      "A bicycle wheel has a diameter of **70 cm**. Each full turn, the bike moves forward one circumference.",
      "Roughly how far does the bike go in one turn – about 2 × 70, 3 × 70 or 4 × 70 cm? Try it before you read on.",
      fig=CI(d="70 cm")),
    R("Radius and diameter",
      "d = 2r.",
      qq=num("m8u08s2t01", "A circle has radius 4.5 cm. Diameter?", 9, "", "9 cm.")),
    I("Discovering π",
      "Measure the circumference C and diameter d of many round objects and work out C ÷ d:",
      table=[["Object", "C (cm)", "d (cm)", "C ÷ d"], ["can", "22.0", "7.0", "3.14"], ["plate", "78.5", "25.0", "3.14"], ["coin", "7.2", "2.3", "3.13"]],
      then=["The ratio is always about 3.14. This number is called **π (pi)**: π = 3.14159… (it never ends or repeats)."]),
    I("The formula",
      "**C = πd** or **C = 2πr**.",
      "Wheel: C = π × 70 = 219.9… ≈ **220 cm** (about 3 × 70, as estimated).",
      "Use the π button on your calculator; round the answer sensibly (e.g. 1 d.p.). Without a calculator, π ≈ 3.14 or 22/7."),
    Y("Circumference",
      num("m8u08s2t02", "Find the circumference of a circle with diameter 12 cm (1 d.p.).", 37.7, "C = πd.", "37.7 cm.", tol=0.05, errs=[(75.4, "Use the diameter, not 2 × diameter.")])),
    M("How do I find a circumference?",
      "Decide whether you have the radius or the diameter.",
      "Use C = πd, or C = 2πr.",
      "Use the π button; round sensibly with units.",
      "Estimate: C is just over 3 × d."),
    W("From the radius",
      "Find C when r = 8 cm.",
      [("C = 2πr = 2 × π × 8", ""), ("= 50.26… ≈ 50.3 cm", "")],
      "50.3 cm"),
    W("Finding the diameter",
      "A circular pond has circumference 31.4 m. Find its diameter.",
      [("C = πd → d = C ÷ π", ""), ("31.4 ÷ π = 9.99… ≈ 10 m", "")],
      "10 m"),
    W("A semicircle",
      "Find the perimeter of a semicircle with diameter 10 cm.",
      [("curved part = ½ × π × 10 = 15.7", ""), ("add the straight edge 10", ""), ("= 25.7 cm", "")],
      "25.7 cm"),
    W("Wheel turns",
      "How many full turns does a 70 cm wheel make in 1 km?",
      [("C ≈ 219.9 cm", ""), ("100 000 ÷ 219.9 = 454.7", ""), ("454 full turns", "")],
      "454"),
    Y("Radius",
      num("m8u08s2t03", "A circle has radius 3.5 m. Circumference (1 d.p.)?", 22, "2πr.", "22.0 m.", tol=0.05)),
    ER("Using the radius as diameter",
       "Find C for r = 6 cm.",
       ["C = πd = π × 6", "C = 18.8 cm"],
       0,
       "6 is the radius; d = 12. C = π × 12 = 37.7 cm (or 2πr).",
       [("C = 2πr = 2 × π × 6", ""), ("C = 37.7 cm", "")],
       "Find the first wrong line.", id="m8u08s2t04"),
    X("r or d?",
      "Read carefully: C = πd uses the diameter; C = 2πr uses the radius."),
    T("Real life",
      "Bike computers use the wheel's circumference to calculate speed and distance."),
    K("What to remember",
      "π = C ÷ d ≈ 3.14159…",
      "C = πd = 2πr.",
      "d = C ÷ π.",
      "Round sensibly; estimate with 3 × d."),
    stops=[
        (0, mcq("m8u08s2k01", "Before you go on: one turn of a 70 cm wheel is about …", [("3 × 70 = 210 cm", True, ""), ("2 × 70 = 140 cm", False, "")], "", "")),
        (4, num("m8u08s2k02", "C ÷ d for any circle ≈ ? (2 d.p.)", 3.14, "", "3.14.")),
        (9, num("m8u08s2k03", "C for d = 20 cm (1 d.p.)?", 62.8, "", "62.8.", tol=0.05)),
        (14, num("m8u08s2k04", "Quick check: C = 25.1 cm. Diameter (nearest cm)?", 8, "", "8.")),
    ],
    practice={
        "req": [
            num("m8u08s2r01", "C for d = 5 cm (1 d.p.)?", 15.7, "", "15.7.", tol=0.05, obj="O2"),
            num("m8u08s2r02", "C for r = 10 cm (1 d.p.)?", 62.8, "", "62.8.", tol=0.05, obj="O2"),
            num("m8u08s2r03", "C for d = 1.5 m (1 d.p.)?", 4.7, "", "4.7.", tol=0.05, obj="O2"),
            num("m8u08s2r04", "C for r = 2.5 cm (1 d.p.)?", 15.7, "", "15.7.", tol=0.05, obj="O2"),
            num("m8u08s2r05", "Estimate C for d = 30 cm using π ≈ 3.", 90, "", "90.", obj="O2"),
            num("m8u08s2r06", "C = 47.1 cm. d (nearest cm)?", 15, "", "15.", obj="O2"),
            mcq("m8u08s2r07", "Which formula is correct?", [("C = 2πr", True, ""), ("C = πr", False, "")], "", "", obj="O2"),
            num("m8u08s2r08", "C for d = 14 cm using π = 22/7?", 44, "", "44.", obj="O2"),
        ],
        "prac": [
            num("m8u08s2p01", "Perimeter of a semicircle, d = 8 cm (1 d.p.)?", 20.6, "4π + 8.", "20.6.", tol=0.05, obj="O2"),
            num("m8u08s2p02", "A circular track has radius 40 m. Length of one lap (nearest m)?", 251, "", "251.", obj="O2"),
            num("m8u08s2p03", "C = 100 cm. Radius (1 d.p.)?", 15.9, "", "15.9.", tol=0.05, obj="O2"),
            num("m8u08s2p04", "Perimeter of a quarter circle, r = 6 cm (1 d.p.)?", 21.4, "¼ × 2π × 6 + 12.", "21.4.", tol=0.05, obj="O2"),
            num("m8u08s2p05", "A wheel of diameter 60 cm turns 500 times. Distance (nearest m)?", 942, "", "942 m.", obj="O2"),
            explain("m8u08s2p06", "Explain why C = πd and C = 2πr are the same formula.", [("d = 2r", ["d ?= ?2r|diameter.*twice|2 radii"])], 1, "The diameter is twice the radius, d = 2r, so πd = π × 2r = 2πr.", "", obj="O2"),
            mcq("m8u08s2p07", "If the diameter doubles, the circumference …", [("doubles", True, ""), ("is 4 times bigger", False, "")], "", "", obj="O2"),
            num("m8u08s2p08", "A ribbon 1 m long is wrapped once around a can of diameter 7.5 cm. Length left (nearest cm)?", 76, "C ≈ 23.6.", "76 cm.", obj="O2"),
        ],
        "adv": [
            num("m8u08s2a01", "* Advanced. A circle has circumference 18π cm. Radius?", 9, "", "9.", diff="H", obj="O2"),
            num("m8u08s2a02", "* Advanced. Perimeter of a shape made from a 10 cm square with a semicircle on one side (1 d.p.)?", 45.7, "30 + 5π.", "45.7.", tol=0.05, diff="VH", obj="O2"),
            num("m8u08s2a03", "* Advanced. The Earth's equator is about 40 000 km. Estimate the Earth's diameter (nearest 100 km).", 12700, "", "≈ 12 700 km.", tol=60, diff="H", obj="O2"),
        ],
        "more": [
            num("m8u08s2m01", "C for d = 10 (1 d.p.)?", 31.4, "", "31.4.", tol=0.05, obj="O2"),
            num("m8u08s2m02", "C for r = 1 (1 d.p.)?", 6.3, "", "6.3.", tol=0.05, obj="O2"),
            num("m8u08s2m03", "C for d = 3 (1 d.p.)?", 9.4, "", "9.4.", tol=0.05, obj="O2"),
            num("m8u08s2m04", "C for r = 7 (1 d.p.)?", 44, "", "44.0.", tol=0.05, obj="O2"),
            num("m8u08s2m05", "C = 31.4. d (nearest)?", 10, "", "10.", obj="O2"),
            num("m8u08s2m06", "C for d = 50 cm (nearest cm)?", 157, "", "157.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 8.3 3D shapes
# =====================================================================================================
NOTES[(8, "8.3")] = L(
    H("Building from blocks",
      "An architect builds a model from cubes and draws it from the **front**, the **side** and **above** (the plan).",
      "Why do architects need all three views? Could two different buildings have the same front view? Think about it before you read on.",
      fig=SOLID("cuboid", a="4", b="2", c="3")),
    R("Faces, edges, vertices",
      "A triangular prism has 5 faces, 9 edges, 6 vertices.",
      qq=num("m8u08s3t01", "How many edges does a square-based pyramid have?", 8, "", "8.")),
    I("Euler's rule",
      "For any solid with flat faces and no holes: **F + V − E = 2**.",
      table=[["Solid", "F", "V", "E", "F + V − E"], ["cube", "6", "8", "12", "2"], ["triangular prism", "5", "6", "9", "2"], ["square-based pyramid", "5", "5", "8", "2"], ["hexagonal prism", "8", "12", "18", "2"]],
      then=["Use it to check counts or find a missing number."]),
    I("Plans and elevations",
      "The **plan** is the view from directly above; the **front elevation** from the front; the **side elevation** from the side. Draw them to scale on squared paper; show edges you can see as solid lines.",
      "Yes – different solids can share one view (a cylinder and a cuboid can both look like a rectangle from the front), which is why we need all three."),
    Y("Euler",
      num("m8u08s3t02", "A solid has 10 faces and 16 vertices. How many edges?", 24, "F + V − E = 2.", "24.")),
    M("How do I describe a 3D shape?",
      "Name it from its cross-section (prism) or base (pyramid).",
      "Count F, V, E systematically; check with F + V − E = 2.",
      "Draw plan, front and side elevations to scale.",
      "Use the views together to identify a solid."),
    W("Using Euler's rule",
      "A pyramid has 7 vertices. How many faces and edges?",
      [("base has 6 corners (+ apex)", "hexagonal pyramid"), ("F = 7 (base + 6 triangles)", ""), ("E = 12", "6 + 6"), ("check: 7 + 7 − 12 = 2 ✓", "")],
      "7 faces, 12 edges"),
    W("Elevations of an L-shape",
      "An L-shaped solid: 3 cubes in a row with 1 cube on top of the left cube. Describe its views.",
      [("front: an L of 4 squares", ""), ("side: 2 squares stacked", ""), ("plan: 3 squares in a row", "")],
      "front L, side column of 2, plan row of 3"),
    W("From views to solid",
      "Plan: circle. Front and side: triangle. What solid?",
      [("round from above, pointed from the sides", "")],
      "cone"),
    W("Scale drawing",
      "Draw the plan of a cuboid 6 m × 4 m × 3 m at a scale of 1 cm : 1 m.",
      [("plan shows length and width", ""), ("a 6 cm × 4 cm rectangle", "")],
      "6 cm by 4 cm rectangle"),
    Y("Views",
      mcq("m8u08s3t03", "Plan: square. Front: triangle. Side: triangle. Solid?", [("square-based pyramid", True, ""), ("cone", False, ""), ("triangular prism", False, "")], "", "")),
    ER("Euler's rule misused",
       "A shape has 6 faces and 12 edges. How many vertices?",
       ["F + V + E = 2", "V = 2 − 6 − 12 = −16"],
       0,
       "The rule is F + V − E = 2. So 6 + V − 12 = 2, V = 8 (a cuboid).",
       [("F + V − E = 2", ""), ("6 + V − 12 = 2 → V = 8", "")],
       "Find the first wrong line.", id="m8u08s3t04"),
    X("Signs in Euler's rule",
      "Faces plus vertices MINUS edges equals 2."),
    T("Real life",
      "Architects, engineers and furniture designers all draw plans and elevations."),
    K("What to remember",
      "F + V − E = 2 for solids with flat faces.",
      "Plan = view from above; elevations = front and side.",
      "Draw views to scale.",
      "Use several views to identify a solid."),
    stops=[
        (0, mcq("m8u08s3k01", "Before you go on: could two different solids have the same front view?", [("Yes", True, ""), ("No", False, "")], "", "")),
        (4, num("m8u08s3k02", "F + V − E for a cube?", 2, "", "2.")),
        (9, mcq("m8u08s3k03", "The plan of a cylinder standing up is …", [("a circle", True, ""), ("a rectangle", False, "")], "", "")),
        (14, num("m8u08s3k04", "Quick check: a prism has 15 edges. How many vertices?", 10, "Pentagonal prism.", "10.")),
    ],
    practice={
        "req": [
            num("m8u08s3r01", "Faces of a pentagonal prism?", 7, "", "7.", obj="O3"),
            num("m8u08s3r02", "Vertices of a pentagonal prism?", 10, "", "10.", obj="O3"),
            num("m8u08s3r03", "Edges of a pentagonal prism?", 15, "", "15.", obj="O3"),
            num("m8u08s3r04", "F = 5, V = 5. E?", 8, "", "8.", obj="O3"),
            mcq("m8u08s3r05", "The view from above is the …", [("plan", True, ""), ("front elevation", False, "")], "", "", obj="O3"),
            mcq("m8u08s3r06", "Plan circle, front rectangle: …", [("cylinder", True, ""), ("cone", False, "")], "", "", obj="O3"),
            num("m8u08s3r07", "Faces of a tetrahedron?", 4, "", "4.", obj="O3"),
            mcq("m8u08s3r08", "Front view of a sphere?", [("circle", True, ""), ("square", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m8u08s3p01", "A solid has 12 faces and 30 edges. Vertices?", 20, "", "20.", obj="O3"),
            num("m8u08s3p02", "An octagonal pyramid: edges?", 16, "", "16.", obj="O3"),
            mcq("m8u08s3p03", "Plan rectangle, front rectangle, side triangle: …", [("triangular prism (lying down)", True, ""), ("square pyramid", False, "")], "", "", obj="O3"),
            num("m8u08s3p04", "A plan at 1 : 50 shows a room 8 cm × 6 cm. Real floor area (m²)?", 12, "4 m × 3 m.", "12.", obj="O3"),
            explain("m8u08s3p05", "Why does a cylinder not fit Euler's rule?", [("curved faces / not flat", ["curved|flat|edges"])], 1, "It has curved faces and curved edges, so it isn't a polyhedron with flat faces.", "", obj="O3"),
            num("m8u08s3p06", "A prism has 24 vertices. Faces?", 14, "12-sided cross-section.", "14.", obj="O3"),
            mcq("m8u08s3p07", "Which net folds into a square-based pyramid?", [("a square with 4 triangles on its sides", True, ""), ("2 triangles and 3 rectangles", False, "")], "", "", obj="O3"),
            num("m8u08s3p08", "Cubes stacked in a 2 × 2 × 3 cuboid. How many squares in the plan?", 4, "", "4.", obj="O3"),
        ],
        "adv": [
            num("m8u08s3a01", "* Advanced. A polyhedron has twice as many edges as faces and 8 vertices. How many faces?", 6, "F + 8 − 2F = 2.", "6.", diff="H", obj="O3"),
            explain("m8u08s3a02", "* Advanced. Show that Euler's rule works for an n-sided prism.", [("F = n + 2", ["n ?\\+ ?2"]), ("V = 2n, E = 3n", ["2n|3n"])], 2, "F = n + 2, V = 2n, E = 3n: (n + 2) + 2n − 3n = 2.", "", diff="VH", obj="O3"),
            num("m8u08s3a03", "* Advanced. How many cubes, at least, make a solid with front view an L of 3 squares and plan a 2 × 2 square?", 5, "", "5.", diff="VH", obj="O3"),
        ],
        "more": [
            num("m8u08s3m01", "Faces of a cube?", 6, "", "6.", obj="O3"),
            num("m8u08s3m02", "F = 6, V = 8, E?", 12, "", "12.", obj="O3"),
            mcq("m8u08s3m03", "Side view = …", [("side elevation", True, ""), ("plan", False, "")], "", "", obj="O3"),
            num("m8u08s3m04", "Vertices of a triangular prism?", 6, "", "6.", obj="O3"),
            mcq("m8u08s3m05", "Plan circle, front triangle: …", [("cone", True, ""), ("cylinder", False, "")], "", "", obj="O3"),
            num("m8u08s3m06", "Edges of a hexagonal pyramid?", 12, "", "12.", obj="O3"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): the named quadrilateral or regular polygon (no symmetry lines drawn); the circle, semicircle or
# quarter circle with its given radius or diameter; the named solid. Classification questions whose answer is a name stay plain.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, reg_pts
_Q = {"rectangle": [[0, 0], [6, 0], [6, 3.5], [0, 3.5]], "kite": [[0, 0], [2, 1.8], [0, 5], [-2, 1.8]], "square": [[0, 0], [4, 0], [4, 4], [0, 4]],
      "rhombus": [[0, 0], [4, 0], [6, 3], [2, 3]], "isosceles trapezium": [[0, 0], [7, 0], [5.5, 3], [1.5, 3]], "parallelogram": [[0, 0], [5, 0], [6.5, 3], [1.5, 3]]}
_REG = {"pentagon": 5, "hexagon": 6, "octagon": 8, "decagon": 10}
_SOL = {"pentagonal prism": ("prism", 5), "tetrahedron": ("pyramid", 3), "octagonal pyramid": ("pyramid", 8), "hexagonal pyramid": ("pyramid", 6), "triangular prism": ("prism", 3),
        "cube": ("prism", 4), "sphere": ("sphere", 0), "cylinder": ("cylinder", 0)}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.search(r"(?:Lines of symmetry|Order of rotation) of (?:a |an )?(rectangle|kite|square|rhombus)\?", p) or _re.search(r"An (isosceles trapezium): lines", p)
    if m: return {"kind": "shape", "pts": _Q[m[1]]}
    m = _re.search(r"(?:Lines of symmetry|Order of rotation) of a regular (pentagon|hexagon|octagon|decagon)\?", p)
    if m: return {"kind": "shape", "pts": reg_pts(_REG[m[1]])}
    m = _re.match(r"^C for ([dr]) = ([\d.]+)( ?c?m)?", p) or _re.match(r"^Estimate C for (d) = ([\d.]+)( cm)?", p)
    if m: return {"kind": "circle", m[1]: f"{m[2]}{m[3] or ''}"}
    m = _re.match(r"^C = ([\d.]+)( cm)?\. (?:d|Radius)", p)
    if m: return {"kind": "circle", ("d" if p.split(". ")[1].startswith("d") else "r"): "?", "label": f"C = {m[1]}{m[2] or ''}"}
    m = _re.search(r"Perimeter of a (semicircle|quarter circle), ([dr]) = (\d+) cm", p)
    if m: return {"kind": "circle", "part": "semi" if m[1][0] == "s" else "quarter", m[2]: f"{m[3]} cm"}
    m = _re.search(r"(?:Faces|Vertices|Edges) of a (pentagonal prism|tetrahedron|triangular prism|cube|hexagonal pyramid)\?|An (octagonal pyramid): edges|Front view of a (sphere)", p)
    if m:
        k = next(x for x in m.groups() if x); sh, n = _SOL[k]
        return {"kind": "solid3", "shape": sh, "n": n} if n else {"kind": "solid3", "shape": sh}
    return None


add_figs(NOTES, {
    "m8u08s2p02": {"kind": "circle", "r": "40 m"}, "m8u08s2p05": {"kind": "circle", "d": "60 cm"}, "m8u08s2p08": {"kind": "circle", "d": "7.5 cm"},
    "m8u08s2a01": {"kind": "circle", "r": "?", "label": "C = 18π cm"}, "m8u08s2a03": {"kind": "circle", "d": "?", "label": "C ≈ 40 000 km"},
    "m8u08s2a02": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["10 cm", "10 cm", "", "10 cm"], "right": [0, 1, 2, 3], "note": "a semicircle on the top side"},
    "m8u08s2p06": {"kind": "circle", "r": "r"}, "m8u08s2p07": {"kind": "circle", "d": "d"},
    "m8u08s3p04": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 6], [0, 6]], "s": ["8 cm", "6 cm", "", ""], "right": [0, 1, 2, 3], "note": "plan at 1 : 50"},
    "m8u08s3p05": {"kind": "solid3", "shape": "cylinder"}, "m8u08s3p08": {"kind": "solid", "solid": "cuboid", "labels": {"a": "2", "b": "2", "c": "3"}},
    "m8u08s3a02": {"kind": "solid3", "shape": "prism", "n": 6},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"circumference of a circle with a (diameter|radius) of ([\d.]+) (cm|m)", p) or _re.search(r"wheel has (diameter) (\d+) (cm)", p) or _re.search(r"circle with (radius) (\d+) (cm)", p)
    if m: return {"kind": "circle", m[1][0]: f"{m[2]} {m[3]}"}
    m = _re.search(r"circular flower bed has a circumference of ([\d.]+) m", p)
    if m: return {"kind": "circle", "d": "?", "label": f"C = {m[1]} m"}
    m = _re.search(r"semicircle with a diameter of (\d+) m", p)
    if m: return {"kind": "circle", "part": "semi", "d": f"{m[1]} m"}
    m = _re.search(r"symmetry does a (isosceles trapezium|rectangle|square|kite|rhombus) have|symmetry of a (equilateral triangle|square)|why a (rectangle) has only", p)
    if m:
        k = next(x for x in m.groups() if x)
        return {"kind": "shape", "pts": reg_pts(3)} if k == "equilateral triangle" else {"kind": "shape", "pts": _Q[k]}
    m = _re.search(r"regular (decagon|nonagon|hexagon) has (?:sides of|a perimeter of) (\d+) cm|symmetry of a regular (hexagon) is|about a regular (hexagon)", p)
    if m:
        k = next(x for x in m.groups() if x and not x.isdigit()); n = {"decagon": 10, "nonagon": 9, "hexagon": 6}[k]
        f = {"kind": "shape", "pts": reg_pts(n)}
        if "sides of" in p: f["s"] = [f"{m[2]} cm"] + [""] * (n - 1)
        if "perimeter of" in p: f["note"] = f"perimeter {m[2]} cm"
        return f
    m = _re.search(r"pyramid has a base with (\d+) sides", p)
    if m: return {"kind": "solid3", "shape": "pyramid", "n": int(m[1])}
    m = _re.search(r"prism has a cross-section with (\d+) sides", p)
    if m: return {"kind": "solid3", "shape": "prism", "n": int(m[1])}
    m = _re.search(r"running track has two straight sections of (\d+) m and two semicircular ends\. The track is (\d+) m wide", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 3], [0, 3]], "s": [f"{m[1]} m", f"{m[2]} m", "", ""], "note": "a semicircle on each end"}
    m = _re.search(r"rhombus has one angle of (\d+)°", p)
    if m: return {"kind": "shape", "pts": _Q["rhombus"], "ang": [f"{m[1]}°", "", "", ""]}
    m = _re.search(r"Explain why a cube and a cuboid", p)
    if m: return {"kind": "row", "items": [{"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}}, {"kind": "solid3", "shape": "prism", "n": 4}]}
    return None


test_pic = _tpic
