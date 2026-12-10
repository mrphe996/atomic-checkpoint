# -*- coding: utf-8 -*-
"""Stage 5 · Unit 8 Probability – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, short, explain

NOTES = {}


def lk(id, prompt, right, **kw):
    words = ["impossible", "unlikely", "even chance", "likely", "certain"]
    return mcq(id, prompt, [(w, w == right, "") for w in words], "", "", fixed=True, **kw)


# =====================================================================================================
# 8.1 Likelihood
# =====================================================================================================
NOTES[(8, "8.1")] = L(
    H("Sports day",
      "The weather app says **90% chance of rain** on sports day. Your friend says 'It **might** rain.'",
      "Which description tells you more? Think about it before you read on."),
    R("Fractions of a whole",
      "3 out of 4 parts is ¾.",
      qq=mcq("m5u08s1t01", "Which is bigger: 1/2 or 1/4?", [("1/2", True, ""), ("1/4", False, "")], "", "")),
    I("The language of chance",
      "We describe how likely an event is with words on a **likelihood scale**:",
      table=[["Word", "Meaning", "Example"], ["impossible", "cannot happen", "rolling a 7 on a 1–6 dice"], ["unlikely", "less than half", "snow in a desert"], ["even chance", "half the time", "a coin landing heads"], ["likely", "more than half", "rain with a 90% forecast"], ["certain", "must happen", "a Monday after a Sunday"]],
      then=["90% chance of rain is **likely** – much more useful than 'might'."]),
    I("Equally likely outcomes",
      "Outcomes are **equally likely** when each has the same chance – a fair coin (heads, tails), a fair dice (1 to 6).",
      fig={"kind": "spinner", "labels": ["red", "blue", "red", "green"]},
      then=["On this spinner red has 2 of 4 equal parts – **even chance**. Blue and green are equally likely to each other, but each is **unlikely**."]),
    Y("Place it",
      mcq("m5u08s1t02", "Rolling an even number on a fair 1–6 dice is…", [("even chance", True, ""), ("likely", False, ""), ("unlikely", False, "")], "", "")),
    M("How do I describe how likely something is?",
      "Count all the possible outcomes.",
      "Count the ones you want.",
      "None → impossible; all → certain; exactly half → even chance.",
      "Less than half → unlikely; more than half → likely."),
    W("Dice",
      "How likely is rolling a number less than 6 on a 1–6 dice?",
      [("5 of 6 outcomes", ""), ("more than half", "")],
      "likely"),
    W("Bag of counters",
      "A bag has 1 blue and 9 yellow counters. Take one without looking. Blue?",
      [("1 of 10", ""), ("less than half", "")],
      "unlikely"),
    W("Compare",
      "Spinner: 3 green sections and 5 orange, all equal. Which colour is more likely?",
      [("5 > 3", "")],
      "orange"),
    W("Impossible",
      "Picking a red counter from a bag of blue counters.",
      [("no red at all", "")],
      "impossible"),
    Y("Bag",
      mcq("m5u08s1t03", "A bag has 4 red and 4 white beads. Red is…", [("even chance", True, ""), ("likely", False, "")], "", "")),
    ER("Mixing up 'possible' with 'likely'",
       "A bag has 2 red and 8 green sweets. How likely is red?",
       ["Red is possible, so it is likely."],
       0,
       "Possible is not the same as likely: 2 of 10 is less than half, so red is unlikely.",
       [("unlikely", "")],
       "Find the first wrong line.", id="m5u08s1t04"),
    X("Thinking 'it could happen' means 'likely'",
      "Compare with half: less than half is unlikely."),
    T("Real life",
      "Weather forecasts, games and sports commentators use the language of chance every day."),
    K("What to remember",
      "impossible – unlikely – even chance – likely – certain.",
      "Equally likely outcomes have the same chance.",
      "Count outcomes and compare with half.",
      "Possible does not mean likely."),
    stops=[
        (0, mcq("m5u08s1k01", "Before you read on: which tells you more?", [("90% chance of rain", True, ""), ("it might rain", False, "")], "", "")),
        (4, lk("m5u08s1k02", "A coin lands heads:", "even chance")),
        (9, lk("m5u08s1k03", "Rolling a 0 on a 1–6 dice:", "impossible")),
        (14, lk("m5u08s1k04", "Quick check: 9 blue counters and 1 red. Blue is…", "likely")),
    ],
    practice={
        "req": [
            lk("m5u08s1r01", "Rolling a number from 1 to 6 on a 1–6 dice:", "certain", obj="O1"),
            lk("m5u08s1r02", "Rolling an 8 on a 1–6 dice:", "impossible", obj="O1"),
            lk("m5u08s1r03", "Rolling a 6 on a 1–6 dice:", "unlikely", obj="O1"),
            lk("m5u08s1r04", "Rolling an odd number on a 1–6 dice:", "even chance", obj="O1"),
            lk("m5u08s1r05", "Bag: 7 green, 1 white. Green is…", "likely", obj="O1"),
            lk("m5u08s1r06", "Bag: 5 red, 5 blue. Blue is…", "even chance", obj="O1"),
            mcq("m5u08s1r07", "Are heads and tails equally likely on a fair coin?", [("yes", True, ""), ("no", False, "")], "", "", obj="O1"),
            mcq("m5u08s1r08", "Spinner: 6 yellow and 2 purple equal parts. More likely?", [("yellow", True, ""), ("purple", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            lk("m5u08s1p01", "Picking a vowel from the letters of CAT:", "unlikely", obj="O1"),
            lk("m5u08s1p02", "Picking a consonant from the letters of BOOK:", "even chance", obj="O1"),
            lk("m5u08s1p03", "A number from 1–10 picked at random is less than 9:", "likely", obj="O1"),
            explain("m5u08s1p04", "A spinner has red, blue and green sections of different sizes. Explain why the colours might not be equally likely.", [("different sizes", ["size|bigger|smaller|larger|area|different"])], 1, "The sections are different sizes, so a bigger section has a better chance.", "", obj="O1"),
            mcq("m5u08s1p05", "Which is most likely with a 1–6 dice?", [("a number bigger than 1", True, ""), ("a 6", False, ""), ("an even number", False, "")], "", "", obj="O1"),
            num("m5u08s1p06", "A bag has 3 red and some blue counters. Red has an even chance. How many blue?", 3, "", "", obj="O1"),
            lk("m5u08s1p07", "The day after Friday is Saturday:", "certain", obj="O1"),
            mcq("m5u08s1p08", "Bag A: 2 red of 10. Bag B: 2 red of 4. Which gives a better chance of red?", [("Bag B", True, ""), ("Bag A", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m5u08s1a01", "* Advanced. Design a bag of 12 counters where red is likely but not certain.", [("red more than 6 and fewer than 12", ["\\b(7|8|9|10|11)\\b"])], 1, "e.g. 9 red and 3 blue – more than half red, but not all.", "", diff="H", obj="O1"),
            num("m5u08s1a02", "* Advanced. A bag has 5 red, 3 blue and some green. Red and 'not red' have an even chance. How many green?", 2, "Not red must also be 5.", "", diff="H", obj="O1"),
            mcq("m5u08s1a03", "* Advanced. Two fair dice are rolled. Total of 13?", [("impossible", True, ""), ("unlikely", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            lk("m5u08s1m01", "The sun rises tomorrow:", "certain", obj="O1"),
            lk("m5u08s1m02", "A coin lands tails:", "even chance", obj="O1"),
            lk("m5u08s1m03", "Picking blue from a bag of only red:", "impossible", obj="O1"),
            lk("m5u08s1m04", "Bag: 1 red, 9 blue. Red is…", "unlikely", obj="O1"),
            lk("m5u08s1m05", "Bag: 1 red, 9 blue. Blue is…", "likely", obj="O1"),
            mcq("m5u08s1m06", "Fair dice outcomes are…", [("equally likely", True, ""), ("not equally likely", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 8.2 Experiments and simulations
# =====================================================================================================
NOTES[(8, "8.2")] = L(
    H("Paper cup flip",
      "Flip a paper cup. It can land **upright**, **upside down** or **on its side**.",
      "Are the three outcomes equally likely? How could you find out? Decide before you read on."),
    R("Tally",
      "𝍸 = 5.",
      qq=num("m5u08s2t01", "A tally shows 𝍸 𝍸 ||. How many?", 12, "", "12.")),
    I("Chance experiments",
      "In a **chance experiment** you repeat something many times (each try is a **trial**) and record the results in a **tally chart** or frequency table.",
      table=[["Cup lands", "Tally", "Frequency"], ["upright", "𝍸 |||", "8"], ["upside down", "𝍸 𝍸", "10"], ["on its side", "𝍸 𝍸 𝍸 𝍸 𝍸 𝍸 ||", "32"]],
      then=["After 50 trials 'on its side' happened most – the outcomes are **not** equally likely."]),
    I("Predictions and simulations",
      "**Predict** first, then compare. A fair coin, 20 flips: predict about 10 heads. You might get 8 or 12 – results vary, but more trials usually get closer to the prediction.",
      "A **simulation** uses something simple to act out a real event, e.g. a coin to stand for 'boy or girl', or a dice for 'which of 6 lunches'."),
    Y("Predict",
      num("m5u08s2t02", "A fair dice is rolled 60 times. About how many 4s would you expect?", 10, "60 ÷ 6.", "About 10.")),
    M("How do I carry out a chance experiment?",
      "Predict what should happen.",
      "Do many trials and record with tallies.",
      "Total the frequencies.",
      "Compare results with the prediction – more trials is more reliable."),
    W("Coin",
      "40 coin flips: 23 heads. Compare with the prediction.",
      [("prediction 20 heads", ""), ("23 is close to 20", "")],
      "close to the prediction"),
    W("Spinner",
      "Spinner ¼ red. 80 spins. Prediction for red?",
      [("80 ÷ 4", "")],
      "about 20"),
    W("Is the dice fair?",
      "120 rolls: six came up 45 times.",
      [("expected about 20", ""), ("45 is far more", "")],
      "probably not fair"),
    W("Simulation",
      "Use a dice to simulate choosing one of 3 teams.",
      [("1–2 → A, 3–4 → B, 5–6 → C", "")],
      "each team 2 numbers"),
    Y("More trials",
      mcq("m5u08s2t03", "Which is more reliable?", [("200 trials", True, ""), ("10 trials", False, "")], "", "")),
    ER("Expecting exact results",
       "10 coin flips gave 7 heads.",
       ["It should be exactly 5, so the coin is unfair."],
       0,
       "Results vary; 10 trials is too few to decide. Do many more trials.",
       [("do more trials", "")],
       "Find the first wrong line.", id="m5u08s2t04"),
    X("Deciding from a few trials",
      "Small experiments vary a lot – repeat many times."),
    T("Real life",
      "Scientists test new medicines with many trials, and game designers simulate thousands of games before release."),
    K("What to remember",
      "Trial = one try; record with tallies.",
      "Predict, then compare.",
      "Results vary; more trials → more reliable.",
      "A simulation models a real event."),
    stops=[
        (0, mcq("m5u08s2k01", "Before you read on: how could you find out?", [("flip it many times and record", True, ""), ("flip it once", False, "")], "", "")),
        (4, num("m5u08s2k02", "Total trials: 8 + 10 + 32?", 50, "", "")),
        (9, num("m5u08s2k03", "A fair coin, 50 flips. Expected heads?", 25, "", "")),
        (14, mcq("m5u08s2k04", "Quick check: 10 flips, 7 heads. Unfair?", [("can't tell yet", True, ""), ("yes, definitely", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m5u08s2r01", "Tally 𝍸 𝍸 𝍸 |. Frequency?", 16, "", "", obj="O2"),
            num("m5u08s2r02", "A fair coin, 100 flips. Expected heads?", 50, "", "", obj="O2"),
            num("m5u08s2r03", "A fair 1–6 dice, 30 rolls. Expected 2s?", 5, "", "", obj="O2"),
            num("m5u08s2r04", "Spinner ½ blue, 40 spins. Expected blue?", 20, "", "", obj="O2"),
            num("m5u08s2r05", "Results: red 12, blue 15, green 3. Total trials?", 30, "", "", obj="O2"),
            mcq("m5u08s2r06", "Do results always match predictions exactly?", [("no", True, ""), ("yes", False, "")], "", "", obj="O2"),
            mcq("m5u08s2r07", "Simulating 'yes or no' with equal chance – use a…", [("coin", True, ""), ("1–6 dice (only the 6)", False, "")], "", "", obj="O2"),
            num("m5u08s2r08", "A fair dice, 600 rolls. Expected 6s?", 100, "", "", obj="O2"),
        ],
        "prac": [
            num("m5u08s2p01", "Spinner with 5 equal parts, 1 is gold. 50 spins. Expected gold?", 10, "", "", obj="O2"),
            mcq("m5u08s2p02", "200 coin flips: 104 heads. The coin is…", [("probably fair", True, ""), ("unfair", False, "")], "", "", obj="O2"),
            mcq("m5u08s2p03", "60 dice rolls: 1 came up 31 times. The dice is…", [("probably not fair", True, ""), ("fair", False, "")], "Expected 10.", "", obj="O2"),
            explain("m5u08s2p04", "Explain why doing 500 trials is better than 20.", [("more reliable / closer", ["reliable|closer|accurate|better|nearer"])], 1, "More trials give results that are more reliable and closer to what is expected.", "", obj="O2"),
            explain("m5u08s2p05", "How could you use a 1–6 dice to simulate picking one of 2 drinks with equal chance?", [("split odd/even or 1–3/4–6", ["odd|even|1.{0,5}3|4.{0,5}6"])], 1, "e.g. odd numbers → juice, even numbers → water.", "", obj="O2"),
            num("m5u08s2p06", "Bag: 1 red, 3 blue (replaced each time). 80 picks. Expected red?", 20, "", "", obj="O2"),
            mcq("m5u08s2p07", "A drawing pin lands point up 14 times in 40 trials. Point up is…", [("unlikely", True, ""), ("likely", False, "")], "", "", obj="O2"),
            num("m5u08s2p08", "Point up 14 of 40. How many times NOT point up?", 26, "", "", obj="O2"),
        ],
        "adv": [
            num("m5u08s2a01", "* Advanced. Point up 14 times in 40 trials. Predict point up in 200 trials.", 70, "×5.", "", diff="H", obj="O2"),
            explain("m5u08s2a02", "* Advanced. Two groups flipped the same cup. Group A: 20 trials, 2 upright. Group B: 300 trials, 45 upright. Whose result would you trust more and why?", [("Group B", ["\\bB\\b"]), ("more trials", ["more|300"])], 2, "Group B – 300 trials is far more reliable than 20.", "", diff="H", obj="O2"),
            mcq("m5u08s2a03", "* Advanced. A spinner is ⅓ red. In 90 spins, red came up 29 times. Is that close to the prediction?", [("yes – 30 predicted", True, ""), ("no", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m5u08s2m01", "Tally 𝍸 ||. Frequency?", 7, "", "", obj="O2"),
            num("m5u08s2m02", "A fair coin, 20 flips. Expected tails?", 10, "", "", obj="O2"),
            num("m5u08s2m03", "A fair dice, 12 rolls. Expected 5s?", 2, "", "", obj="O2"),
            mcq("m5u08s2m04", "One try in an experiment is a…", [("trial", True, ""), ("tally", False, "")], "", "", obj="O2"),
            mcq("m5u08s2m05", "More trials usually give…", [("more reliable results", True, ""), ("exact results", False, "")], "", "", obj="O2"),
            num("m5u08s2m06", "Results 9, 6, 5. Total?", 20, "", "", obj="O2"),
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
hand(NOTES, {
    "s1p08": {"kind": "row", "items": [{"kind": "bag", "counts": {"red": 2, "blue": 8}}, {"kind": "bag", "counts": {"red": 2, "blue": 2}}]},
    "s1p06": {"kind": "bag", "counts": {"red": 3}}, "s1a02": {"kind": "bag", "counts": {"red": 5, "blue": 3}},
    "s2r04": {"kind": "spinner", "labels": ["blue", ""]}, "s2a03": {"kind": "spinner", "labels": ["red", "", ""]},
    "s2p08": BARS([{"label": "", "segs": [S("point up 14", 14, 1), S("?", 20)], "total": "40 trials"}]),
    "s2a01": BARS([{"label": "", "segs": [S("14", 14, 1), S("", 26)], "total": "40 trials"}], note="predict for 200 trials"),
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps
_fig = lambda i: next(q.get("fig") for les in NOTES.values() for l in les["practice"].values() for q in l if q["id"] == i)
add_figs(NOTES, {"m5u08s2a01": steps("m5u08s2a01", "* Advanced. A drawing pin lands point up 14 times in 40 trials. Predict how many times it lands point up in 200 trials. Show your working.", 70, [[5, 70]],
    ["200 ÷ 40 = 5", "14 × 5 = 70"], "200 trials is how many lots of 40?", "200 trials is 5 lots of 40, so expect 14 × 5 = 70 point up.",
    traps=[(14, "14 was for 40 trials. There are 5 times as many trials now.")], unit="", diff="H", obj="O2", fig=_fig("m5u08s2a01"))})
