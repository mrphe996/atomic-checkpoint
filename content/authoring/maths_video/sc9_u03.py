# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 3 Variation and Inheritance – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 3.1 Chromosomes, genes and DNA
O = "O1"
AT["3.1"] = {"s9u03v1k1": 47.8, "s9u03v1k2": 63.6, "s9u03v1k3": 71.4, "s9u03v1k4": 77.3, "s9u03v1k5": 104.1, "s9u03v1k6": 111.9, "s9u03v1k7": 119.8}
QS["3.1"] = {
    "s9u03v1k1": fill("s9u03v1k1q", O, "Humans have 23 pairs of chromosomes in each body cell. How many chromosomes is that in total?", [value(46, "chromosomes")],
                      "A pair is two.", "23 × 2 = 46 chromosomes.", mis=[([value(23)], "That is the number of pairs. Each pair has two chromosomes.")], skill="Application"),
    "s9u03v1k2": cloze("s9u03v1k2q", O, "Complete the sentence.", "A gene is a section of {0} that controls a {1}, or trait, such as eye colour.",
                       [["DNA"], ["characteristic", "feature"]], "Genes are found on chromosomes.", "A gene is a section of DNA that controls a characteristic."),
    "s9u03v1k3": mt("s9u03v1k3q", "M", O, "Match each word to its description.",
                    [("chromosome", "made of DNA and proteins, found in the nucleus"), ("gene", "a section of DNA that controls one trait"), ("double helix", "two strands twisted like a ladder")],
                    hint="Chromosome > gene > DNA.", reason="Chromosomes carry genes; genes are sections of DNA."),
    "s9u03v1k4": mc("s9u03v1k4q", "M", O, "When a cell divides, how does each new cell get a complete set of chromosomes?",
                    ("The chromosomes are copied before the cell divides.", "Yes – then each new cell gets a full set."), [("Each new cell gets half the chromosomes.", "Body cells keep the full number; only sex cells have half."),
                                                                                                                   ("New chromosomes are made from food.", "They are copied from the existing ones."), ("The cell does not need chromosomes.", "Chromosomes carry the instructions every cell needs.")],
                    hint="Think about copying.", reason="Chromosomes are copied, so each new cell gets a complete set.", skill="Reasoning"),
    "s9u03v1k5": mt("s9u03v1k5q", "M", O, "Match each scientist or team to their discovery.",
                    [("Friedrich Miescher (1869)", "found a substance he called nuclein"), ("Avery, MacLeod and McCarty (1944)", "DNA, not protein, carries hereditary information"),
                     ("Watson and Crick (1953)", "the double helix structure"), ("Rosalind Franklin", "X-ray images of DNA")],
                    hint="The double helix came last.", reason="Understanding of DNA grew over almost 100 years."),
    "s9u03v1k6": ex("s9u03v1k6q", "H", O, "Watson and Crick's model of DNA relied on Rosalind Franklin's X-ray images. What does this show about how science develops?",
                    [("scientists build on each other's work / evidence", ["build|each other|work|evidence|other scientists"]), ("discoveries depend on earlier data, not one person alone", ["rely|depend|earlier|together|alone|team|share"])],
                    "It shows that science develops as people build on each other's work: Watson and Crick's model depended on evidence that Franklin had collected.",
                    hint="Could they have built their model without her images?", need=2),
    "s9u03v1k7": fill("s9u03v1k7q", O, "Which project mapped all human genes in 2003?", ["Human Genome Project", "the Human Genome Project", "genome project"],
                      "Genome = all the genes of an organism.", "The Human Genome Project helped find genes behind disorders such as cystic fibrosis."),
}

