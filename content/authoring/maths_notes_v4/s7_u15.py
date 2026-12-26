# -*- coding: utf-8 -*-
"""Stage 7 · Unit 15 Shapes, area and volume – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)
CUB = lambda a, b, c: {"kind": "solid", "solid": "cuboid", "a": a, "b": b, "c": c}
CELLS = lambda cells, cols, rows: {"kind": "cells", "cells": cells, "cols": cols, "rows": rows, "grid": True}

# =====================================================================================================
# 15.1 Converting between units for area
# =====================================================================================================
NOTES[(15, "15.1")] = L(
    H("Tiling a floor",
      "A shop sells floor tiles priced **per square metre**, but your floor plan is in **square centimetres**: the floor is **180 000 cm²**.",
      "How many square metres is that? (Hint: it is NOT 1800.) Try it before you read on."),
    R("Length conversions",
      "1 cm = 10 mm; 1 m = 100 cm.",
      qq=num("m7u15s1t01", "Change 3.5 m to cm.", 350, "", "350.")),
    I("Why area conversions are different",
      "A square 1 m by 1 m is also 100 cm by 100 cm. Its area is **1 m² = 100 × 100 = 10 000 cm²**.",
      table=[["Length", "Area"], ["1 cm = 10 mm", "1 cm² = 10 × 10 = 100 mm²"], ["1 m = 100 cm", "1 m² = 100 × 100 = 10 000 cm²"], ["1 km = 1000 m", "1 km² = 1 000 000 m²"]],
      then=["You multiply by the length factor **twice**, because area has two dimensions.",
            "Floor: 180 000 cm² ÷ 10 000 = **18 m²**."]),
    I("Converting",
      "Bigger unit → smaller unit: **multiply** (the number gets bigger). Smaller unit → bigger unit: **divide**.",
      "3.2 m² = 3.2 × 10 000 = 32 000 cm². 450 mm² = 450 ÷ 100 = 4.5 cm².",
      "Or convert the lengths first: a 2.5 m × 40 cm rug = 250 cm × 40 cm = 10 000 cm² = 1 m²."),
    Y("Convert",
      num("m7u15s1t02", "Change 6 cm² to mm².", 600, "1 cm² = 100 mm².", "600.", errs=[(60, "1 cm² = 10 × 10 = 100 mm², not 10.")])),
    M("How do I convert area units?",
      "Write the length conversion (e.g. 1 m = 100 cm).",
      "Square it for area (1 m² = 10 000 cm²).",
      "Bigger → smaller unit: multiply. Smaller → bigger: divide.",
      "Check the size makes sense; or convert the lengths before working out the area."),
    W("m² to cm²",
      "Change 0.75 m² to cm².",
      [("1 m² = 10 000 cm²", ""), ("0.75 × 10 000 = 7500", "")],
      "7500 cm²"),
    W("mm² to cm²",
      "Change 2350 mm² to cm².",
      [("100 mm² = 1 cm²", ""), ("2350 ÷ 100 = 23.5", "")],
      "23.5 cm²"),
    W("Mixed units",
      "A rectangle is 1.2 m by 35 cm. Find its area in m².",
      [("35 cm = 0.35 m", "same units"), ("1.2 × 0.35 = 0.42", "")],
      "0.42 m²", check="In cm²: 120 × 35 = 4200 cm² = 0.42 m². ✓"),
    W("A real problem",
      "Paint covers 12 m² per litre. A wall measures 450 cm by 320 cm. How much paint?",
      [("4.5 m × 3.2 m = 14.4 m²", ""), ("14.4 ÷ 12 = 1.2 litres", "")],
      "1.2 litres"),
    Y("cm² to m²",
      num("m7u15s1t03", "Change 25 000 cm² to m².", 2.5, "÷ 10 000.", "2.5.", errs=[(250, "Divide by 10 000, not 100.")])),
    ER("Using the length factor",
       "Change 4 m² to cm².",
       ["1 m = 100 cm", "so 4 m² = 4 × 100 = 400 cm²"],
       1,
       "Area needs the factor squared: 1 m² = 10 000 cm², so 4 m² = 40 000 cm².",
       [("1 m² = 100 × 100 = 10 000 cm²", ""), ("4 m² = 40 000 cm²", "")],
       "Find the first wrong line.", id="m7u15s1t04"),
    X("Multiplying by 100 for m² to cm²",
      "It's × 10 000, because both the length AND the width are × 100."),
    T("Picture it",
      "Sketch a 1 cm square split into 10 × 10 small mm squares: 100 of them."),
    K("What to remember",
      "1 cm² = 100 mm²; 1 m² = 10 000 cm²; 1 km² = 1 000 000 m².",
      "Square the length factor for area.",
      "Bigger → smaller unit: multiply; smaller → bigger: divide.",
      "Make units the same before multiplying lengths."),
    stops=[
        (0, num("m7u15s1k01", "Before you go on: 180 000 cm² = ? m²", 18, "1 m² = 10 000 cm².", "18.", errs=[(1800, "1 m² is 10 000 cm², not 100.")])),
        (4, num("m7u15s1k02", "Change 2 m² to cm².", 20000, "", "20 000.")),
        (9, num("m7u15s1k03", "Change 850 mm² to cm².", 8.5, "", "8.5.")),
        (14, num("m7u15s1k04", "Quick check: 50 cm × 50 cm in m²?", 0.25, "", "0.25.")),
    ],
    practice={
        "req": [
            num("m7u15s1r01", "Change 5 m² to cm².", 50000, "", "50 000.", obj="O1"),
            num("m7u15s1r02", "Change 3 cm² to mm².", 300, "", "300.", obj="O1"),
            num("m7u15s1r03", "Change 40 000 cm² to m².", 4, "", "4.", obj="O1"),
            num("m7u15s1r04", "Change 720 mm² to cm².", 7.2, "", "7.2.", obj="O1"),
            num("m7u15s1r05", "Change 0.4 m² to cm².", 4000, "", "4000.", obj="O1"),
            num("m7u15s1r06", "Change 1.5 cm² to mm².", 150, "", "150.", obj="O1"),
            num("m7u15s1r07", "A 2 m × 3 m rug. Area in cm²?", 60000, "", "60 000.", obj="O1"),
            mcq("m7u15s1r08", "1 m² = ?", [("10 000 cm²", True, ""), ("100 cm²", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m7u15s1p01", "Change 6500 cm² to m².", 0.65, "", "0.65.", obj="O1"),
            num("m7u15s1p02", "A stamp is 25 mm by 30 mm. Area in cm²?", 7.5, "", "750 mm² = 7.5 cm².", obj="O1"),
            num("m7u15s1p03", "A table is 1.6 m by 80 cm. Area in m²?", 1.28, "", "1.28.", obj="O1"),
            num("m7u15s1p04", "Tiles are 20 cm × 20 cm. How many cover 1 m²?", 25, "400 cm² each.", "25.", obj="O1"),
            num("m7u15s1p05", "placeholder", 0, "", "", obj="O1"),
            explain("m7u15s1p06", "Explain why 1 cm² = 100 mm², not 10 mm².", [("1 cm = 10 mm on each side", ["10 mm|10 ?×|side|each"]), ("10 × 10 = 100", ["100"])], 2, "A 1 cm square is 10 mm by 10 mm, so its area is 10 × 10 = 100 mm².", "", obj="O1"),
            num("m7u15s1p07", "Change 0.02 m² to mm².", 20000, "1 m² = 1 000 000 mm².", "20 000.", diff="H", obj="O1"),
            mcq("m7u15s1p08", "Which is largest?", [("1.2 m²", True, "12 000 cm²."), ("9000 cm²", False, ""), ("100 000 mm²", False, "1000 cm².")], "", "", obj="O1"),
        ],
        "adv": [
            num("m7u15s1a01", "* Advanced. A country has an area of 2500 km². How many m²?", 2500000000, "× 1 000 000.", "2 500 000 000.", diff="H", obj="O1"),
            num("m7u15s1a02", "* Advanced. A square has area 1 m². How many 5 mm × 5 mm squares fit in it?", 40000, "", "200 × 200 = 40 000.", diff="VH", obj="O1"),
            num("m7u15s1a03", "* Advanced. A rectangle of area 0.6 m² is 1.5 m long. Width in cm?", 40, "", "0.4 m = 40 cm.", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u15s1m01", "7 m² in cm²?", 70000, "", "70 000.", obj="O1"),
            num("m7u15s1m02", "4 cm² in mm²?", 400, "", "400.", obj="O1"),
            num("m7u15s1m03", "30 000 cm² in m²?", 3, "", "3.", obj="O1"),
            num("m7u15s1m04", "250 mm² in cm²?", 2.5, "", "2.5.", obj="O1"),
            num("m7u15s1m05", "0.1 m² in cm²?", 1000, "", "1000.", obj="O1"),
            num("m7u15s1m06", "60 cm × 50 cm in m²?", 0.3, "", "0.3.", obj="O1"),
        ],
    },
)
# fix the seed-box question: answer must be whole boxes
NOTES[(15, "15.1")]["practice"]["prac"][4] = num("m7u15s1p05", "Grass seed covers 25 m² per box. A lawn is 1200 cm × 750 cm. How many boxes must you buy?", 3, "9 m × 7.5 m = 67.5 m².", "67.5 ÷ 25 = 2.7, so buy 3 boxes.", obj="O1")

# =====================================================================================================
# 15.2 Using hectares
# =====================================================================================================
NOTES[(15, "15.2")] = L(
    H("How big is a farm?",
      "A farm advert says the land is **35 hectares**. A football pitch is about **100 m by 70 m**.",
      "Roughly how many football pitches would fit on the farm? Try it before you read on."),
    R("m² of a rectangle",
      "Area of a rectangle = length × width.",
      qq=num("m7u15s2t01", "A field is 250 m by 80 m. Area (m²)?", 20000, "", "20 000.")),
    I("The hectare",
      "Land is measured in **hectares (ha)**. **1 hectare = 10 000 m²** – the area of a square 100 m by 100 m.",
      table=[["Area", "In m²", "In hectares"], ["100 m × 100 m square", "10 000", "1"], ["football pitch 100 m × 70 m", "7000", "0.7"], ["farm", "350 000", "35"]],
      then=["35 ha ÷ 0.7 ha = about **50** football pitches."]),
    I("Converting",
      "m² → ha: **÷ 10 000**. ha → m²: **× 10 000**.",
      "Also: 100 ha = 1 km² (because 1 km² = 1 000 000 m²)."),
    Y("Convert",
      num("m7u15s2t02", "Change 4.6 ha to m².", 46000, "× 10 000.", "46 000.", errs=[(460, "1 ha = 10 000 m².")])),
    M("How do I work with hectares?",
      "Find the area in m² (lengths in metres).",
      "Divide by 10 000 to get hectares.",
      "For hectares → m², multiply by 10 000.",
      "Check against benchmarks: a football pitch ≈ 0.7 ha."),
    W("A rectangular field",
      "A field is 400 m by 150 m. Find its area in hectares.",
      [("400 × 150 = 60 000 m²", ""), ("60 000 ÷ 10 000 = 6", "")],
      "6 ha"),
    W("Lengths in km",
      "A forest is a rectangle 1.2 km by 0.5 km. Area in hectares?",
      [("1200 m × 500 m = 600 000 m²", ""), ("÷ 10 000 = 60 ha", "")],
      "60 ha"),
    W("Finding a length",
      "A rectangular field is 2.4 ha and 200 m long. How wide?",
      [("2.4 ha = 24 000 m²", ""), ("24 000 ÷ 200 = 120 m", "")],
      "120 m"),
    W("Cost per hectare",
      "Land costs $8000 per hectare. Price of a plot 250 m × 160 m?",
      [("40 000 m² = 4 ha", ""), ("4 × 8000 = $32 000", "")],
      "$32 000"),
    Y("Field",
      num("m7u15s2t03", "A field is 500 m by 300 m. Area in hectares?", 15, "", "150 000 ÷ 10 000 = 15.")),
    ER("Dividing by 100",
       "Change 85 000 m² to hectares.",
       ["1 ha = 100 m²", "85 000 ÷ 100 = 850 ha"],
       0,
       "1 ha is 100 m × 100 m = 10 000 m². 85 000 ÷ 10 000 = 8.5 ha.",
       [("1 ha = 10 000 m²", ""), ("8.5 ha", "")],
       "Find the first wrong line.", id="m7u15s2t04"),
    X("1 ha = 100 m²?",
      "No: a hectare is a 100 m by 100 m square = 10 000 m²."),
    T("Real life",
      "Farmers, foresters and city planners measure land in hectares; a city park might be 20–100 ha."),
    K("What to remember",
      "1 hectare = 10 000 m² (100 m × 100 m).",
      "m² → ha: ÷ 10 000; ha → m²: × 10 000.",
      "100 ha = 1 km².",
      "Work out the area in m² first."),
    stops=[
        (0, num("m7u15s2k01", "Before you go on: a 100 m × 70 m pitch is how many m²?", 7000, "", "7000.")),
        (4, num("m7u15s2k02", "Change 3 ha to m².", 30000, "", "30 000.")),
        (9, num("m7u15s2k03", "A field 200 m × 250 m in hectares?", 5, "", "5.")),
        (14, num("m7u15s2k04", "Quick check: how many hectares in 1 km²?", 100, "", "100.")),
    ],
    practice={
        "req": [
            num("m7u15s2r01", "Change 50 000 m² to ha.", 5, "", "5.", obj="O2"),
            num("m7u15s2r02", "Change 2.5 ha to m².", 25000, "", "25 000.", obj="O2"),
            num("m7u15s2r03", "A field is 300 m by 200 m. Area in ha?", 6, "", "6.", obj="O2"),
            num("m7u15s2r04", "Change 7500 m² to ha.", 0.75, "", "0.75.", obj="O2"),
            num("m7u15s2r05", "Change 0.3 ha to m².", 3000, "", "3000.", obj="O2"),
            mcq("m7u15s2r06", "1 hectare is the area of a square with side …", [("100 m", True, ""), ("10 m", False, ""), ("1 km", False, "")], "", "", obj="O2"),
            num("m7u15s2r07", "A park is 450 m by 400 m. Area in ha?", 18, "", "18.", obj="O2"),
            num("m7u15s2r08", "How many hectares in 5 km²?", 500, "", "500.", obj="O2"),
        ],
        "prac": [
            num("m7u15s2p01", "A 3.6 ha field is 240 m long. Width (m)?", 150, "", "150.", obj="O2"),
            num("m7u15s2p02", "Wheat yields 7 tonnes per ha. Field 500 m × 160 m. Tonnes?", 56, "8 ha.", "56.", obj="O2"),
            num("m7u15s2p03", "A square field has area 4 ha. Side length (m)?", 200, "40 000 m².", "200.", obj="O2"),
            mcq("m7u15s2p04", "Which is larger: 0.5 ha or 4800 m²?", [("0.5 ha", True, "5000 m²."), ("4800 m²", False, "")], "", "", obj="O2"),
            explain("m7u15s2p05", "Why do farmers use hectares rather than m²?", [("numbers in m² are very large", ["large|big|long|many zeros|huge"]), ("hectares give smaller easier numbers", ["easier|smaller|simpler|convenient"])], 1, "Farms are huge in m² (hundreds of thousands); hectares give smaller, easier numbers.", "", obj="O2"),
            num("m7u15s2p06", "A 1.5 km × 0.8 km nature reserve. Area in ha?", 120, "", "120.", obj="O2"),
            num("m7u15s2p07", "Land costs $12 000 per ha. A plot is 25 000 m². Cost ($)?", 30000, "", "30 000.", obj="O2"),
            num("m7u15s2p08", "A triangle-shaped field has area 9000 m². Area in ha?", 0.9, "", "0.9.", obj="O2"),
        ],
        "adv": [
            num("m7u15s2a01", "* Advanced. A city of 45 km² has 900 000 people. People per hectare?", 200, "4500 ha.", "200.", diff="VH", obj="O2"),
            num("m7u15s2a02", "* Advanced. A rectangular field is 2.4 ha and its length is 1.5 times its width. Width (m)?", 126.5, "1.5w² = 24 000.", "w² = 16 000 → about 126.5 m.", tol=0.5, diff="VH", obj="O2"),
            num("m7u15s2a03", "* Advanced. How many 20 m × 25 m plots fit in 1 ha?", 20, "500 m² each.", "20.", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u15s2m01", "30 000 m² in ha?", 3, "", "3.", obj="O2"),
            num("m7u15s2m02", "8 ha in m²?", 80000, "", "80 000.", obj="O2"),
            num("m7u15s2m03", "100 m × 500 m in ha?", 5, "", "5.", obj="O2"),
            num("m7u15s2m04", "1200 m² in ha?", 0.12, "", "0.12.", obj="O2"),
            num("m7u15s2m05", "2 km² in ha?", 200, "", "200.", obj="O2"),
            num("m7u15s2m06", "0.06 ha in m²?", 600, "", "600.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 15.3 The area of a triangle
# =====================================================================================================
NOTES[(15, "15.3")] = L(
    H("A sail",
      "A sailmaker is making a triangular sail. Its base is **4 m** and its height is **6 m**.",
      "How much fabric is needed? Hint: think about the rectangle that fits around it. Try it before you read on.",
      fig=SH([[0, 0], [4, 0], [1, 6]], s=["4 m", "", ""])),
    R("Area of a rectangle",
      "Area = length × width.",
      qq=num("m7u15s3t01", "A rectangle is 4 m by 6 m. Area (m²)?", 24, "", "24.")),
    I("Half a rectangle",
      "Any triangle fits inside a rectangle with the same base and height, and it takes up exactly **half** of it.",
      table=[["Area of a triangle = ½ × base × height", "A = ½bh"]],
      then=["Sail: ½ × 4 × 6 = **12 m²**.",
            "The **height** is the **perpendicular** height: it meets the base (or the base extended) at a right angle. The slanted side is NOT the height."]),
    I("Choosing base and height",
      "Any side can be the base, as long as you use the height perpendicular to it.",
      fig=SH([[0, 0], [6, 0], [8, 4]], s=["6 cm", "", ""]),
      then=["For an obtuse triangle, the height may fall outside the triangle (on the base extended). Here base 6 cm, height 4 cm: A = ½ × 6 × 4 = 12 cm²."]),
    Y("Area",
      num("m7u15s3t02", "A triangle has base 10 cm and perpendicular height 7 cm. Area (cm²)?", 35, "½ × 10 × 7.", "35.", errs=[(70, "Don't forget the ½.")])),
    M("How do I find the area of a triangle?",
      "Choose a base.",
      "Find the perpendicular height to that base (it makes a right angle).",
      "Area = ½ × base × height; units are squared.",
      "Ignore slanted sides that are not the height."),
    W("Right-angled triangle",
      "A right-angled triangle has shorter sides 8 cm and 5 cm. Area?",
      [("the two shorter sides are base and height", "they are perpendicular"), ("½ × 8 × 5 = 20", "")],
      "20 cm²"),
    W("Ignoring the slanted side",
      "A triangle has base 12 cm, slanted side 10 cm and perpendicular height 8 cm. Area?",
      [("use base 12 and height 8", "not 10"), ("½ × 12 × 8 = 48", "")],
      "48 cm²"),
    W("Finding the height",
      "A triangle has area 30 cm² and base 12 cm. Find its height.",
      [("½ × 12 × h = 30", ""), ("6h = 30", ""), ("h = 5", "")],
      "5 cm"),
    W("Compound shape",
      "A house-shaped sign: a 6 m × 4 m rectangle with a triangle of base 6 m and height 2 m on top. Area?",
      [("rectangle: 24 m²", ""), ("triangle: ½ × 6 × 2 = 6 m²", ""), ("total 30 m²", "")],
      "30 m²"),
    Y("Find the base",
      num("m7u15s3t03", "A triangle has area 24 cm² and height 6 cm. Base (cm)?", 8, "½ × b × 6 = 24.", "3b = 24, b = 8.", errs=[(4, "Remember the ½: 3b = 24.")])),
    ER("Using the slanted side",
       "Find the area of a triangle with base 10 cm, sloping side 13 cm, height 12 cm.",
       ["½ × 10 × 13 = 65"],
       0,
       "13 cm is the slanted side, not the perpendicular height. Use 12 cm.",
       [("½ × 10 × 12 = 60 cm²", "")],
       "Find the first wrong line.", id="m7u15s3t04"),
    X("Forgetting the ½",
      "Base × height is the rectangle; the triangle is half of it."),
    T("Real life",
      "Roof gables, sails and road signs are triangles; builders use ½bh to order materials."),
    K("What to remember",
      "Area of a triangle = ½ × base × perpendicular height.",
      "The height is at right angles to the base.",
      "Any side can be the base with its matching height.",
      "Rearrange to find a missing base or height."),
    stops=[
        (0, num("m7u15s3k01", "Before you go on: a triangular sail with base 4 m and height 6 m. Area (m²)?", 12, "Half of the 4 × 6 rectangle.", "4 × 6 ÷ 2 = 12 m².", errs=[(24, "That's the rectangle; the triangle is half.")])),
        (4, num("m7u15s3k02", "A triangle has a base of 9 cm and a height of 4 cm. What is its area, in cm²?", 18, "The triangle is half of a rectangle.", "9 × 4 ÷ 2 = 18 cm².", errs=[(36, "That is the whole rectangle. The triangle is half of it.")])),
        (9, num("m7u15s3k03", "Area 40 cm², base 16 cm. Height?", 5, "", "Half of 16 is 8, and 40 ÷ 8 = 5 cm.")),
        (14, num("m7u15s3k04", "Quick check: a right-angled triangle has shorter sides of 6 and 7 units. What is its area, in square units?", 21, "The two shorter sides are the base and the height.", "6 × 7 ÷ 2 = 21 square units.", errs=[(42, "That is the whole rectangle. The triangle is half of it.")])),
    ],
    practice={
        "req": [
            num("m7u15s3r01", "Base 8 cm, height 6 cm. Area (cm²)?", 24, "", "24.", obj="O3"),
            num("m7u15s3r02", "Base 12 m, height 5 m. Area (m²)?", 30, "", "30.", obj="O3"),
            num("m7u15s3r03", "Base 7 cm, height 4 cm. Area (cm²)?", 14, "", "14.", obj="O3"),
            num("m7u15s3r04", "Right-angled triangle, legs 9 cm and 10 cm. Area?", 45, "", "45.", obj="O3"),
            num("m7u15s3r05", "Base 5.5 cm, height 4 cm. Area?", 11, "", "11.", obj="O3"),
            num("m7u15s3r06", "Area 18 cm², base 6 cm. Height?", 6, "", "6.", obj="O3"),
            num("m7u15s3r07", "Base 20 cm, height 15 cm, slanted side 17 cm. Area?", 150, "", "150.", obj="O3"),
            mcq("m7u15s3r08", "The height of a triangle is …", [("perpendicular to the base", True, ""), ("the longest side", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m7u15s3p01", "Base 9 cm, height 7 cm. Area?", 31.5, "", "31.5.", obj="O3"),
            num("m7u15s3p02", "Area 36 m², height 8 m. Base?", 9, "", "9.", obj="O3"),
            num("m7u15s3p03", "A kite made of two triangles, each base 40 cm, heights 15 cm and 30 cm. Total area?", 900, "300 + 600.", "900.", obj="O3"),
            num("m7u15s3p04", "Triangle with corners (0, 0), (6, 0), (2, 5). Area?", 15, "", "15.", obj="O3"),
            num("m7u15s3p05", "A gable end: rectangle 8 m × 3 m with a triangle on top, base 8 m and height 2.5 m. Total area?", 34, "", "24 + 10 = 34.", obj="O3"),
            explain("m7u15s3p06", "Explain why the area of a triangle is half of base × height.", [("fits in a rectangle", ["rectangle"]), ("takes up half", ["half"])], 2, "The triangle fits inside a rectangle with the same base and height and fills exactly half of it.", "", obj="O3"),
            num("m7u15s3p07", "Two triangles have the same base 10 cm. Heights 4 cm and 6 cm. Difference in area?", 10, "", "10.", obj="O3"),
            num("m7u15s3p08", "A triangle has base 2.4 m and height 150 cm. Area in m²?", 1.8, "", "1.8.", obj="O3"),
        ],
        "adv": [
            num("m7u15s3a01", "* Advanced. Triangle corners (−2, 1), (4, 1), (1, 7). Area?", 18, "Base 6, height 6.", "18.", diff="H", obj="O3"),
            num("m7u15s3a02", "* Advanced. A square of side 10 cm has a corner cut off by joining midpoints of two sides. Remaining area?", 87.5, "Cut triangle: ½ × 5 × 5.", "100 − 12.5 = 87.5.", diff="VH", obj="O3"),
            explain("m7u15s3a03", "* Advanced. Two triangles with the same base and the same height can look very different. Why do they have the same area?", [("area depends only on base and height", ["base|height|½|same"])], 1, "Area = ½ × base × height, so any triangles with the same base and height have the same area, whatever their shape.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m7u15s3m01", "Base 6, height 10. Area?", 30, "", "30.", obj="O3"),
            num("m7u15s3m02", "Base 3, height 8. Area?", 12, "", "12.", obj="O3"),
            num("m7u15s3m03", "Legs 4 and 9 (right-angled). Area?", 18, "", "18.", obj="O3"),
            num("m7u15s3m04", "Area 20, base 10. Height?", 4, "", "4.", obj="O3"),
            num("m7u15s3m05", "Base 11, height 6. Area?", 33, "", "33.", obj="O3"),
            num("m7u15s3m06", "Base 4.5, height 2. Area?", 4.5, "", "4.5.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 15.4 Calculating the volume of cubes and cuboids
# =====================================================================================================
NOTES[(15, "15.4")] = L(
    H("Packing a box",
      "A delivery box is **30 cm long, 20 cm wide and 10 cm high**. You want to fill it with **1 cm sugar cubes**.",
      "How many sugar cubes fit? Try it before you read on.",
      fig=CUB("30 cm", "20 cm", "10 cm")),
    R("Area of a rectangle",
      "30 cm × 20 cm = 600 cm².",
      qq=num("m7u15s4t01", "A rectangle is 12 cm by 5 cm. Area?", 60, "", "60.")),
    I("Volume",
      "**Volume** is the amount of space a 3D shape takes up, measured in **cubic units**: cm³, m³, mm³.",
      "One layer of the box: 30 × 20 = 600 cubes. There are 10 layers: 600 × 10 = **6000 cubes**.",
      table=[["Volume of a cuboid", "length × width × height", "V = lwh"], ["Volume of a cube", "side × side × side", "V = s³"]]),
    I("Capacity",
      "**Capacity** is how much a container holds. **1 cm³ = 1 ml** and **1000 cm³ = 1 litre**.",
      "The box (6000 cm³) would hold **6 litres** of water if it were waterproof.",
      "A cube of side 4 cm: V = 4³ = 64 cm³."),
    Y("Volume",
      num("m7u15s4t02", "A cuboid is 8 cm by 5 cm by 3 cm. Volume (cm³)?", 120, "", "120.", errs=[(16, "Multiply, don't add.")])),
    M("How do I find the volume of a cuboid?",
      "Check all three lengths are in the same units.",
      "Multiply length × width × height (any order).",
      "Give the answer in cubic units (cm³, m³).",
      "For capacity, use 1000 cm³ = 1 litre."),
    W("A cube",
      "Find the volume of a cube of side 6 cm.",
      [("6 × 6 × 6", ""), ("216 cm³", "")],
      "216 cm³"),
    W("Mixed units",
      "A tank is 1.2 m long, 50 cm wide and 40 cm high. Volume in litres?",
      [("120 cm × 50 cm × 40 cm", "same units"), ("= 240 000 cm³", ""), ("÷ 1000 = 240 litres", "")],
      "240 litres"),
    W("Finding a length",
      "A cuboid has volume 360 cm³, length 12 cm and width 5 cm. Height?",
      [("12 × 5 = 60 (area of the base)", ""), ("360 ÷ 60 = 6", "")],
      "6 cm"),
    W("How many fit?",
      "How many 2 cm cubes fit in a box 10 cm × 6 cm × 4 cm?",
      [("5 along, 3 across, 2 up", "divide each length by 2"), ("5 × 3 × 2 = 30", "")],
      "30 cubes", check="Volume check: 240 ÷ 8 = 30. ✓"),
    Y("Find the height",
      num("m7u15s4t03", "Volume 200 cm³, base 10 cm × 4 cm. Height (cm)?", 5, "", "200 ÷ 40 = 5.")),
    ER("Adding the lengths",
       "Find the volume of a cuboid 5 cm × 4 cm × 3 cm.",
       ["5 + 4 + 3 = 12", "Volume = 12 cm³"],
       0,
       "Volume = length × width × height = 60 cm³. Adding gives a length, not a volume.",
       [("5 × 4 × 3 = 60", ""), ("Volume = 60 cm³", "")],
       "Find the first wrong line.", id="m7u15s4t04"),
    X("Units",
      "Volume is in cubic units (cm³), area in square units (cm²)."),
    T("Real life",
      "Fridges, car boots and swimming pools are described by volume or capacity in litres."),
    K("What to remember",
      "Volume of a cuboid = length × width × height.",
      "Volume of a cube = side³.",
      "Use the same units; answers in cm³ or m³.",
      "1 cm³ = 1 ml; 1000 cm³ = 1 litre."),
    stops=[
        (0, num("m7u15s4k01", "Before you go on: how many 1 cm cubes fit in a 30 × 20 × 10 cm box?", 6000, "Layers × cubes per layer.", "30 × 20 × 10 = 6000 cubes.", errs=[(60, "Multiply the three lengths.")])),
        (4, num("m7u15s4k02", "A cube has sides of 5 cm. What is its volume, in cm³?", 125, "Length × width × height. In a cube all three are the same.", "5 × 5 × 5 = 125 cm³.", errs=[(25, "That is the area of one face. Multiply by the height, too."), (15, "That is 5 + 5 + 5. Multiply the three lengths.")])),
        (9, num("m7u15s4k03", "4500 cm³ = ? litres", 4.5, "", "1 litre is 1000 cm³: 4500 ÷ 1000 = 4.5 litres.")),
        (14, num("m7u15s4k04", "Quick check: 2 cm × 3 cm × 10 cm = ? cm³", 60, "", "2 × 3 × 10 = 60 cm³.")),
    ],
    practice={
        "req": [
            num("m7u15s4r01", "4 cm × 3 cm × 2 cm. Volume?", 24, "", "24.", obj="O4"),
            num("m7u15s4r02", "10 cm × 10 cm × 5 cm. Volume?", 500, "", "500.", obj="O4"),
            num("m7u15s4r03", "Cube of side 3 m. Volume (m³)?", 27, "", "27.", obj="O4"),
            num("m7u15s4r04", "7 cm × 6 cm × 2.5 cm. Volume?", 105, "", "105.", obj="O4"),
            num("m7u15s4r05", "A tank holds 15 000 cm³. Litres?", 15, "", "15.", obj="O4"),
            num("m7u15s4r06", "Volume 96 cm³, base 8 cm × 4 cm. Height?", 3, "", "3.", obj="O4"),
            num("m7u15s4r07", "Cube of side 10 cm. Capacity in litres?", 1, "", "1 litre.", obj="O4"),
            mcq("m7u15s4r08", "Volume is measured in …", [("cm³", True, ""), ("cm²", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            num("m7u15s4p01", "A fish tank is 60 cm × 30 cm × 40 cm. Capacity in litres?", 72, "", "72.", obj="O4"),
            num("m7u15s4p02", "How many 3 cm cubes fit in a 12 × 9 × 6 cm box?", 24, "4 × 3 × 2.", "24.", obj="O4"),
            num("m7u15s4p03", "A cube has volume 343 cm³. Side length?", 7, "", "7.", obj="O4"),
            num("m7u15s4p04", "A room is 5 m × 4 m × 2.5 m. Volume (m³)?", 50, "", "50.", obj="O4"),
            num("m7u15s4p05", "A 2 litre carton has base 10 cm × 8 cm. Height (cm)?", 25, "2000 ÷ 80.", "25.", obj="O4"),
            explain("m7u15s4p06", "Two cuboids: 6 × 2 × 2 and 4 × 3 × 2. Do they have the same volume? Explain.", [("both 24", ["24"]), ("yes", ["yes|same"])], 2, "Yes: 6 × 2 × 2 = 24 and 4 × 3 × 2 = 24 cm³ – different shapes, same volume.", "", obj="O4"),
            num("m7u15s4p07", "A pool 25 m × 10 m × 2 m. Volume in litres (1 m³ = 1000 litres)?", 500000, "", "500 000.", obj="O4"),
            num("m7u15s4p08", "A box 20 cm × 15 cm × h holds 4.5 litres. h (cm)?", 15, "4500 ÷ 300.", "15.", obj="O4"),
        ],
        "adv": [
            num("m7u15s4a01", "* Advanced. A cube's side is doubled. How many times bigger is its volume?", 8, "", "2³ = 8.", diff="H", obj="O4"),
            num("m7u15s4a02", "* Advanced. An L-shaped block: 8 × 4 × 3 cuboid with a 3 × 4 × 2 cuboid removed. Volume?", 72, "96 − 24.", "72.", diff="H", obj="O4"),
            num("m7u15s4a03", "* Advanced. How many cm³ in 1 m³?", 1000000, "100 × 100 × 100.", "1 000 000.", diff="VH", obj="O4"),
        ],
        "more": [
            num("m7u15s4m01", "5 × 2 × 3 = ? cm³", 30, "", "30.", obj="O4"),
            num("m7u15s4m02", "Cube of side 2. Volume?", 8, "", "8.", obj="O4"),
            num("m7u15s4m03", "9 × 4 × 5 = ?", 180, "", "180.", obj="O4"),
            num("m7u15s4m04", "3000 cm³ in litres?", 3, "", "3.", obj="O4"),
            num("m7u15s4m05", "Volume 80, base 4 × 5. Height?", 4, "", "4.", obj="O4"),
            num("m7u15s4m06", "Cube of side 1.5. Volume?", 3.375, "", "3.375.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 15.5 Calculating the surface area of cubes and cuboids
# =====================================================================================================
NOTES[(15, "15.5")] = L(
    H("Wrapping a present",
      "A gift box is **20 cm long, 15 cm wide and 10 cm high**. You want to cover every face with wrapping paper, with no overlaps.",
      "How much paper do you need? Hint: open the box out flat. Try it before you read on.",
      fig=CUB("20 cm", "15 cm", "10 cm")),
    R("Nets",
      "A cuboid's net has 6 rectangles in 3 matching pairs.",
      qq=num("m7u15s5t01", "How many faces does a cuboid have?", 6, "", "6.")),
    I("Surface area",
      "The **surface area** is the total area of all the faces – the area of its net. A cuboid has 3 pairs of identical faces:",
      table=[["Pair", "Faces", "Area"], ["top and bottom", "20 × 15", "2 × 300 = 600"], ["front and back", "20 × 10", "2 × 200 = 400"], ["two ends", "15 × 10", "2 × 150 = 300"], ["total", "", "1300 cm²"]],
      then=["**Surface area of a cuboid = 2lw + 2lh + 2wh.** The present needs 1300 cm² of paper."]),
    I("Cubes and nets",
      "A cube has 6 identical square faces: **surface area = 6 × side²**. A 5 cm cube: 6 × 25 = 150 cm².",
      fig=CELLS([[1, 0], [0, 1], [1, 1], [2, 1], [3, 1], [1, 2]], 4, 3),
      then=["Surface area is in **square** units (cm²) – it is an area, not a volume."]),
    Y("Cube",
      num("m7u15s5t02", "Surface area of a cube of side 3 cm (cm²)?", 54, "6 faces of 9 cm².", "54.", errs=[(27, "That is the volume."), (9, "That is one face.")])),
    M("How do I find the surface area of a cuboid?",
      "Sketch the cuboid or its net; label length, width and height.",
      "Find the area of the three different faces: l × w, l × h, w × h.",
      "Double each (opposite faces are equal) and add.",
      "Units are squared; check you have 6 faces."),
    W("A cuboid",
      "Find the surface area of a cuboid 6 cm × 4 cm × 3 cm.",
      [("6 × 4 = 24, 6 × 3 = 18, 4 × 3 = 12", "three faces"), ("2 × (24 + 18 + 12) = 108", "")],
      "108 cm²"),
    W("An open box",
      "A box with no lid is 30 cm × 20 cm × 15 cm. How much cardboard?",
      [("bottom: 30 × 20 = 600 (only one)", "no top"), ("front + back: 2 × 30 × 15 = 900", ""), ("ends: 2 × 20 × 15 = 600", ""), ("total 2100 cm²", "")],
      "2100 cm²"),
    W("From surface area to side",
      "A cube has surface area 96 cm². Find its side length.",
      [("one face: 96 ÷ 6 = 16", ""), ("side = 4 (because 4 × 4 = 16)", "")],
      "4 cm"),
    W("Painting a room",
      "A room is 4 m × 3 m × 2.5 m. Paint the four walls (not floor or ceiling). Area?",
      [("2 × 4 × 2.5 = 20", ""), ("2 × 3 × 2.5 = 15", ""), ("total 35 m²", "")],
      "35 m²"),
    Y("Cuboid",
      num("m7u15s5t03", "Surface area of a cuboid 5 cm × 2 cm × 1 cm (cm²)?", 34, "2(10 + 5 + 2).", "34.", errs=[(17, "Double it: opposite faces."), (10, "That is the volume.")])),
    ER("Counting only three faces",
       "Find the surface area of a 4 × 3 × 2 cuboid.",
       ["4 × 3 = 12, 4 × 2 = 8, 3 × 2 = 6", "Surface area = 12 + 8 + 6 = 26"],
       1,
       "That is only 3 faces. Each face has an identical opposite face: 2 × 26 = 52.",
       [("Surface area = 2 × 26 = 52", "")],
       "Find the first wrong line.", id="m7u15s5t04"),
    X("Volume vs surface area",
      "Volume = space inside (cm³); surface area = covering of the outside (cm²)."),
    T("Real life",
      "Packaging designers try to hold the most volume with the least surface area (less card, less cost)."),
    K("What to remember",
      "Surface area = total area of all faces (the net).",
      "Cuboid: 2lw + 2lh + 2wh.",
      "Cube: 6 × side².",
      "Units are square units (cm², m²)."),
    stops=[
        (0, num("m7u15s5k01", "Before you go on: paper to cover a 20 × 15 × 10 cm box (cm²)?", 1300, "Three pairs of faces.", "The faces are 300, 200 and 150. That is 650, and 2 × 650 = 1300 cm².", errs=[(3000, "That is the volume in cm³.")])),
        (4, num("m7u15s5k02", "A cube has sides of 2 cm. What is its surface area, in cm²?", 24, "How big is one face? How many faces are there?", "One face is 2 × 2 = 4 cm², and 6 × 4 = 24 cm².", errs=[(8, "That is 2 × 2 × 2, the volume. Add the areas of the 6 faces."), (4, "That is only one face.")])),
        (9, num("m7u15s5k03", "A cuboid is 3 by 3 by 1 units. What is its surface area, in square units?", 30, "Find the areas of the three different faces. Each face comes twice.", "The faces are 9, 3 and 3. That is 15, and 2 × 15 = 30 square units.", errs=[(15, "Each face comes twice."), (9, "That is 3 × 3 × 1, the volume. Add the areas of the faces.")])),
        (14, num("m7u15s5k04", "Quick check: cube with surface area 150 cm². Side (cm)?", 5, "", "One face is 150 ÷ 6 = 25 cm², and 5 × 5 = 25: 5 cm.")),
    ],
    practice={
        "req": [
            num("m7u15s5r01", "Cube of side 4 cm. Surface area?", 96, "", "96.", obj="O5"),
            num("m7u15s5r02", "Cuboid 5 × 3 × 2. Surface area?", 62, "", "62.", obj="O5"),
            num("m7u15s5r03", "Cuboid 10 × 4 × 2. Surface area?", 136, "", "136.", obj="O5"),
            num("m7u15s5r04", "Cube of side 10 cm. Surface area?", 600, "", "600.", obj="O5"),
            num("m7u15s5r05", "Cuboid 6 × 6 × 2. Surface area?", 120, "", "120.", obj="O5"),
            mcq("m7u15s5r06", "Surface area is measured in …", [("cm²", True, ""), ("cm³", False, "")], "", "", obj="O5"),
            num("m7u15s5r07", "Cuboid 7 × 2 × 1. Surface area?", 46, "", "46.", obj="O5"),
            num("m7u15s5r08", "Cube with surface area 54 cm². Side?", 3, "", "3.", obj="O5"),
        ],
        "prac": [
            num("m7u15s5p01", "Open box (no lid) 10 × 8 × 5. Surface area?", 260, "80 + 100 + 80.", "260.", obj="O5"),
            num("m7u15s5p02", "Cuboid 2.5 × 2 × 4. Surface area?", 46, "", "2(5 + 10 + 8) = 46.", obj="O5"),
            num("m7u15s5p03", "Paint covers 10 m² per litre. A 3 m × 2 m × 1 m crate is painted all over. Litres?", 2.2, "22 m².", "2.2.", obj="O5"),
            num("m7u15s5p04", "Two 1 cm cubes are joined face to face. Surface area of the new shape?", 10, "12 − 2.", "10.", obj="O5"),
            explain("m7u15s5p05", "Explain why a cube's surface area is 6 × side².", [("6 faces", ["6|six"]), ("each face a square side²", ["square|side ?²|side ?\\^ ?2|side × side"])], 2, "A cube has 6 faces, each a square with area side × side, so the total is 6 × side².", "", obj="O5"),
            num("m7u15s5p06", "Cuboid 8 × 5 × h has surface area 158. Find h.", 3, "2(40 + 8h + 5h) = 158.", "3.", diff="H", obj="O5"),
            mcq("m7u15s5p07", "Which uses less card to make? (Both hold 64 cm³)", [("4 × 4 × 4 cube (96 cm²)", True, ""), ("16 × 2 × 2 cuboid (136 cm²)", False, "")], "", "", diff="H", obj="O5"),
            num("m7u15s5p08", "A room 5 m × 4 m × 3 m: area of the 4 walls (m²)?", 54, "", "54.", obj="O5"),
        ],
        "adv": [
            num("m7u15s5a01", "* Advanced. A cube's side is doubled. How many times bigger is its surface area?", 4, "", "4.", diff="H", obj="O5"),
            num("m7u15s5a02", "* Advanced. 8 one-centimetre cubes make a 2 × 2 × 2 cube. Surface area?", 24, "", "24.", diff="H", obj="O5"),
            num("m7u15s5a03", "* Advanced. The same 8 cubes in a 1 × 1 × 8 row. Surface area?", 34, "2(8 + 8 + 1).", "34.", diff="VH", obj="O5"),
        ],
        "more": [
            num("m7u15s5m01", "Cube side 1. Surface area?", 6, "", "6.", obj="O5"),
            num("m7u15s5m02", "Cube side 5. Surface area?", 150, "", "150.", obj="O5"),
            num("m7u15s5m03", "Cuboid 4 × 2 × 1. Surface area?", 28, "", "28.", obj="O5"),
            num("m7u15s5m04", "Cuboid 3 × 3 × 3. Surface area?", 54, "", "54.", obj="O5"),
            num("m7u15s5m05", "Cuboid 6 × 2 × 2. Surface area?", 56, "", "56.", obj="O5"),
            num("m7u15s5m06", "Cube with SA 24. Side?", 2, "", "2.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): a unit square with its sides in the smaller unit (the learner squares the
# factor); rectangles and fields with their sides; triangles with a dashed red height; cuboids with their edges.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
_U = {"m": ("1 m", "100 cm"), "cm": ("1 cm", "10 mm"), "ha": ("1 ha", "100 m"), "km": ("1 km", "1000 m")}
_n = lambda t: t.replace(" ", "").replace(" ", "")


def USQ(big):
    a, b = _U[big]
    side = b if big != "ha" else "100 m"
    return {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": [side, side, "", ""], "right": [0, 1, 2, 3], "note": "1 hectare" if big == "ha" else f"{a}²"}


def RECT(a, b, ang=None):
    return {"kind": "shape", "pts": [[0, 0], [5, 0], [5, 3.2], [0, 3.2]], "s": [a, b, "", ""], "right": [0, 1, 2, 3]}


def TRI(b, h, off=0.3, right=False):
    pts = [[0, 0], [4, 0], [0, 3]] if right else [[0, 0], [5, 0], [5 * off, 3.2]]
    return {"kind": "shape", "pts": pts, "s": [b, "", h], "right": [0]} if right else {"kind": "shape", "pts": pts, "s": [b, "", ""], "alt": {"v": 2, "t": h}}


def CUB(a, b, c):
    return {"kind": "solid", "solid": "cuboid", "labels": {"a": a, "b": b, "c": c}}


def _pic(q):
    p = q["prompt"]
    m = _re.match(r"^(?:Change )?([\d.,  ]+) (m|cm|mm|km|ha)²? (?:to|in) (m|cm|mm|ha|km)²?", p)
    if m:
        big = {"m": "m", "cm": "cm", "km": "km", "ha": "ha"}.get(m[2] if m[2] in ("m", "km", "ha") and m[3] != "km" else m[3] if m[3] in ("m", "cm", "ha") else m[2])
        if m[2] == "cm" and m[3] == "m": big = "m"
        if m[2] == "mm" and m[3] == "cm": big = "cm"
        if m[2] == "cm" and m[3] == "mm": big = "cm"
        if m[2] == "m" and m[3] == "ha": big = "ha"
        if m[2] == "ha" and m[3] == "m": big = "ha"
        if m[2] == "km" and m[3] == "ha": big = "km"
        return USQ(big) if big in _U else None
    m = _re.match(r"^How many hectares in ([\d.]+) km²", p)
    if m: return USQ("km")
    m = _re.match(r"^Base ([\d.]+)( ?c?m)?, height ([\d.]+)( ?c?m)?(?:, slanted side ([\d.]+) cm)?\.", p)
    if m:
        u = (m[2] or "").strip(); f = TRI(f"{m[1]} {u}".strip(), f"{m[3]} {u}".strip(), 0.75 if m[5] else 0.3)
        if m[5]: f["s"][1] = f"{m[5]} cm"
        return f
    m = _re.match(r"^(?:Right-angled triangle, legs|Legs) ([\d.]+)(?: cm)? and ([\d.]+)( cm)?", p)
    if m: return TRI(f"{m[2]}{m[3] or ''}", f"{m[1]}{m[3] or ''}", right=True)
    m = _re.match(r"^Area ([\d.]+) ?(cm²|m²)?, base ([\d.]+) ?(cm|m)?\. Height", p)
    if m: return TRI(f"{m[3]} {m[4] or ''}".strip(), "?")
    m = _re.match(r"^Area ([\d.]+) ?(cm²|m²)?, height ([\d.]+) ?(cm|m)?\. Base", p)
    if m: return TRI("?", f"{m[3]} {m[4] or ''}".strip())
    m = _re.match(r"^Volume ([\d.]+)(?: cm³)?, base ([\d.]+)(?: cm)? × ([\d.]+)( cm)?\. Height", p)
    if m: return CUB(f"{m[2]}{m[4] or ''}", f"{m[3]}{m[4] or ''}", "?")
    m = _re.match(r"^(?:Cube of side|Cube side) ([\d.]+)( ?c?m)?", p)
    if m: s = f"{m[1]}{m[2] or ''}"; return CUB(s, s, s)
    m = _re.search(r"([\d.]+) ?(cm|m)? × ([\d.]+) ?(cm|m)? × ([\d.]+|h) ?(cm|m)?", p)
    if m: u = lambda i: f"{m[i]} {m[i + 1] or ''}".strip(); return CUB(u(1), u(3), u(5))
    m = _re.search(r"([\d.,  ]+) ?(mm|cm|m|km)? (?:×|by) ([\d.,  ]+) ?(mm|cm|m|km)", p)
    if m: return RECT(f"{_n(m[1])} {m[2] or m[4]}", f"{_n(m[3])} {m[4]}")
    return None


add_figs(NOTES, {
    "m7u15s1r08": USQ("m"),
    "m7u15s1p04": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [1, 0], [1, 1], [0, 1]]}, {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]]}], "caps": ["one tile: 20 cm × 20 cm", "1 m² = 100 cm × 100 cm"]},
    "m7u15s1p06": USQ("cm"),
    "m7u15s1a02": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]]}, {"kind": "shape", "pts": [[0, 0], [1, 0], [1, 1], [0, 1]]}], "caps": ["1 m × 1 m", "5 mm × 5 mm"]},
    "m7u15s1a03": RECT("1.5 m", "?"),
    "m7u15s2r06": USQ("ha"),
    "m7u15s2p01": RECT("240 m", "?"),
    "m7u15s2p03": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["?", "", "", ""], "right": [0, 1, 2, 3], "note": "area 4 ha"},
    "m7u15s2p05": USQ("ha"),
    "m7u15s2p08": TRI("", "", 0.6) | {"note": "area 9000 m²"},
    "m7u15s2a02": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4], [0, 4]], "s": ["1.5w", "w", "", ""], "right": [0, 1, 2, 3], "note": "area 2.4 ha"},
    "m7u15s2a03": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]]}, {"kind": "shape", "pts": [[0, 0], [1.25, 0], [1.25, 1], [0, 1]]}], "caps": ["1 ha: 100 m × 100 m", "one plot: 25 m × 20 m"]},
    "m7u15s3r08": TRI("base", "height"),
    "m7u15s3p03": {"kind": "row", "items": [TRI("40 cm", "15 cm", 0.5), TRI("40 cm", "30 cm", 0.5)], "caps": ["small triangle", "big triangle"]},
    "m7u15s3p04": {"kind": "coord", "x": [-1, 7], "y": [-1, 6], "polys": [{"pts": [[0, 0], [6, 0], [2, 5]]}]},
    "m7u15s3p05": {"kind": "shape", "pts": [[0, 0], [8, 0], [8, 3], [4, 5.5], [0, 3]], "s": ["8 m", "3 m", "", "", ""], "right": [0, 1], "note": "triangle on top: height 2.5 m"},
    "m7u15s3p06": TRI("b", "h", 0.35),
    "m7u15s3p07": {"kind": "row", "items": [TRI("", "", 0.3), TRI("", "", 0.6)], "caps": ["base 10 cm, height 4 cm", "base 10 cm, height 6 cm"]},
    "m7u15s3p08": TRI("2.4 m", "150 cm"),
    "m7u15s3a01": {"kind": "coord", "x": [-3, 5], "y": [0, 8], "polys": [{"pts": [[-2, 1], [4, 1], [1, 7]]}]},
    "m7u15s3a02": {"kind": "shape", "pts": [[0, 0], [10, 0], [10, 5], [5, 10], [0, 10]], "s": ["10 cm", "", "", "", "10 cm"], "right": [0, 1, 4]},
    "m7u15s3a03": {"kind": "row", "items": [TRI("", "", 0.5), TRI("", "", 1.4)], "caps": ["base 6 cm, height 4 cm", "base 6 cm, height 4 cm"]},
    "m7u15s4r05": CUB("", "", "") | {"note": "holds 15 000 cm³"},
    "m7u15s4r07": CUB("10 cm", "10 cm", "10 cm"),
    "m7u15s4p01": CUB("60 cm", "30 cm", "40 cm"),
    "m7u15s4p02": {"kind": "row", "items": [CUB("12 cm", "9 cm", "6 cm"), CUB("3 cm", "3 cm", "3 cm")], "caps": ["box", "small cube"]},
    "m7u15s4p03": CUB("?", "?", "?") | {"note": "volume 343 cm³"},
    "m7u15s4p05": CUB("10 cm", "8 cm", "?") | {"note": "2 litres"},
    "m7u15s4p06": {"kind": "row", "items": [CUB("6", "2", "2"), CUB("4", "3", "2")]},
    "m7u15s4p07": CUB("25 m", "10 m", "2 m"),
    "m7u15s4a02": {"kind": "solid", "solid": "cuboid", "labels": {"a": "8", "b": "4", "c": "3"}, "note": "a 3 × 4 × 2 block is cut away"},
    "m7u15s5r08": CUB("?", "?", "?") | {"note": "surface area 54 cm²"},
    "m7u15s5p01": CUB("10", "8", "5") | {"note": "no lid"},
    "m7u15s5p03": CUB("3 m", "2 m", "1 m"),
    "m7u15s5p04": {"kind": "row", "items": [CUB("1 cm", "1 cm", "1 cm"), CUB("1 cm", "1 cm", "1 cm")], "caps": ["joined face to face", ""]},
    "m7u15s5p05": CUB("s", "s", "s"),
    "m7u15s5p07": {"kind": "row", "items": [CUB("4", "4", "4"), CUB("8", "4", "2")]},
    "m7u15s5p08": CUB("5 m", "4 m", "3 m") | {"note": "walls only"},
    "m7u15s5a02": CUB("2 cm", "2 cm", "2 cm"),
    "m7u15s5a03": CUB("8 cm", "1 cm", "1 cm"),
})
auto_figs(NOTES, _pic)
test_pic = _pic


def _tpic(q):
    """Unit Test prompts: the solid or triangle with the given measures and the asked one as ? (unit conversions stay without a picture)"""
    p = q["prompt"]
    m = _re.search(r"cube with edges of (\d+) cm", p)
    if m: return CUB(*[f"{m[1]} cm"] * 3)
    m = _re.search(r"cube has a (surface area|volume) of (\d+) cm", p)
    if m: return CUB("?", "?", "?") | {"note": f"{m[1]} {m[2]} cm{'²' if m[1][0] == 's' else '³'}"}
    m = _re.search(r"volume (\d+) cm³, length (\d+) cm and width (\d+) cm", p)
    if m: return CUB(f"{m[2]} cm", f"{m[3]} cm", "?")
    m = _re.search(r"triangle has area (\d+) cm² and (base|height) (\d+) cm", p)
    if m: return TRI(f"{m[3]} cm", "?") if m[2] == "base" else TRI("?", f"{m[3]} cm")
    m = _re.search(r"base (\d+) cm, height (\d+) cm and a sloping side of (\d+) cm", p)
    if m: f = TRI(f"{m[1]} cm", f"{m[2]} cm", 0.85); f["s"][1] = f"{m[3]} cm"; return f
    m = _re.search(r"triangle with base (\d+) cm and height (\d+) cm", p)
    if m: return TRI(f"{m[1]} cm", f"{m[2]} cm")
    m = _re.search(r"two identical triangles, each with base (\d+) cm and height (\d+) cm", p)
    if m: return {"kind": "row", "items": [TRI("", "", 0.5), TRI("", "", 0.5)], "caps": [f"base {m[1]} cm, height {m[2]} cm"] * 2}
    if "volume and surface area of a box" in p: return CUB("length", "width", "height")
    if "1 cm² = 100 mm²" in p: return USQ("cm")
    return None if _re.search(r"hectare|Change ", p) else _pic(q)


test_pic = _tpic
