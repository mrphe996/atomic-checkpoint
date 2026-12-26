# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 7 Salts – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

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
    "s9u07v1k5": fill("s9u07v1k5q", "O2", "Hydrochloric acid reacts with potassium hydroxide. Name the salt made.", ["potassium chloride", "KCl"],
                      "The metal comes from the base; the rest from the acid.", "Hydrochloric acid + potassium hydroxide → potassium chloride + water.",
                      mis=[(["potassium hydroxide"], "That is the base. The salt keeps its metal, but the rest comes from hydrochloric acid.")], skill="Application"),
    "s9u07v1k6": mt("s9u07v1k6q", "M", "O2", "Match each acid to the salts it makes.",
                    [("hydrochloric acid", "chlorides"), ("sulfuric acid", "sulfates"), ("nitric acid", "nitrates")],
                    hint="Look at the acid's name.", reason="The metal comes from the base; the rest of the name from the acid."),
    "s9u07v1k7": fill("s9u07v1k7q", "O2", "Hydrochloric acid is neutralised with sodium hydroxide, and the water is evaporated. Name the white crystals left.", ["sodium chloride", "table salt", "salt", "NaCl", "common salt", "sodium chloride (salt)", "salt (sodium chloride)"],
                      "The metal comes from the alkali, the rest from the acid.", "The crystals are sodium chloride: table salt.", skill="Application"),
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
    "s9u07v2k3": fill("s9u07v2k3q", "O3", "Sulfuric acid reacts with copper carbonate. Name the salt made.", ["copper sulfate", "CuSO4", "copper(II) sulfate"],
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
                      "It turns limewater milky.", "Acid + metal carbonate → salt + water + carbon dioxide.", mis=[(["hydrogen"], "Hydrogen comes from acid + metal. The gas from a carbonate turns limewater milky.")]),
    "s9u07v2k7": fill("s9u07v2k7q", "O3", "Name the salt made from sulfuric acid and magnesium.", ["magnesium sulfate", "MgSO4"],
                      "Metal name + acid's salt name.", "Magnesium sulfate (plus hydrogen).", mis=[(["magnesium chloride"], "Chlorides come from hydrochloric acid. Sulfuric acid makes sulfates.")], skill="Application"),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_71 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 7: Salts.',
          'Salt flavours our food, keeps our bodies working, preserves food and even melts ice on winter roads.',
          "It's made by mining, pumping water into underground salt beds, or evaporating seawater.",
          'But table salt is just one of many salts!',
          'Table salt, sodium chloride, is just one salt. Ammonium nitrate is used in fertilisers,',
          'calcium sulfate in plaster casts for broken bones, and sodium hydrogen carbonate is baking soda.',
          'A salt is an ionic compound. Sodium chloride is made of positive sodium ions and negative chloride ions.',
          'Every acid contains hydrogen ions,',
          'and a salt forms when those hydrogen ions are replaced by metal ions or ammonium ions.',
          'A common way to make a salt is to react an acid with a base: acid plus base gives salt plus water.',
          'Common acids are hydrochloric, sulfuric and nitric acid. Bases are metal oxides and metal hydroxides.',
          'Bases that dissolve in water are called alkalis, like sodium hydroxide; others, like copper oxide,',
          'are insoluble but still react with acids.',
          'Hydrochloric acid plus potassium hydroxide gives potassium chloride and water.',
          'The metal comes from the base, the rest from the acid: hydrochloric acid makes chlorides,',
          'sulfuric makes sulfates, nitric makes nitrates.',
          'Hydrochloric acid is neutralised exactly with sodium hydroxide solution: the indicator shows green, pH 7.',
          'The solution is then heated gently in an evaporating dish. Predict: what will be left in the dish?',
          'Pause and decide.',
          'Watch. As the solution is heated, the water evaporates.',
          'Small white crystals are left in the dish. They are sodium chloride: table salt.',
          'Explain what you saw.',
          'The acid and the alkali reacted to make a salt and water: hydrochloric acid plus sodium hydroxide gives sodium chloride plus water.',
          'The water evaporated, leaving the salt as crystals.',
          'The sodium came from the alkali, and the chloride came from the hydrochloric acid.',
          'Pause and explain it in your own words.',
]

