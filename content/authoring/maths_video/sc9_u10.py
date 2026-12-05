# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 10 Transfer of Thermal Energy – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop.
These videos are short, so the pauses come every few sentences."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 10.1 Heat and temperature
O = "O1"
AT["10.1"] = {"s9u10v1k1": 30.9, "s9u10v1k2": 46.1, "s9u10v1k3": 53.5, "s9u10v1k4": 55.0, "s9u10v1k5": 62.4, "s9u10v1k6": 74.7, "s9u10v1k7": 78.4}
QS["10.1"] = {
    "s9u10v1k1": fill("s9u10v1k1q", O, "The Sun is our planet's main source of which kind of energy – the energy of moving, vibrating particles?", ["thermal", "thermal energy", "heat"],
                      "Therm- means heat.", "The Sun is our main source of thermal energy."),
    "s9u10v1k2": mc("s9u10v1k2q", "M", O, "A bathtub and a cup of water are both at room temperature. Which holds more thermal energy?",
                    ("the bathtub", "Yes – it has far more particles."), [("the cup", "The cup has far fewer particles."), ("both the same", "Same temperature, but the bathtub has many more particles."),
                                                                         ("neither has any", "Anything with moving particles has thermal energy.")],
                    hint="Thermal energy is the TOTAL energy of all the particles.", reason="Same temperature ≠ same thermal energy: the bath has far more particles.", skill="Reasoning"),
    "s9u10v1k3": cloze("s9u10v1k3q", O, "Complete the sentence about heat.", "Heat flows from a {0} object to a {1} one, until both reach the same {2}.",
                       [["hotter", "hot", "warmer"], ["cooler", "colder", "cold"], ["temperature"]], "Which way does heat flow?", "Heat flows from hot to cold until the temperatures are equal."),
    "s9u10v1k4": fill("s9u10v1k4q", O, "Heat is energy. What unit is it measured in?", ["joules", "joule", "J"],
                      "The same unit as all energy.", "Heat is measured in joules (J); temperature in °C.", mis=[(["degrees", "°C", "celsius"], "Degrees Celsius measure temperature. Heat is energy, in joules.")]),
    "s9u10v1k5": mc("s9u10v1k5q", "M", O, "In the 1790s, Count Rumford noticed that drilling cannons made endless heat. What did this show?",
                    ("Heat is a form of energy.", "Yes – the work of drilling was turned into heat."), [("Heat is a liquid that flows out of metal.", "Endless heat could not come from a fixed amount of liquid."),
                                                                                                   ("Cannons are made of hot metal.", "The heat came from the drilling."), ("Heat cannot be measured.", "Heat can be measured in joules.")],
                    hint="Where did the 'endless' heat come from?", reason="Rumford's observation showed that heat is energy, made from the work of drilling.", skill="Reasoning"),
    "s9u10v1k6": mt("s9u10v1k6q", "M", O, "Match each word to its meaning.",
                    [("heat", "thermal energy flowing from hotter to cooler, in joules"), ("temperature", "the average kinetic energy of the particles, in °C"), ("thermal energy", "the total energy of all the particles")],
                    hint="Temperature is an average.", reason="Heat and temperature are different things."),
    "s9u10v1k7": mt("s9u10v1k7q", "M", O, "Match each to its thermal energy and temperature.",
                    [("a bathtub of water at room temperature", "more thermal energy, because it has more particles"), ("a cup of water at room temperature", "less thermal energy, but the same temperature")],
                    hint="Same temperature, different amounts of water.", reason="Temperature is the average; thermal energy is the total.", skill="Application"),
}

