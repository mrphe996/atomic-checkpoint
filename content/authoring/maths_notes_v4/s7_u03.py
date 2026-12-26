# -*- coding: utf-8 -*-
"""Stage 7 · Unit 3 Place value and rounding – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
PV = ["Th", "H", "T", "O", ".", "t", "h", "th"]

# =====================================================================================================
# 3.1 Multiplying and dividing by powers of 10
# =====================================================================================================
NOTES[(3, "3.1")] = L(
    H("A tiny screw",
      "A factory packs **1000 screws** in a box. Each screw has a mass of **2.35 g**.",
      "What is the mass of one box of screws? And if one screw is 2.35 g, what is the mass of a tenth of it? Try it before you read on."),
    R("Place value",
      "In 4.07 the 4 is worth 4 ones, the 0 is worth 0 tenths and the 7 is worth 7 hundredths.",
      qq=mcq("m7u03s1t01", "What is the value of the digit 6 in 31.86?", [("6 hundredths", True, "It is in the second place after the point."), ("6 tenths", False, "The tenths digit is 8."), ("6 ones", False, ""), ("6 thousandths", False, "")],
             "Count places after the decimal point.", "6 hundredths (0.06).")),
    I("Powers of 10",
      "10, 100, 1000, 10 000 … are all **powers of 10**. We can write them with an **index** (a small raised number) that tells you how many 10s are multiplied together:",
      table=[["Number", "Product of 10s", "Power of 10"], ["10", "10", "10¹"], ["100", "10 × 10", "10²"], ["1000", "10 × 10 × 10", "10³"], ["10 000", "10 × 10 × 10 × 10", "10⁴"]],
      then=["The index is also the number of zeros after the 1: 10⁴ = 10 000 has four zeros."]),
    I("Digits move, the point stays",
      "When you multiply by 10, every digit moves **one place to the left**, so it is worth 10 times as much. Dividing by 10 moves every digit **one place to the right**.",
      table=[["", "H", "T", "O", ".", "t", "h", "th"], ["2.35", "", "", "2", ".", "3", "5", ""], ["2.35 × 10", "", "2", "3", ".", "5", "", ""], ["2.35 × 100", "2", "3", "5", ".", "", "", ""], ["2.35 ÷ 10", "", "", "0", ".", "2", "3", "5"]],
      then=["× 10² (100) moves the digits 2 places left; ÷ 10³ (1000) moves them 3 places right.",
            "Fill empty places between the digits and the point with **zeros**: 4.6 × 1000 = 4600, 7 ÷ 100 = 0.07."]),
    Y("Multiply",
      num("m7u03s1t02", "Work out 0.48 × 100.", 48, "Move each digit 2 places to the left.", "0.48 × 100 = 48.",
          errs=[(4.8, "That is × 10. 100 = 10², so move 2 places.")])),
    M("How do I multiply or divide by a power of 10?",
      "Count the zeros (or read the index): 10³ means 3 places.",
      "× → digits move LEFT (the number gets bigger). ÷ → digits move RIGHT (the number gets smaller).",
      "Fill gaps with zeros; leave off zeros at the end after the point (2.50 → 2.5).",
      "Check the size. For a positive number, × 10, 100 or 1000 gives a bigger answer and ÷ gives a smaller one."),
    W("Multiplying a decimal",
      "Work out 0.073 × 10³.",
      [("10³ = 1000, so move 3 places left", "the index is 3"), ("0.073 → 0.73 → 7.3 → 73", "one place at a time"), ("73", "")],
      "73", check="0.073 is about 0.07; 0.07 × 1000 = 70, and 73 is close. ✓"),
    W("Dividing a whole number",
      "Work out 56 ÷ 1000.",
      [("1000 = 10³: move 3 places right", ""), ("56 → 5.6 → 0.56 → 0.056", ""), ("0.056", "a zero fills the tenths place")],
      "0.056", check="0.056 × 1000 = 56. ✓"),
    W("Finding the missing power",
      "Fill the gap: 9.2 × ☐ = 920.",
      [("9.2 → 920: the 9 moved from ones to hundreds", "2 places left"), ("2 places = 10² = 100", "")],
      "100 (10²)", check="9.2 × 100 = 920. ✓"),
    W("A real-life calculation",
      "A sheet of paper is 0.09 mm thick. How thick is a pile of 1000 sheets? Give your answer in cm.",
      [("0.09 × 1000 = 90 mm", "3 places left"), ("90 ÷ 10 = 9 cm", "10 mm = 1 cm")],
      "9 cm", check="A real ream of 500 sheets is about 5 cm thick, so 9 cm for 1000 is sensible. ✓"),
    Y("Divide",
      num("m7u03s1t03", "Work out 3.4 ÷ 10².", 0.034, "10² = 100: move 2 places right.", "3.4 → 0.34 → 0.034.",
          errs=[(0.34, "That is ÷ 10. Move 2 places."), (340, "Dividing 3.4 by 100 makes it smaller.")])),
    ER("Adding a zero",
       "Work out 6.8 × 10.",
       ["× 10 means add a zero", "6.8 × 10 = 6.80", "So the answer is 6.80"],
       0,
       "'Add a zero' only works for whole numbers. 6.80 is the same as 6.8 – nothing changed. The digits must move one place left.",
       [("6.8 × 10: digits move 1 place left", ""), ("= 68", "")],
       "Find the first wrong line.", id="m7u03s1t04"),
    X("'Add a zero' for decimals",
      "Never 'add zeros' to multiply a decimal: move the digits. 3.5 × 100 = 350, not 3.500."),
    T("Real-life powers of 10",
      "1 km = 1000 m, 1 m = 100 cm, 1 kg = 1000 g. Converting units is multiplying or dividing by a power of 10."),
    K("What to remember",
      "10¹ = 10, 10² = 100, 10³ = 1000, 10⁴ = 10 000: the index is the number of zeros.",
      "× 10ⁿ: digits move n places left. ÷ 10ⁿ: digits move n places right.",
      "Fill gaps with zeros; the decimal point does not move.",
      "Check: × 10, 100 or 1000 makes a positive number bigger, ÷ makes it smaller."),
    stops=[
        (0, num("m7u03s1k01", "Before you go on: what is the mass of 1000 screws of 2.35 g each (in grams)?", 2350, "Each digit moves 3 places left.", "2.35 × 1000 = 2350 g.",
                errs=[(235, "That is × 100.")])),
        (4, num("m7u03s1k02", "Work out 7.1 × 10³.", 7100, "", "7100.", errs=[(710, "10³ is 1000.")])),
        (9, num("m7u03s1k03", "Work out 85 ÷ 10⁴.", 0.0085, "Move 4 places right.", "0.0085.", errs=[(0.085, "That is ÷ 1000.")])),
        (14, mcq("m7u03s1k04", "Quick check: which is equal to 0.6?", [("60 ÷ 100", True, ""), ("6 ÷ 100", False, "That is 0.06."), ("0.06 × 100", False, "That is 6."), ("600 ÷ 10", False, "")],
                 "Work out each.", "60 ÷ 100 = 0.6.")),
    ],
    practice={
        "req": [
            num("m7u03s1r01", "Work out 4.2 × 10.", 42, "", "42.", obj="O1"),
            num("m7u03s1r02", "Work out 0.35 × 100.", 35, "", "35.", obj="O1"),
            num("m7u03s1r03", "Work out 1.9 × 1000.", 1900, "", "1900.", obj="O1"),
            num("m7u03s1r04", "Work out 74 ÷ 10.", 7.4, "", "7.4.", obj="O1"),
            num("m7u03s1r05", "Work out 6 ÷ 100.", 0.06, "", "0.06.", errs=[(0.6, "That is ÷ 10.")], obj="O1"),
            num("m7u03s1r06", "Work out 2.5 ÷ 10³.", 0.0025, "", "0.0025.", obj="O1"),
            num("m7u03s1r07", "Write 10⁴ as an ordinary number.", 10000, "", "10 000.", errs=[(40, "10⁴ is 10 × 10 × 10 × 10, not 10 × 4.")], obj="O1"),
            mcq("m7u03s1r08", "Fill the gap: 0.67 × ☐ = 67.", [("100", True, ""), ("10", False, ""), ("1000", False, "")], "", "100.", obj="O1"),
        ],
        "prac": [
            num("m7u03s1p01", "Work out 0.004 × 10⁴.", 40, "", "40.", obj="O1"),
            num("m7u03s1p02", "Work out 307 ÷ 10³.", 0.307, "", "0.307.", obj="O1"),
            num("m7u03s1p03", "Fill the gap: 48 ÷ ☐ = 0.048. Give the power of 10 as a number.", 1000, "How many places did the digits move?", "3 places: 1000.", obj="O1"),
            num("m7u03s1p04", "A bag of rice has a mass of 2.4 kg. What is this in grams?", 2400, "1 kg = 1000 g.", "2400 g.", obj="O1"),
            num("m7u03s1p05", "A coin is 1.85 mm thick. How tall is a stack of 100 coins, in cm?", 18.5, "185 mm, then ÷ 10.", "18.5 cm.", obj="O1", skill="Problem solving"),
            grid("m7u03s1p06", "Bigger or smaller than the start number?", ["bigger", "smaller"], [("3.2 × 100", "bigger"), ("3.2 ÷ 10", "smaller"), ("0.5 × 10³", "bigger"), ("500 ÷ 10²", "smaller")], "", "× makes bigger, ÷ makes smaller.", obj="O1"),
            explain("m7u03s1p07", "Max says 0.3 × 100 = 0.300. Explain his mistake and give the right answer.", [("adding zeros to a decimal doesn't change it", ["zero|same|doesn.?t change|0\\.3"]), ("digits move 2 places left", ["move|place|left"]), ("answer 30", ["\\b30\\b"])],
                    2, "0.300 is still 0.3: adding zeros after a decimal changes nothing. Multiplying by 100 moves the digits 2 places left: 0.3 × 100 = 30.", "", obj="O1"),
            num("m7u03s1p08", "A $1000 prize is shared equally by 100 people. How much does each get (in $)?", 10, "", "$10.", obj="O1"),
        ],
        "adv": [
            num("m7u03s1a01", "* Advanced. Work out 0.52 × 10³ ÷ 10².", 5.2, "× 1000 then ÷ 100: overall × 10.", "5.2.", diff="H", obj="O1"),
            mcq("m7u03s1a02", "* Advanced. Which is the odd one out?", [("0.07 × 10³", True, "This is 70; the others are 7."), ("700 ÷ 10²", False, "7"), ("0.7 × 10", False, "7"), ("7000 ÷ 10³", False, "7")], "Work out each one.", "0.07 × 10³ = 70.", diff="H", obj="O1"),
            num("m7u03s1a03", "* Advanced. Light travels about 300 000 km each second. Write 300 000 as 3 × 10ⁿ. What is n?", 5, "Count the zeros.", "3 × 10⁵.", diff="H", obj="O1"),
        ],
        "more": [
            num("m7u03s1m01", "Work out 5.6 × 100.", 560, "", "560.", obj="O1"),
            num("m7u03s1m02", "Work out 0.09 × 10.", 0.9, "", "0.9.", obj="O1"),
            num("m7u03s1m03", "Work out 820 ÷ 100.", 8.2, "", "8.2.", obj="O1"),
            num("m7u03s1m04", "Work out 3 ÷ 1000.", 0.003, "", "0.003.", obj="O1"),
            num("m7u03s1m05", "Work out 0.016 × 10².", 1.6, "", "1.6.", obj="O1"),
            num("m7u03s1m06", "Change 450 cm to metres.", 4.5, "÷ 100", "4.5 m.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 3.2 Rounding (to whole numbers, 10s, 100s and decimal places)
# =====================================================================================================
NOTES[(3, "3.2")] = L(
    H("How fast?",
      "A sprinter's time is shown on a big screen as **10.4 s**, but the timing system measured **10.386 s**.",
      "Why does the screen not show every digit? What would it show with two digits after the point? Try it before you read on."),
    R("Rounding whole numbers",
      "To round 3748 to the nearest hundred: it lies between 3700 and 3800; the tens digit is 4 (less than 5), so it rounds down to 3700.",
      qq=num("m7u03s2t01", "Round 6251 to the nearest hundred.", 6300, "Look at the tens digit.", "Tens digit 5 → round up: 6300.", errs=[(6200, "5 or more rounds up."), (6250, "That is the nearest ten.")])),
    I("Degree of accuracy",
      "You are always told how accurate the rounded number must be – this is the **degree of accuracy**: nearest whole number, 1 decimal place (1 d.p.), 2 d.p. and so on.",
      "The rule is the same every time:",
      table=[["Step", "What to do"], ["1", "Find the digit in the last place you want to keep."], ["2", "Look at the next digit to its right (the 'decider')."], ["3", "5 or more → add 1 to the kept digit. Less than 5 → keep it as it is."], ["4", "Remove all the digits after the kept place."]]),
    I("Rounding to decimal places",
      "10.386 rounded to **1 d.p.**: keep the tenths digit 3; the decider is 8, so round up → **10.4**.",
      "10.386 rounded to **2 d.p.**: keep the hundredths digit 8; the decider is 6, so round up → **10.39**.",
      fig={"kind": "numline", "min": 10.38, "max": 10.39, "minor": 0, "ticks": [[10.385, "10.385 (halfway)"], [10.39, "10.39"]], "mark": 10.386},
      then=["On the number line, 10.386 is past the halfway mark 10.385, so it is nearer 10.39."]),
    Y("Round",
      num("m7u03s2t02", "Round 4.6274 to 2 decimal places.", 4.63, "Keep the hundredths digit 2; the decider is 7.", "4.63.",
          errs=[(4.62, "The decider 7 is 5 or more, so round up."), (4.627, "That is 3 d.p.")])),
    M("How do I round to a number of decimal places?",
      "Count that many digits after the decimal point; draw a line after the last one.",
      "Look at the digit just after the line.",
      "5 or more: increase the last kept digit by 1. Under 5: leave it.",
      "Write the answer with exactly that many decimal places – even if the last one is 0."),
    W("Rounding to 1 d.p.",
      "Round 27.649 to 1 decimal place.",
      [("27.6 | 49", "keep 1 digit after the point"), ("decider is 4", "less than 5"), ("27.6", "")],
      "27.6", check="27.649 is between 27.6 and 27.7, and below 27.65, so 27.6. ✓"),
    W("A 9 that rolls over",
      "Round 3.596 to 2 decimal places.",
      [("3.59 | 6", "keep two digits after the point"), ("decider is 6 → add 1 to the 9", ""), ("3.59 + 0.01 = 3.60", "the 9 becomes 0 and carries"), ("3.60", "keep the 0: it shows 2 d.p.")],
      "3.60", check="3.596 lies between 3.59 and 3.60, nearer 3.60. ✓"),
    W("Rounding money",
      "Three friends share a $25 bill equally. How much should each pay, to the nearest cent?",
      [("25 ÷ 3 = 8.3333…", ""), ("cents → 2 d.p.: 8.33 | 33", ""), ("decider 3 → round down", ""), ("$8.33", "")],
      "$8.33", check="3 × 8.33 = 24.99, 1 cent short – someone pays $8.34. ✓"),
    W("Different degrees of accuracy",
      "Round 0.70816 to (a) 1 d.p. (b) 2 d.p. (c) 3 d.p.",
      [("1 d.p.: 0.7 | 0816 → decider 0 → 0.7", ""), ("2 d.p.: 0.70 | 816 → decider 8 → 0.71", ""), ("3 d.p.: 0.708 | 16 → decider 1 → 0.708", "")],
      "0.7, 0.71, 0.708"),
    Y("Round up or down?",
      mcq("m7u03s2t03", "Which number rounds to 5.2 (1 d.p.)?", [("5.248", True, "Decider 4 → stays 5.2."), ("5.25", False, "Decider 5 → 5.3."), ("5.14", False, "That rounds to 5.1."), ("5.29", False, "That rounds to 5.3.")],
          "Look only at the hundredths digit.", "5.248 → 5.2.")),
    ER("Looking at the wrong digit",
       "Round 8.2471 to 1 decimal place.",
       ["The last digit is 1, so round down", "8.2471 → 8.247 → 8.25 → 8.3", "Answer: 8.3"],
       0,
       "Only the digit straight after the kept place matters. Keep 8.2; the decider is 4 → round down. Rounding again and again (8.25 → 8.3) gives the wrong answer.",
       [("8.2 | 471: decider is 4", ""), ("Answer: 8.2", "")],
       "Find the first wrong line.", id="m7u03s2t04"),
    X("Rounding in stages",
      "Round in ONE step from the original number. 8.2471 → 8.2 (not 8.25 → 8.3)."),
    T("Keep the zero",
      "3.596 to 2 d.p. is 3.60, not 3.6: the 0 shows the answer is accurate to 2 decimal places."),
    K("What to remember",
      "Find the last digit to keep; look at the next digit (the decider).",
      "5 or more → round up; under 5 → keep.",
      "Round in one step from the original number.",
      "Give exactly the number of decimal places asked for, keeping any final 0."),
    stops=[
        (0, num("m7u03s2k01", "Before you go on: a sprint takes 10.386 seconds. What is this time to 2 decimal places?", 10.39, "Keep 10.38; the next digit is 6.", "The next digit after 10.38 is 6, so round up: 10.39.", errs=[(10.38, "6 is 5 or more, so round up.")])),
        (4, num("m7u03s2k02", "Round 12.75 to 1 d.p.", 12.8, "", "The next digit after 12.7 is 5, so round up: 12.8.", errs=[(12.7, "5 rounds up.")])),
        (9, num("m7u03s2k03", "Round 0.0458 to 2 d.p.", 0.05, "", "The next digit after 0.04 is 5, so round up: 0.05.", errs=[(0.04, "Decider 5 → round up."), (0.046, "That is 3 d.p.")])),
        (14, short("m7u03s2k04", "Quick check: round 6.997 to 2 d.p. (write all the digits).", ["7.00"], "The 9s roll over.", "Keep 6.99. The next digit is 7, so round up: 6.99 + 0.01 = 7.00.", mis=[[["7", "7.0"], "The value is right. Show 2 decimal places: write both zeros."]])),
    ],
    practice={
        "req": [
            num("m7u03s2r01", "Round 6.38 to the nearest whole number.", 6, "", "6.", obj="O2"),
            num("m7u03s2r02", "Round 14.73 to 1 d.p.", 14.7, "", "14.7.", obj="O2"),
            num("m7u03s2r03", "Round 2.065 to 2 d.p.", 2.07, "", "2.07.", obj="O2"),
            num("m7u03s2r04", "Round 0.3914 to 3 d.p.", 0.391, "", "0.391.", obj="O2"),
            num("m7u03s2r05", "Round 49.96 to 1 d.p.", 50, "", "50.0.", obj="O2"),
            num("m7u03s2r06", "Round 8473 to the nearest 10.", 8470, "", "8470.", obj="O2"),
            mcq("m7u03s2r07", "9.45 rounded to 1 d.p. is", [("9.5", True, ""), ("9.4", False, "5 rounds up.")], "", "9.5.", obj="O2"),
            num("m7u03s2r08", "A bag of apples costs $3.29. Round to the nearest dollar.", 3, "", "$3.", obj="O2"),
        ],
        "prac": [
            num("m7u03s2p01", "Work out 7 ÷ 3 and round to 2 d.p.", 2.33, "", "2.333… → 2.33.", obj="O2"),
            num("m7u03s2p02", "Work out 22 ÷ 7 and round to 3 d.p.", 3.143, "22 ÷ 7 = 3.142857…", "3.143.", obj="O2"),
            short("m7u03s2p03", "Round 5.098 to 2 d.p. (write all the digits).", ["5.10"], "", "5.09 | 8 → 5.10.", obj="O2"),
            mcq("m7u03s2p04", "A number rounds to 3.6 (1 d.p.). Which could it be?", [("3.55", True, "Decider 5 → up to 3.6."), ("3.65", False, "That rounds to 3.7."), ("3.549", False, "That rounds to 3.5.")], "", "3.55.", obj="O2"),
            num("m7u03s2p05", "A plank is 2.4867 m long. Round to the nearest cm (2 d.p.).", 2.49, "", "2.49 m.", obj="O2"),
            explain("m7u03s2p06", "Aisha rounds 4.349 to 1 d.p. by doing 4.349 → 4.35 → 4.4. Explain her mistake.", [("she rounded in stages / twice", ["stage|twice|two steps|again|more than once"]), ("look only at the hundredths digit 4 → 4.3", ["4\\.3\\b"])],
                    2, "She rounded twice. Round in one step: keep 4.3; the decider is 4, so the answer is 4.3.", "", obj="O2"),
            num("m7u03s2p07", "What is the smallest number with 2 d.p. that rounds to 7.4 (1 d.p.)?", 7.35, "", "7.35.", diff="H", obj="O2"),
            num("m7u03s2p08", "A runner's time is 52.708 s. Round to 2 d.p.", 52.71, "", "52.71.", obj="O2"),
        ],
        "adv": [
            num("m7u03s2a01", "* Advanced. What is the largest number with 3 d.p. that rounds to 0.6 (1 d.p.)?", 0.649, "", "0.649.", diff="VH", obj="O2"),
            explain("m7u03s2a02", "* Advanced. Why might a shop round 0.666… kg to 0.67 kg and not 0.7 kg on a price label?", [("more accurate / closer", ["accura|closer|precise|exact|nearer"]), ("price / money depends on it", ["price|cost|money|cent|fair|charge"])],
                    2, "0.67 is much closer to the true mass, so the customer is charged a fairer price; 0.7 would overcharge.", "", obj="O2"),
            num("m7u03s2a03", "* Advanced. Round 9.9951 to 2 d.p.", 10, "Careful – everything rolls over.", "10.00.", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u03s2m01", "Round 3.84 to 1 d.p.", 3.8, "", "3.8.", obj="O2"),
            num("m7u03s2m02", "Round 0.536 to 2 d.p.", 0.54, "", "0.54.", obj="O2"),
            num("m7u03s2m03", "Round 15.5 to the nearest whole number.", 16, "", "16.", obj="O2"),
            num("m7u03s2m04", "Round 6.1049 to 3 d.p.", 6.105, "", "6.105.", obj="O2"),
            num("m7u03s2m05", "Round 0.08 to 1 d.p.", 0.1, "", "0.1.", obj="O2"),
            num("m7u03s2m06", "Work out 10 ÷ 6 and round to 1 d.p.", 1.7, "", "1.666… → 1.7.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): a place-value chart for × and ÷ by powers of 10 (the start number and the move;
# the answer row is left empty), and a number line between the two possible roundings for rounding questions.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, pv_fig, round_line, steps
_SUP = str.maketrans("⁰¹²³⁴⁵⁶", "0123456")


def _pow(t):
    t = t.strip()
    return int(t[2:].translate(_SUP)) if t.startswith("10") and len(t) > 2 and t[2] in "⁰¹²³⁴⁵⁶" else {"10": 1, "100": 2, "1000": 3}.get(t)


def _pv(x, op, n):
    from decimal import Decimal
    X = Decimal(x); r = X * (10 ** n) if op == "×" else X / (10 ** n)
    word = "place" if n == 1 else "places"
    return pv_fig(x, r.normalize(), f"{op} {10 ** n}: every digit moves {n} {word} {'left' if op == '×' else 'right'}", "left" if op == "×" else "right")


def _pic(q, test=False):
    p = q["prompt"]
    m = _re.match(r"^Work out ([\d.]+) ([×÷]) (10[⁰¹²³⁴⁵⁶]?|100|1000)\.$", p)
    if m and _pow(m[3]): return _pv(m[1], m[2], _pow(m[3])), p.replace("Work out", "Use the place-value chart. Work out", 1)
    if test: return None   # a rounding line shows which end is nearer: Practice only
    m = _re.match(r"^Round ([\d.]+) to (the nearest whole number|1 d\.p\.|2 d\.p\.|3 d\.p\.|the nearest 10)\.$", p)
    if m:
        step = {"the nearest whole number": 1, "1 d.p.": 0.1, "2 d.p.": 0.01, "3 d.p.": 0.001, "the nearest 10": 10}[m[2]]
        return round_line(m[1], step), p + " The number line shows the two possible answers and the halfway point."
    return None


add_figs(NOTES, {
    "m7u03s1r08": pv_fig("0.67", "67", "× ☐: the digits move 2 places left"),
    "m7u03s1p03": pv_fig("48", "0.048", "÷ ☐: the digits move 3 places right", "right"),
    "m7u03s1p04": pv_fig("2.4", "2400", "kg → g: × 1000", "left"),
    "m7u03s1p05": steps("m7u03s1p05", "A coin is 1.85 mm thick. How tall is a stack of 100 coins, in cm? Show your working.", 18.5, [[185, 18.5]],
                        ["1.85 × 100 = 185 mm", "185 ÷ 10 = 18.5 cm"], "Find the height in mm first, then change to cm (10 mm = 1 cm).", "1.85 × 100 = 185 mm = 18.5 cm.",
                        traps=[(185, "That is the height in mm. The question asks for cm."), (1.85, "Multiply by 100 for 100 coins.")], unit="cm", diff="M", obj="O1",
                        fig={"kind": "solid", "solid": "cylinder", "labels": {"r": "", "h": "100 coins"}}),
    "m7u03s1p07": pv_fig("0.3", "30", "× 100: 2 places left"),
    "m7u03s1p08": pv_fig("1000", "10", "÷ 100: 2 places right", "right"),
    "m7u03s1a01": pv_fig("0.52", "520", "× 10³ then ÷ 10²"),
    "m7u03s1m06": pv_fig("450", "4.5", "cm → m: ÷ 100", "right"),
    "m7u03s2r07": round_line("9.45", 0.1),
    "m7u03s2r08": round_line("3.29", 1),
    "m7u03s2p03": round_line("5.098", 0.01),
    "m7u03s2p04": {"kind": "numline", "min": 350, "max": 370, "bare": True, "ticks": [[350, "3.5"], [355, "3.55"], [360, "3.6"], [365, "3.65"], [370, "3.7"]]},
    "m7u03s2p05": round_line("2.4867", 0.01),
    "m7u03s2p06": round_line("4.349", 0.1),
    "m7u03s2p07": {"kind": "numline", "min": 730, "max": 750, "bare": True, "ticks": [[730, "7.3"], [740, "7.4"], [750, "7.5"]], "marks": [740]},
    "m7u03s2p08": round_line("52.708", 0.01),
    "m7u03s2a01": {"kind": "numline", "min": 550, "max": 700, "bare": True, "ticks": [[550, "0.55"], [600, "0.6"], [650, "0.65"], [700, "0.7"]], "marks": [600]},
    "m7u03s2a03": round_line("9.9951", 0.01),
})
auto_figs(NOTES, _pic)
test_pic = lambda q: _pic(q, test=True)


def _pv_rows(top, bottom, labels, text, dir="none"):
    """chart with two given rows (either may be '' for the learner to find)"""
    f = pv_fig(top or bottom, bottom or top, text, dir)
    keys = f["cols"]; g = pv_fig(bottom or top, bottom or top, text, dir)
    # rebuild on the wider of the two column sets
    w = f if len(f["cols"]) >= len(g["cols"]) else g
    def row(v):
        if not v: return ["." if c == "." else "" for c in w["cols"]]
        h = pv_fig(v, v, text, dir); cols = h["cols"]; r = h["rows"][0]; m = dict(zip(cols, r))
        return [m.get(c, "") if c != "." else "." for c in w["cols"]]
    return dict(w, rows=[row(top), row(bottom)], labels=labels)


def test_pic(q):
    r = _pic(q, test=True)
    if r is not None: return r
    p = q["prompt"]
    m = _re.search(r"Round ([\d ]+(?:\.\d+)?) to (\d) decimal places|Round ([\d ]+(?:\.\d+)?) to the nearest (whole number|thousand|1000|100)", p)
    if m:
        x = (m[1] or m[3]).replace(" ", ""); col = f"{m[2]} decimal places" if m[1] else f"the nearest {m[4]}"
        f = pv_fig(x, x, f"Round to {col}: which digit decides?", "none"); f["rows"] = f["rows"][:1]; f["labels"] = [""]; return f
    m = _re.search(r"calculator shows the answer ([\d.]+)…", p)
    if m: f = pv_fig(m[1][:9], m[1][:9], "Which digit decides the 5th decimal place?", "none"); f["rows"] = f["rows"][:1]; f["labels"] = [""]; return f
    m = _re.search(r"([\d.]+) × 10ⁿ = ([\d.]+)\.", p)
    if m: return _pv_rows(m[1], m[2], [m[1], m[2]], "How many places did the digits move?")
    m = _re.search(r"^(1[0 ]+) = 10ⁿ", p)
    if m: x = m[1].replace(" ", ""); f = pv_fig(x, x, "How many places is the 1 from the ones column?", "none"); f["rows"] = f["rows"][:1]; f["labels"] = [""]; return f
    m = _re.search(r"☐ ÷ 10² = ([\d.]+)", p)
    if m: return _pv_rows("", m[1], ["☐", m[1]], "÷ 10²: 2 places right – so go back 2 places left")
    m = _re.search(r"One pen costs \$([\d.]+)\. How much do 1000 pens cost", p)
    if m: return _pv(m[1], "×", 3)
    m = _re.search(r"stack of (10|100) identical books is (\d+) cm", p)
    if m: return _pv(m[2], "÷", len(m[1]) - 1)
    m = _re.search(r"Explain why (\d+) ÷ 100 = ", p)
    if m: return _pv(m[1], "÷", 2)
    m = _re.search(r"Explain why ([\d.]+) × 10 is", p)
    if m: return _pv(m[1], "×", 1)
    return None