L1 = lambda a, b=None: " ".join(OLD_71[a:(b or a) + 1])
OLD["7.1"] = ("s9u07_7.1_body.mp3", "s9u07_7.1_body.srt")
VIDEOS["7.1"] = [
    SC("hook", "Salts everywhere",
       S(L1(4, 5), NOTE("Salt flavours, preserves, and <b>melts ice</b> on roads.", 200, 180, 880, on="flavours")),
       S(L1(6, 7), NOTE("Mined, pumped or <b>evaporated</b> from seawater", 200, 330, 880, color=BLUE, on="mining"))),
    SC("idea", "What is a salt?",
       S(L1(8, 9), NOTE("Ammonium nitrate: <b>fertiliser</b> · calcium sulfate: <b>plaster</b> · baking soda", 140, 150, 1000, color=GREEN, id="a1")),
       ASK("s9u07v1k1", "", "Match each salt to its use."),
       S(L1(10, 12), NOTE("A salt: H⁺ ions of an acid <b>replaced</b> by metal or ammonium ions", 140, 290, 1000, color=BLUE, on="hydrogen", id="a2")),
       ASK("s9u07v1k2", "", "What is a salt? Use the idea of hydrogen ions in your answer."),
       S(L1(13), OUT("a1", at=0.1), OUT("a2", at=0.1), NOTE("acid + base → salt + water", 140, 150, 1000, color=RED, at=0.6, id="a3")),
       ASK("s9u07v1k3", "", "Complete the general word equation."),
       S(L1(14, 16), NOTE("Soluble bases: <b>alkalis</b> · copper oxide: insoluble, still reacts", 140, 290, 1000, color=ORANGE, on="alkalis", id="a4")),
       ASK("s9u07v1k4", "", "Which of these is a base that does NOT dissolve in water, but still reacts with acids?"),
       S(L1(17), OUT("a3", at=0.1), OUT("a4", at=0.1), NOTE("HCl + KOH → <b>potassium chloride</b> + water", 140, 150, 1000, color=GREEN, at=0.6, id="a5")),
       ASK("s9u07v1k5", "", "Hydrochloric acid reacts with potassium hydroxide. Name the salt made."),
       S(L1(18, 19), NOTE("hydrochloric → chlorides · sulfuric → sulfates · nitric → nitrates", 140, 290, 1000, color=BLUE, on="chlorides", id="a6")),
       ASK("s9u07v1k6", "", "Match each acid to the salts it makes.")),
    SC("example", "Predict, watch, explain: evaporating",
       S(L1(20, 22), ART("ed", evaporate_dish(), 40, 140, 600), HIDE("ed", "xtal"), HIDE("ed", "steam"), NOTE("What will be <b>left</b>?", R, 170, 540, color=YEL, on="Predict", id="e0")),
       S(L1(23, 24), SHOW("ed", "steam", on="evaporates"), PA("ed", "steam", FLOAT, 2.0, rep="end", on="evaporates", fill="forwards"), PA("ed", "liquid", GONE, 3.0, on="evaporates", fill="forwards"), SHOW("ed", "xtal", on="crystals")),
       S(L1(25, 27), OUT("e0", at=0.1), NOTE("Water evaporates; <b>salt crystals</b> are left.", R, 170, 540, color=GREEN, at=0.6)),
       S(L1(28, 29), NOTE("Sodium from the alkali · chloride from the acid", R, 330, 540, color=BLUE, on="sodium")),
       ASK("s9u07v1k7", "", "Hydrochloric acid is neutralised with sodium hydroxide, and the water evaporated. What white crystals are left?")),
]

OLD_72 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Magnesium ribbon is added to dilute hydrochloric acid in one tube, and marble chips, calcium carbonate,',
          'to the acid in another. Both fizz. Predict: is the same gas made in both tubes? Pause and decide.',
          'Watch. A lit splint held at the mouth of the magnesium tube goes out with a squeaky pop.',
          'The gas from the marble chips is bubbled through limewater, which turns milky.',
          'Explain what you saw. The gases are different.',
          'Acid plus metal gives a salt plus hydrogen, which burns with a squeaky pop.',
          'Acid plus a metal carbonate gives a salt, water and carbon dioxide, which turns limewater milky.',
          'Both tubes make a salt: magnesium chloride and calcium chloride. Pause and explain it in your own words.',
          'Salts can also be made from metal carbonates.',
          'Drop a seashell, made of calcium carbonate, into vinegar and it fizzes.',
          'Acid plus metal carbonate gives salt, carbon dioxide and water.',
          'Sulfuric acid and copper carbonate make copper sulfate.',
          'Acid plus metal gives salt plus hydrogen: hydrochloric acid and zinc make zinc chloride. We use magnesium,',
          "iron or zinc, because copper, silver and gold don't react, and sodium and potassium are too violent.",
          'To prepare copper sulfate, warm dilute sulfuric acid gently, then add copper carbonate a little at a time,',
          'stirring, until some is left over and no longer reacts. Adding excess makes sure all the acid is used up.',
          'Filter the mixture to remove the unreacted copper carbonate. Collect the blue filtrate,',
          'then heat it gently in an evaporating dish to remove most of the water, making a saturated solution.',
          'Leave the saturated solution to cool, and blue copper sulfate crystals form.',
          'Filter them and dry them on filter paper.',
          'The same method makes zinc chloride from zinc and hydrochloric acid.',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: Complete: acid plus base gives... Pause the video now.',
          'Answer: Salt and water.',
          'Question 2: Which gas is given off when an acid reacts with a metal carbonate? Pause the video now.',
          'Answer: Carbon dioxide.',
          'Question 3: Name the salt made from sulfuric acid and magnesium. Pause the video now.',
          'Answer: Magnesium sulfate.',
          'Question 4: Why is excess metal carbonate added when making a salt? Pause the video now.',
          'Answer: To make sure all the acid reacts.',
]

