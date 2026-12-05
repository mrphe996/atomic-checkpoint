# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 12 Renewable and Non-Renewable Energy Resources – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 12.1 Energy needs and energy resources
O = "O1"
AT["12.1"] = {"s8u12v1k1": 30.8, "s8u12v1k2": 39.1, "s8u12v1k3": 47.1, "s8u12v1k4": 57.1, "s8u12v1k5": 72.6, "s8u12v1k6": 113.2, "s8u12v1k7": 123.8}
QS["12.1"] = {
    "s8u12v1k1": cloze("s8u12v1k1q", O, "Complete the sentence about solar panels.", "Particles of light, called {0}, knock {1} out of atoms, making an electric current.",
                       [["photons", "photon"], ["electrons", "electron"]], "Light comes in tiny packets.", "Photons knock electrons out of atoms in photovoltaic cells."),
    "s8u12v1k2": fill("s8u12v1k2q", O, "Wood is burnt to release its stored energy as heat. Which energy store is it?", ["chemical", "chemical energy", "chemical store"],
                      "Food, fuels and batteries have this store.", "Wood stores chemical energy, released as heat when it burns."),
    "s8u12v1k3": fill("s8u12v1k3q", O, "Anything from which we can get energy is called an energy ______.", ["resource", "source"],
                      "Coal, oil, uranium and the Sun are all examples.", "An energy resource is anything from which we can get energy."),
    "s8u12v1k4": mt("s8u12v1k4q", "M", O, "Match each part of society to how it uses energy.",
                    [("homes", "heating, lighting and cooking"), ("transport", "fuel or batteries for vehicles"), ("healthcare", "machines that must never stop"), ("data centres", "computers that run and are cooled non-stop")],
                    hint="Every part of society needs energy.", reason="Modern life depends on a reliable energy supply.", skill="Application"),
    "s8u12v1k5": mc("s8u12v1k5q", "M", O, "Most of the energy we use is in the form of…",
                    ("electricity", "Yes – most energy reaches us as electricity."), [("wood", "Wood is an energy resource, but most energy we use is electricity."),
                                                                                    ("sound", "Sound is not an energy resource."), ("food", "Food fuels our bodies, but most energy we use is electricity.")],
                    hint="Think about what you plug in.", reason="Electricity carries energy to homes, schools and industry.", skill="Knowledge"),
    "s8u12v1k6": mt("s8u12v1k6q", "M", O, "If the energy supply fails, match each place to what happens.",
                    [("homes", "go dark"), ("transport", "stops"), ("hospitals", "rely on back-up power")],
                    hint="Which place has back-up generators?", reason="A reliable energy supply keeps society working."),
    "s8u12v1k7": ex("s8u12v1k7q", "M", O, "Explain why hospitals keep back-up generators.",
                    [("they need power all day and night", ["all day|night|always|never stop|constant|24"]), ("so life-support machines never stop if the supply fails", ["life|machine|patient|fail|cut|power cut"])],
                    "Hospitals need power all day and night. Back-up generators mean life-support machines never stop, even if the main supply fails.",
                    hint="What would happen to patients in a power cut?", need=2),
}

# ---------------------------------------------------------------- 12.2 Non-renewable energy resources
O = "O2"
AT["12.2"] = {"s8u12v2k1": 8.8, "s8u12v2k2": 32.5, "s8u12v2k3": 44.8, "s8u12v2k4": 85.5, "s8u12v2k5": 109.6, "s8u12v2k6": 119.6, "s8u12v2k7": 141.7}
QS["12.2"] = {
    "s8u12v2k1": fill("s8u12v2k1q", O, "Fossil fuels formed from the remains of ______ things, buried for millions of years.", ["living", "dead living", "once-living"],
                      "Coal formed from plants; oil from marine microorganisms.", "Fossil fuels formed from the remains of living things."),
    "s8u12v2k2": cloze("s8u12v2k2q", O, "Complete how a power station works.", "Heat turns water into {0}, which drives {1}, which turn {2} that produce electricity.",
                       [["steam"], ["turbines", "turbine"], ["generators", "generator"]], "Fuel → heat → steam → …", "Heat → steam → turbines → generators → electricity."),
    "s8u12v2k3": ex("s8u12v2k3q", "M", O, "Explain why fossil fuels are called non-renewable.",
                    [("they took millions of years to form", ["million|long time|years"]), ("cannot be replaced as fast as we use them / used only once", ["replac|once|run out|used up"])],
                    "They took millions of years to form, so they cannot be replaced as fast as we use them, and they can only be used once.",
                    hint="How long did they take to form?", need=2),
    "s8u12v2k4": mt("s8u12v2k4q", "M", O, "Match each to its environmental effect.",
                    [("carbon dioxide from burning fuels", "a greenhouse gas causing global warming"), ("sulfur dioxide and nitrogen oxides", "toxic pollutants"),
                     ("fracking", "can cause tremors and uses lots of water")],
                    hint="Which one is a greenhouse gas?", reason="Burning and extracting fossil fuels harms the environment."),
    "s8u12v2k5": mt("s8u12v2k5q", "M", O, "Match each resource to the carbon dioxide released per kilowatt hour of electricity over its whole life.",
                    [("coal", "about 820 g"), ("natural gas", "about 490 g"), ("solar", "about 48 g"), ("wind", "about 11 g")],
                    hint="Coal is the worst.", reason="Fossil fuels release far more carbon dioxide than solar, nuclear or wind.", skill="Data"),
    "s8u12v2k6": ex("s8u12v2k6q", "H", O, "Why do solar, wind and nuclear power still release a little carbon dioxide, even though nothing is burnt to make the electricity?",
                    [("building the power station / making the panels and turbines", ["build|making|manufactur|construct|made"]), ("mining and transporting materials uses energy from fuels", ["mining|transport|material|fuel|whole life"])],
                    "Building the power stations and making the panels, turbines and fuel – including mining and transporting the materials – uses energy, often from fossil fuels.",
                    hint="The figures cover the whole life of the power station.", need=2, skill="Data"),
    "s8u12v2k7": fill("s8u12v2k7q", O, "Splitting a large nucleus, like uranium, to release energy is called nuclear ______.", ["fission"],
                      "It means splitting.", "Nuclear fission: a neutron splits a uranium nucleus, releasing energy and more neutrons.", mis=[(["fusion"], "Fusion joins nuclei (as in stars). Splitting is fission.")]),
}

