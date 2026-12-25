# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 10 Transfer of Thermal Energy – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop.
These videos are short, so the pauses come every few sentences."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 10.1 Heat and temperature
O = "O1"
AT["10.1"] = {"s9u10v1k1": 30.9, "s9u10v1k2": 46.1, "s9u10v1k3": 53.5, "s9u10v1k4": 55.0, "s9u10v1k5": 62.4, "s9u10v1k6": 74.7, "s9u10v1k7": 78.4}
QS["10.1"] = {
    "s9u10v1k1": fill("s9u10v1k1q", O, "The Sun is our planet's main source of which kind of energy – the energy of moving, vibrating particles?", ["thermal", "thermal energy", "heat", "heat energy"],
                      "You feel it on your skin when the Sun shines.", "The Sun is our main source of thermal energy."),
    "s9u10v1k2": mc("s9u10v1k2q", "M", O, "A bathtub and a cup of water are both at room temperature. Which holds more thermal energy?",
                    ("the bathtub", "Yes – it has far more particles."), [("the cup", "The cup has far fewer particles."), ("both the same", "Same temperature, but the bathtub has many more particles."),
                                                                         ("neither has any", "Anything with moving particles has thermal energy.")],
                    hint="Thermal energy is the TOTAL energy of all the particles.", reason="Same temperature ≠ same thermal energy: the bath has far more particles.", skill="Reasoning"),
    "s9u10v1k3": cloze("s9u10v1k3q", O, "Complete the sentence about heat.", "Heat flows from a {0} object to a {1} one, until both reach the same {2}.",
                       [["hotter", "hot", "warmer"], ["cooler", "colder", "cold"], ["temperature"]], "Which way does heat flow?", "Heat flows from hot to cold until the temperatures are equal."),
    "s9u10v1k4": fill("s9u10v1k4q", O, "Heat is energy. What unit is it measured in?", ["joules", "joule", "J", "kilojoules", "kJ", "joules (J)", "J (joules)"],
                      "The same unit as all energy.", "Heat is measured in joules (J); temperature in °C.", mis=[(["degrees", "°C", "celsius"], "Degrees Celsius measure temperature. Which unit do we use for every kind of energy?")]),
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
    "s9u10v2k2": fill("s9u10v2k2q", O, "Energy is only transferred from one store to another, so the total amount of energy stays the ______.", ["same", "constant", "unchanged", "exactly the same"],
                      "Nothing is gained or lost overall.", "The total energy stays the same."),
    "s9u10v2k3": mt("s9u10v2k3q", "M", O, "A pendulum swings. Match each position to its main energy store.",
                    [("at the highest point", "gravitational potential energy"), ("at the lowest point, moving fastest", "kinetic energy")],
                    hint="Height or speed?", reason="A pendulum swaps potential and kinetic energy as it swings."),
    "s9u10v2k4": fill("s9u10v2k4q", O, "An old lamp is supplied with 100 J and gives 10 J of light. What is its efficiency, as a percentage?", ["10%", value(10, "%", "percent", "per cent")],
                      "useful output ÷ total input × 100", "10 ÷ 100 × 100 = 10%.", mis=[([value(90)], "90 J is wasted as heat. Efficiency uses the useful output: 10 J.")], skill="Application"),
    "s9u10v2k5": mc("s9u10v2k5q", "M", O, "Which lamp wastes more energy as heat?",
                    ("the old incandescent lamp", "Yes – 90 J of every 100 J becomes heat."), [("the LED lamp", "The LED wastes only 25 J of every 100 J."), ("both the same", "They waste very different amounts."),
                                                                                             ("neither wastes any", "Both waste some energy as heat.")],
                    hint="Compare the heat for every 100 J supplied.", reason="Incandescent: 90 J heat; LED: 25 J heat.", skill="Data"),
    "s9u10v2k6": mt("s9u10v2k6q", "M", O, "For every 100 J supplied, match each lamp to its energy output.",
                    [("incandescent lamp", "10 J of light and 90 J of heat"), ("LED lamp", "75 J of light and 25 J of heat")],
                    hint="Which is more efficient?", reason="Light + heat = 100 J in both: energy is conserved. These are the example figures of the video; real lamps turn less into light, but the order is the same.", skill="Data"),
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
    "s9u10v3k3": fill("s9u10v3k3q", O, "A vacuum flask keeps drinks hot or cold for longer. What slows the flow of heat?", ["insulation", "insulator", "the vacuum", "vacuum", "/^(?!(?:(?!\\bnot\\b|n['’]?t\\b).)*\\b(?:conduct(?:s|ed|ing|ors?)?|metal)\\b)(?:(?!\\bnot\\b|n['’]?t\\b).)*(?:\\binsulat|\\bvacuum\\b|\\bno air\\b)/i"],
                      "Ins…", "Insulation, like the vacuum in a flask, slows the flow of heat."),
    "s9u10v3k4": ex("s9u10v3k4q", "H", O, "Explain how an African elephant's huge, thin ears help it keep cool.",
                    [("large surface area", ["surface area|large|big"]), ("so heat dissipates and the blood cools quickly", ["blood|heat|cool|dissipat"])],
                    "Huge, thin ears give a large surface area, so heat dissipates from the blood into the air quickly and the elephant cools down.",
                    hint="Think about surface area.", need=2),
    "s9u10v3k5": fill("s9u10v3k5q", O, "In the first five minutes the tea cools by 16 °C. If it started at 80 °C, what was its temperature after five minutes, in °C?", [value(64, "°C", "degrees", "C"), "/^\\s*(?:it (?:is|was) )?64\\s*(?:°|degrees?)\\s*(?:c|celsius)?\\s*\\.?\\s*$/i"],
                      "Subtract the fall from the start temperature.", "80 − 16 = 64 °C.", mis=[([value(96)], "The tea is cooling, so subtract.")], skill="Data"),
    "s9u10v3k6": mt("s9u10v3k6q", "M", O, "Match each time interval to how much the tea cooled.",
                    [("the first 5 minutes", "16 °C"), ("between 30 and 40 minutes", "only 5 °C")],
                    hint="The curve gets less steep.", reason="Cooling slows as the tea gets closer to room temperature.", skill="Data"),
    "s9u10v3k7": fill("s9u10v3k7q", O, "The room is at 22 °C. What temperature will the tea finally reach, in °C?", [value(22, "°C", "degrees", "C"), "/^\\s*(?:(?:it (?:is|will (?:be|reach)) )|room temperature,?\\s*)?22\\s*(?:°|degrees?)\\s*(?:c|celsius)?\\s*\\.?\\s*$/i"],
                      "Heat flows until both are at the same temperature.", "The tea cools to room temperature, 22 °C. The smaller the difference between tea and room, the more slowly heat flows.", mis=[([value(0)], "It stops cooling when it reaches the temperature of the room.")], skill="Data"),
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
    "s9u10v4k5": fill("s9u10v4k5q", O, "Radiation transfers heat by which kind of waves?", ["infrared", "infra-red", "IR", "infrared waves", "infrared radiation", "electromagnetic", "electromagnetic waves"],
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
    "s9u10v5k4": fill("s9u10v5k4q", O, "Name one factor that makes evaporation faster.", ["higher temperature", "/^(?!.*\\b(?:no|not|never|less|low|lower|small|smaller|cold|colder|cool|cooler|humid|humidity|damp|wet|still|\\w+n['’]t)\\b).*(?:temperature|\\bhot|heat|warm|sun|\\bwind(?:s|y|ier)?\\b|breez|blow|\\bfan\\b|air ?flow|moving air|\\bdry\\b|\\bdrier\\b|\\bsurface|\\barea|spread)/i", "/^.*\\b(?:low|lower|less|little|no|not)\\s+(?:\\w+\\s+)?humid/i"],
                      "Think of drying washing.", "Higher temperature, wind, dry air and a larger surface area all speed up evaporation.",
                      mis=[(["lower temperature", "/\\b(?:less|low|lower|small|smaller|cold|colder|cool|cooler|humid|humidity|damp|wet|still)\\b/i"], "That makes evaporation slower. What is the weather like when washing dries fastest?")]),
    "s9u10v5k5": mt("s9u10v5k5q", "M", O, "Match each word to its meaning.",
                    [("heat", "energy transferred from hotter to cooler"), ("temperature", "the average kinetic energy of the particles")],
                    hint="One is energy moving; one is an average.", reason="Heat and temperature are different."),
    "s9u10v5k6": fill("s9u10v5k6q", O, "How does heat travel from the Sun to the Earth?", ["radiation", "by radiation", "infrared radiation", "/^(?!(?:(?!\\bnot\\b|n['’]?t\\b).)*\\b(?:no|conduct\\w*|convect\\w*|radiators?)\\b)(?:(?!\\bnot\\b|n['’]?t\\b).)*\\b(?:radiat\\w*|infra[- ]?red|electromagnetic)\\b/i"],
                      "There are no particles in space.", "By radiation: infrared waves need no medium.", mis=[(["conduction", "convection"], "That way needs particles, and space is almost a vacuum. Which way of heat transfer needs none?")]),
    "s9u10v5k7": mt("s9u10v5k7q", "M", O, "Match each way of drying washing faster to the factor it uses.",
                    [("hang it on a sunny day", "higher temperature"), ("hang it on a windy day", "wind carries the vapour away"), ("spread it out", "larger surface area")],
                    hint="Each one speeds up evaporation.", reason="Temperature, wind, dry air and surface area all affect evaporation.", skill="Application"),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_101 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 10: Transfer of Thermal Energy.',
          "The Sun is our planet's main source of thermal energy: the energy of moving, vibrating particles.",
          'Understanding how it moves explains why we feel hot or cold, how we keep homes comfortable,',
          'and how many gadgets work.',
          'Thermal energy is the total kinetic and potential energy of all the particles in something.',
          'A bathtub and a cup of water at room temperature feel the same,',
          'but the bathtub holds far more thermal energy: it has far more particles.',
          'Heat is thermal energy flowing from a hotter object to a cooler one, until both reach the same temperature.',
          "It's measured in joules. In the 1790s, Count Rumford noticed drilling cannons made endless heat,",
          'showing that heat is a form of energy.',
          'Temperature measures how hot or cold something is: the average kinetic energy of its particles.',
          'Heat a kettle, and the particles move faster, so the temperature rises until the water boils.',
          "It's measured in degrees Celsius with a thermometer.",
]

L1 = lambda a, b=None: " ".join(OLD_101[a:(b or a) + 1])
OLD["10.1"] = ("s9u10_10.1_body.mp3", "s9u10_10.1_body.srt")
VIDEOS["10.1"] = [
    SC("hook", "Energy from the Sun",
       S(L1(4, 5), NOTE("The Sun: our main source of <b>thermal energy</b>.", 200, 180, 880, on="thermal")),
       S(L1(6, 7), NOTE("Why we feel hot or cold, how homes stay <b>comfortable</b>", 200, 330, 880, color=ORANGE, on="comfortable")),
       ASK("s9u10v1k1", "", "The Sun is our planet's main source of which kind of energy – the energy of moving, vibrating particles?")),
    SC("idea", "Thermal energy, heat and temperature",
       S(L1(8, 10), ART("bc", bath_cup(), 40, 130, 520), PA("bc", "pb", JIGGLE, 0.3, rep="end", at=0.2), PA("bc", "pc", JIGGLE, 0.3, rep="end", at=0.2),
         NOTE("The bath holds <b>more thermal energy</b>.", 140, 470, 1000, color=RED, on="bathtub", id="t1")),
       ASK("s9u10v1k2", "", "A bathtub and a cup of water are both at room temperature. Which holds more thermal energy?"),
       S(L1(11), OUT("bc", at=0.1), OUT("t1", at=0.1), NOTE("<b>Heat</b>: thermal energy flowing from hotter to cooler", 140, 150, 1000, color=ORANGE, at=0.6, id="t2")),
       ASK("s9u10v1k3", "", "Complete the sentence about heat."),
       S(L1(12), NOTE("Measured in <b>joules</b>", 140, 270, 1000, color=BLUE, on="joules", id="t3")),
       ASK("s9u10v1k4", "", "Heat is energy. What unit is it measured in?"),
       S(L1(13), NOTE("Rumford, 1790s: heat is a form of <b>energy</b>", 140, 390, 1000, color=GREY, on="showing", id="t4")),
       ASK("s9u10v1k5", "", "In the 1790s, Count Rumford noticed that drilling cannons made endless heat. What did this show?"),
       S(L1(14), *[OUT(f"t{i}", at=0.1) for i in (2, 3, 4)], NOTE("<b>Temperature</b>: the average kinetic energy of the particles", 140, 150, 1000, color=RED, at=0.6, id="t5")),
       ASK("s9u10v1k6", "", "Match each word to its meaning."),
       S(L1(15, 16), NOTE("Faster particles → higher temperature (°C)", 140, 290, 1000, color=GREEN, on="faster", id="t6")),
       ASK("s9u10v1k7", "", "Match each to its thermal energy and temperature.")),
]

OLD_102 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          "The Law of Conservation of Energy says energy can't be created or destroyed,",
          'only transferred from one store to another, so the total stays the same.',
          'A pendulum swaps potential and kinetic energy as it swings.',
          'Energy diagrams show this. For every 100 joules supplied,',
          'an old incandescent lamp gives only 10 joules of light and 90 joules of heat.',
          'An LED lamp gives 75 joules of light and only 25 of heat.',
          "The 'lost' energy hasn't vanished; it has gone to stores that aren't useful, mostly heat.",
          'Efficiency measures how much of the input energy becomes useful output.',
          'Efficient devices waste less, which helps protect the environment.',
]

