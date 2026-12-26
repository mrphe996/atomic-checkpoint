# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 13 Earth and climate change – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 13.1 Movement of tectonic plates
O = "O1"
AT["13.1"] = {"s9u13v1k1": 27.9, "s9u13v1k2": 40.9, "s9u13v1k3": 63.5, "s9u13v1k4": 75.9, "s9u13v1k5": 89.1, "s9u13v1k6": 98.0, "s9u13v1k7": 102.3}
QS["13.1"] = {
    "s9u13v1k1": mt("s9u13v1k1q", "M", O, "Match each time to what is happening to our planet.",
                    [("over millions of years", "the surface changed as tectonic plates moved"), ("today", "the climate is changing fast"), ("rising seas", "eat away coastlines")],
                    hint="Plates move very slowly.", reason="This unit links moving plates with today's climate change."),
    "s9u13v1k2": mc("s9u13v1k2q", "M", O, "PREDICT: the beaker is heated under one side only. Which way round will the purple colour go?",
                    ("Up above the flame, across the top, then down the far side.", "Let's watch and see."), [("Along the bottom, up the far side, then back across the top.", "That is the wrong way round. The water above the flame gets warm first."),
                                                                                                                ("Both ways round at the same time.", "Only one side is heated, so the water moves round one way."), ("It will not move: it stays at the bottom.", "Heated water moves, and it carries the purple colour with it.")],
                    hint="Does warm water rise or sink?", reason="The water above the flame gets warm, becomes less dense and rises, so the loop starts upwards on that side.", skill="Prediction"),
    "s9u13v1k3": cloze("s9u13v1k3q", O, "Complete the sentences.", "Heated water expands, becomes less {0} and rises. At the top it cools and {1}.",
                       [["dense"], ["sinks", "falls"]], "Density changes with temperature.", "Warm water is less dense and rises; cooler water is denser and sinks."),
    "s9u13v1k4": ex("s9u13v1k4q", "H", O, "Explain the loop you saw, and link it to tectonic plates.",
                    [("heated water is less dense and rises, then cools and sinks", ["rise|less dense|expand"]), ("this loop is a convection current", ["convection|loop"]),
                     ("hot rock in the mantle moves like this and carries the plates", ["mantle|plate|carr|drag"])],
                    "Heated water expands, becomes less dense and rises; at the top it cools, becomes denser and sinks, making a loop called a convection current. Hot rock in the mantle moves in the same way, very slowly, carrying the tectonic plates with it.",
                    hint="Rise, cool, sink… then the mantle.", need=2),
    "s9u13v1k5": fill("s9u13v1k5q", O, "Tectonic plates are moved by convection currents in the…", ["mantle", "the mantle", "Earth's mantle", "the Earth's mantle", "mantle of the Earth", "upper mantle"],
                      "The layer below the crust.", "Convection currents in the mantle drag the plates along."),
    "s9u13v1k6": fill("s9u13v1k6q", O, "Where plates push together, rocks fold upwards into fold…", ["mountains", "mountain", "high mountains", "mountain ranges"],
                      "The Himalayas are an example.", "Plates pushing together make fold mountains."),
    "s9u13v1k7": mt("s9u13v1k7q", "M", O, "Match each plate boundary to what forms there.",
                    [("plates push together", "fold mountains"), ("plates pull apart or slide under", "volcanoes"), ("plates suddenly slip past each other", "earthquakes")],
                    hint="Pushing, pulling, slipping.", reason="Different movements at plate boundaries make different landforms."),
}

