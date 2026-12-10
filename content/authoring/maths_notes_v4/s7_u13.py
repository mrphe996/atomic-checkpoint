# -*- coding: utf-8 -*-
"""Stage 7 · Unit 13 Probability – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SF = " Give your answer as a fraction in its simplest form (or a decimal)."


def fr(id, prompt, n, d, hint, reason, errs=(), **kw):
    return num(id, prompt + SF, n / d, hint, reason, errs=[((v[0] / v[1]) if isinstance(v, tuple) else v, f) for v, f in errs], tol=1e-6, **kw)


NL = lambda **k: dict({"kind": "numline", "min": 0, "max": 1, "minor": 0}, **k)
SPIN = lambda sectors, **k: dict({"kind": "spinner", "sectors": sectors}, **k)

# =====================================================================================================
# 13.1 The probability scale
# =====================================================================================================
NOTES[(13, "13.1")] = L(
    H("Will it rain tomorrow?",
      "A weather app says there is a **70% chance of rain** tomorrow. Your friend says rain is 'likely', and your little brother says it's 'certain'.",
      "Who is right? Where would 70% go on a line from 'impossible' to 'certain'? Think about it before you read on."),
    R("Fractions, decimals and percentages",
      "1/2 = 0.5 = 50%; 1/4 = 0.25 = 25%; 3/4 = 0.75 = 75%.",
      qq=num("m7u13s1t01", "Write 70% as a decimal.", 0.7, "", "0.7.")),
    I("The language of chance",
      "**Probability** measures how likely something is to happen. Words help, but numbers are more precise.",
      table=[["Word", "Meaning", "Probability"], ["impossible", "cannot happen", "0"], ["unlikely", "less than an even chance", "between 0 and 0.5"], ["even chance", "as likely to happen as not", "0.5"], ["likely", "more than an even chance", "between 0.5 and 1"], ["certain", "will definitely happen", "1"]]),
    I("The probability scale",
      "Probabilities go from **0** (impossible) to **1** (certain). They can be written as fractions, decimals or percentages – never more than 1 or less than 0.",
      fig=NL(ticks=[[0.5, "0.5 even chance"], [0.7, "0.7 rain"]], mark=0.7),
      then=["70% = 0.7 is 'likely' – but not certain. Your friend is right."]),
    Y("Words",
      mcq("m7u13s1t02", "Which word best describes a probability of 0.15?", [("unlikely", True, ""), ("likely", False, "0.15 < 0.5."), ("impossible", False, "That is 0.")], "", "")),
    M("How do I place an event on the probability scale?",
      "Decide: could it never happen (0)? must it happen (1)? is it 50–50 (0.5)?",
      "Otherwise decide if it is more or less likely than an even chance.",
      "If you have a number, convert it to a decimal to place it.",
      "Remember: probabilities are never below 0 or above 1."),
    W("Placing events",
      "Place on the scale: (a) rolling a 7 on a normal dice (b) a coin landing heads (c) the sun rising tomorrow.",
      [("(a) impossible → 0", "a dice has 1 to 6"), ("(b) even chance → 0.5", ""), ("(c) certain → 1", "")],
      "0, 0.5, 1"),
    W("Comparing probabilities",
      "Which is more likely: an event with probability 3/5 or one with 62%?",
      [("3/5 = 0.6", ""), ("62% = 0.62", ""), ("0.62 > 0.6", "")],
      "62%"),
    W("An impossible value",
      "Ella says the probability of her team winning is 1.2. Can this be right?",
      [("probabilities are between 0 and 1", ""), ("1.2 > 1", "")],
      "No – a probability can't be more than 1"),
    W("Ordering events",
      "Order from least to most likely: P(A) = 0.35, P(B) = 1/4, P(C) = 40%.",
      [("as decimals: 0.35, 0.25, 0.4", ""), ("B, A, C", "")],
      "B, A, C"),
    Y("Valid probability?",
      mcq("m7u13s1t03", "Which can NOT be a probability?", [("−0.2", True, "Probabilities are never negative."), ("0", False, ""), ("0.99", False, "")], "", "")),
    ER("Probability over 1",
       "A bag has 3 red and 5 blue sweets. Find the probability of picking red.",
       ["red : blue = 3 : 5", "P(red) = 5/3"],
       1,
       "Probability = favourable outcomes ÷ TOTAL outcomes = 3/8. 5/3 is more than 1, which is impossible.",
       [("P(red) = 3/8", "")],
       "Find the first wrong line.", id="m7u13s1t04"),
    X("Probabilities bigger than 1",
      "If your answer is more than 1 (or negative), something is wrong."),
    T("Real life",
      "Weather forecasts, insurance and sports predictions all use probabilities."),
    K("What to remember",
      "Probability goes from 0 (impossible) to 1 (certain); 0.5 is an even chance.",
      "Use words: impossible, unlikely, even chance, likely, certain.",
      "Write probabilities as fractions, decimals or percentages.",
      "Never below 0 or above 1."),
    stops=[
        (0, mcq("m7u13s1k01", "Before you read on: a 70% chance of rain is …", [("likely", True, ""), ("certain", False, "Only 100% is certain."), ("unlikely", False, "")], "", "")),
        (4, mcq("m7u13s1k02", "Probability 1 means …", [("certain", True, ""), ("even chance", False, "")], "", "")),
        (9, mcq("m7u13s1k03", "More likely: 0.45 or 2/5?", [("0.45", True, "2/5 = 0.4."), ("2/5", False, "")], "", "")),
        (14, mcq("m7u13s1k04", "Quick check: which is a valid probability?", [("3/4", True, ""), ("4/3", False, ""), ("110%", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u13s1r01", "Rolling a 0 on a 1–6 dice is …", [("impossible", True, ""), ("unlikely", False, "")], "", "", obj="O1"),
            mcq("m7u13s1r02", "Tossing a coin and getting tails is …", [("even chance", True, ""), ("likely", False, "")], "", "", obj="O1"),
            num("m7u13s1r03", "What probability means 'certain'?", 1, "", "1.", obj="O1"),
            mcq("m7u13s1r04", "Which is the most likely?", [("0.8", True, ""), ("1/2", False, ""), ("35%", False, "")], "", "", obj="O1"),
            mcq("m7u13s1r05", "A probability of 0.05 is …", [("very unlikely", True, ""), ("likely", False, "")], "", "", obj="O1"),
            num("m7u13s1r06", "Write a probability of 25% as a decimal.", 0.25, "", "0.25.", obj="O1"),
            mcq("m7u13s1r07", "Which is NOT a valid probability?", [("1.5", True, ""), ("0.5", False, ""), ("1", False, "")], "", "", obj="O1"),
            mcq("m7u13s1r08", "Order least to most likely: 0.6, 1/5, 45%", [("1/5, 45%, 0.6", True, ""), ("0.6, 45%, 1/5", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            mcq("m7u13s1p01", "Which is more likely: P = 7/10 or P = 0.68?", [("7/10", True, "0.7 > 0.68."), ("0.68", False, "")], "", "", obj="O1"),
            grid("m7u13s1p02", "Choose the best word.", ["impossible", "unlikely", "even chance", "likely", "certain"], [("a dice shows less than 7", "certain"), ("a coin shows heads", "even chance"), ("it snows in a desert in summer", "unlikely"), ("a dice shows 9", "impossible")], "", "", obj="O1"),
            explain("m7u13s1p03", "Explain why a probability can't be 1.3.", [("max is 1 / certain", ["1|certain|more than"])], 1, "1 means certain; nothing can be more likely than certain, so a probability can't be more than 1.", "", obj="O1"),
            mcq("m7u13s1p04", "Tom says 'it's likely' when the chance is 40%. Is he right?", [("No – 40% is less than an even chance", True, ""), ("Yes", False, "")], "", "", obj="O1"),
            num("m7u13s1p05", "Write 3/8 as a decimal probability.", 0.375, "", "0.375.", obj="O1"),
            mcq("m7u13s1p06", "Which event has probability closest to 0.5?", [("a baby born is a girl", True, ""), ("rolling a 6", False, "1/6."), ("it rains somewhere on Earth today", False, "Nearly certain.")], "", "", obj="O1"),
            mcq("m7u13s1p07", "P(A) = 0.3, P(B) = 1/3. Which is more likely?", [("B", True, "0.333…"), ("A", False, "")], "", "", obj="O1"),
            num("m7u13s1p08", "A forecast gives a 15% chance of snow. Write it as a decimal.", 0.15, "", "0.15.", obj="O1"),
        ],
        "adv": [
            explain("m7u13s1a01", "* Advanced. Describe an event with a probability of exactly 1/2 and one with exactly 1/6.", [("1/2: coin heads / even number on a dice", ["coin|head|tail|even|odd"]), ("1/6: one number on a dice", ["dice|die|six|6"])], 2, "1/2: a fair coin shows heads. 1/6: a fair dice shows a 4.", "", diff="H", obj="O1"),
            mcq("m7u13s1a02", "* Advanced. Which is the best estimate for the probability that a person chosen at random was born on a Sunday?", [("1/7", True, ""), ("1/2", False, ""), ("1/365", False, "")], "", "", diff="H", obj="O1"),
            mcq("m7u13s1a03", "* Advanced. Order: P(A) = 5/9, P(B) = 0.56, P(C) = 55%", [("C, A, B", True, "0.55, 0.555…, 0.56"), ("A, C, B", False, "")], "", "", diff="VH", obj="O1"),
        ],
        "more": [
            mcq("m7u13s1m01", "Probability 0 means …", [("impossible", True, ""), ("unlikely", False, "")], "", "", obj="O1"),
            mcq("m7u13s1m02", "Probability 0.9 is …", [("likely", True, ""), ("unlikely", False, "")], "", "", obj="O1"),
            num("m7u13s1m03", "Even chance as a decimal?", 0.5, "", "0.5.", obj="O1"),
            mcq("m7u13s1m04", "More likely: 0.3 or 1/4?", [("0.3", True, ""), ("1/4", False, "")], "", "", obj="O1"),
            mcq("m7u13s1m05", "Valid probability?", [("0.01", True, ""), ("2", False, "")], "", "", obj="O1"),
            num("m7u13s1m06", "80% as a decimal?", 0.8, "", "0.8.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 13.2 Mutually exclusive outcomes
# =====================================================================================================
NOTES[(13, "13.2")] = L(
    H("Lucky dip",
      "A bag holds **5 red, 3 green and 2 yellow** balls, all the same size. You take one without looking.",
      "What is the probability that it is green? What is the probability that it is NOT green? Try it before you read on."),
    R("Fraction of a total",
      "3 out of 10 as a fraction is 3/10.",
      qq=fr("m7u13s2t01", "6 out of 15 students walk. What fraction walk?", 2, 5, "", "6/15 = 2/5.")),
    I("Equally likely outcomes",
      "The **outcomes** are the possible results. If they are all **equally likely**:",
      table=[["P(event) =", "number of favourable outcomes ÷ total number of outcomes"]],
      then=["There are 10 balls, 3 green: **P(green) = 3/10**. P(red) = 5/10 = 1/2; P(yellow) = 2/10 = 1/5."]),
    I("Mutually exclusive outcomes add to 1",
      "Outcomes are **mutually exclusive** if they can't happen at the same time – a ball can't be red AND green.",
      "The probabilities of all the mutually exclusive outcomes add up to **1**: 5/10 + 3/10 + 2/10 = 1.",
      "So **P(not A) = 1 − P(A)**: P(not green) = 1 − 3/10 = **7/10**."),
    Y("Equally likely",
      fr("m7u13s2t02", "A fair dice is rolled. Find P(a number greater than 4).", 1, 3, "Which numbers are greater than 4?", "5 and 6: 2/6 = 1/3.", errs=[((1, 2), "Only 5 and 6 are greater than 4.")])),
    M("How do I calculate a probability?",
      "List all the equally likely outcomes and count them.",
      "Count the favourable outcomes (the ones you want).",
      "P = favourable ÷ total; simplify.",
      "For 'not', use P(not A) = 1 − P(A). Check all probabilities add to 1."),
    W("A spinner",
      "A fair spinner has 8 equal sections: 3 blue, 4 white, 1 black. Find P(white) and P(not black).",
      [("P(white) = 4/8 = 1/2", ""), ("P(black) = 1/8", ""), ("P(not black) = 1 − 1/8 = 7/8", "")],
      "1/2 and 7/8"),
    W("A missing probability",
      "A bag has red, blue and green counters only. P(red) = 0.35, P(blue) = 0.4. Find P(green).",
      [("they add to 1", "mutually exclusive"), ("P(green) = 1 − 0.35 − 0.4", ""), ("= 0.25", "")],
      "0.25"),
    W("Letters",
      "A letter is picked at random from the word PROBABILITY. Find P(B).",
      [("11 letters", ""), ("2 Bs", ""), ("P(B) = 2/11", "")],
      "2/11"),
    W("Not mutually exclusive",
      "On a dice, are 'even' and 'greater than 3' mutually exclusive?",
      [("4 and 6 are both even and greater than 3", ""), ("they can happen together", "")],
      "No"),
    Y("Not",
      num("m7u13s2t03", "P(a bus is late) = 0.15. Find P(the bus is not late).", 0.85, "", "1 − 0.15 = 0.85.", errs=[(0.15, "Subtract from 1.")])),
    ER("Using the wrong total",
       "A box has 4 white and 6 black pens. Find P(white).",
       ["favourable = 4", "total = 6", "P(white) = 4/6 = 2/3"],
       1,
       "The total is ALL the pens: 4 + 6 = 10, not just the black ones.",
       [("total = 10", ""), ("P(white) = 4/10 = 2/5", "")],
       "Find the first wrong line.", id="m7u13s2t04"),
    X("Dividing by the 'other' count",
      "Always divide by the total number of outcomes."),
    T("Check by adding",
      "Add the probabilities of all the possible outcomes: you must get exactly 1."),
    K("What to remember",
      "P(event) = favourable ÷ total, for equally likely outcomes.",
      "Mutually exclusive outcomes can't happen together.",
      "All the mutually exclusive outcomes add to 1.",
      "P(not A) = 1 − P(A)."),
    stops=[
        (0, fr("m7u13s2k01", "Before you read on: 5 red, 3 green, 2 yellow. P(green)?", 3, 10, "", "3/10.")),
        (4, fr("m7u13s2k02", "A fair dice: P(a 6)?", 1, 6, "", "1/6.")),
        (9, num("m7u13s2k03", "P(win) = 0.07. P(not win)?", 0.93, "", "0.93.")),
        (14, mcq("m7u13s2k04", "Quick check: on one dice roll, 'odd' and 'a 2' are …", [("mutually exclusive", True, ""), ("not mutually exclusive", False, "")], "", "")),
    ],
    practice={
        "req": [
            fr("m7u13s2r01", "A fair dice: P(even)?", 1, 2, "", "3/6 = 1/2.", obj="O2"),
            fr("m7u13s2r02", "A bag has 2 red and 7 blue. P(red)?", 2, 9, "", "2/9.", obj="O2"),
            num("m7u13s2r03", "P(rain) = 0.6. P(no rain)?", 0.4, "", "0.4.", obj="O2"),
            fr("m7u13s2r04", "A card is picked from cards numbered 1–20. P(a multiple of 5)?", 1, 5, "", "4/20 = 1/5.", obj="O2"),
            fr("m7u13s2r05", "A spinner has 5 equal sections numbered 1–5. P(not 3)?", 4, 5, "", "4/5.", obj="O2"),
            num("m7u13s2r06", "P(A) = 0.2, P(B) = 0.5, and A, B, C are the only outcomes. P(C)?", 0.3, "", "0.3.", obj="O2"),
            fr("m7u13s2r07", "A letter from MATHS is picked. P(a vowel)?", 1, 5, "", "1/5.", obj="O2"),
            mcq("m7u13s2r08", "Which pair is mutually exclusive for one dice roll?", [("a 1 and a 6", True, ""), ("odd and less than 4", False, "1 and 3 are both.")], "", "", obj="O2"),
        ],
        "prac": [
            fr("m7u13s2p01", "A bag has 4 red, 5 blue and 3 white. P(not blue)?", 7, 12, "", "7/12.", obj="O2"),
            fr("m7u13s2p02", "A letter is picked from MISSISSIPPI. P(S)?", 4, 11, "", "4/11.", obj="O2"),
            num("m7u13s2p03", "P(red) = 0.25, P(blue) = 0.45, the rest are green. There are 40 counters. How many green?", 12, "P(green) = 0.3.", "0.3 × 40 = 12.", obj="O2"),
            fr("m7u13s2p04", "A dice is rolled. P(a prime number)?", 1, 2, "2, 3, 5.", "3/6 = 1/2.", obj="O2"),
            explain("m7u13s2p05", "A spinner is red or blue. P(red) = 0.4. Jin says P(blue) = 0.4 too. Explain why he is wrong.", [("must add to 1", ["add|total|1"]), ("P(blue) = 0.6", ["0\\.6"])], 2, "Red and blue are the only outcomes, so their probabilities add to 1: P(blue) = 1 − 0.4 = 0.6.", "", obj="O2"),
            fr("m7u13s2p06", "A month is chosen at random. P(it begins with J)?", 1, 4, "January, June, July.", "3/12 = 1/4.", obj="O2"),
            mcq("m7u13s2p07", "Two outcomes have P = 0.3 and 0.8. Can they be the only outcomes and mutually exclusive?", [("No – they add to 1.1", True, ""), ("Yes", False, "")], "", "", diff="H", obj="O2"),
            fr("m7u13s2p08", "A number 1–30 is chosen. P(it is a square number)?", 1, 6, "1, 4, 9, 16, 25.", "5/30 = 1/6.", obj="O2"),
        ],
        "adv": [
            num("m7u13s2a01", "* Advanced. A bag has red and blue balls; P(red) = 3/8. There are 15 blue. How many red?", 9, "Blue is 5/8 = 15.", "9.", diff="VH", obj="O2"),
            num("m7u13s2a02", "* Advanced. P(A) = 2x, P(B) = 3x, P(C) = 0.5 are the only outcomes. Find x.", 0.1, "5x + 0.5 = 1.", "0.1.", diff="VH", obj="O2"),
            fr("m7u13s2a03", "* Advanced. Two coins are tossed. P(exactly one head)?", 1, 2, "HH, HT, TH, TT.", "2/4 = 1/2.", diff="H", obj="O2"),
        ],
        "more": [
            fr("m7u13s2m01", "Dice: P(a 3)?", 1, 6, "", "1/6.", obj="O2"),
            fr("m7u13s2m02", "3 red, 1 blue. P(red)?", 3, 4, "", "3/4.", obj="O2"),
            num("m7u13s2m03", "P(A) = 0.35. P(not A)?", 0.65, "", "0.65.", obj="O2"),
            fr("m7u13s2m04", "Cards 1–10. P(odd)?", 1, 2, "", "1/2.", obj="O2"),
            fr("m7u13s2m05", "Dice: P(less than 3)?", 1, 3, "", "1/3.", obj="O2"),
            num("m7u13s2m06", "P(X) = 0.1, P(Y) = 0.6, only X, Y, Z. P(Z)?", 0.3, "", "0.3.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 13.3 Experimental probabilities
# =====================================================================================================
NOTES[(13, "13.3")] = L(
    H("Is the dice fair?",
      "Zane rolls a dice **60 times** and gets a six **18 times**.",
      "How many sixes would you expect from a fair dice? Do you think this dice is fair? Try it before you read on."),
    R("Fraction of an amount",
      "1/6 of 60 = 10.",
      qq=num("m7u13s3t01", "Find 1/4 of 200.", 50, "", "50.")),
    I("Experimental probability",
      "When we can't work out a probability from equally likely outcomes, we do an **experiment** and record the results. Each go is a **trial**.",
      table=[["Experimental probability =", "number of times the event happened ÷ number of trials"]],
      then=["Zane: P(six) ≈ 18/60 = **0.3**. The theoretical probability for a fair dice is 1/6 ≈ 0.17."]),
    I("Expected results and fairness",
      "The **expected** number = probability × number of trials. For a fair dice in 60 rolls: 1/6 × 60 = **10** sixes.",
      "Results vary by chance, so 12 or 8 sixes wouldn't be surprising – but 18 is a lot more. It suggests the dice may be **biased**.",
      "**More trials give a more reliable estimate.** After 600 rolls, a fair dice usually gives close to 100 sixes."),
    Y("Experimental probability",
      num("m7u13s3t02", "A drawing pin is dropped 50 times and lands point up 32 times. Estimate P(point up) as a decimal.", 0.64, "32 ÷ 50.", "0.64.", errs=[(32, "Divide by the number of trials.")])),
    M("How do I estimate a probability from an experiment?",
      "Do many trials and record the results in a frequency table.",
      "Experimental probability = frequency ÷ number of trials.",
      "Compare with the theoretical probability (if known), using expected = probability × trials.",
      "Big differences over many trials suggest bias; more trials = more reliable."),
    W("Coin results",
      "A coin is tossed 80 times: 47 heads. Find the experimental probability of heads and the expected number for a fair coin.",
      [("47/80 = 0.5875", ""), ("expected: 0.5 × 80 = 40", ""), ("47 is more than 40, but only 80 trials", "need more trials to decide")],
      "0.5875; expected 40"),
    W("Using an estimate",
      "A factory finds that 3 in every 200 light bulbs are faulty. How many faulty bulbs would you expect in 5000?",
      [("P(faulty) ≈ 3/200 = 0.015", ""), ("0.015 × 5000 = 75", "")],
      "75"),
    W("Combining groups",
      "Two groups test a spinner for red: group A 18 reds in 50 spins; group B 41 in 100. Which estimate is better? Combine them.",
      [("A: 0.36, B: 0.41", ""), ("B has more trials – more reliable", ""), ("combined: 59/150 ≈ 0.39", "best of all")],
      "about 0.39"),
    W("Expected frequency",
      "P(a person is left-handed) ≈ 0.1. How many left-handed students would you expect in a school of 850?",
      [("0.1 × 850 = 85", "")],
      "85"),
    Y("Expected number",
      num("m7u13s3t03", "A fair spinner has 5 equal sections, one red. How many reds would you expect in 300 spins?", 60, "1/5 × 300.", "60.")),
    ER("Expecting exact results",
       "A fair coin is tossed 10 times and lands heads 7 times.",
       ["Expected heads = 5", "7 ≠ 5 so the coin must be biased"],
       1,
       "Results vary by chance, especially with only 10 tosses. You need many more trials before deciding a coin is biased.",
       [("7 is possible for a fair coin – do more trials (e.g. 200) before deciding", "")],
       "Find the first wrong line.", id="m7u13s3t04"),
    X("Too few trials",
      "A small experiment can easily give misleading results. Use as many trials as you can."),
    T("Real life",
      "Insurance companies use experimental probabilities from past data, e.g. how often cars of a certain type are in accidents."),
    K("What to remember",
      "Experimental probability = frequency ÷ number of trials.",
      "Expected number = probability × number of trials.",
      "More trials give a more reliable estimate.",
      "Results far from expected over many trials suggest bias."),
    stops=[
        (0, num("m7u13s3k01", "Before you read on: expected sixes in 60 rolls of a fair dice?", 10, "1/6 of 60.", "10.")),
        (4, num("m7u13s3k02", "Green came up 12 times in 40 spins. Experimental P(green) as a decimal?", 0.3, "", "0.3.")),
        (9, num("m7u13s3k03", "P(red) = 0.2. Expected reds in 150 trials?", 30, "", "30.")),
        (14, mcq("m7u13s3k04", "Quick check: which estimate is more reliable?", [("from 500 trials", True, ""), ("from 20 trials", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u13s3r01", "A spinner landed on blue 18 times in 60 spins. Experimental P(blue)?", 0.3, "", "0.3.", obj="O3"),
            num("m7u13s3r02", "Expected heads in 300 tosses of a fair coin?", 150, "", "150.", obj="O3"),
            num("m7u13s3r03", "Expected 4s in 120 rolls of a fair dice?", 20, "", "20.", obj="O3"),
            num("m7u13s3r04", "A cup lands upright 45 times in 100 drops. Estimate P(upright).", 0.45, "", "0.45.", obj="O3"),
            mcq("m7u13s3r05", "More trials make the estimate …", [("more reliable", True, ""), ("less reliable", False, "")], "", "", obj="O3"),
            num("m7u13s3r06", "P(faulty) ≈ 0.02. Expected faulty in 600?", 12, "", "12.", obj="O3"),
            num("m7u13s3r07", "Red 14 times in 70 picks. Experimental P(red) as a decimal?", 0.2, "", "0.2.", obj="O3"),
            mcq("m7u13s3r08", "A fair dice gave 9 threes in 60 rolls. This is …", [("close to the expected 10 – no reason to think it is biased", True, ""), ("proof it is biased", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m7u13s3p01", "A biased coin: 130 heads in 200 tosses. Estimate how many heads in 1000 tosses.", 650, "0.65 × 1000.", "650.", obj="O3"),
            mcq("m7u13s3p02", "A dice gave 52 sixes in 120 rolls. What does this suggest?", [("The dice is probably biased towards six", True, "Expected about 20."), ("The dice is fair", False, "")], "", "", obj="O3"),
            num("m7u13s3p03", "Results of two groups: 23/50 and 51/100. Combined estimate as a decimal (2 d.p.)?", 0.49, "74/150.", "0.49.", tol=0.005, obj="O3"),
            num("m7u13s3p04", "P(a seed grows) ≈ 0.85. How many of 240 seeds would you expect to grow?", 204, "", "204.", obj="O3"),
            explain("m7u13s3p05", "Why might a fair coin give 6 heads in 10 tosses?", [("chance / random variation", ["chance|random|vary|luck"]), ("few trials", ["few|small|only 10|more trials"])], 2, "Results vary by chance; with only 10 tosses, 6 heads is quite likely even for a fair coin.", "", obj="O3"),
            num("m7u13s3p06", "A survey: 18 of 75 people prefer tea. Estimate the number who prefer tea in a town of 5000.", 1200, "18/75 = 0.24.", "1200.", obj="O3"),
            mcq("m7u13s3p07", "Which is the best way to test if a spinner is fair?", [("Spin it many times and compare with expected results", True, ""), ("Spin it once", False, ""), ("Look at it", False, "")], "", "", obj="O3"),
            num("m7u13s3p08", "Red 0.3, blue 0.5 (experimental), rest green. In 400 spins, expected greens?", 80, "P(green) = 0.2.", "80.", obj="O3"),
        ],
        "adv": [
            num("m7u13s3a01", "* Advanced. After 250 rolls, a dice gave 'six' 0.24 of the time. How many sixes was that?", 60, "", "60.", diff="H", obj="O3"),
            explain("m7u13s3a02", "* Advanced. Explain why the theoretical probability can't be used to find P(a drawing pin lands point up).", [("outcomes not equally likely", ["equally likely|not equal|shape|uneven"]), ("need experiment", ["experiment|trial|test"])], 2, "The two outcomes are not equally likely (the pin's shape matters), so we must estimate with an experiment.", "", diff="H", obj="O3"),
            num("m7u13s3a03", "* Advanced. A spinner is spun 200 times; red appears 48 times. If the spinner has 5 equal sections, how many do you think are red?", 1, "48/200 = 0.24 ≈ 1/5.", "1.", diff="VH", obj="O3"),
        ],
        "more": [
            num("m7u13s3m01", "Heads 27 times in 50 tosses. P(heads) estimate?", 0.54, "", "0.54.", obj="O3"),
            num("m7u13s3m02", "Expected 1s in 300 rolls of a fair dice?", 50, "", "50.", obj="O3"),
            num("m7u13s3m03", "P(late) ≈ 0.05. Expected lates in 200 days?", 10, "", "10.", obj="O3"),
            mcq("m7u13s3m04", "Which estimate is better: 10 trials or 1000?", [("1000", True, ""), ("10", False, "")], "", "", obj="O3"),
            num("m7u13s3m05", "Blue 33 of 110 spins. P(blue)?", 0.3, "", "0.3.", obj="O3"),
            num("m7u13s3m06", "Expected tails in 64 tosses of a fair coin?", 32, "", "32.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): dice, bags of counters, spinners, cards and letter tiles for the outcomes;
# the probability scale; bars that add to 1 for 'the only outcomes'; double number lines for expected numbers.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
SCALE = {"kind": "numline", "min": 0, "max": 10, "bare": True, "ticks": [[0, "0"], [5, "0.5"], [10, "1"]]}
DICE = lambda hl=None: dict({"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}, **({"hl": hl} if hl else {}))
BAG = lambda **c: {"kind": "bag", "counts": c}
SPIN = lambda labels: {"kind": "spinner", "labels": [str(x) for x in labels]}
TILES = lambda items: {"kind": "bars", "rows": [{"segs": [{"t": str(t), "w": 1, "c": 0} for t in items[i:i + 10]]} for i in range(0, len(items), 10)]}
ONE = lambda parts: {"kind": "bars", "rows": [{"segs": [{"t": t, "w": w, "c": i} for i, (t, w) in enumerate(parts)], "total": "1 (all the outcomes)"}]}
DNL = lambda a, b, pa, names: {"kind": "dnl", "max": max(a, b) * 1.15, "top": [[0, "0"], [a, str(a)], [b, str(b)]], "bot": [[0, "0"], [a, str(pa)], [b, "?"]], "names": list(names)}


def _pic(q):
    p = q["prompt"]
    if _re.search(r"\b(?:fair )?dice\b", p) and not _re.search(r"rolls|in \d+ rolls|Expected", p): return DICE()
    m = _re.search(r"(?:Cards|cards numbered) 1–(\d+)|number 1–(\d+) is chosen", p)
    if m: n = int(m[1] or m[2]); return TILES(list(range(1, n + 1))) if n <= 30 else None
    m = _re.search(r"spinner has (\d+) equal sections numbered 1–\d+", p)
    if m: return SPIN(range(1, int(m[1]) + 1))
    m = _re.search(r"Expected (\w+) in (\d+) (?:tosses|rolls)", p)
    if m: return DICE() if "rolls" in p else {"kind": "row", "items": [{"kind": "circle", "r": "H"}, {"kind": "circle", "r": "T"}], "caps": ["heads", "tails"]}
    m = _re.search(r"(\d+) (?:times )?in (\d+) (?:spins|drops|picks|tosses)|(\d+) of (\d+) spins|(\d+) times in (\d+) (?:tosses|picks)", p)
    if m: a, b = [int(x) for x in m.groups() if x][:2]; return {"kind": "bars", "rows": [{"segs": [{"t": str(a), "w": a, "c": 1}, {"t": str(b - a), "w": b - a, "c": 0}], "total": f"{b} trials"}]}
    m = _re.search(r"P\(\w+\) ≈ ([\d.]+)\. (?:Expected|How many) .*?(\d+)", p)
    if m: return {"kind": "dnl", "max": 1.15, "top": [[0, "0"], [float(m[1]), m[1]], [1, "1"]], "bot": [[0, "0"], [float(m[1]), "?"], [1, m[2]]], "names": ["probability", "number"]}
    return None


add_figs(NOTES, {
    "m7u13s1r04": SCALE, "m7u13s1r05": SCALE, "m7u13s1r07": SCALE, "m7u13s1r08": SCALE, "m7u13s1p01": SCALE, "m7u13s1p04": SCALE, "m7u13s1p07": SCALE, "m7u13s1a03": SCALE,
    "m7u13s1m02": SCALE, "m7u13s1m04": SCALE, "m7u13s1p03": SCALE,
    "m7u13s1r01": DICE(), "m7u13s1r02": {"kind": "row", "items": [{"kind": "circle", "r": "H"}, {"kind": "circle", "r": "T"}], "caps": ["heads", "tails"]},
    "m7u13s2r02": BAG(red=2, blue=7), "m7u13s2p01": BAG(red=4, blue=5, white=3), "m7u13s2m02": BAG(red=3, blue=1),
    "m7u13s2r07": TILES(list("MATHS")), "m7u13s2p02": TILES(list("MISSISSIPPI")),
    "m7u13s2p06": TILES(["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]),
    "m7u13s2r03": ONE([("rain 0.6", 0.6), ("no rain ?", 0.4)]), "m7u13s2m03": ONE([("A 0.35", 0.35), ("not A ?", 0.65)]),
    "m7u13s2r06": ONE([("A 0.2", 0.2), ("B 0.5", 0.5), ("C ?", 0.3)]), "m7u13s2m06": ONE([("X 0.1", 0.1), ("Y 0.6", 0.6), ("Z ?", 0.3)]),
    "m7u13s2p03": ONE([("red 0.25", 0.25), ("blue 0.45", 0.45), ("green ?", 0.3)]), "m7u13s2p05": SPIN(["red", "blue"]),
    "m7u13s2p07": ONE([("0.3", 0.3), ("0.8", 0.8)]), "m7u13s2a02": ONE([("A: 2x", 0.2), ("B: 3x", 0.3), ("C: 0.5", 0.5)]),
    "m7u13s2a01": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 1}] * 3 + [{"t": "", "w": 1, "c": 0}] * 5, "label": "3 out of every 8 are red"}, {"segs": [{"t": "15 blue", "w": 5, "c": 0}]}]},
    "m7u13s2a03": {"kind": "row", "items": [{"kind": "circle", "r": "H or T"}, {"kind": "circle", "r": "H or T"}], "caps": ["coin 1", "coin 2"]},
    "m7u13s3p01": DNL(200, 1000, "130 heads", ("tosses", "heads")), "m7u13s3p06": DNL(75, 5000, "18 tea", ("people", "prefer tea")),
    "m7u13s3p08": ONE([("red 0.3", 0.3), ("blue 0.5", 0.5), ("green ?", 0.2)]), "m7u13s3a03": SPIN(["?", "?", "?", "?", "?"]),
    "m7u13s3p02": DICE([6]), "m7u13s3r08": DICE([3]), "m7u13s3p05": {"kind": "row", "items": [{"kind": "circle", "r": "H"}, {"kind": "circle", "r": "T"}]},
    "m7u13s3p03": {"kind": "bars", "rows": [{"segs": [{"t": "23", "w": 23, "c": 1}, {"t": "27", "w": 27, "c": 0}], "total": "group 1: 50"}, {"segs": [{"t": "51", "w": 51, "c": 1}, {"t": "49", "w": 49, "c": 0}], "total": "group 2: 100"}]},
    "m7u13s3a01": {"kind": "dnl", "max": 1.15, "top": [[0, "0"], [0.24, "0.24"], [1, "1"]], "bot": [[0, "0"], [0.24, "?"], [1, "250 rolls"]], "names": ["proportion", "number"]},
})
auto_figs(NOTES, _pic)


def _fr(t):
    a, _, b = t.partition("/"); return float(a) / float(b) if b else float(a)


def test_pic(q):
    r = _pic(q)
    if r is not None: return r
    p = q["prompt"]
    m = _re.search(r"bag contains (\d+) (\w+) balls and (\d+) (\w+) balls", p)
    if m: return BAG(**{m[2]: int(m[1]), m[4]: int(m[3])}) if m[2] != m[4] else None
    m = _re.search(r"spinner has (\d+) equal sections\. P\(red\) = (\d+)/\d+, P\(blue\) = (\d+)/\d+ and P\(green\) = (\d+)/\d+", p)
    if m: return SPIN(["red"] * int(m[2]) + ["blue"] * int(m[3]) + ["green"] * int(m[4]))
    m = _re.search(r"spinner has (\d+) equal sections coloured red, blue or green\. P\(red\) = (\d+)/\d+ and P\(blue\) = (\d+)/\d+", p)
    if m: n, a, b = map(int, m.groups()); return SPIN(["red"] * a + ["blue"] * b + ["?"] * (n - a - b))
    m = _re.search(r"These (\d+) cards are shuffled and one is taken at random: ([A-Z, ]+)\.", p)
    if m: return TILES([c.strip() for c in m[2].split(",")])
    m = _re.search(r"rolls a dice (\d+) times; Kofi rolls it (\d+) times", p)
    if m: return DICE()
    m = _re.search(r"dropped (\d+) times and lands point up (\d+) times", p)
    if m: a, b = int(m[2]), int(m[1]); return {"kind": "bars", "rows": [{"segs": [{"t": f"point up {a}", "w": a, "c": 1}, {"t": str(b - a), "w": b - a, "c": 0}], "total": f"{b} drops"}]}
    m = _re.search(r"There are (\d+) raffle tickets\. \w+ buys (\d+)", p)
    if m: return {"kind": "bars", "rows": [{"segs": [{"t": f"Ravi {m[2]}", "w": int(m[2]), "c": 1}, {"t": "other tickets", "w": int(m[1]) - int(m[2]), "c": 0}], "total": f"{m[1]} tickets"}]}
    m = _re.search(r"survey of (\d+) students, (\d+) said they own a bicycle", p)
    if m: a, b = int(m[2]), int(m[1]); return {"kind": "bars", "rows": [{"segs": [{"t": f"own {a}", "w": a, "c": 1}, {"t": "do not ?", "w": b - a, "c": 0}], "total": f"{b} students"}]}
    m = _re.search(r"probability that a seed grows is (\d+/\d+)\. About how many of (\d+)", p)
    if m: v = _fr(m[1]); return {"kind": "dnl", "max": 1.15, "top": [[0, "0"], [v, m[1]], [1, "1"]], "bot": [[0, "0"], [v, "?"], [1, m[2]]], "names": ["probability", "seeds"]}
    m = _re.search(r"bag has (\d+) counters\. You want P\(red\) = (\d+/\d+)", p)
    if m: return {"kind": "bag", "counts": {"white": int(m[1])}}
    m = _re.search(r"probability (?:it will rain|that a bus is late) is (\d*\.?\d+)", p)
    if m: v = float(m[1]); return ONE([(m[1], v), ("not: ?", 1 - v)])
    m = _re.search(r"P\(red\) = (\d+/\d+), P\(blue\) = (\d+/\d+), P\(green\) = (\d+/\d+)\. Find P\(yellow\)", p)
    if m: a, b, c = (_fr(x) for x in m.groups()); return ONE([("red " + m[1], a), ("blue " + m[2], b), ("green " + m[3], c), ("yellow ?", 1 - a - b - c)])
    m = _re.search(r"day of the week is chosen", p)
    if m: return TILES(["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"])
    m = _re.search(r"heads in (\d+) tosses", p)
    if m: return {"kind": "row", "items": [{"kind": "circle", "r": "H"}, {"kind": "circle", "r": "T"}], "caps": ["heads", "tails"]}
    m = _re.search(r"In (\d+) trials a spinner landed on blue (\d+) times\. Estimate how many times it lands on blue in (\d+)", p)
    if m: return DNL(int(m[1]), int(m[3]), m[2] + " blue", ("trials", "blue"))
    if _re.search(r"'unlikely' and 'impossible'", p): return SCALE
    m = _re.search(r"family has three children", p)
    if m: return TILES(["BBB", "BBG", "BGB", "GBB", "BGG", "GBG", "GGB", "GGG"])
    return None
