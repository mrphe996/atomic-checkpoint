# -*- coding: utf-8 -*-
"""Stage 6 · Unit 9 Probability – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr

NOTES = {}
SPIN = lambda labels, **k: dict({"kind": "spinner", "labels": labels}, **k)

# =====================================================================================================
# 9.1 Describing and predicting likelihood
# =====================================================================================================
NOTES[(9, "9.1")] = L(
    H("Spinner game",
      "At the school fair, a spinner has **8 equal sections**: 4 red, 3 blue and 1 gold. Landing on gold wins a prize.",
      "How likely is a prize? Can you describe the chance with a number? Think about it before you read on."),
    R("Likelihood words",
      "impossible – unlikely – even chance – likely – certain.",
      qq=mcq("m6u09s1t01", "Rolling a 7 on a normal dice is …", [("impossible", True, ""), ("unlikely", False, "")], "", "")),
    I("Chance as a fraction or percentage",
      "When outcomes are **equally likely**: chance = number of ways it can happen ÷ total number of outcomes.",
      table=[["Colour", "Sections", "Fraction", "Percentage"], ["red", "4", "4/8 = ½", "50%"], ["blue", "3", "3/8", "37.5%"], ["gold", "1", "1/8", "12.5%"]],
      fig=SPIN(["R", "B", "R", "B", "R", "G", "R", "B"]),
      then=["Gold: **1/8 = 12.5%** – unlikely. Chances go from 0 (impossible) to 1 or 100% (certain)."]),
    I("Mutually exclusive outcomes and predicting",
      "Red, blue and gold are **mutually exclusive** – the spinner can't land on two at once. Their chances add to 1: ½ + ⅜ + ⅛ = 1.",
      "To **predict**: in 40 spins, expect about ⅛ × 40 = **5 golds** – but real results vary."),
    Y("Fraction",
      fr("m6u09s1t02", "Chance of blue?", 3, 8, "3 sections out of 8.", "3/8.")),
    M("How do I describe and predict likelihood?",
      "Count all the equally likely outcomes.",
      "Count the ones you want.",
      "Chance = wanted ÷ total (as a fraction, decimal or %).",
      "Predict: chance × number of trials."),
    W("Dice",
      "Chance of an even number on a dice.",
      [("2, 4, 6 → 3 out of 6", ""), ("= ½ = 50%", "")],
      "½"),
    W("Bag",
      "A bag has 3 green and 7 yellow counters. Chance of green as a percentage.",
      [("3 out of 10", ""), ("30%", "")],
      "30%"),
    W("Not",
      "Chance of NOT gold on the spinner.",
      [("1 − ⅛ = ⅞", "")],
      "⅞"),
    W("Predict",
      "Flip a coin 60 times. Expected heads?",
      [("½ × 60 = 30", "")],
      "about 30"),
    Y("Predict",
      num("m6u09s1t03", "Spin 80 times. Expected reds?", 40, "½ × 80.", "40.")),
    ER("Counted colours, not sections",
       "Chance of red on the spinner (4 red, 3 blue, 1 gold sections).",
       ["3 colours, so 1/3"],
       0,
       "Count the equal SECTIONS: 4 of 8 are red → 4/8 = ½.",
       [("4/8 = ½", "")],
       "Find the first wrong line.", id="m6u09s1t04"),
    X("Counting colours instead of equal outcomes",
      "Count every equally likely outcome."),
    T("Real life",
      "Weather forecasts ('70% chance of rain') and game designers use probabilities."),
    K("What to remember",
      "Chance = wanted ÷ total equally likely outcomes.",
      "0 = impossible, 1 (100%) = certain.",
      "Mutually exclusive chances add to 1.",
      "Expected number = chance × trials."),
    stops=[
        (0, fr("m6u09s1k01", "A spinner has 8 equal parts: 1 gold, 4 red and 3 blue. What is the chance of gold?", 1, 8, "How many of the 8 parts are gold?", "1 of 8 equal parts is gold: 1/8.", errs=[(1 / 7, "Count all the parts, the gold one, too."), (1 / 3, "There are 3 colours, but they do not have the same number of parts.")])),
        (4, num("m6u09s1k02", "A spinner has 8 equal parts: 1 gold, 4 red and 3 blue. What is the chance of red, as a percentage (%)?", 50, "Write it as a fraction first. Can you make the fraction simpler?", "4/8 = 1/2 = 50%.", errs=[(4, "That is the number of red parts. What part of the whole spinner is it?"), (0.5, "That is the decimal. How many out of 100 is it?")])),
        (9, num("m6u09s1k03", "1/8 of a spinner is gold. You spin it 40 times. How many golds do you expect?", 5, "Find 1/8 of 40.", "40 ÷ 8 = 5.", errs=[(8, "8 is the number of parts. Find 1/8 of 40."), (320, "That is 40 × 8. Only some of the 40 spins are gold.")])),
        (14, fr("m6u09s1k04", "Quick check: chance of a 6 on a dice?", 1, 6, "", "")),
    ],
    practice={
        "req": [
            fr("m6u09s1r01", "Dice: chance of a 3?", 1, 6, "", "", obj="O1"),
            fr("m6u09s1r02", "Dice: chance of more than 4?", 1, 3, "", "", obj="O1"),
            num("m6u09s1r03", "Coin: chance of tails as a percentage?", 50, "", "", obj="O1"),
            fr("m6u09s1r04", "Bag 2 red, 3 blue: chance of red?", 2, 5, "", "", obj="O1"),
            num("m6u09s1r05", "Bag 2 red, 3 blue: chance of blue as a %?", 60, "", "", obj="O1"),
            mcq("m6u09s1r06", "Chance 0 means …", [("impossible", True, ""), ("certain", False, "")], "", "", obj="O1"),
            num("m6u09s1r07", "Chance of rain 30%. Chance of no rain (%)?", 70, "", "", obj="O1"),
            num("m6u09s1r08", "Dice rolled 60 times. Expected 5s?", 10, "", "", obj="O1"),
        ],
        "prac": [
            fr("m6u09s1p01", "Cards 1–20: chance of a multiple of 5?", 1, 5, "", "", obj="O1"),
            num("m6u09s1p02", "Spinner: red 40%, blue 35%, the rest green. Green %?", 25, "", "", obj="O1"),
            mcq("m6u09s1p03", "Which are mutually exclusive on one dice roll?", [("'a 2' and 'a 5'", True, ""), ("'even' and 'a 2'", False, "")], "", "", obj="O1"),
            explain("m6u09s1p04", "Sam rolled a dice 6 times and got no 6. He says the dice is unfair. Is he right? Explain.", [("no / not enough rolls", ["\\bno\\b|not enough|few|small"]), ("expected only 1", ["1|one|chance|vary"])], 2, "No – you only expect about one 6 in 6 rolls, and results vary; you need many more rolls to judge.", "", obj="O1"),
            num("m6u09s1p05", "Bag of 20 counters: chance of yellow is 25%. Number of yellow?", 5, "", "", obj="O1"),
            fr("m6u09s1p06", "Letters of MATHEMATICS: chance of M?", 2, 11, "", "", obj="O1"),
            num("m6u09s1p07", "Spinner chance of gold ⅛. Spins to expect 6 golds?", 48, "", "", obj="O1"),
            mcq("m6u09s1p08", "Most likely on the fair spinner?", [("red", True, ""), ("gold", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            num("m6u09s1a01", "* Advanced. Add 2 more gold sections to the spinner (now 10 sections). Chance of gold as a %?", 30, "3 out of 10.", "", diff="H", obj="O1"),
            explain("m6u09s1a02", "* Advanced. Design a spinner where the chance of blue is 1/4 and of red is twice that of green.", [("e.g. 8 sections: 2 blue, 4 red, 2 green", ["blue.*red.*green|\\d"])], 1, "e.g. 8 equal sections: 2 blue (¼), 4 red and 2 green (red twice green).", "", diff="VH", obj="O1"),
            fr("m6u09s1a03", "* Advanced. Two coins: chance of two heads?", 1, 4, "HH, HT, TH, TT.", "", diff="H", obj="O1"),
        ],
        "more": [
            fr("m6u09s1m01", "Coin: chance of heads?", 1, 2, "", "", obj="O1"),
            fr("m6u09s1m02", "Dice: chance of 1 or 2?", 1, 3, "", "", obj="O1"),
            num("m6u09s1m03", "Certain as a %?", 100, "", "", obj="O1"),
            fr("m6u09s1m04", "Bag 1 red, 4 blue: chance of red?", 1, 5, "", "", obj="O1"),
            num("m6u09s1m05", "Coin flipped 20 times. Expected heads?", 10, "", "", obj="O1"),
            mcq("m6u09s1m06", "Chance of sun 90% is …", [("very likely", True, ""), ("unlikely", False, "")], "", "", obj="O1"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026) ----
from maths_notes_v4.pic_primary import hand, BARS, S
_SP = (1, "spinner")
hand(NOTES, {
    "s1p08": _SP, "s1a01": _SP,
    "s1p05": BARS([{"label": "", "segs": [S("25%", 1, 1), S("", 1), S("", 1), S("", 1)], "total": "20 counters"}]),
    "s1p07": {"kind": "spinner", "labels": ["gold", "", "", "", "", "", "", ""]},
})