# ---------------------------------------------------------------- 10.2 Energy conservation
O = "O2"
AT["10.2"] = {"s9u10v2k1": 4.7, "s9u10v2k2": 9.2, "s9u10v2k3": 13.6, "s9u10v2k4": 22.9, "s9u10v2k5": 27.0, "s9u10v2k6": 32.7, "s9u10v2k7": 42.6}
QS["10.2"] = {
    "s9u10v2k1": fill("s9u10v2k1q", O, "The Law of Conservation of Energy says energy can't be created or ______.", ["destroyed"],
                      "Energy can only be transferred.", "Energy can't be created or destroyed."),
    "s9u10v2k2": fill("s9u10v2k2q", O, "Energy is only transferred from one store to another, so the total amount of energy stays the ______.", ["same", "constant"],
                      "Nothing is gained or lost overall.", "The total energy stays the same."),
    "s9u10v2k3": mt("s9u10v2k3q", "M", O, "A pendulum swings. Match each position to its main energy store.",
                    [("at the highest point", "gravitational potential energy"), ("at the lowest point, moving fastest", "kinetic energy")],
                    hint="Height or speed?", reason="A pendulum swaps potential and kinetic energy as it swings."),
    "s9u10v2k4": fill("s9u10v2k4q", O, "An old lamp is supplied with 100 J and gives 10 J of light. What is its efficiency, as a percentage?", [value(10, "%", "percent", "per cent")],
                      "useful output ÷ total input × 100", "10 ÷ 100 × 100 = 10%.", mis=[([value(90)], "90 J is wasted as heat. Efficiency uses the useful output: 10 J.")], skill="Application"),
    "s9u10v2k5": mc("s9u10v2k5q", "M", O, "Which lamp wastes more energy as heat?",
                    ("the old incandescent lamp", "Yes – 90 J of every 100 J becomes heat."), [("the LED lamp", "The LED wastes only 25 J of every 100 J."), ("both the same", "They waste very different amounts."),
                                                                                             ("neither wastes any", "Both waste some energy as heat.")],
                    hint="Compare the heat for every 100 J supplied.", reason="Incandescent: 90 J heat; LED: 25 J heat.", skill="Data"),
    "s9u10v2k6": mt("s9u10v2k6q", "M", O, "For every 100 J supplied, match each lamp to its energy output.",
                    [("incandescent lamp", "10 J of light and 90 J of heat"), ("LED lamp", "75 J of light and 25 J of heat")],
                    hint="Which is more efficient?", reason="Light + heat = 100 J in both: energy is conserved.", skill="Data"),
    "s9u10v2k7": ex("s9u10v2k7q", "H", O, "The 'lost' energy from a lamp has not vanished. Where has it gone, and why do efficient devices help the environment?",
                    [("it has gone to stores that are not useful, mostly heat", ["heat|thermal|surroundings|not useful|wasted"]), ("efficient devices waste less, so less energy/fuel is needed", ["waste less|less energy|less fuel|less electricity|environment"])],
                    "The energy has gone to stores that are not useful, mostly heat in the surroundings. Efficient devices waste less, so less energy has to be generated, which helps protect the environment.",
                    hint="Energy is conserved – so where is it?", need=2),
}

