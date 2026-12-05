# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 1 Photosynthesis and Transport in Plants – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 1.1 Photosynthesis
AT["1.1"] = {"s9u01v1k1": 53.4, "s9u01v1k2": 78.6, "s9u01v1k3": 111.7, "s9u01v1k4": 143.6, "s9u01v1k5": 171.0, "s9u01v1k6": 186.9, "s9u01v1k7": 225.7}
QS["1.1"] = {
    "s9u01v1k1": cloze("s9u01v1k1q", "O1", "Complete the word equation for photosynthesis.", "carbon dioxide + {0} → {1} + {2} (in the presence of light and chlorophyll)",
                       [["water"], ["glucose"], ["oxygen"]], "Which gas do plants give off?", "carbon dioxide + water → glucose + oxygen.",
                       mis=[(["oxygen"], "Oxygen is a product, on the right. The other reactant is water.")]),
    "s9u01v1k2": mc("s9u01v1k2q", "M", "O1", "PREDICT: one piece of pondweed has a lamp 10 cm away; another has a lamp 50 cm away. Which will give off more bubbles of gas?",
                    ("the pondweed with the lamp 10 cm away", "Yes – about 40 bubbles a minute, against about 6."), [("the pondweed with the lamp 50 cm away", "It gets less light, so it photosynthesises more slowly."),
                                                                                                             ("both the same", "The light is different, so the rate is different."), ("neither – pondweed does not make gas", "The bubbles are oxygen from photosynthesis.")],
                    hint="Which pondweed gets more light?", reason="More light → faster photosynthesis → more oxygen bubbles.", skill="Prediction"),
    "s9u01v1k3": ex("s9u01v1k3q", "H", "O1", "Explain why the pondweed near the lamp gave off more bubbles.",
                    [("the bubbles are oxygen from photosynthesis", ["oxygen"]), ("closer lamp → more light energy → faster photosynthesis", ["light|faster|rate|more energy"])],
                    "The bubbles are oxygen made by photosynthesis. The closer lamp gives the pondweed more light energy, so it photosynthesises faster and makes more oxygen.",
                    hint="What are the bubbles, and what speeds up their production?", need=2),
    "s9u01v1k4": fill("s9u01v1k4q", "O1", "Bubbles per minute: 40 at 10 cm, 26 at 20 cm, 15 at 30 cm. What is the independent variable? (The water temperature is kept the same, because it also affects the rate.)",
                      ["the distance of the lamp", "/distance/i"], "What did the student change on purpose?",
                      "The distance of the lamp is the independent variable; the number of bubbles is the dependent variable; temperature is a control variable.",
                      mis=[(["bubbles", "number of bubbles", "the number of bubbles"], "That is what was measured: the dependent variable. What was changed?"), (["temperature"], "Temperature was kept the same: a control variable.")], skill="Data"),
    "s9u01v1k5": mt("s9u01v1k5q", "M", "O2", "Match each adaptation to how it helps photosynthesis.",
                    [("large leaf surface area", "captures more sunlight"), ("thin leaves", "gases diffuse in and out quickly"), ("stomata", "let gases in and out"), ("chlorophyll", "absorbs light"),
                     ("root hairs", "absorb water from the soil")],
                    hint="Each feature helps with light, gases or water.", reason="Plants are well adapted to collect light, carbon dioxide and water."),
    "s9u01v1k6": fill("s9u01v1k6q", "O2", "The plant uses glucose for energy. In what form is extra glucose stored in leaves, roots, stems and fruits?", ["starch"],
                      "Iodine tests for it.", "Extra glucose is stored as starch.", mis=[(["fat", "oil"], "Plants store extra glucose as starch.")]),
    "s9u01v1k7": mt("s9u01v1k7q", "M", "O2", "Testing a leaf for starch: match each step to why it is done.",
                    [("keep the plant in the dark for 48 hours", "it uses up its stored starch"), ("boil the leaf in water", "it stops all the reactions"), ("heat it in ethanol in hot water", "it removes the green chlorophyll"),
                     ("add iodine solution", "it turns blue-black where starch is present")],
                    hint="Ethanol is flammable, so heat it in hot water, not a flame.", reason="Only the uncovered half turns blue-black, showing photosynthesis needs light.", skill="Application"),
}

