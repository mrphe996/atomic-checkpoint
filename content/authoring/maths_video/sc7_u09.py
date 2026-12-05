# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 9 Chemical Reactions – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 9.1 Physical and chemical changes
O = "O1"
AT["9.1"] = {"s7u09v1k1": 47.2, "s7u09v1k2": 75.3, "s7u09v1k3": 86.5, "s7u09v1k4": 105.7, "s7u09v1k5": 112.2, "s7u09v1k6": 151.3, "s7u09v1k7": 157.5}
QS["9.1"] = {
    "s7u09v1k1": cloze("s7u09v1k1q", O, "Complete the sentence.", "Melting ice and tearing paper are {0} changes: no new {1} is made.",
                       [["physical"], ["substance", "substances"]], "Is the ice still water after it melts?", "In a physical change only the shape or state changes; no new substance forms."),
    "s7u09v1k2": mt("s7u09v1k2q", "M", O, "Match each word to its meaning.",
                    [("physical change", "the shape or state changes, but no new substance is made"), ("chemical change", "substances react to form new substances"),
                     ("a reversible reaction", "the reaction in a rechargeable battery")],
                    hint="Which one makes something new?", reason="Physical changes are usually easy to reverse; chemical changes usually are not."),
    "s7u09v1k3": cloze("s7u09v1k3q", O, "Complete the sentence.", "Sugar dissolving and an iceberg melting are {0} changes. Toasting bread and mould growing on bread are {1} changes.",
                       [["physical"], ["chemical"]], "Ask: has a new substance been made?", "Dissolving and melting make nothing new; toasting and mould make new substances.", skill="Application"),
    "s7u09v1k4": ex("s7u09v1k4q", "H", O, "Explain why burning wood is a chemical change, but melting ice is a physical change.",
                    [("burning makes new substances (smoke, ash)", ["new|smoke|ash|carbon dioxide"]), ("cannot be reversed / ice is still water and can refreeze", ["reverse|back|still water|freeze|same substance"])],
                    "Burning wood makes new substances, smoke and ash, and they cannot become wood again. Melting ice makes no new substance – it is still water and can be frozen again.",
                    hint="Has a new substance been made? Can it go back?", need=2),
    "s7u09v1k5": fill("s7u09v1k5q", O, "Complete the key question: 'Has a new ______ been made?' If yes, it is a chemical change.", ["substance"],
                      "What does a chemical change make?", "If a new substance is made, the change is chemical."),
    "s7u09v1k6": mt("s7u09v1k6q", "M", O, "Match each kitchen change to the evidence for its type.",
                    [("an ice cube melting", "it can be frozen again"), ("sugar dissolving in tea", "the sugar can be got back by evaporating the water"),
                     ("frying an egg", "the egg white turns solid and can never be runny again"), ("baking a cake", "carbon dioxide bubbles make a new, spongy substance")],
                    hint="Two are physical and two are chemical.", reason="Reversible with nothing new → physical; new substance, not reversible → chemical.", skill="Application"),
    "s7u09v1k7": ex("s7u09v1k7q", "H", O, "Is milk going sour a physical or a chemical change? Give a reason.",
                    [("chemical", ["chemical"]), ("new substances form / cannot be reversed", ["new|cannot|can.t|irreversible|not revers|sour taste|acid"])],
                    "It is a chemical change, because new substances form (the sour taste) and it cannot be reversed.",
                    hint="Can sour milk become fresh again?", need=2),
}

