# -*- coding: utf-8 -*-
"""Stage 9 · Unit 8 Fractions – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr

NOTES = {}

# =====================================================================================================
# 8.1 Fractions and recurring decimals
# =====================================================================================================
NOTES[(8, "8.1")] = L(
    H("Splitting the bill",
      "Splitting $10 between **8** friends gives exactly $1.25 each. Splitting it between **6** gives $1.666… – the calculator never finishes.",
      "Why does dividing by 8 end neatly but dividing by 6 doesn't? Think about it before you read on."),
    R("Fractions to decimals",
      "3/8 = 3 ÷ 8 = 0.375.",
      qq=num("m9u08s1t01", "Write 7/20 as a decimal.", 0.35, "", "0.35.")),
    I("Terminating or recurring?",
      "A fraction in its **simplest form** gives a **terminating** decimal if its denominator's prime factors are only **2s and 5s** (because it then fits into a power of 10). Otherwise the decimal **recurs**.",
      table=[["Fraction", "Denominator", "Primes", "Decimal"], ["3/8", "8", "2 × 2 × 2", "0.375 (terminates)"], ["7/40", "40", "2³ × 5", "0.175 (terminates)"], ["1/6", "6", "2 × 3", "0.1666… (recurs)"], ["5/11", "11", "11", "0.4545… (recurs)"]],
      then=["Always simplify first: 9/12 = 3/4 terminates, even though 12 has a factor 3."]),
    I("Recurring decimals to fractions",
      "Recurring digits are shown with dots: 0.3̇ = 0.333…, 0.4̇5̇ = 0.4545….",
      "To convert, let x = the decimal, multiply by 10 (one repeating digit) or 100 (two), and subtract:",
      "x = 0.4545…; 100x = 45.4545…; 99x = 45; x = 45/99 = **5/11**."),
    Y("Terminating?",
      mcq("m9u08s1t02", "Which gives a terminating decimal?", [("7/25", True, "25 = 5²."), ("7/15", False, "15 has a factor 3.")], "", "")),
    M("How do I work with recurring decimals?",
      "Simplify the fraction; factorise the denominator.",
      "Only 2s and 5s → terminating; otherwise recurring.",
      "To convert a recurring decimal: x = …, multiply by 10ⁿ (n = number of repeating digits).",
      "Subtract to remove the recurring part, solve, simplify."),
    W("One repeating digit",
      "Write 0.7̇ as a fraction.",
      [("10x = 7.777…", ""), ("9x = 7", ""), ("x = 7/9", "")],
      "7/9"),
    W("Two digits",
      "Write 0.1̇8̇ as a fraction.",
      [("100x = 18.1818…", ""), ("99x = 18", ""), ("x = 18/99 = 2/11", "")],
      "2/11"),
    W("Delayed repeat",
      "Write 0.16̇ (= 0.1666…) as a fraction.",
      [("10x = 1.666…, 100x = 16.666…", ""), ("90x = 15", ""), ("x = 15/90 = 1/6", "")],
      "1/6"),
    W("Decide",
      "Does 21/56 terminate?",
      [("21/56 = 3/8", "simplify"), ("8 = 2³ → yes", "")],
      "yes, 0.375"),
    Y("Convert",
      fr("m9u08s1t03", "Write 0.4̇ (0.444…) as a fraction.", 4, 9, "10x − x.", "4/9.")),
    ER("Not simplified first",
       "Does 6/15 give a terminating decimal?",
       ["15 = 3 × 5 has a 3", "so it recurs"],
       0,
       "Simplify first: 6/15 = 2/5, so it terminates (0.4).",
       [("6/15 = 2/5 → terminates", "")],
       "Find the first wrong line.", id="m9u08s1t04"),
    X("Checking the denominator before simplifying",
      "Always use the simplest form."),
    T("Real life",
      "Money splits that 'don't work out' (thirds, sixths) are recurring decimals, so banks must round."),
    K("What to remember",
      "Simplest form; only 2s and 5s → terminating.",
      "Recurring digits shown with dots.",
      "Convert with 10x or 100x and subtract.",
      "Simplify the final fraction."),
    stops=[
        (0, mcq("m9u08s1k01", "Before you go on: 10 ÷ 6 recurs because …", [("6 has a factor 3", True, ""), ("6 is even", False, "")], "", "")),
        (4, mcq("m9u08s1k02", "1/40 …", [("terminates", True, ""), ("recurs", False, "")], "", "")),
        (9, fr("m9u08s1k03", "0.4545… as a fraction?", 5, 11, "", "")),
        (14, mcq("m9u08s1k04", "Quick check: 1/12 …", [("recurs", True, ""), ("terminates", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u08s1r01", "Terminating?", [("9/20", True, ""), ("9/14", False, "")], "", "", obj="O1"),
            mcq("m9u08s1r02", "Recurring?", [("5/9", True, ""), ("5/16", False, "")], "", "", obj="O1"),
            num("m9u08s1r03", "1/16 as a decimal?", 0.0625, "", "", obj="O1"),
            fr("m9u08s1r04", "0.2̇ as a fraction?", 2, 9, "", "", obj="O1"),
            fr("m9u08s1r05", "0.3̇6̇ as a fraction?", 4, 11, "36/99.", "", obj="O1"),
            mcq("m9u08s1r06", "12/30 …", [("terminates (2/5)", True, ""), ("recurs", False, "")], "", "", obj="O1"),
            fr("m9u08s1r07", "0.0̇9̇ as a fraction?", 1, 11, "", "", obj="O1"),
            mcq("m9u08s1r08", "2/3 as a decimal?", [("0.6̇", True, ""), ("0.6", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            fr("m9u08s1p01", "0.8̇1̇ as a fraction?", 9, 11, "", "", obj="O1"),
            fr("m9u08s1p02", "0.83̇ (0.8333…) as a fraction?", 5, 6, "90x = 75.", "", obj="O1"),
            fr("m9u08s1p03", "0.1̇2̇3̇ as a fraction?", 41, 333, "999x = 123.", "", obj="O1"),
            explain("m9u08s1p04", "Explain why 7/40 terminates but 7/30 does not.", [("40 = 2³ × 5", ["40|2.*5"]), ("30 has 3", ["3"])], 2, "40 = 2³ × 5 has only 2s and 5s; 30 = 2 × 3 × 5 has a factor 3 (and 7/30 cannot be simplified).", "", obj="O1"),
            num("m9u08s1p05", "Smallest whole number n > 1 for which 1/n recurs?", 3, "", "", obj="O1"),
            mcq("m9u08s1p06", "0.9̇ equals …", [("1", True, "9x = 9."), ("slightly less than 1", False, "")], "", "", obj="O1"),
            fr("m9u08s1p07", "1.2̇ as an improper fraction?", 11, 9, "", "", obj="O1"),
            mcq("m9u08s1p08", "How many of 1/2, 1/3, 1/4, 1/5, 1/6, 1/7 terminate?", [("3", True, "1/2, 1/4, 1/5."), ("4", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            fr("m9u08s1a01", "* Advanced. 0.2̇ + 0.3̇ as a fraction?", 5, 9, "", "", diff="H", obj="O1"),
            fr("m9u08s1a02", "* Advanced. 0.04̇5̇ (0.04545…) as a fraction?", 1, 22, "1000x − 10x = 45.", "", diff="VH", obj="O1"),
            explain("m9u08s1a03", "* Advanced. Explain why every recurring decimal is rational.", [("can be written as a fraction", ["fraction|a/b|integers"])], 1, "The subtracting method always gives (integer)/(integer), so it is a fraction – rational.", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m9u08s1m01", "1/8 …", [("terminates", True, ""), ("recurs", False, "")], "", "", obj="O1"),
            mcq("m9u08s1m02", "1/9 …", [("recurs", True, ""), ("terminates", False, "")], "", "", obj="O1"),
            fr("m9u08s1m03", "0.5̇?", 5, 9, "", "", obj="O1"),
            num("m9u08s1m04", "3/4 decimal?", 0.75, "", "", obj="O1"),
            fr("m9u08s1m05", "0.2̇7̇?", 3, 11, "", "", obj="O1"),
            mcq("m9u08s1m06", "7/35 …", [("terminates (1/5)", True, ""), ("recurs", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 8.2 Fractions and the order of operations
# =====================================================================================================
NOTES[(8, "8.2")] = L(
    H("Recipe maths",
      "A recipe needs **1¾ cups** of flour. You make it **2½ times** and then use **⅔ of a cup** for dusting the table.",
      "How much flour altogether? Which operation do you do first? Try it before you read on."),
    R("Order of operations",
      "Brackets, indices, × ÷, then + −.",
      qq=num("m9u08s2t01", "Work out 3 + 4 × 2.", 11, "", "11.")),
    I("Fractions follow the same order",
      "1¾ × 2½ + ⅔: multiply first. Use improper fractions: 7/4 × 5/2 = 35/8.",
      "Then add: 35/8 + 2/3 = 105/24 + 16/24 = 121/24 = **5 1/24** cups.",
      "Estimate: 1¾ × 2½ ≈ 4.4, plus about 0.7, gives about 5 ✓."),
    I("Indices and brackets with fractions",
      "(½)² = ¼, so 3 − (½)² × 2 = 3 − ½ = 2½.",
      "(⅔ + ⅙) ÷ ½ = (5/6) × 2 = 5/3 = 1⅔.",
      "Change mixed numbers to improper fractions before multiplying or dividing."),
    Y("Order",
      fr("m9u08s2t02", "Work out 1/2 + 1/3 × 3/4.", 3, 4, "Multiply first: 1/4.", "3/4.")),
    M("How do I calculate with fractions in the right order?",
      "Estimate the answer.",
      "Change mixed numbers to improper fractions.",
      "Follow BIDMAS: brackets, indices, × ÷, + −.",
      "Simplify; compare with the estimate."),
    W("Brackets",
      "Work out (2½ − 1⅓) × 6.",
      [("2½ − 1⅓ = 7/6", ""), ("7/6 × 6 = 7", "")],
      "7"),
    W("Index",
      "Work out 1 + (⅔)² ÷ 4/9.",
      [("(⅔)² = 4/9", ""), ("4/9 ÷ 4/9 = 1", ""), ("1 + 1 = 2", "")],
      "2"),
    W("Mixed",
      "Work out 3⅕ − 1½ × 1⅓.",
      [("1½ × 1⅓ = 3/2 × 4/3 = 2", ""), ("3⅕ − 2 = 1⅕", "")],
      "1⅕"),
    W("Estimate",
      "Estimate 4⅞ × 2⅒ − 3⅓.",
      [("≈ 5 × 2 − 3 = 7", "")],
      "about 7"),
    Y("Index",
      fr("m9u08s2t03", "Work out 2 − (1/2)² × 4.", 1, 1, "", "1.")),
    ER("Left to right",
       "Work out 1/2 + 1/2 × 1/2.",
       ["1/2 + 1/2 = 1", "1 × 1/2 = 1/2"],
       0,
       "Multiply first: 1/2 × 1/2 = 1/4, then 1/2 + 1/4 = 3/4.",
       [("1/2 × 1/2 = 1/4", ""), ("1/2 + 1/4 = 3/4", "")],
       "Find the first wrong line.", id="m9u08s2t04"),
    X("Working left to right",
      "× and ÷ come before + and −, also with fractions."),
    T("Real life",
      "Scaling recipes, cutting materials and mixing paint all combine fraction operations."),
    K("What to remember",
      "Same order of operations for fractions.",
      "Improper fractions for × and ÷.",
      "Estimate first.",
      "Simplify at the end."),
    stops=[
        (0, fr("m9u08s2k01", "A cake recipe needs 1 3/4 cups of flour. You make it 2 1/2 times and use another 2/3 of a cup to dust the table. How many cups of flour do you use altogether?", 121, 24, "Multiply first: 7/4 × 5/2. Then add.", "First 1 3/4 × 2 1/2, then + 2/3: together 121/24, which is 5 1/24 cups.", errs=[(35 / 8, "Add the 2/3 of a cup for the table, too.")])),
        (4, fr("m9u08s2k02", "7/4 × 5/2?", 35, 8, "", "")),
        (9, fr("m9u08s2k03", "(2/3 + 1/6) ÷ 1/2?", 5, 3, "", "")),
        (14, fr("m9u08s2k04", "Quick check: 1 − 1/2 × 1/2?", 3, 4, "", "")),
    ],
    practice={
        "req": [
            fr("m9u08s2r01", "1/4 + 1/2 × 1/2?", 1, 2, "", "", obj="O2"),
            fr("m9u08s2r02", "(1/4 + 1/2) × 2?", 3, 2, "", "", obj="O2"),
            fr("m9u08s2r03", "2/3 × 3/4 − 1/4?", 1, 4, "", "", obj="O2"),
            fr("m9u08s2r04", "(1/3)² + 1/3?", 4, 9, "", "", obj="O2"),
            fr("m9u08s2r05", "1½ × 2⅔?", 4, 1, "", "", obj="O2"),
            fr("m9u08s2r06", "5 − 3/4 ÷ 1/4?", 2, 1, "", "", obj="O2"),
            fr("m9u08s2r07", "(2 − 1/2)²?", 9, 4, "", "", obj="O2"),
            fr("m9u08s2r08", "1/2 ÷ 1/4 + 1/3?", 7, 3, "", "", obj="O2"),
        ],
        "prac": [
            fr("m9u08s2p01", "2⅓ + 1⅓ × 1½?", 13, 3, "", "", obj="O2"),
            fr("m9u08s2p02", "(3/5 − 1/4) ÷ 7/10?", 1, 2, "", "", obj="O2"),
            fr("m9u08s2p03", "3 − (2/3)² × 9/2?", 1, 1, "", "", obj="O2"),
            explain("m9u08s2p04", "Explain why 1/2 + 1/3 × 6 = 2½, not 5.", [("multiply first", ["multiply first|× first|times first|before"]), ("1/3 × 6 = 2", ["= ?2"])], 2, "Multiply before adding: 1/3 × 6 = 2, then 1/2 + 2 = 2½. Adding first would wrongly give 5/6 × 6 = 5.", "", obj="O2"),
            mcq("m9u08s2p05", "Best estimate of 3⅞ × 1⅞ + ⅞?", [("about 8", True, "4 × 2 + 1."), ("about 4", False, "")], "", "", obj="O2"),
            fr("m9u08s2p06", "A tank holds 12 L. It is 3/4 full; 2½ L are used, then 1/3 of a litre is added. Litres now?", 41, 6, "9 − 2½ + 1/3.", "", obj="O2"),
            fr("m9u08s2p07", "(1½)² − 1¼?", 1, 1, "", "", obj="O2"),
            fr("m9u08s2p08", "4/5 ÷ (2/5 + 2/5)?", 1, 1, "", "", obj="O2"),
        ],
        "adv": [
            fr("m9u08s2a01", "* Advanced. (1/2 + 1/3)² ÷ (1/2 − 1/3)?", 25, 6, "(5/6)² ÷ 1/6.", "", diff="VH", obj="O2"),
            fr("m9u08s2a02", "* Advanced. 2 − 1/(1 + 1/2)?", 4, 3, "1 + 1/2 = 3/2.", "", diff="H", obj="O2"),
            explain("m9u08s2a03", "* Advanced. Insert brackets to make 1/2 + 1/2 × 4 = 4 true. Explain.", [("(1/2 + 1/2) × 4", ["\\(1/2 ?\\+ ?1/2\\)|\\(½ ?\\+ ?½\\)"])], 1, "(1/2 + 1/2) × 4 = 1 × 4 = 4.", "", diff="H", obj="O2"),
        ],
        "more": [
            fr("m9u08s2m01", "1/2 × 1/2 + 1/2?", 3, 4, "", "", obj="O2"),
            fr("m9u08s2m02", "(1/2)²?", 1, 4, "", "", obj="O2"),
            fr("m9u08s2m03", "1 − 1/3 × 3/2?", 1, 2, "", "", obj="O2"),
            fr("m9u08s2m04", "2 × (1/4 + 1/4)?", 1, 1, "", "", obj="O2"),
            fr("m9u08s2m05", "1/3 + 1/3 ÷ 1/3?", 4, 3, "", "", obj="O2"),
            fr("m9u08s2m06", "1½ × 2?", 3, 1, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 8.3 Multiplying fractions
# =====================================================================================================
NOTES[(8, "8.3")] = L(
    H("Big numbers, small answer",
      "A garden is 15/16 of an acre. Of that, 8/9 is lawn, and 3/10 of the lawn is reseeded.",
      "Multiplying 15 × 8 × 3 and 16 × 9 × 10 gives big numbers. Is there a shortcut? Think about it before you read on."),
    R("Multiplying fractions",
      "Multiply numerators and denominators: 2/3 × 4/5 = 8/15.",
      qq=fr("m9u08s3t01", "Work out 3/4 × 2/7.", 3, 14, "", "6/28 = 3/14.")),
    I("Cancelling first",
      "Before multiplying, **cancel** any numerator with any denominator that share a common factor.",
      "15/16 × 8/9 × 3/10: cancel 8 with 16 (÷ 8) and 15 with 10 (÷ 5). The tops are now 3, 1, 3 and the bottoms 2, 9, 2: 9/36.",
      "Then 9/36 = **1/4** acre reseeded. Cancelling first keeps the numbers small."),
    I("Integers and mixed numbers",
      "An integer n is n/1: 18 × 5/12 → cancel 18 and 12 (÷ 6) → 3 × 5/2 = **15/2 = 7½**.",
      "Mixed numbers: change to improper fractions first: 2⅔ × 1⅛ = 8/3 × 9/8 = **3** (cancel the 8s, and 9 with 3).",
      "Estimate: 2⅔ × 1⅛ ≈ 3 × 1 = 3 ✓."),
    Y("Cancel",
      fr("m9u08s3t02", "Work out 4/9 × 3/8 (cancel first).", 1, 6, "Cancel 4/8 and 3/9.", "1/6.")),
    M("How do I multiply fractions efficiently?",
      "Change integers to n/1 and mixed numbers to improper fractions.",
      "Cancel common factors between any numerator and any denominator.",
      "Multiply the numerators and the denominators.",
      "Convert to a mixed number if needed; check with an estimate."),
    W("Integer",
      "Work out 21 × 4/35.",
      [("cancel 21 and 35 (÷ 7): 3 × 4/5", ""), ("12/5 = 2⅖", "")],
      "2⅖"),
    W("Mixed numbers",
      "Work out 3¾ × 2⅖.",
      [("15/4 × 12/5", ""), ("cancel: 3/1 × 3/1", ""), ("= 9", "")],
      "9"),
    W("Three fractions",
      "Work out 5/6 × 9/10 × 4/3.",
      [("5/6 × 9/10 = 45/60 = 3/4", "cancel 5 with 10, 9 with 6"), ("3/4 × 4/3 = 1", "")],
      "1"),
    W("Fraction of an amount",
      "5/8 of 2⅖ kg.",
      [("5/8 × 12/5 = 12/8 = 3/2", "")],
      "1½ kg"),
    Y("Mixed",
      fr("m9u08s3t03", "Work out 1⅓ × 2¼.", 3, 1, "4/3 × 9/4.", "3.")),
    ER("Cancelled across an addition",
       "Work out 2/3 + 3/4.",
       ["cancel the 3s: 2/1 + 1/4 = 2¼"],
       0,
       "You can only cancel when MULTIPLYING. 2/3 + 3/4 = 8/12 + 9/12 = 17/12.",
       [("8/12 + 9/12 = 17/12 = 1 5/12", "")],
       "Find the first wrong line.", id="m9u08s3t04"),
    X("Cancelling when adding",
      "Cancelling works for × only."),
    T("Real life",
      "Scaling recipes (¾ of 2⅔ cups) and probability calculations use fraction multiplication."),
    K("What to remember",
      "Integers → n/1; mixed → improper.",
      "Cancel before multiplying.",
      "Multiply tops and bottoms.",
      "Only cancel in multiplication."),
    stops=[
        (0, fr("m9u08s3k01", "A garden is 15/16 of an acre. 8/9 of it is lawn, and 3/10 of the lawn is reseeded. What fraction of an acre is reseeded?", 1, 4, "“Of” means multiply. Cancel before you multiply.", "15/16 × 8/9 × 3/10 = 1/4.", errs=[(5 / 6, "That is the whole lawn. Only 3/10 of it is reseeded.")])),
        (4, fr("m9u08s3k02", "18 × 5/12?", 15, 2, "", "")),
        (9, fr("m9u08s3k03", "2⅔ × 1⅛?", 3, 1, "", "")),
        (14, fr("m9u08s3k04", "Quick check: 6/7 × 7/12?", 1, 2, "", "")),
    ],
    practice={
        "req": [
            fr("m9u08s3r01", "2/5 × 5/8?", 1, 4, "", "", obj="O3"),
            fr("m9u08s3r02", "3/10 × 5/9?", 1, 6, "", "", obj="O3"),
            fr("m9u08s3r03", "14 × 3/7?", 6, 1, "", "", obj="O3"),
            fr("m9u08s3r04", "9/16 × 8/27?", 1, 6, "", "", obj="O3"),
            fr("m9u08s3r05", "1½ × 2/3?", 1, 1, "", "", obj="O3"),
            fr("m9u08s3r06", "2½ × 1⅕?", 3, 1, "", "", obj="O3"),
            fr("m9u08s3r07", "12 × 5/18?", 10, 3, "", "", obj="O3"),
            fr("m9u08s3r08", "4/15 × 10/12?", 2, 9, "", "", obj="O3"),
        ],
        "prac": [
            fr("m9u08s3p01", "3⅓ × 2⅐ … i.e. 10/3 × 15/7?", 50, 7, "", "", obj="O3"),
            fr("m9u08s3p02", "7/12 × 18/35 × 5/3?", 1, 2, "", "", obj="O3"),
            fr("m9u08s3p03", "4⅖ × 1 4/11?", 6, 1, "22/5 × 15/11.", "", obj="O3"),
            explain("m9u08s3p04", "Explain why cancelling before multiplying gives the same answer as simplifying afterwards.", [("dividing top and bottom by same number", ["same|divide|factor|equivalent"])], 1, "Cancelling divides a numerator and a denominator by the same factor, which is what simplifying the final fraction would do.", "", obj="O3"),
            fr("m9u08s3p05", "3/4 of 2⅔ hours, in hours?", 2, 1, "", "", obj="O3"),
            fr("m9u08s3p06", "(2/3)³?", 8, 27, "", "", obj="O3"),
            fr("m9u08s3p07", "A rectangle 1¾ m by 2⅖ m. Area (m²)?", 21, 5, "7/4 × 12/5.", "", obj="O3"),
            mcq("m9u08s3p08", "Estimate 5⅞ × 3⅒:", [("about 18", True, ""), ("about 8", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            fr("m9u08s3a01", "* Advanced. 2/3 × 3/4 × 4/5 × 5/6 × 6/7?", 2, 7, "Almost everything cancels.", "", diff="H", obj="O3"),
            fr("m9u08s3a02", "* Advanced. x × 5/6 = 2/3. x?", 4, 5, "", "", diff="H", obj="O3"),
            fr("m9u08s3a03", "* Advanced. (1 − 1/2)(1 − 1/3)(1 − 1/4)(1 − 1/5)?", 1, 5, "", "", diff="VH", obj="O3"),
        ],
        "more": [
            fr("m9u08s3m01", "1/2 × 4/5?", 2, 5, "", "", obj="O3"),
            fr("m9u08s3m02", "3/4 × 8?", 6, 1, "", "", obj="O3"),
            fr("m9u08s3m03", "5/6 × 3/10?", 1, 4, "", "", obj="O3"),
            fr("m9u08s3m04", "1¼ × 4?", 5, 1, "", "", obj="O3"),
            fr("m9u08s3m05", "2/9 × 9/2?", 1, 1, "", "", obj="O3"),
            fr("m9u08s3m06", "7/8 × 4/7?", 1, 2, "", "", obj="O3"),
        ],
    },
)
NOTES[(8, "8.3")]["practice"]["prac"][0] = fr("m9u08s3p01", "3⅓ × 2 1/7?", 50, 7, "10/3 × 15/7.", "50/7 = 7 1/7.", obj="O3")

# =====================================================================================================
# 8.4 Dividing fractions
# =====================================================================================================
NOTES[(8, "8.4")] = L(
    H("Ribbon",
      "A craft shop has **7½ m** of ribbon. Each bow needs **⅝ m**.",
      "How many bows can be made? Try it before you read on."),
    R("Reciprocals",
      "The reciprocal of 5/8 is 8/5; of 4 is 1/4.",
      qq=fr("m9u08s4t01", "Reciprocal of 3/7?", 7, 3, "", "7/3.")),
    I("Dividing by a fraction",
      "To divide, **multiply by the reciprocal** of the divisor (turn it upside down).",
      "7½ ÷ ⅝ = 15/2 × 8/5 → cancel 15/5 and 8/2 → 3 × 4 = **12 bows**.",
      "Cancel only after changing ÷ to ×."),
    I("Why it works",
      "Dividing by ⅝ asks 'how many ⅝s fit?'. Dividing by any number b is the same as multiplying by 1/b, and 1 ÷ ⅝ = 8/5.",
      "Check: 12 × ⅝ = 60/8 = 7½ ✓. Dividing a positive number by a fraction between 0 and 1 makes it bigger."),
    Y("Divide",
      fr("m9u08s4t02", "Work out 3/4 ÷ 3/8.", 2, 1, "3/4 × 8/3.", "2.")),
    M("How do I divide fractions?",
      "Change integers to n/1 and mixed numbers to improper fractions.",
      "Keep the first fraction, change ÷ to ×, flip the second.",
      "Cancel, then multiply.",
      "Check by multiplying back."),
    W("Integer divisor",
      "Work out 4/5 ÷ 6.",
      [("4/5 × 1/6", ""), ("cancel 4 and 6: 2/5 × 1/3 = 2/15", "")],
      "2/15"),
    W("Mixed numbers",
      "Work out 3⅓ ÷ 1¼.",
      [("10/3 × 4/5", ""), ("cancel: 2/3 × 4/1 = 8/3", "")],
      "2⅔"),
    W("Integer ÷ fraction",
      "Work out 9 ÷ ¾.",
      [("9/1 × 4/3 = 12", "")],
      "12"),
    W("Problem",
      "A 2¼ L jug fills glasses of 3/8 L. How many?",
      [("9/4 × 8/3 = 6", "")],
      "6"),
    Y("Mixed",
      fr("m9u08s4t03", "Work out 2½ ÷ 1⅞.", 4, 3, "5/2 × 8/15.", "4/3.")),
    ER("Flipped the wrong fraction",
       "Work out 2/3 ÷ 4/5.",
       ["3/2 × 4/5 = 12/10 = 6/5"],
       0,
       "Flip the DIVISOR (second fraction): 2/3 × 5/4 = 10/12 = 5/6.",
       [("2/3 × 5/4 = 5/6", "")],
       "Find the first wrong line.", id="m9u08s4t04"),
    X("Flipping the first fraction",
      "Keep, change, flip – the second one."),
    T("Real life",
      "How many ¾-hour lessons fit in a day, or ⅝ m pieces in a length – all fraction division."),
    K("What to remember",
      "÷ fraction = × reciprocal.",
      "Flip the second fraction only.",
      "Improper fractions first.",
      "Check by multiplying."),
    stops=[
        (0, num("m9u08s4k01", "A craft shop has 7 1/2 metres of ribbon. Each bow needs 5/8 of a metre. How many bows can be made?", 12, "Divide 7 1/2 by 5/8.", "15/2 × 8/5 = 12.", errs=[(4.6875, "That is 7 1/2 × 5/8. How many times does 5/8 fit into 7 1/2?")])),
        (4, mcq("m9u08s4k02", "To divide by 5/8, multiply by …", [("8/5", True, ""), ("5/8", False, "")], "", "")),
        (9, fr("m9u08s4k03", "4/5 ÷ 6?", 2, 15, "", "")),
        (14, num("m9u08s4k04", "Quick check: 9 ÷ 3/4?", 12, "", "")),
    ],
    practice={
        "req": [
            fr("m9u08s4r01", "1/2 ÷ 1/4?", 2, 1, "", "", obj="O4"),
            fr("m9u08s4r02", "2/3 ÷ 1/6?", 4, 1, "", "", obj="O4"),
            fr("m9u08s4r03", "3/5 ÷ 9/10?", 2, 3, "", "", obj="O4"),
            fr("m9u08s4r04", "5/6 ÷ 5?", 1, 6, "", "", obj="O4"),
            fr("m9u08s4r05", "6 ÷ 2/3?", 9, 1, "", "", obj="O4"),
            fr("m9u08s4r06", "1½ ÷ 3/4?", 2, 1, "", "", obj="O4"),
            fr("m9u08s4r07", "4⅕ ÷ 1⅖?", 3, 1, "", "", obj="O4"),
            fr("m9u08s4r08", "7/8 ÷ 7/4?", 1, 2, "", "", obj="O4"),
        ],
        "prac": [
            fr("m9u08s4p01", "3¾ ÷ 2½?", 3, 2, "", "", obj="O4"),
            num("m9u08s4p02", "How many 2/5 L bottles from 12 L?", 30, "", "", obj="O4"),
            fr("m9u08s4p03", "(5/9 ÷ 10/3) × 6?", 1, 1, "", "", obj="O4"),
            explain("m9u08s4p04", "Explain why 4 ÷ 1/2 = 8.", [("how many halves in 4", ["half|halves|how many"]), ("2 per whole", ["2|two|8"])], 2, "There are 2 halves in each whole, so 4 wholes contain 8 halves.", "", obj="O4"),
            fr("m9u08s4p05", "A 4½ m plank cut into ¾ m pieces. Pieces?", 6, 1, "", "", obj="O4"),
            fr("m9u08s4p06", "A car travels 52½ km in ¾ hour. Speed (km/h)?", 70, 1, "", "", obj="O4"),
            fr("m9u08s4p07", "2 2/9 ÷ 1 1/9?", 2, 1, "", "", obj="O4"),
            mcq("m9u08s4p08", "Bigger answer?", [("6 ÷ 1/3", True, "18."), ("6 ÷ 3", False, "2.")], "", "", obj="O4"),
        ],
        "adv": [
            fr("m9u08s4a01", "* Advanced. x ÷ 2/3 = 9/4. x?", 3, 2, "", "", diff="H", obj="O4"),
            fr("m9u08s4a02", "* Advanced. (1¼ ÷ 5/8) ÷ (2/3 ÷ 1/6)?", 1, 2, "2 ÷ 4.", "", diff="VH", obj="O4"),
            explain("m9u08s4a03", "* Advanced. Is a ÷ b always smaller than a (a, b positive)? Use fractions.", [("no", ["\\bno\\b|not"]), ("b < 1 gives bigger", ["less than 1|fraction|bigger|larger"])], 2, "No: if 0 < b < 1, a ÷ b is bigger, e.g. 3 ÷ ½ = 6.", "", diff="H", obj="O4"),
        ],
        "more": [
            fr("m9u08s4m01", "1 ÷ 1/3?", 3, 1, "", "", obj="O4"),
            fr("m9u08s4m02", "3/4 ÷ 1/4?", 3, 1, "", "", obj="O4"),
            fr("m9u08s4m03", "2/5 ÷ 2?", 1, 5, "", "", obj="O4"),
            fr("m9u08s4m04", "5 ÷ 5/6?", 6, 1, "", "", obj="O4"),
            fr("m9u08s4m05", "1/2 ÷ 3/4?", 2, 3, "", "", obj="O4"),
            fr("m9u08s4m06", "2½ ÷ ½?", 5, 1, "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 8.5 Making calculations easier
# =====================================================================================================
NOTES[(8, "8.5")] = L(
    H("Mental maths race",
      "Two students race to work out **0.25 × 36 × 4** and **4.7 × 9 + 4.7**. One uses a calculator; the other spots shortcuts.",
      "What shortcuts can you see? Try it before you read on."),
    R("Laws of arithmetic",
      "a × b = b × a; a(b + c) = ab + ac.",
      qq=num("m9u08s5t01", "Work out 25 × 4 × 7.", 700, "", "700.")),
    I("Strategies",
      table=[["Strategy", "Example"], ["reorder (commutative)", "0.25 × 36 × 4 = (0.25 × 4) × 36 = 36"], ["factor out (distributive)", "4.7 × 9 + 4.7 = 4.7 × 10 = 47"], ["decimal ↔ fraction", "0.125 × 64 = ⅛ × 64 = 8"], ["compensate", "3.99 × 6 = 4 × 6 − 0.06 = 23.94"], ["split a number", "15 × 2.4 = 10 × 2.4 + 5 × 2.4 = 24 + 12 = 36"]]),
    I("Choosing a method",
      "Look for: numbers that make 1, 10 or 100 together; a common factor; a decimal that is a simple fraction (0.5, 0.25, 0.2, 0.125); numbers close to a round number.",
      "Write the steps if the calculation is long – mental doesn't mean no working."),
    Y("Common factor",
      num("m9u08s5t02", "Work out 3.6 × 7 + 3.6 × 3.", 36, "3.6 × 10.", "36.")),
    M("How do I make a calculation easier?",
      "Look at the numbers before calculating.",
      "Reorder or regroup to make friendly numbers.",
      "Use fractions for easy decimals, or factor out a common number.",
      "Check with an estimate."),
    W("Fraction for a decimal",
      "Work out 0.75 × 2.8.",
      [("¾ × 2.8 = 2.8 ÷ 4 × 3", ""), ("0.7 × 3 = 2.1", "")],
      "2.1"),
    W("Compensate",
      "Work out 19.8 × 5.",
      [("20 × 5 − 0.2 × 5", ""), ("100 − 1 = 99", "")],
      "99"),
    W("Distributive with fractions",
      "Work out ⅗ × 17 + ⅗ × 3.",
      [("⅗ × 20 = 12", "")],
      "12"),
    W("Division as a fraction",
      "Work out 4.8 ÷ 0.125.",
      [("÷ ⅛ = × 8", ""), ("38.4", "")],
      "38.4"),
    Y("Reorder",
      num("m9u08s5t03", "Work out 0.2 × 47 × 5.", 47, "0.2 × 5 = 1.", "47.")),
    ER("Distributive misused",
       "Work out 6 × 2.5 + 4 × 2.5 easily.",
       ["= (6 × 4) × 2.5 = 60"],
       0,
       "Factor out 2.5 and ADD the others: (6 + 4) × 2.5 = 25.",
       [("(6 + 4) × 2.5 = 25", "")],
       "Find the first wrong line.", id="m9u08s5t04"),
    X("Multiplying instead of adding the other factors",
      "ab + ac = a(b + c)."),
    T("Real life",
      "Shop assistants and engineers use these tricks to estimate and check quickly."),
    K("What to remember",
      "Reorder for friendly products.",
      "Factor out common numbers.",
      "Swap decimals for fractions.",
      "Compensate near round numbers."),
    stops=[
        (0, num("m9u08s5k01", "Before you go on: 4.7 × 9 + 4.7?", 47, "", "")),
        (4, num("m9u08s5k02", "0.125 × 64?", 8, "", "")),
        (9, num("m9u08s5k03", "3.99 × 6?", 23.94, "", "")),
        (14, num("m9u08s5k04", "Quick check: 0.5 × 88?", 44, "", "")),
    ],
    practice={
        "req": [
            num("m9u08s5r01", "4 × 37 × 0.25?", 37, "", "", obj="O5"),
            num("m9u08s5r02", "8.3 × 6 + 8.3 × 4?", 83, "", "", obj="O5"),
            num("m9u08s5r03", "0.5 × 7.6?", 3.8, "", "", obj="O5"),
            num("m9u08s5r04", "2.99 × 3?", 8.97, "", "", obj="O5"),
            num("m9u08s5r05", "0.2 × 45?", 9, "", "", obj="O5"),
            num("m9u08s5r06", "12 × 1.5?", 18, "", "", obj="O5"),
            num("m9u08s5r07", "5.2 × 11 − 5.2?", 52, "", "", obj="O5"),
            num("m9u08s5r08", "6 ÷ 0.25?", 24, "", "", obj="O5"),
        ],
        "prac": [
            num("m9u08s5p01", "0.375 × 48?", 18, "⅜ × 48.", "", obj="O5"),
            num("m9u08s5p02", "49 × 0.6 + 51 × 0.6?", 60, "", "", obj="O5"),
            num("m9u08s5p03", "7.95 × 4?", 31.8, "", "", obj="O5"),
            explain("m9u08s5p04", "Describe a quick way to work out 0.25 × 9.6 × 40.", [("0.25 × 40 = 10", ["10|0\\.25 ?× ?40"]), ("× 9.6 = 96", ["96"])], 2, "Reorder: 0.25 × 40 = 10, then 10 × 9.6 = 96.", "", obj="O5"),
            num("m9u08s5p05", "2/3 × 18.6 + 1/3 × 18.6?", 18.6, "", "", obj="O5"),
            num("m9u08s5p06", "1.25 × 3.2 × 8?", 32, "1.25 × 8 = 10.", "", obj="O5"),
            num("m9u08s5p07", "99 × 1.7?", 168.3, "100 × 1.7 − 1.7.", "", obj="O5"),
            num("m9u08s5p08", "7.2 ÷ 0.2?", 36, "", "", obj="O5"),
        ],
        "adv": [
            num("m9u08s5a01", "* Advanced. 0.125 × 17 × 16 × 0.5?", 17, "", "", diff="H", obj="O5"),
            num("m9u08s5a02", "* Advanced. 4.6² − 3.4² (difference of two squares)?", 9.6, "(4.6 + 3.4)(4.6 − 3.4).", "", diff="VH", obj="O5"),
            explain("m9u08s5a03", "* Advanced. Explain a quick way to find 2.5% of 360.", [("10% then quarter / 1/40", ["36|1/40|quarter|÷ ?4|9"])], 1, "10% is 36, and 2.5% is a quarter of that: 9.", "", diff="H", obj="O5"),
        ],
        "more": [
            num("m9u08s5m01", "25 × 3 × 4?", 300, "", "", obj="O5"),
            num("m9u08s5m02", "0.5 × 18?", 9, "", "", obj="O5"),
            num("m9u08s5m03", "3 × 9.9?", 29.7, "", "", obj="O5"),
            num("m9u08s5m04", "2.4 × 5 + 2.4 × 5?", 24, "", "", obj="O5"),
            num("m9u08s5m05", "0.25 × 20?", 5, "", "", obj="O5"),
            num("m9u08s5m06", "4 ÷ 0.5?", 8, "", "", obj="O5"),
        ],
    },
)

# ---- question pictures (Dec 2026): fraction grids for products of fractions, fraction strips for division (how many of one
# fit in the other), split area models for mixed numbers and for the mental-method decimals ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, frac_rows, frac_of
_DEC = {"0.5": (1, 2), "0.25": (1, 4), "0.75": (3, 4), "0.2": (1, 5), "0.125": (1, 8), "0.375": (3, 8)}
_U = {"½": (1, 2), "⅓": (1, 3), "⅔": (2, 3), "¼": (1, 4), "¾": (3, 4), "⅕": (1, 5), "⅖": (2, 5), "⅗": (3, 5), "⅘": (4, 5), "⅙": (1, 6), "⅛": (1, 8), "⅞": (7, 8), "⅒": (1, 10)}
_FR = r"(\d+ \d+/\d+|\d*[½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅞⅒]|\d+/\d+|\d+)"


def fr(t):
    """'2 1/7' → (2, 1, 7); '1½' → (1, 1, 2); '3/4' → (0, 3, 4); '6' → (6, 0, 1)"""
    t = t.strip()
    if t[-1] in _U: return (int(t[:-1] or 0),) + _U[t[-1]]
    m = _re.fullmatch(r"(?:(\d+) )?(\d+)/(\d+)", t)
    if m: return (int(m[1] or 0), int(m[2]), int(m[3]))
    return (int(t), 0, 1)


def split(t):
    w, n, d = fr(t)
    return [str(w), f"{n}/{d}"] if w and n else [t]


def _pic(q):
    p = _re.sub(r" Give your answer as .*$", "", q["prompt"].replace("* Advanced. ", ""))
    m = _re.match(rf"^{_FR} ([×÷]) {_FR}\?$", p)
    if m:
        (w1, n1, d1), (w2, n2, d2) = fr(m[1]), fr(m[3])
        if m[2] == "×":
            if not w1 and not w2 and d1 <= 10 and d2 <= 10: return {"kind": "fracgrid", "c": d1, "r": d2, "a": n1, "b": n2}
            for (wa, na, da), (wb, nb, db) in (((w1, n1, d1), (w2, n2, d2)), ((w2, n2, d2), (w1, n1, d1))):
                if na == 0 and wa and not wb and wa % db == 0 and db <= 20: return frac_of(nb, db, wa)   # a whole number times a fraction: that fraction of it
            if (w1 and n1) or (w2 and n2): return {"kind": "areamodel", "side": split(m[1]), "top": split(m[3]), "cells": [[""] * len(split(m[3])) for _ in split(m[1])]}
            return None
        a, b = w1 * d1 + n1, w2 * d2 + n2   # numerators over d1 and d2
        if not n1 and w1 <= 6 and d2 <= 8: return {"kind": "bars", "rows": frac_rows(w1 * d2, d2, m[1]) + frac_rows(b, d2, m[3]), "note": f"how many lots of {m[3]} fit into {m[1]}?"}
        if not n2 and w2 <= 8 and d1 <= 12: return {"kind": "bars", "rows": frac_rows(a, d1, m[1]), "note": f"share it into {w2} equal parts"}
        if d1 <= 12 and d2 <= 12 and a <= 5 * d1 and b <= 5 * d2 and a and b:
            return {"kind": "bars", "rows": frac_rows(a, d1, m[1]) + frac_rows(b, d2, m[3]), "note": f"how many lots of {m[3]} fit into {m[1]}?"}
        return None
    m = _re.match(r"^(0\.\d+) × (\d+)\?$", p)
    if m and m[1] in _DEC: return frac_of(*_DEC[m[1]], int(m[2]))
    m = _re.match(r"^(\d+/\d+) × ([\d.]+) \+ (\d+/\d+) × \2\?$", p)
    if m: return {"kind": "areamodel", "side": [m[2]], "top": [m[1], f"+ {m[3]}"], "cells": [["", ""]]}
    m = _re.match(r"^([\d.]+) × (\d+) ([+−]) \1 × (\d+)\?$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2], f"{m[3]} {m[4]}"], "cells": [["", ""]]}
    m = _re.match(r"^(\d+) × ([\d.]+) \+ (\d+) × \2\?$", p)
    if m: return {"kind": "areamodel", "side": [m[2]], "top": [m[1], f"+ {m[3]}"], "cells": [["", ""]]}
    m = _re.match(r"^([\d.]+) × (\d+) − \1\?$", p)
    if m: return {"kind": "areamodel", "side": [m[1]], "top": [m[2], "− 1"], "cells": [["", ""]]}
    m = _re.match(r"^(\d+(?:\.\d+)?) × (\d+(?:\.\d+)?)\?$", p)
    if m:
        a, b = m[1], m[2]
        for x, y in ((a, b), (b, a)):
            v = float(x)
            if "." in x and abs(round(v) - v) <= 0.05 and round(v) > 0: return {"kind": "areamodel", "side": [y], "top": [str(round(v)), f"− {round(round(v) - v, 2)}"], "cells": [["", ""]]}
            if x.startswith("99"): return {"kind": "areamodel", "side": [y], "top": ["100", "− 1"], "cells": [["", ""]]}
        if "." in b and float(b) > 1: return {"kind": "areamodel", "side": [a], "top": [b.split(".")[0], f"0.{b.split('.')[1]}"], "cells": [["", ""]]}
    m = _re.match(r"^([\d.]+) ÷ (0\.\d+)\?$", p)
    if m: return {"kind": "bars", "rows": [{"label": m[1], "segs": [{"t": m[2], "w": 1, "c": 1}] * 3 + [{"t": "…", "w": 1}, {"t": "how many?", "w": 3, "fill": "#fff"}]}]}
    m = _re.match(rf"^\(({_FR.strip('()')})\)([²³])\?$", p)
    if m:
        w, n, d = fr(m[1]); k = 2 if m[2] == "²" else 3
        return {"kind": "bars", "rows": [{"label": f"({m[1]}){m[2]}", "segs": [{"t": m[1], "w": 1}] * k}], "note": "multiply these together"}
    return None


add_figs(NOTES, {
    "m9u08s3p05": {"kind": "bars", "rows": [{"label": "2⅔ hours", "segs": [{"t": "", "w": 1, "c": 0}] * 3 + [{"t": "", "w": 1, "fill": "#fff"}]}], "note": "3/4 of it"},
    "m9u08s3p07": {"kind": "shape", "pts": [[0, 0], [7, 0], [7, 4.8], [0, 4.8]], "s": ["2⅖ m", "1¾ m", "", ""], "right": [0, 1, 2, 3]},
    "m9u08s4p02": {"kind": "bars", "rows": [{"label": "12 L", "segs": [{"t": "2/5 L", "w": 1, "c": 1}] * 4 + [{"t": "… how many?", "w": 3, "fill": "#fff"}]}]},
    "m9u08s4p05": {"kind": "bars", "rows": [{"label": "4½ m", "segs": [{"t": "¾ m", "w": 1, "c": 1}] * 3 + [{"t": "… how many?", "w": 3, "fill": "#fff"}]}]},
    "m9u08s4p06": {"kind": "bars", "rows": [{"label": "¾ hour", "segs": [{"t": "", "w": 1, "c": 1}] * 3 + [{"t": "", "w": 1, "fill": "#fff"}], "total": "52½ km"}], "note": "a full hour: ?"},
    "m9u08s2p06": {"kind": "bars", "rows": [{"label": "12 L tank", "segs": [{"t": "3 L", "w": 1, "c": 0}] * 3 + [{"t": "3 L", "w": 1, "fill": "#fff"}]}], "note": "then − 2½ L, then + 1/3 L"},
})
auto_figs(NOTES, _pic)


def _wall(q):
    """a calculation with several fractions: a strip for each different fraction in it (sizes only, the order of work is the learner's)"""
    p = _re.sub(r" Give your answer as .*$", "", q["prompt"].replace("* Advanced. ", ""))
    if not _re.fullmatch(r"[\d/½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅞⅒ ()+−×÷²?.]+", p) or p.count("/") + sum(p.count(c) for c in _U) < 2: return None
    fs = []
    for t in _re.findall(_FR, p):
        w, n, d = fr(t)
        if n and t not in fs and d <= 12 and w <= 2: fs.append(t)
    if not 1 <= len(fs) <= 4: return None
    rows = []
    for t in fs:
        w, n, d = fr(t); rows += frac_rows(w * d + n, d, t)
    return {"kind": "bars", "rows": rows}


auto_figs(NOTES, _wall)


def _tpic(q):
    p = _re.sub(r"\. Give your answer as .*$", ".", q["prompt"])
    p = _re.sub(r"^Work out (.+?)(?: using a quick method)?\.$", r"\1?", p)
    m = _re.match(r"^Find (\d+/\d+) of (\d+)\.$", p)
    if m: return _pic(dict(q, prompt=f"{m[1]} × {m[2]}?"))
    m = _re.search(r"How many pieces of length (\d+/\d+) m can be cut from (\d+) m", p)
    if m: return _pic(dict(q, prompt=f"{m[2]} ÷ {m[1]}?"))
    return _pic(dict(q, prompt=p)) or _wall(dict(q, prompt=p))


test_pic = _tpic
