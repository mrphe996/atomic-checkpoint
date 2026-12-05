# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 14 Astronomy – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 14.1 Asteroid collision with Earth
O = "O1"
AT["14.1"] = {"s9u14v1k1": 29.5, "s9u14v1k2": 43.6, "s9u14v1k3": 50.9, "s9u14v1k4": 56.6, "s9u14v1k5": 64.9, "s9u14v1k6": 84.3, "s9u14v1k7": 101.0, "s9u14v1k8": 128.5}
QS["14.1"] = {
    "s9u14v1k1": fill("s9u14v1k1q", O, "How many million years ago did a huge asteroid strike Earth?", [value(66, "million", "million years", "years")],
                      "It ended the age of the dinosaurs.", "66 million years ago."),
    "s9u14v1k2": mc("s9u14v1k2q", "M", O, "Where are most asteroids found?",
                    ("in the asteroid belt between Mars and Jupiter", "Yes."), [("between Earth and the Moon", "Most are much further out."),
                                                                                  ("inside the Sun", "Asteroids orbit the Sun."), ("beyond Neptune only", "Most are between Mars and Jupiter.")],
                    hint="Between two planets.", reason="Most asteroids are in the asteroid belt; gravity can pull some onto planets."),
    "s9u14v1k3": fill("s9u14v1k3q", O, "The asteroid struck the Gulf of Mexico. About how many kilometres wide is its crater?", [value(200, "km", "kilometres", "kilometers")],
                      "Two hundred.", "About 200 km wide: the Chicxulub crater."),
    "s9u14v1k4": cloze("s9u14v1k4q", O, "Complete the sentence.", "Dust blocked {0}, so plants couldn't {1} and temperatures dropped.",
                       [["sunlight", "light", "the sunlight", "the sun"], ["photosynthesise", "photosynthesize", "make food"]], "Plants need light to make food.",
                       "Dust blocked sunlight, so plants couldn't photosynthesise."),
    "s9u14v1k5": mt("s9u14v1k5q", "M", O, "Match each part of the story to what happened.",
                    [("most dinosaurs", "became extinct"), ("small dinosaurs", "survived and evolved into birds"), ("asteroid dust found in the crater", "confirmed the idea")],
                    hint="Not every dinosaur died out.", reason="A mass extinction, confirmed by drilling in 2021."),
    "s9u14v1k6": mc("s9u14v1k6q", "M", O, "PREDICT: the same marble is dropped from 20 cm and from 80 cm. Which drop will make the bigger crater?",
                    ("the drop from 80 cm", "Let's watch and see."), [("the drop from 20 cm", "Think about how fast it lands."), ("They will be the same size.", "The height changes the speed.")],
                    hint="Which hits the flour faster?", reason="Higher drop → faster → bigger crater.", skill="Prediction"),
    "s9u14v1k7": mt("s9u14v1k7q", "M", O, "Match each drop to the crater it made.",
                    [("dropped from 20 cm", "a small, shallow crater"), ("dropped from 80 cm", "a wider crater, with flour thrown out in long rays")],
                    hint="Faster marble, bigger crater.", reason="The higher drop made a wider crater."),
    "s9u14v1k8": ex("s9u14v1k8q", "H", O, "Explain why the higher drop made a bigger crater, and link this to the asteroid.",
                    [("higher drop hits faster, so more kinetic energy", ["faster|kinetic|energy"]), ("more energy pushes more material aside / wider crater", ["push|wider|more flour|throw"]),
                     ("an asteroid is very fast, so has a huge amount of energy", ["asteroid|kilometres per second|huge|Chicxulub"])],
                    "A marble dropped from higher hits faster, so it carries more kinetic energy, which pushes more flour aside and makes a wider crater. A real asteroid travels at many kilometres per second, so it carries a huge amount of energy: enough to make a crater 200 km wide.",
                    hint="Speed → energy → crater size.", need=2),
}