L2 = lambda a, b=None: " ".join(OLD_102[a:(b or a) + 1])
OLD["10.2"] = ("s9u10_10.2.mp3", "s9u10_10.2.srt")
VIDEOS["10.2"] = [
    SC("idea", "Conservation of energy",
       S(L2(1), NOTE("Energy can't be <b>created or destroyed</b>.", 140, 150, 1000, color=RED, id="c1")),
       ASK("s9u10v2k1", "", "The Law of Conservation of Energy says energy can't be created or ______."),
       S(L2(2), NOTE("Only transferred: the total stays the <b>same</b>.", 140, 290, 1000, color=GREEN, on="transferred", id="c2")),
       ASK("s9u10v2k2", "", "Energy is only transferred from one store to another, so what happens to the total amount?"),
       S(L2(3), OUT("c1", at=0.1), OUT("c2", at=0.1), ART("pd", pendulum(), 40, 140, 600, at=0.5), HIDE("pd", "lk"), HIDE("pd", "lp"), PA("pd", "bob", SWING_BALL, 2.4, rep="end", on="pendulum"),
         SHOW("pd", "lp", on="potential"), SHOW("pd", "lk", on="kinetic")),
       ASK("s9u10v2k3", "", "A pendulum swings. Match each position to its main energy store."),
       S(L2(4, 5), OUT("pd", at=0.1), ART("lf", lamp_flow(), 40, 130, 600, at=0.5), HIDE("lf", "led"), NOTE("Old lamp: only <b>10 J</b> of light", R, 170, 540, color=YEL, on="10", id="c3")),
       ASK("s9u10v2k4", "", "An old lamp is supplied with 100 J and gives 10 J of light. What is its efficiency, as a percentage?"),
       S(L2(6), SHOW("lf", "led", on="LED"), NOTE("LED: <b>75 J</b> of light", R, 330, 540, color=GREEN, on="75", id="c4")),
       ASK("s9u10v2k5", "", "Which lamp wastes more energy as heat?"),
       ASK("s9u10v2k6", "", "For every 100 J supplied, match each lamp to its energy output."),
       S(L2(7, 9), OUT("lf", at=0.1), OUT("c3", at=0.1), OUT("c4", at=0.1), NOTE("'Lost' energy: mostly <b>heat</b>, not useful", 140, 150, 1000, color=RED, at=0.6), NOTE("<b>Efficient</b> devices waste less.", 140, 290, 1000, color=GREEN, on="Efficient")),
       ASK("s9u10v2k7", "", "The 'lost' energy from a lamp has not vanished. Where has it gone, and why do efficient devices help the environment?")),
]

