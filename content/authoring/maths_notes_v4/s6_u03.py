# -*- coding: utf-8 -*-
"""Stage 6 · Unit 3 Averages – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
BAR = lambda labels, values, ymax, step, ylabel, **k: dict({"kind": "barchart", "labels": labels, "values": values, "ymax": ymax, "step": step, "ylabel": ylabel}, **k)

# =====================================================================================================
# 3.1 Mode, median, mean and range
# =====================================================================================================
NOTES[(3, "3.1")] = L(
    H("Picking a player",
      "A coach must choose one basketball player for the final. In their last five games, **Ana** scored 8, 12, 10, 12, 8 points and **Bo** scored 2, 20, 4, 18, 6 points.",
      "Who is the better choice? How could numbers help you decide? Think about it before you read on."),
    R("Ordering numbers",
      "Put 12, 8, 10, 8, 12 in order: 8, 8, 10, 12, 12.",
      qq=num("m6u03s1t01", "Middle number of 3, 9, 5, 7, 4 (after ordering)?", 5, "3, 4, 5, 7, 9.", "5.")),
    I("Three averages",
      "An **average** is one number that represents a set of data.",
      table=[["Average", "How to find it", "Ana", "Bo"], ["mode", "the most common value", "8 and 12", "none"], ["median", "the middle value in order", "10", "6"], ["mean", "total ÷ how many", "50 ÷ 5 = 10", "50 ÷ 5 = 10"]],
      fig=BAR(["Game 1", "Game 2", "Game 3", "Game 4", "Game 5"], [8, 12, 10, 12, 8], 20, 4, "Ana's points")),
    I("The range",
      "The **range** shows how **spread out** the data is: **largest − smallest**.",
      "Ana: 12 − 8 = **4**. Bo: 20 − 2 = **18**.",
      "Both have mean 10, but Ana's small range shows she is **more consistent** – a safer choice. Bo sometimes scores big but is less reliable."),
    Y("Mean",
      num("m6u03s1t02", "Mean of 4, 7, 9, 12?", 8, "32 ÷ 4.", "8.")),
    M("How do I find the averages and range?",
      "Put the data in order.",
      "Mode: most common. Median: middle (or halfway between the two middle values).",
      "Mean: add all the values, divide by how many there are.",
      "Range: largest − smallest; use it to compare how consistent sets are."),
    W("Even number of values",
      "Median of 3, 8, 5, 10, 6, 2.",
      [("order: 2, 3, 5, 6, 8, 10", ""), ("middle two: 5 and 6", ""), ("halfway: 5.5", "")],
      "5.5"),
    W("Mean with decimals",
      "Mean of 2.5, 3, 4.5.",
      [("total 10", ""), ("10 ÷ 3 = 3.33…", "")],
      "about 3.3"),
    W("Missing value",
      "Four numbers have a mean of 6. Three are 5, 7, 4. The fourth?",
      [("total = 6 × 4 = 24", ""), ("24 − 16 = 8", "")],
      "8"),
    W("Compare",
      "Class A: mean 7, range 3. Class B: mean 7, range 9 (quiz marks).",
      [("same average", ""), ("A more consistent", "")],
      "A's marks are more alike"),
    Y("Range",
      num("m6u03s1t03", "Range of 15, 4, 22, 9?", 18, "", "18.")),
    ER("Forgot to order",
       "Median of 9, 2, 7, 4, 5.",
       ["5 numbers, so the median is the 3rd in order", "the 3rd number is 7", "median = 7"],
       1,
       "Order first: 2, 4, 5, 7, 9 → median 5.",
       [("in order: 2, 4, 5, 7, 9", ""), ("the 3rd number is 5", ""), ("median = 5", "")],
       "Find the first wrong line.", id="m6u03s1t04"),
    X("Finding the median without ordering",
      "Always put the data in order first."),
    T("Real life",
      "Coaches, teachers and weather reporters use averages and ranges to compare players, classes and cities."),
    K("What to remember",
      "Mode: most common. Median: middle. Mean: total ÷ number.",
      "Range: largest − smallest.",
      "Order the data first.",
      "Same average + smaller range = more consistent."),
    stops=[
        (0, mcq("m6u03s1k01", "A coach must choose one basketball player for the final. In the last five games Ana scored 8, 12, 10, 12 and 8 points. Bo scored 2, 20, 4, 18 and 6. Who is more reliable?", [("Ana", True, ""), ("Bo", False, "Bo had the best game, 20 points, but also the worst, 2 points.")], "Reliable: whose scores stay close together?", "Ana’s scores only go from 8 to 12, Bo’s go from 2 to 20. So Ana is more reliable.")),
        (4, num("m6u03s1k02", "In five games Bo scored 2, 20, 4, 18 and 6 points. What is the median?", 6, "First put the scores in order.", "In order: 2, 4, 6, 18, 20. The middle one is 6.", errs=[(4, "Put the scores in order first."), (10, "That is the mean. The median is the middle score.")])),
        (9, num("m6u03s1k03", "In five games Bo scored 2, 20, 4, 18 and 6 points. What is the range?", 18, "The range goes from the lowest score to the highest.", "20 − 2 = 18.", errs=[(4, "That is the last score minus the first. Take the highest and the lowest.")])),
        (14, num("m6u03s1k04", "Quick check: mean of 6, 8, 10?", 8, "", "")),
    ],
    practice={
        "req": [
            num("m6u03s1r01", "Mode of 3, 5, 5, 6, 8?", 5, "", "", obj="O1"),
            num("m6u03s1r02", "Median of 1, 4, 6, 8, 9?", 6, "", "", obj="O1"),
            num("m6u03s1r03", "Mean of 5, 6, 10?", 7, "", "", obj="O1"),
            num("m6u03s1r04", "Range of 12, 30, 18?", 18, "", "", obj="O2"),
            num("m6u03s1r05", "Median of 2, 4, 6, 8?", 5, "", "", obj="O1"),
            num("m6u03s1r06", "Mean of 10, 20, 30, 40?", 25, "", "", obj="O1"),
            num("m6u03s1r07", "Mode of 7, 2, 7, 3, 2, 7?", 7, "", "", obj="O1"),
            num("m6u03s1r08", "Range of 0.5, 2.5, 1.5?", 2, "", "", obj="O2"),
        ],
        "prac": [
            num("m6u03s1p01", "Five numbers have mean 9. Total?", 45, "", "", obj="O1"),
            num("m6u03s1p02", "Mean 6 for 3, 5, x. x?", 10, "", "", obj="O1"),
            num("m6u03s1p03", "Median of 12, 3, 8, 15, 9, 6?", 8.5, "", "", obj="O1"),
            explain("m6u03s1p04", "Two runners both average 15 s for 100 m. Ali's range is 1 s, Ben's is 4 s. Who would you choose for a relay and why?", [("Ali", ["ali"]), ("more consistent / smaller range", ["consistent|reliable|smaller range|less spread"])], 2, "Ali – same average but a smaller range, so his times are more consistent.", "", obj="O2"),
            num("m6u03s1p05", "Temperatures −2, 3, 5, −1 °C. Range?", 7, "", "", obj="O2"),
            num("m6u03s1p06", "Temperatures −2, 3, 5, −1 °C. Mean?", 1.25, "", "", obj="O1"),
            mcq("m6u03s1p07", "Shoe sizes in a shop – best average to order stock?", [("mode", True, ""), ("mean", False, "")], "", "", obj="O2"),
            num("m6u03s1p08", "A set has range 10 and smallest value 4. Largest?", 14, "", "", obj="O2"),
        ],
        "adv": [
            explain("m6u03s1a01", "* Advanced. Write five numbers with mode 3, median 4 and mean 5.", [("example", ["\\d.*\\d"])], 1, "e.g. 3, 3, 4, 6, 9 (total 25).", "", diff="VH", obj="O1"),
            num("m6u03s1a02", "* Advanced. The mean of 4 numbers is 7. A fifth number makes the mean 8. Fifth number?", 12, "40 − 28.", "", diff="H", obj="O1"),
            mcq("m6u03s1a03", "* Advanced. Pocket money 2, 3, 3, 4, 40 ($). Best average to describe it?", [("median (3)", True, "The mean (10.4) is pulled up by 40."), ("mean", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m6u03s1m01", "Mode of 1, 1, 2?", 1, "", "", obj="O1"),
            num("m6u03s1m02", "Median of 5, 6, 7?", 6, "", "", obj="O1"),
            num("m6u03s1m03", "Mean of 2, 4?", 3, "", "", obj="O1"),
            num("m6u03s1m04", "Range of 3, 9?", 6, "", "", obj="O2"),
            num("m6u03s1m05", "Mean of 1, 2, 3, 4, 5?", 3, "", "", obj="O1"),
            num("m6u03s1m06", "Median of 10, 2, 6?", 6, "", "", obj="O1"),
        ],
    },
)

# ---- question pictures (Dec 2026): the shared primary rule (pic_primary.py) ----
from maths_notes_v4.kit4 import auto_figs
from maths_notes_v4.pic_primary import pic as test_pic, lesson_data
auto_figs(NOTES, test_pic)
lesson_data(NOTES)
