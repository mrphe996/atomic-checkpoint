# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 5 Food Chains and Food Webs – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 5.1 Microorganisms as decomposers
AT["5.1"] = {"s7u05v1k1": 54.5, "s7u05v1k2": 90.1, "s7u05v1k3": 122.2, "s7u05v1k4": 134.5, "s7u05v1k5": 169.6, "s7u05v1k6": 209.2, "s7u05v1k7": 248.2}
QS["5.1"] = {
    "s7u05v1k1": mt("s7u05v1k1q", "M", "O1", "Match each organism in the ocean food chain to what eats it.",
                    [("tiny producers", "small fish"), ("small fish", "bigger fish"), ("bigger fish", "seals"), ("seals", "sharks")],
                    hint="Follow the chain from the producers to the top.", reason="Every food chain starts with a producer that makes its own food."),
    "s7u05v1k2": mt("s7u05v1k2q", "M", "O1", "Match each microorganism to its description.",
                    [("bacteria", "single cells found almost everywhere"), ("moulds", "tiny fungi"), ("algae", "protists that can photosynthesise"), ("amoebae", "protists that cannot photosynthesise")],
                    hint="Algae and amoebae are both protists – which one makes its own food?", reason="Bacteria, fungi and protists are the main kinds of microorganism."),
    "s7u05v1k3": fill("s7u05v1k3q", "O1", "What do we call a microorganism that causes disease?", ["pathogen", "a pathogen", "germ"],
                      "It starts with p.", "A microorganism that causes disease is a pathogen.", mis=[(["decomposer"], "Decomposers break down dead matter; a pathogen causes disease.")]),
    "s7u05v1k4": mc("s7u05v1k4q", "M", "O1", "PREDICT: slice A is damp and warm, B is damp but in a fridge, C is dry and warm. Which slice will grow the most mould?",
                    ("Slice A, damp and warm.", "Yes – microorganisms grow fastest when it is warm and moist."),
                    [("Slice B, in the fridge.", "Cold slows microorganisms down."), ("Slice C, dry and warm.", "Without water, microorganisms cannot grow."), ("All three the same.", "The conditions are different, so the growth will be different.")],
                    hint="What do microorganisms need to grow fast?", reason="Warm + moist = fastest growth.", skill="Prediction"),
    "s7u05v1k5": ex("s7u05v1k5q", "H", "O1", "Explain the results of the bread investigation, and say how this helps us keep food fresh.",
                    [("mould grows fastest when warm and moist", ["warm|moist|damp|wet"]), ("cold slows it / no water stops it", ["cold|fridge|dry|water|slow"]), ("so we keep food in a fridge or dry it", ["fridge|dry|cool"])],
                    "Mould is a microorganism that grows fastest when it is warm and moist. Cold slows it down, and without water it cannot grow, so we keep food in a fridge or dry it to make it last longer.",
                    hint="Compare A with B (temperature) and A with C (water).", need=2),
    "s7u05v1k6": cloze("s7u05v1k6q", "O2", "Complete the sentences about decomposition.",
                       "Microorganisms feed on dead matter and break it down into simpler substances. This is called {0}. It releases mineral {1} into the soil, which plants absorb through their {2}.",
                       [["decomposition", "decomposing", "rotting"], ["salts", "salt", "nutrients"], ["roots", "root"]],
                       "It works like a recycling system.", "Decomposers break down dead matter and return mineral salts to the soil for plants."),
    "s7u05v1k7": fill("s7u05v1k7q", "O2", "A bag of dead leaves has a mass of 200 g. After nine months it has lost 70% of its mass. What mass is left, in g?", [value(60, "g", "grams")],
                      "Find 70% of 200 g, then subtract it – or find 30%.", "70% of 200 g = 140 g lost, so 200 − 140 = 60 g left.",
                      mis=[([value(140)], "That is the mass lost. Subtract it from 200 g."), ([value(130)], "70% of 200 is 140, not 70.")], skill="Data"),
}

