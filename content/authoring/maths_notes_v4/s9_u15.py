# -*- coding: utf-8 -*-
"""Stage 9 · Unit 15 Interpreting and discussing results – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
LG = lambda xs, ys, series, **k: dict({"kind": "linegraph", "x": xs, "y": ys, "series": series}, **k)
SL = lambda stems, right, key, left=None, titles=None: dict({"kind": "stemleaf", "stems": stems, "right": right, "key": key}, **({"left": left} if left else {}), **({"titles": titles} if titles else {}))

# =====================================================================================================
# 15.1 Frequency polygons
# =====================================================================================================
NOTES[(15, "15.1")] = L(
    H("Two classes' journeys",
      "Two classes record how long their journey to school takes (minutes). Drawing two bar charts side by side makes them hard to compare.",
      "Is there a clearer way to show both on one graph? Think about it before you read on."),
    R("Grouped frequency",
      "Midpoint of the class 10 ≤ t < 20 is 15.",
      qq=num("m9u15s1t01", "Midpoint of 20 ≤ t < 30?", 25, "", "25.")),
    I("Frequency polygons",
      "A **frequency polygon** plots each class's **frequency** at the class **midpoint**, then joins the points with straight lines.",
      table=[["Time t (min)", "0 ≤ t < 10", "10 ≤ t < 20", "20 ≤ t < 30", "30 ≤ t < 40"], ["Midpoint", "5", "15", "25", "35"], ["Class 9A", "4", "12", "9", "3"], ["Class 9B", "9", "11", "6", "2"]],
      fig=LG({"min": 0, "max": 40, "step": 5, "label": "Time (minutes)"}, {"min": 0, "max": 14, "step": 2, "label": "Frequency"}, [{"pts": [[5, 4], [15, 12], [25, 9], [35, 3]]}, {"pts": [[5, 9], [15, 11], [25, 6], [35, 2]], "dash": True}])),
    I("Comparing with polygons",
      "Two polygons on the same axes show the difference at a glance: 9B's polygon is higher on the left – their journeys are generally **shorter**.",
      "For discrete data, plot at each value (or group midpoint) in the same way.",
      "Don't join the first and last points to the axis unless told to."),
    Y("Plot point",
      mcq("m9u15s1t02", "Class 9A, 20 ≤ t < 30 (frequency 9) is plotted at …", [("(25, 9)", True, ""), ("(20, 9)", False, "Use the midpoint.")], "", "")),
    M("How do I draw a frequency polygon?",
      "Find the midpoint of every class.",
      "Plot (midpoint, frequency) for each class.",
      "Join the points with straight lines (ruler).",
      "Use the same axes for two data sets to compare them."),
    W("Discrete",
      "Goals per match 0–2: 5, 3–5: 8, 6–8: 2. Points?",
      [("midpoints 1, 4, 7", ""), ("(1, 5), (4, 8), (7, 2)", "")],
      "(1, 5), (4, 8), (7, 2)"),
    W("Read back",
      "From 9B's polygon, how many took 10–20 minutes?",
      [("point at (15, 11)", "")],
      "11"),
    W("Compare",
      "Which class has more pupils taking 30 minutes or more?",
      [("9A: 3, 9B: 2", "")],
      "9A"),
    W("Total",
      "How many pupils in 9A?",
      [("4 + 12 + 9 + 3", "")],
      "28"),
    Y("Midpoint",
      num("m9u15s1t03", "Midpoint of 1.5 ≤ m < 2.0?", 1.75, "", "1.75.")),
    ER("Plotted at the class boundary",
       "Plot the class 10 ≤ t < 20 with frequency 12.",
       ["plot (10, 12)"],
       0,
       "Use the midpoint: (15, 12).",
       [("(15, 12)", "")],
       "Find the first wrong line.", id="m9u15s1t04"),
    X("Plotting at the start of the class",
      "Frequency polygons use midpoints."),
    T("Real life",
      "Health services compare age distributions of patients with frequency polygons."),
    K("What to remember",
      "Plot frequency at the class midpoint.",
      "Join with straight lines.",
      "Great for comparing two distributions.",
      "Same axes, a key for each set."),
    stops=[
        (0, mcq("m9u15s1k01", "Before you go on: a clearer way?", [("two frequency polygons on one graph", True, ""), ("two pie charts far apart", False, "")], "", "")),
        (4, mcq("m9u15s1k02", "Points are plotted at …", [("midpoints", True, ""), ("lower boundaries", False, "")], "", "")),
        (9, num("m9u15s1k03", "The graph shows how long pupils travel to school. The dashed line is class 9B. How many pupils are in 9B?", 28, "Each point gives the frequency of one group.", "9 + 11 + 6 + 2 = 28.", errs=[(11, "That is only the highest point. Add all four.")], fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 40, 'step': 5, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 14, 'step': 1, 'label': 'Frequency'}, 'series': [{'pts': [[5, 4], [15, 12], [25, 9], [35, 3]], 'names': ['9A']}, {'pts': [[5, 9], [15, 11], [25, 6], [35, 2]], 'names': ['9B'], 'dash': True}]})),
        (14, mcq("m9u15s1k04", "Quick check: the graph shows how long pupils travel to school. The dashed line is class 9B. Which class has shorter journeys overall?", [("9B", True, ""), ("9A", False, "9A is higher where the times are longer.")], "Which line is higher on the left, where the times are short?", "9B is higher on the left: 9 pupils against 4. After that 9A is higher. So 9B has shorter journeys overall.", fig={'kind': 'linegraph', 'x': {'min': 0, 'max': 40, 'step': 5, 'label': 'Time (minutes)'}, 'y': {'min': 0, 'max': 14, 'step': 1, 'label': 'Frequency'}, 'series': [{'pts': [[5, 4], [15, 12], [25, 9], [35, 3]], 'names': ['9A']}, {'pts': [[5, 9], [15, 11], [25, 6], [35, 2]], 'names': ['9B'], 'dash': True}]})),
    ],
    practice={
        "req": [
            num("m9u15s1r01", "Midpoint of 40 ≤ x < 50?", 45, "", "", obj="O1"),
            num("m9u15s1r02", "Midpoint of 0 ≤ x < 5?", 2.5, "", "", obj="O1"),
            mcq("m9u15s1r03", "Class 60 ≤ m < 70 with frequency 7 plots at …", [("(65, 7)", True, ""), ("(70, 7)", False, "")], "", "", obj="O1"),
            num("m9u15s1r04", "Midpoint of the discrete class 11–15?", 13, "", "", obj="O1"),
            num("m9u15s1r05", "9A: pupils taking less than 20 minutes?", 16, "", "", obj="O1"),
            num("m9u15s1r06", "9B: pupils taking at least 20 minutes?", 8, "", "", obj="O1"),
            mcq("m9u15s1r07", "Frequency polygon points are joined with …", [("straight lines", True, ""), ("a smooth curve", False, "")], "", "", obj="O1"),
            num("m9u15s1r08", "Midpoint of 150 ≤ h < 160?", 155, "", "", obj="O1"),
        ],
        "prac": [
            explain("m9u15s1p01", "Compare the two journey-time polygons in one sentence.", [("9B shorter / more on left", ["9b.*(short|quick|less|lower)|(short|quick).*9b|left"])], 1, "9B's polygon is higher for short times, so 9B's journeys are generally shorter than 9A's.", "", obj="O1"),
            num("m9u15s1p02", "Polygon points (5, 3), (15, 7), (25, 6), (35, 4). Total frequency?", 20, "", "", obj="O1"),
            num("m9u15s1p03", "Same data: estimated mean using midpoints (1 d.p.)?", 20.5, "(15 + 105 + 150 + 140) ÷ 20.", "", tol=0.05, obj="O1"),
            mcq("m9u15s1p04", "Why use polygons instead of two bar charts?", [("easier to compare on one graph", True, ""), ("they show exact values", False, "")], "", "", obj="O1"),
            num("m9u15s1p05", "Masses 2.0 ≤ m < 2.5: midpoint?", 2.25, "", "", obj="O1"),
            mcq("m9u15s1p06", "Modal class of 9A?", [("10 ≤ t < 20", True, ""), ("20 ≤ t < 30", False, "")], "", "", obj="O1"),
            num("m9u15s1p07", "A polygon point at (45, 6) for classes of width 10. Class?", 40, "Lower boundary.", "", obj="O1"),
            mcq("m9u15s1p08", "A polygon that peaks further right shows values that are generally …", [("larger", True, ""), ("smaller", False, "")], "", "", obj="O1"),
        ],
        "adv": [
            explain("m9u15s1a01", "* Advanced. Why can't you read an exact individual value from a frequency polygon?", [("grouped data", ["group|class|midpoint|range|don't know"])], 1, "The data is grouped – each point only gives how many values fall in a class, not the individual values.", "", diff="H", obj="O1"),
            num("m9u15s1a02", "* Advanced. 9A and 9B combined: number taking 10–30 minutes?", 38, "12 + 9 + 11 + 6.", "", diff="H", obj="O1"),
            mcq("m9u15s1a03", "* Advanced. Two groups of very different sizes – compare polygons fairly by …", [("using percentages or relative frequencies", True, ""), ("using raw frequencies", False, "")], "", "", diff="VH", obj="O1"),
        ],
        "more": [
            num("m9u15s1m01", "Midpoint of 10 ≤ x < 20?", 15, "", "", obj="O1"),
            num("m9u15s1m02", "Midpoint of 0 ≤ x < 2?", 1, "", "", obj="O1"),
            mcq("m9u15s1m03", "(midpoint, frequency) → …", [("plot", True, ""), ("ignore", False, "")], "", "", obj="O1"),
            num("m9u15s1m04", "Frequencies 2, 5, 3. Total?", 10, "", "", obj="O1"),
            num("m9u15s1m05", "Midpoint of 100 ≤ x < 120?", 110, "", "", obj="O1"),
            mcq("m9u15s1m06", "Polygons help to …", [("compare distributions", True, ""), ("show proportions of a whole", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 15.2 Scatter graphs
# =====================================================================================================
NOTES[(15, "15.2")] = L(
    H("Ice-cream sales",
      "A beach kiosk records the noon temperature and the number of ice creams sold on 10 days.",
      "Do hotter days mean more sales? How could a graph show this? Think about it before you read on."),
    R("Plotting points",
      "Plot (x, y) pairs on axes with suitable scales.",
      qq=mcq("m9u15s2t01", "A scatter graph shows …", [("pairs of values for the same items", True, ""), ("proportions of a whole", False, "")], "", "")),
    I("Correlation",
      "A **scatter graph** plots two variables for each item. The pattern shows **correlation**:",
      table=[["Correlation", "Pattern", "Example"], ["positive", "as one increases, so does the other", "temperature and ice-cream sales"], ["negative", "as one increases, the other decreases", "age of a car and its value"], ["none", "no clear pattern", "height and exam mark"]],
      fig=LG({"min": 15, "max": 35, "step": 5, "label": "Temperature (°C)"}, {"min": 0, "max": 120, "step": 20, "label": "Ice creams sold"}, [{"pts": [[18, 22], [20, 30], [22, 41], [24, 45], [25, 58], [27, 62], [28, 75], [30, 80], [32, 95], [33, 101]], "line": False}, {"pts": [[16, 12], [34, 106]], "dots": False, "dash": True}])),
    I("Line of best fit",
      "If there is correlation, draw a **line of best fit**: a straight line through the middle of the points, with roughly equal numbers of points either side (it doesn't have to go through the origin).",
      "Use it to **estimate**: at 26 °C, read up to the line → about 64 ice creams.",
      "Only estimate **within** the range of the data – predicting at 45 °C is unreliable. Correlation does not prove one thing causes the other."),
    Y("Type",
      mcq("m9u15s2t02", "Hours of revision and number of mistakes in a test: likely correlation?", [("negative", True, ""), ("positive", False, "")], "", "")),
    M("How do I use a scatter graph?",
      "Plot each pair as a point (cross).",
      "Describe the correlation: positive, negative or none (strong or weak).",
      "Draw a line of best fit through the middle of the points.",
      "Estimate values from the line, only within the data range."),
    W("Describe",
      "Points rise steeply from left to right and are close to a line.",
      [("strong positive correlation", "")],
      "strong positive"),
    W("Estimate",
      "Line of best fit through (16, 12) and (34, 106). Estimate sales at 30 °C.",
      [("gradient ≈ 94/18 ≈ 5.2 per °C", ""), ("12 + 14 × 5.2 ≈ 85", "")],
      "about 85"),
    W("Outlier",
      "One day at 30 °C only 20 ice creams were sold (the kiosk shut early).",
      [("an outlier – ignore it when drawing the line", "")],
      "outlier"),
    W("Causation",
      "Ice-cream sales and sunburn cases are positively correlated.",
      [("both are caused by hot sunny weather", "")],
      "correlation, not cause"),
    Y("Unreliable",
      mcq("m9u15s2t03", "Using the line to predict sales at 50 °C is …", [("unreliable – outside the data", True, ""), ("reliable", False, "")], "", "")),
    ER("Line through the origin",
       "Draw a line of best fit for the ice-cream data.",
       ["start the line at (0, 0)"],
       0,
       "A line of best fit follows the points; it need not pass through the origin.",
       [("draw through the middle of the points", "")],
       "Find the first wrong line.", id="m9u15s2t04"),
    X("Forcing the line through (0, 0)",
      "Follow the trend of the points instead."),
    T("Real life",
      "Doctors look at scatter graphs of height and weight; businesses compare advertising and sales."),
    K("What to remember",
      "Positive, negative or no correlation.",
      "Line of best fit through the middle of the points.",
      "Estimate within the data range only.",
      "Correlation ≠ causation."),
    stops=[
        (0, mcq("m9u15s2k01", "Before you go on: best graph?", [("a scatter graph", True, ""), ("a pie chart", False, "")], "", "")),
        (4, mcq("m9u15s2k02", "Temperature and sales show …", [("positive correlation", True, ""), ("negative correlation", False, "")], "", "")),
        (9, num("m9u15s2k03", "The graph shows the ice creams a kiosk sold on 10 days, and the line of best fit. About how many ice creams do you expect at 26 °C?", 64, "Go up from 26 to the line, then across to the other scale.", "At 26 °C the line is at about 64.", tol=5, fig={'kind': 'linegraph', 'x': {'min': 10, 'max': 36, 'step': 2, 'label': 'Temperature (°C)'}, 'y': {'min': 0, 'max': 120, 'step': 10, 'label': 'Ice creams sold'}, 'series': [{'pts': [[14, 10], [16, 18], [18, 22], [20, 30], [22, 41], [24, 50], [27, 68], [29, 80], [31, 86], [34, 104]], 'line': False}, {'pts': [[16, 12], [34, 106]], 'c': '#E2483D', 'dots': False}]})),
        (14, mcq("m9u15s2k04", "Quick check: correlation proves cause?", [("No", True, ""), ("Yes", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u15s2r01", "Age of a car and its value:", [("negative", True, ""), ("positive", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r02", "Height and arm span:", [("positive", True, ""), ("none", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r03", "Shoe size and maths mark:", [("none", True, ""), ("positive", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r04", "Outside temperature and heating cost:", [("negative", True, ""), ("positive", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r05", "Line of best fit should …", [("follow the trend through the middle", True, ""), ("join every point", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r06", "Points spread widely but rise overall:", [("weak positive", True, ""), ("strong negative", False, "")], "", "", obj="O2"),
            mcq("m9u15s2r07", "A point far from the rest is …", [("an outlier", True, ""), ("the mean", False, "")], "", "", obj="O2"),
            num("m9u15s2r08", "Line y = 5x − 80 (y sales, x °C). Estimate at 28 °C?", 60, "", "", obj="O2"),
        ],
        "prac": [
            explain("m9u15s2p01", "Describe the correlation between temperature and ice-cream sales and explain what it means.", [("positive", ["positive"]), ("hotter → more sales", ["hotter|warmer|more|increase"])], 2, "Strong positive correlation: on hotter days the kiosk generally sells more ice creams.", "", obj="O2"),
            num("m9u15s2p02", "Line through (16, 12) and (34, 106). Estimated sales at 22 °C (nearest whole)?", 43, "12 + 6 × 94/18.", "", tol=1, obj="O2"),
            mcq("m9u15s2p03", "Using that line at 5 °C gives a negative number. This shows …", [("predictions outside the data can fail", True, ""), ("ice creams can be negative", False, "")], "", "", obj="O2"),
            explain("m9u15s2p04", "Give an example of two variables with positive correlation where one does not cause the other.", [("example", ["and"]), ("third factor / not cause", ["cause|both|weather|third|because of"])], 2, "e.g. ice-cream sales and drownings: both rise in hot weather, but one doesn't cause the other.", "", obj="O2"),
            mcq("m9u15s2p05", "Strong negative correlation looks like …", [("points close to a falling line", True, ""), ("points scattered randomly", False, "")], "", "", obj="O2"),
            num("m9u15s2p06", "Line: mark = 3 × hours + 40. Estimate for 8 hours of revision?", 64, "", "", obj="O2"),
            mcq("m9u15s2p07", "From Question 6, using 30 hours (mark 130%) is …", [("unrealistic extrapolation", True, ""), ("a good estimate", False, "")], "", "", obj="O2"),
            mcq("m9u15s2p08", "Ignore an outlier when drawing the line if …", [("it is caused by an unusual event", True, ""), ("it is above the line", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m9u15s2a01", "* Advanced. Line of best fit passes through (2, 30) and (10, 70). Estimate y at x = 7.", 55, "Gradient 5.", "", diff="H", obj="O2"),
            explain("m9u15s2a02", "* Advanced. Why is a line of best fit useful even when the points don't lie exactly on it?", [("shows trend / estimate", ["trend|estimate|predict|general"])], 1, "It summarises the overall trend, so you can make sensible estimates even though individual points vary.", "", diff="H", obj="O2"),
            mcq("m9u15s2a03", "* Advanced. A scatter graph of 5 points shows positive correlation. Conclusion?", [("weak evidence – too few points", True, ""), ("definitely a strong link", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            mcq("m9u15s2m01", "Practice time and skill:", [("positive", True, ""), ("negative", False, "")], "", "", obj="O2"),
            mcq("m9u15s2m02", "Speed and journey time (fixed distance):", [("negative", True, ""), ("positive", False, "")], "", "", obj="O2"),
            mcq("m9u15s2m03", "Eye colour and height:", [("none", True, ""), ("positive", False, "")], "", "", obj="O2"),
            mcq("m9u15s2m04", "A scatter graph uses …", [("pairs of data", True, ""), ("one list", False, "")], "", "", obj="O2"),
            num("m9u15s2m05", "y = 2x + 10 at x = 15?", 40, "", "", obj="O2"),
            mcq("m9u15s2m06", "Estimating outside the data is called …", [("extrapolation", True, ""), ("interpolation", False, "")], "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 15.3 Back-to-back stem-and-leaf diagrams
# =====================================================================================================
NOTES[(15, "15.3")] = L(
    H("Two basketball teams",
      "A coach records the points scored by two teams in 12 matches each: the Hawks and the Owls.",
      "How can one diagram show both teams' scores, in order, so you can compare them? Think about it before you read on."),
    R("Stem-and-leaf",
      "Stems are tens, leaves are units, in order, with a key.",
      qq=num("m9u15s3t01", "Key 4 | 7 = 47. What is 5 | 2?", 52, "", "52.")),
    I("Back-to-back diagrams",
      "A **back-to-back stem-and-leaf diagram** shares one set of stems. One team's leaves go to the **right**, the other's to the **left**, each in order **outwards from the stem**.",
      fig=SL([3, 4, 5, 6], [[4, 8], [1, 3, 5, 6, 9], [0, 2, 7], [1, 4]], "Key: Hawks 5 | 0 = 50; Owls 2 | 4 = 42 (leaf | stem)", left=[[2, 6, 9], [0, 1, 2, 4, 7], [3, 5, 8], [0]], titles=["Owls", "Hawks"]),
      then=["Read left leaves **backwards**: on the left of stem 4, the leaf 2 means 42. Give a key for each side."]),
    I("Comparing",
      "Hawks: 34, 38, 41, 43, 45, 46, 49, 50, 52, 57, 61, 64 → median (46 + 49)/2 = **47.5**, range 64 − 34 = **30**.",
      "Owls: 32, 36, 39, 40, 41, 42, 44, 47, 53, 55, 58, 60 → median (42 + 44)/2 = **43**, range 60 − 32 = **28**.",
      "The Hawks scored more on average (higher median); the spreads are similar."),
    Y("Read",
      num("m9u15s3t02", "Owls' highest score?", 60, "", "60.")),
    M("How do I draw and use a back-to-back diagram?",
      "Write the stems in a column.",
      "Put one set's leaves on the right, the other's on the left, ordered outwards.",
      "Add a key for each side.",
      "Find median and range of each set, then compare in context."),
    W("Median",
      "Hawks' median from 12 values.",
      [("6th and 7th values: 46, 49", ""), ("47.5", "")],
      "47.5"),
    W("Range",
      "Owls' range.",
      [("60 − 32", "")],
      "28"),
    W("Count",
      "How many Owls scores were in the 40s?",
      [("leaves left of 4: 0, 1, 2, 4, 7", "")],
      "5"),
    W("Conclusion",
      "Compare the teams.",
      [("Hawks' median higher → scored more on average", ""), ("ranges similar → similar consistency", "")],
      "Hawks generally scored more"),
    Y("Count",
      num("m9u15s3t03", "How many Hawks scores were 50 or more?", 5, "50, 52, 57, 61, 64.", "5.")),
    ER("Left leaves read the wrong way",
       "On the Owls' side, stem 3 shows the leaves 9 6 2 (written right to left, so 2 is next to the stem).",
       ["the smallest value is 39"],
       0,
       "Left leaves increase outwards from the stem: the values are 32, 36, 39, so the smallest is 32.",
       [("smallest Owls score = 32", "")],
       "Find the first wrong line.", id="m9u15s3t04"),
    X("Misreading the left side",
      "Leaves on the left still combine with the stem: stem then leaf."),
    T("Real life",
      "Sports analysts and doctors compare two groups (before/after, boys/girls) with back-to-back diagrams."),
    K("What to remember",
      "One stem column, leaves both sides.",
      "Order leaves outwards from the stem.",
      "Key for each side.",
      "Compare medians and ranges."),
    stops=[
        (0, mcq("m9u15s3k01", "Before you go on: one diagram for two sets?", [("back-to-back stem-and-leaf", True, ""), ("pie chart", False, "")], "", "")),
        (4, num("m9u15s3k02", "The diagram shows the scores of two basketball teams, in points. What was the Hawks' lowest score?", 34, "The Hawks are on the right. Read the stem first, then the leaf.", "Stem 3, leaf 4: 34.", errs=[(4, "That is only the leaf. Read the stem, too."), (32, "That is the Owls' lowest score.")], fig={'kind': 'stemleaf', 'stems': [3, 4, 5, 6], 'left': [[2, 6, 9], [0, 1, 2, 4, 7], [3, 5, 8], [0]], 'right': [[4, 8], [1, 3, 5, 6, 9], [0, 2, 7], [1, 4]], 'titles': ['Owls', 'Hawks'], 'key': 'Key: 4 | 1 = 41 for the Hawks · 2 | 3 = 32 for the Owls'})),
        (9, num("m9u15s3k03", "The diagram shows the scores of two basketball teams, in points. What is the Owls' median?", 43, "The Owls have 12 scores, so the median is halfway between the 6th and the 7th.", "The 6th is 42 and the 7th is 44: the median is 43.", errs=[(47.5, "That is the Hawks' median."), (46, "That is halfway between the lowest and the highest score.")], fig={'kind': 'stemleaf', 'stems': [3, 4, 5, 6], 'left': [[2, 6, 9], [0, 1, 2, 4, 7], [3, 5, 8], [0]], 'right': [[4, 8], [1, 3, 5, 6, 9], [0, 2, 7], [1, 4]], 'titles': ['Owls', 'Hawks'], 'key': 'Key: 4 | 1 = 41 for the Hawks · 2 | 3 = 32 for the Owls'})),
        (14, mcq("m9u15s3k04", "Quick check: the diagram shows the scores of two basketball teams, in points. Which team has the higher median?", [("Hawks", True, ""), ("Owls", False, "The Owls’ median is 43. Find the Hawks’ median, too.")], "Each team has 12 scores, so the median is halfway between the 6th and the 7th.", "Hawks: 46 and 49, so 47.5. Owls: 42 and 44, so 43.", fig={'kind': 'stemleaf', 'stems': [3, 4, 5, 6], 'left': [[2, 6, 9], [0, 1, 2, 4, 7], [3, 5, 8], [0]], 'right': [[4, 8], [1, 3, 5, 6, 9], [0, 2, 7], [1, 4]], 'titles': ['Owls', 'Hawks'], 'key': 'Key: 4 | 1 = 41 for the Hawks · 2 | 3 = 32 for the Owls'})),
    ],
    practice={
        "req": [
            num("m9u15s3r01", "Hawks' range?", 30, "", "", obj="O3"),
            num("m9u15s3r02", "Owls' lowest?", 32, "", "", obj="O3"),
            num("m9u15s3r03", "Hawks scores in the 40s?", 5, "", "", obj="O3"),
            num("m9u15s3r04", "Owls scores of 50 or more?", 4, "", "", obj="O3"),
            num("m9u15s3r05", "Hawks' highest?", 64, "", "", obj="O3"),
            num("m9u15s3r06", "How many matches altogether?", 24, "", "", obj="O3"),
            mcq("m9u15s3r07", "Left-side leaves are ordered …", [("outwards from the stem", True, ""), ("towards the stem", False, "")], "", "", obj="O3"),
            num("m9u15s3r08", "Hawks' median?", 47.5, "", "", obj="O3"),
        ],
        "prac": [
            num("m9u15s3p01", "Hawks' mean (1 d.p.)?", 48.3, "580 ÷ 12.", "", tol=0.05, obj="O3"),
            num("m9u15s3p02", "Owls' mean (1 d.p.)?", 45.6, "547 ÷ 12.", "", tol=0.05, obj="O3"),
            explain("m9u15s3p03", "Compare the two teams using an average and the range.", [("Hawks higher average", ["hawks.*(higher|more|better)|(higher|more).*hawks"]), ("similar range/spread", ["range|spread|consistent|similar"])], 2, "The Hawks' median (47.5) is higher than the Owls' (43), so they scored more on average; the ranges (30 and 28) are similar, so both were about equally consistent.", "", obj="O3"),
            num("m9u15s3p04", "Number of matches where either team scored over 55?", 5, "Hawks 57, 61, 64; Owls 58, 60.", "", obj="O3"),
            mcq("m9u15s3p05", "Why use a back-to-back diagram rather than two pie charts?", [("keeps all values and compares directly", True, ""), ("shows proportions", False, "")], "", "", obj="O3"),
            num("m9u15s3p06", "Owls' scores in the 30s as a fraction of 12 (decimal, 2 d.p.)?", 0.25, "", "", obj="O3"),
            mcq("m9u15s3p07", "If both sets have 12 values, the median is the mean of the …", [("6th and 7th", True, ""), ("6th only", False, "")], "", "", obj="O3"),
            num("m9u15s3p08", "Difference between the medians?", 4.5, "", "", obj="O3"),
        ],
        "adv": [
            explain("m9u15s3a01", "* Advanced. The Owls play one more match and score 75. How do the median and range change?", [("range increases to 43", ["43|bigger|increase"]), ("median now 7th value 44", ["44|median"])], 2, "The range becomes 75 − 32 = 43; with 13 values the median is the 7th, 44.", "", diff="VH", obj="O3"),
            mcq("m9u15s3a02", "* Advanced. Which statistic is least affected by one very high score?", [("median", True, ""), ("range", False, "")], "", "", diff="H", obj="O3"),
            num("m9u15s3a03", "* Advanced. Hawks' interquartile idea: median of the lower six scores?", 42, "34, 38, 41, 43, 45, 46 → (41 + 43)/2.", "", diff="VH", obj="O3"),
        ],
        "more": [
            num("m9u15s3m01", "Key 3 | 4 = 34. 6 | 1 = ?", 61, "", "", obj="O3"),
            num("m9u15s3m02", "Range of 32 and 60?", 28, "", "", obj="O3"),
            num("m9u15s3m03", "Median of 41, 43, 45?", 43, "", "", obj="O3"),
            mcq("m9u15s3m04", "Back-to-back diagrams compare …", [("two data sets", True, ""), ("one data set", False, "")], "", "", obj="O3"),
            num("m9u15s3m05", "Median of 10, 20, 30, 40?", 25, "", "", obj="O3"),
            mcq("m9u15s3m06", "Each side needs …", [("a key", True, ""), ("a title only", False, "")], "", "", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 15.4 Statistics for grouped data
# =====================================================================================================
NOTES[(15, "15.4")] = L(
    H("Phone battery life",
      "A reviewer tests 40 phones and groups their battery life (hours) into classes. She has lost the individual results.",
      "Can she still find an average? How accurate will it be? Think about it before you read on."),
    R("Mean from a frequency table",
      "Mean = Σ(value × frequency) ÷ Σ frequency.",
      qq=num("m9u15s4t01", "Values 1, 2, 3 with frequencies 2, 5, 3. Mean?", 2.1, "21 ÷ 10.", "2.1.")),
    I("Estimating the mean",
      "With grouped data we don't know the exact values, so use each **class midpoint** as an estimate:",
      table=[["Battery life t (h)", "Frequency f", "Midpoint x", "f × x"], ["10 ≤ t < 15", "6", "12.5", "75"], ["15 ≤ t < 20", "14", "17.5", "245"], ["20 ≤ t < 25", "12", "22.5", "270"], ["25 ≤ t < 30", "8", "27.5", "220"], ["Total", "40", "", "810"]],
      then=["**Estimated mean** = 810 ÷ 40 = **20.25 h**."]),
    I("Modal class, median class, range",
      "**Modal class**: the class with the highest frequency → 15 ≤ t < 20.",
      "**Median class**: the class containing the middle value. 40 values → the 20th and 21st: running totals 6, 20, 32 … → the 20th is in 15 ≤ t < 20, the 21st in 20 ≤ t < 25 – so the median is around 20 h.",
      "**Estimated range**: largest possible − smallest possible = 30 − 10 = 20 h (an upper estimate)."),
    Y("Modal class",
      mcq("m9u15s4t02", "Frequencies 3, 9, 11, 7 for classes A–D. Modal class?", [("C", True, ""), ("B", False, "")], "", "")),
    M("How do I find statistics from grouped data?",
      "Find each class midpoint.",
      "Multiply midpoint × frequency; add the products and the frequencies.",
      "Estimated mean = Σfx ÷ Σf.",
      "Modal class = highest frequency; median class from running totals."),
    W("Mean",
      "Masses (kg): 0–10: 4, 10–20: 10, 20–30: 6.",
      [("Σfx = 4×5 + 10×15 + 6×25 = 320", ""), ("320 ÷ 20 = 16", "")],
      "16 kg (estimate)"),
    W("Median class",
      "Same data: where is the median?",
      [("20 values → 10th and 11th", ""), ("running totals 4, 14", "both in 10–20")],
      "10 ≤ m < 20"),
    W("Why an estimate?",
      "Why is 20.25 h only an estimate?",
      [("midpoints replace unknown actual values", "")],
      "values inside each class are unknown"),
    W("Compare groups",
      "Brand A: estimated mean 20.25 h; Brand B: 18.9 h; ranges 20 and 15.",
      [("A lasts longer on average", ""), ("B is more consistent", "")],
      "A longer; B more consistent"),
    Y("Mean",
      num("m9u15s4t03", "Classes 0–4 (f 5), 4–8 (f 5). Estimated mean?", 4, "(2×5 + 6×5) ÷ 10.", "4.")),
    ER("Divided by the number of classes",
       "Estimated mean of the battery data.",
       ["810 ÷ 4 classes = 202.5 h"],
       0,
       "Divide by the total frequency (40 phones): 810 ÷ 40 = 20.25 h.",
       [("810 ÷ 40 = 20.25", "")],
       "Find the first wrong line.", id="m9u15s4t04"),
    X("Dividing by the number of classes",
      "Divide Σfx by Σf, the number of data values."),
    T("Real life",
      "Census data, exam results and product tests are often grouped – statisticians estimate the mean with midpoints."),
    K("What to remember",
      "Use midpoints to estimate.",
      "Estimated mean = Σfx ÷ Σf.",
      "Modal class: highest frequency.",
      "Median class: from running totals."),
    stops=[
        (0, mcq("m9u15s4k01", "Before you go on: can she find an average?", [("Yes – an estimate", True, ""), ("No", False, "")], "", "")),
        (4, num("m9u15s4k02", "The table shows the battery life t of 40 phones, in hours, with the midpoints. What is the estimated mean?", 20.25, "Divide the total of f × x by the number of phones.", "810 ÷ 40 = 20.25 hours.", errs=[(202.5, "Divide by the 40 phones, not by the 4 classes."), (20, "That is the mean of the midpoints. Some classes have more phones than others.")], data={'head': ['Battery life t (h)', 'f', 'Midpoint x', 'f × x'], 'rows': [['10 ≤ t < 15', '6', '12.5', '75'], ['15 ≤ t < 20', '14', '17.5', '245'], ['20 ≤ t < 25', '12', '22.5', '270'], ['25 ≤ t < 30', '8', '27.5', '220'], ['Total', '40', '', '810']]})),
        (9, mcq("m9u15s4k03", "The table shows the battery life t of 40 phones, in hours. Which is the modal class?", [("15 ≤ t < 20", True, ""), ("20 ≤ t < 25", False, "This class has 12 phones. One class has more.")], "The modal class is the class with the highest frequency.", "14 phones is the highest frequency: 15 ≤ t < 20.", data={'head': ['Battery life t (h)', 'Phones'], 'rows': [['10 ≤ t < 15', '6'], ['15 ≤ t < 20', '14'], ['20 ≤ t < 25', '12'], ['25 ≤ t < 30', '8']]})),
        (14, num("m9u15s4k04", "Quick check: the table shows the battery life t of 40 phones, in hours. Estimate the range: the largest possible value minus the smallest possible value.", 20, "Where does the first class begin? Where does the last class end?", "30 − 10 = 20 hours.", errs=[(15, "That is from midpoint to midpoint. Use the ends of the classes."), (8, "Those are frequencies. Use the hours.")], data={'head': ['Battery life t (h)', 'Phones'], 'rows': [['10 ≤ t < 15', '6'], ['15 ≤ t < 20', '14'], ['20 ≤ t < 25', '12'], ['25 ≤ t < 30', '8']]})),
    ],
    practice={
        "req": [
            num("m9u15s4r01", "Midpoints 5, 15, 25; frequencies 2, 6, 2. Estimated mean?", 15, "", "", obj="O4"),
            num("m9u15s4r02", "Midpoints 10, 30; frequencies 3, 1. Estimated mean?", 15, "", "", obj="O4"),
            mcq("m9u15s4r03", "Frequencies 4, 12, 9. Modal class is the …", [("second", True, ""), ("third", False, "")], "", "", obj="O4"),
            num("m9u15s4r04", "25 values. Median is the … th value?", 13, "", "", obj="O4"),
            num("m9u15s4r05", "Classes 0–10, 10–20, 20–30 with f 7, 8, 5. Running total after 2 classes?", 15, "", "", obj="O4"),
            mcq("m9u15s4r06", "Same: median class (10th and 11th values)?", [("10–20", True, ""), ("0–10", False, "")], "", "", obj="O4"),
            num("m9u15s4r07", "Same: estimated mean?", 14, "(35 + 120 + 125) ÷ 20.", "", obj="O4"),
            num("m9u15s4r08", "Classes from 40 to 90. Estimated range?", 50, "", "", obj="O4"),
        ],
        "prac": [
            num("m9u15s4p01", "Heights 150–160 (f 3), 160–170 (f 9), 170–180 (f 8). Estimated mean (cm)?", 167.5, "3350 ÷ 20.", "", obj="O4"),
            mcq("m9u15s4p02", "Same: median class?", [("160–170", True, ""), ("170–180", False, "")], "", "", obj="O4"),
            explain("m9u15s4p03", "Explain why the mean from grouped data is only an estimate.", [("midpoints used", ["midpoint"]), ("actual values unknown", ["unknown|don't know|exact|actual|individual"])], 2, "We use midpoints in place of the actual values, which we don't know, so the result is approximate.", "", obj="O4"),
            num("m9u15s4p04", "Times 0–20 (f 10), 20–40 (f 15), 40–60 (f 5). Estimated mean (1 d.p.)?", 26.7, "800 ÷ 30.", "", tol=0.05, obj="O4"),
            mcq("m9u15s4p05", "Same: modal class?", [("20–40", True, ""), ("0–20", False, "")], "", "", obj="O4"),
            num("m9u15s4p06", "Same: estimated total time for all 30?", 800, "", "", obj="O4"),
            mcq("m9u15s4p07", "Group A estimated mean 25, range 60; B mean 28, range 30. Conclusion?", [("B higher on average and more consistent", True, ""), ("A higher on average", False, "")], "", "", obj="O4"),
            num("m9u15s4p08", "Frequencies 6, 14, 12, 8. Running totals: the 21st value is in class number?", 3, "6, 20, 32.", "", obj="O4"),
        ],
        "adv": [
            num("m9u15s4a01", "* Advanced. Classes 0–10 (f x), 10–20 (f 14) have estimated mean 12. x?", 6, "(5x + 210)/(x + 14) = 12.", "", diff="VH", obj="O4"),
            explain("m9u15s4a02", "* Advanced. Why might the estimated range be larger than the actual range?", [("uses class boundaries", ["boundar|ends|extreme|limits"]), ("actual values may not reach them", ["may not|not actually|inside|within"])], 2, "It uses the outer class boundaries, but the actual smallest and largest values are probably inside those classes.", "", diff="H", obj="O4"),
            mcq("m9u15s4a03", "* Advanced. Narrower classes make the estimated mean …", [("usually more accurate", True, ""), ("less accurate", False, "")], "", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m9u15s4m01", "Midpoint of 30–40?", 35, "", "", obj="O4"),
            num("m9u15s4m02", "Midpoints 1, 3; f 1, 1. Mean?", 2, "", "", obj="O4"),
            mcq("m9u15s4m03", "Modal class = highest …", [("frequency", True, ""), ("midpoint", False, "")], "", "", obj="O4"),
            num("m9u15s4m04", "Σfx = 300, Σf = 20. Mean?", 15, "", "", obj="O4"),
            num("m9u15s4m05", "40 values: median between the 20th and …th?", 21, "", "", obj="O4"),
            num("m9u15s4m06", "Classes 0 to 50. Estimated range?", 50, "", "", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 15.5 Representing data
# =====================================================================================================
NOTES[(15, "15.5")] = L(
    H("Health report",
      "A school nurse has five data sets: favourite sports, heights of students, height vs arm span, Year 7 vs Year 9 reaction times, and monthly sick days. She must present them in a report.",
      "Which chart suits each data set? Think about it before you read on."),
    R("Charts you know",
      "Bar, pie, line, frequency diagram, frequency polygon, scatter, stem-and-leaf, Venn, Carroll …",
      qq=mcq("m9u15s5t01", "To show a relationship between two variables, use …", [("a scatter graph", True, ""), ("a pie chart", False, "")], "", "")),
    I("Choosing a representation",
      table=[["Data / purpose", "Good choice"], ["categories (favourite sport)", "bar chart or pie chart"], ["continuous, one group (heights)", "frequency diagram or polygon"], ["two variables (height vs arm span)", "scatter graph"], ["compare two groups' distributions", "back-to-back stem-and-leaf or two frequency polygons"], ["change over time (sick days)", "time series / line graph"], ["sorting by features", "Venn or Carroll diagram"], ["key facts for the public", "infographic"]]),
    I("Justifying and criticising",
      "**Justify** a choice by linking it to the data type and the question: 'A scatter graph, because each student gives a pair of measurements and I want to see whether they are related.'",
      "**Criticise** charts that mislead: missing labels or scales, axes not starting at zero, 3D effects, pie charts for data that don't make a whole, unequal class widths.",
      "An **infographic** combines charts, icons and key numbers – it must still be accurate."),
    Y("Choose",
      mcq("m9u15s5t02", "Monthly sick days over a year?", [("time series graph", True, ""), ("Venn diagram", False, "")], "", "")),
    M("How do I choose how to represent data?",
      "Identify the type of data and how many variables.",
      "Decide the purpose: compare, show proportion, trend, relationship, distribution.",
      "Choose the chart that best shows that purpose.",
      "Justify the choice and check it isn't misleading."),
    W("Two distributions",
      "Year 7 vs Year 9 reaction times (20 each).",
      [("small sets, keep values, compare", "back-to-back stem-and-leaf")],
      "back-to-back stem-and-leaf"),
    W("Large continuous set",
      "Heights of 300 students.",
      [("grouped frequency diagram / polygon", "")],
      "frequency diagram"),
    W("Criticise",
      "A pie chart of 'how many hours of sleep' in 4 overlapping categories (6+, 7+, 8+, 9+).",
      [("categories overlap, so they don't make one whole", "")],
      "unsuitable – use a bar chart or frequency diagram"),
    W("Misleading",
      "A bar chart's axis starts at 90 to show 92% vs 95% attendance.",
      [("difference looks huge", "")],
      "start the axis at 0 or show a break"),
    Y("Choose",
      mcq("m9u15s5t03", "Height vs arm span for 30 students?", [("scatter graph", True, ""), ("pie chart", False, "")], "", "")),
    ER("Pie chart for a trend",
       "Show how the number of sick days changed each month.",
       ["use a pie chart of the 12 months"],
       0,
       "A pie chart hides the order of the months. Use a time series graph to show the trend.",
       [("time series graph", "")],
       "Find the first wrong line.", id="m9u15s5t04"),
    X("Choosing a chart that hides the message",
      "Match the chart to the purpose."),
    T("Real life",
      "Public-health infographics, news graphics and company reports all depend on choosing honest, clear charts."),
    K("What to remember",
      "Match chart to data type and purpose.",
      "Scatter for relationships; time series for trends; polygons or back-to-back for comparing distributions.",
      "Justify your choice.",
      "Spot and avoid misleading features."),
    stops=[
        (0, mcq("m9u15s5k01", "Before you go on: height vs arm span?", [("scatter graph", True, ""), ("Venn diagram", False, "")], "", "")),
        (4, mcq("m9u15s5k02", "Favourite sports?", [("bar or pie chart", True, ""), ("scatter graph", False, "")], "", "")),
        (9, mcq("m9u15s5k03", "Overlapping categories in a pie chart are …", [("misleading", True, ""), ("fine", False, "")], "", "")),
        (14, mcq("m9u15s5k04", "Quick check: compare two classes' marks with exact values?", [("back-to-back stem-and-leaf", True, ""), ("pie charts", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m9u15s5r01", "Proportion of energy from each source?", [("pie chart", True, ""), ("scatter graph", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r02", "Masses of 200 parcels?", [("frequency diagram", True, ""), ("Venn diagram", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r03", "Rainfall each week for a term?", [("time series graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r04", "Engine size vs fuel use?", [("scatter graph", True, ""), ("bar chart", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r05", "Two classes' test scores (15 each)?", [("back-to-back stem-and-leaf", True, ""), ("one pie chart", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r06", "Students who study French, Spanish or both?", [("Venn diagram", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r07", "Comparing two groups' grouped times on one graph?", [("two frequency polygons", True, ""), ("two pie charts on separate pages", False, "")], "", "", obj="O5"),
            mcq("m9u15s5r08", "A chart without axis labels is …", [("unclear / misleading", True, ""), ("fine", False, "")], "", "", obj="O5"),
        ],
        "prac": [
            explain("m9u15s5p01", "Choose and justify a chart for 'Is there a link between hours of sleep and reaction time?'", [("scatter graph", ["scatter"]), ("two variables / relationship", ["relationship|link|correlation|pairs|two variables"])], 2, "A scatter graph, because each person gives a pair of values and we want to see if they are correlated.", "", obj="O5"),
            explain("m9u15s5p02", "Give two features that make a graph misleading.", [("axis not from 0 / broken scale", ["axis|scale|zero|0"]), ("missing labels / 3D / unequal widths", ["label|3d|width|title|key"])], 2, "e.g. a vertical axis that doesn't start at 0, missing labels, 3D effects, unequal class widths.", "", obj="O5"),
            mcq("m9u15s5p03", "Monthly sales of two shops over a year?", [("two time series on one graph", True, ""), ("two scatter graphs", False, "")], "", "", obj="O5"),
            mcq("m9u15s5p04", "A pie chart is unsuitable when …", [("categories overlap or don't form a whole", True, ""), ("there are 4 categories", False, "")], "", "", obj="O5"),
            mcq("m9u15s5p05", "Key facts for a poster for parents?", [("an infographic", True, ""), ("a raw data table", False, "")], "", "", obj="O5"),
            mcq("m9u15s5p06", "Sorting shapes by 'right angle' and 'quadrilateral'?", [("Carroll diagram", True, ""), ("frequency polygon", False, "")], "", "", obj="O5"),
            mcq("m9u15s5p07", "Ages of 1000 runners in a marathon?", [("grouped frequency diagram", True, ""), ("stem-and-leaf with 1000 leaves", False, "")], "", "", obj="O5"),
            mcq("m9u15s5p08", "Which shows individual values?", [("stem-and-leaf diagram", True, ""), ("frequency polygon", False, "")], "", "", obj="O5"),
        ],
        "adv": [
            explain("m9u15s5a01", "* Advanced. Plan the nurse's report: give a suitable chart for 3 of her data sets with reasons.", [("scatter for height/arm span", ["scatter"]), ("time series for sick days", ["time series|line"]), ("back-to-back or polygons for reaction times", ["back-to-back|polygon|stem"])], 3, "Height vs arm span → scatter (relationship); sick days → time series (trend); Year 7 vs 9 reaction times → back-to-back stem-and-leaf or two frequency polygons (compare distributions).", "", diff="VH", obj="O5"),
            mcq("m9u15s5a02", "* Advanced. A 3D pie chart can mislead because …", [("front slices look bigger", True, ""), ("it uses colour", False, "")], "", "", diff="H", obj="O5"),
            explain("m9u15s5a03", "* Advanced. When is a table better than a chart?", [("exact values needed / few numbers", ["exact|precise|look up|few"])], 1, "When readers need exact values, or there are only a few numbers.", "", diff="H", obj="O5"),
        ],
        "more": [
            mcq("m9u15s5m01", "Favourite colours?", [("bar chart", True, ""), ("scatter graph", False, "")], "", "", obj="O5"),
            mcq("m9u15s5m02", "Temperature over a day?", [("line graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m9u15s5m03", "Height vs weight?", [("scatter graph", True, ""), ("Venn diagram", False, "")], "", "", obj="O5"),
            mcq("m9u15s5m04", "Shares of a budget?", [("pie chart", True, ""), ("time series", False, "")], "", "", obj="O5"),
            mcq("m9u15s5m05", "Sorting into overlapping groups?", [("Venn diagram", True, ""), ("bar chart", False, "")], "", "", obj="O5"),
            mcq("m9u15s5m06", "Justify means …", [("give a reason", True, ""), ("draw neatly", False, "")], "", "", obj="O5"),
        ],
    },
)

# ---- question pictures (Dec 2026): the lesson's own data (the 9A/9B frequency polygons, the ice-cream scatter graph with its
# line of best fit, the Hawks/Owls back-to-back stem-and-leaf diagram) for the questions about them, the class on a number
# line for midpoints, and the grouped table a question gives ----
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
POLYS = LG({"min": 0, "max": 40, "step": 5, "label": "Time (minutes)"}, {"min": 0, "max": 14, "step": 2, "label": "Frequency"},
           [{"pts": [[5, 4], [15, 12], [25, 9], [35, 3]], "label": "9A"}, {"pts": [[5, 9], [15, 11], [25, 6], [35, 2]], "dash": True, "label": "9B"}])
ICE = LG({"min": 15, "max": 35, "step": 5, "label": "Temperature (°C)"}, {"min": 0, "max": 120, "step": 20, "label": "Ice creams sold"},
         [{"pts": [[18, 22], [20, 30], [22, 41], [24, 45], [25, 58], [27, 62], [28, 75], [30, 80], [32, 95], [33, 101]], "line": False}, {"pts": [[16, 12], [34, 106]], "dots": False, "dash": True}])
TEAMS = SL([3, 4, 5, 6], [[4, 8], [1, 3, 5, 6, 9], [0, 2, 7], [1, 4]], "Key: Hawks 5 | 0 = 50; Owls 2 | 4 = 42 (leaf | stem)", left=[[2, 6, 9], [0, 1, 2, 4, 7], [3, 5, 8], [0]], titles=["Owls", "Hawks"])
CARDS = lambda *t: {"kind": "sciCards", "cards": [{"icon": i, "t": x} for i, x in t]}


def CLASS(lo, hi):
    k = 10 if any("." in str(v) for v in (lo, hi)) else 1; a, b = round(float(lo) * k), round(float(hi) * k)
    return {"kind": "numline", "min": a, "max": b, "bare": True, "ticks": [[a, str(lo)], [(a + b) // 2 if (a + b) % 2 == 0 else (a + b) / 2, ""], [b, str(hi)]]}


def TABLE(classes, freqs, head="class"):
    return {"kind": "ctable", "cols": [head] + classes, "rows": [["frequency"] + [str(f) for f in freqs]]}


def _pic(q):
    p = q["prompt"].replace("* Advanced. ", "")
    m = _re.match(r"^(?:Midpoint of(?: the discrete class)?|Masses|Class) ([\d.]+) ?(?:≤ [a-z] < |–)([\d.]+)", p)
    if m: return CLASS(m[1], m[2])
    if _re.search(r"9A|9B|journey-time polygons|two bar charts", p): return POLYS
    m = _re.match(r"^Polygon points (.+)\. Total frequency", p)
    if m:
        pts = [[int(a), int(b)] for a, b in _re.findall(r"\((\d+), (\d+)\)", m[1])]
        return LG({"min": 0, "max": 40, "step": 5, "label": "x"}, {"min": 0, "max": 8, "step": 1, "label": "frequency"}, [{"pts": pts}])
    if _re.search(r"Hawks|Owls|Left-side leaves|back-to-back diagram|both sets have 12", p): return TEAMS
    if _re.search(r"ice-cream|°C\)|Line through \(16, 12\) and \(34, 106\)|at 5 °C gives a negative", p): return ICE
    m = _re.match(r"^Midpoints ([\d, ]+); frequencies ([\d, ]+)\.", p) or _re.match(r"^Midpoints ([\d, ]+); f ([\d, ]+)\.", p)
    if m: return TABLE(m[1].split(", "), m[2].split(", "), "midpoint")
    m = _re.match(r"^Classes (0–10, 10–20, 20–30) with f ([\d, ]+)\.", p)
    if m: return TABLE(m[1].split(", "), m[2].split(", "))
    m = _re.match(r"^(?:Heights|Times) (.+?)\. Estimated", p)
    if m:
        cl = _re.findall(r"(\d+–\d+) \(f (\d+)\)", m[1])
        if cl: return TABLE([c for c, _ in cl], [f for _, f in cl])
    m = _re.match(r"^Frequencies ([\d, ]+)\.", p)
    if m: fs = m[1].split(", "); return TABLE([f"class {i + 1}" for i in range(len(fs))], fs)
    m = _re.match(r"^([A-Z][\w -]+) and ([\w -]+):$", p) or _re.match(r"^(Practice time|Speed|Eye colour) and ([\w ()]+):$", p)
    if m: return CARDS(("", m[1]), ("", m[2]))
    return None


add_figs(NOTES, {
    "m9u15s1p07": LG({"min": 0, "max": 60, "step": 10, "label": "x"}, {"min": 0, "max": 8, "step": 1, "label": "frequency"}, [{"pts": [[45, 6]], "line": False}]),
    "m9u15s2r08": ICE, "m9u15s2p06": CARDS(("book", "hours of revision"), ("", "test mark")), "m9u15s2p07": CARDS(("book", "hours of revision"), ("", "test mark")),
    "m9u15s2a01": {"kind": "coord", "x": [0, 12], "y": [0, 80], "sy": 10, "points": [{"x": 2, "y": 30, "l": "(2, 30)"}, {"x": 10, "y": 70, "l": "(10, 70)"}]},
    "m9u15s3m01": TEAMS, "m9u15s3r06": TEAMS, "m9u15s3p03": TEAMS, "m9u15s3p04": TEAMS, "m9u15s3p08": TEAMS, "m9u15s3a02": TEAMS,
    "m9u15s1p03": LG({"min": 0, "max": 40, "step": 5, "label": "x"}, {"min": 0, "max": 8, "step": 1, "label": "frequency"}, [{"pts": [[5, 3], [15, 7], [25, 6], [35, 4]]}]),
    "m9u15s4r06": TABLE(["0–10", "10–20", "20–30"], [7, 8, 5]), "m9u15s4r07": TABLE(["0–10", "10–20", "20–30"], [7, 8, 5]),
    "m9u15s4p02": TABLE(["150–160", "160–170", "170–180"], [3, 9, 8]), "m9u15s4p05": TABLE(["0–20", "20–40", "40–60"], [10, 15, 5]), "m9u15s4p06": TABLE(["0–20", "20–40", "40–60"], [10, 15, 5]),
    "m9u15s3m02": CLASS(32, 60), "m9u15s3m03": {"kind": "bars", "rows": [{"label": "in order", "segs": [{"t": v, "w": 1} for v in ("41", "43", "45")]}]},
    "m9u15s3m05": {"kind": "bars", "rows": [{"label": "in order", "segs": [{"t": v, "w": 1} for v in ("10", "20", "30", "40")]}]},
    "m9u15s4r04": {"kind": "bars", "rows": [{"label": "25 values in order", "segs": [{"t": "", "w": 1}] * 25}]}, "m9u15s4m05": {"kind": "bars", "rows": [{"label": "40 values in order", "segs": [{"t": "", "w": 1}] * 40}]},
    "m9u15s2m05": {"kind": "machine", "inp": "15", "ops": ["× 2", "+ 10"], "out": "y"}, "m9u15s4a01": TABLE(["0–10", "10–20"], ["x", "14"]), "m9u15s4p07": CARDS(("", "Group A: mean 25, range 60"), ("", "Group B: mean 28, range 30")),
    "m9u15s4r08": CLASS(40, 90), "m9u15s4m06": CLASS(0, 50), "m9u15s4m01": CLASS(30, 40),
})
auto_figs(NOTES, _pic)


def _tpic(q):
    p = q["prompt"]
    m = _re.search(r"midpoint of the class (\d+) ≤ x < (\d+)", p) or _re.search(r"for the class (\d+) ≤ [a-z] < (\d+)", p)
    if m: return CLASS(m[1], m[2])
    m = _re.search(r"(?:these times in seconds|test marks): ([\d, ]+)\.", p)
    if m: return {"kind": "bars", "rows": [{"label": "values", "segs": [{"t": v, "w": 1} for v in m[1].split(", ")]}]}
    m = _re.search(r"pie chart shows (\d+) people\. The sector for '(\w+)' is (\d+)°", p)
    if m: return {"kind": "pie", "labels": [m[2], "others"], "values": [int(m[3]), 360 - int(m[3])]}
    m = _re.search(r"equation y = (\d+)x \+ (\d+)\. Estimate y when x = (\d+)", p)
    if m: return {"kind": "machine", "inp": m[3], "ops": [f"× {m[1]}", f"+ {m[2]}"], "out": "y"}
    m = _re.search(r"passes through \((\d+), (\d+)\) and \((\d+), (\d+)\)", p)
    if m:
        a, b, c, d = map(int, m.groups())
        return {"kind": "coord", "x": [0, c + 2], "y": [0, d + 10], "sy": 10, "points": [{"x": a, "y": b, "l": f"({a}, {b})"}, {"x": c, "y": d, "l": f"({c}, {d})"}]}
    m = _re.search(r"vertical axis starting at (\d+)\. Bar A shows (\d+) and bar B shows (\d+)", p)
    if m: return {"kind": "barchart", "labels": ["A", "B"], "values": [int(m[2]), int(m[3])], "ymin": int(m[1]), "ymax": int(m[3]) + 4, "step": 4}
    if "back-to-back stem-and-leaf" in p: return TEAMS
    return _pic(q)


test_pic = _tpic