# ---------------------------------------------------------------- 10.3 Heat dissipation
O = "O3"
AT["10.3"] = {"s9u10v3k1": 8.8, "s9u10v3k2": 20.1, "s9u10v3k3": 26.6, "s9u10v3k4": 39.9, "s9u10v3k5": 52.9, "s9u10v3k6": 62.7, "s9u10v3k7": 70.7}
QS["10.3"] = {
    "s9u10v3k1": mc("s9u10v3k1q", "M", O, "Why does a freshly baked pie cool down?",
                    ("Heat flows from the pie into the cooler air.", "Yes – thermal energy spreads from hotter to cooler."), [("Cold flows from the air into the pie.", "It is heat that flows, from hot to cold."),
                                                                                                                  ("The pie's energy is destroyed.", "Energy cannot be destroyed – it spreads into the air."), ("The pie makes cold.", "The pie loses heat to the air.")],
                    hint="Heat always flows from …", reason="Heat dissipation: from a hotter region to a cooler one.", skill="Reasoning"),
    "s9u10v3k2": mt("s9u10v3k2q", "M", O, "Match each system to what it exchanges with its surroundings.",
                    [("open system", "both energy and matter"), ("closed system", "only energy")],
                    hint="An open pan of soup loses steam; a sealed tin does not.", reason="A closed system can still exchange energy."),
    "s9u10v3k3": fill("s9u10v3k3q", O, "A vacuum flask keeps drinks hot or cold for longer. What slows the flow of heat?", ["insulation", "insulator", "the vacuum", "vacuum"],
                      "Ins…", "Insulation, like the vacuum in a flask, slows the flow of heat."),
    "s9u10v3k4": ex("s9u10v3k4q", "H", O, "Explain how an African elephant's huge, thin ears help it keep cool.",
                    [("large surface area", ["surface area|large|big"]), ("so heat dissipates and the blood cools quickly", ["blood|heat|cool|dissipat"])],
                    "Huge, thin ears give a large surface area, so heat dissipates from the blood into the air quickly and the elephant cools down.",
                    hint="Think about surface area.", need=2),
    "s9u10v3k5": fill("s9u10v3k5q", O, "In the first five minutes the tea cools by 16 °C. If it started at 80 °C, what was its temperature after five minutes, in °C?", [value(64, "°C", "degrees", "C")],
                      "Subtract the fall from the start temperature.", "80 − 16 = 64 °C.", mis=[([value(96)], "The tea is cooling, so subtract.")], skill="Data"),
    "s9u10v3k6": mt("s9u10v3k6q", "M", O, "Match each time interval to how much the tea cooled.",
                    [("the first 5 minutes", "16 °C"), ("between 30 and 40 minutes", "only 5 °C")],
                    hint="The curve gets less steep.", reason="Cooling slows as the tea gets closer to room temperature.", skill="Data"),
    "s9u10v3k7": fill("s9u10v3k7q", O, "The room is at 22 °C. What temperature will the tea finally reach, in °C?", [value(22, "°C", "degrees", "C")],
                      "Heat flows until both are at the same temperature.", "It cools until it reaches room temperature, 22 °C.", mis=[([value(0)], "It stops cooling when it reaches the temperature of the room.")], skill="Data"),
}

# ---------------------------------------------------------------- 10.4 How is thermal energy transferred?
O = "O4"
AT["10.4"] = {"s9u10v4k1": 12.8, "s9u10v4k2": 47.9, "s9u10v4k3": 61.9, "s9u10v4k4": 72.3, "s9u10v4k5": 80.1, "s9u10v4k6": 82.5, "s9u10v4k7": 88.0}
QS["10.4"] = {
    "s9u10v4k1": mc("s9u10v4k1q", "M", O, "PREDICT: rods of copper, steel and glass are heated at one end, with a pin waxed to the far end. On which rod will the pin fall off first?",
                    ("copper", "Yes – after about 40 seconds."), [("steel", "Steel conducts, but more slowly – about 3 minutes."), ("glass", "Glass is an insulator; its pin stayed in place."),
                                                                 ("all at the same time", "The materials conduct heat at very different rates.")],
                    hint="Which is the best conductor?", reason="Copper is the best conductor of the three.", skill="Prediction"),
    "s9u10v4k2": ex("s9u10v4k2q", "H", O, "Explain the order in which the pins fell.",
                    [("heat travels by conduction – particles vibrate and pass vibrations along", ["conduct|vibrat"]), ("copper has free electrons that carry energy fast; glass has none (insulator)", ["free electron|electron|insulat|glass"])],
                    "Heat travels by conduction: particles at the hot end vibrate faster and pass the vibrations along. Copper also has free electrons that carry energy quickly, so it is best; glass has no free electrons, so it is an insulator.",
                    hint="What do metals have that glass does not?", need=2),
    "s9u10v4k3": fill("s9u10v4k3q", O, "Conduction happens mainly in which state of matter?", ["solids", "solid"],
                      "Particles touching closely.", "Conduction is mainly in solids, where particles are close together."),
    "s9u10v4k4": cloze("s9u10v4k4q", O, "Complete the sentence about convection.", "Heated fluid becomes less {0} and rises; cooler fluid sinks to take its place, making a convection {1}.",
                       [["dense"], ["current"]], "How does a heater warm a whole room?", "Less dense → rises; denser → sinks: a convection current."),
    "s9u10v4k5": fill("s9u10v4k5q", O, "Radiation transfers heat by which kind of waves?", ["infrared", "infra-red", "IR"],
                      "Not visible to our eyes.", "Infrared waves need no medium, so they cross space."),
    "s9u10v4k6": mt("s9u10v4k6q", "M", O, "Match each way of transferring heat to how it works.",
                    [("conduction", "through direct contact, mainly in solids"), ("convection", "currents in liquids and gases"), ("radiation", "infrared waves, even through empty space")],
                    hint="Which one can cross space?", reason="Three ways: conduction, convection and radiation."),
    "s9u10v4k7": mt("s9u10v4k7q", "M", O, "Match each surface to how it deals with infrared radiation.",
                    [("dull black", "absorbs and emits it best"), ("shiny white or silver", "reflects it")],
                    hint="Why are solar panels dark?", reason="Dark, dull surfaces absorb; shiny surfaces reflect."),
}

