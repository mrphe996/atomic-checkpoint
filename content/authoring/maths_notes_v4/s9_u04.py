# -*- coding: utf-8 -*-
"""Stage 9 · Unit 4 Equations and inequalities – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr, ex

NOTES = {}
INEQ = lambda **k: dict({"kind": "ineq", "min": -5, "max": 5}, **k)


def xy(id, prompt, x, y, hint, reason, **kw):
    s = f"x = {x}, y = {y}"
    like = next(f"x = {a}, y = {b}" for a, b in ((2, 3), (5, 1), (7, 4), (10, 12)) if not {str(a), str(b)} & {str(x).strip("-−"), str(y).strip("-−")})   # an example that gives no part of the answer away (EXAMPLE-ANSWER-01)
    return short(id, prompt + f" Write it like {like}.", [s, rf"/^\s*x\s*=\s*{x}\s*[,;and ]+\s*y\s*=\s*{y}\s*$/".replace("-", "[-−]")], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 4.1 Constructing and solving equations
# =====================================================================================================
NOTES[(4, "4.1")] = L(
    H("Two phone plans",
      "Plan A costs **$20 a month plus $0.10 per minute**. Plan B costs **$8 a month plus $0.25 per minute**.",
      "For how many minutes do the two plans cost the same? Think about it before you read on."),
    R("Solving",
      "Do the same to both sides: 3x + 4 = 19 → 3x = 15 → x = 5.",
      qq=num("m9u04s1t01", "Solve 5x − 7 = 18.", 5, "", "5.")),
    I("Constructing an equation",
      "Let m be the minutes. Plan A: 20 + 0.1m. Plan B: 8 + 0.25m. Same cost: **20 + 0.1m = 8 + 0.25m**.",
      "Collect the unknown on the side with more of it: 12 = 0.15m, so **m = 80** minutes.",
      "Check: A = 20 + 8 = 28; B = 8 + 20 = 28 ✓."),
    I("Brackets and fractions",
      "Expand brackets first: 3(2x − 1) = 2(x + 7) → 6x − 3 = 2x + 14 → 4x = 17 → x = 4.25.",
      "Clear fractions by multiplying every term by the denominator(s): (x + 5)/3 = x − 1 → x + 5 = 3x − 3 → 8 = 2x → x = 4.",
      "With two fractions, multiply by a common multiple: x/2 + x/5 = 14 → (× 10) 5x + 2x = 140 → x = 20."),
    Y("Unknowns both sides",
      num("m9u04s1t02", "Solve 7x − 3 = 4x + 15.", 6, "", "6.")),
    M("How do I construct and solve an equation?",
      "Choose a letter for the unknown and write each quantity in terms of it.",
      "Form an equation from the facts (equal costs, a total, a perimeter …).",
      "Expand brackets, clear fractions, collect the unknown on one side.",
      "Solve, then check in the original problem."),
    W("Think of a number",
      "I think of a number, double it, add 3, then double the result. I get 58. What was my number?",
      [("2(2n + 3) = 58", ""), ("2n + 3 = 29", ""), ("n = 13", "")],
      "13"),
    W("Fractions",
      "Solve (2x − 1)/5 = (x + 4)/3.",
      [("× 15: 3(2x − 1) = 5(x + 4)", ""), ("6x − 3 = 5x + 20", ""), ("x = 23", "")],
      "23"),
    W("Geometry",
      "The angles of a triangle are x, 2x + 15 and 3x − 15. Find x.",
      [("6x = 180", "sum of angles"), ("x = 30", "")],
      "x = 30 (angles 30°, 75°, 75°)"),
    W("Negative solution",
      "Solve 4(x + 5) = x + 8.",
      [("4x + 20 = x + 8", ""), ("3x = −12", ""), ("x = −4", "")],
      "−4"),
    Y("Fraction",
      num("m9u04s1t03", "Solve (x + 7)/4 = 5.", 13, "", "13.")),
    ER("Only multiplied one term",
       "Solve x/3 + 2 = 6.",
       ["× 3: x + 2 = 18", "x = 16"],
       0,
       "Multiply EVERY term by 3: x + 6 = 18, so x = 12.",
       [("x + 6 = 18", ""), ("x = 12", "")],
       "Find the first wrong line.", id="m9u04s1t04"),
    X("Not multiplying every term",
      "When clearing fractions, multiply each term on both sides."),
    T("Real life",
      "Comparing phone, taxi or energy tariffs comes down to solving 'cost A = cost B'."),
    K("What to remember",
      "Define the letter; write the equation.",
      "Expand, clear fractions, collect terms.",
      "Do the same to both sides.",
      "Check in the original problem."),
    stops=[
        (0, num("m9u04s1k01", "Plan A costs $20 a month plus $0.10 a minute. Plan B costs $8 a month plus $0.25 a minute. For how many minutes do the two plans cost the same?", 80, "Let m be the minutes: 20 + 0.1m = 8 + 0.25m.", "12 = 0.15m, so m = 80.")),
        (4, num("m9u04s1k02", "Solve 3(2x − 1) = 2(x + 7).", 4.25, "", "")),
        (9, num("m9u04s1k03", "Solve x/2 + x/5 = 14.", 20, "", "")),
        (14, num("m9u04s1k04", "Quick check: solve 2x + 9 = 5x.", 3, "", "")),
    ],
    practice={
        "req": [
            num("m9u04s1r01", "Solve 9x + 2 = 5x + 22.", 5, "", "", obj="O1"),
            num("m9u04s1r02", "Solve 3(x − 4) = 15.", 9, "", "", obj="O1"),
            num("m9u04s1r03", "Solve 2(x + 1) = x + 10.", 8, "", "", obj="O1"),
            num("m9u04s1r04", "Solve x/4 − 3 = 2.", 20, "", "", obj="O1"),
            num("m9u04s1r05", "Solve (x − 2)/5 = 3.", 17, "", "", obj="O1"),
            num("m9u04s1r06", "Solve 6 − x = 2x − 9.", 5, "", "", obj="O1"),
            num("m9u04s1r07", "I think of a number, multiply by 4 and subtract 9 to get 31. Number?", 10, "", "", obj="O1"),
            num("m9u04s1r08", "Solve 5(2x − 3) = 3(x + 2).", 3, "", "", obj="O1"),
        ],
        "prac": [
            num("m9u04s1p01", "Solve (3x + 1)/2 = (x + 5)/3.", 1, "× 6: 9x + 3 = 2x + 10.", "", obj="O1"),
            num("m9u04s1p02", "Solve x/3 + x/4 = 7.", 12, "", "", obj="O1"),
            num("m9u04s1p03", "A rectangle is (2x + 1) by 5 and has area 65. x?", 6, "", "", obj="O1"),
            explain("m9u04s1p04", "Two gyms: Gym A $30 + $4 per visit, Gym B $12 + $7 per visit. Write and solve an equation for equal cost.", [("30 + 4v = 12 + 7v", ["30 ?\\+ ?4|4v ?\\+ ?30"]), ("v = 6", ["6"])], 2, "30 + 4v = 12 + 7v → 18 = 3v → v = 6 visits.", "", obj="O1"),
            num("m9u04s1p05", "Ages: Sam is 3 times Lea's age; in 6 years he'll be twice her age. Lea's age now?", 6, "3a + 6 = 2(a + 6).", "", obj="O1"),
            num("m9u04s1p06", "Solve 4 − 2(x − 3) = x + 1.", 3, "", "", obj="O1"),
            num("m9u04s1p07", "Consecutive integers n, n + 1, n + 2 add to 93. Smallest?", 30, "", "", obj="O1"),
            num("m9u04s1p08", "Solve 0.3x + 1.2 = 0.5x − 0.4.", 8, "", "", obj="O1"),
        ],
        "adv": [
            num("m9u04s1a01", "* Advanced. Solve 5/(x − 1) = 2.", 3.5, "5 = 2(x − 1).", "", diff="H", obj="O1"),
            num("m9u04s1a02", "* Advanced. Solve (x + 1)/2 − (x − 3)/5 = 4.", 9, "× 10: 5x + 5 − 2x + 6 = 40.", "≈ 9.67? check", diff="VH", obj="O1"),
            explain("m9u04s1a03", "* Advanced. Explain why 2(x + 3) = 2x + 5 has no solution.", [("2x + 6 = 2x + 5", ["2x ?\\+ ?6"]), ("6 = 5 impossible", ["6 ?= ?5|impossible|never|no value"])], 2, "Expanding gives 2x + 6 = 2x + 5, so 6 = 5, which is never true.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m9u04s1m01", "Solve 4x = x + 12.", 4, "", "", obj="O1"),
            num("m9u04s1m02", "Solve 2(x + 3) = 14.", 4, "", "", obj="O1"),
            num("m9u04s1m03", "Solve x/5 = 7.", 35, "", "", obj="O1"),
            num("m9u04s1m04", "Solve 3x − 1 = x + 7.", 4, "", "", obj="O1"),
            num("m9u04s1m05", "Solve (x + 1)/2 = 6.", 11, "", "", obj="O1"),
            num("m9u04s1m06", "Solve 10 − x = 4.", 6, "", "", obj="O1"),
        ],
    },
)
NOTES[(4, "4.1")]["practice"]["adv"][1] = num("m9u04s1a02", "* Advanced. Solve (x + 1)/2 − (x − 4)/5 = 4.", 9, "× 10: 5(x + 1) − 2(x − 4) = 40 → 3x + 13 = 40.", "9.", diff="VH", obj="O1")

# =====================================================================================================
# 4.2 Simultaneous equations
# =====================================================================================================
NOTES[(4, "4.2")] = L(
    H("Café order",
      "At a café, **2 juices and 3 muffins cost $13**, and **2 juices and 1 muffin cost $7**.",
      "Can you work out the price of each? Try it before you read on."),
    R("Substitution",
      "If y = 4, then 3x + y = 19 gives 3x = 15, x = 5.",
      qq=num("m9u04s2t01", "If x = 2, solve 5x + 2y = 18 for y.", 4, "", "4.")),
    I("Elimination",
      "**Simultaneous equations** are two equations with the same two unknowns that are both true at once.",
      "Café: 2j + 3m = 13 and 2j + m = 7. **Subtract** to eliminate j: 2m = 6, so m = 3. Substitute: 2j + 3 = 7, j = 2.",
      "If the coefficients are the same with **opposite signs**, **add** the equations instead. If no coefficients match, multiply one (or both) equations first.",
      table=[["Equations", "Action"], ["x + y = 10, x − y = 4", "add → 2x = 14"], ["3x + 2y = 16, x + 2y = 8", "subtract → 2x = 8"], ["2x + 3y = 13, x + y = 5", "× 2 second, then subtract"]]),
    I("Substitution",
      "If one equation gives a letter directly (y = 2x − 1), substitute it into the other: 3x + (2x − 1) = 14 → 5x = 15 → x = 3, y = 5.",
      "Always check the pair in BOTH original equations."),
    Y("Add",
      xy("m9u04s2t02", "Solve x + y = 9 and x − y = 3.", 6, 3, "Add them.", "x = 6, y = 3.")),
    M("How do I solve simultaneous equations?",
      "Label the equations (1) and (2).",
      "Make the coefficients of one letter equal (multiply if needed).",
      "Same signs → subtract; opposite signs → add. Solve for the remaining letter.",
      "Substitute back to find the other letter; check in both equations."),
    W("Multiply first",
      "Solve 3x + 2y = 12 and x + y = 5.",
      [("(2) × 2: 2x + 2y = 10", ""), ("(1) − new: x = 2", ""), ("y = 3", "")],
      "x = 2, y = 3"),
    W("Opposite signs",
      "Solve 4x − 3y = 5 and 2x + 3y = 13.",
      [("add: 6x = 18, x = 3", ""), ("2(3) + 3y = 13 → y = 7/3", "")],
      "x = 3, y = 7/3"),
    W("Substitution",
      "Solve y = x + 4 and 2x + y = 19.",
      [("2x + x + 4 = 19", ""), ("x = 5, y = 9", "")],
      "x = 5, y = 9"),
    W("Word problem",
      "The sum of two numbers is 37 and their difference is 13.",
      [("x + y = 37, x − y = 13", ""), ("2x = 50, x = 25, y = 12", "")],
      "25 and 12"),
    Y("Subtract",
      xy("m9u04s2t03", "Solve 2x + y = 11 and x + y = 7.", 4, 3, "", "")),
    ER("Subtracting a negative",
       "Solve 3x + 2y = 8 and 3x − 2y = 4 by subtracting.",
       ["(1) − (2): 0x + 0y = 4"],
       0,
       "2y − (−2y) = 4y, so 4y = 4 and y = 1. (Or add to eliminate y.) Then 3x = 6, x = 2.",
       [("(1) − (2): 4y = 4, y = 1", ""), ("x = 2", "")],
       "Find the first wrong line.", id="m9u04s2t04"),
    X("Sign slips when subtracting",
      "Subtracting a negative term adds it."),
    T("Real life",
      "Businesses use simultaneous equations to find break-even points and mix ingredients to a target."),
    K("What to remember",
      "Two equations, two unknowns.",
      "Elimination: match a coefficient, then add or subtract.",
      "Substitution when a letter is given directly.",
      "Check in both equations."),
    stops=[
        (0, mcq("m9u04s2k01", "At a café, 2 juices and 3 muffins cost $13. 2 juices and 1 muffin cost $7. How much is one muffin?", [("$3", True, ""), ("$2", False, "$2 is the price of a juice. How much more do 2 more muffins cost?")], "What is the difference between the two orders?", "The second order has 2 muffins fewer and costs 13 − 7 = 6 dollars less. So one muffin costs $3.")),
        (4, num("m9u04s2k02", "x + y = 10, x − y = 4. x?", 7, "", "")),
        (9, num("m9u04s2k03", "y = 2x − 1, 3x + y = 14. x?", 3, "", "")),
        (14, num("m9u04s2k04", "Quick check: x + y = 5, x = 1. y?", 4, "", "")),
    ],
    practice={
        "req": [
            xy("m9u04s2r01", "x + y = 12, x − y = 2.", 7, 5, "", "", obj="O2"),
            xy("m9u04s2r02", "2x + y = 9, x + y = 6.", 3, 3, "", "", obj="O2"),
            xy("m9u04s2r03", "x + 3y = 11, x + y = 5.", 2, 3, "", "", obj="O2"),
            xy("m9u04s2r04", "3x + y = 14, 3x − y = 10.", 4, 2, "", "", obj="O2"),
            xy("m9u04s2r05", "y = 3x, x + y = 8.", 2, 6, "", "", obj="O2"),
            xy("m9u04s2r06", "y = x − 1, 2x + y = 11.", 4, 3, "", "", obj="O2"),
            xy("m9u04s2r07", "x + 2y = 7, x − 2y = −1.", 3, 2, "", "", obj="O2"),
            num("m9u04s2r08", "Two numbers add to 50 and differ by 8. Larger?", 29, "", "", obj="O2"),
        ],
        "prac": [
            xy("m9u04s2p01", "2x + 3y = 13, x + y = 5.", 2, 3, "", "", obj="O2"),
            xy("m9u04s2p02", "5x − 2y = 4, 3x + y = 9.", 2, 3, "", "", obj="O2"),
            xy("m9u04s2p03", "4x + 3y = 1, 2x − y = 3.", 1, -1, "", "", obj="O2"),
            explain("m9u04s2p04", "3 adult and 2 child tickets cost $46; 1 adult and 2 child tickets cost $26. Explain how to find each price.", [("subtract: 2 adults = 20", ["subtract|2a ?= ?20|20"]), ("adult 10 child 8", ["10.*8|8.*10"])], 2, "Subtract: 2a = 20, a = $10; then 10 + 2c = 26, c = $8.", "", obj="O2"),
            xy("m9u04s2p05", "3x + 4y = 18, 2x + 3y = 13.", 2, 3, "× 2 and × 3.", "", obj="O2"),
            num("m9u04s2p06", "A farm has hens and goats: 30 heads, 84 legs. Goats?", 12, "h + g = 30, 2h + 4g = 84.", "", obj="O2"),
            xy("m9u04s2p07", "y = 2x + 1, y = 5x − 8.", 3, 7, "", "", obj="O2"),
            num("m9u04s2p08", "4 pens and 3 rulers cost $5.30; 2 pens and 3 rulers cost $3.70. Pen price ($)?", 0.8, "", "", obj="O2"),
        ],
        "adv": [
            xy("m9u04s2a01", "* Advanced. 3x − 2y = 1, 4x + 3y = 24.", 3, 4, "", "", diff="H", obj="O2"),
            num("m9u04s2a02", "* Advanced. A line y = mx + c passes through (1, 5) and (3, 11). Find c.", 2, "m + c = 5, 3m + c = 11.", "", diff="VH", obj="O2"),
            explain("m9u04s2a03", "* Advanced. Why do x + y = 4 and 2x + 2y = 10 have no solution?", [("2x + 2y = 8 vs 10", ["8|double|parallel|contradict"])], 1, "Doubling the first gives 2x + 2y = 8, which cannot also equal 10 – the lines are parallel.", "", diff="VH", obj="O2"),
        ],
        "more": [
            xy("m9u04s2m01", "x + y = 8, x − y = 2.", 5, 3, "", "", obj="O2"),
            xy("m9u04s2m02", "x + y = 7, x = 4.", 4, 3, "", "", obj="O2"),
            xy("m9u04s2m03", "2x + y = 10, y = 4.", 3, 4, "", "", obj="O2"),
            xy("m9u04s2m04", "x + y = 6, 2x + y = 8.", 2, 4, "", "", obj="O2"),
            xy("m9u04s2m05", "y = x, x + y = 10.", 5, 5, "", "", obj="O2"),
            num("m9u04s2m06", "Sum 20, difference 4. Smaller?", 8, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 4.3 Inequalities
# =====================================================================================================
NOTES[(4, "4.3")] = L(
    H("Lift limit",
      "A lift can carry at most **630 kg**. A delivery worker of 80 kg wants to take boxes of 25 kg each.",
      "How many boxes can she take? Why is the answer a range rather than one number? Think about it before you read on."),
    R("Inequality symbols",
      "< less than, ≤ less than or equal to, > greater than, ≥ greater than or equal to.",
      qq=mcq("m9u04s3t01", "'At most 630' is …", [("≤ 630", True, ""), ("< 630", False, "")], "", "")),
    I("Solving inequalities",
      "Solve like an equation: 80 + 25b ≤ 630 → 25b ≤ 550 → **b ≤ 22**. She can take up to 22 boxes.",
      "The **solution set** is every value that works. On a number line: open circle for < or >, closed circle for ≤ or ≥.",
      fig=INEQ(min=-2, max=6, a=2.5, dir="right")),
    I("Multiplying or dividing by a negative",
      "If you multiply or divide both sides by a **negative** number, **reverse** the inequality sign: −3x < 12 → x > −4.",
      "Check with a value: x = 0 satisfies −3(0) < 12 ✓ and 0 > −4 ✓.",
      "Double inequalities: −1 < 2x + 3 ≤ 9 → −4 < 2x ≤ 6 → −2 < x ≤ 3. Integer solutions: −1, 0, 1, 2, 3."),
    Y("Solve",
      mcq("m9u04s3t02", "Solve 4x − 3 > 7.", [("x > 2.5", True, ""), ("x < 2.5", False, ""), ("x > 1", False, "")], "", "")),
    M("How do I solve an inequality?",
      "Use inverse operations on both sides, as with an equation.",
      "If you multiply or divide by a negative number, reverse the sign.",
      "Write the solution set (and show it on a number line if asked).",
      "Check with a value inside the set."),
    W("Unknowns both sides",
      "Solve 5x + 2 ≤ 2x + 17.",
      [("3x ≤ 15", ""), ("x ≤ 5", "")],
      "x ≤ 5"),
    W("Negative coefficient",
      "Solve 7 − 2x ≥ 13.",
      [("−2x ≥ 6", ""), ("÷ −2, reverse: x ≤ −3", "")],
      "x ≤ −3"),
    W("Double inequality",
      "List the integers that satisfy −5 ≤ 3n + 1 < 10.",
      [("−6 ≤ 3n < 9", ""), ("−2 ≤ n < 3", ""), ("−2, −1, 0, 1, 2", "")],
      "−2, −1, 0, 1, 2"),
    W("Fractions",
      "Solve (x + 4)/3 > 2.",
      [("x + 4 > 6", ""), ("x > 2", "")],
      "x > 2"),
    Y("Reverse",
      mcq("m9u04s3t03", "Solve −4x < 20.", [("x > −5", True, ""), ("x < −5", False, "")], "", "")),
    ER("Forgot to reverse",
       "Solve 10 − 3x > 4.",
       ["−3x > −6", "x > 2"],
       1,
       "Dividing by −3 reverses the sign: x < 2. (Check: x = 0 gives 10 > 4 ✓.)",
       [("x < 2", "")],
       "Find the first wrong line.", id="m9u04s3t04"),
    X("Not reversing for negatives",
      "× or ÷ by a negative flips the sign."),
    T("Real life",
      "Weight limits, speed limits and budgets are inequalities, not equations."),
    K("What to remember",
      "Solve like equations.",
      "× or ÷ by a negative → reverse the sign.",
      "Open circle < >, closed ≤ ≥.",
      "Check with a value."),
    stops=[
        (0, num("m9u04s3k01", "A lift can carry at most 630 kg. A worker weighs 80 kg, and each box weighs 25 kg. What is the largest number of boxes she can take with her?", 22, "80 + 25b must not be more than 630.", "25b ≤ 550, so b ≤ 22.", errs=[(25, "That is 630 ÷ 25. The worker is in the lift, too.")])),
        (4, mcq("m9u04s3k02", "x ≤ 3 on a number line uses …", [("a closed circle", True, ""), ("an open circle", False, "")], "", "")),
        (9, mcq("m9u04s3k03", "−3x < 12 gives …", [("x > −4", True, ""), ("x < −4", False, "")], "", "")),
        (14, num("m9u04s3k04", "Quick check: largest integer with 2x < 9?", 4, "", "")),
    ],
    practice={
        "req": [
            mcq("m9u04s3r01", "Solve x + 5 > 9.", [("x > 4", True, ""), ("x < 4", False, "")], "", "", obj="O3"),
            mcq("m9u04s3r02", "Solve 3x ≤ 21.", [("x ≤ 7", True, ""), ("x ≥ 7", False, "")], "", "", obj="O3"),
            mcq("m9u04s3r03", "Solve 2x − 1 ≥ 9.", [("x ≥ 5", True, ""), ("x ≥ 4", False, "")], "", "", obj="O3"),
            mcq("m9u04s3r04", "Solve −x > 3.", [("x < −3", True, ""), ("x > −3", False, "")], "", "", obj="O3"),
            mcq("m9u04s3r05", "Solve 6x + 1 < 4x + 9.", [("x < 4", True, ""), ("x < 5", False, "")], "", "", obj="O3"),
            num("m9u04s3r06", "Smallest integer with 5x > 12?", 3, "", "", obj="O3"),
            num("m9u04s3r07", "Number of integers with −2 < n ≤ 3?", 5, "", "", obj="O3"),
            mcq("m9u04s3r08", "x/2 ≥ −1 gives …", [("x ≥ −2", True, ""), ("x ≤ −2", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            mcq("m9u04s3p01", "Solve 5 − 2x ≤ 11.", [("x ≥ −3", True, ""), ("x ≤ −3", False, "")], "", "", obj="O3"),
            mcq("m9u04s3p02", "Solve 3(x − 2) > x + 4.", [("x > 5", True, ""), ("x > 1", False, "")], "", "", obj="O3"),
            num("m9u04s3p03", "Sum of the integers with −3 ≤ 2n + 1 < 9?", 3, "−2 ≤ n < 4 → −2, −1, 0, 1, 2, 3.", "", obj="O3"),
            explain("m9u04s3p04", "Explain, with an example, why the inequality sign reverses when you divide by a negative number.", [("example", ["\\d"]), ("order flips", ["reverse|flip|swap|opposite|bigger.*smaller|smaller.*bigger"])], 2, "2 < 5 is true, but dividing both by −1 gives −2 and −5, and −2 > −5 – the order flips.", "", obj="O3"),
            num("m9u04s3p05", "A taxi costs $4 plus $2 per km. Budget $25. Maximum whole km?", 10, "4 + 2k ≤ 25.", "", obj="O3"),
            mcq("m9u04s3p06", "Solve (2x − 1)/3 < 5.", [("x < 8", True, ""), ("x < 3", False, "")], "", "", obj="O3"),
            mcq("m9u04s3p07", "Which value is in −1 < x ≤ 4?", [("4", True, ""), ("−1", False, "")], "", "", obj="O3"),
            num("m9u04s3p08", "Largest integer with 12 − 5x > −8?", 3, "x < 4.", "", obj="O3"),
        ],
        "adv": [
            mcq("m9u04s3a01", "* Advanced. Solve 1 − 4x ≥ 2x − 11.", [("x ≤ 2", True, ""), ("x ≥ 2", False, "")], "", "", diff="H", obj="O3"),
            num("m9u04s3a02", "* Advanced. How many integers satisfy both x > −3 and 2x − 1 ≤ 5?", 6, "−2 … 3.", "", diff="VH", obj="O3"),
            explain("m9u04s3a03", "* Advanced. The perimeter of a square with side (x + 2) is less than 30 and its side is positive. Find the range of x.", [("4(x + 2) < 30", ["4\\(x ?\\+ ?2\\)|4x ?\\+ ?8"]), ("−2 < x < 5.5", ["5\\.5"])], 2, "4(x + 2) < 30 → x < 5.5; side > 0 → x > −2. So −2 < x < 5.5.", "", diff="VH", obj="O3"),
        ],
        "more": [
            mcq("m9u04s3m01", "x − 2 < 5 →", [("x < 7", True, ""), ("x < 3", False, "")], "", "", obj="O3"),
            mcq("m9u04s3m02", "4x > 8 →", [("x > 2", True, ""), ("x < 2", False, "")], "", "", obj="O3"),
            mcq("m9u04s3m03", "−2x ≤ 6 →", [("x ≥ −3", True, ""), ("x ≤ −3", False, "")], "", "", obj="O3"),
            num("m9u04s3m04", "Largest integer with x < 3.2?", 3, "", "", obj="O3"),
            num("m9u04s3m05", "Smallest integer with x ≥ −1.5?", -1, "", "", obj="O3"),
            mcq("m9u04s3m06", "x ≥ 1 uses …", [("closed circle", True, ""), ("open circle", False, "")], "", "", obj="O3"),
        ],
    },
)

# ---- question pictures (Dec 2026): both sides of an equation as equal bars split into their terms, each equation of a pair
# as a bar with its total, bar models for the word problems, and number lines for the integer-counting inequalities
# (no solution set is drawn) ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
from maths_notes_v4.s8_u02 import _terms, MACH


def SIDES(*eqs):
    """one bar per side (or per equation, with its total); each bar is split into its terms and all bars are the same length"""
    rows = []
    for lab, expr, tot in eqs:
        t = _terms(expr) if "(" not in expr else [expr]
        rows.append(dict({"label": lab, "segs": [{"t": x, "w": 8 / len(t), **({"c": 1} if _re.fullmatch(r"[+−]? ?[\d.]+", x) else {})} for x in t]}, **({"total": tot} if tot else {})))
    return {"kind": "bars", "rows": rows}


def ILINE(lo, hi, marks=()):
    return {"kind": "numline", "min": lo, "max": hi, "step": 1, **({"marks": list(marks)} if marks else {})}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^Solve ([^=<>≤≥]+) = ([^=]+?)\.$", p)
    if m: return SIDES(("left side", m[1].strip(), None), ("right side", m[2].strip(), None))
    m = _re.match(r"^([^,=]+) = ([^,]+), ([^,=]+) = ([^.]+?)\. Write it like", p)
    if m and not m[1].strip() == "y" and not m[3].strip() in ("x", "y"):
        return SIDES(("equation 1", m[1].strip(), m[2].strip()), ("equation 2", m[3].strip(), m[4].strip()))
    m = _re.match(r"^Smallest integer with (\d)x > (\d+)\?$", p)
    if m: return ILINE(0, int(m[2]) // int(m[1]) + 3)
    m = _re.match(r"^(?:Largest|Smallest) integer with x [<≥] (−?[\d.]+)\?$", p)
    if m:
        v = float(m[1].replace("−", "-")); return {"kind": "numline", "min": int(v) - 3, "max": int(v) + 3, "step": 1, "marks": [v]}
    m = _re.match(r"^Number of integers with (−?\d+) < n ≤ (−?\d+)\?$", p)
    if m: return ILINE(int(m[1].replace("−", "-")) - 1, int(m[2].replace("−", "-")) + 1)
    return None


S = lambda t, w=1.5, c=None: dict({"t": t, "w": w}, **({"c": c} if c is not None else {}))
B = lambda *rows, note=None: dict({"kind": "bars", "rows": [dict({"label": l, "segs": s}, **({"total": t} if t else {})) for l, s, t in rows]}, **({"note": note} if note else {}))
add_figs(NOTES, {
    "m9u04s1r07": MACH("?", ["× 4", "− 9"], "31"),
    "m9u04s1p03": {"kind": "shape", "pts": [[0, 0], [7, 0], [7, 3], [0, 3]], "s": ["2x + 1", "5", "", ""], "right": [0, 1, 2, 3], "note": "area 65"},
    "m9u04s1p04": B(("Gym A", [S("$30", 2, 1), S("$4 × v", 4)], None), ("Gym B", [S("$12", 1, 1), S("$7 × v", 5)], None), note="v visits: when do they cost the same?"),
    "m9u04s1p05": B(("Lea now", [S("L")], None), ("Sam now", [S("L")] * 3, None), ("in 6 years", [S("Sam + 6", 3), S("= 2 × (Lea + 6)", 4, 1)], None)),
    "m9u04s1p07": B(("", [S("n", 2), S("n + 1", 2), S("n + 2", 2)], "93")),
    "m9u04s2r08": B(("larger", [S("smaller", 4), S("8", 1.5, 1)], None), ("smaller", [S("smaller", 4)], None), note="together: 50"),
    "m9u04s2m06": B(("larger", [S("smaller", 4), S("4", 1.5, 1)], None), ("smaller", [S("smaller", 4)], None), note="together: 20"),
    "m9u04s2p04": B(("3 adults + 2 children", [S("a")] * 3 + [S("c", 1.2, 1)] * 2, "$46"), ("1 adult + 2 children", [S("a")] + [S("c", 1.2, 1)] * 2, "$26")),
    "m9u04s2p06": B(("heads", [S("hens h", 3), S("goats g", 3, 1)], "30"), ("legs", [S("2 × h", 3), S("4 × g", 3, 1)], "84")),
    "m9u04s2p08": B(("4 pens + 3 rulers", [S("p")] * 4 + [S("r", 1.2, 1)] * 3, "$5.30"), ("2 pens + 3 rulers", [S("p")] * 2 + [S("r", 1.2, 1)] * 3, "$3.70")),
    "m9u04s3p05": B(("taxi", [S("$4", 1.5, 1), S("$2 for each km", 5)], "≤ $25")),
    "m9u04s3a02": ILINE(-4, 5), "m9u04s3p03": ILINE(-4, 5), "m9u04s3p08": ILINE(0, 6),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.match(r"^Solve (?:the simultaneous equations )?([^,=]+) = ([^,]+?)(?:,| and) ([^,=]+) = ([^.]+?)\.", p)
    if m: return _pic(dict(q, prompt=f"{m[1]} = {m[2]}, {m[3]} = {m[4]}. Write it like"))
    m = _re.search(r"Two numbers (?:add to|have sum) (\d+) and (?:differ by|difference) (\d+)", p)
    if m: return B(("larger", [S("smaller", 4), S(m[2], 1.5, 1)], None), ("smaller", [S("smaller", 4)], None), note=f"together: {m[1]}")
    m = _re.search(r"thinks of a number, multiplies it by (\d+) and (adds|subtracts) (\d+)\. The answer is (\d+)", p)
    if m: return MACH("?", [f"× {m[1]}", f"{'+' if m[2] == 'adds' else '−'} {m[3]}"], m[4])
    m = _re.search(r"integers that satisfy (−?\d+) ≤ n < (−?\d+)", p)
    if m: return ILINE(int(m[1].replace("−", "-")) - 1, int(m[2].replace("−", "-")) + 1)
    m = _re.match(r"^(?:Solve the inequality|x is an integer and) ([^≤≥<>]+) ([≤≥<>]) ([^.]+)\.", p)
    if m: return SIDES(("left side", m[1].strip(), None), ("right side", m[3].strip(), None))
    m = _re.search(r"Adult tickets cost \$(\d+) and child tickets \$(\d+)\. (\d+) tickets were sold for \$(\d+)", p)
    if m: return B(("tickets", [S("adults a", 3), S("children c", 3, 1)], m[3]), ("money", [S(f"${m[1]} × a", 3), S(f"${m[2]} × c", 3, 1)], f"${m[4]}"))
    m = _re.search(r"rectangle is (\d+) cm longer than it is wide\. Its perimeter is (\d+) cm", p)
    if m: return {"kind": "shape", "pts": [[0, 0], [7, 0], [7, 3], [0, 3]], "s": [f"w + {m[1]}", "w", "", ""], "right": [0, 1, 2, 3], "note": f"perimeter {m[2]} cm"}
    m = _re.search(r"at most (\d+) kg\. A trolley has mass (\d+) kg and each box has mass (\d+) kg", p)
    if m: return B(("lift load", [S(f"trolley {m[2]} kg", 2, 1), S(f"{m[3]} kg", 1)] + [S(f"{m[3]} kg", 1)] * 2 + [S("…", 1)], f"≤ {m[1]} kg"))
    m = _re.search(r"(?:A ticket costs|Tickets cost) \$?([\d.]+)(?: dollars)? each(?: plus a \$(\d+) booking fee| and there is a single booking fee of (\d+) dollars)?", p) or _re.search(r"A ticket costs ([\d.]+) dollars and there is a single booking fee of (\d+) dollars", p)
    if m:
        fee = m[2] if m.lastindex >= 2 and m[2] else (m[3] if m.lastindex >= 3 else None)
        if fee: return B(("cost", [S(f"fee {fee}", 1.5, 1), S(f"{m[1]} for each ticket", 5)], None))
    return _pic(q)


test_pic = _tpic
