# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 3 Cells – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 3.1 Cells: the building blocks of life
AT["3.1"] = {"s7u03v1k1": 84.8, "s7u03v1k2": 131.0, "s7u03v1k3": 162.5, "s7u03v1k4": 213.6, "s7u03v1k5": 240.5, "s7u03v1k6": 329.5, "s7u03v1k7": 423.7}
QS["3.1"] = {
    "s7u03v1k1": fill("s7u03v1k1q", "O1", "A cheek cell is about 0.06 mm across. A grain of salt is about 0.3 mm. How many cheek cells, side by side, would be as wide as the grain of salt?", [value(5, "cells", "cheek cells")],
                      "Divide the width of the salt grain by the width of one cell.", "0.3 ÷ 0.06 = 5 cells.", mis=[([value(0.018)], "Divide, do not multiply: 0.3 ÷ 0.06."), ([value(0.2)], "Divide the bigger width by the smaller one: 0.3 ÷ 0.06.")], skill="Application"),
    "s7u03v1k2": cloze("s7u03v1k2q", "O2", "Complete the sentences.",
                       "Plants and animals are made of many cells: they are {0} organisms. Bacteria and yeast are only one cell: they are {1} organisms. Organisms so small that we need a microscope to see them are called {2}.",
                       [["multicellular"], ["unicellular", "single-celled"], ["microorganisms", "microbes", "micro-organisms"]],
                       "'Multi' means many; 'uni' means one.", "Many cells → multicellular; one cell → unicellular; all unicellular organisms are microorganisms.",
                       mis=[(["unicellular"], "Plants and animals have many cells, so they are multicellular.")]),
    "s7u03v1k3": mt("s7u03v1k3q", "M", "O2", "Match each unicellular organism to what it does.",
                    [("yeast", "makes bread dough rise"), ("bacteria", "turn milk into yoghurt"), ("Amoeba", "moves, feeds and grows in a drop of pond water")],
                    hint="Which one is used in baking?", reason="Each of these is a whole organism made of just one cell.", skill="Application"),
    "s7u03v1k4": mt("s7u03v1k4q", "M", "O3", "Match each scientist to what they added to our ideas about cells.",
                    [("Ibn al-Haytham", "explained how lenses work"), ("Robert Hooke", "saw tiny boxes in cork and called them cells"),
                     ("Antonie van Leeuwenhoek", "made lenses good enough to see unicellular organisms"), ("Rudolf Virchow", "all cells come from cells that already exist")],
                    hint="Lenses came first; Virchow came last.", reason="Each discovery built on earlier work, so cell theory grew step by step."),
    "s7u03v1k5": ms("s7u03v1k5q", "M", "O3", "Select ALL the statements that are part of cell theory.",
                    ["All living things are made up of one or more cells.", "Cells are the basic units of life.", "All cells come from pre-existing cells."],
                    [("All cells have a cell wall.", "Animal cells have no cell wall – and this is not part of cell theory."), ("Cells can appear from non-living things.", "Virchow showed the opposite: cells come only from cells.")],
                    reason="Cell theory has three statements; Virchow added the third.", skill="Knowledge"),
    "s7u03v1k6": mc("s7u03v1k6q", "M", "O4", "A student looks down a microscope but sees only a dark, blurry circle. Which part should she change first?",
                    ("Open the diaphragm to let in more light.", "Yes – the view is dark, so first let more light through the specimen."),
                    [("Turn the fine adjustment wheel.", "Focus comes next – first fix the darkness."), ("Change to the highest-power lens.", "Always start with the lowest power, and first let in more light."),
                     ("Take the slide off the stage.", "The slide is needed; the problem is too little light.")],
                    hint="Which part controls how much light reaches the specimen?", reason="The diaphragm controls the light; then the coarse knob focuses the image.", skill="Reasoning"),
    "s7u03v1k7": fill("s7u03v1k7q", "O4", "Van Leeuwenhoek's lens magnified ×200. How long would a 0.1 mm object appear, in mm?", [value(20, "mm", "millimetres")],
                      "Image size = real size × magnification.", "0.1 mm × 200 = 20 mm.", mis=[([value(0.0005)], "Multiply by the magnification, do not divide."), ([value(2)], "Check: 0.1 × 200 = 20.")], skill="Application"),
}