# ---------------------------------------------------------------- 10.5 Cooling by evaporation
O = "O5"
AT["10.5"] = {"s9u10v5k1": 10.5, "s9u10v5k2": 13.1, "s9u10v5k3": 19.1, "s9u10v5k4": 25.5, "s9u10v5k5": 37.4, "s9u10v5k6": 59.3, "s9u10v5k7": 67.6}
QS["10.5"] = {
    "s9u10v5k1": ex("s9u10v5k1q", "H", O, "Explain why a liquid's temperature drops as it evaporates.",
                    [("the fastest (most energetic) particles escape", ["fast|energ|escape"]), ("so the particles left behind have less energy on average", ["left|average|less energy|lower"])],
                    "The fastest particles near the surface escape as vapour. The particles left behind have less energy on average, so the temperature of the liquid drops.",
                    hint="Which particles leave first?", need=2),
    "s9u10v5k2": fill("s9u10v5k2q", O, "What is this kind of cooling called?", ["cooling by evaporation", "evaporation", "evaporative cooling"],
                      "The liquid turns to vapour below its boiling point.", "Cooling by evaporation."),
    "s9u10v5k3": mc("s9u10v5k3q", "M", O, "Why does sweating cool you down?",
                    ("Evaporating sweat carries heat away from your skin.", "Yes – the fastest particles leave, taking energy with them."), [("Sweat is colder than your body.", "Sweat comes out warm; it cools as it evaporates."),
                                                                                                                       ("Sweat stops your heart beating fast.", "It is about evaporation, not heart rate."), ("Sweat reflects sunlight.", "Sweat cools by evaporating.")],
                    hint="What happens to sweat on your skin?", reason="Evaporation takes energy away from the skin.", skill="Application"),
    "s9u10v5k4": fill("s9u10v5k4q", O, "Name one factor that makes evaporation faster.", ["higher temperature", "/temperature|hot|warm|wind|breez|dry|humid|surface area|spread/i"],
                      "Think of drying washing.", "Higher temperature, wind, dry air and a larger surface area all speed up evaporation."),
    "s9u10v5k5": mt("s9u10v5k5q", "M", O, "Match each word to its meaning.",
                    [("heat", "energy transferred from hotter to cooler"), ("temperature", "the average kinetic energy of the particles")],
                    hint="One is energy moving; one is an average.", reason="Heat and temperature are different."),
    "s9u10v5k6": fill("s9u10v5k6q", O, "How does heat travel from the Sun to the Earth?", ["radiation", "by radiation", "infrared radiation"],
                      "There are no particles in space.", "By radiation: infrared waves need no medium.", mis=[(["conduction", "convection"], "Space is almost a vacuum, so only radiation can cross it.")]),
    "s9u10v5k7": mt("s9u10v5k7q", "M", O, "Match each way of drying washing faster to the factor it uses.",
                    [("hang it on a sunny day", "higher temperature"), ("hang it on a windy day", "wind carries the vapour away"), ("spread it out", "larger surface area")],
                    hint="Each one speeds up evaporation.", reason="Temperature, wind, dry air and surface area all affect evaporation.", skill="Application"),
}
