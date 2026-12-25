# -*- coding: utf-8 -*-
"""Stage 8 · Unit 15 Distance, area and volume – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
SOLID = lambda s, **k: dict({"kind": "solid", "solid": s}, **k)

# =====================================================================================================
# 15.1 Converting between miles and kilometres
# =====================================================================================================
NOTES[(15, "15.1")] = L(
    H("Road trip",
      "A road sign in the UK says **Edinburgh 45 miles**. A car's trip computer is set to kilometres.",
      "Roughly how many kilometres is that? Is a mile longer or shorter than a kilometre? Try it before you read on."),
    R("Multiplying by fractions",
      "8/5 of 30 = 30 ÷ 5 × 8 = 48.",
      qq=num("m8u15s1t01", "5/8 of 40?", 25, "", "25.")),
    I("Miles and kilometres",
      "A **mile** is longer than a **kilometre**: **5 miles ≈ 8 km**.",
      "Kilometres → miles: **× 5/8** (÷ 8 × 5). Miles → kilometres: **× 8/5** (÷ 5 × 8).",
      "Edinburgh: 45 × 8/5 = **72 km**.",
      table=[["miles", "5", "10", "25", "50"], ["km", "8", "16", "40", "80"]]),
    I("Checking with sense",
      "The number of kilometres is always **bigger** than the number of miles for the same distance (about 1.6 times).",
      "Speeds convert the same way: 50 mph ≈ 80 km/h."),
    Y("Convert",
      num("m8u15s1t02", "Convert 64 km to miles.", 40, "÷ 8 × 5.", "40.")),
    M("How do I convert between miles and km?",
      "Remember 5 miles ≈ 8 km.",
      "Miles → km: divide by 5, multiply by 8.",
      "Km → miles: divide by 8, multiply by 5.",
      "Check: km should be the bigger number."),
    W("Km to miles",
      "Convert 120 km to miles.",
      [("120 ÷ 8 = 15", ""), ("15 × 5 = 75", "")],
      "75 miles"),
    W("Which is further?",
      "Which is further: 30 miles or 45 km?",
      [("30 miles = 48 km", ""), ("48 > 45", "")],
      "30 miles"),
    W("Speed",
      "A speed limit is 70 mph. In km/h?",
      [("70 ÷ 5 × 8 = 112", "")],
      "112 km/h"),
    W("Not a multiple",
      "Convert 13 miles to km.",
      [("13 × 1.6 = 20.8", "8/5 = 1.6")],
      "20.8 km"),
    Y("Compare",
      mcq("m8u15s1t03", "Further: 100 km or 70 miles?", [("70 miles (112 km)", True, ""), ("100 km", False, "")], "", "")),
    ER("Wrong fraction",
       "Convert 40 miles to km.",
       ["40 × 5/8 = 25 km"],
       0,
       "Km must be bigger: use × 8/5 → 64 km.",
       [("40 × 8/5 = 64 km", "")],
       "Find the first wrong line.", id="m8u15s1t04"),
    X("Using the wrong fraction",
      "Check that km is the larger number."),
    T("Real life",
      "The UK, USA and Liberia use miles; most other countries use km. Marathons are 26.2 miles ≈ 42 km."),
    K("What to remember",
      "5 miles ≈ 8 km.",
      "Miles → km × 8/5; km → miles × 5/8.",
      "Km is about 1.6 times the miles.",
      "Speeds: mph ↔ km/h the same way."),
    stops=[
        (0, num("m8u15s1k01", "5 miles is about 8 km. A road sign says: Edinburgh, 45 miles. How many kilometres is that?", 72, "How many lots of 5 miles are in 45 miles?", "45 ÷ 5 = 9, and 9 × 8 = 72 km.", errs=[(28.125, "That is 45 ÷ 8 × 5. A mile is longer than a kilometre, so the number of kilometres is bigger.")])),
        (4, num("m8u15s1k02", "5 miles is about 8 km. How many kilometres is 15 miles?", 24, "How many lots of 5 miles are in 15 miles?", "15 ÷ 5 = 3, and 3 × 8 = 24 km.", errs=[(9.375, "That is 15 ÷ 8 × 5. A mile is longer than a kilometre, so the number of kilometres is bigger.")])),
        (9, num("m8u15s1k03", "8 km is about 5 miles. How many miles is 200 km?", 125, "How many lots of 8 km are in 200 km?", "200 ÷ 8 = 25, and 25 × 5 = 125 miles.", errs=[(320, "That is 200 ÷ 5 × 8. A mile is longer than a kilometre, so the number of miles is smaller.")])),
        (14, mcq("m8u15s1k04", "Quick check: longer?", [("1 mile", True, ""), ("1 km", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u15s1r01", "20 miles in km?", 32, "", "32.", obj="O1"),
            num("m8u15s1r02", "48 km in miles?", 30, "", "30.", obj="O1"),
            num("m8u15s1r03", "100 miles in km?", 160, "", "160.", obj="O1"),
            num("m8u15s1r04", "400 km in miles?", 250, "", "250.", obj="O1"),
            num("m8u15s1r05", "35 miles in km?", 56, "", "56.", obj="O1"),
            num("m8u15s1r06", "24 km in miles?", 15, "", "15.", obj="O1"),
            mcq("m8u15s1r07", "Further: 60 km or 40 miles?", [("40 miles", True, "64 km."), ("60 km", False, "")], "", "", obj="O1"),
            num("m8u15s1r08", "30 mph in km/h?", 48, "", "48.", obj="O1"),
        ],
        "prac": [
            num("m8u15s1p01", "A 10 km run in miles?", 6.25, "", "6.25.", obj="O1"),
            num("m8u15s1p02", "7 miles in km?", 11.2, "", "11.2.", obj="O1"),
            mcq("m8u15s1p03", "Order shortest first: 50 km, 35 miles, 52 km", [("50 km, 52 km, 35 miles", True, "35 miles = 56 km."), ("35 miles, 50 km, 52 km", False, "")], "", "", obj="O1"),
            num("m8u15s1p04", "A car uses 1 litre per 12 km. Litres for 75 miles?", 10, "75 miles = 120 km.", "10.", obj="O1"),
            explain("m8u15s1p05", "Explain how to check an answer when converting 25 miles to km.", [("km bigger / about 1.6 times", ["bigger|larger|more|1\\.6|40"])], 1, "The km value must be bigger than the miles value – about 1.6 times: 25 miles ≈ 40 km.", "", obj="O1"),
            num("m8u15s1p06", "A flight of 2400 km. Miles?", 1500, "", "1500.", obj="O1"),
            num("m8u15s1p07", "Speed 90 km/h in mph?", 56.25, "", "56.25.", obj="O1"),
            mcq("m8u15s1p08", "1 km ≈ ? miles", [("0.625", True, ""), ("1.6", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m8u15s1a01", "* Advanced. A cyclist rides 24 km in 1 h 30 min. Speed in mph?", 10, "15 miles ÷ 1.5 h.", "10.", diff="H", obj="O1"),
            num("m8u15s1a02", "* Advanced. A marathon is 26.2 miles. In km (1 d.p.)?", 41.9, "", "41.9.", tol=0.05, diff="H", obj="O1"),
            explain("m8u15s1a03", "* Advanced. Why do conversions with 5 miles ≈ 8 km give approximate answers?", [("ratio is approximate / 1.609", ["approximate|1\\.609|rounded|not exact|about"])], 1, "1 mile is actually about 1.609 km, so 5 : 8 is a rounded ratio.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m8u15s1m01", "10 miles in km?", 16, "", "16.", obj="O1"),
            num("m8u15s1m02", "16 km in miles?", 10, "", "10.", obj="O1"),
            num("m8u15s1m03", "50 miles in km?", 80, "", "80.", obj="O1"),
            num("m8u15s1m04", "80 km in miles?", 50, "", "50.", obj="O1"),
            num("m8u15s1m05", "2.5 miles in km?", 4, "", "4.", obj="O1"),
            num("m8u15s1m06", "56 km in miles?", 35, "", "35.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 15.2 The area of a parallelogram and a trapezium
# =====================================================================================================
NOTES[(15, "15.2")] = L(
    H("Garden beds",
      "A garden has a flower bed shaped like a **parallelogram** and a lawn shaped like a **trapezium** (two parallel sides of different lengths).",
      "How could you find their areas using only rectangles and triangles? Think about it before you read on."),
    R("Rectangles and triangles",
      "Rectangle: length × width. Triangle: ½ × base × height.",
      qq=num("m8u15s2t01", "Triangle base 8 cm, height 5 cm. Area?", 20, "", "20.")),
    I("Parallelogram: A = bh",
      "Cut a right-angled triangle off one end of a parallelogram and slide it to the other end: you get a **rectangle** with the same base and height.",
      "So **A = b × h**, where h is the **perpendicular** height (not the slanting side).",
      fig=SH([[0, 0], [7, 0], [9, 3], [2, 3]], s=["b = 7 cm", "", "", ""], v=["", "", "", ""])),
    I("Trapezium: A = ½(a + b)h",
      "Two identical trapezia fit together (one turned upside-down) to make a parallelogram with base (a + b) and height h.",
      "So one trapezium has **A = ½(a + b)h**: add the parallel sides, halve, multiply by the height.",
      table=[["Shape", "Formula"], ["parallelogram", "A = bh"], ["trapezium", "A = ½(a + b)h"]]),
    Y("Parallelogram",
      num("m8u15s2t02", "Parallelogram base 9 cm, perpendicular height 4 cm. Area?", 36, "", "36.")),
    M("How do I find these areas?",
      "Identify the base (or parallel sides) and the perpendicular height.",
      "Ignore slanting sides.",
      "Use A = bh or A = ½(a + b)h.",
      "Give the units squared."),
    W("Trapezium",
      "Parallel sides 6 cm and 10 cm, height 5 cm.",
      [("½(6 + 10) × 5", ""), ("8 × 5 = 40", "")],
      "40 cm²"),
    W("Ignore the slant",
      "Parallelogram base 12 m, slant side 7 m, perpendicular height 5 m.",
      [("A = 12 × 5", "slant not used")],
      "60 m²"),
    W("Find a height",
      "A parallelogram has area 54 cm² and base 9 cm. Height?",
      [("54 = 9h", ""), ("h = 6", "")],
      "6 cm"),
    W("Missing side",
      "A trapezium has area 63 cm², height 7 cm and one parallel side 4 cm. The other?",
      [("63 = ½(4 + b) × 7", ""), ("18 = 4 + b", ""), ("b = 14", "")],
      "14 cm"),
    Y("Trapezium",
      num("m8u15s2t03", "Parallel sides 3 m and 9 m, height 4 m. Area?", 24, "", "24.")),
    ER("Used the slanting side",
       "Parallelogram base 10 cm, slant 6 cm, height 5 cm.",
       ["A = 10 × 6 = 60 cm²"],
       0,
       "Use the PERPENDICULAR height: 10 × 5 = 50 cm².",
       [("A = 10 × 5 = 50 cm²", "")],
       "Find the first wrong line.", id="m8u15s2t04"),
    X("Slant height",
      "Height must be at right angles to the base."),
    T("Real life",
      "Roof panels, ramps and field plots are often trapezia; builders use ½(a + b)h to order materials."),
    K("What to remember",
      "Parallelogram A = bh.",
      "Trapezium A = ½(a + b)h.",
      "Always the perpendicular height.",
      "Rearrange to find a missing length."),
    stops=[
        (0, mcq("m8u15s2k01", "Before you go on: a parallelogram can be rearranged into …", [("a rectangle", True, ""), ("a circle", False, "")], "", "")),
        (4, num("m8u15s2k02", "Parallelogram b = 7, h = 3. Area?", 21, "", "21.")),
        (9, num("m8u15s2k03", "Trapezium a = 5, b = 7, h = 2. Area?", 12, "", "12.")),
        (14, num("m8u15s2k04", "Quick check: parallelogram area 40, base 8. Height?", 5, "", "5.")),
    ],
    practice={
        "req": [
            num("m8u15s2r01", "Parallelogram b 6, h 5?", 30, "", "30.", obj="O2"),
            num("m8u15s2r02", "Parallelogram b 11, h 4?", 44, "", "44.", obj="O2"),
            num("m8u15s2r03", "Trapezium 4 and 8, h 3?", 18, "", "18.", obj="O2"),
            num("m8u15s2r04", "Trapezium 5 and 9, h 6?", 42, "", "42.", obj="O2"),
            num("m8u15s2r05", "Parallelogram b 2.5, h 8?", 20, "", "20.", obj="O2"),
            num("m8u15s2r06", "Trapezium 3.5 and 6.5, h 4?", 20, "", "20.", obj="O2"),
            num("m8u15s2r07", "Parallelogram area 72, h 8. Base?", 9, "", "9.", obj="O2"),
            mcq("m8u15s2r08", "Trapezium formula?", [("½(a + b)h", True, ""), ("abh", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m8u15s2p01", "Trapezium area 45, parallel sides 7 and 8. Height?", 6, "", "6.", obj="O2"),
            num("m8u15s2p02", "Trapezium area 30, h 5, one side 4. Other side?", 8, "", "8.", obj="O2"),
            num("m8u15s2p03", "Parallelogram b 15 m, slant 9 m, h 7 m. Area?", 105, "", "105.", obj="O2"),
            explain("m8u15s2p04", "Explain why the area of a trapezium is ½(a + b)h.", [("two trapezia make a parallelogram", ["two|double|parallelogram"]), ("base a + b, halve", ["a ?\\+ ?b|half|halve"])], 2, "Two copies make a parallelogram with base a + b and height h, area (a + b)h; one trapezium is half of that.", "", obj="O2"),
            num("m8u15s2p05", "A trapezium lawn: parallel sides 12 m and 18 m, 10 m apart. Turf costs $4 per m². Cost ($)?", 600, "150 m².", "600.", obj="O2"),
            num("m8u15s2p06", "A parallelogram and a rectangle 6 × 4 have equal area. The parallelogram's base is 8. Height?", 3, "", "3.", obj="O2"),
            num("m8u15s2p07", "Trapezium 20 cm and 30 cm, height 0.5 m. Area (cm²)?", 1250, "h = 50 cm.", "1250.", obj="O2"),
            mcq("m8u15s2p08", "A square is a parallelogram. Does A = bh work for it?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u15s2a01", "* Advanced. A trapezium has height 6 and area 48; one parallel side is twice the other. Longer side?", 32 / 3, "½(x + 2x)6 = 48 → x = 16/3.", "32/3 ≈ 10.67.", tol=0.01, diff="VH", obj="O2"),
            num("m8u15s2a02", "* Advanced. A parallelogram has sides 10 cm and 6 cm. The height onto the 10 cm side is 4.8 cm. Height onto the 6 cm side?", 8, "Area 48.", "8.", diff="VH", obj="O2"),
            explain("m8u15s2a03", "* Advanced. Show that A = ½(a + b)h gives the area of a rectangle when a = b.", [("½(2a)h = ah", ["2a|ah|a ?× ?h|length × width"])], 1, "If a = b, ½(a + a)h = ½(2a)h = ah, the rectangle formula.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m8u15s2m01", "Parallelogram 5 × 4?", 20, "", "20.", obj="O2"),
            num("m8u15s2m02", "Trapezium 2 and 6, h 5?", 20, "", "20.", obj="O2"),
            num("m8u15s2m03", "Parallelogram 9 × 3?", 27, "", "27.", obj="O2"),
            num("m8u15s2m04", "Trapezium 10 and 4, h 2?", 14, "", "14.", obj="O2"),
            num("m8u15s2m05", "Parallelogram area 35, b 7. h?", 5, "", "5.", obj="O2"),
            num("m8u15s2m06", "Trapezium 1 and 3, h 1?", 2, "", "2.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 15.3 Calculating the volume of triangular prisms
# =====================================================================================================
NOTES[(15, "15.3")] = L(
    H("Tent",
      "A ridge tent is a **triangular prism**: its end is a triangle 2 m wide and 1.5 m high, and it is 3 m long.",
      "How much air is inside? Try it before you read on."),
    R("Cuboids",
      "Volume of a cuboid = l × w × h.",
      qq=num("m8u15s3t01", "Cuboid 5 cm × 3 cm × 2 cm. Volume?", 30, "", "30.")),
    I("Prisms",
      "A **prism** has the same **cross-section** all along its length. Volume = **area of cross-section × length**.",
      "A cuboid fits this: cross-section w × h, times l.",
      "For a **triangular prism**: V = ½ × b × h × l.",
      fig=SOLID("triprism", a="2 m", b="1.5 m", c="3 m")),
    I("The tent",
      "Cross-section area = ½ × 2 × 1.5 = 1.5 m². Volume = 1.5 × 3 = **4.5 m³**.",
      "Units: cm³, m³. 1 litre = 1000 cm³."),
    Y("Prism",
      num("m8u15s3t02", "Cross-section 12 cm², length 10 cm. Volume?", 120, "", "120.")),
    M("How do I find the volume of a triangular prism?",
      "Find the triangle's base and perpendicular height.",
      "Area of cross-section = ½ × b × h.",
      "Multiply by the length of the prism.",
      "Write cubic units."),
    W("Wedge",
      "Triangle base 6 cm, height 4 cm, length 15 cm.",
      [("A = ½ × 6 × 4 = 12", ""), ("V = 12 × 15 = 180", "")],
      "180 cm³"),
    W("Right-angled triangle",
      "A ramp's end is a right-angled triangle with legs 0.5 m and 2 m; the ramp is 1.2 m wide.",
      [("A = ½ × 2 × 0.5 = 0.5", ""), ("V = 0.5 × 1.2 = 0.6", "")],
      "0.6 m³"),
    W("Find the length",
      "A prism has volume 210 cm³ and cross-section ½ × 5 × 6. Length?",
      [("A = 15", ""), ("210 ÷ 15 = 14", "")],
      "14 cm"),
    W("Litres",
      "A trough is a triangular prism: end base 40 cm, height 30 cm, length 150 cm. Capacity in litres?",
      [("A = 600 cm²", ""), ("V = 90 000 cm³", ""), ("÷ 1000 = 90 L", "")],
      "90 litres"),
    Y("Missing length",
      num("m8u15s3t03", "Volume 96 cm³, cross-section 8 cm². Length?", 12, "", "12.")),
    ER("Forgot the half",
       "Triangular prism: triangle base 8, height 5, length 10.",
       ["V = 8 × 5 × 10 = 400"],
       0,
       "The cross-section is a TRIANGLE: ½ × 8 × 5 = 20, so V = 200.",
       [("A = 20", ""), ("V = 200", "")],
       "Find the first wrong line.", id="m8u15s3t04"),
    X("Forgetting the half",
      "Triangle area needs ½."),
    T("Real life",
      "Tents, roof spaces, chocolate bar boxes and water troughs are triangular prisms."),
    K("What to remember",
      "Prism volume = cross-section area × length.",
      "Triangle cross-section = ½bh.",
      "Rearrange to find a missing length.",
      "1 litre = 1000 cm³."),
    stops=[
        (0, num("m8u15s3k01", "A tent is a triangular prism, 3 m long. Its end is a triangle 2 m wide and 1.5 m high. What is the volume of the tent, in m³?", 4.5, "First find the area of the triangle at the end.", "2 × 1.5 ÷ 2 = 1.5 m², and 1.5 × 3 = 4.5 m³.", errs=[(9, "That is a cuboid. The end is a triangle, so take half.")])),
        (4, num("m8u15s3k02", "A prism has a cross-section of 5 m² and a length of 4 m. What is its volume, in m³?", 20, "Volume = area of the cross-section × length.", "5 × 4 = 20 m³.", errs=[(10, "Do not halve it: 5 m² is the whole cross-section already.")])),
        (9, num("m8u15s3k03", "Triangle 4 × 3 (b × h), length 10. V?", 60, "", "The triangle is 4 × 3 ÷ 2 = 6, and 6 × 10 = 60.")),
        (14, num("m8u15s3k04", "Quick check: 5000 cm³ in litres?", 5, "", "1 litre is 1000 cm³: 5000 ÷ 1000 = 5 litres.")),
    ],
    practice={
        "req": [
            num("m8u15s3r01", "Triangle b 6, h 2; length 5. V?", 30, "", "30.", obj="O3"),
            num("m8u15s3r02", "Triangle b 10, h 4; length 7. V?", 140, "", "140.", obj="O3"),
            num("m8u15s3r03", "Cross-section 9 cm², length 8 cm. V?", 72, "", "72.", obj="O3"),
            num("m8u15s3r04", "Triangle b 3, h 3; length 4. V?", 18, "", "18.", obj="O3"),
            num("m8u15s3r05", "V 150, cross-section 10. Length?", 15, "", "15.", obj="O3"),
            num("m8u15s3r06", "Triangle b 1.2 m, h 0.5 m; length 2 m. V (m³)?", 0.6, "", "0.6.", obj="O3"),
            mcq("m8u15s3r07", "A prism has …", [("the same cross-section throughout", True, ""), ("a point at the top", False, "")], "", "", obj="O3"),
            num("m8u15s3r08", "2500 cm³ in litres?", 2.5, "", "2.5.", obj="O3"),
        ],
        "prac": [
            num("m8u15s3p01", "Triangular prism V 180 cm³, length 12 cm, triangle base 6 cm. Triangle height?", 5, "Cross-section 15.", "5.", obj="O3"),
            num("m8u15s3p02", "A box of chocolate: triangle sides with base 4 cm and height 3.5 cm; length 20 cm. V?", 140, "", "140.", obj="O3"),
            num("m8u15s3p03", "A shed roof space: triangle base 3 m, height 1.2 m; length 4 m. V (m³)?", 7.2, "", "7.2.", obj="O3"),
            explain("m8u15s3p04", "Explain why the volume of a prism is the cross-section area × length.", [("layers / slices of the cross-section", ["layer|slice|stack|each cm|same shape"])], 1, "The prism is made of identical slices of the cross-section; each 1 unit thick slice has volume equal to the area, and there are 'length' slices.", "", obj="O3"),
            num("m8u15s3p05", "A trough: triangle base 50 cm, height 40 cm; length 2 m. Capacity (L)?", 200, "1000 × 200 = 200 000 cm³.", "200.", obj="O3"),
            num("m8u15s3p06", "Cube of side 4 cut along a diagonal of a face into two prisms. Volume of one?", 32, "", "32.", obj="O3"),
            mcq("m8u15s3p07", "Doubling the length of a prism … the volume", [("doubles", True, ""), ("quadruples", False, "")], "", "", obj="O3"),
            num("m8u15s3p08", "Prism with right-triangle end (legs 5 and 12) and length 10. V?", 300, "", "300.", obj="O3"),
        ],
        "adv": [
            num("m8u15s3a01", "* Advanced. A tent has volume 6 m³ and length 4 m. Its end triangle has base 2 m. Height (m)?", 1.5, "", "1.5.", diff="H", obj="O3"),
            num("m8u15s3a02", "* Advanced. A prism has a trapezium cross-section (parallel sides 3 and 5, height 2) and length 10. V?", 80, "", "80.", diff="H", obj="O3"),
            explain("m8u15s3a03", "* Advanced. If you double the base and the height of the triangle, what happens to the prism's volume? Explain.", [("× 4", ["4|four|quadruple"])], 1, "The cross-section area is multiplied by 2 × 2 = 4, so the volume is 4 times larger.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m8u15s3m01", "Triangle 2 × 2, length 10?", 20, "", "20.", obj="O3"),
            num("m8u15s3m02", "Cross-section 6, length 6?", 36, "", "36.", obj="O3"),
            num("m8u15s3m03", "Triangle 8 × 3, length 2?", 24, "", "24.", obj="O3"),
            num("m8u15s3m04", "V 50, cross-section 5. Length?", 10, "", "10.", obj="O3"),
            num("m8u15s3m05", "3000 cm³ in litres?", 3, "", "3.", obj="O3"),
            num("m8u15s3m06", "Triangle 5 × 4, length 3?", 30, "", "30.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 15.4 Surface area of triangular prisms and pyramids
# =====================================================================================================
NOTES[(15, "15.4")] = L(
    H("Wrapping a gift",
      "A gift box is a triangular prism. You want to know how much card is needed to make it.",
      "How many faces does it have? What shapes are they? Think about it before you read on."),
    R("Nets",
      "A net is a 2D shape that folds to make a 3D solid.",
      qq=num("m8u15s4t01", "How many faces does a triangular prism have?", 5, "", "5.")),
    I("Surface area of a triangular prism",
      "**Surface area** = total area of all faces. A triangular prism has **2 triangles + 3 rectangles**.",
      "Example: right-triangle ends with sides 3, 4, 5 cm; length 10 cm.",
      table=[["Face", "Area (cm²)"], ["2 triangles", "2 × ½ × 3 × 4 = 12"], ["rectangle 3 × 10", "30"], ["rectangle 4 × 10", "40"], ["rectangle 5 × 10", "50"], ["total", "132"]]),
    I("Pyramids",
      "A **pyramid** has a base and triangular faces meeting at a point. A square-based pyramid has 1 square + 4 identical triangles; a triangular-based pyramid (tetrahedron) has 4 triangles.",
      "Use the **slant height** of each triangular face (its own height), not the height of the pyramid.",
      "Square base 6 cm, slant height 5 cm: 36 + 4 × ½ × 6 × 5 = **96 cm²**."),
    Y("Pyramid",
      num("m8u15s4t02", "Square-based pyramid: base 4 cm, triangle heights 6 cm. Surface area?", 64, "16 + 4 × 12.", "64.")),
    M("How do I find the surface area of a prism or pyramid?",
      "Sketch the net or list the faces.",
      "Find the area of each face (triangles need ½bh).",
      "Group identical faces.",
      "Add them all; units squared."),
    W("Isosceles prism",
      "Ends: isosceles triangle base 6 cm, height 4 cm, sloping sides 5 cm. Length 12 cm.",
      [("triangles: 2 × 12 = 24", ""), ("rectangles: 6×12 + 5×12 + 5×12 = 192", ""), ("total 216", "")],
      "216 cm²"),
    W("Tetrahedron",
      "All four faces are triangles with base 6 cm and height 5.2 cm.",
      [("one face: ½ × 6 × 5.2 = 15.6", ""), ("× 4 = 62.4", "")],
      "62.4 cm²"),
    W("Open box",
      "A tent with no floor: ends triangles base 2 m, height 1.5 m; sides 1.8 m × 3 m each.",
      [("ends: 2 × 1.5 = 3", ""), ("sides: 2 × 5.4 = 10.8", ""), ("no floor: 13.8", "")],
      "13.8 m²"),
    W("Rectangle-based pyramid",
      "Base 8 × 6. Triangles on the 8 sides have height 5; on the 6 sides, height 5.7.",
      [("base 48", ""), ("2 × ½ × 8 × 5 = 40", ""), ("2 × ½ × 6 × 5.7 = 34.2", ""), ("total 122.2", "")],
      "122.2"),
    Y("Prism",
      num("m8u15s4t03", "Triangular prism: triangles area 6 each; rectangles 20, 25, 15. Surface area?", 72, "", "72.")),
    ER("Only one triangle",
       "Prism: triangles ½ × 4 × 3; rectangles 40, 30, 50.",
       ["6 + 40 + 30 + 50 = 126"],
       0,
       "There are TWO triangular ends: 12 + 120 = 132.",
       [("2 × 6 + 120 = 132", "")],
       "Find the first wrong line.", id="m8u15s4t04"),
    X("Missing faces",
      "Count faces from a net: prism 5, square pyramid 5, tetrahedron 4."),
    T("Real life",
      "Packaging designers minimise card (surface area) for a given volume; pyramid roofs need tiles for each face."),
    K("What to remember",
      "Surface area = sum of all face areas.",
      "Triangular prism: 2 triangles + 3 rectangles.",
      "Pyramid: base + triangles (use slant heights).",
      "A net helps you not miss a face."),
    stops=[
        (0, mcq("m8u15s4k01", "Before you go on: faces of a triangular prism?", [("2 triangles, 3 rectangles", True, ""), ("3 triangles, 2 rectangles", False, "")], "", "")),
        (4, num("m8u15s4k02", "Faces of a square-based pyramid?", 5, "", "5.")),
        (9, num("m8u15s4k03", "Square base 6, slant 5. Surface area?", 96, "", "96.")),
        (14, num("m8u15s4k04", "Quick check: faces of a tetrahedron?", 4, "", "4.")),
    ],
    practice={
        "req": [
            num("m8u15s4r01", "Prism: triangle 3-4-5 ends, length 2. Surface area?", 36, "12 + 6 + 8 + 10.", "36.", obj="O4"),
            num("m8u15s4r02", "Square pyramid base 10, slant 8?", 260, "", "260.", obj="O4"),
            num("m8u15s4r03", "Tetrahedron, each face 9 cm²?", 36, "", "36.", obj="O4"),
            num("m8u15s4r04", "Square pyramid base 2, slant 3?", 16, "", "16.", obj="O4"),
            num("m8u15s4r05", "Prism: triangle area 10; rectangles 30, 30, 40?", 120, "", "120.", obj="O4"),
            num("m8u15s4r06", "Edges of a triangular prism?", 9, "", "9.", obj="O4"),
            num("m8u15s4r07", "Vertices of a square-based pyramid?", 5, "", "5.", obj="O4"),
            mcq("m8u15s4r08", "Pyramid faces use …", [("slant height", True, ""), ("vertical height", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            num("m8u15s4p01", "Prism: ends isosceles base 8, height 3, slopes 5; length 10. Surface area?", 204, "24 + 80 + 100.", "204.", obj="O4"),
            num("m8u15s4p02", "Prism: ends 6-8-10 right triangle; length 5. Surface area?", 168, "48 + 120.", "168.", obj="O4"),
            num("m8u15s4p03", "Square pyramid surface area 85, base 5. Slant height?", 6, "25 + 10s = 85.", "6.", obj="O4"),
            explain("m8u15s4p04", "Why should you use the slant height, not the vertical height, for a pyramid's triangular faces?", [("triangle's own height lies on the face", ["face|slant|triangle's height|on the face|perpendicular"])], 1, "The area of each triangular face needs that triangle's own perpendicular height, which runs along the face (the slant height).", "", obj="O4"),
            num("m8u15s4p05", "Card costs $0.02 per cm². Prism surface area 132 cm². Cost ($)?", 2.64, "", "2.64.", obj="O4"),
            num("m8u15s4p06", "Tent with floor: ends ½ × 2 × 1.5 each, sides 1.8 × 3 each, floor 2 × 3. Surface area?", 19.8, "", "19.8.", obj="O4"),
            mcq("m8u15s4p07", "Which has more faces?", [("triangular prism (5)", True, ""), ("tetrahedron (4)", False, "")], "", "", obj="O4"),
            num("m8u15s4p08", "Prism equilateral ends side 4, height 3.5; length 6. Surface area?", 86, "14 + 72.", "86.", obj="O4"),
        ],
        "adv": [
            num("m8u15s4a01", "* Advanced. A cube of side 6 has a square pyramid (slant 5) placed on top. Total outside surface area?", 240, "5 × 36 + 4 × 15.", "240.", diff="VH", obj="O4"),
            num("m8u15s4a02", "* Advanced. A triangular prism with right-triangle ends (3, 4, 5) has surface area 192. Length?", 15, "12 + 12L = 192.", "15.", diff="VH", obj="O4"),
            explain("m8u15s4a03", "* Advanced. Two prisms have the same volume. Must they have the same surface area? Explain.", [("no", ["\\bno\\b|not"]), ("example / shape matters", ["example|long|thin|different|shape"])], 2, "No – a long thin prism and a short wide one can hold the same volume but use different amounts of card.", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m8u15s4m01", "Square pyramid base 4, slant 5?", 56, "", "56.", obj="O4"),
            num("m8u15s4m02", "Tetrahedron faces 5 cm² each?", 20, "", "20.", obj="O4"),
            num("m8u15s4m03", "Prism triangles 4 each; rectangles 10, 10, 12?", 40, "", "40.", obj="O4"),
            num("m8u15s4m04", "Faces of a square-based pyramid that are triangles?", 4, "", "4.", obj="O4"),
            num("m8u15s4m05", "Square pyramid base 3, slant 2?", 21, "", "21.", obj="O4"),
            num("m8u15s4m06", "Faces of a triangular prism that are rectangles?", 3, "", "3.", obj="O4"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): a double number line built on 5 miles ≈ 8 km; parallelograms and trapeziums with their given
# sides and a dashed height ('?' for the asked measure); triangular prisms and square pyramids with the given lengths.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs


def MK(v, unit):
    """v in 'miles' or 'km' on a 5 miles ≈ 8 km double number line"""
    mi = v if unit == "miles" else v * 5 / 8
    mx = max(mi, 5) * 1.12
    top = [[0, "0"], [5, "5 miles"]] + ([[mi, f"{v:g} miles" if unit == "miles" else "?"]] if abs(mi - 5) > 0.3 else [])
    bot = [[0, "0"], [5, "8 km"]] + ([[mi, "?" if unit == "miles" else f"{v:g} km"]] if abs(mi - 5) > 0.3 else [])
    return {"kind": "dnl", "max": mx, "top": top, "bot": bot, "names": ["miles", "km"]}


def PARA(b, h, slant=None):
    return {"kind": "shape", "pts": [[0, 0], [5, 0], [6.5, 3], [1.5, 3]], "s": [b, slant or "", "", ""], "alt": {"v": 3, "t": h}}


def TRAP(a, b, h):
    return {"kind": "shape", "pts": [[0, 0], [7, 0], [5, 3], [1.5, 3]], "s": [b, "", a, ""], "alt": {"v": 3, "t": h}}


def PRISM(b, h, l):
    return {"kind": "solid", "solid": "triprism", "labels": {"a": b, "h": h, "l": l}}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(?:A |An )?(?:[\w ]+ of )?([\d.,  ]+) (miles|km)(?: run)? in (km|miles)\?$", p) or _re.match(r"^(?:A \d+ km run|A flight of ([\d  ]+) (km))\. Miles\?$", p)
    if m and m[1]: return MK(float(m[1].replace(" ", "").replace(" ", "").replace(",", "")), m[2])
    if p.startswith("A 10 km run in miles"): return MK(10, "km")
    m = _re.match(r"^Parallelogram (?:b )?([\d.]+),? (?:h |× )([\d.]+)\?$", p)
    if m: return PARA(m[1], m[2])
    m = _re.match(r"^Parallelogram area (\d+), (?:h (\d+)\. Base|b (\d+)\. h)\?$", p)
    if m: return PARA("?", m[2]) | {"note": f"area {m[1]}"} if m[2] else PARA(m[3], "?") | {"note": f"area {m[1]}"}
    m = _re.match(r"^Trapezium ([\d.]+) and ([\d.]+), h ([\d.]+)\?$", p)
    if m: return TRAP(m[1], m[2], m[3])
    m = _re.match(r"^Trapezium area (\d+), parallel sides (\d+) and (\d+)\. Height\?$", p)
    if m: return TRAP(m[2], m[3], "?") | {"note": f"area {m[1]}"}
    m = _re.match(r"^Triangle (?:b )?([\d.]+ ?m?),? (?:h |× )([\d.]+ ?m?); length ([\d.]+ ?m?)\. V", p) or _re.match(r"^Triangle ([\d.]+) × ([\d.]+), length ([\d.]+)\?$", p)
    if m: return PRISM(m[1], m[2], m[3])
    m = _re.match(r"^Square pyramid base ([\d.]+), slant ([\d.]+)\?$", p)
    if m: return {"kind": "row", "items": [{"kind": "solid3", "shape": "pyramid", "n": 4}], "caps": [f"square base {m[1]}, slant height {m[2]}"]}
    return None


add_figs(NOTES, {
    "m8u15s1r08": MK(30, "miles") | {"names": ["mph", "km/h"]}, "m8u15s1p07": MK(90, "km") | {"names": ["mph", "km/h"]}, "m8u15s1a02": MK(26.2, "miles"),
    "m8u15s1p04": MK(75, "miles"), "m8u15s1p05": MK(25, "miles"), "m8u15s1r07": MK(40, "miles"), "m8u15s1p03": MK(35, "miles"),
    "m8u15s2p02": TRAP("4", "?", "5") | {"note": "area 30"}, "m8u15s2p03": PARA("15 m", "7 m", "9 m"), "m8u15s2p05": TRAP("12 m", "18 m", "10 m"),
    "m8u15s2p06": PARA("8", "?"), "m8u15s2p07": TRAP("20 cm", "30 cm", "0.5 m"), "m8u15s2p04": TRAP("a", "b", "h"),
    "m8u15s3p01": PRISM("6 cm", "?", "12 cm"), "m8u15s3p02": PRISM("4 cm", "3.5 cm", "20 cm"), "m8u15s3p03": PRISM("3 m", "1.2 m", "4 m"),
    "m8u15s3p05": PRISM("50 cm", "40 cm", "2 m"), "m8u15s3p08": PRISM("5", "12", "10"), "m8u15s3a01": PRISM("2 m", "?", "4 m"),
    "m8u15s4r01": PRISM("4", "3", "2"), "m8u15s4p02": PRISM("8", "6", "5"), "m8u15s4p01": PRISM("8", "3", "10"),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"cuboid ([\d.]+) cm by ([\d.]+) cm by ([\d.]+) cm", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": f"{m[1]} cm", "b": f"{m[2]} cm", "c": f"{m[3]} cm"}}
    m = _re.search(r"equilateral triangle cross-section with sides (\d+) cm\. It is (\d+) cm long", p)
    if m: return PRISM(f"{m[1]} cm", "", f"{m[2]} cm")
    m = _re.search(r"triangle end with base (\d+) cm and height (\d+) cm\. The prism is (\d+) cm long|triangle has base (\d+) cm and height (\d+) cm, and the tent is (\d+) cm long", p)
    if m: a, h, l = [x for x in m.groups() if x]; return PRISM(f"{a} cm", f"{h} cm", f"{l} cm")
    m = _re.search(r"volume (\d+) cm³\. Its triangular cross-section has base (\d+) cm and height (\d+) cm", p)
    if m: return PRISM(f"{m[2]} cm", f"{m[3]} cm", "?") | {"note": f"volume {m[1]} cm³"}
    m = _re.search(r"(?:rides|run|Change) ([\d.]+) (km|miles)", p) or _re.search(r"speed limit is (\d+) (miles) per hour", p) or _re.search(r"change (\d+) (miles) into", p)
    if m: return MK(float(m[1]), m[2])
    m = _re.search(r"further: (\d+) miles or (\d+) km", p)
    if m: return MK(float(m[1]), "miles")
    m = _re.search(r"parallelogram with base (\d+) cm and height (\d+) cm", p)
    if m: return PARA(f"{m[1]} cm", f"{m[2]} cm")
    m = _re.search(r"parallelogram has area (\d+) cm² and base (\d+) cm", p)
    if m: return PARA(f"{m[2]} cm", "?") | {"note": f"area {m[1]} cm²"}
    m = _re.search(r"trapezium has parallel sides (\d+) cm and (\d+) cm and area (\d+) cm²", p)
    if m: return TRAP(f"{m[1]} cm", f"{m[2]} cm", "?") | {"note": f"area {m[3]} cm²"}
    m = _re.search(r"trapezium with parallel sides (\d+) m and (\d+) m, (\d+) m apart", p)
    if m: return TRAP(f"{m[1]} m", f"{m[2]} m", f"{m[3]} m")
    if "area of a trapezium is ½(a + b)h" in p: return TRAP("a", "b", "h")
    m = _re.search(r"square base (\d+) cm wide and triangular faces of height (\d+) cm", p)
    if m: return {"kind": "row", "items": [{"kind": "solid3", "shape": "pyramid", "n": 4}], "caps": [f"square base {m[1]} cm, triangle height {m[2]} cm"]}
    m = _re.search(r"cross-section area (\d+) cm² and length (\d+) cm", p)
    if m: return {"kind": "row", "items": [{"kind": "solid3", "shape": "prism", "n": 5}], "caps": [f"cross-section {m[1]} cm², length {m[2]} cm"]}
    m = _re.search(r"square-based pyramid has 5 faces|volume of a triangular prism", p)
    if m: return {"kind": "solid3", "shape": "pyramid", "n": 4} if "pyramid" in p else PRISM("b", "h", "l")
    return None


test_pic = _tpic
