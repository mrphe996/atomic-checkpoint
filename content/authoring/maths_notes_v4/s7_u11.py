# -*- coding: utf-8 -*-
"""Stage 7 · Unit 11 Graphs – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex, machine

NOTES = {}
CO = lambda x, y, **k: dict({"kind": "coord", "x": x, "y": y}, **k)
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)

# =====================================================================================================
# 11.1 Functions
# =====================================================================================================
NOTES[(11, "11.1")] = L(
    H("Taxi fares",
      "A taxi company charges **$3 per kilometre plus a $2 starting fee**.",
      "What does a 5 km ride cost? Can you write a rule that works for any distance? Try it before you read on."),
    R("Function machines",
      "A function machine takes an input, applies a rule and gives an output: input 4 → × 3 → + 2 → output 14.",
      qq=num("m7u11s1t01", "Input 6 → × 2 → − 5 → output?", 7, "", "12 − 5 = 7.")),
    I("A function is a rule",
      "A **function** links each **input** to exactly one **output** by a rule. The taxi rule in words: 'multiply the distance by 3, then add 2'.",
      fig=machine("× 3", "+ 2", inp="x (km)", out="y ($)"),
      then=["As an **equation**: y = 3x + 2, where x is the input (distance) and y is the output (cost).",
            "5 km: y = 3 × 5 + 2 = **$17**."]),
    I("Tables of inputs and outputs",
      table=[["x (input)", "0", "1", "2", "3", "4"], ["y = 3x + 2 (output)", "2", "5", "8", "11", "14"]],
      then=["Each time x goes up by 1, y goes up by 3 – the number that multiplies x.",
            "To **find the rule** from a table where x goes up by 1 each time: the step in y tells you the multiplier; then adjust with + or −. Here y goes up in 3s → 3x; at x = 0, y = 2 → 3x + 2."]),
    Y("Use the rule",
      num("m7u11s1t02", "y = 4x − 1. Find y when x = 6.", 23, "", "24 − 1 = 23.", errs=[(20, "4 × 6 = 24, then subtract 1."), (19, "4 × 6 − 1 = 23.")])),
    M("How do I work with a function?",
      "Read the rule in words or as an equation y = …",
      "To find an output: substitute the input and follow the order of operations.",
      "To find an input from an output: use the inverse operations in reverse order.",
      "To find a rule from a table: the step tells you the multiplier, then add or subtract to fit."),
    W("Write the equation",
      "The rule is 'halve the input, then add 5'. Write it as an equation.",
      [("halve x → x/2", ""), ("add 5 → x/2 + 5", ""), ("y = x/2 + 5", "")],
      "y = x/2 + 5"),
    W("Finding an input",
      "y = 3x + 2. Which input gives an output of 29?",
      [("undo + 2: 29 − 2 = 27", "reverse order"), ("undo × 3: 27 ÷ 3 = 9", "")],
      "x = 9", check="3 × 9 + 2 = 29. ✓"),
    W("Finding the rule",
      "x: 1, 2, 3, 4; y: 3, 8, 13, 18. Find the equation.",
      [("y goes up in 5s → 5x", ""), ("x = 1: 5 × 1 = 5, but y = 3", "so subtract 2"), ("y = 5x − 2", "")],
      "y = 5x − 2", check="x = 4: 20 − 2 = 18. ✓"),
    W("A real-life function",
      "To change °C to °F roughly: double and add 30. What is 15 °C?",
      [("F = 2C + 30", ""), ("2 × 15 + 30 = 60", "")],
      "about 60 °F"),
    Y("Find the rule",
      expr("m7u11s1t03", "x: 0, 1, 2, 3; y: 4, 6, 8, 10. Write y = …", "2x+4", "Step of 2; start at 4.", "y = 2x + 4.", vars="x", lhs="y")),
    ER("Using the wrong order",
       "y = 2x + 3. Find x when y = 15.",
       ["15 ÷ 2 = 7.5", "7.5 − 3 = 4.5", "x = 4.5"],
       0,
       "Undo in REVERSE order: + 3 was done last, so subtract 3 first, then divide by 2.",
       [("15 − 3 = 12", ""), ("12 ÷ 2 = 6", ""), ("x = 6 (check: 2 × 6 + 3 = 15 ✓)", "")],
       "Find the first wrong line.", id="m7u11s1t04"),
    X("Step ≠ whole rule",
      "Going up in 3s gives 3x, but you usually need + or − as well: check one pair."),
    T("Real life",
      "Phone tariffs, taxi fares and unit conversions are all functions: output = rate × input + fixed amount."),
    K("What to remember",
      "A function turns each input into one output by a rule.",
      "Write it in words or as y = … (e.g. y = 3x + 2).",
      "Find outputs by substituting; inputs by inverse operations in reverse order.",
      "From a table: change in y when x goes up by 1 → multiplier, then adjust."),
    stops=[
        (0, num("m7u11s1k01", "Before you go on: a taxi costs $3 for every kilometre, plus a starting fee of $2. How many dollars does a ride of 5 km cost?", 17, "Find the cost of the 5 km first.", "15 + 2 = 17.", errs=[(25, "Multiply 5 by 3, then add 2.")])),
        (4, num("m7u11s1k02", "y = 3x + 2. Find y when x = 10.", 32, "", "3 × 10 + 2 = 32.")),
        (9, num("m7u11s1k03", "y = 2x − 7. Which x gives y = 9?", 8, "Work backwards. First undo the − 7.", "First undo − 7: 9 + 7 = 16. Then undo × 2: 16 ÷ 2 = 8.", errs=[(1, 'You took 7 away once more. To undo − 7, add 7.')])),
        (14, expr("m7u11s1k04", "Quick check: x: 1, 2, 3; y: 7, 10, 13. y = ?", "3x+4", "By how much does y grow when x grows by 1?", "y grows by 3 each time, and 3 × 1 + 4 = 7: y = 3x + 4.", vars="x", lhs="y")),
    ],
    practice={
        "req": [
            num("m7u11s1r01", "y = x + 8. Find y when x = 5.", 13, "", "13.", obj="O1"),
            num("m7u11s1r02", "y = 5x. Find y when x = 7.", 35, "", "35.", obj="O1"),
            num("m7u11s1r03", "y = 2x + 1. Find y when x = 0.", 1, "", "1.", obj="O1"),
            num("m7u11s1r04", "y = 10 − x. Find y when x = 3.", 7, "", "7.", obj="O1"),
            expr("m7u11s1r05", "Write 'multiply by 6 then subtract 4' as y = …", "6x-4", "", "y = 6x − 4.", vars="x", lhs="y", obj="O1"),
            num("m7u11s1r06", "y = 4x + 3. Which x gives y = 31?", 7, "", "7.", obj="O1"),
            expr("m7u11s1r07", "x: 1, 2, 3; y: 2, 4, 6. y = ?", "2x", "", "y = 2x.", vars="x", lhs="y", obj="O1"),
            num("m7u11s1r08", "y = x/2 + 1. Find y when x = 8.", 5, "", "5.", obj="O1"),
        ],
        "prac": [
            expr("m7u11s1p01", "x: 0, 1, 2, 3; y: −1, 2, 5, 8. y = ?", "3x-1", "", "y = 3x − 1.", vars="x", lhs="y", obj="O1"),
            num("m7u11s1p02", "y = 3x − 5. Find y when x = −2.", -11, "", "−6 − 5 = −11.", obj="O1"),
            num("m7u11s1p03", "y = 5x + 2. Which x gives y = −8?", -2, "", "−10 ÷ 5 = −2.", obj="O1"),
            expr("m7u11s1p04", "A phone plan costs $10 plus $0.5 per GB. Write the cost y for x GB.", "0.5x+10", "", "y = 0.5x + 10.", vars="x", lhs="y", obj="O1"),
            mcq("m7u11s1p05", "Which rule gives the pairs (1, 4), (2, 7), (3, 10)?", [("y = 3x + 1", True, ""), ("y = x + 3", False, "(2, 5)"), ("y = 4x", False, "")], "", "", obj="O1"),
            expr("m7u11s1p06", "x: 2, 4, 6; y: 5, 9, 13. y = ?", "2x+1", "y goes up 4 when x goes up 2.", "y = 2x + 1.", vars="x", lhs="y", diff="H", obj="O1"),
            explain("m7u11s1p07", "Explain how to find the input when you know the output of y = 2x + 3.", [("subtract 3 first", ["subtract 3|minus 3|take 3|− ?3|- ?3"]), ("then divide by 2", ["divide|÷ ?2|half|halve"])], 2, "Undo the operations in reverse order: subtract 3, then divide by 2.", "", obj="O1"),
            num("m7u11s1p08", "y = 6 − 2x. Find y when x = 5.", -4, "", "−4.", obj="O1"),
        ],
        "adv": [
            expr("m7u11s1a01", "* Advanced. x: 1, 2, 3, 4; y: 10, 8, 6, 4. y = ?", "12-2x", "y goes DOWN in 2s.", "y = 12 − 2x.", vars="x", lhs="y", diff="H", obj="O1"),
            num("m7u11s1a02", "* Advanced. y = 4x − 3 and y = 2x + 9 give the same output for one input. Find it.", 6, "4x − 3 = 2x + 9.", "x = 6.", diff="VH", obj="O1"),
            expr("m7u11s1a03", "* Advanced. A gym costs $25 to join and $4 per visit. Write the total cost y for x visits.", "4x+25", "", "y = 4x + 25.", vars="x", lhs="y", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u11s1m01", "y = x − 4. y when x = 10?", 6, "", "6.", obj="O1"),
            num("m7u11s1m02", "y = 3x. y when x = 9?", 27, "", "27.", obj="O1"),
            num("m7u11s1m03", "y = 2x + 5. y when x = 4?", 13, "", "13.", obj="O1"),
            num("m7u11s1m04", "y = 2x + 5. x when y = 25?", 10, "", "10.", obj="O1"),
            expr("m7u11s1m05", "x: 1, 2, 3; y: 5, 6, 7. y = ?", "x+4", "", "y = x + 4.", vars="x", lhs="y", obj="O1"),
            expr("m7u11s1m06", "'Add 1 then multiply by 2'. y = ?", "2(x+1)", "", "y = 2(x + 1).", vars="x", lhs="y", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 11.2 Graphs of functions
# =====================================================================================================
NOTES[(11, "11.2")] = L(
    H("Filling a tank",
      "A water tank already holds **4 litres**. A tap adds **2 litres every minute**.",
      "How much is in the tank after 1, 2, 3 minutes? If you plotted these points, what shape would you see? Try it before you read on."),
    R("Plotting coordinates",
      "(3, 5) means 3 across (x) then 5 up (y). 'Along the corridor, then up the stairs.'",
      qq=mcq("m7u11s2t01", "Which point is 2 left of the y-axis and 1 up?", [("(−2, 1)", True, ""), ("(1, −2)", False, "x comes first."), ("(2, −1)", False, "")], "", "(−2, 1).")),
    I("From a function to a graph",
      "The tank: y = 2x + 4 (y litres after x minutes). Make a table, then plot each pair (x, y):",
      table=[["x", "0", "1", "2", "3", "4"], ["y = 2x + 4", "4", "6", "8", "10", "12"]],
      fig=CO([-1, 5], [-1, 13], lines=[{"m": 2, "c": 4, "label": "y = 2x + 4"}], points=[{"x": 0, "y": 4}, {"x": 1, "y": 6}, {"x": 2, "y": 8}, {"x": 3, "y": 10}, {"x": 4, "y": 12}]),
      then=["The points lie on a **straight line**. A function like y = 2x + 4 (no powers of x) is called **linear** – its graph is always a straight line. Join the points with a ruler and extend the line across the grid."]),
    I("Reading the graph",
      "The line crosses the y-axis at **4** (the starting amount, when x = 0).",
      "The bigger the multiplier of x, the **steeper** the line: y = 3x + 4 is steeper than y = 2x + 4.",
      "A negative multiplier makes the line slope **down**: y = 6 − x."),
    Y("Table of values",
      table("m7u11s2t02", "Complete the table for y = 3x − 1.", ["x", "y"], [["0", [-1]], ["1", [2]], ["2", [5]], ["3", [8]]], "Substitute each x.", "−1, 2, 5, 8.")),
    M("How do I draw the graph of a linear function?",
      "Make a table of values for at least 3 values of x (include 0 and a negative if the grid allows).",
      "Work out y for each x.",
      "Plot the points (x, y) carefully.",
      "Join them with a ruler into one straight line across the grid and label it. If a point is off the line, re-check it."),
    W("Plotting y = x − 2",
      "Draw the graph of y = x − 2 for x from −1 to 4.",
      [("x: −1, 0, 1, 2, 3, 4", ""), ("y: −3, −2, −1, 0, 1, 2", "subtract 2 each time"), ("plot (−1, −3), (0, −2), … (4, 2) and join", "")],
      "a straight line crossing the y-axis at −2",
      fig=CO([-2, 5], [-4, 4], lines=[{"m": 1, "c": -2, "label": "y = x − 2"}])),
    W("A downward line",
      "Make a table for y = 5 − 2x, x from 0 to 3.",
      [("x = 0: 5", ""), ("x = 1: 3; x = 2: 1; x = 3: −1", "y goes DOWN by 2 each time")],
      "5, 3, 1, −1",
      fig=CO([-1, 4], [-2, 6], lines=[{"m": -2, "c": 5, "label": "y = 5 − 2x"}])),
    W("Is a point on the line?",
      "Is (6, 15) on the line y = 2x + 4?",
      [("substitute x = 6: y = 2 × 6 + 4 = 16", ""), ("16 ≠ 15", "")],
      "No"),
    W("Using the graph",
      "Use the tank graph y = 2x + 4 to find when the tank holds 10 litres.",
      [("go across from 10 on the y-axis to the line", ""), ("go down to the x-axis: x = 3", ""), ("check: 2 × 3 + 4 = 10", "")],
      "after 3 minutes"),
    Y("On the line?",
      mcq("m7u11s2t03", "Which point is on y = 3x − 2?", [("(4, 10)", True, "3 × 4 − 2 = 10."), ("(2, 5)", False, "3 × 2 − 2 = 4."), ("(0, 2)", False, "")], "Substitute x.", "(4, 10).")),
    ER("A point that doesn't fit",
       "Table for y = 2x + 1: x = 0, 1, 2, 3.",
       ["y = 1, 3, 5, 6", "Plot and join the points with curves"],
       0,
       "x = 3: 2 × 3 + 1 = 7, not 6. A linear function always gives a straight line; a point off the line means an error.",
       [("y = 1, 3, 5, 7", ""), ("Join with a ruler: one straight line", "")],
       "Find the first wrong line.", id="m7u11s2t04"),
    X("Joining dot to dot with a wobbly line",
      "Linear graphs are straight: use a ruler and extend the line across the grid."),
    T("Three points",
      "Two points define a line, but plot three: the third one checks your arithmetic."),
    K("What to remember",
      "Make a table of values, plot (x, y), join with a ruler.",
      "Linear functions (y = mx + c) give straight lines.",
      "The line crosses the y-axis at c; a bigger m is steeper; negative m slopes down.",
      "A point is on the line if its coordinates fit the equation."),
    stops=[
        (0, num("m7u11s2k01", "Before you go on: the tank starts at 4 litres and gains 2 per minute. How much after 3 minutes?", 10, "", "4 + 6 = 10.")),
        (4, num("m7u11s2k02", "y = 2x + 4 crosses the y-axis at y = ?", 4, "Put x = 0.", "4.")),
        (9, mcq("m7u11s2k03", "Which line is steepest?", [("y = 5x + 1", True, ""), ("y = 2x + 5", False, ""), ("y = x + 9", False, "")], "Look at the multiplier of x.", "")),
        (14, mcq("m7u11s2k04", "Quick check: y = 7 − x slopes …", [("down", True, ""), ("up", False, "")], "", "")),
    ],
    practice={
        "req": [
            table("m7u11s2r01", "Complete for y = x + 3.", ["x", "y"], [["0", [3]], ["1", [4]], ["2", [5]], ["3", [6]]], "", "", obj="O2"),
            table("m7u11s2r02", "Complete for y = 2x − 1.", ["x", "y"], [["−1", [-3]], ["0", [-1]], ["1", [1]], ["2", [3]]], "", "", obj="O2"),
            mcq("m7u11s2r03", "Is (3, 7) on y = 2x + 1?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
            num("m7u11s2r04", "Where does y = 4x − 3 cross the y-axis (y = ?)?", -3, "", "−3.", obj="O2"),
            mcq("m7u11s2r05", "The graph of y = 3x + 2 is …", [("a straight line", True, ""), ("a curve", False, "")], "", "", obj="O2"),
            num("m7u11s2r06", "On y = 5x, what is y when x = 3?", 15, "", "15.", obj="O2"),
            mcq("m7u11s2r07", "Which point is NOT on y = x + 5?", [("(2, 8)", True, ""), ("(0, 5)", False, ""), ("(1, 6)", False, "")], "", "", obj="O2"),
            num("m7u11s2r08", "On y = 10 − x, find x when y = 4.", 6, "", "6.", obj="O2"),
        ],
        "prac": [
            table("m7u11s2p01", "Complete for y = 4 − 2x.", ["x", "y"], [["−1", [6]], ["0", [4]], ["1", [2]], ["2", [0]], ["3", [-2]]], "", "", obj="O2"),
            mcq("m7u11s2p02", "Which two lines are parallel?", [("y = 2x + 1 and y = 2x − 3", True, "Same multiplier."), ("y = 2x + 1 and y = x + 2", False, "")], "", "", diff="H", obj="O2"),
            num("m7u11s2p03", "A line passes through (0, 1) and goes up 3 for every 1 across. What is y when x = 4?", 13, "y = 3x + 1.", "13.", obj="O2"),
            mcq("m7u11s2p04", "Where does y = 2x − 6 cross the x-axis?", [("(3, 0)", True, "2x − 6 = 0."), ("(0, −6)", False, "That is the y-axis."), ("(−3, 0)", False, "")], "", "", diff="H", obj="O2"),
            explain("m7u11s2p05", "Sara's table for y = 3x has y = 0, 3, 6, 10. How can she tell there is a mistake without plotting?", [("goes up by 3 each time / 10 should be 9", ["3 each|9|steps"])], 1, "The values should go up by 3 each time: 0, 3, 6, 9. 10 doesn't fit.", "", obj="O2"),
            num("m7u11s2p06", "The tank y = 2x + 4 holds 20 litres when x = ?", 8, "", "8 minutes.", obj="O2"),
            mcq("m7u11s2p07", "Which equation has a graph going through the origin (0, 0)?", [("y = 4x", True, ""), ("y = x + 4", False, ""), ("y = 4 − x", False, "")], "", "", obj="O2"),
            num("m7u11s2p08", "On y = −x + 2, what is y when x = −3?", 5, "", "5.", obj="O2"),
        ],
        "adv": [
            mcq("m7u11s2a01", "* Advanced. Which line passes through (2, 5) and (4, 9)?", [("y = 2x + 1", True, ""), ("y = x + 3", False, "(4, 7)"), ("y = 3x − 1", False, "(4, 11)")], "", "", diff="H", obj="O2"),
            num("m7u11s2a02", "* Advanced. Lines y = x + 6 and y = 3x − 2 cross. Find the x-coordinate.", 4, "x + 6 = 3x − 2.", "4.", diff="VH", obj="O2"),
            expr("m7u11s2a03", "* Advanced. A line is parallel to y = 3x and passes through (0, −5). Its equation?", "3x-5", "", "y = 3x − 5.", vars="x", lhs="y", diff="H", obj="O2"),
        ],
        "more": [
            table("m7u11s2m01", "Complete for y = x − 1.", ["x", "y"], [["0", [-1]], ["1", [0]], ["2", [1]]], "", "", obj="O2"),
            num("m7u11s2m02", "y = 3x + 1 crosses the y-axis at y = ?", 1, "", "1.", obj="O2"),
            mcq("m7u11s2m03", "Is (1, 5) on y = 4x + 1?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O2"),
            num("m7u11s2m04", "On y = 2x + 3, y when x = 5?", 13, "", "13.", obj="O2"),
            mcq("m7u11s2m05", "Steeper: y = 2x or y = 6x?", [("y = 6x", True, ""), ("y = 2x", False, "")], "", "", obj="O2"),
            num("m7u11s2m06", "On y = 8 − 2x, y when x = 1?", 6, "", "6.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 11.3 Lines parallel to the axes
# =====================================================================================================
NOTES[(11, "11.3")] = L(
    H("Streets on a grid",
      "In a city built on a grid, every house on 'Avenue 3' has an x-coordinate of 3, whatever its y-coordinate.",
      "What do the points (3, 1), (3, 4), (3, −2) have in common? What line do they make? Try it before you read on."),
    R("Coordinates in four quadrants",
      "x is across (negative to the left), y is up (negative downwards).",
      qq=mcq("m7u11s3t01", "Which point lies on the x-axis?", [("(5, 0)", True, "y = 0 on the x-axis."), ("(0, 5)", False, "That is on the y-axis."), ("(5, 5)", False, "")], "", "(5, 0).")),
    I("Vertical lines: x = a",
      "Every point on a **vertical** line has the **same x-coordinate**. The line through (3, 1), (3, 4), (3, −2) is the line **x = 3**.",
      fig=CO([-5, 5], [-5, 5], lines=[{"x": 3, "label": "x = 3"}], points=[{"x": 3, "y": 1}, {"x": 3, "y": 4}, {"x": 3, "y": -2}]),
      then=["The y-axis itself is the line x = 0."]),
    I("Horizontal lines: y = b",
      "Every point on a **horizontal** line has the **same y-coordinate**. The line through (−4, −2), (0, −2), (5, −2) is **y = −2**.",
      fig=CO([-5, 5], [-5, 5], lines=[{"y": -2, "label": "y = −2"}]),
      then=["The x-axis is the line y = 0.",
            "Memory aid: **x = a** is vertical (it crosses the x-axis at a); **y = b** is horizontal (it crosses the y-axis at b)."]),
    Y("Which line?",
      mcq("m7u11s3t02", "The points (−1, 4), (2, 4), (6, 4) lie on the line …", [("y = 4", True, "All have y = 4."), ("x = 4", False, "x changes; y stays 4."), ("y = x + 4", False, "")], "Which coordinate stays the same?", "y = 4.")),
    M("How do I find or draw a line parallel to an axis?",
      "Look at a list of points: which coordinate stays the same?",
      "Same x → vertical line x = that value. Same y → horizontal line y = that value.",
      "To draw x = a, find a on the x-axis and draw straight up and down.",
      "To draw y = b, find b on the y-axis and draw straight across."),
    W("Naming a line",
      "A line passes through (−3, 5) and (−3, −1). What is its equation?",
      [("x is −3 both times", ""), ("vertical line", ""), ("x = −3", "")],
      "x = −3"),
    W("Where lines cross",
      "Where do x = 2 and y = −3 cross?",
      [("on x = 2 every point has x = 2", ""), ("on y = −3 every point has y = −3", ""), ("the crossing point is (2, −3)", "")],
      "(2, −3)"),
    W("A rectangle from four lines",
      "The lines x = 1, x = 5, y = 2 and y = 4 make a rectangle. Find its area.",
      [("width = 5 − 1 = 4", ""), ("height = 4 − 2 = 2", ""), ("area = 4 × 2 = 8 square units", "")],
      "8 square units",
      fig=CO([0, 6], [0, 5], lines=[{"x": 1}, {"x": 5}, {"y": 2}, {"y": 4}])),
    W("Which points are on a line?",
      "Which of (4, 0), (0, 4), (4, −7) are on x = 4?",
      [("x must be 4", ""), ("(4, 0) ✓, (0, 4) ✗, (4, −7) ✓", "")],
      "(4, 0) and (4, −7)"),
    Y("Crossing point",
      mcq("m7u11s3t03", "Where do y = 1 and x = −4 cross?", [("(−4, 1)", True, ""), ("(1, −4)", False, "x comes first."), ("(−4, −4)", False, "")], "", "")),
    ER("Mixing up x = and y =",
       "Draw the line x = 2.",
       ["Find 2 on the y-axis", "Draw a horizontal line across through it"],
       0,
       "x = 2 means every point has x-coordinate 2 – that is a VERTICAL line through 2 on the x-axis.",
       [("Find 2 on the x-axis", ""), ("Draw a vertical line through it", "")],
       "Find the first wrong line.", id="m7u11s3t04"),
    X("x = a is not horizontal",
      "x = a is vertical; y = b is horizontal. Check with two points."),
    T("Maps",
      "Lines of longitude are like x = a (north–south); lines of latitude are like y = b (east–west)."),
    K("What to remember",
      "x = a: vertical line, all points have x-coordinate a.",
      "y = b: horizontal line, all points have y-coordinate b.",
      "The axes are x = 0 (y-axis) and y = 0 (x-axis).",
      "x = a and y = b cross at (a, b)."),
    stops=[
        (0, mcq("m7u11s3k01", "Before you go on: (3, 1), (3, 4), (3, −2) make a … line.", [("vertical", True, "x stays 3."), ("horizontal", False, ""), ("sloping", False, "")], "", "")),
        (4, mcq("m7u11s3k02", "The y-axis is the line …", [("x = 0", True, ""), ("y = 0", False, "That is the x-axis.")], "", "")),
        (9, mcq("m7u11s3k03", "Where do x = −1 and y = 6 cross?", [("(−1, 6)", True, ""), ("(6, −1)", False, "")], "", "")),
        (14, mcq("m7u11s3k04", "Quick check: y = 5 is …", [("horizontal", True, ""), ("vertical", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u11s3r01", "x = 7 is a … line.", [("vertical", True, ""), ("horizontal", False, "")], "", "", obj="O3"),
            mcq("m7u11s3r02", "(2, −5), (−1, −5), (8, −5) lie on …", [("y = −5", True, ""), ("x = −5", False, "")], "", "", obj="O3"),
            mcq("m7u11s3r03", "(6, 0), (6, 3), (6, −9) lie on …", [("x = 6", True, ""), ("y = 6", False, "")], "", "", obj="O3"),
            mcq("m7u11s3r04", "Is (3, 8) on y = 3?", [("No", True, "Its y is 8."), ("Yes", False, "")], "", "", obj="O3"),
            mcq("m7u11s3r05", "The x-axis is …", [("y = 0", True, ""), ("x = 0", False, "")], "", "", obj="O3"),
            mcq("m7u11s3r06", "x = 4 and y = 2 cross at …", [("(4, 2)", True, ""), ("(2, 4)", False, "")], "", "", obj="O3"),
            num("m7u11s3r07", "What is the distance between the lines x = −2 and x = 5?", 7, "", "7.", obj="O3"),
            mcq("m7u11s3r08", "Which line is parallel to the x-axis?", [("y = −1", True, ""), ("x = −1", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m7u11s3p01", "Lines x = 0, x = 6, y = 0 and y = 3 make a rectangle. Area?", 18, "", "18.", obj="O3"),
            num("m7u11s3p02", "Lines x = −2, x = 3, y = −1 and y = 4 make a square. Side length?", 5, "", "5.", obj="O3"),
            mcq("m7u11s3p03", "A line passes through (5, 2) and is parallel to the y-axis. Its equation?", [("x = 5", True, ""), ("y = 2", False, ""), ("y = 5", False, "")], "", "", obj="O3"),
            mcq("m7u11s3p04", "Where does y = 3 meet y = x?", [("(3, 3)", True, ""), ("(0, 3)", False, "")], "", "", diff="H", obj="O3"),
            explain("m7u11s3p05", "Why is the equation of the y-axis x = 0?", [("every point on it has x-coordinate 0", ["x.?coordinate|x is 0|x = 0|all.*0"])], 1, "Every point on the y-axis, like (0, 3) or (0, −2), has an x-coordinate of 0.", "", obj="O3"),
            num("m7u11s3p06", "How many points with whole-number coordinates are on x = 2 between y = −3 and y = 3 inclusive?", 7, "", "y = −3 … 3: 7 points.", obj="O3"),
            mcq("m7u11s3p07", "Which line is NOT parallel to x = 1?", [("y = 1", True, ""), ("x = −4", False, ""), ("x = 0", False, "")], "", "", obj="O3"),
            num("m7u11s3p08", "A square has corners on x = 1, x = 4, y = 2 and y = b (b > 2). Find b.", 5, "", "Side 3 → b = 5.", obj="O3"),
        ],
        "adv": [
            num("m7u11s3a01", "* Advanced. The lines y = 1, x = 2 and y = x + 1 make a triangle. What is its area?", 2, "Find the three corners first.", "Corners (0, 1), (2, 1), (2, 3): base 2, height 2, area 2.", diff="VH", obj="O3"),
            mcq("m7u11s3a02", "* Advanced. A point is on both x = −3 and y = −3. It is also on …", [("y = x", True, ""), ("y = −x", False, ""), ("y = 0", False, "")], "", "", diff="H", obj="O3"),
            explain("m7u11s3a03", "* Advanced. Write equations of four lines that make a square of area 16 with one corner at (1, 1).", [("x = 1 and x = 5 (or −3)", ["x ?= ?(5|-3|−3)"]), ("y = 1 and y = 5 (or −3)", ["y ?= ?(5|-3|−3)"])], 2, "For example x = 1, x = 5, y = 1, y = 5.", "", diff="H", obj="O3"),
        ],
        "more": [
            mcq("m7u11s3m01", "y = −4 is …", [("horizontal", True, ""), ("vertical", False, "")], "", "", obj="O3"),
            mcq("m7u11s3m02", "(1, 9), (1, −9) lie on …", [("x = 1", True, ""), ("y = 1", False, "")], "", "", obj="O3"),
            mcq("m7u11s3m03", "x = 0 is the …", [("y-axis", True, ""), ("x-axis", False, "")], "", "", obj="O3"),
            mcq("m7u11s3m04", "y = −2 and x = 3 cross at …", [("(3, −2)", True, ""), ("(−2, 3)", False, "")], "", "", obj="O3"),
            num("m7u11s3m05", "Distance between y = 1 and y = 8?", 7, "", "7.", obj="O3"),
            mcq("m7u11s3m06", "Is (0, 0) on x = 0?", [("Yes", True, ""), ("No", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 11.4 Interpreting graphs
# =====================================================================================================
NOTES[(11, "11.4")] = L(
    H("Changing money",
      "Before a holiday, Ravi changes dollars into euros. The bank gives **€0.9 for every $1**.",
      "How many euros for $40? How could a graph help you change any amount quickly, in either direction? Try it before you read on.",
      fig=LG({"min": 0, "max": 100, "step": 10, "label": "Dollars ($)"}, {"min": 0, "max": 90, "step": 10, "label": "Euros (€)"}, [{"pts": [[0, 0], [100, 90]]}])),
    R("Reading scales",
      "Work out what one small square is worth before reading a value: if 5 squares make 10, each square is 2.",
      qq=num("m7u11s4t01", "On an axis, 10 small squares go from 0 to 50. What is each small square worth?", 5, "", "5.")),
    I("Conversion graphs",
      "A **conversion graph** changes one unit to another. At a fixed rate the two amounts are directly proportional, so the graph is a straight line through (0, 0): $0 = €0.",
      "To convert $40 to euros: find 40 on the dollars axis, go up to the line, then across to the euros axis: **€36**.",
      "To convert back, start on the euros axis and go across, then down.",
      "For amounts beyond the graph, use multiples: $400 = 10 × $40 = €360."),
    I("Real-life graphs",
      "Graphs can tell a story. On a **distance–time graph**: a line going up = moving away; a flat line = stopped; a line going down = coming back. A steeper line = faster.",
      fig=LG({"min": 0, "max": 60, "step": 10, "label": "Time (minutes)"}, {"min": 0, "max": 6, "step": 1, "label": "Distance from home (km)"}, [{"pts": [[0, 0], [20, 4], [30, 4], [60, 0]]}]),
      then=["Here someone cycles 4 km in 20 minutes, stops for 10 minutes, then takes 30 minutes to get home."]),
    Y("Convert",
      num("m7u11s4t02", "Use €0.9 = $1. How many euros is $70?", 63, "", "63.", errs=[(77.8, "Dollars to euros: × 0.9.")])),
    M("How do I read a real-life graph?",
      "Read the title, axes and units.",
      "Work out the value of one small square on each axis.",
      "Go from the given value to the line, then across (or down) to the other axis.",
      "Describe what each section means in context (rising, flat, falling, steep)."),
    W("Euros to dollars",
      "Using the graph, change €54 into dollars.",
      [("find 54 on the euros axis", ""), ("go across to the line, then down", ""), ("read 60 on the dollars axis", "")],
      "$60", check="60 × 0.9 = 54. ✓"),
    W("Beyond the graph",
      "Change $250 into euros using the graph (which only goes to $100).",
      [("$50 → €45", "read from the graph"), ("$250 = 5 × $50", ""), ("5 × €45 = €225", "")],
      "€225"),
    W("Story of a journey",
      "Using the distance–time graph: how fast did the cyclist ride home, in km per hour?",
      [("4 km in 30 minutes", "from 30 to 60 minutes"), ("30 minutes = half an hour", ""), ("4 ÷ 0.5 = 8 km/h", "")],
      "8 km/h"),
    W("Which section is fastest?",
      "Compare the ride out (4 km in 20 min) and back (4 km in 30 min).",
      [("out: steeper line", "less time for the same distance"), ("back: less steep", "")],
      "The ride out was faster"),
    Y("Read the story",
      mcq("m7u11s4t03", "On a distance–time graph, a horizontal section means …", [("stopped", True, "Time passes, distance doesn't change."), ("moving fast", False, ""), ("coming back", False, "")], "", "")),
    ER("Reading the scale wrong",
       "Each small square on the euros axis is €2. A point is 3 squares above 30.",
       ["3 squares = €3", "Value = 30 + 3 = €33"],
       0,
       "Each square is worth €2, so 3 squares = €6. Value = €36.",
       [("3 squares = 3 × 2 = €6", ""), ("Value = €36", "")],
       "Find the first wrong line.", id="m7u11s4t04"),
    X("Assuming each square is 1",
      "Always work out the scale first."),
    T("Real life",
      "Travel apps show exchange rates, and fitness watches draw distance–time graphs of your runs."),
    K("What to remember",
      "Directly proportional conversions, such as $ to €, give a straight line through (0, 0).",
      "Read across and down (or up and across) carefully using the scale.",
      "Use multiples for values beyond the graph.",
      "Distance–time: up = away, flat = stopped, down = back; steeper = faster."),
    stops=[
        (0, num("m7u11s4k01", "Before you go on: a bank gives €0.90 for every $1. How many euros does Ravi get for $40?", 36, "He gets 40 lots of €0.90.", "40 × 0.9 = 36: €36.")),
        (4, num("m7u11s4k02", "Use the graph: how many dollars ($) is €18?", 20, "Start at 18 on the euros axis. Go across to the line, then down.", "Across from €18 to the line, then down: $20. Check: 20 × 0.9 = 18.", errs=[(16.2, 'That is 18 × 0.9. Here you know the euros and look for the dollars.')], fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 60, 'step': 10, 'label': 'Dollars ($)'}, 'y': {'min': 0, 'max': 54, 'step': 2, 'label': 'Euros (€)'}, 'series': [{'pts': [[0, 0], [60, 54]], 'dots': False}]})),
        (9, num("m7u11s4k03", "Look at the graph. For how many minutes was the cyclist stopped?", 10, "When you stop, your distance from home stays the same. Where is the line flat?", "The line is flat from 20 to 30 minutes: 30 − 20 = 10.", errs=[(30, 'At 30 minutes the cyclist starts again. When did the stop begin?'), (20, 'At 20 minutes the stop begins. When does it end?')], fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 60, 'step': 10, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 6, 'step': 1, 'label': 'Distance from home (km)'}, 'series': [{'pts': [[0, 0], [20, 4], [30, 4], [60, 0]]}]})),
        (14, mcq("m7u11s4k04", "Quick check: what does a steeper line mean on a distance–time graph?", [("faster", True, ""), ("slower", False, "Think of two rides of 4 km: the steeper line takes less time."), ("the same speed for longer", False, "More time makes the line longer, not steeper.")], "", "A steeper line covers more distance in the same time.")),
    ],
    practice={
        "req": [
            num("m7u11s4r01", "Using €0.9 per $1: $10 = ? euros", 9, "", "9.", obj="O4"),
            num("m7u11s4r02", "Using €0.9 per $1: €45 = ? dollars", 50, "", "50.", obj="O4"),
            num("m7u11s4r03", "1 inch ≈ 2.5 cm. 8 inches ≈ ? cm", 20, "", "20.", obj="O4"),
            num("m7u11s4r04", "1 inch ≈ 2.5 cm. 35 cm ≈ ? inches", 14, "", "14.", obj="O4"),
            mcq("m7u11s4r05", "A conversion graph between kg and pounds passes through …", [("(0, 0)", True, ""), ("(0, 1)", False, "")], "", "", obj="O4"),
            num("m7u11s4r06", "10 small squares cover 0 to 20 kg. Each square = ? kg", 2, "", "2.", obj="O4"),
            mcq("m7u11s4r07", "A distance–time line going down means …", [("returning", True, ""), ("stopped", False, "")], "", "", obj="O4"),
            num("m7u11s4r08", "Using €0.9 per $1: $500 = ? euros", 450, "", "450.", obj="O4"),
        ],
        "prac": [
            num("m7u11s4p01", "A walker goes 6 km in 1.5 hours. Speed (km/h)?", 4, "", "4.", obj="O4"),
            num("m7u11s4p02", "8 km ≈ 5 miles. 40 km ≈ ? miles", 25, "", "25.", obj="O4"),
            num("m7u11s4p03", "8 km ≈ 5 miles. 35 miles ≈ ? km", 56, "", "56.", obj="O4"),
            mcq("m7u11s4p04", "A graph of temperature against time is flat from 2 pm to 4 pm. This means …", [("the temperature stayed the same", True, ""), ("it was very hot", False, "")], "", "", obj="O4"),
            explain("m7u11s4p05", "Explain how you could use a $–€ conversion graph that only goes up to $100 to change $730.", [("split into parts / multiples", ["split|multiple|7 ?×|× ?7|parts|100"]), ("add the parts", ["add|plus|total"])], 2, "Use $100 → €90 seven times (€630), then $30 → €27; total €657.", "", obj="O4"),
            num("m7u11s4p06", "A taxi graph: $2 at 0 km, $14 at 4 km. Cost per km ($)?", 3, "", "12 ÷ 4 = 3.", obj="O4"),
            mcq("m7u11s4p07", "Why doesn't the taxi graph start at (0, 0)?", [("There is a starting fee", True, ""), ("The graph is wrong", False, "")], "", "", obj="O4"),
            num("m7u11s4p08", "A car travels 120 km in 1 hour 30 minutes. Speed (km/h)?", 80, "", "80.", obj="O4"),
        ],
        "adv": [
            mcq("m7u11s4a01", "* Advanced. A bath fills, someone gets in, then the plug is pulled. Water depth graph: …", [("up, jump up, then down", True, ""), ("down, flat, up", False, "")], "", "", diff="H", obj="O4"),
            num("m7u11s4a02", "* Advanced. 0 °C = 32 °F and 100 °C = 212 °F (straight line). What is 50 °C in °F?", 122, "Halfway.", "122.", diff="VH", obj="O4"),
            explain("m7u11s4a03", "* Advanced. Sketch and describe the distance–time graph of: walk 2 km in 30 min, wait 15 min, bus 6 km further in 15 min.", [("slope up gently", ["gentl|slow|less steep"]), ("flat", ["flat|horizontal"]), ("steep up", ["steep|fast"])], 3, "Gentle line up to 2 km at 30 min, flat until 45 min, then a steep line up to 8 km at 60 min.", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m7u11s4m01", "Using €0.9 per $1: $30 = ? euros", 27, "", "27.", obj="O4"),
            num("m7u11s4m02", "Using €0.9 per $1: €72 = ? dollars", 80, "", "80.", obj="O4"),
            num("m7u11s4m03", "1 kg ≈ 2.2 lb. 5 kg ≈ ? lb", 11, "", "11.", obj="O4"),
            mcq("m7u11s4m04", "Flat line on a distance–time graph: …", [("stopped", True, ""), ("moving", False, "")], "", "", obj="O4"),
            num("m7u11s4m05", "5 squares = 25 units. 1 square = ?", 5, "", "5.", obj="O4"),
            num("m7u11s4m06", "A cyclist goes 15 km in 30 minutes. Speed (km/h)?", 30, "", "30.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): the line on a coordinate grid (with the given x or y drawn as a dashed line),
# plotted table values, horizontal and vertical lines, conversion graphs and distance–time graphs.
# Unit Test questions that ask for a value get a function machine instead (a graph would show the answer).
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
N_ = lambda t: float(t.replace("−", "-"))


def mc(e):
    """'3x − 5' → (3, -5); handles x/2, 10 − x, 6 − 2x, −x + 2"""
    e = e.replace(" ", "").replace("−", "-")
    m = _re.fullmatch(r"(-?\d*\.?\d*)x(?:/(\d+))?([+-]\d+\.?\d*)?", e)
    if m:
        k = m[1]; a = -1.0 if k == "-" else 1.0 if k == "" else float(k)
        if m[2]: a /= float(m[2])
        return a, float(m[3] or 0)
    m = _re.fullmatch(r"(-?\d+\.?\d*)([+-]\d*\.?\d*)x", e)
    if m: k = m[2]; return (-1.0 if k == "-" else 1.0 if k == "+" else float(k)), float(m[1])
    return None


def LINE(a, c, xv=None, yv=None, pts=None):
    xs = [0, 10] if xv is None or xv >= 0 else [xv - 2, 6]
    lo = min(0, *(a * x + c for x in (xs[0] - 1, xs[1])), *(yv,) if yv is not None else (0,)); hi = max(0, *(a * x + c for x in (xs[0] - 1, xs[1])), *(yv,) if yv is not None else (0,))
    f = {"kind": "coord", "x": [min(-1, xs[0]), xs[1]], "y": [int(lo) - 1, int(hi) + 2], "lines": [{"m": a, "c": c}]}
    if xv is not None: f["lines"].append({"x": xv, "dash": True, "col": "#8A94A6"})
    if yv is not None: f["lines"].append({"y": yv, "dash": True, "col": "#8A94A6"})
    if pts: f["points"] = [{"x": x, "y": y} for x, y in pts]
    return f


def _pic(q, test=False):
    p = q["prompt"]
    m = _re.match(r"^(?:On )?y = ([^.,]+?)[.,]? (?:Find )?y when x = (−?\d+)\??\.?$", p)
    if m and mc(m[1]):
        a, c = mc(m[1]); x = N_(m[2])
        return {"kind": "machine", "inp": m[2], "ops": [f"y = {m[1]}"], "out": "y"} if test else (LINE(a, c, xv=x), p)
    m = _re.match(r"^y = ([^.]+?)\. (?:Which x gives y = |x when y = )(−?\d+)\??$", p)
    if m and mc(m[1]):
        a, c = mc(m[1]); return {"kind": "machine", "inp": "x = ?", "ops": [f"y = {m[1]}"], "out": m[2]} if test else (LINE(a, c, yv=N_(m[2])), p)
    m = _re.match(r"^x: ([−\d, ]+); y: ([−\d, ]+)\. y = \?$", p)
    if m:
        xs = [N_(v) for v in m[1].split(",")]; ys = [N_(v) for v in m[2].split(",")]
        return {"kind": "coord", "x": [min(-1, min(xs)), max(xs) + 2], "y": [min(-1, int(min(ys)) - 1), int(max(ys)) + 2], "points": [{"x": a, "y": b} for a, b in zip(xs, ys)]}
    m = _re.search(r"(?:Is \(|Which point is NOT on )(?:(−?\d+), (−?\d+)\) on )?y = ([^?]+)\?", p)
    if m and mc(m[3]) and not test: a, c = mc(m[3]); return LINE(a, c)
    m = _re.search(r"Where does y = ([^ ]+(?: [+−] \d+)?) cross the (y|x)-axis", p) or _re.search(r"y = ([^ ]+(?: [+−] \d+)?) crosses the (y)-axis", p)
    if m and mc(m[1]) and not test: a, c = mc(m[1]); return LINE(a, c)
    m = _re.search(r"Distance between (?:the lines )?([xy]) = (−?\d+) and \1 = (−?\d+)|distance between the lines ([xy]) = (−?\d+) and \4 = (−?\d+)", p)
    if m:
        g = [x for x in m.groups() if x]; k, a, b = g[0], N_(g[1]), N_(g[2]); lo, hi = int(min(a, b, 0)) - 2, int(max(a, b, 0)) + 2
        return {"kind": "coord", "x": [lo, hi] if k == "x" else [-3, 3], "y": [lo, hi] if k == "y" else [-3, 3], "lines": [{k: a}, {k: b}]}
    return None


add_figs(NOTES, {
    "m7u11s3r06": {"kind": "coord", "x": [-1, 6], "y": [-1, 5], "lines": [{"x": 4}, {"y": 2}]},
    "m7u11s3r02": {"kind": "coord", "x": [-3, 9], "y": [-7, 2], "points": [{"x": 2, "y": -5}, {"x": -1, "y": -5}, {"x": 8, "y": -5}]},
    "m7u11s3r03": {"kind": "coord", "x": [-1, 8], "y": [-10, 4], "sy": 2, "points": [{"x": 6, "y": 0}, {"x": 6, "y": 3}, {"x": 6, "y": -9}]},
    "m7u11s3r04": {"kind": "coord", "x": [-1, 5], "y": [-1, 9], "lines": [{"y": 3}], "points": [{"x": 3, "y": 8, "l": "(3, 8)"}]},
    "m7u11s3p01": {"kind": "coord", "x": [-1, 8], "y": [-1, 5], "lines": [{"x": 0}, {"x": 6}, {"y": 0}, {"y": 3}]},
    "m7u11s3p02": {"kind": "coord", "x": [-4, 5], "y": [-3, 6], "lines": [{"x": -2}, {"x": 3}, {"y": -1}, {"y": 4}]},
    "m7u11s3p04": {"kind": "coord", "x": [-1, 6], "y": [-1, 6], "lines": [{"y": 3, "label": "y = 3"}, {"m": 1, "c": 0, "label": "y = x"}]},
    "m7u11s3p06": {"kind": "coord", "x": [-1, 5], "y": [-4, 4], "lines": [{"x": 2}]},
    "m7u11s3p08": {"kind": "coord", "x": [-1, 6], "y": [-1, 7], "lines": [{"x": 1}, {"x": 4}, {"y": 2}]},
    "m7u11s3a01": {"kind": "coord", "x": [-1, 5], "y": [-1, 5], "lines": [{"y": 1}, {"x": 2}, {"m": 1, "c": 1}]},
    "m7u11s3m04": {"kind": "coord", "x": [-1, 5], "y": [-4, 2], "lines": [{"y": -2}, {"x": 3}]},
    "m7u11s3m05": {"kind": "coord", "x": [-2, 3], "y": [-1, 10], "lines": [{"y": 1}, {"y": 8}]},
    "m7u11s2p02": {"kind": "coord", "x": [-1, 5], "y": [-2, 12], "sy": 2, "lines": [{"m": 2, "c": 1, "label": "A"}, {"m": 2, "c": -1, "label": "B"}, {"m": 3, "c": 1, "label": "C"}]},
    "m7u11s2p03": {"kind": "coord", "x": [-1, 5], "y": [-1, 14], "sy": 2, "points": [{"x": 0, "y": 1, "l": "(0, 1)"}], "segs": [[0, 1, 1, 1], [1, 1, 1, 4]]},
    "m7u11s2a02": {"kind": "coord", "x": [-1, 6], "y": [-3, 12], "sy": 2, "lines": [{"m": 1, "c": 6, "label": "y = x + 6"}, {"m": 3, "c": -2, "label": "y = 3x − 2"}]},
    "m7u11s2m05": {"kind": "coord", "x": [-1, 3], "y": [-1, 14], "sy": 2, "lines": [{"m": 2, "c": 0, "label": "y = 2x"}, {"m": 6, "c": 0, "label": "y = 6x"}]},
    "m7u11s4r01": {"kind": "linegraph", "x": {"min": 0, "max": 50, "step": 10, "label": "Dollars ($)"}, "y": {"min": 0, "max": 50, "step": 10, "label": "Euros (€)"}, "series": [{"pts": [[0, 0], [50, 45]], "dots": False}]},
    "m7u11s4r02": {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Dollars ($)"}, "y": {"min": 0, "max": 60, "step": 10, "label": "Euros (€)"}, "series": [{"pts": [[0, 0], [60, 54]], "dots": False}]},
    "m7u11s4r03": {"kind": "linegraph", "x": {"min": 0, "max": 10, "step": 1, "label": "Inches"}, "y": {"min": 0, "max": 25, "step": 5, "label": "cm"}, "series": [{"pts": [[0, 0], [10, 25]], "dots": False}]},
    "m7u11s4r04": {"kind": "linegraph", "x": {"min": 0, "max": 16, "step": 2, "label": "Inches"}, "y": {"min": 0, "max": 40, "step": 5, "label": "cm"}, "series": [{"pts": [[0, 0], [16, 40]], "dots": False}]},
    "m7u11s4r07": {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Time (min)"}, "y": {"min": 0, "max": 4, "step": 1, "label": "Distance from home (km)"}, "series": [{"pts": [[0, 0], [20, 3], [40, 3], [60, 0]], "dots": False}]},
    "m7u11s4p01": {"kind": "linegraph", "x": {"min": 0, "max": 2, "step": 0.5, "label": "Time (hours)"}, "y": {"min": 0, "max": 8, "step": 1, "label": "Distance (km)"}, "series": [{"pts": [[0, 0], [1.5, 6]], "dots": False}]},
    "m7u11s4p02": {"kind": "linegraph", "x": {"min": 0, "max": 48, "step": 8, "label": "km"}, "y": {"min": 0, "max": 30, "step": 5, "label": "miles"}, "series": [{"pts": [[0, 0], [48, 30]], "dots": False}]},
    "m7u11s4p03": {"kind": "linegraph", "x": {"min": 0, "max": 40, "step": 5, "label": "miles"}, "y": {"min": 0, "max": 64, "step": 8, "label": "km"}, "series": [{"pts": [[0, 0], [40, 64]], "dots": False}]},
    "m7u11s4p04": {"kind": "linegraph", "x": {"min": 12, "max": 18, "step": 1, "label": "Time (pm, hours)"}, "y": {"min": 0, "max": 30, "step": 5, "label": "Temperature (°C)"}, "series": [{"pts": [[12, 18], [14, 25], [16, 25], [18, 20]], "dots": False}]},
    "m7u11s4p06": {"kind": "linegraph", "x": {"min": 0, "max": 5, "step": 1, "label": "Distance (km)"}, "y": {"min": 0, "max": 16, "step": 2, "label": "Cost ($)"}, "series": [{"pts": [[0, 2], [4, 14]]}]},
    "m7u11s4p07": {"kind": "linegraph", "x": {"min": 0, "max": 5, "step": 1, "label": "Distance (km)"}, "y": {"min": 0, "max": 16, "step": 2, "label": "Cost ($)"}, "series": [{"pts": [[0, 2], [4, 14]], "dots": False}]},
    "m7u11s4p08": {"kind": "linegraph", "x": {"min": 0, "max": 2, "step": 0.5, "label": "Time (hours)"}, "y": {"min": 0, "max": 160, "step": 20, "label": "Distance (km)"}, "series": [{"pts": [[0, 0], [1.5, 120]], "dots": False}]},
    "m7u11s4a02": {"kind": "linegraph", "x": {"min": 0, "max": 100, "step": 10, "label": "°C"}, "y": {"min": 0, "max": 220, "step": 20, "label": "°F"}, "series": [{"pts": [[0, 32], [100, 212]]}]},
    "m7u11s4m01": {"kind": "linegraph", "x": {"min": 0, "max": 50, "step": 10, "label": "Dollars ($)"}, "y": {"min": 0, "max": 50, "step": 10, "label": "Euros (€)"}, "series": [{"pts": [[0, 0], [50, 45]], "dots": False}]},
    "m7u11s4m03": {"kind": "linegraph", "x": {"min": 0, "max": 10, "step": 1, "label": "kg"}, "y": {"min": 0, "max": 24, "step": 2, "label": "lb"}, "series": [{"pts": [[0, 0], [10, 22]], "dots": False}]},
    "m7u11s4m04": {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Time (min)"}, "y": {"min": 0, "max": 4, "step": 1, "label": "Distance (km)"}, "series": [{"pts": [[0, 0], [20, 3], [40, 3], [60, 4]], "dots": False}]},
    "m7u11s4m06": {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Time (min)"}, "y": {"min": 0, "max": 20, "step": 5, "label": "Distance (km)"}, "series": [{"pts": [[0, 0], [30, 15]], "dots": False}]},
    "m7u11s1p04": {"kind": "linegraph", "x": {"min": 0, "max": 10, "step": 2, "label": "Data (GB)"}, "y": {"min": 0, "max": 16, "step": 2, "label": "Cost ($)"}, "series": [{"pts": [[0, 10], [10, 15]], "dots": False}]},
    "m7u11s1a03": {"kind": "machine", "inp": "x visits", "ops": ["× 4", "+ 25"], "out": "y ($)"},
    "m7u11s1r05": {"kind": "machine", "inp": "x", "ops": ["× 6", "− 4"], "out": "y"},
    "m7u11s1m06": {"kind": "machine", "inp": "x", "ops": ["+ 1", "× 2"], "out": "y"},
    "m7u11s1a02": {"kind": "coord", "x": [-1, 8], "y": [-4, 24], "sy": 4, "lines": [{"m": 4, "c": -3, "label": "y = 4x − 3"}, {"m": 2, "c": 9, "label": "y = 2x + 9"}]},
})
auto_figs(NOTES, _pic)


def test_pic(q):
    r = _pic(q, test=True)
    if r is not None: return r
    p = q["prompt"]; MAC = lambda i, ops, o: {"kind": "machine", "inp": i, "ops": ops, "out": o}
    m = _re.search(r"point on y = ([^ ]+(?: [+−] \d+)?) where x = (−?\d+)", p)
    if m: return MAC(m[2], [f"y = {m[1]}"], "y")
    m = _re.search(r"rule '(\w+) by (\d+), then (add|subtract) (\d+)'", p)
    if m: return MAC("x", [("× " if m[1] == "multiply" else "÷ ") + m[2], ("+ " if m[3] == "add" else "− ") + m[4]], "y")
    m = _re.search(r"For (?:the function )?y = ([^,]+), (?:find y when x = (−?\d+)|find x when y = (−?\d+)|which input x gives the output y = (−?\d+))", p)
    if m: return MAC(m[2], [f"y = {m[1]}"], "y") if m[2] else MAC("x = ?", [f"y = {m[1]}"], m[3] or m[4])
    m = _re.search(r"pairs that fit y = ([^.]+)\.|points that lie on the line y = ([^.]+)\.|check whether \((\d+), (\d+)\) is on the line y = ([^.]+)\.|table of values for y = ([^ ]+(?: [+−] \d+)?) when", p)
    if m: e = next(x for x in (m[1], m[2], m[5], m[6]) if x); return MAC("x", [f"y = {e}"], "y")
    m = _re.search(r"difference between the lines x = (\d+) and y = (\d+)", p)
    if m: return {"kind": "coord", "x": [-1, 5], "y": [-1, 5], "lines": [{"x": int(m[1]), "label": f"x = {m[1]}"}, {"y": int(m[2]), "label": f"y = {m[2]}"}]}
    m = _re.search(r"lines x = (−?\d+), x = (−?\d+), y = (−?\d+) and y = (−?\d+) make a rectangle", p)
    if m: a, b, c, d = (N_(v) for v in m.groups()); return {"kind": "coord", "x": [int(min(a, b)) - 2, int(max(a, b)) + 2], "y": [int(min(c, d, 0)) - 1, int(max(c, d)) + 2], "lines": [{"x": a}, {"x": b}, {"y": c}, {"y": d}]}
    m = _re.search(r"table\? x: ([\d, ]+) → y: ([\d, ]+)", p)
    if m: xs = [int(v) for v in m[1].split(",")]; ys = [int(v) for v in m[2].split(",")]; return {"kind": "coord", "x": [-1, max(xs) + 2], "y": [-1, max(ys) + 2], "points": [{"x": a, "y": b} for a, b in zip(xs, ys)]}
    if _re.search(r"distance–time graph|distance from home", p):
        return {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "Time (min)"}, "y": {"min": 0, "max": 4, "step": 1, "label": "Distance from home (km)"}, "series": [{"pts": [[0, 0], [15, 2], [30, 2], [45, 4], [60, 0]], "dots": False}]}
    return None
