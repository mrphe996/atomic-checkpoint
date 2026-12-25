# -*- coding: utf-8 -*-
"""Stage 8 · Unit 11 Graphs – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex, machine

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)


def ex(id, prompt, ans, hint, reason, **kw):
    return expr(id, prompt, ans, hint, reason, vars="x", lhs="y", **kw)


# =====================================================================================================
# 11.1 Functions
# =====================================================================================================
NOTES[(11, "11.1")] = L(
    H("Hiring a hall",
      "A community hall charges a **$15 booking fee** plus **$40 per hour**.",
      "What does a 3-hour party cost? Write a rule for h hours. If someone paid $255, how long did they hire it? Try it before you read on."),
    R("Substituting",
      "y = 4x − 1, x = 3 → y = 11.",
      qq=num("m8u11s1t01", "y = 40x + 15. Find y when x = 3.", 135, "", "135.")),
    I("Functions",
      "A **function** is a rule where every input gives **exactly one** output. The hall: **C = 40h + 15** (input h hours, output C dollars).",
      fig=machine("× 40", "+ 15", inp="h", out="C"),
      then=["3 hours: C = 40 × 3 + 15 = **$135**."]),
    I("Finding inputs",
      "To find the input from an output, solve the equation (or use the inverse): 40h + 15 = 255 → 40h = 240 → **h = 6 hours**.",
      "Functions can be written in words, as a machine, a table, a graph or an equation – all describe the same rule."),
    Y("Input",
      num("m8u11s1t02", "C = 40h + 15. C = 175. Find h.", 4, "", "4.", errs=[(4.75, "Subtract 15 first.")])),
    M("How do I use a function?",
      "Identify the fixed part and the rate (per unit).",
      "Write the equation: output = rate × input + fixed part.",
      "Substitute to find outputs; solve to find inputs.",
      "Check your answer makes sense in context."),
    W("Writing a function",
      "A plumber charges a $30 call-out fee and $25 per hour. Write C in terms of h.",
      [("rate × hours = 25h", ""), ("add fixed fee", "")],
      "C = 25h + 30"),
    W("A table of values",
      "Complete a table for y = 3x − 2, x = −1 to 3.",
      [("x = −1: −5; 0: −2; 1: 1; 2: 4; 3: 7", "")],
      "−5, −2, 1, 4, 7"),
    W("Finding the function",
      "x: 0, 1, 2, 3; y: 5, 8, 11, 14.",
      [("y goes up 3 → 3x", ""), ("x = 0: y = 5", ""), ("y = 3x + 5", "")],
      "y = 3x + 5"),
    W("Is it a function?",
      "A rule gives 'x → a number whose square is x'. Is it a function?",
      [("x = 9 → 3 or −3", "two outputs"), ("not a function", "")],
      "No"),
    Y("Write it",
      ex("m8u11s1t03", "x: 0, 1, 2, 3; y: −1, 3, 7, 11. y = …", "4x-1", "", "y = 4x − 1.")),
    ER("Wrong order when solving",
       "C = 25h + 30 and C = 130. Find h.",
       ["130 ÷ 25 = 5.2", "5.2 − 30 = −24.8"],
       0,
       "Undo + 30 first, then ÷ 25: 100 ÷ 25 = 4 hours.",
       [("130 − 30 = 100", ""), ("100 ÷ 25 = 4", "")],
       "Find the first wrong line.", id="m8u11s1t04"),
    X("Undoing in the wrong order",
      "Reverse order: last operation first."),
    T("Real life",
      "Phone bills, taxis, gym memberships: a fixed fee plus a rate is a linear function."),
    K("What to remember",
      "A function gives exactly one output for each input.",
      "Output = rate × input + fixed amount.",
      "Substitute for outputs; solve for inputs.",
      "The same rule can be words, machine, table, graph or equation."),
    stops=[
        (0, num("m8u11s1k01", "A hall costs a booking fee of $15 plus $40 for each hour. How many dollars does a 3-hour party cost?", 135, "Find the cost of the 3 hours. How often do you pay the fee?", "3 × 40 + 15 = 135: $135.", errs=[(165, "You pay the booking fee only once."), (120, "Add the booking fee, too.")])),
        (4, num("m8u11s1k02", "C = 40h + 15. Cost for 5 hours?", 215, "", "215.")),
        (9, ex("m8u11s1k03", "$10 fee plus $3 per km. y = … (x km)", "3x+10", "", "y = 3x + 10.")),
        (14, mcq("m8u11s1k04", "Quick check: x → x² is a function?", [("Yes – one output each", True, ""), ("No", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u11s1r01", "y = 5x + 2, x = 4. y?", 22, "", "22.", obj="O1"),
            num("m8u11s1r02", "y = 5x + 2, y = 37. x?", 7, "", "7.", obj="O1"),
            ex("m8u11s1r03", "$8 per hour plus $12. y = … (x hours)", "8x+12", "", "y = 8x + 12.", obj="O1"),
            num("m8u11s1r04", "y = 2x − 7, x = −3. y?", -13, "", "−13.", obj="O1"),
            ex("m8u11s1r05", "x: 1, 2, 3; y: 4, 6, 8. y = …", "2x+2", "", "y = 2x + 2.", obj="O1"),
            num("m8u11s1r06", "C = 0.5m + 20. C = 45. m?", 50, "", "50.", obj="O1"),
            mcq("m8u11s1r07", "Which is NOT a function?", [("x → ±√x", True, ""), ("x → 2x", False, "")], "", "", obj="O1"),
            num("m8u11s1r08", "y = 6 − x, x = 10. y?", -4, "", "−4.", obj="O1"),
        ],
        "prac": [
            num("m8u11s1p01", "Taxi: $4 plus $1.80 per km. Cost of 15 km ($)?", 31, "", "31.", obj="O1"),
            num("m8u11s1p02", "Taxi: $4 plus $1.80 per km. Paid $22. km?", 10, "", "10.", obj="O1"),
            ex("m8u11s1p03", "x: −1, 0, 1, 2; y: 7, 4, 1, −2. y = …", "4-3x", "", "y = 4 − 3x.", obj="O1"),
            explain("m8u11s1p04", "In C = 40h + 15, what do 40 and 15 mean?", [("40 per hour", ["per hour|hourly|each hour"]), ("15 booking fee / fixed", ["fee|fixed|booking|start"])], 2, "40 is the charge per hour; 15 is the fixed booking fee.", "", obj="O1"),
            num("m8u11s1p05", "Two gyms: A = 20 + 5v, B = 8v. For how many visits are they equal?", 6.666666666666667, "", "20/3 ≈ 6.67 (so B is cheaper up to 6 visits).", tol=0.01, obj="O1"),
            num("m8u11s1p06", "y = x² + 1. y when x = −4?", 17, "", "17.", obj="O1"),
            ex("m8u11s1p07", "Water: a tank has 50 litres and loses 2 litres a minute. y = … (x minutes)", "50-2x", "", "y = 50 − 2x.", obj="O1"),
            num("m8u11s1p08", "y = 50 − 2x. When is the tank empty (x)?", 25, "", "25.", obj="O1"),
        ],
        "adv": [
            ex("m8u11s1a01", "* Advanced. A function passes through (2, 9) and (5, 18). y = …", "3x+3", "Rate = 9 ÷ 3.", "y = 3x + 3.", diff="VH", obj="O1"),
            num("m8u11s1a02", "* Advanced. Phone A: $15 + $0.1 per min. B: $0.25 per min. Minutes when equal?", 100, "", "100.", diff="H", obj="O1"),
            explain("m8u11s1a03", "* Advanced. Explain why a vertical line on a graph is not a function of x.", [("one x many y", ["many|more than one|several|lots"])], 1, "One x-value gives many y-values, so it isn't a function.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m8u11s1m01", "y = 3x + 1, x = 5?", 16, "", "16.", obj="O1"),
            num("m8u11s1m02", "y = 3x + 1, y = 31. x?", 10, "", "10.", obj="O1"),
            ex("m8u11s1m03", "x: 0, 1, 2; y: 2, 7, 12. y = …", "5x+2", "", "y = 5x + 2.", obj="O1"),
            num("m8u11s1m04", "y = 10 − 2x, x = 3?", 4, "", "4.", obj="O1"),
            ex("m8u11s1m05", "$5 plus $2 per item. y = …", "2x+5", "", "y = 2x + 5.", obj="O1"),
            num("m8u11s1m06", "y = 0.5x − 1, x = 8?", 3, "", "3.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 11.2 Plotting graphs
# =====================================================================================================
NOTES[(11, "11.2")] = L(
    H("Comparing two plans",
      "Plan A: y = 2x + 1. Plan B: y = 6 − x (x months, y in tens of dollars).",
      "Plot both. Where do they cross, and what does the crossing point mean? Try it before you read on."),
    R("Tables of values",
      "y = 2x + 1: x = 0, 1, 2 → y = 1, 3, 5.",
      qq=num("m8u11s2t01", "y = 6 − x. y when x = −2?", 8, "", "8.")),
    I("Plotting a linear graph",
      "Make a table, plot the points, join with a ruler and extend across the grid. Label the line.",
      table=[["x", "−1", "0", "1", "2", "3"], ["y = 2x + 1", "−1", "1", "3", "5", "7"], ["y = 6 − x", "7", "6", "5", "4", "3"]],
      fig=CO([-2, 5], [-2, 8], lines=[{"m": 2, "c": 1, "label": "y = 2x + 1"}, {"m": -1, "c": 6, "label": "y = 6 − x"}]),
      then=["The lines cross at **(5/3, 13/3)** ≈ (1.7, 4.3): the plans cost the same after about 1.7 months."]),
    I("Lines parallel to the axes",
      "x = a is a vertical line; y = b is horizontal. y = x goes through the origin at 45°; y = −x slopes down.",
      fig=CO([-4, 4], [-4, 4], lines=[{"x": -2, "label": "x = −2"}, {"y": 3, "label": "y = 3"}, {"m": 1, "c": 0, "label": "y = x"}])),
    Y("Point on a line",
      mcq("m8u11s2t02", "Which point is on y = 3x − 4?", [("(2, 2)", True, ""), ("(1, 1)", False, ""), ("(0, 4)", False, "")], "", "")),
    M("How do I plot a straight-line graph?",
      "Choose at least 3 x-values (include negatives if the axes allow).",
      "Work out y for each; check the pattern is steady.",
      "Plot carefully; join with a ruler, extend and label.",
      "Read intersections where two lines cross."),
    W("Negative values",
      "Plot y = −2x + 3 for x = −1 to 3.",
      [("y: 5, 3, 1, −1, −3", ""), ("plot and join", "slopes down")],
      "a line through (0, 3) sloping down",
      fig=CO([-2, 4], [-4, 6], lines=[{"m": -2, "c": 3, "label": "y = −2x + 3"}])),
    W("Rearranging first",
      "Plot x + y = 5.",
      [("y = 5 − x", "make y the subject"), ("x = 0, 5; y = 5, 0", ""), ("join (0, 5) and (5, 0)", "")],
      "a line through (0, 5) and (5, 0)"),
    W("Crossing point",
      "Where do y = x + 1 and y = 3 cross?",
      [("y = 3 → x + 1 = 3", ""), ("x = 2", "")],
      "(2, 3)"),
    W("Fractional coefficient",
      "Plot y = ½x − 1 using x = −2, 0, 2, 4.",
      [("y: −2, −1, 0, 1", "even x-values avoid fractions")],
      "line through (0, −1)"),
    Y("Crossing",
      mcq("m8u11s2t03", "Where do y = 2x and y = 6 cross?", [("(3, 6)", True, ""), ("(6, 3)", False, ""), ("(12, 6)", False, "")], "", "")),
    ER("A point off the line",
       "Table for y = 4 − 2x: x = −1, 0, 1, 2.",
       ["y = 2, 4, 2, 0"],
       0,
       "x = −1: 4 − 2(−1) = 6, not 2. Subtracting a negative adds.",
       [("y = 6, 4, 2, 0", "")],
       "Find the first wrong line.", id="m8u11s2t04"),
    X("Negatives in tables",
      "Use brackets: −2 × (−1) = +2."),
    T("Three points",
      "Plot three points – if they are not in line, check your table."),
    K("What to remember",
      "Table → plot → ruler → extend → label.",
      "Rearrange to y = … first.",
      "x = a vertical, y = b horizontal.",
      "Intersections solve 'when are they equal?'"),
    stops=[
        (0, mcq("m8u11s2k01", "Before you go on: the crossing point of two cost lines means …", [("the plans cost the same there", True, ""), ("both are free", False, "")], "", "")),
        (4, num("m8u11s2k02", "y = 2x + 1. y when x = −1?", -1, "", "−1.")),
        (9, mcq("m8u11s2k03", "y = −3 is …", [("horizontal", True, ""), ("vertical", False, "")], "", "")),
        (14, mcq("m8u11s2k04", "Quick check: where do y = x and y = 4 cross?", [("(4, 4)", True, ""), ("(0, 4)", False, "")], "", "")),
    ],
    practice={
        "req": [
            table("m8u11s2r01", "Complete for y = 3x − 1.", ["x", "y"], [["−1", [-4]], ["0", [-1]], ["1", [2]], ["2", [5]]], "", "", obj="O2"),
            table("m8u11s2r02", "Complete for y = 5 − 2x.", ["x", "y"], [["−1", [7]], ["0", [5]], ["1", [3]], ["3", [-1]]], "", "", obj="O2"),
            mcq("m8u11s2r03", "Is (−2, −3) on y = x − 1?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
            mcq("m8u11s2r04", "x = 4 is …", [("vertical", True, ""), ("horizontal", False, "")], "", "", obj="O2"),
            mcq("m8u11s2r05", "Where do x = 1 and y = −2 cross?", [("(1, −2)", True, ""), ("(−2, 1)", False, "")], "", "", obj="O2"),
            num("m8u11s2r06", "y = ½x + 3. y when x = 6?", 6, "", "6.", obj="O2"),
            mcq("m8u11s2r07", "x + y = 8 crosses the x-axis at …", [("(8, 0)", True, ""), ("(0, 8)", False, "That's the y-axis.")], "", "", obj="O2"),
            num("m8u11s2r08", "y = 4 − x. x when y = −1?", 5, "", "5.", obj="O2"),
        ],
        "prac": [
            mcq("m8u11s2p01", "Where do y = x + 2 and y = 2x − 1 cross?", [("(3, 5)", True, ""), ("(1, 3)", False, "")], "", "", obj="O2"),
            mcq("m8u11s2p02", "Where do y = 2x + 3 and y = −x cross?", [("(−1, 1)", True, ""), ("(1, −1)", False, "")], "", "", obj="O2"),
            num("m8u11s2p03", "2x + y = 10 crosses the y-axis at y = ?", 10, "", "10.", obj="O2"),
            num("m8u11s2p04", "2x + y = 10 crosses the x-axis at x = ?", 5, "", "5.", obj="O2"),
            explain("m8u11s2p05", "Why use even x-values to plot y = ½x + 1?", [("avoid fractions / whole numbers", ["fraction|whole|half|easier"])], 1, "Halving an even number gives a whole number, so the points are easier to plot.", "", obj="O2"),
            mcq("m8u11s2p06", "Which line passes through the origin?", [("y = −4x", True, ""), ("y = x + 1", False, "")], "", "", obj="O2"),
            num("m8u11s2p07", "Area of the triangle made by x + y = 6 and the axes?", 18, "", "18.", obj="O2"),
            mcq("m8u11s2p08", "y = 3 and x = −2 and the axes make a rectangle of area …", [("6", True, ""), ("5", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u11s2a01", "* Advanced. y = 3x − 5 and y = x + 4 cross at x = ?", 4.5, "", "4.5.", diff="H", obj="O2"),
            num("m8u11s2a02", "* Advanced. Area of the triangle formed by y = x, y = −x + 6 and the x-axis?", 9, "Corners (0,0), (6,0), (3,3).", "9.", diff="VH", obj="O2"),
            mcq("m8u11s2a03", "* Advanced. How many points do y = 2x + 1 and y = 2x − 3 share?", [("none – parallel", True, ""), ("one", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m8u11s2m01", "y = x + 5, x = −5?", 0, "", "0.", obj="O2"),
            num("m8u11s2m02", "y = 2x − 3, x = 0?", -3, "", "−3.", obj="O2"),
            mcq("m8u11s2m03", "y = 0 is …", [("the x-axis", True, ""), ("the y-axis", False, "")], "", "", obj="O2"),
            mcq("m8u11s2m04", "(3, 7) on y = 2x + 1?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
            mcq("m8u11s2m05", "x + y = 4 through …", [("(1, 3)", True, ""), ("(1, 4)", False, "")], "", "", obj="O2"),
            num("m8u11s2m06", "y = −x + 1, x = −4?", 5, "", "5.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 11.3 Gradient and intercept
# =====================================================================================================
NOTES[(11, "11.3")] = L(
    H("Steep roads",
      "A road sign says **'gradient 1 : 8'** – the road rises 1 m for every 8 m across.",
      "Which is steeper: y = 2x + 1 or y = 3x − 4? What do the numbers 2 and 3 tell you? Try it before you read on."),
    R("Plotting",
      "y = 2x + 1 passes through (0, 1) and (1, 3).",
      qq=num("m8u11s3t01", "y = 3x − 4 at x = 0: y = ?", -4, "", "−4.")),
    I("y = mx + c",
      "In **y = mx + c**: **m** is the **gradient** (steepness: how much y goes up when x goes up by 1); **c** is the **y-intercept** (where the line crosses the y-axis).",
      table=[["Equation", "Gradient m", "Intercept c"], ["y = 2x + 1", "2", "1"], ["y = 3x − 4", "3", "−4"], ["y = −x + 5", "−1", "5"], ["y = ½x", "½", "0"]],
      then=["y = 3x − 4 is steeper (3 > 2). Positive m slopes up; negative m slopes down; parallel lines have the same m."]),
    I("Finding a gradient from a graph",
      "Pick two points on the line. **Gradient = change in y ÷ change in x** ('rise over run').",
      fig=CO([-1, 5], [-1, 9], lines=[{"m": 2, "c": 1}], points=[{"x": 1, "y": 3, "l": "A"}, {"x": 4, "y": 9, "l": "B"}]),
      then=["A(1, 3) to B(4, 9): rise 6, run 3 → gradient 6 ÷ 3 = **2**. Intercept 1 → y = 2x + 1."]),
    Y("Read m and c",
      mcq("m8u11s3t02", "y = −4x + 7. Gradient and intercept?", [("m = −4, c = 7", True, ""), ("m = 7, c = −4", False, "")], "", "")),
    M("How do I find the equation of a line?",
      "Read the y-intercept c where the line crosses the y-axis.",
      "Choose two clear points; gradient m = rise ÷ run (negative if it slopes down).",
      "Write y = mx + c.",
      "Check with another point."),
    W("From two points",
      "A line goes through (0, −3) and (2, 5). Equation?",
      [("c = −3", "it crosses at (0, −3)"), ("m = (5 − (−3)) ÷ (2 − 0) = 8 ÷ 2 = 4", ""), ("y = 4x − 3", "")],
      "y = 4x − 3"),
    W("Negative gradient",
      "A line goes through (0, 6) and (3, 0).",
      [("c = 6", ""), ("m = (0 − 6) ÷ 3 = −2", ""), ("y = −2x + 6", "")],
      "y = −2x + 6"),
    W("Parallel line",
      "Write the equation of a line parallel to y = 5x − 1 through (0, 4).",
      [("same gradient 5", ""), ("c = 4", "")],
      "y = 5x + 4"),
    W("Rearranging",
      "Find m and c for 2y = 6x + 8.",
      [("÷ 2: y = 3x + 4", ""), ("m = 3, c = 4", "")],
      "m = 3, c = 4"),
    Y("Gradient",
      num("m8u11s3t03", "Gradient of the line through (1, 2) and (5, 14)?", 3, "12 ÷ 4.", "3.")),
    ER("Run over rise",
       "Gradient through (2, 1) and (6, 3)?",
       ["change in x = 4, change in y = 2", "gradient = 4 ÷ 2 = 2"],
       1,
       "Gradient = change in y ÷ change in x = 2 ÷ 4 = ½.",
       [("gradient = 2 ÷ 4 = 0.5", "")],
       "Find the first wrong line.", id="m8u11s3t04"),
    X("Rise over run, not run over rise",
      "Vertical change on top."),
    T("Real life",
      "Gradients describe hills, ramps (wheelchair ramps are at most 1 : 12) and rates such as speed."),
    K("What to remember",
      "y = mx + c: m = gradient, c = y-intercept.",
      "Gradient = rise ÷ run; negative slopes down.",
      "Parallel lines have the same gradient.",
      "Rearrange to y = … to read m and c."),
    stops=[
        (0, mcq("m8u11s3k01", "Before you go on: steeper line?", [("y = 3x − 4", True, ""), ("y = 2x + 1", False, "")], "", "")),
        (4, num("m8u11s3k02", "Intercept of y = 5x − 2?", -2, "", "−2.")),
        (9, num("m8u11s3k03", "Gradient through (0, 1) and (2, 7)?", 3, "", "3.")),
        (14, mcq("m8u11s3k04", "Quick check: parallel to y = −2x + 1?", [("y = −2x − 5", True, ""), ("y = 2x + 1", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u11s3r01", "Gradient of y = 7x − 3?", 7, "", "7.", obj="O3"),
            num("m8u11s3r02", "Intercept of y = 7x − 3?", -3, "", "−3.", obj="O3"),
            num("m8u11s3r03", "Gradient of y = 4 − x?", -1, "", "−1.", obj="O3"),
            num("m8u11s3r04", "Gradient through (0, 0) and (4, 8)?", 2, "", "2.", obj="O3"),
            ex("m8u11s3r05", "Gradient 3, intercept −2. y = …", "3x-2", "", "y = 3x − 2.", obj="O3"),
            mcq("m8u11s3r06", "Which slopes down?", [("y = −3x + 1", True, ""), ("y = 3x − 1", False, "")], "", "", obj="O3"),
            num("m8u11s3r07", "Gradient of 2y = 8x + 2?", 4, "", "4.", obj="O3"),
            mcq("m8u11s3r08", "y = 6 has gradient …", [("0", True, ""), ("6", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            ex("m8u11s3p01", "Line through (0, 2) and (3, 11). y = …", "3x+2", "", "y = 3x + 2.", obj="O3"),
            ex("m8u11s3p02", "Line through (0, 5) and (5, 0). y = …", "5-x", "", "y = −x + 5.", obj="O3"),
            num("m8u11s3p03", "Gradient through (−2, 3) and (2, −5)?", -2, "", "−2.", obj="O3"),
            ex("m8u11s3p04", "Parallel to y = ½x + 3 through (0, −1). y = …", "0.5x-1", "", "y = ½x − 1.", obj="O3"),
            num("m8u11s3p05", "Gradient of x + y = 7?", -1, "y = 7 − x.", "−1.", obj="O3"),
            explain("m8u11s3p06", "Explain what the gradient means for a taxi fare line C = 2d + 3.", [("$2 per km", ["2.*per|per km|each km"])], 1, "The gradient 2 means the fare rises by $2 for every extra km.", "", obj="O3"),
            num("m8u11s3p07", "Gradient of 3y − 6x = 9?", 2, "y = 2x + 3.", "2.", obj="O3"),
            mcq("m8u11s3p08", "A road rises 1 m for 8 m across. Gradient?", [("0.125", True, ""), ("8", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            ex("m8u11s3a01", "* Advanced. Line through (2, 7) and (4, 11). y = …", "2x+3", "", "y = 2x + 3.", diff="VH", obj="O3"),
            num("m8u11s3a02", "* Advanced. A line with gradient −3 passes through (2, 1). Intercept?", 7, "", "7.", diff="VH", obj="O3"),
            mcq("m8u11s3a03", "* Advanced. Lines y = 2x + 1 and y = −½x + 3 meet at …", [("90°", True, "Gradients multiply to −1."), ("45°", False, "")], "", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m8u11s3m01", "Gradient of y = 9x?", 9, "", "9.", obj="O3"),
            num("m8u11s3m02", "Intercept of y = x + 8?", 8, "", "8.", obj="O3"),
            num("m8u11s3m03", "Gradient through (1, 1) and (3, 9)?", 4, "", "4.", obj="O3"),
            ex("m8u11s3m04", "m = −2, c = 0. y = …", "-2x", "", "y = −2x.", obj="O3"),
            num("m8u11s3m05", "Gradient of y = 3 − 5x?", -5, "", "−5.", obj="O3"),
            mcq("m8u11s3m06", "Parallel lines have the same …", [("gradient", True, ""), ("intercept", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 11.4 Interpreting graphs
# =====================================================================================================
NOTES[(11, "11.4")] = L(
    H("A family trip",
      "A family drives **120 km** to a beach in **1.5 hours**, stays **2 hours**, then drives home in **2 hours** because of traffic.",
      "Sketch the distance–time graph. On which part were they fastest? Try it before you read on.",
      fig=LG({"min": 0, "max": 6, "step": 1, "label": "Time (hours)"}, {"min": 0, "max": 140, "step": 20, "label": "Distance from home (km)"}, [{"pts": [[0, 0], [1.5, 120], [3.5, 120], [5.5, 0]]}])),
    R("Speed",
      "Speed = distance ÷ time.",
      qq=num("m8u11s4t01", "120 km in 1.5 h. Speed (km/h)?", 80, "", "80.")),
    I("Distance–time graphs",
      "On a **distance–time graph** the **gradient is the speed**. Steeper = faster; horizontal = stopped; sloping down = coming back.",
      table=[["Section", "Distance", "Time", "Speed"], ["out", "120 km", "1.5 h", "80 km/h"], ["at beach", "0", "2 h", "0 (stopped)"], ["home", "120 km", "2 h", "60 km/h"]],
      then=["They were fastest on the way out (the steepest section)."]),
    I("Other real-life graphs",
      "**Shape** tells a story: a straight line means a steady rate; a curve means the rate is changing. Filling a tall thin vase: depth rises quickly; a wide bowl: slowly.",
      "Graphs with **several parts** (e.g. phone tariff with a fixed charge then a rate) are read part by part."),
    Y("Read",
      mcq("m8u11s4t02", "A horizontal section of a distance–time graph means …", [("not moving", True, ""), ("moving fast", False, "")], "", "")),
    M("How do I interpret a real-life graph?",
      "Read the title, axes and units; check the scale.",
      "Describe each section: increasing, constant, decreasing; steep or gentle.",
      "Calculate rates as gradients (e.g. speed = distance ÷ time).",
      "Connect each feature to what happens in real life."),
    W("Average speed",
      "Find the average speed for the whole trip including the stop.",
      [("total distance 240 km", ""), ("total time 5.5 h", ""), ("240 ÷ 5.5 = 43.6 km/h", "")],
      "about 43.6 km/h"),
    W("Filling containers",
      "Water flows steadily into a cylinder, then a cone-shaped funnel on top (narrowing). Describe the depth–time graph.",
      [("cylinder: straight line", "steady rise"), ("narrowing top: steeper and steeper curve", "same volume makes more height")],
      "straight, then curving upward"),
    W("Reading a gradient",
      "A cyclist's graph goes from (10 min, 2 km) to (30 min, 8 km). Speed in km/h?",
      [("6 km in 20 min", ""), ("× 3 → 18 km/h", "")],
      "18 km/h"),
    W("Two people",
      "Two walkers' lines cross at (40 min, 3 km). Meaning?",
      [("same place at the same time", "")],
      "they meet 3 km from home after 40 minutes"),
    Y("Speed",
      num("m8u11s4t03", "A graph goes from (0, 0) to (2 h, 150 km). Speed?", 75, "", "75 km/h.")),
    ER("Reading distance as speed",
       "A distance–time graph reaches 60 km at 2 hours. Speed?",
       ["The height is 60", "so the speed is 60 km/h"],
       1,
       "The height is distance; speed is the gradient: 60 ÷ 2 = 30 km/h.",
       [("speed = 60 ÷ 2 = 30 km/h", "")],
       "Find the first wrong line.", id="m8u11s4t04"),
    X("Height = speed?",
      "On a distance–time graph, speed is the slope, not the height."),
    T("Real life",
      "Sat-nav apps, fitness trackers and delivery tracking all use distance–time data."),
    K("What to remember",
      "Distance–time: gradient = speed; flat = stopped; down = returning.",
      "Straight = steady rate; curve = changing rate.",
      "Average speed = total distance ÷ total time.",
      "Describe each section in context."),
    stops=[
        (0, mcq("m8u11s4k01", "Before you go on: fastest part of the trip?", [("going out (80 km/h)", True, ""), ("coming home (60 km/h)", False, "")], "", "")),
        (4, num("m8u11s4k02", "A family drives 120 km home in 2 hours. What is their speed, in km/h?", 60, "Speed is distance divided by time.", "120 ÷ 2 = 60 km/h.", errs=[(240, "That is 120 × 2. Divide the distance by the time.")])),
        (9, mcq("m8u11s4k03", "A curve getting steeper means the rate is …", [("increasing", True, ""), ("constant", False, "")], "", "")),
        (14, num("m8u11s4k04", "Quick check: 9 km in 45 min = ? km/h", 12, "", "9 km in 45 min is 3 km in 15 min, and 4 × 3 = 12 km in an hour.")),
    ],
    practice={
        "req": [
            num("m8u11s4r01", "30 km in 0.5 h. Speed?", 60, "", "60.", obj="O4"),
            num("m8u11s4r02", "Stopped from 1 h to 1.5 h. Minutes stopped?", 30, "", "30.", obj="O4"),
            mcq("m8u11s4r03", "Line going down on distance–time: …", [("returning", True, ""), ("stopped", False, "")], "", "", obj="O4"),
            num("m8u11s4r04", "Total 60 km in 1.5 h. Average speed?", 40, "", "40.", obj="O4"),
            mcq("m8u11s4r05", "Steeper means …", [("faster", True, ""), ("slower", False, "")], "", "", obj="O4"),
            num("m8u11s4r06", "From (1 h, 20 km) to (3 h, 100 km). Speed?", 40, "", "40.", obj="O4"),
            mcq("m8u11s4r07", "Filling a cylinder at a steady rate: depth–time is …", [("straight", True, ""), ("curved", False, "")], "", "", obj="O4"),
            num("m8u11s4r08", "Walked 5 km at 4 km/h. Time (h)?", 1.25, "", "1.25.", obj="O4"),
        ],
        "prac": [
            num("m8u11s4p01", "Trip: 45 km in 0.75 h, stop 0.25 h, back in 1 h. Average speed over the whole trip?", 45, "90 ÷ 2.", "45.", obj="O4"),
            mcq("m8u11s4p02", "Filling a bowl that is wide at the top: depth rises …", [("quickly then slowly", True, ""), ("slowly then quickly", False, "")], "", "", obj="O4"),
            num("m8u11s4p03", "Graph: (0, 0) to (20 min, 5 km). Speed in km/h?", 15, "", "15.", obj="O4"),
            explain("m8u11s4p04", "A distance–time graph has a section that is a curve getting less steep. Describe the motion.", [("slowing down", ["slow|decelerat|less fast"])], 1, "The object is slowing down (speed decreasing).", "", obj="O4"),
            num("m8u11s4p05", "Two cars leave together at 60 km/h and 80 km/h. Distance apart after 1.5 h (km)?", 30, "", "30.", obj="O4"),
            mcq("m8u11s4p06", "Phone tariff graph: flat to 100 minutes, then rising. Meaning?", [("first 100 minutes included; then pay per minute", True, ""), ("calls are free after 100 min", False, "")], "", "", obj="O4"),
            num("m8u11s4p07", "A train at 120 km/h for 15 min. Distance (km)?", 30, "", "30.", obj="O4"),
            mcq("m8u11s4p08", "Two lines on a distance–time graph cross. The people …", [("are at the same place at the same time", True, ""), ("have the same speed", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            num("m8u11s4a01", "* Advanced. Ana walks at 5 km/h; 30 min later Ben cycles at 15 km/h from the same place. After how many minutes of cycling does Ben catch Ana?", 15, "5(t + 0.5) = 15t.", "15 min.", diff="VH", obj="O4"),
            explain("m8u11s4a02", "* Advanced. Sketch and describe the height–time graph of a ball thrown up and caught.", [("rises then falls / curve", ["up.*down|rise.*fall|curve|arch|n shape"]), ("slows at top", ["slow|top|peak|0 speed"])], 2, "A curved arch: height rises quickly, slows to a peak, then falls faster.", "", diff="H", obj="O4"),
            num("m8u11s4a03", "* Advanced. 0–2 h at 60 km/h, 2–3 h at 30 km/h. Average speed?", 50, "150 ÷ 3.", "50.", diff="H", obj="O4"),
        ],
        "more": [
            num("m8u11s4m01", "100 km in 2 h. Speed?", 50, "", "50.", obj="O4"),
            mcq("m8u11s4m02", "Flat section: …", [("stopped", True, ""), ("fast", False, "")], "", "", obj="O4"),
            num("m8u11s4m03", "6 km in 30 min. km/h?", 12, "", "12.", obj="O4"),
            num("m8u11s4m04", "3 h at 40 km/h. Distance?", 120, "", "120.", obj="O4"),
            mcq("m8u11s4m05", "Gradient on distance–time = …", [("speed", True, ""), ("distance", False, "")], "", "", obj="O4"),
            num("m8u11s4m06", "80 km at 40 km/h. Time (h)?", 2, "", "2.", obj="O4"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): function machines for substituting into y = mx + c (forwards for y, backwards for x); the table's
# points on a grid when finding a rule; the two given points when finding a gradient or line; both lines on one grid when asked
# where they cross (read the crossing); double number lines for distance, time and speed.
# =====================================================================================================
import re as _re
from fractions import Fraction as _F
from maths_notes_v4.kit4 import auto_figs, add_figs
_v = lambda t: float(_F(t.replace("−", "-").replace("½", "1/2"))) if "/" in t or "½" in t else float(t.replace("−", "-"))


def MACH(inp, ops, out="?"):
    return {"kind": "machine", "inp": inp, "ops": ops, "out": out}


def _mc(rhs):
    """'5x + 2' -> (5, 2);  '6 − x' -> (-1, 6);  '½x + 3' -> (0.5, 3)"""
    t = rhs.replace(" ", "")
    m = _re.fullmatch(r"(−?[\d.½]*)x([+−][\d.]+)?", t)
    if m: k = m[1] if m[1] not in ("", "−") else m[1] + "1"; return _v(k), _v(m[2] or "0")
    m = _re.fullmatch(r"([\d.]+)([+−])([\d.]*)x", t)
    if m: return (-1 if m[2] == "−" else 1) * _v(m[3] or "1"), _v(m[1])
    return None


def PTS(xs, ys):
    return {"kind": "coord", "x": [min(-1, int(min(xs)) - 1), int(max(xs)) + 2], "y": [min(-1, int(min(ys)) - 1), int(max(ys)) + 2], "points": [{"x": a, "y": b} for a, b in zip(xs, ys)]}


def LINES(*mcs, x=(-4, 6)):
    ys = [m * xx + c for m, c in mcs for xx in x]
    return {"kind": "coord", "x": list(x), "y": [int(max(-8, min(ys))) - 1, int(min(12, max(ys))) + 1], "lines": [{"m": m, "c": c, "label": lab} for (m, c), lab in zip(mcs, ["A", "B"])]}


def _ops(m, c):
    out = []
    if m == -1: out.append("× (−1)")
    elif m != 1: out.append(f"× {m:g}")
    if c: out.append(f"{'+' if c > 0 else '−'} {abs(c):g}")
    return out


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^y = ([^,]+), ([xy]) = (−?\d+(?:\.\d+)?)[.?]? ?(?:y\?|x\?|\?)?$", p) or _re.match(r"^y = ([^.]+)\. ([xy]) when [xy] = (−?[\d.]+)\?$", p)
    if m:
        mc = _mc(m[1])
        if mc:
            ops = _ops(*mc)
            if ops:
                if m[2] == "x" and "x when" not in p: return MACH(m[3], ops)
                return MACH("?", ops, m[3])
    m = _re.match(r"^x: ([−\d, ]+); y: ([−\d, ]+)\. y = …$", p)
    if m:
        xs, ys = [_v(a) for a in m[1].split(", ")], [_v(a) for a in m[2].split(", ")]
        return PTS(xs, ys)
    m = _re.search(r"(?:through|Line through) \((−?\d+), (−?\d+)\) and \((−?\d+), (−?\d+)\)", p)
    if m: return PTS([_v(m[1]), _v(m[3])], [_v(m[2]), _v(m[4])])
    m = _re.search(r"Where do y = ([^ ]+(?: [+−] \d+)?) and y = ([^ ]+(?: [+−] \d+)?) cross\?", p) or _re.search(r"Lines y = ([^ ]+(?: [+−] \d+)?) and y = ([^ ]+(?: [+−] \d+)?) meet", p)
    if m:
        a, b = _mc(m[1]), _mc(m[2])
        if a and b: return LINES(a, b)
    m = _re.match(r"^([\d.]+) km in ([\d.]+) h\. Speed\?$|^(\d+) km in (\d+) h\. Speed\?$|^Total (\d+) km in ([\d.]+) h\. Average speed\?$", p)
    if m:
        d, t = [_v(x) for x in m.groups() if x]
        return {"kind": "dnl", "max": max(t, 1) * 1.1, "top": [[0, "0 km"], [t, f"{d:g} km"], [1, "?"]] if t != 1 else [[0, "0 km"], [1, f"{d:g} km"]], "bot": [[0, "0 h"], [t, f"{t:g} h"], [1, "1 h"]], "names": ["distance", "time"]}
    m = _re.search(r"From \((\d+) h, (\d+) km\) to \((\d+) h, (\d+) km\)", p)
    if m: return {"kind": "coord", "x": [0, int(m[3]) + 1], "y": [0, int(m[4]) + 20], "points": [{"x": int(m[1]), "y": int(m[2])}, {"x": int(m[3]), "y": int(m[4])}], "xl": "time (h)", "yl": "distance (km)"}
    m = _re.match(r"^(?:Gradient|Intercept) of y = ([^?]+)\?$", p)
    if m:
        mc = _mc(m[1])
        if mc: return LINES(mc)
    m = _re.match(r"^Gradient (−?\d+), intercept (−?\d+)\. y = …$|^m = (−?\d+), c = (−?\d+)\. y = …$", p)
    if m: a, b = [x for x in m.groups() if x]; return {"kind": "coord", "x": [-4, 4], "y": [-8, 8], "points": [{"x": 0, "y": _v(b)}], "lines": [{"m": _v(a), "c": _v(b)}]}
    m = _re.match(r"^Complete for y = (.+)\.$", p)
    if m:
        mc = _mc(m[1])
        if mc: return MACH("x", _ops(*mc), "y")
    m = _re.match(r"^Where do x = (−?\d+) and y = (−?\d+) cross\?$", p)
    if m: return {"kind": "coord", "x": [-4, 4], "y": [-4, 4], "lines": [{"x": _v(m[1])}, {"y": _v(m[2])}]}
    m = _re.search(r"y = (\d+x [+−] \d+) and y = (x [+−] \d+) cross at x", p)
    if m: return LINES(_mc(m[1]), _mc(m[2]), x=(-1, 7))
    m = _re.match(r"^(?:Walked )?(\d+) km at (\d+) km/h\. Time(?: \(h\))?\?$", p)
    if m: d, v = int(m[1]), int(m[2]); return {"kind": "dnl", "max": max(d, v) * 1.1, "top": [[0, "0 km"], [v, f"{v} km"], [d, f"{d} km"]], "bot": [[0, "0 h"], [v, "1 h"], [d, "?"]], "names": ["distance", "time"]}
    m = _re.match(r"^(\d+) h at (\d+) km/h\. Distance\?$", p)
    if m: t, v = int(m[1]), int(m[2]); return {"kind": "dnl", "max": t * 1.1, "top": [[0, "0 km"], [1, f"{v} km"], [t, "?"]], "bot": [[0, "0 h"], [1, "1 h"], [t, f"{t} h"]], "names": ["distance", "time"]}
    m = _re.match(r"^(\d+) km in (\d+) min\. km/h\?$|^A train at (\d+) km/h for (\d+) min\. Distance", p)
    if m:
        if m[1]: d, t = int(m[1]), int(m[2]); return {"kind": "dnl", "max": 66, "top": [[0, "0 km"], [t, f"{d} km"], [60, "?"]], "bot": [[0, "0 min"], [t, f"{t} min"], [60, "60 min"]], "names": ["distance", "time"]}
        v, t = int(m[3]), int(m[4]); return {"kind": "dnl", "max": 66, "top": [[0, "0 km"], [t, "?"], [60, f"{v} km"]], "bot": [[0, "0 min"], [t, f"{t} min"], [60, "60 min"]], "names": ["distance", "time"]}
    return None


add_figs(NOTES, {
    "m8u11s1p01": MACH("15", ["× 1.80", "+ 4"]), "m8u11s1p02": MACH("?", ["× 1.80", "+ 4"], "22"), "m8u11s1r06": MACH("?", ["× 0.5", "+ 20"], "45"),
    "m8u11s1r03": {"kind": "bars", "rows": [{"label": "cost", "segs": [{"t": "$12", "w": 2, "c": 1}] + [{"t": "$8", "w": 1}] * 4 + [{"t": "… x hours", "w": 2}]}]},
    "m8u11s1m05": {"kind": "bars", "rows": [{"label": "cost", "segs": [{"t": "$5", "w": 1.5, "c": 1}] + [{"t": "$2", "w": 1}] * 4 + [{"t": "… x items", "w": 2}]}]},
    "m8u11s1p07": {"kind": "bars", "rows": [{"label": "tank", "segs": [{"t": "50 litres at the start", "w": 8}]}, {"label": "each minute", "segs": [{"t": "−2", "w": 1, "fill": "#fff"}]}]},
    "m8u11s1p05": LINES((5, 20), (8, 0), x=(0, 10)), "m8u11s1a02": LINES((0.1, 15), (0.25, 0), x=(0, 150)),
    "m8u11s2p07": {"kind": "coord", "x": [-1, 8], "y": [-1, 8], "lines": [{"m": -1, "c": 6, "label": "x + y = 6"}]},
    "m8u11s2p08": {"kind": "coord", "x": [-4, 3], "y": [-1, 5], "lines": [{"y": 3}, {"x": -2}]},
    "m8u11s2a02": {"kind": "coord", "x": [-1, 7], "y": [-1, 5], "lines": [{"m": 1, "c": 0, "label": "y = x"}, {"m": -1, "c": 6, "label": "y = −x + 6"}]},
    "m8u11s4p03": {"kind": "coord", "x": [0, 25], "y": [0, 6], "points": [{"x": 0, "y": 0}, {"x": 20, "y": 5}], "segs": [[0, 0, 20, 5]], "xl": "time (min)", "yl": "distance (km)"},
    "m8u11s4r02": {"kind": "coord", "x": [0, 3], "y": [0, 90], "segs": [[0, 0, 1, 40], [1, 40, 1.5, 40], [1.5, 40, 2.5, 80]], "xl": "time (h)", "yl": "distance (km)"},
    "m8u11s4p01": {"kind": "coord", "x": [0, 2.5], "y": [0, 50], "segs": [[0, 0, 0.75, 45], [0.75, 45, 1, 45], [1, 45, 2, 0]], "xl": "time (h)", "yl": "distance (km)"},
    "m8u11s4a03": {"kind": "coord", "x": [0, 4], "y": [0, 160], "segs": [[0, 0, 2, 120], [2, 120, 3, 150]], "xl": "time (h)", "yl": "distance (km)"},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"For y = (.+?), find ([xy]) when ([xy]) = (−?\d+)", p)
    if m:
        mc = _mc(m[1])
        if mc: return MACH(m[4], _ops(*mc)) if m[2] == "y" else MACH("?", _ops(*mc), m[4])
    m = _re.search(r"(?:table of values for|For the line) y = (.+?)(?:, complete the table|\.)$", p)
    if m:
        mc = _mc(m[1])
        if mc: return MACH("x", _ops(*mc), "y")
    m = _re.search(r"gradient (−?\d+) and crosses the y-axis at \(0, (−?\d+)\)", p)
    if m: return {"kind": "coord", "x": [-4, 6], "y": [-10, 6], "points": [{"x": 0, "y": _v(m[2])}], "lines": [{"m": _v(m[1]), "c": _v(m[2])}]}
    m = _re.search(r"C = (\d+) \+ (\d+)d dollars for d km\. How much does a (\d+) km", p)
    if m: return MACH(m[3], [f"× {m[2]}", f"+ {m[1]}"])
    m = _re.search(r"(?:Jo )?cycles (\d+) km in (\d+) minutes", p)
    if m: d, t = int(m[1]), int(m[2]); return {"kind": "dnl", "max": 66, "top": [[0, "0 km"], [t, f"{d} km"], [60, "?"]], "bot": [[0, "0 min"], [t, f"{t} min"], [60, "60 min"]], "names": ["distance", "time"]}
    m = _re.search(r"straight line from \(0, 0\) to \((\d+) h, (\d+) km\)", p)
    if m: return {"kind": "coord", "x": [0, int(m[1]) + 1], "y": [0, int(m[2]) + 50], "segs": [[0, 0, int(m[1]), int(m[2])]], "xl": "time (h)", "yl": "distance (km)"}
    m = _re.search(r"(?:plots|plotted three points for) y = ([^ ]+(?: [+−] \d+)?)", p)
    if m and "(" in p:
        pts = [(_v(a), _v(b)) for a, b in _re.findall(r"\((−?\d+), (−?\d+)\)", p)]
        if pts: return PTS([a for a, b in pts], [b for a, b in pts])
    m = _re.search(r"lines y = (2x \+ 1) and y = (2x − 3) never cross", p)   # not for 'which is steeper': the drawing would answer it
    if m:
        a, b = [x for x in m.groups() if x]; A, B = _mc(a), _mc(b)
        if A and B: return LINES(A, B)
    m = _re.search(r"difference between the lines x = (\d) and y = \1", p)
    if m: return {"kind": "coord", "x": [-1, 6], "y": [-1, 6], "lines": [{"x": _v(m[1]), "label": f"x = {m[1]}"}, {"y": _v(m[1]), "label": f"y = {m[1]}"}]}
    m = _re.search(r"check whether the point \((\d+), (\d+)\) lies on the line y = (.+?)\.", p)
    if m: return MACH(m[1], _ops(*_mc(m[3])), "y")
    m = _re.search(r"cross the ([xy])-axis.*? y = (\d+x [+−] \d+)|line y = (\d+x [+−] \d+) cross the ([xy])-axis", p)
    if m:
        eq = m[2] or m[3]; return LINES(_mc(eq), x=(-3, 3))
    return None


test_pic = _tpic
