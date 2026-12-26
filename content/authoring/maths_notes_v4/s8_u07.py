# -*- coding: utf-8 -*-
"""Stage 8 · Unit 7 Fractions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SF = " Give your answer as a fraction in its simplest form or a mixed number."


def fr(id, prompt, n, d, hint, reason, errs=(), **kw):
    return num(id, prompt + SF, n / d, hint, reason, errs=[((v[0] / v[1]) if isinstance(v, tuple) else v, f) for v, f in errs], tol=1e-6, **kw)


# =====================================================================================================
# 7.1 Fractions and recurring decimals
# =====================================================================================================
NOTES[(7, "7.1")] = L(
    H("A never-ending answer",
      "Three friends share a $10 bill. A calculator shows **10 ÷ 3 = 3.333333333**.",
      "Does the 3 ever stop? Why do some fractions give decimals that end and others go on forever? Try it before you read on."),
    R("Fraction to decimal",
      "Divide the numerator by the denominator: 3/8 = 3 ÷ 8 = 0.375.",
      qq=num("m8u07s1t01", "Write 7/20 as a decimal.", 0.35, "", "0.35.")),
    I("Terminating and recurring decimals",
      "A **terminating** decimal ends: 3/8 = 0.375. A **recurring** decimal repeats forever: 1/3 = 0.333…, 2/11 = 0.181818…",
      "We show repeating digits with dots: 0.3̇ (one digit repeats), 0.1̇8̇ (the pair 18 repeats), 0.1̇42857̇ (the block 142857 repeats).",
      table=[["Fraction", "Decimal", "Type"], ["1/4", "0.25", "terminating"], ["2/3", "0.6̇", "recurring"], ["5/6", "0.83̇", "recurring"], ["7/11", "0.6̇3̇", "recurring"]]),
    I("Which fractions terminate?",
      "Write the fraction in its **simplest form**. If the denominator's only prime factors are **2 and/or 5**, the decimal terminates (because it can be made into tenths, hundredths, …). Any other prime factor (3, 7, 11, …) gives a recurring decimal.",
      "7/40: 40 = 2³ × 5 → terminates (0.175). 7/30: 30 = 2 × 3 × 5 → has a 3 → recurs (0.23̇)."),
    Y("Recurring",
      mcq("m8u07s1t02", "Which fraction gives a recurring decimal?", [("5/12", True, "12 = 2² × 3."), ("3/16", False, "16 = 2⁴."), ("7/25", False, "25 = 5².")], "Look at the prime factors of the denominator.", "")),
    M("How do I convert and classify?",
      "Simplify the fraction first.",
      "Find the prime factors of the denominator: only 2s and 5s → terminating.",
      "Divide the numerator by the denominator (short division, adding zeros).",
      "Stop when it ends or when a remainder repeats; mark the repeating digits with dots."),
    W("Short division",
      "Write 4/7 as a decimal.",
      [("4.000000 ÷ 7", ""), ("0.571428 then the remainders repeat", "remainders 4, 5, 1, 3, 2, 6, then 4 again"), ("0.5̇71428̇", "")],
      "0.5̇71428̇"),
    W("A mixed recurring decimal",
      "Write 1/6 as a decimal.",
      [("1 ÷ 6 = 0.1666…", ""), ("only the 6 repeats", ""), ("0.16̇", "")],
      "0.16̇"),
    W("Predicting",
      "Will 9/75 terminate?",
      [("simplify: 9/75 = 3/25", ""), ("25 = 5²", "only 5s"), ("yes: 3/25 = 0.12", "")],
      "Yes – 0.12"),
    W("Comparing",
      "Which is larger: 5/9 or 0.55?",
      [("5/9 = 0.555…", ""), ("0.5555… > 0.5500", "")],
      "5/9"),
    Y("Convert",
      num("m8u07s1t03", "Write 5/11 as a decimal (to 6 d.p.).", 0.454545, "0.4545…", "0.4̇5̇.", tol=0.000001)),
    ER("Judging by the unsimplified denominator",
       "Does 3/12 give a recurring decimal?",
       ["12 = 2² × 3 has a factor 3", "so it recurs"],
       0,
       "Simplify first: 3/12 = 1/4, and 4 = 2², so it terminates: 0.25.",
       [("3/12 = 1/4; 4 = 2²", ""), ("terminates: 0.25", "")],
       "Find the first wrong line.", id="m8u07s1t04"),
    X("Not simplifying first",
      "Always simplify before deciding: 6/15 = 2/5 = 0.4 terminates."),
    T("Real life",
      "Calculators round recurring decimals, so 10 ÷ 3 × 3 sometimes shows 9.999999."),
    K("What to remember",
      "Terminating decimals end; recurring decimals repeat.",
      "Dots mark the repeating digits.",
      "Simplest form denominator with only 2s and 5s → terminating.",
      "Use short division and watch for a repeated remainder."),
    stops=[
        (0, mcq("m8u07s1k01", "Before you go on: 10 ÷ 3 = 3.333… – the 3s …", [("go on forever", True, ""), ("stop after 9 digits", False, "The calculator just runs out of room.")], "", "")),
        (4, mcq("m8u07s1k02", "0.272727… is written …", [("0.2̇7̇", True, ""), ("0.27̇", False, "")], "", "")),
        (9, mcq("m8u07s1k03", "Does 11/80 terminate?", [("Yes – 80 = 2⁴ × 5", True, ""), ("No", False, "")], "", "")),
        (14, num("m8u07s1k04", "Quick check: 2/9 as a decimal (3 d.p.)?", 0.222, "", "0.2̇.", tol=0.0005)),
    ],
    practice={
        "req": [
            num("m8u07s1r01", "3/5 as a decimal?", 0.6, "", "0.6.", obj="O1"),
            num("m8u07s1r02", "7/8 as a decimal?", 0.875, "", "0.875.", obj="O1"),
            mcq("m8u07s1r03", "1/3 = …", [("0.3̇", True, ""), ("0.3", False, "")], "", "", obj="O1"),
            mcq("m8u07s1r04", "Which terminates?", [("9/20", True, ""), ("1/6", False, ""), ("2/7", False, "")], "", "", obj="O1"),
            mcq("m8u07s1r05", "Which recurs?", [("4/9", True, ""), ("3/8", False, "")], "", "", obj="O1"),
            mcq("m8u07s1r06", "0.4̇5̇ means …", [("0.454545…", True, ""), ("0.45555…", False, "")], "", "", obj="O1"),
            num("m8u07s1r07", "11/25 as a decimal?", 0.44, "", "0.44.", obj="O1"),
            mcq("m8u07s1r08", "5/6 = …", [("0.83̇", True, ""), ("0.8̇3̇", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m8u07s1p01", "3/7 to 6 d.p.?", 0.428571, "", "0.4̇28571̇.", tol=0.000001, obj="O1"),
            mcq("m8u07s1p02", "Does 21/56 terminate?", [("Yes – it is 3/8", True, ""), ("No – 56 has a 7", False, "Simplify first.")], "", "", obj="O1"),
            mcq("m8u07s1p03", "Largest: 0.6, 0.6̇, 0.66", [("0.6̇", True, "0.666…"), ("0.66", False, "")], "", "", obj="O1"),
            num("m8u07s1p04", "How many digits repeat in 1/7?", 6, "", "6 (142857).", obj="O1"),
            explain("m8u07s1p05", "Explain why 1/9 gives a recurring decimal.", [("9 = 3² / not only 2s and 5s", ["3|not.*2.*5|prime"]), ("remainder 1 repeats", ["remainder|repeat"])], 1, "9 = 3², which isn't made of 2s and 5s, so 1/9 can't be written in tenths, hundredths…; the remainder 1 keeps repeating: 0.1̇.", "", obj="O1"),
            num("m8u07s1p06", "What is the 20th decimal digit of 0.1̇4̇?", 4, "Even positions are 4.", "4.", obj="O1"),
            mcq("m8u07s1p07", "Which denominator always gives a terminating decimal (in simplest form)?", [("160", True, "2⁵ × 5."), ("150", False, "Has a 3."), ("140", False, "Has a 7.")], "", "", obj="O1"),
            num("m8u07s1p08", "7/12 to 4 d.p.?", 0.5833, "", "0.583̇.", tol=0.00005, obj="O1"),
        ],
        "adv": [
            fr("m8u07s1a01", "* Advanced. Write 0.4̇ as a fraction.", 4, 9, "x = 0.444…, 10x = 4.444…", "9x = 4 → 4/9.", diff="VH", obj="O1"),
            fr("m8u07s1a02", "* Advanced. Write 0.2̇7̇ as a fraction.", 3, 11, "100x − x.", "27/99 = 3/11.", diff="VH", obj="O1"),
            num("m8u07s1a03", "* Advanced. Smallest whole number n so that n/42 terminates (n > 0)?", 21, "Cancel the 3 and 7.", "21 → 1/2.", diff="VH", obj="O1"),
        ],
        "more": [
            num("m8u07s1m01", "1/8 as a decimal?", 0.125, "", "0.125.", obj="O1"),
            mcq("m8u07s1m02", "2/3 = …", [("0.6̇", True, ""), ("0.67", False, "")], "", "", obj="O1"),
            mcq("m8u07s1m03", "Terminates?", [("13/50", True, ""), ("1/15", False, "")], "", "", obj="O1"),
            num("m8u07s1m04", "9/40 as a decimal?", 0.225, "", "0.225.", obj="O1"),
            mcq("m8u07s1m05", "1/11 = …", [("0.0̇9̇", True, ""), ("0.1̇", False, "")], "", "", obj="O1"),
            mcq("m8u07s1m06", "Recurs?", [("1/12", True, ""), ("1/16", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 7.2 Ordering fractions
# =====================================================================================================
NOTES[(7, "7.2")] = L(
    H("Below sea level",
      "Three divers are at depths of **−2 3/4 m, −2 5/7 m and −2.7 m** relative to the surface.",
      "Who is deepest? Try it before you read on."),
    R("Common denominators",
      "To compare 3/4 and 5/7, use denominator 28: 21/28 and 20/28.",
      qq=mcq("m8u07s2t01", "Which is larger: 3/4 or 5/7?", [("3/4", True, ""), ("5/7", False, "")], "", "")),
    I("Positive and negative fractions",
      "Order positive fractions using a common denominator or decimals. For **negative** fractions, the one with the bigger size is further left (smaller).",
      table=[["Depth", "Size as decimal", "Order"], ["−2 3/4", "2.75", "deepest (smallest)"], ["−2 5/7", "2.714…", ""], ["−2.7", "2.7", "shallowest"]],
      then=["Smallest to largest: **−2 3/4, −2 5/7, −2.7**."]),
    I("Methods compared",
      "**Common denominator**: exact, best for 'nice' denominators. **Decimals**: quick with a calculator, but recurring decimals need care (5/7 ≈ 0.714). **Benchmarks** like 1/2 give a quick first sort."),
    Y("Negative",
      mcq("m8u07s2t02", "Which is smaller: −3/5 or −5/8?", [("−5/8", True, "5/8 = 0.625 > 0.6."), ("−3/5", False, "")], "", "")),
    M("How do I order fractions?",
      "Split into negatives and positives; change improper fractions to mixed numbers.",
      "Compare whole-number parts first.",
      "Compare the fraction parts using a common denominator or decimals.",
      "For negatives, reverse: the bigger size is smaller."),
    W("Positive fractions",
      "Order, smallest first: 5/6, 7/9, 3/4.",
      [("LCM of 6, 9, 4 = 36", ""), ("30/36, 28/36, 27/36", ""), ("3/4, 7/9, 5/6", "")],
      "3/4, 7/9, 5/6"),
    W("Mixed list",
      "Order, smallest first: −1/2, 2/5, −3/8, 0.45.",
      [("negatives: −0.5 < −0.375", ""), ("positives: 0.4 < 0.45", ""), ("−1/2, −3/8, 2/5, 0.45", "")],
      "−1/2, −3/8, 2/5, 0.45"),
    W("Improper fractions",
      "Order, largest first: 17/6, 2 4/5, 23/8.",
      [("2 5/6, 2 4/5, 2 7/8", ""), ("0.833…, 0.8, 0.875", ""), ("23/8, 17/6, 2 4/5", "")],
      "23/8, 17/6, 2 4/5"),
    W("Between",
      "Find a fraction between −2/3 and −3/5.",
      [("−0.666… and −0.6", ""), ("e.g. −0.63 = −63/100 or −19/30", "")],
      "−19/30"),
    Y("Order",
      mcq("m8u07s2t03", "Smallest first: 2/3, 5/8, 7/12", [("7/12, 5/8, 2/3", True, "14/24, 15/24, 16/24."), ("5/8, 7/12, 2/3", False, "")], "", "")),
    ER("Negatives the wrong way",
       "Which is smaller: −1/4 or −1/3?",
       ["1/4 < 1/3", "so −1/4 < −1/3"],
       1,
       "For negatives the inequality reverses: −1/3 is further from zero, so −1/3 < −1/4.",
       [("so −1/3 < −1/4", "")],
       "Find the first wrong line.", id="m8u07s2t04"),
    X("Forgetting to reverse",
      "Bigger size → more negative → smaller."),
    T("Number line",
      "A quick sketch with 0 and −1 marked helps place negative fractions."),
    K("What to remember",
      "Use common denominators or decimals.",
      "Change improper fractions to mixed numbers.",
      "For negatives, the bigger size is the smaller number.",
      "Choose the method that suits the numbers."),
    stops=[
        (0, num("m8u07s2k01", "Three divers are at −2 3/4 m, −2 5/7 m and −2.7 m. Type the depth of the deepest diver as a decimal.", -2.75, "3/4 = 0.75 and 5/7 is about 0.714.", "−2.75 is further below zero than −2.714… and −2.7.", errs=[(2.75, "The diver is below the surface, so the number is negative."), (-2.7, "That diver is closest to the surface.")])),
        (4, mcq("m8u07s2k02", "Larger: −2/9 or −1/4?", [("−2/9", True, "0.222 < 0.25."), ("−1/4", False, "")], "", "")),
        (9, mcq("m8u07s2k03", "Larger: 19/7 or 2 3/4?", [("2 3/4", True, "2.75 > 2.714."), ("19/7", False, "")], "", "")),
        (14, mcq("m8u07s2k04", "Quick check: −0.6 ☐ −2/3", [(">", True, ""), ("<", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u07s2r01", "Larger: 4/7 or 5/9?", [("4/7", True, "36/63 > 35/63."), ("5/9", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r02", "Smaller: −2/3 or −3/4?", [("−3/4", True, ""), ("−2/3", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r03", "Smallest first: 1/2, 3/7, 4/9", [("3/7, 4/9, 1/2", True, ""), ("1/2, 4/9, 3/7", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r04", "Largest: 7/3, 2.3, 2 2/5", [("2 2/5", True, "2.4."), ("7/3", False, "2.333…")], "", "", obj="O2"),
            mcq("m8u07s2r05", "−0.25 ☐ −1/5", [("<", True, ""), (">", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r06", "Smallest first: −1/2, 1/3, −1/3", [("−1/2, −1/3, 1/3", True, ""), ("−1/3, −1/2, 1/3", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r07", "Larger: 5/12 or 0.4?", [("5/12", True, "0.416…"), ("0.4", False, "")], "", "", obj="O2"),
            mcq("m8u07s2r08", "Which is between 1/2 and 3/4?", [("5/8", True, ""), ("7/8", False, ""), ("3/8", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            mcq("m8u07s2p01", "Smallest first: −1 2/5, −1.35, −1 3/8", [("−1 2/5, −1 3/8, −1.35", True, "−1.4, −1.375, −1.35."), ("−1.35, −1 3/8, −1 2/5", False, "")], "", "", obj="O2"),
            mcq("m8u07s2p02", "Largest first: 11/15, 0.7, 13/18", [("11/15, 13/18, 0.7", True, "0.733, 0.722, 0.7."), ("13/18, 11/15, 0.7", False, "")], "", "", obj="O2"),
            fr("m8u07s2p03", "Find the fraction halfway between 2/5 and 3/5.", 1, 2, "", "1/2.", obj="O2"),
            explain("m8u07s2p04", "Give one advantage of comparing fractions by converting to decimals and one disadvantage.", [("quick / calculator", ["quick|easy|calculator"]), ("recurring / rounding", ["recurring|round|approximat|exact"])], 2, "Advantage: quick, especially with a calculator. Disadvantage: recurring decimals must be rounded, so close values can be confused.", "", obj="O2"),
            mcq("m8u07s2p05", "Which is closest to −1?", [("−9/10", True, ""), ("−5/6", False, ""), ("−4/5", False, "")], "", "", obj="O2"),
            mcq("m8u07s2p06", "a = −3/7, b = −0.43. Which is true?", [("a > b", True, "−0.4286 > −0.43."), ("a < b", False, "")], "", "", diff="H", obj="O2"),
            num("m8u07s2p07", "How many of 3/8, −1/2, 0.4, −0.35, 2/9 are greater than −0.4?", 4, "", "All except −1/2.", obj="O2"),
            mcq("m8u07s2p08", "Largest: 9/4, 2 1/5, 2.24", [("9/4", True, "2.25."), ("2.24", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            mcq("m8u07s2a01", "* Advanced. Order: 1/2, 2/3, 3/4, 4/5 … what happens to n/(n + 1) as n grows?", [("gets bigger, closer to 1", True, ""), ("gets smaller", False, "")], "", "", diff="H", obj="O2"),
            mcq("m8u07s2a02", "* Advanced. Which is larger: 2023/2024 or 2024/2025?", [("2024/2025", True, "Closer to 1."), ("2023/2024", False, "")], "", "", diff="VH", obj="O2"),
            fr("m8u07s2a03", "* Advanced. Find the fraction exactly halfway between −1/3 and −1/4.", -7, 24, "", "−7/24.", diff="H", obj="O2"),
        ],
        "more": [
            mcq("m8u07s2m01", "Larger: 2/3 or 3/5?", [("2/3", True, ""), ("3/5", False, "")], "", "", obj="O2"),
            mcq("m8u07s2m02", "Smaller: −4/5 or −3/4?", [("−4/5", True, ""), ("−3/4", False, "")], "", "", obj="O2"),
            mcq("m8u07s2m03", "Larger: 0.3 or 2/7?", [("0.3", True, ""), ("2/7", False, "")], "", "", obj="O2"),
            mcq("m8u07s2m04", "Smallest: −1/2, −0.45, −5/9", [("−5/9", True, ""), ("−1/2", False, "")], "", "", obj="O2"),
            mcq("m8u07s2m05", "Largest: 13/4, 3.2, 3 1/3", [("3 1/3", True, ""), ("13/4", False, "")], "", "", obj="O2"),
            mcq("m8u07s2m06", "Larger: 5/11 or 4/9?", [("5/11", True, "0.4545 > 0.4444."), ("4/9", False, "")], "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 7.3 Subtracting mixed numbers
# =====================================================================================================
NOTES[(7, "7.3")] = L(
    H("Timber",
      "A builder has a plank **5 1/4 m** long and cuts off **2 2/3 m**.",
      "How much is left? The fraction part 1/4 is smaller than 2/3 – how do you deal with that? Try it before you read on."),
    R("Common denominators",
      "1/4 − 1/6 = 3/12 − 2/12 = 1/12.",
      qq=fr("m8u07s3t01", "Work out 5/6 − 1/4.", 7, 12, "", "10/12 − 3/12 = 7/12.")),
    I("Method 1: improper fractions",
      table=[["Step", "5 1/4 − 2 2/3"], ["improper fractions", "21/4 − 8/3"], ["common denominator", "63/12 − 32/12"], ["subtract", "31/12"], ["mixed number", "2 7/12"]],
      then=["The builder has **2 7/12 m** left."]),
    I("Method 2: regrouping",
      "Subtract wholes, then fractions – if the first fraction is too small, **exchange one whole** for fractions:",
      "5 1/4 − 2 2/3 = 5 3/12 − 2 8/12 → 4 15/12 − 2 8/12 = **2 7/12**.",
      "Estimate first: 5 − 3 = 2 and 5 − 2 = 3, so the answer is between 2 and 3."),
    Y("Subtract",
      fr("m8u07s3t02", "Work out 4 1/3 − 1 3/4.", 31, 12, "4/12 < 9/12 – regroup.", "2 7/12.", errs=[((37, 12), "Regroup: you can't take 9/12 from 4/12.")])),
    M("How do I subtract mixed numbers?",
      "Estimate with whole numbers.",
      "Either change both to improper fractions, or keep wholes and fractions separate.",
      "Use a common denominator; if the first fraction is smaller, exchange a whole.",
      "Simplify; check by adding back."),
    W("No regrouping",
      "Work out 6 5/6 − 2 1/4.",
      [("6 − 2 = 4", ""), ("10/12 − 3/12 = 7/12", ""), ("4 7/12", "")],
      "4 7/12"),
    W("Regrouping",
      "Work out 7 1/5 − 3 1/2.",
      [("7 2/10 − 3 5/10", ""), ("6 12/10 − 3 5/10", "exchange 1 whole = 10/10"), ("3 7/10", "")],
      "3 7/10", check="3 7/10 + 3 1/2 = 6 12/10 = 7 1/5. ✓"),
    W("From a whole number",
      "Work out 5 − 1 5/8.",
      [("4 8/8 − 1 5/8", ""), ("3 3/8", "")],
      "3 3/8"),
    W("Negative answer",
      "Work out 1 1/2 − 2 3/4.",
      [("3/2 − 11/4 = 6/4 − 11/4", ""), ("= −5/4 = −1 1/4", "")],
      "−1 1/4"),
    Y("From a whole",
      fr("m8u07s3t03", "Work out 4 − 2 2/9.", 16, 9, "", "1 7/9.")),
    ER("Subtracting the wrong way round",
       "Work out 3 1/5 − 1 3/5.",
       ["3 − 1 = 2", "3/5 − 1/5 = 2/5", "Answer: 2 2/5"],
       1,
       "The fractions must be taken in order: 1/5 − 3/5. It's too small, so regroup: 2 6/5 − 1 3/5 = 1 3/5.",
       [("regroup: 2 6/5 − 1 3/5", ""), ("Answer: 1 3/5", "")],
       "Find the first wrong line.", id="m8u07s3t04"),
    X("Swapping the fractions",
      "Never reverse the fractions to make the subtraction work – regroup instead."),
    T("Check by adding",
      "Answer + the number you subtracted should give the first number."),
    K("What to remember",
      "Use improper fractions or regrouping.",
      "Common denominator first.",
      "Exchange one whole when the first fraction is smaller.",
      "Estimate and check by adding."),
    stops=[
        (0, fr("m8u07s3k01", "Before you go on: 5 1/4 − 2 2/3 = ?", 31, 12, "", "2 7/12.")),
        (4, fr("m8u07s3k02", "Work out 3 3/4 − 1 1/4.", 5, 2, "", "2 1/2.")),
        (9, fr("m8u07s3k03", "Work out 6 1/6 − 2 1/2.", 11, 3, "", "3 2/3.")),
        (14, fr("m8u07s3k04", "Quick check: 2 − 3/7 = ?", 11, 7, "", "1 4/7.")),
    ],
    practice={
        "req": [
            fr("m8u07s3r01", "5 3/4 − 2 1/3 = ?", 41, 12, "", "3 5/12.", obj="O3"),
            fr("m8u07s3r02", "4 1/2 − 1 2/3 = ?", 17, 6, "", "2 5/6.", obj="O3"),
            fr("m8u07s3r03", "7 − 2 3/5 = ?", 22, 5, "", "4 2/5.", obj="O3"),
            fr("m8u07s3r04", "3 1/8 − 1 1/2 = ?", 13, 8, "", "1 5/8.", obj="O3"),
            fr("m8u07s3r05", "6 2/5 − 3 3/4 = ?", 53, 20, "", "2 13/20.", obj="O3"),
            fr("m8u07s3r06", "2 1/3 − 1 5/6 = ?", 1, 2, "", "1/2.", obj="O3"),
            fr("m8u07s3r07", "A 3 1/2 litre jug; 1 3/4 litres poured out. Left?", 7, 4, "", "1 3/4.", obj="O3"),
            fr("m8u07s3r08", "8 1/10 − 5 1/2 = ?", 13, 5, "", "2 3/5.", obj="O3"),
        ],
        "prac": [
            fr("m8u07s3p01", "5 2/9 − 2 5/6 = ?", 43, 18, "", "2 7/18.", obj="O3"),
            fr("m8u07s3p02", "10 − 3 4/7 − 2 1/2 = ?", 55, 14, "", "3 13/14.", obj="O3"),
            fr("m8u07s3p03", "A 6 1/4 km walk; 3 5/6 km done. How far left?", 29, 12, "", "2 5/12 km.", obj="O3"),
            fr("m8u07s3p04", "1 2/3 − 3 1/4 = ?", -19, 12, "", "−1 7/12.", obj="O3"),
            explain("m8u07s3p05", "Explain how to work out 4 1/6 − 1 2/3 by regrouping.", [("4 1/6 = 3 7/6", ["3 ?7/6|exchange|regroup"]), ("2 1/2", ["2 ?1/2|5/2|2 ?3/6"])], 2, "Write 1 2/3 as 1 4/6. 1/6 < 4/6, so exchange: 3 7/6 − 1 4/6 = 2 3/6 = 2 1/2.", "", obj="O3"),
            fr("m8u07s3p06", "Find ☐: ☐ + 2 3/8 = 5 1/4.", 23, 8, "", "2 7/8.", obj="O3"),
            fr("m8u07s3p07", "Difference between 3 4/5 and 1 9/10?", 19, 10, "", "1 9/10.", obj="O3"),
            fr("m8u07s3p08", "9 3/10 − 4 3/4 = ?", 91, 20, "", "4 11/20.", obj="O3"),
        ],
        "adv": [
            fr("m8u07s3a01", "* Advanced. A rope is 12 m. Pieces of 3 2/3 m and 4 3/4 m are cut. Left?", 43, 12, "", "3 7/12 m.", diff="H", obj="O3"),
            fr("m8u07s3a02", "* Advanced. x + 2 5/6 = 1 1/4. Find x.", -19, 12, "", "−1 7/12.", diff="H", obj="O3"),
            fr("m8u07s3a03", "* Advanced. The perimeter of a triangle is 10 m; two sides are 3 1/3 m and 2 7/8 m. Third side?", 91, 24, "", "3 19/24 m.", diff="H", obj="O3"),
        ],
        "more": [
            fr("m8u07s3m01", "3 1/2 − 1 1/4 = ?", 9, 4, "", "2 1/4.", obj="O3"),
            fr("m8u07s3m02", "5 1/3 − 2 2/3 = ?", 8, 3, "", "2 2/3.", obj="O3"),
            fr("m8u07s3m03", "4 − 1 1/5 = ?", 14, 5, "", "2 4/5.", obj="O3"),
            fr("m8u07s3m04", "2 1/4 − 1 5/8 = ?", 5, 8, "", "5/8.", obj="O3"),
            fr("m8u07s3m05", "6 1/2 − 4 2/3 = ?", 11, 6, "", "1 5/6.", obj="O3"),
            fr("m8u07s3m06", "7 3/10 − 2 4/5 = ?", 9, 2, "", "4 1/2.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 7.4 Multiplying an integer by a mixed number
# =====================================================================================================
NOTES[(7, "7.4")] = L(
    H("Recipe for a crowd",
      "A recipe needs **2 3/4 cups** of flour. You are making it **6 times** for a school fair.",
      "How many cups do you need? Try it before you read on."),
    R("Integer × fraction",
      "6 × 3/4 = 18/4 = 4 1/2.",
      qq=fr("m8u07s4t01", "Work out 5 × 2/3.", 10, 3, "", "3 1/3.")),
    I("Method 1: partitioning",
      "Split the mixed number into its whole and fraction parts and multiply each:",
      table=[["Part", "Working"], ["6 × 2", "12"], ["6 × 3/4", "18/4 = 4 1/2"], ["total", "12 + 4 1/2 = 16 1/2"]],
      then=["You need **16 1/2 cups**."]),
    I("Method 2: improper fractions",
      "6 × 2 3/4 = 6 × 11/4 = 66/4 = 33/2 = **16 1/2**. Cancel before multiplying to keep numbers small: 6/1 × 11/4 → 3/1 × 11/2 = 33/2.",
      "Estimate: 6 × 3 = 18, a bit more than the answer, since 2 3/4 < 3."),
    Y("Partition",
      fr("m8u07s4t02", "Work out 4 × 3 1/6.", 38, 3, "4 × 3 + 4 × 1/6.", "12 + 2/3 = 12 2/3.")),
    M("How do I multiply an integer by a mixed number?",
      "Estimate by rounding the mixed number.",
      "Partition: integer × whole part + integer × fraction part.",
      "Or change to an improper fraction, cancel and multiply.",
      "Simplify and write as a mixed number."),
    W("Partitioning",
      "Work out 8 × 4 3/10.",
      [("8 × 4 = 32", ""), ("8 × 3/10 = 24/10 = 2 2/5", ""), ("34 2/5", "")],
      "34 2/5"),
    W("Improper fractions",
      "Work out 9 × 1 5/6.",
      [("9 × 11/6", ""), ("cancel 9 and 6 by 3: 3 × 11/2", ""), ("33/2 = 16 1/2", "")],
      "16 1/2"),
    W("A real problem",
      "A train journey takes 1 2/3 hours. How long do 5 journeys take?",
      [("5 × 1 = 5", ""), ("5 × 2/3 = 10/3 = 3 1/3", ""), ("8 1/3 hours = 8 hours 20 minutes", "")],
      "8 1/3 hours"),
    W("Mean",
      "The mean of 4 numbers is 3 3/8. Find their total.",
      [("total = 4 × 3 3/8", ""), ("12 + 12/8 = 13 1/2", "")],
      "13 1/2"),
    Y("Improper",
      fr("m8u07s4t03", "Work out 10 × 2 4/15.", 68, 3, "", "22 2/3.")),
    ER("Multiplying only the whole part",
       "Work out 3 × 2 1/4.",
       ["3 × 2 = 6", "Answer: 6 1/4"],
       1,
       "The fraction must be multiplied too: 3 × 1/4 = 3/4. Answer 6 3/4.",
       [("3 × 1/4 = 3/4", ""), ("Answer: 6 3/4", "")],
       "Find the first wrong line.", id="m8u07s4t04"),
    X("Forgetting the fraction part",
      "Partitioning means BOTH parts are multiplied."),
    T("Choose the method",
      "Partitioning is easy in your head; improper fractions are best with cancelling."),
    K("What to remember",
      "Partition: n × a b/c = n × a + n × b/c.",
      "Or use improper fractions and cancel.",
      "Estimate first.",
      "Give answers as mixed numbers in simplest form."),
    stops=[
        (0, fr("m8u07s4k01", "Before you go on: 6 × 2 3/4 = ?", 33, 2, "", "16 1/2.")),
        (4, fr("m8u07s4k02", "Work out 2 × 1 1/3.", 8, 3, "", "2 2/3.")),
        (9, fr("m8u07s4k03", "Work out 4 × 2 5/8.", 21, 2, "", "10 1/2.")),
        (14, num("m8u07s4k04", "Quick check: work out 7 × 3 9/10 to the nearest whole.", 27, "7 × 4 − a little.", "27.3 → 27.")),
    ],
    practice={
        "req": [
            fr("m8u07s4r01", "3 × 1 1/2 = ?", 9, 2, "", "4 1/2.", obj="O4"),
            fr("m8u07s4r02", "5 × 2 1/3 = ?", 35, 3, "", "11 2/3.", obj="O4"),
            fr("m8u07s4r03", "4 × 3 3/4 = ?", 15, 1, "", "15.", obj="O4"),
            fr("m8u07s4r04", "6 × 1 5/9 = ?", 28, 3, "", "9 1/3.", obj="O4"),
            fr("m8u07s4r05", "7 × 2 2/5 = ?", 84, 5, "", "16 4/5.", obj="O4"),
            fr("m8u07s4r06", "12 × 1 3/8 = ?", 33, 2, "", "16 1/2.", obj="O4"),
            fr("m8u07s4r07", "Each bag holds 2 1/4 kg. Mass of 8 bags?", 18, 1, "", "18 kg.", obj="O4"),
            fr("m8u07s4r08", "9 × 3 1/6 = ?", 57, 2, "", "28 1/2.", obj="O4"),
        ],
        "prac": [
            fr("m8u07s4p01", "15 × 2 7/10 = ?", 81, 2, "", "40 1/2.", obj="O4"),
            fr("m8u07s4p02", "A runner does 4 3/8 km a day for 6 days. Total?", 105, 4, "", "26 1/4 km.", obj="O4"),
            fr("m8u07s4p03", "−3 × 1 2/3 = ?", -5, 1, "", "−5.", obj="O4"),
            num("m8u07s4p04", "A film lasts 1 3/4 hours. How many minutes do 3 showings last?", 315, "", "5 1/4 h = 315 min.", obj="O4"),
            explain("m8u07s4p05", "Show two methods for 4 × 5 1/2.", [("partition 20 + 2", ["20 ?\\+ ?2|20.*2"]), ("improper 4 × 11/2 = 22", ["11/2|22"])], 2, "Partition: 4 × 5 + 4 × 1/2 = 20 + 2 = 22. Improper: 4 × 11/2 = 44/2 = 22.", "", obj="O4"),
            fr("m8u07s4p06", "The mean of 5 numbers is 6 2/5. Total?", 32, 1, "", "32.", obj="O4"),
            num("m8u07s4p07", "placeholder", 0, "", "", obj="O4"),
            fr("m8u07s4p08", "20 × 1 7/12 = ?", 95, 3, "", "31 2/3.", obj="O4"),
        ],
        "adv": [
            fr("m8u07s4a01", "* Advanced. A square has side 2 3/4 cm. Find its perimeter.", 11, 1, "", "11 cm.", diff="H", obj="O4"),
            num("m8u07s4a02", "* Advanced. n × 1 1/4 = 15. Find n.", 12, "", "12.", diff="H", obj="O4"),
            fr("m8u07s4a03", "* Advanced. 8 × 2 3/5 − 5 × 3 1/4 = ?", 77, 20, "", "20 4/5 − 16 1/4 = 4 11/20.", diff="VH", obj="O4"),
        ],
        "more": [
            fr("m8u07s4m01", "2 × 3 1/4 = ?", 13, 2, "", "6 1/2.", obj="O4"),
            fr("m8u07s4m02", "3 × 2 2/3 = ?", 8, 1, "", "8.", obj="O4"),
            fr("m8u07s4m03", "5 × 1 3/10 = ?", 13, 2, "", "6 1/2.", obj="O4"),
            fr("m8u07s4m04", "6 × 4 1/4 = ?", 51, 2, "", "25 1/2.", obj="O4"),
            fr("m8u07s4m05", "4 × 1 5/6 = ?", 22, 3, "", "7 1/3.", obj="O4"),
            fr("m8u07s4m06", "10 × 2 1/8 = ?", 85, 4, "", "21 1/4.", obj="O4"),
        ],
    },
)
NOTES[(7, "7.4")]["practice"]["prac"][6] = mcq("m8u07s4p07", "Which is largest?", [("4 × 3 1/9", True, "12 4/9 ≈ 12.44."), ("5 × 2 2/5", False, "12."), ("3 × 4 1/12", False, "12 1/4.")], "Work each out.", "4 × 3 1/9.", obj="O4")

# =====================================================================================================
# 7.5 Dividing an integer by a fraction
# =====================================================================================================
NOTES[(7, "7.5")] = L(
    H("Pizza slices",
      "A party has **6 pizzas**. Each guest gets **3/8 of a pizza**.",
      "How many guests can be served? Try it before you read on."),
    R("How many halves?",
      "3 ÷ 1/2 asks 'how many halves in 3?' – 6.",
      qq=num("m8u07s5t01", "How many quarters are in 5?", 20, "", "20.")),
    I("Dividing by a unit fraction",
      "n ÷ 1/d = n × d: there are d pieces in each whole. 6 ÷ 1/8 = 48 eighths."),
    I("Dividing by any proper fraction",
      "6 ÷ 3/8: there are 48 eighths in 6, and each guest takes 3 of them: 48 ÷ 3 = **16 guests**.",
      "That is the same as multiplying by the **reciprocal**: 6 ÷ 3/8 = 6 × 8/3 = 48/3 = 16.",
      table=[["Fraction", "Reciprocal"], ["3/8", "8/3"], ["2/5", "5/2"], ["1/4", "4"]]),
    Y("Reciprocal",
      num("m8u07s5t02", "Work out 4 ÷ 2/3.", 6, "4 × 3/2.", "6.", errs=[(2.67, "Multiply by the reciprocal 3/2, not by 2/3.")])),
    M("How do I divide an integer by a fraction?",
      "Write the reciprocal of the fraction (turn it upside down).",
      "Multiply the integer by the reciprocal.",
      "Simplify; write as a mixed number if needed.",
      "Check: a positive integer ÷ a proper fraction gives a bigger answer."),
    W("Unit fraction",
      "Work out 7 ÷ 1/5.",
      [("7 × 5", ""), ("35", "")],
      "35"),
    W("Non-unit fraction",
      "Work out 10 ÷ 4/7.",
      [("10 × 7/4 = 70/4", ""), ("= 17 1/2", "")],
      "17 1/2"),
    W("Real problem",
      "How many 3/4 m pieces can be cut from a 9 m pipe?",
      [("9 ÷ 3/4 = 9 × 4/3", ""), ("= 12", "")],
      "12 pieces"),
    W("Remainder in context",
      "A 5 litre tub fills bottles of 2/3 litre. How many full bottles?",
      [("5 ÷ 2/3 = 15/2 = 7 1/2", ""), ("7 full bottles", "the half bottle isn't full")],
      "7 bottles"),
    Y("Divide",
      fr("m8u07s5t03", "Work out 3 ÷ 5/6.", 18, 5, "", "3 3/5.")),
    ER("Flipping the integer",
       "Work out 8 ÷ 2/5.",
       ["Reciprocal of 8 is 1/8", "1/8 × 2/5 = 1/20"],
       0,
       "Flip the fraction you are dividing BY (2/5 → 5/2): 8 × 5/2 = 20.",
       [("8 × 5/2", ""), ("= 20", "")],
       "Find the first wrong line.", id="m8u07s5t04"),
    X("Flipping the wrong number",
      "Only the divisor is turned upside down."),
    T("Sense check",
      "Dividing by a fraction less than 1 must give MORE than you started with."),
    K("What to remember",
      "n ÷ 1/d = n × d.",
      "Divide by a fraction = multiply by its reciprocal.",
      "When n is positive and the fraction is proper, the answer is bigger than n.",
      "Interpret remainders in context."),
    stops=[
        (0, num("m8u07s5k01", "Before you go on: a party has 6 pizzas. Each guest gets 3/8 of a pizza. How many guests can be served?", 16, "How many eighths are in 6 pizzas?", "6 pizzas are 48 eighths, and 48 ÷ 3 = 16 guests.", errs=[(2.25, "That is 6 × 3/8. How many times does 3/8 fit into 6?"), (48, "Those are the eighths. Each guest gets 3 of them.")])),
        (4, num("m8u07s5k02", "Work out 4 ÷ 1/3.", 12, "", "There are 3 thirds in 1: 4 × 3 = 12.")),
        (9, num("m8u07s5k03", "Work out 6 ÷ 2/3.", 9, "", "6 is 18 thirds, and 18 ÷ 2 = 9.")),
        (14, mcq("m8u07s5k04", "Quick check: the reciprocal of 7/9 is …", [("9/7", True, ""), ("−7/9", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u07s5r01", "5 ÷ 1/4 = ?", 20, "", "20.", obj="O5"),
            num("m8u07s5r02", "3 ÷ 1/6 = ?", 18, "", "18.", obj="O5"),
            num("m8u07s5r03", "6 ÷ 3/4 = ?", 8, "", "8.", obj="O5"),
            num("m8u07s5r04", "10 ÷ 2/5 = ?", 25, "", "25.", obj="O5"),
            fr("m8u07s5r05", "2 ÷ 3/5 = ?", 10, 3, "", "3 1/3.", obj="O5"),
            num("m8u07s5r06", "12 ÷ 4/7 = ?", 21, "", "21.", obj="O5"),
            num("m8u07s5r07", "How many 1/3 hour lessons in 4 hours?", 12, "", "12.", obj="O5"),
            fr("m8u07s5r08", "Reciprocal of 3/10?", 10, 3, "", "10/3.", obj="O5"),
        ],
        "prac": [
            fr("m8u07s5p01", "7 ÷ 3/8 = ?", 56, 3, "", "18 2/3.", obj="O5"),
            num("m8u07s5p02", "How many 2/5 kg bags from 8 kg?", 20, "", "20.", obj="O5"),
            num("m8u07s5p03", "A 4 litre bottle fills glasses of 3/10 litre. Full glasses?", 13, "13 1/3.", "13.", obj="O5"),
            explain("m8u07s5p04", "Use a diagram idea to explain why 2 ÷ 1/4 = 8.", [("quarters in 2", ["quarter"]), ("4 in each whole, 8", ["\\b8\\b|4 in each"])], 2, "Split each of the 2 wholes into quarters: 4 + 4 = 8 quarters.", "", obj="O5"),
            num("m8u07s5p05", "☐ ÷ 3/4 = 16. Find ☐.", 12, "", "12.", obj="O5"),
            mcq("m8u07s5p06", "Which is larger: 6 ÷ 2/3 or 6 × 2/3?", [("6 ÷ 2/3", True, "9 vs 4."), ("6 × 2/3", False, "")], "", "", obj="O5"),
            num("m8u07s5p07", "A car travels 5/6 km per minute. Minutes to travel 15 km?", 18, "", "18.", obj="O5"),
            fr("m8u07s5p08", "9 ÷ 6/7 = ?", 21, 2, "", "10 1/2.", obj="O5"),
        ],
        "adv": [
            num("m8u07s5a01", "* Advanced. (4 ÷ 2/3) ÷ 3/4 = ?", 8, "", "6 × 4/3 = 8.", diff="H", obj="O5"),
            fr("m8u07s5a02", "* Advanced. A plank 5 m long; pieces of 3/8 m. What length is left over (m)?", 1, 8, "13 pieces use 4 7/8 m.", "1/8 m.", diff="VH", obj="O5"),
            num("m8u07s5a03", "* Advanced. n ÷ 2/9 = n × k. Find k.", 4.5, "", "9/2.", diff="H", obj="O5"),
        ],
        "more": [
            num("m8u07s5m01", "2 ÷ 1/5 = ?", 10, "", "10.", obj="O5"),
            num("m8u07s5m02", "8 ÷ 2/3 = ?", 12, "", "12.", obj="O5"),
            num("m8u07s5m03", "9 ÷ 3/5 = ?", 15, "", "15.", obj="O5"),
            fr("m8u07s5m04", "1 ÷ 3/4 = ?", 4, 3, "", "1 1/3.", obj="O5"),
            num("m8u07s5m05", "15 ÷ 5/6 = ?", 18, "", "18.", obj="O5"),
            num("m8u07s5m06", "7 ÷ 1/8 = ?", 56, "", "56.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 7.6 Making fraction calculations easier
# =====================================================================================================
NOTES[(7, "7.6")] = L(
    H("Mental maths race",
      "Quiz question: **3/4 × 17 + 3/4 × 3**. Contestants have 10 seconds and no paper.",
      "Is there a quick way? Try it before you read on."),
    R("Distributive law",
      "a × b + a × c = a × (b + c).",
      qq=num("m8u07s6t01", "Work out 7 × 23 + 7 × 77.", 700, "", "7 × 100 = 700.")),
    I("Strategies",
      table=[["Strategy", "Example"], ["take out a common factor", "3/4 × 17 + 3/4 × 3 = 3/4 × 20 = 15"], ["cancel before multiplying", "14/15 × 25/28 = 1/3 × 5/2 = 5/6"], ["whole minus a part", "7/8 × 48 = 48 − 6 = 42"], ["equivalent fractions", "3/8 + 5/16 = 6/16 + 5/16 = 11/16"], ["re-order", "2/5 × 7 × 10 = (2/5 × 10) × 7 = 28"]],
      then=["The quiz answer is **15**."]),
    I("Order of operations",
      "Multiplication and division before addition and subtraction: 1/2 + 1/3 × 3/4 = 1/2 + 1/4 = 3/4.",
      "Brackets first: (1/2 + 1/3) × 6 = 5/6 × 6 = 5."),
    Y("Common factor",
      num("m8u07s6t02", "Work out 2/3 × 13 + 2/3 × 5.", 12, "Take out 2/3.", "2/3 × 18 = 12.")),
    M("How do I make a fraction calculation easier?",
      "Look for a common factor to take out.",
      "Cancel before multiplying.",
      "Re-order or use 'whole minus part'.",
      "Follow the order of operations; check with an estimate."),
    W("Cancelling",
      "Work out 18/35 × 21/24.",
      [("18 and 24 share 6 → 3/4", ""), ("21 and 35 share 7 → 3/5", ""), ("3/5 × 3/4 = 9/20", "")],
      "9/20"),
    W("Whole minus part",
      "Find 11/12 of 600.",
      [("1/12 of 600 = 50", ""), ("600 − 50 = 550", "")],
      "550"),
    W("Brackets",
      "Work out (2/3 − 1/6) ÷ 3/4.",
      [("2/3 − 1/6 = 1/2", ""), ("1/2 × 4/3 = 2/3", "")],
      "2/3"),
    W("Distributive law with mixed numbers",
      "Work out 4 × 2 3/8 + 4 × 1 5/8.",
      [("4 × (2 3/8 + 1 5/8)", ""), ("= 4 × 4 = 16", "")],
      "16"),
    Y("Brackets",
      num("m8u07s6t03", "Work out (1/4 + 1/2) × 8.", 6, "", "3/4 × 8 = 6.")),
    ER("Ignoring the order",
       "Work out 1/3 + 2/3 × 1/2.",
       ["1/3 + 2/3 = 1", "1 × 1/2 = 1/2"],
       0,
       "Multiply first: 2/3 × 1/2 = 1/3; then 1/3 + 1/3 = 2/3.",
       [("2/3 × 1/2 = 1/3", ""), ("1/3 + 1/3 = 2/3", "")],
       "Find the first wrong line.", id="m8u07s6t04"),
    X("Left to right",
      "× and ÷ come before + and −, even with fractions."),
    T("Spot the pattern",
      "Same fraction in two products? Take it out as a common factor."),
    K("What to remember",
      "Take out common factors (distributive law).",
      "Cancel before multiplying.",
      "Use whole minus part and re-ordering.",
      "Order of operations still applies."),
    stops=[
        (0, num("m8u07s6k01", "Before you go on: 3/4 × 17 + 3/4 × 3 = ?", 15, "", "15.")),
        (4, num("m8u07s6k02", "Find 9/10 of 250.", 225, "", "225.")),
        (9, fr("m8u07s6k03", "Work out 10/21 × 14/15.", 4, 9, "", "4/9.")),
        (14, fr("m8u07s6k04", "Quick check: 1/2 − 1/4 × 2 = ?", 0, 1, "", "0.")),
    ],
    practice={
        "req": [
            num("m8u07s6r01", "1/5 × 23 + 1/5 × 17 = ?", 8, "", "8.", obj="O6"),
            num("m8u07s6r02", "Find 4/5 of 350.", 280, "", "280.", obj="O6"),
            fr("m8u07s6r03", "8/9 × 15/16 = ?", 5, 6, "", "5/6.", obj="O6"),
            num("m8u07s6r04", "3/7 × 5 × 14 = ?", 30, "", "30.", obj="O6"),
            fr("m8u07s6r05", "1/2 + 1/4 × 1/2 = ?", 5, 8, "", "5/8.", obj="O6"),
            num("m8u07s6r06", "(1/3 + 1/6) × 10 = ?", 5, "", "5.", obj="O6"),
            num("m8u07s6r07", "Find 5/6 of 420.", 350, "", "350.", obj="O6"),
            fr("m8u07s6r08", "3/8 + 7/16 = ?", 13, 16, "", "13/16.", obj="O6"),
        ],
        "prac": [
            num("m8u07s6p01", "5/9 × 31 − 5/9 × 13 = ?", 10, "", "5/9 × 18 = 10.", obj="O6"),
            fr("m8u07s6p02", "27/40 × 16/45 = ?", 6, 25, "", "6/25.", obj="O6"),
            num("m8u07s6p03", "Find 15/16 of 1600.", 1500, "", "1500.", obj="O6"),
            fr("m8u07s6p04", "(3/4 − 1/3) ÷ 5/6 = ?", 1, 2, "", "1/2.", obj="O6"),
            num("m8u07s6p05", "3 × 2 2/7 + 3 × 4 5/7 = ?", 21, "", "21.", obj="O6"),
            explain("m8u07s6p06", "Describe a quick way to find 99/100 of 4500.", [("1/100 = 45", ["45\\b"]), ("4500 − 45", ["4455|subtract"])], 2, "1/100 of 4500 = 45, so 4500 − 45 = 4455.", "", obj="O6"),
            fr("m8u07s6p07", "2/3 + 1/4 × 2/3 = ?", 5, 6, "", "5/6.", obj="O6"),
            num("m8u07s6p08", "1/8 × 7.2 × 40 = ?", 36, "", "36.", obj="O6"),
        ],
        "adv": [
            fr("m8u07s6a01", "* Advanced. 1/2 × 2/3 × 3/4 × … × 9/10 = ?", 1, 10, "", "1/10.", diff="H", obj="O6"),
            num("m8u07s6a02", "* Advanced. 7/12 × 25 − 7/12 × 13 + 7/12 × 12 = ?", 14, "", "7/12 × 24 = 14.", diff="H", obj="O6"),
            fr("m8u07s6a03", "* Advanced. (1 − 1/2)(1 − 1/3)(1 − 1/4)(1 − 1/5) = ?", 1, 5, "", "1/5.", diff="VH", obj="O6"),
        ],
        "more": [
            num("m8u07s6m01", "1/4 × 9 + 1/4 × 7 = ?", 4, "", "4.", obj="O6"),
            num("m8u07s6m02", "Find 7/8 of 160.", 140, "", "140.", obj="O6"),
            fr("m8u07s6m03", "6/7 × 14/15 = ?", 4, 5, "", "4/5.", obj="O6"),
            fr("m8u07s6m04", "1/3 + 1/3 × 1/2 = ?", 1, 2, "", "1/2.", obj="O6"),
            num("m8u07s6m05", "2/9 × 5 × 18 = ?", 20, "", "20.", obj="O6"),
            num("m8u07s6m06", "Find 3/4 of 92.", 69, "", "69.", obj="O6"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): fraction strips for a/b as a decimal; a number line with simple ticks (nothing marked) for
# comparing and ordering; a jump back on a number line for subtracting mixed numbers; equal bars for integer × mixed number;
# wholes cut into equal parts for integer ÷ fraction; a/b of N as N in b parts; area models for the distributive shortcuts.
# =====================================================================================================
import re as _re
from fractions import Fraction as _F
from maths_notes_v4.kit4 import auto_figs, add_figs, frac_rows, frac_of
_MIX = r"−?\d+ \d+/\d+|−?\d+/\d+|−?\d+(?:\.\d+)?"


def _val(t):
    t = t.strip().replace("−", "-")
    m = _re.fullmatch(r"(-?)(\d+) (\d+)/(\d+)", t)
    if m: v = int(m[2]) + _F(int(m[3]), int(m[4])); return -v if m[1] else v
    return _F(t)


def STRIP(a, b, label=None):
    return {"kind": "bars", "rows": frac_rows(a, b, label)}


def LINE(vals):
    lo, hi = min(vals), max(vals)
    a, b = _F(int(lo * 2 - (1 if lo * 2 != int(lo * 2) or lo == hi else 0)), 2), _F(int(hi * 2) + 1, 2)
    if lo >= 0 and hi <= 1: a, b = _F(0), _F(1)
    k = 6   # 6 small steps in each half: twelfths of a whole
    sc = lambda v: int(v * 2 * k)
    ticks = []
    t = a
    while t <= b:
        lab = str(t.numerator // t.denominator).replace("-", "−") if t.denominator == 1 else (f"{t.numerator}/{t.denominator}".replace("-", "−"))
        ticks.append([sc(t), lab]); t += _F(1, 2)
    return {"kind": "numline", "min": sc(a), "max": sc(b), "bare": True, "ticks": ticks}


def JUMP_BACK(x, y, ytext):
    lo, hi = int(min(0, float(x - y))) - 1 if x - y < 0 else int(x - y), int(x) + 1
    return {"kind": "numline", "min": lo, "max": hi, "step": 1, "hops": [{"from": float(x), "by": -float(y), "label": f"− {ytext}"}]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "").split(" Give your answer")[0]
    m = _re.match(r"^(\d+)/(\d+) (?:as a decimal\?|= …|to \d d\.p\.\?)$", p)
    if m and int(m[2]) <= 16: return STRIP(int(m[1]), int(m[2]), f"{m[1]}/{m[2]}")
    if _re.match(r"^(?:Larger|Smaller|Smallest|Largest|Which is between|Which is closest)", p) and "whole number" not in p or _re.match(rf"^({_MIX}) ☐ ({_MIX})$", p):
        vals = [_val(v) for v in _re.findall(_MIX, p.split(":", 1)[-1])]
        if len(vals) >= 2: return LINE(vals)
    m = _re.match(rf"^({_MIX}) − ({_MIX}) = \?$", p)
    if m:
        x, y = _val(m[1]), _val(m[2])
        if x > 0 and y > 0: return JUMP_BACK(x, y, m[2])
    m = _re.match(r"^(\d+) × (\d+ \d+/\d+) = \?$", p)
    if m and int(m[1]) <= 12: return {"kind": "bars", "rows": [{"segs": [{"t": m[2], "w": 1}] * int(m[1]), "total": "?"}]}
    m = _re.match(r"^(\d+) ÷ (\d+)/(\d+) = \?$", p)
    if m and int(m[1]) * int(m[3]) <= 96 and int(m[1]) <= 12: n, a, d = int(m[1]), int(m[2]), int(m[3]); return {"kind": "bars", "rows": frac_rows(n * d, d), "note": f"How many {a}/{d}s?"}
    m = _re.match(r"^(\d+)/(25|40|20|50) as a decimal\?$", p)
    if m:
        n, d = int(m[1]), int(m[2])
        return {"kind": "dnl", "max": d * 1.08, "top": [[0, "0"], [n, str(n)], [d, str(d)]], "bot": [[0, "0"], [n, "?"], [d, "100"]], "names": [f"{d}ths", "hundredths"]}
    if _re.search(r"halfway between|closest to −1|Which is true\?|are greater than", p):
        vals = [_val(v) for v in _re.findall(_MIX, p.replace("a = ", "").replace("b = ", ""))]
        if len(vals) >= 2: return LINE(vals)
    m = _re.match(r"^Find (\d+)/(\d+) of (\d+)\.$", p)
    if m and int(m[2]) <= 16: return frac_of(int(m[1]), int(m[2]), int(m[3]))
    m = _re.match(r"^(\d+/\d+) × (\d+) ([+−]) \1 × (\d+) = \?$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2], f"{m[3]} {m[4]}"], "cells": [["", ""]]}
    return None


add_figs(NOTES, {
    "m8u07s3r07": JUMP_BACK(_F(7, 2), _F(7, 4), "1 3/4"), "m8u07s3p03": JUMP_BACK(_F(25, 4), _F(23, 6), "3 5/6"),
    "m8u07s4r07": {"kind": "bars", "rows": [{"segs": [{"t": "2 1/4 kg", "w": 1}] * 8, "total": "?"}]},
    "m8u07s4p02": {"kind": "bars", "rows": [{"segs": [{"t": "4 3/8 km", "w": 1}] * 6, "total": "?"}]},
    "m8u07s4p04": {"kind": "bars", "rows": [{"segs": [{"t": "1 3/4 h", "w": 1}] * 3, "total": "? minutes"}]},
    "m8u07s4a01": {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 4], [0, 4]], "s": ["2 3/4 cm", "", "", ""], "right": [0, 1, 2, 3]},
    "m8u07s5r07": {"kind": "bars", "rows": frac_rows(12, 3), "note": "4 hours cut into thirds"}, "m8u07s5p02": {"kind": "bars", "rows": frac_rows(40, 5), "note": "8 kg; how many 2/5 kg bags?"},
    "m8u07s5p04": {"kind": "bars", "rows": frac_rows(8, 4), "note": "2 wholes cut into quarters"}, "m8u07s5p03": {"kind": "bars", "rows": frac_rows(40, 10), "note": "4 litres; how many 3/10 litre glasses?"},
    "m8u07s3p06": JUMP_BACK(_F(21, 4), _F(19, 8), "2 3/8"), "m8u07s3p07": JUMP_BACK(_F(19, 5), _F(19, 10), "1 9/10"), "m8u07s3p05": JUMP_BACK(_F(25, 6), _F(5, 3), "1 2/3"),
    "m8u07s3a01": {"kind": "numline", "min": 0, "max": 12, "step": 1, "hops": [{"from": 12, "by": -11 / 3, "label": "− 3 2/3"}, {"from": 12 - 11 / 3, "by": -4.75, "label": "− 4 3/4"}]},
    "m8u07s3p02": {"kind": "numline", "min": 0, "max": 10, "step": 1, "hops": [{"from": 10, "by": -25 / 7, "label": "− 3 4/7"}, {"from": 10 - 25 / 7, "by": -2.5, "label": "− 2 1/2"}]},
    "m8u07s4p05": {"kind": "bars", "rows": [{"segs": [{"t": "5 1/2", "w": 1}] * 4, "total": "?"}]},
    "m8u07s4p06": {"kind": "bars", "rows": [{"segs": [{"t": "6 2/5", "w": 1}] * 5, "total": "total ?"}], "note": "if all five were the mean"},
    "m8u07s4a02": {"kind": "bars", "rows": [{"segs": [{"t": "1 1/4", "w": 1}] * 5 + [{"t": "…", "w": 1, "c": 1}], "total": "15"}], "note": "n pieces of 1 1/4"},
    "m8u07s5p07": {"kind": "dnl", "max": 16.2, "top": [[0, "0"], [5 / 6, "5/6 km"], [15, "15 km"]], "bot": [[0, ""], [5 / 6, "1 min"], [15, "?"]], "names": ["distance", "time"]},
    "m8u07s6p05": {"kind": "areamodel", "side": ["3"], "top": ["2 2/7", "+ 4 5/7"], "cells": [["", ""]]}, "m8u07s6a02": {"kind": "areamodel", "side": ["7/12"], "top": ["25", "− 13", "+ 12"], "cells": [["", "", ""]]},
    "m8u07s6r06": {"kind": "areamodel", "side": ["10"], "top": ["1/3", "+ 1/6"], "cells": [["", ""]]},
    "m8u07s6r08": {"kind": "bars", "rows": frac_rows(3, 8, "3/8") + frac_rows(7, 16, "7/16")},
    "m8u07s3a03": {"kind": "shape", "pts": [[0, 0], [6, 0], [2, 4]], "s": ["3 1/3 m", "2 7/8 m", "?"], "note": "perimeter 10 m"},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"].split(" Give your answer")[0].split(" (You will")[0]
    r = _pic(q)
    if r is not None: return r
    m = _re.match(r"^Work out (.+?)\.$", p)
    if m:
        r = _pic(dict(q, prompt=m[1].replace(" mentally", "") + " = ?"))
        if r is not None: return r
    m = _re.search(rf"best estimate of ({_MIX}) ([×−]) ({_MIX})", p) or _re.search(rf"has the same answer as ({_MIX}) (÷) ({_MIX})", p) or _re.search(rf"gives the same answer as ({_MIX}) (÷) ({_MIX})", p) or _re.search(rf"dividing (\d+) (by) (\d+/\d+)", p)
    if m: return _pic(dict(q, prompt=f"{m[1]} {'÷' if m[2] == 'by' else m[2]} {m[3]} = ?"))
    m = _re.search(rf"({_MIX}) ☐ ({_MIX})$|bigger is ({_MIX}) than ({_MIX})|which is bigger, ({_MIX}) or ({_MIX})|halfway between ({_MIX}) and ({_MIX})", p)
    if m: return LINE([_val(v) for v in m.groups() if v])
    if q.get("type") == "order" and q.get("items"):
        try: return LINE([_val(str(v)) for v in q["items"]])
        except (ValueError, ZeroDivisionError): pass
    m = _re.search(r"Write (\d+)/(\d+) as a recurring decimal|Explain why (\d+)/(\d+) gives a recurring|uses (\d+)/(\d+) of a kilogram", p)
    if m: a, b = [int(x) for x in m.groups() if x]; return STRIP(a, b, f"{a}/{b}")
    m = _re.search(r"mass of (\d+ \d+/\d+) kg\. Find the mass of (\d+) bags|needs (\d+ \d+/\d+) cups of flour for one cake\. How much flour is needed for (\d+) cakes", p)
    if m: v, n = [x for x in m.groups() if x]; return {"kind": "bars", "rows": [{"segs": [{"t": v, "w": 1}] * int(n), "total": "?"}]}
    m = _re.search(r"jug holds (\d+) litres\. (\d+ \d+/\d+) litres and then (\d+ \d+/\d+) litres are poured out", p)
    if m:
        a, b, c = int(m[1]), _val(m[2]), _val(m[3])
        return {"kind": "numline", "min": 0, "max": a, "step": 1, "hops": [{"from": a, "by": -float(b), "label": f"− {m[2]}"}, {"from": float(a - b), "by": -float(c), "label": f"− {m[3]}"}]}
    m = _re.search(r"jug holds (\d+) litres\. How many 1/2-litre", p)
    if m: return {"kind": "bars", "rows": frac_rows(int(m[1]) * 2, 2)}
    return None


test_pic = _tpic
