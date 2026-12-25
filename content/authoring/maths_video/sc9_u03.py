# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 3 Variation and Inheritance – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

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
                    [("Friedrich Miescher (1869)", "found a substance he called nuclein"), ("Phoebus Levene", "DNA's building blocks"), ("Avery, MacLeod and McCarty (1944)", "DNA, not protein, carries hereditary information"),
                     ("Watson and Crick (1953)", "the double helix structure")],
                    hint="The double helix came last.", reason="Understanding of DNA grew over almost 100 years."),
    "s9u03v1k6": ex("s9u03v1k6q", "H", O, "Watson and Crick's model of DNA relied on Rosalind Franklin's X-ray images. What does this show about how science develops?",
                    [("scientists build on each other's work / evidence", ["build|each other|work|evidence|other scientists"]), ("discoveries depend on earlier data, not one person alone", ["rely|depend|earlier|together|alone|team|share"])],
                    "It shows that science develops as people build on each other's work: Watson and Crick's model depended on evidence that Franklin had collected.",
                    hint="Could they have built their model without her images?", need=2),
    "s9u03v1k7": fill("s9u03v1k7q", O, "Which project mapped all human genes in 2003?", ["Human Genome Project", "the Human Genome Project", "genome project", "HGP", "Human Genome"],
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
    "s9u03v2k7": fill("s9u03v2k7q", "O3", "Name one nutrient that is vital in a pregnant mother's diet.", ["folic acid", "/\\b(?:folic|folate|iron\\b|calcium|protein|vitamin|iodine|minerals?\\b)/i"],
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
                      "150, 151, 152, 153, 154 cm: count the numbers in this group.", "Each group was 5 cm wide.", skill="Data", mis=[([value(4)], "154 − 150 is 4, but the group holds both ends.")]),
    "s9u03v3k6": mt("s9u03v3k6q", "M", O, "Match each characteristic to what causes it.",
                    [("natural eye colour", "genes: it is inherited"), ("a scar on your knee", "an injury: the environment"), ("the language you speak", "the people around you: the environment")],
                    hint="Which one was decided before you were born?", reason="Eye colour is inherited. A scar and a language come from what happens to you after you are born."),
    "s9u03v3k7": cloze("s9u03v3k7q", O, "Complete the conclusion about the height data.", "Height is {0} variation, because it can be any value in a range. It is caused by {1} genes and the environment.",
                       [["continuous"], ["both"]], "Blood group is discontinuous: only a few set groups.", "Height is continuous and is affected by both genes and environment (e.g. nutrition).",
                       mis=[(["discontinuous"], "Discontinuous data fall into a few separate groups. Can height also be 152.3 cm?")], skill="Data"),
}

