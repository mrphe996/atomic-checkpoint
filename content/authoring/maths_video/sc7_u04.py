# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 4 Classifying Living Things – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 4.1 Characteristics of living things
O = "O1"
AT["4.1"] = {"s7u04v1k1": 52.5, "s7u04v1k2": 84.9, "s7u04v1k3": 119.3, "s7u04v1k4": 154.6, "s7u04v1k5": 170.5, "s7u04v1k6": 203.4, "s7u04v1k7": 270.5}
QS["4.1"] = {
    "s7u04v1k1": cloze("s7u04v1k1q", O, "Complete the sentences.",
                       "Sorting living things into groups is called {0}. It makes them easier to {1}, and it helps us protect {2} animals like the Sumatran tiger.",
                       [["classification", "classifying"], ["study", "identify", "name"], ["endangered", "rare"]],
                       "Scientists sort the 50 000 species of Indonesia into groups.", "Classification makes organisms easier to study and helps protect endangered species."),
    "s7u04v1k2": mt("s7u04v1k2q", "M", O, "MRS GREN: match each letter to its life process.",
                    [("M", "movement"), ("S", "sensitivity"), ("G", "growth"), ("E", "excretion"), ("N", "nutrition")],
                    hint="The two Rs are respiration and reproduction.", reason="Every living thing carries out all seven life processes."),
    "s7u04v1k3": cloze("s7u04v1k3q", O, "Complete the sentences about nutrition.",
                       "Plants make their own food by {0}, using the Sun's energy, carbon dioxide and {1}. Animals cannot make their own food, so they {2} on other living things.",
                       [["photosynthesis"], ["water"], ["feed", "eat", "depend", "rely"]], "How does a plant make food?", "Plants photosynthesise; animals feed on other organisms."),
    "s7u04v1k4": fill("s7u04v1k4q", O, "Yeast, sugar and warm water are mixed, and bubbles of gas appear. Which life process releases this gas?", ["respiration", "aerobic respiration", "respiring"],
                      "Which process releases energy from food in cells?", "The yeast respires and releases carbon dioxide gas.",
                      mis=[(["excretion"], "The gas is a waste product, but the process that makes it is respiration."), (["breathing"], "Yeast does not breathe – the process in its cells is respiration.")]),
    "s7u04v1k5": mc("s7u04v1k5q", "M", O, "PREDICT: bottle A has yeast, warm water and sugar; bottle B has no sugar. After one hour in a warm place, what will happen to the balloons?",
                    ("Balloon A blows up; balloon B hardly changes.", "Yes – only the yeast with sugar has food to respire."),
                    [("Both balloons blow up.", "Without sugar, the yeast in bottle B has no food."), ("Balloon B blows up; balloon A does not.", "Sugar is the yeast's food – think again about which bottle has it."),
                     ("Neither balloon changes.", "Yeast is alive and respires when it has food.")],
                    hint="Which bottle gives the yeast food?", reason="Yeast with sugar respires and makes carbon dioxide, which fills the balloon.", skill="Prediction"),
    "s7u04v1k6": ex("s7u04v1k6q", "H", O, "Explain why balloon A blew up, and what this shows about yeast.",
                    [("the yeast used sugar as food and respired", ["respir|sugar|food"]), ("releasing carbon dioxide gas", ["carbon dioxide|gas|co2"]), ("so yeast is alive", ["alive|living|nutrition"])],
                    "The yeast used the sugar as food and respired. Respiration released carbon dioxide gas, which blew up the balloon. This shows nutrition and respiration, so yeast is alive.",
                    hint="What did the yeast do with the sugar? Which gas was made?", need=2),
    "s7u04v1k7": mt("s7u04v1k7q", "M", O, "Match each example to the life process it shows.",
                    [("an earthworm moves away from light", "sensitivity"), ("a lion gives birth to cubs", "reproduction"), ("the kidneys make urine", "excretion"), ("a tadpole becomes a frog", "growth")],
                    hint="Responding, producing young, removing waste, getting bigger.", reason="Sensitivity, reproduction, excretion and growth are four of the seven life processes.", skill="Application"),
}

