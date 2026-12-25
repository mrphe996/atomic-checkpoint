# -*- coding: utf-8 -*-
"""Stage 9 · Unit 14 Volume, surface area and symmetry – v4 lessons (Camday's own text, numbers and questions)."""
import math
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SOLID = lambda s, **k: dict({"kind": "solid", "solid": s}, **k)
PI = math.pi


def d1(id, prompt, v, hint, reason, **kw):
    return num(id, prompt + " (1 d.p.)", round(v, 1), hint, reason, tol=0.051, **kw)


# =====================================================================================================
# 14.1 Volume of prisms and cylinders
# =====================================================================================================
NOTES[(14, "14.1")] = L(
    H("Water tank",
      "A farm has a cylindrical water tank **1.2 m across** and **1.5 m tall**, and a trough shaped like a **trapezium prism**.",
      "How many litres does the tank hold? Is a cylinder a kind of prism? Think about it before you read on."),
    R("Prisms",
      "Volume of a prism = area of cross-section × length.",
      qq=num("m9u14s1t01", "Cross-section 15 cm², length 20 cm. Volume?", 300, "", "300 cm³.")),
    I("Any prism",
      "A **prism** has the same cross-section all along its length: triangle, trapezium, hexagon … **V = A × l**.",
      "Trapezium trough: parallel sides 0.5 m and 0.3 m, height 0.4 m, length 2 m → A = ½(0.5 + 0.3) × 0.4 = 0.16 m²; V = **0.32 m³ = 320 L**.",
      fig=SOLID("triprism", a="b", b="h", c="l")),
    I("Cylinders",
      "A **cylinder** is like a prism with a circular cross-section: **V = πr²h**.",
      "Tank: r = 0.6 m, h = 1.5 m → V = π × 0.36 × 1.5 ≈ **1.696 m³ ≈ 1696 litres** (1 m³ = 1000 L).",
      fig=SOLID("cylinder", r="r", h="h")),
    Y("Cylinder",
      d1("m9u14s1t02", "Cylinder r = 5 cm, h = 10 cm. Volume (cm³)?", PI * 250, "π × 25 × 10.", "≈ 785.4.")),
    M("How do I find the volume of a prism or cylinder?",
      "Identify the cross-section (it is the same all the way through).",
      "Find its area (circle πr², trapezium ½(a + b)h, triangle ½bh …).",
      "Multiply by the length or height.",
      "Use cubic units; convert to litres if needed (1000 cm³ = 1 L)."),
    W("Triangular prism",
      "Triangle base 6 cm, height 4 cm; length 9 cm.",
      [("A = 12", ""), ("V = 108", "")],
      "108 cm³"),
    W("Diameter given",
      "A can: diameter 8 cm, height 12 cm. Capacity in mL?",
      [("r = 4", ""), ("V = π × 16 × 12 ≈ 603.2 cm³", "")],
      "≈ 603 mL"),
    W("Find a height",
      "A cylinder has volume 500 cm³ and radius 5 cm. Height?",
      [("h = 500 ÷ (π × 25)", ""), ("≈ 6.4 cm", "")],
      "6.4 cm"),
    W("Hollow pipe",
      "Pipe: outer radius 5 cm, inner 4 cm, length 100 cm. Volume of material?",
      [("π(25 − 16) × 100", ""), ("≈ 2827.4 cm³", "")],
      "2827.4 cm³"),
    Y("Trapezium",
      num("m9u14s1t03", "Trapezium prism: parallel sides 3 and 5, height 2, length 10. Volume?", 80, "", "80.")),
    ER("Used diameter as radius",
       "Cylinder diameter 10 cm, height 4 cm.",
       ["V = π × 10² × 4 ≈ 1256.6 cm³"],
       0,
       "r = 5: V = π × 25 × 4 ≈ 314.2 cm³.",
       [("π × 5² × 4 ≈ 314.2 cm³", "")],
       "Find the first wrong line.", id="m9u14s1t04"),
    X("Diameter instead of radius",
      "Halve the diameter before squaring."),
    T("Real life",
      "Engineers size water tanks, pipes and packaging using prism and cylinder volumes."),
    K("What to remember",
      "Prism: V = area of cross-section × length.",
      "Cylinder: V = πr²h.",
      "1 m³ = 1000 L; 1000 cm³ = 1 L.",
      "Halve diameters."),
    stops=[
        (0, mcq("m9u14s1k01", "Before you read on: a cylinder is …", [("like a prism with a circular cross-section", True, ""), ("a pyramid", False, "")], "", "")),
        (4, num("m9u14s1k02", "A trough is a prism, 2 metres long. Its cross-section has an area of 0.16 m². What is its volume in litres? (1 m³ = 1000 litres)", 320, "First find the volume in m³.", "0.16 × 2 = 0.32 m³, which is 320 litres.", errs=[(0.32, "That is in m³. How many litres is it?"), (160, "Multiply by the length of the trough, too.")])),
        (9, d1("m9u14s1k03", "A water tank is a cylinder, 1.2 metres across and 1.5 metres tall. What is its volume, in m³?", PI * 0.36 * 1.5, "1.2 metres is the diameter. What is the radius?", "π × 0.6² × 1.5 = 1.696, which is about 1.7 m³.", errs=[(6.8, "1.2 metres is the diameter, not the radius.")])),
        (14, d1("m9u14s1k04", "Quick check: cylinder r = 1, h = 1?", PI, "", "")),
    ],
    practice={
        "req": [
            d1("m9u14s1r01", "Cylinder r = 3, h = 7?", PI * 63, "", "", obj="O1"),
            d1("m9u14s1r02", "Cylinder d = 10, h = 2?", PI * 50, "", "", obj="O1"),
            num("m9u14s1r03", "Triangular prism: triangle 5 × 4 (b × h), length 6?", 60, "", "", obj="O1"),
            num("m9u14s1r04", "Trapezium prism: sides 4 and 6, height 3, length 5?", 75, "", "", obj="O1"),
            d1("m9u14s1r05", "A 2 L bottle in cm³?", 2000, "", "", obj="O1"),
            d1("m9u14s1r06", "Cylinder r = 0.5 m, h = 2 m (m³)?", PI * 0.5, "", "", obj="O1"),
            num("m9u14s1r07", "Prism cross-section 24 cm², volume 360 cm³. Length?", 15, "", "", obj="O1"),
            d1("m9u14s1r08", "Cylinder r = 2, h = 10. Volume?", PI * 40, "", "", obj="O1"),
        ],
        "prac": [
            d1("m9u14s1p01", "Cylinder volume 1000 cm³, r = 6 cm. Height?", 1000 / (PI * 36), "", "", obj="O1"),
            d1("m9u14s1p02", "Cylinder volume 250 cm³, h = 8 cm. Radius?", math.sqrt(250 / (8 * PI)), "", "", obj="O1"),
            num("m9u14s1p03", "Hexagonal prism: hexagon area 26 cm², length 12 cm. Volume?", 312, "", "", obj="O1"),
            explain("m9u14s1p04", "Explain why the volume of a cylinder is πr²h.", [("cross-section is a circle πr²", ["circle|πr²|pi|cross"]), ("× height/length", ["height|length|× ?h"])], 2, "A cylinder has the same circular cross-section (area πr²) all along its height h, so V = πr² × h.", "", obj="O1"),
            num("m9u14s1p05", "Tank from the example (≈ 1696 L). Number of full 12 L buckets?", 141, "1696 ÷ 12 = 141.3.", "", obj="O1"),
            d1("m9u14s1p06", "Pipe: outer r 3, inner r 2.5, length 50. Material volume?", PI * (9 - 6.25) * 50, "", "", obj="O1"),
            mcq("m9u14s1p07", "Doubling a cylinder's radius multiplies its volume by …", [("4", True, ""), ("2", False, "")], "", "", obj="O1"),
            num("m9u14s1p08", "A swimming pool prism: trapezium cross-section (1 m and 3 m deep ends, 20 m long), width 10 m. Volume (m³)?", 400, "½(1 + 3) × 20 × 10.", "", obj="O1"),
        ],
        "adv": [
            d1("m9u14s1a01", "* Advanced. Cylinder: h = 2r and V = 1000 cm³. r?", (1000 / (2 * PI)) ** (1 / 3), "2πr³ = 1000.", "", diff="VH", obj="O1"),
            num("m9u14s1a02", "* Advanced. Water from a full cube tank of side 50 cm is poured into a cylinder of radius 25 cm. Depth (cm, 1 d.p.)?", 63.7, "125 000 ÷ (π × 625).", "", tol=0.05, diff="VH", obj="O1"),
            explain("m9u14s1a03", "* Advanced. Which holds more: a cylinder r = 5, h = 10 or one r = 10, h = 5? Explain.", [("r = 10 one", ["r ?= ?10|second|wider"]), ("radius squared", ["squar|r²|r\\^2|twice"])], 2, "The second: V = π × 100 × 5 = 500π vs π × 25 × 10 = 250π – the radius is squared, so it matters more.", "", diff="H", obj="O1"),
        ],
        "more": [
            d1("m9u14s1m01", "Cylinder r = 1, h = 5?", PI * 5, "", "", obj="O1"),
            num("m9u14s1m02", "Prism area 10, length 4?", 40, "", "", obj="O1"),
            num("m9u14s1m03", "Triangle prism 3 × 2 (b × h), length 10?", 30, "", "", obj="O1"),
            d1("m9u14s1m04", "Cylinder d = 4, h = 3?", PI * 12, "", "", obj="O1"),
            num("m9u14s1m05", "5000 cm³ in litres?", 5, "", "", obj="O1"),
            num("m9u14s1m06", "Prism V = 90, length 9. Cross-section area?", 10, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 14.2 Surface area
# =====================================================================================================
NOTES[(14, "14.2")] = L(
    H("Label design",
      "A food company makes a tin **8 cm tall** with radius **3 cm**. It needs a paper label all round the side, and metal for the top and bottom.",
      "What shape is the label when you unroll it? How big is it? Think about it before you read on."),
    R("Nets",
      "A net folds into a 3D shape; surface area = total area of the net.",
      qq=num("m9u14s2t01", "Square-based pyramid: base 6, triangle heights 5. Surface area?", 96, "", "96.")),
    I("The net of a cylinder",
      "Unroll the curved side: it becomes a **rectangle**. Its height is h and its length is the **circumference** 2πr.",
      table=[["Part", "Area"], ["label (curved surface)", "2πrh = 2π × 3 × 8 ≈ 150.8 cm²"], ["top and bottom", "2 × πr² = 2 × π × 9 ≈ 56.5 cm²"], ["total", "≈ 207.3 cm²"]],
      then=["**Total surface area of a cylinder = 2πr² + 2πrh.**"],
      fig=SOLID("cylinder", r="3 cm", h="8 cm")),
    I("Prisms and pyramids",
      "Triangular prism: 2 triangles + 3 rectangles. Pyramid: base + triangular faces (use each triangle's slant height).",
      "Sketch the net, label every face, and list areas so none is missed or counted twice.",
      "Open shapes (no lid, a tube) have fewer faces – read the question carefully."),
    Y("Curved",
      d1("m9u14s2t02", "Curved surface of a cylinder r = 2, h = 10?", 40 * PI, "2πrh.", "≈ 125.7.")),
    M("How do I find a surface area?",
      "Sketch the net and identify every face.",
      "Cylinder: two circles + a rectangle (2πr by h).",
      "Find each area; group identical faces.",
      "Add; give units squared; leave out missing faces for open shapes."),
    W("Open cylinder",
      "A cup (no lid): r = 4 cm, h = 9 cm.",
      [("base π × 16 ≈ 50.3", ""), ("side 2π × 4 × 9 ≈ 226.2", ""), ("≈ 276.5", "")],
      "276.5 cm²"),
    W("Triangular prism",
      "Right-triangle ends 5, 12, 13 cm; length 10 cm.",
      [("ends: 2 × 30 = 60", ""), ("sides: (5 + 12 + 13) × 10 = 300", "")],
      "360 cm²"),
    W("Pyramid",
      "Square base 10 cm; slant height 13 cm.",
      [("100 + 4 × ½ × 10 × 13", ""), ("100 + 260", "")],
      "360 cm²"),
    W("In terms of π",
      "Cylinder r = 5, h = 6: surface area in terms of π.",
      [("2π × 25 + 2π × 5 × 6", ""), ("50π + 60π = 110π", "")],
      "110π"),
    Y("Total",
      d1("m9u14s2t03", "Total surface area of a cylinder r = 1, h = 4?", 10 * PI, "2π + 8π.", "≈ 31.4.")),
    ER("Used diameter for the rectangle",
       "Label for a tin r = 3 cm, h = 8 cm.",
       ["rectangle 3 cm × 8 cm = 24 cm²"],
       0,
       "The rectangle's length is the circumference 2π × 3 ≈ 18.85 cm: area ≈ 150.8 cm².",
       [("length = 2πr ≈ 18.85 cm", ""), ("area ≈ 150.8 cm²", "")],
       "Find the first wrong line.", id="m9u14s2t04"),
    X("Forgetting the rectangle's length is the circumference",
      "The curved side wraps all the way round."),
    T("Real life",
      "Manufacturers minimise metal and labels on cans by choosing r and h carefully."),
    K("What to remember",
      "Cylinder: 2πr² + 2πrh.",
      "Curved surface: 2πrh.",
      "Prism: 2 ends + rectangles; pyramid: base + triangles.",
      "Check for open faces."),
    stops=[
        (0, mcq("m9u14s2k01", "Before you read on: the unrolled label is …", [("a rectangle", True, ""), ("a circle", False, "")], "", "")),
        (4, d1("m9u14s2k02", "A tin is 8 cm tall and has a radius of 3 cm. A paper label goes all round its side. What is the area of the label, in cm²?", 48 * PI, "Unrolled, the label is a rectangle. How long are its sides?", "2 × π × 3 × 8 = 150.8 cm².", errs=[(75.4, "The label goes all the way round: 2 × π × r, not π × r."), (226.2, "That is the volume of the tin.")])),
        (9, d1("m9u14s2k03", "A tin is 8 cm tall and has a radius of 3 cm. What is the total surface area of the closed tin, in cm²?", 66 * PI, "Add the top and the bottom to the curved side.", "2 × π × 3 × 8 + 2 × π × 3² = 207.3 cm².", errs=[(150.8, "That is only the curved side."), (179.1, "There are two circles: the top and the bottom.")])),
        (14, mcq("m9u14s2k04", "Quick check: r = 5, h = 6 in terms of π?", [("110π", True, ""), ("80π", False, "")], "", "")),
    ],
    practice={
        "req": [
            d1("m9u14s2r01", "Curved surface r = 3, h = 5?", 30 * PI, "", "", obj="O2"),
            d1("m9u14s2r02", "Total surface r = 3, h = 5?", 48 * PI, "", "", obj="O2"),
            d1("m9u14s2r03", "Two circular ends r = 4?", 32 * PI, "", "", obj="O2"),
            num("m9u14s2r04", "Prism: right-triangle ends 3-4-5, length 6. Surface area?", 84, "", "", obj="O2"),
            num("m9u14s2r05", "Square pyramid base 8, slant 5?", 144, "", "", obj="O2"),
            mcq("m9u14s2r06", "Cylinder r = 2, h = 3 in terms of π?", [("20π", True, ""), ("12π", False, "")], "", "", obj="O2"),
            d1("m9u14s2r07", "Open-top cylinder r = 5, h = 10?", 125 * PI, "25π + 100π.", "", obj="O2"),
            d1("m9u14s2r08", "Tube (no ends) r = 1, h = 20?", 40 * PI, "", "", obj="O2"),
        ],
        "prac": [
            d1("m9u14s2p01", "Tin d = 7.5 cm, h = 11 cm. Total surface?", 2 * PI * 3.75 ** 2 + 2 * PI * 3.75 * 11, "", "", obj="O2"),
            num("m9u14s2p02", "Triangular prism: equilateral ends side 6 (height 5.2), length 10. Surface area?", 211.2, "2 × 15.6 + 180.", "", obj="O2"),
            d1("m9u14s2p03", "Curved surface 100 cm², r = 4. Height?", 100 / (8 * PI), "", "", obj="O2"),
            explain("m9u14s2p04", "Explain why the curved surface of a cylinder is 2πrh.", [("rectangle when unrolled", ["rectangle|unroll"]), ("length = circumference 2πr", ["circumference|2πr|2 ?pi"])], 2, "Unrolled it is a rectangle; its length is the circumference 2πr and its width is h, so area = 2πrh.", "", obj="O2"),
            mcq("m9u14s2p05", "Which needs more label: r = 4, h = 5 or r = 5, h = 4?", [("same (2πrh = 40π)", True, ""), ("r = 5", False, "")], "", "", obj="O2"),
            num("m9u14s2p06", "Rectangle-based pyramid 6 × 8; triangles on 8-sides height 5, on 6-sides height 5.7. Surface area?", 122.2, "", "", obj="O2"),
            d1("m9u14s2p07", "Paint covers 10 m². Cylinder tank r = 1 m, h = 2 m, all over. Tins needed (decimal)?", 6 * PI / 10, "Area 6π.", "", obj="O2"),
            mcq("m9u14s2p08", "Faces of a triangular prism …", [("2 triangles, 3 rectangles", True, ""), ("3 triangles, 2 rectangles", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m9u14s2a01", "* Advanced. A cylinder has total surface 24π and r = 2. h?", 4, "8π + 4πh = 24π.", "", diff="VH", obj="O2"),
            d1("m9u14s2a02", "* Advanced. A cylinder fits exactly in a cube of side 10 (r = 5, h = 10). Difference in surface areas?", 600 - 150 * PI, "600 − 150π.", "", diff="VH", obj="O2"),
            explain("m9u14s2a03", "* Advanced. A tin's radius is doubled but its height stays the same. Does its surface area double? Explain.", [("no", ["\\bno\\b|not"]), ("ends ×4, side ×2", ["4|four|r²|squared"])], 2, "No – the end areas go up 4 times (r²) and the side 2 times, so the total more than doubles.", "", diff="H", obj="O2"),
        ],
        "more": [
            d1("m9u14s2m01", "Curved surface r = 1, h = 1?", 2 * PI, "", "", obj="O2"),
            d1("m9u14s2m02", "One end r = 2?", 4 * PI, "", "", obj="O2"),
            num("m9u14s2m03", "Square pyramid base 2, slant 3?", 16, "", "", obj="O2"),
            mcq("m9u14s2m04", "Unrolled curved side is a …", [("rectangle", True, ""), ("triangle", False, "")], "", "", obj="O2"),
            d1("m9u14s2m05", "Total r = 1, h = 2?", 6 * PI, "", "", obj="O2"),
            num("m9u14s2m06", "Prism ends 6 each, rectangles 10, 12, 14. Total?", 48, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 14.3 Symmetry in 3D shapes
# =====================================================================================================
NOTES[(14, "14.3")] = L(
    H("Cutting a cake",
      "A rectangular cake (a cuboid, not a cube) must be cut by **one straight slice** into two halves that are exact mirror images.",
      "How many different ways can you do it? Think about it before you read on."),
    R("Lines of symmetry",
      "A rectangle has 2 lines of symmetry; a square has 4.",
      qq=num("m9u14s3t01", "Lines of symmetry of an equilateral triangle?", 3, "", "3.")),
    I("Planes of symmetry",
      "3D shapes have **planes of symmetry**: a flat cut that splits the solid into two **congruent** halves that are mirror images.",
      "A cuboid with three different edge lengths has **3** planes of symmetry (one parallel to each pair of faces) – so there are 3 ways to cut the cake.",
      table=[["Solid", "Planes of symmetry"], ["cuboid (all edges different)", "3"], ["square-based cuboid (not cube)", "5"], ["cube", "9"], ["triangular prism (equilateral ends)", "4"], ["square-based pyramid", "4"], ["cylinder", "infinitely many"]]),
    I("Drawing on isometric paper",
      "Use isometric paper to draw solids and shade the plane of symmetry.",
      "To check a plane: imagine a mirror on it – does each half reflect exactly onto the other?",
      "Diagonal planes count too: a cube has 3 planes parallel to faces and 6 through opposite edges."),
    Y("Pyramid",
      num("m9u14s3t02", "Planes of symmetry of a square-based pyramid?", 4, "Two through the midpoints, two through the diagonals.", "4.")),
    M("How do I find planes of symmetry?",
      "Look for cuts parallel to faces through the middle.",
      "Look for cuts through opposite edges or diagonals.",
      "Check each half is a mirror image of the other.",
      "Count carefully – don't count the same plane twice."),
    W("Cuboid",
      "A 2 × 3 × 4 cuboid.",
      [("one plane parallel to each pair of faces", ""), ("diagonal planes don't work (faces aren't squares)", "")],
      "3"),
    W("Triangular prism",
      "Prism with isosceles (not equilateral) triangle ends.",
      [("1 vertical plane through the apex", ""), ("1 plane halfway along", "")],
      "2"),
    W("Hexagonal prism",
      "Regular hexagonal prism.",
      [("6 vertical planes (hexagon has 6 lines)", ""), ("1 halfway along", "")],
      "7"),
    W("Cone",
      "A cone.",
      [("any vertical plane through the apex", "")],
      "infinitely many"),
    Y("Cube",
      num("m9u14s3t03", "Planes of symmetry of a cube?", 9, "3 + 6.", "9.")),
    ER("Counted lines, not planes",
       "Planes of symmetry of a square-based cuboid 2 × 2 × 5.",
       ["the square end has 4 lines", "so 4 planes"],
       1,
       "The 4 vertical planes come from the square's 4 lines, but there is also a plane halfway along the length: 5.",
       [("4 + 1 = 5 planes", "")],
       "Find the first wrong line.", id="m9u14s3t04"),
    X("Missing the plane across the length",
      "Prisms also have a plane halfway along (if the ends are the same)."),
    T("Real life",
      "Car designers, architects and chemists use 3D symmetry; many molecules are symmetrical in planes."),
    K("What to remember",
      "A plane of symmetry cuts a solid into mirror-image halves.",
      "Cuboid 3, square cuboid 5, cube 9.",
      "Prism: lines of the end shape + 1.",
      "Cylinders and cones: infinitely many."),
    stops=[
        (0, num("m9u14s3k01", "A rectangular cake is a cuboid. Its length, width and height are all different. In how many ways can one straight cut make two halves that are exact mirror images?", 3, "Every cut goes through the middle.", "Across the length, across the width or across the height: 3 ways.", errs=[(2, "You can cut it flat, too, halfway up."), (9, "That is for a cube. Here the three edges are different.")])),
        (4, num("m9u14s3k02", "How many planes of symmetry does a square-based cuboid have? (It is not a cube.)", 5, "How many lines of symmetry does the square end have? Then look halfway along the cuboid.", "4 along its length and 1 halfway along: 5.", errs=[(4, "Cut it halfway along, too."), (3, "That is for three different edges. Here the ends are squares.")])),
        (9, num("m9u14s3k03", "How many planes of symmetry does a regular hexagonal prism have?", 7, "How many lines of symmetry does the hexagon have? Then look halfway along the prism.", "6 along its length and 1 halfway along: 7.", errs=[(6, "Cut it halfway along, too.")])),
        (14, mcq("m9u14s3k04", "Quick check: a sphere has …", [("infinitely many planes", True, ""), ("1 plane", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u14s3r01", "Cuboid 3 × 5 × 7?", 3, "", "", obj="O3"),
            num("m9u14s3r02", "Cube?", 9, "", "", obj="O3"),
            num("m9u14s3r03", "Equilateral triangular prism?", 4, "", "", obj="O3"),
            num("m9u14s3r04", "Square-based pyramid?", 4, "", "", obj="O3"),
            mcq("m9u14s3r05", "Cylinder?", [("infinitely many", True, ""), ("2", False, "")], "", "", obj="O3"),
            num("m9u14s3r06", "Regular pentagonal prism?", 6, "5 + 1.", "", obj="O3"),
            num("m9u14s3r07", "Isosceles triangular prism?", 2, "", "", obj="O3"),
            mcq("m9u14s3r08", "A plane of symmetry divides a solid into …", [("two congruent mirror-image halves", True, ""), ("two different shapes", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m9u14s3p01", "Regular octagonal prism?", 9, "", "", obj="O3"),
            num("m9u14s3p02", "Square-based cuboid 3 × 3 × 8?", 5, "", "", obj="O3"),
            num("m9u14s3p03", "Pyramid with an equilateral-triangle base (all faces congruent)?", 6, "Regular tetrahedron.", "", obj="O3"),
            explain("m9u14s3p04", "Explain why a cuboid with all edges different has no diagonal planes of symmetry.", [("faces not squares", ["not square|rectangle|different lengths"]), ("diagonal halves don't match", ["don't match|not mirror|not congruent|wouldn't"])], 2, "Its faces are rectangles, not squares, so cutting along a diagonal doesn't give mirror-image halves.", "", obj="O3"),
            mcq("m9u14s3p05", "A rectangular-based pyramid (not square) has …", [("2 planes", True, ""), ("4 planes", False, "")], "", "", obj="O3"),
            num("m9u14s3p06", "Planes of a cube that pass through two opposite edges?", 6, "", "", obj="O3"),
            mcq("m9u14s3p07", "Which has the most planes?", [("cube", True, ""), ("cuboid 1 × 2 × 3", False, "")], "", "", obj="O3"),
            mcq("m9u14s3p08", "A chair can have …", [("one plane of symmetry", True, ""), ("no symmetry at all", False, "Most chairs are symmetrical.")], "", "", obj="O3"),
        ],
        "adv": [
            num("m9u14s3a01", "* Advanced. A regular n-gon prism has 11 planes of symmetry. n?", 10, "", "", diff="H", obj="O3"),
            explain("m9u14s3a02", "* Advanced. Why does a square-based pyramid not have a plane of symmetry parallel to its base?", [("top and bottom different", ["point|apex|base|different|not the same"])], 1, "The top half (with the point) and the bottom half (with the base) are different shapes, so they aren't mirror images.", "", diff="H", obj="O3"),
            num("m9u14s3a03", "* Advanced. A regular hexagonal pyramid has how many planes?", 6, "", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m9u14s3m01", "Cube?", 9, "", "", obj="O3"),
            num("m9u14s3m02", "Cuboid (all different)?", 3, "", "", obj="O3"),
            num("m9u14s3m03", "Square pyramid?", 4, "", "", obj="O3"),
            num("m9u14s3m04", "Lines of symmetry of a square?", 4, "", "", obj="O3"),
            mcq("m9u14s3m05", "Cone …", [("infinitely many planes", True, ""), ("1 plane", False, "")], "", "", obj="O3"),
            num("m9u14s3m06", "Hexagonal prism (regular)?", 7, "", "", obj="O3"),
        ],
    },
)

# ---- question pictures (Dec 2026): the solid each question is about, with its given measurements (the asked one is '?' or
# left off); symmetry questions show the solid only ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
S3 = lambda shape, label="", n=None: dict({"kind": "solid3", "shape": shape}, **({"label": label} if label else {}), **({"n": n} if n else {}))
CUB = lambda a, b, c: {"kind": "solid", "solid": "cuboid", "labels": {"a": a, "b": b, "c": c}}
TRI = lambda a, h, l, right=False: dict({"kind": "solid", "solid": "triprism", "labels": {"a": a, "h": h, "l": l}}, **({"right": True} if right else {}))
_SOL = [(r"Cuboid|cuboid", lambda: CUB("", "", "")), (r"^Cube\?", lambda: CUB("", "", "")), (r"Equilateral triangular prism|Isosceles triangular prism", lambda: S3("prism", n=3)),
        (r"Square-based pyramid|Square pyramid\?", lambda: S3("pyramid", n=4)), (r"^Cylinder\?", lambda: S3("cylinder")), (r"pentagonal prism", lambda: S3("prism", n=5)),
        (r"octagonal prism", lambda: S3("prism", n=8)), (r"equilateral-triangle base", lambda: S3("pyramid", n=3)), (r"rectangular-based pyramid", lambda: S3("pyramid", n=4)),
        (r"hexagonal pyramid", lambda: S3("pyramid", n=6)), (r"Hexagonal prism", lambda: S3("prism", n=6)), (r"^Cone", lambda: S3("cone"))]


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(?:Cylinder|Open-top cylinder|Tube \(no ends\)|Curved surface|Total(?: surface)?|Total) ([rd]) = ([\d.]+)(?: m)?, h = ([\d.]+)", p)
    if m: return S3("cylinder", f"{m[1]} = {m[2]}, h = {m[3]}")
    m = _re.match(r"^Cylinder volume (\d+) cm³, ([rh]) = (\d+) cm", p)
    if m: return S3("cylinder", f"volume {m[1]} cm³, {m[2]} = {m[3]} cm")
    m = _re.match(r"^Tin d = ([\d.]+) cm, h = (\d+) cm", p)
    if m: return S3("cylinder", f"d = {m[1]} cm, h = {m[2]} cm")
    m = _re.match(r"^(?:Two circular ends|One end) r = (\d+)", p)
    if m: return {"kind": "circle", "r": m[1]}
    m = _re.match(r"^Triangular prism: triangle (\d+) × (\d+) \(b × h\), length (\d+)", p) or _re.match(r"^Triangle prism (\d+) × (\d+) \(b × h\), length (\d+)", p)
    if m: return TRI(m[1], m[2], m[3], right=True)
    m = _re.match(r"^Trapezium prism: sides (\d+) and (\d+), height (\d+), length (\d+)", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [5, 3], [1, 3]], "s": [m[2], "", m[1], ""], "alt": {"v": 2, "t": m[3]}, "note": f"cross-section of a prism {m[4]} long"}
    m = _re.match(r"^Prism(?: area| cross-section) (\d+)(?: cm²)?,? (?:length (\d+)|volume (\d+) cm³)", p)
    if m: return S3("prism", f"cross-section {m[1]}{' cm²' if 'cm' in p else ''}" + (f", length {m[2]}" if m[2] else f", volume {m[3]} cm³"), n=5)
    m = _re.match(r"^Prism V = (\d+), length (\d+)", p)
    if m: return S3("prism", f"volume {m[1]}, length {m[2]}", n=5)
    m = _re.match(r"^Square pyramid base (\d+), slant (\d+)", p)
    if m: return S3("pyramid", f"base {m[1]}, slant height {m[2]}", n=4)
    m = _re.match(r"^Cuboid (\d+) × (\d+) × (\d+)\?$", p) or _re.match(r"^Square-based cuboid (\d+) × (\d+) × (\d+)\?$", p)
    if m: return CUB(m[1], m[2], m[3])
    for rx, f in _SOL:
        if _re.search(rx, p) and p.endswith("?") and len(p) < 70: return f()
    return None


add_figs(NOTES, {
    "m9u14s1p03": S3("prism", "hexagon area 26 cm², length 12 cm", n=6), "m9u14s1p06": {"kind": "row", "items": [{"kind": "circle", "r": "3", "label": "outer"}, {"kind": "circle", "r": "2.5", "label": "inner"}]},
    "m9u14s1p08": {"kind": "shape", "pts": [[0, 0], [20, 0], [20, -3], [0, -1]], "s": ["20 m", "3 m", "", "1 m"], "note": "cross-section; the pool is 10 m wide"},
    "m9u14s1a02": {"kind": "row", "items": [CUB("50 cm", "50 cm", "50 cm"), S3("cylinder", "radius 25 cm")]}, "m9u14s1a03": {"kind": "row", "items": [S3("cylinder", "r = 5, h = 10"), S3("cylinder", "r = 10, h = 5")]},
    "m9u14s1a01": S3("cylinder", "h = 2r, volume 1000 cm³"), "m9u14s2r04": TRI("4", "3", "6", right=True), "m9u14s2p02": TRI("6", "5.2", "10"),
    "m9u14s2p03": S3("cylinder", "curved surface 100 cm², r = 4"), "m9u14s2p05": {"kind": "row", "items": [S3("cylinder", "r = 4, h = 5"), S3("cylinder", "r = 5, h = 4")]},
    "m9u14s2p06": S3("pyramid", "base 6 × 8", n=4), "m9u14s2p07": S3("cylinder", "r = 1 m, h = 2 m"), "m9u14s2a01": S3("cylinder", "r = 2, total surface 24π"),
    "m9u14s2a02": {"kind": "row", "items": [CUB("10", "10", "10"), S3("cylinder", "r = 5, h = 10")]}, "m9u14s2m06": TRI("", "", ""), "m9u14s2p08": TRI("", "", ""),
    "m9u14s2m04": S3("cylinder"), "m9u14s3p06": CUB("", "", ""), "m9u14s3m04": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["", "", "", ""], "right": [0, 1, 2, 3]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"cylinder has (?:volume ([\d.]+) cm³ and )?radius (\d+) cm(?: and (height|total surface area) ([\d.]+) cm²?)?", p)
    if m: return S3("cylinder", ", ".join(x for x in [f"volume {m[1]} cm³" if m[1] else "", f"r = {m[2]} cm", f"{'h' if m[3] == 'height' else 'total surface'} = {m[4]} cm{'²' if m[3] != 'height' else ''}" if m[3] else ""] if x))
    m = _re.search(r"(?:tin|can of soup) (?:with diameter|has radius) (\d+) cm(?: and)? (?:height )?(\d+) cm", p) or _re.search(r"tin with diameter (\d+) cm and height (\d+) cm", p)
    if m: return S3("cylinder", f"{'d' if 'diameter' in p else 'r'} = {m[1]} cm, h = {m[2]} cm")
    m = _re.search(r"pipe is open at both ends, with radius (\d+) cm and length (\d+) cm", p)
    if m: return S3("cylinder", f"r = {m[1]} cm, length {m[2]} cm, no ends")
    m = _re.search(r"cuboid (\d+) cm by (\d+) cm by (\d+) cm|tank is (\d+) cm by (\d+) cm by (\d+) cm", p)
    if m: a, b, c = [x for x in m.groups() if x]; return CUB(f"{a} cm", f"{b} cm", f"{c} cm")
    m = _re.search(r"cube(?:-shaped dice)? has (?:surface area (\d+) cm²|edges of (\d+) cm)", p)
    if m: return CUB("", "", "") if m[1] else CUB(f"{m[2]} cm", f"{m[2]} cm", f"{m[2]} cm")
    m = _re.search(r"right-angled triangle with shorter sides (\d+) cm and (\d+) cm\. Its volume is (\d+) cm³", p)
    if m: return TRI(f"{m[2]} cm", f"{m[1]} cm", "?", right=True)
    m = _re.search(r"triangular end has base (\d+) m and height (\d+) m, and the tent is (\d+) m long", p)
    if m: return TRI(f"{m[1]} m", f"{m[2]} m", f"{m[3]} m")
    m = _re.search(r"prism has volume (\d+) cm³ and cross-sectional area (\d+) cm²", p) or _re.search(r"square cross-section with side (\d+) cm and volume (\d+) cm³", p)
    if m: return S3("prism", f"{'cross-section' if 'area' in p else 'square side'} {m[2] if 'area' in p else m[1]} cm{'²' if 'area' in p else ''}, volume {m[1] if 'area' in p else m[2]} cm³", n=4)
    m = _re.search(r"cylinder of radius (\d+) cm to a depth of (\d+) cm\. It is poured into a cylinder of radius (\d+) cm", p)
    if m: return {"kind": "row", "items": [S3("cylinder", f"r = {m[1]} cm, water {m[2]} cm deep"), S3("cylinder", f"r = {m[3]} cm")]}
    m = _re.search(r"regular prism with a (\d+)-sided cross-section", p)
    if m: return S3("prism", n=int(m[1]))
    m = _re.search(r"regular (\d+)-sided pyramid", p)
    if m: return S3("pyramid", n=int(m[1]))
    m = _re.search(r"L-shaped prism has a cross-section made of a (\d+) cm × (\d+) cm rectangle and a (\d+) cm × (\d+) cm rectangle\. The prism is (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [10, 0], [10, 2], [2, 2], [2, 8], [0, 8]], "s": [f"{m[1]} cm", f"{m[2]} cm", "", "", "", ""], "note": f"cross-section; the prism is {m[5]} cm long"}
    m = _re.search(r"planes of symmetry does this solid have: cuboid", p)
    if m: return CUB("", "", "")
    return _pic(q)


test_pic = _tpic