# ---------------------------------------------------------------- 3.4 Natural selection
O = "O5"
AT["3.4"] = {"s9u03v4k1": 12.3, "s9u03v4k2": 25.8, "s9u03v4k3": 45.8, "s9u03v4k4": 61.3, "s9u03v4k5": 76.4, "s9u03v4k6": 91.5, "s9u03v4k7": 106.8}
QS["3.4"] = {
    "s9u03v4k1": mc("s9u03v4k1q", "M", O, "PREDICT: ten red and ten green paper worms are scattered on grass, and 'birds' hunt them. Which colour will survive better?",
                    ("green", "Yes – eight green worms survived, but only one red."), [("red", "Red stands out against green grass."), ("both the same", "Their colour against the grass makes a difference."),
                                                                                    ("neither", "Some green worms are hard to find.")],
                    hint="Which colour is camouflaged?", reason="Camouflage helps an individual survive.", skill="Prediction"),
    "s9u03v4k2": fill("s9u03v4k2q", O, "Eight of the ten green worms survived. What percentage of the green worms survived?", ["80%", value(80, "%", "percent", "per cent")],
                      "8 out of 10 as a percentage.", "8 ÷ 10 × 100 = 80%.", mis=[([value(8)], "That is the number. Convert 8 out of 10 into a percentage.")], skill="Data"),
    "s9u03v4k3": ex("s9u03v4k3q", "H", O, "In a real population, how would camouflage change the population over many generations?",
                    [("better-camouflaged individuals survive and breed", ["surviv|breed|reproduc"]), ("pass on their genes, so more of the population has that variation", ["genes|pass|offspring|more of|generation"])],
                    "The better-camouflaged individuals survive, breed and pass on their genes, so over many generations more of the population has that variation.",
                    hint="Who survives to have offspring?", need=2),
    "s9u03v4k4": cloze("s9u03v4k4q", O, "Complete the mouse example.", "Owls spot the {0} grey mice more easily at night, so the {1} grey mice survive and pass on their fur colour.",
                       [["light", "pale"], ["dark"]], "Which colour shows up at night?", "Dark mice survive and breed, so over generations almost all the mice become dark.",
                       mis=[(["dark"], "Dark fur is hard for an owl to see. Which mice do the owls find more easily?")], skill="Application"),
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
    "s9u03v5k4": fill("s9u03v5k4q", O, "Twenty rabbits on an island with no predators grow very quickly at first. Why? There is plenty of food and ______.", ["space", "room", "shelter", "water", "living space", "space to live", "a lot of space", "plenty of space"],
                      "When the island is full of rabbits, what has run out besides food?", "Plenty of food and space let the population grow quickly."),
    "s9u03v5k5": ex("s9u03v5k5q", "H", O, "The rabbit population levels off at about 460–470. Explain why it stops growing, and name this maximum number.",
                    [("food/space runs short, so not all can survive or breed", ["food|space|grass|compet|run out|limited"]), ("this is the carrying capacity", ["carrying capacity"])],
                    "As the population grows, food and space become limited, so not every rabbit can survive and breed. The population levels off at the island's carrying capacity.",
                    hint="What runs short as the rabbits multiply?", need=2, skill="Data"),
    "s9u03v5k6": fill("s9u03v5k6q", O, "Give one example of environmental variation.", ["hydrangea colour", "/^(?!(?:(?!\\bnot\\b|n['’]?t\\b).)*\\b(?:resist\\w*|natural\\w*|inherit\\w*|genes?|genetic|parents?|born|eyes?|blood)\\b)(?:(?!\\bnot\\b|n['’]?t\\b).)*(?:hydrangea|\\bmuscl|\\bcrops?\\b|\\bsun|\\bskin\\b(?! colou?r)|\\btan(?:ned|s)?\\b|\\bdiet|\\bnutrition|\\bsoil|\\bexercis|\\bscars?\\b|\\binjur|\\bbroken|\\blanguage|\\baccent|\\bweigh|\\bbody (?:mass|fat)|\\btattoo|\\bpierc|\\bdyed?\\b|\\bhair ?(?:length|cut|style|dye)|\\b(?:long|short) hair\\b|\\bplants? (?:height|grow)|\\bheight\\b.*\\b(?:food|diet)\\b)/i"],
                      "Something the surroundings change, not the genes.", "e.g. hydrangea colour, muscle size or crop height."),
    "s9u03v5k7": mc("s9u03v5k7q", "M", "O5", "Why did insecticide-treated bed nets become less effective at stopping mosquitoes?",
                    ("Resistant mosquitoes survived and bred.", "Yes – natural selection produced resistant mosquitoes."), [("The nets wore out.", "The insecticide itself stopped working against the mosquitoes."),
                                                                                                                ("Mosquitoes learned to avoid nets.", "The change is in their genes, not learnt behaviour."), ("There are no mosquitoes left.", "Malaria still kills more than half a million people a year.")],
                    hint="Think about natural selection.", reason="A few resistant mosquitoes survived, bred and passed on their genes.", skill="Reasoning"),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_31 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 3: Variation and Inheritance.',
          'Malaria, spread by mosquitoes, kills more than half a million people a year.',
          'Insecticide-treated bed nets protect sleepers, but they have become less effective over time. Why?',
          "By the end of this unit, you'll know.",
          'Inside the nucleus of every cell are chromosomes,',
          'carrying the genetic information that controls the cell.',
          'Each species has a set number: humans have 23 pairs, 46 in all, including one pair of sex chromosomes.',
          'Camels have 74, and fruit flies just 8!',
          'Each chromosome carries hundreds or thousands of genes.',
          'A gene is a section of DNA that controls a characteristic, or trait, such as eye colour.',
          'Genes can have different forms: one form may give a cat long fur, another short fur.',
          'Chromosomes are made of DNA and proteins.',
          'A DNA molecule has two strands twisted like a ladder: a double helix.',
          'When cells divide, the chromosomes are copied, so each new cell gets a complete set.',
          'Scientists found DNA long before they understood it.',
          'In 1869, Friedrich Miescher found a substance he called nuclein.',
          "Albrecht Kossel named DNA and RNA, and Phoebus Levene discovered DNA's building blocks.",
          'In 1944, Avery, MacLeod and McCarty showed that DNA, not protein, carries hereditary information.',
          'Then in 1953, James Watson and Francis Crick discovered the double helix structure.',
          "Their model relied on Rosalind Franklin's X-ray images: science develops as people build on each other's work.",
          'In 2003, the Human Genome Project mapped all human genes,',
          'helping to find genes behind disorders like cystic fibrosis.',
]

