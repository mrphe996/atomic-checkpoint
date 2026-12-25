# -*- coding: utf-8 -*-
"""Stage 7 · Unit 7 Fractions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SF = " Give your answer as a fraction in its simplest form or a mixed number."


def fr(id, prompt, n, d, hint, reason, errs=(), **kw):
    """A fraction answer (typed as a fraction, a mixed number or a decimal)."""
    return num(id, prompt + SF, n / d, hint, reason, errs=[((v[0] / v[1]) if isinstance(v, tuple) else v, f) for v, f in errs], tol=1e-6, units=["×"], **kw)


# =====================================================================================================
# 7.1 Ordering fractions
# =====================================================================================================
NOTES[(7, "7.1")] = L(
    H("Which class did better?",
      "In class A, **7/10** of students passed a swimming test. In class B, **5/8** passed. In class C, **2/3** passed.",
      "Which class had the greatest fraction passing? Try it before you read on."),
    R("Equivalent fractions",
      "Multiply (or divide) the numerator and denominator by the same number: 2/3 = 4/6 = 8/12.",
      qq=num("m7u07s1t01", "2/5 = ?/20. Find the missing numerator.", 8, "5 × 4 = 20, so multiply the top by 4 too.", "8.", errs=[(17, "Multiply, don't add: 2 × 4 = 8.")])),
    I("Compare using a common denominator",
      "To compare fractions, write them with the **same denominator** – then the larger numerator is the larger fraction.",
      table=[["Fraction", "With denominator 120", "Decimal"], ["7/10", "84/120", "0.7"], ["5/8", "75/120", "0.625"], ["2/3", "80/120", "0.666…"]],
      then=["120 is the lowest common multiple of 10, 8 and 3. Order, largest first: **7/10, 2/3, 5/8** – class A did best.",
            "Converting to **decimals** (divide numerator by denominator) also works; some decimals go on forever, like 2/3 = 0.666…"]),
    I("Improper fractions and mixed numbers",
      "An **improper fraction** has a numerator bigger than its denominator: 11/4. As a **mixed number** that is 2 3/4 (11 ÷ 4 = 2 r 3).",
      "To compare 2 3/4 and 13/5: compare whole parts first – 13/5 = 2 3/5. Both have 2 wholes; 3/4 = 15/20 > 3/5 = 12/20, so **2 3/4 > 13/5**."),
    Y("Compare",
      mcq("m7u07s1t02", "Which is larger: 3/4 or 5/7?", [("3/4", True, "21/28 > 20/28."), ("5/7", False, "Use denominator 28: 21/28 and 20/28."), ("They are equal", False, "")],
          "Use a common denominator of 28.", "3/4 = 21/28 > 20/28 = 5/7.")),
    M("How do I order fractions?",
      "Change any improper fractions to mixed numbers; compare whole-number parts first.",
      "Find a common denominator (the LCM of the denominators).",
      "Write equivalent fractions and compare the numerators – or convert to decimals.",
      "Write the ORIGINAL fractions in the order asked for."),
    W("Three fractions",
      "Order, smallest first: 5/6, 3/4, 7/12.",
      [("LCM of 6, 4, 12 = 12", ""), ("10/12, 9/12, 7/12", "equivalent fractions"), ("7/12, 3/4, 5/6", "numerators 7 < 9 < 10")],
      "7/12, 3/4, 5/6"),
    W("Using decimals",
      "Which is bigger: 4/9 or 0.45?",
      [("4 ÷ 9 = 0.444…", ""), ("0.444… < 0.450", "compare hundredths: 4 < 5")],
      "0.45"),
    W("Mixed and improper",
      "Order, largest first: 2 1/3, 9/4, 2 2/7.",
      [("9/4 = 2 1/4", "all have 2 wholes"), ("compare 1/3, 1/4, 2/7 with denominator 84: 28/84, 21/84, 24/84", ""), ("2 1/3, 2 2/7, 9/4", "")],
      "2 1/3, 2 2/7, 9/4"),
    W("Between two fractions",
      "Find a fraction between 1/3 and 1/2.",
      [("1/3 = 4/12, 1/2 = 6/12", "a common denominator with a gap"), ("5/12 is between them", "")],
      "5/12", check="0.333… < 0.4166… < 0.5. ✓"),
    Y("Order",
      mcq("m7u07s1t03", "Smallest first:", [("3/5, 2/3, 7/10", True, "18/30, 20/30, 21/30."), ("2/3, 3/5, 7/10", False, ""), ("7/10, 2/3, 3/5", False, "Largest first.")],
          "Use denominator 30.", "3/5, 2/3, 7/10.")),
    ER("Bigger denominator, bigger fraction?",
       "Which is larger: 3/8 or 2/5?",
       ["8 is bigger than 5", "so 3/8 is bigger"],
       0,
       "A bigger denominator means SMALLER pieces. Compare with a common denominator: 3/8 = 15/40, 2/5 = 16/40.",
       [("3/8 = 15/40, 2/5 = 16/40", ""), ("2/5 is larger", "")],
       "Find the first wrong line.", id="m7u07s1t04"),
    X("Comparing only numerators or denominators",
      "3/8 vs 2/5: neither the tops nor the bottoms alone tell you. Use a common denominator."),
    T("Benchmark 1/2",
      "Quick check: is each fraction more or less than a half? 3/8 < 1/2 < 4/7."),
    K("What to remember",
      "Write fractions with a common denominator, then compare numerators.",
      "Or convert to decimals.",
      "Change improper fractions to mixed numbers and compare whole parts first.",
      "Give the answer using the original fractions."),
    stops=[
        (0, mcq("m7u07s1k01", "Before you go on: which class did best: A (7/10), B (5/8) or C (2/3)?", [("A", True, "7/10 = 0.7 is the largest."), ("B", False, "5/8 = 0.625."), ("C", False, "2/3 = 0.666…")], "Convert to decimals.", "A.")),
        (4, mcq("m7u07s1k02", "Which is larger: 5/6 or 7/9?", [("5/6", True, "15/18 > 14/18."), ("7/9", False, "")], "Denominator 18.", "5/6.")),
        (9, mcq("m7u07s1k03", "Which is larger: 17/5 or 3 1/4?", [("17/5", True, "17/5 = 3 2/5 > 3 1/4."), ("3 1/4", False, "")], "", "17/5.")),
        (14, mcq("m7u07s1k04", "Quick check: which fraction is between 1/4 and 1/2?", [("3/8", True, ""), ("1/5", False, ""), ("5/8", False, "")], "", "3/8.")),
    ],
    practice={
        "req": [
            mcq("m7u07s1r01", "Which is larger: 2/3 or 3/5?", [("2/3", True, ""), ("3/5", False, "")], "", "10/15 > 9/15.", obj="O1"),
            mcq("m7u07s1r02", "Which is smaller: 4/7 or 1/2?", [("1/2", True, ""), ("4/7", False, "")], "", "7/14 < 8/14.", obj="O1"),
            mcq("m7u07s1r03", "Smallest first: 1/2, 3/8, 5/16", [("5/16, 3/8, 1/2", True, ""), ("1/2, 3/8, 5/16", False, "")], "", "", obj="O1"),
            num("m7u07s1r04", "Write 17/3 as a mixed number. Type it like 7 1/4.", 17 / 3, "", "5 2/3.", tol=1e-6, obj="O1"),
            num("m7u07s1r05", "Write 4 3/5 as an improper fraction.", 23 / 5, "4 × 5 + 3.", "23/5.", tol=1e-6, obj="O1"),
            mcq("m7u07s1r06", "Which is larger: 11/4 or 2 5/8?", [("11/4", True, "2 6/8 > 2 5/8."), ("2 5/8", False, "")], "", "", obj="O1"),
            mcq("m7u07s1r07", "Largest first: 0.7, 3/4, 2/3", [("3/4, 0.7, 2/3", True, ""), ("0.7, 3/4, 2/3", False, "")], "", "0.75, 0.7, 0.666…", obj="O1"),
            mcq("m7u07s1r08", "= or ≠? 6/8 ☐ 9/12", [("=", True, "Both are 3/4."), ("≠", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            mcq("m7u07s1p01", "Smallest first: 7/10, 3/4, 11/15", [("7/10, 11/15, 3/4", True, "42/60, 44/60, 45/60."), ("3/4, 11/15, 7/10", False, ""), ("11/15, 7/10, 3/4", False, "")], "", "", obj="O1"),
            fr("m7u07s1p02", "Find the fraction exactly halfway between 1/4 and 1/2.", 3, 8, "1/4 = 2/8 and 1/2 = 4/8.", "3/8.", diff="H", obj="O1"),
            mcq("m7u07s1p03", "Ali ate 3/8 of a pizza and Bea ate 1/3 of an identical pizza. Who ate more?", [("Ali", True, "9/24 > 8/24."), ("Bea", False, "")], "", "", obj="O1"),
            mcq("m7u07s1p04", "Which is NOT between 2 and 3?", [("7/2", True, "7/2 = 3 1/2."), ("12/5", False, ""), ("9/4", False, "")], "", "", obj="O1"),
            explain("m7u07s1p05", "Tom says 5/9 > 5/7 because 9 > 7. Explain why he is wrong.", [("ninths are smaller pieces than sevenths", ["smaller|pieces|split"]), ("5/7 is bigger", ["5/7"])], 2,
                    "Ninths are smaller pieces than sevenths, so 5 ninths is less than 5 sevenths: 5/9 < 5/7.", "", obj="O1"),
            mcq("m7u07s1p06", "Largest first: 1 1/2, 7/5, 13/8", [("13/8, 1 1/2, 7/5", True, "1.625, 1.5, 1.4."), ("1 1/2, 13/8, 7/5", False, "")], "", "", obj="O1"),
            num("m7u07s1p07", "Write the largest of 4/5, 7/9, 0.81 as a decimal.", 0.81, "4/5 = 0.8, 7/9 = 0.777…", "0.81.", obj="O1"),
            mcq("m7u07s1p08", "Which is closest to 1?", [("9/10", True, "1/10 away."), ("7/8", False, "1/8 away."), ("5/6", False, "1/6 away.")], "", "", obj="O1"),
        ],
        "adv": [
            mcq("m7u07s1a01", "* Advanced. Which is bigger, 99/100 or 100/101?", [("100/101", True, "It is 1/101 away from 1, closer than 1/100."), ("99/100", False, "")], "How far is each from 1?", "", diff="VH", obj="O1"),
            num("m7u07s1a02", "* Advanced. How many fractions with denominator 12 lie strictly between 1/3 and 3/4?", 4, "4/12 and 9/12.", "5/12, 6/12, 7/12, 8/12.", diff="H", obj="O1"),
            explain("m7u07s1a03", "* Advanced. Explain why there is always a fraction between any two different fractions.", [("common denominator / double it", ["common|double|multiply|denominator"]), ("halfway / average", ["half|middle|average|between"])], 1,
                    "Write both with a common denominator, then double the denominator if needed so there is a gap; the fraction halfway between them always works.", "", diff="VH", obj="O1"),
        ],
        "more": [
            mcq("m7u07s1m01", "Larger: 3/4 or 4/5?", [("4/5", True, ""), ("3/4", False, "")], "", "", obj="O1"),
            mcq("m7u07s1m02", "Smaller: 5/12 or 1/3?", [("1/3", True, ""), ("5/12", False, "")], "", "", obj="O1"),
            num("m7u07s1m03", "Write 13/4 as a mixed number.", 13 / 4, "", "3 1/4.", tol=1e-6, obj="O1"),
            num("m7u07s1m04", "Write 2 5/6 as an improper fraction.", 17 / 6, "", "17/6.", tol=1e-6, obj="O1"),
            mcq("m7u07s1m05", "Smallest first: 1/2, 2/5, 3/10", [("3/10, 2/5, 1/2", True, ""), ("1/2, 2/5, 3/10", False, "")], "", "", obj="O1"),
            mcq("m7u07s1m06", "Larger: 0.6 or 5/8?", [("5/8", True, "0.625."), ("0.6", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 7.2 Adding mixed numbers (and subtracting)
# =====================================================================================================
NOTES[(7, "7.2")] = L(
    H("Baking",
      "A cake recipe needs **2 1/4 cups** of flour and the icing needs **1 2/3 cups**.",
      "How much flour is that altogether? Is it more or less than 4 cups? Try it before you read on."),
    R("Adding with a common denominator",
      "1/4 + 2/3 = 3/12 + 8/12 = 11/12. Add the numerators only – the denominator tells the size of the pieces.",
      qq=fr("m7u07s2t01", "Work out 1/2 + 1/5.", 7, 10, "Use tenths.", "5/10 + 2/10 = 7/10.", errs=[((2, 7), "Don't add the denominators – use a common denominator.")])),
    I("Adding mixed numbers",
      "**Step 1:** Add the whole numbers (this is also a good estimate). **Step 2:** Add the fractions using a common denominator. **Step 3:** If the fraction part is improper, change it to a mixed number and add it on.",
      table=[["Step", "2 1/4 + 1 2/3"], ["wholes", "2 + 1 = 3"], ["fractions", "1/4 + 2/3 = 3/12 + 8/12 = 11/12"], ["total", "3 11/12"]],
      then=["So **3 11/12 cups** – a little less than 4."]),
    I("Carrying and subtracting",
      "If the fractions make more than 1: 1 3/4 + 2 1/2 = 3 + (3/4 + 2/4) = 3 + 5/4 = 3 + 1 1/4 = **4 1/4**.",
      "Subtracting: 5 1/3 − 2 3/4. The fraction 1/3 is smaller than 3/4, so it's easiest to use improper fractions: 16/3 − 11/4 = 64/12 − 33/12 = 31/12 = **2 7/12**."),
    Y("Add",
      fr("m7u07s2t02", "Work out 3 1/2 + 1 1/3.", 29, 6, "Wholes: 4. Fractions: 3/6 + 2/6.", "4 5/6.", errs=[((9, 2), "Add the fractions with a common denominator: 1/2 + 1/3 = 5/6.")])),
    M("How do I add or subtract mixed numbers?",
      "Estimate with the whole numbers.",
      "Add (or subtract) the whole numbers.",
      "Add (or subtract) the fractions using a common denominator; simplify.",
      "If a fraction is improper, carry the whole; if you can't subtract, use improper fractions. Compare with the estimate."),
    W("No carrying",
      "Work out 4 1/6 + 2 1/2.",
      [("4 + 2 = 6", "wholes"), ("1/6 + 3/6 = 4/6 = 2/3", "common denominator 6, then simplify"), ("6 2/3", "")],
      "6 2/3"),
    W("Carrying a whole",
      "Work out 1 5/8 + 3 3/4.",
      [("1 + 3 = 4", ""), ("5/8 + 6/8 = 11/8 = 1 3/8", "improper → mixed"), ("4 + 1 3/8 = 5 3/8", "")],
      "5 3/8", check="Estimate 2 + 4 = 6; 5 3/8 is close. ✓"),
    W("Subtracting",
      "Work out 6 2/5 − 3 1/2.",
      [("6 2/5 = 32/5, 3 1/2 = 7/2", "improper fractions"), ("32/5 − 7/2 = 64/10 − 35/10 = 29/10", ""), ("29/10 = 2 9/10", "")],
      "2 9/10", check="2 9/10 + 3 1/2 = 5 + 9/10 + 5/10 = 6 4/10 = 6 2/5. ✓"),
    W("A real problem",
      "A plank is 3 1/2 m long. Pieces of 1 1/4 m and 1 2/3 m are cut off. How much is left?",
      [("1 1/4 + 1 2/3 = 2 + 3/12 + 8/12 = 2 11/12 m", "total cut"), ("3 1/2 − 2 11/12 = 3 6/12 − 2 11/12", ""), ("= 42/12 − 35/12 = 7/12 m", "")],
      "7/12 m"),
    Y("Subtract",
      fr("m7u07s2t03", "Work out 4 1/4 − 1 2/3.", 31, 12, "Use improper fractions: 17/4 − 5/3.", "51/12 − 20/12 = 31/12 = 2 7/12.")),
    ER("Adding the denominators",
       "Work out 1 1/3 + 2 1/4.",
       ["1 + 2 = 3", "1/3 + 1/4 = 2/7", "Answer: 3 2/7"],
       1,
       "Adding tops and bottoms mixes thirds and quarters. Use twelfths: 4/12 + 3/12 = 7/12.",
       [("1/3 + 1/4 = 7/12", ""), ("Answer: 3 7/12", "")],
       "Find the first wrong line.", id="m7u07s2t04"),
    X("Adding denominators",
      "Never add the denominators. Change to a common denominator, then add the numerators."),
    T("Simplify at the end",
      "Always check whether the fraction part can be simplified (6/8 = 3/4) or is improper."),
    K("What to remember",
      "Add wholes, then add fractions with a common denominator.",
      "Change an improper fraction part to a mixed number and carry.",
      "For subtraction, improper fractions avoid problems.",
      "Estimate with whole numbers; give answers in simplest form."),
    stops=[
        (0, mcq("m7u07s2k01", "Before you go on: 2 1/4 + 1 2/3 cups. More or less than 4?", [("Less than 4", True, "1/4 + 2/3 = 11/12, less than 1."), ("More than 4", False, "")], "Add the wholes, then think about 1/4 + 2/3.", "3 11/12.")),
        (4, fr("m7u07s2k02", "Work out 1 1/5 + 2 2/5.", 18, 5, "", "3 3/5.")),
        (9, fr("m7u07s2k03", "Work out 2 3/4 + 1 1/2.", 17, 4, "", "4 1/4.")),
        (14, fr("m7u07s2k04", "Quick check: 3 − 1 1/3 = ?", 5, 3, "", "1 2/3.")),
    ],
    practice={
        "req": [
            fr("m7u07s2r01", "Work out 2/3 + 1/6.", 5, 6, "", "5/6.", obj="O2"),
            fr("m7u07s2r02", "Work out 3/4 − 1/3.", 5, 12, "", "5/12.", obj="O2"),
            fr("m7u07s2r03", "Work out 1 1/2 + 2 1/4.", 15, 4, "", "3 3/4.", obj="O2"),
            fr("m7u07s2r04", "Work out 3 2/5 + 1 1/10.", 9, 2, "", "4 5/10 = 4 1/2.", obj="O2"),
            fr("m7u07s2r05", "Work out 2 2/3 + 1 2/3.", 13, 3, "", "4 1/3.", obj="O2"),
            fr("m7u07s2r06", "Work out 5 3/4 − 2 1/4.", 7, 2, "", "3 1/2.", obj="O2"),
            fr("m7u07s2r07", "Work out 4 1/2 − 1 3/4.", 11, 4, "", "2 3/4.", obj="O2"),
            fr("m7u07s2r08", "A jug holds 1 1/2 litres of juice and 3/4 litre of water is added. How much now (litres)?", 9, 4, "", "2 1/4 l.", obj="O2"),
        ],
        "prac": [
            fr("m7u07s2p01", "Work out 2 5/6 + 3 3/8.", 149, 24, "LCM 24.", "6 5/24.", obj="O2"),
            fr("m7u07s2p02", "Work out 6 1/5 − 2 2/3.", 53, 15, "", "3 8/15.", obj="O2"),
            fr("m7u07s2p03", "A walk is 7 1/2 km. Ana has walked 4 2/3 km. How far is left (km)?", 17, 6, "", "2 5/6 km.", obj="O2"),
            fr("m7u07s2p04", "Find the perimeter of a triangle with sides 2 1/2 cm, 3 1/4 cm and 1 3/4 cm (cm).", 15, 2, "", "7 1/2 cm.", obj="O2"),
            fr("m7u07s2p05", "Find the missing number: 1 3/8 + ☐ = 4.", 21, 8, "", "2 5/8.", obj="O2"),
            mcq("m7u07s2p06", "Which estimate is best for 3 7/8 + 2 1/9?", [("6", True, "3 7/8 ≈ 4, 2 1/9 ≈ 2."), ("5", False, ""), ("7", False, "")], "", "", obj="O2"),
            explain("m7u07s2p07", "Explain why 1/2 + 1/3 is not 2/5.", [("different sized pieces / common denominator", ["common|same size|pieces|denominator|sixths"]), ("5/6", ["5/6"])], 2,
                    "Halves and thirds are different sizes, so you can't add the denominators. 1/2 + 1/3 = 3/6 + 2/6 = 5/6.", "", obj="O2"),
            fr("m7u07s2p08", "Work out 1 1/2 + 2 2/3 + 3 5/6.", 8, 1, "", "8.", obj="O2"),
        ],
        "adv": [
            fr("m7u07s2a01", "* Advanced. Work out 5 − 1 3/4 − 2 1/6.", 13, 12, "", "1 1/12.", diff="H", obj="O2"),
            fr("m7u07s2a02", "* Advanced. Three pipes are 2 1/3 m, 1 3/4 m and x m. Together they are 6 m. Find x.", 23, 12, "", "1 11/12 m.", diff="H", obj="O2"),
            fr("m7u07s2a03", "* Advanced. A magic square row adds to 5. Two entries are 1 2/5 and 2 1/2. Find the third.", 11, 10, "", "1 1/10.", diff="H", obj="O2"),
        ],
        "more": [
            fr("m7u07s2m01", "Work out 1/4 + 1/3.", 7, 12, "", "7/12.", obj="O2"),
            fr("m7u07s2m02", "Work out 1 1/3 + 1 1/6.", 5, 2, "", "2 1/2.", obj="O2"),
            fr("m7u07s2m03", "Work out 2 3/5 + 1 4/5.", 22, 5, "", "4 2/5.", obj="O2"),
            fr("m7u07s2m04", "Work out 3 5/6 − 1 1/3.", 5, 2, "", "2 1/2.", obj="O2"),
            fr("m7u07s2m05", "Work out 4 − 2 3/8.", 13, 8, "", "1 5/8.", obj="O2"),
            fr("m7u07s2m06", "Work out 2 1/4 + 3 7/8.", 49, 8, "", "6 1/8.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 7.3 Multiplying fractions
# =====================================================================================================
NOTES[(7, "7.3")] = L(
    H("Half of what is left",
      "**3/4** of a garden is lawn. A gardener mows **2/3** of the lawn before it rains.",
      "What fraction of the whole garden has been mown? Try it before you read on."),
    R("A fraction of an amount",
      "To find 3/5 of 40: divide by the denominator, multiply by the numerator: 40 ÷ 5 × 3 = 24.",
      qq=num("m7u07s3t01", "Find 2/7 of 63.", 18, "63 ÷ 7 × 2.", "18.", errs=[(9, "Then multiply by 2.")])),
    I("'Of' means multiply",
      "2/3 **of** 3/4 is the same as **2/3 × 3/4**. A diagram shows why: split a rectangle into 4 columns and shade 3 (that's 3/4); split it into 3 rows and take 2 of them.",
      table=[["", "col 1", "col 2", "col 3", "col 4"], ["row 1", "■", "■", "■", ""], ["row 2", "■", "■", "■", ""], ["row 3", "", "", "", ""]],
      then=["6 of the 12 small squares are in both: 2/3 × 3/4 = 6/12 = **1/2**. Half the garden has been mown.",
            "**Rule:** multiply the numerators, multiply the denominators: (2 × 3)/(3 × 4) = 6/12 = 1/2."]),
    I("Cancelling first; whole numbers",
      "You can simplify **before** multiplying by dividing a numerator and a denominator by a common factor: 2/3 × 3/4 → cancel the threes, and 2 with 4 → 1/1 × 1/2 = 1/2.",
      "A whole number is a fraction over 1: 5 × 2/3 = 5/1 × 2/3 = 10/3 = **3 1/3**.",
      "Multiplying a positive number by a proper fraction makes it **smaller**."),
    Y("Multiply",
      fr("m7u07s3t02", "Work out 2/5 × 3/7.", 6, 35, "Multiply tops, multiply bottoms.", "6/35.", errs=[((5, 12), "Multiply, don't add.")])),
    M("How do I multiply fractions?",
      "Write any whole number as a fraction over 1 (and mixed numbers as improper fractions).",
      "Cancel common factors between any numerator and any denominator.",
      "Multiply the numerators; multiply the denominators.",
      "Simplify and write as a mixed number if needed. Check: a positive number × a proper fraction gets smaller."),
    W("Two proper fractions",
      "Work out 4/9 × 3/8.",
      [("cancel 4 with 8 → 1 and 2", "÷ 4"), ("cancel 3 with 9 → 1 and 3", "÷ 3"), ("1/3 × 1/2 = 1/6", "")],
      "1/6", check="Without cancelling: 12/72 = 1/6. ✓"),
    W("A whole number",
      "Work out 6 × 5/8.",
      [("6/1 × 5/8", ""), ("cancel 6 and 8 by 2 → 3/1 × 5/4", ""), ("15/4 = 3 3/4", "")],
      "3 3/4"),
    W("A fraction of a fraction in context",
      "In a club, 3/5 of the members are adults. 5/6 of the adults play tennis. What fraction of the club are adults who play tennis?",
      [("5/6 of 3/5 = 5/6 × 3/5", "'of' means ×"), ("cancel 5s; 3 with 6", ""), ("= 1/2", "")],
      "1/2"),
    W("Squaring a fraction",
      "Work out (3/4)².",
      [("3/4 × 3/4", "squaring means × itself"), ("9/16", "")],
      "9/16", check="9/16 < 3/4 because 3/4 < 1. ✓"),
    Y("Fraction of a fraction",
      fr("m7u07s3t03", "2/3 of a class walk to school. 3/8 of the walkers walk with a friend. What fraction of the class walk with a friend?", 1, 4, "3/8 × 2/3.", "6/24 = 1/4.")),
    ER("Cross-multiplying",
       "Work out 2/5 × 3/4.",
       ["2 × 4 = 8 and 5 × 3 = 15", "Answer: 8/15"],
       0,
       "That is the wrong pairing. Multiply TOP × TOP and BOTTOM × BOTTOM.",
       [("2 × 3 = 6 and 5 × 4 = 20", ""), ("6/20 = 3/10", "")],
       "Find the first wrong line.", id="m7u07s3t04"),
    X("Needing a common denominator",
      "You do NOT need a common denominator to multiply – just multiply tops and bottoms."),
    T("Cancel early",
      "Cancelling before you multiply keeps the numbers small."),
    K("What to remember",
      "'Of' means multiply.",
      "Multiply numerators, multiply denominators; simplify.",
      "Cancel common factors first to make it easier.",
      "Whole number n = n/1. A positive number × a proper fraction gets smaller."),
    stops=[
        (0, fr("m7u07s3k01", "Before you go on: 2/3 of the 3/4 lawn is mown. What fraction of the whole garden?", 1, 2, "2/3 × 3/4.", "1/2.", errs=[((5, 7), "Multiply, don't add.")])),
        (4, fr("m7u07s3k02", "Work out 1/3 × 1/4.", 1, 12, "", "1/12.")),
        (9, fr("m7u07s3k03", "Work out 4 × 3/10.", 6, 5, "", "12/10 = 1 1/5.")),
        (14, mcq("m7u07s3k04", "Quick check: 3/4 × 4/5 is …", [("less than 3/4", True, "× 4/5 makes it smaller."), ("more than 3/4", False, "")], "", "3/5.")),
    ],
    practice={
        "req": [
            fr("m7u07s3r01", "Work out 1/2 × 3/5.", 3, 10, "", "3/10.", obj="O3"),
            fr("m7u07s3r02", "Work out 2/3 × 4/7.", 8, 21, "", "8/21.", obj="O3"),
            fr("m7u07s3r03", "Work out 3/4 × 2/9.", 1, 6, "", "6/36 = 1/6.", obj="O3"),
            fr("m7u07s3r04", "Work out 5 × 2/3.", 10, 3, "", "3 1/3.", obj="O3"),
            num("m7u07s3r05", "Find 3/8 of 56.", 21, "", "21.", obj="O3"),
            fr("m7u07s3r06", "Work out (2/5)².", 4, 25, "", "4/25.", obj="O3"),
            fr("m7u07s3r07", "Work out 5/6 × 3/10.", 1, 4, "", "15/60 = 1/4.", obj="O3"),
            fr("m7u07s3r08", "Half of 3/8 = ?", 3, 16, "", "3/16.", obj="O3"),
        ],
        "prac": [
            fr("m7u07s3p01", "Work out 7/12 × 9/14.", 3, 8, "Cancel 7 and 14, 9 and 12.", "3/8.", obj="O3"),
            fr("m7u07s3p02", "A tank is 4/5 full. 3/8 of the water is used. What fraction of the tank was used?", 3, 10, "", "12/40 = 3/10.", obj="O3"),
            fr("m7u07s3p03", "A rectangle is 3/4 m by 2/3 m. Find its area (m²).", 1, 2, "", "1/2 m².", obj="O3"),
            num("m7u07s3p04", "Find 5/12 of 3 hours, in minutes.", 75, "3 hours = 180 minutes.", "75 min.", obj="O3"),
            fr("m7u07s3p05", "Work out 2/3 × 3/5 × 5/7.", 2, 7, "Cancel the 3s and 5s.", "2/7.", obj="O3"),
            mcq("m7u07s3p06", "Which product is largest?", [("7/8 × 8/9", True, "7/9 ≈ 0.78."), ("1/2 × 3/4", False, "3/8"), ("2/3 × 1/2", False, "1/3")], "", "", obj="O3"),
            explain("m7u07s3p07", "Explain why 1/2 × 1/3 is smaller than both 1/2 and 1/3.", [("taking a part of / less than 1", ["part|less than 1|fraction of|half of"]), ("1/6", ["1/6"])], 2,
                    "1/2 × 1/3 means half of a third, which is 1/6 – taking a part of something makes it smaller.", "", obj="O3"),
            fr("m7u07s3p08", "Work out 12 × 5/18.", 10, 3, "", "60/18 = 3 1/3.", obj="O3"),
        ],
        "adv": [
            fr("m7u07s3a01", "* Advanced. 2/5 of the students in a school are in Years 7–8. 3/4 of those like science. What fraction of the school are Years 7–8 who don't like science?", 1, 10, "1/4 of 2/5.", "1/10.", diff="H", obj="O3"),
            fr("m7u07s3a02", "* Advanced. ☐ × 3/4 = 9/20. Find the missing fraction.", 3, 5, "", "3/5.", diff="H", obj="O3"),
            fr("m7u07s3a03", "* Advanced. Work out (2/3)³.", 8, 27, "", "8/27.", diff="H", obj="O3"),
        ],
        "more": [
            fr("m7u07s3m01", "Work out 1/4 × 1/5.", 1, 20, "", "1/20.", obj="O3"),
            fr("m7u07s3m02", "Work out 3/5 × 2/3.", 2, 5, "", "2/5.", obj="O3"),
            fr("m7u07s3m03", "Work out 3 × 3/8.", 9, 8, "", "1 1/8.", obj="O3"),
            num("m7u07s3m04", "Find 4/9 of 81.", 36, "", "36.", obj="O3"),
            fr("m7u07s3m05", "Work out (3/5)².", 9, 25, "", "9/25.", obj="O3"),
            fr("m7u07s3m06", "Work out 5/8 × 4/15.", 1, 6, "", "1/6.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 7.4 Dividing fractions
# =====================================================================================================
NOTES[(7, "7.4")] = L(
    H("Sharing leftover pizza",
      "There is **3/4** of a pizza left. Three friends share it equally.",
      "What fraction of a whole pizza does each friend get? And how many 1/8 slices are in the 3/4? Try it before you read on."),
    R("Division as 'how many?'",
      "12 ÷ 3 asks 'how many 3s are in 12?' – 4. It also means 'share 12 into 3 equal groups'.",
      qq=num("m7u07s4t01", "How many halves are in 5?", 10, "Each whole has 2 halves.", "10.", errs=[(2.5, "That is 5 shared into 2. How many halves fit in 5?")])),
    I("A fraction ÷ a whole number",
      "Sharing 3/4 between 3 people: 3 quarters shared by 3 is **1/4** each.",
      "In general, dividing by 3 is the same as finding 1/3: 3/4 ÷ 3 = 3/4 × 1/3 = 3/12 = **1/4**.",
      "Another example: 2/5 ÷ 4 = 2/5 × 1/4 = 2/20 = **1/10**."),
    I("A fraction ÷ a fraction",
      "3/4 ÷ 1/8 asks: how many eighths are in 3/4? 3/4 = 6/8, so there are **6**.",
      "Method: turn the second fraction upside down (its **reciprocal**) and multiply: 3/4 ÷ 1/8 = 3/4 × 8/1 = 24/4 = 6.",
      table=[["Fraction", "Reciprocal"], ["1/8", "8/1 = 8"], ["2/3", "3/2"], ["5 (= 5/1)", "1/5"]]),
    Y("Divide by a whole number",
      fr("m7u07s4t02", "Work out 4/7 ÷ 2.", 2, 7, "Half of 4/7.", "2/7.", errs=[((8, 7), "Dividing by 2 makes it smaller: halve it.")])),
    M("How do I divide fractions?",
      "Write a whole number divisor as a fraction over 1.",
      "Keep the first fraction; change ÷ to ×; flip the second fraction (reciprocal).",
      "Cancel and multiply.",
      "Check: does the size make sense? For a positive number, ÷ a whole number above 1 makes it smaller and ÷ a proper fraction makes it bigger."),
    W("Fraction ÷ whole number",
      "Work out 6/7 ÷ 3.",
      [("6/7 × 1/3", "÷ 3 = × 1/3"), ("cancel 6 and 3 → 2/7 × 1/1", ""), ("2/7", "")],
      "2/7", check="2/7 × 3 = 6/7. ✓"),
    W("Fraction ÷ fraction",
      "Work out 2/3 ÷ 4/9.",
      [("2/3 × 9/4", "flip the second"), ("cancel: 2 with 4 → 1 and 2; 3 with 9 → 1 and 3", ""), ("3/2 = 1 1/2", "")],
      "1 1/2", check="1 1/2 lots of 4/9 = 6/9 = 2/3. ✓"),
    W("How many fit?",
      "A bottle holds 5/6 litre. How many 1/12 litre doses can be poured from it?",
      [("5/6 ÷ 1/12", ""), ("5/6 × 12/1 = 60/6", ""), ("= 10", "")],
      "10 doses"),
    W("Sharing a length",
      "A 3/5 m ribbon is cut into 4 equal pieces. How long is each?",
      [("3/5 ÷ 4 = 3/5 × 1/4", ""), ("3/20 m", "")],
      "3/20 m (15 cm)"),
    Y("Divide by a fraction",
      num("m7u07s4t03", "Work out 3/5 ÷ 1/10.", 6, "How many tenths in 3/5?", "3/5 × 10 = 6.", errs=[(0.06, "Flip the SECOND fraction and multiply.")])),
    ER("Flipping the wrong fraction",
       "Work out 2/5 ÷ 3/4.",
       ["5/2 × 3/4", "= 15/8"],
       0,
       "Keep the FIRST fraction; flip only the second.",
       [("2/5 × 4/3", ""), ("= 8/15", "")],
       "Find the first wrong line.", id="m7u07s4t04"),
    X("Flipping the first fraction",
      "Keep – Change – Flip: keep the first, change ÷ to ×, flip the second."),
    T("Common denominators work too",
      "3/4 ÷ 1/8 = 6/8 ÷ 1/8 = 6 ÷ 1 = 6. With the same denominator, just divide the numerators."),
    K("What to remember",
      "Dividing by n is multiplying by 1/n.",
      "To divide by a fraction, multiply by its reciprocal (flip it).",
      "Keep the first fraction; flip only the second.",
      "A positive number ÷ a proper fraction gets bigger."),
    stops=[
        (0, fr("m7u07s4k01", "Before you go on: 3/4 of a pizza shared by 3. Each gets?", 1, 4, "3 quarters ÷ 3.", "1/4.", errs=[((9, 4), "Sharing makes it smaller.")])),
        (4, fr("m7u07s4k02", "Work out 8/9 ÷ 4.", 2, 9, "", "2/9.")),
        (9, num("m7u07s4k03", "How many 1/6s are in 2/3?", 4, "Write 2/3 in sixths first.", "4.")),
        (14, fr("m7u07s4k04", "Quick check: 1/2 ÷ 1/4 = ?", 2, 1, "", "2.", errs=[((1, 8), "That is ×, not ÷.")])),
    ],
    practice={
        "req": [
            fr("m7u07s4r01", "Work out 2/3 ÷ 2.", 1, 3, "", "1/3.", obj="O4"),
            fr("m7u07s4r02", "Work out 3/5 ÷ 6.", 1, 10, "", "1/10.", obj="O4"),
            fr("m7u07s4r03", "Work out 5/8 ÷ 5.", 1, 8, "", "1/8.", obj="O4"),
            fr("m7u07s4r04", "Work out 4/9 ÷ 3.", 4, 27, "", "4/27.", obj="O4"),
            num("m7u07s4r05", "Work out 1/2 ÷ 1/6.", 3, "", "3.", obj="O4"),
            fr("m7u07s4r06", "Work out 3/4 ÷ 2/3.", 9, 8, "", "1 1/8.", obj="O4"),
            fr("m7u07s4r07", "Write the reciprocal of 7/3.", 3, 7, "", "3/7.", obj="O4"),
            fr("m7u07s4r08", "Half a cake is shared by 4 people. What fraction of the cake does each get?", 1, 8, "", "1/8.", obj="O4"),
        ],
        "prac": [
            fr("m7u07s4p01", "Work out 5/6 ÷ 10.", 1, 12, "", "1/12.", obj="O4"),
            fr("m7u07s4p02", "Work out 7/10 ÷ 2/5.", 7, 4, "", "1 3/4.", obj="O4"),
            num("m7u07s4p03", "How many 3/8 kg bags can be filled from 6 kg of rice?", 16, "6 ÷ 3/8.", "16.", obj="O4"),
            fr("m7u07s4p04", "A rectangle has area 2/3 m² and length 4/5 m. Find its width (m).", 5, 6, "Area ÷ length.", "5/6 m.", obj="O4"),
            mcq("m7u07s4p05", "Which is bigger than 1?", [("3/4 ÷ 1/2", True, "= 1 1/2"), ("1/2 ÷ 3/4", False, "= 2/3"), ("3/4 ÷ 3", False, "= 1/4")], "", "", obj="O4"),
            fr("m7u07s4p06", "Work out 9/14 ÷ 3/7.", 3, 2, "", "1 1/2.", obj="O4"),
            explain("m7u07s4p07", "Explain why 4 ÷ 1/2 = 8.", [("how many halves in 4", ["halves|half"]), ("2 halves in each whole, 4 × 2", ["2|two|each whole"])], 2, "4 ÷ 1/2 asks how many halves are in 4. Each whole has 2 halves, so 4 × 2 = 8.", "", obj="O4"),
            fr("m7u07s4p08", "3/4 of a litre is poured equally into 6 glasses. How much in each (litres)?", 1, 8, "", "1/8 l.", obj="O4"),
        ],
        "adv": [
            fr("m7u07s4a01", "* Advanced. ☐ ÷ 2/3 = 9/10. Find the missing fraction.", 3, 5, "Multiply: 9/10 × 2/3.", "3/5.", diff="H", obj="O4"),
            fr("m7u07s4a02", "* Advanced. Work out (1/2 + 1/3) ÷ 5/12.", 2, 1, "", "5/6 × 12/5 = 2.", diff="H", obj="O4"),
            num("m7u07s4a03", "* Advanced. A 4 1/2 m pole is cut into pieces 3/8 m long. How many pieces?", 12, "9/2 ÷ 3/8.", "12.", diff="H", obj="O4"),
        ],
        "more": [
            fr("m7u07s4m01", "Work out 4/5 ÷ 2.", 2, 5, "", "2/5.", obj="O4"),
            fr("m7u07s4m02", "Work out 1/3 ÷ 4.", 1, 12, "", "1/12.", obj="O4"),
            num("m7u07s4m03", "Work out 2/3 ÷ 1/9.", 6, "", "6.", obj="O4"),
            fr("m7u07s4m04", "Work out 1/4 ÷ 2/3.", 3, 8, "", "3/8.", obj="O4"),
            fr("m7u07s4m05", "Reciprocal of 5/8?", 8, 5, "", "8/5.", obj="O4"),
            fr("m7u07s4m06", "Work out 6/7 ÷ 3/14.", 4, 1, "", "4.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 7.5 Making fraction calculations easier
# =====================================================================================================
NOTES[(7, "7.5")] = L(
    H("Sale price",
      "A games console costs **$480**. In a sale it is **5/6** of the usual price.",
      "Is there a quicker way than working out 480 ÷ 6 × 5? Try it before you read on."),
    R("Factors",
      "The factors of 12 are 1, 2, 3, 4, 6 and 12. 24 = 4 × 6 = 3 × 8.",
      qq=num("m7u07s5t01", "Work out 1/8 of 720.", 90, "720 ÷ 8.", "90.")),
    I("Subtract the small part",
      "5/6 of a number = the number − 1/6 of it. So 5/6 of 480 = 480 − 80 = **400**.",
      "Similarly 9/10 of 350 = 350 − 35 = 315, and 3/4 of 96 = 96 − 24 = 72."),
    I("Break up with factors; cancel first",
      "**Use factors**: 1/12 of 600 = 1/3 of 1/4 of 600 = 1/3 of 150 = 50.",
      "**Cancel before multiplying**: 15/28 × 14/45: 14 and 28 share 14; 15 and 45 share 15 → 1/2 × 1/3 = 1/6.",
      "**Re-order**: 3/7 × 5 × 14 = 3/7 × 14 × 5 = 6 × 5 = 30.",
      "**Equivalent fractions**: 0.25 × 4/9 = 1/4 × 4/9 = 1/9."),
    Y("Subtract a small part",
      num("m7u07s5t02", "Find 7/8 of 240 by subtracting 1/8.", 210, "1/8 of 240 = 30.", "240 − 30 = 210.", errs=[(30, "That is 1/8; subtract it from 240.")])),
    M("How do I make a fraction calculation easier?",
      "Look at the fraction: close to 1? Use 'whole − small part'.",
      "Look for common factors: cancel before you multiply.",
      "Split a denominator into factors, or re-order the multiplication.",
      "Remember the order of operations; check with an estimate."),
    W("Whole minus a part",
      "Work out 11/12 of 840.",
      [("1/12 of 840 = 70", ""), ("840 − 70 = 770", "")],
      "770"),
    W("Splitting a denominator",
      "Work out 1/15 of 2400.",
      [("1/15 = 1/3 of 1/5", "15 = 3 × 5"), ("1/5 of 2400 = 480", ""), ("1/3 of 480 = 160", "")],
      "160"),
    W("Cancelling",
      "Work out 18/25 × 35/36.",
      [("cancel 18 and 36 → 1 and 2", ""), ("cancel 35 and 25 → 7 and 5", ""), ("1/5 × 7/2 = 7/10", "")],
      "7/10"),
    W("Order of operations",
      "Work out 2/3 + 1/3 × 3/4.",
      [("multiply first: 1/3 × 3/4 = 1/4", ""), ("2/3 + 1/4 = 8/12 + 3/12 = 11/12", "")],
      "11/12"),
    Y("Cancel",
      fr("m7u07s5t03", "Work out 14/27 × 9/28.", 1, 6, "Cancel 14 with 28, and 9 with 27.", "1/2 × 1/3 = 1/6.")),
    ER("Ignoring the order of operations",
       "Work out 1/2 + 1/2 × 1/2.",
       ["1/2 + 1/2 = 1", "1 × 1/2 = 1/2"],
       0,
       "Multiply before adding: 1/2 × 1/2 = 1/4, then 1/2 + 1/4 = 3/4.",
       [("1/2 × 1/2 = 1/4", ""), ("1/2 + 1/4 = 3/4", "")],
       "Find the first wrong line.", id="m7u07s5t04"),
    X("Multiplying big numbers first",
      "Cancel common factors before multiplying – 15/28 × 14/45 is easy after cancelling, painful before."),
    T("Real life",
      "Shops use this: 'one-third off' means you pay 2/3 – work out the third and subtract it."),
    K("What to remember",
      "A fraction close to 1: whole − small part (5/6 of n = n − n/6).",
      "Split denominators into factors: 1/12 = 1/3 of 1/4.",
      "Cancel before multiplying; re-order when it helps.",
      "Follow the order of operations."),
    stops=[
        (0, num("m7u07s5k01", "Before you go on: 5/6 of $480 = ?", 400, "Find 1/6 and subtract it.", "480 − 80 = 400.")),
        (4, num("m7u07s5k02", "Work out 4/5 of 650.", 520, "", "650 − 130 = 520.")),
        (9, num("m7u07s5k03", "Work out 1/20 of 1800.", 90, "1/2 of 1/10.", "90.")),
        (14, fr("m7u07s5k04", "Quick check: 1/3 + 2/3 × 1/2 = ?", 2, 3, "Multiply first.", "1/3 + 1/3 = 2/3.", errs=[((1, 2), "Multiply before adding.")])),
    ],
    practice={
        "req": [
            num("m7u07s5r01", "Find 9/10 of 450.", 405, "", "405.", obj="O5"),
            num("m7u07s5r02", "Find 3/4 of 128.", 96, "", "96.", obj="O5"),
            num("m7u07s5r03", "Find 1/12 of 960.", 80, "", "80.", obj="O5"),
            fr("m7u07s5r04", "Work out 10/21 × 7/15.", 2, 9, "", "2/9.", obj="O5"),
            num("m7u07s5r05", "Work out 2/5 × 7 × 10.", 28, "", "28.", obj="O5"),
            fr("m7u07s5r06", "Work out 1/4 + 1/2 × 1/2.", 1, 2, "", "1/2.", obj="O5"),
            num("m7u07s5r07", "A $90 jacket has one-third off. What is the sale price ($)?", 60, "", "$60.", obj="O5"),
            num("m7u07s5r08", "Find 7/8 of 64.", 56, "", "56.", obj="O5"),
        ],
        "prac": [
            num("m7u07s5p01", "Find 14/15 of 1200.", 1120, "", "1200 − 80.", obj="O5"),
            fr("m7u07s5p02", "Work out 12/35 × 25/48.", 5, 28, "", "5/28.", obj="O5"),
            num("m7u07s5p03", "Work out 0.75 × 4/3 × 60.", 60, "0.75 = 3/4.", "60.", obj="O5"),
            num("m7u07s5p04", "Find 1/18 of 3600.", 200, "1/2 of 1/9.", "200.", obj="O5"),
            fr("m7u07s5p05", "Work out (3/4 − 1/2) × 8/9.", 2, 9, "", "1/4 × 8/9 = 2/9.", obj="O5"),
            num("m7u07s5p06", "A tank holds 2400 litres. It is 11/12 full. How many litres are in it?", 2200, "", "2200.", obj="O5"),
            explain("m7u07s5p07", "Describe a quick way to find 99/100 of 7000.", [("1/100 of 7000 = 70", ["70\\b|1/100|hundredth"]), ("7000 − 70 = 6930", ["6930"])], 2, "1/100 of 7000 = 70, so 99/100 = 7000 − 70 = 6930.", "", obj="O5"),
            fr("m7u07s5p08", "Work out 5/9 × 3/10 + 1/3.", 1, 2, "", "1/6 + 1/3 = 1/2.", obj="O5"),
        ],
        "adv": [
            fr("m7u07s5a01", "* Advanced. Work out 1/2 × 2/3 × 3/4 × 4/5 × 5/6.", 1, 6, "Cancel along the chain.", "1/6.", diff="H", obj="O5"),
            num("m7u07s5a02", "* Advanced. Find 23/24 of 4800.", 4600, "", "4800 − 200.", diff="H", obj="O5"),
            fr("m7u07s5a03", "* Advanced. Work out 3/8 × 5/7 + 3/8 × 2/7.", 3, 8, "Take out 3/8.", "3/8 × 1 = 3/8.", diff="VH", obj="O5"),
        ],
        "more": [
            num("m7u07s5m01", "Find 5/6 of 360.", 300, "", "300.", obj="O5"),
            num("m7u07s5m02", "Find 1/16 of 640.", 40, "", "40.", obj="O5"),
            fr("m7u07s5m03", "Work out 6/35 × 7/12.", 1, 10, "", "1/10.", obj="O5"),
            num("m7u07s5m04", "Find 4/5 of 75.", 60, "", "60.", obj="O5"),
            num("m7u07s5m05", "Work out 3/4 × 9 × 8.", 54, "", "54.", obj="O5"),
            fr("m7u07s5m06", "Work out 1/3 × 3/5 + 1/5.", 2, 5, "", "2/5.", obj="O5"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): fraction strips (same length) for comparing, mixed numbers and adding;
# a fraction grid for fraction × fraction; a bar in equal parts for 'a/b of N' and for sharing.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, frac_rows, frac_of, steps
_F = r"(\d+)/(\d+)"
STRIPS = lambda fr: {"kind": "bars", "rows": [r for a, b in fr for r in frac_rows(a, b, f"{a}/{b}")]}


def _pic(q, test=False):
    p = q["prompt"]
    if not test:
        m = _re.match(rf"^(?:Which is larger|Which is smaller|Larger|Smaller): {_F} or {_F}\?$", p)
        if m: a, b, c, d = map(int, m.groups()); return STRIPS([(a, b), (c, d)])
        m = _re.match(rf"^Smallest first: {_F}, {_F}, {_F}$", p)
        if m: g = list(map(int, m.groups())); return STRIPS([(g[0], g[1]), (g[2], g[3]), (g[4], g[5])])
    m = _re.match(rf"^Write {_F} as a mixed number", p)
    if m: a, b = int(m[1]), int(m[2]); return ({"kind": "bars", "rows": frac_rows(a, b, f"{a}/{b}")} if a // b <= 5 else None)
    m = _re.match(rf"^Write (\d+) {_F} as an improper fraction", p)
    if m: w, a, b = map(int, m.groups()); return ({"kind": "bars", "rows": frac_rows(w * b + a, b, f"{w} {a}/{b}")} if w <= 5 else None)
    m = _re.match(rf"^Work out {_F} ([+−]) {_F}\.", p)
    if m: a, b, op, c, d = int(m[1]), int(m[2]), m[3], int(m[4]), int(m[5]); return STRIPS([(a, b), (c, d)]), p
    m = _re.match(r"^Work out (\d+ \d+/\d+|\d+) ([+−]) (\d+ \d+/\d+)(?: ([+−]) (\d+ \d+/\d+))?\.", p)
    if m:
        def MIX(t):
            if "/" not in t: return {"segs": [{"t": "1", "w": 1}] * int(t), "label": t}
            w, f = t.split(" "); a, b = map(int, f.split("/"))
            return {"segs": [{"t": "1", "w": 1}] * int(w) + [{"t": f, "w": a / b, "c": 1}], "label": t}
        nums = [m[1], m[3]] + ([m[5]] if m[5] else [])
        if all(int(t.split(" ")[0]) <= 6 for t in nums): return {"kind": "bars", "rows": [MIX(t) for t in nums]}, p
    m = _re.match(rf"^Work out (\d+) × {_F}\.", p)
    if m and int(m[1]) <= 6: n, a, b = map(int, m.groups()); return {"kind": "bars", "rows": [{"segs": [{"t": f"{a}/{b}", "w": a / b}] * n, "label": f"{n} lots of {a}/{b}"}, {"segs": [{"t": "1", "w": 1, "fill": "#fff"}] * (-(-n * a // b)), "label": "wholes"}]}, p
    m = _re.match(rf"^Work out \({_F}\)²\.", p)
    if m: a, b = int(m[1]), int(m[2]); return {"kind": "fracgrid", "c": b, "a": a, "r": b, "b": a, "top": f"{a}/{b}", "side": f"{a}/{b}"}, p
    m = _re.match(rf"^Work out {_F} × {_F}\.", p)
    if m: a, b, c, d = map(int, m.groups()); return {"kind": "fracgrid", "c": b, "a": a, "r": d, "b": c, "top": f"{a}/{b}", "side": f"{c}/{d}"}, p
    m = _re.match(rf"^(?:Find|Find) {_F} of (\d+)\.$", p)
    if m and int(m[2]) <= 24: return frac_of(int(m[1]), int(m[2]), m[3])
    m = _re.match(rf"^Work out {_F} ÷ (\d+)\.", p)
    if m: a, b, n = map(int, m.groups()); return {"kind": "bars", "rows": frac_rows(a, b, f"{a}/{b}") + [{"segs": [{"t": "?", "w": a / b / n, "c": 1}] + [{"t": "", "w": a / b / n, "fill": "#fff"}] * (n - 1), "label": f"the shaded part shared into {n}"}]}, p
    m = _re.match(rf"^Work out {_F} ÷ {_F}\.", p)
    if m:
        a, b, c, d = map(int, m.groups())
        if b * d <= 24 and (b % d == 0 or d % b == 0):
            L = max(b, d); return STRIPS([(a * L // b, L), (c * L // d, L)]), p.replace("Work out", "How many lots of the second fraction fit into the first? Work out", 1)
    return None


add_figs(NOTES, {
    "m7u07s1p03": STRIPS([(3, 8), (1, 3)]),
    "m7u07s1p05": STRIPS([(5, 9), (5, 7)]),
    "m7u07s1p02": {"kind": "numline", "min": 0, "max": 8, "bare": True, "ticks": [[0, "0"], [2, "1/4"], [4, "1/2"], [8, "1"]], "marks": [2, 4]},
    "m7u07s1a02": {"kind": "numline", "min": 0, "max": 12, "bare": True, "ticks": [[0, "0"], [4, "1/3"], [9, "3/4"], [12, "1"]], "marks": [4, 9]},
    "m7u07s2r08": STRIPS([(3, 2), (3, 4)]),
    "m7u07s2p03": {"kind": "bars", "rows": [{"segs": [{"t": "walked 4 2/3", "w": 4.667}, {"t": "?", "w": 2.833, "c": 1}], "total": "7 1/2 km"}]},
    "m7u07s2p04": {"kind": "shape", "pts": [[0, 0], [3.25, 0], [1.6, 1.4]], "s": ["3 1/4 cm", "1 3/4 cm", "2 1/2 cm"]},
    "m7u07s2p05": {"kind": "bars", "rows": [{"segs": [{"t": "1 3/8", "w": 1.375}, {"t": "☐", "w": 2.625, "c": 1}], "total": "4"}]},
    "m7u07s2p07": STRIPS([(1, 2), (1, 3), (2, 5)]),
    "m7u07s2a02": {"kind": "bars", "rows": [{"segs": [{"t": "2 1/3 m", "w": 2.333}, {"t": "1 3/4 m", "w": 1.75, "c": 2}, {"t": "x", "w": 1.917, "c": 1}], "total": "6 m"}]},
    "m7u07s2a03": {"kind": "bars", "rows": [{"segs": [{"t": "1 2/5", "w": 1.4}, {"t": "2 1/2", "w": 2.5, "c": 2}, {"t": "?", "w": 1.1, "c": 1}], "total": "5"}]},
    "m7u07s3r08": STRIPS([(3, 8)]),
    "m7u07s3p02": {"kind": "fracgrid", "c": 5, "a": 4, "r": 8, "b": 3, "top": "4/5 full", "side": "3/8 used"},
    "m7u07s3p03": {"kind": "fracgrid", "c": 4, "a": 3, "r": 3, "b": 2, "top": "3/4 m", "side": "2/3 m"},
    "m7u07s3p04": frac_of(5, 12, "3 hours = 180 min"),
    "m7u07s3p07": {"kind": "fracgrid", "c": 2, "a": 1, "r": 3, "b": 1, "top": "1/2", "side": "1/3"},
    "m7u07s3a01": {"kind": "fracgrid", "c": 5, "a": 2, "r": 4, "b": 3, "top": "2/5 in Years 7–8", "side": "3/4 like science"},
    "m7u07s4r08": {"kind": "bars", "rows": frac_rows(1, 2, "half a cake") + [{"segs": [{"t": "?", "w": 0.125, "c": 1}] + [{"t": "", "w": 0.125, "fill": "#fff"}] * 3, "label": "shared by 4"}]},
    "m7u07s4p03": {"kind": "bars", "rows": [{"segs": [{"t": "3/8", "w": 1}] * 6 + [{"t": "…", "w": 2, "fill": "#fff"}], "total": "6 kg"}]},
    "m7u07s4p04": {"kind": "shape", "pts": [[0, 0], [4.8, 0], [4.8, 3], [0, 3]], "s": ["4/5 m", "?", "", ""], "right": [0, 1, 2, 3], "note": "Area = 2/3 m²"},
    "m7u07s4p07": {"kind": "bars", "rows": [{"segs": [{"t": "1/2", "w": 1}] * 8, "total": "4"}]},
    "m7u07s4p08": {"kind": "bars", "rows": frac_rows(3, 4, "3/4 litre") + [{"segs": [{"t": "?", "w": 0.125, "c": 1}] + [{"t": "", "w": 0.125, "fill": "#fff"}] * 5, "label": "into 6 glasses"}]},
    "m7u07s4a03": {"kind": "bars", "rows": [{"segs": [{"t": "3/8", "w": 1}] * 5 + [{"t": "…", "w": 2, "fill": "#fff"}], "total": "4 1/2 m"}]},
    "m7u07s5r07": frac_of(1, 3, "$90"),
    "m7u07s5p06": frac_of(11, 12, "2400 litres"),
    "m7u07s5p07": frac_of(99, 100, "7000") if False else {"kind": "bars", "rows": [{"segs": [{"t": "99/100", "w": 9.9}, {"t": "1/100", "w": 0.6, "c": 1}], "total": "7000"}]},
    "m7u07s2r05": steps("m7u07s2r05", "Work out 2 2/3 + 1 2/3. Give your answer as a mixed number. Show your working.", 13 / 3, [[3, 4 / 3], [8 / 3, 5 / 3]],
                        ["2 + 1 = 3", "2/3 + 2/3 = 4/3 = 1 1/3", "3 + 1 1/3 = 4 1/3"], "Add the whole numbers, then the fractions.",
                        "Wholes: 2 + 1 = 3. Fractions: 2/3 + 2/3 = 4/3 = 1 1/3. Total 4 1/3. Or: 8/3 + 5/3 = 13/3 = 4 1/3.",
                        traps=[(3 + 4 / 9, "You multiplied the denominators. Thirds add to thirds: 2/3 + 2/3 = 4/3.")], unit="", diff="M", obj="O2", tol=0.01,
                        fig={"kind": "bars", "rows": frac_rows(8, 3, "2 2/3") + frac_rows(5, 3, "1 2/3")}),
})
auto_figs(NOTES, _pic)


def test_pic(q):
    r = _pic(q, test=True)
    if r is not None: return r
    p = q["prompt"]; M = lambda t: (lambda w, f: {"segs": [{"t": "1", "w": 1}] * int(w) + [{"t": f, "w": int(f.split("/")[0]) / int(f.split("/")[1]), "c": 1}], "label": t})(*t.split(" "))
    m = _re.search(r"is (\d+ \d+/\d+) m long\. A blue ribbon is (\d+ \d+/\d+) m", p) or _re.search(r"uses (\d+ \d+/\d+) cups of flour and (\d+ \d+/\d+) cups", p) or _re.search(r"Mai worked out (\d+ \d+/\d+) \+ (\d+ \d+/\d+)", p) or _re.search(r"how to add (\d+ \d+/\d+) and (\d+ \d+/\d+)", p)
    if m: return {"kind": "bars", "rows": [M(m[1]), M(m[2])]}
    m = _re.search(rf"(?:Work out )?{_F} (?:of|×) (\d+)\.", p)
    if m and int(m[2]) <= 24: return frac_of(int(m[1]), int(m[2]), m[3])
    m = _re.search(rf"Work out (\d+) ÷ {_F}\.", p)
    if m: n, a, b = map(int, m.groups()); return {"kind": "bars", "rows": [{"segs": [{"t": "1", "w": 1}] * n, "label": f"{n} wholes"}, {"segs": [{"t": f"{a}/{b}", "w": a / b, "c": 1}] * 3 + [{"t": "…", "w": 1, "fill": "#fff"}], "label": f"how many lots of {a}/{b}?"}]}
    m = _re.search(rf"{_F} of a (?:litre of juice|pizza) is (?:poured|shared) equally (?:into|by) (\d+)", p)
    if m: a, b, n = map(int, m.groups()); return {"kind": "bars", "rows": frac_rows(a, b, f"{a}/{b}") + [{"segs": [{"t": "?", "w": a / b / n, "c": 1}] + [{"t": "", "w": a / b / n, "fill": "#fff"}] * (n - 1), "label": f"shared into {n}"}]}
    m = _re.search(rf"jug holds {_F} litre of juice\. Each cup holds {_F}", p)
    if m: return STRIPS([(int(m[1]), int(m[2])), (int(m[3]), int(m[4]))])
    m = _re.search(rf"path is {_F} km long\. Mai has walked {_F} of the path", p) or _re.search(rf"Find {_F} of {_F}\.", p)
    if m: a, b, c, d = map(int, m.groups()); f1, f2 = ((a, b), (c, d)) if "path" in p else ((c, d), (a, b)); return {"kind": "fracgrid", "c": f1[1], "a": f1[0], "r": f2[1], "b": f2[0], "top": f"{f1[0]}/{f1[1]}", "side": f"{f2[0]}/{f2[1]}"}
    m = _re.search(rf"Explain why {_F} × {_F} = ", p)
    if m: a, b, c, d = map(int, m.groups()); return {"kind": "fracgrid", "c": b, "a": a, "r": d, "b": c, "top": f"{a}/{b}", "side": f"{c}/{d}"}
    m = _re.search(rf"Explain why dividing {_F} by (\d+)", p)
    if m: a, b, n = map(int, m.groups()); return {"kind": "bars", "rows": frac_rows(a, b, f"{a}/{b}") + [{"segs": [{"t": "?", "w": a / b / n, "c": 1}] + [{"t": "", "w": a / b / n, "fill": "#fff"}] * (n - 1), "label": f"÷ {n}"}]}
    m = _re.search(r"1/(\d+) of a number is (\d+)", p)
    if m: n = int(m[1]); return {"kind": "bars", "rows": [{"segs": [{"t": m[2], "w": 1, "c": 1}] + [{"t": "", "w": 1, "fill": "#fff"}] * (n - 1), "total": "?"}]}
    m = _re.search(rf"(\w+) receives {_F} of the money and (\w+) receives {_F}", p)
    if m: a, b, c, d = int(m[2]), int(m[3]), int(m[5]), int(m[6]); return {"kind": "bars", "rows": [{"segs": [{"t": f"{m[1]} {a}/{b}", "w": a / b}, {"t": f"{m[4]} {c}/{d}", "w": c / d, "c": 2}, {"t": "the rest", "w": 1 - a / b - c / d, "c": 1}], "total": "all the money"}]}
    m = _re.search(rf"Explain why {_F} and {_F} are equivalent", p)
    if m: return STRIPS([(int(m[1]), int(m[2])), (int(m[3]), int(m[4]))])
    return None