# ---------------------------------------------------------------- 12.3 Renewable energy resources
O = "O3"
AT["12.3"] = {"s8u12v3k1": 11.9, "s8u12v3k2": 37.6, "s8u12v3k3": 66.3, "s8u12v3k4": 81.0, "s8u12v3k5": 100.1, "s8u12v3k6": 174.2, "s8u12v3k7": 190.5}
QS["12.3"] = {
    "s8u12v3k1": cloze("s8u12v3k1q", O, "Complete the sentence.", "Renewable energy resources are either in constant {0}, like the Sun and wind, or can be replaced as fast as we {1} them, like plants.",
                       [["supply"], ["use"]], "That makes them sustainable.", "Renewable = constant supply, or replaced as fast as used."),
    "s8u12v3k2": fill("s8u12v3k2q", O, "What can store the Sun's heat in insulated tanks, like a battery, so electricity can be made after sunset?", ["molten salt", "salt"],
                      "It is a melted solid.", "Molten salt stores the Sun's heat for later."),
    "s8u12v3k3": mc("s8u12v3k3q", "M", O, "PREDICT: two cans of water at 20 °C stand in sunshine. One is matt black, the other shiny silver. Which water will warm up faster?",
                    ("the water in the matt black can", "Yes – matt black absorbs most of the Sun's energy."), [("the water in the shiny can", "Shiny surfaces reflect much of the energy away."),
                                                                                                         ("both the same", "The surfaces are different."), ("neither will warm up", "Both absorb some of the Sun's energy.")],
                    hint="Which colour feels hotter on a sunny day?", reason="Matt black absorbs; shiny reflects.", skill="Prediction"),
    "s8u12v3k4": mt("s8u12v3k4q", "M", O, "Match each can to its temperature after 30 minutes.",
                    [("matt black can", "38 °C"), ("shiny silver can", "26 °C")],
                    hint="Which warmed up faster?", reason="The black can rose by 18 °C; the shiny can by only 6 °C.", skill="Data"),
    "s8u12v3k5": ex("s8u12v3k5q", "H", O, "Explain the result, and say why solar water heaters have black panels.",
                    [("matt black absorbs most of the Sun's energy", ["absorb"]), ("shiny surfaces reflect it, so black panels heat water faster", ["reflect|faster|black"])],
                    "The matt black surface absorbs most of the Sun's energy, while the shiny surface reflects much of it away. So black panels and pipes heat the water faster.",
                    hint="Absorb or reflect?", need=2),
    "s8u12v3k6": mt("s8u12v3k6q", "M", O, "Match each renewable resource to how it works.",
                    [("hydropower", "water is released through turbines"), ("geothermal energy", "heat from hot rock turns water into steam"), ("biomass", "wood, crops and animal waste are burnt or made into fuels")],
                    hint="Geo = Earth; bio = life.", reason="Each resource turns turbines or provides heat without running out."),
    "s8u12v3k7": fill("s8u12v3k7q", O, "Biomass is only renewable if it is replaced as ______ as it is used.", ["quickly", "fast"],
                      "Think about replanting crops.", "Biomass is renewable only if it is replaced as quickly as it is used."),
}
