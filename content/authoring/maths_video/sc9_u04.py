# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 4 The Structure of the Atom and the Periodic Table – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

STRUCT = lambda *n: "/^\\s*" + "\\s*[,.]?\\s*".join(str(x) for x in n) + "\\s*$/"   # "2, 8, 2" with or without commas

# ---------------------------------------------------------------- 4.1 The Periodic Table
AT["4.1"] = {"s9u04v1k1": 48.3, "s9u04v1k2": 64.4, "s9u04v1k3": 113.6, "s9u04v1k4": 143.0, "s9u04v1k5": 155.9, "s9u04v1k6": 178.7, "s9u04v1k7": 189.0}
QS["4.1"] = {
    "s9u04v1k1": ex("s9u04v1k1q", "H", "O1", "In Rutherford's experiment, most alpha particles passed through the gold foil, but some bounced back. What did each observation show?",
                    [("most passed through → the atom is mostly empty space", ["empty|space|through"]), ("some bounced back → a tiny, dense (positive) nucleus", ["nucleus|dense|bounce"])],
                    "Most passed straight through, so the atom is mostly empty space. Some bounced back, so there must be a tiny, dense, positive nucleus.",
                    hint="Two observations, two conclusions.", need=2),
    "s9u04v1k2": fill("s9u04v1k2q", "O1", "A neutral atom has 13 protons. How many electrons does it have?", [value(13, "electrons")],
                      "A neutral atom has equal numbers of protons and electrons.", "13 – the charges balance, so the atom is neutral.", skill="Application"),
    "s9u04v1k3": mt("s9u04v1k3q", "M", "O1", "Match each element to the property that makes it useful.",
                    [("helium", "much less dense than air and does not react: balloons"), ("lithium", "gives up its outer electron easily: rechargeable batteries"),
                     ("silicon", "conducts electricity only a little: computer chips"), ("hydrogen", "burns to make only water: a clean fuel")],
                    hint="Structure → properties → uses.", reason="The structure of the atom decides the properties, and the properties decide the use.", skill="Application"),
    "s9u04v1k4": fill("s9u04v1k4q", "O1", "Aluminium has atomic number 13 and mass number 27. How many neutrons does it have?", [value(14, "neutrons")],
                      "Neutrons = mass number − atomic number.", "27 − 13 = 14 neutrons.", mis=[([value(40)], "Subtract, do not add: 27 − 13."), ([value(13)], "That is the number of protons.")], skill="Application"),
    "s9u04v1k5": mc("s9u04v1k5q", "M", "O1", "Why do scientists need electron microscopes, not light microscopes, to see atoms?",
                    ("Atoms are far too small to see with a light microscope.", "Yes – a beam of electrons can show much smaller detail."),
                    [("Atoms only show up in the dark.", "The problem is size, not darkness."), ("Light destroys atoms.", "Light does not destroy atoms."), ("Atoms are always moving too fast.", "The problem is that they are too tiny.")],
                    hint="How tiny is an atom?", reason="A transmission electron microscope can even show individual atoms.", skill="Reasoning"),
    "s9u04v1k6": cloze("s9u04v1k6q", "O2", "Nitrogen has 7 electrons. Complete its electronic structure.", "{0}, {1}",
                       [["2"], ["5"]], "The first shell holds up to 2.", "Nitrogen: 2 in the first shell, 5 in the second → 2, 5.", skill="Application"),
    "s9u04v1k7": mt("s9u04v1k7q", "M", "O2", "Match each element to its electronic structure.",
                    [("carbon (6 electrons)", "2, 4"), ("oxygen (8 electrons)", "2, 6"), ("magnesium (12 electrons)", "2, 8, 2"), ("phosphorus (15 electrons)", "2, 8, 5")],
                    hint="Fill the shells: 2, then 8, then 8.", reason="The last number is the number of outer electrons.", skill="Application"),
}

# ---------------------------------------------------------------- 4.2 More about the Periodic Table
AT["4.2"] = {"s9u04v2k1": 13.5, "s9u04v2k2": 27.6, "s9u04v2k3": 39.5, "s9u04v2k4": 74.3, "s9u04v2k5": 84.0, "s9u04v2k6": 102.7, "s9u04v2k7": 132.5}
QS["4.2"] = {
    "s9u04v2k1": cloze("s9u04v2k1q", "O3", "Complete the sentences.", "Rows in the Periodic Table are called {0} and columns are called {1}. Elements in the same column have the same number of {2} electrons.",
                       [["periods", "period"], ["groups", "group"], ["outer", "outer shell"]], "Group 1 is the first column.", "Same group → same number of outer electrons → similar chemical properties.",
                       mis=[(["groups"], "Rows are periods; columns are groups.")]),
    "s9u04v2k2": fill("s9u04v2k2q", "O4", "Potassium has 19 electrons. Write its electronic structure (for example 2, 8, 1).", ["2, 8, 8, 1", STRUCT(2, 8, 8, 1)],
                      "First shell 2, then 8, then 8, then the rest.", "2, 8, 8, 1 – one outer electron, like every Group 1 metal.", mis=[(["2, 8, 9", "2,8,9"], "The third shell is stable with 8; the 19th electron goes into a fourth shell.")], skill="Application"),
    "s9u04v2k3": mc("s9u04v2k3q", "M", "O4", "PREDICT: lithium, sodium and potassium are dropped into water. Which will react most violently?",
                    ("potassium", "Yes – the hydrogen even catches fire with a lilac flame."), [("lithium", "Lithium only fizzes gently."), ("sodium", "Sodium whizzes around, but potassium is even more violent."),
                                                                                             ("all the same", "Reactivity changes down the group.")],
                    hint="Which is lowest in Group 1?", reason="Reactivity increases down Group 1.", skill="Prediction"),
    "s9u04v2k4": ex("s9u04v2k4q", "H", "O4", "Explain why potassium reacts more violently than lithium.",
                    [("potassium atoms are bigger; the outer electron is further from the nucleus", ["bigger|larger|further|farther|distance|shell"]), ("so it is held less strongly and lost more easily", ["less strongly|weaker|lost more easily|easier|held less"])],
                    "Both have one outer electron, which they lose when they react. Potassium atoms are bigger, so the outer electron is further from the nucleus and held less strongly. It is lost more easily, so potassium reacts more violently.",
                    hint="Where is the outer electron in a bigger atom?", need=2),
    "s9u04v2k5": cloze("s9u04v2k5q", "O4", "Complete the word equation.", "sodium + water → sodium {0} + {1}",
                       [["hydroxide"], ["hydrogen"]], "A metal hydroxide and a gas.", "sodium + water → sodium hydroxide + hydrogen; the hydroxide is alkaline."),
    "s9u04v2k6": mt("s9u04v2k6q", "M", "O4", "Match each alkali metal to how it reacts with water.",
                    [("lithium", "floats and fizzes gently"), ("sodium", "whizzes around and melts into a ball"), ("potassium", "the hydrogen catches fire with a lilac flame")],
                    hint="More violent down the group.", reason="Reactivity increases down Group 1."),
    "s9u04v2k7": mt("s9u04v2k7q", "M", "O4", "Match each alkali metal to its melting point.",
                    [("lithium", "181 °C"), ("sodium", "98 °C"), ("potassium", "64 °C"), ("caesium", "28.5 °C")],
                    hint="Melting points decrease down the group.", reason="Melting point falls down Group 1, so francium would be predicted to melt below 28.5 °C.", skill="Data"),
}
