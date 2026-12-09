# -*- coding: utf-8 -*-
"""Stage 7 · Unit 6 Collecting data – v4 lessons (Camday's own text, numbers and questions)."""
from maths_notes_v4.kit4 import H, R, I, M, W, Y, ER, X, T, K, L, num, mcq, table, short, explain, grid, expr, BK, Ex

NOTES = {}

# =====================================================================================================
# 6.1 Conducting an investigation
# =====================================================================================================
NOTES[(6, "6.1")] = L(
    H("Is the school bus late?",
      "Students say: **'The school bus is late more often on rainy days.'** The head teacher wants evidence before calling the bus company.",
      "What would you need to record, and for how long, to test this? Think about it before you read on."),
    R("Tally marks",
      "Tallies are grouped in fives: four strokes and a fifth across them. 卌 卌 ||| = 13.",
      qq=num("m7u06s1t01", "How many does 卌 卌 卌 |||| show?", 19, "Count the fives first.", "15 + 4 = 19.", errs=[(18, "Each gate is 5: 3 × 5 + 4 = 19.")])),
    I("Statistical questions and predictions",
      "A **statistical question** is answered by collecting and analysing **data**, and the answer can vary: 'How many minutes late is the bus?' is statistical; 'What time does the bus leave?' is not – it has one fixed answer.",
      "A **prediction** (hypothesis) is a statement you test with data: 'The bus is late more often on rainy days.'",
      "Planning an investigation: (1) write the question or prediction, (2) decide what data to collect and how, (3) collect and record it, (4) present and analyse it, (5) write a conclusion – does the data support the prediction?"),
    I("Types of data",
      table=[["Type", "What it is", "Example"], ["categorical", "words or categories", "weather: sunny, rainy, cloudy"], ["discrete", "numbers you count – only certain values", "number of late buses: 0, 1, 2 …"], ["continuous", "numbers you measure – any value in a range", "minutes late: 4.5, 7.25 …"]],
      then=["Discrete data is often whole numbers; shoe sizes (5, 5½, 6) are also discrete because only some values are possible.",
            "Continuous data is measured – length, mass, time, temperature – and is rounded when recorded."]),
    Y("Data types",
      mcq("m7u06s1t02", "The masses of apples in a box are which type of data?", [("continuous", True, "Mass is measured."), ("discrete", False, "Mass can take any value."), ("categorical", False, "Mass is a number.")],
          "Is it counted, measured or a word?", "Continuous.")),
    M("How do I plan and record an investigation?",
      "Write a clear question or prediction.",
      "Decide which data you need, its type and how to collect it (survey, observation, experiment, existing records).",
      "Design a data-collection sheet or frequency table before you start.",
      "Collect enough data, then analyse it and write a conclusion linked to the prediction."),
    W("A data-collection sheet",
      "Design a sheet to test 'The bus is late more often on rainy days'.",
      [("Columns: date, weather, late? (yes/no), minutes late", "record every school day"), ("Collect for at least 4 weeks", "so there are enough rainy AND dry days"), ("Afterwards count: rainy days late / rainy days, dry days late / dry days", "compare fractions or percentages, not just counts")],
      "A table with date, weather, late?, minutes late"),
    W("A frequency table from tallies",
      "Number of people in 20 cars at a crossing: 1, 2, 1, 3, 1, 4, 2, 1, 1, 2, 5, 1, 2, 3, 1, 1, 2, 4, 1, 2. Make a frequency table.",
      [("List the possible values 1 to 5 in the first column", ""), ("Go through the list ONCE, making a tally mark for each value", "cross off each number as you go"), ("Count the tallies: 1 → 9, 2 → 6, 3 → 2, 4 → 2, 5 → 1", ""), ("9 + 6 + 2 + 2 + 1 = 20", "the total must match the 20 cars")],
      "1: 9, 2: 6, 3: 2, 4: 2, 5: 1",
      table=[["People", "Tally", "Frequency"], ["1", "卌 ||||", "9"], ["2", "卌 |", "6"], ["3", "||", "2"], ["4", "||", "2"], ["5", "|", "1"]],
      check="Frequencies add up to 20 cars. ✓"),
    W("Grouping continuous data",
      "Times (minutes) for students to walk to school are measured. How should you record them?",
      [("Time is continuous, so use groups (classes)", ""), ("0 ≤ t < 5, 5 ≤ t < 10, 10 ≤ t < 15, …", "no gaps, no overlaps"), ("A time of exactly 10 minutes goes in 10 ≤ t < 15", "≤ includes, < does not")],
      "Equal non-overlapping groups like 5 ≤ t < 10"),
    W("Choosing how to collect",
      "Which method suits each question? (a) Favourite school lunch (b) How high a ball bounces (c) Rainfall last year",
      [("(a) a survey / questionnaire", "ask people"), ("(b) an experiment", "drop and measure"), ("(c) existing records", "a weather website or office")],
      "survey, experiment, existing data"),
    Y("Grouping",
      mcq("m7u06s1t03", "Which set of groups is correct for heights h cm?", [("140 ≤ h < 150, 150 ≤ h < 160, 160 ≤ h < 170", True, "No gaps, no overlaps."),
                                                                     ("140–150, 150–160, 160–170", False, "Where does 150 go? The groups overlap."), ("140–149, 151–160", False, "There is a gap: 150 is missing.")],
          "Each value must fit in exactly one group.", "140 ≤ h < 150, …")),
    ER("Comparing counts, not fairly",
       "In a month there were 15 dry days (bus late on 6) and 5 rainy days (bus late on 3). Is the bus late more often on rainy days?",
       ["Late on 6 dry days and 3 rainy days", "6 > 3, so the bus is late more often on dry days"],
       1,
       "There were three times as many dry days, so compare the proportion: dry 6 out of 15 = 40%, rainy 3 out of 5 = 60%.",
       [("dry: 6/15 = 40%; rainy: 3/5 = 60%", ""), ("The data supports the prediction (small sample, though)", "")],
       "Find the first wrong line.", id="m7u06s1t04"),
    X("Overlapping groups",
      "Groups like 10–20, 20–30 overlap. Use 10 ≤ x < 20, 20 ≤ x < 30."),
    T("Check the total",
      "Add the frequencies: the total must equal the number of data values."),
    K("What to remember",
      "A statistical question is answered with data that can vary.",
      "Categorical = words; discrete = counted; continuous = measured.",
      "Plan: question → data → collect → present → conclude.",
      "Use tallies and frequency tables; group continuous data with no gaps or overlaps."),
    stops=[
        (0, mcq("m7u06s1k01", "Before you read on: which data would best test the bus prediction?", [("For each day: the weather and whether the bus was late", True, "You need both for every day."), ("The time the bus is due", False, "That doesn't change."), ("The colour of the bus", False, "")],
                "You need to link weather and lateness.", "Weather and lateness for each day.")),
        (4, grid("m7u06s1k02", "Sort the data.", ["categorical", "discrete", "continuous"], [("eye colour", "categorical"), ("number of pets", "discrete"), ("height", "continuous"), ("goals scored", "discrete")], "Words / counted / measured.", "")),
        (9, mcq("m7u06s1k03", "A time of 15 minutes goes in which group?", [("15 ≤ t < 20", True, ""), ("10 ≤ t < 15", False, "< 15 does not include 15.")], "", "15 ≤ t < 20.")),
        (14, mcq("m7u06s1k04", "Quick check: 'What is the capital of Peru?' is …", [("not a statistical question", True, "It has one fixed answer."), ("a statistical question", False, "")], "", "")),
    ],
    practice={
        "req": [
            grid("m7u06s1r01", "Type of data?", ["categorical", "discrete", "continuous"], [("favourite sport", "categorical"), ("number of siblings", "discrete"), ("mass of a parcel", "continuous"), ("shoe size", "discrete"), ("time to run 100 m", "continuous")], "", "", obj="O1"),
            num("m7u06s1r02", "How many does 卌 卌 || show?", 12, "", "12.", obj="O1"),
            mcq("m7u06s1r03", "Which is a statistical question?", [("How long do students in my class sleep?", True, "Answers vary."), ("How many days are in May?", False, "One answer.")], "", "", obj="O1"),
            mcq("m7u06s1r04", "Best method to find how far a paper plane flies?", [("experiment", True, ""), ("survey", False, ""), ("existing records", False, "")], "", "", obj="O1"),
            num("m7u06s1r05", "A frequency table has frequencies 4, 9, 6, 1. How many data values are there?", 20, "", "20.", obj="O1"),
            mcq("m7u06s1r06", "Where does 30 kg go?", [("30 ≤ m < 40", True, ""), ("20 ≤ m < 30", False, "")], "", "", obj="O1"),
            mcq("m7u06s1r07", "Which data is discrete?", [("number of cars in a car park", True, ""), ("length of a leaf", False, ""), ("temperature at noon", False, "")], "", "", obj="O1"),
            mcq("m7u06s1r08", "What should you write first when planning an investigation?", [("the question or prediction", True, ""), ("the conclusion", False, ""), ("the graph", False, "")], "", "", obj="O1"),
        ],
        "prac": [
            num("m7u06s1p01", "Dice throws: 3, 6, 1, 3, 2, 3, 5, 6, 3, 4. What is the frequency of 3?", 4, "", "4.", obj="O1"),
            mcq("m7u06s1p02", "Which groups are correct for ages (whole years)?", [("0–9, 10–19, 20–29", True, "Whole numbers: no gaps."), ("0–10, 10–20, 20–30", False, "10 and 20 are in two groups.")], "", "", obj="O1"),
            explain("m7u06s1p03", "Ravi asks only his friends whether the school should have a longer lunch break. Why might his results not be reliable?", [("friends similar / not everyone", ["friend|similar|not everyone|only|bias"]), ("need a wider group", ["more|whole school|range|different|random"])], 2,
                    "His friends may think like him, so they don't represent the whole school. He should ask a range of students from different classes.", "", obj="O1"),
            num("m7u06s1p04", "In 4 weeks, the bus was late on 4 of 10 rainy days. What percentage is that?", 40, "", "40%.", obj="O1"),
            mcq("m7u06s1p05", "Time is recorded as 7.3 min. This is …", [("continuous data, rounded", True, ""), ("discrete data", False, "")], "", "", obj="O1"),
            table("m7u06s1p06", "Complete the frequency table for pets: 0, 2, 1, 0, 1, 1, 3, 0, 1, 2.", ["Pets", "Frequency"], [["0", [3]], ["1", [4]], ["2", [2]], ["3", [1]]], "", "", obj="O1"),
            mcq("m7u06s1p07", "Which prediction can be tested with data?", [("Year 7 students sleep more on Saturdays than on Tuesdays", True, ""), ("Saturdays are nicer", False, "Not measurable.")], "", "", obj="O1"),
            explain("m7u06s1p08", "Why is it important that groups don't overlap?", [("a value could go in two groups", ["two|both|twice|more than one"]), ("counted twice / wrong totals", ["counted|total|confus"])], 1,
                    "If groups overlap, a value like 20 could go in two groups, so it might be counted twice and the table would be wrong.", "", obj="O1"),
        ],
        "adv": [
            explain("m7u06s1a01", "* Advanced. Plan how you would test: 'Students who play a musical instrument do better in maths tests.' Name the data and its types.", [("instrument yes/no categorical", ["instrument|categor"]), ("test mark discrete/continuous", ["mark|score|test"]), ("compare groups / enough students", ["compare|mean|average|group|enough"])], 2,
                    "Record for each student: plays an instrument? (categorical) and maths test mark (discrete). Use enough students from several classes. Compare the average mark of each group.", "", diff="VH", obj="O1"),
            mcq("m7u06s1a02", "* Advanced. Rainy days: late 3 of 5. Dry days: late 6 of 15. A conclusion?", [("Late more often on rainy days, but the sample is small", True, ""), ("Late more often on dry days", False, "Compare proportions."), ("No difference", False, "")], "", "", diff="H", obj="O1"),
            num("m7u06s1a03", "* Advanced. Times are grouped 0 ≤ t < 4, 4 ≤ t < 8, … What is the upper limit of the 5th group?", 20, "", "16 ≤ t < 20.", diff="H", obj="O1"),
        ],
        "more": [
            mcq("m7u06s1m01", "Favourite colour is …", [("categorical", True, ""), ("discrete", False, "")], "", "", obj="O1"),
            mcq("m7u06s1m02", "Arm span in cm is …", [("continuous", True, ""), ("discrete", False, "")], "", "", obj="O1"),
            num("m7u06s1m03", "卌 卌 卌 | = ?", 16, "", "16.", obj="O1"),
            mcq("m7u06s1m04", "Number of emails received today is …", [("discrete", True, ""), ("continuous", False, "")], "", "", obj="O1"),
            mcq("m7u06s1m05", "Where does 25 go: 20 ≤ x < 25 or 25 ≤ x < 30?", [("25 ≤ x < 30", True, ""), ("20 ≤ x < 25", False, "")], "", "", obj="O1"),
            mcq("m7u06s1m06", "Best way to find which fruit classmates like?", [("survey", True, ""), ("experiment", False, "")], "", "", obj="O1"),
        ],
    },
)

