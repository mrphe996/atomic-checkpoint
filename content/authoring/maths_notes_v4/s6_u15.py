# -*- coding: utf-8 -*-
"""Stage 6 · Unit 15 Data – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
BAR = lambda labels, values, ymax, step, ylabel, **k: dict({"kind": "barchart", "labels": labels, "values": values, "ymax": ymax, "step": step, "ylabel": ylabel}, **k)
PIE = lambda labels, values, **k: dict({"kind": "pie", "labels": labels, "values": values}, **k)
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)

# =====================================================================================================
# 15.1 Bar charts, dot plots, waffle diagrams and pie charts
# =====================================================================================================
NOTES[(15, "15.1")] = L(
    H("Class pets survey",
      "A class of **20** voted for a class pet: fish 8, hamster 5, rabbit 4, stick insect 3.",
      "How could you show this so everyone sees the favourite at a glance? Is there more than one good way? Think about it before you read on."),
    R("Tally and frequency",
      "Frequency = how many times something happens.",
      qq=num("m6u15s1t01", "Total votes for hamster and rabbit?", 9, "", "9.")),
    I("Bar charts and dot plots",
      "A **bar chart** shows each category as a bar; the height is the frequency. A **dot plot** shows one dot per vote above each category.",
      fig=BAR(["fish", "hamster", "rabbit", "stick insect"], [8, 5, 4, 3], 10, 2, "Votes"),
      then=["Bars make it easy to compare: fish is clearly the favourite."]),
    I("Waffle diagrams and pie charts",
      "A **waffle diagram** is a 10 × 10 grid: each square is 1%. Fish = 8/20 = 40% → 40 squares.",
      "A **pie chart** shows each category as a slice of a circle – good for showing **proportions** of the whole: fish is 40% of the circle.",
      fig=PIE(["fish", "hamster", "rabbit", "stick insect"], [8, 5, 4, 3])),
    Y("Proportion",
      num("m6u15s1t02", "Percentage of votes for hamster?", 25, "5/20.", "25%.")),
    M("How do I read and draw these charts?",
      "Bar chart / dot plot: read heights or count dots.",
      "Waffle: count squares – each is 1%.",
      "Pie chart: compare slice sizes; fractions of the whole.",
      "Always give a title and labels."),
    W("Read a bar chart",
      "How many more voted fish than rabbit?",
      [("8 − 4 = 4", "")],
      "4"),
    W("Waffle",
      "Rabbit is 4 out of 20. Squares to shade?",
      [("4/20 = 20%", ""), ("20 squares", "")],
      "20"),
    W("Pie chart fraction",
      "A pie chart slice is a quarter of the circle. Total 60 children. How many?",
      [("¼ of 60", "")],
      "15"),
    W("Choose",
      "Which chart shows 'fish is 40% of all votes' best?",
      [("a pie chart or waffle diagram", "proportion of a whole")],
      "pie chart / waffle"),
    Y("Pie",
      num("m6u15s1t03", "Half a pie chart shows 'walk' for 36 children. How many walk?", 18, "", "18.")),
    ER("Read pie chart sizes as numbers",
       "Two pie charts both have a 'fish' slice of a quarter.",
       ["so the same number of children chose fish in both classes"],
       0,
       "Pie charts show proportions. If the classes have different sizes, the numbers differ.",
       [("same fraction, maybe different numbers", "")],
       "Find the first wrong line.", id="m6u15s1t04"),
    X("Treating pie slices as amounts",
      "Pie charts show fractions of a whole."),
    T("Real life",
      "News, sports and school reports use bar charts, pie charts and waffle diagrams to share survey results."),
    K("What to remember",
      "Bar chart/dot plot: compare frequencies.",
      "Waffle: 100 squares, 1% each.",
      "Pie chart: proportions of a whole.",
      "Title and labels always."),
    stops=[
        (0, mcq("m6u15s1k01", "Before you go on: a good way to show it?", [("a bar chart", True, ""), ("a list of names", False, "")], "", "")),
        (4, num("m6u15s1k02", "16 of 40 pupils voted for fish. What percentage (%) is that?", 40, "Write 16 out of 40 as a fraction. How many out of 100 is it?", "16/40 = 4/10 = 40%.", errs=[(16, "That is the number of votes. How many out of 100 would it be?")])),
        (9, num("m6u15s1k03", "Rabbit got 8 of 40 votes. A waffle diagram has 100 squares. How many squares do we shade for rabbit?", 20, "One square is 1%. What percentage is 8 out of 40?", "8/40 = 20/100, so we shade 20 squares.", errs=[(8, "8 is the number of votes. How many out of 100 would it be?")])),
        (14, num("m6u15s1k04", "Quick check: stick insect got 6 of 40 votes. What percentage (%) is that?", 15, "10% of 40 is 4 votes. How much is 5%?", "6/40 = 15/100 = 15%.", errs=[(6, "That is the number of votes. How many out of 100 would it be?")])),
    ],
    practice={
        "req": [
            num("m6u15s1r01", "Total votes (8, 5, 4, 3)?", 20, "", "", obj="O1"),
            num("m6u15s1r02", "Fish − hamster?", 3, "", "", obj="O1"),
            num("m6u15s1r03", "A waffle has 35 squares shaded. Percentage?", 35, "", "", obj="O1"),
            num("m6u15s1r04", "Pie: quarter of 40 people?", 10, "", "", obj="O1"),
            mcq("m6u15s1r05", "Best for comparing amounts in categories?", [("bar chart", True, ""), ("line graph", False, "")], "", "", obj="O1"),
            num("m6u15s1r06", "Dot plot: 7 dots above 'red'. Votes for red?", 7, "", "", obj="O1"),
            num("m6u15s1r07", "Pie: half of 50?", 25, "", "", obj="O1"),
            mcq("m6u15s1r08", "Each square in a waffle diagram is …", [("1%", True, ""), ("10%", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m6u15s1p01", "30 children; a pie chart slice is ⅓. How many?", 10, "", "", obj="O1"),
            num("m6u15s1p02", "Waffle: 60% shaded for 'yes' out of 40 people. 'Yes' people?", 24, "", "", obj="O1"),
            mcq("m6u15s1p03", "A bar chart's scale goes up in 2s. A bar halfway between 6 and 8 shows …", [("7", True, ""), ("6.5", False, "")], "", "", obj="O1"),
            explain("m6u15s1p04", "Explain when a pie chart is better than a bar chart.", [("showing parts of a whole / proportions", ["whole|proportion|fraction|share|percent"])], 1, "When you want to show how a whole is split into parts (proportions), e.g. 'fish is 40% of all votes'.", "", obj="O1"),
            num("m6u15s1p05", "Waffle: blue 45, red 30, rest green. Green %?", 25, "", "", obj="O1"),
            num("m6u15s1p06", "Pie chart of 80 people: 'car' is ⅜. How many?", 30, "", "", obj="O1"),
            mcq("m6u15s1p07", "A dot plot is most like a …", [("bar chart made of dots", True, ""), ("pie chart", False, "")], "", "", obj="O1"),
            num("m6u15s1p08", "Bar chart: 12, 9, 15, 4. Range?", 11, "", "", obj="O1"),
        ],
        "adv": [
            explain("m6u15s1a01", "* Advanced. Class A (20 pupils) and class B (40 pupils) both have a ¼ 'football' slice. Compare the numbers.", [("A 5, B 10", ["5.*10|10.*5"])], 1, "Class A: ¼ of 20 = 5; class B: ¼ of 40 = 10 – same fraction, different numbers.", "", diff="H", obj="O1"),
            num("m6u15s1a02", "* Advanced. A pie chart has slices of ½, ¼ and ⅛; the rest is 'other' with 6 people. Total people?", 48, "Other = ⅛.", "", diff="VH", obj="O1"),
            mcq("m6u15s1a03", "* Advanced. A bar chart's vertical axis starts at 50 – this can …", [("make differences look bigger", True, ""), ("never mislead", False, "")], "", "", diff="H", obj="O1"),
        ],
        "more": [
            num("m6u15s1m01", "Bars 3, 6, 2. Total?", 11, "", "", obj="O1"),
            num("m6u15s1m02", "Waffle 50 squares shaded. %?", 50, "", "", obj="O1"),
            num("m6u15s1m03", "Pie: quarter of 20?", 5, "", "", obj="O1"),
            num("m6u15s1m04", "Dot plot 4 dots. Votes?", 4, "", "", obj="O1"),
            mcq("m6u15s1m05", "Pie charts show …", [("proportions", True, ""), ("change over time", False, "")], "", "", obj="O1"),
            num("m6u15s1m06", "Waffle 100% squares?", 100, "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 15.2 Frequency diagrams, line graphs and scatter graphs
# =====================================================================================================
NOTES[(15, "15.2")] = L(
    H("Growing sunflower",
      "A class measures their sunflower's height every week, and also records each pupil's height and arm span.",
      "Which kind of graph would show the sunflower growing? Which could show whether taller pupils have longer arms? Think about it before you read on."),
    R("Reading scales",
      "On a scale going up in 5s, halfway between 20 and 25 is 22.5.",
      qq=num("m6u15s2t01", "Halfway between 40 and 50?", 45, "", "45.")),
    I("Frequency diagrams and line graphs",
      "A **frequency diagram** groups measured data (e.g. heights 130–140 cm) with bars touching. A height on the border goes into the upper group.",
      "A **line graph** shows how something **changes over time**: plot points and join them with lines.",
      fig=LG({"min": 0, "max": 6, "step": 1, "label": "Week"}, {"min": 0, "max": 120, "step": 20, "label": "Height (cm)"}, [{"pts": [[0, 10], [1, 22], [2, 40], [3, 60], [4, 82], [5, 100], [6, 112]]}]),
      then=["The sunflower grew fastest between weeks 3 and 4 (22 cm)."]),
    I("Scatter graphs",
      "A **scatter graph** plots pairs of data (height, arm span) as crosses. If the crosses go **up together**, there is a relationship: taller pupils tend to have longer arms.",
      "Don't join the crosses on a scatter graph."),
    Y("Read",
      num("m6u15s2t02", "Sunflower height at week 2 (cm)?", 40, "", "40.")),
    M("How do I choose and read these graphs?",
      "Change over time → line graph.",
      "Grouped measurements → frequency diagram (bars touching).",
      "Two measurements for each person/thing → scatter graph.",
      "Read scales carefully; give titles and labels."),
    W("Growth",
      "Growth from week 1 to week 5?",
      [("100 − 22 = 78", "")],
      "78 cm"),
    W("Between points",
      "Estimate the height at week 3½.",
      [("halfway between 60 and 82", ""), ("about 71", "")],
      "about 71 cm"),
    W("Frequency diagram",
      "Heights in cm: 120–130: 4, 130–140: 9, 140–150: 6. A height of exactly 130 cm goes into 130–140. Most common group?",
      [("130–140", "")],
      "130–140 cm"),
    W("Scatter",
      "Crosses for 'hours of TV' and 'test score' go down from left to right.",
      [("more TV → lower scores (in this data)", "")],
      "as one goes up, the other goes down"),
    Y("Total",
      num("m6u15s2t03", "Frequency diagram groups 4, 9, 6. Pupils?", 19, "", "19.")),
    ER("Joined scatter points",
       "Draw a scatter graph of height and arm span.",
       ["plot the crosses and join them in order"],
       0,
       "Scatter graph crosses are NOT joined – each cross is a separate person.",
       [("plot crosses only", "")],
       "Find the first wrong line.", id="m6u15s2t04"),
    X("Joining points on a scatter graph",
      "Only line graphs join points."),
    T("Real life",
      "Doctors plot children's growth on line graphs; scientists use scatter graphs to look for links."),
    K("What to remember",
      "Line graph: change over time.",
      "Frequency diagram: grouped data, bars touching.",
      "Scatter graph: pairs of data, crosses not joined.",
      "Read scales carefully."),
    stops=[
        (0, mcq("m6u15s2k01", "Before you go on: sunflower growth needs …", [("a line graph", True, ""), ("a pie chart", False, "")], "", "")),
        (4, num("m6u15s2k02", "A sunflower was 45 cm tall in week 3 and 67 cm tall in week 4. How many centimetres did it grow from week 3 to week 4?", 22, "Take the first height away from the second one.", "67 − 45 = 22 cm.", errs=[(112, "You added. How much taller is it in week 4?")])),
        (9, mcq("m6u15s2k03", "Height and arm span → …", [("scatter graph", True, ""), ("line graph", False, "")], "", "")),
        (14, num("m6u15s2k04", "Look at the line graph. How tall is the sunflower at week 6, in centimetres?", 112, "Go up from week 6 to the line. Then go across to the height.", "Up from week 6 to the line, then across: 112 cm.", errs=[(90, "That is week 5.")], fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 6, 'step': 1, 'label': 'Week'}, 'y': {'min': 0, 'max': 120, 'step': 4, 'label': 'Height (cm)'}, 'series': [{'pts': [[1, 10], [2, 25], [3, 45], [4, 67], [5, 90], [6, 112]]}]})),
    ],
    practice={
        "req": [
            num("m6u15s2r01", "Sunflower height at week 0?", 10, "", "", obj="O2"),
            num("m6u15s2r02", "Height at week 5?", 100, "", "", obj="O2"),
            num("m6u15s2r03", "Growth from week 0 to week 6?", 102, "", "", obj="O2"),
            mcq("m6u15s2r04", "Temperature each hour of a day → …", [("line graph", True, ""), ("scatter graph", False, "")], "", "", obj="O2"),
            mcq("m6u15s2r05", "Bars in a frequency diagram for measurements …", [("touch", True, ""), ("have gaps", False, "")], "", "", obj="O2"),
            num("m6u15s2r06", "Groups 3, 7, 5, 1. Total?", 16, "", "", obj="O2"),
            mcq("m6u15s2r07", "Scatter crosses going up together show …", [("as one increases, so does the other", True, ""), ("no link", False, "")], "", "", obj="O2"),
            num("m6u15s2r08", "Halfway between 82 and 100?", 91, "", "", obj="O2"),
        ],
        "prac": [
            num("m6u15s2p01", "Biggest one-week growth for the sunflower (cm)?", 22, "Weeks 3–4.", "", obj="O2"),
            mcq("m6u15s2p02", "When did growth slow down most?", [("weeks 5–6 (12 cm)", True, ""), ("weeks 0–1", False, "")], "", "", obj="O2"),
            mcq("m6u15s2p03", "Heights grouped 120–130, 130–140 … are shown with …", [("a frequency diagram", True, ""), ("a pie chart", False, "")], "", "", obj="O2"),
            explain("m6u15s2p04", "What would a scatter graph of shoe size and favourite number probably look like? Why?", [("no pattern", ["no pattern|random|scattered|no link|no relationship"])], 1, "Crosses all over the place – no pattern – because shoe size and favourite number aren't related.", "", obj="O2"),
            num("m6u15s2p05", "Groups 130–140: 9, 140–150: 6. How many are at least 130 cm?", 15, "", "", obj="O2"),
            mcq("m6u15s2p06", "A line graph sloping down means …", [("decreasing", True, ""), ("increasing", False, "")], "", "", obj="O2"),
            num("m6u15s2p07", "Estimated sunflower height at week 1½ (cm)?", 31, "Halfway between 22 and 40.", "", obj="O2"),
            mcq("m6u15s2p08", "A flat part of a line graph shows …", [("no change", True, ""), ("fastest growth", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m6u15s2a01", "* Advanced. Mean weekly growth of the sunflower over 6 weeks (cm)?", 17, "102 ÷ 6.", "", diff="H", obj="O2"),
            explain("m6u15s2a02", "* Advanced. Why shouldn't you use the sunflower graph to predict its height at week 20?", [("growth slows / stops", ["slow|stop|won't keep|can't keep|not always"])], 1, "Growth is slowing; sunflowers stop growing, so continuing the line would be wrong.", "", diff="H", obj="O2"),
            mcq("m6u15s2a03", "* Advanced. Points on a scatter graph lying close to a rising line show …", [("a strong relationship", True, ""), ("no relationship", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            mcq("m6u15s2m01", "Line graphs show …", [("change over time", True, ""), ("parts of a whole", False, "")], "", "", obj="O2"),
            mcq("m6u15s2m02", "Scatter graphs show …", [("pairs of data", True, ""), ("one list", False, "")], "", "", obj="O2"),
            num("m6u15s2m03", "Height at week 3?", 60, "", "", obj="O2"),
            num("m6u15s2m04", "Groups 2, 4, 6. Total?", 12, "", "", obj="O2"),
            mcq("m6u15s2m05", "Scatter crosses are …", [("not joined", True, ""), ("joined", False, "")], "", "", obj="O2"),
            num("m6u15s2m06", "Halfway between 10 and 22?", 16, "", "", obj="O2"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)

# ---- hand-drawn pictures (Dec 2026): the lesson's sunflower graph; charts drawn from the numbers in the question ----
from maths_notes_v4.pic_primary import hand
_LG = (2, "linegraph")
_bc = lambda labels, values, step=1: {"kind": "barchart", "labels": labels, "values": values, "ymax": -(-max(values) // step) * step + step, "step": step}
hand(NOTES, {
    "s2r01": _LG, "s2r02": _LG, "s2r03": _LG, "s2p01": _LG, "s2p02": _LG, "s2p07": _LG, "s2m03": _LG,
    "s1p08": _bc(["A", "B", "C", "D"], [12, 9, 15, 4]),
    "s1m01": _bc(["A", "B", "C"], [3, 6, 2]),
    "s2r06": _bc(["A", "B", "C", "D"], [3, 7, 5, 1]),
    "s2m04": _bc(["A", "B", "C"], [2, 4, 6]),
    "s2p05": _bc(["130–140", "140–150"], [9, 6]),
    "s1p03": {"kind": "barchart", "labels": ["A"], "values": [7], "ymax": 10, "step": 2},
    "s1a02": {"kind": "pie", "labels": ["½", "¼", "⅛", "other: 6 people"], "values": [4, 2, 1, 1]},
})


# ---- show your working (Dec 2026): a multi-step practice question asks for the working ----
from maths_notes_v4.kit4 import add_figs, steps, tri_pts
add_figs(NOTES, {"m6u15s1a02": steps("m6u15s1a02", "* Advanced. A pie chart has slices of ½, ¼ and ⅛; the rest is 'other' with 6 people. How many people are there in total? Show your working.", 48, [[48]],
    ["½ + ¼ + ⅛ = ⅞", "the rest is ⅛ = 6 people", "8 × 6 = 48"], "Find what fraction is left for 'other', then scale up to the whole.", "½ + ¼ + ⅛ = ⅞, so 'other' is ⅛. ⅛ is 6 people, so the whole is 8 × 6 = 48.",
    traps=[(6, "6 people is only the 'other' slice."), (12, "'Other' is ⅛ of the chart, not ½.")], unit="", diff="H", obj="O1",
    fig={"kind": "pie", "labels": ["½", "¼", "⅛", "other: 6 people"], "values": [4, 2, 1, 1]})})