OLD_103 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Heat dissipation is thermal energy spreading from a hotter region to a cooler one.',
          'A freshly baked pie cools as its heat flows into the cooler air.',
          'An ice pack on an injury absorbs heat from the skin.',
          'An open system exchanges both energy and matter with its surroundings; a closed system exchanges only energy.',
          'Insulation, as in a vacuum flask, slows the flow of heat, keeping drinks hot or cold for longer.',
          'Nature uses dissipation too.',
          "An African elephant's huge, thin ears give a large surface area, so blood cools quickly.",
          "And phones and laptops are designed to dissipate heat so they don't overheat.",
          'A cup of freshly made tea is left on a table in a room at 22 degrees Celsius.',
          'Its temperature is measured every few minutes.',
          'In the first five minutes the tea cools by 16 degrees. Between 30 and 40 minutes it cools by only 5 degrees.',
          'The curve gets less steep as the tea gets closer to room temperature.',
          'Pause and decide: why does the tea cool more slowly as time goes on,',
          'and what temperature will it finally reach?',
]

L3 = lambda a, b=None: " ".join(OLD_103[a:(b or a) + 1])
OLD["10.3"] = ("s9u10_10.3.mp3", "s9u10_10.3.srt")
VIDEOS["10.3"] = [
    SC("idea", "Heat dissipation",
       S(L3(1, 2), NOTE("Heat spreads from <b>hotter</b> to <b>cooler</b>: a pie cools.", 140, 150, 1000, color=ORANGE, id="h1")),
       ASK("s9u10v3k1", "", "Why does a freshly baked pie cool down?"),
       S(L3(3, 4), NOTE("<b>Open</b>: energy and matter · <b>closed</b>: energy only", 140, 290, 1000, color=BLUE, on="open", id="h2")),
       ASK("s9u10v3k2", "", "Match each system to what it exchanges with its surroundings."),
       S(L3(5), NOTE("<b>Insulation</b> slows heat flow: a vacuum flask", 140, 430, 1000, color=GREEN, on="Insulation", id="h3")),
       ASK("s9u10v3k3", "", "A vacuum flask keeps drinks hot or cold for longer. What slows the flow of heat?"),
       S(L3(6, 8), *[OUT(f"h{i}", at=0.1) for i in (1, 2, 3)], NOTE("Elephant ears: <b>large, thin</b> → blood cools fast", 140, 150, 1000, color=GREY, at=0.6, id="h4"), NOTE("Phones and laptops are designed to <b>shed heat</b>.", 140, 290, 1000, color=BLUE, on="phones", id="h5")),
       ASK("s9u10v3k4", "", "Explain how an African elephant's huge, thin ears help it keep cool.")),
    SC("life", "Real data: a cooling cup of tea",
       S(L3(9, 10), ART("tc", tea_curve(), 40, 140, 620), HIDE("tc", "ln"), SHOW("tc", "room", dur=0.1, on="22"), NOTE("Room at <b>22 °C</b>", R, 170, 540, color=BLUE, on="22", id="k1")),
       S(L3(11), SHOW("tc", "ln", dur=0.1, on="first"), DRAW("tc", "ln", 3.0, on="first"), NOTE("First 5 min: <b>−16 °C</b> · 30–40 min: <b>−5 °C</b>", R, 330, 540, color=RED, on="16", id="k2")),
       ASK("s9u10v3k5", "", "In the first five minutes the tea cools by 16 °C. If it started at 80 °C, what temperature was it after five minutes?"),
       S(L3(12), NOTE("Less steep near room temperature", R, 470, 540, color=GREEN, on="steep", id="k3")),
       ASK("s9u10v3k6", "", "Match each time interval to how much the tea cooled."),
       S(L3(13, 14)),
       ASK("s9u10v3k7", "", "The room is at 22 °C. What temperature will the tea finally reach, in °C?")),
]

