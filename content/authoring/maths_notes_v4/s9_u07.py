# -*- coding: utf-8 -*-
"""Stage 9 · Unit 7 Shapes and measurements – v4 lessons (Camday's own text, numbers and questions)."""
import math
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
CI = lambda **k: dict({"kind": "circle"}, **k)
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
PI = math.pi


def d1(id, prompt, v, hint, reason, **kw):
    return num(id, prompt + " (1 d.p.)", round(v, 1), hint, reason, tol=0.051, **kw)


# =====================================================================================================
# 7.1 Circumference and area of a circle
# =====================================================================================================
NOTES[(7, "7.1")] = L(
    H("Pizza deal",
      "A pizza shop sells a **30 cm** pizza for $12, or **two 20 cm** pizzas for $13. (The sizes are diameters.)",
      "Which deal gives more pizza? Is two 20 cm pizzas really more than one 30 cm pizza? Try it before you read on."),
    R("Radius and diameter",
      "d = 2r.",
      qq=num("m9u07s1t01", "A circle has diameter 18 cm. Radius?", 9, "", "9 cm.")),
    I("The formulae",
      "**Circumference** C = πd = 2πr. **Area** A = πr². π ≈ 3.14159… (use the π key).",
      table=[["Pizza", "Radius", "Area = πr²"], ["one 30 cm", "15 cm", "≈ 706.9 cm²"], ["two 20 cm", "10 cm each", "2 × 314.2 ≈ 628.3 cm²"]],
      then=["The single 30 cm pizza has **more** pizza, and it is cheaper!"],
      fig=CI(r="r")),
    I("Working backwards and exact answers",
      "From C: d = C ÷ π. From A: r = √(A ÷ π).",
      "Answers can be left **in terms of π**: a circle of radius 5 has A = 25π cm² and C = 10π cm – this is exact.",
      "Semicircle: area = ½πr²; perimeter = ½πd + d (don't forget the straight edge)."),
    Y("Area",
      d1("m9u07s1t02", "Area of a circle with radius 6 cm, in cm²?", PI * 36, "π × 36.", "≈ 113.1.")),
    M("How do I find the circumference or area?",
      "Decide: around the edge (C) or the space inside (A)?",
      "Find r (halve the diameter if needed).",
      "C = 2πr or πd; A = πr².",
      "Round at the end; give units (cm or cm²)."),
    W("Circumference",
      "Wheel diameter 64 cm. Distance in one turn?",
      [("C = π × 64", ""), ("≈ 201.1 cm", "")],
      "201.1 cm"),
    W("Radius from area",
      "A circular rug has area 2.5 m². Radius?",
      [("r² = 2.5 ÷ π ≈ 0.7958", ""), ("r ≈ 0.89 m", "")],
      "0.89 m"),
    W("Semicircle perimeter",
      "Semicircle with diameter 10 cm.",
      [("curved: ½ × π × 10 ≈ 15.71", ""), ("+ 10 = 25.7", "")],
      "25.7 cm"),
    W("In terms of π",
      "Area of a circle with diameter 14 cm, in terms of π.",
      [("r = 7", ""), ("A = 49π", "")],
      "49π cm²"),
    Y("Diameter from C",
      d1("m9u07s1t03", "Circumference 50 cm. Diameter (cm)?", 50 / PI, "÷ π.", "≈ 15.9.")),
    ER("Used diameter in the area formula",
       "Area of a circle with diameter 8 cm.",
       ["A = π × 8² = 201.1 cm²"],
       0,
       "A = πr² uses the RADIUS: r = 4, so A = 16π ≈ 50.3 cm².",
       [("r = 4", ""), ("A = π × 16 ≈ 50.3 cm²", "")],
       "Find the first wrong line.", id="m9u07s1t04"),
    X("Diameter instead of radius in A = πr²",
      "Halve the diameter first."),
    T("Real life",
      "Running tracks, wheels, pizzas and pipes all depend on circle formulae."),
    K("What to remember",
      "C = πd = 2πr; A = πr².",
      "Halve d to get r.",
      "Reverse: d = C/π; r = √(A/π).",
      "Exact answers in terms of π."),
    stops=[
        (0, mcq("m9u07s1k01", "Before you read on: more pizza?", [("one 30 cm", True, ""), ("two 20 cm", False, "")], "", "")),
        (4, mcq("m9u07s1k02", "Area of a circle uses …", [("πr²", True, ""), ("2πr", False, "")], "", "")),
        (9, mcq("m9u07s1k03", "Radius 5: area in terms of π?", [("25π", True, ""), ("10π", False, "")], "", "")),
        (14, d1("m9u07s1k04", "Quick check: circumference of radius 3?", 6 * PI, "", "")),
    ],
    practice={
        "req": [
            d1("m9u07s1r01", "C for d = 10 cm?", 10 * PI, "", "", obj="O1"),
            d1("m9u07s1r02", "C for r = 4 cm?", 8 * PI, "", "", obj="O1"),
            d1("m9u07s1r03", "A for r = 3 cm?", 9 * PI, "", "", obj="O1"),
            d1("m9u07s1r04", "A for d = 12 cm?", 36 * PI, "", "", obj="O1"),
            mcq("m9u07s1r05", "C for r = 7, in terms of π?", [("14π", True, ""), ("49π", False, "")], "", "", obj="O1"),
            d1("m9u07s1r06", "Diameter if C = 31.4 cm?", 31.4 / PI, "", "", obj="O1"),
            d1("m9u07s1r07", "Radius if A = 100 cm²?", math.sqrt(100 / PI), "", "", obj="O1"),
            d1("m9u07s1r08", "Area of a semicircle, r = 6?", 18 * PI, "", "", obj="O1"),
        ],
        "prac": [
            d1("m9u07s1p01", "Perimeter of a semicircle, d = 20 cm?", 10 * PI + 20, "", "", obj="O1"),
            num("m9u07s1p02", "A wheel of diameter 0.7 m turns 500 times. Distance (m, nearest m)?", round(0.7 * PI * 500), "", "", tol=0.6, obj="O1"),
            d1("m9u07s1p03", "Quarter-circle area, r = 10?", 25 * PI, "", "", obj="O1"),
            explain("m9u07s1p04", "Explain why doubling the radius makes the area four times as big.", [("r² / squared", ["square|r²|r\\^2|2²"]), ("2² = 4", ["4|four"])], 2, "A = πr²: doubling r gives π(2r)² = 4πr², because the radius is squared.", "", obj="O1"),
            d1("m9u07s1p05", "A circular pond has circumference 22 m. Area (m²)?", (22 / PI / 2) ** 2 * PI, "Find r first.", "", obj="O1"),
            mcq("m9u07s1p06", "Ring between radii 3 and 5, area in terms of π?", [("16π", True, ""), ("4π", False, "")], "", "", obj="O1"),
            d1("m9u07s1p07", "A clock hand 9 cm long. Distance its tip travels in 1 hour (cm)?", 18 * PI, "", "", obj="O1"),
            mcq("m9u07s1p08", "Bigger: area of r = 4 circle or 4 × 4 square?", [("the circle (≈ 50.3)", True, ""), ("the square", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            d1("m9u07s1a01", "* Advanced. A square of side 10 cm has the largest possible circle cut from it. Waste area (cm²)?", 100 - 25 * PI, "", "", diff="H", obj="O1"),
            num("m9u07s1a02", "* Advanced. A circle's area (in cm²) equals its circumference (in cm). Radius?", 2, "πr² = 2πr.", "", diff="VH", obj="O1"),
            d1("m9u07s1a03", "* Advanced. A 400 m running track has two straights of 100 m and two semicircles. Radius of the semicircles (m)?", 100 / PI, "2πr = 200.", "", diff="VH", obj="O1"),
        ],
        "more": [
            d1("m9u07s1m01", "C for d = 5?", 5 * PI, "", "", obj="O1"),
            d1("m9u07s1m02", "A for r = 2?", 4 * PI, "", "", obj="O1"),
            mcq("m9u07s1m03", "A for r = 9 in terms of π?", [("81π", True, ""), ("18π", False, "")], "", "", obj="O1"),
            d1("m9u07s1m04", "C for r = 10?", 20 * PI, "", "", obj="O1"),
            d1("m9u07s1m05", "A for d = 2?", PI, "", "", obj="O1"),
            num("m9u07s1m06", "d = 16. r?", 8, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 7.2 Areas of compound shapes
# =====================================================================================================
NOTES[(7, "7.2")] = L(
    H("Running track field",
      "A sports field is a **rectangle 80 m by 60 m** with a **semicircle** on each short end. Grass seed costs $0.50 per m².",
      "How could you find the total area to be seeded? Think about it before you read on."),
    R("Area formulae",
      "Rectangle lw; triangle ½bh; parallelogram bh; trapezium ½(a + b)h; circle πr².",
      qq=num("m9u07s2t01", "Area of a trapezium with parallel sides 4 and 10, height 5?", 35, "", "35.")),
    I("Splitting shapes",
      "A **compound shape** is made of simpler shapes. Split it, find each area, then **add** (or **subtract** for holes and cut-outs).",
      "Field: rectangle 80 × 60 = 4800 m²; two semicircles of radius 30 make one full circle: π × 30² ≈ 2827.4 m².",
      "Total ≈ **7627.4 m²**; seed cost ≈ $3813.72."),
    I("Estimating first",
      "Estimate with simple numbers before calculating: π ≈ 3, so the circle part ≈ 3 × 900 = 2700; total ≈ 7500 m² ✓.",
      "Shapes with a part removed: area = outer shape − removed shape (e.g. a washer = big circle − small circle)."),
    Y("Add",
      num("m9u07s2t02", "An L-shape: rectangles 6 × 4 and 3 × 2 (no overlap). Area?", 30, "", "30.")),
    M("How do I find the area of a compound shape?",
      "Sketch and split it into rectangles, triangles, circles or parts of circles.",
      "Work out any missing lengths.",
      "Find each area; add or subtract.",
      "Estimate first and compare."),
    W("Subtract",
      "A 20 cm square tile has a circular hole of radius 4 cm.",
      [("400 − π × 16", ""), ("≈ 349.7", "")],
      "349.7 cm²"),
    W("Triangle on a rectangle",
      "A house end: rectangle 8 m × 5 m with a triangular roof of height 3 m.",
      [("40 + ½ × 8 × 3 = 40 + 12", "")],
      "52 m²"),
    W("Missing lengths",
      "An L-shape 10 by 8 with a 4 by 3 rectangle cut from one corner.",
      [("80 − 12", "")],
      "68"),
    W("Quarter circle",
      "A square of side 6 with a quarter circle of radius 6 inside it. Shaded area outside the quarter circle?",
      [("36 − ¼π × 36", ""), ("≈ 7.7", "")],
      "7.7"),
    Y("Washer",
      d1("m9u07s2t03", "Ring: outer radius 5, inner radius 2. Area?", 21 * PI, "π(25 − 4).", "≈ 66.0.")),
    ER("Counted the overlap twice",
       "An L-shape: a 10 × 2 strip and a 2 × 8 strip that share a 2 × 2 corner.",
       ["20 + 16 = 36"],
       0,
       "The 2 × 2 corner is counted twice: 36 − 4 = 32.",
       [("20 + 16 − 4 = 32", "")],
       "Find the first wrong line.", id="m9u07s2t04"),
    X("Double-counting overlaps",
      "Split so that pieces don't overlap."),
    T("Real life",
      "Landscapers, painters and flooring fitters calculate compound areas to order materials."),
    K("What to remember",
      "Split into simple shapes.",
      "Add pieces; subtract holes.",
      "Find missing lengths first.",
      "Estimate to check."),
    stops=[
        (0, mcq("m9u07s2k01", "Before you read on: split the field into …", [("a rectangle and a circle (two semicircles)", True, ""), ("triangles only", False, "")], "", "")),
        (4, d1("m9u07s2k02", "A sports field is a rectangle, 80 metres by 60 metres, with a semicircle on each short end. What is its area, in m²?", 4800 + 900 * PI, "The two semicircles make one circle. The short end is its diameter.", "80 × 60 + π × 30² = 4800 + 2827.4 = 7627.4 m².", errs=[(16109.7, "60 metres is the diameter of the circle, not the radius."), (6213.7, "There are two semicircles.")])),
        (9, d1("m9u07s2k03", "A square tile has sides of 20 cm. A round hole with a radius of 4 cm is cut out of it. What area of the tile is left, in cm²?", 400 - 16 * PI, "Which area do you take away from the square?", "20² − π × 4² = 400 − 50.3 = 349.7 cm².", errs=[(374.9, "2 × π × 4 is the way round the hole. Its area is π × 4²."), (450.3, "The hole is cut out. Take its area away.")])),
        (14, num("m9u07s2k04", "Quick check: 10 × 8 minus 4 × 3?", 68, "", "")),
    ],
    practice={
        "req": [
            num("m9u07s2r01", "L-shape: 8 × 3 and 4 × 5, no overlap. Area?", 44, "", "", obj="O2"),
            num("m9u07s2r02", "12 × 10 rectangle with a 2 × 3 hole. Area?", 114, "", "", obj="O2"),
            num("m9u07s2r03", "Rectangle 6 × 4 plus triangle base 6, height 2 on top. Area?", 30, "", "", obj="O2"),
            d1("m9u07s2r04", "Square 10 with a semicircle (d = 10) on one side. Area?", 100 + 12.5 * PI, "", "", obj="O2"),
            d1("m9u07s2r05", "Square 8 minus a circle of radius 2. Area?", 64 - 4 * PI, "", "", obj="O2"),
            num("m9u07s2r06", "Two triangles base 6, height 4, joined to make a kite. Area?", 24, "", "", obj="O2"),
            d1("m9u07s2r07", "Ring radii 4 and 3. Area?", 7 * PI, "", "", obj="O2"),
            num("m9u07s2r08", "A 20 × 15 garden with a 5 × 4 shed. Lawn area?", 280, "", "", obj="O2"),
        ],
        "prac": [
            d1("m9u07s2p01", "Window: rectangle 1.2 m × 1 m with a semicircle (d = 1.2 m) on top. Area (m²)?", 1.2 + 0.18 * PI, "", "", obj="O2"),
            d1("m9u07s2p02", "Field of Example (80 × 60 with semicircle ends). Perimeter (m)?", 160 + 60 * PI, "Two straights + full circle.", "", obj="O2"),
            num("m9u07s2p03", "Trapezium (4 and 10, h 6) with a 2 × 2 square hole. Area?", 38, "", "", obj="O2"),
            explain("m9u07s2p04", "Explain two different ways to find the area of an L-shape.", [("split into two rectangles", ["split|two rectangles|add"]), ("big rectangle minus missing corner", ["subtract|minus|take away|missing"])], 2, "Split it into two rectangles and add, or take a large rectangle and subtract the missing corner.", "", obj="O2"),
            d1("m9u07s2p05", "Square of side 4 with four quarter circles (r = 2) cut from its corners. Area left?", 16 - 4 * PI, "", "", obj="O2"),
            num("m9u07s2p06", "Seed costs $0.50/m². Lawn 280 m². Cost ($)?", 140, "", "", obj="O2"),
            d1("m9u07s2p07", "A semicircle of radius 5 on a triangle with base 10 and height 7. Total area?", 35 + 12.5 * PI, "", "", obj="O2"),
            mcq("m9u07s2p08", "Best estimate of a circle r = 10 plus a 10 × 10 square?", [("400", True, "300 + 100."), ("200", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            d1("m9u07s2a01", "* Advanced. Shaded area between a circle of radius 5 and the square drawn inside it (square diagonal = 10)?", 25 * PI - 50, "Square area = ½ × 10 × 10.", "", diff="VH", obj="O2"),
            num("m9u07s2a02", "* Advanced. An L-shape has area 56. It is an 8 × 10 rectangle with an x × 6 corner removed. x?", 4, "80 − 6x = 56.", "", diff="H", obj="O2"),
            explain("m9u07s2a03", "* Advanced. Why might an estimate using π ≈ 3 be useful even with a calculator?", [("check / catch errors", ["check|mistake|error|sense|reasonable"])], 1, "It quickly checks the calculator answer is reasonable and catches keying errors.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m9u07s2m01", "5 × 4 plus 3 × 2?", 26, "", "", obj="O2"),
            num("m9u07s2m02", "10 × 10 minus 2 × 5?", 90, "", "", obj="O2"),
            num("m9u07s2m03", "Rectangle 4 × 3 plus triangle ½ × 4 × 3?", 18, "", "", obj="O2"),
            d1("m9u07s2m04", "Two semicircles r = 1 together?", PI, "", "", obj="O2"),
            num("m9u07s2m05", "Square 6 minus square 2?", 32, "", "", obj="O2"),
            d1("m9u07s2m06", "Circle r = 1 minus nothing?", PI, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 7.3 Large and small units
# =====================================================================================================
NOTES[(7, "7.3")] = L(
    H("Data and distance",
      "A phone stores **256 gigabytes**; a hair is about **80 micrometres** thick; a cargo ship carries **200 000 tonnes**.",
      "What do giga-, micro- and tonnes mean? Think about it before you read on."),
    R("Metric units",
      "1 km = 1000 m; 1 m = 100 cm = 1000 mm; 1 kg = 1000 g; 1 L = 1000 mL.",
      qq=num("m9u07s3t01", "How many grams in 3.2 kg?", 3200, "", "3200.")),
    I("Prefixes",
      "Metric prefixes show powers of 10:",
      table=[["Prefix", "Symbol", "Multiplier", "Example"], ["giga", "G", "10⁹", "1 GB = 10⁹ bytes"], ["mega", "M", "10⁶", "1 megatonne = 10⁶ tonnes"], ["kilo", "k", "10³", "1 km = 1000 m"], ["centi", "c", "10⁻²", "1 cm = 0.01 m"], ["milli", "m", "10⁻³", "1 mg = 0.001 g"], ["micro", "µ", "10⁻⁶", "1 µm = 0.000 001 m"], ["nano", "n", "10⁻⁹", "1 ns = 10⁻⁹ s"]]),
    I("Tonnes and converting",
      "**1 tonne = 1000 kg**. 200 000 tonnes = 2 × 10⁸ kg.",
      "To convert, write the prefix as a power of 10: 80 µm = 80 × 10⁻⁶ m = 8 × 10⁻⁵ m = 0.08 mm.",
      "Big unit → small unit: multiply; small unit → big unit: divide."),
    Y("Prefix",
      num("m9u07s3t02", "How many metres in 3 megametres?", 3000000, "", "3 000 000.")),
    M("How do I convert using prefixes?",
      "Write the prefix as a power of 10.",
      "Multiply to get the base unit (m, g, L, s, byte).",
      "Then divide by the new prefix's power of 10.",
      "Use standard form for very large or small answers."),
    W("Mass",
      "A lorry carries 18.5 tonnes. In kg?",
      [("× 1000", "")],
      "18 500 kg"),
    W("Small length",
      "A bacterium is 2 µm long. In mm?",
      [("2 × 10⁻⁶ m", ""), ("= 2 × 10⁻³ mm = 0.002 mm", "")],
      "0.002 mm"),
    W("Data",
      "A 4 GB file is how many MB? (1 GB = 1000 MB)",
      [("4 × 1000", "")],
      "4000 MB"),
    W("Capacity",
      "Medicine: 250 µL. In mL?",
      [("250 × 10⁻⁶ L = 0.25 × 10⁻³ L", ""), ("= 0.25 mL", "")],
      "0.25 mL"),
    Y("Tonnes",
      num("m9u07s3t03", "How many tonnes is 7500 kg?", 7.5, "", "7.5.")),
    ER("Wrong direction",
       "Convert 350 mg to g.",
       ["× 1000 = 350 000 g"],
       0,
       "Milligrams are smaller, so there are fewer grams: 350 ÷ 1000 = 0.35 g.",
       [("350 ÷ 1000 = 0.35 g", "")],
       "Find the first wrong line.", id="m9u07s3t04"),
    X("Multiplying when converting to a bigger unit",
      "Bigger unit → smaller number."),
    T("Real life",
      "Computer storage (GB, TB), medicine doses (mg, µg) and shipping (tonnes) use these units every day."),
    K("What to remember",
      "giga 10⁹, mega 10⁶, kilo 10³, centi 10⁻², milli 10⁻³, micro 10⁻⁶, nano 10⁻⁹.",
      "1 tonne = 1000 kg.",
      "Convert through the base unit.",
      "Check: bigger unit → smaller number."),
    stops=[
        (0, mcq("m9u07s3k01", "Before you read on: micro- means …", [("one millionth", True, ""), ("one million", False, "")], "", "")),
        (4, mcq("m9u07s3k02", "giga = ?", [("10⁹", True, ""), ("10⁶", False, "")], "", "")),
        (9, num("m9u07s3k03", "80 µm in mm?", 0.08, "", "")),
        (14, num("m9u07s3k04", "Quick check: 2 tonnes in kg?", 2000, "", "")),
    ],
    practice={
        "req": [
            num("m9u07s3r01", "5 tonnes in kg?", 5000, "", "", obj="O3"),
            num("m9u07s3r02", "2500 kg in tonnes?", 2.5, "", "", obj="O3"),
            num("m9u07s3r03", "3 mg in g?", 0.003, "", "", obj="O3"),
            num("m9u07s3r04", "7 µm in m?", 0.000007, "", "", obj="O3"),
            num("m9u07s3r05", "2 GB in bytes? (1 GB = 10⁹ bytes)", 2000000000, "", "", obj="O3"),
            num("m9u07s3r06", "6 megawatts in watts?", 6000000, "", "", obj="O3"),
            num("m9u07s3r07", "400 nm in µm?", 0.4, "", "", obj="O3"),
            num("m9u07s3r08", "0.5 L in mL?", 500, "", "", obj="O3"),
        ],
        "prac": [
            num("m9u07s3p01", "A ship carries 45 000 tonnes. kg?", 45000000, "", "", obj="O3"),
            num("m9u07s3p02", "A pill has 500 µg. In mg?", 0.5, "", "", obj="O3"),
            num("m9u07s3p03", "How many 250 MB videos fit on 16 GB? (1 GB = 1000 MB)", 64, "", "", obj="O3"),
            explain("m9u07s3p04", "Explain how to convert 3 km to µm.", [("km to m ×1000", ["1000|10\\^?3|10³"]), ("m to µm ×10^6", ["10\\^?6|10⁶|million"])], 2, "3 km = 3000 m, and each metre is 10⁶ µm, so 3 × 10⁹ µm.", "", obj="O3"),
            num("m9u07s3p05", "A computer does 3 × 10⁹ operations per second. How many in 1 ms?", 3000000, "", "", obj="O3"),
            mcq("m9u07s3p06", "Largest?", [("2 tonnes", True, ""), ("1900 kg", False, ""), ("2 000 000 mg", False, "= 2 kg.")], "", "", obj="O3"),
            num("m9u07s3p07", "A hair 80 µm thick. How many side by side make 1 cm?", 125, "", "", obj="O3"),
            num("m9u07s3p08", "1.5 megalitres in litres?", 1500000, "", "", obj="O3"),
        ],
        "adv": [
            num("m9u07s3a01", "* Advanced. Light travels 3 × 10⁸ m/s. Distance in 1 ns (cm)?", 30, "", "", diff="VH", obj="O3"),
            num("m9u07s3a02", "* Advanced. 1 tonne of water fills how many litres? (1 L of water = 1 kg)", 1000, "", "", diff="H", obj="O3"),
            explain("m9u07s3a03", "* Advanced. Why do scientists use prefixes like nano and giga instead of writing all the zeros?", [("easier / avoid errors / shorter", ["easier|shorter|error|mistake|clear|zeros"])], 1, "They make very large and small quantities shorter, clearer and less error-prone.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m9u07s3m01", "1 tonne in kg?", 1000, "", "", obj="O3"),
            num("m9u07s3m02", "1 km in mm?", 1000000, "", "", obj="O3"),
            num("m9u07s3m03", "1 mg in g?", 0.001, "", "", obj="O3"),
            num("m9u07s3m04", "3000 g in kg?", 3, "", "", obj="O3"),
            num("m9u07s3m05", "1 µm in mm?", 0.001, "", "", obj="O3"),
            num("m9u07s3m06", "4 L in mL?", 4000, "", "", obj="O3"),
        ],
    },
)

# ---- question pictures (Dec 2026): circles, semicircles and quarter circles with the given radius or diameter (the asked
# length is '?'), composite shapes drawn from their parts, and a strip of hairs for the micrometre count ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
CIR = lambda **k: dict({"kind": "circle"}, **k)
ROW = lambda *items: {"kind": "row", "items": list(items)}
RECT = lambda a, b, note=None: dict({"kind": "shape", "pts": [[0, 0], [a, 0], [a, b], [0, b]], "s": [str(a), str(b), "", ""], "right": [0, 1, 2, 3]}, **({"note": note} if note else {}))
SQ = lambda a, note=None: dict({"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [str(a), "", "", ""], "right": [0, 1, 2, 3]}, **({"note": note} if note else {}))


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^([CA]) for ([rd]) = ([\d.]+)(?: cm)?(?:\?|,)", p)
    if m: return CIR(**{m[2]: f"{m[3]}{' cm' if 'cm' in p else ''}", "label": "circumference ?" if m[1] == "C" else "area ?"})
    m = _re.match(r"^(Diameter|Radius) if ([CA]) = ([\d.]+) (cm²?)", p)
    if m: return CIR(**{m[1][0].lower(): "?", "label": f"{'circumference' if m[2] == 'C' else 'area'} {m[3]} {m[4]}"})
    m = _re.match(r"^d = (\d+)\. r\?$", p)
    if m: return CIR(d=m[1], label="radius ?")
    m = _re.match(r"^(Area|Perimeter) of a semicircle, ([rd]) = (\d+)", p) or _re.match(r"^Quarter-circle (area), (r) = (\d+)", p)
    if m: return CIR(part="quarter" if "Quarter" in p else "semi", **{m[2]: m[3] + (" cm" if "cm" in p else "")}, label=f"{m[1].lower()} ?")
    m = _re.match(r"^Two semicircles r = (\d+) together", p)
    if m: return ROW(CIR(part="semi", r=m[1]), CIR(part="semi", r=m[1]))
    m = _re.match(r"^Circle r = (\d+) minus nothing", p)
    if m: return CIR(r=m[1])
    m = _re.match(r"^Ring(?: between)? radii (\d+) and (\d+)", p)
    if m:
        a, b = sorted((m[1], m[2]), key=int, reverse=True)
        return ROW(CIR(r=a, label="outer circle"), CIR(r=b, label="inner circle (cut out)"))
    m = _re.match(r"^(\d+) × (\d+) (plus|minus) (\d+) × (\d+)\?$", p) or _re.match(r"^(\d+) × (\d+) rectangle with a (\d+) × (\d+) hole", p)
    if m:
        if m.lastindex == 4: return RECT(int(m[1]), int(m[2]), note=f"a {m[3]} × {m[4]} hole cut out")
        return ROW(RECT(int(m[1]), int(m[2])), RECT(int(m[4]), int(m[5]), note="taken away" if m[3] == "minus" else "added"))
    m = _re.match(r"^Square (\d+) minus (?:a circle of radius|square) (\d+)", p)
    if m: return ROW(SQ(m[1]), CIR(r=m[2], label="cut out") if "circle" in p else SQ(m[2], note="cut out"))
    return None


add_figs(NOTES, {
    "m9u07s1p02": CIR(d="0.7 m", label="turns 500 times"), "m9u07s1p05": CIR(r="?", label="circumference 22 m"), "m9u07s1p07": CIR(r="9 cm", label="tip of the minute hand"),
    "m9u07s1p08": ROW(CIR(r="4"), SQ(4)), "m9u07s1a01": ROW(SQ("10 cm"), CIR(d="10 cm", label="cut from the square")), "m9u07s1a02": CIR(r="?"),
    "m9u07s1a03": {"kind": "shape", "pts": [[0, 0], [10, 0], [10, 6], [0, 6]], "s": ["100 m", "", "100 m", ""], "note": "a semicircle on each end; total 400 m"},
    "m9u07s1p03": CIR(part="quarter", r="10", label="area ?"), "m9u07s1p01": CIR(part="semi", d="20 cm", label="perimeter ?"),
    "m9u07s2r01": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 3], [4, 3], [4, 8], [0, 8]], "s": ["8", "3", "", "5", "4", ""]},
    "m9u07s2r03": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [3, 6], [0, 4]], "s": ["6", "4", "", "", ""], "note": "triangle on top: height 2"},
    "m9u07s2r04": ROW(SQ(10), CIR(part="semi", d="10")), "m9u07s2r06": {"kind": "shape", "pts": [[0, 0], [3, -2], [6, 0], [3, 2]], "s": ["", "", "", ""], "note": "two triangles, base 6, height 4"},
    "m9u07s2r08": RECT(20, 15, note="a 5 × 4 shed inside"), "m9u07s2p01": ROW({"kind": "shape", "pts": [[0, 0], [1.2, 0], [1.2, 1], [0, 1]], "s": ["1.2 m", "1 m", "", ""], "right": [0, 1, 2, 3]}, CIR(part="semi", d="1.2 m")),
    "m9u07s2p02": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 6], [0, 6]], "s": ["80 m", "60 m", "80 m", "60 m"], "note": "a semicircle on each 60 m end"},
    "m9u07s2p03": {"kind": "shape", "pts": [[0, 0], [10, 0], [7, 6], [3, 6]], "s": ["10", "", "4", ""], "alt": {"v": 2, "t": "6"}, "note": "a 2 × 2 square hole"},
    "m9u07s2p05": ROW(SQ(4), CIR(part="quarter", r="2", label="four of these cut from the corners")), "m9u07s2p07": ROW({"kind": "shape", "pts": [[0, 0], [10, 0], [5, 7]], "s": ["10", "", ""], "alt": {"v": 2, "t": "7"}}, CIR(part="semi", r="5")),
    "m9u07s2p08": ROW(CIR(r="10"), SQ(10)), "m9u07s2a01": ROW(CIR(r="5"), {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["", "", "", ""], "right": [0, 1, 2, 3], "note": "diagonal 10"}),
    "m9u07s2a02": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 4], [8, 10], [0, 10]], "s": ["8", "", "", "", "10"], "note": "an x × 6 corner removed; area 56"},
    "m9u07s2m03": ROW(RECT(4, 3), {"kind": "shape", "pts": [[0, 0], [4, 0], [2, 3]], "s": ["4", "", ""], "alt": {"v": 2, "t": "3"}}), "m9u07s2p06": {"kind": "bars", "rows": [{"label": "lawn 280 m²", "segs": [{"t": "$0.50", "w": 1}] * 4 + [{"t": "… for each m²", "w": 3}]}]},
    "m9u07s3p07": {"kind": "bars", "rows": [{"label": "1 cm", "segs": [{"t": "80 µm", "w": 1}] * 5 + [{"t": "… how many?", "w": 3, "fill": "#fff"}]}]},
    "m9u07s3p03": {"kind": "bars", "rows": [{"label": "16 GB = 16 000 MB", "segs": [{"t": "250 MB", "w": 1}] * 4 + [{"t": "… how many?", "w": 3, "fill": "#fff"}]}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"parallelogram has base (\d+) cm and perpendicular height (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [10, 4], [2, 4]], "s": [f"{m[1]} cm", "", "", ""], "alt": {"v": 3, "t": f"{m[2]} cm"}}
    m = _re.search(r"circle of radius (\d+) cm in terms of π", p) or _re.search(r"circle with radius (\d+) cm has area", p)
    if m: return CIR(r=f"{m[1]} cm", label="area ?")
    m = _re.search(r"circle has area ([\d.]+) cm²\. Find its radius", p)
    if m: return CIR(r="?", label=f"area {m[1]} cm²")
    m = _re.search(r"rectangle (\d+) m long with a semicircle of diameter (\d+) m at each end", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 5], [0, 5]], "s": [f"{m[1]} m", f"{m[2]} m", f"{m[1]} m", f"{m[2]} m"], "note": "a semicircle on each end"}
    m = _re.search(r"square tile of side (\d+) cm has a circular hole of radius (\d+) cm", p)
    if m: return ROW(SQ(f"{m[1]} cm"), CIR(r=f"{m[2]} cm", label="hole"))
    m = _re.search(r"square of side (\d+) cm has a quarter circle of radius \1 cm", p)
    if m: return ROW(SQ(f"{m[1]} cm"), CIR(part="quarter", r=f"{m[1]} cm"))
    m = _re.search(r"tank has radius (\d+) cm and height (\d+) cm", p)
    if m: return {"kind": "solid3", "shape": "cylinder", "label": f"radius {m[1]} cm, height {m[2]} cm"}
    m = _re.search(r"cube has side (\d+) cm", p)
    if m: return {"kind": "solid", "solid": "cuboid", "labels": {"a": f"{m[1]} cm", "b": f"{m[1]} cm", "c": f"{m[1]} cm"}}
    m = _re.search(r"wheel has diameter (\d+) cm\. How far .* turns (\d+) times", p)
    if m: return CIR(d=f"{m[1]} cm", label=f"turns {m[2]} times")
    m = _re.search(r"circle of radius (\d+) cm with a circle of radius (\d+) cm removed", p)
    if m: return _pic(dict(q, prompt=f"Ring radii {m[1]} and {m[2]}."))
    m = _re.search(r"path of width (\d+) m runs around a circular pond of radius (\d+) m", p)
    if m: return ROW(CIR(r="?", label="pond and path"), CIR(r=f"{m[2]} m", label="pond"))
    m = _re.search(r"field is (\d+) m by (\d+) m", p)
    if m: return RECT(int(m[1]), int(m[2]))
    return _pic(q)


test_pic = _tpic
