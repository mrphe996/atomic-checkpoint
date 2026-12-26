# -*- coding: utf-8 -*-
"""Stage 8 · Unit 3 Place value and rounding – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 3.1 Multiplying and dividing by 0.1 and 0.01
# =====================================================================================================
NOTES[(3, "3.1")] = L(
    H("A shrinking discount",
      "A shop takes **0.1 of the price** off in a sale. A jacket costs **$85**. A phone app calculates 85 × 0.1.",
      "Will the answer be bigger or smaller than 85? What is 85 × 0.1? Try it before you read on."),
    R("× and ÷ by 10 and 100",
      "× 10 moves digits one place left; ÷ 100 moves digits two places right.",
      qq=num("m8u03s1t01", "Work out 3.6 ÷ 100.", 0.036, "", "0.036.")),
    I("Multiplying by 0.1 and 0.01",
      "0.1 = 1/10, so multiplying by 0.1 means finding one tenth: **× 0.1 is the same as ÷ 10**.",
      "0.01 = 1/100, so **× 0.01 is the same as ÷ 100**.",
      table=[["Calculation", "Equivalent", "Answer"], ["85 × 0.1", "85 ÷ 10", "8.5"], ["85 × 0.01", "85 ÷ 100", "0.85"], ["4.2 × 0.1", "4.2 ÷ 10", "0.42"]],
      then=["Multiplying a positive number by a number between 0 and 1 makes it **smaller**. The discount is **$8.50**."]),
    I("Dividing by 0.1 and 0.01",
      "How many tenths are in 3? There are 30. So **÷ 0.1 is the same as × 10**.",
      "How many hundredths are in 3? 300. So **÷ 0.01 is the same as × 100**.",
      "Dividing a positive number by a number between 0 and 1 makes it **bigger**: 0.7 ÷ 0.01 = 70."),
    Y("Multiply by 0.01",
      num("m8u03s1t02", "Work out 260 × 0.01.", 2.6, "Same as ÷ 100.", "2.6.", errs=[(26000, "× 0.01 makes it smaller: ÷ 100.")])),
    M("How do I × or ÷ by 0.1 and 0.01?",
      "× 0.1 → ÷ 10; × 0.01 → ÷ 100.",
      "÷ 0.1 → × 10; ÷ 0.01 → × 100.",
      "Move the digits the right way.",
      "Check: × by a number less than 1 → smaller; ÷ by it → bigger."),
    W("Dividing",
      "Work out 0.45 ÷ 0.1.",
      [("÷ 0.1 is × 10", ""), ("0.45 × 10 = 4.5", "")],
      "4.5", check="4.5 × 0.1 = 0.45. ✓"),
    W("Two steps",
      "Work out 7.2 × 0.01 ÷ 0.1.",
      [("7.2 × 0.01 = 0.072", "÷ 100"), ("0.072 ÷ 0.1 = 0.72", "× 10")],
      "0.72", check="Overall ÷ 10: 7.2 ÷ 10 = 0.72. ✓"),
    W("Missing number",
      "Find ☐: 53 × ☐ = 0.53.",
      [("53 → 0.53: digits moved 2 places right", ""), ("that is ÷ 100 = × 0.01", "")],
      "0.01"),
    W("Real life",
      "1 cent = $0.01. How many dollars is 4750 cents?",
      [("4750 × 0.01", ""), ("= 47.5", "")],
      "$47.50"),
    Y("Divide by 0.01",
      num("m8u03s1t03", "Work out 0.09 ÷ 0.01.", 9, "How many hundredths in 0.09?", "9.", errs=[(0.0009, "÷ 0.01 makes it bigger.")])),
    ER("The wrong direction",
       "Work out 6 ÷ 0.1.",
       ["÷ 0.1 is the same as ÷ 10", "6 ÷ 0.1 = 0.6"],
       0,
       "There are 10 tenths in every whole, so there are 60 tenths in 6. ÷ 0.1 = × 10.",
       [("÷ 0.1 is the same as × 10", ""), ("6 ÷ 0.1 = 60", "")],
       "Find the first wrong line.", id="m8u03s1t04"),
    X("Multiplying always makes bigger",
      "× 0.1 and × 0.01 make numbers smaller; ÷ 0.1 and ÷ 0.01 make them bigger."),
    T("Think 'how many'",
      "÷ 0.1 asks 'how many tenths?' – always more than the number of wholes."),
    K("What to remember",
      "× 0.1 = ÷ 10; × 0.01 = ÷ 100.",
      "÷ 0.1 = × 10; ÷ 0.01 = × 100.",
      "Multiplying a positive number by a number between 0 and 1 makes it smaller.",
      "Dividing a positive number by a number between 0 and 1 makes it bigger."),
    stops=[
        (0, num("m8u03s1k01", "Before you go on: 85 × 0.1 = ?", 8.5, "One tenth of 85.", "85 ÷ 10 = 8.5.", errs=[(850, "× 0.1 makes it smaller.")])),
        (4, num("m8u03s1k02", "Work out 7 × 0.01.", 0.07, "", "7 ÷ 100 = 0.07.")),
        (9, num("m8u03s1k03", "Work out 2.3 ÷ 0.1.", 23, "", "÷ 0.1 is the same as × 10: 2.3 × 10 = 23.")),
        (14, mcq("m8u03s1k04", "Quick check: which gives the biggest answer?", [("5 ÷ 0.01", True, "500."), ("5 × 0.01", False, ""), ("5 ÷ 0.1", False, "50.")], "", "")),
    ],
    practice={
        "req": [
            num("m8u03s1r01", "Work out 64 × 0.1.", 6.4, "", "6.4.", obj="O1"),
            num("m8u03s1r02", "Work out 64 × 0.01.", 0.64, "", "0.64.", obj="O1"),
            num("m8u03s1r03", "Work out 3.8 ÷ 0.1.", 38, "", "38.", obj="O1"),
            num("m8u03s1r04", "Work out 0.5 ÷ 0.01.", 50, "", "50.", obj="O1"),
            num("m8u03s1r05", "Work out 0.7 × 0.1.", 0.07, "", "0.07.", obj="O1"),
            num("m8u03s1r06", "Work out 12 ÷ 0.01.", 1200, "", "1200.", obj="O1"),
            mcq("m8u03s1r07", "Which is the same as × 0.01?", [("÷ 100", True, ""), ("× 100", False, ""), ("÷ 10", False, "")], "", "", obj="O1"),
            num("m8u03s1r08", "Find ☐: 4 × ☐ = 0.4.", 0.1, "", "0.1.", obj="O1"),
        ],
        "prac": [
            num("m8u03s1p01", "Work out 0.06 ÷ 0.1.", 0.6, "", "0.6.", obj="O1"),
            num("m8u03s1p02", "Work out 45 × 0.1 × 0.1.", 0.45, "", "0.45.", obj="O1"),
            num("m8u03s1p03", "Find ☐: ☐ ÷ 0.01 = 360.", 3.6, "", "3.6.", obj="O1"),
            num("m8u03s1p04", "A bag of rice costs $2. 0.01 of the price is tax. Tax ($)?", 0.02, "", "$0.02.", obj="O1"),
            explain("m8u03s1p05", "Explain why 20 ÷ 0.1 is bigger than 20.", [("how many tenths in 20", ["tenths|how many"]), ("200 / 10 in each whole", ["200|10 in each|× ?10"])], 2, "20 ÷ 0.1 asks how many tenths are in 20; each whole has 10 tenths, so there are 200.", "", obj="O1"),
            grid("m8u03s1p06", "Bigger or smaller than 8?", ["bigger", "smaller"], [("8 × 0.1", "smaller"), ("8 ÷ 0.1", "bigger"), ("8 × 0.01", "smaller"), ("8 ÷ 0.01", "bigger")], "", "", obj="O1"),
            num("m8u03s1p07", "Work out 0.3 ÷ 0.01 × 0.1.", 3, "", "30 × 0.1 = 3.", obj="O1"),
            num("m8u03s1p08", "Change 385 cm to metres by multiplying by 0.01.", 3.85, "", "3.85.", obj="O1"),
        ],
        "adv": [
            num("m8u03s1a01", "* Advanced. Work out 2.5 ÷ 0.01 ÷ 0.1.", 2500, "× 100 × 10.", "2500.", diff="H", obj="O1"),
            mcq("m8u03s1a02", "* Advanced. Which is equal to 0.36?", [("3.6 × 0.1", True, ""), ("0.036 × 0.1", False, ""), ("36 ÷ 0.01", False, "")], "", "", diff="H", obj="O1"),
            num("m8u03s1a03", "* Advanced. Find n: 7.2 × 0.1ⁿ = 0.0072.", 3, "÷ 1000.", "3.", diff="VH", obj="O1"),
        ],
        "more": [
            num("m8u03s1m01", "90 × 0.1 = ?", 9, "", "9.", obj="O1"),
            num("m8u03s1m02", "90 × 0.01 = ?", 0.9, "", "0.9.", obj="O1"),
            num("m8u03s1m03", "1.4 ÷ 0.1 = ?", 14, "", "14.", obj="O1"),
            num("m8u03s1m04", "0.2 ÷ 0.01 = ?", 20, "", "20.", obj="O1"),
            num("m8u03s1m05", "5.5 × 0.1 = ?", 0.55, "", "0.55.", obj="O1"),
            num("m8u03s1m06", "3 ÷ 0.01 = ?", 300, "", "300.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 3.2 Rounding (decimal places and significant figures)
# =====================================================================================================
NOTES[(3, "3.2")] = L(
    H("Big and small numbers",
      "The distance to the Moon is about **384 400 km**; a human hair is about **0.0712 mm** thick.",
      "If a news report gives each number with just **2 important digits**, what would it say? Try it before you read on."),
    R("Rounding to decimal places",
      "Look at the next digit: 5 or more rounds up. 3.476 to 2 d.p. = 3.48.",
      qq=num("m8u03s2t01", "Round 0.6382 to 2 d.p.", 0.64, "", "0.64.")),
    I("Significant figures",
      "**Significant figures (s.f.)** are the digits that matter most, counting from the **first non-zero digit**.",
      table=[["Number", "1st s.f.", "Rounded to 2 s.f."], ["384 400", "3", "380 000"], ["0.0712", "7", "0.071"], ["5.096", "5", "5.1"], ["29 950", "2", "30 000"]],
      then=["Zeros at the **start** of a decimal (0.0712) are not significant – they only show place value.",
            "Zeros **between** non-zero digits are significant: 4.07 has 3 s.f."]),
    I("Keeping the size",
      "When rounding a large number, fill the places after the last significant figure with **zeros**, so the number keeps its size: 384 400 to 2 s.f. is **380 000**, not 38.",
      "For decimals, don't add zeros after the rounded digit: 0.0712 to 2 s.f. is **0.071**.",
      "Rounding to 1 s.f. is a quick way to estimate: 384 400 × 0.0712 ≈ 400 000 × 0.07 = 28 000."),
    Y("Round to s.f.",
      num("m8u03s2t02", "Round 48 760 to 2 significant figures.", 49000, "First two s.f. are 4 and 8; next digit 7.", "49 000.", errs=[(49, "Keep the size: fill with zeros."), (48000, "The next digit (7) rounds up.")])),
    M("How do I round to significant figures?",
      "Find the first non-zero digit – that is the 1st s.f.",
      "Count along to the required number of s.f.",
      "Look at the next digit: 5 or more → round up.",
      "Fill with zeros up to the decimal point (whole numbers) so the size stays the same."),
    W("A small decimal",
      "Round 0.004 836 to 3 s.f.",
      [("first s.f. is 4", "leading zeros don't count"), ("4, 8, 3 | 6", ""), ("next digit 6 → round up: 0.004 84", "")],
      "0.004 84"),
    W("A 9 that rolls over",
      "Round 7.997 to 3 s.f.",
      [("7, 9, 9 | 7", ""), ("round up: 7.99 + 0.01 = 8.00", "")],
      "8.00", check="Keep both zeros to show 3 s.f. ✓"),
    W("Estimating",
      "Estimate 62.4 × 0.487 by rounding to 1 s.f.",
      [("62.4 ≈ 60", ""), ("0.487 ≈ 0.5", ""), ("60 × 0.5 = 30", "")],
      "about 30", check="Exact: 30.39. ✓"),
    W("Which is appropriate?",
      "A runner's time on a calculator is 12.346 82 s. How should it be reported?",
      [("timing is accurate to hundredths", ""), ("12.35 s (2 d.p. or 4 s.f.)", "")],
      "12.35 s"),
    Y("Small number",
      num("m8u03s2t03", "Round 0.05179 to 2 s.f.", 0.052, "", "0.052.", errs=[(0.05, "That is 1 s.f."), (0.0518, "That is 3 s.f.")])),
    ER("Counting leading zeros",
       "Round 0.003 527 to 2 s.f.",
       ["The first two significant figures are 0 and 0", "Answer: 0.0"],
       0,
       "Leading zeros are not significant. The first s.f. is 3: 0.003 5|27 → 0.0035.",
       [("First two s.f.: 3 and 5", ""), ("Answer: 0.0035", "")],
       "Find the first wrong line.", id="m8u03s2t04"),
    X("Losing the size",
      "Rounding 56 300 to 1 s.f. gives 60 000, not 6."),
    T("d.p. vs s.f.",
      "Decimal places count after the point; significant figures count from the first non-zero digit."),
    K("What to remember",
      "The 1st significant figure is the first non-zero digit.",
      "Zeros between digits count; leading zeros in decimals don't.",
      "Round as usual, then fill with zeros to keep the size of whole numbers.",
      "Round to 1 s.f. to estimate."),
    stops=[
        (0, num("m8u03s2k01", "Before you go on: the Moon is about 384 400 kilometres from Earth. What is this number to 2 important digits (2 s.f.)?", 380000, "Keep the size.", "The digit after 3 and 8 is 4, so do not round up. Fill up with zeros: 380 000.", errs=[(38, "Fill the other places with zeros to keep the size."), (390000, "The next digit is 4, so do not round up.")])),
        (4, num("m8u03s2k02", "How many s.f. does 0.0405 have?", 3, "4, 0, 5.", "The zeros before the 4 do not count. The digits 4, 0 and 5 do: 3 s.f.")),
        (9, num("m8u03s2k03", "Round 2.645 to 2 s.f.", 2.6, "", "The next digit after 2.6 is 4, so do not round up: 2.6.")),
        (14, num("m8u03s2k04", "Quick check: estimate 19.7 × 41.2 (1 s.f. each).", 800, "20 × 40.", "20 × 40 = 800.")),
    ],
    practice={
        "req": [
            num("m8u03s2r01", "Round 5682 to 1 s.f.", 6000, "", "6000.", obj="O2"),
            num("m8u03s2r02", "Round 5682 to 2 s.f.", 5700, "", "5700.", obj="O2"),
            num("m8u03s2r03", "Round 0.0347 to 1 s.f.", 0.03, "", "0.03.", obj="O2"),
            num("m8u03s2r04", "Round 0.0347 to 2 s.f.", 0.035, "", "0.035.", obj="O2"),
            num("m8u03s2r05", "Round 7.284 to 3 s.f.", 7.28, "", "7.28.", obj="O2"),
            num("m8u03s2r06", "Round 15.96 to 1 d.p.", 16, "", "16.0.", obj="O2"),
            num("m8u03s2r07", "How many s.f. in 6070?", 3, "Usually the final zero is not counted.", "3 (6, 0, 7).", obj="O2"),
            num("m8u03s2r08", "Round 92 451 to 3 s.f.", 92500, "", "92 500.", obj="O2"),
        ],
        "prac": [
            num("m8u03s2p01", "Round 0.000 6052 to 2 s.f.", 0.00061, "", "0.000 61.", obj="O2"),
            num("m8u03s2p02", "Estimate 4.87 × 21.3 ÷ 9.6 using 1 s.f.", 10, "5 × 20 ÷ 10.", "10.", obj="O2"),
            num("m8u03s2p03", "Work out 17 ÷ 7 and round to 3 s.f.", 2.43, "2.428…", "2.43.", obj="O2"),
            short("m8u03s2p04", "Round 3.0004 to 3 s.f. (write all digits).", ["3.00"], "", "3.00.", obj="O2"),
            explain("m8u03s2p05", "Explain why 0.0050 has 2 significant figures.", [("leading zeros not significant", ["leading|front|start|before"]), ("5 and final 0 count", ["5|final|last|trailing"])], 2, "The zeros before the 5 only show place value; the 5 and the final 0 (showing accuracy) are significant.", "", obj="O2"),
            num("m8u03s2p06", "A crowd is 23 487. A reporter rounds to 2 s.f. What number is printed?", 23000, "", "23 000.", obj="O2"),
            mcq("m8u03s2p07", "Which is 0.04996 to 2 s.f.?", [("0.050", True, ""), ("0.05", False, "That is 1 s.f."), ("0.049", False, "")], "", "", obj="O2"),
            num("m8u03s2p08", "Estimate √(49.6) × 3.08 using 1 s.f. for 3.08.", 21, "√49 = 7.", "7 × 3 = 21.", obj="O2"),
        ],
        "adv": [
            num("m8u03s2a01", "* Advanced. A number rounds to 4.6 (2 s.f.). What is the smallest it could be?", 4.55, "", "4.55.", diff="H", obj="O2"),
            num("m8u03s2a02", "* Advanced. The population of a town is 37 000 to 2 s.f. What is the largest whole number it could be?", 37499, "", "37 499.", diff="VH", obj="O2"),
            explain("m8u03s2a03", "* Advanced. Why might 8.0 and 8 give different information?", [("8.0 accurate to 1 d.p. / 2 s.f.", ["1 d.p|2 s.f|tenth|accura"])], 1, "8.0 shows the value is accurate to the nearest tenth (2 s.f.); 8 is only accurate to the nearest whole.", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m8u03s2m01", "Round 738 to 1 s.f.", 700, "", "700.", obj="O2"),
            num("m8u03s2m02", "Round 738 to 2 s.f.", 740, "", "740.", obj="O2"),
            num("m8u03s2m03", "Round 0.268 to 1 s.f.", 0.3, "", "0.3.", obj="O2"),
            num("m8u03s2m04", "Round 0.0915 to 2 s.f.", 0.092, "", "0.092.", obj="O2"),
            num("m8u03s2m05", "Round 46 520 to 2 s.f.", 47000, "", "47 000.", obj="O2"),
            num("m8u03s2m06", "Round 8.951 to 2 s.f.", 9, "", "9.0.", obj="O2"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): a place-value chart with the move for × or ÷ by 0.1 / 0.01 (the answer row is empty);
# a number line between the two possible rounded values, with the halfway point, for rounding to s.f. or d.p.
# =====================================================================================================
import re as _re
from math import floor, log10
from decimal import Decimal
from maths_notes_v4.kit4 import auto_figs, add_figs, pv_fig, round_line
_MOVE = {("×", "0.1"): (1, "right"), ("×", "0.01"): (2, "right"), ("÷", "0.1"): (1, "left"), ("÷", "0.01"): (2, "left")}


def _pv(x, op, k):
    places, d = _MOVE[(op, k)]
    X = Decimal(x); res = X * Decimal(k) if op == "×" else X / Decimal(k)
    return pv_fig(x, format(res.normalize(), "f"), f"{op} {k}: digits move {places} place{'s' if places > 1 else ''} to the {d}", d)


def _step(x, sf=None, dp=None):
    v = float(x)
    if dp is not None: return format(Decimal(1).scaleb(-dp), "f")
    e = floor(log10(abs(v))) - sf + 1
    return format(Decimal(1).scaleb(e).normalize(), "f")


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(?:Work out )?([\d.]+) ([×÷]) (0\.1|0\.01)(?:\.| = \?)$", p)
    if m: return _pv(m[1], m[2], m[3])
    m = _re.match(r"^Round ([\d  .]+?) to (\d) (s\.f\.|d\.p\.|significant figures?|decimal places?)", p)
    if m:
        x = m[1].replace(" ", "").replace(" ", "").strip(); n = int(m[2])
        st = _step(x, sf=n) if m[3][0] == "s" else _step(x, dp=n)
        if Decimal(x) % Decimal(st) == 0: return None
        return round_line(x, Decimal(st))
    m = _re.search(r"(?:crowd|stadium holds|population) (?:is )?([\d  ]+)(?: people)?\. A (?:reporter|newspaper) rounds (?:this )?to (\d) s", p)
    if m: x = m[1].replace(" ", "").replace(" ", "").strip(); return round_line(x, Decimal(_step(x, sf=int(m[2]))))
    m = _re.search(r"Estimate (\d+) × (\d+) by rounding", p)
    if m: return {"kind": "row", "items": [round_line(m[1], Decimal(_step(m[1], sf=1))), round_line(m[2], Decimal(_step(m[2], sf=1)))]}
    m = _re.match(r"^(?:Work out )?([\d.]+) ([×÷]) (0\.1|0\.01) ([×÷]) (0\.1|0\.01)\.$", p)
    if m: return _pv(m[1], m[2], m[3])
    m = _re.search(r"Explain why (\d+) ([×÷]) (0\.1|0\.01)", p) or _re.search(r"Change (\d+) cm to metres by (multiplying) by (0\.01)", p)
    if m: return _pv(m[1], "×" if m[2] in ("×", "multiplying") else "÷", m[3])
    m = _re.search(r"rounds to ([\d.]+) \((\d) s\.f\.\)", p)
    if m: return {"kind": "numline", "min": int(Decimal(m[1]) * 100) - 10, "max": int(Decimal(m[1]) * 100) + 10, "bare": True, "ticks": [[int(Decimal(m[1]) * 100), m[1]]], "marks": [int(Decimal(m[1]) * 100)]}
    m = _re.search(r"is ([\d  ]+) to (\d) s\.f\. What is the largest", p)
    if m: x = int(m[1].replace(" ", "").replace(" ", "")); return {"kind": "numline", "min": x - 1000, "max": x + 1000, "bare": True, "ticks": [[x - 1000, f"{x - 1000:,}".replace(",", " ")], [x, f"{x:,}".replace(",", " ")], [x + 1000, f"{x + 1000:,}".replace(",", " ")]], "marks": [x]}
    m = _re.search(r"Which is ([\d.]+) to (\d) s\.f\.", p)
    if m: return round_line(m[1], Decimal(_step(m[1], sf=int(m[2]))))
    return None


auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"].replace("significant figures", "s.f.").replace("significant figure", "s.f.")
    r = _pic(dict(q, prompt=p))
    if r is not None: return r
    m = _re.search(r"Which is ([\d.]+) rounded to (\d) s\.f\.", p)
    if m: return round_line(m[1], Decimal(_step(m[1], sf=int(m[2]))))
    m = _re.search(r"is ([\d.]+) m long\. How many pieces (0\.1|0\.01) m", p) or _re.search(r"has ([\d.]+) kg of \w+\. It is packed into \w+ that each hold (0\.1|0\.01) kg", p)
    if m: return _pv(m[1], "÷", m[2])
    m = _re.search(r"costs (\d+) cents\. 1 cent = \$0\.01", p)
    if m: return _pv(m[1], "×", "0.01")
    m = _re.search(r"([\d.]+) ([×÷]) (0\.1|0\.01)", p)
    if m and _re.search(r"Select ALL|says|Without calculating", p): return _pv(m[1], m[2], m[3])
    m = _re.search(r"multiplying (\d+) by (0\.1|0\.01)", p)
    if m: return _pv(m[1], "×", m[2])
    m = _re.search(r"estimate (\d+) × (\d+) using rounding", p)
    if m: return {"kind": "row", "items": [round_line(m[1], Decimal(_step(m[1], sf=1))), round_line(m[2], Decimal(_step(m[2], sf=1)))]}
    m = _re.search(r"round ([\d.]+) to (\d) decimal places", p)
    if m: return round_line(m[1], Decimal(_step(m[1], dp=int(m[2]))))
    m = _re.search(r"rounding ([\d.]+) to (\d) decimal places and to \d s\.f\.", p)
    if m: return {"kind": "row", "items": [round_line(m[1], Decimal(_step(m[1], dp=int(m[2])))), round_line(m[1], Decimal(_step(m[1], sf=int(m[2]))))], "caps": ["to 2 d.p.", "to 2 s.f."]}
    m = _re.search(r"is (\d+) when rounded to (\d) s\.f\.", p)
    if m:
        x = int(m[1]); h = int(Decimal(_step(m[1], sf=int(m[2]))))
        return {"kind": "numline", "min": x - h, "max": x + h, "bare": True, "ticks": [[x - h, str(x - h)], [x, str(x)], [x + h, str(x + h)]], "marks": [x]}
    return None


test_pic = _tpic