# ---------------------------------------------------------------- 4.2 Viruses
O = "O2"
AT["4.2"] = {"s7u04v2k1": 16.8, "s7u04v2k2": 38.9, "s7u04v2k3": 71.5, "s7u04v2k4": 82.2, "s7u04v2k5": 104.7, "s7u04v2k6": 112.3, "s7u04v2k7": 125.6}
QS["4.2"] = {
    "s7u04v2k1": cloze("s7u04v2k1q", O, "Complete the sentence about a virus particle.", "A virus particle is just genetic material, such as {0}, wrapped in a {1} coat.",
                       [["DNA", "RNA"], ["protein"]], "What carries the virus's instructions?", "A virus is genetic material (e.g. DNA) in a protein coat – no cell parts at all."),
    "s7u04v2k2": fill("s7u04v2k2q", O, "A virus invades a living cell and uses it to make copies of itself. What is this cell called? (two words)", ["host cell", "a host cell", "host"],
                      "It 'hosts' the virus.", "The virus copies itself inside a host cell, then the new viruses burst out."),
    "s7u04v2k3": ms("s7u04v2k3q", "M", O, "Select ALL the reasons why virus particles are usually thought of as non-living.",
                    ["They are not made of cells.", "They do not respire.", "They cannot move by themselves."],
                    [("They contain genetic material.", "Genetic material is a feature of living things."), ("They make copies of themselves in host cells.", "Making copies is a feature of living things.")],
                    reason="Viruses fail most tests of living things, but they do have genetic material and can copy themselves.", skill="Reasoning"),
    "s7u04v2k4": ex("s7u04v2k4q", "H", O, "Scientists still debate whether viruses are alive. Give one reason they could be called living, and one reason they could be called non-living.",
                    [("living: genetic material / copy themselves in a host cell", ["genetic|dna|cop|reproduc|multiply"]), ("non-living: not cells / no respiration / cannot feed, excrete or move", ["cell|respir|feed|excret|move|mitochondria"])],
                    "They could be called living because they have genetic material and make copies of themselves inside a host cell. They could be called non-living because they are not made of cells and do not respire.",
                    hint="Test viruses against MRS GREN.", need=2),
    "s7u04v2k5": mt("s7u04v2k5q", "M", O, "Match each virus to what it does.",
                    [("rhinovirus", "causes most colds"), ("measles virus", "can be prevented with a vaccine"), ("tobacco mosaic virus", "makes mottled leaves on tomato and pepper plants")],
                    hint="One of them attacks plants.", reason="Viruses affect people, animals and plants."),
    "s7u04v2k6": cloze("s7u04v2k6q", O, "Complete the sentence.", "Antibiotics kill {0}, but they do not work against {1}.",
                       [["bacteria", "bacterium"], ["viruses", "virus"]], "What do antibiotics attack?", "Antibiotics kill bacteria, not viruses – so they do not help with a cold.",
                       mis=[(["viruses"], "Antibiotics do not work against viruses; they kill bacteria.")]),
    "s7u04v2k7": mt("s7u04v2k7q", "M", O, "Match each to its description.",
                    [("virus", "not a cell; copies itself only inside a host cell"), ("bacterium", "a single cell that antibiotics can kill"), ("cheek cell", "one cell of a multicellular organism")],
                    hint="Which one is not a cell at all?", reason="Viruses are not cells; bacteria are unicellular; cheek cells are part of a human.", skill="Reasoning"),
}

