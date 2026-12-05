# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 5 Mixtures and Solubility – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 5.1 Pure substances and mixtures
AT["5.1"] = {"s8u05v1k1": 59.7, "s8u05v1k2": 95.5, "s8u05v1k3": 106.9, "s8u05v1k4": 143.2, "s8u05v1k5": 153.9, "s8u05v1k6": 171.7, "s8u05v1k7": 179.0}
QS["5.1"] = {
    "s8u05v1k1": mt("s8u05v1k1q", "M", "O1", "Match each kind of matter to its description.",
                    [("element", "cannot be broken down by chemical reactions, like gold"), ("compound", "elements joined chemically in a fixed ratio, like water"),
                     ("mixture", "substances not chemically joined, separated by physical methods")],
                    hint="Pure substances are elements or compounds.", reason="Elements and compounds are pure; mixtures are not."),
    "s8u05v1k2": ms("s8u05v1k2q", "M", "O1", "Select ALL the homogeneous mixtures.", ["salt water", "air", "steel"],
                    [("soil", "You can see the different parts of soil: heterogeneous."), ("oil and water", "Oil and water stay in separate layers: heterogeneous.")],
                    reason="Homogeneous: evenly spread, one state, parts cannot be seen.", skill="Application"),
    "s8u05v1k3": cloze("s8u05v1k3q", "O1", "Complete the sentence about salt water.", "The salt, which dissolves, is the {0}. The water, which does the dissolving, is the {1}.",
                       [["solute"], ["solvent"]], "Solute = what dissolves.", "Solute dissolves in the solvent to make a solution.",
                       mis=[(["solvent"], "The salt is the substance that dissolves: the solute.")]),
    "s8u05v1k4": fill("s8u05v1k4q", "O2", "A 50 g coin contains 40 g of copper. What is its percentage purity of copper?", [value(80, "%", "percent", "per cent")],
                      "mass of pure substance ÷ total mass × 100", "40 ÷ 50 × 100 = 80%.", mis=[([value(125)], "Divide the copper by the TOTAL mass: 40 ÷ 50."), ([value(0.8)], "Now multiply by 100.")], skill="Application"),
    "s8u05v1k5": ex("s8u05v1k5q", "M", "O2", "Give two reasons why purity matters.",
                    [("medicines need exactly the right amount of active ingredient", ["medicine|drug|dose|active"]), ("dental implants use very pure metals to avoid allergic reactions", ["implant|allerg|metal|teeth|dental|safe"])],
                    "Medicines need exactly the right amount of active ingredient, and dental implants use very pure metals to avoid allergic reactions.",
                    hint="Think about medicine and the body.", need=2),
    "s8u05v1k6": mt("s8u05v1k6q", "M", "O2", "Match each type of gold to its purity.",
                    [("24 carat gold", "99.9% gold"), ("18 carat gold", "75% gold")],
                    hint="More carats = purer gold.", reason="Jewellers describe the purity of gold in carats.", skill="Data"),
    "s8u05v1k7": fill("s8u05v1k7q", "O2", "An 18 carat gold ring (75% gold) has a mass of 8 g. What mass of gold does it contain, in g?", [value(6, "g", "grams")],
                      "Find 75% of 8 g.", "0.75 × 8 = 6 g of gold.", mis=[([value(2)], "That is the mass of the other metals. 75% of 8 g is 6 g.")], skill="Data"),
}

# ---------------------------------------------------------------- 5.2 Separating mixtures
O = "O3"
AT["5.2"] = {"s8u05v2k1": 24.8, "s8u05v2k2": 47.1, "s8u05v2k3": 50.0, "s8u05v2k4": 64.2, "s8u05v2k5": 97.2, "s8u05v2k6": 124.5, "s8u05v2k7": 128.4}
QS["5.2"] = {
    "s8u05v2k1": cloze("s8u05v2k1q", O, "Complete the sentence about filtration.", "The liquid that passes through the filter paper is the {0}. The solid that stays behind is the {1}.",
                       [["filtrate"], ["residue"]], "Filtr-ate passes through the filter.", "Filtrate passes through; residue stays on the paper.",
                       mis=[(["residue"], "The residue is the solid left behind. The liquid is the filtrate.")]),
    "s8u05v2k2": fill("s8u05v2k2q", O, "In distillation, what is the liquid collected after it cools and condenses called?", ["distillate"],
                      "It is named after the method.", "The condensed liquid is the distillate."),
    "s8u05v2k3": mt("s8u05v2k3q", "M", O, "Match each job to the best separation method.",
                    [("removing large pieces by hand", "handpicking"), ("sand from water", "filtration"), ("salt from salt water", "evaporation"), ("pure water from salt water", "distillation"),
                     ("small particles from large ones", "sieving")],
                    hint="Do you want the solute or the solvent?", reason="Choose the method that fits the mixture.", skill="Application"),
    "s8u05v2k4": mc("s8u05v2k4q", "M", O, "PREDICT: a dot of black felt-tip ink is on paper standing in water. Will it stay as one black spot as the water soaks up?",
                    ("No – it will separate into different coloured spots.", "Yes – black ink is a mixture of dyes."), [("Yes – black is a pure colour.", "Black ink is a mixture of several dyes."),
                                                                                                                ("It will disappear completely.", "The dyes move up, but they are still there."), ("It will turn white.", "The dyes separate; they do not lose their colour.")],
                    hint="Is black ink pure?", reason="Each dye travels at a different speed, so they separate.", skill="Prediction"),
    "s8u05v2k5": ex("s8u05v2k5q", "H", O, "Explain why the black ink separated into three spots.",
                    [("black ink is a mixture of dyes", ["mixture|dyes|three dyes"]), ("each dye travels up the paper at a different speed", ["speed|different|faster|further"])],
                    "Black ink is a mixture of dyes. Each dye dissolves in the water but travels up the paper at a different speed, so they separate.",
                    hint="Why didn't the dyes stay together?", need=2),
    "s8u05v2k6": fill("s8u05v2k6q", O, "What is the result of paper chromatography called?", ["chromatogram", "a chromatogram"],
                      "It starts with 'chromato…'.", "The separated spots on the paper are a chromatogram."),
    "s8u05v2k7": mt("s8u05v2k7q", "M", O, "Match each chromatogram result to what it shows.",
                    [("brown ink gives three spots", "it is a mixture of three dyes"), ("red ink gives one spot", "it is a pure substance"), ("the spot that moved furthest", "that dye travels fastest")],
                    hint="How many dyes does a pure substance have?", reason="One spot → pure; several spots → mixture.", skill="Data"),
}

