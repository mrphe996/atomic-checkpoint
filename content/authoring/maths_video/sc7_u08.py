# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 8 Acids and Alkalis – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 8.1 What are acids?
O = "O1"
AT["8.1"] = {"s7u08v1k1": 48.3, "s7u08v1k2": 75.3, "s7u08v1k3": 103.1, "s7u08v1k4": 141.7, "s7u08v1k5": 171.5, "s7u08v1k6": 183.4, "s7u08v1k7": 207.1}
QS["8.1"] = {
    "s7u08v1k1": mt("s7u08v1k1q", "M", O, "Match each acid to where it is found or used.",
                    [("citric acid", "lemons"), ("ethanoic acid", "vinegar"), ("carbonic acid", "fizzy drinks"), ("sulfuric acid", "car batteries"), ("nitric acid", "making fertilisers")],
                    hint="Citrus fruits contain citric acid.", reason="Acids are all around us, in food, drinks and industry."),
    "s7u08v1k2": fill("s7u08v1k2q", O, "Which acid does your stomach make to kill bacteria and digest food?", ["hydrochloric acid", "hydrochloric", "HCl"],
                      "Its name starts with 'hydro'.", "The stomach makes hydrochloric acid.", mis=[(["lactic acid"], "Lactic acid builds up in muscles. The stomach makes hydrochloric acid.")]),
    "s7u08v1k3": mc("s7u08v1k3q", "M", O, "What is the safe way to dilute an acid?",
                    ("Add the acid slowly to water.", "Yes – this stops it spitting."),
                    [("Pour water quickly into the acid.", "Never pour water into acid – it can spit."), ("Pour the acid straight from the bottle into water, quickly.", "Add it slowly, with a dropper."),
                     ("Taste it to check it is weak enough.", "Never taste a substance in the lab!")],
                    hint="Which goes into which?", reason="Always add acid slowly to water, wearing goggles and gloves.", skill="Application"),
    "s7u08v1k4": cloze("s7u08v1k4q", O, "Complete the sentences about the properties of acids.",
                       "In an acid, blue litmus paper turns {0}. Acids conduct {1}, which is why sulfuric acid is used in car {2}.",
                       [["red"], ["electricity"], ["batteries", "battery"]], "Litmus: acids turn it red.", "Acids turn blue litmus red, conduct electricity and are corrosive."),
    "s7u08v1k5": mt("s7u08v1k5q", "M", O, "Match each reaction to what it produces.",
                    [("acid + carbonate", "a salt, water and carbon dioxide"), ("acid + magnesium", "hydrogen gas"), ("acid + alkali", "a salt and water only")],
                    hint="Which one makes a gas that turns limewater milky?", reason="Carbonates give carbon dioxide; reactive metals give hydrogen; alkalis neutralise acids."),
    "s7u08v1k6": mc("s7u08v1k6q", "M", O, "PREDICT: marble chips (calcium carbonate) are dropped into dilute acid and the gas is bubbled through clear limewater. What will happen to the limewater?",
                    ("It will turn milky.", "Yes – the gas is carbon dioxide."),
                    [("It will stay clear.", "The gas made does change limewater."), ("It will turn red.", "Limewater is not a red indicator."), ("It will make a squeaky pop.", "That is the test for hydrogen.")],
                    hint="Acid + carbonate gives which gas?", reason="Carbon dioxide turns limewater milky.", skill="Prediction"),
    "s7u08v1k7": cloze("s7u08v1k7q", O, "Complete the word equation and the test.", "acid + carbonate → salt + {0} + {1}. The gas turns limewater {2}.",
                       [["water"], ["carbon dioxide", "CO2"], ["milky", "cloudy", "white"]], "Three products: a salt, a liquid and a gas.", "acid + carbonate → salt + water + carbon dioxide; CO2 turns limewater milky."),
}

