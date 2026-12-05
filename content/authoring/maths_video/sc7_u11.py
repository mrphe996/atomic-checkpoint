# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 11 Energy – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 11.1 Energy stores
O = "O1"
AT["11.1"] = {"s7u11v1k1": 42.8, "s7u11v1k2": 64.8, "s7u11v1k3": 79.9, "s7u11v1k4": 100.0, "s7u11v1k5": 115.0, "s7u11v1k6": 130.6, "s7u11v1k7": 143.7}
QS["11.1"] = {
    "s7u11v1k1": mc("s7u11v1k1q", "M", O, "Which of these has the most kinetic energy?",
                    ("a truck speeding along a motorway", "Yes – it is heavy and moving fast."), [("a truck parked in a car park", "A parked truck is not moving, so it has no kinetic energy."),
                                                                                            ("a person walking slowly", "Slow and light – much less kinetic energy than a speeding truck."), ("a ball resting on the floor", "It is not moving.")],
                    hint="Kinetic energy is the energy of moving objects.", reason="The faster (and heavier) an object moves, the more kinetic energy it has.", skill="Application"),
    "s7u11v1k2": mt("s7u11v1k2q", "M", O, "Match each object to its main energy store.",
                    [("a book on a high shelf", "gravitational potential"), ("a speeding truck", "kinetic"), ("a battery", "chemical")],
                    hint="Height, movement, or bonds between atoms?", reason="Higher → gravitational potential; moving → kinetic; food, fuels and batteries → chemical."),
    "s7u11v1k3": cloze("s7u11v1k3q", O, "Complete the sentences.", "Energy is measured in {0}. 1 kilojoule = {1} joules, so a 1000 kJ chocolate bar stores {2} joules.",
                       [["joules", "joule", "J"], ["1000", "1 000", "1,000"], ["1000000", "1 000 000", "1,000,000", "a million", "one million"]],
                       "Kilo means a thousand.", "1 kJ = 1000 J, so 1000 kJ = 1 000 000 J.", skill="Application"),
    "s7u11v1k4": fill("s7u11v1k4q", O, "Nuclear energy is stored in which part of an atom?", ["nucleus", "the nucleus", "centre", "center"],
                      "It is the centre of the atom.", "Nuclear energy is stored in the nucleus, the centre of an atom."),
    "s7u11v1k5": mt("s7u11v1k5q", "M", O, "Match each example to its energy store.",
                    [("the stretched springs of a trampoline", "elastic potential"), ("a hot geyser", "thermal"), ("the fuel in a nuclear power station", "nuclear")],
                    hint="Stretched or squashed → elastic.", reason="Elastic potential, thermal and nuclear are three more energy stores.", skill="Application"),
    "s7u11v1k6": ex("s7u11v1k6q", "M", O, "A tennis ball dropped from higher up bounces higher. Explain why, using energy.",
                    [("it starts with more gravitational potential energy", ["gravitational|potential|gpe|more energy"]), ("so more energy is available for the bounce", ["bounce|kinetic|more|transfer"])],
                    "A ball dropped from higher up starts with more gravitational potential energy, so more energy is transferred to make it bounce higher.",
                    hint="Which energy store depends on height?", need=2),
    "s7u11v1k7": fill("s7u11v1k7q", O, "The ball bounces to about 70% of its drop height. Predict the bounce height, in cm, for a drop of 250 cm.",
                      ["175", "/^\\s*(about\\s+)?(17[0-9]|180)\\s*(cm|centimetres)?\\s*\\.?\\s*$/i"],
                      "Find 70% of 250 cm.", "70% of 250 = 0.7 × 250 = 175 cm.", mis=[(["250"], "The bounce is always lower than the drop: about 70% of it."), (["75"], "That is 30%. Find 70%: 0.7 × 250.")], skill="Data"),
}