# ---------------------------------------------------------------- 5.3 Solutions
O = "O4"
AT["5.3"] = {"s8u05v3k1": 18.2, "s8u05v3k2": 30.4, "s8u05v3k3": 45.6, "s8u05v3k4": 59.8, "s8u05v3k5": 79.7, "s8u05v3k6": 113.3, "s8u05v3k7": 125.7}
QS["5.3"] = {
    "s8u05v3k1": mc("s8u05v3k1q", "M", O, "More sugar is dissolved in the same volume of lemonade. What happens to the concentration?",
                    ("It increases.", "Yes – more solute particles in the same volume."), [("It decreases.", "More solute in the same volume means a higher concentration."), ("It stays the same.", "The amount of solute changed."),
                                                                                    ("The sugar stops being a solute.", "It is still the solute.")],
                    hint="Concentration = how much solute in a given amount.", reason="More solute, same volume → higher concentration.", skill="Reasoning"),
    "s8u05v3k2": fill("s8u05v3k2q", O, "12 g of salt is dissolved to make 200 cm³ of solution. What is the concentration, in g/cm³?", [value(0.06, "g/cm³", "g/cm3", "g per cm³")],
                      "mass of solute ÷ volume of solution", "12 ÷ 200 = 0.06 g/cm³.", mis=[([value(2400)], "Divide, do not multiply."), ([value(16.67), value(16.7)], "Divide the mass by the volume: 12 ÷ 200.")], skill="Application"),
    "s8u05v3k3": mt("s8u05v3k3q", "M", O, "Match each word to its meaning.",
                    [("saturated", "no more solute will dissolve"), ("unsaturated", "more solute can still dissolve"), ("supersaturated", "holds more than it normally can, so crystals form")],
                    hint="Super = more than.", reason="Keep adding sugar and eventually the solution is saturated."),
    "s8u05v3k4": ex("s8u05v3k4q", "M", O, "Explain why it is easier to dissolve sugar in hot tea than in cold tea.",
                    [("solubility increases with temperature", ["solubility|soluble|temperature"]), ("so more sugar can dissolve when it is hotter", ["more|hot|warm"])],
                    "For most solids, solubility increases with temperature, so more sugar can dissolve in hot tea.",
                    hint="At 40 °C three sugar cubes dissolve; at 10 °C only one.", need=2),
    "s8u05v3k5": cloze("s8u05v3k5q", O, "Complete the sentences.", "For most solids, solubility {0} as the temperature rises. In a fair test, keep everything the same except the {1}.",
                       [["increases", "rises", "goes up"], ["temperature"]], "Look at the solubility curves.", "Solubility rises with temperature; only the temperature should change."),
    "s8u05v3k6": fill("s8u05v3k6q", O, "In 100 g of water, 110 g of potassium nitrate dissolves at 60 °C but only 32 g at 20 °C. A saturated solution at 60 °C is cooled to 20 °C. What mass of crystals forms, in g?", [value(78, "g", "grams")],
                      "How much can no longer stay dissolved?", "110 − 32 = 78 g of crystals.", mis=[([value(142)], "Subtract, do not add."), ([value(32)], "32 g stays dissolved; the rest forms crystals.")], skill="Data"),
    "s8u05v3k7": mt("s8u05v3k7q", "M", O, "Match each mixture to its type.",
                    [("salt water", "homogeneous: the parts are evenly spread"), ("sand and water", "heterogeneous: you can see the parts")],
                    hint="Can you see the salt?", reason="Solutions are homogeneous mixtures."),
}