# ---------------------------------------------------------------- 13.2 Evidence for tectonic plates
O = "O2"
AT["13.2"] = {"s9u13v2k1": 7.9, "s9u13v2k2": 13.1, "s9u13v2k3": 21.9, "s9u13v2k4": 28.9, "s9u13v2k5": 34.2, "s9u13v2k6": 42.6, "s9u13v2k7": 48.1}
QS["13.2"] = {
    "s9u13v2k1": fill("s9u13v2k1q", O, "The coasts of South America and Africa fit together like…", ["jigsaw pieces", "jigsaw", "a jigsaw", "puzzle pieces", "puzzle", "a puzzle", "/\\b(?:jig\\s?saws?|puzzles?)\\b/i"],
                      "A picture cut into pieces.", "The coastlines fit together like jigsaw pieces."),
    "s9u13v2k2": cloze("s9u13v2k2q", O, "Complete the sentence.", "Scientists suggested there was once a single giant {0} that broke {1}.",
                       [["continent", "supercontinent"], ["apart", "up"]], "One huge piece of land…", "One giant continent broke apart."),
    "s9u13v2k3": mc("s9u13v2k3q", "M", O, "Where do volcanoes and earthquakes mainly occur?",
                    ("along plate boundaries", "Yes – such as the Pacific Ring of Fire."), [("in the middle of plates", "Most are where plates meet."),
                                                                                            ("only near the North Pole", "They follow plate boundaries."), ("randomly all over the Earth", "There is a clear pattern.")],
                    hint="Where do plates move against each other?", reason="Volcanoes and earthquakes mark plate boundaries."),
    "s9u13v2k4": fill("s9u13v2k4q", O, "Identical Mesosaurus fossils are found in South America and in which other continent?", ["Africa"],
                      "The continent whose coast fits South America's.", "Mesosaurus fossils are found in South America and Africa."),
    "s9u13v2k5": ex("s9u13v2k5q", "H", O, "Explain how Mesosaurus fossils show that the continents were once joined.",
                    [("Mesosaurus was a freshwater reptile that couldn't swim across an ocean", ["freshwater|couldn't swim|could not swim|ocean"]),
                     ("the same fossils on both continents, so the lands were once joined", ["both|same|identical|joined"])],
                    "Mesosaurus was a freshwater reptile, so it couldn't have swum across an ocean. Finding the same fossils in both South America and Africa means the lands must once have been joined.",
                    hint="Could it swim across salt water?", need=2),
    "s9u13v2k6": mt("s9u13v2k6q", "M", O, "Match each part of the Mid-Atlantic Ridge evidence.",
                    [("rising magma at the ridge", "cools into new rock"), ("the new rock", "records Earth's magnetic field"), ("Earth's magnetic field", "has flipped many times")],
                    hint="Rock remembers the field when it cools.", reason="The rock keeps a record of the magnetic field."),
    "s9u13v2k7": mt("s9u13v2k7q", "M", O, "Match each piece of evidence to what it shows.",
                    [("fitting coastlines", "the continents were once one piece"), ("volcanoes along plate boundaries", "plates are moving there"), ("matching magnetic stripes", "the plates are moving apart")],
                    hint="Each clue points to moving plates.", reason="Several kinds of evidence support plate movement.", skill="Evidence"),
}

