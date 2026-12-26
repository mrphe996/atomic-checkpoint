# -*- coding: utf-8 -*-
"""Stage 7 · Unit 10 Percentages – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SF = " Give your answer as a fraction in its simplest form."


def fr(id, prompt, n, d, hint, reason, errs=(), **kw):
    return num(id, prompt + SF, n / d, hint, reason, errs=[((v[0] / v[1]) if isinstance(v, tuple) else v, f) for v, f in errs], tol=1e-6, **kw)


# =====================================================================================================
# 10.1 Fractions, decimals and percentages
# =====================================================================================================
NOTES[(10, "10.1")] = L(
    H("Battery levels",
      "Mia's phone shows **0.35** of its battery left, Leo's shows **3/8**, and Sam's says **36%**.",
      "Whose phone has the most charge left? Try it before you read on."),
    R("Per cent",
      "Per cent means 'out of 100': 45% = 45/100.",
      qq=num("m7u10s1t01", "Write 7/100 as a percentage.", 7, "Out of 100.", "7%.")),
    I("Three ways to write the same amount",
      table=[["Fraction", "Decimal", "Percentage"], ["1/2", "0.5", "50%"], ["1/4", "0.25", "25%"], ["3/4", "0.75", "75%"], ["1/5", "0.2", "20%"], ["1/10", "0.1", "10%"], ["1/8", "0.125", "12.5%"], ["1/3", "0.333…", "33 1/3%"]],
      then=["Learn the common ones – they make comparing quick."]),
    I("Converting",
      table=[["From → to", "Method", "Example"], ["% → decimal", "÷ 100", "36% = 0.36"], ["decimal → %", "× 100", "0.35 = 35%"], ["% → fraction", "over 100, then simplify", "36% = 36/100 = 9/25"], ["fraction → decimal", "numerator ÷ denominator", "3/8 = 3 ÷ 8 = 0.375"], ["fraction → %", "make it out of 100, or via the decimal", "3/8 = 0.375 = 37.5%"]],
      then=["Battery: 0.35 = 35%, 3/8 = 37.5%, 36%. Leo's phone (3/8) has the most charge."]),
    Y("Convert",
      num("m7u10s1t02", "Write 0.08 as a percentage.", 8, "× 100.", "8%.", errs=[(80, "0.08 × 100 = 8, not 80."), (0.8, "Multiply by 100.")])),
    M("How do I compare fractions, decimals and percentages?",
      "Choose one form – usually percentages or decimals.",
      "Convert each number using the methods in the table.",
      "Compare (line up decimal points, or compare percentages).",
      "Write the answer using the original numbers."),
    W("Percentage to fraction",
      "Write 45% as a fraction in its simplest form.",
      [("45% = 45/100", "per cent = out of 100"), ("÷ 5 top and bottom", "HCF of 45 and 100 is 5"), ("= 9/20", "")],
      "9/20", check="9 ÷ 20 = 0.45 = 45%. ✓"),
    W("Fraction to percentage",
      "Write 7/20 as a percentage.",
      [("× 5 top and bottom → 35/100", "make the denominator 100"), ("35%", "")],
      "35%"),
    W("An awkward fraction",
      "Write 5/16 as a decimal and as a percentage.",
      [("5 ÷ 16 = 0.3125", "short division with zeros"), ("0.3125 × 100 = 31.25%", "")],
      "0.3125 = 31.25%"),
    W("Ordering mixed forms",
      "Order, smallest first: 2/5, 0.38, 41%, 3/8.",
      [("2/5 = 40%, 0.38 = 38%, 41%, 3/8 = 37.5%", "all as percentages"), ("37.5% < 38% < 40% < 41%", "")],
      "3/8, 0.38, 2/5, 41%"),
    Y("Compare",
      mcq("m7u10s1t03", "Which is largest?", [("0.7", True, "70%."), ("2/3", False, "66.7%."), ("69%", False, "")], "Make them all percentages.", "0.7.")),
    ER("Moving the point the wrong way",
       "Write 0.6 as a percentage.",
       ["0.6 = 6%"],
       0,
       "0.6 × 100 = 60, so 0.6 = 60%. 6% would be 0.06.",
       [("0.6 × 100 = 60%", "")],
       "Find the first wrong line.", id="m7u10s1t04"),
    X("0.6 = 6%?",
      "No: multiply by 100. 0.6 = 60%, 0.06 = 6%."),
    T("Real life",
      "Phones show percentages, recipes use fractions and prices use decimals – being able to switch is useful every day."),
    K("What to remember",
      "% → decimal: ÷ 100; decimal → %: × 100.",
      "% → fraction: over 100, then simplify.",
      "Fraction → decimal: divide the numerator by the denominator.",
      "To compare, put everything in the same form."),
    stops=[
        (0, mcq("m7u10s1k01", "Before you go on: who has the most charge: 0.35, 3/8 or 36%?", [("3/8 (Leo)", True, "37.5%."), ("36% (Sam)", False, ""), ("0.35 (Mia)", False, "")], "Make them all percentages.", "3/8.")),
        (4, num("m7u10s1k02", "Write 3/5 as a percentage (%).", 60, "What do you multiply 5 by to get 100?", "3/5 = 60/100 = 60%.", errs=[(0.6, "That is the decimal. How many out of 100 is it?")])),
        (9, fr("m7u10s1k03", "Write 15% as a fraction.", 3, 20, "", "3/20.")),
        (14, num("m7u10s1k04", "Quick check: write 1/8 as a percentage (%).", 12.5, "Write it as a decimal first: 1 ÷ 8.", "1 ÷ 8 = 0.125, and 0.125 × 100 = 12.5: 12.5%.", errs=[(0.125, "That is the decimal. Multiply it by 100.")])),
    ],
    practice={
        "req": [
            num("m7u10s1r01", "Write 0.42 as a percentage.", 42, "", "42%.", obj="O1"),
            num("m7u10s1r02", "Write 9% as a decimal.", 0.09, "", "0.09.", obj="O1"),
            fr("m7u10s1r03", "Write 40% as a fraction.", 2, 5, "", "2/5.", obj="O1"),
            num("m7u10s1r04", "Write 3/4 as a percentage.", 75, "", "75%.", obj="O1"),
            num("m7u10s1r05", "Write 7/25 as a percentage.", 28, "", "28%.", obj="O1"),
            num("m7u10s1r06", "Write 3/8 as a decimal.", 0.375, "", "0.375.", obj="O1"),
            mcq("m7u10s1r07", "Which is smallest?", [("0.19", True, ""), ("1/5", False, "20%"), ("21%", False, "")], "", "", obj="O1"),
            fr("m7u10s1r08", "Write 0.85 as a fraction.", 17, 20, "", "17/20.", obj="O1"),
        ],
        "prac": [
            mcq("m7u10s1p01", "Smallest first: 0.6, 5/8, 61%", [("0.6, 61%, 5/8", True, "60, 61, 62.5."), ("5/8, 61%, 0.6", False, "")], "", "", obj="O1"),
            num("m7u10s1p02", "Write 11/40 as a percentage.", 27.5, "", "27.5%.", obj="O1"),
            fr("m7u10s1p03", "Write 62.5% as a fraction.", 5, 8, "", "5/8.", obj="O1"),
            mcq("m7u10s1p04", "In a test Ana scored 17/20 and Ben scored 84%. Who did better?", [("Ana", True, "85%."), ("Ben", False, "")], "", "", obj="O1"),
            num("m7u10s1p05", "Write 1/3 as a percentage to 1 decimal place.", 33.3, "", "33.3%.", obj="O1"),
            explain("m7u10s1p06", "Explain why 0.5 and 50% and 1/2 are the same.", [("50 out of 100", ["100|hundred"]), ("half", ["half|1/2"])], 2, "50% means 50 out of 100, which is a half; 0.5 is 5 tenths, also a half.", "", obj="O1"),
            num("m7u10s1p07", "28 out of 40 students walk. What percentage?", 70, "", "70%.", obj="O1"),
            mcq("m7u10s1p08", "Which is NOT equal to 0.2?", [("2%", True, ""), ("1/5", False, ""), ("20%", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m7u10s1a01", "* Advanced. Write 7/12 as a percentage to 1 decimal place.", 58.3, "", "58.3%.", diff="H", obj="O1"),
            mcq("m7u10s1a02", "* Advanced. Which fraction is between 30% and 35%?", [("1/3", True, "33.3%."), ("2/7", False, "28.6%."), ("3/8", False, "37.5%.")], "", "", diff="H", obj="O1"),
            num("m7u10s1a03", "* Advanced. A fraction with denominator 8 is between 60% and 70%. What is its numerator?", 5, "", "5/8 = 62.5%.", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u10s1m01", "Write 0.07 as a percentage.", 7, "", "7%.", obj="O1"),
            num("m7u10s1m02", "Write 65% as a decimal.", 0.65, "", "0.65.", obj="O1"),
            fr("m7u10s1m03", "Write 25% as a fraction.", 1, 4, "", "1/4.", obj="O1"),
            num("m7u10s1m04", "Write 9/10 as a percentage.", 90, "", "90%.", obj="O1"),
            num("m7u10s1m05", "Write 1/8 as a decimal.", 0.125, "", "0.125.", obj="O1"),
            mcq("m7u10s1m06", "Largest: 0.45, 4/9, 44%?", [("0.45", True, ""), ("4/9", False, "44.4%"), ("44%", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 10.2 Percentages large and small
# =====================================================================================================
NOTES[(10, "10.2")] = L(
    H("Bigger than 100%?",
      "A town had **8000** people. Ten years later its population is **150%** of what it was. A bank pays **0.5%** interest per year.",
      "How many people live in the town now? How much interest would $600 earn in a year? Try it before you read on."),
    R("10% and 1%",
      "10% of an amount = ÷ 10; 1% = ÷ 100. Build other percentages from these.",
      qq=num("m7u10s2t01", "Find 30% of 240.", 72, "10% = 24.", "3 × 24 = 72.")),
    I("Percentages greater than 100%",
      "100% is the whole amount. More than 100% means more than the whole.",
      table=[["Percentage", "Decimal", "Fraction", "Meaning"], ["100%", "1", "1", "the whole amount"], ["150%", "1.5", "1 1/2", "one and a half times"], ["200%", "2", "2", "double"], ["125%", "1.25", "1 1/4", "a quarter more"]],
      then=["150% of 8000 = 1.5 × 8000 = **12 000** people."]),
    I("Percentages less than 1%",
      "Less than 1% is less than one hundredth: 0.5% = 0.005 = 5/1000 = **1/200**.",
      "0.5% of $600 = 0.005 × 600 = **$3** (or: 1% of 600 = 6, so 0.5% = 3).",
      table=[["Percentage", "Decimal", "Fraction"], ["0.5%", "0.005", "1/200"], ["0.1%", "0.001", "1/1000"], ["17.5%", "0.175", "7/40"]]),
    Y("Large percentage",
      num("m7u10s2t02", "Find 120% of 45.", 54, "100% + 20%.", "45 + 9 = 54.", errs=[(5.4, "120% is more than the whole: 1.2 × 45."), (9, "That is only 20%.")])),
    M("How do I find a percentage of an amount?",
      "Convert the percentage to a decimal (÷ 100) and multiply – or build it from 100%, 10%, 1%.",
      "For > 100%: the answer is bigger than the amount.",
      "For < 1%: the answer is smaller than 1% of the amount.",
      "Check the size with an estimate."),
    W("Building a percentage",
      "Find 135% of 60.",
      [("100% = 60", ""), ("10% = 6, so 30% = 18", ""), ("5% = 3", "half of 10%"), ("135% = 60 + 18 + 3 = 81", "")],
      "81", check="1.35 × 60 = 81. ✓"),
    W("A small percentage",
      "Find 0.3% of 5000.",
      [("1% = 50", "÷ 100"), ("0.1% = 5", "÷ 10"), ("0.3% = 15", "× 3")],
      "15"),
    W("Converting a decimal percentage",
      "Write 2.4% as a decimal and as a fraction.",
      [("2.4 ÷ 100 = 0.024", ""), ("0.024 = 24/1000", ""), ("= 3/125", "÷ 8")],
      "0.024 = 3/125"),
    W("A real problem",
      "A puppy weighed 3 kg. Now it weighs 240% of that. What does it weigh?",
      [("240% = 2.4", ""), ("2.4 × 3 = 7.2", "")],
      "7.2 kg"),
    Y("Small percentage",
      num("m7u10s2t03", "Find 0.5% of 1400.", 7, "1% = 14.", "7.", errs=[(70, "That is 5%."), (700, "0.5% is less than 1%.")])),
    ER("Too big",
       "Find 0.2% of 900.",
       ["0.2% = 0.2", "0.2 × 900 = 180"],
       0,
       "0.2% means 0.2 out of 100, which is 0.002. 180 would be 20%.",
       [("0.2% = 0.002", ""), ("0.002 × 900 = 1.8", "")],
       "Find the first wrong line.", id="m7u10s2t04"),
    X("Forgetting to divide by 100",
      "0.2% is 0.002, not 0.2. Always divide the percentage by 100 first."),
    T("Real life",
      "Population growth, price rises and bank interest use percentages above 100% or below 1%."),
    K("What to remember",
      "Percentage → decimal: ÷ 100 (150% = 1.5, 0.5% = 0.005).",
      "Over 100% gives more than the amount; under 1% gives less than one hundredth.",
      "Build percentages from 100%, 10%, 1%.",
      "Check the size of your answer."),
    stops=[
        (0, num("m7u10s2k01", "Before you go on: 150% of 8000 people = ?", 12000, "", "12 000.", errs=[(4000, "That is 50%. 150% is more than the whole.")])),
        (4, num("m7u10s2k02", "Write 175% as a decimal.", 1.75, "", "1.75.")),
        (9, num("m7u10s2k03", "Find 0.1% of 3000.", 3, "", "3.")),
        (14, num("m7u10s2k04", "Quick check: 200% of 7.5?", 15, "", "15.")),
    ],
    practice={
        "req": [
            num("m7u10s2r01", "Find 110% of 50.", 55, "", "55.", obj="O2"),
            num("m7u10s2r02", "Find 250% of 40.", 100, "", "100.", obj="O2"),
            num("m7u10s2r03", "Find 0.5% of 800.", 4, "", "4.", obj="O2"),
            num("m7u10s2r04", "Write 0.7% as a decimal.", 0.007, "", "0.007.", obj="O2"),
            num("m7u10s2r05", "Write 1.6 as a percentage.", 160, "", "160%.", obj="O2"),
            fr("m7u10s2r06", "Write 0.5% as a fraction.", 1, 200, "", "1/200.", obj="O2"),
            num("m7u10s2r07", "Find 12.5% of 64.", 8, "1/8.", "8.", obj="O2"),
            num("m7u10s2r08", "Find 300% of 2.5.", 7.5, "", "7.5.", obj="O2"),
        ],
        "prac": [
            num("m7u10s2p01", "Find 0.25% of 2000.", 5, "", "5.", obj="O2"),
            num("m7u10s2p02", "Find 145% of 80.", 116, "", "116.", obj="O2"),
            num("m7u10s2p03", "A $250 bike now costs 130% of its old price. New price ($)?", 325, "", "$325.", obj="O2"),
            num("m7u10s2p04", "A bank pays 0.8% interest per year on $1500. Interest ($)?", 12, "", "$12.", obj="O2"),
            fr("m7u10s2p05", "Write 37.5% as a fraction.", 3, 8, "", "3/8.", obj="O2"),
            mcq("m7u10s2p06", "Which is greater than 6?", [("150% of 5", True, "7.5"), ("0.5% of 600", False, "3"), ("90% of 6", False, "5.4")], "", "", obj="O2"),
            explain("m7u10s2p07", "Can a test score be 120%? Can a price increase be 120%? Explain.", [("test no – can't score more than full marks", ["test|marks|full|maximum|can.?t|not"]), ("price yes – can more than double", ["price|yes|more than|double|increase"])], 2,
                    "A test score can't be over 100% because you can't get more than full marks. A price can rise by 120% – it would become 220% of the old price.", "", obj="O2"),
            num("m7u10s2p08", "A tree was 1.2 m tall. Now it is 225% of that height. Height now (m)?", 2.7, "", "2.7 m.", obj="O2"),
        ],
        "adv": [
            num("m7u10s2a01", "* Advanced. 0.6% of a number is 9. What is the number?", 1500, "1% is 15.", "1500.", diff="H", obj="O2"),
            num("m7u10s2a02", "* Advanced. 140% of a number is 84. What is the number?", 60, "", "84 ÷ 1.4 = 60.", diff="H", obj="O2"),
            fr("m7u10s2a03", "* Advanced. Write 0.04% as a fraction.", 1, 2500, "", "1/2500.", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u10s2m01", "Find 120% of 30.", 36, "", "36.", obj="O2"),
            num("m7u10s2m02", "Find 0.5% of 200.", 1, "", "1.", obj="O2"),
            num("m7u10s2m03", "Write 2.5 as a percentage.", 250, "", "250%.", obj="O2"),
            num("m7u10s2m04", "Write 0.3% as a decimal.", 0.003, "", "0.003.", obj="O2"),
            num("m7u10s2m05", "Find 175% of 20.", 35, "", "35.", obj="O2"),
            num("m7u10s2m06", "Find 0.1% of 45 000.", 45, "", "45.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): a double number line (percentage above, amount below) for 'p% of N' and
# percentages over 100%; a 0–1 line with fractions, decimals and percentages for comparing.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs


def DNL(pct, amount, given="pct"):
    """0% ↔ 0 and 100% ↔ amount, with the asked percentage marked; pct > 100 stretches the line"""
    mx = max(100, pct) * 1.1
    top = [[0, "0%"], [100, "100%"], [pct, f"{pct:g}%"]] if pct not in (0, 100) else [[0, "0%"], [100, "100%"]]
    bot = [[0, "0"], [100, str(amount)], [pct, "?"]]
    return {"kind": "dnl", "max": mx, "top": top, "bot": bot, "names": ["percent", "amount"]}


def _pic(q):
    p = q["prompt"]
    m = _re.match(r"^Find ([\d.]+)% of ([\d.  ]+)\.$", p)
    if m:
        pct = float(m[1])
        if pct >= 5: return DNL(pct, m[2].replace(" ", "").replace(" ", "")), p
    m = _re.match(r"^Write ([\d.]+)% as a (?:decimal|fraction)", p)
    if m and float(m[1]) >= 5: return {"kind": "dnl", "max": 110, "top": [[0, "0%"], [float(m[1]), m[1] + "%"], [100, "100%"]], "bot": [[0, "0"], [float(m[1]), "?"], [100, "1"]], "names": ["percent", "number"]}
    m = _re.match(r"^Write ([\d.]+) as a percentage\.$", p)
    if m and float(m[1]) <= 3: v = float(m[1]); return {"kind": "dnl", "max": max(1, v) * 110, "top": [[0, "0%"], [100, "100%"], [v * 100, "?"]], "bot": [[0, "0"], [100, "1"], [v * 100, m[1]]], "names": ["percent", "number"]}
    m = _re.match(r"^Write (\d+)/(\d+) as a (?:percentage|decimal)", p)
    if m: a, b = int(m[1]), int(m[2]); return {"kind": "dnl", "max": 110, "top": [[0, "0"], [100 * a / b, f"{a}/{b}"], [100, "1"]], "bot": [[0, "0%" if "percent" in p else "0"], [100 * a / b, "?"], [100, "100%" if "percent" in p else "1"]], "names": ["fraction", "percent" if "percent" in p else "decimal"]}
    return None


add_figs(NOTES, {
    "m7u10s1p04": {"kind": "dnl", "max": 110, "top": [[0, "0"], [85, "17/20"], [100, "20/20"]], "bot": [[0, "0%"], [84, "84%"], [100, "100%"]], "names": ["Ana", "Ben"]},
    "m7u10s1p07": {"kind": "dnl", "max": 110, "top": [[0, "0"], [70, "28"], [100, "40"]], "bot": [[0, "0%"], [70, "?"], [100, "100%"]], "names": ["students", "percent"]},
    "m7u10s1p06": {"kind": "dnl", "max": 110, "top": [[0, "0"], [50, "1/2"], [100, "1"]], "bot": [[0, "0%"], [50, "50%"], [100, "100%"]], "names": ["fraction", "percent"]},
    "m7u10s2p03": {"kind": "dnl", "max": 143, "top": [[0, "0%"], [100, "100%"], [130, "130%"]], "bot": [[0, "$0"], [100, "$250"], [130, "?"]], "names": ["percent", "price"]},
    "m7u10s2p04": {"kind": "dnl", "max": 110, "top": [[0, "0%"], [100, "100%"]], "bot": [[0, "$0"], [100, "$1500"]], "names": ["percent", "money"]},
    "m7u10s2p08": {"kind": "dnl", "max": 248, "top": [[0, "0%"], [100, "100%"], [225, "225%"]], "bot": [[0, "0 m"], [100, "1.2 m"], [225, "?"]], "names": ["percent", "height"]},
    "m7u10s2a01": {"kind": "dnl", "max": 110, "top": [[0, "0%"], [100, "100%"]], "bot": [[0, "0"], [100, "?"]], "names": ["percent", "number"]},
    "m7u10s2a02": {"kind": "dnl", "max": 154, "top": [[0, "0%"], [100, "100%"], [140, "140%"]], "bot": [[0, "0"], [100, "?"], [140, "84"]], "names": ["percent", "number"]},
    "m7u10s2p07": {"kind": "dnl", "max": 230, "top": [[0, "0%"], [100, "100%"], [220, "220%"]], "bot": [[0, "0"], [100, "old price"], [220, "+120%"]], "names": ["percent", "price"]},
})
auto_figs(NOTES, _pic)


def test_pic(q):   # conversions are not drawn in tests (the position on the line shows the answer)
    p = q["prompt"]
    m = _re.search(r"Find ([\d.]+)% of \$?([\d.]+)", p)
    if m and float(m[1]) >= 5: return DNL(float(m[1]), m[2])
    from maths_notes_v4.kit4 import pv_fig
    m = _re.search(r"Write ([\d.]+) as a percentage", p)
    if m: return pv_fig(m[1], str(round(float(m[1]) * 100, 6)).rstrip("0").rstrip("."), "percent: × 100, 2 places left")
    m = _re.search(r"Write ([\d.]+)% as a decimal", p)
    if m: return pv_fig(m[1], str(float(m[1]) / 100), "÷ 100: 2 places right", "right")
    m = _re.search(r"Write (\d+)% as a fraction", p)
    if m: return {"kind": "waffle", "n": int(m[1]), "title": f"{m[1]}% of the grid"}
    m = _re.search(r"Write (\d)/(\d+) as a percentage", p)
    if m and int(m[2]) <= 10: a, b = int(m[1]), int(m[2]); return {"kind": "fracgrid", "c": b, "a": a, "r": 1, "b": 0, "top": f"{a}/{b}"}
    m = _re.search(r"costs \$(\d+)\. There is (\d+)% off", p)
    if m: return DNL(float(m[2]), "$" + m[1])
    m = _re.search(r"was (\d+) mm tall\. It grew to (\d+)% of its height", p)
    if m: return DNL(float(m[2]), m[1] + " mm")
    m = _re.search(r"how to find (\d+)% of (\d+)|why (\d+)% of (\d+) is bigger", p)
    if m: g = [x for x in m.groups() if x]; return DNL(float(g[0]), g[1])
    m = _re.search(r"Find ([\d.]+)% of (\d+) by building it from 10%, 5% and 1%", p)
    if m: return {"kind": "dnl", "max": 110, "top": [[0, "0%"], [1, "1%"], [5, "5%"], [10, "10%"], [100, "100%"]], "bot": [[0, "0"], [100, m[2]]], "names": ["percent", "amount"]}
    m = _re.search(r"why (\d)/(\d) = (\d+)%", p)
    if m: a, b = int(m[1]), int(m[2]); return {"kind": "fracgrid", "c": b, "a": a, "r": 1, "b": 0, "top": f"{a}/{b}"}
    m = _re.search(r"(\d+) out of (\d+) .*percentage", p)
    if m: return {"kind": "dnl", "max": 110, "top": [[0, "0"], [100 * int(m[1]) / int(m[2]), m[1]], [100, m[2]]], "bot": [[0, "0%"], [100 * int(m[1]) / int(m[2]), "?"], [100, "100%"]], "names": ["number", "percent"]}
    return None