# ---------------------------------------------------------------- 9.2 Simple chemical reactions
O = "O2"
AT["9.2"] = {"s7u09v2k1": 12.3, "s7u09v2k2": 18.3, "s7u09v2k3": 38.4, "s7u09v2k4": 92.3, "s7u09v2k5": 124.6, "s7u09v2k6": 155.9, "s7u09v2k7": 181.7}
QS["9.2"] = {
    "s7u09v2k1": cloze("s7u09v2k1q", O, "Complete the sentence about word equations.", "The starting substances, the {0}, go on the left. The new substances, the {1}, go on the right.",
                       [["reactants", "reactant"], ["products", "product"]], "Which ones react? Which ones are produced?", "Reactants → products.",
                       mis=[(["products"], "The substances on the left are the ones that react: the reactants.")]),
    "s7u09v2k2": fill("s7u09v2k2q", O, "Complete the word equation: carbon + oxygen → ?", ["carbon dioxide", "CO2"],
                      "Carbon joins with oxygen.", "carbon + oxygen → carbon dioxide.", mis=[(["carbon monoxide"], "With plenty of oxygen, carbon burns to make carbon dioxide.")]),
    "s7u09v2k3": mt("s7u09v2k3q", "M", O, "Match each word to its meaning.",
                    [("reactant", "a starting substance"), ("product", "a new substance made in the reaction"), ("word equation", "names the reactants and products, with an arrow"),
                     ("conservation of mass", "the total mass stays the same")],
                    hint="Hydrochloric acid + zinc → zinc chloride + hydrogen.", reason="Reactants → products; atoms are rearranged, so mass is conserved."),
    "s7u09v2k4": mc("s7u09v2k4q", "M", O, "PREDICT: the sealed flask with vinegar and a balloon of baking soda reads 152.4 g. When the baking soda drops in, the mass will…",
                    ("stay the same.", "Yes – nothing can get in or out, so the mass is conserved."),
                    [("go up, because a gas is made.", "The gas was made from atoms already in the flask."), ("go down, because a gas is made.", "The gas is trapped in the balloon, so it is still weighed."),
                     ("drop to zero.", "The substances are all still there.")],
                    hint="Can anything get in or out?", reason="In a sealed container, the total mass stays the same.", skill="Prediction"),
    "s7u09v2k5": ex("s7u09v2k5q", "H", O, "Explain why the mass stayed the same even though a gas was made.",
                    [("atoms only rearranged – none created or destroyed", ["rearrang|creat|destroy|same atoms"]), ("the gas was trapped in the balloon / nothing escaped", ["trap|balloon|sealed|escape|in or out|closed"])],
                    "The atoms were only rearranged – none were created or destroyed – and the carbon dioxide was trapped in the balloon, so the total mass stayed the same.",
                    hint="Where did the gas go?", need=2),
    "s7u09v2k6": fill("s7u09v2k6q", O, "Two hydrogen molecules (4 H atoms) react with one oxygen molecule (2 O atoms). How many water molecules are made?", [value(2, "molecules", "water molecules")],
                      "Each water molecule has 2 hydrogen atoms and 1 oxygen atom.", "4 H and 2 O make 2 molecules of water: still 4 H and 2 O.", mis=[([value(3)], "Count the atoms: each water molecule needs 1 oxygen atom, and there are only 2.")], skill="Application"),
    "s7u09v2k7": mt("s7u09v2k7q", "M", O, "Match each to what happens to the mass.",
                    [("a sealed flask with a balloon over it", "the mass stays the same"), ("an open flask, as gas is made", "the mass goes down as the gas escapes"),
                     ("the atoms in any reaction", "are rearranged, never destroyed")],
                    hint="Where can the gas go?", reason="In the open flask the mass fell by 1.3 g because carbon dioxide escaped into the air.", skill="Reasoning"),
}

# ---------------------------------------------------------------- 9.3 Useful and harmful reactions
O = "O3"
AT["9.3"] = {"s7u09v3k1": 11.8, "s7u09v3k2": 17.5, "s7u09v3k3": 42.8, "s7u09v3k4": 84.4, "s7u09v3k5": 98.0, "s7u09v3k6": 119.4, "s7u09v3k7": 145.0}
QS["9.3"] = {
    "s7u09v3k1": cloze("s7u09v3k1q", O, "Complete the word equation for combustion.", "carbon-containing fuel + oxygen → carbon {0} + {1}",
                       [["dioxide"], ["water"]], "Two products: a gas and a liquid.", "Fuel + oxygen → carbon dioxide + water, releasing a lot of energy."),
    "s7u09v3k2": fill("s7u09v3k2q", O, "Combustion and breathing use up oxygen. Which process in plants puts oxygen back into the air?", ["photosynthesis"],
                      "Plants use light to make glucose.", "Photosynthesis: carbon dioxide + water → glucose + oxygen.", mis=[(["respiration"], "Respiration uses oxygen. Photosynthesis releases it.")]),
    "s7u09v3k3": mt("s7u09v3k3q", "M", O, "Match each useful reaction to what it makes.",
                    [("burning petrol", "energy, carbon dioxide and water"), ("photosynthesis", "glucose and oxygen"), ("nitrogen + hydrogen", "ammonia for fertilisers")],
                    hint="Which one feeds the plant? Which one feeds the crops?", reason="Combustion powers vehicles; photosynthesis makes food; ammonia makes fertilisers."),
    "s7u09v3k4": ex("s7u09v3k4q", "H", O, "Explain why marble statues slowly corrode in acid rain.",
                    [("marble is calcium carbonate", ["calcium carbonate|carbonate"]), ("acid reacts with it / forms new substances (calcium sulfate, carbon dioxide, water)", ["react|sulfate|carbon dioxide|new substance|dissolve"])],
                    "Marble is calcium carbonate. The acid in the rain reacts with it, forming calcium sulfate, carbon dioxide and water, so the stone is slowly worn away.",
                    hint="What is marble made of? What do acids do to carbonates?", need=2),
    "s7u09v3k5": cloze("s7u09v3k5q", O, "Complete the sentences about rust.", "Iron reacts with oxygen and {0} to form rust. Rust is flaky and much {1} than iron.",
                       [["water", "moisture"], ["weaker"]], "Rust needs air and …", "Iron + oxygen + water → hydrated iron oxide (rust), which is weak and flaky."),
    "s7u09v3k6": mt("s7u09v3k6q", "M", O, "Match each way of preventing rust to how it works.",
                    [("painting", "a layer that keeps out air and water"), ("stainless steel", "chromium forms a thin protective oxide layer"), ("galvanising", "a zinc coating corrodes instead of the iron")],
                    hint="Galvanised means coated with zinc.", reason="Each method stops oxygen and water reaching the iron, or sacrifices another metal."),
    "s7u09v3k7": ex("s7u09v3k7q", "M", O, "Why does a layer of paint or oil slow down rusting?",
                    [("it keeps out air (oxygen) and water", ["air|oxygen|water|moist"]), ("which iron needs to rust", ["need|react|cannot|can.t|stop"])],
                    "Paint or oil keeps air and water away from the iron, and iron needs both oxygen and water to rust.",
                    hint="What two things does iron need to rust?", need=2),
}