# ---------------------------------------------------------------- 3.2 Inside plant and animal cells
AT["3.2"] = {"s7u03v2k1": 53.6, "s7u03v2k2": 90.8, "s7u03v2k3": 136.7, "s7u03v2k4": 166.0, "s7u03v2k5": 174.4, "s7u03v2k6": 236.6, "s7u03v2k7": 276.0}
QS["3.2"] = {
    "s7u03v2k1": mt("s7u03v2k1q", "M", "O5", "Match each part of a plant cell to its job.",
                    [("nucleus", "controls the cell's activities"), ("cell membrane", "controls what goes in and out"), ("mitochondria", "release energy by aerobic respiration"),
                     ("cell wall", "supports the cell and gives it shape"), ("chloroplasts", "capture light energy for photosynthesis"), ("sap vacuole", "takes in water to keep the cell firm")],
                    hint="Which part is the control centre? Which part is made of cellulose?", reason="Each part of the cell has its own job."),
    "s7u03v2k2": cloze("s7u03v2k2q", "O5", "Why is a fresh lettuce leaf crisp? Complete the explanation.",
                       "In a fresh leaf, each sap {0} is full of water and pushes outwards against the strong cell {1}, so the cell is firm. When the leaf loses {2}, the cells are no longer pushed firm and the leaf goes floppy.",
                       [["vacuole"], ["wall"], ["water"]], "Which part stores water? Which part does it push against?", "Full vacuoles push against the cell wall; when water is lost, the leaf wilts.",
                       mis=[(["membrane"], "The membrane is thin; the vacuole pushes against the strong cell wall.")], skill="Application"),
    "s7u03v2k3": mc("s7u03v2k3q", "M", "O5", "PREDICT: cheek cells are almost colourless. What will happen when a drop of blue stain is added?",
                    ("The cells will turn blue, and the nucleus will be darkest.", "Yes – the stain colours the cell parts, especially the nucleus."),
                    [("Nothing – cheek cells cannot be stained.", "Animal cells take up stains well."), ("The cells will burst.", "A drop of stain colours the cells; it does not burst them."),
                     ("Only the background will turn blue.", "The stain colours the cells, so they stand out from the background.")],
                    hint="A stain is used to make cells easier to see.", reason="Methylene blue colours the parts of the cell, especially the nucleus.", skill="Prediction"),
    "s7u03v2k4": cloze("s7u03v2k4q", "O5", "Complete the explanation.",
                       "The stain colours the parts of the cell, especially the {0}, so the cells stand out from the clear background. For onion cells, scientists often use {1} solution instead.",
                       [["nucleus"], ["iodine"]], "Which part turned dark blue?", "Stains make colourless cells visible; methylene blue for cheek cells, iodine for onion cells."),
    "s7u03v2k5": mc("s7u03v2k5q", "M", "O6", "PREDICT: you look at the thin layer from inside an onion bulb. Will you see green chloroplasts?",
                    ("No – the bulb grows underground, so its cells do not photosynthesise.", "Yes – no light, so no need for chloroplasts."),
                    [("Yes – every plant cell has chloroplasts.", "Every plant cell has a cell wall, but not every plant cell has chloroplasts."),
                     ("Yes – onions are green inside.", "The bulb layers are white or purple, not green."), ("No – onion cells have no cell wall.", "Onion cells do have a cell wall; they lack chloroplasts.")],
                    hint="Where does the onion bulb grow? Is there light there?", reason="Chloroplasts are only needed where there is light for photosynthesis.", skill="Prediction"),
    "s7u03v2k6": cloze("s7u03v2k6q", "O6", "Complete the sentence about the three parts found only in plant cells.",
                       "A plant cell is held in shape by its cell {0}, it makes food in its {1}, and it stores cell sap in its large {2}.",
                       [["wall"], ["chloroplasts", "chloroplast"], ["vacuole", "sap vacuole"]], "Animal cells have none of these three parts.",
                       "Only plant cells have a cell wall, chloroplasts and a large sap vacuole."),
    "s7u03v2k7": mt("s7u03v2k7q", "M", "O7", "A model plant cell is made from everyday objects. Match each object to the part it represents.",
                    [("the box", "cell wall"), ("food wrap", "cell membrane"), ("a bag of water", "sap vacuole"), ("a grape", "nucleus"), ("green peas", "chloroplasts")],
                    hint="Which object is stiff? Which is thin and wraps round?", reason="A model shows the parts and where they are, but it has limits: food wrap cannot control what goes in and out."),
}

