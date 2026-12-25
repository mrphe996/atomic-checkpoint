# -*- coding: utf-8 -*-
"""Stage 4 · Unit 9 Comparing, rounding and dividing – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain
from maths_notes_v4.s9_common import seq

NOTES = {}
NL = lambda mn, mx, **k: dict({"kind": "numline", "min": mn, "max": mx}, **k)


def rem(id, prompt, q, r, hint, reason, **kw):
    like = next(f"{a} r {b}" for a, b in ((7, 2), (7, 1), (8, 3), (8, 1)) if a != q and b != r)   # an example that gives no part of the answer away
    return short(id, prompt + f" Write it like {like}.", [f"{q} r {r}", rf"/^\s*{q}\s*r(em(ainder)?)?\s*{r}\s*$/i"], hint, reason, skill="Application", **kw)


# =====================================================================================================
# 9.1 Rounding, ordering and comparing whole numbers
# =====================================================================================================
NOTES[(9, "9.1")] = L(
    H("Mountain heights",
      "Two mountains are **3478 m** and **3487 m** tall. A sign says one is 'about 3500 m'.",
      "Which is taller? Could both be 'about 3500 m'? Think before you read on."),
    R("Place value",
      "In 3478, the 4 is worth 400.",
      qq=num("m4u09s1t01", "Value of the 8 in 3487?", 80, "", "80.")),
    I("Comparing and ordering",
      "Compare digits from the **left**: 3478 and 3487 – thousands 3 = 3, hundreds 4 = 4, tens **7 < 8**. So **3478 < 3487**.",
      "Use < (less than) and > (greater than). Order by comparing place by place."),
    I("Rounding",
      "To round, look at the digit to the **right** of the place you are rounding to: **5 or more → round up**; **4 or less → round down**.",
      table=[["Number", "Nearest 10", "Nearest 100", "Nearest 1000"], ["3478", "3480", "3500", "3000"], ["3487", "3490", "3500", "3000"], ["6250", "6250", "6300", "6000"]],
      then=["Both mountains are about 3500 m to the nearest 100."]),
    Y("Round",
      num("m4u09s1t02", "2763 to the nearest 100?", 2800, "", "2800.")),
    M("How do I round a number?",
      "Find the digit in the place you are rounding to.",
      "Look at the digit to its right.",
      "5 or more: round up. 4 or less: round down.",
      "Replace the digits to the right with zeros."),
    W("Nearest 10",
      "4326.",
      [("ones digit 6 → up", "")],
      "4330"),
    W("Nearest 1000",
      "7499.",
      [("hundreds digit 4 → down", "")],
      "7000"),
    W("Order",
      "Order 5302, 5032, 5320.",
      [("hundreds: 3, 0, 3", ""), ("tens: 0 vs 2", "")],
      "5032, 5302, 5320"),
    W("Halfway",
      "850 to the nearest 100.",
      [("tens digit 5 → up", "")],
      "900"),
    Y("Compare",
      mcq("m4u09s1t03", "6049 ☐ 6094", [("<", True, ""), (">", False, "")], "", "")),
    ER("Rounding down at 5",
       "Round 2650 to the nearest 100.",
       ["tens digit 5 → round down → 2600"],
       0,
       "5 rounds UP: 2700.",
       [("2700", "")],
       "Find the first wrong line.", id="m4u09s1t04"),
    X("Rounding 5 down",
      "5 or more rounds up."),
    T("Real life",
      "News reports round crowd sizes ('about 4000 fans'), and shops round prices to compare."),
    K("What to remember",
      "Compare from the left.",
      "< less than, > greater than.",
      "Round: 5 or more up, 4 or less down."),
    stops=[
        (0, mcq("m4u09s1k01", "Before you go on: taller?", [("3487 m", True, ""), ("3478 m", False, "")], "", "")),
        (4, num("m4u09s1k02", "3478 to the nearest 10?", 3480, "", "")),
        (9, num("m4u09s1k03", "7499 to the nearest 1000?", 7000, "", "")),
        (14, num("m4u09s1k04", "Quick check: 2650 to the nearest 100?", 2700, "", "")),
    ],
    practice={
        "req": [
            num("m4u09s1r01", "47 to the nearest 10?", 50, "", "", obj="O1"),
            num("m4u09s1r02", "1234 to the nearest 10?", 1230, "", "", obj="O1"),
            num("m4u09s1r03", "5678 to the nearest 100?", 5700, "", "", obj="O1"),
            num("m4u09s1r04", "8412 to the nearest 1000?", 8000, "", "", obj="O1"),
            num("m4u09s1r05", "3500 to the nearest 1000?", 4000, "", "", obj="O1"),
            mcq("m4u09s1r06", "4521 ☐ 4512", [(">", True, ""), ("<", False, "")], "", "", obj="O1"),
            mcq("m4u09s1r07", "Smallest?", [("2099", True, ""), ("2109", False, ""), ("2190", False, "")], "", "", obj="O1"),
            seq("m4u09s1r08", "Order from smallest: 1500, 1050, 1505.", [1050, 1500, 1505], "", "", obj="O1"),
        ],
        "prac": [
            num("m4u09s1p01", "9950 to the nearest 100?", 10000, "", "", obj="O1"),
            num("m4u09s1p02", "4995 to the nearest 10?", 5000, "", "", obj="O1"),
            seq("m4u09s1p03", "Order from largest: 7203, 7230, 7023, 7320.", [7320, 7230, 7203, 7023], "", "", obj="O1"),
            explain("m4u09s1p04", "Explain why 3449 rounds to 3000 (nearest 1000), not 4000.", [("hundreds digit 4", ["4|hundred"]), ("round down", ["down|less than 5|under 5|below"])], 2, "The hundreds digit is 4, which is less than 5, so we round down to 3000.", "", obj="O1"),
            num("m4u09s1p05", "Smallest whole number that rounds to 600 (nearest 100)?", 550, "", "", obj="O1"),
            num("m4u09s1p06", "Largest whole number that rounds to 600 (nearest 100)?", 649, "", "", obj="O1"),
            mcq("m4u09s1p07", "A crowd of 2847. Nearest 1000?", [("3000", True, ""), ("2000", False, "")], "", "", obj="O1"),
            mcq("m4u09s1p08", "Which is true?", [("6010 > 6001", True, ""), ("6010 < 6001", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m4u09s1a01", "* Advanced. A number rounds to 4000 (nearest 1000) and 4500 (nearest 100). Give one possible number.", [("between 4450 and 4499", ["44[5-9]\\d"])], 1, "Any whole number from 4450 to 4499, e.g. 4460.", "", diff="VH", obj="O1"),
            num("m4u09s1a02", "* Advanced. Using 5, 0, 7, 2 once each: the largest number below 6000?", 5720, "", "", diff="H", obj="O1"),
            num("m4u09s1a03", "* Advanced. How many whole numbers round to 70 (nearest 10)?", 10, "65 to 74.", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m4u09s1m01", "23 to the nearest 10?", 20, "", "", obj="O1"),
            num("m4u09s1m02", "350 to the nearest 100?", 400, "", "", obj="O1"),
            num("m4u09s1m03", "1200 to the nearest 1000?", 1000, "", "", obj="O1"),
            mcq("m4u09s1m04", "2000 ☐ 1999", [(">", True, ""), ("<", False, "")], "", "", obj="O1"),
            num("m4u09s1m05", "85 to the nearest 10?", 90, "", "", obj="O1"),
            mcq("m4u09s1m06", "Bigger: 3456 or 3465?", [("3465", True, ""), ("3456", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 9.2 Division of 2-digit numbers
# =====================================================================================================
NOTES[(9, "9.2")] = L(
    H("Football teams",
      "**58 children** want to play football. Each team needs **5 players**.",
      "How many full teams can be made? How many children are left over? Try it before you read on."),
    R("Division facts",
      "50 ÷ 5 = 10.",
      qq=num("m4u09s2t01", "45 ÷ 5?", 9, "", "9.")),
    I("Dividing by chunking",
      "Take away **chunks** you know: 58 − 50 (10 teams) = 8; 8 − 5 (1 team) = 3. So 58 ÷ 5 = **11 r 3** – 11 teams and 3 children left.",
      "A **remainder** is what is left over. It is always smaller than the number you divide by."),
    I("Partitioning",
      "Split the number into parts that divide easily: 84 ÷ 4 = 80 ÷ 4 + 4 ÷ 4 = 20 + 1 = **21**.",
      table=[["Division", "Split", "Answer"], ["69 ÷ 3", "60 ÷ 3 + 9 ÷ 3", "23"], ["76 ÷ 4", "40 ÷ 4 + 36 ÷ 4", "19"], ["47 ÷ 6", "42 ÷ 6 = 7, 5 left", "7 r 5"]]),
    Y("Divide",
      num("m4u09s2t02", "96 ÷ 3?", 32, "90 ÷ 3 + 6 ÷ 3.", "32.")),
    M("How do I divide a 2-digit number?",
      "Find a big multiple you know (like 10 lots).",
      "Take it away and keep going.",
      "Count the lots; what is left is the remainder.",
      "Check: answer × divisor + remainder = start number."),
    W("Exact",
      "72 ÷ 6.",
      [("60 ÷ 6 = 10", ""), ("12 ÷ 6 = 2", "")],
      "12"),
    W("Remainder",
      "38 ÷ 4.",
      [("36 ÷ 4 = 9", ""), ("2 left", "")],
      "9 r 2"),
    W("Check",
      "Check 38 ÷ 4 = 9 r 2.",
      [("9 × 4 = 36", ""), ("36 + 2 = 38 ✓", "")],
      "correct"),
    W("Story",
      "50 pencils, 8 per pot. Full pots?",
      [("50 ÷ 8 = 6 r 2", "")],
      "6 full pots"),
    Y("Remainder",
      rem("m4u09s2t03", "29 ÷ 3?", 9, 2, "", "9 r 2.")),
    ER("Remainder too big",
       "58 ÷ 5",
       ["10 r 8"],
       0,
       "8 is more than 5, so another 5 fits: 11 r 3.",
       [("11 r 3", "")],
       "Find the first wrong line.", id="m4u09s2t04"),
    X("Leaving a remainder bigger than the divisor",
      "The remainder must be smaller than the number you divide by."),
    T("Real life",
      "Making teams, packing boxes and sharing sweets all use division with remainders."),
    K("What to remember",
      "Chunk or partition.",
      "Remainder < divisor.",
      "Check by multiplying and adding the remainder."),
    stops=[
        (0, num("m4u09s2k01", "58 children want to play football. Each team needs 5 players. How many full teams can they make?", 11, "10 teams need 50 children. How many children are left then?", "11 teams need 55 children, and 12 teams need 60: 11 full teams.", errs=[(12, "12 teams need 60 children."), (10, "8 children are left then. They can make one more team.")])),
        (4, num("m4u09s2k02", "58 children make as many teams of 5 as they can. How many children are left over?", 3, "11 teams need 55 children.", "58 − 55 = 3.", errs=[(8, "After 10 teams 8 children are left. They can make one more team.")])),
        (9, num("m4u09s2k03", "72 ÷ 6?", 12, "", "")),
        (14, rem("m4u09s2k04", "Quick check: 38 ÷ 4?", 9, 2, "Which number in the 4 times table comes just before 38?", "9 × 4 = 36, and 2 more makes 38: 9 r 2.")),
    ],
    practice={
        "req": [
            num("m4u09s2r01", "48 ÷ 4?", 12, "", "", obj="O2"),
            num("m4u09s2r02", "66 ÷ 3?", 22, "", "", obj="O2"),
            num("m4u09s2r03", "85 ÷ 5?", 17, "", "", obj="O2"),
            num("m4u09s2r04", "56 ÷ 4?", 14, "", "", obj="O2"),
            rem("m4u09s2r05", "17 ÷ 2?", 8, 1, "", "", obj="O2"),
            rem("m4u09s2r06", "26 ÷ 5?", 5, 1, "", "", obj="O2"),
            rem("m4u09s2r07", "43 ÷ 6?", 7, 1, "", "", obj="O2"),
            num("m4u09s2r08", "90 ÷ 6?", 15, "", "", obj="O2"),
        ],
        "prac": [
            rem("m4u09s2p01", "75 ÷ 4?", 18, 3, "", "", obj="O2"),
            rem("m4u09s2p02", "62 ÷ 7?", 8, 6, "", "", obj="O2"),
            num("m4u09s2p03", "45 sweets shared by 4. Each gets?", 11, "", "", obj="O2"),
            explain("m4u09s2p04", "Explain how to check that 53 ÷ 6 = 8 r 5.", [("8 × 6 = 48", ["48|8 ?[×x] ?6"]), ("+ 5 = 53", ["53"])], 2, "8 × 6 = 48, and 48 + 5 = 53 ✓.", "", obj="O2"),
            num("m4u09s2p05", "33 children, 4 per car. Cars needed for everyone?", 9, "33 ÷ 4 = 8 r 1.", "", obj="O2"),
            num("m4u09s2p06", "98 ÷ 7?", 14, "", "", obj="O2"),
            num("m4u09s2p07", "Remainder of 71 ÷ 8?", 7, "", "", obj="O2"),
            mcq("m4u09s2p08", "Which has a remainder?", [("37 ÷ 4", True, ""), ("36 ÷ 4", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m4u09s2a01", "* Advanced. A number ÷ 5 = 13 r 4. The number?", 69, "13 × 5 + 4.", "", diff="H", obj="O2"),
            num("m4u09s2a02", "* Advanced. Largest possible remainder when dividing by 9?", 8, "", "", diff="H", obj="O2"),
            explain("m4u09s2a03", "* Advanced. Find a 2-digit number that leaves remainder 1 when divided by 2, 3 and 4.", [("13, 25, 37, 49, 61, 73, 85, 97", ["\\b(13|25|37|49|61|73|85|97)\\b"])], 1, "e.g. 13 (12 + 1) or 25 (24 + 1).", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m4u09s2m01", "20 ÷ 2?", 10, "", "", obj="O2"),
            num("m4u09s2m02", "36 ÷ 3?", 12, "", "", obj="O2"),
            num("m4u09s2m03", "44 ÷ 4?", 11, "", "", obj="O2"),
            rem("m4u09s2m04", "11 ÷ 2?", 5, 1, "", "", obj="O2"),
            num("m4u09s2m05", "55 ÷ 5?", 11, "", "", obj="O2"),
            rem("m4u09s2m06", "13 ÷ 4?", 3, 1, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)