L1 = lambda a, b=None: " ".join(OLD_31[a:(b or a) + 1])
OLD["3.1"] = ("s9u03_3.1_body.mp3", "s9u03_3.1_body.srt")
VIDEOS["3.1"] = [
    SC("hook", "Why do bed nets stop working?",
       S(L1(4, 5), NOTE("Malaria kills more than <b>half a million</b> people a year.", 200, 180, 880, on="Malaria")),
       S(L1(6, 7), NOTE("Treated bed nets are becoming <b>less effective</b>. Why?", 200, 330, 880, color=YEL, on="effective"))),
    SC("idea", "Chromosomes, genes and DNA",
       S(L1(8, 9), ART("dz", dna_zoom(), 40, 140, 640), *[HIDE("dz", p) for p in ("z1", "chrom", "z2", "helix")], NOTE("Chromosomes carry <b>genetic information</b>.", 140, 470, 1000, color=BLUE, on="genetic", id="d1")),
       S(L1(10, 11), SHOW("dz", "z1", on="pairs"), SHOW("dz", "chrom", on="pairs"), OUT("d1", on="pairs"), NOTE("Humans: <b>23 pairs</b> · camels 74 · fruit flies 8", 140, 470, 1000, color=ORANGE, on="46", id="d2")),
       ASK("s9u03v1k1", "", "Humans have 23 pairs of chromosomes in each body cell. How many chromosomes is that?"),
       S(L1(12, 14), OUT("d2", at=0.1), NOTE("A <b>gene</b>: a section of DNA that controls a trait.", 140, 470, 1000, color=GREEN, at=0.6, id="d3")),
       ASK("s9u03v1k2", "", "Complete the sentence."),
       S(L1(15, 16), SHOW("dz", "z2", on="DNA"), SHOW("dz", "helix", on="helix"), OUT("d3", on="helix"), NOTE("Two strands twisted: a <b>double helix</b>", 140, 470, 1000, color=RED, on="helix", id="d4")),
       ASK("s9u03v1k3", "", "Match each word to its description."),
       S(L1(17), OUT("d4", at=0.1), NOTE("Cells divide: chromosomes are <b>copied</b> first.", 140, 470, 1000, color=BLUE, at=0.6)),
       ASK("s9u03v1k4", "", "When a cell divides, how does each new cell get a complete set of chromosomes?")),
    SC("life", "Discovering DNA",
       S(L1(18, 19), NOTE("1869 · <b>Miescher</b> finds 'nuclein'", 140, 140, 1000, color=GREY, id="h1")),
       S(L1(20), NOTE("<b>Kossel</b> names DNA · <b>Levene</b>: its building blocks", 140, 250, 1000, color=BLUE, on="Kossel", id="h2")),
       S(L1(21), NOTE("1944 · <b>Avery, MacLeod, McCarty</b>: DNA carries heredity", 140, 360, 1000, color=GREEN, on="1944", id="h3")),
       S(L1(22), NOTE("1953 · <b>Watson and Crick</b>: the double helix", 140, 470, 1000, color=RED, on="1953", id="h4")),
       ASK("s9u03v1k5", "", "Match each scientist or team to their discovery."),
       S(L1(23), *[OUT(f"h{i}", at=0.1) for i in (1, 2, 3, 4)], NOTE("Built on <b>Rosalind Franklin's</b> X-ray images", 140, 200, 1000, color=ORANGE, at=0.6, id="h5")),
       ASK("s9u03v1k6", "", "Watson and Crick's model of DNA relied on Rosalind Franklin's X-ray images. What does this show about how science develops?"),
       S(L1(24, 25), NOTE("2003 · the <b>Human Genome Project</b>", 140, 340, 1000, color=GREEN, on="Genome", id="h6")),
       ASK("s9u03v1k7", "", "Which project mapped all human genes in 2003?")),
]