# ---------------------------------------------------------------- 14.2 The formation of the Moon
O = "O2"
AT["14.2"] = {"s9u14v2k1": 6.9, "s9u14v2k2": 13.1, "s9u14v2k3": 19.3, "s9u14v2k4": 28.9, "s9u14v2k5": 38.3, "s9u14v2k6": 46.5, "s9u14v2k7": 56.5}
QS["14.2"] = {
    "s9u14v2k1": fill("s9u14v2k1q", O, "About how many billion years ago did the Moon form?", [value(4.5, "billion", "billion years", "years")],
                      "Soon after the Solar System formed.", "About 4.5 billion years ago."),
    "s9u14v2k2": fill("s9u14v2k2q", O, "Name the Mars-sized planet that smashed into the young Earth.", ["Theia"],
                      "It starts with T.", "Theia hit the young Earth."),
    "s9u14v2k3": mt("s9u14v2k3q", "M", O, "Put the collision theory together: match each part to what happened.",
                    [("Theia", "smashed into the young Earth"), ("the impact", "blasted rock and dust into space"), ("the debris", "clumped together and cooled to become the Moon")],
                    hint="Collision, then debris, then Moon.", reason="That is the collision theory of the Moon's formation."),
    "s9u14v2k4": ms("s9u14v2k4q", "M", O, "Select ALL the evidence that supports the collision theory.",
                    ["Moon rocks are very similar to Earth rocks", "the Moon has an iron core", "the Moon is less dense than Earth", "the Moon's surface was once molten"],
                    [("the Moon is bigger than Earth", "The Moon is much smaller."), ("the Moon has oceans of liquid water", "It does not.")],
                    reason="Four kinds of evidence support the theory.", skill="Evidence"),
    "s9u14v2k5": fill("s9u14v2k5q", O, "Density tells us how much ___ is packed into each cubic centimetre.", ["mass"],
                      "Measured in grams.", "Density = mass in each cubic centimetre."),
    "s9u14v2k6": mt("s9u14v2k6q", "M", O, "Match each body to its mean density.",
                    [("Earth", "5.51 g/cm³"), ("the Moon", "3.34 g/cm³")],
                    hint="Earth is denser.", reason="The Moon is only about six tenths as dense as Earth.", skill="Data"),
    "s9u14v2k7": ex("s9u14v2k7q", "H", O, "What does the Moon's lower density suggest about its core, and how does this fit the collision theory?",
                    [("the Moon has a smaller iron core than Earth", ["small|less iron|little iron"]), ("the Moon formed mostly from rocky outer material blasted off", ["rock|outer|debris|crust|mantle|blasted"])],
                    "Iron is dense, so the Moon's lower density suggests it has a much smaller iron core than Earth. This fits the collision theory: the Moon formed mostly from rocky material blasted off the outer layers, not from Earth's iron core.",
                    hint="Earth's large iron core makes it dense.", need=2, skill="Data"),
}

# ---------------------------------------------------------------- 14.3 Nebulae: where stars are born
O = "O3"
AT["14.3"] = {"s9u14v3k1": 3.5, "s9u14v3k2": 12.1, "s9u14v3k3": 23.6, "s9u14v3k4": 43.9, "s9u14v3k5": 63.8, "s9u14v3k6": 83.0, "s9u14v3k7": 106.9, "s9u14v3k8": 128.0}
QS["14.3"] = {
    "s9u14v3k1": fill("s9u14v3k1q", O, "A nebula is a giant cloud of dust and gas, mostly…", ["hydrogen"],
                      "The lightest element.", "Mostly hydrogen."),
    "s9u14v3k2": mt("s9u14v3k2q", "M", O, "Match each nebula to what it is.",
                    [("the Orion Nebula", "a stellar nursery where stars are born"), ("the Crab Nebula", "the remains of an exploded star")],
                    hint="One is a beginning, one an end.", reason="Some nebulae make stars; some are left when stars die."),
    "s9u14v3k3": cloze("s9u14v3k3q", O, "Complete the sentences.", "A clump's {0} pulls in more matter. It collapses and heats up until particles in the core {1} and a new star shines.",
                       [["gravity"], ["react", "fuse"]], "The same force keeps us on the ground.", "Gravity pulls in matter; core particles react and the star begins to shine."),
    "s9u14v3k4": mc("s9u14v3k4q", "M", O, "How can you see the Orion Nebula on a dark night?",
                    ("without a telescope, as a fuzzy patch in Orion's sword", "Yes."), [("only with a space telescope", "You can see it with your eyes."),
                                                                                        ("only during the day", "Stars and nebulae are seen at night."), ("as a bright red planet", "It is a cloud, not a planet.")],
                    hint="No telescope needed.", reason="The Orion Nebula is visible to the naked eye."),
    "s9u14v3k5": fill("s9u14v3k5q", O, "In which year did astronomers record the explosion that made the Crab Nebula?", [value(1054)],
                      "Almost a thousand years ago.", "The explosion was recorded in 1054."),
    "s9u14v3k6": fill("s9u14v3k6q", O, "What force makes a clump of gas in a nebula collapse to form a star?", ["gravity", "gravitational force", "gravitational"],
                      "It pulls matter together.", "Gravity."),
    "s9u14v3k7": ex("s9u14v3k7q", "H", O, "Why did an asteroid impact cause a mass extinction?",
                    [("dust blocked sunlight", ["dust|sunlight|light"]), ("plants died / Earth cooled", ["plant|photosynth|cool|cold|temperature"])],
                    "Dust from the impact blocked sunlight, so plants could not photosynthesise and died, and Earth cooled. Animals lost their food.",
                    hint="Look back at Lesson 14.1.", need=2),
    "s9u14v3k8": mt("s9u14v3k8q", "M", O, "Match each term to its meaning.",
                    [("nebula", "a giant cloud of dust and gas where stars can form"), ("collision theory", "the Moon formed when Theia hit the young Earth"), ("asteroid belt", "between Mars and Jupiter")],
                    hint="One from each lesson.", reason="Key ideas from the whole unit."),
}
