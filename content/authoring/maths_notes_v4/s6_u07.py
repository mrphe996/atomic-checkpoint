# -*- coding: utf-8 -*-
"""Stage 6 · Unit 7 Exploring measures – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SH = lambda pts, **k: dict({"kind": "shape", "pts": pts}, **k)


def hm(id, prompt, h, m, hint, reason, **kw):
    s = f"{h} h {m} min"
    rx = rf"/^\s*{h}\s*(h|hours?|hrs?)\s*(and\s*)?{m}\s*(min|mins|minutes?|m)\s*$/i"
    like = next(f"{a} h {b} min" for a, b in ((2, 15), (1, 40), (3, 20)) if a != h and b != m)   # an example that gives no part of the answer away (EXAMPLE-ANSWER-01)
    return short(id, prompt + f" Write it like {like}.", [s, rx], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 7.1 Rectangles and triangles
# =====================================================================================================
NOTES[(7, "7.1")] = L(
    H("Sail design",
      "A boat's sail is a **right-angled triangle**: 4 m along the bottom and 6 m up the mast.",
      "How much sail cloth is needed? Could a rectangle help you work it out? Think about it before you read on."),
    R("Area of a rectangle",
      "Area = length × width; units cm², m².",
      qq=num("m6u07s1t01", "Area of a rectangle 7 cm by 5 cm (cm²)?", 35, "", "35.")),
    I("Triangles are half a rectangle",
      "Draw a rectangle round a right-angled triangle: the triangle is exactly **half** of it.",
      "Sail: rectangle 4 × 6 = 24 m², so the sail is **12 m²**.",
      fig=SH([[0, 0], [4, 0], [0, 6]], s=["4 m", "", "6 m"], right=[0])),
    I("Any triangle",
      "This works for any triangle: **area = ½ × base × height**, where the **height** is measured at right angles to the base (from the base up to the top corner).",
      "Estimate areas on squared paper by counting whole squares and pairing up part squares."),
    Y("Triangle",
      num("m6u07s1t02", "Triangle base 10 cm, height 3 cm. Area (cm²)?", 15, "", "15.")),
    M("How do I find the area of a triangle?",
      "Find the base and the height (at right angles to the base).",
      "Picture the rectangle base × height.",
      "Halve it.",
      "Write square units."),
    W("Not right-angled",
      "Triangle base 8 cm, height 5 cm.",
      [("rectangle 8 × 5 = 40", ""), ("half = 20", "")],
      "20 cm²"),
    W("Find the height",
      "A triangle has area 18 cm² and base 6 cm. Height?",
      [("rectangle would be 36 cm²", ""), ("36 ÷ 6 = 6", "")],
      "6 cm"),
    W("Estimate",
      "On a grid a triangle covers 9 whole squares and 6 half squares.",
      [("9 + 3 = 12", "")],
      "about 12 squares"),
    W("Compound",
      "A house-shaped sign: rectangle 6 × 4 with a triangle (base 6, height 3) on top.",
      [("24 + 9 = 33", "")],
      "33"),
    Y("Height",
      num("m6u07s1t03", "Area 20 cm², base 5 cm. Height?", 8, "", "8 cm.")),
    ER("Forgot to halve",
       "Triangle base 9 m, height 4 m.",
       ["9 × 4 = 36 m²"],
       0,
       "A triangle is half the rectangle: 36 ÷ 2 = 18 m².",
       [("½ × 9 × 4 = 18 m²", "")],
       "Find the first wrong line.", id="m6u07s1t04"),
    X("Forgetting the half",
      "Triangle = half of base × height."),
    T("Real life",
      "Sails, roofs, garden beds and road signs use triangle areas to work out materials."),
    K("What to remember",
      "Rectangle: length × width.",
      "Triangle: ½ × base × height.",
      "Height is at right angles to the base.",
      "Square units."),
    stops=[
        (0, num("m6u07s1k01", "A boat's sail is a right-angled triangle. It is 4 metres along the bottom and 6 metres high. What is its area, in m²?", 12, "The triangle is half of a rectangle.", "4 × 6 ÷ 2 = 12 m².", errs=[(24, "That is the whole rectangle. The sail is half of it.")])),
        (4, mcq("m6u07s1k02", "A triangle is … of its rectangle", [("half", True, ""), ("a quarter", False, "")], "", "")),
        (9, num("m6u07s1k03", "Base 8, height 5. Area?", 20, "", "")),
        (14, num("m6u07s1k04", "Quick check: a triangle has a base of 2 cm and a height of 7 cm. What is its area, in cm²?", 7, "The triangle is half of a rectangle.", "2 × 7 ÷ 2 = 7 cm².", errs=[(14, "That is the whole rectangle. The triangle is half of it.")])),
    ],
    practice={
        "req": [
            num("m6u07s1r01", "Base 6, height 4?", 12, "", "", obj="O1"),
            num("m6u07s1r02", "Base 12, height 5?", 30, "", "", obj="O1"),
            num("m6u07s1r03", "Base 7, height 2?", 7, "", "", obj="O1"),
            num("m6u07s1r04", "Base 9, height 9?", 40.5, "", "", obj="O1"),
            num("m6u07s1r05", "Rectangle 12 × 3?", 36, "", "", obj="O1"),
            num("m6u07s1r06", "Area 24, base 8. Height?", 6, "", "", obj="O1"),
            num("m6u07s1r07", "Area 10, height 4. Base?", 5, "", "", obj="O1"),
            mcq("m6u07s1r08", "Units of area?", [("cm²", True, ""), ("cm", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m6u07s1p01", "A triangle sail: base 3.5 m, height 4 m. Area?", 7, "", "", obj="O1"),
            num("m6u07s1p02", "Square 10 cm cut along a diagonal. Area of one triangle?", 50, "", "", obj="O1"),
            num("m6u07s1p03", "Rectangle 8 × 6 with a triangle (base 8, height 6) cut away. Area left?", 24, "", "", obj="O1"),
            explain("m6u07s1p04", "Explain why the area of a triangle is half of base × height.", [("rectangle around it", ["rectangle"]), ("two equal halves", ["half|two|double"])], 2, "A triangle fits inside a rectangle of base × height, and it takes up exactly half of it.", "", obj="O1"),
            num("m6u07s1p05", "Grid triangle: 14 whole squares and 8 half squares. Estimated area?", 18, "", "", obj="O1"),
            num("m6u07s1p06", "Two identical triangles (base 6, height 5) make a rectangle. Rectangle area?", 30, "", "", obj="O1"),
            num("m6u07s1p07", "A triangular garden: base 20 m, height 15 m. Seed for 1 m² costs $2. Cost ($)?", 300, "", "", obj="O1"),
            mcq("m6u07s1p08", "Triangles with base 6, height 4 and base 4, height 6 have …", [("the same area", True, ""), ("different areas", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m6u07s1a01", "* Advanced. A triangle and a square have the same area. Triangle base 8, height 9. Square side?", 6, "Area 36.", "", diff="H", obj="O1"),
            explain("m6u07s1a02", "* Advanced. Draw two different triangles with area 12 cm². Give their bases and heights.", [("two pairs multiplying to 24", ["6.*4|8.*3|12.*2|24.*1"])], 1, "e.g. base 6, height 4; base 8, height 3 (base × height = 24).", "", diff="H", obj="O1"),
            num("m6u07s1a03", "* Advanced. A kite has diagonals 10 cm and 6 cm. Area (split into two triangles)?", 30, "Two triangles base 10, height 3.", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m6u07s1m01", "Base 4, height 2?", 4, "", "", obj="O1"),
            num("m6u07s1m02", "Base 10, height 10?", 50, "", "", obj="O1"),
            num("m6u07s1m03", "Rectangle 5 × 5?", 25, "", "", obj="O1"),
            num("m6u07s1m04", "Base 3, height 6?", 9, "", "", obj="O1"),
            num("m6u07s1m05", "Area 15, base 5. Height?", 6, "", "", obj="O1"),
            num("m6u07s1m06", "Base 1, height 1?", 0.5, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 7.2 Time
# =====================================================================================================
NOTES[(7, "7.2")] = L(
    H("Film length",
      "A streaming app says a film lasts **2.25 hours**. Another says **2 h 25 min**.",
      "Are these the same? Which is longer? Think about it before you read on."),
    R("Time facts",
      "1 hour = 60 minutes; 1 minute = 60 seconds.",
      qq=num("m6u07s2t01", "How many minutes in 3 hours?", 180, "", "180.")),
    I("Decimal hours to hours and minutes",
      "A decimal of an hour is a fraction of **60 minutes**:",
      table=[["Decimal", "Fraction", "Minutes"], ["0.5 h", "½ h", "30 min"], ["0.25 h", "¼ h", "15 min"], ["0.75 h", "¾ h", "45 min"], ["0.1 h", "1/10 h", "6 min"], ["0.2 h", "1/5 h", "12 min"]],
      then=["2.25 h = 2 h 15 min, so **2 h 25 min is longer** (by 10 min)."]),
    I("Hours and minutes to decimal hours",
      "Divide the minutes by 60: 1 h 30 min = 1.5 h; 3 h 12 min = 3 + 12/60 = **3.2 h**.",
      "Decimal minutes work the same way: 2.5 min = 2 min 30 s."),
    Y("Convert",
      hm("m6u07s2t02", "Write 1.75 hours in hours and minutes.", 1, 45, "0.75 × 60.", "1 h 45 min.")),
    M("How do I convert between decimal and mixed time units?",
      "Separate the whole hours from the decimal part.",
      "Decimal → minutes: × 60.",
      "Minutes → decimal: ÷ 60.",
      "Check: 0.5 h is 30 min, not 50 min."),
    W("Decimal to mixed",
      "3.4 hours.",
      [("0.4 × 60 = 24", "")],
      "3 h 24 min"),
    W("Mixed to decimal",
      "4 h 45 min.",
      [("45 ÷ 60 = 0.75", "")],
      "4.75 h"),
    W("Seconds",
      "4.2 minutes in minutes and seconds.",
      [("0.2 × 60 = 12 s", "")],
      "4 min 12 s"),
    W("Pay",
      "Paid $12 per hour for 2 h 30 min.",
      [("2.5 h × 12 = 30", "")],
      "$30"),
    Y("Decimal",
      num("m6u07s2t03", "Write 1 h 6 min as a decimal number of hours.", 1.1, "6 ÷ 60.", "1.1.")),
    ER("Treated the decimal as minutes",
       "Write 1.5 hours in hours and minutes.",
       ["1 h 50 min"],
       0,
       "0.5 of an hour is half of 60 minutes = 30 minutes: 1 h 30 min.",
       [("0.5 × 60 = 30", ""), ("1 h 30 min", "")],
       "Find the first wrong line.", id="m6u07s2t04"),
    X("Reading 1.5 h as 1 h 50 min",
      "An hour has 60 minutes, not 100."),
    T("Real life",
      "Timesheets, apps and sports results often use decimal hours or minutes."),
    K("What to remember",
      "1 h = 60 min.",
      "Decimal → minutes: × 60.",
      "Minutes → decimal: ÷ 60.",
      "0.5 h = 30 min, 0.25 h = 15 min, 0.1 h = 6 min."),
    stops=[
        (0, mcq("m6u07s2k01", "Before you go on: longer?", [("2 h 25 min", True, ""), ("2.25 h", False, "")], "", "")),
        (4, num("m6u07s2k02", "0.1 h in minutes?", 6, "", "")),
        (9, num("m6u07s2k03", "3 h 12 min as decimal hours?", 3.2, "", "")),
        (14, num("m6u07s2k04", "Quick check: 0.75 h in minutes?", 45, "", "")),
    ],
    practice={
        "req": [
            hm("m6u07s2r01", "2.5 h?", 2, 30, "", "", obj="O2"),
            hm("m6u07s2r02", "1.25 h?", 1, 15, "", "", obj="O2"),
            hm("m6u07s2r03", "3.2 h?", 3, 12, "", "", obj="O2"),
            num("m6u07s2r04", "1 h 30 min as decimal hours?", 1.5, "", "", obj="O2"),
            num("m6u07s2r05", "2 h 15 min as decimal hours?", 2.25, "", "", obj="O2"),
            num("m6u07s2r06", "0.4 h in minutes?", 24, "", "", obj="O2"),
            num("m6u07s2r07", "1.5 min in seconds?", 90, "", "", obj="O2"),
            num("m6u07s2r08", "45 min as a decimal of an hour?", 0.75, "", "", obj="O2"),
        ],
        "prac": [
            hm("m6u07s2p01", "4.6 h?", 4, 36, "", "", obj="O2"),
            num("m6u07s2p02", "5 h 48 min as decimal hours?", 5.8, "", "", obj="O2"),
            num("m6u07s2p03", "A runner takes 3.75 min. In seconds?", 225, "", "", obj="O2"),
            explain("m6u07s2p04", "Explain why 0.3 hours is 18 minutes.", [("× 60", ["60"]), ("18", ["18"])], 2, "0.3 of 60 minutes = 0.3 × 60 = 18 minutes.", "", obj="O2"),
            num("m6u07s2p05", "Work 7.5 hours at $10 per hour. Pay ($)?", 75, "", "", obj="O2"),
            mcq("m6u07s2p06", "Longer?", [("1.6 h (1 h 36 min)", True, ""), ("1 h 30 min", False, "")], "", "", obj="O2"),
            hm("m6u07s2p07", "A journey takes 2.15 h?", 2, 9, "0.15 × 60.", "", obj="O2"),
            num("m6u07s2p08", "Total of 1 h 20 min and 2 h 40 min, as decimal hours?", 4, "", "", obj="O2"),
        ],
        "adv": [
            num("m6u07s2a01", "* Advanced. 90 km at 60 km/h. Time in hours?", 1.5, "", "", diff="H", obj="O2"),
            hm("m6u07s2a02", "* Advanced. A film starts at 18:40 and lasts 2.4 h. How long is that?", 2, 24, "", "", diff="H", obj="O2"),
            num("m6u07s2a03", "* Advanced. Same film: end time as a 24-hour time (hhmm, e.g. 2104)?", 2104, "18:40 + 2 h 24 min.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m6u07s2m01", "0.5 h in minutes?", 30, "", "", obj="O2"),
            num("m6u07s2m02", "0.25 h in minutes?", 15, "", "", obj="O2"),
            num("m6u07s2m03", "2 h in minutes?", 120, "", "", obj="O2"),
            num("m6u07s2m04", "30 min in hours?", 0.5, "", "", obj="O2"),
            num("m6u07s2m05", "1.5 h in minutes?", 90, "", "", obj="O2"),
            num("m6u07s2m06", "0.2 h in minutes?", 12, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps, tri_pts
add_figs(NOTES, {"m6u07s1p02": steps("m6u07s1p02", "A square of side 10 cm is cut along a diagonal. What is the area of one triangle (cm²)? Show your working.", 50, [[100, 50]],
    ["10 × 10 = 100", "100 ÷ 2 = 50"], "Find the area of the square, then halve it.", "The square is 10 × 10 = 100 cm², so each triangle is 100 ÷ 2 = 50 cm².",
    traps=[(100, "That is the whole square. The diagonal cuts it into two equal triangles."), (20, "That is half the perimeter, not the area.")], unit="cm²", diff="M", obj="O1",
    fig={"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["10 cm", "", "", ""], "right": [0, 1, 2, 3]})})
