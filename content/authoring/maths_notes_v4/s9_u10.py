# -*- coding: utf-8 -*-
"""Stage 9 · Unit 10 Graphs – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import ex

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)

# =====================================================================================================
# 10.1 Functions
# =====================================================================================================
NOTES[(10, "10.1")] = L(
    H("Pens and pencils",
      "Pencils cost **$2** and pens cost **$6**. Kofi spends exactly **$30** on pencils and pens.",
      "How many of each could he have bought? Is there only one answer? Try it before you read on."),
    R("Equations with two letters",
      "x + y = 10 has many solutions: (3, 7), (4.5, 5.5), …",
      qq=num("m9u10s1t01", "If a + b = 37 and a = 25, what is b?", 12, "", "12.")),
    I("Functions of two variables",
      "A **function** can link two quantities: if Kofi buys c pencils and k pens, **2c + 6k = 30**.",
      "Each pair (c, k) that works is a solution: (15, 0), (12, 1), (9, 2), (6, 3), (3, 4), (0, 5). In real life c and k must be whole numbers.",
      table=[["c (pencils)", "15", "12", "9", "6", "3", "0"], ["k (pens)", "0", "1", "2", "3", "4", "5"]]),
    I("Two different types",
      "**Linear** functions like 2c + 6k = 30 or y = 3x − 2: one quantity changes by a constant amount when the other increases by 1.",
      "**Inverse** functions like **xy = 24** (e.g. speed × time = distance fixed): as one goes up, the other goes down, but not at a constant rate: (1, 24), (2, 12), (3, 8), (4, 6).",
      "You can describe a function in words ('the total of a and b is 37') or with symbols (a + b = 37)."),
    Y("Solution?",
      mcq("m9u10s1t02", "Is (3, 4) a solution of 2c + 6k = 30?", [("Yes: 6 + 24 = 30", True, ""), ("No", False, "")], "", "")),
    M("How do I use a function with two variables?",
      "Write the rule from the situation.",
      "Choose a value for one variable and solve for the other.",
      "Check whether the values make sense (whole numbers? positive?).",
      "Decide whether the function is linear or inverse."),
    W("Write a function",
      "Tickets: adults $8 (a), children $5 (c). Total $100.",
      [("8a + 5c = 100", "")],
      "8a + 5c = 100"),
    W("Find a value",
      "8a + 5c = 100 with a = 5. c?",
      [("40 + 5c = 100", ""), ("c = 12", "")],
      "12"),
    W("Inverse",
      "A 120 km trip: speed s, time t with st = 120. t when s = 80?",
      [("t = 120 ÷ 80 = 1.5", "")],
      "1.5 hours"),
    W("Words to symbols",
      "'y is 5 less than three times x'.",
      [("y = 3x − 5", "")],
      "y = 3x − 5"),
    Y("Inverse",
      num("m9u10s1t03", "xy = 36. x = 4. y?", 9, "", "9.")),
    ER("Only one answer",
       "Find how many pencils (c) and pens (k) cost $30 (2c + 6k = 30).",
       ["c = 15, k = 0 is THE answer"],
       0,
       "There are several possible answers: (12, 1), (9, 2), (6, 3), (3, 4), (0, 5) also work.",
       [("list all whole-number pairs", "")],
       "Find the first wrong line.", id="m9u10s1t04"),
    X("Expecting one answer from one equation in two unknowns",
      "One equation with two unknowns usually has many solutions."),
    T("Real life",
      "Budgets ('$30 to spend'), mixing and fixed-distance journeys are functions of two variables."),
    K("What to remember",
      "Functions link two variables, e.g. 2c + 6k = 30.",
      "Many pairs can be solutions.",
      "Linear: constant rate. Inverse: xy = constant.",
      "Check answers make sense in context."),
    stops=[
        (0, mcq("m9u10s1k01", "Before you go on: how many answers?", [("several", True, ""), ("exactly one", False, "")], "", "")),
        (4, num("m9u10s1k02", "2c + 6k = 30 with k = 2. c?", 9, "", "")),
        (9, num("m9u10s1k03", "xy = 24, x = 3. y?", 8, "", "")),
        (14, mcq("m9u10s1k04", "Quick check: xy = 24 is …", [("inverse", True, ""), ("linear", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u10s1r01", "x + y = 20, x = 7. y?", 13, "", "", obj="O1"),
            num("m9u10s1r02", "3x + 2y = 24, x = 4. y?", 6, "", "", obj="O1"),
            num("m9u10s1r03", "xy = 50, x = 10. y?", 5, "", "", obj="O1"),
            mcq("m9u10s1r04", "Is (2, 5) a solution of 4x + y = 13?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O1"),
            ex("m9u10s1r05", "'y is double x plus 3'. y = ?", "2x + 3", "", "", lhs="y", obj="O1"),
            mcq("m9u10s1r06", "Which is an inverse function?", [("xy = 12", True, ""), ("x + y = 12", False, "")], "", "", obj="O1"),
            num("m9u10s1r07", "How many whole-number pairs (c, k ≥ 0) solve 2c + 6k = 30?", 6, "", "", obj="O1"),
            num("m9u10s1r08", "5a + 2b = 40, b = 10. a?", 4, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u10s1p01", "8a + 5c = 100 with a and c whole numbers (c ≥ 0). Largest possible a?", 10, "a must be a multiple of 5: a = 10 gives c = 4.", "", obj="O1"),
            num("m9u10s1p02", "A rectangle has area 48 cm². Width 6. Length?", 8, "", "", obj="O1"),
            ex("m9u10s1p03", "Length l and width w of a rectangle with perimeter 40: write w in terms of l.", "20 - l", "", "", v="l", lhs="w", obj="O1"),
            explain("m9u10s1p04", "Explain why speed and time for a fixed 100 km journey form an inverse function.", [("st = 100", ["st ?= ?100|speed ?× ?time|product"]), ("one up, other down", ["increase|decrease|faster|less time|halves|doubles"])], 2, "Speed × time = 100 always, so if speed doubles, time halves – an inverse relationship.", "", obj="O1"),
            mcq("m9u10s1p05", "Points (1, 12), (2, 6), (3, 4) fit …", [("xy = 12", True, ""), ("x + y = 13", False, "")], "", "", obj="O1"),
            num("m9u10s1p06", "Mangoes $3, apples $1.50. Spend $18 on 4 mangoes. Apples?", 4, "", "", obj="O1"),
            ex("m9u10s1p07", "'The total of p and q is 45'. q = ?", "45 - p", "", "", v="p", lhs="q", obj="O1"),
            num("m9u10s1p08", "xy = 36: the value of y when x = 0.5?", 72, "", "", obj="O1"),
        ],
        "adv": [
            num("m9u10s1a01", "* Advanced. 3x + 5y = 60 with x, y positive whole numbers. How many solutions?", 3, "(5, 9), (10, 6), (15, 3).", "", diff="VH", obj="O1"),
            explain("m9u10s1a02", "* Advanced. Describe a real situation for the function x + y = 24.", [("context with total 24", ["24|hours|total|share|sum"])], 1, "e.g. hours awake (x) and asleep (y) in a day add to 24.", "", diff="H", obj="O1"),
            mcq("m9u10s1a03", "* Advanced. For xy = 24, as x doubles, y …", [("halves", True, ""), ("doubles", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u10s1m01", "x + y = 9, x = 2. y?", 7, "", "", obj="O1"),
            num("m9u10s1m02", "xy = 20, x = 5. y?", 4, "", "", obj="O1"),
            num("m9u10s1m03", "2x + y = 10, x = 3. y?", 4, "", "", obj="O1"),
            mcq("m9u10s1m04", "(3, 3) solves x + y = 6?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O1"),
            ex("m9u10s1m05", "'y is 4 more than x'. y = ?", "x + 4", "", "", lhs="y", obj="O1"),
            mcq("m9u10s1m06", "x + y = 10 is …", [("linear", True, ""), ("inverse", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 10.2 Plotting graphs
# =====================================================================================================
NOTES[(10, "10.2")] = L(
    H("Ball drop",
      "A ball is dropped. A sensor records its fall distance: after t seconds it has fallen about **5t²** metres.",
      "Would the graph of distance against time be a straight line? Think about it before you read on."),
    R("Tables of values",
      "y = 2x + 3: x = −1 → 1, x = 0 → 3, x = 1 → 5.",
      qq=num("m9u10s2t01", "y = 2x + 3 at x = 3?", 9, "", "9.")),
    I("Linear graphs, including ax + by = c",
      "**Linear** functions give **straight lines**. For y = mx + c, choose x-values, find y, plot and join.",
      "For **2x + 3y = 12**, the quickest points are where the line crosses the axes: x = 0 → y = 4; y = 0 → x = 6. Plot (0, 4) and (6, 0) and join – a third point checks it: x = 3 → y = 2.",
      fig=CO([-1, 7], [-1, 5], lines=[{"m": -2 / 3, "c": 4, "label": "2x + 3y = 12"}], points=[{"x": 0, "y": 4, "l": "(0, 4)"}, {"x": 6, "y": 0, "l": "(6, 0)"}, {"x": 3, "y": 2, "l": "(3, 2)"}])),
    I("Simple curves",
      "Functions with x² (or 1/x) give **curves**. Plot more points and join with a **smooth** curve, not straight lines.",
      table=[["t (s)", "0", "0.5", "1", "1.5", "2"], ["d = 5t² (m)", "0", "1.25", "5", "11.25", "20"]],
      then=["The ball's graph curves upwards – it falls faster and faster."],
      fig=LG({"min": 0, "max": 2, "step": 0.5, "label": "Time t (s)"}, {"min": 0, "max": 20, "step": 5, "label": "Distance d (m)"}, [{"pts": [[0, 0], [0.25, 0.3125], [0.5, 1.25], [0.75, 2.8125], [1, 5], [1.25, 7.8125], [1.5, 11.25], [1.75, 15.3125], [2, 20]]}])),
    Y("Intercepts",
      num("m9u10s2t02", "3x + 4y = 24 crosses the x-axis at x = ?", 8, "Put y = 0.", "8.")),
    M("How do I plot a graph from a function?",
      "Make a table of values (for ax + by = c, use x = 0 and y = 0).",
      "Choose scales that fit all the values.",
      "Plot the points accurately.",
      "Straight line with a ruler for linear; smooth curve for x² etc."),
    W("y = mx + c",
      "Table for y = 4 − 2x, x from −1 to 3.",
      [("6, 4, 2, 0, −2", "")],
      "points (−1, 6) … (3, −2)"),
    W("ax + by = c",
      "Find where 5x + 2y = 10 crosses the axes.",
      [("x = 0 → y = 5", ""), ("y = 0 → x = 2", "")],
      "(0, 5) and (2, 0)"),
    W("Quadratic table",
      "y = x² − 3 for x = −2 to 2.",
      [("1, −2, −3, −2, 1", "symmetrical")],
      "1, −2, −3, −2, 1"),
    W("Is the point on the line?",
      "Is (4, 1) on 2x + 3y = 12?",
      [("8 + 3 = 11 ≠ 12", "")],
      "no"),
    Y("Curve",
      num("m9u10s2t03", "y = x² + 1 at x = −3?", 10, "", "10.")),
    ER("Joined a curve with straight lines",
       "Plot y = x² for x = −2 to 2.",
       ["plot (−2, 4), (−1, 1), (0, 0), (1, 1), (2, 4)", "join them with a ruler"],
       1,
       "y = x² is a curve: join with a smooth curve, not straight segments.",
       [("smooth U-shaped curve", "")],
       "Find the first wrong line.", id="m9u10s2t04"),
    X("Ruler on a curve",
      "Only linear graphs are straight."),
    T("Real life",
      "Engineers plot stopping distances (curves) and costs (straight lines) to make decisions."),
    K("What to remember",
      "Table → plot → join.",
      "ax + by = c: use the intercepts.",
      "Linear → straight; x² → smooth curve.",
      "Check with an extra point."),
    stops=[
        (0, mcq("m9u10s2k01", "Before you go on: straight line?", [("No – a curve", True, ""), ("Yes", False, "")], "", "")),
        (4, num("m9u10s2k02", "2x + 3y = 12: y when x = 0?", 4, "", "")),
        (9, num("m9u10s2k03", "A ball falls d metres in t seconds, and d = 5t². How many metres does it fall in 1.5 seconds?", 11.25, "Square 1.5 first.", "1.5² = 2.25, and 5 × 2.25 = 11.25 metres.", errs=[(15, "1.5² means 1.5 × 1.5, not 1.5 × 2."), (56.25, "Square t, not 5t.")])),
        (14, mcq("m9u10s2k04", "Quick check: y = 3x − 1 is …", [("a straight line", True, ""), ("a curve", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u10s2r01", "y = 5 − x at x = −2?", 7, "", "", obj="O2"),
            num("m9u10s2r02", "x + 2y = 8: y-intercept?", 4, "", "", obj="O2"),
            num("m9u10s2r03", "x + 2y = 8: x-intercept?", 8, "", "", obj="O2"),
            num("m9u10s2r04", "y = x² at x = −4?", 16, "", "", obj="O2"),
            mcq("m9u10s2r05", "(2, 3) on y = 2x − 1?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
            mcq("m9u10s2r06", "Graph of y = x² − 4 is …", [("a curve", True, ""), ("a straight line", False, "")], "", "", obj="O2"),
            num("m9u10s2r07", "4x + 5y = 20: y-intercept?", 4, "", "", obj="O2"),
            num("m9u10s2r08", "y = 2x² at x = 3?", 18, "", "", obj="O2"),
        ],
        "prac": [
            num("m9u10s2p01", "3x − 2y = 12: y-intercept?", -6, "", "", obj="O2"),
            num("m9u10s2p02", "y = x² − 2x at x = −1?", 3, "", "", obj="O2"),
            mcq("m9u10s2p03", "Which point lies on 6x + y = 10?", [("(1, 4)", True, ""), ("(2, 1)", False, "")], "", "", obj="O2"),
            explain("m9u10s2p04", "Explain why two points are enough for a straight line but not for y = x².", [("line determined by 2 points", ["two points|2 points|straight"]), ("curve needs many", ["curve|many|more points|bends"])], 2, "Two points fix a straight line; a curve bends, so you need many points to see its shape.", "", obj="O2"),
            num("m9u10s2p05", "Lowest y-value of y = x² + 2?", 2, "", "", obj="O2"),
            num("m9u10s2p06", "y = 12/x at x = 3?", 4, "", "", obj="O2"),
            num("m9u10s2p07", "Where do y = x + 1 and x + y = 7 cross? x = ?", 3, "", "", obj="O2"),
            mcq("m9u10s2p08", "y = x² is symmetrical about …", [("the y-axis", True, ""), ("the x-axis", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m9u10s2a01", "* Advanced. Where does y = x² meet y = 9 (positive x)?", 3, "", "", diff="H", obj="O2"),
            num("m9u10s2a02", "* Advanced. Area of the triangle made by 2x + 3y = 12 and the axes?", 12, "½ × 6 × 4.", "", diff="VH", obj="O2"),
            explain("m9u10s2a03", "* Advanced. Why does the graph of y = 12/x never touch the axes?", [("x = 0 undefined", ["0|zero|undefined|divide"]), ("y never 0", ["never|y ?= ?0|always"])], 2, "x cannot be 0 (you can't divide by 0), and 12/x is never 0, so the curve never touches either axis.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m9u10s2m01", "y = x + 4 at x = 2?", 6, "", "", obj="O2"),
            num("m9u10s2m02", "x + y = 5: y-intercept?", 5, "", "", obj="O2"),
            num("m9u10s2m03", "y = x² at x = 5?", 25, "", "", obj="O2"),
            num("m9u10s2m04", "2x + y = 6: x-intercept?", 3, "", "", obj="O2"),
            mcq("m9u10s2m05", "y = 3 is …", [("a horizontal line", True, ""), ("a vertical line", False, "")], "", "", obj="O2"),
            num("m9u10s2m06", "y = x² − 1 at x = 0?", -1, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 10.3 Gradient and intercept
# =====================================================================================================
NOTES[(10, "10.3")] = L(
    H("Steep roads",
      "Road signs show steepness: a gradient of **1 in 10** means you rise 1 m for every 10 m along.",
      "How can you see the steepness of a line straight from its equation, like 3x + 2y = 8? Think about it before you read on."),
    R("y = mx + c",
      "In y = mx + c, m is the gradient and c the y-intercept.",
      qq=num("m9u10s3t01", "Gradient of y = 5x − 2?", 5, "", "5.")),
    I("Rearranging to y = mx + c",
      "To read the gradient of ax + by = c, make **y the subject**:",
      table=[["Step", "3x + 2y = 8"], ["subtract 3x", "2y = 8 − 3x"], ["divide by 2", "y = 4 − 1.5x"], ["read off", "gradient −1.5, y-intercept 4"]],
      then=["A negative gradient slopes **down** from left to right."]),
    I("Gradient from two points",
      "Gradient = **change in y ÷ change in x** = (y₂ − y₁)/(x₂ − x₁).",
      "Through (1, 3) and (5, 11): (11 − 3)/(5 − 1) = 8/4 = **2**. Then c: 3 = 2(1) + c → c = 1, so y = 2x + 1.",
      "**Parallel** lines have the **same gradient**: y = 2x + 1 and y = 2x − 7 are parallel.",
      fig=CO([-1, 6], [-2, 12], lines=[{"m": 2, "c": 1, "label": "y = 2x + 1"}], points=[{"x": 1, "y": 3, "l": "(1, 3)"}, {"x": 5, "y": 11, "l": "(5, 11)"}])),
    Y("Rearrange",
      num("m9u10s3t02", "Gradient of 4x + 2y = 10?", -2, "y = 5 − 2x.", "−2.")),
    M("How do I find the gradient and intercept?",
      "If needed, rearrange the equation to y = mx + c.",
      "Read m (gradient) and c (y-intercept).",
      "From two points: m = rise ÷ run, then substitute a point to find c.",
      "Parallel lines share m."),
    W("Fractions",
      "Gradient and intercept of x − 3y = 6.",
      [("−3y = 6 − x", ""), ("y = x/3 − 2", "")],
      "gradient ⅓, intercept −2"),
    W("Two points",
      "Line through (−2, 7) and (2, −1).",
      [("m = (−1 − 7)/(2 − (−2)) = −8/4 = −2", ""), ("7 = −2(−2) + c → c = 3", "")],
      "y = −2x + 3"),
    W("Parallel",
      "Line parallel to y = 4x − 1 through (0, 6).",
      [("m = 4, c = 6", "")],
      "y = 4x + 6"),
    W("Which are parallel?",
      "y = 3x + 2, 6x − 2y = 5, y = 2x + 3.",
      [("6x − 2y = 5 → y = 3x − 2.5", ""), ("gradients 3, 3, 2", "")],
      "the first two"),
    Y("Two points",
      num("m9u10s3t03", "Gradient through (0, 1) and (3, 10)?", 3, "", "3.")),
    ER("Read the coefficient without rearranging",
       "Gradient of 2x + 5y = 20.",
       ["gradient = 2"],
       0,
       "Make y the subject: y = 4 − 0.4x, so the gradient is −0.4.",
       [("5y = 20 − 2x → y = 4 − 0.4x", ""), ("gradient −0.4", "")],
       "Find the first wrong line.", id="m9u10s3t04"),
    X("Reading m from ax + by = c directly",
      "Rearrange to y = … first."),
    T("Real life",
      "Gradients show rates: cost per item, speed, road steepness, wheelchair-ramp slopes."),
    K("What to remember",
      "y = mx + c: m gradient, c intercept.",
      "Rearrange ax + by = c first.",
      "m = change in y ÷ change in x.",
      "Parallel ↔ equal gradients."),
    stops=[
        (0, mcq("m9u10s3k01", "Before you go on: to read the steepness you should …", [("rearrange to y = …", True, ""), ("look at the number in front of x", False, "")], "", "")),
        (4, num("m9u10s3k02", "Gradient of 3x + 2y = 8?", -1.5, "", "")),
        (9, num("m9u10s3k03", "Intercept of y = 2x + 1?", 1, "", "")),
        (14, mcq("m9u10s3k04", "Quick check: parallel to y = 5x?", [("y = 5x − 3", True, ""), ("y = −5x", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m9u10s3r01", "Gradient of y = −3x + 4?", -3, "", "", obj="O3"),
            num("m9u10s3r02", "Intercept of y = 7 − x?", 7, "", "", obj="O3"),
            num("m9u10s3r03", "Gradient of 2y = 6x + 4?", 3, "", "", obj="O3"),
            num("m9u10s3r04", "Gradient of x + y = 9?", -1, "", "", obj="O3"),
            num("m9u10s3r05", "Intercept of 3x + y = 12?", 12, "", "", obj="O3"),
            num("m9u10s3r06", "Gradient through (1, 1) and (3, 9)?", 4, "", "", obj="O3"),
            num("m9u10s3r07", "Gradient through (0, 5) and (5, 0)?", -1, "", "", obj="O3"),
            mcq("m9u10s3r08", "Parallel to y = −2x + 1?", [("4x + 2y = 3", True, "y = 1.5 − 2x."), ("y = 2x + 1", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m9u10s3p01", "Gradient of 6x − 3y = 9?", 2, "", "", obj="O3"),
            num("m9u10s3p02", "Intercept of 6x − 3y = 9?", -3, "", "", obj="O3"),
            ex("m9u10s3p03", "Line through (2, 5) and (6, 13). y = ?", "2x + 1", "", "", lhs="y", obj="O3"),
            explain("m9u10s3p04", "Explain how you know 2x + y = 4 and 4x + 2y = 1 are parallel.", [("both gradient −2", ["[-−]2"]), ("same gradient → parallel", ["same|equal"])], 2, "Rearranging: y = 4 − 2x and y = 0.5 − 2x – both have gradient −2, so they are parallel.", "", obj="O3"),
            ex("m9u10s3p05", "Parallel to y = 3x − 4, through (1, 8). y = ?", "3x + 5", "", "", lhs="y", obj="O3"),
            num("m9u10s3p06", "A ramp rises 0.5 m over 6 m. Gradient (3 d.p.)?", 0.083, "", "", tol=0.0005, obj="O3"),
            num("m9u10s3p07", "Gradient of x/2 + y/4 = 1?", -2, "y = 4 − 2x.", "", obj="O3"),
            ex("m9u10s3p08", "Line through (−1, 4) and (3, −4). y = ?", "-2x + 2", "", "", lhs="y", obj="O3"),
        ],
        "adv": [
            num("m9u10s3a01", "* Advanced. The line ax + 4y = 8 is parallel to y = 3x. a?", -12, "y = 2 − (a/4)x.", "", diff="VH", obj="O3"),
            num("m9u10s3a02", "* Advanced. A line with gradient 2 passes through (3, k) and (5, 9). k?", 5, "", "", diff="H", obj="O3"),
            explain("m9u10s3a03", "* Advanced. What does a gradient of 0 mean? Give an equation.", [("horizontal", ["horizontal|flat"]), ("y = number", ["y ?= ?[-−]?\\d"])], 2, "The line is horizontal, e.g. y = 4.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m9u10s3m01", "Gradient of y = 6x + 1?", 6, "", "", obj="O3"),
            num("m9u10s3m02", "Intercept of y = 6x + 1?", 1, "", "", obj="O3"),
            num("m9u10s3m03", "Gradient of y = 2 − 4x?", -4, "", "", obj="O3"),
            num("m9u10s3m04", "Gradient of 2y = 8x?", 4, "", "", obj="O3"),
            num("m9u10s3m05", "Gradient through (0, 0) and (2, 6)?", 3, "", "", obj="O3"),
            mcq("m9u10s3m06", "Parallel lines have …", [("the same gradient", True, ""), ("the same intercept", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 10.4 Interpreting graphs
# =====================================================================================================
NOTES[(10, "10.4")] = L(
    H("Cycle ride",
      "Amara's fitness watch draws a distance–time graph of her cycle ride: a steep straight section, a flat section, then a less steep section back home.",
      "What do the flat part and the steepness tell you? Think about it before you read on."),
    R("Speed",
      "Speed = distance ÷ time.",
      qq=num("m9u10s4t01", "240 m in 100 s. Speed (m/s)?", 2.4, "", "2.4.")),
    I("Distance–time graphs",
      "On a distance–time graph, the **gradient is the speed**. Steeper = faster; **flat = stopped**; sloping down = coming back.",
      fig=LG({"min": 0, "max": 60, "step": 10, "label": "Time (minutes)"}, {"min": 0, "max": 12, "step": 2, "label": "Distance from home (km)"}, [{"pts": [[0, 0], [20, 10], [30, 10], [60, 0]]}]),
      then=["Out: 10 km in 20 min = **30 km/h**. Stop: 10 minutes. Back: 10 km in 30 min = **20 km/h**."]),
    I("Equations from graphs and other rates",
      "A straight line through the origin can be written as an equation: a runner covering 240 m in 100 s has d = 2.4t. In 15 minutes (900 s) she would run 2.4 × 900 = 2160 m (if she kept the same speed).",
      "Other graphs work the same way: the gradient of a cost–quantity graph is the price per item; of a volume–time graph it is the filling rate."),
    Y("Gradient",
      mcq("m9u10s4t02", "A horizontal section of a distance–time graph means …", [("stationary", True, ""), ("constant fast speed", False, "")], "", "")),
    M("How do I interpret a real-life graph?",
      "Read the axes: what is plotted, and in what units?",
      "Describe each section: increasing, flat, decreasing; steep or gentle.",
      "Find rates with gradient = change in y ÷ change in x.",
      "Use the equation of a straight line to predict, with care."),
    W("Speed in km/h",
      "Out section: 10 km in 20 min. Speed in km/h?",
      [("20 min = 1/3 h", ""), ("10 ÷ 1/3 = 30", "")],
      "30 km/h"),
    W("Fastest section",
      "Sections: 4 km in 10 min, 6 km in 20 min, 3 km in 5 min. Fastest?",
      [("0.4, 0.3, 0.6 km/min", "")],
      "the third (3 km in 5 min)"),
    W("Cost graph",
      "A taxi graph passes through (0, 3) and (10, 23) (km, $). Equation?",
      [("gradient 20/10 = 2", "$2 per km"), ("C = 2d + 3", "")],
      "C = 2d + 3"),
    W("Filling a tank",
      "Volume rises from 50 L to 200 L in 5 minutes. Rate?",
      [("150 ÷ 5 = 30", "")],
      "30 L/min"),
    Y("Equation",
      num("m9u10s4t03", "d = 2.4t. Distance in 5 minutes (m)?", 720, "t = 300 s.", "720 m.")),
    ER("Read the height as the speed",
       "On a distance–time graph, Amara is 10 km from home at the flat part.",
       ["so she is going at 10 km/h"],
       0,
       "The height is distance; speed is the gradient. Flat means 0 km/h (stopped).",
       [("flat → speed 0", "")],
       "Find the first wrong line.", id="m9u10s4t04"),
    X("Height = speed",
      "Speed is the gradient on a distance–time graph."),
    T("Real life",
      "Fitness apps, delivery tracking and energy meters all show graphs where the gradient is a rate."),
    K("What to remember",
      "Gradient = rate (speed on distance–time).",
      "Flat = no change; steeper = faster.",
      "Check units (min vs h).",
      "Straight lines give equations for predictions."),
    stops=[
        (0, mcq("m9u10s4k01", "Before you go on: flat means …", [("stopped", True, ""), ("fastest", False, "")], "", "")),
        (4, num("m9u10s4k02", "The graph shows Amara's bike ride. What is her speed on the way back, in km/h?", 20, "How far does she ride on the way back? How long does it take?", "10 km in 30 minutes, which is half an hour: 10 ÷ 0.5 = 20 km/h.", errs=[(30, "That is her speed on the way out."), (10, "10 km is the distance. She needs only half an hour for it.")], fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 60, 'step': 10, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 12, 'step': 2, 'label': 'Distance from home (km)'}, 'series': [{'pts': [[0, 0], [20, 10], [30, 10], [60, 0]]}]})),
        (9, num("m9u10s4k03", "A runner covers d metres in t seconds, and d = 2.4t. How many metres is that in 900 seconds?", 2160, "Put 900 in the place of t.", "2.4 × 900 = 2160 metres.", errs=[(375, "That is 900 ÷ 2.4. Multiply by 2.4.")])),
        (14, num("m9u10s4k04", "Quick check: a tank fills from 30 litres to 90 litres in 4 minutes. What is the rate, in litres per minute?", 15, "How many litres are added in the 4 minutes?", "90 − 30 = 60 litres in 4 minutes, and 60 ÷ 4 = 15 litres per minute.", errs=[(22.5, "That is 90 ÷ 4. There are 30 litres in the tank at the start.")])),
    ],
    practice={
        "req": [
            num("m9u10s4r01", "15 km in 30 min. Speed (km/h)?", 30, "", "", obj="O4"),
            num("m9u10s4r02", "300 m in 60 s. Speed (m/s)?", 5, "", "", obj="O4"),
            mcq("m9u10s4r03", "Steeper line on a distance–time graph means …", [("faster", True, ""), ("slower", False, "")], "", "", obj="O4"),
            num("m9u10s4r04", "Flat from 10:00 to 10:25. Minutes stopped?", 25, "", "", obj="O4"),
            num("m9u10s4r05", "Cost line through (0, 0) and (5, 12). Price per item ($)?", 2.4, "", "", obj="O4"),
            num("m9u10s4r06", "d = 3t (m, s). d at t = 20?", 60, "", "", obj="O4"),
            mcq("m9u10s4r07", "Line sloping down on distance-from-home graph means …", [("returning home", True, ""), ("going faster away", False, "")], "", "", obj="O4"),
            num("m9u10s4r08", "Tank fills 12 L/min. Time for 84 L (min)?", 7, "", "", obj="O4"),
        ],
        "prac": [
            num("m9u10s4p01", "8 km in 12 min. Speed (km/h)?", 40, "", "", obj="O4"),
            num("m9u10s4p02", "A line through (0, 5) and (4, 25) for cost ($) of hours. Hourly rate ($)?", 5, "", "", obj="O4"),
            ex("m9u10s4p03", "Same line: C = ?", "5h + 5", "", "", v="h", lhs="c", obj="O4"),
            explain("m9u10s4p04", "Two runners' lines on one distance–time graph cross. What does the crossing point mean?", [("same place same time", ["same place|same distance|meet|overtake|level"])], 1, "They are at the same distance at the same time – one is overtaking the other (or they meet).", "", obj="O4"),
            num("m9u10s4p05", "Total distance cycled (out and back, 10 km each way)?", 20, "", "", obj="O4"),
            num("m9u10s4p06", "Average speed for Amara's whole 60-minute trip (km/h)?", 20, "20 km in 1 h.", "", obj="O4"),
            mcq("m9u10s4p07", "A curved distance–time graph getting steeper means …", [("speeding up", True, ""), ("slowing down", False, "")], "", "", obj="O4"),
            num("m9u10s4p08", "A bath empties from 150 L at 25 L/min. Time to empty (min)?", 6, "", "", obj="O4"),
        ],
        "adv": [
            num("m9u10s4a01", "* Advanced. A car at 72 km/h. Speed in m/s?", 20, "72 000 m per 3600 s.", "", diff="H", obj="O4"),
            explain("m9u10s4a02", "* Advanced. Why might using d = 2.4t for 2 hours give an unrealistic answer?", [("can't keep same speed", ["tired|same speed|constant|not realistic|slow"])], 1, "A runner can't keep the same speed for hours – the model only works over short times.", "", diff="H", obj="O4"),
            num("m9u10s4a03", "* Advanced. A phone charges from 20% to 80% in 45 min at a steady rate. Minutes from 80% to 100%?", 15, "60% in 45 min → 20% in 15.", "", diff="VH", obj="O4"),
        ],
        "more": [
            num("m9u10s4m01", "6 km in 1 h. Speed?", 6, "", "", obj="O4"),
            num("m9u10s4m02", "100 m in 20 s. Speed?", 5, "", "", obj="O4"),
            mcq("m9u10s4m03", "Flat line =", [("no movement", True, ""), ("fastest", False, "")], "", "", obj="O4"),
            num("m9u10s4m04", "Gradient of a line through (0, 0) and (2, 8)?", 4, "", "", obj="O4"),
            num("m9u10s4m05", "Rate 10 L/min for 3 min. Volume?", 30, "", "", obj="O4"),
            num("m9u10s4m06", "d = 5t at t = 4?", 20, "", "", obj="O4"),
        ],
    },
)

# ---- question pictures (Dec 2026): bars and rectangles for the given value in a two-variable equation, function machines for
# y = … at a given x, the two given points on a grid (no line through them, so nothing can be read off), and double number
# lines for speeds and rates ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
from maths_notes_v4.s8_u02 import MACH
from maths_notes_v4.s9_u09 import OPS


def PTS(*pts):
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    return {"kind": "coord", "x": [min(-1, min(xs) - 1), max(xs) + 2], "y": [min(-1, min(ys) - 1), max(ys) + 2], "points": [{"x": a, "y": b, "l": f"({a}, {b})".replace("-", "−")} for a, b in pts]}


def DNL(top, bot, names, mx=None):
    return {"kind": "dnl", "max": mx or max(v for v, _ in top) * 1.1, "top": top, "bot": bot, "names": names}


num = lambda t: float(t.replace("−", "-"))


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^x \+ y = (\d+), x = (\d+)\. y\?$", p)
    if m: return {"kind": "bars", "rows": [{"label": "", "segs": [{"t": f"x = {m[2]}", "w": int(m[2])}, {"t": "y = ?", "w": int(m[1]) - int(m[2]), "c": 1}], "total": m[1]}]}
    m = _re.match(r"^xy = (\d+)(?:, x = |: the value of y when x = )([\d.]+)\.? ?y?\?$", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": [f"x = {m[2]}", "y = ?", "", ""], "right": [0, 1, 2, 3], "note": f"area xy = {m[1]}"}
    m = _re.match(r"^(\d)([a-z]) \+ (\d)([a-z]) = (\d+), \2 = (\d+)\. \4\?$", p) or _re.match(r"^(\d)([a-z]) \+ (\d)([a-z]) = (\d+), (\d+)\. ", p)
    m2 = _re.match(r"^(\d)([a-z]) \+ (\d)([a-z]) = (\d+), ([a-z]) = (\d+)\. ([a-z])\?$", p)
    if m2:
        k1, v1, k2, v2, tot, gv, g = int(m2[1]), m2[2], int(m2[3]), m2[4], m2[5], m2[6], m2[7]
        known, kk, other, ko = (v1, k1, v2, k2) if gv == v1 else (v2, k2, v1, k1)
        return {"kind": "bars", "rows": [{"label": f"{kk}{known} + {ko}{other}", "segs": [{"t": g, "w": 1}] * kk + [{"t": other, "w": 1, "c": 1}] * ko, "total": tot}], "note": f"{known} = {g}"}
    m = _re.match(r"^y = (.+) at x = (−?[\d.]+)\?$", p)
    if m:
        e = m[1].replace(" ", ""); ops = OPS(e) or {"5−x": ["× −1", "+ 5"], "x²−2x": None, "12/x": ["12 ÷ x"]}.get(e)
        mm = _re.fullmatch(r"x\+(\d+)", e)
        if mm: ops = [f"+ {mm[1]}"]
        if ops: return MACH(m[2], ops, "y")
    m = _re.match(r"^(?:Is )?\((−?\d+), (−?\d+)\) (?:a solution of|on|solves) ", p)
    if m: return PTS((int(num(m[1])), int(num(m[2]))))
    m = _re.match(r"^Gradient through \((−?\d+), (−?\d+)\) and \((−?\d+), (−?\d+)\)\?$", p) or _re.match(r"^Line through \((−?\d+), (−?\d+)\) and \((−?\d+), (−?\d+)\)\. y = \?$", p)
    if m: return PTS((int(num(m[1])), int(num(m[2]))), (int(num(m[3])), int(num(m[4]))))
    m = _re.match(r"^(\d+(?:\.\d+)?) (km|m) in (\d+) (min|s|h)\. Speed", p)
    if m:
        d, u, t, tu = float(m[1]), m[2], float(m[3]), m[4]
        one = {"min": 60, "s": 1, "h": 1}[tu]; T = one if tu == "min" else 1
        if tu == "min": return DNL([[0, "0"], [t, f"{m[1]} {u}"], [60, "?"]], [[0, "0"], [t, f"{m[3]} min"], [60, "60 min"]], ["distance", "time"], 66)
        return DNL([[0, "0"], [1, "?"], [t, f"{m[1]} {u}"]], [[0, "0"], [1, f"1 {tu}"], [t, f"{m[3]} {tu}"]], ["distance", "time"])
    m = _re.match(r"^Tank fills (\d+) L/min\. Time for (\d+) L", p)
    if m: return DNL([[0, "0"], [1, f"{m[1]} L"], [int(m[2]) / int(m[1]), f"{m[2]} L"]], [[0, "0"], [1, "1 min"], [int(m[2]) / int(m[1]), "?"]], ["water", "time"])
    m = _re.match(r"^d = (\d+)t(?: \(m, s\))?\.? (?:d )?at t = (\d+)\?$", p)
    if m: return MACH(m[2], [f"× {m[1]}"], "d")
    m = _re.match(r"^(?:Gradient|Intercept) of ([^=]+) = ([^?]+)\?$", p) or _re.match(r"^([^=:]+) = ([^:]+): [xy]-intercept\?$", p)
    if m and m[1].strip() != "y":
        from maths_notes_v4.s9_u04 import SIDES
        return SIDES(("left side", m[1].strip(), None), ("right side", m[2].strip(), None))
    return None


AMARA = {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "time (minutes)"}, "y": {"min": 0, "max": 12, "step": 2, "label": "distance from home (km)"},
         "series": [{"pts": [[0, 0], [20, 10], [30, 10], [60, 0]]}]}
add_figs(NOTES, {
    "m9u10s4p05": AMARA, "m9u10s4p06": AMARA, "m9u10s4r03": AMARA, "m9u10s4r07": AMARA, "m9u10s4m03": AMARA,
    "m9u10s1p02": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["6 cm", "?", "", ""], "right": [0, 1, 2, 3], "note": "area 48 cm²"},
    "m9u10s1p03": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 3], [0, 3]], "s": ["l", "w", "", ""], "right": [0, 1, 2, 3], "note": "perimeter 40"},
    "m9u10s1p06": {"kind": "bars", "rows": [{"label": "spend $18", "segs": [{"t": "$3", "w": 1}] * 4 + [{"t": "apples at $1.50", "w": 3, "c": 1}], "total": "$18"}]},
    "m9u10s1p05": PTS((1, 12), (2, 6), (3, 4)), "m9u10s3p06": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 1.5]], "s": ["6 m", "0.5 m", ""], "right": [1]},
    "m9u10s3a02": PTS((5, 9)), "m9u10s3p05": PTS((1, 8)), "m9u10s4r05": PTS((0, 0), (5, 12)), "m9u10s4p02": PTS((0, 5), (4, 25)), "m9u10s4p03": PTS((0, 5), (4, 25)),
    "m9u10s4p08": DNL([[0, "0"], [1, "25 L"], [6, "150 L"]], [[0, "0"], [1, "1 min"], [6, "?"]], ["water let out", "time"]),
    "m9u10s4m05": DNL([[0, "0"], [1, "10 L"], [3, "?"]], [[0, "0"], [1, "1 min"], [3, "3 min"]], ["volume", "time"]),
    "m9u10s4a01": DNL([[0, "0"], [1, "72 km"]], [[0, "0"], [1, "1 hour"]], ["distance", "time"]),
    "m9u10s4a03": DNL([[0, "20%"], [45, "80%"], [60, "100%"]], [[0, "0 min"], [45, "45 min"], [60, "?"]], ["charge", "time"], 66),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"gradient of the line ([^=]+) = ([^.]+?)\.$", p) or _re.search(r"line ([^=]+) = (\d+) crosses", p) or _re.search(r"Rearrange ([^=]+) = (\d+) into", p) or _re.search(r"where ([^=]+) = (\d+) crosses", p) or _re.search(r"made by the line ([^=]+) = (\d+) and", p)
    if m and m[1].strip() != "y":
        from maths_notes_v4.s9_u04 import SIDES
        return SIDES(("left side", m[1].strip(), None), ("right side", m[2].strip(), None))
    m = _re.search(r"line through \((−?\d+), (−?\d+)\) and \((−?\d+), (−?\d+)\)", p)
    if m: return PTS((int(num(m[1])), int(num(m[2]))), (int(num(m[3])), int(num(m[4]))))
    m = _re.search(r"point \((−?\d+), (−?\d+)\) (?:lies )?on the line", p) or _re.search(r"Is the point \((−?\d+), (−?\d+)\) on", p)
    if m: return PTS((int(num(m[1])), int(num(m[2]))))
    m = _re.search(r"using the points \((−?\d+), (−?\d+)\), \((−?\d+), (−?\d+)\) and \((−?\d+), (−?\d+)\)", p)
    if m: return PTS(*[(int(num(m[i])), int(num(m[i + 1]))) for i in (1, 3, 5)])
    m = _re.search(r"towns (\d+) km apart at (\d+) km/h and (\d+) km/h", p)
    if m: return {"kind": "bars", "rows": [{"label": "each hour", "segs": [{"t": f"{m[2]} km", "w": int(m[2]) / 20}, {"t": f"{m[3]} km", "w": int(m[3]) / 20, "c": 1}]}, {"label": "gap", "segs": [{"t": f"{m[1]} km", "w": int(m[1]) / 20}]}]}
    m = _re.search(r"travels (\d+) km in 1 hour then (\d+) km in the next (\d+) hours", p)
    if m: return {"kind": "bars", "rows": [{"label": "distance", "segs": [{"t": f"{m[1]} km", "w": 3}, {"t": f"{m[2]} km", "w": 2, "c": 1}]}, {"label": "time", "segs": [{"t": "1 h", "w": 1.5}, {"t": f"{m[3]} h", "w": 3, "c": 1}]}]}
    m = _re.search(r"A taxi charges \$(\d+) plus \$(\d+) per km", p)
    if m: return {"kind": "bars", "rows": [{"label": "cost", "segs": [{"t": f"${m[1]}", "w": 1.5, "c": 1}, {"t": f"${m[2]} for each km", "w": 5}]}]}
    if "distance–time graph has a horizontal section" in p: return AMARA
    return _pic(q)


test_pic = _tpic