# ---------------------------------------------------------------- 13.3 The carbon cycle
O = "O3"
AT["13.3"] = {"s9u13v3k1": 3.0, "s9u13v3k2": 6.0, "s9u13v3k3": 7.8, "s9u13v3k4": 11.2, "s9u13v3k5": 15.0, "s9u13v3k6": 22.9, "s9u13v3k7": 26.9}
QS["13.3"] = {
    "s9u13v3k1": fill("s9u13v3k1q", O, "Carbon moves around the Earth in the carbon…", ["cycle"],
                      "It goes round and round.", "Carbon goes from the air into living things and back again."),
    "s9u13v3k2": fill("s9u13v3k2q", O, "Plants take in carbon dioxide for which process?", ["photosynthesis", "to make food by photosynthesis"],
                      "It uses light to make food.", "Plants take in carbon dioxide for photosynthesis."),
    "s9u13v3k3": mc("s9u13v3k3q", "M", O, "How do animals get carbon?",
                    ("by feeding", "Yes – they eat plants or other animals."), [("by photosynthesis", "Only plants and algae photosynthesise."),
                                                                                ("by breathing in oxygen", "Oxygen has no carbon."), ("from sunlight", "Light carries no carbon.")],
                    hint="What do animals do to get food?", reason="Animals take in carbon compounds when they feed."),
    "s9u13v3k4": fill("s9u13v3k4q", O, "All living things release carbon dioxide by…", ["respiration", "respiring", "/^\\s*(?:it is )?(?:by |through )?(?:the process of )?(?:(?:aerobic|anaerobic|cell|cellular)\\s+)?respiration(?:\\s+in (?:their |the )?cells)?\\s*\\.?\\s*$/i"],
                      "It happens in every living cell.", "Respiration releases carbon dioxide."),
    "s9u13v3k5": mt("s9u13v3k5q", "M", O, "Match each process to what it does with carbon.",
                    [("photosynthesis", "takes carbon dioxide out of the air"), ("respiration", "releases carbon dioxide"), ("decomposers", "release carbon from dead organisms")],
                    hint="Only one of these removes carbon dioxide.", reason="Carbon moves in and out of the air in the cycle."),
    "s9u13v3k6": mc("s9u13v3k6q", "M", O, "Burning fossil fuels is called…",
                    ("combustion", "Yes."), [("respiration", "That happens in living cells."), ("photosynthesis", "That takes in carbon dioxide."), ("decomposition", "That is the breakdown of dead organisms.")],
                    hint="Another word for burning.", reason="Combustion releases the carbon stored in fossil fuels."),
    "s9u13v3k7": mt("s9u13v3k7q", "M", O, "Match each term to its meaning.",
                    [("fossil fuels", "dead organisms that were not decomposed"), ("combustion", "burning, which releases stored carbon"), ("human activity", "adds carbon faster than the cycle can remove it")],
                    hint="Fossil fuels were once living.", reason="Humans are upsetting the balance of the carbon cycle."),
}

