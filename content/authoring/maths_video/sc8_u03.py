# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 3 Ecosystems – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 3.1 Ecosystems and habitats
AT["3.1"] = {"s8u03v1k1": 56.1, "s8u03v1k2": 103.4, "s8u03v1k3": 116.7, "s8u03v1k4": 147.5, "s8u03v1k5": 173.7, "s8u03v1k6": 227.2, "s8u03v1k7": 264.2}
QS["3.1"] = {
    "s8u03v1k1": mt("s8u03v1k1q", "M", "O1", "Match each word to its meaning.",
                    [("population", "one species living in an area"), ("community", "all the populations of different species in the same area"),
                     ("ecosystem", "the community plus its non-living factors, like light and water")],
                    hint="A herd of elephants is a population.", reason="Population ⊂ community ⊂ ecosystem."),
    "s8u03v1k2": mt("s8u03v1k2q", "M", "O1", "Match each type of ecosystem to its description.",
                    [("desert", "little rain, lots of sun and only a few producers"), ("grassland", "open, sunny and windy"), ("forest", "lots of rain and very varied life"), ("saltwater", "the oceans, including coral reefs")],
                    hint="Which one is driest?", reason="Different ecosystems have different non-living conditions."),
    "s8u03v1k3": mc("s8u03v1k3q", "M", "O2", "PREDICT: twelve woodlice are placed in a choice chamber with a dry, light side and a damp, dark side. Where will most be after ten minutes?",
                    ("on the damp, dark side", "Yes – ten of the twelve went there."), [("on the dry, light side", "Woodlice lose water easily, so dry places are bad for them."),
                                                                                       ("spread evenly on both sides", "They move to the side that suits them."), ("in the middle", "They crawl to one side.")],
                    hint="Where do you find woodlice in a garden?", reason="Woodlice survive best in damp, dark places, like under logs.", skill="Prediction"),
    "s8u03v1k4": ex("s8u03v1k4q", "H", "O2", "Explain why the woodlice moved to the damp, dark side.",
                    [("they lose water easily, so survive best where it is damp", ["water|damp|dry out|moist"]), ("dark helps them hide from predators", ["dark|light|hide|predator"])],
                    "Woodlice lose water easily through their body covering, so they survive best in damp places. Moving away from light also helps them hide from predators. This behaviour is an adaptation.",
                    hint="Think about water AND predators.", need=2),
    "s8u03v1k5": cloze("s8u03v1k5q", "O1", "Daisies per quadrat: full sun 14, part shade 8, under the trees 2. Complete the conclusion.",
                       "The non-living factor that most affects where daisies grow is {0}. We place many quadrats at {1} so the sample is fair and represents the whole field.",
                       [["light", "sunlight", "sun"], ["random"]], "Where were there most daisies?", "More light → more daisies; random quadrats avoid bias.", skill="Data"),
    "s8u03v1k6": fill("s8u03v1k6q", "O2", "Dolphins live in groups called pods and communicate with each other. Is this a physical or a behavioural adaptation?", ["behavioural", "behavioral", "behaviour", "behavior"],
                      "Is it a body feature, or something they do?", "Living in pods is something dolphins do, so it is a behavioural adaptation.", mis=[(["physical"], "Physical adaptations are body features, like blubber. Living in pods is behaviour.")]),
    "s8u03v1k7": cloze("s8u03v1k7q", "O2", "Complete the sentence about seed banks.", "Seeds are kept in the {0}, with low humidity, at about minus {1} degrees Celsius, so they will not start to {2}.",
                       [["dark"], ["20"], ["grow", "germinate"]], "Seeds need light, water and warmth to grow.", "Dark, dry and very cold conditions keep seeds dormant for many years."),
}

# ---------------------------------------------------------------- 3.2 Human impact on ecosystems
AT["3.2"] = {"s8u03v2k1": 11.2, "s8u03v2k2": 31.6, "s8u03v2k3": 81.7, "s8u03v2k4": 101.6, "s8u03v2k5": 158.3, "s8u03v2k6": 192.4, "s8u03v2k7": 249.5}
QS["3.2"] = {
    "s8u03v2k1": fill("s8u03v2k1q", "O3", "What is it called when forests are cut down for farms, logging and homes?", ["deforestation"],
                      "De- means 'removing'.", "Cutting down forests is deforestation."),
    "s8u03v2k2": ex("s8u03v2k2q", "H", "O3", "Bats eat banyan fruit and spread its seeds; owls and hawks eat bats. Explain how losing banyan trees could affect the whole ecosystem.",
                    [("bat numbers would fall (less food)", ["bat"]), ("so owls and hawks lose food too", ["owl|hawk|predator"])],
                    "Without banyan trees the bats lose their food, so bat numbers fall. Then the owls and hawks that eat bats have less food, so their numbers fall too.",
                    hint="Follow the food chain.", need=2),
    "s8u03v2k3": fill("s8u03v2k3q", "O3", "A non-native species that causes great harm to its new ecosystem is called…", ["invasive", "an invasive species", "invasive species"],
                      "It 'invades' the ecosystem.", "Harmful non-native species are invasive, like the Nile perch in Lake Victoria."),
    "s8u03v2k4": mt("s8u03v2k4q", "M", "O3", "Match each example to the human impact.",
                    [("overfishing", "overexploitation"), ("roads splitting a forest into pieces", "habitat fragmentation"), ("the Nile perch in Lake Victoria", "an invasive species"),
                     ("wolves returned to Yellowstone", "re-introduction, helping recovery")],
                    hint="Which one is good news?", reason="Humans can harm ecosystems – and help them recover.", skill="Application"),
    "s8u03v2k5": mc("s8u03v2k5q", "M", "O4", "PREDICT: two jars of the same pond water stand in sunlight for two weeks. A few drops of fertiliser are added to one. What will happen?",
                    ("The jar with fertiliser will turn green with algae.", "Yes – fertiliser feeds the algae."), [("Both jars will stay clear.", "Fertiliser contains nutrients that help algae grow."),
                                                                                                 ("The jar without fertiliser will turn green.", "Only the jar with extra nutrients grows lots of algae."), ("The fertiliser will kill everything at once.", "It makes algae grow fast.")],
                    hint="What is fertiliser for?", reason="Nutrients from fertiliser cause an algal bloom.", skill="Prediction"),
    "s8u03v2k6": cloze("s8u03v2k6q", "O4", "Complete what happens when fertiliser reaches a lake.",
                       "Algae grow very fast and block the {0}. When the algae die, bacteria that decompose them use up the {1} in the water, so the fish {2}.",
                       [["light", "sunlight"], ["oxygen"], ["die"]], "What do fish need from the water?", "Fertiliser → algal bloom → light blocked → decomposers use up oxygen → fish die."),
    "s8u03v2k7": mt("s8u03v2k7q", "M", "O4", "Match each word to its meaning.",
                    [("bioaccumulation", "a toxic substance slowly builds up inside an organism"), ("biomagnification", "the substance gets more concentrated along a food chain"),
                     ("mercury", "a toxic metal that cannot be broken down or excreted")],
                    hint="Bio-magnification: it gets bigger up the chain.", reason="Top predators have the most mercury because of biomagnification."),
}