# ---------------------------------------------------------------- 4.3 How do we classify?
AT["4.3"] = {"s7u04v3k1": 41.3, "s7u04v3k2": 77.1, "s7u04v3k3": 116.5, "s7u04v3k4": 159.9, "s7u04v3k5": 197.9, "s7u04v3k6": 230.7, "s7u04v3k7": 273.0}
QS["4.3"] = {
    "s7u04v3k1": cloze("s7u04v3k1q", "O4", "Complete the sentences.",
                       "Biodiversity measures how many different {0} live in an area. Singapore has lost much of its biodiversity because its {1} were cleared for farms, buildings and roads.",
                       [["species", "kinds of living things", "kinds"], ["forests", "forest", "trees"]], "More species = more biodiverse.", "Clearing forests destroyed habitats, so many species were lost."),
    "s7u04v3k2": fill("s7u04v3k2q", "O4", "About 1 000 000 insect species and about 390 000 plant species have been named. Roughly how many times more insect species are there?",
                      ["2.6", "/^\\s*(about\\s+|roughly\\s+|around\\s+)?(2\\.5|2\\.6|2\\.56|3)\\s*(times|x|×)?\\s*\\.?\\s*$/i"],
                      "Divide the number of insect species by the number of plant species.", "1 000 000 ÷ 390 000 ≈ 2.6, so roughly 2.5 to 3 times as many.",
                      mis=[(["610000", "610 000"], "That is the difference. 'How many times' means divide.")], skill="Data"),
    "s7u04v3k3": mc("s7u04v3k3q", "M", "O4", "A ladybird and a frog can both have spots. Why is 'has spots' a poor feature for classifying them?",
                    ("They are not closely related, so spots do not show how they are related.", "Yes – useful features show real relationships, like skeleton and body parts."),
                    [("Spots are too small to see.", "You can see the spots easily – the problem is that they do not show relationships."), ("Only frogs have spots.", "Both can have spots."),
                     ("Spots are a useful feature.", "Spots do not show how organisms are related, so they are not useful.")],
                    hint="Does sharing spots make two animals relatives?", reason="Good features: body shape, skeleton, body parts, life cycle, genetic makeup.", skill="Reasoning"),
    "s7u04v3k4": mt("s7u04v3k4q", "M", "O4", "Match each scientist or discovery to how classification changed.",
                    [("Aristotle", "two groups: plants and animals"), ("Carl Linnaeus", "the two-word scientific name"), ("R. H. Whittaker", "five kingdoms"), ("genetic studies", "six kingdoms today")],
                    hint="From the oldest idea to the newest.", reason="Classification changed as microscopes and genetics revealed more."),
    "s7u04v3k5": cloze("s7u04v3k5q", "O4", "Complete the classification of a human.",
                       "Humans are in the {0} kingdom and the mammal class. The genus is {1}, and the species is Homo {2}.",
                       [["animal", "animals", "animalia"], ["Homo"], ["sapiens"]], "The scientific name means 'wise man'.", "Animal kingdom … genus Homo, species Homo sapiens."),
    "s7u04v3k6": ex("s7u04v3k6q", "H", "O3", "A yak and a cow can produce a dzo, but a dzo is usually infertile. Are yaks and cows the same species? Explain.",
                    [("no, they are different species", ["no|not|different"]), ("because their offspring are infertile / cannot reproduce", ["infertile|cannot reproduce|can.t reproduce|not fertile|no offspring|cannot have"])],
                    "No. A species can produce fertile offspring, but the dzo is usually infertile, so yaks and cows are different species.",
                    hint="What does a species' offspring need to be able to do?", need=2),
    "s7u04v3k7": mt("s7u04v3k7q", "M", "O3", "Match each word to its meaning.",
                    [("species", "organisms that can breed to give fertile offspring"), ("hybrid", "offspring of two different species, usually infertile"),
                     ("genus", "the first word of a scientific name"), ("biodiversity", "how many species live in an area")],
                    hint="Homo sapiens: which word is the genus?", reason="Scientific names: genus (capital letter) + species (lower case)."),
}

# ---------------------------------------------------------------- 4.4 Plants and animals
O = "O5"
AT["4.4"] = {"s7u04v4k1": 26.0, "s7u04v4k2": 46.0, "s7u04v4k3": 56.5, "s7u04v4k4": 66.0, "s7u04v4k5": 101.2, "s7u04v4k6": 105.4, "s7u04v4k7": 141.4}
QS["4.4"] = {
    "s7u04v4k1": cloze("s7u04v4k1q", O, "Complete the sentences about plants.", "Mosses and ferns do not form {0}. Ferns reproduce from {1}. Conifers, like the pine tree, keep their seeds in {2}.",
                       [["seeds"], ["spores"], ["cones"]], "Which plants make seeds, and where do conifers keep them?", "Non-seed plants: mosses, ferns (spores). Seed plants: flowering plants (fruits) and conifers (cones)."),
    "s7u04v4k2": mt("s7u04v4k2q", "M", O, "Match each invertebrate group to its features.",
                    [("insects", "three body sections and six legs"), ("arachnids", "two body sections and eight legs"), ("molluscs", "no jointed legs, like a snail")],
                    hint="Count the legs!", reason="Insects and arachnids are arthropods (jointed legs); molluscs are not."),
    "s7u04v4k3": cloze("s7u04v4k3q", O, "Complete the sentence.", "Animals with a backbone are {0}. Animals without a backbone are {1}.",
                       [["vertebrates", "vertebrate"], ["invertebrates", "invertebrate"]], "'Vertebra' is a bone of the backbone.", "Backbone → vertebrate; no backbone → invertebrate.",
                       mis=[(["invertebrates"], "'In-' means without. Animals WITH a backbone are vertebrates.")]),
    "s7u04v4k4": ms("s7u04v4k4q", "M", O, "PREDICT: which of these animals are vertebrates?", ["bat", "seahorse"],
                    [("starfish", "A starfish lives in the sea but has no backbone."), ("spider", "A spider is an arachnid – no backbone.")],
                    reason="The bat (a mammal) and the seahorse (a fish) have backbones.", skill="Prediction"),
    "s7u04v4k5": ex("s7u04v4k5q", "M", O, "A starfish lives in the sea, but it is not a fish. Explain how we should classify animals.",
                    [("by their features, e.g. a backbone", ["feature|backbone|body|characteristic"]), ("not by where they live or how they move", ["not|where|move|live"])],
                    "We should classify animals by their features, such as whether they have a backbone, not by where they live or how they move.",
                    hint="Does a starfish have a backbone?", need=2),
    "s7u04v4k6": fill("s7u04v4k6q", O, "A whale lives in the sea, breathes air, has hair and feeds its young on milk. Which vertebrate group is it in?", ["mammal", "mammals", "a mammal"],
                      "Hair and milk are the clues.", "Hair and feeding young on milk mean the whale is a mammal.", mis=[(["fish"], "It lives in the sea, but it breathes air and feeds its young on milk.")], skill="Application"),
    "s7u04v4k7": mt("s7u04v4k7q", "M", O, "Match each animal to the human activity that endangered it.",
                    [("great hammerhead shark", "overfishing for its fins"), ("axolotl", "its wetland homes were drained"), ("Round Island burrowing boa", "people brought cats and rats to its island"),
                     ("Bramble Cay melomys", "rising seas from climate change")],
                    hint="Fishing, draining, new predators, climate change.", reason="Human activities have made many vertebrates endangered or extinct."),
}