# ---------------------------------------------------------------- 8.2 What are alkalis?
O = "O2"
AT["8.2"] = {"s7u08v2k1": 8.2, "s7u08v2k2": 18.4, "s7u08v2k3": 27.5, "s7u08v2k4": 33.0, "s7u08v2k5": 46.9, "s7u08v2k6": 62.7, "s7u08v2k7": 76.7}
QS["8.2"] = {
    "s7u08v2k1": mc("s7u08v2k1q", "M", O, "Which of these contains an alkali?",
                    ("toothpaste", "Yes – toothpaste is mildly alkaline."),
                    [("lemon juice", "Lemon juice contains citric acid."), ("vinegar", "Vinegar contains ethanoic acid."), ("a fizzy drink", "Fizzy drinks contain carbonic acid.")],
                    hint="Alkalis are the chemical opposites of acids.", reason="Toothpaste, soap and antacids contain alkalis."),
    "s7u08v2k2": mt("s7u08v2k2q", "M", O, "Match each product to the alkali it contains.",
                    [("floor cleaner", "ammonia solution"), ("oven cleaner", "sodium hydroxide"), ("antacid tablet", "a weak alkali or a carbonate")],
                    hint="Caustic soda is another name for sodium hydroxide.", reason="Strong alkalis clean tough dirt; weak alkalis are safe to swallow in antacids."),
    "s7u08v2k3": cloze("s7u08v2k3q", O, "Complete the sentence about the properties of alkalis.", "Alkalis taste {0} and feel {1}. Strong alkalis are {2}, so handle them with care.",
                       [["bitter"], ["soapy", "slippery"], ["corrosive"]], "Acids taste sour; alkalis taste …", "Alkalis: bitter, soapy, conduct electricity; strong ones are corrosive.",
                       mis=[(["sour"], "Acids taste sour. Alkalis taste bitter.")]),
    "s7u08v2k4": cloze("s7u08v2k4q", O, "Complete the sentences.", "Alkalis turn red litmus {0}. They react with acids to make a {1} and {2}.",
                       [["blue"], ["salt"], ["water"]], "Alkalis are the opposite of acids.", "Red litmus → blue in an alkali; acid + alkali → salt + water."),
    "s7u08v2k5": fill("s7u08v2k5q", O, "Bacteria in your mouth make acid. Which everyday alkaline product neutralises it and helps protect your teeth?", ["toothpaste"],
                      "You use it twice a day.", "Mildly alkaline toothpaste neutralises the acid made by bacteria.", skill="Application"),
    "s7u08v2k6": ex("s7u08v2k6q", "M", O, "Oven cleaner contains sodium hydroxide. Explain why you should wear gloves when you use it.",
                    [("it is a strong alkali / corrosive", ["corrosive|strong"]), ("it can burn or damage skin", ["skin|burn|hurt|damage"])],
                    "Sodium hydroxide is a strong alkali, so it is corrosive and could burn or damage your skin.",
                    hint="What does 'corrosive' mean?", need=2),
    "s7u08v2k7": mt("s7u08v2k7q", "M", O, "Match each alkaline product to how it helps us.",
                    [("toothpaste", "neutralises acid in your mouth"), ("soap", "lifts grease off your skin"), ("oven cleaner", "breaks down burnt-on grease"), ("antacid tablet", "eases indigestion")],
                    hint="All four would turn red litmus blue.", reason="Each product uses an alkali to neutralise acid or break down grease.", skill="Application"),
}

# ---------------------------------------------------------------- 8.3 Indicators and pH
O = "O3"
AT["8.3"] = {"s7u08v3k1": 36.4, "s7u08v3k2": 52.2, "s7u08v3k3": 79.2, "s7u08v3k4": 99.3, "s7u08v3k5": 117.8, "s7u08v3k6": 155.9, "s7u08v3k7": 165.5}
QS["8.3"] = {
    "s7u08v3k1": mt("s7u08v3k1q", "M", O, "Match each kind of solution to the colour of red cabbage indicator in it.",
                    [("acidic", "red"), ("neutral", "purple"), ("alkaline", "green or yellow")],
                    hint="The juice itself is purple.", reason="Red cabbage: red in acids, purple when neutral, green or yellow in alkalis."),
    "s7u08v3k2": mc("s7u08v3k2q", "M", O, "PREDICT: what colour will red cabbage juice turn in lemon juice?",
                    ("red", "Yes – lemon juice is an acid."), [("purple", "Purple means neutral; lemon juice is acidic."), ("green", "Green means alkaline."), ("blue", "Red cabbage does not turn blue in acids.")],
                    hint="Is lemon juice an acid or an alkali?", reason="Acids turn red cabbage indicator red.", skill="Prediction"),
    "s7u08v3k3": mt("s7u08v3k3q", "M", O, "Match each liquid to what it is.",
                    [("lemon juice (turned red)", "acidic"), ("pure water (stayed purple)", "neutral"), ("baking soda solution (turned green)", "alkaline")],
                    hint="Use the colours.", reason="The indicator colour tells us acidic, neutral or alkaline.", skill="Data"),
    "s7u08v3k4": cloze("s7u08v3k4q", O, "Complete the sentences about the pH scale.", "pH 7 is {0}. Below 7 is {1}, and above 7 is {2}.",
                       [["neutral"], ["acidic", "acid"], ["alkaline", "alkali"]], "The scale runs from 0 to 14.", "7 = neutral; below 7 = acidic; above 7 = alkaline."),
    "s7u08v3k5": fill("s7u08v3k5q", O, "Two acids have pH 3 and pH 6. Which pH is the stronger acid?", [value(3, "", "pH")],
                      "The lower the number, the stronger the acid.", "pH 3 is lower, so it is the stronger acid.", mis=[([value(6)], "For acids, the LOWER the pH, the stronger the acid.")], skill="Application"),
    "s7u08v3k6": mc("s7u08v3k6q", "M", O, "Use the chart. Which is the strongest alkali, and which is the strongest acid?",
                    ("Ammonia; lemon juice", "Yes – ammonia has the highest pH and lemon juice the lowest."),
                    [("Soap; vinegar", "Ammonia has a higher pH than soap, and lemon juice is lower than vinegar."), ("Pure water; milk", "Pure water is neutral."),
                     ("Lemon juice; ammonia", "That is the wrong way round.")],
                    hint="Strongest alkali = highest pH; strongest acid = lowest pH.", reason="Highest pH → ammonia; lowest pH → lemon juice.", skill="Data"),
    "s7u08v3k7": fill("s7u08v3k7q", O, "A gardener's hydrangeas grow blue flowers. Is her soil acidic or alkaline?", ["acidic", "acid", "acidic soil"],
                      "Blue in one, pink or red in the other.", "Hydrangeas are blue in acidic soil and pink or red in neutral to alkaline soil.",
                      mis=[(["alkaline", "alkali"], "Hydrangeas turn pink or red in alkaline soil – blue means acidic.")], skill="Application"),
}