# ---------------------------------------------------------------- 9.4 Has a reaction taken place?
O = "O4"
AT["9.4"] = {"s7u09v4k1": 33.5, "s7u09v4k2": 45.3, "s7u09v4k3": 77.4, "s7u09v4k4": 101.6, "s7u09v4k5": 143.9, "s7u09v4k6": 172.4, "s7u09v4k7": 199.7}
QS["9.4"] = {
    "s7u09v4k1": mt("s7u09v4k1q", "M", O, "Match each sign of a chemical reaction to its meaning.",
                    [("colour change", "white sugar and colourless acid make black carbon"), ("precipitate", "a solid appears in a solution"), ("effervescence", "bubbles of gas are given off")],
                    hint="Effervescence means fizzing.", reason="New substances can show up as a new colour, a solid or a gas."),
    "s7u09v4k2": mc("s7u09v4k2q", "M", O, "PREDICT: green copper carbonate is heated strongly and the gas is bubbled through limewater. What signs of a reaction might you see?",
                    ("The powder changes colour and the limewater turns milky.", "Yes – a colour change and a gas are both signs of a reaction."),
                    [("Nothing – heating only melts it.", "Strong heating breaks copper carbonate down into new substances."), ("The powder gets bigger.", "Watch the colour and the limewater, not the size."),
                     ("The limewater turns blue.", "Carbon dioxide turns limewater milky, not blue.")],
                    hint="Carbonates can give off carbon dioxide.", reason="Two signs: green → black, and limewater → milky.", skill="Prediction"),
    "s7u09v4k3": cloze("s7u09v4k3q", O, "Complete the word equation.", "copper carbonate → copper {0} + carbon {1}",
                       [["oxide"], ["dioxide"]], "The black powder is copper oxide.", "copper carbonate → copper oxide + carbon dioxide."),
    "s7u09v4k4": fill("s7u09v4k4q", O, "Two clear solutions are mixed and a white solid appears. What is an insoluble solid that forms in a solution called?", ["precipitate", "a precipitate"],
                      "It 'precipitates' out of the solution.", "Silver chloride is insoluble, so it separates out as a precipitate."),
    "s7u09v4k5": mt("s7u09v4k5q", "M", O, "Match each gas to its test.",
                    [("hydrogen", "a lighted splint gives a squeaky pop"), ("carbon dioxide", "limewater turns milky"), ("oxygen", "a glowing splint relights")],
                    hint="Lighted splint for one, glowing splint for another.", reason="Each common gas has its own test."),
    "s7u09v4k6": ex("s7u09v4k6q", "H", O, "Magnesium ribbon 'disappears' in hydrochloric acid. Where have its atoms gone?",
                    [("into a new product, magnesium chloride", ["magnesium chloride|product|new substance"]), ("atoms are not destroyed, only rearranged", ["rearrang|not destroy|still|exist|didn.t disappear"])],
                    "The magnesium atoms were not destroyed; they were rearranged into a new product, magnesium chloride, which is dissolved in the solution.",
                    hint="Atoms cannot stop existing.", need=2),
    "s7u09v4k7": fill("s7u09v4k7q", O, "In the word equation iron + sulfur → iron sulfide, name the product.", ["iron sulfide", "iron sulphide"],
                      "The product is on the right of the arrow.", "Iron sulfide is the product; iron and sulfur are the reactants.", mis=[(["iron", "sulfur"], "That is a reactant, on the left.")]),
}