# ---------------------------------------------------------------- 4.5 Using keys
O = "O6"
AT["4.5"] = {"s7u04v5k1": 22.0, "s7u04v5k2": 32.2, "s7u04v5k3": 65.2, "s7u04v5k4": 106.2, "s7u04v5k5": 139.0, "s7u04v5k6": 157.0, "s7u04v5k7": 208.0}
QS["4.5"] = {
    "s7u04v5k1": fill("s7u04v5k1q", O, "Use the key: an insect has wings, its wings have a protective cover, and its body is rounded. What is it?", ["ladybird", "a ladybird", "ladybug"],
                      "Follow yes, yes, then 'rounded body'.", "Wings → protective cover → rounded body → ladybird.", mis=[(["cockroach"], "A cockroach has a long, flat body.")], skill="Application"),
    "s7u04v5k2": fill("s7u04v5k2q", O, "Use the key: an insect has no wings and short antennae. What is it?", ["flea", "a flea"],
                      "Follow 'no wings', then look at the antennae.", "No wings → short antennae → flea.", mis=[(["silverfish"], "A silverfish has very long antennae.")], skill="Application"),
    "s7u04v5k3": mc("s7u04v5k3q", "M", O, "In a numbered key, the plant has cones, so you choose 1a. What do you do next?",
                    ("Go to the step that 1a tells you – here, step 2.", "Yes – each choice tells you where to go next."),
                    [("Read 1b as well and choose both.", "You choose only one statement from each pair."), ("Stop – the plant is identified.", "You stop only when the key gives a name."),
                     ("Go back to the start.", "You move forward through the key.")],
                    hint="What does 'go to 2' mean?", reason="Follow the paired statements until you reach a name.", skill="Application"),
    "s7u04v5k4": cloze("s7u04v5k4q", O, "Complete the advice for making a key.", "Use features you can {0} and that do not {1}, like the number of legs.",
                       [["see", "observe", "count"], ["change", "vary"]], "Would everyone agree on 'is it big'?", "Clear, visible, fixed features split a group the same way for everyone."),
    "s7u04v5k5": mt("s7u04v5k5q", "M", O, "Match each animal to the answer that identifies it in the key.",
                    [("bee", "no backbone"), ("eagle", "backbone and feathers"), ("shark", "backbone, gills and fins"), ("frog", "backbone, but no feathers, gills or fins")],
                    hint="Questions: backbone? feathers? gills and fins?", reason="Each question splits the group in two until every animal has its own branch.", skill="Application"),
    "s7u04v5k6": ex("s7u04v5k6q", "H", O, "Explain why 'Has it got feathers?' is a better key question than 'Is it big?'.",
                    [("feathers can be seen clearly / do not change", ["see|clear|visible|does not change|doesn.t change|fixed|yes or no"]), ("'big' depends on opinion – people answer differently", ["opinion|different|differ|disagree|depends|compare"])],
                    "Feathers are a clear feature we can see that does not change, so everyone gives the same answer. 'Is it big?' is an opinion, so people would answer differently.",
                    hint="Would two people always give the same answer?", need=2),
    "s7u04v5k7": mt("s7u04v5k7q", "M", O, "Match each animal to its vertebrate group.",
                    [("frog", "amphibian"), ("snake", "reptile"), ("seahorse", "fish"), ("bat", "mammal"), ("eagle", "bird")],
                    hint="Fish, amphibians, reptiles, birds and mammals.", reason="Classify by features: gills and fins (fish), moist skin (amphibians), scales (reptiles), feathers (birds), hair and milk (mammals).", skill="Application"),
}