OLD_32 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Every egg carries an X chromosome. A sperm carries either an X or a Y.',
          'We model this by tossing a coin 100 times: heads for an X sperm, tails for a Y sperm.',
          "Predict: how many of the 100 'babies' will be girls? Pause and decide.",
          'Watch. After 20 tosses, there are 11 girls and 9 boys.',
          'After 100 tosses, there are 48 girls and 52 boys: very close to half each.',
          'Explain what you saw. Half of all sperm carry an X and half carry a Y,',
          'so each baby has an equal chance of being XX, a girl, or XY, a boy.',
          'Small samples can be uneven, but with many tosses the result gets close to half and half.',
          "The father's sperm decides the sex. Pause and explain it in your own words.",
          'Inheritance is the passing of traits from parents to offspring.',
          'Sperm and egg cells have only 23 chromosomes each.',
          'At fertilisation their nuclei fuse, making a zygote with all 46 and a unique combination of DNA.',
          'One pair of chromosomes decides sex: females are XX and males are XY.',
          'Every egg carries an X, but a sperm can carry an X or a Y.',
          "So the father's sperm decides: X makes a girl, Y makes a boy, about fifty-fifty.",
          'The zygote divides into a ball of cells, which implants in the uterus wall.',
          "It's called an embryo until about nine weeks, then a fetus.",
          'If one zygote splits in two, we get identical twins; two separate eggs give non-identical twins.',
          'The fetus grows in the uterus for about 40 weeks.',
          'The placenta passes oxygen, nutrients and antibodies from the mother and takes away wastes.',
          'The umbilical cord connects them, and the amnion and its fluid cushion the fetus.',
          'Harmful substances also cross the placenta, especially in the first weeks, when organs form.',
          'A balanced diet with folic acid, iron and calcium is vital.',
          'Smoking, alcohol and drugs can cause birth defects, low birth weight or miscarriage.',
]

