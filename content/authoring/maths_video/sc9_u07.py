# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 7 Salts – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 7.1 What are salts?
AT["7.1"] = {"s9u07v1k1": 42.5, "s9u07v1k2": 57.7, "s9u07v1k3": 64.9, "s9u07v1k4": 81.1, "s9u07v1k5": 86.6, "s9u07v1k6": 95.4, "s9u07v1k7": 142.4}
QS["7.1"] = {
    "s9u07v1k1": mt("s9u07v1k1q", "M", "O1", "Match each salt to its use.",
                    [("ammonium nitrate", "fertilisers"), ("calcium sulfate", "plaster casts for broken bones"), ("sodium hydrogen carbonate", "baking soda"), ("sodium chloride", "flavouring food and melting ice on roads")],
                    hint="Table salt is just one salt.", reason="Salts have many uses."),
    "s9u07v1k2": ex("s9u07v1k2q", "H", "O1", "What is a salt? Use the idea of hydrogen ions in your answer.",
                    [("an ionic compound", ["ionic|ion"]), ("the hydrogen ions of an acid are replaced by metal or ammonium ions", ["hydrogen|replace|metal|ammonium"])],
                    "A salt is an ionic compound formed when the hydrogen ions of an acid are replaced by metal ions or ammonium ions.",
                    hint="Every acid contains hydrogen ions.", need=2),
    "s9u07v1k3": cloze("s9u07v1k3q", "O2", "Complete the general word equation.", "acid + base → salt + {0}",
                       [["water"]], "Neutralisation makes two products.", "acid + base → salt + water."),
    "s9u07v1k4": mc("s9u07v1k4q", "M", "O2", "Which of these is a base that does NOT dissolve in water, but still reacts with acids?",
                    ("copper oxide", "Yes – it is an insoluble base."), [("sodium hydroxide", "Sodium hydroxide dissolves, so it is an alkali."), ("hydrochloric acid", "That is an acid, not a base."),
                                                                       ("sodium chloride", "That is a salt.")],
                    hint="Bases that dissolve are called alkalis.", reason="Bases are metal oxides and hydroxides; soluble ones are alkalis.", skill="Knowledge"),
    "s9u07v1k5": fill("s9u07v1k5q", "O2", "Hydrochloric acid reacts with potassium hydroxide. Name the salt made.", ["potassium chloride"],
                      "The metal comes from the base; the rest from the acid.", "Hydrochloric acid + potassium hydroxide → potassium chloride + water.",
                      mis=[(["potassium hydroxide"], "That is the base. The salt is potassium chloride.")], skill="Application"),
    "s9u07v1k6": mt("s9u07v1k6q", "M", "O2", "Match each acid to the salts it makes.",
                    [("hydrochloric acid", "chlorides"), ("sulfuric acid", "sulfates"), ("nitric acid", "nitrates")],
                    hint="Look at the acid's name.", reason="The metal comes from the base; the rest of the name from the acid."),
    "s9u07v1k7": fill("s9u07v1k7q", "O2", "Hydrochloric acid is neutralised with sodium hydroxide, and the water is evaporated. Name the white crystals left.", ["sodium chloride", "table salt", "salt"],
                      "Sodium from the alkali, chloride from the acid.", "The crystals are sodium chloride: table salt.", skill="Application"),
}

# ---------------------------------------------------------------- 7.2 How are salts prepared?
AT["7.2"] = {"s9u07v2k1": 12.4, "s9u07v2k2": 46.4, "s9u07v2k3": 62.0, "s9u07v2k4": 75.9, "s9u07v2k5": 102.8, "s9u07v2k6": 136.9, "s9u07v2k7": 146.6}
QS["7.2"] = {
    "s9u07v2k1": mc("s9u07v2k1q", "M", "O3", "PREDICT: magnesium is added to acid in one tube, and marble chips (calcium carbonate) in another. Both fizz. Is the same gas made in both?",
                    ("No – the gases are different.", "Yes – hydrogen from the metal, carbon dioxide from the carbonate."), [("Yes – both make hydrogen.", "The carbonate makes carbon dioxide."),
                                                                                                                   ("Yes – both make carbon dioxide.", "The metal makes hydrogen."), ("Neither makes a gas.", "Fizzing means a gas is made.")],
                    hint="Test them: lit splint and limewater.", reason="Squeaky pop → hydrogen; milky limewater → carbon dioxide.", skill="Prediction"),
    "s9u07v2k2": mt("s9u07v2k2q", "M", "O3", "Match each reaction to its products.",
                    [("acid + metal", "a salt + hydrogen (squeaky pop)"), ("acid + metal carbonate", "a salt + water + carbon dioxide (milky limewater)")],
                    hint="Which one has a carbonate to give carbon dioxide?", reason="Both reactions make a salt."),
    "s9u07v2k3": fill("s9u07v2k3q", "O3", "Sulfuric acid reacts with copper carbonate. Name the salt made.", ["copper sulfate"],
                      "Sulfuric acid makes sulfates.", "Sulfuric acid + copper carbonate → copper sulfate + water + carbon dioxide.", skill="Application"),
    "s9u07v2k4": ex("s9u07v2k4q", "H", "O3", "To make a salt from an acid and a metal, we use magnesium, iron or zinc. Why not copper, or sodium?",
                    [("copper (silver, gold) does not react with dilute acid", ["copper|silver|gold|not react|doesn.t react|unreactive"]), ("sodium (potassium) reacts too violently", ["sodium|potassium|violent|dangerous"])],
                    "Copper, silver and gold do not react with dilute acids, while sodium and potassium react far too violently to be safe.",
                    hint="One is too unreactive; the other too reactive.", need=2),
    "s9u07v2k5": mt("s9u07v2k5q", "M", "O4", "Making copper sulfate crystals: match each step to why it is done.",
                    [("add copper carbonate until some is left over", "makes sure all the acid is used up"), ("filter the mixture", "removes the unreacted copper carbonate"),
                     ("heat the filtrate gently", "removes water to make a saturated solution"), ("leave it to cool", "blue crystals form")],
                    hint="Excess → filter → evaporate → crystallise.", reason="This method makes a pure, dry sample of a soluble salt.", skill="Application"),
    "s9u07v2k6": fill("s9u07v2k6q", "O3", "Which gas is given off when an acid reacts with a metal carbonate?", ["carbon dioxide", "CO2"],
                      "It turns limewater milky.", "Carbon dioxide.", mis=[(["hydrogen"], "Hydrogen comes from acid + metal. A carbonate gives carbon dioxide.")]),
    "s9u07v2k7": fill("s9u07v2k7q", "O3", "Name the salt made from sulfuric acid and magnesium.", ["magnesium sulfate"],
                      "Metal name + acid's salt name.", "Magnesium sulfate (plus hydrogen).", mis=[(["magnesium chloride"], "Chlorides come from hydrochloric acid. Sulfuric acid makes sulfates.")], skill="Application"),
}