# ---------------------------------------------------------------- 13.4 What is climate change?
O = "O4"
AT["13.4"] = {"s9u13v4k1": 13.9, "s9u13v4k2": 22.5, "s9u13v4k3": 30.8, "s9u13v4k4": 39.8, "s9u13v4k5": 63.9, "s9u13v4k6": 71.5, "s9u13v4k7": 96.3, "s9u13v4k8": 111.4}
QS["13.4"] = {
    "s9u13v4k1": mc("s9u13v4k1q", "M", O, "In the past, how did asteroid impacts change the climate?",
                    ("The dust they threw up blocked sunlight.", "Yes – less sunlight cooled the Earth."), [("They added more sunlight.", "Dust blocks light."),
                                                                                                         ("They melted all the ice.", "The dust cooled the planet."), ("They had no effect.", "They changed the climate a lot.")],
                    hint="Think about the dust.", reason="Dust blocked sunlight and changed the climate."),
    "s9u13v4k2": cloze("s9u13v4k2q", O, "Complete the sentence.", "Records since {0} show the planet is {1}.",
                       [["1880"], ["warming", "getting warmer", "heating up"]], "The record starts in the 1800s.", "Records since 1880 show the planet is warming."),
    "s9u13v4k3": ms("s9u13v4k3q", "M", O, "Select ALL the changes scientists predict.",
                    ["more severe storms", "more droughts", "more floods"],
                    [("fewer storms", "Storms are expected to get worse."), ("no change in rainfall", "Rainfall patterns are changing.")],
                    reason="Scientists predict more severe storms, droughts and floods."),
    "s9u13v4k4": fill("s9u13v4k4q", O, "Sea levels rise because warmer water expands and ice sheets…", ["melt", "melting", "/^\\s*(?:(?:they|it|ice sheets)\\s+)?(?:(?:are|is|will)\\s+)?melt(?:s|ed|ing)?(?:\\s+(?:away|too|quickly|faster|into the (?:sea|ocean)s?))?\\s*\\.?\\s*$/i"],
                      "What happens to ice when it warms?", "Warmer oceans expand and ice sheets melt."),
    "s9u13v4k5": fill("s9u13v4k5q", O, "In 2024, how many degrees Celsius above the 1951–1980 average was the planet?", [value(1.28, "°C", "degrees", "C"), value(1.3, "°C", "degrees", "C"), "/^\\s*(?:(?:it was|about)\\s+)*1[.,](?:28|3)\\s*(?:°|degrees?)\\s*(?:c|celsius)?(?:\\s+(?:above|warmer|higher)\\b.*)?\\s*\\.?\\s*$/i"],
                      "The guide said it a moment ago: between 1 and 1.5 degrees.", "1.28 °C above the 1951–1980 average.", skill="Data"),
    "s9u13v4k6": ex("s9u13v4k6q", "H", O, "How has the rate of warming changed since 1980, and what is the main cause?",
                    [("warming has got faster since 1980", ["faster|quicker|increas|speed"]), ("caused by human activity / burning fossil fuels upsetting the carbon cycle", ["human|fossil|burn|carbon"])],
                    "Since 1980 the planet has warmed much faster than the long-term rate. The main cause is human activity, such as burning fossil fuels, which upsets the carbon cycle.",
                    hint="Look at the slope of the data since 1980.", need=2, skill="Data"),
    "s9u13v4k7": mt("s9u13v4k7q", "M", O, "Match each piece of evidence for moving plates to what it is.",
                    [("fitting coastlines", "South America and Africa fit together"), ("matching fossils", "Mesosaurus found on two continents"), ("magnetic stripes", "matching patterns on both sides of a ridge")],
                    hint="Look back at Lesson 13.2.", reason="Many clues show the plates move."),
    "s9u13v4k8": mt("s9u13v4k8q", "M", O, "Match each process to what it does to carbon dioxide in the air.",
                    [("respiration", "releases it"), ("combustion", "releases it"), ("photosynthesis", "removes it")],
                    hint="Only one takes carbon dioxide in.", reason="Respiration, combustion and decomposition release carbon dioxide."),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_131 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 13: Earth and Climate Change.',
          "Over millions of years, Earth's surface has changed as tectonic plates moved.",
          'Today, the climate is changing in ways never seen before, and rising seas are eating away coastlines.',
          'A purple crystal of potassium manganate(VII) is placed at the bottom of a large beaker of water, at one side.',
          'The beaker is heated gently under that side only. Predict: where will the purple colour go? Pause and decide.',
          'Watch. A purple stream rises straight up from the crystal, above the flame.',
          'At the top it moves across, sinks down the far side and flows back along the bottom: a loop.',
          'Explain what you saw. The heated water expands, becomes less dense and rises.',
          'At the top it cools, becomes denser and sinks, so the water moves round in a loop: a convection current.',
          "Hot rock in Earth's mantle moves in the same way, very slowly, carrying the tectonic plates with it.",
          'Pause and explain it in your own words.',
          "Earth's crust is made of huge rigid tectonic plates.",
          'Mostly solid mantle rock moves very slowly. Warmer rock rises and cooler rock sinks.',
          'These currents drag the plates slowly along.',
          'Where plates push together, rocks fold upwards into fold mountains.',
          'Where they pull apart or slide under one another, volcanoes form.',
          'And where they suddenly slip past each other, we get earthquakes.',
]