L2 = lambda a, b=None: " ".join(OLD_32[a:(b or a) + 1])
OLD["3.2"] = ("s9u03_3.2.mp3", "s9u03_3.2.srt")
VIDEOS["3.2"] = [
    SC("example", "Predict, watch, explain: tossing coins",
       S(L2(1, 2), ART("cb", coin_bars(), 40, 140, 620), *[HIDE("cb", p) for p in ("vg20", "vb20", "vg100", "vb100")], NOTE("Heads: X sperm · tails: Y sperm", R, 170, 540, color=GREY, id="c0")),
       S(L2(3), NOTE("How many of 100 'babies' are <b>girls</b>?", R, 330, 540, color=YEL, on="Predict", id="c1")),
       ASK("s9u03v2k1", "", "PREDICT: a coin is tossed 100 times – heads for an X sperm, tails for a Y sperm. How many girls?"),
       S(L2(4), PA("cb", "g20", GROW, 0.8, on="11"), SHOW("cb", "vg20", on="11"), PA("cb", "b20", GROW, 0.8, on="9"), SHOW("cb", "vb20", on="9")),
       S(L2(5), PA("cb", "g100", GROW, 1.0, on="48"), SHOW("cb", "vg100", on="48"), PA("cb", "b100", GROW, 1.0, on="52"), SHOW("cb", "vb100", on="52")),
       S(L2(6, 8), OUT("c0", at=0.1), OUT("c1", at=0.1), NOTE("Equal chance: <b>XX</b> or <b>XY</b>.", R, 170, 540, color=BLUE, at=0.6), NOTE("Many tosses → close to <b>half and half</b>.", R, 330, 540, color=GREEN, on="many")),
       S(L2(9)),
       ASK("s9u03v2k2", "", "Explain the coin result, and say which parent decides the sex of a baby.")),
    SC("idea", "Fertilisation and sex",
       S(L2(10, 11), NOTE("<b>Inheritance</b>: traits pass from parents to offspring.", 140, 470, 1000, color=GREEN, id="f0")),
       ASK("s9u03v2k3", "", "How many chromosomes are in a human egg cell?"),
       S(L2(12, 13), OUT("f0", at=0.1), ART("sx", sex_cells(), 40, 140, 640, at=0.5), *[HIDE("sx", p) for p in ("xx", "xy")], NOTE("Nuclei fuse: a <b>zygote</b> with 46", 140, 470, 1000, color=BLUE, on="zygote", id="f1")),
       S(L2(14, 15), PA("sx", "s1", SWIM, 1.4, on="X", fill="forwards"), SHOW("sx", "xx", on="girl"), PA("sx", "s2", SWIM, 1.4, on="Y", fill="forwards"), SHOW("sx", "xy", on="boy")),
       ASK("s9u03v2k4", "", "Complete the sentence about sex chromosomes."),
       S(L2(16, 18), OUT("sx", at=0.1), OUT("f1", at=0.1), NOTE("Zygote → embryo (to 9 weeks) → <b>fetus</b>", 140, 170, 1000, color=ORANGE, at=0.6, id="f2"),
         NOTE("One zygote splits: <b>identical</b> twins · two eggs: non-identical", 140, 310, 1000, color=GREY, on="twins", id="f3")),
       ASK("s9u03v2k5", "", "Match each word to its meaning.")),
    SC("idea", "Growing in the uterus",
       S(L2(19, 21), NOTE("<b>Placenta</b>: oxygen, nutrients in · wastes out", 140, 140, 1000, color=RED, id="u1"), NOTE("Umbilical cord · <b>amnion</b> fluid cushions", 140, 250, 1000, color=BLUE, on="umbilical", id="u2")),
       ASK("s9u03v2k6", "", "Match each structure to its job."),
       S(L2(22, 23), NOTE("Folic acid, <b>iron</b>, calcium are vital", 140, 360, 1000, color=GREEN, on="folic", id="u3")),
       S(L2(24), NOTE("Smoking, alcohol, drugs: <b>birth defects</b>", 140, 470, 1000, color=RED, on="Smoking", id="u4")),
       ASK("s9u03v2k7", "", "Name one nutrient that is vital in a pregnant mother's diet.")),
]

OLD_33 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Look around your class: unless there are identical twins, everyone looks different.',
          'Variation is the differences between members of the same species, like height, eye colour,',
          "earlobes or blood group. Some variation, like blood group, can't even be seen.",
          'Individuals of a species share almost the same DNA, but small differences in DNA cause variation.',
          'Each gamete carries a different half set of DNA, so every fertilised egg gets a new combination.',
          "That's inherited variation.",
          'Not all variation is genetic. Climate,',
          'nutrition and soil also matter: hydrangeas are blue in acidic soil and pink in alkaline soil,',
          "exercise builds muscles, and sunshine darkens skin. That's environmental variation.",
          'A class of thirty students measured their heights and grouped them into ranges of five centimetres.',
          'Most students are in the middle groups, between 150 and 159 centimetres.',
          'Only a few are very short or very tall.',
          'Pause and decide: is height an example of continuous or discontinuous variation, and is it caused by genes,',
          'the environment, or both?',
]

