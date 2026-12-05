# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 13 Earth Processes – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 13.1 Structure of the Earth
O = "O1"
AT["13.1"] = {"s7u13v1k1": 33.6, "s7u13v1k2": 64.1, "s7u13v1k3": 77.1, "s7u13v1k4": 90.9, "s7u13v1k5": 98.4, "s7u13v1k6": 107.2, "s7u13v1k7": 135.4}
QS["13.1"] = {
    "s7u13v1k1": fill("s7u13v1k1q", O, "Heat from deep inside the Earth can be used to generate electricity. What is this energy called?", ["geothermal", "geothermal energy"],
                      "'Geo' means Earth; 'thermal' means heat.", "Heat from inside the Earth is geothermal energy."),
    "s7u13v1k2": mt("s7u13v1k2q", "M", O, "Match each layer of the Earth to its description.",
                    [("crust", "a thin layer of solid rock"), ("upper mantle", "semi-molten rock called magma"), ("outer core", "liquid metal"), ("inner core", "the hottest layer, kept solid by huge pressure")],
                    hint="The core is made mainly of iron and nickel.", reason="Crust → mantle → outer core → inner core."),
    "s7u13v1k3": cloze("s7u13v1k3q", O, "Complete the sentence about the model of plate tectonics.", "The crust is broken into huge slabs of rock called tectonic {0}. They fit together like a {1} puzzle and rest on the {2}.",
                       [["plates", "plate"], ["jigsaw"], ["mantle"]], "Which layer is under the crust?", "Tectonic plates fit like a jigsaw and rest on the mantle."),
    "s7u13v1k4": mt("s7u13v1k4q", "M", O, "Match each to its description.",
                    [("oceanic crust", "heavy and dense; forms the ocean floor"), ("continental crust", "less dense; forms the continents"), ("a tectonic plate", "about 100 km thick; moves 1 to 10 cm a year")],
                    hint="Which crust is denser?", reason="Plates are made of oceanic and continental crust and move very slowly."),
    "s7u13v1k5": fill("s7u13v1k5q", O, "A plate moves 5 cm a year. How far does it move in 100 years, in metres?", [value(5, "m", "metres")],
                      "5 cm × 100, then change cm into m.", "5 × 100 = 500 cm = 5 m.", mis=[([value(500)], "That is in centimetres. 100 cm = 1 m."), ([value(0.05)], "Multiply by 100 years first.")], skill="Application"),
    "s7u13v1k6": ex("s7u13v1k6q", "H", O, "Explain why scientists think the tectonic plates move.",
                    [("the hot core heats magma in the mantle", ["heat|hot|core"]), ("the magma rises, spreads and sinks, dragging the plates", ["rise|sink|spread|drag|current|flow"])],
                    "The hot core heats magma in the mantle, making it rise, spread and sink. This movement drags the plates along.",
                    hint="What happens to the magma when it is heated?", need=2),
    "s7u13v1k7": ex("s7u13v1k7q", "M", O, "Which layer is the thickest, and why is the crust sometimes compared to the skin of an apple?",
                    [("the mantle is the thickest (nearly 3000 km)", ["mantle"]), ("the crust is very thin compared with the rest", ["thin"])],
                    "The mantle is the thickest layer, nearly 3000 km. The crust is like the skin of an apple because it is very thin compared with the rest of the Earth.",
                    hint="Look at the bar chart.", need=2, skill="Data"),
}