# ---------------------------------------------------------------- 11.2 Transferring energy
O = "O2"
AT["11.2"] = {"s7u11v2k1": 6.5, "s7u11v2k2": 22.1, "s7u11v2k3": 49.3, "s7u11v2k4": 81.8, "s7u11v2k5": 93.5, "s7u11v2k6": 106.2, "s7u11v2k7": 131.1}
QS["11.2"] = {
    "s7u11v2k1": cloze("s7u11v2k1q", O, "Complete the key idea.", "Energy cannot be {0} or {1}. It can only be {2} from one store to another.",
                       [["created", "destroyed", "made"], ["destroyed", "created", "made"], ["transferred", "moved"]], "This is the law of conservation of energy.",
                       "Energy is never created or destroyed – only transferred between stores."),
    "s7u11v2k2": fill("s7u11v2k2q", O, "When you lift a box, energy moves from the chemical store in your muscles to which store of the box? (two words)", ["gravitational potential", "gravitational potential energy", "gravitational", "GPE"],
                      "The box is now higher up.", "Chemical store (muscles) → gravitational potential store (box).", mis=[(["kinetic"], "Once it is on the shelf the box is still; its height gives it gravitational potential energy.")]),
    "s7u11v2k3": mc("s7u11v2k3q", "M", O, "PREDICT: a ball is dropped from 1 m onto a hard floor. How high will it bounce?",
                    ("lower than 1 m", "Yes – some energy is transferred to the surroundings."), [("exactly 1 m", "Some energy is transferred to the surroundings when it hits the floor."),
                                                                                         ("higher than 1 m", "The ball cannot gain extra energy from nowhere."), ("it will not bounce at all", "It does bounce, but not as high.")],
                    hint="Do you hear a thud when it lands?", reason="Energy goes to sound and heat, so less is left for the bounce.", skill="Prediction"),
    "s7u11v2k4": ex("s7u11v2k4q", "H", O, "Explain why the ball did not bounce back to 1 m, even though energy is never destroyed.",
                    [("some energy transferred to the surroundings as sound and heat", ["sound|heat|thermal|surroundings"]), ("less energy left in the ball", ["less|left|not enough|lost from the ball"])],
                    "When the ball hit the floor, some energy was transferred to the surroundings as sound and heat. The energy was not destroyed, but less was left in the ball, so it could not reach 1 m.",
                    hint="Where did some of the energy go?", need=2),
    "s7u11v2k5": cloze("s7u11v2k5q", O, "Complete the sentence about heating.", "Thermal energy is transferred by heat from a {0} place to a {1} one.",
                       [["hotter", "hot", "warmer"], ["colder", "cold", "cooler"]], "Which way does heat flow on a stove?", "Heat flows from hotter to colder: flame → pot → water."),
    "s7u11v2k6": mt("s7u11v2k6q", "M", O, "Match each way of transferring energy to an example.",
                    [("mechanically", "a force lifts a box"), ("electrically", "a current makes a fan spin"), ("by heat", "a flame warms a pot"), ("by waves", "sunlight reaches the Earth")],
                    hint="There are four main ways.", reason="Energy is transferred mechanically, electrically, by heat and by waves.", skill="Application"),
    "s7u11v2k7": mt("s7u11v2k7q", "M", O, "Match each stage of a rocket launch to the energy store or transfer.",
                    [("before launch, in the fuel", "chemical store"), ("as the rocket speeds up", "kinetic store"), ("as the rocket climbs", "gravitational potential store"),
                     ("released to the surroundings", "heat, light and sound")],
                    hint="Follow the energy from the fuel.", reason="A flow diagram shows the stores and transfers in stages.", skill="Application"),
}

# ---------------------------------------------------------------- 11.3 Efficiency
O = "O3"
AT["11.3"] = {"s7u11v3k1": 7.2, "s7u11v3k2": 18.5, "s7u11v3k3": 28.0, "s7u11v3k4": 34.1, "s7u11v3k5": 43.4, "s7u11v3k6": 60.5, "s7u11v3k7": 67.1}
QS["11.3"] = {
    "s7u11v3k1": mt("s7u11v3k1q", "M", O, "Match each device to the energy it is designed to give usefully.",
                    [("a lamp", "light"), ("a fan", "kinetic energy of the blades"), ("a loudspeaker", "sound"), ("a kettle", "heating the water")],
                    hint="What is each device for?", reason="Anything else, like the warmth of a lamp, is wasted energy.", skill="Application"),
    "s7u11v3k2": fill("s7u11v3k2q", O, "An old tungsten bulb turns 15% of its energy into light. What percentage becomes heat?", [value(85, "%", "percent", "per cent")],
                      "All the energy has to go somewhere: 100% in total.", "100% − 15% = 85% heat.", mis=[([value(15)], "15% is the light. The rest is heat: 100 − 15.")], skill="Application"),
    "s7u11v3k3": mt("s7u11v3k3q", "M", O, "Match each lamp to the percentage of its energy that becomes light.",
                    [("tungsten bulb", "15%"), ("fluorescent lamp", "80%"), ("LED", "90%")],
                    hint="The LED is the most efficient.", reason="The more energy that becomes light, the more efficient the lamp.", skill="Data"),
    "s7u11v3k4": cloze("s7u11v3k4q", O, "Complete the sentence.", "Most energy transfers waste some energy to the surroundings, usually as {0} or {1}.",
                       [["heat", "sound", "thermal"], ["sound", "heat", "thermal"]], "What can you feel near a lamp, and hear near a fan?", "Wasted energy is usually heat or sound."),
    "s7u11v3k5": cloze("s7u11v3k5q", O, "Complete the sentences.", "Wasted energy spreads out, or {0}, and becomes less useful. {1} tells us how much of the energy we put in is transferred usefully.",
                       [["dissipates", "dissipate"], ["efficiency", "Efficiency"]], "Starts with d…; starts with e…", "Energy dissipates; efficiency = how much is transferred usefully."),
    "s7u11v3k6": mc("s7u11v3k6q", "M", O, "Each lamp gives about the same light. Which would cost the least to run?",
                    ("the LED, using about 9 W", "Yes – it uses the least electrical power for the same light."), [("the tungsten bulb, using 60 W", "It uses the most power, because it wastes most as heat."),
                                                                                                       ("they all cost the same", "They give the same light, but use very different power.")],
                    hint="Less power → less electricity to pay for.", reason="The most efficient lamp uses the least power for the same light.", skill="Data"),
    "s7u11v3k7": ex("s7u11v3k7q", "H", O, "Why does the tungsten bulb need so much more power than the LED for the same amount of light?",
                    [("it wastes most of its energy as heat", ["heat|thermal|wast"]), ("it is less efficient: only 15% becomes light", ["efficien|15|less light|small"])],
                    "The tungsten bulb wastes about 85% of its energy as heat; only 15% becomes light, so it needs much more power to give the same light. It is far less efficient than the LED.",
                    hint="Where does most of the tungsten bulb's energy go?", need=2),
}