# =====================================================================================================
# 6.2 Taking a sample
# =====================================================================================================
NOTES[(6, "6.2")] = L(
    H("Testing the soup",
      "A cook makes a huge pot of soup. To check the salt, she doesn't drink the whole pot – she stirs it and tastes **one spoonful**.",
      "Why does she stir first? What could go wrong if she only tasted the top? Think about it before you read on."),
    R("Fractions of an amount",
      "To find 1/10 of 300: 300 ÷ 10 = 30.",
      qq=num("m7u06s2t01", "A school has 840 students. A survey asks 1 in every 10. How many are asked?", 84, "", "84.", errs=[(8.4, "840 ÷ 10 = 84.")])),
    I("Population and sample",
      "The **population** is everyone (or everything) your question is about. A **sample** is the smaller group you actually collect data from.",
      table=[["Question", "Population", "A possible sample"], ["How long do students at our school spend on homework?", "all 840 students", "84 students from every year group"], ["How long do this brand's batteries last?", "every battery the factory makes", "50 batteries tested"], ["Is the soup salty enough?", "the whole pot", "one spoonful"]],
      then=["We use samples because asking or testing everyone takes too long, costs too much, or – like batteries – testing destroys them."]),
    I("A good sample",
      "A sample is useful only if it **represents** the population: it should be like a mini-version of the whole group. The soup must be stirred first.",
      "A sample is **biased** if some members are more likely to be chosen, e.g. asking only Year 11 about homework, or only people at a gym about exercise.",
      "**Random** sampling gives everyone the same chance: e.g. number every student and use a random number generator.",
      "**Sample size** matters: bigger samples are usually more reliable, but cost more time. Results from 5 people can easily be misleading."),
    Y("Population or sample?",
      mcq("m7u06s2t02", "A town of 12 000 people: a survey asks 400 of them. The 400 people are …", [("the sample", True, ""), ("the population", False, "The population is all 12 000.")], "", "The sample.")),
    M("How do I choose a good sample?",
      "Identify the population.",
      "Choose a sample size that is big enough but practical.",
      "Choose members randomly, or make sure every group in the population is included fairly.",
      "Check for bias: is anyone more (or less) likely to be chosen?"),
    W("Spotting bias",
      "To find out how students travel to school, Amina asks the 30 students waiting at the bus stop. Is the sample biased?",
      [("Population: all students at the school", ""), ("All 30 sampled students use the bus", "walkers and car users can't be chosen"), ("Yes – the bus will look far more popular than it is", "")],
      "Biased", check="A better sample: 30 students picked at random from the register. ✓"),
    W("Choosing a sample size",
      "A school has 600 students. Which sample size is most sensible for a quick survey: 6, 60 or 600?",
      [("6: too few – results could be very unrepresentative", ""), ("600: that is the whole population – too slow", ""), ("60 (10%): a good balance", "")],
      "60"),
    W("A fair sample across groups",
      "A school has 300 students in Years 7–9 (100 each). You want a sample of 30. How many from each year?",
      [("30 is 1/10 of 300", ""), ("1/10 of 100 = 10 from each year", ""), ("choose the 10 randomly within each year", "")],
      "10 from each year", check="10 + 10 + 10 = 30. ✓"),
    W("Small vs large sample",
      "Coin flips: 10 flips gave 7 heads; 1000 flips gave 508 heads. Which suggests the coin is fair?",
      [("7/10 = 70% from a small sample – could be chance", ""), ("508/1000 = 50.8% – close to 50%", "large samples are more reliable")],
      "The 1000 flips suggest it is fair"),
    Y("Fair sample",
      num("m7u06s2t03", "A club has 40 juniors and 160 seniors. A sample of 20 members should keep the same mix. How many juniors?", 4, "Juniors are 40 out of 200 = 1/5.", "1/5 of 20 = 4.", errs=[(10, "Juniors are only 1/5 of the club.")])),
    ER("A biased survey",
       "Question: Do people in our town want a new sports centre? Plan below.",
       ["Population: everyone in the town", "Sample: 50 people at the swimming pool on Saturday", "This is a good random sample"],
       2,
       "People at a pool are more likely to want a sports centre, so the sample is biased. Choose people from different places and times, or randomly from a list of households.",
       [("Sample: 50 people chosen randomly from all households", "")],
       "Find the first wrong line.", id="m7u06s2t04"),
    X("A sample that is too small or one-sided",
      "Asking a few friends, or one type of person, gives results that may not represent the population."),
    T("Real-life sampling",
      "TV ratings, election polls and quality checks in factories all use samples – often of about 1000 – chosen carefully to represent millions."),
    K("What to remember",
      "Population = everyone the question is about; sample = those you collect data from.",
      "A good sample represents the population; a biased one favours some members.",
      "Random sampling gives everyone an equal chance.",
      "Larger samples are usually more reliable but take longer."),
    stops=[
        (0, mcq("m7u06s2k01", "Before you read on: why does the cook stir the soup before tasting?", [("So the spoonful is like the whole pot", True, "Then the sample represents the population."), ("To cool it down", False, ""), ("To make more soup", False, "")], "", "")),
        (4, mcq("m7u06s2k02", "Testing every light bulb a factory makes until it fails would be …", [("impossible – nothing would be left to sell", True, ""), ("the best plan", False, "")], "", "")),
        (9, mcq("m7u06s2k03", "Which sample is least biased for 'favourite sport of Year 8'?", [("20 Year 8 students picked randomly from the register", True, ""), ("the Year 8 football team", False, ""), ("Year 8 students in the gym", False, "")], "", "")),
        (14, num("m7u06s2k04", "Quick check: 250 boys and 250 girls; sample of 50 with the same mix. How many girls?", 25, "", "25.")),
    ],
    practice={
        "req": [
            mcq("m7u06s2r01", "Question: 'How tall are Year 7 students in our country?' The population is …", [("all Year 7 students in the country", True, ""), ("my class", False, "That could be a sample.")], "", "", obj="O2"),
            mcq("m7u06s2r02", "Why use a sample instead of the population?", [("It is quicker and cheaper", True, ""), ("It is always more accurate", False, "")], "", "", obj="O2"),
            mcq("m7u06s2r03", "Which sample is random?", [("Names drawn from a hat containing every name", True, ""), ("The first 10 people to arrive", False, ""), ("People you know", False, "")], "", "", obj="O2"),
            mcq("m7u06s2r04", "Which is most reliable?", [("a random sample of 200", True, ""), ("a random sample of 20", False, ""), ("a biased sample of 200", False, "")], "", "", obj="O2"),
            num("m7u06s2r05", "A sample of 10% from 450 people. How many?", 45, "", "45.", obj="O2"),
            mcq("m7u06s2r06", "Asking only teenagers about bedtimes for all ages is …", [("biased", True, ""), ("random", False, "")], "", "", obj="O2"),
            num("m7u06s2r07", "A sample of 1 in 5 from 1200 phones. How many phones?", 240, "", "240.", obj="O2"),
            mcq("m7u06s2r08", "Quality control tests 30 bottles from a batch of 3000. The 30 bottles are …", [("a sample", True, ""), ("the population", False, "")], "", "", obj="O2"),
        ],
        "prac": [
            num("m7u06s2p01", "School: 120 in Year 7, 80 in Year 8. Sample of 20, same mix. How many from Year 7?", 12, "120 out of 200 = 3/5.", "12.", obj="O2"),
            explain("m7u06s2p02", "A website asks visitors 'Do you use the internet every day?'. Explain why the result is biased.", [("everyone answering uses the internet", ["internet|online|website|already"]), ("people without internet can't answer", ["can.?t|not included|without|left out|don.?t"])], 2,
                    "Only internet users visit the website, so people who rarely use the internet can't answer. The result will be far too high.", "", obj="O2"),
            mcq("m7u06s2p03", "Which question needs a sample rather than the whole population?", [("How long do the matches in a factory burn?", True, "Testing destroys them."), ("How many students are in my class?", False, "")], "", "", obj="O2"),
            num("m7u06s2p04", "10 flips: 3 heads. 500 flips: 246 heads. What percentage of heads in the large sample?", 49.2, "", "49.2%.", obj="O2"),
            explain("m7u06s2p05", "Describe how to choose a random sample of 30 students from a school of 900.", [("number / list every student", ["number|list|register"]), ("random number generator / draw", ["random|hat|draw|generator"])], 2,
                    "Give every student a number from 1 to 900, then use a random number generator to pick 30 different numbers.", "", obj="O2"),
            mcq("m7u06s2p06", "To find the most popular pizza in a city, which is best?", [("200 people chosen randomly across the city", True, ""), ("20 people at one pizza shop", False, ""), ("everyone in the city", False, "Too slow.")], "", "", obj="O2"),
            num("m7u06s2p07", "A sample of 60 contains 24 people who cycle. Estimate how many of the 1500 town workers cycle.", 600, "24/60 = 40%.", "600.", obj="O2", skill="Problem solving"),
            mcq("m7u06s2p08", "A bigger sample is generally …", [("more reliable", True, ""), ("always biased", False, ""), ("never useful", False, "")], "", "", obj="O2"),
        ],
        "adv": [
            num("m7u06s2a01", "* Advanced. In a random sample of 80 fish from a lake, 12 are trout. Estimate the number of trout if the lake has 2000 fish.", 300, "12/80 = 15%.", "300.", diff="H", obj="O2"),
            explain("m7u06s2a02", "* Advanced. Give one advantage and one disadvantage of a very large sample.", [("advantage: more reliable", ["reliab|accura|represent"]), ("disadvantage: time / cost", ["time|cost|expens|slow|long"])], 2,
                    "Advantage: results are more reliable. Disadvantage: it takes more time and costs more.", "", diff="H", obj="O2"),
            num("m7u06s2a03", "* Advanced. A school: 150 Y7, 125 Y8, 125 Y9. Sample of 40, same mix. How many from Year 8?", 12.5, "125/400 × 40", "12.5 – so in practice 12 or 13.", diff="VH", obj="O2", tol=0.5),
        ],
        "more": [
            mcq("m7u06s2m01", "Everyone the question is about is the …", [("population", True, ""), ("sample", False, "")], "", "", obj="O2"),
            num("m7u06s2m02", "10% sample from 3000?", 300, "", "300.", obj="O2"),
            mcq("m7u06s2m03", "Asking only people leaving a library about reading habits is …", [("biased", True, ""), ("random", False, "")], "", "", obj="O2"),
            mcq("m7u06s2m04", "Drawing names from a hat gives a …", [("random sample", True, ""), ("biased sample", False, "")], "", "", obj="O2"),
            num("m7u06s2m05", "300 girls, 200 boys; sample 50 with same mix. Boys?", 20, "", "20.", obj="O2"),
            mcq("m7u06s2m06", "Which is more reliable: 10 or 1000 random people?", [("1000", True, ""), ("10", False, "")], "", "", obj="O2"),
        ],
    },
)