# ---------------------------------------------------------------- 1.2 Absorption and transport of water and mineral salts
AT["1.2"] = {"s9u01v2k1": 11.6, "s9u01v2k2": 24.3, "s9u01v2k3": 37.0, "s9u01v2k4": 47.5, "s9u01v2k5": 79.5, "s9u01v2k6": 108.5, "s9u01v2k7": 119.9}
QS["1.2"] = {
    "s9u01v2k1": fill("s9u01v2k1q", "O3", "Give one use of water in a plant.", ["photosynthesis", "/photosynth|mineral|salt|temperature|transpir|germinat|firm|turgid|cool|transport|carr/i"],
                      "Think about food-making, carrying, cooling and seeds.", "Water carries mineral salts, is a raw material for photosynthesis, cools the plant and helps seeds germinate."),
    "s9u01v2k2": cloze("s9u01v2k2q", "O3", "Complete the sentences.", "When water fills the vacuole and pushes against the cell wall, the cell is {0}. Without enough water the cell becomes {1}, and the plant {2}.",
                       [["turgid", "firm"], ["flaccid", "floppy", "soft"], ["wilts", "droops", "wilt"]], "Turgid = firm.", "Full vacuoles → turgid cells → upright plant; too little water → flaccid → wilting."),
    "s9u01v2k3": mt("s9u01v2k3q", "M", "O3", "Match each to its role or effect.",
                    [("nitrates", "used to make proteins and chlorophyll"), ("magnesium", "used to make chlorophyll"), ("a lack of nitrates", "pale or yellow leaves")],
                    hint="Chlorophyll needs both.", reason="Farmers add fertilisers to give crops mineral salts."),
    "s9u01v2k4": mc("s9u01v2k4q", "M", "O4", "PREDICT: celery stands in red-coloured water for a day. Where will the red colour end up?",
                    ("in the leaves, as red veins, after travelling up thin tubes in the stalk", "Yes – the red travels up the xylem to the leaves."), [("only in the bottom of the stalk", "Water is pulled all the way up to the leaves."),
                                                                                                                                  ("spread evenly through the whole stalk", "When cut across, the red shows only as a ring of small dots: the xylem."), ("nowhere – celery does not take in water", "Plants take in water all the time.")],
                    hint="How does water reach the leaves?", reason="Xylem vessels carry water from the roots to the leaves.", skill="Prediction"),
    "s9u01v2k5": ex("s9u01v2k5q", "H", "O4", "Explain the celery result.",
                    [("the red water travelled up in the xylem vessels", ["xylem|tube|vessel"]), ("transpiration – water evaporating from the leaves – pulls more water up", ["transpir|evaporat|pull"])],
                    "The red water travelled up the stalk in the xylem vessels. Water evaporating from the leaves (transpiration) pulled more water up behind it, so the leaves got red veins.",
                    hint="Why did the red only show as a ring of dots?", need=2),
    "s9u01v2k6": fill("s9u01v2k6q", "O4", "Xylem vessels form long hollow tubes. Are they made of living or dead cells?", ["dead", "dead cells"],
                      "They have lost their contents and end walls.", "Xylem vessels are dead cells with no contents or end walls, forming hollow tubes.", mis=[(["living", "live"], "Xylem cells have lost their contents – they are dead.")]),
    "s9u01v2k7": mt("s9u01v2k7q", "M", "O4", "Match each part to its job in moving water.",
                    [("root hairs", "give a huge surface area for absorbing water"), ("xylem", "hollow tubes carrying water and mineral salts up the plant"), ("stomata", "where water evaporates out of the leaves")],
                    hint="Follow the water from soil to air.", reason="Root hairs → xylem → leaves → stomata: transpiration pulls water up like a straw."),
}