L3 = lambda a, b=None: " ".join(OLD_33[a:(b or a) + 1])
OLD["3.3"] = ("s9u03_3.3.mp3", "s9u03_3.3.srt")
VIDEOS["3.3"] = [
    SC("idea", "Variation",
       S(L3(1, 3), NOTE("<b>Variation</b>: differences within one species", 140, 150, 1000, color=BLUE, id="v1")),
       ASK("s9u03v3k1", "", "What do we call the differences between members of the same species?"),
       S(L3(4, 6), NOTE("Each gamete: a different half set → <b>inherited</b> variation", 140, 290, 1000, color=GREEN, on="gamete", id="v2")),
       ASK("s9u03v3k2", "", "Explain why every fertilised egg has a new combination of DNA."),
       S(L3(7, 9), NOTE("Soil, food, exercise, sun → <b>environmental</b> variation", 140, 430, 1000, color=ORANGE, on="environmental", id="v3")),
       ASK("s9u03v3k3", "", "Match each example of variation to its cause."),
       ASK("s9u03v3k4", "", "Hydrangea flower colour depending on the soil is an example of…")),
    SC("life", "Real data: heights in a class",
       S(L3(10), ART("hh", height_hist(), 40, 140, 600), NOTE("Ranges of <b>5 cm</b>", R, 170, 540, color=GREY, on="five", id="g1")),
       ASK("s9u03v3k5", "", "The class grouped their heights into ranges. How many centimetres wide was each range?"),
       S(L3(11, 12), *[PA("hh", f"b{i}", GROW, 0.8, on="Most") for i in range(1, 7)], NOTE("Most in the <b>middle</b>", R, 330, 540, color=BLUE, on="middle", id="g2")),
       ASK("s9u03v3k6", "", "Match each characteristic to what causes it."),
       S(L3(13, 14), NOTE("Continuous? Genes, environment, or both?", R, 470, 540, color=YEL, on="decide", id="g3")),
       ASK("s9u03v3k7", "", "Complete the conclusion about the height data.")),
]

OLD_34 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Ten red and ten green paper worms are scattered on grass.',
          'Students act as hungry birds and pick up as many worms as they can in one minute.',
          'Predict: which colour will survive better? Pause and decide.',
          'Watch. After 30 seconds, most of the red worms have been found, but only one green worm.',
          'After one minute, just one red worm is left, but eight green worms have survived.',
          'Explain what you saw.',
          "The green worms are camouflaged against the grass, so the 'birds' find them less easily.",
          'In a real population, the better-camouflaged individuals survive, breed and pass on their genes,',
          'so over many generations more of the population has that variation. Pause and explain it in your own words.',
          'A population of mice has light grey and dark grey fur.',
          'Owls hunt at night and spot the light mice more easily. Dark mice survive, breed and pass on their dark fur.',
          'Over generations, almost all the mice are dark. This is natural selection.',
          'Darwin based this theory on Galápagos finches, whose beaks suited different foods.',
          'Individuals vary, and more are born than can survive.',
          'Those with favourable variations survive and pass them on. Over time, new species can form.',
          'Natural selection can be fast in species that reproduce quickly.',
          'In a population of bacteria, one may carry a variation that resists an antibiotic.',
          "The antibiotic kills the rest, and the resistant ones multiply into 'super bugs'.",
          'Insecticides work the same way. A few mosquitoes have genes to resist them; they survive and breed,',
          'so over generations the insecticide on bed nets stops working. That answers our malaria question!',
          'New insecticides must be developed.',
]