L1 = lambda a, b=None: " ".join(OLD_131[a:(b or a) + 1])
OLD["13.1"] = ("s9u13_13.1_body.mp3", "s9u13_13.1_body.srt")
VIDEOS["13.1"] = [
    SC("hook", "A changing Earth",
       S(L1(4, 5), NOTE("Over millions of years, <b>plates</b> moved.", 200, 180, 880, on="tectonic")),
       S(L1(6), NOTE("Today: a fast-changing <b>climate</b>, rising seas", 200, 330, 880, color=RED, on="climate")),
       ASK("s9u13v1k1", "", "Match each time to what is happening to Earth.")),
    SC("example", "Predict, watch, explain: a purple loop",
       S(L1(7, 8), ART("cb", conv_beaker(), 40, 130, 580), PA("cb", "flame", FLICK, 0.6, rep="end", at=0.3), NOTE("Where will the purple go?", R, 170, 540, color=YEL, on="Predict", id="c0")),
       ASK("s9u13v1k2", "", "PREDICT: the beaker is heated under one side only. Where will the purple colour go?"),
       S(L1(9, 10), FLOW("cb", "loop", n=10, color="#7B3FC4", lap=6.0, rep="end", r=7, on="purple")),
       S(L1(11, 12), OUT("c0", at=0.1), NOTE("Warm water rises; cool water sinks: a <b>convection current</b>", R, 170, 540, color=RED, at=0.6, id="c1")),
       ASK("s9u13v1k3", "", "Complete the sentences."),
       S(L1(13, 14), NOTE("The mantle moves the <b>same way</b>.", R, 360, 540, color=ORANGE, on="mantle", id="c2")),
       ASK("s9u13v1k4", "", "Explain the loop you saw, and link it to the movement of tectonic plates.")),
    SC("idea", "Tectonic plates",
       S(L1(15, 17), ART("mt", mantle(), 40, 140, 600), FLOW("mt", "c1", n=6, color="#fff", lap=6.0, rep="end", r=6, on="mantle"), FLOW("mt", "c2", n=6, color="#fff", lap=6.0, rep="end", r=6, on="mantle"),
         PA("mt", "pl", DRIFT_L, 3.0, on="drag", fill="forwards"), PA("mt", "pr", DRIFT_R, 3.0, on="drag", fill="forwards")),
       ASK("s9u13v1k5", "", "Tectonic plates are moved by convection currents in which layer of the Earth?"),
       S(L1(18), NOTE("Push together: <b>fold mountains</b>", R, 170, 540, color=GREEN, on="fold", id="t1")),
       ASK("s9u13v1k6", "", "Where plates push together, rocks fold upwards into what?"),
       S(L1(19, 20), NOTE("Apart or under: <b>volcanoes</b> · slip: <b>earthquakes</b>", R, 330, 540, color=RED, on="volcanoes", id="t2")),
       ASK("s9u13v1k7", "", "Match each plate boundary to what forms there.")),
]

OLD_132 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          "For a long time, people didn't believe plates move.",
          'One clue: the coasts of South America and Africa fit together like jigsaw pieces.',
          'Scientists suggested there was once a single giant continent that broke apart.',
          'Volcanoes and earthquakes occur mainly along plate boundaries, such as the Pacific Ring of Fire,',
          'where plates are moving.',
          'Identical fossils of Mesosaurus, a freshwater reptile, are found in both South America and Africa.',
          "It couldn't have swum across an ocean, so the lands must once have been joined.",
          "At the Mid-Atlantic Ridge, rising magma cools into rock that records Earth's magnetic field,",
          'which has flipped many times.',
          'Matching stripes on both sides show the plates moving apart, 2.5 centimetres a year.',
]

