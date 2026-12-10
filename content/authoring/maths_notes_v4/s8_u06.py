# -*- coding: utf-8 -*-
"""Stage 8 · Unit 6 Collecting data – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 6.1 Data collection
# =====================================================================================================
NOTES[(6, "6.1")] = L(
    H("Is the canteen food healthy enough?",
      "The student council wants to know: **Do students eat enough fruit and vegetables at lunch, and does it differ between year groups?**",
      "What data would you collect, from whom, and how? Think about it before you read on."),
    R("Types of data",
      "Categorical (words), discrete (counted), continuous (measured).",
      qq=mcq("m8u06s1t01", "The number of vegetable portions a student eats is …", [("discrete", True, ""), ("continuous", False, ""), ("categorical", False, "")], "", "")),
    I("Linked questions",
      "A big question usually splits into smaller **linked questions**, each needing particular data:",
      table=[["Linked question", "Data", "Type", "Method"], ["How many portions does each student eat?", "count of portions", "discrete", "observation or questionnaire"], ["Which year group is the student in?", "year", "categorical", "questionnaire"], ["How much food is wasted?", "mass of leftovers (g)", "continuous", "measurement"]],
      then=["**Primary data** is collected by you (survey, observation, experiment); **secondary data** already exists (school records, websites)."]),
    I("Good questionnaires",
      "A good question is clear, not personal, not **leading** ('Don't you agree vegetables are boring?'), and has **response boxes** that cover every answer without overlapping.",
      table=[["Poor", "Better"], ["How much fruit do you eat? □ a little □ a lot", "Portions of fruit yesterday: □ 0 □ 1–2 □ 3–4 □ 5 or more"], ["You like salad, don't you? □ yes □ no", "How often do you choose salad? □ never □ 1–2 days a week □ 3–4 days □ every day"]],
      then=["Test the questionnaire on a few people first (a **pilot**) and improve it."]),
    Y("Response boxes",
      mcq("m8u06s1t02", "Which set of boxes for 'hours of sleep' is best?", [("< 6, 6 to < 8, 8 to < 10, 10 or more", True, "No gaps, no overlaps."), ("5–6, 6–7, 7–8", False, "Overlaps and gaps."), ("a little, a lot", False, "Vague.")], "", "")),
    M("How do I plan data collection?",
      "Split the main question into linked questions.",
      "For each, decide the data, its type, and primary or secondary source.",
      "Choose the method: questionnaire, observation, experiment or records.",
      "Design clear, unbiased questions with complete, non-overlapping options; pilot them."),
    W("Primary or secondary?",
      "For each: (a) rainfall in your town over 30 years (b) heights of students in your class.",
      [("(a) a weather service already has it", "secondary"), ("(b) measure them yourself", "primary")],
      "(a) secondary (b) primary"),
    W("Fixing a leading question",
      "Improve: 'Most people think our library is too small. Do you agree?'",
      [("it suggests the answer", "leading"), ("'How would you rate the library's size? □ too small □ about right □ too big'", "")],
      "a neutral question with balanced options"),
    W("Designing a data sheet",
      "Design a sheet to record lunch choices by year.",
      [("rows: Year 7, 8, 9", ""), ("columns: hot meal, sandwich, salad, packed lunch, tally, total", ""), ("leave space for tallies", "")],
      "a two-way tally table"),
    W("Continuous data groups",
      "Choose groups for the mass of food waste per plate (0 g to about 300 g).",
      [("0 ≤ m < 50, 50 ≤ m < 100, … 250 ≤ m < 300", "equal widths, no gaps")],
      "six groups of 50 g"),
    Y("Leading?",
      mcq("m8u06s1t03", "Which question is leading?", [("Don't you think homework is a waste of time?", True, ""), ("How many hours of homework did you do last week?", False, "")], "", "")),
    ER("Overlapping options",
       "Question: 'How old are you?' Options designed below.",
       ["□ 10–12 □ 12–14 □ 14–16", "These cover all students"],
       0,
       "A 12-year-old could tick two boxes, and 17-year-olds have none. Use 10–11, 12–13, 14–15, 16 or over.",
       [("□ 10–11 □ 12–13 □ 14–15 □ 16 or over", "")],
       "Find the first wrong line.", id="m8u06s1t04"),
    X("Vague options",
      "'Often' or 'a lot' mean different things to different people – use numbers."),
    T("Real life",
      "Governments run censuses; companies run customer surveys – both rely on well-designed questions."),
    K("What to remember",
      "Break a big question into linked questions.",
      "Decide data type and source (primary/secondary).",
      "Questions must be clear and not leading.",
      "Response boxes: complete, no overlaps; pilot first."),
    stops=[
        (0, mcq("m8u06s1k01", "Before you read on: which data would help answer the canteen question?", [("portions eaten AND year group for each student", True, ""), ("only the canteen menu", False, "")], "", "")),
        (4, mcq("m8u06s1k02", "Data you collect yourself is …", [("primary", True, ""), ("secondary", False, "")], "", "")),
        (9, mcq("m8u06s1k03", "Which is a problem with 'Do you eat a lot of fruit?'", [("'a lot' is vague", True, ""), ("it is too short", False, "")], "", "")),
        (14, mcq("m8u06s1k04", "Quick check: testing a questionnaire first is a …", [("pilot", True, ""), ("sample", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u06s1r01", "Temperatures from a weather website are …", [("secondary data", True, ""), ("primary data", False, "")], "", "", obj="O1"),
            grid("m8u06s1r02", "Data type?", ["categorical", "discrete", "continuous"], [("favourite subject", "categorical"), ("number of pets", "discrete"), ("time to run 1 km", "continuous")], "", "", obj="O1"),
            mcq("m8u06s1r03", "Which is the best method to find how far students travel to school?", [("questionnaire", True, ""), ("experiment", False, "")], "", "", obj="O1"),
            mcq("m8u06s1r04", "Which is a leading question?", [("Isn't football the best sport?", True, ""), ("What is your favourite sport?", False, "")], "", "", obj="O1"),
            mcq("m8u06s1r05", "Response boxes should …", [("cover all answers without overlapping", True, ""), ("overlap a little", False, "")], "", "", obj="O1"),
            mcq("m8u06s1r06", "Best method to find how long ice takes to melt?", [("experiment", True, ""), ("questionnaire", False, "")], "", "", obj="O1"),
            mcq("m8u06s1r07", "Which question is too personal for a school survey?", [("How much do your parents earn?", True, ""), ("How do you travel to school?", False, "")], "", "", obj="O1"),
            mcq("m8u06s1r08", "Mass of a school bag is …", [("continuous", True, ""), ("discrete", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            explain("m8u06s1p01", "Write two linked questions for: 'Do students who sleep more get better test results?'", [("sleep hours", ["sleep|hours"]), ("test score", ["test|score|mark|result"])], 2, "How many hours does each student sleep? What was each student's test score?", "", obj="O1"),
            explain("m8u06s1p02", "Improve this question: 'How much TV do you watch? □ 0–1 h □ 1–2 h □ 2–3 h'", [("no overlap", ["overlap|0 to < 1|<"]), ("open top box", ["or more|over|more than"])], 2, "Use □ less than 1 h □ 1 h to less than 2 h □ 2 h to less than 3 h □ 3 h or more.", "", obj="O1"),
            mcq("m8u06s1p03", "A disadvantage of secondary data is …", [("it may not match your question exactly", True, ""), ("it is always wrong", False, "")], "", "", obj="O1"),
            mcq("m8u06s1p04", "An advantage of primary data is …", [("you control what is collected", True, ""), ("it is always quicker", False, "")], "", "", obj="O1"),
            mcq("m8u06s1p05", "To compare reaction times of left- and right-handed students you need …", [("handedness (categorical) and reaction time (continuous)", True, ""), ("only reaction time", False, "")], "", "", obj="O1"),
            mcq("m8u06s1p06", "Groups for heights 140–180 cm: best?", [("140 ≤ h < 150, 150 ≤ h < 160, …", True, ""), ("140–150, 150–160, …", False, "")], "", "", obj="O1"),
            explain("m8u06s1p07", "Why pilot a questionnaire?", [("find confusing questions / problems", ["confus|problem|mistake|unclear|improve|test"])], 1, "To find questions that are unclear or have missing options and fix them before the real survey.", "", obj="O1"),
            mcq("m8u06s1p08", "Which question gives discrete data?", [("How many books did you read this month?", True, ""), ("How tall are you?", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m8u06s1a01", "* Advanced. Plan how to investigate 'Older students use their phones more.' Give the data, type, method and one possible problem.", [("age/year categorical or discrete", ["age|year"]), ("screen time continuous", ["time|hours|minutes"]), ("problem: honesty / estimates", ["honest|guess|estimat|accura|bias"])], 3, "Year group (categorical) and daily phone time in minutes (continuous) via a questionnaire or phone screen-time data; students may guess or under-report.", "", diff="VH", obj="O1"),
            mcq("m8u06s1a02", "* Advanced. Which is the most reliable source of daily phone time?", [("the phone's own screen-time report", True, ""), ("a guess from memory", False, "")], "", "", diff="H", obj="O1"),
            explain("m8u06s1a03", "* Advanced. Why might people answer a face-to-face survey differently from an anonymous one?", [("embarrass / want to look good / honesty", ["embarrass|look good|honest|judge|anonymous|private|truth"])], 1, "People may give the answer they think sounds best when someone is watching; anonymous surveys get more honest answers.", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m8u06s1m01", "School records are …", [("secondary", True, ""), ("primary", False, "")], "", "", obj="O1"),
            mcq("m8u06s1m02", "Eye colour is …", [("categorical", True, ""), ("discrete", False, "")], "", "", obj="O1"),
            mcq("m8u06s1m03", "Not leading:", [("How often do you exercise?", True, ""), ("You exercise enough, right?", False, "")], "", "", obj="O1"),
            mcq("m8u06s1m04", "Number of goals is …", [("discrete", True, ""), ("continuous", False, "")], "", "", obj="O1"),
            mcq("m8u06s1m05", "Overlapping boxes are …", [("a problem", True, ""), ("fine", False, "")], "", "", obj="O1"),
            mcq("m8u06s1m06", "Best to measure plant growth: …", [("experiment / measurement", True, ""), ("questionnaire", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 6.2 Sampling
# =====================================================================================================
NOTES[(6, "6.2")] = L(
    H("Asking the whole school?",
      "A school has **1200 students**. The council has one week to find out what students think of the canteen.",
      "Should they ask everyone? If not, how many, and how should they choose them? Think about it before you read on."),
    R("Population and sample",
      "The population is everyone you are interested in; a sample is the group you actually ask.",
      qq=mcq("m8u06s2t01", "For the canteen question, the population is …", [("all 1200 students", True, ""), ("the council", False, "")], "", "")),
    I("Sampling methods",
      table=[["Method", "How", "Strength", "Weakness"], ["simple random", "every member has an equal chance (random numbers)", "unbiased", "needs a full list"], ["systematic", "every k-th person on a list (e.g. every 20th)", "quick", "a pattern in the list can cause bias"], ["stratified", "sample each group in proportion (e.g. by year)", "represents every group", "more work"], ["convenience", "whoever is easiest to ask", "very quick", "often biased"]],
      then=["For 1200 students, a random or stratified sample of about 100 (≈ 8%) is sensible."]),
    I("Bias and sample size",
      "A sample is **biased** if some groups are more likely to be included than others – e.g. asking only students in the lunch queue misses those who bring packed lunches.",
      "A **larger** sample usually gives more reliable results, but takes more time and money. Too small (e.g. 10) can easily mislead."),
    Y("Method",
      mcq("m8u06s2t02", "Choosing every 12th name from the register is …", [("systematic sampling", True, ""), ("convenience sampling", False, ""), ("stratified sampling", False, "")], "", "")),
    M("How do I choose a good sample?",
      "Define the population clearly.",
      "Choose a sample size that balances reliability with time and cost.",
      "Choose a method that gives every member a fair chance (random, systematic or stratified).",
      "Check for bias: who might be left out?"),
    W("Stratified sample",
      "Years 7, 8, 9 have 400, 500, 300 students. Take a stratified sample of 60.",
      [("60 is 60/1200 = 1/20 of the school", ""), ("Y7: 400 ÷ 20 = 20; Y8: 25; Y9: 15", ""), ("check: 60", "")],
      "20, 25, 15"),
    W("Systematic sample",
      "Choose a systematic sample of 50 from 1200 names.",
      [("1200 ÷ 50 = 24", ""), ("pick a random start between 1 and 24, e.g. 7", ""), ("then 7, 31, 55, …", "every 24th")],
      "every 24th name from a random start"),
    W("Spotting bias",
      "To find how much exercise adults do, a student asks people leaving a gym. Comment.",
      [("gym users exercise more than average", ""), ("non-exercisers are missed", "")],
      "biased – results too high"),
    W("Sample size",
      "Two surveys of the same school: 15 students said 60% like the canteen; 120 students said 48%. Which do you trust more?",
      [("120 is a larger sample", "more reliable")],
      "the survey of 120"),
    Y("Stratified",
      num("m8u06s2t03", "A club has 90 adults and 30 juniors. A stratified sample of 20 – how many juniors?", 5, "Juniors are 1/4.", "5.")),
    ER("Convenience sample",
       "Plan: find the favourite sport of students in the school.",
       ["Ask the 30 students in the football club", "This is a fair sample"],
       1,
       "Football club members are likely to choose football – the sample is biased. Use a random or stratified sample of the whole school.",
       [("Use a random sample from the school register", "")],
       "Find the first wrong line.", id="m8u06s2t04"),
    X("Easy = fair?",
      "The easiest people to ask are often not representative."),
    T("Real life",
      "Opinion polls of about 1000 people, chosen carefully, can predict how millions will vote."),
    K("What to remember",
      "Random, systematic, stratified and convenience samples.",
      "Stratified: each group in proportion.",
      "Biased samples leave groups out.",
      "Bigger samples are more reliable but cost more."),
    stops=[
        (0, mcq("m8u06s2k01", "Before you read on: asking all 1200 in one week is …", [("possible but slow – a sample is more practical", True, ""), ("the only correct method", False, "")], "", "")),
        (4, mcq("m8u06s2k02", "Asking your friends is …", [("convenience sampling", True, ""), ("random sampling", False, "")], "", "")),
        (9, num("m8u06s2k03", "Stratified sample of 30 from 200 boys and 100 girls: boys?", 20, "", "20.")),
        (14, mcq("m8u06s2k04", "Quick check: a sample of 8 is …", [("likely to be unreliable", True, ""), ("very reliable", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u06s2r01", "Names drawn from a hat: …", [("simple random", True, ""), ("systematic", False, "")], "", "", obj="O2"),
            mcq("m8u06s2r02", "Every 5th customer: …", [("systematic", True, ""), ("stratified", False, "")], "", "", obj="O2"),
            mcq("m8u06s2r03", "Sampling each year group in proportion: …", [("stratified", True, ""), ("convenience", False, "")], "", "", obj="O2"),
            num("m8u06s2r04", "Systematic sample of 40 from 800: every ?th", 20, "", "20.", obj="O2"),
            num("m8u06s2r05", "Stratified 50 from 300 men and 200 women: women?", 20, "", "20.", obj="O2"),
            mcq("m8u06s2r06", "Asking only people at a bus stop about transport is …", [("biased", True, ""), ("unbiased", False, "")], "", "", obj="O2"),
            mcq("m8u06s2r07", "A larger sample is generally …", [("more reliable", True, ""), ("less reliable", False, "")], "", "", obj="O2"),
            mcq("m8u06s2r08", "Simple random sampling needs …", [("a list of the whole population", True, ""), ("only volunteers", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m8u06s2p01", "School: Y7 240, Y8 200, Y9 160. Stratified sample of 45: Y8?", 15, "45/600 = 3/40.", "15.", obj="O2"),
            explain("m8u06s2p02", "Give one advantage and one disadvantage of a systematic sample.", [("quick / easy", ["quick|easy|simple"]), ("pattern / bias", ["pattern|order|bias"])], 2, "Quick and easy to do; but if the list has a pattern (e.g. every 10th is a team captain) it can be biased.", "", obj="O2"),
            mcq("m8u06s2p03", "A website poll gets 5000 answers. Why may it still be biased?", [("only interested visitors answer", True, ""), ("5000 is too small", False, "")], "", "", obj="O2"),
            num("m8u06s2p04", "A factory makes 2400 phones a day and tests every 60th. How many are tested?", 40, "", "40.", obj="O2"),
            explain("m8u06s2p05", "Why is a stratified sample useful when groups differ a lot?", [("every group represented in proportion", ["every group|each group|proportion|represent"])], 1, "It makes sure each group is represented in the right proportion, so no group is over- or under-represented.", "", obj="O2"),
            mcq("m8u06s2p06", "Which sample is best for 'average height of Year 8'?", [("40 Year 8 students chosen at random", True, ""), ("the Year 8 basketball team", False, ""), ("5 friends", False, "")], "", "", obj="O2"),
            num("m8u06s2p07", "In a random sample of 80 students, 28 walk. Estimate the number who walk in a school of 1200.", 420, "", "420.", obj="O2"),
            mcq("m8u06s2p08", "Main reason to use a sample rather than the whole population?", [("saves time and money", True, ""), ("always more accurate", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m8u06s2a01", "* Advanced. Stratified sample: 18 of the sample are from Y7, which has 270 students. Sample fraction 1/15. Total sample if the school has 1050?", 70, "", "1050 ÷ 15 = 70.", diff="H", obj="O2"),
            explain("m8u06s2a02", "* Advanced. Describe how to take a random sample of 50 from 1200 students using a calculator.", [("number students 1–1200", ["number|list"]), ("random number generator, ignore repeats", ["random|ran#|rand"])], 2, "Give every student a number 1–1200; use the calculator's random number function to generate numbers, ignoring repeats, until you have 50.", "", diff="H", obj="O2"),
            mcq("m8u06s2a03", "* Advanced. A sample of 100 from a town of 50 000 is …", [("small but can be useful if random", True, ""), ("useless", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            mcq("m8u06s2m01", "Easiest people to ask: …", [("convenience", True, ""), ("random", False, "")], "", "", obj="O2"),
            num("m8u06s2m02", "Systematic 25 from 500: every ?th", 20, "", "20.", obj="O2"),
            num("m8u06s2m03", "Stratified 10 from 60 boys and 40 girls: girls?", 4, "", "4.", obj="O2"),
            mcq("m8u06s2m04", "Random means …", [("equal chance for everyone", True, ""), ("easy to ask", False, "")], "", "", obj="O2"),
            mcq("m8u06s2m05", "Asking gym members about exercise is …", [("biased", True, ""), ("fair", False, "")], "", "", obj="O2"),
            mcq("m8u06s2m06", "More reliable: 50 or 500 random?", [("500", True, ""), ("50", False, "")], "", "", obj="O2"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): a population with a ringed sample; bars for the group sizes in a stratified sample; a double
# number line from the sample to the population; the thing being measured (thermometer, ruler, ball, plant) as a card.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs


def POP(pop="population", sample="sample", n=40, k=8):
    return {"kind": "popsample", "pop": pop, "sample": sample, "n": n, "k": k}


def CARD(icon, t):
    return {"kind": "sciCards", "cards": [{"icon": icon, "t": t}]}


def GROUPS(pairs, note=None):
    f = {"kind": "bars", "rows": [{"label": lab, "segs": [{"t": str(v), "w": v}]} for lab, v in pairs]}
    if note: f["note"] = note
    return f


def SCALEUP(k, n, N, what):
    z = "" if n / N < 0.15 else "0"   # the 0 label would sit on the sample's label
    return {"kind": "dnl", "max": N * 1.08, "top": [[0, z], [n, str(n)], [N, str(N)]], "bot": [[0, z], [n, f"{k} {what}"], [N, "?"]], "names": ["people", what]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.search(r"Stratified (\d+) from (\d+) (\w+) and (\d+) (\w+)", p)
    if m: return GROUPS([(m[3], int(m[2])), (m[5], int(m[4]))], f"sample of {m[1]}")
    m = _re.search(r"random sample of (\d+) (?:students|adults)[^.]*?, (\d+) (\w+)\. Estimate .*? (\d+)", p) or _re.search(r"random sample of (\d+) \w+ in a town of (\d+) adults found that (\d+) (\w+)", p)
    if m and len(m.groups()) == 4 and m[4].isdigit(): return SCALEUP(int(m[2]), int(m[1]), int(m[4]), m[3])
    if _re.search(r"(?:Names drawn|Random means|random sampling|larger sample|More reliable|sample is best|rather than the whole|sample of 100 from a town|random sample of 50 from 1200)", p): return POP()
    return None


add_figs(NOTES, {
    "m8u06s1r01": CARD("thermo", "Temperatures from a weather website"), "m8u06s1r03": CARD("bus", "Travelling to school"), "m8u06s1r06": CARD("ice", "Ice melting"),
    "m8u06s1p05": CARD("hands", "Reaction times"), "m8u06s1p06": CARD("ruler", "Heights from 140 cm to 180 cm"), "m8u06s1m01": CARD("school", "School records"),
    "m8u06s1m04": CARD("football", "Goals in a match"), "m8u06s1m06": CARD("plant", "Plant growth"), "m8u06s1a02": CARD("phone", "Daily phone time"),
    "m8u06s1a01": CARD("phone", "Phone use by age"), "m8u06s1p01": {"kind": "sciCards", "cards": [{"icon": "bed", "t": "hours of sleep"}, {"icon": "school", "t": "test results"}]},
    "m8u06s1r08": CARD("scales", "Mass of a school bag"), "m8u06s1p08": CARD("book", "Survey questions"),
    "m8u06s2r03": GROUPS([("Year 7", 240), ("Year 8", 200), ("Year 9", 160)]), "m8u06s2p01": GROUPS([("Y7", 240), ("Y8", 200), ("Y9", 160)], "sample of 45"),
    "m8u06s2r05": GROUPS([("men", 300), ("women", 200)], "sample of 50"), "m8u06s2r06": CARD("bus", "People at a bus stop"), "m8u06s2p03": CARD("laptop", "A website poll"),
    "m8u06s2p04": CARD("factory", "2400 phones a day; every 60th tested"), "m8u06s2p07": SCALEUP(28, 80, 1200, "walk"), "m8u06s2a01": GROUPS([("Year 7", 270)], "sample fraction 1/15"),
    "m8u06s2m03": GROUPS([("boys", 60), ("girls", 40)], "sample of 10"), "m8u06s2m05": CARD("track", "Gym members"), "m8u06s2p02": POP(), "m8u06s2p05": GROUPS([("group A", 300), ("group B", 100)]),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    r = _pic(q)
    if r is not None: return r
    m = _re.search(r"has (\d+) boys and (\d+) girls\. A sample of (\d+)", p) or _re.search(r"has (\d+) junior and (\d+) senior members\. Complete the proportional sample of (\d+)", p)
    if m: return GROUPS([("boys" if "boys" in p else "junior", int(m[1])), ("girls" if "girls" in p else "senior", int(m[2]))], f"sample of {m[3]}")
    m = _re.search(r"random sample of (\d+) adults in a town of (\d+) adults found that (\d+) (\w+)", p)
    if m: return SCALEUP(int(m[3]), int(m[1]), int(m[2]), m[4])
    m = _re.search(r"random sample of (\d+) students, (\d+) (\w+ \w+)\. Estimate how many of the (\d+)", p)
    if m: return SCALEUP(int(m[2]), int(m[1]), int(m[4]), m[3])
    m = _re.search(r"A sample of (\d+) is taken from a population of (\d+)", p)
    if m: return POP(f"{m[2]} people", f"{m[1]} sampled")
    m = _re.search(r"A club has (\d+) members\. A (\d+)% sample", p)
    if m: return {"kind": "dnl", "max": 108, "top": [[0, "0%"], [int(m[2]), f"{m[2]}%"], [100, "100%"]], "bot": [[0, "0"], [int(m[2]), "?"], [100, m[1]]], "names": ["percent", "members"]}
    m = _re.search(r"(\d+) students were asked .*?(\d+)% walk", p)
    if m: return {"kind": "dnl", "max": 108, "top": [[0, "0%"], [int(m[2]), f"{m[2]}%"], [100, "100%"]], "bot": [[0, "0"], [int(m[2]), "?"], [100, m[1]]], "names": ["percent", "students"]}
    m = _re.search(r"A survey of (\d+) people found (\d+) like (\w+)\. What percentage", p)
    if m: n, k = int(m[1]), int(m[2]); return {"kind": "dnl", "max": n * 1.08, "top": [[0, "0"], [k, f"{k} like {m[3]}"], [n, f"{n} people"]], "bot": [[0, "0%"], [k, "?"], [n, "100%"]], "names": ["people", "percent"]}
    m = _re.search(r"(\d+) people chose (\w+) and (\d+) chose (\w+)", p)
    if m: return GROUPS([(m[2], int(m[1])), (m[4], int(m[3]))])
    if "only on a school bus" in p: return CARD("bus", "A survey on a school bus")
    m = _re.search(r"Heights \(cm\) collected in a survey: ([\d, ]+)\.", p)
    if m: return CARD("ruler", "Heights: " + m[1])
    return None


test_pic = _tpic
