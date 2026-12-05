# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 7 Exothermic and Endothermic Changes – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 7.1 Exothermic changes
AT["7.1"] = {"s8u07v1k1": 51.8, "s8u07v1k2": 66.2, "s8u07v1k3": 78.0, "s8u07v1k4": 97.0, "s8u07v1k5": 106.0, "s8u07v1k6": 139.6, "s8u07v1k7": 179.9}
QS["7.1"] = {
    "s8u07v1k1": cloze("s8u07v1k1q", "O1", "Complete the sentences.", "'Exo' means {0}. An exothermic reaction releases energy to the surroundings, so the temperature goes {1}.",
                       [["out"], ["up"]], "Exo- as in 'exit'.", "Exothermic: heat out → temperature up."),
    "s8u07v1k2": mt("s8u07v1k2q", "M", "O1", "Match each exothermic change to what you notice.",
                    [("a sparkler", "gives off heat and light"), ("a setting plaster cast", "feels warm"), ("burning wood", "warms the air around it")],
                    hint="All three release energy.", reason="We can often notice the energy an exothermic reaction releases.", skill="Application"),
    "s8u07v1k3": mc("s8u07v1k3q", "M", "O2", "PREDICT: solid calcium chloride is stirred into water at 20 °C. What will happen to the temperature?",
                    ("It will go up.", "Yes – it rose to 38 °C."), [("It will go down.", "This change releases heat."), ("It will stay the same.", "Dissolving calcium chloride releases heat."),
                                                                     ("The water will freeze.", "The water gets warmer, not colder.")],
                    hint="It is used in self-heating packs.", reason="Dissolving calcium chloride is exothermic.", skill="Prediction"),
    "s8u07v1k4": fill("s8u07v1k4q", "O2", "The water warmed from 20 °C to 38 °C. By how many degrees did the temperature rise?", [value(18, "°C", "degrees", "degrees Celsius", "C")],
                      "Subtract the start temperature from the final temperature.", "38 − 20 = 18 °C.", mis=[([value(58)], "Subtract, do not add.")], skill="Data"),
    "s8u07v1k5": ex("s8u07v1k5q", "M", "O2", "Explain the result using the word exothermic.",
                    [("dissolving calcium chloride releases heat to the surroundings", ["release|give out|gives out|heat"]), ("so the temperature rose – exothermic", ["exothermic"])],
                    "Dissolving calcium chloride releases heat to the surroundings, so the temperature of the water goes up. A change that releases heat is exothermic.",
                    hint="Where did the heat go?", need=2),
    "s8u07v1k6": mt("s8u07v1k6q", "M", "O1", "Match each type of exothermic reaction to an example.",
                    [("combustion", "burning fuel in oxygen"), ("neutralisation", "an acid reacting with an alkali"), ("hydration", "cement setting"), ("aerobic respiration", "releasing energy from glucose in cells")],
                    hint="Hydration means reacting with water.", reason="Many everyday reactions release heat."),
    "s8u07v1k7": fill("s8u07v1k7q", "O2", "When water freezes, its particles lose energy and lock into place. Is freezing exothermic or endothermic?", ["exothermic"],
                      "Is heat released or taken in?", "Freezing releases heat, so it is exothermic.", mis=[(["endothermic"], "Freezing releases heat to the surroundings: exothermic.")]),
}

# ---------------------------------------------------------------- 7.2 Endothermic changes
AT["7.2"] = {"s8u07v2k1": 10.2, "s8u07v2k2": 39.0, "s8u07v2k3": 54.5, "s8u07v2k4": 93.0, "s8u07v2k5": 119.9, "s8u07v2k6": 140.5, "s8u07v2k7": 197.3}
QS["7.2"] = {
    "s8u07v2k1": mc("s8u07v2k1q", "M", "O3", "PREDICT: citric acid and baking soda (sherbet) are added to water at 20 °C. What will happen to the temperature?",
                    ("It will go down.", "Yes – it fell to 14 °C."), [("It will go up.", "This reaction takes in heat."), ("It will stay the same.", "The reaction takes in heat from the water."),
                                                                       ("The water will boil.", "It gets colder, not hotter.")],
                    hint="Sherbet feels cool on your tongue.", reason="The sherbet reaction is endothermic.", skill="Prediction"),
    "s8u07v2k2": ex("s8u07v2k2q", "M", "O3", "Explain the result using the word endothermic.",
                    [("the reaction takes in heat from the surroundings", ["take|absorb|takes in|in heat"]), ("so the temperature falls – endothermic", ["endothermic"])],
                    "The reaction takes in heat from its surroundings, including the water and your hand, so the temperature falls. A change that takes in heat is endothermic.",
                    hint="Where did the heat come from?", need=2),
    "s8u07v2k3": cloze("s8u07v2k3q", "O3", "Complete the sentences.", "'Endo' means {0}. In an endothermic reaction the temperature {1}, and the products end up with {2} energy than the reactants.",
                       [["in"], ["falls", "goes down", "drops", "decreases"], ["more"]], "Endothermic: heat goes in.", "Heat in → temperature down; the products store more energy."),
    "s8u07v2k4": mt("s8u07v2k4q", "M", "O3", "Match each endothermic reaction to what happens.",
                    [("thermal decomposition", "green copper carbonate breaks down into black copper oxide"), ("photosynthesis", "light energy is stored as chemical energy in glucose"),
                     ("baking bread", "the dough absorbs heat from the oven")],
                    hint="Thermal means heat; decomposition means breaking down.", reason="All three take in energy."),
    "s8u07v2k5": mt("s8u07v2k5q", "M", "O4", "Match each endothermic process to an example.",
                    [("melting", "ice in a drink"), ("evaporation", "hand sanitiser feels cold"), ("dissolving ammonium chloride", "an icy cold pack for injuries")],
                    hint="Physical changes can be endothermic too.", reason="In each, particles take in heat from the surroundings.", skill="Application"),
    "s8u07v2k6": fill("s8u07v2k6q", "O4", "The drink with melting ice fell from 20 °C to 8 °C. By how many degrees did it fall?", [value(12, "°C", "degrees", "degrees Celsius", "C")],
                      "Start − final.", "20 − 8 = 12 °C.", mis=[([value(28)], "Subtract, do not add.")], skill="Data"),
    "s8u07v2k7": fill("s8u07v2k7q", "O4", "Hand sanitiser makes your hands feel cold because it ______, taking in heat from your skin.", ["evaporates", "evaporating", "evaporation"],
                      "The liquid turns into a gas.", "It evaporates, taking in heat from your skin: endothermic."),
}