L2 = lambda a, b=None: " ".join(OLD_72[a:(b or a) + 1])
OLD["7.2"] = ("s9u07_7.2.mp3", "s9u07_7.2.srt")
VIDEOS["7.2"] = [
    SC("example", "Predict, watch, explain: two gases",
       S(L2(1, 2), ART("gt", gas_tests(), 40, 130, 640), *[HIDE("gt", p) for p in ("pop", "milky", "l1", "l2")], FLOW("gt", "b1", n=6, color="#fff", lap=1.0, rep="end", r=6, fade=True, on="fizz"),
         FLOW("gt", "b2", n=6, color="#fff", lap=1.0, rep="end", r=6, fade=True, on="fizz")),
       ASK("s9u07v2k1", "", "PREDICT: magnesium is added to acid in one tube, and marble chips (calcium carbonate) in another. Is the same gas made?"),
       S(L2(3), SHOW("gt", "pop", on="squeaky"), SHOW("gt", "l1", on="squeaky")),
       S(L2(4), SHOW("gt", "milky", on="milky", dur=1.4), SHOW("gt", "l2", on="milky")),
       S(L2(5, 8), NOTE("Two <b>different</b> gases; both make a salt.", 140, 520, 1000, color=GREEN, on="different")),
       ASK("s9u07v2k2", "", "Match each reaction to its products.")),
    SC("idea", "More ways to make salts",
       S(L2(9, 11), NOTE("acid + metal carbonate → salt + CO₂ + water", 140, 150, 1000, color=GREY, id="m1")),
       S(L2(12), NOTE("Sulfuric acid + copper carbonate → <b>copper sulfate</b>", 140, 270, 1000, color=BLUE, on="Sulfuric", id="m2")),
       ASK("s9u07v2k3", "", "Sulfuric acid reacts with copper carbonate. Name the salt made."),
       S(L2(13, 14), NOTE("acid + metal → salt + hydrogen: Mg, Fe, Zn (not Cu, nor <b>K, Na</b>)", 140, 390, 1000, color=ORANGE, on="metal", id="m3")),
       ASK("s9u07v2k4", "", "To make a salt from an acid and a metal, we use magnesium, iron or zinc. Why not copper or sodium?"),
       S(L2(15, 16), *[OUT(f"m{i}", at=0.1) for i in (1, 2, 3)], ART("ss", salt_steps(), 40, 140, 640, at=0.5), *[HIDE("ss", f"s{i}") for i in (2, 3, 4)], NOTE("Excess: <b>all the acid</b> is used up", 140, 480, 1000, color=GREEN, on="Adding", id="m4")),
       S(L2(17, 18), SHOW("ss", "s2", on="Filter"), SHOW("ss", "s3", on="heat")),
       S(L2(19, 21), SHOW("ss", "s4", on="crystals")),
       ASK("s9u07v2k5", "", "Making copper sulfate crystals: match each step to why it is done.")),
    SC("summary", "Your turn to shine",
       S(L2(22), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L2(23), OUT("q0", at=0.1), NOTE('1. Complete: acid + base gives…', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L2(24), NOTE('Salt and water.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L2(25), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Which gas forms when an acid reacts with a metal carbonate?', 200, 160, 880, color=YEL, id="q2", at=0.6)),
       ASK('s9u07v2k6', "", 'Which gas is given off when an acid reacts with a metal carbonate?'),
       S(L2(26), NOTE('Carbon dioxide.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L2(27), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Name the salt made from sulfuric acid and magnesium.', 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK('s9u07v2k7', "", 'Name the salt made from sulfuric acid and magnesium.'),
       S(L2(28), NOTE('Magnesium sulfate.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L2(29), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why is excess metal carbonate added?', 200, 160, 880, color=YEL, id="q4", at=0.6), wait=3),
       S(L2(30), NOTE('To make sure all the acid reacts.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
