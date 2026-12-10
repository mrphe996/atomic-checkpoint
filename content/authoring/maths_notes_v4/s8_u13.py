# -*- coding: utf-8 -*-
"""Stage 8 · Unit 13 Probability – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
SF = " Give your answer as a fraction in its simplest form."


def fr(id, prompt, n, d, hint, reason, **kw):
    return num(id, prompt + SF, n / d, hint, reason, tol=1e-6, **kw)


# =====================================================================================================
# 13.1 Calculating probabilities
# =====================================================================================================
NOTES[(13, "13.1")] = L(
    H("Two dice",
      "In a board game you roll **two dice** and add the scores. You need a total of **7** to win.",
      "Is 7 more likely than 12? How many ways can you make 7? Try it before you read on."),
    R("Equally likely outcomes",
      "P(event) = favourable ÷ total.",
      qq=fr("m8u13s1t01", "A fair dice: P(a number less than 3)?", 1, 3, "", "2/6.")),
    I("Listing outcomes: sample space diagrams",
      "For two events, list every combination in a table (a **sample space diagram**):",
      table=[["+", "1", "2", "3", "4", "5", "6"], ["1", "2", "3", "4", "5", "6", "7"], ["2", "3", "4", "5", "6", "7", "8"], ["3", "4", "5", "6", "7", "8", "9"], ["4", "5", "6", "7", "8", "9", "10"], ["5", "6", "7", "8", "9", "10", "11"], ["6", "7", "8", "9", "10", "11", "12"]],
      then=["There are 36 equally likely outcomes. 7 appears 6 times: **P(7) = 6/36 = 1/6**. 12 appears once: P(12) = 1/36."]),
    I("Complementary events",
      "An event and its **complement** ('not' the event) cover all outcomes and are mutually exclusive, so **P(not A) = 1 − P(A)**.",
      "P(total is not 7) = 1 − 1/6 = 5/6.",
      "If several mutually exclusive outcomes have known probabilities, a missing one = 1 − the sum of the others."),
    Y("Sample space",
      fr("m8u13s1t02", "Using the two-dice table, P(total of 10)?", 1, 12, "Count the 10s.", "3/36 = 1/12.")),
    M("How do I calculate probabilities for combined events?",
      "Draw a list or a sample space diagram of all equally likely outcomes.",
      "Count the total and the favourable outcomes.",
      "P = favourable ÷ total; simplify.",
      "Use P(not A) = 1 − P(A) when it is quicker."),
    W("Coin and dice",
      "A coin is tossed and a dice rolled. P(head and an even number)?",
      [("outcomes: 2 × 6 = 12", "H1 … H6, T1 … T6"), ("favourable: H2, H4, H6 = 3", ""), ("3/12 = 1/4", "")],
      "1/4"),
    W("Missing probability",
      "A spinner: P(red) = 0.2, P(blue) = 0.35, P(green) = 0.15; the rest is yellow. P(yellow)?",
      [("0.2 + 0.35 + 0.15 = 0.7", ""), ("1 − 0.7 = 0.3", "")],
      "0.3"),
    W("Two spinners",
      "Spinner A: 1, 2, 3. Spinner B: 1, 2. Find P(product is even).",
      [("outcomes: 1×1=1, 1×2=2, 2×1=2, 2×2=4, 3×1=3, 3×2=6", "6 outcomes"), ("even: 2, 2, 4, 6 → 4", ""), ("4/6 = 2/3", "")],
      "2/3"),
    W("Complement",
      "Two dice: P(at least one six)?",
      [("P(no six) = 25/36", "5 × 5 outcomes without a 6"), ("1 − 25/36 = 11/36", "")],
      "11/36"),
    Y("Complement",
      num("m8u13s1t03", "P(win) = 0.08. P(not win)?", 0.92, "", "0.92.")),
    ER("Wrong total",
       "Two dice: P(both show 6)?",
       ["outcomes: 6 + 6 = 12", "P = 1/12"],
       0,
       "The number of outcomes is 6 × 6 = 36 (each of 6 for the first goes with each of 6 for the second). P = 1/36.",
       [("outcomes: 6 × 6 = 36", ""), ("P = 1/36", "")],
       "Find the first wrong line.", id="m8u13s1t04"),
    X("Adding instead of multiplying outcomes",
      "Two events with m and n outcomes give m × n combinations."),
    T("Real life",
      "Board games, lotteries and genetics (Punnett squares) all use sample spaces."),
    K("What to remember",
      "List all equally likely outcomes (sample space diagram).",
      "P = favourable ÷ total.",
      "P(not A) = 1 − P(A).",
      "Mutually exclusive outcomes add to 1."),
    stops=[
        (0, mcq("m8u13s1k01", "Before you read on: more likely total?", [("7", True, "6 ways."), ("12", False, "1 way.")], "", "")),
        (4, num("m8u13s1k02", "How many outcomes for two dice?", 36, "", "36.")),
        (9, fr("m8u13s1k03", "Two dice: P(total 2)?", 1, 36, "", "1/36.")),
        (14, num("m8u13s1k04", "Quick check: P(A) = 0.45. P(not A)?", 0.55, "", "0.55.")),
    ],
    practice={
        "req": [
            fr("m8u13s1r01", "Two dice: P(total 8)?", 5, 36, "", "5/36.", obj="O1"),
            fr("m8u13s1r02", "Two dice: P(double)?", 1, 6, "", "6/36.", obj="O1"),
            fr("m8u13s1r03", "Coin and dice: P(tail and 5)?", 1, 12, "", "1/12.", obj="O1"),
            num("m8u13s1r04", "P(rain) = 0.3. P(no rain)?", 0.7, "", "0.7.", obj="O1"),
            num("m8u13s1r05", "P(A) = 0.1, P(B) = 0.6, only A, B, C. P(C)?", 0.3, "", "0.3.", obj="O1"),
            num("m8u13s1r06", "Two coins: number of outcomes?", 4, "", "4.", obj="O1"),
            fr("m8u13s1r07", "Two coins: P(two heads)?", 1, 4, "", "1/4.", obj="O1"),
            fr("m8u13s1r08", "Two dice: P(total more than 10)?", 1, 12, "11 or 12.", "3/36.", obj="O1"),
        ],
        "prac": [
            fr("m8u13s1p01", "Two dice: P(total is a prime)?", 5, 12, "2, 3, 5, 7, 11.", "15/36.", obj="O1"),
            fr("m8u13s1p02", "Two dice: P(difference is 0)?", 1, 6, "", "1/6.", obj="O1"),
            fr("m8u13s1p03", "Spinners 1–4 and 1–4, multiply. P(product > 8)?", 3, 16, "9, 12, 12, 16.", "3/16.", obj="O1"),
            fr("m8u13s1p04", "Two dice: P(at least one 1)?", 11, 36, "1 − 25/36.", "11/36.", obj="O1"),
            explain("m8u13s1p05", "Explain why P(total 7) with two dice is 1/6.", [("36 outcomes", ["36"]), ("6 ways", ["6 ways|six|1\\+6|\\(1, ?6\\)"])], 2, "There are 36 equally likely outcomes and 6 of them total 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). 6/36 = 1/6.", "", obj="O1"),
            num("m8u13s1p06", "A bag: P(red) = 3x, P(blue) = 2x, P(green) = 0.5. Find x.", 0.1, "", "0.1.", obj="O1"),
            fr("m8u13s1p07", "Three coins: P(exactly two heads)?", 3, 8, "8 outcomes.", "3/8.", obj="O1"),
            mcq("m8u13s1p08", "A and 'not A' are …", [("complementary", True, ""), ("equally likely always", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            fr("m8u13s1a01", "* Advanced. Two dice: P(the product is a multiple of 3)?", 5, 9, "1 − P(neither is 3 or 6) = 1 − 16/36.", "20/36.", diff="VH", obj="O1"),
            fr("m8u13s1a02", "* Advanced. Three coins: P(at least one head)?", 7, 8, "", "1 − 1/8.", diff="H", obj="O1"),
            num("m8u13s1a03", "* Advanced. How many outcomes when rolling three dice?", 216, "", "216.", diff="H", obj="O1"),
        ],
        "more": [
            fr("m8u13s1m01", "Two dice: P(total 4)?", 1, 12, "", "3/36.", obj="O1"),
            num("m8u13s1m02", "Coin + dice outcomes?", 12, "", "12.", obj="O1"),
            num("m8u13s1m03", "P(A) = 0.62. P(not A)?", 0.38, "", "0.38.", obj="O1"),
            fr("m8u13s1m04", "Two coins: P(one head, one tail)?", 1, 2, "", "1/2.", obj="O1"),
            fr("m8u13s1m05", "Two dice: P(total 12)?", 1, 36, "", "1/36.", obj="O1"),
            num("m8u13s1m06", "P(red) 0.25, P(blue) 0.25, rest green. P(green)?", 0.5, "", "0.5.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 13.2 Experimental and theoretical probabilities
# =====================================================================================================
NOTES[(13, "13.2")] = L(
    H("Simulating with a computer",
      "A spreadsheet simulates **rolling a dice 6000 times**. It gets 1012 sixes.",
      "How many sixes would you expect? Is 1012 close enough? What if it had been 60 rolls with 18 sixes? Think about it before you read on."),
    R("Relative frequency",
      "Experimental probability = frequency ÷ number of trials.",
      qq=num("m8u13s2t01", "23 heads in 50 tosses. Relative frequency of heads?", 0.46, "", "0.46.")),
    I("Theoretical vs experimental",
      "**Theoretical** probability comes from equally likely outcomes: P(six) = 1/6 ≈ 0.167.",
      "**Experimental** probability (relative frequency) comes from trials: 1012/6000 ≈ 0.169 – very close.",
      "With few trials, results vary a lot (18/60 = 0.3). As the number of trials **increases**, the relative frequency usually gets **closer** to the theoretical probability."),
    I("Using relative frequency",
      "When outcomes are not equally likely (a drawing pin, a biased dice), the relative frequency from many trials is the **best estimate** of the probability.",
      "Expected frequency = probability × number of trials: a fair dice rolled 6000 times → 1/6 × 6000 = **1000** sixes."),
    Y("Expected",
      num("m8u13s2t02", "A fair coin is tossed 300 times. Expected heads?", 150, "", "150.")),
    M("How do I compare experimental and theoretical probability?",
      "Find the theoretical probability (if possible).",
      "Find the relative frequency = frequency ÷ trials.",
      "Compare; consider the number of trials.",
      "Use expected frequency = P × trials to judge whether results are surprising."),
    W("Biased?",
      "A dice is rolled 600 times: 160 fours. Is it biased?",
      [("expected fours = 600 ÷ 6 = 100", ""), ("160 is far more than 100 over many trials", ""), ("probably biased towards 4", "")],
      "probably biased"),
    W("Relative frequencies over time",
      "Heads after 10, 100, 1000 tosses: 7, 56, 503. Relative frequencies?",
      [("0.7, 0.56, 0.503", ""), ("getting closer to 0.5", "")],
      "0.7, 0.56, 0.503"),
    W("Estimate from experiment",
      "A pin lands point up 128 times in 400 drops. Estimate the number of 'point up' in 2500 drops.",
      [("relative frequency 0.32", ""), ("0.32 × 2500 = 800", "")],
      "about 800"),
    W("Combining results",
      "Group A: 14 reds in 50 spins. Group B: 66 in 250. Best estimate of P(red)?",
      [("combine: 80/300 ≈ 0.267", "use all the data")],
      "about 0.27"),
    Y("Relative frequency",
      num("m8u13s2t03", "A spinner: blue 45 times in 120 spins. Relative frequency?", 0.375, "", "0.375.")),
    ER("Few trials prove bias?",
       "A coin is tossed 8 times and gives 6 heads.",
       ["relative frequency of heads = 0.75", "so the coin is biased"],
       1,
       "8 trials is far too few – 6 heads in 8 happens quite often with a fair coin. Do many more trials.",
       [("not enough trials to decide – toss it, say, 500 times", "")],
       "Find the first wrong line.", id="m8u13s2t04"),
    X("Trusting small experiments",
      "Relative frequencies from few trials are unreliable."),
    T("Real life",
      "Computers simulate millions of trials to estimate probabilities in weather forecasts and games."),
    K("What to remember",
      "Theoretical: from equally likely outcomes. Experimental: frequency ÷ trials.",
      "More trials → closer to the true probability.",
      "Expected frequency = P × trials.",
      "Large differences over many trials suggest bias."),
    stops=[
        (0, num("m8u13s2k01", "Before you read on: expected sixes in 6000 rolls?", 1000, "", "1000.")),
        (4, num("m8u13s2k02", "1012 / 6000 to 3 d.p.?", 0.169, "", "0.169.", tol=0.0005)),
        (9, mcq("m8u13s2k03", "Most reliable estimate comes from …", [("the most trials", True, ""), ("the first trial", False, "")], "", "")),
        (14, num("m8u13s2k04", "Quick check: P = 0.15; 400 trials. Expected?", 60, "", "60.")),
    ],
    practice={
        "req": [
            num("m8u13s2r01", "Relative frequency: 36 out of 120?", 0.3, "", "0.3.", obj="O2"),
            num("m8u13s2r02", "Expected 3s in 240 rolls of a fair dice?", 40, "", "40.", obj="O2"),
            num("m8u13s2r03", "P = 0.04. Expected in 1500 trials?", 60, "", "60.", obj="O2"),
            mcq("m8u13s2r04", "Theoretical P(head) for a fair coin?", [("0.5", True, ""), ("depends on trials", False, "")], "", "", obj="O2"),
            mcq("m8u13s2r05", "Which estimate is best?", [("410 heads in 800", True, ""), ("6 heads in 10", False, "")], "", "", obj="O2"),
            num("m8u13s2r06", "Relative frequency 0.28 after 250 trials. Frequency?", 70, "", "70.", obj="O2"),
            mcq("m8u13s2r07", "To find P(pin lands point up) you must …", [("experiment", True, ""), ("use equally likely outcomes", False, "")], "", "", obj="O2"),
            num("m8u13s2r08", "Expected heads in 64 tosses?", 32, "", "32.", obj="O2"),
        ],
        "prac": [
            mcq("m8u13s2p01", "500 rolls: 140 sixes. Biased?", [("Probably – expected about 83", True, ""), ("No", False, "")], "", "", obj="O2"),
            num("m8u13s2p02", "Combined estimate: 12/40 and 51/160. As a decimal?", 0.315, "63/200.", "0.315.", obj="O2"),
            num("m8u13s2p03", "A bottle top lands 'up' with relative frequency 0.36. Expected 'up' in 450 throws?", 162, "", "162.", obj="O2"),
            explain("m8u13s2p04", "Explain why the relative frequency after 1000 tosses is more trustworthy than after 20.", [("more trials closer / less chance variation", ["more trials|closer|variation|chance|reliable|large"])], 1, "With more trials, random variation evens out, so the relative frequency is closer to the true probability.", "", obj="O2"),
            num("m8u13s2p05", "A spinner with 4 equal colours: 400 spins, 130 red. Expected red?", 100, "", "100.", obj="O2"),
            mcq("m8u13s2p06", "From Question 5, the spinner is …", [("possibly biased towards red", True, ""), ("certainly fair", False, "")], "", "", obj="O2"),
            num("m8u13s2p07", "Relative frequency of a goal from penalties: 18 out of 24. As a decimal?", 0.75, "", "0.75.", obj="O2"),
            num("m8u13s2p08", "Using Question 7, expected goals from 60 penalties?", 45, "", "45.", obj="O2"),
        ],
        "adv": [
            num("m8u13s2a01", "* Advanced. A biased dice: P(6) estimated 0.25 from 400 rolls. How many sixes was that?", 100, "", "100.", diff="H", obj="O2"),
            explain("m8u13s2a02", "* Advanced. Describe how to use a spreadsheet to simulate 1000 coin tosses.", [("random numbers 0/1 or RAND", ["rand|random"]), ("count / frequency", ["count|countif|tally|frequency"])], 2, "Use =RANDBETWEEN(0,1) in 1000 cells (1 = head), then COUNTIF to count heads and divide by 1000.", "", diff="H", obj="O2"),
            num("m8u13s2a03", "placeholder", 0, "", "", obj="O2"),
        ],
        "more": [
            num("m8u13s2m01", "15 out of 60?", 0.25, "", "0.25.", obj="O2"),
            num("m8u13s2m02", "Expected 6s in 120 rolls?", 20, "", "20.", obj="O2"),
            num("m8u13s2m03", "P = 0.2, 350 trials. Expected?", 70, "", "70.", obj="O2"),
            mcq("m8u13s2m04", "More trials → …", [("more reliable", True, ""), ("less reliable", False, "")], "", "", obj="O2"),
            num("m8u13s2m05", "48 out of 200?", 0.24, "", "0.24.", obj="O2"),
            num("m8u13s2m06", "Expected tails in 900 tosses?", 450, "", "450.", obj="O2"),
        ],
    },
)
NOTES[(13, "13.2")]["practice"]["adv"][2] = num("m8u13s2a03", "* Advanced. Group A had 18 successes in 50 trials; group B had 26 in 50. Combined relative frequency?", 0.44, "44/100.", "0.44.", diff="H", obj="O2")


# =====================================================================================================
# Pictures (Dec 2026 review): an empty sample-space grid for two dice, coins or spinners (the learner fills and counts it);
# a probability bar that adds to 1 for 'not' and 'the rest'; a double number line from trials to relative frequency;
# 1/6 of the rolls as one part of six; bags, dice and spinners as described.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs, frac_of


def GRID(a, b, op="+"):
    return {"kind": "ctable", "cols": [op] + [str(x) for x in b], "rows": [[str(x)] + [""] * len(b) for x in a]}


def PBAR(known, asked="?"):
    segs = [{"t": f"{lab} {v}", "w": float(v), "c": i} for i, (lab, v) in enumerate(known)]
    rest = 1 - sum(float(v) for _, v in known)
    return {"kind": "bars", "rows": [{"segs": segs + [{"t": asked, "w": max(rest, 0.12), "fill": "#fff"}], "total": "1"}]}


def RF(k, n):
    return {"kind": "dnl", "max": n * 1.08, "top": [[0, "0"], [k, str(k)], [n, f"{n} trials"]], "bot": [[0, "0"], [k, "?"], [n, "1"]], "names": ["count", "rel. freq."]}


def EXP(p, n):
    return {"kind": "dnl", "max": 1.08, "top": [[0, "0"], [p, str(p)], [1, "1"]], "bot": [[0, "0"], [p, "?"], [1, f"{n}"]], "names": ["probability", "trials"]}


D6 = list(range(1, 7))


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "").split(" Give your answer")[0]
    if p.startswith("Two dice:"): return GRID(D6, D6, "×" if "product" in p else "−" if "difference" in p else "+")
    if _re.match(r"^Two coins", p): return GRID("HT", "HT", "")
    if _re.match(r"^Coin (?:and|\+) dice", p): return GRID("HT", D6, "")
    if p.startswith("Spinners 1–4 and 1–4"): return GRID(range(1, 5), range(1, 5), "×")
    m = _re.match(r"^P\((\w+)\) = ([\d.]+)\. P\((?:no |not )?\w+\)\?$", p)
    if m: return PBAR([(m[1], m[2])])
    m = _re.match(r"^P\(A\) = ([\d.]+), P\(B\) = ([\d.]+), only A, B, C\. P\(C\)\?$", p)
    if m: return PBAR([("A", m[1]), ("B", m[2])])
    m = _re.match(r"^P\(red\) ([\d.]+), P\(blue\) ([\d.]+), rest green", p)
    if m: return PBAR([("red", m[1]), ("blue", m[2])])
    m = _re.match(r"^(?:Relative frequency: )?(\d+) out of (\d+)\?$", p)
    if m: return RF(int(m[1]), int(m[2]))
    m = _re.match(r"^Expected (?:3s|6s) in (\d+) rolls", p)
    if m: return frac_of(1, 6, int(m[1]))
    m = _re.match(r"^Expected (?:heads|tails) in (\d+) tosses\?$", p)
    if m: return frac_of(1, 2, int(m[1]))
    m = _re.match(r"^P = ([\d.]+)(?:\. Expected in|, ) ?(\d+) trials", p)
    if m: return EXP(float(m[1]), int(m[2]))
    return None


add_figs(NOTES, {
    "m8u13s1p07": {"kind": "tree", "a": [["H", ""], ["T", ""]], "b": [["H", ""], ["T", ""]]}, "m8u13s1a02": {"kind": "tree", "a": [["H", ""], ["T", ""]], "b": [["H", ""], ["T", ""]]},
    "m8u13s1p06": PBAR([("green", "0.5")], "red 3x + blue 2x"), "m8u13s2r06": RF(0, 250) | {"bot": [[0, "0"], [70, "0.28"], [250, "1"]], "top": [[0, "0"], [70, "?"], [250, "250 trials"]]},
    "m8u13s2p01": {"kind": "dice", "faces": D6}, "m8u13s2p03": EXP(0.36, 450), "m8u13s2p05": {"kind": "spinner", "labels": ["red", "blue", "green", "yellow"]},
    "m8u13s2p07": RF(18, 24), "m8u13s2p08": EXP(0.75, 60), "m8u13s2a01": EXP(0.25, 400), "m8u13s2r07": {"kind": "sciCards", "cards": [{"icon": "pencil", "t": "Drop a drawing pin many times"}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"].split(" Give your answer")[0]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"P\((\w+)\) = (\d+(?:\.\d+)?) and P\((\w+)\) = (\d+(?:\.\d+)?)\. Find P\(\w+\)", p)
    if m: return PBAR([(m[1], m[2]), (m[3], m[4])])
    m = _re.search(r"probability that it (?:is rainy|rains tomorrow) is (\d+(?:\.\d+)?)", p)
    if m: return PBAR([("rain", m[1])])
    m = _re.search(r"contains (\d+) yellow, (\d+) blue and (\d+) red balls", p)
    if m: return {"kind": "bag", "counts": {"yellow": int(m[1]), "blue": int(m[2]), "red": int(m[3])}}
    m = _re.search(r"tossed (\d+) times and lands heads (\d+) times|survey of (\d+) drivers, (\d+) were", p)
    if m: n, k = [int(x) for x in m.groups() if x]; return RF(k, n)
    m = _re.search(r"fair (?:six-sided )?dice is rolled (\d+) times", p) or _re.search(r"if a fair dice is rolled (\d+) times", p)
    if m: return frac_of(1, 6, int(m[1]))
    m = _re.search(r"fair coin is flipped and a fair six-sided die", p)
    if m: return GRID("HT", D6, "")
    m = _re.search(r"3-sided spinner labelled 1, 4 and 6 is spun and a fair 8-sided die", p)
    if m: return GRID([1, 4, 6], range(1, 9), "")
    m = _re.search(r"rock–paper–scissors", p)
    if m: return GRID(["R", "P", "S"], ["R", "P", "S"], "")
    m = _re.search(r"seed grows is (\d+(?:\.\d+)?)\. 1 packet has (\d+) seeds", p)
    if m: return EXP(float(m[1]), int(m[2]))
    m = _re.search(r"Find P\(a 6\)|rolling a 7 on a normal dice", p)
    if m: return {"kind": "dice", "faces": D6}
    m = _re.search(r"Lin tosses a coin (\d+) times; Max tosses it (\d+) times", p)
    if m: return {"kind": "bars", "rows": [{"label": "Lin", "segs": [{"t": m[1], "w": int(m[1])}]}, {"label": "Max", "segs": [{"t": m[2], "w": int(m[2]), "c": 1}]}]}
    return None


test_pic = _tpic