# ---------------------------------------------------------------- 13.2 Movement of tectonic plates
O = "O2"
AT["13.2"] = {"s7u13v2k1": 31.3, "s7u13v2k2": 44.6, "s7u13v2k3": 73.8, "s7u13v2k4": 115.0, "s7u13v2k5": 138.6, "s7u13v2k6": 162.0, "s7u13v2k7": 191.0}
QS["13.2"] = {
    "s7u13v2k1": mt("s7u13v2k1q", "M", O, "Match each plate boundary to what happens there.",
                    [("transform boundary", "plates slide past each other"), ("divergent boundary", "plates move apart and magma rises"), ("convergent boundary", "plates collide and fold mountains form")],
                    hint="Diverge = move apart; converge = come together.", reason="Different boundaries cause earthquakes, volcanoes and mountains."),
    "s7u13v2k2": mc("s7u13v2k2q", "M", O, "PREDICT: four flat layers of modelling clay are pushed slowly together from both ends. What will happen to the layers?",
                    ("They will bend and fold upwards.", "Yes – they have nowhere else to go."), [("They will stay flat and get thinner.", "Pushed together, the layers buckle upwards."),
                                                                                          ("They will mix together.", "They fold, but stay in the same order."), ("They will split apart.", "Pushing together closes gaps; it does not open them.")],
                    hint="Where can the layers go?", reason="Squeezed layers fold up into hills and valleys.", skill="Prediction"),
    "s7u13v2k3": ex("s7u13v2k3q", "H", O, "Explain what the clay model shows about how fold mountains form.",
                    [("two continental plates move towards each other / convergent boundary", ["toward|collide|converg|push"]), ("rock layers have nowhere to go so fold upwards", ["fold|upward|up|nowhere"])],
                    "The pushes model two continental plates moving towards each other at a convergent boundary. The rock layers have nowhere to go, so they fold upwards to form fold mountains, like the Himalayas.",
                    hint="What do the hands represent?", need=2),
    "s7u13v2k4": cloze("s7u13v2k4q", O, "Complete the sentence about earthquakes.", "The point underground where an earthquake starts is the {0}. The point on the surface directly above it is the {1}.",
                       [["focus"], ["epicentre", "epicenter"]], "Epi- means 'on top of'.", "Focus = underground start; epicentre = the surface point above it.",
                       mis=[(["epicentre"], "The epicentre is on the surface. The starting point underground is the focus.")]),
    "s7u13v2k5": fill("s7u13v2k5q", O, "What is magma called when it reaches the surface?", ["lava"],
                      "It flows down the sides of a volcano.", "Magma that reaches the surface is lava.", mis=[(["magma"], "Underground it is magma; at the surface it is called lava.")]),
    "s7u13v2k6": mt("s7u13v2k6q", "M", O, "Match each to the Earth process behind it.",
                    [("Pompeii was destroyed", "Mount Vesuvius erupted"), ("Indonesia has many earthquakes", "three plates meet there"), ("geothermal power plants", "magma heats underground water into steam")],
                    hint="Volcanoes, plate boundaries and heat from inside the Earth.", reason="Plate movements cause eruptions and earthquakes; magma's heat can make electricity.", skill="Application"),
    "s7u13v2k7": fill("s7u13v2k7q", O, "Mount Everest may be growing by up to 0.5 cm a year. How much could it grow in 100 years, in cm?", [value(50, "cm", "centimetres")],
                      "0.5 × 100", "0.5 cm × 100 = 50 cm.", mis=[([value(5)], "Check: 0.5 × 100 = 50.")], skill="Application"),
}

# ---------------------------------------------------------------- 13.3 The Earth's atmosphere
O = "O3"
AT["13.3"] = {"s7u13v3k1": 20.3, "s7u13v3k2": 37.2, "s7u13v3k3": 51.9, "s7u13v3k4": 71.0, "s7u13v3k5": 94.0, "s7u13v3k6": 99.8, "s7u13v3k7": 136.6}
QS["13.3"] = {
    "s7u13v3k1": mt("s7u13v3k1q", "M", O, "Match each part of clean, dry air to its percentage.",
                    [("nitrogen", "78%"), ("oxygen", "21%"), ("carbon dioxide and other gases", "1%")],
                    hint="About four-fifths is one gas.", reason="Nitrogen 78%, oxygen 21%, the rest 1%.", skill="Data"),
    "s7u13v3k2": cloze("s7u13v3k2q", O, "Complete the sentences.", "The amount of water vapour in the air is called {0}. It is higher on {1} days, because warm air holds more water vapour.",
                       [["humidity"], ["warm", "hot"]], "Weather forecasts give it as a percentage.", "Humidity = water vapour in the air; warm air holds more."),
    "s7u13v3k3": ms("s7u13v3k3q", "M", O, "Select ALL the NATURAL sources of gases in the air.", ["a volcanic eruption", "living things respiring"],
                    [("a power plant burning coal", "That is pollution from human activity."), ("vehicle exhausts", "That is pollution from human activity.")],
                    reason="Volcanoes and respiration are natural; burning fossil fuels is human pollution.", skill="Reasoning"),
    "s7u13v3k4": mt("s7u13v3k4q", "M", O, "Match each gas or pollutant to what it does.",
                    [("sulfur dioxide", "released by burning fossil fuels"), ("particulate matter", "tiny particles that can cause breathing problems"), ("carbon dioxide", "traps heat, causing global warming")],
                    hint="Which one is made of tiny particles?", reason="Burning fossil fuels pollutes the air and adds carbon dioxide."),
    "s7u13v3k5": fill("s7u13v3k5q", O, "At Mauna Loa, carbon dioxide was about 317 ppm in 1960 and about 425 ppm in 2024. By how many ppm did it rise?", [value(108, "ppm", "parts per million")],
                      "Subtract the 1960 value from the 2024 value.", "425 − 317 = 108 ppm.", mis=[([value(742)], "Subtract, do not add.")], skill="Data"),
    "s7u13v3k6": mc("s7u13v3k6q", "M", O, "What human activity is the main cause of the rise in carbon dioxide?",
                    ("burning fossil fuels", "Yes – in power plants, factories and vehicles."), [("volcanic eruptions", "Volcanoes are natural, not human activity."), ("breathing", "Respiration has always happened – it does not explain the rise."),
                                                                                         ("planting trees", "Trees absorb carbon dioxide.")],
                    hint="Power plants, factories and vehicles.", reason="Burning fossil fuels releases carbon dioxide.", skill="Data"),
    "s7u13v3k7": cloze("s7u13v3k7q", O, "Complete the sentences.", "Tropical forests absorb carbon dioxide for {0}. When forests are cut down and {1}, more carbon dioxide is released.",
                       [["photosynthesis"], ["burnt", "burned"]], "What do plants use carbon dioxide for?", "Forests absorb CO2; burning them releases it and leaves fewer trees to absorb it."),
}