# ---------------------------------------------------------------- 11.4 Sound
O = "O4"
AT["11.4"] = {"s7u11v4k1": 9.4, "s7u11v4k2": 41.5, "s7u11v4k3": 63.6, "s7u11v4k4": 102.7, "s7u11v4k5": 150.9, "s7u11v4k6": 186.8, "s7u11v4k7": 223.6}
QS["11.4"] = {
    "s7u11v4k1": mc("s7u11v4k1q", "M", O, "PREDICT: a bell rings inside a sealed jar while a pump removes the air. What will happen to the sound?",
                    ("It will get quieter and quieter.", "Yes – there are fewer particles to carry the vibrations."), [("It will get louder.", "Removing air leaves fewer particles to carry sound."),
                                                                                                           ("It will stay the same.", "Sound needs particles to travel."), ("The bell will stop moving.", "The bell keeps moving; we just cannot hear it.")],
                    hint="What does sound need to travel through?", reason="Sound is a vibration passed from particle to particle.", skill="Prediction"),
    "s7u11v4k2": ex("s7u11v4k2q", "H", O, "Explain why the sound faded, even though the bell was still moving.",
                    [("sound is passed from particle to particle", ["particle"]), ("fewer particles as the air is removed / none in a vacuum", ["fewer|vacuum|no air|less air|removed"])],
                    "Sound is a vibration passed from particle to particle. As the air was pumped out, there were fewer particles to carry the vibrations, and in a vacuum there are none, so sound cannot travel.",
                    hint="What carries the vibrations from the bell to your ear?", need=2),
    "s7u11v4k3": cloze("s7u11v4k3q", O, "Complete the sentences.", "Sound is made when objects {0}. Sound travels fastest in {1}, where the particles are closest together.",
                       [["vibrate", "vibrates"], ["solids", "solid"]], "Think about a violin string.", "Sound comes from vibrations, and it is fastest in solids."),
    "s7u11v4k4": fill("s7u11v4k4q", O, "Sound travels at about 340 m/s in air, and about four times faster in water. About how fast does it travel in water, in m/s?", [value(1360, "m/s", "metres per second")],
                      "Multiply by 4.", "340 × 4 = 1360 m/s.", mis=[([value(85)], "Faster means multiply, not divide.")], skill="Data"),
    "s7u11v4k5": mt("s7u11v4k5q", "M", O, "Match each use of sound to who uses it.",
                    [("echolocation to find prey", "bats and dolphins"), ("sonar to map the seabed", "ships"), ("ultrasound pictures of the inside of the body", "doctors"),
                     ("soft walls that absorb sound", "concert halls")],
                    hint="Which uses sound too high for us to hear?", reason="Echoes can be timed to find distances – or absorbed when they are not wanted.", skill="Application"),
    "s7u11v4k6": mt("s7u11v4k6q", "M", O, "Match each renewable resource to the energy it uses.",
                    [("solar panels", "the energy of sunlight"), ("wind turbines", "the kinetic energy of the wind"), ("hydropower", "the gravitational potential energy of water behind a dam")],
                    hint="Sun, wind, water.", reason="Renewable resources never run out, unlike fossil fuels."),
    "s7u11v4k7": fill("s7u11v4k7q", O, "A tungsten lamp uses 100 J. It turns 15% into light. How much energy is wasted as heat, in J?", [value(85, "J", "joules")],
                      "100 J − the 15 J of light.", "100 − 15 = 85 J wasted as heat.", mis=[([value(15)], "15 J is the useful light. The rest is wasted.")], skill="Application"),
}