# ---------------------------------------------------------------- 3.3 Cells with special jobs
O = "O8"
AT["3.3"] = {"s7u03v3k1": 21.8, "s7u03v3k2": 35.3, "s7u03v3k3": 46.8, "s7u03v3k4": 117.3, "s7u03v3k5": 121.9, "s7u03v3k6": 140.1, "s7u03v3k7": 158.3}
QS["3.3"] = {
    "s7u03v3k1": cloze("s7u03v3k1q", O, "Complete the sentence about the root hair cell.",
                       "Its long extension increases the {0} of the cell, so it can absorb {1} and mineral salts quickly.",
                       [["surface area", "area", "surface"], ["water"]], "What does a long, thin shape give a cell more of?", "A long extension gives a large surface area for absorbing water and mineral salts."),
    "s7u03v3k2": mt("s7u03v3k2q", "M", O, "Match each specialised cell to where it is found.",
                    [("root hair cell", "in the root, touching the soil"), ("palisade cell", "near the upper surface of a leaf"), ("ciliated cell", "lining the air passages"), ("red blood cell", "in the blood")],
                    hint="Each cell is found where its job is done.", reason="Where a cell is found matches its job: absorbing water, catching light, cleaning airways, carrying oxygen."),
    "s7u03v3k3": cloze("s7u03v3k3q", O, "PREDICT: water moves from the soil into the sap vacuole of a root hair cell. Complete the order.",
                       "First the cell {0}, then the cell {1}, then the {2}, and finally the sap vacuole.",
                       [["wall"], ["membrane"], ["cytoplasm"]], "Start from the outside of the cell.", "Cell wall → cell membrane → cytoplasm → sap vacuole.",
                       mis=[(["membrane"], "In a plant cell, the strong cell wall is outside the membrane.")], skill="Prediction"),
    "s7u03v3k4": mt("s7u03v3k4q", "M", O, "Match each specialised cell to the feature that helps it do its job.",
                    [("ciliated cell", "cilia that beat to move mucus"), ("red blood cell", "no nucleus and a dimpled disc shape"), ("nerve cell", "a long fibre that carries impulses"), ("palisade cell", "many chloroplasts")],
                    hint="Structure fits function.", reason="Cilia sweep mucus; red blood cells carry oxygen; neurones carry impulses; palisade cells photosynthesise."),
    "s7u03v3k5": fill("s7u03v3k5q", O, "What is it called when different cells share out different jobs? (three words)", ["division of labour", "division of labor"],
                      "The cells 'divide' the work between them.", "When cells share out jobs, it is called division of labour."),
    "s7u03v3k6": mc("s7u03v3k6q", "M", O, "PREDICT: chemicals in cigarette smoke stop the cilia from beating. What will happen to the mucus?",
                    ("It will build up in the airways.", "Yes – nothing sweeps it away, so mucus, dust and bacteria stay in the airways."),
                    [("It will be swept away faster.", "The cilia have stopped, so nothing sweeps it."), ("It will disappear.", "The mucus is still made; it just is not moved."),
                     ("It will move into the blood.", "Mucus stays in the airways.")],
                    hint="What normally moves the mucus?", reason="Still cilia cannot sweep mucus, so it builds up.", skill="Prediction"),
    "s7u03v3k7": ex("s7u03v3k7q", "H", O, "Explain why people who smoke often cough and get more chest infections. Use the words cilia and mucus.",
                    [("cilia stop beating", ["cilia"]), ("mucus (with dust and bacteria) builds up / is not swept away", ["mucus"]), ("bacteria stay → infections; coughing to clear it", ["bacteria|infect|cough"])],
                    "Smoke stops the cilia beating, so mucus with trapped dust and bacteria is not swept away. It builds up, so smokers cough to clear it, and the bacteria cause more chest infections.",
                    hint="What do cilia normally do with mucus?", need=2),
}

