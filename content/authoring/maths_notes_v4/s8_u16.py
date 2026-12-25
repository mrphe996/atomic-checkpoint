# -*- coding: utf-8 -*-
"""Stage 8 · Unit 16 Interpreting and discussing results – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
BAR = lambda labels, values, ymax, step, ylabel, **k: dict({"kind": "barchart", "labels": labels, "values": values, "ymax": ymax, "step": step, "ylabel": ylabel}, **k)
PIE = lambda labels, values, **k: dict({"kind": "pie", "labels": labels, "values": values}, **k)
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)
SL = lambda stems, right, key: {"kind": "stemleaf", "stems": stems, "right": right, "key": key}

# =====================================================================================================
# 16.1 Frequency diagrams
# =====================================================================================================
NOTES[(16, "16.1")] = L(
    H("Sleep survey",
      "A class records how long each student slept last night, to the nearest minute. The times range from 5 h 40 min to 10 h 10 min.",
      "A bar for every possible time would be useless. How could you show the pattern? Think about it before you read on."),
    R("Discrete and continuous",
      "Discrete data is counted (number of pets); continuous data is measured (time, mass).",
      qq=mcq("m8u16s1t01", "Height of a plant is …", [("continuous", True, ""), ("discrete", False, "")], "", "")),
    I("Grouping data",
      "Put data into **classes** with **equal class intervals**.",
      "Discrete: 0–4, 5–9, 10–14 … (no gaps, no overlaps between whole numbers).",
      "Continuous: use inequalities so every value fits exactly one class: **6 ≤ t < 7**, 7 ≤ t < 8 …",
      table=[["Sleep t (hours)", "Frequency"], ["5 ≤ t < 6", "2"], ["6 ≤ t < 7", "5"], ["7 ≤ t < 8", "9"], ["8 ≤ t < 9", "8"], ["9 ≤ t < 10", "4"], ["10 ≤ t < 11", "2"]]),
    I("Frequency diagrams",
      "For discrete grouped data, draw a bar chart with **gaps** and a label for each group.",
      "For continuous data, draw a **frequency diagram**: bars with **no gaps**, and a continuous scale on the horizontal axis.",
      "Label both axes and give a title.",
      fig=BAR(["5–6", "6–7", "7–8", "8–9", "9–10", "10–11"], [2, 5, 9, 8, 4, 2], 10, 2, "Frequency")),
    Y("Which class?",
      mcq("m8u16s1t02", "A time of exactly 7 hours goes in …", [("7 ≤ t < 8", True, ""), ("6 ≤ t < 7", False, "")], "", "")),
    M("How do I draw a frequency diagram?",
      "Choose equal class intervals that cover all the data.",
      "Tally the data into a frequency table.",
      "Draw bars: gaps for discrete data, no gaps for continuous data.",
      "Label axes, give a title, and use a continuous scale for measurements."),
    W("Modal class and total",
      "Use the sleep table. Modal class and number of students?",
      [("highest frequency: 9", "7 ≤ t < 8"), ("total: 2 + 5 + 9 + 8 + 4 + 2 = 30", "")],
      "7 ≤ t < 8; 30"),
    W("Fraction",
      "What fraction slept at least 9 hours?",
      [("4 + 2 = 6", ""), ("6/30 = 1/5", "")],
      "1/5"),
    W("Choosing classes",
      "Masses from 41 kg to 78 kg. Suggest classes of width 10.",
      [("40 ≤ m < 50, 50 ≤ m < 60, 60 ≤ m < 70, 70 ≤ m < 80", "covers all, equal widths")],
      "4 classes of width 10"),
    W("Discrete groups",
      "Goals scored per match: 0–2, 3–5, 6–8. Draw with gaps?",
      [("yes – discrete data", "")],
      "bar chart with gaps"),
    Y("Total",
      num("m8u16s1t03", "Frequencies 3, 7, 12, 6, 2. Total?", 30, "", "30.")),
    ER("Overlapping classes",
       "Classes for heights: 140–150, 150–160, 160–170.",
       ["a height of 150 cm goes in both 140–150 and 150–160"],
       0,
       "Use inequalities so classes don't overlap: 140 ≤ h < 150, 150 ≤ h < 160 …",
       [("150 ≤ h < 160 holds 150 cm", "")],
       "Find the first wrong line.", id="m8u16s1t04"),
    X("Overlapping or unequal classes",
      "Each value must fit exactly one class; keep widths equal."),
    T("Real life",
      "Doctors group birth weights and scientists group reaction times to see patterns."),
    K("What to remember",
      "Equal class intervals, no overlaps.",
      "Continuous: inequalities like 6 ≤ t < 7.",
      "Continuous → no gaps between bars; discrete → gaps.",
      "Modal class = highest frequency."),
    stops=[
        (0, mcq("m8u16s1k01", "Before you go on: best idea?", [("group the times into classes", True, ""), ("one bar per minute", False, "")], "", "")),
        (4, mcq("m8u16s1k02", "Mass is …", [("continuous", True, ""), ("discrete", False, "")], "", "")),
        (9, mcq("m8u16s1k03", "Bars for continuous data have …", [("no gaps", True, ""), ("gaps", False, "")], "", "")),
        (14, num("m8u16s1k04", "Quick check: frequencies 4, 9, 2. Modal class frequency?", 9, "", "9.")),
    ],
    practice={
        "req": [
            mcq("m8u16s1r01", "Number of siblings is …", [("discrete", True, ""), ("continuous", False, "")], "", "", obj="O1"),
            mcq("m8u16s1r02", "Time to run 100 m is …", [("continuous", True, ""), ("discrete", False, "")], "", "", obj="O1"),
            mcq("m8u16s1r03", "12.0 s goes in …", [("12 ≤ t < 13", True, ""), ("11 ≤ t < 12", False, "")], "", "", obj="O1"),
            num("m8u16s1r04", "Class 20 ≤ m < 30 has width …", 10, "", "10.", obj="O1"),
            num("m8u16s1r05", "Frequencies 5, 8, 11, 4. Total?", 28, "", "28.", obj="O1"),
            mcq("m8u16s1r06", "Frequencies 5, 8, 11, 4 for classes A–D. Modal class?", [("C", True, ""), ("D", False, "")], "", "", obj="O1"),
            mcq("m8u16s1r07", "Which classes are suitable?", [("0–9, 10–19, 20–29", True, ""), ("0–10, 10–20, 20–30", False, "Overlap.")], "", "", obj="O1"),
            num("m8u16s1r08", "In the sleep table, how many slept less than 7 h?", 7, "", "7.", obj="O1"),
        ],
        "prac": [
            num("m8u16s1p01", "Sleep table: percentage with 8 ≤ t < 9?", 26.67, "8/30.", "≈ 26.7%.", tol=0.05, obj="O1"),
            mcq("m8u16s1p02", "Which is NOT a good choice for times 31–68 s?", [("30–40, 40–60, 60–70", True, "Unequal widths and overlaps."), ("30 ≤ t < 40 … 60 ≤ t < 70", False, "")], "", "", obj="O1"),
            explain("m8u16s1p03", "Why are there no gaps between the bars of a frequency diagram for continuous data?", [("values continue / no gaps in data", ["continuous|any value|in between|no gaps|join"])], 1, "Continuous data can take any value, so the classes join with no gaps between them.", "", obj="O1"),
            num("m8u16s1p04", "Data: 12, 18, 25, 27, 31, 33, 34, 40. How many in 30 ≤ x < 40?", 3, "", "3.", obj="O1"),
            num("m8u16s1p05", "Frequencies 6, 14, x, 5 total 40. x?", 15, "", "15.", obj="O1"),
            mcq("m8u16s1p06", "A bar chart of shoe sizes (whole sizes) should have …", [("gaps", True, ""), ("no gaps", False, "")], "", "", obj="O1"),
            num("m8u16s1p07", "Sleep table: fraction with fewer than 6 h? Give as a decimal (3 d.p.).", 0.067, "2/30.", "0.067.", tol=0.0005, obj="O1"),
            mcq("m8u16s1p08", "Most useful number of classes for 30 data values?", [("about 5–8", True, ""), ("30", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m8u16s1a01", "* Advanced. A student says 'from the grouped table, the longest sleep was 11 hours'. Is this right? Explain.", [("no / can't know exact", ["\\bno\\b|not|can't|cannot|only know"]), ("less than 11 / in class", ["less than|class|between|10"])], 2, "No – you only know it was in the class 10 ≤ t < 11, so it was less than 11 hours; the exact value is lost.", "", diff="H", obj="O1"),
            num("m8u16s1a02", "* Advanced. Estimate the mean sleep from the table using midpoints (2 d.p.).", 7.93, "Σ f × midpoint ÷ 30 = 238/30.", "≈ 7.93 h.", tol=0.01, diff="VH", obj="O1"),
            mcq("m8u16s1a03", "* Advanced. Grouping data …", [("loses the exact values", True, ""), ("makes the data more accurate", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m8u16s1m01", "Temperature is …", [("continuous", True, ""), ("discrete", False, "")], "", "", obj="O1"),
            mcq("m8u16s1m02", "Number of goals is …", [("discrete", True, ""), ("continuous", False, "")], "", "", obj="O1"),
            num("m8u16s1m03", "Width of 5 ≤ x < 10?", 5, "", "5.", obj="O1"),
            num("m8u16s1m04", "Frequencies 2, 3, 4. Total?", 9, "", "9.", obj="O1"),
            mcq("m8u16s1m05", "25 goes in …", [("20 ≤ x < 30", True, ""), ("10 ≤ x < 20", False, "")], "", "", obj="O1"),
            mcq("m8u16s1m06", "Bars for discrete data …", [("have gaps", True, ""), ("touch", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 16.2 Time series graphs
# =====================================================================================================
NOTES[(16, "16.2")] = L(
    H("Phone battery",
      "Mia's phone app records the battery level every hour from 8 am to 2 pm: 100%, 88%, 75%, 66%, 52%, 40%, 31%.",
      "Is the battery running down steadily? When might it reach 0%? Think about it before you read on."),
    R("Line graphs",
      "Plot points and join them with straight lines.",
      qq=mcq("m8u16s2t01", "Time is plotted on …", [("the horizontal axis", True, ""), ("the vertical axis", False, "")], "", "")),
    I("Time series graphs",
      "A **time series graph** plots a quantity at **regular time intervals** and joins the points with straight lines. Time goes on the horizontal axis.",
      "It shows the **trend** – the general direction of change (up, down, steady, seasonal).",
      fig=LG({"min": 8, "max": 14, "step": 1, "label": "Time (hour)"}, {"min": 0, "max": 100, "step": 20, "label": "Battery (%)"}, [{"pts": [[8, 100], [9, 88], [10, 75], [11, 66], [12, 52], [13, 40], [14, 31]]}])),
    I("Reading and predicting",
      "The battery falls by about 11–13% per hour: a **downward trend**.",
      "Points between plotted times are **estimates** (the lines are a guide). Continuing the trend predicts about 0% around 4–5 pm – but predictions far ahead are less reliable."),
    Y("Trend",
      mcq("m8u16s2t02", "Monthly ice-cream sales rise in summer and fall in winter each year. Trend?", [("seasonal pattern", True, ""), ("steady", False, "")], "", "")),
    M("How do I draw and interpret a time series graph?",
      "Put time on the horizontal axis with equal steps.",
      "Choose a vertical scale that fits the data.",
      "Plot each point accurately and join with straight lines.",
      "Describe the trend; use the graph for estimates with care."),
    W("Biggest change",
      "Battery data: in which hour did it drop most?",
      [("drops: 12, 13, 9, 14, 12, 9", ""), ("largest: 14 (11 am–12 pm)", "")],
      "11 am to 12 pm"),
    W("Estimating",
      "Estimate the battery at 10:30 am.",
      [("halfway between 75 and 66", ""), ("≈ 70.5%", "")],
      "about 70%"),
    W("Comparing two series",
      "Two towns' temperatures are plotted on the same axes. How do you compare?",
      [("compare the trends and the gaps between the lines", "")],
      "compare trends and differences"),
    W("Misleading scale",
      "A graph's vertical axis starts at 60% instead of 0%.",
      [("small changes look huge", "check the scale")],
      "it exaggerates changes"),
    Y("Rate",
      num("m8u16s2t03", "From 8 am to 2 pm the battery fell from 100% to 31%. Mean fall per hour?", 11.5, "", "69 ÷ 6.")),
    ER("Wrong axis",
       "A pupil draws the battery graph.",
       ["battery % on the horizontal axis, time on the vertical"],
       0,
       "Time always goes on the horizontal axis in a time series graph.",
       [("time horizontal, battery vertical", "")],
       "Find the first wrong line.", id="m8u16s2t04"),
    X("Time on the wrong axis",
      "Time is always horizontal."),
    T("Real life",
      "Share prices, CO₂ levels and population growth are tracked with time series graphs."),
    K("What to remember",
      "Regular time intervals on the horizontal axis.",
      "Join points with straight lines.",
      "Describe the trend.",
      "In-between and future values are estimates."),
    stops=[
        (0, mcq("m8u16s2k01", "A phone records its battery level every hour from 8 am to 2 pm: 100%, 88%, 75%, 66%, 52%, 40% and 31%. Is the battery running down roughly steadily?", [("Yes – about 11–13% an hour", True, ""), ("No – it speeds up a lot", False, "The falls are 12, 13, 9, 14, 12 and 9. Do they get bigger and bigger?")], "How much does the level fall in each hour?", "It falls by 12, 13, 9, 14, 12 and 9. These numbers are close together, so the fall is roughly steady.")),
        (4, mcq("m8u16s2k02", "The battery's trend is …", [("downward", True, ""), ("upward", False, "")], "", "")),
        (9, num("m8u16s2k03", "A phone battery is at 40% at 1 pm and at 31% at 2 pm. By how many percent (%) does it drop in this hour?", 9, "Take the second value away from the first one.", "40 − 31 = 9, so 9%.")),
        (14, mcq("m8u16s2k04", "Quick check: a prediction 3 days ahead is …", [("less reliable", True, ""), ("certain", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u16s2r01", "Points on a time series graph are joined by …", [("straight lines", True, ""), ("a smooth curve always", False, "")], "", "", obj="O2"),
            num("m8u16s2r02", "Values 20, 24, 28, 32. Next value if trend continues?", 36, "", "36.", obj="O2"),
            mcq("m8u16s2r03", "Values 50, 45, 41, 38. Trend?", [("decreasing", True, ""), ("increasing", False, "")], "", "", obj="O2"),
            num("m8u16s2r04", "Battery at 12 pm?", 52, "", "52.", obj="O2"),
            num("m8u16s2r05", "Battery change 8 am–10 am?", 25, "", "25.", obj="O2"),
            mcq("m8u16s2r06", "Time intervals should be …", [("equal", True, ""), ("any", False, "")], "", "", obj="O2"),
            num("m8u16s2r07", "Estimate halfway between readings 40 and 31.", 35.5, "", "35.5.", obj="O2"),
            mcq("m8u16s2r08", "Data good for a time series graph?", [("daily rainfall for a month", True, ""), ("favourite colours", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m8u16s2p01", "Sales Q1–Q4: 120, 180, 240, 150. Biggest rise between quarters?", 60, "", "60.", obj="O2"),
            mcq("m8u16s2p02", "A car's value: 25 000, 21 000, 18 000, 15 500. Trend?", [("decreasing, more slowly", True, ""), ("increasing", False, "")], "", "", obj="O2"),
            explain("m8u16s2p03", "Why can a time series graph with a vertical axis starting at 90 be misleading?", [("exaggerates / small changes look big", ["exaggerat|look bigger|small change|huge|misleading|zero"])], 1, "Cutting off the bottom of the scale makes small changes look much bigger than they are.", "", obj="O2"),
            num("m8u16s2p04", "Temperatures at 6, 9, 12, 15 h: 14, 19, 25, 22 °C. Estimate at 13.5 h.", 23.5, "", "23.5.", obj="O2"),
            mcq("m8u16s2p05", "Using Question 4, when was it warmest of the readings?", [("12 h", True, ""), ("15 h", False, "")], "", "", obj="O2"),
            num("m8u16s2p06", "Population 2000: 8.0 m, 2010: 8.6 m, 2020: 9.2 m. Predict 2030 (m).", 9.8, "", "9.8.", obj="O2"),
            mcq("m8u16s2p07", "The prediction in Question 6 assumes …", [("the trend continues", True, ""), ("nothing", False, "")], "", "", obj="O2"),
            num("m8u16s2p08", "Battery: mean fall per hour from 10 am to 1 pm?", 35 / 3, "35 ÷ 3.", "≈ 11.67.", tol=0.01, obj="O2"),
        ],
        "adv": [
            explain("m8u16s2a01", "* Advanced. Describe the trend in monthly heating bills over two years.", [("seasonal / high in winter low in summer", ["season|winter|summer|repeat|cold"])], 1, "A seasonal pattern: high in the winter months, low in the summer, repeating each year.", "", diff="H", obj="O2"),
            num("m8u16s2a02", "* Advanced. If the battery keeps falling 11.5% per hour after 2 pm (31%), at what time (hours after 2 pm, 1 d.p.) does it reach 0%?", 2.7, "31 ÷ 11.5.", "≈ 2.7 h.", tol=0.05, diff="H", obj="O2"),
            mcq("m8u16s2a03", "* Advanced. Why are lines between points only estimates?", [("no data was recorded between them", True, ""), ("the axes are wrong", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            mcq("m8u16s2m01", "Time goes on …", [("x-axis", True, ""), ("y-axis", False, "")], "", "", obj="O2"),
            num("m8u16s2m02", "5, 10, 15, 20, next?", 25, "", "25.", obj="O2"),
            mcq("m8u16s2m03", "10, 9, 9, 10, 10. Trend?", [("roughly steady", True, ""), ("rising fast", False, "")], "", "", obj="O2"),
            num("m8u16s2m04", "Battery at 9 am?", 88, "", "88.", obj="O2"),
            num("m8u16s2m05", "Halfway between 60 and 70?", 65, "", "65.", obj="O2"),
            mcq("m8u16s2m06", "A trend is …", [("the general direction", True, ""), ("the biggest value", False, "")], "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 16.3 Stem-and-leaf diagrams
# =====================================================================================================
NOTES[(16, "16.3")] = L(
    H("Reaction times",
      "Fifteen students test their reaction times (hundredths of a second): 24, 31, 19, 27, 35, 22, 28, 41, 26, 33, 29, 18, 37, 25, 30.",
      "How could you show all the values in order and still see the shape? Think about it before you read on."),
    R("Averages",
      "Median = middle value in order; range = largest − smallest.",
      qq=num("m8u16s3t01", "Range of 18 and 41?", 23, "", "23.")),
    I("Stem-and-leaf diagrams",
      "Split each number into a **stem** (tens) and a **leaf** (units). Write leaves **in order**, lined up, and give a **key**.",
      "It keeps every value AND shows the shape like a bar chart on its side.",
      fig=SL([1, 2, 3, 4], [[8, 9], [2, 4, 5, 6, 7, 8, 9], [0, 1, 3, 5, 7], [1]], "Key: 2 | 4 means 24")),
    I("Reading statistics",
      "15 values → median is the 8th: **28**. Mode: none here. Range: 41 − 18 = **23**.",
      "Mean = sum ÷ 15 = 425 ÷ 15 ≈ 28.3."),
    Y("Read a value",
      num("m8u16s3t02", "In the diagram, how many students had times from 30 to 39?", 5, "", "5.")),
    M("How do I draw and use a stem-and-leaf diagram?",
      "Choose stems (often tens) and write them in a column.",
      "Write each leaf next to its stem, then reorder so leaves are in order.",
      "Line the leaves up and add a key.",
      "Read off median (count), mode, range."),
    W("Ordering",
      "Draw for: 52, 47, 61, 55, 49, 58, 63, 50.",
      [("4 | 7 9", ""), ("5 | 0 2 5 8", ""), ("6 | 1 3", ""), ("key: 5 | 2 means 52", "")],
      "ordered diagram with key"),
    W("Median (even count)",
      "Median of the 8 values above.",
      [("4th and 5th: 52 and 55", ""), ("(52 + 55) ÷ 2 = 53.5", "")],
      "53.5"),
    W("Decimals",
      "Key 3 | 4 means 3.4 kg. Leaves 3 | 1 4 4 8. Values?",
      [("3.1, 3.4, 3.4, 3.8", "")],
      "3.1, 3.4, 3.4, 3.8"),
    W("Mode",
      "Mode of 3.1, 3.4, 3.4, 3.8?",
      [("3.4 appears twice", "")],
      "3.4 kg"),
    Y("Median",
      num("m8u16s3t03", "Stem-and-leaf 1 | 2 5 7, 2 | 0 3 (key 1 | 2 = 12). Median?", 17, "5 values.", "17.")),
    ER("No key, unordered",
       "Draw: 34, 31, 38.",
       ["3 | 4 1 8"],
       0,
       "Order the leaves and add a key: 3 | 1 4 8, key 3 | 1 means 31.",
       [("3 | 1 4 8", ""), ("key: 3 | 1 means 31", "")],
       "Find the first wrong line.", id="m8u16s3t04"),
    X("No key or leaves out of order",
      "Without a key, 3 | 4 could mean 34, 3.4 or 340."),
    T("Real life",
      "Sports analysts and doctors use stem-and-leaf diagrams for small data sets because no values are lost."),
    K("What to remember",
      "Stem = leading digit(s), leaf = last digit.",
      "Leaves in order and lined up.",
      "Always give a key.",
      "Find median, mode and range directly."),
    stops=[
        (0, mcq("m8u16s3k01", "Before you go on: a diagram that keeps all values in order?", [("a stem-and-leaf diagram", True, ""), ("a pie chart", False, "")], "", "")),
        (4, num("m8u16s3k02", "The stem-and-leaf diagram shows 15 reaction times. What is the median?", 28, "The middle one of 15 values is the 8th.", "18, 19, 22, 24, 25, 26, 27, 28: the 8th value is 28.", errs=[(8, "That is only the leaf. Read the stem, too."), (29.5, "That is halfway between the smallest and the largest. Find the value in the middle of the list.")], fig={'kind': 'stemleaf', 'stems': [1, 2, 3, 4], 'right': [[8, 9], [2, 4, 5, 6, 7, 8, 9], [0, 1, 3, 5, 7], [1]], 'key': 'Key: 2 | 4 means 24'})),
        (9, num("m8u16s3k03", "Median of 47, 49, 50, 52, 55, 58, 61, 63?", 53.5, "", "53.5.")),
        (14, mcq("m8u16s3k04", "Quick check: a stem-and-leaf diagram needs …", [("a key", True, ""), ("a title only", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u16s3r01", "1 | 3 5 8, 2 | 1 4 (key 1 | 3 = 13). Smallest?", 13, "", "13.", obj="O3"),
            num("m8u16s3r02", "Same. Largest?", 24, "", "24.", obj="O3"),
            num("m8u16s3r03", "Same. Range?", 11, "", "11.", obj="O3"),
            num("m8u16s3r04", "Same. Median?", 18, "", "18.", obj="O3"),
            num("m8u16s3r05", "4 | 2 2 7, 5 | 0 (key 4 | 2 = 42). Mode?", 42, "", "42.", obj="O3"),
            num("m8u16s3r06", "Key 6 | 3 = 6.3. Leaf 7 on stem 8 means?", 8.7, "", "8.7.", obj="O3"),
            num("m8u16s3r07", "How many values: 2 | 1 3, 3 | 0 4 4 9?", 6, "", "6.", obj="O3"),
            mcq("m8u16s3r08", "Leaves should be …", [("in order", True, ""), ("in the order collected", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m8u16s3p01", "Reaction times: how many were under 25?", 4, "18, 19, 22, 24.", "4.", obj="O3"),
            num("m8u16s3p02", "Reaction times: mean to 1 d.p.?", 28.3, "425 ÷ 15.", "28.3.", tol=0.05, obj="O3"),
            num("m8u16s3p03", "Data 1 | 0 4 6, 2 | 2 2 5 8, 3 | 1 (key 1 | 0 = 10). Median?", 22, "8 values: 4th, 5th.", "22.", obj="O3"),
            explain("m8u16s3p04", "Give one advantage of a stem-and-leaf diagram over a grouped frequency diagram.", [("keeps actual values", ["actual|exact|original|all values|every value|individual"])], 1, "It keeps every original value, so you can find the exact median, mode and range.", "", obj="O3"),
            num("m8u16s3p05", "Times in seconds: 6 | 5 8, 7 | 0 2 2 9, 8 | 4 (key 6 | 5 = 65). Range?", 19, "", "19.", obj="O3"),
            num("m8u16s3p06", "From Question 5, fraction of times at least 72? Give as a decimal (3 d.p.).", 4 / 7, "72, 72, 79, 84.", "4/7 ≈ 0.571.", tol=0.0005, obj="O3"),
            mcq("m8u16s3p07", "A stem-and-leaf diagram is best for …", [("small data sets", True, ""), ("10 000 values", False, "")], "", "", obj="O3"),
            num("m8u16s3p08", "Masses 2 | 3 5, 3 | 0 0 6 (key 2 | 3 = 2.3 kg). Mean (kg)?", 2.88, "14.4 ÷ 5.", "2.88.", obj="O3"),
        ],
        "adv": [
            explain("m8u16s3a01", "* Advanced. Describe how a back-to-back stem-and-leaf diagram could compare boys' and girls' reaction times.", [("shared stem, leaves on both sides", ["both sides|left|right|shared|middle"]), ("compare averages/spread", ["median|range|compare|spread"])], 2, "Put the stems in the middle, girls' leaves on the left and boys' on the right, then compare their medians and ranges.", "", diff="H", obj="O3"),
            num("m8u16s3a02", "* Advanced. A diagram has 21 values. Which position is the median?", 11, "", "11th.", diff="H", obj="O3"),
            num("m8u16s3a03", "* Advanced. Reaction times: a 16th student scores 20. New median?", 27.5, "16 values: 8th and 9th of new list.", "(27 + 28) ÷ 2.", diff="VH", obj="O3"),
        ],
        "more": [
            num("m8u16s3m01", "5 | 1 4 (key 5 | 1 = 51). Largest?", 54, "", "54.", obj="O3"),
            num("m8u16s3m02", "2 | 0 5 9. Median?", 25, "", "25.", obj="O3"),
            num("m8u16s3m03", "1 | 1 1 3. Mode?", 11, "", "11.", obj="O3"),
            num("m8u16s3m04", "3 | 2 8, 4 | 0. Range?", 8, "", "8.", obj="O3"),
            num("m8u16s3m05", "Number of values: 1 | 2 3 4 5?", 4, "", "4.", obj="O3"),
            num("m8u16s3m06", "Key 1 | 5 = 1.5. Leaf 2 on stem 4?", 4.2, "", "4.2.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 16.4 Pie charts
# =====================================================================================================
NOTES[(16, "16.4")] = L(
    H("Two clubs",
      "Two clubs show how their members travel there. In both pie charts the 'cycle' sector is **90°**. Club A has 40 members; Club B has 200.",
      "Do the same number of people cycle to each club? Think about it before you read on."),
    R("Sector angles",
      "Angle = fraction × 360°.",
      qq=num("m8u16s4t01", "What fraction of a pie chart is 90°?", 0.25, "", "1/4.")),
    I("Proportions, not amounts",
      "A pie chart shows **proportions** (fractions of the whole), not actual numbers.",
      "Both clubs: 90° = **¼** of members cycle. Club A: ¼ × 40 = **10**; Club B: ¼ × 200 = **50**.",
      "So equal sectors can mean very different numbers when the totals differ.",
      fig=PIE(["Cycle", "Walk", "Bus", "Car"], [90, 120, 80, 70], angles=True)),
    I("Comparing two pie charts",
      "To compare **proportions**, compare the angles directly.",
      "To compare **numbers**, work out each amount: number = angle ÷ 360 × total."),
    Y("Amount",
      num("m8u16s4t02", "Total 72; sector 150°. Number?", 30, "", "30.")),
    M("How do I compare pie charts?",
      "Decide: proportion or actual number?",
      "For proportions, compare angles (or fractions).",
      "For numbers, use angle ÷ 360 × total for each chart.",
      "Explain your conclusion using both."),
    W("Proportion",
      "School P: 'Science' 108° of 30 students; School Q: 'Science' 96° of 60. Greater proportion?",
      [("108° > 96°", "")],
      "School P"),
    W("Number",
      "Same data. Greater number choosing Science?",
      [("P: 108/360 × 30 = 9", ""), ("Q: 96/360 × 60 = 16", "")],
      "School Q"),
    W("Find the total",
      "A sector of 60° represents 15 people. Total?",
      [("60° = 1/6", ""), ("15 × 6 = 90", "")],
      "90"),
    W("Percentages",
      "A sector of 126°. Percentage?",
      [("126/360 = 0.35", "")],
      "35%"),
    Y("Total",
      num("m8u16s4t03", "A 45° sector is 12 people. Total?", 96, "", "96.")),
    ER("Proportion confused with amount",
       "Pie A: 'pasta' 180° of 20 people. Pie B: 'pasta' 120° of 90 people.",
       ["A has the bigger angle, so more people like pasta in A"],
       0,
       "A has a bigger PROPORTION, but B has more PEOPLE: A 10, B 30.",
       [("A: 180/360 × 20 = 10", ""), ("B: 120/360 × 90 = 30", "")],
       "Find the first wrong line.", id="m8u16s4t04"),
    X("Comparing sizes of sectors as amounts",
      "Bigger angle = bigger proportion, not necessarily more people."),
    T("Real life",
      "News charts of election votes or budgets show shares; always check the totals."),
    K("What to remember",
      "Pie charts show proportions.",
      "Number = angle ÷ 360 × total.",
      "Compare proportions by angle; compare amounts by calculating.",
      "Check totals before deciding."),
    stops=[
        (0, mcq("m8u16s4k01", "Two clubs show in pie charts how their members travel there. In both charts the sector for cycling is 90°. Club A has 40 members and club B has 200. Do the same number of people cycle to each club?", [("No – 10 vs 50", True, ""), ("Yes", False, "The sectors are equal, but the clubs are not. How many people are a quarter of 40, and a quarter of 200?")], "What fraction of a circle is 90°? Find this fraction of 40 and of 200.", "90° is a quarter of the circle. A quarter of 40 is 10, and a quarter of 200 is 50.")),
        (4, num("m8u16s4k02", "A pie chart shows how the 200 members of a club travel there. The sector for cycling has an angle of 90°. How many members cycle?", 50, "What fraction of a full circle is 90°?", "90/360 = 1/4, and 200 ÷ 4 = 50.", errs=[(90, "90 is the angle. What fraction of the 200 members is it?")])),
        (9, num("m8u16s4k03", "A pie chart shows 45 people. One sector has an angle of 120°. How many people does it stand for?", 15, "What fraction of a full circle is 120°?", "120/360 = 1/3, and 45 ÷ 3 = 15.")),
        (14, num("m8u16s4k04", "Quick check: a sector of a pie chart has an angle of 72°. What percentage (%) is that?", 20, "What fraction of 360° is 72°?", "72 ÷ 360 = 0.2 = 20%.", errs=[(0.2, "That is the decimal. How many out of 100 is it?")])),
    ],
    practice={
        "req": [
            num("m8u16s4r01", "180° of 50?", 25, "", "25.", obj="O4"),
            num("m8u16s4r02", "60° of 120?", 20, "", "20.", obj="O4"),
            num("m8u16s4r03", "36° as a percentage?", 10, "", "10.", obj="O4"),
            num("m8u16s4r04", "30° represents 4 people. Total?", 48, "", "48.", obj="O4"),
            mcq("m8u16s4r05", "Pie charts show …", [("proportions", True, ""), ("actual amounts only", False, "")], "", "", obj="O4"),
            num("m8u16s4r06", "Sector 25% of a pie chart. Angle?", 90, "", "90.", obj="O4"),
            num("m8u16s4r07", "240° of 30?", 20, "", "20.", obj="O4"),
            mcq("m8u16s4r08", "Pie A 90° of 40, pie B 90° of 80. More people in …", [("B", True, ""), ("A", False, "")], "", "", obj="O4"),
        ],
        "prac": [
            mcq("m8u16s4p01", "Pie A 'yes' 200° of 18; pie B 'yes' 150° of 36. More 'yes' people?", [("B (15 vs 10)", True, ""), ("A", False, "")], "", "", obj="O4"),
            mcq("m8u16s4p02", "Same. Greater proportion?", [("A", True, ""), ("B", False, "")], "", "", obj="O4"),
            num("m8u16s4p03", "A 54° sector is 15% … check: 54/360 = ?%", 15, "", "15.", obj="O4"),
            explain("m8u16s4p04", "Two pie charts have equal 'red' sectors. Explain why the number choosing red may be different.", [("different totals", ["total|number of people|different size|sample"])], 1, "The pie charts may represent different totals, so the same proportion gives different numbers.", "", obj="O4"),
            num("m8u16s4p05", "Total 240. Angles 90°, 135°, x. x?", 135, "", "135.", obj="O4"),
            num("m8u16s4p06", "Using Question 5, number for x?", 90, "", "90.", obj="O4"),
            num("m8u16s4p07", "A 20° sector is 7 people. Number for a 100° sector?", 35, "", "35.", obj="O4"),
            mcq("m8u16s4p08", "To compare actual amounts you need …", [("the totals", True, ""), ("only the angles", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            num("m8u16s4a01", "* Advanced. Pie A (60 people) 'tea' is 84°. Pie B has 25 more tea drinkers with total 100. Angle for tea in B?", 140.4, "A: 14; B: 39 → 39/100 × 360.", "140.4.", diff="VH", obj="O4"),
            explain("m8u16s4a02", "* Advanced. A newspaper says 'more girls than boys play chess' because the chess sector is larger on the girls' pie chart. What extra information is needed?", [("the totals / number in each group", ["total|how many|number of girls|number of boys"])], 1, "You need the total number of girls and of boys to work out the actual numbers.", "", diff="H", obj="O4"),
            num("m8u16s4a03", "* Advanced. In a pie chart of 45 people, a sector shows 13 people. Angle (to the nearest degree)?", 104, "13/45 × 360.", "104.", diff="H", obj="O4"),
        ],
        "more": [
            num("m8u16s4m01", "90° of 20?", 5, "", "5.", obj="O4"),
            num("m8u16s4m02", "45° of 80?", 10, "", "10.", obj="O4"),
            num("m8u16s4m03", "50% angle?", 180, "", "180.", obj="O4"),
            num("m8u16s4m04", "120° = 10 people. Total?", 30, "", "30.", obj="O4"),
            num("m8u16s4m05", "18° as %?", 5, "", "5.", obj="O4"),
            mcq("m8u16s4m06", "Bigger angle means …", [("bigger proportion", True, ""), ("always more people", False, "")], "", "", obj="O4"),
        ],
    },
)
NOTES[(16, "16.4")]["practice"]["prac"][2] = num("m8u16s4p03", "A sector is 54°. What percentage is that?", 15, "54 ÷ 360.", "15.", obj="O4")

# =====================================================================================================
# 16.5 Representing data
# =====================================================================================================
NOTES[(16, "16.5")] = L(
    H("Choosing the chart",
      "A sports club has four sets of data: members' favourite sports, monthly attendance for a year, the times of a 400 m race, and boys vs girls in each age group.",
      "Which kind of chart suits each one? Think about it before you read on."),
    R("Charts you know",
      "Bar charts, pie charts, line graphs, frequency diagrams, stem-and-leaf diagrams, scatter graphs.",
      qq=mcq("m8u16s5t01", "To show change over time, use …", [("a time series graph", True, ""), ("a pie chart", False, "")], "", "")),
    I("Matching charts to data",
      "Choose the chart for the **question** you want to answer:",
      table=[["Chart", "Use it when …"], ["Venn / Carroll diagram", "sorting into groups by features"], ["bar chart", "comparing categories or discrete data"], ["dual / compound bar chart", "comparing two sets / showing parts of totals"], ["pie chart", "showing proportions of a whole"], ["frequency diagram", "grouped continuous data"], ["time series graph", "change over time"], ["stem-and-leaf", "small sets, keeping exact values"], ["scatter graph", "a relationship between two variables"]]),
    I("Justifying a choice",
      "**Justify** means give a reason: 'A time series graph, because the data is attendance measured each month and I want to see the trend.'",
      "Sometimes more than one chart works; pick the one that answers the question most clearly."),
    Y("Match",
      mcq("m8u16s5t02", "Boys vs girls in each age group?", [("dual bar chart", True, ""), ("pie chart", False, "")], "", "")),
    M("How do I choose a representation?",
      "Identify the type of data (categorical, discrete, continuous, over time, paired).",
      "Decide what you want to show (comparison, proportion, trend, relationship).",
      "Pick the chart that shows that most clearly.",
      "Justify your choice in a sentence."),
    W("Favourite sports",
      "Show what fraction of members prefer each sport.",
      [("proportions of a whole → pie chart", "")],
      "pie chart"),
    W("Race times",
      "40 race times, measured to 0.1 s.",
      [("continuous, many values → grouped frequency diagram", "")],
      "frequency diagram"),
    W("Height and arm span",
      "Is there a relationship between height and arm span?",
      [("two variables → scatter graph", "")],
      "scatter graph"),
    W("Pets owned by 12 people",
      "Small set, want exact values and median.",
      [("stem-and-leaf or bar chart", "keeps values")],
      "stem-and-leaf (or bar chart)"),
    Y("Justify",
      explain("m8u16s5t03", "Which chart for monthly rainfall over a year, and why?", [("time series/line", ["time series|line graph|line"]), ("change over time", ["time|month|trend|change"])], 2, "A time series graph, because rainfall is measured each month and you want to see how it changes over time.", "")),
    ER("Pie chart for a trend",
       "To show monthly attendance through the year …",
       ["… use a pie chart with 12 sectors"],
       0,
       "A pie chart hides the order of the months; a time series graph shows the trend.",
       [("use a time series graph", "")],
       "Find the first wrong line.", id="m8u16s5t04"),
    X("Choosing a chart that hides the point",
      "Ask what question the chart must answer."),
    T("Real life",
      "Journalists and scientists pick charts carefully – the wrong chart can mislead readers."),
    K("What to remember",
      "Match chart to data type and purpose.",
      "Proportion → pie; trend → time series; relationship → scatter.",
      "Comparison → bar or dual bar; grouped continuous → frequency diagram.",
      "Always justify your choice."),
    stops=[
        (0, mcq("m8u16s5k01", "Before you go on: attendance per month?", [("time series graph", True, ""), ("Venn diagram", False, "")], "", "")),
        (4, mcq("m8u16s5k02", "Sorting shapes by 'has right angle' and 'is quadrilateral'?", [("Carroll diagram", True, ""), ("line graph", False, "")], "", "")),
        (9, mcq("m8u16s5k03", "Relationship between revision time and score?", [("scatter graph", True, ""), ("pie chart", False, "")], "", "")),
        (14, mcq("m8u16s5k04", "Quick check: 'justify' means …", [("give a reason", True, ""), ("draw neatly", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m8u16s5r01", "Proportion of a budget spent on each item?", [("pie chart", True, ""), ("scatter graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r02", "Number of cars of each colour in a car park?", [("bar chart", True, ""), ("time series graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r03", "Masses of 50 apples?", [("frequency diagram", True, ""), ("Venn diagram", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r04", "Daily temperature for a fortnight?", [("time series graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r05", "Students who play football, basketball or both?", [("Venn diagram", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r06", "Test scores of 14 students, exact values kept?", [("stem-and-leaf", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r07", "Engine size and fuel use of 20 cars?", [("scatter graph", True, ""), ("bar chart", False, "")], "", "", obj="O5"),
            mcq("m8u16s5r08", "Sales of three products in two shops?", [("dual bar chart", True, ""), ("stem-and-leaf", False, "")], "", "", obj="O5"),
        ],
        "prac": [
            explain("m8u16s5p01", "Why is a pie chart a poor choice for the heights of 30 students?", [("continuous / many values / not parts of whole", ["continuous|many|different|not categories|whole|group"])], 1, "Heights are continuous with many different values – they are not categories that make up a whole; a frequency diagram is better.", "", obj="O5"),
            mcq("m8u16s5p02", "Total sales each month split into online and in-store?", [("compound bar chart", True, ""), ("Venn diagram", False, "")], "", "", obj="O5"),
            mcq("m8u16s5p03", "Comparing the spread of two classes' marks with exact values?", [("back-to-back stem-and-leaf", True, ""), ("pie charts", False, "")], "", "", obj="O5"),
            mcq("m8u16s5p04", "Which can show a trend over time?", [("time series graph", True, ""), ("Carroll diagram", False, "")], "", "", obj="O5"),
            explain("m8u16s5p05", "A student uses a bar chart for 'hours of sleep vs test score' for 20 people. Suggest a better chart and say why.", [("scatter graph", ["scatter"]), ("relationship / two variables", ["relationship|correlation|two variables|pairs"])], 2, "A scatter graph, because each person gives a pair of values and you want to see the relationship.", "", obj="O5"),
            mcq("m8u16s5p06", "Share of votes for 4 candidates?", [("pie chart or bar chart", True, ""), ("scatter graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5p07", "Ages of 200 people at a concert?", [("grouped frequency diagram", True, ""), ("stem-and-leaf with 200 leaves", False, "")], "", "", obj="O5"),
            mcq("m8u16s5p08", "Pets: has fur / has legs grid?", [("Carroll diagram", True, ""), ("time series", False, "")], "", "", obj="O5"),
        ],
        "adv": [
            explain("m8u16s5a01", "* Advanced. Plan two different charts for 'how students travel to school in summer and winter' and say what each shows best.", [("dual bar", ["dual|bar"]), ("pie charts", ["pie"])], 2, "A dual bar chart compares the numbers for each method in each season; two pie charts compare the proportions.", "", diff="H", obj="O5"),
            mcq("m8u16s5a02", "* Advanced. Which chart could mislead most easily by a cut vertical axis?", [("bar or line graph", True, ""), ("Venn diagram", False, "")], "", "", diff="H", obj="O5"),
            explain("m8u16s5a03", "* Advanced. When might a table be better than any chart?", [("exact values needed / few values", ["exact|precise|look up|few|small"])], 1, "When people need to read exact values or there are only a few numbers.", "", diff="H", obj="O5"),
        ],
        "more": [
            mcq("m8u16s5m01", "Favourite fruits?", [("bar chart", True, ""), ("scatter graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5m02", "Height and shoe size?", [("scatter graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m8u16s5m03", "Weekly savings over a term?", [("time series graph", True, ""), ("Venn diagram", False, "")], "", "", obj="O5"),
            mcq("m8u16s5m04", "Fractions of a day spent on activities?", [("pie chart", True, ""), ("stem-and-leaf", False, "")], "", "", obj="O5"),
            mcq("m8u16s5m05", "Sorting numbers: even / multiple of 3?", [("Venn or Carroll diagram", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m8u16s5m06", "Lengths of 60 leaves?", [("frequency diagram", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 16.6 Using statistics
# =====================================================================================================
NOTES[(16, "16.6")] = L(
    H("Choosing a bowler",
      "A cricket coach must pick one bowler. Runs given away per over in recent games:",
      "**Asha**: 4, 5, 4, 6, 5 **Ben**: 1, 9, 2, 8, 5. Who should the coach choose? Try it before you read on."),
    R("Averages and range",
      "Mean = sum ÷ count; median = middle; mode = most common; range = max − min.",
      qq=num("m8u16s6t01", "Mean of 4, 5, 4, 6, 5?", 4.8, "", "4.8.")),
    I("Comparing two sets",
      "Compare **an average** (how big the values are) and **the range** (how spread out / consistent they are).",
      table=[["", "Mean", "Median", "Range"], ["Asha", "4.8", "5", "2"], ["Ben", "5", "5", "8"]],
      then=["Averages are almost the same, but Asha's range is much smaller: she is more **consistent**. A coach wanting reliability picks **Asha**; one wanting the chance of a very good over might gamble on Ben."]),
    I("Which average?",
      "**Mean** uses every value but is pulled by extreme values (outliers).",
      "**Median** is not affected by extremes – good for skewed data like incomes.",
      "**Mode** suits categorical data or the most popular size."),
    Y("Range",
      num("m8u16s6t02", "Range of Ben's runs?", 8, "", "8.")),
    M("How do I compare data sets with statistics?",
      "Work out a suitable average for each set.",
      "Work out the range for each set.",
      "Compare: higher/lower average; more/less consistent (range).",
      "Write a conclusion in context, using the numbers."),
    W("Outlier",
      "Salaries ($ thousands): 28, 30, 31, 33, 150. Best average?",
      [("mean = 54.4 – pulled up by 150", ""), ("median = 31 – typical", "")],
      "median"),
    W("Comparing classes",
      "Class X: mean 62, range 30. Class Y: mean 58, range 12.",
      [("X did better on average", ""), ("Y's marks were more consistent", "")],
      "X higher on average; Y more consistent"),
    W("Mode",
      "A shop sells shoes sizes 5, 6, 6, 7, 6, 8, 9. Which average helps ordering?",
      [("mode = 6", "most popular size")],
      "mode"),
    W("Fair comparison",
      "Group A has 10 people, group B has 50. Can you compare totals?",
      [("no – compare averages instead", "")],
      "compare averages"),
    Y("Median",
      num("m8u16s6t03", "Median of 3, 9, 4, 7, 2, 8?", 5.5, "", "5.5.")),
    ER("Range as an average",
       "Team A range 3, Team B range 10.",
       ["so Team B scores more"],
       0,
       "The range measures SPREAD, not size: Team B is less consistent. Use an average to say who scores more.",
       [("B is less consistent; compare means to see who scores more", "")],
       "Find the first wrong line.", id="m8u16s6t04"),
    X("Range treated as an average",
      "Range = spread; average = typical size."),
    T("Real life",
      "Sports scouts, teachers and businesses compare averages and spreads before making decisions."),
    K("What to remember",
      "Compare an average AND the range.",
      "Smaller range = more consistent.",
      "Median resists outliers; mode for categories.",
      "Conclude in context with numbers."),
    stops=[
        (0, mcq("m8u16s6k01", "A cricket coach must pick one bowler. These are the runs each bowler gave away per over: Asha 4, 5, 4, 6, 5 and Ben 1, 9, 2, 8, 5. Which bowler is the more reliable choice?", [("Asha (more consistent)", True, ""), ("Ben", False, "Ben had the best over, with 1 run, but also the worst, with 9.")], "Whose numbers stay close together?", "Asha’s runs are always between 4 and 6, but Ben’s go from 1 to 9. The averages are almost the same, so Asha is the more reliable choice.")),
        (4, num("m8u16s6k02", "Asha is a cricket bowler. In five games she gave away 4, 5, 4, 6 and 5 runs per over. What is the range?", 2, "Take the smallest value away from the largest.", "6 − 4 = 2.", errs=[(1, "That is the last value minus the first. Take the largest and the smallest."), (4.8, "That is the mean.")])),
        (9, mcq("m8u16s6k03", "With an outlier, use …", [("the median", True, ""), ("the mean", False, "")], "", "")),
        (14, mcq("m8u16s6k04", "Quick check: range tells you about …", [("spread", True, ""), ("the typical value", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m8u16s6r01", "Mean of 2, 4, 6, 8?", 5, "", "5.", obj="O6"),
            num("m8u16s6r02", "Median of 7, 1, 5?", 5, "", "5.", obj="O6"),
            num("m8u16s6r03", "Mode of 3, 3, 4, 5, 5, 5?", 5, "", "5.", obj="O6"),
            num("m8u16s6r04", "Range of 12, 19, 7, 15?", 12, "", "12.", obj="O6"),
            mcq("m8u16s6r05", "A: range 4; B: range 15. More consistent?", [("A", True, ""), ("B", False, "")], "", "", obj="O6"),
            mcq("m8u16s6r06", "Average for favourite colour?", [("mode", True, ""), ("mean", False, "")], "", "", obj="O6"),
            mcq("m8u16s6r07", "Data 2, 3, 3, 4, 40. Best average?", [("median", True, ""), ("mean", False, "")], "", "", obj="O6"),
            num("m8u16s6r08", "Median of 10, 20, 30, 40?", 25, "", "25.", obj="O6"),
        ],
        "prac": [
            explain("m8u16s6p01", "Ali: mean 70, range 8. Bo: mean 74, range 25. Compare their test results.", [("Bo higher average", ["bo.*(higher|better|more)|higher.*bo"]), ("Ali more consistent", ["ali.*(consistent|less spread|smaller range)|consistent"])], 2, "Bo scored higher on average (74 > 70), but Ali was more consistent (range 8 < 25).", "", obj="O6"),
            num("m8u16s6p02", "Mean of 5 numbers is 12. Four are 10, 11, 13, 15. Fifth?", 11, "60 − 49.", "11.", obj="O6"),
            mcq("m8u16s6p03", "House prices with one mansion. Most typical?", [("median", True, ""), ("mean", False, "")], "", "", obj="O6"),
            num("m8u16s6p04", "Times 12.4, 12.9, 12.1, 13.0, 12.6. Range?", 0.9, "", "0.9.", obj="O6"),
            num("m8u16s6p05", "Mean of those times (2 d.p.)?", 12.6, "63 ÷ 5.", "12.6.", obj="O6"),
            mcq("m8u16s6p06", "Two plant foods: A mean 18 cm range 4; B mean 18 cm range 11. Choose for reliable growth?", [("A", True, ""), ("B", False, "")], "", "", obj="O6"),
            num("m8u16s6p07", "Mean of 6 values is 9. A seventh value 16 is added. New mean?", 10, "70 ÷ 7.", "10.", obj="O6"),
            mcq("m8u16s6p08", "Adding an outlier changes the mean …", [("more than the median", True, ""), ("less than the median", False, "")], "", "", obj="O6"),
        ],
        "adv": [
            num("m8u16s6a01", "* Advanced. Four numbers have mode 3, median 4 and mean 5. The largest is?", 9, "3, 3, 5, x; sum 20.", "9.", diff="VH", obj="O6"),
            explain("m8u16s6a02", "* Advanced. Two shops' daily sales: A median $500, range $100; B median $520, range $600. Which shop would a cautious investor prefer? Explain.", [("A", ["\\bA\\b|shop a"]), ("consistent / less risk", ["consistent|reliable|less risk|small range|steady"])], 2, "Shop A: the median is only slightly lower but sales are far more consistent (range $100), so less risk.", "", diff="H", obj="O6"),
            num("m8u16s6a03", "* Advanced. The mean of 10 marks is 64. One mark of 82 was recorded as 28 by mistake. Correct mean?", 69.4, "640 + 54.", "69.4.", diff="VH", obj="O6"),
        ],
        "more": [
            num("m8u16s6m01", "Mean of 1, 2, 3?", 2, "", "2.", obj="O6"),
            num("m8u16s6m02", "Range of 4, 9, 2?", 7, "", "7.", obj="O6"),
            num("m8u16s6m03", "Median of 6, 2, 9, 4, 1?", 4, "", "4.", obj="O6"),
            num("m8u16s6m04", "Mode of 7, 8, 8, 9?", 8, "", "8.", obj="O6"),
            mcq("m8u16s6m05", "Smaller range means …", [("more consistent", True, ""), ("bigger values", False, "")], "", "", obj="O6"),
            num("m8u16s6m06", "Mean of 10, 10, 40?", 20, "", "20.", obj="O6"),
        ],
    },
)


# =====================================================================================================
# Pictures (Dec 2026 review): the stem-and-leaf diagram written in the prompt drawn as a diagram; a bar chart for listed
# frequencies (not where the modal class is asked); a line graph for values over time; a pie with the given angle; a dot plot
# of the listed values for averages and range.
# =====================================================================================================
import re as _re
from collections import Counter
from maths_notes_v4.kit4 import auto_figs, add_figs
_V = lambda t: float(t.replace("−", "-"))


def STEM(text, key=None):
    stems, leaves = [], []
    for st, lv in _re.findall(r"(\d+) \| ([\d ]+?)(?=,|\.|\s*\(|\s*$|\?)", text):
        stems.append(int(st)); leaves.append([int(x) for x in lv.split()])
    if not stems: return None
    f = {"kind": "stemleaf", "stems": stems, "right": leaves}
    if key: f["key"] = "Key: " + key
    return f


def DOTS(vals):
    c = Counter(vals); xs = sorted(c)
    lab = lambda v: f"{v:g}"
    return {"kind": "dotplot", "labels": [lab(v) for v in xs], "counts": [c[v] for v in xs]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "").split(" Give as")[0]
    if "|" in p:
        m = _re.search(r"key ([\d.]+ \| [\d.]+ = [\d.]+(?: kg)?)", p)
        f = STEM(p.split("(key")[0].split("Key")[0], m[1] if m else None)
        if f and not _re.search(r"Leaf \d on stem", p): return f
    m = _re.match(r"^Frequencies ([\d, ]+?)(?: for classes A–D)?\. Total\?$|^Frequencies ([\d, x]+) total \d+\. x\?$", p)
    if m:
        vals = (m[1] or m[2]).split(", ")
        nums = [int(v) if v != "x" else 0 for v in vals]; top = -(-max(nums) // 5) * 5 + (5 if "x" in vals else 0)
        return {"kind": "barchart", "labels": ["A", "B", "C", "D"][:len(vals)], "values": nums, "ymax": top, "step": 5 if top > 10 else 1, "ylabel": "frequency"}
    m = _re.match(r"^Values ([\d, ]+)\.", p) or _re.match(r"^(\d+, \d+, \d+, \d+), next\?$", p)
    if m:
        ys = [int(v) for v in m[1].split(", ")]
        return {"kind": "linegraph", "x": {"min": 0, "max": len(ys) + 1, "step": 1, "label": "time"}, "y": {"min": 0, "max": max(ys) * 1.3, "step": max(1, round(max(ys) / 5)), "label": "value"}, "series": [{"pts": [[i + 1, v] for i, v in enumerate(ys)]}]}
    m = _re.match(r"^(\d+)° (?:of (\d+)|as (?:a percentage|%))\?$", p)
    if m:
        a = int(m[1]); pie = {"kind": "pie", "labels": [f"{a}°", ""], "values": [a, 360 - a]}
        return {"kind": "row", "items": [pie], "caps": [f"{m[2]} in the whole pie"]} if m[2] else pie
    m = _re.match(r"^(\d+)° (?:represents|=) (\d+) people\. Total\?$", p)
    if m: a = int(m[1]); return {"kind": "pie", "labels": [f"{a}° = {m[2]}", ""], "values": [a, 360 - a]}
    m = _re.match(r"^A sector is (\d+)°", p) or _re.match(r"^Sector (\d+)% of a pie chart", p)
    if m: a = int(m[1]) if "°" in p else int(m[1]) * 3.6; return {"kind": "pie", "labels": [f"{m[1]}{'°' if '°' in p else '%'}", ""], "values": [a, 360 - a]}
    m = _re.match(r"^(?:Mean|Median|Mode|Range) of ([−\d., ]+)\?$", p) or _re.match(r"^Times ([\d., ]+)\. Range\?$", p)
    if m:
        vals = [_V(v) for v in m[1].split(", ")]
        if len(vals) >= 3: return DOTS(vals)
    return None


add_figs(NOTES, {
    **{i: {"kind": "barchart", "labels": ["5–6", "6–7", "7–8", "8–9", "9–10", "10–11"], "values": [2, 5, 9, 8, 4, 2], "ymax": 10, "step": 2, "ylabel": "students", "xlabel": "sleep t (hours)"} for i in ("m8u16s1r08", "m8u16s1p01", "m8u16s1p07", "m8u16s1a01", "m8u16s1a02")},
    **{i: {"kind": "linegraph", "x": {"min": 8, "max": 14, "step": 1, "label": "Time (hour)"}, "y": {"min": 0, "max": 100, "step": 20, "label": "Battery (%)"}, "series": [{"pts": [[8, 100], [9, 88], [10, 75], [11, 66], [12, 52], [13, 40], [14, 31]]}]} for i in ("m8u16s2r04", "m8u16s2r05", "m8u16s2m04", "m8u16s2p08", "m8u16s2a02")},
    **{i: {"kind": "stemleaf", "stems": [1, 2, 3, 4], "right": [[8, 9], [2, 4, 5, 6, 7, 8, 9], [0, 1, 3, 5, 7], [1]], "key": "Key: 2 | 4 means 24"} for i in ("m8u16s3p01", "m8u16s3p02", "m8u16s3a03")},
    "m8u16s5r01": {"kind": "sciCards", "cards": [{"icon": "coin", "t": "A budget"}]},
    "m8u16s5r02": {"kind": "sciCards", "cards": [{"icon": "car", "t": "Cars in a car park"}]},
    "m8u16s5r03": {"kind": "sciCards", "cards": [{"icon": "apple", "t": "Masses of 50 apples"}]},
    "m8u16s5r04": {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "Daily temperature"}]},
    "m8u16s5r05": {"kind": "sciCards", "cards": [{"icon": "football", "t": "Football and basketball"}]},
    "m8u16s5r06": {"kind": "sciCards", "cards": [{"icon": "book", "t": "Test scores"}]},
    "m8u16s5r07": {"kind": "sciCards", "cards": [{"icon": "car", "t": "Engine size and fuel use"}]},
    "m8u16s5r08": {"kind": "sciCards", "cards": [{"icon": "newspaper", "t": "Sales in two shops"}]},
    "m8u16s5p01": {"kind": "sciCards", "cards": [{"icon": "ruler", "t": "Heights of 30 students"}]},
    "m8u16s5p02": {"kind": "sciCards", "cards": [{"icon": "laptop", "t": "Online and in-store sales"}]},
    "m8u16s5p03": {"kind": "sciCards", "cards": [{"icon": "book", "t": "Two classes' marks"}]},
    "m8u16s5p06": {"kind": "sciCards", "cards": [{"icon": "flag", "t": "Votes for 4 candidates"}]},
    "m8u16s5p07": {"kind": "sciCards", "cards": [{"icon": "family", "t": "Ages at a concert"}]},
    "m8u16s5p08": {"kind": "sciCards", "cards": [{"icon": "dog", "t": "Pets"}]},
    "m8u16s5p05": {"kind": "sciCards", "cards": [{"icon": "bed", "t": "Sleep and test scores"}]},
    "m8u16s5m01": {"kind": "sciCards", "cards": [{"icon": "apple", "t": "Favourite fruits"}]},
    "m8u16s5m02": {"kind": "sciCards", "cards": [{"icon": "shoe", "t": "Height and shoe size"}]},
    "m8u16s5m03": {"kind": "sciCards", "cards": [{"icon": "coin", "t": "Weekly savings"}]},
    "m8u16s5m04": {"kind": "sciCards", "cards": [{"icon": "clock", "t": "A day's activities"}]},
    "m8u16s5m06": {"kind": "sciCards", "cards": [{"icon": "leaf", "t": "Lengths of 60 leaves"}]},
    "m8u16s5a01": {"kind": "sciCards", "cards": [{"icon": "bus", "t": "Travel to school"}]},
    **{i: {"kind": "stemleaf", "stems": [1, 2], "right": [[3, 5, 8], [1, 4]], "key": "Key: 1 | 3 means 13"} for i in ("m8u16s3r02", "m8u16s3r03", "m8u16s3r04")},
    "m8u16s3p06": {"kind": "stemleaf", "stems": [6, 7, 8], "right": [[5, 8], [0, 2, 2, 9], [4]], "key": "Key: 6 | 5 means 65"},
    "m8u16s2p05": {"kind": "linegraph", "x": {"min": 6, "max": 16, "step": 1, "label": "time (h)"}, "y": {"min": 0, "max": 30, "step": 5, "label": "°C"}, "series": [{"pts": [[6, 14], [9, 19], [12, 25], [15, 22]]}]},
    "m8u16s4p02": {"kind": "row", "items": [{"kind": "pie", "labels": ["yes 200°", ""], "values": [200, 160]}, {"kind": "pie", "labels": ["yes 150°", ""], "values": [150, 210]}], "caps": ["A: 18 people", "B: 36 people"]},
    "m8u16s4p06": {"kind": "pie", "labels": ["90°", "135°", "x"], "values": [90, 135, 135], "note": "total 240"},
    "m8u16s2m03": {"kind": "linegraph", "x": {"min": 0, "max": 6, "step": 1, "label": "time"}, "y": {"min": 0, "max": 12, "step": 2, "label": "value"}, "series": [{"pts": [[1, 10], [2, 9], [3, 9], [4, 10], [5, 10]]}]},
    "m8u16s1p03": {"kind": "barchart", "labels": ["5–6", "6–7", "7–8", "8–9", "9–10", "10–11"], "values": [2, 5, 9, 8, 4, 2], "ymax": 10, "step": 2, "ylabel": "students"},
    "m8u16s3a01": {"kind": "stemleaf", "stems": [1, 2, 3], "left": [[9], [8, 5, 2], [4, 0]], "right": [[8], [4, 6, 7], [1, 3, 5]], "key": "girls | stem | boys"},
    "m8u16s1p04": {"kind": "dotplot", "labels": ["12", "18", "25", "27", "31", "33", "34", "40"], "counts": [1] * 8},
    "m8u16s2p01": {"kind": "barchart", "labels": ["Q1", "Q2", "Q3", "Q4"], "values": [120, 180, 240, 150], "ymax": 260, "step": 50, "ylabel": "sales"},
    "m8u16s2p04": {"kind": "linegraph", "x": {"min": 6, "max": 16, "step": 1, "label": "time (h)"}, "y": {"min": 0, "max": 30, "step": 5, "label": "°C"}, "series": [{"pts": [[6, 14], [9, 19], [12, 25], [15, 22]]}]},
    "m8u16s2p06": {"kind": "linegraph", "x": {"min": 2000, "max": 2030, "step": 10, "label": "year"}, "y": {"min": 7, "max": 10.5, "step": 0.5, "label": "population (millions)"}, "series": [{"pts": [[2000, 8.0], [2010, 8.6], [2020, 9.2]]}]},
    "m8u16s2p02": {"kind": "linegraph", "x": {"min": 0, "max": 4, "step": 1, "label": "year"}, "y": {"min": 0, "max": 30000, "step": 5000, "label": "value ($)"}, "series": [{"pts": [[0, 25000], [1, 21000], [2, 18000], [3, 15500]]}]},
    "m8u16s4p05": {"kind": "pie", "labels": ["90°", "135°", "x"], "values": [90, 135, 135], "note": "total 240"},
    "m8u16s4p01": {"kind": "row", "items": [{"kind": "pie", "labels": ["yes 200°", ""], "values": [200, 160]}, {"kind": "pie", "labels": ["yes 150°", ""], "values": [150, 210]}], "caps": ["A: 18 people", "B: 36 people"]},
    "m8u16s4p07": {"kind": "pie", "labels": ["20° = 7", "100°", ""], "values": [20, 100, 240]},
    "m8u16s4r08": {"kind": "row", "items": [{"kind": "pie", "labels": ["90°", ""], "values": [90, 270]}, {"kind": "pie", "labels": ["90°", ""], "values": [90, 270]}], "caps": ["A: 40 people", "B: 80 people"]},
    "m8u16s4a03": {"kind": "pie", "labels": ["13 people", "?"], "values": [13, 32], "note": "45 people"},
    "m8u16s6p02": {"kind": "bars", "rows": [{"segs": [{"t": "10", "w": 1}, {"t": "11", "w": 1}, {"t": "13", "w": 1}, {"t": "15", "w": 1}, {"t": "?", "w": 1, "c": 1}], "total": "5 × 12"}]},
    "m8u16s6p01": {"kind": "bars", "rows": [{"label": "Ali", "segs": [{"t": "mean 70, range 8", "w": 70}]}, {"label": "Bo", "segs": [{"t": "mean 74, range 25", "w": 74, "c": 1}]}]},
})
auto_figs(NOTES, _pic)


def _tpic(q):
    return _pic(q)


test_pic = _tpic
