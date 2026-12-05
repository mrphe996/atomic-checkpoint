# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 13 Earth and climate change – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 13.1 Movement of tectonic plates
O = "O1"
AT["13.1"] = {"s9u13v1k1": 27.9, "s9u13v1k2": 40.9, "s9u13v1k3": 63.5, "s9u13v1k4": 75.9, "s9u13v1k5": 89.1, "s9u13v1k6": 98.0, "s9u13v1k7": 102.3}
QS["13.1"] = {
    "s9u13v1k1": mt("s9u13v1k1q", "M", O, "Match each time to what is happening to our planet.",
                    [("over millions of years", "the surface changed as tectonic plates moved"), ("today", "the climate is changing fast"), ("rising seas", "eat away coastlines")],
                    hint="Plates move very slowly.", reason="This unit links moving plates with today's climate change."),
    "s9u13v1k2": mc("s9u13v1k2q", "M", O, "PREDICT: the beaker is heated under one side only. Where will the purple colour go?",
                    ("Up above the flame, across the top, then down the far side.", "Let's watch and see."), [("It will stay at the bottom.", "Heated water moves."),
                                                                                                                ("It will spread evenly in all directions at once.", "Heating one side makes the water move in one direction."), ("It will sink further down.", "Warm water rises.")],
                    hint="Does warm water rise or sink?", reason="Heating one side sets up a loop of moving water.", skill="Prediction"),
    "s9u13v1k3": cloze("s9u13v1k3q", O, "Complete the sentences.", "Heated water expands, becomes less {0} and rises. At the top it cools and {1}.",
                       [["dense"], ["sinks", "falls"]], "Density changes with temperature.", "Warm water is less dense and rises; cooler water is denser and sinks."),
    "s9u13v1k4": ex("s9u13v1k4q", "H", O, "Explain the loop you saw, and link it to tectonic plates.",
                    [("heated water is less dense and rises, then cools and sinks", ["rise|less dense|expand"]), ("this loop is a convection current", ["convection|loop"]),
                     ("hot rock in the mantle moves like this and carries the plates", ["mantle|plate|carr|drag"])],
                    "Heated water expands, becomes less dense and rises; at the top it cools, becomes denser and sinks, making a loop called a convection current. Hot rock in the mantle moves in the same way, very slowly, carrying the tectonic plates with it.",
                    hint="Rise, cool, sink… then the mantle.", need=2),
    "s9u13v1k5": fill("s9u13v1k5q", O, "Tectonic plates are moved by convection currents in the…", ["mantle", "the mantle"],
                      "The layer below the crust.", "Convection currents in the mantle drag the plates along."),
    "s9u13v1k6": fill("s9u13v1k6q", O, "Where plates push together, rocks fold upwards into fold…", ["mountains", "mountain"],
                      "The Himalayas are an example.", "Plates pushing together make fold mountains."),
    "s9u13v1k7": mt("s9u13v1k7q", "M", O, "Match each plate boundary to what forms there.",
                    [("plates push together", "fold mountains"), ("plates pull apart or slide under", "volcanoes"), ("plates suddenly slip past each other", "earthquakes")],
                    hint="Pushing, pulling, slipping.", reason="Different movements at plate boundaries make different landforms."),
}

# ---------------------------------------------------------------- 13.2 Evidence for tectonic plates
O = "O2"
AT["13.2"] = {"s9u13v2k1": 7.9, "s9u13v2k2": 13.1, "s9u13v2k3": 21.9, "s9u13v2k4": 28.9, "s9u13v2k5": 34.2, "s9u13v2k6": 42.6, "s9u13v2k7": 48.1}
QS["13.2"] = {
    "s9u13v2k1": fill("s9u13v2k1q", O, "The coasts of South America and Africa fit together like…", ["jigsaw pieces", "jigsaw", "a jigsaw", "puzzle pieces", "puzzle", "a puzzle"],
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
                      "It goes round and round.", "The carbon cycle."),
    "s9u13v3k2": fill("s9u13v3k2q", O, "Plants take in carbon dioxide for which process?", ["photosynthesis"],
                      "It uses light to make food.", "Plants take in carbon dioxide for photosynthesis."),
    "s9u13v3k3": mc("s9u13v3k3q", "M", O, "How do animals get carbon?",
                    ("by feeding", "Yes – they eat plants or other animals."), [("by photosynthesis", "Only plants and algae photosynthesise."),
                                                                                ("by breathing in oxygen", "Oxygen has no carbon."), ("from sunlight", "Light carries no carbon.")],
                    hint="What do animals do to get food?", reason="Animals take in carbon compounds when they feed."),
    "s9u13v3k4": fill("s9u13v3k4q", O, "All living things release carbon dioxide by…", ["respiration", "respiring"],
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
    "s9u13v4k4": fill("s9u13v4k4q", O, "Sea levels rise because warmer water expands and ice sheets…", ["melt", "melting"],
                      "What happens to ice when it warms?", "Warmer oceans expand and ice sheets melt."),
    "s9u13v4k5": fill("s9u13v4k5q", O, "In 2024, how many degrees Celsius above the 1951–1980 average was the planet?", [value(1.28, "°C", "degrees", "C"), value(1.3, "°C", "degrees", "C")],
                      "Read it from the NASA data.", "1.28 °C above the 1951–1980 average.", skill="Data"),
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