L4 = lambda a, b=None: " ".join(OLD_34[a:(b or a) + 1])
OLD["3.4"] = ("s9u03_3.4.mp3", "s9u03_3.4.srt")
VIDEOS["3.4"] = [
    SC("example", "Predict, watch, explain: paper worms",
       S(L4(1, 2), ART("wm", worms(), 40, 140, 600), NOTE("10 red, 10 green worms on grass", R, 170, 540, color=GREY, id="w0")),
       S(L4(3), NOTE("Which colour survives <b>better</b>?", R, 330, 540, color=YEL, on="Predict", id="w1")),
       ASK("s9u03v4k1", "", "PREDICT: ten red and ten green paper worms are scattered on grass, and 'birds' hunt them. Which colour survives better?"),
       S(L4(4), *[PA("wm", f"r{i}", GONE, 0.3, at=0.3 + i * 0.35, fill="forwards") for i in range(1, 8)], PA("wm", "g1", GONE, 0.3, at=2.0, fill="forwards")),
       S(L4(5), *[PA("wm", f"r{i}", GONE, 0.3, at=0.3 + (i - 8) * 0.4, fill="forwards") for i in (8, 9)], PA("wm", "g2", GONE, 0.3, at=1.4, fill="forwards"),
         OUT("w0", at=0.1), OUT("w1", at=0.1), NOTE("1 red left · <b>8 green</b> survived", R, 170, 540, color=GREEN, at=0.6, id="w2")),
       ASK("s9u03v4k2", "", "Eight of the ten green worms survived. What percentage of the green worms survived?"),
       S(L4(6, 7), NOTE("Green worms are <b>camouflaged</b>.", R, 330, 540, color=LEAF, on="camouflaged", id="w3")),
       S(L4(8, 9), OUT("w2", at=0.1), OUT("w3", at=0.1), NOTE("Survivors breed and <b>pass on</b> their genes.", R, 170, 540, color=BLUE, at=0.6)),
       ASK("s9u03v4k3", "", "In a real population, how would camouflage change the population over many generations?")),
    SC("idea", "Natural selection",
       S(L4(10, 11), ART("mg", mice_gens(), 40, 140, 560), HIDE("mg", "p2"), HIDE("mg", "p3"), SHOW("mg", "p2", on="Dark")),
       S(L4(12), SHOW("mg", "p3", on="generations"), NOTE("This is <b>natural selection</b>.", 140, 480, 1000, color=GREEN, on="natural", id="n1")),
       ASK("s9u03v4k4", "", "Complete the mouse example."),
       S(L4(13, 15), OUT("mg", at=0.1), OUT("n1", at=0.1), NOTE("Darwin: Galápagos finches", 140, 140, 1000, color=GREY, at=0.6, id="n2"),
         NOTE("Variation · more born than survive · <b>favourable</b> traits passed on", 140, 260, 1000, color=BLUE, on="vary", id="n3")),
       ASK("s9u03v4k5", "", "Match each part of Darwin's theory to its meaning."),
       S(L4(16, 18), OUT("n2", at=0.1), OUT("n3", at=0.1), NOTE("Resistant bacteria → <b>'super bugs'</b>", 140, 140, 1000, color=RED, at=0.6, id="n4")),
       ASK("s9u03v4k6", "", "Bacteria that survive antibiotics and multiply are often given what nickname?"),
       S(L4(19, 21), NOTE("Resistant mosquitoes survive: <b>bed nets stop working</b>.", 140, 280, 1000, color=ORANGE, on="mosquitoes", id="n5")),
       ASK("s9u03v4k7", "", "Match each organism to the natural selection it shows.")),
]