OLD_104 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Rods of copper, steel and glass, all the same size, are heated at one end.',
          'A metal pin is stuck to the far end of each rod with a little wax.',
          'Predict: on which rod will the pin fall off first? Pause and decide.',
          'Watch. After about 40 seconds the wax on the copper rod melts and its pin falls.',
          'The steel pin falls after about 3 minutes. The pin on the glass rod is still in place.',
          'Explain what you saw. Heat travels along the rods by conduction.',
          'Particles at the hot end vibrate faster and pass the vibrations along.',
          'Metals like copper also have free electrons that carry energy quickly, so copper is the best conductor.',
          'Glass has no free electrons, so it is a poor conductor: an insulator. Pause and explain it in your own words.',
          'Conduction transfers heat through direct contact,',
          'mainly in solids: particles at the hot end of a spoon vibrate faster and pass the vibrations along.',
          'Metals conduct well; plastic, wood, wool and air are insulators.',
          'Convection happens in liquids and gases. Heated fluid becomes less dense and rises; cooler,',
          "denser fluid sinks to take its place, making a convection current. That's how a heater warms a whole room.",
          "Radiation transfers heat by infrared waves, with no medium needed: that's how the Sun's heat crosses space.",
          'Dull black surfaces absorb and emit it best; shiny white or silver surfaces reflect it.',
]