# ---------------------------------------------------------------- 5.2 Food chains and food webs
AT["5.2"] = {"s7u05v2k1": 25.6, "s7u05v2k2": 67.0, "s7u05v2k3": 96.9, "s7u05v2k4": 177.4, "s7u05v2k5": 213.4, "s7u05v2k6": 325.2, "s7u05v2k7": 433.1}
QS["5.2"] = {
    "s7u05v2k1": cloze("s7u05v2k1q", "O3", "Complete the sentence about food chains.", "In a food chain, each arrow means '{0}'. The arrows point in the direction that {1} flows.",
                       [["is eaten by", "eaten by"], ["energy"]], "Seaweed → fish: the seaweed is … by the fish.", "Arrows mean 'is eaten by' and show the direction of energy flow.",
                       mis=[(["eats"], "The arrow points from the food to the feeder, so it means 'is eaten by'.")]),
    "s7u05v2k2": cloze("s7u05v2k2q", "O3", "Complete the sentence about photosynthesis.",
                       "Using light energy, a producer turns carbon dioxide and {0} into {1}, its food, and releases {2}.",
                       [["water"], ["glucose", "sugar"], ["oxygen"]], "What does a leaf take in, and what does it give out?", "Carbon dioxide + water → glucose + oxygen, using light energy."),
    "s7u05v2k3": mt("s7u05v2k3q", "M", "O3", "Match each word to its meaning.",
                    [("herbivore", "eats plants"), ("carnivore", "eats other animals"), ("omnivore", "eats plants and animals"), ("predator", "hunts other animals"), ("prey", "is hunted")],
                    hint="'Herb' means plant; 'omni' means all.", reason="Consumers are grouped by what they eat, and as hunters or hunted."),
    "s7u05v2k4": mc("s7u05v2k4q", "H", "O4", "Rice → grasshopper → frog → heron. A farmer sprays poison that kills all the frogs. What will probably happen to the rice?",
                    ("More grasshoppers survive and eat more rice, so there is less rice.", "Yes – with no frogs, the grasshoppers increase."),
                    [("The rice grows better, because frogs eat rice.", "Frogs eat grasshoppers, not rice."), ("Nothing – frogs do not eat rice.", "The frogs control the grasshoppers that eat the rice."),
                     ("There will be more herons to protect the rice.", "Herons eat frogs, so they lose food.")],
                    hint="Who eats the rice? Who eats them?", reason="Removing a predator lets its prey increase, which affects the producer.", skill="Reasoning"),
    "s7u05v2k5": mt("s7u05v2k5q", "M", "O3", "Match each ocean organism to its position in the food chain.",
                    [("phytoplankton", "producer"), ("zooplankton", "primary consumer"), ("fish", "secondary consumer"), ("shark", "tertiary consumer")],
                    hint="Phytoplankton photosynthesise.", reason="Producer → primary → secondary → tertiary consumer.", skill="Application"),
    "s7u05v2k6": ex("s7u05v2k6q", "H", "O4", "In the food web, a disease kills all the frogs. Explain why this also affects the rabbits.",
                    [("eagles have fewer frogs so eat more rabbits", ["eagle"]), ("more grasshoppers eat more grass, leaving less for rabbits", ["grass|grasshopper|food"])],
                    "With no frogs, the eagles eat more rabbits instead. Also, more grasshoppers survive and eat more grass, so there is less grass for the rabbits.",
                    hint="Think about the rabbits' predators AND the rabbits' food.", need=2),
    "s7u05v2k7": cloze("s7u05v2k7q", "O3", "Termites eat banana leaves, chameleons eat termites, and pythons eat chameleons. Write the food chain.",
                       "banana leaves → {0} → {1} → {2}", [["termites", "termite"], ["chameleons", "chameleon"], ["pythons", "python"]],
                       "Start with the producer; each arrow means 'is eaten by'.", "banana leaves → termites → chameleons → pythons.", skill="Application"),
}