# =====================================================================================================
# Pictures for Practice (Dec 2026 review): the data-handling cycle for planning questions, the types-of-data tree,
# population and sample diagrams, frequency tables and bar models for proportional samples.
# =====================================================================================================
from maths_notes_v4.kit4 import add_figs, steps
CYCLE = {"kind": "flow", "w": 150, "nodes": [{"x": 130, "y": 70, "t": "1 Ask a question"}, {"x": 350, "y": 70, "t": "2 Collect data"}, {"x": 350, "y": 220, "t": "3 Present the data"}, {"x": 130, "y": 220, "t": "4 Interpret, conclude"}],
         "edges": [[0, 1], [1, 2], [2, 3], [3, 0]]}
TYPES = {"kind": "flow", "w": 140, "nodes": [{"x": 240, "y": 40, "t": "Data"}, {"x": 110, "y": 130, "t": "Categorical (words)"}, {"x": 335, "y": 130, "t": "Numerical (numbers)"},
                                             {"x": 252, "y": 230, "t": "Discrete (counted)"}, {"x": 406, "y": 230, "t": "Continuous (measured)"}], "edges": [[0, 1], [0, 2], [2, 3], [2, 4]]}
POP = lambda pop, sample: {"kind": "popsample", "pop": pop, "sample": sample, "n": 60, "k": 8}
TAB = lambda head, rows: {"head": head, "rows": rows}
BAR = lambda *rows: {"kind": "bars", "rows": [dict({"segs": [{"t": t, "w": w, **({"c": c} if c is not None else {})} for t, w, c in segs]}, **({"total": tot} if tot else {}), **({"label": lab} if lab else {})) for segs, tot, lab in rows]}
_figs = {k: CYCLE for k in ["m7u06s1r03", "m7u06s1r04", "m7u06s1r08", "m7u06s1p07", "m7u06s1a01", "m7u06s1m06"]}
_figs.update({k: TYPES for k in ["m7u06s1r01", "m7u06s1r07", "m7u06s1p05", "m7u06s1m01", "m7u06s1m02", "m7u06s1m04"]})
_figs.update({
    "m7u06s1r05": None, "m7u06s1r06": None, "m7u06s1p01": None, "m7u06s1a02": None, "m7u06s1a03": None,
    "m7u06s1p04": BAR(([("late", 1, 1)] * 4 + [("on time", 1, 0)] * 6, "10 rainy days", None)),
    "m7u06s1m05": {"kind": "numline", "min": 20, "max": 30, "bare": True, "ticks": [[20, "20"], [25, "25"], [30, "30"]], "marks": [25]},
    "m7u06s2r01": POP("Population", "Sample"),
    "m7u06s2r02": POP("Population", "Sample"),
    "m7u06s2r08": POP("Population: 3000 bottles", "30 bottles tested"),
    "m7u06s2m01": POP("?", "Sample"),
    "m7u06s2r05": {"kind": "waffle", "n": 10, "title": "10% of the population"},
    "m7u06s2m02": {"kind": "waffle", "n": 10, "title": "10% of the population"},
    "m7u06s2r07": BAR(([("sampled", 1, 1)] + [("", 1, 0)] * 4, "every 5 phones", None)),
    "m7u06s2p01": BAR(([("Year 7: 120", 120, 0), ("Year 8: 80", 80, 1)], "200 students", None), ([("?", 120, 0), ("?", 80, 1)], "sample of 20", None)),
    "m7u06s2a03": BAR(([("Y7: 150", 150, 0), ("Y8: 125", 125, 1), ("Y9: 125", 125, 2)], "400 students", None), ([("?", 150, 0), ("?", 125, 1), ("?", 125, 2)], "sample of 40", None)),
    "m7u06s2m05": BAR(([("girls 300", 300, 0), ("boys 200", 200, 1)], "500", None), ([("?", 300, 0), ("?", 200, 1)], "sample of 50", None)),
    "m7u06s2p07": BAR(([("cycle 24", 24, 1), ("do not cycle", 36, 0)], "sample of 60", None)),
    "m7u06s2a01": BAR(([("trout 12", 12, 1), ("other fish", 68, 0)], "sample of 80", None)),
})
_tabs = {"m7u06s1r05": TAB(["Value", "Frequency"], [["A", "4"], ["B", "9"], ["C", "6"], ["D", "1"]]),
         "m7u06s1r06": TAB(["Mass m (kg)", "Frequency"], [["20 ≤ m < 30", ""], ["30 ≤ m < 40", ""], ["40 ≤ m < 50", ""]]),
         "m7u06s1p01": TAB(["Throw", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"], [["Score", "3", "6", "1", "3", "2", "3", "5", "6", "3", "4"]]),
         "m7u06s1a02": TAB(["Weather", "Days", "Bus late"], [["Rainy", "5", "3"], ["Dry", "15", "6"]]),
         "m7u06s1a03": TAB(["Group", "Time t (min)"], [["1st", "0 ≤ t < 4"], ["2nd", "4 ≤ t < 8"], ["3rd", "8 ≤ t < 12"], ["4th", "…"], ["5th", "?"]]),
         "m7u06s2p04": TAB(["Flips", "Heads"], [["10", "3"], ["500", "246"]])}
for _les in NOTES.values():
    for _lst in (_les.get("practice") or {}).values():
        for _q in _lst:
            if _q["id"] in _tabs: _q["data"] = _tabs[_q["id"]]
add_figs(NOTES, {k: v for k, v in _figs.items() if v is not None})


def test_pic(q):
    import re
    p = q["prompt"]
    m = re.search(r"measured six seedlings \(in mm\): ([\d, ]+)\.", p)
    if m: v = [int(x) for x in m[1].split(",")]; return {"kind": "barchart", "labels": list("ABCDEF"), "values": v, "ylabel": "Height (mm)", "ymax": (max(v) // 5 + 1) * 5, "step": 5}
    m = re.search(r"one student out of every (\d+) on the register\. There are (\d+)", p) or re.search(r"Every (\d+)th name on a list of (\d+) names", p)
    if m: return BAR(([("chosen", 1, 1)] + [("", 1, 0)] * (int(m[1]) - 1), f"every {m[1]}", None))
    m = re.search(r"(\d+) people chose football and (\d+) chose tennis", p)
    if m: return {"kind": "barchart", "labels": ["Football", "Tennis"], "values": [int(m[1]), int(m[2])], "ylabel": "People", "ymax": (max(int(m[1]), int(m[2])) // 5 + 1) * 5, "step": 5}
    m = re.search(r"month of (\d+) days it rained on (\d+) days", p)
    if m: return BAR(([("rain", int(m[2]), 1), ("?", int(m[1]) - int(m[2]), 0)], f"{m[1]} days", None))
    m = re.search(r"others are (\d+), (\d+), (\d+)\. The total was (\d+)", p)
    if m: return BAR(([(m[1], int(m[1]), 0), (m[2], int(m[2]), 1), (m[3], int(m[3]), 2), ("?", int(m[4]) - sum(map(int, m.groups()[:3])), 3)], m[4], None))
    m = re.search(r"(\d+) students answered a survey\. (\d+)% said yes", p)
    if m: return {"kind": "waffle", "n": int(m[2]), "title": f"{m[2]}% said yes"}
    if re.search(r"\b(discrete|continuous|categorical|qualitative|quantitative)\b|type of data", p, re.I): return TYPES
    if re.search(r"population|sample", p, re.I): return POP("Population", "Sample")
    if re.search(r"investigation|plan|predict|hypothes|question", p, re.I): return CYCLE
    return None