L2 = lambda a, b=None: " ".join(OLD_132[a:(b or a) + 1])
OLD["13.2"] = ("s9u13_13.2.mp3", "s9u13_13.2.srt")
VIDEOS["13.2"] = [
    SC("idea", "Evidence that plates move",
       S(L2(1, 2), NOTE("South America and Africa fit like <b>jigsaw pieces</b>.", 140, 150, 1000, color=ORANGE, id="e1")),
       ASK("s9u13v2k1", "", "The coasts of South America and Africa fit together. What does this suggest?"),
       S(L2(3), NOTE("Once a single <b>giant continent</b>", 140, 270, 1000, color=GREEN, on="giant", id="e2")),
       ASK("s9u13v2k2", "", "Complete the sentence."),
       S(L2(4, 5), NOTE("Volcanoes and earthquakes: along <b>plate boundaries</b>", 140, 390, 1000, color=RED, on="boundaries", id="e3")),
       ASK("s9u13v2k3", "", "Where do volcanoes and earthquakes mainly occur?"),
       S(L2(6), OUT("e1", at=0.1), OUT("e2", at=0.1), OUT("e3", at=0.1), NOTE("<b>Mesosaurus</b> fossils on both sides", 140, 150, 1000, color=GREY, at=0.6, id="e4")),
       ASK("s9u13v2k4", "", "Identical Mesosaurus fossils are found in two continents. Which two?"),
       S(L2(7), NOTE("It couldn't swim an ocean: the lands were <b>joined</b>.", 140, 270, 1000, color=BLUE, on="joined", id="e5")),
       ASK("s9u13v2k5", "", "Explain how Mesosaurus fossils show that the continents were once joined."),
       S(L2(8, 10), OUT("e4", at=0.1), OUT("e5", at=0.1), ART("st", stripes(), 40, 140, 600, at=0.5), *[HIDE("st", f"s{i}") for i in (1, 2, 3, 4)],
         *[SHOW("st", f"s{i}", on="Matching") for i in (1, 2, 3, 4)], NOTE("Moving apart <b>2.5 cm</b> a year", R, 170, 540, color=RED, on="2.5")),
       ASK("s9u13v2k6", "", "Match each part of the Mid-Atlantic Ridge evidence to what it shows."),
       ASK("s9u13v2k7", "", "Match each piece of evidence to what it shows.")),
]

OLD_133 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Carbon moves around the Earth in the carbon cycle. Plants take in carbon dioxide for photosynthesis.',
          'Animals get carbon by feeding.',
          'All living things release carbon dioxide by respiration, and decomposers release carbon from dead organisms.',
          "Some dead organisms weren't decomposed, and became fossil fuels.",
          'Burning them, called combustion, releases their carbon.',
          'Humans now add carbon faster than the cycle can remove it.',
]

L3 = lambda a, b=None: " ".join(OLD_133[a:(b or a) + 1])
OLD["13.3"] = ("s9u13_13.3.mp3", "s9u13_13.3.srt")
VIDEOS["13.3"] = [
    SC("idea", "The carbon cycle",
       S(L3(1), ART("cc", carbon_cycle(), 40, 130, 600), *[HIDE("cc", f"a{i}") for i in range(2, 6)]),
       ASK("s9u13v3k1", "", "Carbon moves around the Earth in the carbon what?"),
       ASK("s9u13v3k2", "", "Plants take in carbon dioxide for which process?"),
       S(L3(2), SHOW("cc", "a2", on="feeding")),
       ASK("s9u13v3k3", "", "How do animals get carbon?"),
       S(L3(3), SHOW("cc", "a3", on="respiration")),
       ASK("s9u13v3k4", "", "All living things release carbon dioxide by which process?"),
       ASK("s9u13v3k5", "", "Match each process to what it does with carbon."),
       S(L3(4, 5), SHOW("cc", "a4", on="fossil"), SHOW("cc", "a5", on="combustion")),
       ASK("s9u13v3k6", "", "Burning fossil fuels is called…"),
       S(L3(6), NOTE("Humans add carbon <b>faster</b> than the cycle removes it.", R, 170, 540, color=RED, on="faster")),
       ASK("s9u13v3k7", "", "Match each term to its meaning.")),
]

OLD_134 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          "Climate change is a change in Earth's long-term pattern of temperature, wind and rainfall.",
          'In the past, asteroid impacts threw up dust that blocked sunlight,',
          "and there were ice ages and even a 'snowball Earth'.",
          'Records since 1880 show the planet is warming,',
          'and the last 30 years have warmed much faster than the long-term rate.',
          'Human activity is upsetting the carbon cycle.',
          'Scientists predict more severe storms, droughts and floods.',
          'Warmer oceans expand and ice sheets melt, so sea levels rise about 3.5 millimetres a year,',
          'threatening coastal cities like Jakarta.',
          "NASA scientists compare each year's average global surface temperature with the average for 1951 to 1980.",
          'Before 1940 most years were cooler than that average. Since 1980 every value shown is warmer.',
          'By 2024, the warmest year on record,',
          'the planet was 1.28 degrees Celsius above the 1951 to 1980 average.',
          'Pause and decide: how has the rate of warming changed since 1980, and what is the main cause?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: What causes tectonic plates to move? Pause the video now.',
          'Answer: Convection currents in the mantle.',
          'Question 2: Give two pieces of evidence for tectonic plates. Pause the video now.',
          'Answer: Fitting coastlines, matching fossils, volcano locations or magnetic stripes.',
          'Question 3: Name two processes in the carbon cycle that release carbon dioxide. Pause the video now.',
          'Answer: Respiration and combustion (also decomposition).',
          'Question 4: Why is sea level rising? Pause the video now.',
          'Answer: Warmer seawater expands and ice sheets melt.',
]

