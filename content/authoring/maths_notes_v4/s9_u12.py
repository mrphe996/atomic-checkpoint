# -*- coding: utf-8 -*-
"""Stage 9 · Unit 12 Probability – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex
from maths_notes_v4.s9_common import fr

NOTES = {}
TREE = lambda a, b=None, outcomes=True: dict({"kind": "tree", "a": a, "outcomes": outcomes}, **({"b": b} if b else {}))

# =====================================================================================================
# 12.1 Mutually exclusive events
# =====================================================================================================
NOTES[(12, "12.1")] = L(
    H("Raffle tickets",
      "A raffle has tickets numbered **1 to 30**. One ticket is drawn. You win a prize if the number is a **multiple of 7** or a **multiple of 11**.",
      "Can a number be both? How would you find the chance of winning? Try it before you read on."),
    R("Probability",
      "P(event) = favourable outcomes ÷ total outcomes.",
      qq=fr("m9u12s1t01", "Tickets 1–30: P(multiple of 7)?", 2, 15, "7, 14, 21, 28.", "4/30 = 2/15.")),
    I("Mutually exclusive events",
      "Events are **mutually exclusive** if they **cannot happen at the same time**.",
      "Multiples of 7 (7, 14, 21, 28) and multiples of 11 (11, 22) in 1–30: no number is in both, so they are mutually exclusive.",
      "For mutually exclusive events, **P(A or B) = P(A) + P(B)**: 4/30 + 2/30 = **6/30 = 1/5**."),
    I("Not mutually exclusive, and totals",
      "Multiples of 3 and even numbers are **not** mutually exclusive (6, 12, … are both). Adding would count those twice.",
      "If a set of mutually exclusive events covers all outcomes, their probabilities **add to 1**.",
      table=[["Colour", "Red", "Blue", "Green", "Yellow"], ["Probability", "0.3", "0.25", "0.15", "?"]],
      then=["P(yellow) = 1 − (0.3 + 0.25 + 0.15) = **0.3**."]),
    Y("Add",
      num("m9u12s1t02", "P(red) = 0.3, P(blue) = 0.25 (mutually exclusive). P(red or blue)?", 0.55, "", "0.55.")),
    M("How do I combine mutually exclusive events?",
      "Check: can both happen at once? If not, they are mutually exclusive.",
      "P(A or B) = P(A) + P(B).",
      "All mutually exclusive outcomes together add to 1.",
      "If events overlap, count the outcomes directly instead of adding."),
    W("Dice",
      "P(less than 3 or a 6) on a dice.",
      [("{1, 2} and {6} don't overlap", ""), ("2/6 + 1/6 = 3/6 = 1/2", "")],
      "1/2"),
    W("Missing probability",
      "A spinner: P(A) = 0.42, P(B) = 0.18, P(C) = x, P(D) = 2x.",
      [("3x = 1 − 0.6 = 0.4", ""), ("x ≈ 0.133", "")],
      "x = 2/15"),
    W("Overlap",
      "1–20: P(even or multiple of 5)?",
      [("even: 10; multiples of 5: 4; both (10, 20): 2", ""), ("10 + 4 − 2 = 12 → 12/20", "")],
      "3/5"),
    W("Expected number",
      "P(win) = 0.15. Expected wins in 200 games?",
      [("0.15 × 200 = 30", "")],
      "30"),
    Y("Total",
      num("m9u12s1t03", "P(A) = 0.5, P(B) = 0.35, only A, B, C possible. P(C)?", 0.15, "", "0.15.")),
    ER("Added overlapping events",
       "Dice: P(even or greater than 3).",
       ["3/6 + 3/6 = 1"],
       0,
       "4 and 6 are in both, so the events overlap. Outcomes {2, 4, 5, 6}: 4/6 = 2/3.",
       [("count outcomes: 2, 4, 5, 6", ""), ("4/6 = 2/3", "")],
       "Find the first wrong line.", id="m9u12s1t04"),
    X("Adding events that overlap",
      "Only add probabilities of mutually exclusive events."),
    T("Real life",
      "Insurers and game designers add probabilities of separate outcomes to price risk."),
    K("What to remember",
      "Mutually exclusive: can't both happen.",
      "P(A or B) = P(A) + P(B) for mutually exclusive events.",
      "All exhaustive mutually exclusive outcomes total 1.",
      "Overlapping events: count, don't just add."),
    stops=[
        (0, mcq("m9u12s1k01", "Before you go on: can a number 1–30 be a multiple of 7 and 11?", [("No", True, "77 is too big."), ("Yes", False, "")], "", "")),
        (4, fr("m9u12s1k02", "Raffle tickets are numbered 1 to 30. One ticket is drawn. You win if the number is a multiple of 7 or a multiple of 11. What is the probability of winning?", 1, 5, "List the winning numbers.", "7, 14, 21, 28, 11 and 22: 6 of 30, which is 1/5.", errs=[(4 / 30, "Those are only the multiples of 7.")])),
        (9, num("m9u12s1k03", "The table shows the probabilities for a spinner with four colours. What is the probability of yellow? Give your answer as a decimal.", 0.3, "What do the four probabilities add up to?", "1 − (0.3 + 0.25 + 0.15) = 0.3.", errs=[(0.7, "That is red, blue and green together. What must you add to 0.7 to make 1?"), (30, "That is the percentage. Write it as a decimal.")], data={'head': ['Colour', 'Probability'], 'rows': [['Red', '0.3'], ['Blue', '0.25'], ['Green', '0.15'], ['Yellow', '?']]})),
        (14, mcq("m9u12s1k04", "Quick check: 'even' and 'odd' on a dice are …", [("mutually exclusive", True, ""), ("not mutually exclusive", False, "")], "", "")),
    ],
    practice={
        "req": [
            fr("m9u12s1r01", "Dice: P(1 or 2)?", 1, 3, "", "", obj="O1"),
            num("m9u12s1r02", "P(A) = 0.2, P(B) = 0.45, mutually exclusive. P(A or B)?", 0.65, "", "", obj="O1"),
            num("m9u12s1r03", "Four outcomes: 0.1, 0.2, 0.3, x. x?", 0.4, "", "", obj="O1"),
            mcq("m9u12s1r04", "Mutually exclusive?", [("'rolling a 2' and 'rolling a 5'", True, ""), ("'even' and 'less than 4'", False, "")], "", "", obj="O1"),
            fr("m9u12s1r05", "Cards 1–10: P(less than 3 or greater than 8)?", 2, 5, "", "", obj="O1"),
            num("m9u12s1r06", "P(win) = 0.08. Expected wins in 500?", 40, "", "", obj="O1"),
            num("m9u12s1r07", "Spinner: P(red) = 3x, P(blue) = 2x, nothing else. x?", 0.2, "", "", obj="O1"),
            fr("m9u12s1r08", "Letters of 'BANANA': P(B or N)?", 1, 2, "", "", obj="O1"),
        ],
        "prac": [
            fr("m9u12s1p01", "1–20: P(multiple of 3 or multiple of 7)?", 2, 5, "6 + 2 = 8, no overlap.", "", obj="O1"),
            fr("m9u12s1p02", "1–20: P(multiple of 2 or multiple of 3)?", 13, 20, "10 + 6 − 3.", "", obj="O1"),
            num("m9u12s1p03", "P(A) = 0.35, P(B) = 0.4, P(C) = 0.1, P(D) = ? (all mutually exclusive, exhaustive)", 0.15, "", "", obj="O1"),
            explain("m9u12s1p04", "Explain why 'a multiple of 4' and 'a multiple of 6' (cards 1–30) are not mutually exclusive.", [("12 or 24 in both", ["12|24"])], 1, "Some numbers, like 12 and 24, are multiples of both 4 and 6.", "", obj="O1"),
            num("m9u12s1p05", "P(A) = 2x, P(B) = x + 0.1, P(C) = 0.3. x?", 0.2, "3x + 0.4 = 1.", "", obj="O1"),
            num("m9u12s1p06", "A bag: P(red) = 0.25. 9 red counters. Total counters?", 36, "", "", obj="O1"),
            fr("m9u12s1p07", "Two coins: P(both the same)?", 1, 2, "HH or TT.", "", obj="O1"),
            mcq("m9u12s1p08", "P(A) + P(not A) =", [("1", True, ""), ("0.5", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            fr("m9u12s1a01", "* Advanced. 1–50: P(multiple of 6 or multiple of 9)?", 11, 50, "8 + 5 − 2.", "", diff="VH", obj="O1"),
            num("m9u12s1a02", "* Advanced. P(red) = 0.3, P(blue) = 0.5, the rest green. 40 green counters. Total?", 200, "", "", diff="H", obj="O1"),
            explain("m9u12s1a03", "* Advanced. Why can't P(A) = 0.6 and P(B) = 0.5 if A and B are mutually exclusive?", [("sum 1.1 > 1", ["1\\.1|more than 1|greater than 1|exceed"])], 1, "Their sum would be 1.1, but probabilities of mutually exclusive events can't add to more than 1.", "", diff="H", obj="O1"),
        ],
        "more": [
            fr("m9u12s1m01", "Dice: P(5 or 6)?", 1, 3, "", "", obj="O1"),
            num("m9u12s1m02", "P(A) = 0.1, P(B) = 0.3. P(A or B) if mutually exclusive?", 0.4, "", "", obj="O1"),
            num("m9u12s1m03", "Two outcomes: 0.65 and x. x?", 0.35, "", "", obj="O1"),
            mcq("m9u12s1m04", "'Head' and 'tail' on one coin are …", [("mutually exclusive", True, ""), ("not mutually exclusive", False, "")], "", "", obj="O1"),
            num("m9u12s1m05", "P = 0.2. Expected in 50 trials?", 10, "", "", obj="O1"),
            fr("m9u12s1m06", "Cards 1–8: P(1, 2 or 3)?", 3, 8, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 12.2 Independent events
# =====================================================================================================
NOTES[(12, "12.2")] = L(
    H("Lucky streak?",
      "A coin lands heads **five times in a row**. A friend says: 'Tails is due next – it's more likely now!'",
      "Is the friend right? Think about it before you read on."),
    R("Probability of one event",
      "P(head) = 1/2 for a fair coin.",
      qq=fr("m9u12s2t01", "Dice: P(a 4)?", 1, 6, "", "1/6.")),
    I("Independent events",
      "Two events are **independent** if one happening does **not change** the probability of the other.",
      "A coin has no memory: P(tail) on the 6th throw is still **1/2**. Coin and dice, two spins of a spinner, or picking **with replacement** are independent.",
      "The friend is wrong – this is called the gambler's fallacy."),
    I("Dependent events",
      "Events are **dependent** if one affects the other. Example: 10 balls numbered 1–10; take one out and **don't replace** it.",
      table=[["First ball", "P(second is even)"], ["even (4 even left of 9)", "4/9"], ["odd (5 even left of 9)", "5/9"]],
      then=["Because the probabilities differ, the events are **not independent**. With replacement, it would be 5/10 both times."]),
    Y("Independent?",
      mcq("m9u12s2t02", "Two dice are rolled. 'First is a 6' and 'second is a 6' are …", [("independent", True, ""), ("dependent", False, "")], "", "")),
    M("How do I decide if events are independent?",
      "Ask: does the first result change what can happen next?",
      "Replacement, separate objects, or repeated fair trials → independent.",
      "Without replacement or linked situations → usually dependent.",
      "Check by comparing probabilities in each case."),
    W("With replacement",
      "A bag has 3 red, 7 blue. A counter is taken, put back, then another is taken. Is P(2nd red) affected?",
      [("bag is the same each time", ""), ("P(red) = 3/10 both times", "")],
      "independent"),
    W("Without replacement",
      "Same bag, first counter red, not replaced. P(2nd red)?",
      [("2 red of 9 left", "")],
      "2/9 – dependent"),
    W("Real-life",
      "'It rains today' and 'it rains tomorrow'.",
      [("weather patterns last several days", "")],
      "probably dependent"),
    W("Fair dice",
      "A dice gave three 2s in a row. P(2 next)?",
      [("independent throws", "")],
      "1/6"),
    Y("Without replacement",
      fr("m9u12s2t03", "5 green and 5 yellow sweets. A green one is eaten. P(next is green)?", 4, 9, "", "4/9.")),
    ER("Gambler's fallacy",
       "A roulette wheel has landed on red 6 times.",
       ["black is now more likely"],
       0,
       "Spins are independent; the probability of black hasn't changed.",
       [("P(black) is the same as always", "")],
       "Find the first wrong line.", id="m9u12s2t04"),
    X("Thinking chance has a memory",
      "Independent trials don't remember earlier results."),
    T("Real life",
      "Casinos profit from the gambler's fallacy; quality checks rely on knowing whether faults are independent."),
    K("What to remember",
      "Independent: one doesn't affect the other.",
      "With replacement → independent.",
      "Without replacement → dependent.",
      "Coins and dice have no memory."),
    stops=[
        (0, mcq("m9u12s2k01", "Before you go on: is tails more likely now?", [("No – still 1/2", True, ""), ("Yes", False, "")], "", "")),
        (4, mcq("m9u12s2k02", "Picking with replacement makes events …", [("independent", True, ""), ("dependent", False, "")], "", "")),
        (9, fr("m9u12s2k03", "A bag has 10 balls, numbered 1 to 10. The first ball is even, and it is not put back. What is the probability that the second ball is even?", 4, 9, "How many balls are left? How many of them are even?", "4 even balls are left out of 9: 4/9.", errs=[(0.4, "Only 9 balls are left."), (5 / 9, "One of the 5 even balls has gone."), (0.5, "The first ball is not put back. Count again.")])),
        (14, mcq("m9u12s2k04", "Quick check: 'roll a 6' and 'toss a head' are …", [("independent", True, ""), ("dependent", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u12s2r01", "Independent?", [("spinning a spinner twice", True, ""), ("drawing two cards without replacement", False, "")], "", "", obj="O2"),
            fr("m9u12s2r02", "Coin landed heads 4 times. P(head next)?", 1, 2, "", "", obj="O2"),
            fr("m9u12s2r03", "4 red, 6 blue. Red taken, not replaced. P(next red)?", 1, 3, "3/9.", "", obj="O2"),
            fr("m9u12s2r04", "4 red, 6 blue. Red taken and replaced. P(next red)?", 2, 5, "", "", obj="O2"),
            mcq("m9u12s2r05", "'Train is late' and 'heavy snow today' are probably …", [("dependent", True, "Snow makes delays more likely."), ("independent", False, "")], "", "", obj="O2"),
            num("m9u12s2r06", "Cards 1–10, a 7 taken (not replaced). P(next is 7)?", 0, "Only one 7 existed.", "0.", obj="O2"),
            mcq("m9u12s2r07", "Dependent?", [("taking two sweets from a bag and eating the first", True, ""), ("rolling two dice", False, "")], "", "", obj="O2"),
            fr("m9u12s2r08", "Dice rolled 10 times, no 6. P(6 next)?", 1, 6, "", "", obj="O2"),
        ],
        "prac": [
            fr("m9u12s2p01", "3 white, 2 black. White taken, not replaced. P(next black)?", 1, 2, "2/4.", "", obj="O2"),
            fr("m9u12s2p02", "3 white, 2 black. Black taken, not replaced. P(next black)?", 1, 4, "", "", obj="O2"),
            explain("m9u12s2p03", "Use the answers to show whether 'first black' and 'second black' are independent (no replacement).", [("1/2 vs 1/4 / differ", ["differ|different|not the same|1/2|1/4|changes"]), ("dependent", ["dependent|not independent"])], 2, "P(second black) is 1/4 after black but 1/2 after white – it changes, so they are dependent.", "", obj="O2"),
            mcq("m9u12s2p04", "How can you make two draws from a bag independent?", [("replace the first item", True, ""), ("draw faster", False, "")], "", "", obj="O2"),
            fr("m9u12s2p05", "A class: 12 boys, 18 girls. A girl is chosen as captain; then a vice-captain from the rest. P(vice-captain is a girl)?", 17, 29, "", "", obj="O2"),
            mcq("m9u12s2p06", "A 'gambler's fallacy' is believing …", [("past independent results change future chances", True, ""), ("dice are fair", False, "")], "", "", obj="O2"),
            fr("m9u12s2p07", "Letters of MATHS on cards. M taken, not replaced. P(next is a vowel)?", 1, 4, "", "", obj="O2"),
            mcq("m9u12s2p08", "A fair spinner landed on 3 twice. P(3) next is …", [("unchanged", True, ""), ("lower", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            explain("m9u12s2a01", "* Advanced. Are 'student is in Year 9' and 'student is over 14' independent? Explain.", [("no / dependent", ["\\bno\\b|not|dependent"]), ("age linked to year", ["age|older|linked|year 9"])], 2, "No – being in Year 9 makes being over 14 much more likely, so they are dependent.", "", diff="H", obj="O2"),
            fr("m9u12s2a02", "* Advanced. 20 bulbs, 3 faulty. Two taken without replacement; first faulty. P(second faulty)?", 2, 19, "", "", diff="H", obj="O2"),
            mcq("m9u12s2a03", "* Advanced. In a large population (1 million), picking 2 people without replacement is …", [("almost independent", True, "Removing one barely changes the probabilities."), ("strongly dependent", False, "")], "", "", diff="VH", obj="O2"),
        ],
        "more": [
            mcq("m9u12s2m01", "Coin then dice: …", [("independent", True, ""), ("dependent", False, "")], "", "", obj="O2"),
            fr("m9u12s2m02", "Coin: tails 3 times. P(tail)?", 1, 2, "", "", obj="O2"),
            fr("m9u12s2m03", "2 red, 2 blue. Red taken, not replaced. P(red)?", 1, 3, "", "", obj="O2"),
            fr("m9u12s2m04", "2 red, 2 blue. Red taken, replaced. P(red)?", 1, 2, "", "", obj="O2"),
            mcq("m9u12s2m05", "Without replacement usually means …", [("dependent", True, ""), ("independent", False, "")], "", "", obj="O2"),
            fr("m9u12s2m06", "Dice after five 1s: P(1)?", 1, 6, "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 12.3 Combined events
# =====================================================================================================
NOTES[(12, "12.3")] = L(
    H("Traffic lights",
      "On the way to school Lin passes two independent sets of traffic lights. The chance each one is **green** when she arrives is **0.4**.",
      "What is the chance both are green? What about exactly one? Try it before you read on."),
    R("Independent events",
      "Independent: one doesn't affect the other.",
      qq=num("m9u12s3t01", "P(not green) when P(green) = 0.4?", 0.6, "", "0.6.")),
    I("Multiplying probabilities",
      "For **independent** events, **P(A and B) = P(A) × P(B)**.",
      "Both lights green: 0.4 × 0.4 = **0.16**. Coin and dice: P(head and more than 2) = ½ × ⅔ = **⅓**."),
    I("Tree diagrams",
      "A **tree diagram** shows every outcome. Multiply **along** branches; **add** the results of different routes.",
      fig=TREE([["G", "0.4"], ["N", "0.6"]]),
      table=[["Outcome", "Probability"], ["GG", "0.4 × 0.4 = 0.16"], ["GN", "0.4 × 0.6 = 0.24"], ["NG", "0.6 × 0.4 = 0.24"], ["NN", "0.6 × 0.6 = 0.36"]],
      then=["Exactly one green: 0.24 + 0.24 = **0.48**. Check: all four add to 1 ✓."]),
    Y("Multiply",
      num("m9u12s3t02", "P(A) = 0.3, P(B) = 0.5, independent. P(A and B)?", 0.15, "", "0.15.")),
    M("How do I find probabilities of combined events?",
      "Draw a tree: first event, then second event branches from each outcome.",
      "Write the probability on every branch (each pair adds to 1).",
      "Multiply along a route for 'and'.",
      "Add the routes you need for 'or'; check all routes total 1."),
    W("At least one",
      "Two lights, P(green) = 0.4. P(at least one green)?",
      [("1 − P(NN)", ""), ("1 − 0.36 = 0.64", "")],
      "0.64"),
    W("Fractions",
      "Spinner P(win) = 1/5, spun twice. P(win both)?",
      [("1/5 × 1/5", "")],
      "1/25"),
    W("Two different events",
      "P(bus late) = 0.2, P(rain) = 0.3, independent. P(neither)?",
      [("0.8 × 0.7", "")],
      "0.56"),
    W("Expected",
      "Over 50 school days, how often are both lights green?",
      [("0.16 × 50 = 8", "")],
      "about 8 days"),
    Y("Exactly one",
      fr("m9u12s3t03", "Two coins: P(exactly one head)?", 1, 2, "HT + TH.", "1/2.")),
    ER("Added instead of multiplied",
       "P(both lights green), each 0.4.",
       ["0.4 + 0.4 = 0.8"],
       0,
       "For 'and' with independent events, MULTIPLY: 0.4 × 0.4 = 0.16.",
       [("0.16", "")],
       "Find the first wrong line.", id="m9u12s3t04"),
    X("Adding for 'and'",
      "'And' → multiply along branches; 'or' → add routes."),
    T("Real life",
      "Engineers multiply failure probabilities of independent parts to judge how reliable a machine is."),
    K("What to remember",
      "Independent 'and' → multiply.",
      "Tree diagrams: multiply along, add between.",
      "Branches from a point add to 1.",
      "At least one = 1 − P(none)."),
    stops=[
        (0, num("m9u12s3k01", "Two sets of traffic lights work independently. The probability that each one is green is 0.4. What is the probability that both are green? Give your answer as a decimal.", 0.16, "“And” with independent events: which operation do you use?", "0.4 × 0.4 = 0.16.", errs=[(0.8, "That is 0.4 + 0.4. Both together are less likely than one."), (16, "That is the percentage. Write it as a decimal.")])),
        (4, num("m9u12s3k02", "Two sets of traffic lights work independently. The probability that each one is green is 0.4. What is the probability that the first is green and the second is not? Give your answer as a decimal.", 0.24, "What is the probability that a light is not green?", "0.4 × 0.6 = 0.24.", errs=[(0.16, "That is both green. The second light is not green."), (1, "That is 0.4 + 0.6. Multiply along the branches."), (24, "That is the percentage. Write it as a decimal.")])),
        (9, num("m9u12s3k03", "Two sets of traffic lights work independently. The probability that each one is green is 0.4. What is the probability that exactly one is green? Give your answer as a decimal.", 0.48, "It can be the first light or the second light.", "0.4 × 0.6 + 0.6 × 0.4 = 0.48.", errs=[(0.24, "That is only one of the two ways."), (48, "That is the percentage. Write it as a decimal.")])),
        (14, num("m9u12s3k04", "Quick check: two sets of traffic lights work independently. The probability that each one is green is 0.4. What is the probability that at least one is green? Give your answer as a decimal.", 0.64, "“At least one” is everything except “none”.", "1 − 0.6 × 0.6 = 0.64.", errs=[(0.48, "That is exactly one. Both green counts, too."), (0.36, "That is the probability of none. Take it away from 1."), (64, "That is the percentage. Write it as a decimal.")])),
    ],
    practice={
        "req": [
            num("m9u12s3r01", "P(A) = 0.5, P(B) = 0.6. P(A and B)?", 0.3, "", "", obj="O3"),
            fr("m9u12s3r02", "Coin and dice: P(tail and 6)?", 1, 12, "", "", obj="O3"),
            fr("m9u12s3r03", "Two dice: P(both even)?", 1, 4, "", "", obj="O3"),
            num("m9u12s3r04", "P(rain) 0.3 each day, independent. P(rain both days)?", 0.09, "", "", obj="O3"),
            num("m9u12s3r05", "Same. P(no rain either day)?", 0.49, "", "", obj="O3"),
            num("m9u12s3r06", "Same. P(rain on exactly one day)?", 0.42, "", "", obj="O3"),
            fr("m9u12s3r07", "Two coins: P(at least one head)?", 3, 4, "", "", obj="O3"),
            num("m9u12s3r08", "Tree: routes 0.12, 0.28, 0.18, x. x?", 0.42, "", "", obj="O3"),
        ],
        "prac": [
            fr("m9u12s3p01", "A bag: 3 red, 2 blue. Draw, replace, draw. P(both red)?", 9, 25, "", "", obj="O3"),
            fr("m9u12s3p02", "Same. P(one of each colour)?", 12, 25, "6/25 + 6/25.", "", obj="O3"),
            num("m9u12s3p03", "P(pass test A) = 0.8, P(pass B) = 0.7. P(pass at least one)?", 0.94, "1 − 0.2 × 0.3.", "", obj="O3"),
            explain("m9u12s3p04", "Explain how to check that a tree diagram is correct.", [("each pair of branches adds to 1", ["branch|pair|each set"]), ("all outcomes add to 1", ["outcomes|routes|total|all"])], 2, "Each set of branches from one point adds to 1, and the probabilities of all final outcomes add to 1.", "", obj="O3"),
            fr("m9u12s3p05", "Dice rolled twice. P(two 6s)?", 1, 36, "", "", obj="O3"),
            fr("m9u12s3p06", "Dice rolled twice. P(no 6s)?", 25, 36, "", "", obj="O3"),
            num("m9u12s3p07", "A machine has 2 independent parts, each 0.95 reliable. P(both work)?", 0.9025, "", "", obj="O3"),
            fr("m9u12s3p08", "Three coins. P(three heads)?", 1, 8, "", "", obj="O3"),
        ],
        "adv": [
            fr("m9u12s3a01", "* Advanced. Dice rolled twice. P(at least one 6)?", 11, 36, "1 − 25/36.", "", diff="H", obj="O3"),
            num("m9u12s3a02", "* Advanced. P(green) = p for each of two lights, P(both green) = 0.09. p?", 0.3, "", "", diff="H", obj="O3"),
            fr("m9u12s3a03", "* Advanced. Without replacement: 3 red, 2 blue. P(both red)?", 3, 10, "3/5 × 2/4.", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m9u12s3m01", "0.5 × 0.5?", 0.25, "", "", obj="O3"),
            fr("m9u12s3m02", "Two coins: P(two tails)?", 1, 4, "", "", obj="O3"),
            num("m9u12s3m03", "P(A) = 0.2, P(B) = 0.5. P(A and B)?", 0.1, "", "", obj="O3"),
            num("m9u12s3m04", "Branches 0.7 and ?", 0.3, "", "", obj="O3"),
            fr("m9u12s3m05", "Dice twice: P(both 1)?", 1, 36, "", "", obj="O3"),
            num("m9u12s3m06", "P(none) = 0.36. P(at least one)?", 0.64, "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 12.4 Chance experiments
# =====================================================================================================
NOTES[(12, "12.4")] = L(
    H("Is the dice fair?",
      "Sami suspects a dice is biased. He rolls it **50 times** and gets **14 sixes**.",
      "Is that enough evidence? What would you expect from a fair dice? Think about it before you read on."),
    R("Relative frequency",
      "Relative frequency = frequency ÷ number of trials.",
      qq=num("m9u12s4t01", "14 sixes in 50 rolls. Relative frequency?", 0.28, "", "0.28.")),
    I("Running relative frequency",
      "Record the relative frequency as the number of trials grows:",
      table=[["Rolls", "10", "20", "50", "100", "500"], ["Sixes", "2", "6", "14", "22", "84"], ["Relative frequency", "0.2", "0.3", "0.28", "0.22", "0.168"]],
      then=["With few trials it jumps about; with many trials it **settles** near 1/6 ≈ 0.167, so the dice looks fair after all."]),
    I("Using experiments",
      "Compare the relative frequency (experimental) with the theoretical probability. Small samples can mislead; large samples give better estimates.",
      "If no theoretical probability exists (a drawing pin, a biased coin), the relative frequency from a large experiment is the best estimate.",
      "Expected frequency = probability × number of trials: a fair dice in 500 rolls → about 83 sixes."),
    Y("Expected",
      num("m9u12s4t02", "Fair coin, 300 tosses. Expected heads?", 150, "", "150.")),
    M("How do I analyse a chance experiment?",
      "Record results in a table as trials increase.",
      "Calculate relative frequencies.",
      "Compare with theoretical probability or expected frequency.",
      "Base conclusions on a large number of trials."),
    W("Biased?",
      "A spinner with 4 equal sections: 1000 spins, 'red' 380 times.",
      [("expected 250", ""), ("0.38 vs 0.25 over many trials", "")],
      "probably biased towards red"),
    W("Estimate",
      "A pin lands 'point up' 62 times in 200 drops. Estimate P(point up).",
      [("62/200 = 0.31", "")],
      "0.31"),
    W("Use the estimate",
      "Expected 'point up' in 1500 drops?",
      [("0.31 × 1500 = 465", "")],
      "about 465"),
    W("Combine",
      "Group A: 9 sixes in 60. Group B: 41 in 240. Best estimate?",
      [("50/300 ≈ 0.167", "")],
      "0.167"),
    Y("Estimate",
      num("m9u12s4t03", "A coin gives 132 heads in 300 tosses. Relative frequency?", 0.44, "", "0.44.")),
    ER("Too few trials",
       "Sami: 14 sixes in 50 rolls.",
       ["0.28 is much more than 0.167", "so the dice is definitely biased"],
       1,
       "50 rolls is too few to be sure; after 500 rolls the relative frequency was 0.168 – close to fair.",
       [("roll many more times before deciding", "")],
       "Find the first wrong line.", id="m9u12s4t04"),
    X("Deciding from a small sample",
      "More trials → more reliable."),
    T("Real life",
      "Medical trials, quality control and weather models all estimate probabilities from large experiments."),
    K("What to remember",
      "Relative frequency = frequency ÷ trials.",
      "It settles near the true probability with many trials.",
      "Expected frequency = P × trials.",
      "Don't judge bias from a few trials."),
    stops=[
        (0, num("m9u12s4k01", "Before you go on: expected sixes in 50 rolls (1 d.p.)?", 8.3, "", "", tol=0.05)),
        (4, num("m9u12s4k02", "Sami rolls a dice 500 times and gets 84 sixes. What is the relative frequency of a six, as a decimal?", 0.168, "Relative frequency = frequency ÷ number of trials.", "84 ÷ 500 = 0.168.", errs=[(16.8, "That is the percentage. Write it as a decimal.")])),
        (9, mcq("m9u12s4k03", "Best estimate of P(pin point up)?", [("relative frequency from many drops", True, ""), ("1/2", False, "")], "", "")),
        (14, num("m9u12s4k04", "Quick check: P = 0.31, 1000 trials. Expected?", 310, "", "")),
    ],
    practice={
        "req": [
            num("m9u12s4r01", "18 out of 60. Relative frequency?", 0.3, "", "", obj="O4"),
            num("m9u12s4r02", "Fair dice, 120 rolls. Expected 3s?", 20, "", "", obj="O4"),
            num("m9u12s4r03", "P = 0.15, 400 trials. Expected?", 60, "", "", obj="O4"),
            mcq("m9u12s4r04", "More reliable?", [("250 heads in 520", True, ""), ("4 heads in 10", False, "")], "", "", obj="O4"),
            num("m9u12s4r05", "Relative frequency 0.45 after 80 trials. Frequency?", 36, "", "", obj="O4"),
            mcq("m9u12s4r06", "As trials increase, relative frequency …", [("settles near the probability", True, ""), ("gets further away", False, "")], "", "", obj="O4"),
            num("m9u12s4r07", "Spinner with 5 equal sections, 400 spins. Expected for one section?", 80, "", "", obj="O4"),
            num("m9u12s4r08", "Combine 12/40 and 18/60. Relative frequency?", 0.3, "", "", obj="O4"),
        ],
        "prac": [
            mcq("m9u12s4p01", "Spinner (4 equal parts): 600 spins, blue 240. Biased?", [("Probably – expected 150", True, ""), ("No", False, "")], "", "", obj="O4"),
            num("m9u12s4p02", "A cap lands 'up' with relative frequency 0.36. Expected 'up' in 750?", 270, "", "", obj="O4"),
            explain("m9u12s4p03", "Why should you combine results from several groups to estimate a probability?", [("more trials", ["more trials|bigger sample|more data|larger"]), ("more reliable", ["reliable|accurate|better"])], 2, "Combining gives more trials, which makes the relative frequency a more reliable estimate.", "", obj="O4"),
            num("m9u12s4p04", "Dice relative frequency of 6 is 0.2 after 150 rolls. Number of sixes?", 30, "", "", obj="O4"),
            mcq("m9u12s4p05", "A theoretical probability exists for …", [("a fair dice", True, ""), ("a drawing pin landing point up", False, "")], "", "", obj="O4"),
            num("m9u12s4p06", "Fair coin, 1000 tosses. Expected tails?", 500, "", "", obj="O4"),
            num("m9u12s4p07", "Results: 7/20, 33/80, 60/200. Combined relative frequency?", 0.333, "100/300.", "", tol=0.001, obj="O4"),
            mcq("m9u12s4p08", "6 heads in 10 tosses shows the coin is …", [("not enough evidence to decide", True, ""), ("biased", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            explain("m9u12s4a01", "* Advanced. Describe an experiment to estimate P(a toast lands butter-side down).", [("many trials", ["many|100|lots|large"]), ("record and calculate relative frequency", ["relative frequency|record|tally|divide"])], 2, "Drop toast (or a model) many times, record how often it lands butter-down, and divide by the number of trials.", "", diff="H", obj="O4"),
            num("m9u12s4a02", "* Advanced. After 200 trials RF = 0.25. After 100 more trials RF = 0.3. Successes in the last 100?", 40, "90 − 50.", "", diff="VH", obj="O4"),
            mcq("m9u12s4a03", "* Advanced. Two students get RF 0.18 and 0.15 for a fair dice six. Which is 'right'?", [("neither – both are estimates of 1/6", True, ""), ("0.18", False, "")], "", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m9u12s4m01", "5 out of 20?", 0.25, "", "", obj="O4"),
            num("m9u12s4m02", "Fair coin, 60 tosses. Expected heads?", 30, "", "", obj="O4"),
            num("m9u12s4m03", "P = 0.1, 90 trials. Expected?", 9, "", "", obj="O4"),
            mcq("m9u12s4m04", "Better estimate from …", [("many trials", True, ""), ("few trials", False, "")], "", "", obj="O4"),
            num("m9u12s4m05", "40 out of 160?", 0.25, "", "", obj="O4"),
            num("m9u12s4m06", "Fair dice, 600 rolls. Expected 1s?", 100, "", "", obj="O4"),
        ],
    },
)

# ---- question pictures (Dec 2026): the dice, cards, letters, bag or spinner the question uses (nothing highlighted), a
# probability bar split into the outcomes (equal widths, so the unknown cannot be measured), sample-space grids, and
# two-stage trees with only the given probabilities written on them ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
DICE = {"kind": "dice", "faces": [1, 2, 3, 4, 5, 6]}
CARDS = lambda a, b: {"kind": "bars", "rows": [{"label": f"cards {a} to {b}", "segs": [{"t": str(i), "w": 1, "c": 2} for i in range(a, b + 1)]}]}
LETTERS = lambda w: {"kind": "bars", "rows": [{"label": "cards", "segs": [{"t": c, "w": 1, "c": 2} for c in w]}]}
BAG = lambda **c: {"kind": "bag", "counts": c}
GRID = {"kind": "ctable", "cols": ["", "1", "2", "3", "4", "5", "6"], "rows": [[str(i)] + [""] * 6 for i in range(1, 7)]}
TREE = lambda a, b=None: {"kind": "tree", "a": a, "b": b or a}


def PBAR(parts):
    return {"kind": "bars", "rows": [{"label": "all the outcomes", "segs": [{"t": f"{k}: {v}" if k else v, "w": 1, "c": i % 4} for i, (k, v) in enumerate(parts)], "total": "1"}]}


def _pic(q):
    p = _re.sub(r" Give your answer as .*$", "", q["prompt"].replace("* Advanced. ", ""))
    if _re.match(r"^Dice(?: rolled twice)?: P|^Fair dice|^Dice (?:after|rolled 10)", p): return DICE
    if _re.match(r"^Two dice|^Dice rolled twice|^Dice twice", p): return GRID
    m = _re.match(r"^Cards (\d+)–(\d+)", p) or _re.match(r"^(\d+)–(\d+): P", p)
    if m and int(m[2]) - int(m[1]) <= 19: return CARDS(int(m[1]), int(m[2]))
    m = _re.search(r"Letters of '?([A-Z]+)'?", p)
    if m: return LETTERS(m[1])
    m = _re.match(r"^(?:A bag: )?(\d+) (red|white), (\d+) (blue|black)", p)
    if m: return BAG(**{m[2]: int(m[1]), m[4]: int(m[3])})
    m = _re.match(r"^P\(A\) = ([\d.x+ ]+), P\(B\) = ([\d.x+ ]+)(?:, P\(C\) = ([\d.x+ ]+))?(?:, P\(D\) = \?)?", p)
    if m and ("mutually exclusive" in p or "exhaustive" in p or "C" in p):
        parts = [("A", m[1]), ("B", m[2])] + ([("C", m[3])] if m[3] else [])
        return PBAR(parts + ([("D", "?")] if "P(D)" in p else [("rest", "")]))
    m = _re.match(r"^(Four|Two) outcomes: (.+)\. x\?$", p)
    if m: return PBAR([("", t.strip()) for t in m[2].split(",") if t.strip()] if "," in m[2] else [("", t) for t in m[2].split(" and ")])
    m = _re.match(r"^Two coins", p) or _re.match(r"^Coin: tails", p)
    if m: return TREE([["H", ""], ["T", ""]]) if p.startswith("Two") else None
    m = _re.match(r"^P\(rain\) ([\d.]+) each day", p)
    if m: return TREE([["rain", m[1]], ["no rain", ""]])
    m = _re.match(r"^Tree: routes", p) or _re.match(r"^Branches ([\d.]+) and \?", p)
    if m: return TREE([["A", m[1] if m.lastindex else ""], ["B", "?" if m.lastindex else ""]])
    m = _re.match(r"^Spinner with (\d+) equal sections", p)
    if m: return {"kind": "spinner", "labels": [str(i) for i in range(1, int(m[1]) + 1)]}
    m = _re.match(r"^Spinner \((\d+) equal parts\)", p)
    if m: return {"kind": "spinner", "labels": ["red", "blue", "green", "yellow"][:int(m[1])]}
    m = _re.search(r"P(?:\(win\))? = ([\d.]+)[.,] (?:Expected (?:wins )?in )?(\d+)(?: trials)?", p)
    if m: return TRIALS(m[2], f"P = {m[1]}")
    m = _re.match(r"^(\d+) out of (\d+)", p)
    if m: return {"kind": "bars", "rows": [{"label": f"{m[2]} trials", "segs": [{"t": m[1], "w": int(m[1]), "c": 1}, {"t": "", "w": int(m[2]) - int(m[1]), "fill": "#fff"}]}]}
    m = _re.match(r"^Relative frequency ([\d.]+) after (\d+) trials", p)
    if m: return TRIALS(m[2], f"relative frequency {m[1]}")
    return None


TRIALS = lambda n, note: {"kind": "bars", "rows": [{"label": f"{n} trials", "segs": [{"t": "?", "w": 1, "c": 1}, {"t": "", "w": 4, "fill": "#fff"}]}], "note": note}
add_figs(NOTES, {
    "m9u12s3r05": TREE([["rain", "0.3"], ["no rain", ""]]), "m9u12s3r06": TREE([["rain", "0.3"], ["no rain", ""]]),
    "m9u12s3p01": BAG(red=3, blue=2), "m9u12s3p02": BAG(red=3, blue=2), "m9u12s3a03": BAG(red=3, blue=2), "m9u12s3r02": DICE,
    "m9u12s3p03": TREE([["pass A", "0.8"], ["fail A", ""]], [["pass B", "0.7"], ["fail B", ""]]), "m9u12s3p07": TREE([["works", "0.95"], ["fails", ""]]),
    "m9u12s3a02": TREE([["green", "p"], ["not green", ""]]), "m9u12s3r01": TREE([["A", "0.5"], ["not A", ""]], [["B", "0.6"], ["not B", ""]]),
    "m9u12s3m03": TREE([["A", "0.2"], ["not A", ""]], [["B", "0.5"], ["not B", ""]]), "m9u12s1p06": {"kind": "bars", "rows": [{"label": "counters", "segs": [{"t": "9 red", "w": 1, "c": 0}, {"t": "the rest", "w": 3, "c": 3}]}], "note": "P(red) = 0.25"},
    "m9u12s1a02": PBAR([("red", "0.3"), ("blue", "0.5"), ("green", "40 counters")]), "m9u12s1p05": PBAR([("A", "2x"), ("B", "x + 0.1"), ("C", "0.3")]),
    "m9u12s1r07": PBAR([("red", "3x"), ("blue", "2x")]), "m9u12s2p05": {"kind": "bars", "rows": [{"label": "class", "segs": [{"t": "12 boys", "w": 2}, {"t": "18 girls", "w": 3, "c": 1}]}], "note": "a girl has been chosen as captain"},
    "m9u12s2m04": BAG(red=2, blue=2), "m9u12s2m03": BAG(red=2, blue=2), "m9u12s4p01": {"kind": "spinner", "labels": ["red", "blue", "green", "yellow"]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"lands point up (\d+) times in (\d+) throws", p) or _re.search(r"In (\d+) trials an event happens (\d+) times", p)
    if m:
        k, n = (m[1], m[2]) if "throws" in p else (m[2], m[1])
        return {"kind": "bars", "rows": [{"label": f"{n} trials", "segs": [{"t": k, "w": int(k), "c": 1}, {"t": "", "w": int(n) - int(k), "fill": "#fff"}]}]}
    m = _re.search(r"P\(red\) = ([\d./]+)(?:,| and) P\((\w+)\) = ([\d.]+)(?: and P\((\w+)\) = ([\d.]+))?", p)
    if m and ("bag" in p or "balls" in p):
        parts = [("red", m[1]), (m[2], m[3])] + ([(m[4], m[5])] if m[4] else [])
        return PBAR(parts + [("other", "?")])
    m = _re.search(r"P\(A\) = ([\d.]+) and P\(B\) = ([\d.]+), independent", p)
    if m: return TREE([["A", m[1]], ["not A", ""]], [["B", m[2]], ["not B", ""]])
    m = _re.search(r"P\(([^)]+)\) = ([\d.]+) and P\(([^)]+)\) = ([\d.]+)\. The events are independent", p)
    if m: return TREE([["rain" if "rain" in m[1] else "A", m[2]], ["not", ""]], [["late" if "late" in m[3] else "B", m[4]], ["not", ""]])
    if _re.search(r"Two fair dice are rolled", p): return GRID
    m = _re.search(r"box has (\d+) milk and (\d+) dark chocolates", p)
    if m: return BAG(white=int(m[1]), black=int(m[2]))
    m = _re.search(r"gets (\d+) reds\. Ben spins it (\d+) times and gets (\d+) reds", p)
    if m: return {"kind": "bars", "rows": [{"label": "Ana: 60 spins", "segs": [{"t": m[1], "w": int(m[1]), "c": 1}, {"t": "", "w": 60 - int(m[1]), "fill": "#fff"}]}, {"label": f"Ben: {m[2]} spins", "segs": [{"t": m[3], "w": int(m[3]), "c": 1}, {"t": "", "w": int(m[2]) - int(m[3]), "fill": "#fff"}]}]}
    m = _re.search(r"bag has (\d+) red, (\d+) blue and (\d+) white", p)
    if m: return BAG(red=int(m[1]), blue=int(m[2]), white=int(m[3]))
    m = _re.search(r"probability that a (\w+) (?:is late|arrives on time) is ([\d.]+)\. (?:Out of|In a random sample of) (\d+)", p)
    if m: return TRIALS(m[3], f"P = {m[2]}")
    m = _re.search(r"spinner has P\(red\) = (\d+)/(\d+)\. How many reds .* in (\d+) spins", p)
    if m: return TRIALS(m[3], f"P(red) = {m[1]}/{m[2]}")
    m = _re.search(r"(\d+) starters, (\d+) mains and (\d+) desserts", p)
    if m: return {"kind": "bars", "rows": [{"label": "starters", "segs": [{"t": "S", "w": 1}] * int(m[1])}, {"label": "mains", "segs": [{"t": "M", "w": 1, "c": 1}] * int(m[2])}, {"label": "desserts", "segs": [{"t": "D", "w": 1, "c": 2}] * int(m[3])}]}
    return _pic(q)


test_pic = _tpic