# ---------------------------------------------------------------- 13.4 The water cycle
O = "O4"
AT["13.4"] = {"s7u13v4k1": 21.1, "s7u13v4k2": 39.4, "s7u13v4k3": 67.1, "s7u13v4k4": 97.9, "s7u13v4k5": 100.8, "s7u13v4k6": 111.9, "s7u13v4k7": 131.4}
QS["13.4"] = {
    "s7u13v4k1": cloze("s7u13v4k1q", O, "Name the two processes.", "The Sun heats water and it turns into water vapour: this is {0}. Rising water vapour cools into tiny droplets: this is {1}.",
                       [["evaporation"], ["condensation"]], "One makes vapour; the other makes clouds.", "Evaporation: liquid → vapour. Condensation: vapour → droplets.",
                       mis=[(["condensation"], "Turning liquid water into vapour is evaporation.")]),
    "s7u13v4k2": mt("s7u13v4k2q", "M", O, "Match each stage of the water cycle to what happens.",
                    [("evaporation", "liquid water turns into water vapour"), ("condensation", "water vapour cools into droplets"), ("precipitation", "rain or snow falls"), ("run-off", "water flows across the land")],
                    hint="Precipitation is anything that falls from clouds.", reason="The cycle goes on and on."),
    "s7u13v4k3": mc("s7u13v4k3q", "M", O, "PREDICT: a bowl of warm salty water is covered with cling film, with an ice cube above an empty cup. Will water get into the cup, and will it be salty?",
                    ("Yes, and it will not be salty.", "Yes – only the water evaporates; the salt stays behind."), [("Yes, and it will be salty.", "Salt does not evaporate with the water."),
                                                                                                         ("No water will get into the cup.", "Water evaporates, condenses on the cling film and drips in."), ("The cup will fill with salt.", "The salt stays in the bowl.")],
                    hint="Does salt evaporate?", reason="Evaporation leaves the salt behind.", skill="Prediction"),
    "s7u13v4k4": ex("s7u13v4k4q", "H", O, "Explain why the water in the cup was not salty.",
                    [("the water evaporated but the salt stayed behind", ["evaporat|salt stay|salt left|behind"]), ("the vapour condensed on the cold cling film and dripped into the cup", ["condens|cool|cling|drip"])],
                    "The warm water evaporated, but the salt stayed behind. The water vapour cooled under the cold cling film, condensed into drops and fell into the cup like rain.",
                    hint="What evaporates – the water, the salt or both?", need=2),
    "s7u13v4k5": mt("s7u13v4k5q", "M", O, "Match each part of the bowl model to the water cycle process it shows.",
                    [("warm water turning to vapour", "evaporation"), ("drops forming under the cold cling film", "condensation"), ("drops falling into the cup", "precipitation")],
                    hint="Heat, cool, fall.", reason="The model shows evaporation, condensation and precipitation."),
    "s7u13v4k6": fill("s7u13v4k6q", O, "Which layer of the Earth is the hottest?", ["inner core", "the inner core", "core"],
                      "It is right at the centre.", "The inner core is the hottest layer.", mis=[(["mantle"], "The mantle is very hot, but the inner core is hotter.")]),
    "s7u13v4k7": fill("s7u13v4k7q", O, "Which gas makes up most of the air?", ["nitrogen", "N2"],
                      "About four-fifths of the air.", "Nitrogen – about 78%.", mis=[(["oxygen"], "Oxygen is only about 21%.")]),
}