# ---------------------------------------------------------------- 3.2 Inheritance and fetal development
AT["3.2"] = {"s9u03v2k1": 14.1, "s9u03v2k2": 44.8, "s9u03v2k3": 59.0, "s9u03v2k4": 73.1, "s9u03v2k5": 88.8, "s9u03v2k6": 103.5, "s9u03v2k7": 119.2}
QS["3.2"] = {
    "s9u03v2k1": mc("s9u03v2k1q", "M", "O2", "PREDICT: a coin is tossed 100 times – heads for an X sperm, tails for a Y sperm. About how many of the 100 'babies' will be girls?",
                    ("about 50", "Yes – the result was 48 girls and 52 boys."), [("about 25", "Half of all sperm carry an X."), ("about 75", "X and Y sperm are equally likely."),
                                                                               ("all 100", "Tails (Y sperm) give boys.")],
                    hint="Heads and tails are equally likely.", reason="Each baby has an equal chance of being XX or XY.", skill="Prediction"),
    "s9u03v2k2": ex("s9u03v2k2q", "H", "O2", "Explain the coin result, and say which parent decides the sex of a baby.",
                    [("half the sperm carry X, half carry Y, so about half and half", ["half|50|equal|x and y|x or y"]), ("the father's sperm decides (every egg carries X)", ["father|sperm|dad"])],
                    "Half of all sperm carry an X and half carry a Y, so each baby has an equal chance of being XX or XY. Every egg carries an X, so the father's sperm decides the sex.",
                    hint="What does every egg carry?", need=2),
    "s9u03v2k3": fill("s9u03v2k3q", "O2", "How many chromosomes are in a human egg cell?", [value(23, "chromosomes")],
                      "Sex cells have half the usual number.", "23 – half of 46, so the zygote gets 46 at fertilisation.", mis=[([value(46)], "Body cells have 46; sex cells have half.")], skill="Application"),
    "s9u03v2k4": cloze("s9u03v2k4q", "O2", "Complete the sentence about sex chromosomes.", "Females are {0} and males are {1}.",
                       [["XX"], ["XY"]], "One sex has two of the same.", "Female XX, male XY."),
    "s9u03v2k5": mt("s9u03v2k5q", "M", "O3", "Match each word to its meaning.",
                    [("identical twins", "one zygote splits in two"), ("non-identical twins", "two separate eggs are fertilised"), ("embryo", "the name until about nine weeks"), ("fetus", "the name after about nine weeks")],
                    hint="Identical twins share the same DNA.", reason="The zygote → ball of cells → embryo → fetus."),
    "s9u03v2k6": mt("s9u03v2k6q", "M", "O3", "Match each structure to its job.",
                    [("placenta", "passes oxygen, nutrients and antibodies to the fetus"), ("umbilical cord", "connects the fetus to the placenta"), ("amniotic fluid", "cushions the fetus")],
                    hint="Which one also takes away wastes?", reason="Harmful substances can cross the placenta too."),
    "s9u03v2k7": fill("s9u03v2k7q", "O3", "Name one nutrient that is vital in a pregnant mother's diet.", ["folic acid", "/folic|iron|calcium/i"],
                      "One helps the baby's nervous system; one makes blood; one builds bones.", "Folic acid, iron and calcium are vital during pregnancy."),
}

