# -*- coding: utf-8 -*-
"""Stage 9 · Unit 6 Statistical investigations – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 6.1 Data collection and sampling
# =====================================================================================================
NOTES[(6, "6.1")] = L(
    H("Screen time and sleep",
      "A school of **1200 students** wants to know: **'Do students who use screens more sleep less?'** Asking everyone would take far too long.",
      "Who should they ask, how many, and what exactly should they measure? Think about it before you read on."),
    R("Data types",
      "Primary data you collect yourself; secondary data someone else collected.",
      qq=mcq("m9u06s1t01", "Data from a government website is …", [("secondary", True, ""), ("primary", False, "")], "", "")),
    I("Planning an investigation",
      "1. Write a clear **statistical question** and **predictions** (hypotheses), e.g. 'Students with more than 3 hours of screen time sleep less than 8 hours'.",
      "2. Decide **what data** to collect (screen time in hours, sleep in hours), **how** (questionnaire, app data, experiment) and **how much**.",
      "3. Collect, then **represent** and **analyse** the data, and **interpret**: do the results support the predictions?",
      "4. Make **inferences** about the whole population, saying how reliable they are."),
    I("Choosing a sample",
      "The **population** is everyone you want to know about (1200 students). A **sample** is the part you actually ask.",
      table=[["Method", "How", "Comment"], ["random", "every student has an equal chance (names drawn by computer)", "fair; may miss small groups by chance"], ["systematic", "every 20th name on the register", "easy; fair if the list has no pattern"], ["stratified", "sample each year group in proportion to its size", "represents all groups"], ["convenience", "ask friends nearby", "quick but often biased"]],
      then=["A larger sample usually gives more reliable results, but costs more time. For 1200 students, about 60–120 is sensible."]),
    Y("Population",
      mcq("m9u06s1t02", "In the screen-time study, the population is …", [("all 1200 students", True, ""), ("the 80 students asked", False, "That is the sample.")], "", "")),
    M("How do I plan a statistical investigation?",
      "Write the question and your predictions.",
      "Decide what data to collect, from whom (sample) and how.",
      "Choose a fair sampling method and a sensible sample size.",
      "Plan how to display and analyse the data, then interpret it."),
    W("Stratified sample",
      "Year 7: 400, Year 8: 300, Year 9: 500 students. A sample of 60, in proportion. How many Year 9?",
      [("500/1200 × 60", ""), ("= 25", "")],
      "25"),
    W("Systematic",
      "Choose 50 from a list of 1200.",
      [("1200 ÷ 50 = 24", ""), ("pick a random start from 1–24, then every 24th", "")],
      "every 24th name"),
    W("Good question",
      "Improve: 'How much do you use screens?'",
      [("add time frame and units", "")],
      "'Yesterday, how many hours did you spend on screens? 0–1, 1–2, 2–3, 3–4, more than 4'"),
    W("Inference",
      "In the sample, students using screens over 3 h slept on average 0.8 h less.",
      [("suggests the prediction is supported", ""), ("but only a sample; correlation, not proof of cause", "")],
      "supports the prediction, with caution"),
    Y("Stratified",
      num("m9u06s1t03", "Club: 90 boys, 60 girls. Sample of 30 in proportion. Girls?", 12, "60/150 × 30.", "12.")),
    ER("Small convenience sample",
       "To find the favourite sport of all 1200 students …",
       ["ask the 10 people in my football team"],
       0,
       "That sample is too small and biased (all footballers). Use a larger random or stratified sample.",
       [("e.g. a random sample of 100 from the whole school", "")],
       "Find the first wrong line.", id="m9u06s1t04"),
    X("Unrepresentative samples",
      "A sample must represent the whole population."),
    T("Real life",
      "Opinion polls ask about 1000 people to estimate the views of millions – using careful sampling."),
    K("What to remember",
      "Question → predictions → data → analysis → conclusion.",
      "Population vs sample.",
      "Random, systematic, stratified; avoid convenience.",
      "Bigger samples are usually more reliable."),
    stops=[
        (0, mcq("m9u06s1k01", "Before you read on: best first step?", [("write a clear question and predictions", True, ""), ("ask your friends", False, "")], "", "")),
        (4, mcq("m9u06s1k02", "A prediction to test is a …", [("hypothesis", True, ""), ("sample", False, "")], "", "")),
        (9, mcq("m9u06s1k03", "Every 20th name is …", [("systematic sampling", True, ""), ("stratified sampling", False, "")], "", "")),
        (14, num("m9u06s1k04", "Quick check: 1200 students, sample 10%. Size?", 120, "", "")),
    ],
    practice={
        "req": [
            mcq("m9u06s1r01", "Measuring your classmates' heights gives …", [("primary data", True, ""), ("secondary data", False, "")], "", "", obj="O1"),
            mcq("m9u06s1r02", "Fairest method?", [("random sample from the whole list", True, ""), ("first 30 to arrive", False, "")], "", "", obj="O2"),
            num("m9u06s1r03", "Population 800, sample every 16th. Sample size?", 50, "", "", obj="O2"),
            num("m9u06s1r04", "Years 7, 8, 9 have 200, 250, 150 students. Stratified sample of 60: Year 8?", 25, "", "", obj="O2"),
            mcq("m9u06s1r05", "A hypothesis is …", [("a prediction you can test", True, ""), ("a conclusion", False, "")], "", "", obj="O1"),
            mcq("m9u06s1r06", "Larger samples are usually …", [("more reliable", True, ""), ("less reliable", False, "")], "", "", obj="O2"),
            mcq("m9u06s1r07", "Best data for 'Do taller people have bigger feet?'", [("height and shoe size of the same people", True, ""), ("favourite colours", False, "")], "", "", obj="O1"),
            mcq("m9u06s1r08", "Stratified sampling …", [("samples each group in proportion", True, ""), ("asks only one group", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m9u06s1p01", "A factory: 120 day staff, 80 night staff. Stratified sample of 25: night staff?", 10, "", "", obj="O2"),
            explain("m9u06s1p02", "Write two predictions you could test about screen time and sleep.", [("screen more → sleep less", ["more|less|fewer"]), ("measurable", ["hour|\\d"])], 2, "e.g. 'Students who use screens for over 3 hours sleep less than 8 hours'; 'Year 9 students use screens more than Year 7'.", "", obj="O1"),
            mcq("m9u06s1p03", "Why might a systematic sample of every 10th house on a street be unfair?", [("e.g. every 10th might always be a corner house", True, ""), ("it is too random", False, "")], "", "", obj="O2"),
            explain("m9u06s1p04", "Explain the advantage of a stratified sample over a simple random sample.", [("each group represented in proportion", ["each group|proportion|represent|all groups"])], 1, "It guarantees every group (e.g. each year) is represented in the right proportion; a random sample might by chance miss some.", "", obj="O2"),
            mcq("m9u06s1p05", "Best way to collect data on reaction times?", [("an experiment", True, ""), ("a website about cars", False, "")], "", "", obj="O1"),
            num("m9u06s1p06", "A sample of 80 is 5% of a population. Population?", 1600, "", "", obj="O2"),
            mcq("m9u06s1p07", "Inference means …", [("a conclusion about the population from the sample", True, ""), ("collecting data", False, "")], "", "", obj="O1"),
            mcq("m9u06s1p08", "Sample size for a school of 1500 – most sensible?", [("150", True, ""), ("5", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            explain("m9u06s1a01", "* Advanced. Plan an investigation to test 'Older students walk to school faster'.", [("measure time and distance / speed", ["time|speed|distance"]), ("sample by age / year", ["year|age|sample|stratif"])], 2, "Choose a stratified sample from each year, measure distance and time (speed), compare averages and spreads by year, then conclude.", "", diff="VH", obj="O1"),
            num("m9u06s1a02", "* Advanced. A stratified sample of 50 has 18 Year 9s. There are 270 Year 9s. Estimate the school population.", 750, "18/50 = 270/N.", "", diff="VH", obj="O2"),
            mcq("m9u06s1a03", "* Advanced. A link between screen time and sleep shows …", [("a correlation, not necessarily a cause", True, ""), ("that screens cause less sleep", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m9u06s1m01", "A survey of everyone is a …", [("census", True, ""), ("sample", False, "")], "", "", obj="O2"),
            mcq("m9u06s1m02", "Weather records online are …", [("secondary data", True, ""), ("primary data", False, "")], "", "", obj="O1"),
            num("m9u06s1m03", "Population 500, sample every 10th. Size?", 50, "", "", obj="O2"),
            mcq("m9u06s1m04", "Asking friends nearby is …", [("convenience sampling", True, ""), ("random sampling", False, "")], "", "", obj="O2"),
            num("m9u06s1m05", "20% of 300?", 60, "", "", obj="O2"),
            mcq("m9u06s1m06", "First step of an investigation?", [("a clear question", True, ""), ("draw a graph", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 6.2 Bias
# =====================================================================================================
NOTES[(6, "6.2")] = L(
    H("A suspicious survey",
      "A sports-drink company says **'9 out of 10 people prefer our drink!'** The survey was done outside its own shop, and asked: **'Don't you agree our drink tastes better?'**",
      "What is wrong with this survey? Think about it before you read on."),
    R("Samples",
      "A sample should represent the population.",
      qq=mcq("m9u06s2t01", "A sample that doesn't represent the population is …", [("biased", True, ""), ("random", False, "")], "", "")),
    I("Sources of bias",
      "**Bias** makes results lean one way. Common sources:",
      table=[["Source", "Example"], ["unrepresentative sample", "asking only customers of one shop"], ["leading question", "'Don't you agree…?'"], ["too small a sample", "asking 10 people"], ["non-response", "only people with strong views reply"], ["timing / place", "a traffic survey on a holiday"]]),
    I("Avoiding bias and spotting misleading information",
      "Use a random or stratified sample of a sensible size; ask neutral questions with clear options; collect at typical times and places.",
      "Watch for **misleading** presentations: graphs with cut-off axes, unequal class widths, missing sample sizes, or percentages without totals ('50% more' of what?).",
      "The drink survey: biased sample (its own customers), leading question, and no sample size – the claim is unreliable."),
    Y("Leading",
      mcq("m9u06s2t02", "Which question is neutral?", [("Which drink do you prefer: A, B or no preference?", True, ""), ("Drink A is healthier, isn't it?", False, "")], "", "")),
    M("How do I check for bias?",
      "Who was asked? Do they represent the population?",
      "How many were asked?",
      "How were questions worded? When and where was it done?",
      "Is the result presented fairly (scales, totals)?"),
    W("Place",
      "A survey about public transport is done at a bus station.",
      [("bus users are over-represented", "")],
      "biased towards bus users"),
    W("Time",
      "Counting cars on a road at 3 am to plan for traffic.",
      [("not typical traffic", "")],
      "biased – choose several typical times"),
    W("Misleading graph",
      "A bar chart's vertical axis starts at 95, so a value of 98 looks three times as tall as 96.",
      [("axis should start at 0 (or show a break)", "")],
      "misleading scale"),
    W("Non-response",
      "A questionnaire is posted to 1000 homes; 80 reply.",
      [("people who reply may be different from those who don't", "")],
      "possible non-response bias"),
    Y("Place",
      mcq("m9u06s2t03", "Asking gym members about exercise habits of the town is …", [("biased", True, ""), ("fair", False, "")], "", "")),
    ER("Big but biased",
       "An online poll on a gaming site gets 50 000 votes on 'Should schools ban games?'.",
       ["huge sample, so it must be reliable"],
       0,
       "Size does not fix bias: voters are gamers who chose to take part, so they don't represent everyone.",
       [("large but unrepresentative → still biased", "")],
       "Find the first wrong line.", id="m9u06s2t04"),
    X("Thinking a big sample cannot be biased",
      "Representative matters more than size."),
    T("Real life",
      "Advertisers and news reports sometimes use biased samples or misleading graphs – always check how data was collected."),
    K("What to remember",
      "Bias: unrepresentative sample, leading questions, timing, non-response.",
      "Use fair sampling and neutral questions.",
      "Check graphs and claims for missing information.",
      "Big ≠ unbiased."),
    stops=[
        (0, mcq("m9u06s2k01", "Before you read on: the main problems are …", [("biased sample and leading question", True, ""), ("nothing", False, "")], "", "")),
        (4, mcq("m9u06s2k02", "'Don't you agree…?' is a …", [("leading question", True, ""), ("neutral question", False, "")], "", "")),
        (9, mcq("m9u06s2k03", "A cut-off vertical axis can be …", [("misleading", True, ""), ("always fine", False, "")], "", "")),
        (14, mcq("m9u06s2k04", "Quick check: 80 replies from 1000 letters risks …", [("non-response bias", True, ""), ("no bias", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u06s2r01", "Survey about reading habits in a library is …", [("biased", True, ""), ("unbiased", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r02", "Neutral question?", [("How many hours do you sleep?", True, ""), ("You sleep too little, right?", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r03", "Best to reduce bias?", [("random sample", True, ""), ("ask friends", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r04", "A traffic count only on Sunday is …", [("biased by timing", True, ""), ("fair", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r05", "'70% prefer X' without the sample size is …", [("possibly misleading", True, ""), ("always reliable", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r06", "A sample of 5 for a town of 20 000 is …", [("too small", True, ""), ("fine", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r07", "Asking only boys about the school canteen is …", [("biased", True, ""), ("stratified", False, "")], "", "", obj="O3"),
            mcq("m9u06s2r08", "Options 'good, very good, excellent' only are …", [("biased (no negative options)", True, ""), ("neutral", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            explain("m9u06s2p01", "A survey on healthy eating is done outside a fast-food restaurant. Give two reasons the results may be biased.", [("customers of fast food", ["fast.?food|customer|people who eat"]), ("place / time / not representative", ["place|time|represent|only"])], 2, "Most people there eat fast food, so they don't represent the town; the time and place also limit who is asked.", "", obj="O3"),
            explain("m9u06s2p02", "Rewrite 'Don't you think homework is too long?' as a neutral question.", [("neutral / options", ["how|what|about right|options|choose|\\?"])], 1, "e.g. 'How do you find the amount of homework: too little, about right, too much?'", "", obj="O3"),
            mcq("m9u06s2p03", "A graph shows sales 'doubling' but the axis runs from 900 to 1000. Is it fair?", [("No – the change is only about 5%", True, ""), ("Yes", False, "")], "", "", obj="O3"),
            explain("m9u06s2p04", "Explain why a phone-in poll on a radio show is likely to be biased.", [("self-selected / listeners only", ["listen|choose|self|strong views|only people"])], 1, "Only listeners who choose to call take part – often people with strong views – so they don't represent everyone.", "", obj="O3"),
            mcq("m9u06s2p05", "Which reduces non-response?", [("short questionnaire and reminders", True, ""), ("longer questionnaire", False, "")], "", "", obj="O3"),
            mcq("m9u06s2p06", "A pie chart of 'favourite subject' from 12 students is …", [("too small to generalise", True, ""), ("enough for the whole country", False, "")], "", "", obj="O3"),
            mcq("m9u06s2p07", "'Crime up 100%!' from 2 to 4 cases is …", [("misleading without the totals", True, ""), ("a huge rise", False, "")], "", "", obj="O3"),
            mcq("m9u06s2p08", "A fair way to choose 50 students for a canteen survey?", [("stratified random sample by year group", True, ""), ("the first 50 in the queue", False, "")], "", "", obj="O3"),
        ],
        "adv": [
            explain("m9u06s2a01", "* Advanced. Design an unbiased way to find the most popular lunch option among 900 students.", [("random/stratified sample", ["random|stratif"]), ("neutral question with options", ["neutral|options|list|choose"]), ("sensible size", ["\\d{2,}|size"])], 3, "Take a stratified random sample (e.g. 90 students, in proportion to each year), ask a neutral question listing all options, and collect on a normal school day.", "", diff="VH", obj="O3"),
            mcq("m9u06s2a02", "* Advanced. A sample of 1000 chosen at random vs 50 000 self-selected online. More reliable?", [("the random 1000", True, ""), ("the 50 000", False, "")], "", "", diff="H", obj="O3"),
            explain("m9u06s2a03", "* Advanced. Give one reason a statistic can be true but still misleading.", [("missing context / totals / scale", ["total|context|scale|axis|percentage|sample size|base"])], 1, "e.g. 'Sales doubled' is true but misleading if sales went from 1 to 2; context and totals matter.", "", diff="H", obj="O3"),
        ],
        "more": [
            mcq("m9u06s2m01", "Biased means …", [("leaning one way", True, ""), ("perfectly fair", False, "")], "", "", obj="O3"),
            mcq("m9u06s2m02", "Leading question example?", [("Isn't summer the best season?", True, ""), ("Which season do you like best?", False, "")], "", "", obj="O3"),
            mcq("m9u06s2m03", "Asking only adults about a children's park is …", [("biased", True, ""), ("fair", False, "")], "", "", obj="O3"),
            mcq("m9u06s2m04", "To reduce bias, samples should be …", [("random and large enough", True, ""), ("small and convenient", False, "")], "", "", obj="O3"),
            mcq("m9u06s2m05", "A graph axis starting at 50 may …", [("exaggerate differences", True, ""), ("hide nothing", False, "")], "", "", obj="O3"),
            mcq("m9u06s2m06", "Non-response bias happens when …", [("many people don't reply", True, ""), ("everyone replies", False, "")], "", "", obj="O3"),
        ],
    },
)

# ---- question pictures (Dec 2026): a population with a ringed sample, bars for the groups of a stratified sample, the
# graph or situation a bias question is about, and the thing being measured as a card (no picture marks the answer) ----
from maths_notes_v4.kit4 import add_figs
from maths_notes_v4.s8_u06 import POP, CARD
STRATA = lambda *g, note=None: dict({"kind": "bars", "rows": [{"label": l, "segs": [{"t": str(n), "w": n / max(x[1] for x in g) * 6, **({"c": i} if i else {})}]} for i, (l, n) in enumerate(g)]}, **({"note": note} if note else {}))
add_figs(NOTES, {
    "m9u06s1r01": CARD("ruler", "Measuring heights"), "m9u06s1r02": POP(), "m9u06s1r03": POP("800 people", "every 16th", 48, 3),
    "m9u06s1r04": STRATA(("Year 7", 200), ("Year 8", 250), ("Year 9", 150), note="sample of 60"), "m9u06s1r06": POP("population", "larger sample", 40, 16),
    "m9u06s1r07": {"kind": "sciCards", "cards": [{"icon": "ruler", "t": "height"}, {"icon": "", "t": "foot length"}]}, "m9u06s1r08": STRATA(("group A", 120), ("group B", 80)),
    "m9u06s1p01": STRATA(("day staff", 120), ("night staff", 80), note="sample of 25"), "m9u06s1p02": {"kind": "sciCards", "cards": [{"icon": "phone", "t": "screen time"}, {"icon": "bed", "t": "hours of sleep"}]},
    "m9u06s1p03": CARD("house", "Every 10th house on a street"), "m9u06s1p04": STRATA(("girls", 300), ("boys", 200)), "m9u06s1p05": CARD("hands", "Reaction times"),
    "m9u06s1p06": POP("population ?", "80 people (5%)", 40, 2), "m9u06s1p08": POP("1500 students", "sample", 50, 6), "m9u06s1a01": CARD("school", "Walking to school"),
    "m9u06s1a02": STRATA(("Year 9 in the sample", 18), ("whole sample", 50), note="270 Year 9s in the school"), "m9u06s1a03": {"kind": "sciCards", "cards": [{"icon": "phone", "t": "screen time"}, {"icon": "bed", "t": "sleep"}]},
    "m9u06s1m01": POP("everyone", "everyone", 30, 30), "m9u06s1m02": CARD("thermo", "Weather records online"), "m9u06s1m03": POP("500 people", "every 10th", 50, 5),
    "m9u06s1m04": CARD("school", "Asking friends nearby"), "m9u06s1m05": {"kind": "bars", "rows": [{"label": "300", "segs": [{"t": "20%", "w": 1, "c": 1}] + [{"t": "", "w": 1, "fill": "#fff"}] * 4}]},
    "m9u06s2r01": CARD("book", "A survey in a library"), "m9u06s2r04": CARD("bus", "Counting traffic on a Sunday"), "m9u06s2r06": POP("20 000 people", "5 people", 50, 1),
    "m9u06s2r07": CARD("school", "The school canteen"), "m9u06s2p01": CARD("", "A survey outside a fast-food restaurant"), "m9u06s2p02": CARD("book", "Homework"),
    "m9u06s2p03": {"kind": "barchart", "labels": ["2024", "2025"], "values": [940, 990], "ymin": 900, "ymax": 1000, "step": 20, "ylabel": "sales", "xlabel": "year"},
    "m9u06s2p04": CARD("phone", "A radio phone-in poll"), "m9u06s2p06": {"kind": "pie", "labels": ["maths", "science", "art"], "values": [5, 4, 3]},
    "m9u06s2p07": {"kind": "barchart", "labels": ["last year", "this year"], "values": [2, 4], "ymax": 5, "step": 1, "ylabel": "cases", "xlabel": ""},
    "m9u06s2p08": POP("all students", "50 students", 50, 10), "m9u06s2a01": POP("900 students", "sample", 50, 8), "m9u06s2a02": POP("population", "1000 at random", 50, 12),
    "m9u06s2m03": CARD("", "A children's park"), "m9u06s2m05": {"kind": "barchart", "labels": ["A", "B"], "values": [55, 60], "ymin": 50, "ymax": 62, "step": 2, "ylabel": "score", "xlabel": ""},
})
import re as _re


def _tpic(q):
    """Unit Test sampling questions: the population and its sample, or the groups of a proportional sample"""
    p = q["prompt"]
    m = _re.search(r"has (\d+) (boys|male) and (\d+) (girls|female)", p)
    if m: return STRATA((m[2], int(m[1])), (m[4], int(m[3])))
    m = _re.search(r"sample of (\d+) (?:[a-z ]+ )?from (?:a batch of |a population of |a list of )?(\d+)", p) or _re.search(r"sample of (\d+) students, .* school's (\d+)", p)
    if m: return POP(f"{m[2]}", f"sample of {m[1]}", 50, max(1, min(25, round(50 * int(m[1]) / int(m[2])))))
    m = _re.search(r"every (\d+)(?:th|st|nd|rd) (name|phone)", p)
    if m: return POP("the list", f"every {m[1]}th {m[2]}", 48, 4)
    m = _re.search(r"only (?:at a gym|people leaving a gym)|chosen at a youth club|live next to the road", p)
    if m: return CARD("", "Where the survey was done")
    from maths_notes_v4.pic_primary import BARS, S
    m = _re.search(r"has (\d+) households\. A researcher wants a (\d+)% sample", p)
    if m and 100 % int(m[2]) == 0 and 100 // int(m[2]) <= 10: k = 100 // int(m[2]); return BARS([{"label": "", "segs": [S(f"{m[2]}%", 1, 1)] + [S("", 1)] * (k - 1), "total": f"{m[1]} households"}])
    m = _re.search(r"posted to (\d+) homes and (\d+)% are returned", p)
    if m: return BARS([{"label": "", "segs": [S(f"{m[2]}% returned", int(m[2]), 1), S("", 100 - int(m[2]))], "total": f"{m[1]} homes"}])
    m = _re.search(r"makes (\d+) phones a day\. Every (\d+)(?:th|st|nd|rd) phone", p)
    if m: return POP(f"{m[1]} phones", f"every {m[2]}th phone", 48, 4)
    m = _re.search(r"Survey A asks (\d+) people and survey B asks (\d+) people", p)
    if m: v = [int(m[1]), int(m[2])]; st = 10 if max(v) <= 100 else 20 if max(v) <= 200 else 50; return {"kind": "barchart", "labels": ["survey A", "survey B"], "values": v, "ymax": -(-max(v) // st) * st, "step": st, "ylabel": "people asked"}
    m = _re.search(r"pilot survey asked (\d+) people; (\d+) gave unclear", p)
    if m: return BARS([{"label": "", "segs": [S(f"unclear {m[2]}", 2, 1), S("", 3)], "total": f"{m[1]} people"}])
    return None


test_pic = _tpic
