# -*- coding: utf-8 -*-
"""Stage 7 · Unit 16 Interpreting and discussing results – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}
B1, B2 = "#3B7DD8", "#E07A3F"
BAR = lambda labels, values, ymax, step, ylabel, colours=None: dict({"kind": "barchart", "labels": labels, "values": values, "ymax": ymax, "step": step, "ylabel": ylabel}, **({"colours": colours} if colours else {}))
PIE = lambda labels, values, **k: dict({"kind": "pie", "labels": labels, "values": values}, **k)

# =====================================================================================================
# 16.1 Two-way tables
# =====================================================================================================
NOTES[(16, "16.1")] = L(
    H("School lunches",
      "A canteen records lunches for one day: **Year 7 and Year 8 students** choose **pasta, rice or salad**. 64 students ate lunch.",
      "How could you record both the year and the choice in one table, so you can answer 'How many Year 8s chose salad?' Think about it before you read on."),
    R("Adding rows and columns",
      "The total of a row is the sum of the numbers in it.",
      qq=num("m7u16s1t01", "12 + 9 + 7 = ?", 28, "", "28.")),
    I("Two-way tables",
      "A **two-way table** shows data sorted in two ways at once – here by year (rows) and lunch (columns). The **totals** row and column help check and fill gaps.",
      table=[["", "Pasta", "Rice", "Salad", "Total"], ["Year 7", "14", "10", "6", "30"], ["Year 8", "12", "13", "9", "34"], ["Total", "26", "23", "15", "64"]],
      then=["9 Year 8s chose salad. 26 students chose pasta. Every row and column adds up, and both sets of totals give 64."]),
    I("Filling in missing values",
      "Use the totals: a missing number = total − the others in that row (or column).",
      "Then check the grand total both ways (down the totals column and along the totals row)."),
    Y("Read the table",
      num("m7u16s1t02", "Using the lunch table, how many Year 7 students chose rice?", 10, "Row Year 7, column Rice.", "10.")),
    M("How do I complete and use a two-way table?",
      "Read the labels: what do the rows and columns show?",
      "Fill a gap where only one value is missing in a row or column.",
      "Keep going until the table is complete; check the grand total both ways.",
      "Answer the question using the right row and column (or a total)."),
    W("Completing a table",
      "Complete the table: Boys – like football 18, don't ?, total 25. Girls – like ?, don't 18, total ?. Totals – like 30, don't ?, grand total 55.",
      [("boys who don't: 25 − 18 = 7", "only one gap in the boys' row"), ("girls who like: 30 − 18 = 12", "only one gap in the 'like' column"), ("girls total: 12 + 18 = 30", ""), ("don't total: 7 + 18 = 25", ""), ("check: 30 + 25 = 55 and 25 + 30 = 55 ✓", "both ways")],
      "boys 18, 7, 25; girls 12, 18, 30; totals 30, 25, 55"),
    W("Answering questions",
      "From the lunch table: what fraction of Year 8s chose rice?",
      [("Year 8 total = 34", ""), ("rice = 13", ""), ("13/34", "")],
      "13/34"),
    W("Comparing groups",
      "Did a greater proportion of Year 7 or Year 8 choose pasta?",
      [("Year 7: 14/30 ≈ 47%", ""), ("Year 8: 12/34 ≈ 35%", "")],
      "Year 7"),
    W("Designing a table",
      "Design a two-way table for 'pets owned (cat, dog, none)' by 'boys and girls'.",
      [("rows: boys, girls, total", ""), ("columns: cat, dog, none, total", "")],
      "a 3 × 4 grid of rows and columns with totals"),
    Y("Missing value",
      num("m7u16s1t03", "A row reads: 15, ?, 8, total 40. Find the missing value.", 17, "", "40 − 23 = 17.")),
    ER("Using the wrong total",
       "From the lunch table: what fraction of pasta-eaters were in Year 7?",
       ["Year 7 pasta = 14", "Year 7 total = 30", "Answer: 14/30"],
       1,
       "The question is about pasta-eaters, so divide by the PASTA total (26), not the Year 7 total.",
       [("pasta total = 26", ""), ("Answer: 14/26 = 7/13", "")],
       "Find the first wrong line.", id="m7u16s1t04"),
    X("Choosing the wrong total",
      "'What fraction OF the pasta-eaters' → divide by the pasta total."),
    T("Real life",
      "Hospitals, shops and schools use two-way tables to compare groups, e.g. age group by vaccine type."),
    K("What to remember",
      "A two-way table sorts data by two categories at once.",
      "Use row and column totals to fill gaps.",
      "Check the grand total both ways.",
      "For fractions, divide by the total of the group the question is about."),
    stops=[
        (0, mcq("m7u16s1k01", "Before you go on: which table layout records year AND choice?", [("rows for years, columns for choices", True, ""), ("a single list of choices", False, "")], "", "")),
        (4, num("m7u16s1k02", "Look at the salad column. How many students chose salad altogether?", 15, "Add the two numbers in the salad column.", "6 + 9 = 15.", errs=[(6, 'That is only Year 7. Add Year 8, too.'), (9, 'That is only Year 8. Add Year 7, too.')], data={'head': ['', 'Pasta', 'Rice', 'Salad', 'Total'], 'rows': [['Year 7', '14', '10', '6', '30'], ['Year 8', '12', '13', '9', '34']]})),
        (9, num("m7u16s1k03", "Column: 7, ?, 11, total 30. Missing value?", 12, "", "12.")),
        (14, mcq("m7u16s1k04", "Quick check: the grand total should be …", [("the same whether you add the row totals or the column totals", True, ""), ("different", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u16s1r01", "Lunch table: how many Year 8 students ate lunch?", 34, "", "34.", obj="O1"),
            num("m7u16s1r02", "Lunch table: Year 7 pasta?", 14, "", "14.", obj="O1"),
            num("m7u16s1r03", "Lunch table: total rice?", 23, "", "23.", obj="O1"),
            num("m7u16s1r04", "Row: 6, 9, ?, total 21. Missing?", 6, "", "6.", obj="O1"),
            num("m7u16s1r05", "Column: ?, 14, total 32. Missing?", 18, "", "18.", obj="O1"),
            mcq("m7u16s1r06", "A two-way table shows …", [("two categories at once", True, ""), ("only one category", False, "")], "", "", obj="O1"),
            num("m7u16s1r07", "Lunch table: how many more Year 8 than Year 7 chose salad?", 3, "", "3.", obj="O1"),
            num("m7u16s1r08", "Lunch table: what percentage of all students chose pasta (nearest whole)?", 41, "26/64.", "≈ 41%.", tol=0.5, obj="O1"),
        ],
        "prac": [
            table("m7u16s1p01", "Complete: Bus | Walk | Total. Y7: 12, ?, 30. Y8: ?, 9, ?. Total: 30, ?, 57.", ["", "Missing value"], [["Y7 walk", [18]], ["Y8 bus", [18]], ["Y8 total", [27]], ["walk total", [27]]], "", "", obj="O1"),
            num("m7u16s1p02", "A survey of 80: 45 like tea. Of these, 20 also like coffee. How many like tea but not coffee?", 25, "", "25.", obj="O1"),
            mcq("m7u16s1p03", "Lunch table: which year had the higher proportion choosing salad?", [("Year 8", True, "9/34 ≈ 26% vs 6/30 = 20%."), ("Year 7", False, "")], "", "", obj="O1"),
            explain("m7u16s1p04", "Why is it useful to have totals in a two-way table?", [("find missing values", ["missing|gap|fill"]), ("check", ["check|correct|mistake"])], 1, "Totals let you work out missing values and check that the numbers add up correctly.", "", obj="O1"),
            num("m7u16s1p05", "Lunch table: fraction of salad-eaters who are in Year 7, as a decimal (2 d.p.)?", 0.4, "6/15.", "0.40.", obj="O1"),
            num("m7u16s1p06", "A table: girls 40 total, 25 have a phone. Boys 35 total, 21 have a phone. How many students have no phone?", 29, "15 + 14.", "29.", obj="O1"),
            mcq("m7u16s1p07", "In that table, which group has the higher proportion with a phone?", [("they are equal (62.5% vs 60%) – girls slightly higher", True, ""), ("boys", False, "")], "", "", diff="H", obj="O1"),
            num("m7u16s1p08", "Lunch table: how many students did NOT choose rice?", 41, "", "64 − 23.", obj="O1"),
        ],
        "adv": [
            num("m7u16s1a01", "* Advanced. 100 people: 60 adults. 35 people wear glasses, of whom 25 are adults. How many children don't wear glasses?", 30, "40 children, 10 wear glasses.", "30.", diff="H", obj="O1"),
            explain("m7u16s1a02", "* Advanced. A table shows 20 of 50 boys and 15 of 30 girls play chess. Sam says more boys play chess so boys like chess more. Comment.", [("compare proportions", ["proportion|percent|fraction|out of"]), ("40% vs 50%", ["40|50|half"])], 2, "Compare proportions: boys 20/50 = 40%, girls 15/30 = 50%. A greater proportion of girls play chess.", "", diff="H", obj="O1"),
            num("m7u16s1a03", "* Advanced. A random student is picked from the lunch table. Probability they are Year 8 AND chose pasta (decimal, 3 d.p.)?", 0.1875, "12/64.", "0.1875.", tol=0.001, diff="VH", obj="O1"),
        ],
        "more": [
            num("m7u16s1m01", "Row: 4, 7, ?, total 20.", 9, "", "9.", obj="O1"),
            num("m7u16s1m02", "Column: ?, 16, total 25.", 9, "", "9.", obj="O1"),
            num("m7u16s1m03", "Lunch table: total Year 7?", 30, "", "30.", obj="O1"),
            num("m7u16s1m04", "Lunch table: Year 8 salad?", 9, "", "9.", obj="O1"),
            num("m7u16s1m05", "Grand total of the lunch table?", 64, "", "64.", obj="O1"),
            num("m7u16s1m06", "Lunch table: Year 7 not pasta?", 16, "", "16.", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 16.2 Dual and compound bar charts
# =====================================================================================================
NOTES[(16, "16.2")] = L(
    H("Screen time",
      "A class records hours of screen time at the weekend for **boys and girls**: Saturday boys 4, girls 3; Sunday boys 5, girls 4.",
      "How could one chart show both days AND both groups clearly? Think about it before you read on."),
    R("Bar charts",
      "Bar heights show frequencies; read the scale carefully.",
      qq=num("m7u16s2t01", "A bar reaches halfway between 10 and 20 on the scale. Value?", 15, "", "15.")),
    I("Dual bar charts",
      "A **dual bar chart** puts two bars side by side for each category, in two colours with a key. It is good for **comparing two groups** category by category.",
      fig=BAR(["Sat boys", "Sat girls", "Sun boys", "Sun girls"], [4, 3, 5, 4], 6, 1, "Hours", [B1, B2, B1, B2]),
      then=["Boys had more screen time than girls on both days; both groups had more on Sunday."]),
    I("Compound bar charts",
      "A **compound (stacked) bar chart** stacks the groups on top of each other in one bar. The **total** height shows the whole; each section shows a part.",
      table=[["Day", "Boys (bottom section)", "Girls (top section)", "Total bar height"], ["Saturday", "4", "3", "7"], ["Sunday", "5", "4", "9"]],
      then=["Use a compound bar chart when the **totals** matter as well as the parts."]),
    Y("Read a dual chart",
      num("m7u16s2t02", "From the dual bar chart: how many more hours did boys have than girls on Sunday?", 1, "", "5 − 4 = 1.")),
    M("How do I draw and read dual and compound bar charts?",
      "Choose: dual (compare groups) or compound (show totals and parts).",
      "Draw axes with a clear scale, labels and a key.",
      "Dual: two bars side by side per category. Compound: stack the parts; the top of the bar is the total.",
      "When reading a compound bar, subtract to find a section: top − bottom."),
    W("Reading a compound bar",
      "A compound bar for Monday reaches 25; the lower section (cars) reaches 15. How many vans (upper section)?",
      [("upper section = 25 − 15", ""), ("= 10", "")],
      "10 vans"),
    W("Choosing a chart",
      "A shop wants to show total sales each month, split into online and in-store. Which chart?",
      [("totals AND parts matter", ""), ("compound bar chart", "")],
      "compound bar chart"),
    W("Drawing a dual chart",
      "Rain (mm): Town A – Jan 60, Feb 45; Town B – Jan 80, Feb 30. Describe the chart.",
      [("categories Jan, Feb", ""), ("two bars each: A (blue), B (orange) with a key", ""), ("scale 0 to 80 in 10s", "")],
      "dual bar chart with key",
      fig=BAR(["Jan A", "Jan B", "Feb A", "Feb B"], [60, 80, 45, 30], 80, 10, "Rain (mm)", [B1, B2, B1, B2])),
    W("Comparing",
      "Using the rain chart: which town had more rain in total over the two months?",
      [("A: 60 + 45 = 105", ""), ("B: 80 + 30 = 110", "")],
      "Town B"),
    Y("Compound",
      num("m7u16s2t03", "A compound bar has sections 12, 8 and 5. How tall is the bar?", 25, "", "25.")),
    ER("Reading the top of a section",
       "A compound bar: the lower section (apples) reaches 18; the bar reaches 30. How many pears (upper)?",
       ["The pears section ends at 30", "So there are 30 pears"],
       1,
       "The pears section starts at 18 and ends at 30: 30 − 18 = 12 pears.",
       [("pears = 30 − 18 = 12", "")],
       "Find the first wrong line.", id="m7u16s2t04"),
    X("Reading stacked sections from zero",
      "In a compound bar, only the bottom section starts at zero."),
    T("Key",
      "Always add a key – without it, nobody knows which colour is which group."),
    K("What to remember",
      "Dual bar chart: bars side by side – compare two groups.",
      "Compound bar chart: stacked parts – shows totals and parts.",
      "Use a clear scale, labels and a key.",
      "For a stacked section: top − bottom."),
    stops=[
        (0, mcq("m7u16s2k01", "Before you go on: which chart compares boys and girls day by day?", [("a dual bar chart", True, ""), ("a single bar chart of totals", False, "")], "", "")),
        (4, num("m7u16s2k02", "The dual bar chart shows hours of screen time. What is the total for boys and girls on Saturday, in hours?", 7, "Read the two bars for Saturday. Then add.", "4 + 3 = 7 hours.", errs=[(4, "That is only the boys. Add the girls, too."), (16, "Those are all four bars. Only Saturday counts.")], fig={'kind': 'barchart', 'labels': ['Sat boys', 'Sat girls', 'Sun boys', 'Sun girls'], 'values': [4, 3, 5, 4], 'ymax': 6, 'step': 1, 'ylabel': 'Hours', 'colours': ['#3B7DD8', '#E07A3F', '#3B7DD8', '#E07A3F']})),
        (9, num("m7u16s2k03", "A compound bar reaches 40; the bottom section reaches 22. Top section?", 18, "", "18.")),
        (14, mcq("m7u16s2k04", "Quick check: to show totals AND parts, use a …", [("compound bar chart", True, ""), ("dual bar chart", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u16s2r01", "Rain chart: Town A in January (mm)?", 60, "", "60.", obj="O2"),
            num("m7u16s2r02", "Rain chart: Town B in February (mm)?", 30, "", "30.", obj="O2"),
            num("m7u16s2r03", "Rain chart: difference between A and B in January?", 20, "", "20.", obj="O2"),
            num("m7u16s2r04", "Compound bar 35, bottom section 20. Top section?", 15, "", "15.", obj="O2"),
            mcq("m7u16s2r05", "Which chart shows parts stacked in one bar?", [("compound", True, ""), ("dual", False, "")], "", "", obj="O2"),
            mcq("m7u16s2r06", "What must a dual bar chart have?", [("a key", True, ""), ("a pie", False, "")], "", "", obj="O2"),
            num("m7u16s2r07", "Screen time: total for boys over the weekend?", 9, "", "9.", obj="O2"),
            num("m7u16s2r08", "A compound bar has sections 6 and 9. Total?", 15, "", "15.", obj="O2"),
        ],
        "prac": [
            mcq("m7u16s2p01", "Rain chart: which month had the bigger difference between the towns?", [("January (20 mm)", True, "Feb: 15 mm."), ("February", False, "")], "", "", obj="O2"),
            num("m7u16s2p02", "Compound bars: Mon 30 (bottom 18), Tue 26 (bottom 10). Total top sections?", 28, "12 + 16.", "28.", obj="O2"),
            explain("m7u16s2p03", "Give one advantage of a compound bar chart over a dual bar chart.", [("shows totals", ["total|whole|altogether"])], 1, "It shows the total for each category directly, as well as the parts.", "", obj="O2"),
            explain("m7u16s2p04", "Give one advantage of a dual bar chart.", [("easy to compare groups / both start at 0", ["compare|side by side|zero|0"])], 1, "Both bars start at zero side by side, so comparing the two groups is easy.", "", obj="O2"),
            num("m7u16s2p05", "Rain chart: mean monthly rain for Town B (mm)?", 55, "", "55.", obj="O2"),
            mcq("m7u16s2p06", "A compound bar's bottom section is 14 and the bar is 14. The top section is …", [("0", True, ""), ("14", False, "")], "", "", obj="O2"),
            num("m7u16s2p07", "Screen time: what percentage of Sunday's total was boys' (to nearest whole)?", 56, "5/9.", "≈ 56%.", tol=0.5, obj="O2"),
            mcq("m7u16s2p08", "Which is NOT needed on a bar chart?", [("a protractor", True, ""), ("axis labels", False, ""), ("a scale", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            explain("m7u16s2a01", "* Advanced. A chart's vertical axis starts at 50 instead of 0. Why might this mislead?", [("differences look bigger", ["bigger|exaggerat|larger|mislead"]), ("not starting at zero", ["zero|0|start"])], 2, "Starting the axis at 50 instead of 0 makes small differences between bars look much bigger.", "", diff="H", obj="O2"),
            num("m7u16s2a02", "* Advanced. A compound bar shows 3 parts in ratio 1 : 2 : 3; total 48. Middle section?", 16, "", "16.", diff="H", obj="O2"),
            mcq("m7u16s2a03", "* Advanced. Best chart to compare 5 cities' populations in 2000 and 2020?", [("dual bar chart", True, ""), ("pie chart", False, "")], "", "", diff="H", obj="O2"),
        ],
        "more": [
            num("m7u16s2m01", "Compound 20, bottom 8. Top?", 12, "", "12.", obj="O2"),
            num("m7u16s2m02", "Sections 3, 4, 5. Total?", 12, "", "12.", obj="O2"),
            num("m7u16s2m03", "Rain chart: Town A Feb?", 45, "", "45.", obj="O2"),
            mcq("m7u16s2m04", "Side by side bars: …", [("dual", True, ""), ("compound", False, "")], "", "", obj="O2"),
            num("m7u16s2m05", "Screen time: girls total?", 7, "", "7.", obj="O2"),
            num("m7u16s2m06", "Compound 50, top 18. Bottom?", 32, "", "32.", obj="O2"),
        ],
    },
)

# =====================================================================================================
# 16.3 Pie charts and waffle diagrams
# =====================================================================================================
NOTES[(16, "16.3")] = L(
    H("Getting to school",
      "A survey of **120 students** shows how they travel to school: half walk, a quarter take the bus, and the rest come by car or bike.",
      "How could a picture show these parts of the whole at a glance? Try it before you read on.",
      fig=PIE(["Walk", "Bus", "Car", "Bike"], [60, 30, 18, 12])),
    R("Fractions of 360",
      "A full turn is 360°: half is 180°, a quarter is 90°.",
      qq=num("m7u16s3t01", "What is 1/10 of 360°?", 36, "", "36.")),
    I("Pie charts",
      "A **pie chart** is a circle split into sectors. Each sector's angle is in proportion to its frequency: angle = frequency ÷ total × 360°.",
      table=[["Travel", "Students", "Fraction", "Angle"], ["Walk", "60", "1/2", "180°"], ["Bus", "30", "1/4", "90°"], ["Car", "18", "3/20", "54°"], ["Bike", "12", "1/10", "36°"], ["Total", "120", "1", "360°"]],
      then=["Pie charts show **proportions** of the whole, not the actual numbers – unless you know the total."]),
    I("Waffle diagrams",
      "A **waffle diagram** is a 10 × 10 grid: each square is **1%**. Shading 45 squares shows 45%.",
      fig={"kind": "waffle", "n": 45, "title": "45% walk on a rainy day"},
      then=["Waffles make percentages easy to count."]),
    Y("Angle",
      num("m7u16s3t02", "30 out of 90 students chose music. What angle on a pie chart?", 120, "30/90 = 1/3.", "120°.", errs=[(30, "Multiply the fraction by 360.")])),
    M("How do I read and draw pie charts?",
      "Find the total frequency.",
      "Angle for each group = frequency ÷ total × 360° (or degrees per item = 360 ÷ total).",
      "Draw with a protractor; check the angles add to 360°.",
      "To read: frequency = angle ÷ 360 × total."),
    W("Degrees per person",
      "45 people were asked their favourite fruit: apple 15, banana 20, orange 10. Find the angles.",
      [("360 ÷ 45 = 8° per person", ""), ("apple 120°, banana 160°, orange 80°", ""), ("check: 360°", "")],
      "120°, 160°, 80°"),
    W("Reading a pie chart",
      "In a pie chart of 240 students, the 'drama' sector is 45°. How many chose drama?",
      [("45/360 = 1/8", ""), ("1/8 of 240 = 30", "")],
      "30 students"),
    W("Waffle to number",
      "A waffle shows 36 squares shaded for 'has a pet'. The survey had 250 people. How many have a pet?",
      [("36% of 250", ""), ("0.36 × 250 = 90", "")],
      "90"),
    W("Comparing two pie charts",
      "School A (400 students): sport sector 90°. School B (200 students): sport sector 120°. Which has more students choosing sport?",
      [("A: 90/360 × 400 = 100", ""), ("B: 120/360 × 200 ≈ 67", "")],
      "School A – even though its sector is smaller"),
    Y("Read",
      num("m7u16s3t03", "A pie chart of 60 people: a 72° sector. How many people?", 12, "72/360 = 1/5.", "12.")),
    ER("Comparing sector sizes from different totals",
       "Two pie charts: Class A (20 students) 'football' 180°; Class B (40 students) 'football' 90°.",
       ["Class A's sector is bigger", "So more students in A like football"],
       1,
       "Sector size shows the proportion, not the number. A: 1/2 × 20 = 10; B: 1/4 × 40 = 10 – the same number.",
       [("A: 10 students; B: 10 students", ""), ("The numbers are equal", "")],
       "Find the first wrong line.", id="m7u16s3t04"),
    X("Pie charts show proportions",
      "You can't compare actual numbers in two pie charts without knowing their totals."),
    T("Real life",
      "Budgets ('where your taxes go'), election results and phone storage are often shown as pie charts."),
    K("What to remember",
      "Pie chart angle = frequency ÷ total × 360°.",
      "Frequency = angle ÷ 360 × total.",
      "Waffle diagram: 100 squares, each 1%.",
      "Pie charts show proportions; check the total before comparing."),
    stops=[
        (0, num("m7u16s3k01", "A pie chart shows how students travel to school. Half of them walk. What is the angle of the slice for walking, in degrees?", 180, "How many degrees is a full circle?", "360 ÷ 2 = 180°.", errs=[(50, "50 is the percentage. How many degrees is half a circle?")])),
        (4, num("m7u16s3k02", "Total 72; one group 18. Angle?", 90, "", "18/72 = 1/4, and a quarter of 360° is 90°.")),
        (9, num("m7u16s3k03", "Total 180; sector 60°. Frequency?", 30, "", "60/360 = 1/6, and 180 ÷ 6 = 30.")),
        (14, num("m7u16s3k04", "Quick check: a waffle diagram has 27 squares shaded. What percentage (%) does it show?", 27, "How many squares does a whole waffle diagram have?", "27 of 100 squares are 27%.")),
    ],
    practice={
        "req": [
            num("m7u16s3r01", "Total 36; group 9. Angle?", 90, "", "90°.", obj="O3"),
            num("m7u16s3r02", "Total 60; group 20. Angle?", 120, "", "120°.", obj="O3"),
            num("m7u16s3r03", "Total 90; sector 40°. Frequency?", 10, "", "10.", obj="O3"),
            num("m7u16s3r04", "Total 24; degrees per item?", 15, "", "15°.", obj="O3"),
            num("m7u16s3r05", "Waffle: 62 squares shaded. Percentage?", 62, "", "62%.", obj="O3"),
            num("m7u16s3r06", "Angles 100°, 140° and x. x = ?", 120, "", "120°.", obj="O3"),
            num("m7u16s3r07", "A waffle of 400 people shows 15%. How many people?", 60, "", "60.", obj="O3"),
            mcq("m7u16s3r08", "A pie chart shows …", [("parts of a whole", True, ""), ("change over time", False, "")], "", "", obj="O3"),
        ],
        "prac": [
            num("m7u16s3p01", "120 students: 'Bike' sector 36°. How many cycle?", 12, "", "12.", obj="O3"),
            num("m7u16s3p02", "Total 40; groups 14, 10, 16. Angle of the largest?", 144, "", "144°.", obj="O3"),
            num("m7u16s3p03", "A sector of 54° shows what percentage?", 15, "54/360.", "15%.", obj="O3"),
            explain("m7u16s3p04", "Why can't you tell from a pie chart alone how many people chose each option?", [("need the total", ["total|how many people|number of people"])], 1, "A pie chart shows proportions; you need the total number to work out each frequency.", "", obj="O3"),
            num("m7u16s3p05", "A budget of $2400 is shown in a pie chart. 'Food' is 75°. How much is food ($)?", 500, "", "500.", obj="O3"),
            mcq("m7u16s3p06", "Which data suits a pie chart?", [("how a class travels to school", True, ""), ("temperature each hour", False, "Use a line graph.")], "", "", obj="O3"),
            num("m7u16s3p07", "A waffle has 100 squares; 'yes' is 3 times 'no' and there are no other answers. How many squares are 'yes'?", 75, "", "75.", obj="O3"),
            num("m7u16s3p08", "Total 200; a group of 35. Angle?", 63, "", "63°.", obj="O3"),
        ],
        "adv": [
            num("m7u16s3a01", "* Advanced. A pie chart: A 150°, B 90°, C the rest. C is 36 people. Total?", 108, "C = 120°.", "108.", diff="VH", obj="O3"),
            num("m7u16s3a02", "* Advanced. A sector of 1° represents 4 people. How many people altogether?", 1440, "", "1440.", diff="H", obj="O3"),
            explain("m7u16s3a03", "* Advanced. When is a waffle diagram better than a pie chart?", [("percentages / easy to count", ["percent|count|squares|exact"])], 1, "When you want readers to read exact percentages – each square is 1%, so values are easy to count.", "", diff="H", obj="O3"),
        ],
        "more": [
            num("m7u16s3m01", "Total 20; group 5. Angle?", 90, "", "90°.", obj="O3"),
            num("m7u16s3m02", "Total 30; group 10. Angle?", 120, "", "120°.", obj="O3"),
            num("m7u16s3m03", "Total 72; sector 45°. Frequency?", 9, "", "9.", obj="O3"),
            num("m7u16s3m04", "Waffle 8 squares. %?", 8, "", "8.", obj="O3"),
            num("m7u16s3m05", "Angles 90°, 90°, x. x = ?", 180, "", "180°.", obj="O3"),
            num("m7u16s3m06", "Total 180; degrees per item?", 2, "", "2°.", obj="O3"),
        ],
    },
)

# =====================================================================================================
# 16.4 Infographics
# =====================================================================================================
NOTES[(16, "16.4")] = L(
    H("Facts at a glance",
      "A water company poster shows a picture of a bath and the words **'A shower uses 60 litres, a bath uses 150 litres'**, with 1 droplet icon = 10 litres.",
      "How many droplets for each? Is the picture a fair way to compare? Think about it before you read on."),
    R("Reading a key",
      "If 1 symbol = 10 items, half a symbol = 5 items.",
      qq=num("m7u16s4t01", "1 icon = 20 people. How many people do 3.5 icons show?", 70, "", "70.")),
    I("What is an infographic?",
      "An **infographic** combines pictures, icons, short text and simple charts to present information quickly. Common parts:",
      table=[["Part", "Example"], ["pictogram", "1 droplet = 10 litres"], ["big headline number", "'1 in 4 people…'"], ["simple chart", "a bar, pie or waffle"], ["comparison", "'twice as much as …'"]],
      then=["Shower: 6 droplets; bath: 15 droplets."]),
    I("Reading infographics critically",
      "Infographics are designed to grab attention, so check:",
      "• **Scale**: icons should be the same size; making one picture taller AND wider exaggerates the difference.",
      "• **Source and sample**: who collected the data and how many?",
      "• **Units and totals**: '50% more' than what?",
      "A bath drawn 2.5 times as tall and 2.5 times as wide as a shower looks about 6 times bigger, even though it is only 2.5 times the water."),
    Y("Pictogram",
      num("m7u16s4t02", "1 droplet = 10 litres. How many droplets show 150 litres?", 15, "", "15.")),
    M("How do I read an infographic?",
      "Find the headline message.",
      "Read the key and units; convert icons to numbers.",
      "Check the scale, source and sample size.",
      "Decide: does the picture fairly match the numbers?"),
    W("Converting icons",
      "1 car icon = 500 cars. A road has 4.5 icons. How many cars?",
      [("4.5 × 500 = 2250", "")],
      "2250 cars"),
    W("A percentage headline",
      "'3 in 5 students cycle at the weekend.' In a school of 750, how many is that?",
      [("3/5 of 750", ""), ("= 450", "")],
      "450"),
    W("Spotting a misleading picture",
      "Coin A is drawn 2 cm wide; coin B (twice the savings) is drawn 4 cm wide AND 4 cm tall. What is wrong?",
      [("doubling width and height makes the area 4 times bigger", ""), ("the picture suggests 4 times the savings", "")],
      "It exaggerates the difference"),
    W("Checking the source",
      "An infographic says '90% of dentists recommend Brand X' based on asking 10 dentists. Comment.",
      [("10 is a tiny sample", ""), ("who chose them? maybe the company", "")],
      "The claim is not reliable"),
    Y("Headline",
      num("m7u16s4t03", "'1 in 8 people are left-handed.' How many in a group of 320?", 40, "", "40.")),
    ER("Trusting the picture",
       "One house icon is drawn twice as tall and twice as wide as another to show 'twice as many houses'.",
       ["The bigger icon is twice the size", "So it fairly shows twice as many"],
       1,
       "Twice as tall AND twice as wide makes the area 4 times as big – it looks like 4 times as many.",
       [("Draw two icons of the same size instead", "")],
       "Find the first wrong line.", id="m7u16s4t04"),
    X("Scaling pictures in two directions",
      "To show 'twice as many', use twice as many icons, not one icon twice as big."),
    T("Real life",
      "News sites and health posters use infographics. Always ask: where did the numbers come from?"),
    K("What to remember",
      "Infographics combine pictures, numbers and simple charts.",
      "Use the key to turn icons into numbers.",
      "Check the scale, source and sample size.",
      "Pictures scaled in two directions exaggerate differences."),
    stops=[
        (0, num("m7u16s4k01", "Before you go on: 1 droplet = 10 litres. Droplets for a 60 litre shower?", 6, "", "6.")),
        (4, num("m7u16s4k02", "1 icon = 50 people. 7 icons = ?", 350, "", "350.")),
        (9, mcq("m7u16s4k03", "A picture is drawn 3 times as tall and 3 times as wide. It looks … times as big.", [("9", True, ""), ("3", False, "")], "", "")),
        (14, mcq("m7u16s4k04", "Quick check: which makes a claim more reliable?", [("a large, fair sample", True, ""), ("bright colours", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u16s4r01", "1 icon = 4 students. 6 icons = ?", 24, "", "24.", obj="O4"),
            num("m7u16s4r02", "1 icon = 100 trees. 2.5 icons = ?", 250, "", "250.", obj="O4"),
            num("m7u16s4r03", "'2 in 5 people' of 200 = ?", 80, "", "80.", obj="O4"),
            num("m7u16s4r04", "1 icon = 25. How many icons for 175?", 7, "", "7.", obj="O4"),
            mcq("m7u16s4r05", "An infographic should show …", [("its source", True, ""), ("no numbers", False, "")], "", "", obj="O4"),
            num("m7u16s4r06", "'75% recycle' of 480 households = ?", 360, "", "360.", obj="O4"),
            mcq("m7u16s4r07", "Icons of different sizes for the same value are …", [("misleading", True, ""), ("fair", False, "")], "", "", obj="O4"),
            num("m7u16s4r08", "1 icon = 1000 litres. Half an icon = ? litres", 500, "", "500.", obj="O4"),
        ],
        "prac": [
            num("m7u16s4p01", "'Each person uses 140 litres of water a day.' How many litres for a family of 4 in a week?", 3920, "", "3920.", obj="O4"),
            explain("m7u16s4p02", "A poster says 'Sales up 50%!' Why might this be misleading?", [("50% of what / small starting value", ["of what|start|small|base|original"])], 1, "We don't know the starting value: going from 2 to 3 sales is 'up 50%' but tiny.", "", obj="O4"),
            num("m7u16s4p03", "1 icon = 8 cars. An infographic shows 3.75 icons. Cars?", 30, "", "30.", obj="O4"),
            mcq("m7u16s4p04", "Which claim needs the most checking?", [("'9 out of 10 people prefer it' (sample not given)", True, ""), ("'The Earth orbits the Sun'", False, "")], "", "", obj="O4"),
            num("m7u16s4p05", "A waffle infographic: 18 of 100 squares red. In a town of 25 000, how many is that?", 4500, "", "4500.", obj="O4"),
            explain("m7u16s4p06", "Suggest two things to include in a fair infographic about students' sleep.", [("source / sample size", ["source|sample|how many|asked"]), ("same size icons / scale / units", ["same size|scale|unit|axis|key"])], 2, "State the source and sample size, use a clear key with same-sized icons, and give units (hours).", "", obj="O4"),
            num("m7u16s4p07", "'1 in 20 bottles is recycled.' What percentage?", 5, "", "5%.", obj="O4"),
            mcq("m7u16s4p08", "Doubling both length and width of a picture multiplies its area by …", [("4", True, ""), ("2", False, "")], "", "", obj="O4"),
        ],
        "adv": [
            explain("m7u16s4a01", "* Advanced. A chart's bars start at 90 instead of 0 to show 'Brand A 95, Brand B 92'. How does this mislead?", [("differences exaggerated", ["exaggerat|look bigger|much bigger|mislead"]), ("axis not from zero", ["zero|0|90"])], 2, "Starting at 90 makes A's bar look more than twice B's, though the scores are very close.", "", diff="H", obj="O4"),
            num("m7u16s4a02", "* Advanced. A picture is enlarged so its area is 9 times bigger. How many times taller is it?", 3, "", "3.", diff="H", obj="O4"),
            mcq("m7u16s4a03", "* Advanced. Best way to show 'twice as many'?", [("twice as many same-sized icons", True, ""), ("one icon twice as tall and wide", False, "")], "", "", diff="H", obj="O4"),
        ],
        "more": [
            num("m7u16s4m01", "1 icon = 10. 9 icons?", 90, "", "90.", obj="O4"),
            num("m7u16s4m02", "1 icon = 5. 3.5 icons?", 17.5, "", "17.5.", obj="O4"),
            num("m7u16s4m03", "'1 in 4' of 60?", 15, "", "15.", obj="O4"),
            num("m7u16s4m04", "1 icon = 30. Icons for 120?", 4, "", "4.", obj="O4"),
            mcq("m7u16s4m05", "A good infographic gives …", [("a source", True, ""), ("no key", False, "")], "", "", obj="O4"),
            num("m7u16s4m06", "'40%' of 350?", 140, "", "140.", obj="O4"),
        ],
    },
)

# =====================================================================================================
# 16.5 Representing data
# =====================================================================================================
NOTES[(16, "16.5")] = L(
    H("Choosing the right chart",
      "You have three sets of data: (1) your height every birthday from age 5 to 12; (2) how 30 classmates get to school; (3) test scores for boys and girls in four subjects.",
      "Which chart would you choose for each? Think about it before you read on."),
    R("Types of data",
      "Categorical (words), discrete (counted), continuous (measured).",
      qq=mcq("m7u16s5t01", "Height is …", [("continuous", True, ""), ("categorical", False, "")], "", "")),
    I("Which chart for which data?",
      table=[["Chart", "Best for", "Example"], ["bar chart / pictogram", "comparing categories or discrete counts", "favourite sports"], ["dual bar chart", "comparing two groups across categories", "boys vs girls in 4 subjects"], ["compound bar chart", "totals and their parts", "sales: online + shop"], ["pie chart / waffle", "parts of a whole (proportions)", "how students travel"], ["line graph", "change over time (continuous)", "height each birthday"], ["frequency table / tally", "organising raw data", "dice results"]],
      then=["So: (1) line graph, (2) pie chart or bar chart, (3) dual bar chart."]),
    I("What makes a good chart",
      "A title, labelled axes with units, an even scale starting at 0 (for bars), a key if there are colours, and the source of the data.",
      "Choose the chart that answers the question you want to ask – comparing, showing parts of a whole, or showing a trend."),
    Y("Choose",
      mcq("m7u16s5t02", "Best chart for the temperature at noon each day for a month?", [("line graph", True, "Change over time."), ("pie chart", False, "Not parts of a whole."), ("pictogram", False, "")], "", "")),
    M("How do I choose a chart?",
      "What type of data is it? (categorical, discrete, continuous; over time?)",
      "What do you want to show? (compare, parts of a whole, trend)",
      "Pick the chart from the table and draw it carefully.",
      "Add a title, labels, units, a key and a fair scale."),
    W("Proportions",
      "A café records the drinks sold in a day: coffee 120, tea 60, juice 30, water 30. Which chart shows the share of each drink?",
      [("parts of a whole", ""), ("pie chart (or waffle)", ""), ("angles: 180°, 90°, 45°, 45°", "total 240 → 1.5° each")],
      "pie chart"),
    W("A trend",
      "A town's population each year from 2015 to 2024. Which chart?",
      [("change over time", ""), ("line graph", "")],
      "line graph"),
    W("Two groups",
      "Hours of sport per week for Year 7 and Year 9 in five sports. Which chart?",
      [("compare two groups across categories", ""), ("dual bar chart", "")],
      "dual bar chart"),
    W("Improving a chart",
      "A bar chart has no title, an axis starting at 20 and no units. Suggest improvements.",
      [("add a title", ""), ("start the axis at 0", "fair comparison"), ("label the axis with units", "")],
      "title, axis from 0, units"),
    Y("Choose",
      mcq("m7u16s5t03", "Best chart for 'percentage of the budget spent on each item'?", [("pie chart", True, ""), ("line graph", False, ""), ("dual bar chart", False, "")], "", "")),
    ER("A line graph for categories",
       "Favourite fruit: apple 8, banana 5, mango 11. Choose a chart.",
       ["Plot the points apple, banana, mango", "Join them with lines to make a line graph"],
       1,
       "The categories are not in time order, so joining points means nothing. Use a bar chart (or pie chart).",
       [("Draw a bar chart with a bar for each fruit", "")],
       "Find the first wrong line.", id="m7u16s5t04"),
    X("Line graphs for categories",
      "Only join points with lines when the x-axis is continuous, like time."),
    T("Ask a question first",
      "Decide what you want the reader to see; then choose the chart."),
    K("What to remember",
      "Bar charts compare categories; dual bars compare two groups.",
      "Pie charts and waffles show parts of a whole.",
      "Line graphs show change over time.",
      "Good charts have titles, labels, units, a key and a fair scale."),
    stops=[
        (0, mcq("m7u16s5k01", "Before you go on: height every birthday is best shown on a …", [("line graph", True, ""), ("pie chart", False, "")], "", "")),
        (4, mcq("m7u16s5k02", "To show parts of a whole, use a …", [("pie chart", True, ""), ("line graph", False, "")], "", "")),
        (9, mcq("m7u16s5k03", "Comparing two classes' scores in 3 tests: …", [("dual bar chart", True, ""), ("pie chart", False, "")], "", "")),
        (14, mcq("m7u16s5k04", "Quick check: bar chart axes should usually start at …", [("0", True, ""), ("the smallest value", False, "")], "", "")),
    ],
    practice={
        "req": [
            mcq("m7u16s5r01", "Favourite colours of 30 students: best chart?", [("bar chart", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r02", "A plant's height each week: best chart?", [("line graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r03", "How a budget is split: best chart?", [("pie chart", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r04", "Sales of 3 products in 2 shops: best chart?", [("dual bar chart", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r05", "A good chart needs …", [("a title and labelled axes", True, ""), ("3D effects", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r06", "Total and parts each month: best chart?", [("compound bar chart", True, ""), ("pictogram", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r07", "Organising 50 dice results first: …", [("tally / frequency table", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m7u16s5r08", "Percentage of a class with a pet, easy to count: …", [("waffle diagram", True, ""), ("line graph", False, "")], "", "", obj="O5"),
        ],
        "prac": [
            explain("m7u16s5p01", "Why is a pie chart not good for showing a city's temperature each month?", [("not parts of a whole", ["whole|parts|proportion|share"]), ("change over time → line graph", ["time|trend|line"])], 2, "The temperatures are not parts of a whole; they change over time, so a line graph is better.", "", obj="O5"),
            explain("m7u16s5p02", "Name two features that make a chart easy to read.", [("title", ["title"]), ("labels / units / key / scale", ["label|unit|key|scale"])], 2, "A clear title and labelled axes with units (also a key and an even scale).", "", obj="O5"),
            mcq("m7u16s5p03", "A chart's bars have different widths. This is …", [("misleading", True, ""), ("fine", False, "")], "", "", obj="O5"),
            mcq("m7u16s5p04", "Data: number of goals in each of 20 matches (0–5). Best chart?", [("bar chart", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            num("m7u16s5p05", "Café drinks: coffee 120 of 240. Pie chart angle for coffee?", 180, "", "180°.", obj="O5"),
            mcq("m7u16s5p06", "Which is NOT suitable for categorical data?", [("line graph", True, ""), ("bar chart", False, ""), ("pie chart", False, "")], "", "", obj="O5"),
            explain("m7u16s5p07", "Give one advantage of a bar chart over a pie chart.", [("actual values / easy comparison", ["value|number|compar|read|height"])], 1, "A bar chart shows the actual frequencies and makes comparing values easy.", "", obj="O5"),
            mcq("m7u16s5p08", "Monthly rainfall for two cities over a year: best chart?", [("dual bar chart (or two line graphs)", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
        ],
        "adv": [
            explain("m7u16s5a01", "* Advanced. Design (describe) a chart to show how 200 students travel to school, split by Year 7 and Year 8.", [("compound or dual bar chart", ["compound|dual|stacked|side"]), ("key / labels", ["key|label|title"])], 2, "A dual (or compound) bar chart: categories walk/bus/car/bike, two colours for Y7 and Y8, a key, title and labelled frequency axis.", "", diff="H", obj="O5"),
            mcq("m7u16s5a02", "* Advanced. A newspaper shows a 3D pie chart tilted so the front slice looks bigger. This is …", [("misleading", True, ""), ("more accurate", False, "")], "", "", diff="H", obj="O5"),
            explain("m7u16s5a03", "* Advanced. When is a pictogram a poor choice?", [("large or awkward values / partial icons", ["large|fraction|part|exact|precise|hard"])], 1, "When values are large or not multiples of the key, icons must be cut into awkward parts and are hard to read exactly.", "", diff="H", obj="O5"),
        ],
        "more": [
            mcq("m7u16s5m01", "Change over time: …", [("line graph", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m7u16s5m02", "Parts of a whole: …", [("pie chart", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m7u16s5m03", "Compare categories: …", [("bar chart", True, ""), ("line graph", False, "")], "", "", obj="O5"),
            mcq("m7u16s5m04", "Two groups, several categories: …", [("dual bar chart", True, ""), ("pie chart", False, "")], "", "", obj="O5"),
            mcq("m7u16s5m05", "Every chart needs a …", [("title", True, ""), ("picture", False, "")], "", "", obj="O5"),
            mcq("m7u16s5m06", "Percentages easy to count: …", [("waffle", True, ""), ("line graph", False, "")], "", "", obj="O5"),
        ],
    },
)

# =====================================================================================================
# 16.6 Using statistics
# =====================================================================================================
NOTES[(16, "16.6")] = L(
    H("Which team is better?",
      "Two basketball players' points in their last 5 games: **Ana: 12, 15, 11, 14, 13** and **Bo: 4, 25, 9, 22, 5**.",
      "Who scores more on average? Who is more consistent? Try it before you read on."),
    R("Ordering numbers",
      "Write data in order, smallest first: 12, 15, 11, 14, 13 → 11, 12, 13, 14, 15.",
      qq=mcq("m7u16s6t01", "Order 9, 4, 22, 5, 25.", [("4, 5, 9, 22, 25", True, ""), ("4, 9, 5, 22, 25", False, "")], "", "")),
    I("Averages",
      table=[["Average", "How to find it", "Ana", "Bo"], ["mode", "the most common value", "none", "none"], ["median", "the middle value when in order", "13", "9"], ["mean", "total ÷ number of values", "65 ÷ 5 = 13", "65 ÷ 5 = 13"]],
      then=["Both players have a mean of 13 points."]),
    I("Range – how spread out?",
      "The **range** = largest − smallest. It measures **consistency**: a smaller range means more consistent.",
      "Ana: 15 − 11 = **4**. Bo: 25 − 4 = **21**. Same mean, but Ana is far more consistent.",
      "To compare two sets of data, compare an **average** (which is bigger?) AND the **range** (which is more spread out?), and write a sentence in context."),
    Y("Mean",
      num("m7u16s6t02", "Find the mean of 6, 9, 3, 10, 7.", 7, "Total ÷ 5.", "35 ÷ 5 = 7.", errs=[(35, "Divide the total by how many values.")])),
    M("How do I compare two sets of data?",
      "Find an average for each (mean, median or mode).",
      "Find the range for each.",
      "Compare: which average is higher? which range is smaller?",
      "Write two sentences in context, e.g. 'On average A scored more; B was more consistent.'"),
    W("Median with an even number of values",
      "Find the median of 8, 3, 12, 6, 10, 5.",
      [("order: 3, 5, 6, 8, 10, 12", ""), ("two middle values: 6 and 8", ""), ("halfway: 7", "")],
      "7"),
    W("Mode",
      "Shoe sizes: 5, 6, 6, 7, 6, 8, 5. Find the mode.",
      [("6 appears 3 times – the most", "")],
      "6"),
    W("Comparing",
      "Plant heights (cm). Fertiliser: mean 24, range 6. No fertiliser: mean 19, range 11. Compare.",
      [("mean: 24 > 19 – fertilised plants grew taller on average", ""), ("range: 6 < 11 – fertilised plants were more consistent", "")],
      "taller on average and more consistent with fertiliser"),
    W("Which average?",
      "Salaries at a small company: $20k, $22k, $24k, $25k, $200k. Which average best represents a typical salary?",
      [("mean = 291 ÷ 5 = $58.2k – pulled up by one huge salary", ""), ("median = $24k – typical", "")],
      "the median"),
    Y("Range",
      num("m7u16s6t03", "Find the range of 14, 8, 21, 17, 9.", 13, "", "21 − 8 = 13.", errs=[(21, "Subtract the smallest from the largest.")])),
    ER("Median without ordering",
       "Find the median of 9, 2, 7, 4, 5.",
       ["The middle value of the list is 7", "Median = 7"],
       0,
       "Put the data in order first: 2, 4, 5, 7, 9. The middle value is 5.",
       [("order: 2, 4, 5, 7, 9", ""), ("Median = 5", "")],
       "Find the first wrong line.", id="m7u16s6t04"),
    X("Forgetting to order",
      "The median is the middle of the ORDERED list."),
    T("Real life",
      "Sports coaches, weather reports and exam boards use averages and ranges to compare performance."),
    K("What to remember",
      "Mode = most common; median = middle when ordered; mean = total ÷ number.",
      "Range = largest − smallest (spread / consistency).",
      "Compare with an average AND the range.",
      "Choose the median when there are extreme values."),
    stops=[
        (0, num("m7u16s6k01", "Before you go on: Ana's mean points (12, 15, 11, 14, 13)?", 13, "", "65 ÷ 5 = 13.")),
        (4, num("m7u16s6k02", "Mean of 4, 8, 6, 2?", 5, "", "5.")),
        (9, num("m7u16s6k03", "Median of 3, 9, 4, 7?", 5.5, "Order: 3, 4, 7, 9.", "5.5.")),
        (14, mcq("m7u16s6k04", "Quick check: a smaller range means …", [("more consistent", True, ""), ("higher scores", False, "")], "", "")),
    ],
    practice={
        "req": [
            num("m7u16s6r01", "Mode of 3, 5, 5, 2, 5, 1?", 5, "", "5.", obj="O6"),
            num("m7u16s6r02", "Median of 7, 2, 9, 4, 6?", 6, "", "6.", obj="O6"),
            num("m7u16s6r03", "Mean of 10, 12, 14, 16?", 13, "", "13.", obj="O6"),
            num("m7u16s6r04", "Range of 31, 18, 25, 40?", 22, "", "22.", obj="O6"),
            num("m7u16s6r05", "Median of 2, 8, 5, 11?", 6.5, "", "6.5.", obj="O6"),
            num("m7u16s6r06", "Mean of 1.5, 2.5, 3.5?", 2.5, "", "2.5.", obj="O6"),
            mcq("m7u16s6r07", "Which measures spread?", [("range", True, ""), ("mean", False, "")], "", "", obj="O6"),
            num("m7u16s6r08", "Mean of 4 numbers is 6. Total?", 24, "", "24.", obj="O6"),
        ],
        "prac": [
            num("m7u16s6p01", "Mean of 5 numbers is 8. Four are 6, 9, 7, 10. Fifth?", 8, "Total 40.", "8.", obj="O6"),
            mcq("m7u16s6p02", "Class A: mean 62, range 30. Class B: mean 58, range 12. Which statement is right?", [("A scored higher on average; B was more consistent", True, ""), ("B scored higher; A more consistent", False, "")], "", "", obj="O6"),
            num("m7u16s6p03", "Median of 13, 7, 22, 9, 15, 18, 11?", 13, "Order first.", "13.", obj="O6"),
            explain("m7u16s6p04", "House prices: $90k, $95k, $100k, $110k, $900k. Which average is best? Explain.", [("median", ["median"]), ("$900k extreme / pulls mean up", ["900|extreme|outlier|pull|skew|high"])], 2, "The median ($100k), because the $900k house pulls the mean up so it doesn't represent a typical price.", "", obj="O6"),
            num("m7u16s6p05", "Range of temperatures −4, 3, −1, 6, 0 (°C)?", 10, "", "10.", obj="O6"),
            num("m7u16s6p06", "Mean of −2, 4, 1, −3?", 0, "", "0.", obj="O6"),
            mcq("m7u16s6p07", "Data with no repeated values has …", [("no mode", True, ""), ("mode 0", False, "")], "", "", obj="O6"),
            num("m7u16s6p08", "Ten students' mean height is 150 cm. One more student of 161 cm joins. New mean?", 151, "1500 + 161 = 1661; ÷ 11.", "151.", obj="O6"),
        ],
        "adv": [
            num("m7u16s6a01", "* Advanced. Five numbers have mode 4, median 5, mean 6, range 7. The smallest is 3. Find the largest.", 10, "", "Largest = 3 + 7 = 10.", diff="VH", obj="O6"),
            explain("m7u16s6a02", "* Advanced. Write a set of 5 numbers with mean 10 and range 0.", [("all 10", ["10, ?10|all.*10|five 10|10s"])], 1, "10, 10, 10, 10, 10.", "", diff="H", obj="O6"),
            num("m7u16s6a03", "* Advanced. The mean of 6 numbers is 12. When one is removed, the mean of the rest is 11. Which number was removed?", 17, "72 − 55.", "17.", diff="VH", obj="O6"),
        ],
        "more": [
            num("m7u16s6m01", "Mode of 2, 2, 3, 4?", 2, "", "2.", obj="O6"),
            num("m7u16s6m02", "Median of 1, 3, 9?", 3, "", "3.", obj="O6"),
            num("m7u16s6m03", "Mean of 2, 4, 6?", 4, "", "4.", obj="O6"),
            num("m7u16s6m04", "Range of 5, 12, 8?", 7, "", "7.", obj="O6"),
            num("m7u16s6m05", "Median of 4, 6, 8, 10?", 7, "", "7.", obj="O6"),
            num("m7u16s6m06", "Mean of 7, 7, 7, 11?", 8, "", "8.", obj="O6"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): the lunch table, rain chart and screen-time chart the questions refer to;
# rows and columns with the missing cell as ?; compound bars as bar models; pie charts with the asked angle as ?;
# waffles; icon keys as equal boxes; data sets as number cards.
# =====================================================================================================
import re as _re
from maths_notes_v4.kit4 import auto_figs, add_figs
LUNCH = {"kind": "ctable", "cols": ["", "Pasta", "Rice", "Salad", "Total"], "rows": [["Year 7", "14", "10", "6", "30"], ["Year 8", "12", "13", "9", "34"], ["Total", "26", "23", "15", "64"]], "side": True, "rh": 60}
RAIN = BAR(["Jan A", "Jan B", "Feb A", "Feb B"], [60, 80, 45, 30], 80, 10, "Rain (mm)", [B1, B2, B1, B2])
SCREEN = BAR(["Sat boys", "Sat girls", "Sun boys", "Sun girls"], [4, 3, 5, 4], 6, 1, "Hours", [B1, B2, B1, B2])
_v = lambda t: float(t.replace(",", "").replace(" ", "").replace("−", "-"))


def CARDS(vals):
    return {"kind": "bars", "rows": [{"segs": [{"t": v.strip(), "w": 1, "fill": "#fff"} for v in vals]}]}


def STACK(parts, total):
    """one compound bar: parts [(text, size)], total text"""
    return {"kind": "bars", "rows": [{"segs": [dict({"t": t, "w": w}, c=i) for i, (t, w) in enumerate(parts)], "total": total}]}


def ICONS(n, key):
    whole, half = int(n), n - int(n)
    return {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * whole + ([{"t": "", "w": half, "c": 0}] if half else []), "total": key}]}


def _pic(q):
    p = q["prompt"]
    if _re.match(r"^(Lunch table|From the lunch table|Using the lunch table|Grand total of the lunch)", p): return LUNCH
    if _re.match(r"^(Rain chart|Using the rain chart)", p): return RAIN
    if p.startswith("Screen time:"): return SCREEN
    m = _re.match(r"^Row: ([\d, ?]+), total (\d+)", p)
    if m: c = [x.strip() for x in m[1].split(",")]; return {"kind": "ctable", "cols": [""] * len(c) + ["Total"], "rows": [c + [m[2]]]}
    m = _re.match(r"^Column: ([\d, ?]+), total (\d+)", p)
    if m: c = [x.strip() for x in m[1].split(",")]; return {"kind": "ctable", "rows": [[x] for x in c] + [[m[2]]], "rh": 50}
    m = _re.match(r"^Compound(?: bar)? (\d+), (bottom|top)(?: section)? (\d+)", p)
    if m: a, b = int(m[3]), int(m[1]) - int(m[3]); return STACK([(m[3], a), ("?", b)] if m[2] == "bottom" else [("?", b), (m[3], a)], m[1])
    m = _re.match(r"^(?:A compound bar has sections|Sections) ([\d, and]+)\. Total", p)
    if m: v = [int(x) for x in _re.findall(r"\d+", m[1])]; return STACK([(str(x), x) for x in v], "?")
    m = _re.match(r"^Total (\d+); group (\d+)\. Angle", p)
    if m: t, g = int(m[1]), int(m[2]); return PIE(["group", "the rest"], [g, t - g], angles=True, hide=[0, 1])
    m = _re.match(r"^Total (\d+); sector (\d+)°\. Frequency", p)
    if m: return PIE(["sector", "the rest"], [int(m[2]), 360 - int(m[2])], angles=True, hide=[1], title=f"total {m[1]}")
    m = _re.match(r"^Total (\d+); groups ([\d, ]+)\.", p)
    if m: v = [int(x) for x in m[2].split(",")]; return PIE([str(x) for x in v], v)
    m = _re.match(r"^Angles ([\d°, ]+?),? and x|^Angles ([\d°, ]+), x", p)
    if m: v = [int(x) for x in _re.findall(r"\d+", m[1] or m[2])]; return PIE([f"{x}°" for x in v] + ["x"], v + [360 - sum(v)], angles=True, hide=[len(v)])
    m = _re.match(r"^Waffle(?::)? (\d+) (?:squares )?(?:shaded)?", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.match(r"^1 icon = ([\d ]+)(?: [a-z]+)?\. ([\d.]+|Half an) icons?", p)
    if m: return ICONS(0.5 if m[2] == "Half an" else float(m[2]), f"one box = {m[1]}")
    m = _re.match(r"^(?:Mode|Median|Mean|Range) of ([−\d., ]+)(?: \(°C\))?\?", p) or _re.match(r"^Range of temperatures ([−\d, ]+)", p)
    if m: return CARDS(m[1].rstrip(", ").split(","))
    return None


add_figs(NOTES, {
    "m7u16s1p01": {"kind": "ctable", "cols": ["", "Bus", "Walk", "Total"], "rows": [["Y7", "12", "?", "30"], ["Y8", "?", "9", "?"], ["Total", "30", "?", "57"]], "side": True},
    "m7u16s1p02": {"kind": "ctable", "cols": ["", "Coffee", "No coffee", "Total"], "rows": [["Tea", "20", "?", "45"], ["No tea", "", "", ""], ["Total", "", "", "80"]], "side": True},
    "m7u16s1p06": {"kind": "ctable", "cols": ["", "Phone", "No phone", "Total"], "rows": [["Girls", "25", "", "40"], ["Boys", "21", "", "35"]], "side": True},
    "m7u16s1p07": {"kind": "ctable", "cols": ["", "Phone", "No phone", "Total"], "rows": [["Girls", "25", "", "40"], ["Boys", "21", "", "35"]], "side": True},
    "m7u16s1p04": LUNCH,
    "m7u16s1a01": {"kind": "ctable", "cols": ["", "Glasses", "No glasses", "Total"], "rows": [["Adults", "25", "", "60"], ["Children", "?", "", ""], ["Total", "35", "", "100"]], "side": True},
    "m7u16s1a02": {"kind": "ctable", "cols": ["", "Chess", "Total"], "rows": [["Boys", "20", "50"], ["Girls", "15", "30"]], "side": True},
    "m7u16s2r05": {"kind": "row", "items": [STACK([("", 3), ("", 2)], ""), RAIN], "caps": ["A", "B"]},
    "m7u16s2r06": RAIN,
    "m7u16s2p02": {"kind": "bars", "rows": [{"segs": [{"t": "18", "w": 18, "c": 0}, {"t": "", "w": 12, "c": 1}], "total": "Mon 30"}, {"segs": [{"t": "10", "w": 10, "c": 0}, {"t": "", "w": 16, "c": 1}], "total": "Tue 26"}]},
    "m7u16s2p03": STACK([("bus", 12), ("walk", 9), ("car", 6)], "27"),
    "m7u16s2p04": RAIN,
    "m7u16s2p06": STACK([("14", 14)], "14"),
    "m7u16s2a01": BAR(["A", "B"], [95, 92], 100, 10, "Score"),
    "m7u16s2a02": STACK([("1 part", 1), ("2 parts", 2), ("3 parts", 3)], "48"),
    "m7u16s3r05": {"kind": "waffle", "n": 62},
    "m7u16s3r07": {"kind": "waffle", "n": 15, "title": "400 people"},
    "m7u16s3r08": PIE(["Walk", "Bus", "Car", "Bike"], [60, 30, 18, 12]),
    "m7u16s3p01": PIE(["Bike", "Other"], [36, 324], angles=True, title="120 students"),
    "m7u16s3p03": PIE(["sector", "the rest"], [54, 306], angles=True),
    "m7u16s3p04": PIE(["Walk", "Bus", "Car", "Bike"], [60, 30, 18, 12]),
    "m7u16s3p05": PIE(["Food", "Other"], [75, 285], angles=True, title="budget $2400"),
    "m7u16s3p07": {"kind": "bars", "rows": [{"segs": [{"t": "yes", "w": 3, "c": 0}, {"t": "no", "w": 1, "c": 1}], "total": "100 squares"}]},
    "m7u16s3a01": PIE(["A", "B", "C"], [150, 90, 120], angles=True, hide=[2]),
    "m7u16s3a03": {"kind": "row", "items": [{"kind": "waffle", "n": 37}, PIE(["yes", "no"], [37, 63])]},
    "m7u16s4r03": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * 2 + [{"t": "", "w": 1, "fill": "#fff"}] * 3, "total": "2 in 5"}]},
    "m7u16s4r06": {"kind": "waffle", "n": 75, "title": "480 households"},
    "m7u16s4r07": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [1, 0], [1, 1], [0, 1]]}, {"kind": "shape", "pts": [[0, 0], [3, 0], [3, 3], [0, 3]]}], "caps": ["shop A: 50", "shop B: 50"]},
    "m7u16s4p03": ICONS(3.75, "one box = 8 cars"),
    "m7u16s4p05": {"kind": "waffle", "n": 18, "title": "a town of 25 000"},
    "m7u16s4p07": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] + [{"t": "", "w": 1, "fill": "#fff"}] * 19, "total": "1 in 20"}]},
    "m7u16s4p08": {"kind": "row", "items": [{"kind": "shape", "pts": [[0, 0], [2, 0], [2, 1], [0, 1]], "s": ["2", "1", "", ""]}, {"kind": "shape", "pts": [[0, 0], [4, 0], [4, 2], [0, 2]], "s": ["4", "2", "", ""]}]},
    "m7u16s4a01": BAR(["Brand A", "Brand B"], [95, 92], 100, 10, "Score"),
    "m7u16s4a03": {"kind": "row", "items": [ICONS(2, ""), ICONS(4, "")], "caps": ["2015", "2025"]},
    "m7u16s5r01": {"kind": "ctable", "cols": ["Colour", "Red", "Blue", "Green", "Yellow"], "rows": [["Students", "9", "11", "6", "4"]]},
    "m7u16s5r02": {"kind": "ctable", "cols": ["Week", "1", "2", "3", "4", "5"], "rows": [["Height (cm)", "2", "5", "9", "12", "14"]]},
    "m7u16s5r03": {"kind": "ctable", "cols": ["Rent", "Food", "Travel", "Other"], "rows": [["$600", "$300", "$150", "$150"]]},
    "m7u16s5r04": {"kind": "ctable", "cols": ["", "Pens", "Books", "Bags"], "rows": [["Shop 1", "40", "25", "12"], ["Shop 2", "35", "30", "18"]], "side": True},
    "m7u16s5r06": {"kind": "ctable", "cols": ["Month", "Jan", "Feb", "Mar"], "rows": [["Online", "20", "26", "30"], ["In shop", "35", "31", "28"]], "side": True},
    "m7u16s5r07": {"kind": "dice", "faces": [3, 5, 1, 6, 2]},
    "m7u16s5r08": {"kind": "waffle", "n": 43},
    "m7u16s5p01": BAR(["Jan", "Apr", "Jul", "Oct"], [4, 13, 24, 15], 30, 5, "°C"),
    "m7u16s5p03": BAR(["A", "B", "C"], [12, 12, 12], 15, 3, ""),
    "m7u16s5p04": {"kind": "ctable", "cols": ["Goals", "0", "1", "2", "3", "4", "5"], "rows": [["Matches", "3", "6", "5", "3", "2", "1"]]},
    "m7u16s5p05": PIE(["Coffee", "Other"], [120, 120]),
    "m7u16s5p08": {"kind": "ctable", "cols": ["", "Jan", "Feb", "…", "Dec"], "rows": [["City A", "80", "65", "…", "90"], ["City B", "20", "15", "…", "30"]], "side": True},
    "m7u16s5a02": PIE(["A", "B", "C"], [1, 1, 1]),
    "m7u16s6p01": CARDS(["6", "9", "7", "10", "?"]),
    "m7u16s6p03": CARDS("13, 7, 22, 9, 15, 18, 11".split(",")),
    "m7u16s6p04": BAR(["A", "B", "C", "D", "E"], [90, 95, 100, 110, 900], 1000, 100, "Price ($k)"),
    "m7u16s6p08": {"kind": "ctable", "rows": [["10 students", "mean 150 cm"], ["1 new student", "161 cm"]], "side": True},
    "m7u16s6a01": CARDS(["3", "4", "4", "?", "?"]),
    "m7u16s6a03": CARDS(["?"] * 6),
})
auto_figs(NOTES, _pic)
test_pic = _pic


def _tpic(q):
    """Unit Test prompts: the data as number cards (the unknown as ?), compound bars and pies without the answer, icon keys"""
    p = q["prompt"]
    m = _re.search(r"(?:mode|range) of ([\d, ]+)\.", p)
    if m: return CARDS(m[1].split(","))
    m = _re.search(r"mean of five numbers is (\d+)\. Four of them are ([\d, ]+)\.|Five numbers have a mean of (\d+)\. Four of them are ([\d, ]+)\.", p)
    if m: v = (m[2] or m[4]).split(","); return CARDS(v + ["?"])
    m = _re.search(r"values ([\d, ]+) have mean", p)
    if m: return CARDS(m[1].split(",") + ["100"])
    m = _re.search(r"mean of (\d+), (\d+), (\d+) and (\d+)", p)
    if m: return CARDS(list(m.groups()))
    m = _re.search(r"bottom part \(boys\) reaches (\d+) and the whole bar reaches (\d+)", p)
    if m: a, t = int(m[1]), int(m[2]); return STACK([(f"boys {a}", a), ("girls ?", t - a)], str(t))
    m = _re.search(r"each apple symbol stands for (\d+) apples\. There are (\d+) symbols", p)
    if m: return {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "c": 0}] * min(int(m[2]), 13), "total": "13 boxes"}, {"segs": [{"t": "", "w": 1, "c": 0}] * max(int(m[2]) - 13, 1), "total": f"{int(m[2]) - 13} boxes"}]} | {"top": f"one box = {m[1]} apples"}
    m = _re.search(r"shows (\d+) out of every 100 people", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.search(r"waffle diagram with (\d+) shaded", p)
    if m: return {"kind": "waffle", "n": int(m[1])}
    m = _re.search(r"School A's pie chart \((\d+) students\) 'Bus' is half the pie\. In School B's pie chart \((\d+) students\)", p)
    if m: return {"kind": "row", "items": [PIE(["Bus", "Other"], [1, 1]), PIE(["Bus", "Other"], [1, 3])], "caps": [f"School A ({m[1]})", f"School B ({m[2]})"]}
    m = _re.search(r"Team A: mean (\d+) points, range (\d+)\. Team B: mean (\d+) points, range (\d+)", p)
    if m: return {"kind": "ctable", "cols": ["", "Mean", "Range"], "rows": [["Team A", m[1], m[2]], ["Team B", m[3], m[4]]], "side": True}
    m = _re.search(r"class of (\d+) has (\d+) boys", p)
    if m: return STACK([(f"boys {m[2]}", int(m[2])), ("girls ?", int(m[1]) - int(m[2]))], m[1])
    if "two-way table is useful" in p: return LUNCH
    return _pic(q)


test_pic = _tpic