# ---------------------------------------------------------------- 3.3 What is variation?
O = "O4"
AT["3.3"] = {"s9u03v3k1": 12.0, "s9u03v3k2": 28.6, "s9u03v3k3": 43.0, "s9u03v3k4": 45.3, "s9u03v3k5": 58.3, "s9u03v3k6": 61.4, "s9u03v3k7": 70.7}
QS["3.3"] = {
    "s9u03v3k1": fill("s9u03v3k1q", O, "What do we call the differences between members of the same species?", ["variation"],
                      "Height, eye colour, earlobes, blood group…", "Differences within a species are variation."),
    "s9u03v3k2": ex("s9u03v3k2q", "H", O, "Explain why every fertilised egg has a new combination of DNA.",
                    [("each gamete carries a different half set of DNA", ["half|gamete|sperm|egg"]), ("so combining them gives a new mix every time", ["combin|mix|new|different"])],
                    "Each gamete (sperm or egg) carries a different half set of DNA, so when two combine at fertilisation, the result is a new combination every time.",
                    hint="Each parent gives half.", need=2),
    "s9u03v3k3": mt("s9u03v3k3q", "M", O, "Match each example of variation to its cause.",
                    [("blue hydrangea flowers", "acidic soil"), ("bigger muscles", "exercise"), ("darker skin", "sunshine"), ("blood group", "genes only")],
                    hint="Only one is not affected by the environment.", reason="Climate, nutrition and soil cause environmental variation."),
    "s9u03v3k4": mc("s9u03v3k4q", "M", O, "Hydrangea flower colour depending on the soil is an example of…",
                    ("environmental variation", "Yes – the soil, not the genes, changes the colour."), [("inherited variation", "The same plant changes colour in different soils."),
                                                                                                     ("no variation", "The colours are different, so there is variation."), ("a new species", "It is the same species.")],
                    hint="What changes the colour?", reason="Soil is part of the environment.", skill="Application"),
    "s9u03v3k5": fill("s9u03v3k5q", O, "The class grouped their heights into ranges. How many centimetres wide was each group?", [value(5, "cm", "centimetres")],
                      "e.g. 150 to 154 cm.", "Each group was 5 cm wide.", skill="Data"),
    "s9u03v3k6": mt("s9u03v3k6q", "M", O, "Match each characteristic to what causes it.",
                    [("natural eye colour", "genes (inherited)"), ("muscles built by training", "the environment"), ("height", "both genes and the environment")],
                    hint="Can training change your eye colour?", reason="Some variation is inherited, some environmental, and some both."),
    "s9u03v3k7": cloze("s9u03v3k7q", O, "Complete the conclusion about the height data.", "Height is {0} variation, because it can be any value in a range. It is caused by {1} genes and the environment.",
                       [["continuous"], ["both"]], "Blood group is discontinuous: only a few set groups.", "Height is continuous and is affected by both genes and environment (e.g. nutrition).",
                       mis=[(["discontinuous"], "Height can be any value, like 152.3 cm, so it is continuous.")], skill="Data"),
}

# ---------------------------------------------------------------- 3.4 Natural selection
O = "O5"
AT["3.4"] = {"s9u03v4k1": 12.3, "s9u03v4k2": 25.8, "s9u03v4k3": 45.8, "s9u03v4k4": 61.3, "s9u03v4k5": 76.4, "s9u03v4k6": 91.5, "s9u03v4k7": 106.8}
QS["3.4"] = {
    "s9u03v4k1": mc("s9u03v4k1q", "M", O, "PREDICT: ten red and ten green paper worms are scattered on grass, and 'birds' hunt them. Which colour will survive better?",
                    ("green", "Yes – eight green worms survived, but only one red."), [("red", "Red stands out against green grass."), ("both the same", "Their colour against the grass makes a difference."),
                                                                                    ("neither", "Some green worms are hard to find.")],
                    hint="Which colour is camouflaged?", reason="Camouflage helps an individual survive.", skill="Prediction"),
    "s9u03v4k2": fill("s9u03v4k2q", O, "Eight of the ten green worms survived. What percentage of the green worms survived?", [value(80, "%", "percent", "per cent")],
                      "8 out of 10 as a percentage.", "8 ÷ 10 × 100 = 80%.", mis=[([value(8)], "That is the number. Convert 8 out of 10 into a percentage.")], skill="Data"),
    "s9u03v4k3": ex("s9u03v4k3q", "H", O, "In a real population, how would camouflage change the population over many generations?",
                    [("better-camouflaged individuals survive and breed", ["surviv|breed|reproduc"]), ("pass on their genes, so more of the population has that variation", ["genes|pass|offspring|more of|generation"])],
                    "The better-camouflaged individuals survive, breed and pass on their genes, so over many generations more of the population has that variation.",
                    hint="Who survives to have offspring?", need=2),
    "s9u03v4k4": cloze("s9u03v4k4q", O, "Complete the mouse example.", "Owls spot the {0} grey mice more easily at night, so the {1} grey mice survive and pass on their fur colour.",
                       [["light", "pale"], ["dark"]], "Which colour shows up at night?", "Dark mice survive and breed, so over generations almost all the mice become dark.",
                       mis=[(["dark"], "The owls find the LIGHT mice more easily.")], skill="Application"),
    "s9u03v4k5": mt("s9u03v4k5q", "M", O, "Match each part of Darwin's theory to its meaning.",
                    [("individuals vary", "members of a species are not all the same"), ("more are born than can survive", "there is competition for food and space"),
                     ("favourable variations", "those individuals survive and pass them on"), ("over a very long time", "new species can form")],
                    hint="Darwin studied Galápagos finches.", reason="Variation + competition + survival of the best suited = natural selection."),
    "s9u03v4k6": fill("s9u03v4k6q", O, "Bacteria that survive antibiotics and multiply are often given what nickname?", ["super bugs", "superbugs", "superbug", "super bug"],
                      "Super …", "Resistant bacteria are called 'super bugs'."),
    "s9u03v4k7": mt("s9u03v4k7q", "M", O, "Match each organism to the natural selection it shows.",
                    [("bacteria", "resistance to antibiotics"), ("mosquitoes", "resistance to insecticides"), ("Galápagos finches", "beaks suited to different foods")],
                    hint="Which ones reproduce very quickly?", reason="That is why insecticide-treated bed nets became less effective."),
}

