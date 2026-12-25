# -*- coding: utf-8 -*-
"""Stage 5 · Unit 13 Ratio and proportion – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain
from maths_notes_v4.s9_common import fr

NOTES = {}
COL = {"r": ("#F4A6A6", "R"), "w": ("#FFFFFF", "W")}
CELLS = lambda cells, cols, rows=1: {"kind": "cells", "cells": [[i, 0, COL[c][0], COL[c][1]] for i, c in enumerate(cells)], "cols": cols, "rows": rows}


def rt(id, prompt, ans, hint, reason, **kw):
    a = ans.replace(" ", "")
    return short(id, prompt, [ans, a, a.replace(":", " : ")], hint, reason, **kw)


# =====================================================================================================
# 13.1 Ratio
# =====================================================================================================
NOTES[(13, "13.1")] = L(
    H("Bead bracelet",
      "Zara makes a bracelet with a pattern: **2 red beads for every 3 white beads**.",
      "If she uses 8 red beads, how many white beads does she need? Try it before you read on."),
    R("Groups",
      "4 groups of 3 = 12.",
      qq=num("m5u13s1t01", "5 groups of 3?", 15, "", "15.")),
    I("Ratio: 'for every'",
      "A **ratio** compares one part with another part. '2 red **for every** 3 white' is written **2 : 3** (red : white).",
      fig=CELLS(["r", "r", "w", "w", "w", "r", "r", "w", "w", "w"], 10),
      then=["Order matters: red : white = 2 : 3, but white : red = 3 : 2."]),
    I("Scaling a ratio",
      "Repeat the pattern: each group has 2 red and 3 white.",
      table=[["Groups", "Red", "White"], ["1", "2", "3"], ["2", "4", "6"], ["3", "6", "9"], ["4", "8", "12"]],
      then=["8 red = 4 groups → **12 white**."]),
    Y("Write it",
      rt("m5u13s1t02", "For every 1 cat there are 4 mice. Ratio cats : mice?", "1:4", "", "1 : 4.")),
    M("How do I use a ratio?",
      "Write the ratio in the order given.",
      "Find how many groups (÷ by the part you know).",
      "Multiply the other part by the number of groups.",
      "Check by making a table."),
    W("Write a ratio",
      "A fruit bowl: 5 apples and 2 bananas. Apples : bananas?",
      [("apples first", "")],
      "5 : 2"),
    W("Scale up",
      "Squash: 1 cup of juice for every 6 cups of water. Juice for 18 cups of water?",
      [("18 ÷ 6 = 3 groups", ""), ("1 × 3", "")],
      "3 cups"),
    W("Find the total",
      "Ratio boys : girls = 3 : 4, 12 boys. Children altogether?",
      [("12 ÷ 3 = 4 groups", ""), ("girls 4 × 4 = 16", ""), ("12 + 16", "")],
      "28"),
    W("Order matters",
      "4 green for every 1 yellow. Yellow : green?",
      [("swap", "")],
      "1 : 4"),
    Y("Scale",
      num("m5u13s1t03", "2 red : 3 white. 10 red. White?", 15, "5 groups.", "15.")),
    ER("Adding instead of multiplying",
       "2 red : 3 white. 8 red. White?",
       ["8 is 6 more than 2, so 3 + 6 = 9 white"],
       0,
       "8 red is 4 groups of 2, so white = 4 × 3 = 12.",
       [("12", "")],
       "Find the first wrong line.", id="m5u13s1t04"),
    X("Adding the same amount to both parts",
      "Ratios scale by multiplying."),
    T("Real life",
      "Recipes, paint mixing and building with concrete (1 cement for every 3 sand) all use ratios."),
    K("What to remember",
      "Ratio compares part to part: 'for every'.",
      "Written a : b – order matters.",
      "Scale by multiplying both parts by the same number."),
    stops=[
        (0, num("m5u13s1k01", "A bracelet has 2 red beads for every 3 white beads. Zara uses 8 red beads. How many white beads does she need?", 12, "How many groups of 2 red beads are in 8?", "8 ÷ 2 = 4 groups, and 4 × 3 = 12.", errs=[(9, "You added 6 to both. Think in groups: 3 white beads go with every 2 red beads.")])),
        (4, rt("m5u13s1k02", "A bracelet has 2 red beads for every 3 white beads. What is the ratio of white beads to red beads?", "3:2", "The order of the words is the order of the numbers.", "3 white beads for every 2 red beads: 3 : 2.", mis=[[["2:3", "2 : 3", "2 to 3"], "That is red to white. Which colour comes first in the question?"]])),
        (9, num("m5u13s1k03", "Juice for 18 cups of water (1 : 6)?", 3, "", "")),
        (14, num("m5u13s1k04", "Quick check: 3 : 4, 12 boys. Girls?", 16, "", "")),
    ],
    practice={
        "req": [
            rt("m5u13s1r01", "3 dogs and 7 cats. Dogs : cats?", "3:7", "", "", obj="O1"),
            rt("m5u13s1r02", "3 dogs and 7 cats. Cats : dogs?", "7:3", "", "", obj="O1"),
            num("m5u13s1r03", "1 teacher for every 8 pupils. Pupils for 3 teachers?", 24, "", "", obj="O1"),
            num("m5u13s1r04", "2 eggs for every 1 cup of flour. Eggs for 5 cups?", 10, "", "", obj="O1"),
            num("m5u13s1r05", "1 : 5. The first part is 4. The second?", 20, "", "", obj="O1"),
            num("m5u13s1r06", "3 : 2. The first part is 9. The second?", 6, "", "", obj="O1"),
            rt("m5u13s1r07", "For every 2 squares there are 5 circles. Ratio squares : circles?", "2:5", "", "", obj="O1"),
            num("m5u13s1r08", "2 : 5. 6 squares. Circles?", 15, "", "", obj="O1"),
        ],
        "prac": [
            num("m5u13s1p01", "Paint: 3 blue for every 1 white. 12 tins blue. White?", 4, "", "", obj="O1"),
            num("m5u13s1p02", "Same paint: total tins?", 16, "", "", obj="O1"),
            num("m5u13s1p03", "5 : 2. Second part is 14. First?", 35, "", "", obj="O1"),
            explain("m5u13s1p04", "A recipe uses 1 lemon for every 4 glasses. Explain how to find the lemons for 20 glasses.", [("20 ÷ 4", ["20 ?÷ ?4|divide|groups"]), ("5 lemons", ["\\b5\\b|five"])], 2, "20 ÷ 4 = 5 groups, so 5 lemons.", "", obj="O1"),
            num("m5u13s1p05", "4 : 3 ratio of boys to girls, 21 girls. Boys?", 28, "", "", obj="O1"),
            mcq("m5u13s1p06", "Which shows the same ratio as 2 : 3?", [("6 : 9", True, ""), ("4 : 5", False, "")], "", "", obj="O1"),
            num("m5u13s1p07", "A pattern: 1 star for every 3 hearts. 32 shapes. Stars?", 8, "groups of 4.", "", obj="O1"),
            rt("m5u13s1p08", "8 apples, 4 pears. Simplest ratio apples : pears?", "2:1", "", "", obj="O1"),
        ],
        "adv": [
            num("m5u13s1a01", "* Advanced. 2 : 3 red to white, 40 beads in total. Red?", 16, "5 per group, 8 groups.", "", diff="H", obj="O1"),
            rt("m5u13s1a02", "* Advanced. A class has 12 boys and 18 girls. Simplest ratio boys : girls?", "2:3", "", "", diff="H", obj="O1"),
            explain("m5u13s1a03", "* Advanced. Is 3 : 4 the same as 4 : 3? Use an example.", [("no", ["\\bno\\b|not"]), ("example", ["\\d"])], 2, "No – 3 boys : 4 girls means more girls; 4 : 3 means more boys.", "", diff="H", obj="O1"),
        ],
        "more": [
            rt("m5u13s1m01", "2 cars, 5 bikes. Cars : bikes?", "2:5", "", "", obj="O1"),
            num("m5u13s1m02", "1 : 2. First 3. Second?", 6, "", "", obj="O1"),
            num("m5u13s1m03", "1 : 3. First 5. Second?", 15, "", "", obj="O1"),
            num("m5u13s1m04", "2 : 1. First 10. Second?", 5, "", "", obj="O1"),
            rt("m5u13s1m05", "4 red, 1 blue. Blue : red?", "1:4", "", "", obj="O1"),
            num("m5u13s1m06", "1 : 4. Second 20. First?", 5, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 13.2 Proportion
# =====================================================================================================
NOTES[(13, "13.2")] = L(
    H("Same bracelet",
      "Zara's bracelet has **2 red beads for every 3 white beads**.",
      "What fraction of all the beads are red? Is it 2/3? Think about it before you read on."),
    R("Ratio",
      "2 red for every 3 white is 2 : 3.",
      qq=num("m5u13s2t01", "How many beads in one group of 2 red and 3 white?", 5, "", "5.")),
    I("Proportion: 'in every', 'out of'",
      "A **proportion** compares a part with the **whole**. In every group of 5 beads, 2 are red: **2 out of 5**, or 2/5 of the beads are red.",
      fig=CELLS(["r", "r", "w", "w", "w"], 5),
      then=["Ratio red : white = 2 : 3 (part : part). Proportion red = 2/5 (part : whole)."]),
    I("Using proportion",
      "If 2 in every 5 beads are red, in 20 beads there are 4 groups → **8 red**.",
      table=[["Whole", "Red (2 in every 5)"], ["5", "2"], ["10", "4"], ["20", "8"], ["35", "14"]]),
    Y("Out of",
      fr("m5u13s2t02", "3 in every 4 pupils walk to school. What fraction walk?", 3, 4, "", "3/4.")),
    M("How do I use proportion?",
      "Find the size of one whole group.",
      "Write the part 'out of' the whole as a fraction.",
      "Scale: how many groups in the total?",
      "Multiply the part by the number of groups."),
    W("Fraction",
      "In every 10 cars, 3 are white.",
      [("3 out of 10", "")],
      "3/10 white"),
    W("From a ratio",
      "1 blue for every 4 green. Proportion blue?",
      [("group = 5", ""), ("1 out of 5", "")],
      "1/5"),
    W("Scale",
      "2 in every 7 days are weekend days. Weekend days in 28 days?",
      [("28 ÷ 7 = 4 groups", ""), ("2 × 4", "")],
      "8"),
    W("Percent",
      "1 in every 4 tickets wins.",
      [("1/4", "")],
      "25%"),
    Y("Scale",
      num("m5u13s2t03", "1 in every 3 sweets is red. Red in 24 sweets?", 8, "", "8.")),
    ER("Using the ratio as the fraction",
       "2 red for every 3 white. Fraction red?",
       ["2/3"],
       0,
       "The whole group is 2 + 3 = 5, so red = 2/5.",
       [("2/5", "")],
       "Find the first wrong line.", id="m5u13s2t04"),
    X("Mixing up part : part and part : whole",
      "Proportion uses the whole group as the denominator."),
    T("Real life",
      "'4 out of 5 dentists…', '1 in every 3 days is rainy' – adverts and weather reports use proportion."),
    K("What to remember",
      "Proportion: part out of whole ('in every', 'out of').",
      "Ratio a : b → proportion a/(a + b).",
      "Scale by the number of groups."),
    stops=[
        (0, mcq("m5u13s2k01", "A bracelet has 2 red beads for every 3 white beads. What fraction of all the beads are red?", [("2/5", True, ""), ("2/3", False, "That compares red with white. Compare red with all the beads.")], "How many beads are in one group, red and white together?", "2 red and 3 white make 5 beads, and 2 of the 5 are red: 2/5.")),
        (4, num("m5u13s2k02", "2 in every 5 beads are red. How many red beads are there in 20 beads?", 8, "How many groups of 5 are in 20?", "20 ÷ 5 = 4 groups, and 4 × 2 = 8.", errs=[(4, "That is the number of groups. How many red beads are in each group?"), (10, "That is half. 2 in every 5 is less than half.")])),
        (9, fr("m5u13s2k03", "1 blue for every 4 green. Fraction blue?", 1, 5, "", "")),
        (14, num("m5u13s2k04", "Quick check: 2 in every 7 days, 28 days. How many?", 8, "", "")),
    ],
    practice={
        "req": [
            fr("m5u13s2r01", "1 in every 2 pupils has a pet. Fraction?", 1, 2, "", "", obj="O2"),
            fr("m5u13s2r02", "3 out of 10 apples are green. Fraction?", 3, 10, "", "", obj="O2"),
            num("m5u13s2r03", "1 in every 4 is red. Red in 12?", 3, "", "", obj="O2"),
            num("m5u13s2r04", "2 in every 5 are blue. Blue in 15?", 6, "", "", obj="O2"),
            fr("m5u13s2r05", "1 red for every 2 blue. Fraction red?", 1, 3, "", "", obj="O2"),
            fr("m5u13s2r06", "3 red for every 1 blue. Fraction blue?", 1, 4, "", "", obj="O2"),
            num("m5u13s2r07", "1 in every 10 is a winner. Winners in 50?", 5, "", "", obj="O2"),
            mcq("m5u13s2r08", "'4 out of 5' is…", [("a proportion", True, ""), ("a ratio", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m5u13s2p01", "3 in every 8 children wear glasses. In 40 children?", 15, "", "", obj="O2"),
            fr("m5u13s2p02", "2 cats for every 3 dogs. Fraction cats?", 2, 5, "", "", obj="O2"),
            num("m5u13s2p03", "2 cats : 3 dogs, 30 animals. Dogs?", 18, "", "", obj="O2"),
            explain("m5u13s2p04", "Explain the difference between '1 for every 3' and '1 in every 3'.", [("for every: 4 in group", ["4|four|1/4|part"]), ("in every: 3 in group", ["1/3|whole|3 in total|out of 3"])], 2, "'1 for every 3' is a ratio – groups of 4, so 1/4. '1 in every 3' is a proportion – groups of 3, so 1/3.", "", obj="O2"),
            num("m5u13s2p05", "1 in every 4 tickets wins. %?", 25, "", "", obj="O2"),
            num("m5u13s2p06", "7 out of 10 pupils like music. In 60 pupils?", 42, "", "", obj="O2"),
            mcq("m5u13s2p07", "Bigger proportion?", [("3 in every 4", True, ""), ("2 in every 3", False, "")], "", "", obj="O2"),
            num("m5u13s2p08", "4 in every 5 seats are full. 100 seats. Empty?", 20, "", "", obj="O2"),
        ],
        "adv": [
            num("m5u13s2a01", "* Advanced. 3 in every 5 marbles are red; there are 18 red. Total marbles?", 30, "", "", diff="H", obj="O2"),
            num("m5u13s2a02", "* Advanced. 2 : 5 green to yellow. 70 counters. Green?", 20, "groups of 7.", "", diff="H", obj="O2"),
            explain("m5u13s2a03", "* Advanced. 'In Class A, 12 out of 30 walk; in Class B, 10 out of 20.' Which class has the greater proportion walking?", [("Class B", ["\\bB\\b"]), ("half vs 2/5", ["1/2|half|0\\.5|50|2/5|0\\.4|40"])], 2, "Class B: 10/20 = ½, but Class A: 12/30 = 2/5.", "", diff="VH", obj="O2"),
        ],
        "more": [
            fr("m5u13s2m01", "1 out of 3?", 1, 3, "", "", obj="O2"),
            num("m5u13s2m02", "1 in every 2. In 10?", 5, "", "", obj="O2"),
            num("m5u13s2m03", "1 in every 5. In 20?", 4, "", "", obj="O2"),
            fr("m5u13s2m04", "1 red for every 1 blue. Fraction red?", 1, 2, "", "", obj="O2"),
            num("m5u13s2m05", "3 in every 10. In 30?", 9, "", "", obj="O2"),
            mcq("m5u13s2m06", "Proportion compares a part with…", [("the whole", True, ""), ("another part", False, "")], "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): ratio bars (one box per part) ----
from maths_notes_v4.pic_primary import hand, BARS, S
_r = lambda a, b, na="first", nb="second", note=None: BARS([{"label": na, "segs": [S("", 1, 0)] * a, "total": ""}, {"label": nb, "segs": [S("", 1, 1)] * b, "total": ""}], note=note)
hand(NOTES, {
    "s1r04": _r(2, 1, "eggs", "cups of flour", "5 cups"), "s1r05": _r(1, 5, note="first part = 4"), "s1r06": _r(3, 2, note="first part = 9"),
    "s1r08": _r(2, 5, "squares", "circles", "6 squares"), "s1p01": _r(3, 1, "blue", "white", "12 tins of blue"), "s1p02": _r(3, 1, "blue", "white", "12 tins of blue"),
    "s1p03": _r(5, 2, note="second part = 14"), "s1p05": _r(4, 3, "boys", "girls", "21 girls"), "s1p07": _r(1, 3, "stars", "hearts", "32 shapes"),
    "s1a01": _r(2, 3, "red", "white", "40 beads"), "s2a02": _r(2, 5, "green", "yellow", "70 counters"),
    "s1m02": _r(1, 2, note="first = 3"), "s1m03": _r(1, 3, note="first = 5"), "s1m04": _r(2, 1, note="first = 10"), "s1m06": _r(1, 4, note="second = 20"),
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps
_fig = lambda i: next(q.get("fig") for les in NOTES.values() for l in les["practice"].values() for q in l if q["id"] == i)
add_figs(NOTES, {"m5u13s1a01": steps("m5u13s1a01", "* Advanced. Red and white beads are in the ratio 2 : 3. There are 40 beads in total. How many are red? Show your working.", 16, [[5, 8, 16]],
    ["2 + 3 = 5 parts", "40 ÷ 5 = 8 in each part", "2 × 8 = 16"], "Add the parts, find one part, then take 2 parts.", "There are 5 parts; each part is 40 ÷ 5 = 8, so red is 2 × 8 = 16.",
    traps=[(24, "24 is the white beads (3 parts)."), (20, "The beads are not split in half: share by 2 : 3.")], unit="", diff="H", obj="O1", fig=_fig("m5u13s1a01"))})