L4 = lambda a, b=None: " ".join(OLD_104[a:(b or a) + 1])
OLD["10.4"] = ("s9u10_10.4.mp3", "s9u10_10.4.srt")
VIDEOS["10.4"] = [
    SC("example", "Predict, watch, explain: three rods",
       S(L4(1, 2), ART("rd", rods(), 40, 140, 620)),
       S(L4(3), NOTE("Which pin falls <b>first</b>?", R, 170, 540, color=YEL, on="Predict", id="r0")),
       ASK("s9u10v4k1", "", "PREDICT: rods of copper, steel and glass are heated at one end, with a pin waxed to the far end. Which pin falls first?"),
       S(L4(4), PA("rd", "p1", PIN_DROP, 0.6, on="falls", fill="forwards")),
       S(L4(5), PA("rd", "p2", PIN_DROP, 0.6, on="steel", fill="forwards"), NOTE("Glass: still in place", R, 330, 540, color=GREY, on="glass", id="r1")),
       S(L4(6, 9), OUT("r0", at=0.1), OUT("r1", at=0.1), NOTE("Particles <b>vibrate</b> and pass it on.", R, 170, 540, color=ORANGE, at=0.6), NOTE("Metals: <b>free electrons</b> carry energy fast.", R, 330, 540, color=BLUE, on="free")),
       ASK("s9u10v4k2", "", "Explain the order in which the pins fell.")),
    SC("idea", "Conduction, convection, radiation",
       S(L4(10, 12), NOTE("<b>Conduction</b>: contact, mainly in solids", 140, 150, 1000, color=ORANGE, id="w1")),
       ASK("s9u10v4k3", "", "Conduction happens mainly in which state of matter?"),
       S(L4(13, 14), OUT("w1", at=0.1), ART("cv", convection(), 40, 140, 600, at=0.5), FLOW("cv", "loop", n=8, color=RED, lap=5.0, rep="end", r=7, on="rises"), PA("cv", "hot", FLICK, 0.8, rep="end", on="rises"),
         NOTE("<b>Convection</b>: liquids and gases", R, 170, 540, color=RED, on="Convection", id="w2")),
       ASK("s9u10v4k4", "", "Complete the sentence about convection."),
       S(L4(15), OUT("cv", at=0.1), OUT("w2", at=0.1), NOTE("<b>Radiation</b>: infrared waves, no medium needed", 140, 150, 1000, color=YEL, at=0.6, id="w3")),
       ASK("s9u10v4k5", "", "Radiation transfers heat by which kind of waves?"),
       ASK("s9u10v4k6", "", "Match each way of transferring heat to how it works."),
       S(L4(16), NOTE("Dull black <b>absorbs</b> · shiny silver <b>reflects</b>", 140, 290, 1000, color=INK, on="Dull", id="w4")),
       ASK("s9u10v4k7", "", "Match each surface to how it deals with infrared radiation.")),
]