# ---------------------------------------------------------------- 3.4 From cells to organisms
O = "O9"
AT["3.4"] = {"s7u03v4k1": 26.8, "s7u03v4k2": 36.7, "s7u03v4k3": 76.4, "s7u03v4k4": 124.3, "s7u03v4k5": 154.5, "s7u03v4k6": 195.8, "s7u03v4k7": 235.1}
QS["3.4"] = {
    "s7u03v4k1": mt("s7u03v4k1q", "M", O, "Match each plant tissue to its job.",
                    [("epidermal tissue", "protects the plant"), ("xylem", "carries water"), ("phloem", "carries food")],
                    hint="Xylem: water. Phloem: food.", reason="A tissue is a group of similar cells working together."),
    "s7u03v4k2": mc("s7u03v4k2q", "M", O, "PREDICT: why is the palisade layer found just below the top surface of the leaf?",
                    ("So its cells get the most light for photosynthesis.", "Yes – light comes from above, and the top layer is clear."),
                    [("So it can take in water from the soil.", "Water comes up from the roots; the palisade layer's job is to catch light."),
                     ("So it can let gases out of the leaf.", "Gases go in and out through pores in the lower epidermis."), ("To protect the leaf from insects.", "Protection is the job of the epidermis.")],
                    hint="Palisade cells are packed with chloroplasts.", reason="Near the top = most light = most photosynthesis.", skill="Prediction"),
    "s7u03v4k3": cloze("s7u03v4k3q", O, "Complete the sentences about the tissues in a leaf.",
                       "The cells of the upper {0} are thin and clear, so light passes through. The {1} layer has air spaces, so gases can move around the leaf. The lower epidermis has tiny {2} that let gases in and out.",
                       [["epidermis"], ["spongy"], ["pores", "holes", "stomata"]], "Top to bottom: upper epidermis, palisade, spongy, lower epidermis.",
                       "Each layer is a tissue; together they make the leaf, an organ."),
    "s7u03v4k4": mt("s7u03v4k4q", "M", O, "Match each plant organ to its function.",
                    [("flower", "helps the plant reproduce"), ("stem", "supports the plant and moves water"), ("leaf", "makes food"), ("root", "absorbs water and anchors the plant")],
                    hint="Which organ is underground?", reason="An organ is made of different tissues working together."),
    "s7u03v4k5": mc("s7u03v4k5q", "H", O, "A person's kidneys stop working. Which organ system is affected first?",
                    ("the excretory system", "Yes – the kidneys remove waste from the body."),
                    [("the digestive system", "The digestive system breaks down food; the kidneys are part of the excretory system."),
                     ("the skeletal system", "Bones are the skeletal system."), ("the respiratory system", "The lungs are the respiratory system.")],
                    hint="The kidneys get rid of waste.", reason="The kidneys belong to the excretory system.", skill="Application"),
    "s7u03v4k6": cloze("s7u03v4k6q", O, "Complete the levels of organisation, from smallest to largest.", "cell → {0} → {1} → organ system → {2}",
                       [["tissue"], ["organ"], ["organism"]], "A muscle cell, muscle tissue, the heart…", "Cell, tissue, organ, organ system, organism.",
                       mis=[(["organ"], "Similar cells first form a tissue; tissues form an organ.")]),
    "s7u03v4k7": fill("s7u03v4k7q", O, "An eyepiece is ×10 and the objective lens is ×40. What is the total magnification?", [value(400, "×", "x", "times")],
                      "Total magnification = eyepiece × objective.", "10 × 40 = ×400.", mis=[([value(50)], "Multiply, do not add: 10 × 40."), ([value(4)], "Multiply, do not divide.")], skill="Application"),
}