OLD_35 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'A population is a group of one species living in the same habitat. It needs food, water and shelter.',
          'The largest population a habitat can support is its carrying capacity.',
          'If a species dies out completely, it becomes extinct.',
          'Environmental changes affect population size.',
          'Diseases, like rinderpest in African buffalo, kill many animals. Natural disasters,',
          'such as the asteroid that wiped out the dinosaurs, and weather hazards like droughts,',
          'fires and floods can all cause huge drops.',
          'Human activities do the most damage: deforestation and coral bleaching destroy habitats,',
          'overhunting and overfishing remove animals faster than they can reproduce, and pollution poisons land,',
          'water and air.',
          'Twenty rabbits are released on a small island with plenty of grass and no predators.',
          'Their numbers are counted each year.',
          'At first the population grows slowly, then very quickly, because there is plenty of food and space.',
          'After about five years, the numbers level off at around 460 to 470 rabbits.',
          'Pause and decide: why does the population stop growing, and what is this maximum number called?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: How many chromosomes are in a human egg cell? Pause the video now.',
          'Answer: 23.',
          'Question 2: Which parent decides the sex of a baby, and why? Pause the video now.',
          'Answer: The father: his sperm carries an X or a Y.',
          'Question 3: Give one example of environmental variation. Pause the video now.',
          'Answer: Hydrangea colour, muscle size or crop height.',
          'Question 4: Why did insecticide nets become less effective? Pause the video now.',
          'Answer: Resistant mosquitoes survived and bred.',
]

L5 = lambda a, b=None: " ".join(OLD_35[a:(b or a) + 1])
OLD["3.5"] = ("s9u03_3.5.mp3", "s9u03_3.5.srt")
VIDEOS["3.5"] = [
    SC("idea", "Populations",
       S(L5(1, 3), NOTE("<b>Carrying capacity</b>: the largest population a habitat supports", 140, 150, 1000, color=GREEN, id="p1"), NOTE("Dies out completely: <b>extinct</b>", 140, 290, 1000, color=RED, on="extinct", id="p2")),
       ASK("s9u03v5k1", "", "Complete the sentences."),
       S(L5(4, 7), OUT("p1", at=0.1), OUT("p2", at=0.1), NOTE("Disease · asteroids · droughts, fires, <b>floods</b>", 140, 150, 1000, color=ORANGE, at=0.6, id="p3")),
       ASK("s9u03v5k2", "", "Match each natural cause of population change to an example."),
       S(L5(8, 10), NOTE("Humans: habitat loss, <b>overfishing</b>, pollution", 140, 290, 1000, color=RED, on="Human", id="p4")),
       ASK("s9u03v5k3", "", "Match each human activity to its effect on populations.")),
    SC("life", "Real data: rabbits on an island",
       S(L5(11, 12), ART("rb", rabbits(), 40, 140, 620), HIDE("rb", "ln"), HIDE("rb", "cap"), NOTE("20 rabbits, plenty of grass, <b>no predators</b>", R, 170, 540, color=GREY, id="r1")),
       S(L5(13), SHOW("rb", "ln", dur=0.1, on="slowly"), DRAW("rb", "ln", 4.0, on="slowly")),
       ASK("s9u03v5k4", "", "Twenty rabbits on an island with no predators grow very quickly at first. Why?"),
       S(L5(14, 15), SHOW("rb", "cap", on="level"), NOTE("Levels off at about <b>460–470</b>", R, 330, 540, color=ORANGE, on="460")),
       ASK("s9u03v5k5", "", "The rabbit population levels off at about 460–470. Explain why it stops growing, and name this maximum.")),
    SC("summary", "Your turn to shine",
       S(L5(16), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L5(17), OUT("q0", at=0.1), NOTE('1. How many chromosomes are in a human egg cell?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L5(18), NOTE('23.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L5(19), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Which parent decides the sex of a baby, and why?', 200, 160, 880, color=YEL, id="q2", at=0.6), wait=3),
       S(L5(20), NOTE('The father: his sperm carries an X or a Y.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L5(21), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Give one example of environmental variation.', 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK('s9u03v5k6', "", 'Give one example of environmental variation.'),
       S(L5(22), NOTE('Hydrangea colour, muscle size or crop height.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L5(23), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why did insecticide nets become less effective?', 200, 160, 880, color=YEL, id="q4", at=0.6)),
       ASK('s9u03v5k7', "", 'Why did insecticide-treated bed nets become less effective?'),
       S(L5(24), NOTE('Resistant mosquitoes survived and bred.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