L4 = lambda a, b=None: " ".join(OLD_134[a:(b or a) + 1])
OLD["13.4"] = ("s9u13_13.4.mp3", "s9u13_13.4.srt")
VIDEOS["13.4"] = [
    SC("idea", "Climate change",
       S(L4(1), NOTE("A change in the long-term pattern of <b>temperature, wind, rain</b>", 140, 150, 1000, color=BLUE, id="k1")),
       S(L4(2, 3), NOTE("Past: asteroid dust, ice ages, <b>'snowball Earth'</b>", 140, 270, 1000, color=GREY, on="asteroid", id="k2")),
       ASK("s9u13v4k1", "", "In the past, how did asteroid impacts change the climate?"),
       S(L4(4, 5), NOTE("Since 1880: warming – <b>much faster</b> in the last 30 years", 140, 390, 1000, color=RED, on="1880", id="k3")),
       ASK("s9u13v4k2", "", "Complete the sentence."),
       S(L4(6, 7), *[OUT(f"k{i}", at=0.1) for i in (1, 2, 3)], NOTE("More severe <b>storms, droughts, floods</b>", 140, 150, 1000, color=ORANGE, at=0.6, id="k4")),
       ASK("s9u13v4k3", "", "Select ALL the changes scientists predict."),
       S(L4(8, 9), NOTE("Seas rise about <b>3.5 mm</b> a year (Jakarta at risk)", 140, 270, 1000, color=BLUE, on="3.5", id="k5")),
       ASK("s9u13v4k4", "", "Sea levels rise because warmer water expands and what else happens?")),
    SC("life", "Real data: NASA temperatures",
       S(L4(10, 11), ART("an", anomaly(), 40, 140, 640), *[HIDE("an", p) for p in ("b6", "b7", "b8", "v8")]),
       S(L4(12, 13), *[SHOW("an", p, on="2024") for p in ("b6", "b7")], SHOW("an", "b8", on="1.28"), SHOW("an", "v8", on="1.28")),
       ASK("s9u13v4k5", "", "In 2024, how many degrees Celsius above the 1951–1980 average was the planet?"),
       S(L4(14), NOTE("Faster since 1980. Why?", 140, 490, 1000, color=YEL, on="decide")),
       ASK("s9u13v4k6", "", "How has the rate of warming changed since 1980, and what is the main cause?")),
    SC("summary", "Your turn to shine",
       S(L4(15), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L4(16), OUT("q0", at=0.1), NOTE('1. What causes tectonic plates to move?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L4(17), NOTE('Convection currents in the mantle.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L4(18), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Give two pieces of evidence for tectonic plates.', 200, 160, 880, color=YEL, id="q2", at=0.6)),
       ASK('s9u13v4k7', "", 'Match each piece of evidence for moving plates to what it shows.'),
       S(L4(19), NOTE('Fitting coastlines, matching fossils, volcano locations or magnetic stripes.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L4(20), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Name two processes that release carbon dioxide.', 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK('s9u13v4k8', "", 'Match each process to what it does to carbon dioxide.'),
       S(L4(21), NOTE('Respiration and combustion (also decomposition).', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L4(22), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why is sea level rising?', 200, 160, 880, color=YEL, id="q4", at=0.6), wait=3),
       S(L4(23), NOTE('Warmer seawater expands and ice sheets melt.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
