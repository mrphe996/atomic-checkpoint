# -*- coding: utf-8 -*-
"""Stage 7 · Unit 8 Shapes and symmetry – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
CELLS = lambda cells, cols, rows, **k: dict({"kind": "cells", "cells": cells, "cols": cols, "rows": rows, "grid": True}, **k)
SOLID = lambda s, **k: dict({"kind": "solid", "solid": s}, **k)

# =====================================================================================================
# 8.1 Identifying the symmetry of 2D shapes
# =====================================================================================================
NOTES[(8, "8.1")] = L(
    H("Road signs and logos",
      "Many road signs and company logos are **symmetrical**. A 'give way' triangle looks the same if you flip it over a vertical line, and a car wheel cover looks the same after you turn it a little.",
      "Look at a regular hexagon (like a honeycomb cell). How many ways can you fold it so the halves match? How many times does it look the same in one full turn? Try it before you read on.",
      fig=SH([[2, 0], [4, 0], [5, 1.732], [4, 3.464], [2, 3.464], [1, 1.732]])),
    R("Reflection",
      "A mirror line makes each point's image the same distance on the other side.",
      qq=mcq("m7u08s1t01", "Which capital letter has a vertical line of symmetry?", [("A", True, "Fold down the middle: the halves match."), ("F", False, ""), ("R", False, ""), ("S", False, "S has rotational symmetry but no line.")],
             "Imagine folding it down the middle.", "A.")),
    I("Line symmetry",
      "A shape has **line symmetry** (reflective symmetry) if a line divides it into two halves that are mirror images. When folded along the line, the halves match exactly. We draw lines of symmetry as dashed lines.",
      fig=CELLS([[0, 0], [1, 0], [2, 0], [1, 1], [1, 2]], 3, 3, mirror={"x": 1.5}),
      then=["This T-shape has **one** line of symmetry (vertical). A rectangle has 2; a square has 4; a regular hexagon has **6**."]),
    I("Rotational symmetry",
      "A shape has **rotational symmetry** if it looks exactly the same more than once during a full turn (360°) about its centre. The **order** of rotational symmetry is the number of times it looks the same in one full turn.",
      table=[["Shape", "Lines of symmetry", "Order of rotational symmetry"], ["rectangle", "2", "2"], ["square", "4", "4"], ["equilateral triangle", "3", "3"], ["parallelogram", "0", "2"], ["regular hexagon", "6", "6"], ["isosceles triangle", "1", "1 (no rotational symmetry)"]],
      then=["Every shape looks the same after a full turn, so order 1 means **no** rotational symmetry.",
            "A regular polygon with n sides has n lines of symmetry and rotational symmetry of order n."]),
    Y("Order of rotation",
      num("m7u08s1t02", "What is the order of rotational symmetry of a regular pentagon?", 5, "How many times does it fit onto itself in a full turn?", "5.", errs=[(1, "It looks the same 5 times in a full turn.")])),
    M("How do I find the symmetry of a shape?",
      "Lines: imagine folding (or use tracing paper); test vertical, horizontal and diagonal lines.",
      "Rotation: trace the shape, turn the tracing about the centre and count how many times it fits in one full turn.",
      "Record: number of lines, and the order (1 = no rotational symmetry).",
      "Check with the rule for regular polygons."),
    W("A parallelogram",
      "Describe the symmetry of a parallelogram (not a rectangle or rhombus).",
      [("Folding along any line never matches the halves", "the slanted sides don't line up"), ("A half turn (180°) fits it onto itself", "rotation"), ("0 lines; order 2", "")],
      "0 lines of symmetry, rotational symmetry of order 2",
      fig=SH([[0, 0], [5, 0], [6.5, 3], [1.5, 3]])),
    W("A kite",
      "Describe the symmetry of a kite.",
      [("one line through the two vertices where equal sides meet", ""), ("no other turn fits it onto itself", "")],
      "1 line of symmetry, order 1 (no rotational symmetry)",
      fig=SH([[3, 0], [5, 4.2], [3, 5.6], [1, 4.2]])),
    W("Completing a pattern",
      "Shade the fewest extra squares so that the pattern has 2 lines of symmetry (one vertical, one horizontal).",
      [("Reflect each shaded square in the vertical line", ""), ("then reflect everything in the horizontal line", ""), ("count the new squares", "")],
      "The pattern becomes the same in each quarter",
      fig=CELLS([[0, 0], [1, 1]], 4, 4, mirror={"x": 2, "y": 2})),
    W("Letters",
      "Which of these letters have rotational symmetry of order 2: H, N, S, T, Z?",
      [("H: looks the same after a half turn ✓", ""), ("N, S, Z: yes after a half turn ✓", ""), ("T: upside down after a half turn ✗", "")],
      "H, N, S, Z"),
    Y("Lines of symmetry",
      num("m7u08s1t03", "How many lines of symmetry does a rhombus (not a square) have?", 2, "Try the two diagonals.", "2 – its diagonals.", errs=[(4, "Only a square has 4."), (0, "Fold along a diagonal.")])),
    ER("Diagonal of a rectangle",
       "How many lines of symmetry does a rectangle (not a square) have?",
       ["vertical line ✓, horizontal line ✓", "both diagonals ✓", "So 4 lines"],
       1,
       "Folding a rectangle along a diagonal does NOT match the halves – try it with paper. Only a square has diagonal lines of symmetry.",
       [("So 2 lines", "")],
       "Find the first wrong line.", id="m7u08s1t04"),
    X("Diagonals are not always lines of symmetry",
      "The diagonals of a rectangle and a parallelogram are not lines of symmetry."),
    T("Real life",
      "Designers use rotational symmetry for wheels, fans and logos so they look balanced when turning."),
    K("What to remember",
      "Line symmetry: the shape folds onto itself along the line.",
      "Rotational symmetry order = number of times it looks the same in a full turn.",
      "Order 1 means no rotational symmetry.",
      "A regular n-sided polygon has n lines and order n."),
    stops=[
        (0, num("m7u08s1k01", "Before you go on: how many lines of symmetry does a regular hexagon have?", 6, "Through opposite corners and through midpoints of opposite sides.", "6.", errs=[(3, "Count lines through opposite sides too."), (2, "")])),
        (4, num("m7u08s1k02", "How many lines of symmetry does an equilateral triangle have?", 3, "", "3.")),
        (9, num("m7u08s1k03", "Order of rotational symmetry of a rectangle?", 2, "", "2.")),
        (14, mcq("m7u08s1k04", "Quick check: which shape has rotational symmetry but no lines of symmetry?", [("parallelogram", True, ""), ("isosceles triangle", False, ""), ("square", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u08s1r01", "Lines of symmetry of a square?", 4, "", "4.", obj="O1"),
            num("m7u08s1r02", "Order of rotational symmetry of a square?", 4, "", "4.", obj="O1"),
            num("m7u08s1r03", "Lines of symmetry of an isosceles triangle?", 1, "", "1.", obj="O1"),
            num("m7u08s1r04", "Order of rotational symmetry of an isosceles triangle?", 1, "", "1.", obj="O1"),
            num("m7u08s1r05", "Lines of symmetry of a regular octagon?", 8, "", "8.", obj="O1"),
            num("m7u08s1r06", "Lines of symmetry of a parallelogram (not a rectangle)?", 0, "", "0.", obj="O1"),
            mcq("m7u08s1r07", "Which letter has rotational symmetry of order 2?", [("Z", True, ""), ("E", False, ""), ("V", False, "")], "", "", obj="O1"),
            num("m7u08s1r08", "Order of rotational symmetry of a regular decagon (10 sides)?", 10, "", "10.", obj="O1"),
        ],
        "prac": [
            grid("m7u08s1p01", "Lines of symmetry", ["0", "1", "2", "4"], [("kite", "1"), ("rhombus", "2"), ("square", "4"), ("parallelogram", "0"), ("rectangle", "2")], "", "", obj="O1"),
            mcq("m7u08s1p02", "Which shape has 1 line of symmetry and order 1?", [("isosceles trapezium", True, ""), ("rectangle", False, ""), ("equilateral triangle", False, "")], "", "", obj="O1"),
            num("m7u08s1p03", "A shape has rotational symmetry of order 3. Through what angle must it turn to first look the same?", 120, "360 ÷ 3.", "120°.", obj="O1"),
            mcq("m7u08s1p04", "Which word has a horizontal line of symmetry?", [("BOX", True, ""), ("MAP", False, ""), ("TOY", False, "")], "", "B, O and X all have one.", obj="O1"),
            explain("m7u08s1p05", "Explain why a circle has infinitely many lines of symmetry.", [("any line through the centre", ["centre|diameter"]), ("infinitely many such lines", ["infinit|any|every|unlimited"])], 2, "Every diameter (any line through the centre) folds the circle onto itself, and there are infinitely many diameters.", "", obj="O1"),
            num("m7u08s1p06", "A regular polygon has 9 lines of symmetry. How many sides does it have?", 9, "", "9.", obj="O1"),
            mcq("m7u08s1p07", "A star with 5 points (regular) has …", [("5 lines, order 5", True, ""), ("10 lines, order 5", False, ""), ("5 lines, order 1", False, "")], "", "", obj="O1"),
            mcq("m7u08s1p08", "Which statement is true?", [("Every shape with 2 lines of symmetry has rotational symmetry of order at least 2", True, ""), ("Every shape with rotational symmetry has a line of symmetry", False, "A parallelogram has none.")], "", "", diff="H", obj="O1"),
        ],
        "adv": [
            num("m7u08s1a01", "* Advanced. A shape first looks the same after turning 45°. What is its order of rotational symmetry?", 8, "360 ÷ 45.", "8.", diff="H", obj="O1"),
            explain("m7u08s1a02", "* Advanced. Can a shape have exactly 2 lines of symmetry and rotational symmetry of order 4? Explain.", [("no", ["\\bno\\b|cannot|can.?t"]), ("order 4 → 4 lines if it has any / lines come with matching rotation", ["4 lines|four|rotate.*line|line.*rotat"])], 1,
                    "No. If a shape has a line of symmetry and order 4 rotation, turning that line by 90° gives more lines, so it would have 4 lines.", "", diff="VH", obj="O1"),
            num("m7u08s1a03", "* Advanced. How many lines of symmetry does the letter X (with equal arms at right angles) have?", 4, "", "4.", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u08s1m01", "Lines of symmetry of a rectangle?", 2, "", "2.", obj="O1"),
            num("m7u08s1m02", "Order of rotation of an equilateral triangle?", 3, "", "3.", obj="O1"),
            num("m7u08s1m03", "Lines of symmetry of a kite?", 1, "", "1.", obj="O1"),
            num("m7u08s1m04", "Order of rotation of a parallelogram?", 2, "", "2.", obj="O1"),
            num("m7u08s1m05", "Lines of symmetry of a regular hexagon?", 6, "", "6.", obj="O1"),
            mcq("m7u08s1m06", "Order 1 means …", [("no rotational symmetry", True, ""), ("one line of symmetry", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 8.2 Circles and polygons
# =====================================================================================================
NOTES[(8, "8.2")] = L(
    H("Bicycle wheel",
      "A bicycle wheel has a hub in the middle, spokes going out to the rim, and the tyre touches the road at just one point.",
      "Which parts of the wheel match the words centre, radius and circumference? What is special about the road? Think about it before you read on.",
      fig={"kind": "circle", "r": "radius"}),
    R("Parts of a circle",
      "The **radius** goes from the centre to the edge; the **diameter** goes right across through the centre, so diameter = 2 × radius.",
      qq=num("m7u08s2t01", "A circle has a radius of 7.5 cm. What is its diameter (cm)?", 15, "", "15 cm.", errs=[(3.75, "Diameter = 2 × radius.")])),
    I("More parts of a circle",
      table=[["Part", "Meaning"], ["centre", "the middle point"], ["radius", "centre to circumference"], ["diameter", "a chord through the centre (2 radii)"], ["circumference", "the distance all the way round"], ["chord", "a straight line joining two points on the circumference"], ["tangent", "a straight line that touches the circle at exactly one point"]],
      then=["The road is a **tangent** to the wheel. A spoke is like a **radius**. The diameter is the longest possible chord."]),
    I("Polygons",
      "A **polygon** is a closed 2D shape made of straight sides. A **regular** polygon has all sides equal **and** all angles equal; otherwise it is **irregular**.",
      table=[["Sides", "Name"], ["3", "triangle"], ["4", "quadrilateral"], ["5", "pentagon"], ["6", "hexagon"], ["7", "heptagon"], ["8", "octagon"], ["9", "nonagon"], ["10", "decagon"]],
      then=["Triangles: **equilateral** (3 equal sides), **isosceles** (2 equal sides), **scalene** (no equal sides), and **right-angled**.",
            "A rhombus has equal sides but not equal angles – so it is not regular. A rectangle has equal angles but not equal sides – not regular either."]),
    Y("Name it",
      mcq("m7u08s2t02", "A line touching a circle at one point only is a …", [("tangent", True, ""), ("chord", False, "A chord meets it at two points."), ("radius", False, "")], "", "Tangent.")),
    M("How do I describe a shape?",
      "Count the sides to name the polygon.",
      "Check whether all sides AND all angles are equal (regular).",
      "For triangles, compare sides (equilateral, isosceles, scalene) and look for a right angle.",
      "Use the correct word for each part of a circle."),
    W("Regular or not?",
      "Is a square regular? Is a rhombus regular?",
      [("square: 4 equal sides and 4 equal angles (90°)", "regular"), ("rhombus: 4 equal sides but angles not all equal", "irregular")],
      "square regular, rhombus not"),
    W("Chords and diameter",
      "In a circle of radius 6 cm, a chord is 9 cm long. Could a chord be 13 cm long?",
      [("longest chord = diameter = 12 cm", ""), ("13 > 12", "")],
      "No – no chord can be longer than 12 cm"),
    W("Sketching a regular hexagon",
      "How can you sketch a regular hexagon using a circle?",
      [("draw a circle", ""), ("keep the compasses at the radius; step around the circumference marking 6 points", "the side of a regular hexagon equals the radius"), ("join neighbouring points", "")],
      "6 equal sides inside the circle"),
    W("Classifying triangles",
      "A triangle has sides 5 cm, 5 cm and 8 cm. Name it. Another has angles 90°, 35°, 55°. Name it.",
      [("two equal sides → isosceles", ""), ("one right angle, sides all different → right-angled scalene", "")],
      "isosceles; right-angled scalene"),
    Y("Regular polygon",
      num("m7u08s2t03", "A regular octagon has a perimeter of 56 cm. How long is each side (cm)?", 7, "8 equal sides.", "7 cm.", errs=[(14, "An octagon has 8 sides."), (9.33, "Octagon: 8 sides, not 6.")])),
    ER("Equal sides means regular?",
       "Is a rhombus with sides 4 cm a regular polygon?",
       ["All four sides are 4 cm", "So it is regular"],
       1,
       "Regular needs equal sides AND equal angles. A rhombus's angles are not all equal (unless it is a square).",
       [("Its angles are not all equal, so it is irregular", "")],
       "Find the first wrong line.", id="m7u08s2t04"),
    X("Chord vs tangent",
      "A chord meets the circle twice (it goes inside); a tangent touches it once (it stays outside)."),
    T("Name roots",
      "pent = 5, hex = 6, hept = 7, oct = 8, non = 9, dec = 10. An octopus has 8 arms."),
    K("What to remember",
      "Circle parts: centre, radius, diameter (= 2r), circumference, chord, tangent.",
      "Polygons are named by their number of sides.",
      "Regular = all sides equal and all angles equal.",
      "Triangles: equilateral, isosceles, scalene, right-angled."),
    stops=[
        (0, mcq("m7u08s2k01", "Before you go on: a spoke from the hub to the rim is most like a …", [("radius", True, ""), ("diameter", False, "It doesn't go all the way across."), ("chord", False, "")], "", "Radius.")),
        (4, mcq("m7u08s2k02", "The longest chord of a circle is the …", [("diameter", True, ""), ("radius", False, ""), ("tangent", False, "")], "", "")),
        (9, short("m7u08s2k03", "Name a polygon with 7 sides.", ["heptagon", "septagon"], "", "7 sides: a heptagon.")),
        (14, mcq("m7u08s2k04", "Quick check: a regular quadrilateral is a …", [("square", True, ""), ("rhombus", False, ""), ("rectangle", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u08s2r01", "Diameter 18 cm. Radius (cm)?", 9, "", "9 cm.", obj="O2"),
            mcq("m7u08s2r02", "A line joining two points on the circumference is a …", [("chord", True, ""), ("tangent", False, ""), ("radius", False, "")], "", "", obj="O2"),
            short("m7u08s2r03", "Name a polygon with 8 sides.", ["octagon"], "", "Octagon.", obj="O2"),
            short("m7u08s2r04", "Name a polygon with 5 sides.", ["pentagon"], "", "Pentagon.", obj="O2"),
            mcq("m7u08s2r05", "A triangle with no equal sides is …", [("scalene", True, ""), ("isosceles", False, ""), ("equilateral", False, "")], "", "", obj="O2"),
            mcq("m7u08s2r06", "Which is a regular polygon?", [("equilateral triangle", True, ""), ("rectangle", False, ""), ("kite", False, "")], "", "", obj="O2"),
            num("m7u08s2r07", "A regular pentagon has sides of 4.2 cm. Perimeter (cm)?", 21, "", "21 cm.", obj="O2"),
            mcq("m7u08s2r08", "The distance around a circle is the …", [("circumference", True, ""), ("diameter", False, ""), ("area", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m7u08s2p01", "A regular polygon has a perimeter of 45 cm and sides of 5 cm. How many sides?", 9, "", "9 (a nonagon).", obj="O2"),
            mcq("m7u08s2p02", "How many points does a tangent share with the circle?", [("1", True, ""), ("2", False, ""), ("0", False, "")], "", "", obj="O2"),
            grid("m7u08s2p03", "Regular or irregular?", ["regular", "irregular"], [("square", "regular"), ("rhombus", "irregular"), ("rectangle", "irregular"), ("equilateral triangle", "regular")], "", "", obj="O2"),
            mcq("m7u08s2p04", "A triangle has angles 70°, 70°, 40°. It is …", [("isosceles", True, "Two equal angles → two equal sides."), ("scalene", False, ""), ("equilateral", False, "")], "", "", obj="O2"),
            num("m7u08s2p05", "Two circles touch; each has radius 3 cm. Distance between the centres (cm)?", 6, "", "6 cm.", obj="O2"),
            explain("m7u08s2p06", "Explain the difference between a chord and a diameter.", [("diameter passes through the centre", ["centre|middle"]), ("diameter is the longest chord / a chord may not", ["longest|any|not through|doesn.?t"])], 2, "A diameter is a chord that passes through the centre; it is the longest chord. Other chords don't pass through the centre.", "", obj="O2"),
            num("m7u08s2p07", "A circle's diameter is 3 times a 4 cm chord. Radius (cm)?", 6, "", "Diameter 12 → radius 6.", obj="O2"),
            mcq("m7u08s2p08", "Every square is a rhombus. True?", [("Yes", True, "4 equal sides."), ("No", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m7u08s2a01", "* Advanced. A regular hexagon is drawn inside a circle of radius 5 cm (corners on the circle). What is the hexagon's perimeter (cm)?", 30, "The side equals the radius.", "6 × 5 = 30 cm.", diff="H", obj="O2"),
            explain("m7u08s2a02", "* Advanced. Is it possible to draw an irregular polygon with all angles equal? Give an example.", [("yes", ["yes"]), ("rectangle", ["rectangle|oblong"])], 2, "Yes: a rectangle (not a square) has all angles 90° but sides not all equal.", "", diff="H", obj="O2"),
            mcq("m7u08s2a03", "* Advanced. A radius meets a tangent at the point of contact at …", [("90°", True, ""), ("45°", False, ""), ("180°", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u08s2m01", "Radius 4.5 cm. Diameter (cm)?", 9, "", "9 cm.", obj="O2"),
            short("m7u08s2m02", "A polygon with 10 sides?", ["decagon"], "", "Decagon.", obj="O2"),
            short("m7u08s2m03", "A polygon with 6 sides?", ["hexagon"], "", "Hexagon.", obj="O2"),
            mcq("m7u08s2m04", "Two equal sides: …", [("isosceles", True, ""), ("scalene", False, "")], "", "", obj="O2"),
            num("m7u08s2m05", "Regular hexagon, side 3 cm. Perimeter (cm)?", 18, "", "18.", obj="O2"),
            mcq("m7u08s2m06", "Line touching a circle once: …", [("tangent", True, ""), ("chord", False, "")], "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 8.3 Recognising congruent shapes
# =====================================================================================================
NOTES[(8, "8.3")] = L(
    H("Floor tiles",
      "A builder needs a replacement for one broken floor tile. The new tile must fit exactly – same shape **and** same size – even if it has to be turned or flipped.",
      "If two tiles are the same shape but one is bigger, will it fit? Think about it before you read on."),
    R("Naming angles",
      "Angle ABC means the angle at B, between BA and BC.",
      qq=mcq("m7u08s3t01", "In triangle PQR, angle PQR is the angle at …", [("Q", True, "The middle letter is the vertex."), ("P", False, ""), ("R", False, "")], "", "Q.")),
    I("Congruent shapes",
      "Two shapes are **congruent** if they are exactly the same shape **and** size. One fits exactly on top of the other – you may need to turn (rotate) it or flip (reflect) it.",
      fig=SH([[0, 0], [4, 0], [0, 3]], v=["A", "B", "C"], s=["4 cm", "5 cm", "3 cm"], right=[0]),
      then=["Shapes that are the same shape but a different size are **not** congruent (they are similar)."]),
    I("Corresponding sides and angles",
      "In congruent shapes, matching parts are called **corresponding** sides and angles. Corresponding sides are equal; corresponding angles are equal.",
      "If triangle ABC is congruent to triangle XYZ (written in matching order), then A ↔ X, B ↔ Y, C ↔ Z; side AB = XY, BC = YZ, CA = ZX; angle ABC = angle XYZ.",
      fig=SH([[0, 0], [3, 0], [0, 4]], v=["X", "Z", "Y"], s=["3 cm", "5 cm", "4 cm"], right=[0]),
      then=["Here triangle XYZ has been rotated: XY = 4 cm matches AB = 4 cm, so X ↔ A and Y ↔ B."]),
    Y("Congruent?",
      mcq("m7u08s3t02", "Two squares have sides 5 cm and 5 cm, one turned 45°. Are they congruent?", [("Yes", True, "Turning doesn't change shape or size."), ("No", False, "Rotation is allowed.")], "", "Yes.")),
    M("How do I decide if shapes are congruent?",
      "Check the shapes are the same type with the same number of sides.",
      "Match up the corresponding sides (same lengths) and angles (same sizes) – turn or flip in your head.",
      "If every pair of corresponding sides and angles is equal, the shapes are congruent.",
      "Write corresponding vertices in matching order."),
    W("Finding a missing length",
      "Quadrilaterals PQRS and KLMN are congruent (in that order). PQ = 6 cm, QR = 4 cm, KN = 3.5 cm. Find LM and PS.",
      [("Q ↔ L and R ↔ M, so LM = QR", ""), ("LM = 4 cm", ""), ("P ↔ K and S ↔ N, so PS = KN = 3.5 cm", "")],
      "LM = 4 cm, PS = 3.5 cm"),
    W("Finding an angle",
      "Triangles DEF and GHI are congruent. Angle D = 50°, angle E = 70°. Find angle I.",
      [("I ↔ F", "third letters match"), ("angle F = 180 − 50 − 70 = 60°", ""), ("angle I = 60°", "")],
      "60°"),
    W("Spotting the odd one",
      "Triangles: A has sides 3, 4, 5; B has sides 4, 5, 3; C has sides 6, 8, 10. Which are congruent?",
      [("A and B have the same three lengths", "order doesn't matter"), ("C has lengths doubled – same shape, different size", "")],
      "A and B are congruent; C is not"),
    W("Splitting a shape",
      "A rectangle is cut along a diagonal. Are the two triangles congruent?",
      [("both have the rectangle's length, width and the diagonal as sides", ""), ("so all three sides match", "")],
      "Yes"),
    Y("Corresponding side",
      num("m7u08s3t03", "Triangles ABC and PQR are congruent (in that order). AB = 7 cm, BC = 9 cm, AC = 5 cm. Find QR (cm).", 9, "Q ↔ B, R ↔ C.", "QR = BC = 9 cm.", errs=[(7, "QR matches BC, not AB."), (5, "QR matches BC.")])),
    ER("Size doesn't matter?",
       "Two equilateral triangles have sides 4 cm and 6 cm. Are they congruent?",
       ["Both are equilateral with angles 60°", "Same shape, so congruent"],
       1,
       "Congruent needs the same SIZE too. The sides are different, so they are not congruent (they are similar).",
       [("Different side lengths, so not congruent", "")],
       "Find the first wrong line.", id="m7u08s3t04"),
    X("Same shape is not enough",
      "Congruent = same shape AND same size. Enlargements are not congruent."),
    T("Tracing paper",
      "Trace one shape and try to place it exactly on the other – you may turn or flip the tracing."),
    K("What to remember",
      "Congruent shapes are identical in shape and size.",
      "They may be rotated or reflected.",
      "Corresponding sides and angles are equal.",
      "Write congruent shapes with matching vertices in the same order."),
    stops=[
        (0, mcq("m7u08s3k01", "Before you go on: a tile the same shape but bigger – will it fit?", [("No", True, "It must be the same size too."), ("Yes", False, "")], "", "No.")),
        (4, mcq("m7u08s3k02", "A shape and its mirror image are …", [("congruent", True, ""), ("not congruent", False, "Reflection keeps size and shape.")], "", "")),
        (9, num("m7u08s3k03", "Triangles KLM ≅ RST. Angle L = 72°. Angle S = ?", 72, "L ↔ S.", "72°.")),
        (14, mcq("m7u08s3k04", "Quick check: rectangles 4 × 6 and 6 × 4 are …", [("congruent", True, "One is the other turned."), ("not congruent", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u08s3r01", "Congruent shapes are …", [("the same shape and size", True, ""), ("the same shape only", False, ""), ("the same colour", False, "")], "", "", obj="O3"),
            mcq("m7u08s3r02", "Circles of radius 3 cm and diameter 6 cm are …", [("congruent", True, ""), ("not congruent", False, "")], "", "", obj="O3"),
            num("m7u08s3r03", "ABCD ≅ EFGH. AB = 8 cm. EF = ?", 8, "", "8 cm.", obj="O3"),
            num("m7u08s3r04", "ABCD ≅ EFGH. Angle C = 110°. Angle G = ?", 110, "", "110°.", obj="O3"),
            mcq("m7u08s3r05", "Squares of side 2 cm and 3 cm are …", [("not congruent", True, ""), ("congruent", False, "")], "", "", obj="O3"),
            num("m7u08s3r06", "Triangles JKL ≅ UVW. KL = 6.5 cm. VW = ?", 6.5, "", "6.5 cm.", obj="O3"),
            mcq("m7u08s3r07", "Which move keeps a shape congruent?", [("rotation", True, ""), ("enlargement ×2", False, "")], "", "", obj="O3"),
            num("m7u08s3r08", "Triangles ABC ≅ DEF. Angles A = 40°, B = 85°. Angle F = ?", 55, "", "55°.", obj="O3"),
        ],
        "prac": [
            mcq("m7u08s3p01", "Which triangles are congruent? P: 5, 6, 7; Q: 7, 5, 6; R: 5, 6, 8", [("P and Q", True, ""), ("P and R", False, ""), ("all three", False, "")], "", "", obj="O3"),
            num("m7u08s3p02", "A square is cut into 4 congruent triangles by its diagonals. Each angle at the centre is?", 90, "", "90°.", obj="O3"),
            explain("m7u08s3p03", "Are all rectangles with area 24 cm² congruent? Explain.", [("no", ["\\bno\\b|not"]), ("example 4×6 and 3×8", ["\\d ?× ?\\d|\\d by \\d|different"])], 2, "No: 4 cm × 6 cm and 3 cm × 8 cm both have area 24 cm² but different shapes.", "", obj="O3"),
            num("m7u08s3p04", "Kites ABCD ≅ PQRS. AB = 3 cm, BC = 7 cm. The perimeter of PQRS (cm)? (Kites have two pairs of equal neighbouring sides.)", 20, "", "2(3 + 7) = 20 cm.", obj="O3"),
            mcq("m7u08s3p05", "Two triangles have all three angles equal. Must they be congruent?", [("No – they could be different sizes", True, ""), ("Yes", False, "")], "", "", diff="H", obj="O3"),
            num("m7u08s3p06", "How many congruent small triangles are made when you join the midpoints of the sides of an equilateral triangle?", 4, "", "4.", obj="O3"),
            mcq("m7u08s3p07", "Triangles ABC ≅ XYZ. Which side equals CA?", [("ZX", True, ""), ("XY", False, ""), ("YZ", False, "")], "", "", obj="O3"),
            mcq("m7u08s3p08", "A shape and its reflection in a mirror line are …", [("congruent", True, ""), ("never congruent", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            num("m7u08s3a01", "* Advanced. A 6 cm × 4 cm rectangle is cut into 2 congruent pieces by a straight line through its centre that is not a diagonal or parallel to a side. Are the pieces congruent? Type 1 for yes, 0 for no.", 1, "A half-turn about the centre maps one piece to the other.", "Yes.", diff="VH", obj="O3"),
            explain("m7u08s3a02", "* Advanced. Explain how to cut a square into 4 congruent pieces in two different ways.", [("quarters by two lines through the middle", ["middle|half|lines|squares|strips"]), ("diagonals / triangles", ["diagonal|triangle|strip"])], 2, "Cut with lines through the midpoints of opposite sides (4 small squares), or along both diagonals (4 triangles), or into 4 equal strips.", "", diff="H", obj="O3"),
            num("m7u08s3a03", "* Advanced. Triangles ABC ≅ CDA share side AC. AB = 5, BC = 8. What is the perimeter of shape ABCD (cm)?", 26, "AB = CD and BC = DA.", "5 + 8 + 5 + 8 = 26.", diff="VH", obj="O3"),
        ],
        "more": [
            mcq("m7u08s3m01", "Same shape, different size: congruent?", [("No", True, ""), ("Yes", False, "")], "", "", obj="O3"),
            num("m7u08s3m02", "PQR ≅ LMN. PQ = 4 cm. LM = ?", 4, "", "4.", obj="O3"),
            num("m7u08s3m03", "PQR ≅ LMN. Angle R = 35°. Angle N = ?", 35, "", "35°.", obj="O3"),
            mcq("m7u08s3m04", "A rotated triangle is …", [("congruent to the original", True, ""), ("bigger", False, "")], "", "", obj="O3"),
            mcq("m7u08s3m05", "Rectangles 2×5 and 5×2 are …", [("congruent", True, ""), ("not congruent", False, "")], "", "", obj="O3"),
            num("m7u08s3m06", "ABC ≅ DEF; angles A = 90°, B = 30°. Angle F = ?", 60, "", "60°.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 8.4 3D shapes
# =====================================================================================================
NOTES[(8, "8.4")] = L(
    H("Packaging",
      "Chocolate bars often come in a **triangular prism** box; tennis balls in a **cylinder**; cereal in a **cuboid**.",
      "Why might a company choose each shape? How many flat faces does a triangular prism box have? Try it before you read on.",
      fig=SOLID("triprism")),
    R("Faces, edges, vertices",
      "A **face** is a flat (or curved) surface, an **edge** is where two faces meet, and a **vertex** (plural vertices) is a corner.",
      qq=num("m7u08s4t01", "How many edges does a cube have?", 12, "4 on top, 4 on the bottom, 4 upright.", "12.", errs=[(6, "6 is the number of faces."), (8, "8 is the number of vertices.")])),
    I("Naming 3D shapes",
      table=[["Shape", "Faces", "Edges", "Vertices"], ["cube", "6", "12", "8"], ["cuboid", "6", "12", "8"], ["triangular prism", "5", "9", "6"], ["square-based pyramid", "5", "8", "5"], ["tetrahedron (triangular-based pyramid)", "4", "6", "4"], ["pentagonal prism", "7", "15", "10"], ["cylinder", "3 (2 flat, 1 curved)", "2 (curved)", "0"], ["cone", "2 (1 flat, 1 curved)", "1", "1 (apex)"], ["sphere", "1 curved", "0", "0"]],
      then=["A **prism** has the same cross-section all the way through; a **pyramid** rises from a base to a single point (apex).",
            "For shapes with flat faces: **faces + vertices − edges = 2** (e.g. cube: 6 + 8 − 12 = 2)."]),
    I("Views and nets",
      "A 3D shape can be drawn from different directions: the **front view**, the **side view** and the **top view** (plan). For a square-based pyramid the top view is a square with its diagonals; the front and side views are triangles.",
      "A **net** is a flat pattern that folds up to make the shape: a cube's net has 6 squares; a triangular prism's net has 2 triangles and 3 rectangles.",
      fig=CELLS([[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], 4, 3)),
    Y("Count",
      num("m7u08s4t02", "How many vertices does a triangular prism have?", 6, "3 on each triangle.", "6.", errs=[(5, "5 is the number of faces."), (9, "9 is the number of edges.")])),
    M("How do I describe a 3D shape?",
      "Name it: is it a prism (same cross-section) or a pyramid (comes to a point)? What shape is the base or cross-section?",
      "Count faces, then edges, then vertices – be systematic (top, bottom, around).",
      "Check with faces + vertices − edges = 2.",
      "For views, imagine looking straight at it from the front, the side and above."),
    W("A pentagonal pyramid",
      "Count the faces, edges and vertices of a pentagonal-based pyramid.",
      [("faces: 1 pentagon + 5 triangles = 6", ""), ("edges: 5 round the base + 5 up to the apex = 10", ""), ("vertices: 5 on the base + 1 apex = 6", ""), ("check: 6 + 6 − 10 = 2 ✓", "")],
      "6 faces, 10 edges, 6 vertices"),
    W("Views of a cylinder",
      "Describe the front, side and top views of a cylinder standing upright.",
      [("front: a rectangle", ""), ("side: a rectangle", ""), ("top: a circle", "")],
      "rectangle, rectangle, circle"),
    W("Is it a net of a cube?",
      "Six squares in a row of 4 with one square above and one below the second square (a cross shape). Does it fold into a cube?",
      [("the row of 4 wraps round to make 4 sides", ""), ("the square above and below become top and bottom", ""), ("no faces overlap", "")],
      "Yes",
      fig=CELLS([[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], 4, 3)),
    W("Recognising from views",
      "Front view: triangle. Side view: rectangle. Top view: rectangle. What shape is it?",
      [("a triangle from one direction, rectangles from the others", ""), ("this is a triangular prism lying on a rectangular face", "")],
      "triangular prism"),
    Y("Name it",
      mcq("m7u08s4t03", "Which shape has 5 faces, 8 edges and 5 vertices?", [("square-based pyramid", True, ""), ("triangular prism", False, "5 faces but 9 edges."), ("tetrahedron", False, "4 faces.")], "", "")),
    ER("Counting edges",
       "How many edges does a square-based pyramid have?",
       ["4 edges round the base", "plus 1 going up to the apex", "Total 5"],
       1,
       "There is an edge from EACH base corner to the apex: 4 sloping edges.",
       [("plus 4 going up to the apex", ""), ("Total 8", "")],
       "Find the first wrong line.", id="m7u08s4t04"),
    X("Mixing up faces, edges and vertices",
      "Faces are surfaces, edges are lines, vertices are points. Use faces + vertices − edges = 2 to check."),
    T("Real life",
      "Architects draw plans (top views) and elevations (front and side views) of every building before it is built."),
    K("What to remember",
      "Know the names: cube, cuboid, prisms, pyramids, tetrahedron, cylinder, cone, sphere.",
      "Count faces, edges and vertices; for flat-faced shapes F + V − E = 2.",
      "Front, side and top views show the shape from three directions.",
      "A net folds up to make the 3D shape."),
    stops=[
        (0, num("m7u08s4k01", "Before you go on: how many faces does a triangular prism have?", 5, "2 triangles + 3 rectangles.", "5.", errs=[(3, "Don't forget the two triangular ends.")])),
        (4, num("m7u08s4k02", "How many vertices does a square-based pyramid have?", 5, "", "5.")),
        (9, mcq("m7u08s4k03", "The top view of a cone standing on its base is a …", [("circle (with a dot at the centre)", True, ""), ("triangle", False, "That is the front view."), ("square", False, "")], "", "")),
        (14, num("m7u08s4k04", "Quick check: a shape has 7 faces and 10 vertices. How many edges?", 15, "F + V − E = 2.", "15.")),
    ],
    practice={
        "req": [
            num("m7u08s4r01", "Faces of a cuboid?", 6, "", "6.", obj="O4"),
            num("m7u08s4r02", "Vertices of a cube?", 8, "", "8.", obj="O4"),
            num("m7u08s4r03", "Edges of a triangular prism?", 9, "", "9.", obj="O4"),
            num("m7u08s4r04", "Faces of a tetrahedron?", 4, "", "4.", obj="O4"),
            mcq("m7u08s4r05", "Which has a curved face and no vertices?", [("cylinder", True, ""), ("cone", False, "It has an apex."), ("cube", False, "")], "", "", obj="O4"),
            mcq("m7u08s4r06", "The top view of a cube is a …", [("square", True, ""), ("cube", False, ""), ("rectangle that is not a square", False, "")], "", "", obj="O4"),
            num("m7u08s4r07", "How many squares are in the net of a cube?", 6, "", "6.", obj="O4"),
            mcq("m7u08s4r08", "A prism with a hexagon cross-section is a …", [("hexagonal prism", True, ""), ("hexagonal pyramid", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            num("m7u08s4p01", "Edges of a hexagonal prism?", 18, "6 + 6 + 6.", "18.", obj="O4"),
            num("m7u08s4p02", "Vertices of a hexagonal pyramid?", 7, "", "7.", obj="O4"),
            num("m7u08s4p03", "A shape has 8 faces and 12 vertices. Edges?", 18, "F + V − E = 2.", "18.", obj="O4"),
            mcq("m7u08s4p04", "Front view triangle, top view square: …", [("square-based pyramid", True, ""), ("cone", False, "Top view circle."), ("triangular prism", False, "")], "", "", obj="O4"),
            mcq("m7u08s4p05", "A net has 2 triangles and 3 rectangles. It makes a …", [("triangular prism", True, ""), ("tetrahedron", False, ""), ("square-based pyramid", False, "")], "", "", obj="O4"),
            explain("m7u08s4p06", "Explain the difference between a prism and a pyramid.", [("prism same cross-section all through", ["cross.?section|same shape|all the way|constant"]), ("pyramid comes to a point / apex", ["point|apex|top"])], 2, "A prism has the same cross-section all the way through; a pyramid has a base and its other faces are triangles meeting at a point (apex).", "", obj="O4"),
            num("m7u08s4p07", "How many faces does a pentagonal prism have?", 7, "", "7.", obj="O4"),
            mcq("m7u08s4p08", "Six squares in a 2 × 3 rectangle – is it a net of a cube?", [("No", True, "Faces would overlap."), ("Yes", False, "")], "", "", diff="H", obj="O4"),
        ],
        "adv": [
            num("m7u08s4a01", "* Advanced. A prism has 24 edges. How many sides does its cross-section have?", 8, "A prism with an n-sided base has 3n edges.", "8.", diff="H", obj="O4"),
            num("m7u08s4a02", "* Advanced. A pyramid has 16 edges. How many faces does it have?", 9, "n-sided base: 2n edges, n + 1 faces.", "n = 8 → 9 faces.", diff="VH", obj="O4"),
            explain("m7u08s4a03", "* Advanced. Describe the front, side and top views of a cylinder lying on its side (axis pointing left–right).", [("front rectangle", ["rectangle"]), ("side circle", ["circle"])], 2, "Front: rectangle. Side (looking along the axis): circle. Top: rectangle.", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m7u08s4m01", "Edges of a cuboid?", 12, "", "12.", obj="O4"),
            num("m7u08s4m02", "Vertices of a tetrahedron?", 4, "", "4.", obj="O4"),
            num("m7u08s4m03", "Faces of a square-based pyramid?", 5, "", "5.", obj="O4"),
            mcq("m7u08s4m04", "Top view of a sphere?", [("circle", True, ""), ("square", False, "")], "", "", obj="O4"),
            num("m7u08s4m05", "Edges of a square-based pyramid?", 8, "", "8.", obj="O4"),
            mcq("m7u08s4m06", "A shape with one curved face and no edges?", [("sphere", True, ""), ("cylinder", False, "")], "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): the shapes themselves (accurate regular polygons, no symmetry lines drawn –
# finding them is the task), circles with radius or diameter, pairs of shapes for congruence, 3D solids with hidden edges dashed.
# =====================================================================================================
from maths_notes_v4.kit4 import add_figs, reg_pts, tri_pts, tri_sides
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
REG = lambda n, **k: SH(reg_pts(n), **k)
SQ = SH([[0, 0], [4, 0], [4, 4], [0, 4]], right=[0, 1, 2, 3])
RECT = lambda w=6, h=3.5, **k: SH([[0, 0], [w, 0], [w, h], [0, h]], right=[0, 1, 2, 3], **k)
ISO = SH([[0, 0], [6, 0], [3, 5]], ticks=[0, 1, 1])
PARA = SH([[0, 0], [6, 0], [7.5, 3], [1.5, 3]])
KITE = SH([[0, 0], [2.5, 2], [0, 6], [-2.5, 2]])
STAR = SH([[round(c * (3 if i % 2 == 0 else 1.2), 3) for c in p] for i, p in enumerate(reg_pts(10, 1))])
CIRC = lambda **k: dict({"kind": "circle"}, **k)
ROW = lambda items, caps=None: dict({"kind": "row", "items": items}, **({"caps": caps} if caps else {}))
TRIL = lambda v, s=None, ang=None, pts=None: SH(pts or [[0, 0], [6, 0], [2.2, 3.6]], v=v, **({"s": s} if s else {}), **({"ang": ang} if ang else {}))
S3 = lambda shape, n=4, label=None: dict({"kind": "solid3", "shape": shape, "n": n}, **({"label": label} if label else {}))
CUBOID = {"kind": "solid", "solid": "cuboid"}
add_figs(NOTES, {
    "m7u08s1r01": SQ, "m7u08s1r02": SQ, "m7u08s1r03": ISO, "m7u08s1r04": ISO, "m7u08s1r05": REG(8), "m7u08s1r06": PARA, "m7u08s1r08": REG(10),
    "m7u08s1p03": REG(3), "m7u08s1p07": STAR, "m7u08s1p05": CIRC(),
    "m7u08s1m01": RECT(), "m7u08s1m02": REG(3), "m7u08s1m03": KITE, "m7u08s1m04": PARA, "m7u08s1m05": REG(6),
    "m7u08s2r01": CIRC(d="18 cm"), "m7u08s2r03": REG(8), "m7u08s2r04": REG(5), "m7u08s2r07": REG(5, s=["4.2 cm"] + [""] * 4), "m7u08s2r08": CIRC(),
    "m7u08s2p04": SH(tri_pts(70, 70), ang=["70°", "70°", "40°"]), "m7u08s2p05": ROW([CIRC(r="3 cm"), CIRC(r="3 cm")]), "m7u08s2p06": CIRC(d="diameter"),
    "m7u08s2p08": ROW([SQ, SH([[0, 0], [4, 0], [5.5, 3], [1.5, 3]])], ["square", "rhombus"]),
    "m7u08s2m01": CIRC(r="4.5 cm"), "m7u08s2m02": REG(10), "m7u08s2m03": REG(6), "m7u08s2m05": REG(6, s=["3 cm"] + [""] * 5),
    "m7u08s3r01": ROW([TRIL([]), TRIL([], pts=[[0, 3.6], [6, 3.6], [2.2, 0]])]), "m7u08s3r02": ROW([CIRC(r="3 cm"), CIRC(d="6 cm")]),
    "m7u08s3r03": ROW([TRIL(["A", "B", "C"], ["8 cm", "", ""]), TRIL(["E", "F", "G"], ["?", "", ""])], ["ABCD", "EFGH"]) if False else ROW([SH([[0, 0], [6, 0], [7, 3], [1, 3.5]], v=["A", "B", "C", "D"], s=["8 cm", "", "", ""]), SH([[0, 0], [6, 0], [7, 3], [1, 3.5]], v=["E", "F", "G", "H"], s=["?", "", "", ""])], ["ABCD", "EFGH"]),
    "m7u08s3r04": ROW([SH([[0, 0], [6, 0], [7, 3], [1, 3.5]], v=["A", "B", "C", "D"], ang=["", "", "110°", ""]), SH([[0, 0], [6, 0], [7, 3], [1, 3.5]], v=["E", "F", "G", "H"], ang=["", "", "?", ""])]),
    "m7u08s3r05": ROW([SH([[0, 0], [2, 0], [2, 2], [0, 2]], s=["2 cm", "", "", ""]), SH([[0, 0], [3, 0], [3, 3], [0, 3]], s=["3 cm", "", "", ""])]),
    "m7u08s3r06": ROW([TRIL(["J", "K", "L"], ["", "6.5 cm", ""]), TRIL(["U", "V", "W"], ["", "?", ""])]),
    "m7u08s3r07": ROW([TRIL([]), TRIL([], pts=[[0, 0], [0, 6], [3.6, 2.2]])], ["shape", "after a rotation"]),
    "m7u08s3r08": ROW([TRIL(["A", "B", "C"], ang=["40°", "85°", ""], pts=tri_pts(40, 85)), TRIL(["D", "E", "F"], ang=["", "", "?"], pts=tri_pts(40, 85))]),
    "m7u08s3p01": ROW([TRIL([], ["5", "6", "7"], pts=tri_sides(5, 6, 7)), TRIL([], ["7", "5", "6"], pts=tri_sides(7, 5, 6)), TRIL([], ["5", "6", "8"], pts=tri_sides(5, 6, 8))], ["P", "Q", "R"]),
    "m7u08s3p03": ROW([RECT(6, 4, s=["6 cm", "4 cm", "", ""]), RECT(8, 3, s=["8 cm", "3 cm", "", ""])]),
    "m7u08s3p04": ROW([SH([[0, 0], [2.5, 2], [0, 7], [-2.5, 2]], v=["A", "B", "C", "D"], s=["3 cm", "7 cm", "", ""]), SH([[0, 0], [2.5, 2], [0, 7], [-2.5, 2]], v=["P", "Q", "R", "S"])]),
    "m7u08s3p05": ROW([TRIL([], ang=["40°", "60°", "80°"], pts=tri_pts(40, 60, 4)), TRIL([], ang=["40°", "60°", "80°"], pts=tri_pts(40, 60, 8))]),
    "m7u08s3p07": ROW([TRIL(["A", "B", "C"]), TRIL(["X", "Y", "Z"])]),
    "m7u08s3p08": ROW([TRIL([]), TRIL([], pts=[[6, 0], [0, 0], [3.8, 3.6]])], ["shape", "its reflection"]),
    "m7u08s3a01": RECT(6, 4, s=["6 cm", "4 cm", "", ""]), "m7u08s3a02": SQ,
    "m7u08s3m01": ROW([TRIL([], pts=tri_pts(50, 60, 4)), TRIL([], pts=tri_pts(50, 60, 8))]),
    "m7u08s3m02": ROW([TRIL(["P", "Q", "R"], ["4 cm", "", ""]), TRIL(["L", "M", "N"], ["?", "", ""])]),
    "m7u08s3m03": ROW([TRIL(["P", "Q", "R"], ang=["", "", "35°"], pts=tri_pts(60, 85)), TRIL(["L", "M", "N"], ang=["", "", "?"], pts=tri_pts(60, 85))]),
    "m7u08s3m04": ROW([TRIL([]), TRIL([], pts=[[0, 0], [0, 6], [3.6, 2.2]])]),
    "m7u08s3m05": ROW([RECT(5, 2), RECT(2, 5)]),
    "m7u08s3m06": ROW([TRIL(["A", "B", "C"], ang=["90°", "30°", ""], pts=tri_pts(90, 30)), TRIL(["D", "E", "F"], ang=["", "", "?"], pts=tri_pts(90, 30))]),
    "m7u08s4r01": CUBOID, "m7u08s4r02": {"kind": "solid", "solid": "cuboid", "labels": {"a": "", "b": "", "c": ""}}, "m7u08s4r03": S3("prism", 3), "m7u08s4r04": S3("pyramid", 3),
    "m7u08s4r06": {"kind": "solid", "solid": "cuboid"}, "m7u08s4p01": S3("prism", 6), "m7u08s4p02": S3("pyramid", 6), "m7u08s4p07": S3("prism", 5),
    "m7u08s4p06": ROW([S3("prism", 5), S3("pyramid", 5)], ["prism", "pyramid"]), "m7u08s4a03": S3("cylinder"), "m7u08s4m01": CUBOID, "m7u08s4m02": S3("pyramid", 3),
    "m7u08s4m03": S3("pyramid", 4), "m7u08s4m04": S3("sphere"), "m7u08s4m05": S3("pyramid", 4),
})

_NAMES = {3: "triangle", 4: "quadrilateral", 5: "pentagon", 6: "hexagon", 7: "heptagon", 8: "octagon", 9: "nonagon", 10: "decagon"}


def test_pic(q):
    import re
    p = q["prompt"]
    m = re.search(r"Triangles ABC and (\w)(\w)(\w) are congruent\. AB = (\d+) cm and BC = (\d+) cm\. How long is (\w\w)", p)
    if m: return ROW([TRIL(["A", "B", "C"], [f"{m[4]} cm", f"{m[5]} cm", ""]), TRIL([m[1], m[2], m[3]], ["?", "", ""])])
    m = re.search(r"Triangles ABC and (\w)(\w)(\w) are congruent\. Angle B = (\d+)°", p)
    if m: return ROW([TRIL(["A", "B", "C"], ang=["", f"{m[4]}°", ""]), TRIL([m[1], m[2], m[3]], ang=["", "?", ""])])
    m = re.search(r"Triangle ABC is congruent to triangle PQR.*AB = (\d+) cm, BC = (\d+) cm, CA = (\d+) cm", p)
    if m: a, b, c = map(int, m.groups()); return ROW([TRIL(["A", "B", "C"], [f"{a} cm", f"{b} cm", f"{c} cm"], pts=tri_sides(a, b, c)), TRIL(["P", "Q", "R"], pts=tri_sides(a, b, c))])
    m = re.search(r"name of a polygon with (\d+) sides", p)
    if m: return REG(int(m[1]))
    m = re.search(r"Two squares are congruent\. One has a perimeter of (\d+) cm", p)
    if m: return ROW([SH([[0, 0], [4, 0], [4, 4], [0, 4]], right=[0, 1, 2, 3], note=f"P = {m[1]} cm"), SH([[0, 0], [4, 0], [4, 4], [0, 4]], s=["?", "", "", ""], right=[0, 1, 2, 3])])
    m = re.search(r"tetrahedron", p)
    if m: return S3("pyramid", 3)
    m = re.search(r"regular (\w+) has a perimeter of (\d+) cm", p)
    if m:
        n = {v: k for k, v in _NAMES.items()}.get(m[1])
        if n: return REG(n, s=["?"] + [""] * (n - 1), note=f"Perimeter = {m[2]} cm")
    m = re.search(r"pyramid has a base with (\d+) sides", p)
    if m: return S3("pyramid", int(m[1]))
    m = re.search(r"Two circles of radius (\d+) cm touch in a row inside a rectangle", p)
    if m: return ROW([CIRC(r=f"{m[1]} cm"), CIRC(r=f"{m[1]} cm")], ["", ""])
    m = re.search(r"round table has a diameter of (\d+) cm", p)
    if m: return CIRC(d=f"table: {m[1]} cm")
    if re.search(r"rectangle has 2 lines of symmetry", p): return RECT()
    if re.search(r"regular and an irregular hexagon", p): return ROW([REG(6), SH([[0, 0], [4, 0], [6, 2], [5, 5], [1, 5], [-1, 2]])], ["regular", "irregular"])
    if re.search(r"two squares are congruent only if", p): return ROW([SH([[0, 0], [2, 0], [2, 2], [0, 2]]), SH([[0, 0], [3, 0], [3, 3], [0, 3]])])
    if re.search(r"edges does a cuboid", p): return CUBOID
    if re.search(r"isosceles triangle", p): return ISO
    return None
