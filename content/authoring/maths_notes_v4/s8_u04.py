# -*- coding: utf-8 -*-
"""Stage 8 · Unit 4 Decimals – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 4.1 Ordering decimals
# =====================================================================================================
NOTES[(4, "4.1")] = L(
    H("Winter temperatures",
      "Overnight temperatures in four cities: **−2.45 °C, −2.5 °C, −2.405 °C and −2.054 °C**.",
      "Which city was coldest? Which was warmest? Try it before you read on."),
    R("Comparing positive decimals",
      "Compare whole parts, then tenths, hundredths …: 8.518 < 8.56.",
      qq=mcq("m8u04s1t01", "Which is largest?", [("0.71", True, ""), ("0.7", False, ""), ("0.709", False, "")], "", "")),
    I("Negative decimals",
      "On a number line, numbers further left are smaller. For negatives, the one with the **larger size** is **further from zero** – and therefore **smaller**.",
      table=[["Temperature", "Size", "Position"], ["−2.5", "2.500", "furthest left (coldest)"], ["−2.45", "2.450", ""], ["−2.405", "2.405", ""], ["−2.054", "2.054", "closest to zero (warmest)"]],
      then=["Smallest to largest: **−2.5, −2.45, −2.405, −2.054**."]),
    I("Using =, ≠, < and >",
      "−3.4 < −3.04 (because 3.4 > 3.04, so −3.4 is further left).",
      "0.50 = 0.5, but −0.5 ≠ 0.5.",
      "Ordering mixed numbers: all negatives come before zero, all positives after."),
    Y("Negative compare",
      mcq("m8u04s1t02", "Which sign goes in the box? −6.1 ☐ −6.09", [("<", True, "6.10 > 6.09, so −6.1 is further left."), (">", False, "For negatives, the bigger size is smaller.")], "", "")),
    M("How do I order decimals including negatives?",
      "Split into negatives, zero and positives.",
      "For positives: compare place by place (fill zeros to the same length).",
      "For negatives: compare sizes – the biggest size is the smallest number.",
      "Write the final order and check with a number line."),
    W("Mixed list",
      "Order, smallest first: 0.3, −0.32, −0.302, 0.03.",
      [("negatives: −0.320 < −0.302", "bigger size is smaller"), ("positives: 0.03 < 0.3", ""), ("−0.32, −0.302, 0.03, 0.3", "")],
      "−0.32, −0.302, 0.03, 0.3"),
    W("Between two numbers",
      "Write a number between −1.7 and −1.8.",
      [("−1.8 < x < −1.7", ""), ("e.g. −1.75", "")],
      "−1.75"),
    W("Using symbols",
      "Write <, > or =: (a) −0.6 ☐ −0.60 (b) −4.12 ☐ −4.2",
      [("(a) same value → =", ""), ("(b) 4.12 < 4.20 so −4.12 > −4.2", "")],
      "(a) = (b) >"),
    W("Real context",
      "Golf scores relative to par: −3.5, −2.75, −3.25 (lower is better). Who won?",
      [("smallest number wins", ""), ("−3.5 < −3.25 < −2.75", "")],
      "−3.5"),
    Y("Order",
      mcq("m8u04s1t03", "Largest first: −1.2, −1.02, −1.22", [("−1.02, −1.2, −1.22", True, ""), ("−1.22, −1.2, −1.02", False, "That is smallest first.")], "", "")),
    ER("Treating negatives like positives",
       "Which is smaller: −0.8 or −0.75?",
       ["0.8 > 0.75", "so −0.8 > −0.75"],
       1,
       "For negatives, the larger size is FURTHER from zero, so −0.8 < −0.75.",
       [("so −0.8 < −0.75", "")],
       "Find the first wrong line.", id="m8u04s1t04"),
    X("Negatives reversed",
      "−5 is smaller than −4, so −0.8 is smaller than −0.75."),
    T("Thermometer",
      "Imagine a thermometer: colder temperatures (more negative) are lower down."),
    K("What to remember",
      "Compare decimals place by place.",
      "For negatives, the bigger size is the smaller number.",
      "Use =, ≠, <, > carefully.",
      "Sketch a number line if unsure."),
    stops=[
        (0, num("m8u04s1k01", "The overnight temperatures in four cities are −2.45 °C, −2.5 °C, −2.405 °C and −2.054 °C. Type the coldest temperature.", -2.5, "The coldest one is furthest below zero.", "−2.5 = −2.500 is further below zero than −2.450, −2.405 and −2.054.", errs=[(-2.054, "That one is closest to zero, so it is the warmest."), (-2.405, "More digits do not make it colder. Write all four numbers with 3 decimal places.")])),
        (4, mcq("m8u04s1k02", "Which is smaller: −3.9 or −3.85?", [("−3.9", True, ""), ("−3.85", False, "")], "", "")),
        (9, mcq("m8u04s1k03", "= or ≠? −2.30 ☐ −2.3", [("=", True, ""), ("≠", False, "")], "", "")),
        (14, num("m8u04s1k04", "Quick check: write a number halfway between −0.4 and −0.5.", -0.45, "", "−0.45.")),
    ],
    practice={
        "req": [
            mcq("m8u04s1r01", "−0.7 ☐ −0.71", [(">", True, ""), ("<", False, "")], "", "", obj="O1"),
            mcq("m8u04s1r02", "−5.03 ☐ −5.3", [(">", True, ""), ("<", False, "")], "", "", obj="O1"),
            mcq("m8u04s1r03", "Smallest first: −1.5, 1.05, −1.05", [("−1.5, −1.05, 1.05", True, ""), ("−1.05, −1.5, 1.05", False, "")], "", "", obj="O1"),
            num("m8u04s1r04", "Smallest of −0.09, −0.9, −0.099?", -0.9, "", "−0.9.", obj="O1"),
            num("m8u04s1r05", "Largest of −3.14, −3.4, −3.041?", -3.041, "", "−3.041.", obj="O1"),
            mcq("m8u04s1r06", "−2 ☐ −1.999", [("<", True, ""), (">", False, "")], "", "", obj="O1"),
            mcq("m8u04s1r07", "= or ≠? 0.70 ☐ 0.07", [("≠", True, ""), ("=", False, "")], "", "", obj="O1"),
            num("m8u04s1r08", "Write a number between −0.6 and −0.7 with 2 d.p.", -0.65, "", "e.g. −0.65.", tol=0.045, obj="O1"),
        ],
        "prac": [
            mcq("m8u04s1p01", "Smallest first: −0.25, 0.2, −0.205, −0.52", [("−0.52, −0.25, −0.205, 0.2", True, ""), ("−0.205, −0.25, −0.52, 0.2", False, "")], "", "", obj="O1"),
            num("m8u04s1p02", "How many of −1.1, −0.99, −1.01, −0.909 are less than −1?", 2, "", "−1.1 and −1.01.", obj="O1"),
            mcq("m8u04s1p03", "A diver is at −12.4 m, another at −12.04 m. Who is deeper?", [("the one at −12.4 m", True, ""), ("the one at −12.04 m", False, "")], "", "", obj="O1"),
            explain("m8u04s1p04", "Explain why −0.3 > −0.31.", [("−0.31 is further from zero / left", ["further|left|below|colder|bigger size"])], 1, "0.31 > 0.3, so −0.31 is further below zero; therefore −0.3 is greater.", "", obj="O1"),
            num("m8u04s1p05", "Find the number exactly halfway between −2.6 and −2.4.", -2.5, "", "−2.5.", obj="O1"),
            mcq("m8u04s1p06", "Which list is in order, largest first?", [("0.1, −0.01, −0.1, −1", True, ""), ("−1, −0.1, −0.01, 0.1", False, "")], "", "", obj="O1"),
            num("m8u04s1p07", "The difference between −1.25 and 0.75?", 2, "", "2.", obj="O1"),
            grid("m8u04s1p08", "True or false?", ["true", "false"], [("−4.5 < −4.05", "true"), ("−0.2 = −0.20", "true"), ("−7.1 > −7.01", "false")], "", "", obj="O1"),
        ],
        "adv": [
            num("m8u04s1a01", "* Advanced. How many numbers with 2 d.p. are strictly between −1.3 and −1.2?", 9, "", "−1.29 … −1.21.", diff="H", obj="O1"),
            mcq("m8u04s1a02", "* Advanced. a = −0.4, b = −0.04. Which is true?", [("a < b and a² > b²", True, "0.16 > 0.0016."), ("a > b", False, "")], "", "", diff="VH", obj="O1"),
            num("m8u04s1a03", "* Advanced. The mean of −2.4 and a number is −1.5. Find the number.", -0.6, "", "−0.6.", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m8u04s1m01", "−3.2 ☐ −3.12", [("<", True, ""), (">", False, "")], "", "", obj="O1"),
            num("m8u04s1m02", "Smallest of −0.5, −0.55, −0.505?", -0.55, "", "−0.55.", obj="O1"),
            num("m8u04s1m03", "Largest of −8.1, −8.01, −8.11?", -8.01, "", "−8.01.", obj="O1"),
            mcq("m8u04s1m04", "= or ≠? −1.50 ☐ −1.5", [("=", True, ""), ("≠", False, "")], "", "", obj="O1"),
            mcq("m8u04s1m05", "Colder: −0.9 °C or −0.85 °C?", [("−0.9", True, ""), ("−0.85", False, "")], "", "", obj="O1"),
            num("m8u04s1m06", "Halfway between −1 and −2?", -1.5, "", "−1.5.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 4.2 Multiplying decimals
# =====================================================================================================
NOTES[(4, "4.2")] = L(
    H("Carpet",
      "A rug costs **$18.75 per square metre**. A room is **3.6 m by 2.5 m**.",
      "Estimate the cost first, then think how to work it out exactly. Try it before you read on."),
    R("Decimal × whole number",
      "2.4 × 3: 24 × 3 = 72, one decimal place → 7.2.",
      qq=num("m8u04s2t01", "Work out 0.07 × 6.", 0.42, "", "0.42.")),
    I("Decimal × decimal",
      "Multiply without the decimal points, then count the **total** number of decimal places in the question.",
      table=[["Calculation", "Without points", "Decimal places", "Answer"], ["3.6 × 2.5", "36 × 25 = 900", "1 + 1 = 2", "9.00 = 9"], ["0.4 × 0.03", "4 × 3 = 12", "1 + 2 = 3", "0.012"], ["18.75 × 9", "1875 × 9 = 16 875", "2", "168.75"]],
      then=["Area = 9 m²; cost = **$168.75**. Estimate: 20 × 9 = 180. ✓"]),
    I("Why it works",
      "3.6 × 2.5 = (36 ÷ 10) × (25 ÷ 10) = 36 × 25 ÷ 100: two divisions by 10 → two decimal places.",
      "Multiplying a positive number by a number between 0 and 1 makes it smaller."),
    Y("Multiply",
      num("m8u04s2t02", "Work out 1.3 × 0.6.", 0.78, "13 × 6 = 78; 2 d.p.", "0.78.", errs=[(7.8, "Count 2 decimal places in total.")])),
    M("How do I multiply decimals?",
      "Estimate (round to 1 s.f.).",
      "Multiply the numbers as whole numbers.",
      "Count the total decimal places in both numbers; place the point.",
      "Compare with the estimate."),
    W("Written method",
      "Work out 4.73 × 2.6.",
      [("Estimate: 5 × 3 = 15", ""), ("473 × 26 = 12 298", "473 × 20 + 473 × 6 = 9460 + 2838"), ("2 + 1 = 3 d.p. → 12.298", "")],
      "12.298"),
    W("Small numbers",
      "Work out 0.05 × 0.008.",
      [("5 × 8 = 40", ""), ("2 + 3 = 5 d.p.", ""), ("0.000 40 = 0.0004", "")],
      "0.0004"),
    W("Using a known fact",
      "Given 37 × 54 = 1998, find 3.7 × 0.054.",
      [("1 + 3 = 4 d.p.", ""), ("0.1998", "")],
      "0.1998"),
    W("A real problem",
      "Petrol costs $1.42 per litre. A tank takes 38.5 litres. Cost?",
      [("Estimate: 1.4 × 40 = 56", ""), ("142 × 385 = 54 670", ""), ("2 + 1 = 3 d.p. → 54.670", ""), ("$54.67", "")],
      "$54.67"),
    Y("Known fact",
      num("m8u04s2t03", "Given 46 × 23 = 1058, work out 0.46 × 2.3.", 1.058, "3 d.p.", "1.058.", errs=[(10.58, "2 + 1 = 3 decimal places.")])),
    ER("Lining up the points",
       "Work out 0.3 × 0.2.",
       ["Line up the decimal points like addition", "0.3 × 0.2 = 0.6"],
       0,
       "Multiplication doesn't line up points. 3 × 2 = 6, and there are 2 decimal places: 0.06. (0.3 of 0.2 must be smaller than 0.2.)",
       [("3 × 2 = 6; 2 decimal places", ""), ("0.06", "")],
       "Find the first wrong line.", id="m8u04s2t04"),
    X("Counting only one number's decimal places",
      "Add the decimal places of BOTH numbers."),
    T("Estimate first",
      "An estimate shows at once if the point is in the wrong place."),
    K("What to remember",
      "Multiply as whole numbers, then count total decimal places.",
      "Estimate to check.",
      "A positive number × a number between 0 and 1 gets smaller.",
      "Use known facts to adjust the decimal point."),
    stops=[
        (0, num("m8u04s2k01", "Before you read on: estimate the carpet cost (20 × 9).", 180, "", "180.")),
        (4, num("m8u04s2k02", "Work out 0.9 × 0.7.", 0.63, "", "0.63.")),
        (9, num("m8u04s2k03", "Work out 2.5 × 1.2.", 3, "", "3.")),
        (14, num("m8u04s2k04", "Quick check: 0.2 × 0.02 = ?", 0.004, "", "0.004.")),
    ],
    practice={
        "req": [
            num("m8u04s2r01", "0.8 × 0.3 = ?", 0.24, "", "0.24.", obj="O2"),
            num("m8u04s2r02", "1.5 × 0.4 = ?", 0.6, "", "0.6.", obj="O2"),
            num("m8u04s2r03", "2.3 × 1.1 = ?", 2.53, "", "2.53.", obj="O2"),
            num("m8u04s2r04", "0.06 × 0.5 = ?", 0.03, "", "0.03.", obj="O2"),
            num("m8u04s2r05", "4.2 × 3.5 = ?", 14.7, "", "14.7.", obj="O2"),
            num("m8u04s2r06", "12.5 × 0.8 = ?", 10, "", "10.", obj="O2"),
            num("m8u04s2r07", "Given 18 × 24 = 432, find 1.8 × 2.4.", 4.32, "", "4.32.", obj="O2"),
            mcq("m8u04s2r08", "Best estimate of 6.83 × 0.48?", [("3.5", True, "7 × 0.5."), ("35", False, ""), ("0.35", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m8u04s2p01", "3.24 × 1.5 = ?", 4.86, "", "4.86.", obj="O2"),
            num("m8u04s2p02", "0.12 × 0.07 = ?", 0.0084, "", "0.0084.", obj="O2"),
            num("m8u04s2p03", "A room is 4.2 m by 3.75 m. Area (m²)?", 15.75, "", "15.75.", obj="O2"),
            num("m8u04s2p04", "Cheese costs $12.80 per kg. Cost of 0.35 kg ($)?", 4.48, "", "4.48.", obj="O2"),
            num("m8u04s2p05", "Given 125 × 64 = 8000, find 0.125 × 6.4.", 0.8, "", "0.800 = 0.8.", obj="O2"),
            explain("m8u04s2p06", "Explain why 0.6 × 0.4 is less than both 0.6 and 0.4.", [("multiplying by less than 1 makes smaller", ["less than 1|smaller|fraction|part"])], 1, "Each number is less than 1, so multiplying by it takes only part of the other: 0.24 is less than both.", "", obj="O2"),
            num("m8u04s2p07", "(0.3)² = ?", 0.09, "", "0.09.", obj="O2"),
            num("m8u04s2p08", "(1.2)³ = ?", 1.728, "", "1.728.", obj="O2"),
        ],
        "adv": [
            num("m8u04s2a01", "* Advanced. Given 2.7 × 3.4 = 9.18, find 27 × 0.034.", 0.918, "", "0.918.", diff="H", obj="O2"),
            num("m8u04s2a02", "* Advanced. A cuboid is 0.5 m × 0.4 m × 0.3 m. Volume (m³)?", 0.06, "", "0.06.", diff="H", obj="O2"),
            num("m8u04s2a03", "* Advanced. 0.2 × ☐ = 0.0014. Find ☐.", 0.007, "", "0.007.", diff="VH", obj="O2"),
        ],
        "more": [
            num("m8u04s2m01", "0.5 × 0.5 = ?", 0.25, "", "0.25.", obj="O2"),
            num("m8u04s2m02", "2.1 × 0.3 = ?", 0.63, "", "0.63.", obj="O2"),
            num("m8u04s2m03", "0.04 × 0.2 = ?", 0.008, "", "0.008.", obj="O2"),
            num("m8u04s2m04", "6.5 × 2.2 = ?", 14.3, "", "14.3.", obj="O2"),
            num("m8u04s2m05", "1.1 × 1.1 = ?", 1.21, "", "1.21.", obj="O2"),
            num("m8u04s2m06", "9 × 0.07 = ?", 0.63, "", "0.63.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 4.3 Dividing by decimals
# =====================================================================================================
NOTES[(4, "4.3")] = L(
    H("Ribbon pieces",
      "A craft shop has **5.67 m** of ribbon. Each bow needs **0.7 m**.",
      "How many bows can be made? Dividing by a decimal seems hard – how could you make it easier? Try it before you read on."),
    R("Short division",
      "56.7 ÷ 7: 56 ÷ 7 = 8, 7 ÷ 7 = 1 → 8.1.",
      qq=num("m8u04s3t01", "Work out 36.8 ÷ 4.", 9.2, "", "9.2.")),
    I("Make the divisor a whole number",
      "Multiply **both** numbers by the same power of 10 so the divisor becomes a whole number. The answer doesn't change (it is an **equivalent calculation**).",
      table=[["Calculation", "× 10 both", "Answer"], ["5.67 ÷ 0.7", "56.7 ÷ 7", "8.1"], ["2.4 ÷ 0.06", "× 100: 240 ÷ 6", "40"], ["0.45 ÷ 1.5", "4.5 ÷ 15", "0.3"]],
      then=["Think of it as a fraction: 5.67/0.7 = 56.7/7 – multiplying top and bottom by 10 keeps the value.",
            "So 8 full bows (8.1 means 8 whole bows and a little left over)."]),
    I("Size of the answer",
      "Dividing a positive number by a number between 0 and 1 makes it **bigger**: 3 ÷ 0.5 = 6 (there are 6 halves in 3).",
      "Dividing a positive number by a number bigger than 1 makes it smaller."),
    Y("Divide",
      num("m8u04s3t02", "Work out 8.4 ÷ 0.4.", 21, "× 10 both: 84 ÷ 4.", "21.", errs=[(2.1, "Multiply BOTH numbers by 10: 84 ÷ 4 = 21.")])),
    M("How do I divide by a decimal?",
      "Multiply the divisor by 10 or 100 to make it a whole number.",
      "Multiply the other number by the same amount.",
      "Divide (short division); keep the point in line.",
      "Check by multiplying back, and check the size."),
    W("Two decimal places",
      "Work out 1.56 ÷ 0.12.",
      [("× 100 both: 156 ÷ 12", ""), ("= 13", "")],
      "13", check="13 × 0.12 = 1.56. ✓"),
    W("Decimal answer",
      "Work out 7.35 ÷ 0.5.",
      [("× 10 both: 73.5 ÷ 5", ""), ("= 14.7", "")],
      "14.7"),
    W("A real problem",
      "How many 0.25 litre cups can be filled from a 3.8 litre jug?",
      [("3.8 ÷ 0.25 = 380 ÷ 25", "× 100 both"), ("= 15.2", ""), ("15 full cups", "context")],
      "15 cups"),
    W("Price per kg",
      "0.6 kg of cherries cost $4.32. Price per kg?",
      [("4.32 ÷ 0.6 = 43.2 ÷ 6", ""), ("= 7.2", "")],
      "$7.20 per kg"),
    Y("Two decimal places",
      num("m8u04s3t03", "Work out 0.84 ÷ 0.07.", 12, "× 100 both.", "84 ÷ 7 = 12.")),
    ER("Multiplying only one number",
       "Work out 6.3 ÷ 0.9.",
       ["Make 0.9 into 9", "6.3 ÷ 9 = 0.7"],
       0,
       "Both numbers must be multiplied by 10: 63 ÷ 9 = 7. (Dividing by 0.9 should give an answer bigger than 6.3.)",
       [("× 10 both: 63 ÷ 9", ""), ("= 7", "")],
       "Find the first wrong line.", id="m8u04s3t04"),
    X("Changing only the divisor",
      "Multiply BOTH numbers by the same power of 10."),
    T("Fractions help",
      "Write the division as a fraction and multiply top and bottom by 10 – it shows why the answer stays the same."),
    K("What to remember",
      "Multiply both numbers by 10 or 100 to make the divisor whole.",
      "Then use short division.",
      "A positive number ÷ a number between 0 and 1 gets bigger.",
      "Check by multiplying back."),
    stops=[
        (0, num("m8u04s3k01", "Before you read on: 5.67 ÷ 0.7 = ?", 8.1, "56.7 ÷ 7.", "8.1.")),
        (4, num("m8u04s3k02", "Work out 2.5 ÷ 0.5.", 5, "", "5.")),
        (9, num("m8u04s3k03", "Work out 0.36 ÷ 0.04.", 9, "", "9.")),
        (14, mcq("m8u04s3k04", "Quick check: 9 ÷ 0.3 is …", [("30", True, ""), ("3", False, ""), ("2.7", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u04s3r01", "6 ÷ 0.2 = ?", 30, "", "30.", obj="O3"),
            num("m8u04s3r02", "4.8 ÷ 0.6 = ?", 8, "", "8.", obj="O3"),
            num("m8u04s3r03", "0.72 ÷ 0.8 = ?", 0.9, "", "0.9.", obj="O3"),
            num("m8u04s3r04", "1.44 ÷ 0.12 = ?", 12, "", "12.", obj="O3"),
            num("m8u04s3r05", "15 ÷ 0.03 = ?", 500, "", "500.", obj="O3"),
            num("m8u04s3r06", "9.6 ÷ 1.2 = ?", 8, "", "8.", obj="O3"),
            num("m8u04s3r07", "3.5 ÷ 0.7 = ?", 5, "", "5.", obj="O3"),
            mcq("m8u04s3r08", "Which is equivalent to 2.46 ÷ 0.3?", [("24.6 ÷ 3", True, ""), ("2.46 ÷ 3", False, ""), ("246 ÷ 3", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m8u04s3p01", "17.1 ÷ 0.9 = ?", 19, "", "19.", obj="O3"),
            num("m8u04s3p02", "0.096 ÷ 0.08 = ?", 1.2, "", "1.2.", obj="O3"),
            num("m8u04s3p03", "A car uses 0.08 litres per km. How far on 30 litres (km)?", 375, "", "375.", obj="O3"),
            num("m8u04s3p04", "How many 0.15 kg portions from 4.5 kg?", 30, "", "30.", obj="O3"),
            num("m8u04s3p05", "2.4 m of fabric costs $15.36. Price per metre ($)?", 6.4, "", "6.40.", obj="O3"),
            explain("m8u04s3p06", "Explain why 4.5 ÷ 0.09 = 450 ÷ 9.", [("multiply both by 100", ["100|both"]), ("value unchanged", ["same|equivalent|unchanged|fraction"])], 2, "Multiplying both numbers by 100 gives an equivalent calculation (like an equivalent fraction), so the answer is the same: 50.", "", obj="O3"),
            num("m8u04s3p07", "Find ☐: ☐ ÷ 0.4 = 15.", 6, "", "6.", obj="O3"),
            num("m8u04s3p08", "Given 1.8 ÷ 0.6 = 3, work out 18 ÷ 0.06.", 300, "", "300.", obj="O3"),
        ],
        "adv": [
            num("m8u04s3a01", "* Advanced. A 0.75 m plank is cut into pieces of 0.06 m. How many whole pieces?", 12, "12.5.", "12.", diff="H", obj="O3"),
            num("m8u04s3a02", "* Advanced. (0.6 × 0.4) ÷ 0.08 = ?", 3, "", "0.24 ÷ 0.08 = 3.", diff="H", obj="O3"),
            num("m8u04s3a03", "* Advanced. A speed is 2.4 km in 0.15 hours. Speed (km/h)?", 16, "", "16.", diff="H", obj="O3"),
        ],
        "more": [
            num("m8u04s3m01", "8 ÷ 0.5 = ?", 16, "", "16.", obj="O3"),
            num("m8u04s3m02", "2.1 ÷ 0.3 = ?", 7, "", "7.", obj="O3"),
            num("m8u04s3m03", "0.48 ÷ 0.6 = ?", 0.8, "", "0.8.", obj="O3"),
            num("m8u04s3m04", "1.2 ÷ 0.04 = ?", 30, "", "30.", obj="O3"),
            num("m8u04s3m05", "5.5 ÷ 1.1 = ?", 5, "", "5.", obj="O3"),
            num("m8u04s3m06", "7.2 ÷ 0.8 = ?", 9, "", "9.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 4.4 Making decimal calculations easier
# =====================================================================================================
NOTES[(4, "4.4")] = L(
    H("Quick bill",
      "A school buys **25 calculators at $7.96** each. The office has no calculator to hand!",
      "How could you work out the total quickly in your head? Try it before you read on."),
    R("Compensation and pairs",
      "9 × 4.2 = 10 × 4.2 − 4.2 = 37.8; 0.25 × 4 = 1.",
      qq=num("m8u04s4t01", "Work out 0.5 × 3.7 × 2.", 3.7, "0.5 × 2 = 1.", "3.7.")),
    I("Strategies",
      table=[["Strategy", "Example"], ["round and adjust", "25 × 7.96 = 25 × 8 − 25 × 0.04 = 200 − 1 = 199"], ["factors", "3.6 × 15 = 3.6 × 3 × 5 = 10.8 × 5 = 54"], ["decimals as fractions", "0.25 × 7.2 = 7.2 ÷ 4 = 1.8"], ["distributive law", "4.7 × 6 + 4.7 × 4 = 4.7 × 10 = 47"], ["equivalent division", "4.8 ÷ 0.25 = 4.8 × 4 = 19.2"]],
      then=["The calculators cost **$199**."]),
    I("Order of operations",
      "Brackets and powers first: 2.5 + 0.5 × (1.2)² = 2.5 + 0.5 × 1.44 = 2.5 + 0.72 = 3.22.",
      "Look for numbers that make 1 or 10 when multiplied: 0.2 × 5, 0.125 × 8, 2.5 × 4."),
    Y("Round and adjust",
      num("m8u04s4t02", "Work out 30 × 4.99.", 149.7, "30 × 5 − 30 × 0.01.", "150 − 0.3 = 149.7.", errs=[(149.99, "Subtract 30 lots of 0.01.")])),
    M("How do I choose an easier method?",
      "Look for numbers close to a whole number or a round number.",
      "Look for pairs that multiply to 1, 10 or 100.",
      "Split a number into factors, or use 0.25 = 1/4, 0.5 = 1/2, 0.2 = 1/5.",
      "Remember the order of operations; estimate to check."),
    W("Factors",
      "Work out 2.8 × 25.",
      [("25 = 100 ÷ 4", ""), ("2.8 × 100 ÷ 4 = 280 ÷ 4", ""), ("= 70", "")],
      "70"),
    W("Distributive law",
      "Work out 3.6 × 8.5 + 3.6 × 1.5.",
      [("3.6 × (8.5 + 1.5)", "take out 3.6"), ("3.6 × 10 = 36", "")],
      "36"),
    W("Dividing by a quarter",
      "Work out 6.3 ÷ 0.25.",
      [("÷ 0.25 = × 4", "4 quarters in each whole"), ("6.3 × 4 = 25.2", "")],
      "25.2"),
    W("Pairs",
      "Work out 0.125 × 7.3 × 8.",
      [("0.125 × 8 = 1", ""), ("1 × 7.3 = 7.3", "")],
      "7.3"),
    Y("Pick a method",
      num("m8u04s4t03", "Work out 4.4 × 2.5.", 11, "× 10 ÷ 4.", "44 ÷ 4 = 11.")),
    ER("Adjusting the wrong amount",
       "Work out 15 × 5.98.",
       ["15 × 6 = 90", "5.98 is 0.02 less than 6, so subtract 0.02", "90 − 0.02 = 89.98"],
       1,
       "There are 15 lots of 0.02 to subtract: 15 × 0.02 = 0.3.",
       [("subtract 15 × 0.02 = 0.3", ""), ("90 − 0.3 = 89.7", "")],
       "Find the first wrong line.", id="m8u04s4t04"),
    X("Adjusting once",
      "When you round a number that is multiplied, adjust by the difference TIMES the multiplier."),
    T("Real life",
      "Shoppers estimate totals in their heads with these tricks: '3 at $4.99 is $15 minus 3 cents'."),
    K("What to remember",
      "Round and adjust (adjust by difference × multiplier).",
      "Use factors and pairs that make 1, 10, 100.",
      "0.25 = 1/4, 0.5 = 1/2, 0.2 = 1/5, 0.125 = 1/8.",
      "Use the distributive law and the order of operations."),
    stops=[
        (0, num("m8u04s4k01", "Before you read on: 25 × $7.96 = ?", 199, "25 × 8, then adjust.", "199.")),
        (4, num("m8u04s4k02", "Work out 0.2 × 4.6 × 5.", 4.6, "", "4.6.")),
        (9, num("m8u04s4k03", "Work out 5.2 ÷ 0.5.", 10.4, "", "10.4.")),
        (14, num("m8u04s4k04", "Quick check: 7.3 × 99 = ?", 722.7, "730 − 7.3.", "722.7.")),
    ],
    practice={
        "req": [
            num("m8u04s4r01", "Work out 20 × 3.99.", 79.8, "", "79.8.", obj="O4"),
            num("m8u04s4r02", "Work out 0.25 × 9.6.", 2.4, "", "2.4.", obj="O4"),
            num("m8u04s4r03", "Work out 1.6 × 25.", 40, "", "40.", obj="O4"),
            num("m8u04s4r04", "Work out 5.7 × 3 + 5.7 × 7.", 57, "", "57.", obj="O4"),
            num("m8u04s4r05", "Work out 3.3 ÷ 0.5.", 6.6, "", "6.6.", obj="O4"),
            num("m8u04s4r06", "Work out 2.5 × 7.1 × 4.", 71, "", "71.", obj="O4"),
            num("m8u04s4r07", "Work out 1 + 0.2 × 0.3.", 1.06, "", "1.06.", obj="O4"),
            num("m8u04s4r08", "Work out 4.2 ÷ 0.25.", 16.8, "", "16.8.", obj="O4"),
        ],
        "prac": [
            num("m8u04s4p01", "Work out 12 × 2.95.", 35.4, "", "36 − 0.6.", obj="O4"),
            num("m8u04s4p02", "Work out 0.125 × 56.", 7, "", "7.", obj="O4"),
            num("m8u04s4p03", "Work out 8.3 × 1.7 − 8.3 × 0.7.", 8.3, "", "8.3.", obj="O4"),
            num("m8u04s4p04", "Work out (0.4 + 0.6)² × 3.5.", 3.5, "", "3.5.", obj="O4"),
            num("m8u04s4p05", "Work out 7.2 × 15.", 108, "7.2 × 10 + 7.2 × 5.", "108.", obj="O4"),
            explain("m8u04s4p06", "Describe an easy way to work out 0.2 × 37.5.", [("÷ 5 / one fifth", ["÷ ?5|fifth|divide by 5|× 2 ÷ 10"]), ("7.5", ["7\\.5"])], 2, "0.2 = 1/5, so divide by 5: 37.5 ÷ 5 = 7.5 (or × 2 = 75, ÷ 10 = 7.5).", "", obj="O4"),
            num("m8u04s4p07", "Work out 19.99 × 4.", 79.96, "", "80 − 0.04.", obj="O4"),
            num("m8u04s4p08", "Work out 9.6 ÷ 0.125.", 76.8, "÷ 0.125 = × 8.", "76.8.", diff="H", obj="O4"),
        ],
        "adv": [
            num("m8u04s4a01", "* Advanced. Work out 2.4 × 1.25 × 0.8 × 5.", 12, "1.25 × 0.8 = 1.", "12.", diff="H", obj="O4"),
            num("m8u04s4a02", "* Advanced. Work out 3.7² − 3.7 × 2.7.", 3.7, "3.7(3.7 − 2.7).", "3.7.", diff="VH", obj="O4"),
            num("m8u04s4a03", "* Advanced. Work out 0.99 × 0.99 using (1 − 0.01)².", 0.9801, "1 − 0.02 + 0.0001.", "0.9801.", diff="VH", obj="O4"),
        ],
        "more": [
            num("m8u04s4m01", "10 × 2.99 = ?", 29.9, "", "29.9.", obj="O4"),
            num("m8u04s4m02", "0.5 × 8.8 = ?", 4.4, "", "4.4.", obj="O4"),
            num("m8u04s4m03", "4 × 6.3 × 0.25 = ?", 6.3, "", "6.3.", obj="O4"),
            num("m8u04s4m04", "1.2 ÷ 0.5 = ?", 2.4, "", "2.4.", obj="O4"),
            num("m8u04s4m05", "3.4 × 25 = ?", 85, "", "85.", obj="O4"),
            num("m8u04s4m06", "2.6 × 4 + 2.6 × 6 = ?", 26, "", "26.", obj="O4"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): a scaled number line (ends labelled, nothing marked) for ordering negative decimals; a grid
# method split by place value for decimal products (cells empty); a double number line for division ('how many b in a');
# area models for the distributive shortcuts; rectangles and cuboids for measures.
# =====================================================================================================
import re as _re
from decimal import Decimal as _D
from maths_notes_v4.kit4 import auto_figs, add_figs
_NUM = r"−?\d+(?:\.\d+)?"
_d = lambda t: _D(t.replace("−", "-"))
_s = lambda v: format(v.normalize(), "f").replace("-", "−") if v != 0 else "0"


def SCALE(nums):
    """number line from the tenth below the smallest to the tenth above the largest, ticks every 0.01 or 0.1, ends labelled"""
    lo, hi = min(nums), max(nums)
    unit = _D("0.1") if hi - lo >= _D("0.5") else _D("0.01")
    a = (lo / unit).to_integral_value(rounding="ROUND_FLOOR") - 1; b = (hi / unit).to_integral_value(rounding="ROUND_CEILING") + 1
    if b - a > 40: return None
    if unit == _D("0.01") and b - a > 12: unit = _D("0.1") if hi - lo >= _D("0.2") else unit
    a = (lo / unit).to_integral_value(rounding="ROUND_FLOOR") - 1; b = (hi / unit).to_integral_value(rounding="ROUND_CEILING") + 1
    every = 1 if b - a <= 8 else 5 if unit == _D("0.1") else 10
    return {"kind": "numline", "min": int(a), "max": int(b), "bare": True, "ticks": [[int(k), _s(k * unit) if k in (a, b) or k % every == 0 else ""] for k in range(int(a), int(b) + 1)]}


def _parts(x):
    """2.35 -> ['2', '0.3', '0.05'] (non-zero place-value parts)"""
    t = format(x.normalize(), "f"); ip, _, fp = t.partition("."); out = []
    for i, d in enumerate(ip):
        if d != "0": out.append(str(int(d) * 10 ** (len(ip) - 1 - i)))
    for i, d in enumerate(fp):
        if d != "0": out.append("0." + "0" * i + d)
    return out or ["0"]


def GRID(a, b):
    A, B = _parts(_d(a)), _parts(_d(b))
    if len(A) > 3 or len(B) > 2: return None
    return {"kind": "areamodel", "side": B, "top": A, "cells": [[""] * len(A) for _ in B]}


def HOW_MANY(a, b, unit=""):
    A, B = _d(a), _d(b); n = A / B
    if n > 400: return None
    mx = float(A) * 1.08
    z = "" if B / A < _D("0.12") else "0"   # the 0 label would sit on top of the first group's label
    return {"kind": "dnl", "max": mx, "top": [[0, z], [float(B), f"{b}{unit}"], [float(A), f"{a}{unit}"]], "bot": [[0, z], [float(B), "1"], [float(A), "?"]], "names": ["amount", "groups"]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    if _re.search(r"☐|Smallest|Largest|Colder|deeper|less than −1|largest first", p) and not _re.search(r"[×÷]", p):
        nums = [_d(x) for x in _re.findall(_NUM, p)]
        if len(nums) >= 2 and any(x < 0 for x in nums): return SCALE(nums)
    m = _re.match(rf"^(?:Work out )?({_NUM}) × ({_NUM})(?: = \?|\.)$", p)
    if m and "." in m[0][:-1]: return GRID(m[1], m[2])
    m = _re.match(rf"^(?:Work out )?({_NUM}) ÷ ({_NUM})(?: = \?|\.)$", p)
    if m and "." in m[2]: return HOW_MANY(m[1], m[2])
    m = _re.match(rf"^(?:Work out )?({_NUM}) × ({_NUM}) ([+−]) \1 × ({_NUM})(?: = \?|\.)$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2], f"{m[3]} {m[4]}"], "cells": [["", ""]]}
    m = _re.match(r"^(?:Work out )?(\d+) × (\d+\.(?:99|95))(?: = \?|\.)$", p) or _re.match(r"^(?:Work out )?(\d+\.(?:99|95)) × (\d+)\.$", p)
    if m:
        n, d = (m[1], m[2]) if "." in m[2] else (m[2], m[1]); r = _d(d).to_integral_value(rounding="ROUND_CEILING")
        return {"kind": "areamodel", "side": [n], "top": [_s(r), f"− {_s(r - _d(d))}"], "cells": [["", ""]]}
    return None


add_figs(NOTES, {
    "m8u04s2p03": {"kind": "shape", "pts": [[0, 0], [6, 0], [6, 4.5], [0, 4.5]], "s": ["4.2 m", "3.75 m", "", ""], "right": [0, 1, 2, 3]},
    "m8u04s2a02": {"kind": "solid", "solid": "cuboid", "labels": {"a": "0.5 m", "b": "0.4 m", "c": "0.3 m"}},
    "m8u04s2p04": {"kind": "dnl", "max": 1.1, "top": [[0, "$0"], [0.35, "?"], [1, "$12.80"]], "bot": [[0, "0 kg"], [0.35, "0.35 kg"], [1, "1 kg"]], "names": ["cost", "mass"]},
    "m8u04s3p03": HOW_MANY("30", "0.08", " l"), "m8u04s3p04": HOW_MANY("4.5", "0.15", " kg"), "m8u04s3a01": HOW_MANY("0.75", "0.06", " m"),
    "m8u04s3p05": {"kind": "dnl", "max": 2.6, "top": [[0, "$0"], [1, "?"], [2.4, "$15.36"]], "bot": [[0, "0 m"], [1, "1 m"], [2.4, "2.4 m"]], "names": ["cost", "fabric"]},
    "m8u04s3a03": {"kind": "dnl", "max": 1.1, "top": [[0, "0 km"], [0.15, "2.4 km"], [1, "?"]], "bot": [[0, "0 h"], [0.15, "0.15 h"], [1, "1 h"]], "names": ["distance", "time"]},
    "m8u04s1p05": SCALE([_D("-2.6"), _D("-2.4")]), "m8u04s1m06": SCALE([_D("-1"), _D("-2")]), "m8u04s1r08": SCALE([_D("-0.6"), _D("-0.7")]),
    "m8u04s1p07": {"kind": "numline", "min": -15, "max": 10, "bare": True, "ticks": [[-15, "−1.5"], [-10, "−1"], [-5, "−0.5"], [0, "0"], [5, "0.5"], [10, "1"]]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    if q.get("type") == "order" and q.get("items"):
        try: nums = [_d(str(x).replace(" m", "").replace(" cm", "").strip()) for x in q["items"]]
        except Exception: nums = []
        if len(nums) >= 2 and len({str(x) for x in q["items"]}) == len(nums) and all(_re.fullmatch(_NUM, str(x).strip()) for x in q["items"]): return SCALE(nums)
    m = _re.search(rf"({_NUM}) < ☐ < ({_NUM})|between ({_NUM}) and ({_NUM})|({_NUM}) ☐ ({_NUM})$|put ({_NUM}), ({_NUM}) and ({_NUM}) in order", p)
    if m: return SCALE([_d(x) for x in m.groups() if x])
    m = _re.search(r"Round ([\d.]+) correct to (\d) significant", p)
    if m:
        from maths_notes_v4.kit4 import round_line
        from math import floor, log10
        return round_line(m[1], _D(1).scaleb(floor(log10(float(m[1]))) - int(m[2]) + 1))
    m = _re.search(r"to work out ([\d.]+) ÷ ([\d.]+)\.", p)
    if m: return HOW_MANY(m[1], m[2])
    m = _re.search(r"travels (\d+) km in (\d+) hours", p)
    if m: return {"kind": "dnl", "max": float(m[2]) * 1.1, "top": [[0, "0 km"], [1, "?"], [float(m[2]), f"{m[1]} km"]], "bot": [[0, "0 h"], [1, "1 h"], [float(m[2]), f"{m[2]} h"]], "names": ["distance", "time"]}
    m = _re.search(r"you know ([\d.]+) × ([\d.]+) is about", p)
    if m: return GRID(m[1], m[2])
    m = _re.search(r"work out (\d\.99) × (\d+) mentally", p)
    if m: return _pic(dict(q, prompt=f"Work out {m[2]} × {m[1]}."))
    m = _re.search(r"One tile is ([\d.]+) m long\. How long is a row of (\d+) tiles", p)
    if m: return {"kind": "bars", "rows": [{"label": f"{m[2]} tiles", "segs": [{"t": f"{m[1]} m", "w": 1}] * min(int(m[2]), 10) + ([{"t": "…", "w": 1, "c": 1}] if int(m[2]) > 10 else [])}]}
    m = _re.search(r"Cheese costs \$([\d.]+) per kg\. How much does ([\d.]+) kg cost", p)
    if m: return {"kind": "dnl", "max": float(m[2]) * 1.1, "top": [[0, "$0"], [1, f"${m[1]}"], [float(m[2]), "?"]], "bot": [[0, "0 kg"], [1, "1 kg"], [float(m[2]), f"{m[2]} kg"]], "names": ["cost", "mass"]}
    m = _re.search(r"A ([\d.]+) kg bag of oranges costs ([\d  ]+) dong", p)
    if m: return {"kind": "dnl", "max": 1.1, "top": [[0, "0"], [float(m[1]), f"{m[2].strip()} dong"], [1, "?"]], "bot": [[0, "0 kg"], [float(m[1]), f"{m[1]} kg"], [1, "1 kg"]], "names": ["cost", "mass"]}
    m = _re.search(rf"Explain why ({_NUM}) ÷ ({_NUM}) =", p)
    if m: return HOW_MANY(m[1], m[2])
    m = _re.search(r"work out (\d+\.\d+) × (\d+) mentally", p)
    if m: return _pic(dict(q, prompt=f"Work out {m[2]} × {m[1]}."))
    m = _re.search(r"work out (\d+\.\d) × (99|101)\.", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": ["100", "− 1" if m[2] == "99" else "+ 1"], "cells": [["", ""]]}
    return None


test_pic = _tpic