OLD_105 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          "Even below boiling point, the fastest particles near a liquid's surface escape as vapour.",
          "The particles left behind have less energy on average, so the liquid's temperature drops.",
          'This is cooling by evaporation.',
          "That's why sweating cools you down: evaporating sweat carries heat away from your skin.",
          'Evaporation is faster at higher temperatures, in wind, in dry air, and with a larger surface area.',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: What is the difference between heat and temperature? Pause the video now.',
          'Answer: Heat is energy transferred; temperature is average kinetic energy.',
          'Question 2: Can energy be created or destroyed? Pause the video now.',
          'Answer: No, it can only be transferred.',
          'Question 3: How does heat travel from the Sun to the Earth? Pause the video now.',
          'Answer: By radiation.',
          'Question 4: Why does sweating cool you down? Pause the video now.',
          'Answer: The fastest particles evaporate, leaving cooler sweat behind.',
]

L5 = lambda a, b=None: " ".join(OLD_105[a:(b or a) + 1])
OLD["10.5"] = ("s9u10_10.5.mp3", "s9u10_10.5.srt")
VIDEOS["10.5"] = [
    SC("idea", "Cooling by evaporation",
       S(L5(1, 2), ART("ev", evaporation(), 40, 140, 600), HIDE("ev", "lab"), SHOW("ev", "lab", on="fastest"), PA("ev", "esc", FLOAT, 2.0, rep="end", on="escape", fill="forwards"),
         NOTE("Slower particles left: the liquid <b>cools</b>.", R, 170, 540, color=BLUE, on="less", id="e1")),
       ASK("s9u10v5k1", "", "Explain why a liquid's temperature drops as it evaporates."),
       S(L5(3), NOTE("<b>Cooling by evaporation</b>", R, 330, 540, color=GREEN, on="cooling", id="e2")),
       ASK("s9u10v5k2", "", "What is this kind of cooling called?"),
       S(L5(4), OUT("ev", at=0.1), OUT("e1", at=0.1), OUT("e2", at=0.1), NOTE("Evaporating sweat carries heat away from your <b>skin</b>.", 140, 150, 1000, color=ORANGE, at=0.6, id="e3")),
       ASK("s9u10v5k3", "", "Why does sweating cool you down?"),
       S(L5(5), NOTE("Faster when <b>warm</b>, windy, dry, or spread out", 140, 290, 1000, color=GREY, on="faster", id="e4")),
       ASK("s9u10v5k4", "", "Name one factor that makes evaporation faster."),
       ASK("s9u10v5k5", "", "Match each word to its meaning.")),
    SC("summary", "Your turn to shine",
       S(L5(6), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L5(7), OUT("q0", at=0.1), NOTE('1. What is the difference between heat and temperature?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L5(8), NOTE('Heat is energy transferred; temperature is the average kinetic energy.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L5(9), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Can energy be created or destroyed?', 200, 160, 880, color=YEL, id="q2", at=0.6), wait=3),
       S(L5(10), NOTE('No: it can only be transferred.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L5(11), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. How does heat travel from the Sun to the Earth?', 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK('s9u10v5k6', "", 'How does heat travel from the Sun to the Earth?'),
       S(L5(12), NOTE('By radiation.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L5(13), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why does sweating cool you down?', 200, 160, 880, color=YEL, id="q4", at=0.6)),
       ASK('s9u10v5k7', "", 'Match each way of drying washing faster to the factor it uses.'),
       S(L5(14), NOTE('The fastest particles evaporate, leaving cooler sweat.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