# ---------------------------------------------------------------- 3.5 Populations and environment
O = "O6"
AT["3.5"] = {"s9u03v5k1": 10.4, "s9u03v5k2": 31.4, "s9u03v5k3": 45.5, "s9u03v5k4": 62.2, "s9u03v5k5": 75.7, "s9u03v5k6": 107.8, "s9u03v5k7": 119.1}
QS["3.5"] = {
    "s9u03v5k1": cloze("s9u03v5k1q", O, "Complete the sentences.", "The largest population a habitat can support is its {0}. If a species dies out completely, it becomes {1}.",
                       [["carrying capacity"], ["extinct"]], "It 'carries' as many as it can.", "Carrying capacity = the maximum population; extinct = gone for ever."),
    "s9u03v5k2": mt("s9u03v5k2q", "M", O, "Match each natural cause of population change to an example.",
                    [("disease", "rinderpest in African buffalo"), ("a natural disaster", "the asteroid that wiped out the dinosaurs"), ("weather hazards", "droughts, fires and floods")],
                    hint="Rinderpest is a disease.", reason="Environmental changes can cause huge drops in population."),
    "s9u03v5k3": mt("s9u03v5k3q", "M", O, "Match each human activity to its effect on populations.",
                    [("deforestation and coral bleaching", "destroy habitats"), ("overhunting and overfishing", "remove animals faster than they can reproduce"), ("pollution", "poisons land, water and air")],
                    hint="Human activities do the most damage.", reason="Humans affect populations in many ways."),
    "s9u03v5k4": fill("s9u03v5k4q", O, "Twenty rabbits on an island with no predators grow very quickly at first. Why? There is plenty of food and ______.", ["space", "room", "shelter"],
                      "What else does a population need?", "Plenty of food and space let the population grow quickly."),
    "s9u03v5k5": ex("s9u03v5k5q", "H", O, "The rabbit population levels off at about 460–470. Explain why it stops growing, and name this maximum number.",
                    [("food/space runs short, so not all can survive or breed", ["food|space|grass|compet|run out|limited"]), ("this is the carrying capacity", ["carrying capacity"])],
                    "As the population grows, food and space become limited, so not every rabbit can survive and breed. The population levels off at the island's carrying capacity.",
                    hint="What runs short as the rabbits multiply?", need=2, skill="Data"),
    "s9u03v5k6": fill("s9u03v5k6q", O, "Give one example of environmental variation.", ["hydrangea colour", "/hydrangea|muscle|crop|sun|skin|tan|diet|nutrition|soil|exercise/i"],
                      "Something the surroundings change, not the genes.", "e.g. hydrangea colour, muscle size or crop height."),
    "s9u03v5k7": mc("s9u03v5k7q", "M", "O5", "Why did insecticide-treated bed nets become less effective at stopping mosquitoes?",
                    ("Resistant mosquitoes survived and bred.", "Yes – natural selection produced resistant mosquitoes."), [("The nets wore out.", "The insecticide itself stopped working against the mosquitoes."),
                                                                                                                ("Mosquitoes learned to avoid nets.", "The change is in their genes, not learnt behaviour."), ("There are no mosquitoes left.", "Malaria still kills more than half a million people a year.")],
                    hint="Think about natural selection.", reason="A few resistant mosquitoes survived, bred and passed on their genes.", skill="Reasoning"),
}