# ---------------------------------------------------------------- 8.4 Neutralisation
O = "O4"
AT["8.4"] = {"s7u08v4k1": 17.1, "s7u08v4k2": 38.8, "s7u08v4k3": 47.9, "s7u08v4k4": 77.2, "s7u08v4k5": 100.2, "s7u08v4k6": 148.6, "s7u08v4k7": 167.1}
QS["8.4"] = {
    "s7u08v4k1": mc("s7u08v4k1q", "M", O, "An acid with Universal Indicator is red, about pH 1. As alkali is added a little at a time, what happens to the pH?",
                    ("It rises towards 7.", "Yes – the acidity drops, so the pH rises."),
                    [("It falls towards 0.", "Adding alkali makes it less acidic, so the pH goes up."), ("It stays at 1.", "Adding alkali changes the pH."), ("It jumps straight to 14.", "It rises gradually as alkali is added.")],
                    hint="Alkali cancels out acid.", reason="Adding alkali raises the pH; at exactly the right amount it reaches 7.", skill="Reasoning"),
    "s7u08v4k2": cloze("s7u08v4k2q", O, "Complete the word equations.", "acid + alkali → a {0} + {1}. Hydrochloric acid + sodium hydroxide → sodium {2} + water.",
                       [["salt"], ["water"], ["chloride"]], "Table salt is sodium chloride.", "Neutralisation: acid + alkali → salt + water."),
    "s7u08v4k3": fill("s7u08v4k3q", O, "Chemists add alkali drop by drop from a burette to reach exactly pH 7. What is this method called?", ["titration", "a titration"],
                      "It starts with 'titr…'.", "Adding alkali drop by drop from a burette is called titration."),
    "s7u08v4k4": nm("s7u08v4k4q", "M", O, "Use the graph. How much alkali was needed to neutralise the 20 cm³ of acid exactly?", 20, "cm³", units=["cm³", "cm3", "ml", "mL"], tol=0.5,
                    errs=[(7, "7 is the pH at the neutral point. Read the volume of alkali on the other axis.")],
                    hint="Find where the line jumps through pH 7, then read the volume.", reason="The pH jumps through 7 at about 20 cm³ of alkali.", skill="Data"),
    "s7u08v4k5": mt("s7u08v4k5q", "M", O, "Match each problem to how neutralisation solves it.",
                    [("indigestion from too much stomach acid", "antacid tablets"), ("sulfur dioxide from power stations", "scrubbing with calcium hydroxide"), ("lakes and soils made acidic by acid rain", "adding lime")],
                    hint="Each solution adds an alkali or a carbonate.", reason="Neutralisation is used in medicine, industry and farming.", skill="Application"),
    "s7u08v4k6": fill("s7u08v4k6q", O, "A solution has a pH of 9. Is it acidic, neutral or alkaline?", ["alkaline", "alkali"],
                      "Is 9 above or below 7?", "Above 7 → alkaline.", mis=[(["acidic", "acid"], "Below 7 is acidic; 9 is above 7.")]),
    "s7u08v4k7": mt("s7u08v4k7q", "M", O, "Match each test to what it shows.",
                    [("a lighted splint gives a squeaky pop", "hydrogen"), ("limewater turns milky", "carbon dioxide"), ("blue litmus turns red", "an acid")],
                    hint="Two are tests for gases.", reason="Squeaky pop → hydrogen; milky limewater → carbon dioxide; red litmus → acid."),
}
