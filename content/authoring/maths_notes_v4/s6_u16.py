# -*- coding: utf-8 -*-
"""Stage 6 · Unit 16 The laws of arithmetic – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 16.1 The laws of arithmetic
# =====================================================================================================
NOTES[(16, "16.1")] = L(
    H("Quick calculator",
      "Two friends work out **25 × 17 × 4**. One multiplies left to right with big numbers; the other finishes in two seconds.",
      "What clever trick could make this easy? And what does 3 + 4 × 5 equal – 35 or 23? Think about it before you read on."),
    R("Order of operations",
      "Brackets first, then × and ÷, then + and −.",
      qq=num("m6u16s1t01", "Work out 3 + 4 × 5.", 23, "× before +.", "23.")),
    I("Commutative and associative laws",
      "**Commutative**: you can swap the order when you **add** or **multiply**: 25 × 17 × 4 = 25 × 4 × 17.",
      "**Associative**: you can group in any order: (25 × 4) × 17 = 100 × 17 = **1700**.",
      "These laws do **not** work for − and ÷: 10 − 3 ≠ 3 − 10."),
    I("Distributive law",
      "**Distributive**: multiply a sum by multiplying each part: 6 × 23 = 6 × 20 + 6 × 3 = 120 + 18 = **138**.",
      "It works backwards too: 7 × 38 + 7 × 62 = 7 × (38 + 62) = 7 × 100 = **700**.",
      table=[["Law", "Example"], ["commutative", "8 + 15 = 15 + 8; 4 × 9 = 9 × 4"], ["associative", "(6 + 7) + 3 = 6 + (7 + 3)"], ["distributive", "5 × 46 = 5 × 40 + 5 × 6"], ["order of operations", "(3 + 4) × 5 = 35; 3 + 4 × 5 = 23"]]),
    Y("Regroup",
      num("m6u16s1t02", "Work out 5 × 39 × 2 the easy way.", 390, "5 × 2 = 10.", "390.")),
    M("How do I use the laws to calculate easily?",
      "Look for pairs that make 10, 100 or 1000.",
      "Reorder and regroup (+ and × only).",
      "Split numbers with the distributive law.",
      "Use brackets and the order of operations correctly."),
    W("Adding",
      "Work out 37 + 48 + 63.",
      [("37 + 63 = 100", ""), ("100 + 48 = 148", "")],
      "148"),
    W("Distributive",
      "Work out 8 × 57.",
      [("8 × 50 = 400", ""), ("8 × 7 = 56", ""), ("456", "")],
      "456"),
    W("Factorise",
      "Work out 13 × 6 + 13 × 4.",
      [("13 × (6 + 4) = 13 × 10", "")],
      "130"),
    W("Brackets",
      "Work out 36 ÷ (9 − 3) + 2.",
      [("brackets: 6", ""), ("36 ÷ 6 = 6", ""), ("+ 2 = 8", "")],
      "8"),
    Y("Order",
      num("m6u16s1t03", "Work out (2 + 6) × 5 − 4.", 36, "", "36.")),
    ER("Changed the order of a subtraction",
       "Work out 20 − 7 − 3 by regrouping.",
       ["20 − (7 − 3) = 20 − 4 = 16"],
       0,
       "Subtraction isn't associative: 20 − 7 − 3 = 13 − 3 = 10 (or 20 − (7 + 3) = 10).",
       [("20 − 10 = 10", "")],
       "Find the first wrong line.", id="m6u16s1t04"),
    X("Using the laws with − or ÷",
      "Commutative and associative laws work for + and × only."),
    T("Real life",
      "Shop assistants and mental-maths champions use these laws to calculate quickly."),
    K("What to remember",
      "Commutative: a + b = b + a, a × b = b × a.",
      "Associative: regroup + or ×.",
      "Distributive: a × (b + c) = a × b + a × c.",
      "Brackets, then × ÷, then + −."),
    stops=[
        (0, num("m6u16s1k01", "Before you read on: 25 × 17 × 4?", 1700, "", "")),
        (4, num("m6u16s1k02", "6 × 23 using the distributive law?", 138, "", "")),
        (9, num("m6u16s1k03", "7 × 38 + 7 × 62?", 700, "", "")),
        (14, num("m6u16s1k04", "Quick check: (3 + 4) × 5?", 35, "", "")),
    ],
    practice={
        "req": [
            num("m6u16s1r01", "4 × 19 × 25?", 1900, "", "", obj="O1"),
            num("m6u16s1r02", "45 + 27 + 55?", 127, "", "", obj="O1"),
            num("m6u16s1r03", "6 × 34?", 204, "", "", obj="O2"),
            num("m6u16s1r04", "9 × 12 + 9 × 8?", 180, "", "", obj="O2"),
            num("m6u16s1r05", "10 − 2 × 3?", 4, "", "", obj="O2"),
            num("m6u16s1r06", "(10 − 2) × 3?", 24, "", "", obj="O2"),
            mcq("m6u16s1r07", "Which is true?", [("7 × 8 = 8 × 7", True, ""), ("8 − 7 = 7 − 8", False, "")], "", "", obj="O1"),
            num("m6u16s1r08", "2 × 47 × 50?", 4700, "", "", obj="O1"),
        ],
        "prac": [
            num("m6u16s1p01", "15 × 99 (use 15 × 100 − 15)?", 1485, "", "", obj="O2"),
            num("m6u16s1p02", "48 ÷ (2 + 6) × 3?", 18, "", "", obj="O2"),
            num("m6u16s1p03", "125 × 7 × 8?", 7000, "", "", obj="O1"),
            explain("m6u16s1p04", "Explain how the distributive law helps you work out 7 × 98.", [("7 × 100 − 7 × 2", ["100|2|98 ?= ?100"]), ("686", ["686"])], 2, "7 × 98 = 7 × 100 − 7 × 2 = 700 − 14 = 686.", "", obj="O2"),
            num("m6u16s1p05", "3 × 4 + 5 × 2?", 22, "", "", obj="O2"),
            mcq("m6u16s1p06", "Where do brackets go to make 2 + 3 × 4 = 20?", [("(2 + 3) × 4", True, ""), ("2 + (3 × 4)", False, "")], "", "", obj="O2"),
            num("m6u16s1p07", "18 + 26 + 82 + 74?", 200, "", "", obj="O1"),
            num("m6u16s1p08", "12 × 15 (as 12 × 10 + 12 × 5)?", 180, "", "", obj="O2"),
        ],
        "adv": [
            num("m6u16s1a01", "* Advanced. 25 × 36 (use 25 × 4 × 9)?", 900, "", "", diff="H", obj="O1"),
            explain("m6u16s1a02", "* Advanced. Show that division is not commutative with an example.", [("example", ["\\d ?÷ ?\\d|\\d ?/ ?\\d"]), ("different answers", ["not|different|≠"])], 2, "e.g. 12 ÷ 3 = 4 but 3 ÷ 12 = ¼ – different answers.", "", diff="H", obj="O1"),
            num("m6u16s1a03", "* Advanced. 6 × (5 + 4)² ÷ 3?", 162, "Brackets, then the square.", "", diff="VH", obj="O2"),
        ],
        "more": [
            num("m6u16s1m01", "5 × 7 × 2?", 70, "", "", obj="O1"),
            num("m6u16s1m02", "13 + 9 + 7?", 29, "", "", obj="O1"),
            num("m6u16s1m03", "2 + 3 × 2?", 8, "", "", obj="O2"),
            num("m6u16s1m04", "(2 + 3) × 2?", 10, "", "", obj="O2"),
            num("m6u16s1m05", "4 × 21?", 84, "", "", obj="O2"),
            num("m6u16s1m06", "20 ÷ 4 + 1?", 6, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)
