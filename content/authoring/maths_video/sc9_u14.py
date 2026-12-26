# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 14 Astronomy – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 14.1 Asteroid collision with Earth
O = "O1"
AT["14.1"] = {"s9u14v1k1": 29.5, "s9u14v1k2": 43.6, "s9u14v1k3": 50.9, "s9u14v1k4": 56.6, "s9u14v1k5": 64.9, "s9u14v1k6": 84.3, "s9u14v1k7": 101.0, "s9u14v1k8": 128.5}
QS["14.1"] = {
    "s9u14v1k1": fill("s9u14v1k1q", O, "How many million years ago did a huge asteroid strike Earth?", [value(66, "million", "million years"), "/^\\s*(?:(?:it was|about|around)\\s+)*66(?:\\s*(?:million|m)(?:\\s*(?:years?|yrs?))?(?:\\s*ago)?|[ ,]?000[ ,]?000)?\\s*\\.?\\s*$/i"],
                      "It ended the age of the dinosaurs.", "66 million years ago."),
    "s9u14v1k2": mc("s9u14v1k2q", "M", O, "Where are most asteroids found?",
                    ("in the asteroid belt between Mars and Jupiter", "Yes."), [("between Earth and the Moon", "Most are much further out."),
                                                                                  ("inside the Sun", "Asteroids orbit the Sun."), ("beyond Neptune only", "Most are between Mars and Jupiter.")],
                    hint="Between two planets.", reason="Most asteroids are in the asteroid belt; gravity can pull some onto planets."),
    "s9u14v1k3": fill("s9u14v1k3q", O, "The asteroid struck the Gulf of Mexico. About how many kilometres wide is its crater?", [value(200, "km", "kilometres", "kilometers")],
                      "About as far as a car drives in two hours on a motorway.", "About 200 km wide: the Chicxulub crater."),
    "s9u14v1k4": cloze("s9u14v1k4q", O, "Complete the sentence.", "Dust blocked {0}, so plants couldn't {1} and temperatures dropped.",
                       [["sunlight", "light", "the sunlight", "the sun"], ["photosynthesise", "photosynthesize", "make food"]], "Dust filled the sky. What could no longer reach the leaves, and what do leaves use it for?",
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
    "s9u14v2k1": fill("s9u14v2k1q", O, "About how many billion years ago did the Moon form?", [value(4.5, "billion", "billion years"), "4 1/2", "/^\\s*(?:(?:it was|about|around)\\s+)*4[.,]5(?:\\s*(?:billion|bn)(?:\\s*(?:years?|yrs?))?(?:\\s*ago)?)?\\s*\\.?\\s*$/i"],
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
    "s9u14v2k5": fill("s9u14v2k5q", O, "Density tells us how much ___ is packed into each cubic centimetre.", ["mass", "matter"],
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
    "s9u14v3k1": fill("s9u14v3k1q", O, "A nebula is a giant cloud of dust and gas, mostly…", ["hydrogen", "hydrogen gas", "hydrogen and helium"],
                      "The lightest element.", "Most of the gas is hydrogen, the element with the lightest atoms."),
    "s9u14v3k2": mt("s9u14v3k2q", "M", O, "Match each nebula to what it is.",
                    [("the Orion Nebula", "a stellar nursery where stars are born"), ("the Crab Nebula", "the remains of an exploded star")],
                    hint="One is a beginning, one an end.", reason="Some nebulae make stars; some are left when stars die."),
    "s9u14v3k3": cloze("s9u14v3k3q", O, "Complete the sentences.", "A clump's {0} pulls in more matter. It collapses and heats up until particles in the core {1} and a new star shines.",
                       [["gravity"], ["react", "fuse"]], "The same force keeps us on the ground.", "Gravity pulls in matter; core particles react and the star begins to shine."),
    "s9u14v3k4": mc("s9u14v3k4q", "M", O, "How can you see the Orion Nebula on a dark night?",
                    ("without a telescope, as a fuzzy patch in Orion's sword", "Yes."), [("only with a space telescope", "You can see it with your eyes."),
                                                                                        ("only during the day", "Stars and nebulae are seen at night."), ("as a bright red planet", "It is a cloud, not a planet.")],
                    hint="No telescope needed.", reason="The Orion Nebula is visible to the naked eye."),
    "s9u14v3k5": fill("s9u14v3k5q", O, "In which year did astronomers record the explosion that made the Crab Nebula?", [value(1054), "/^\\s*(?:it was )?(?:in )?(?:the )?(?:year )?(?:ad )?1054\\s*(?:ad|ce)?\\s*\\.?\\s*$/i"],
                      "Almost a thousand years ago.", "The explosion was recorded in 1054."),
    "s9u14v3k6": fill("s9u14v3k6q", O, "What force makes a clump of gas in a nebula collapse to form a star?", ["gravity", "gravitational force", "gravitational", "the force of gravity", "gravitational attraction", "gravitational pull", "its own gravity"],
                      "It pulls matter together.", "Gravity pulls the gas and dust together until the clump collapses and gets hot enough to shine."),
    "s9u14v3k7": ex("s9u14v3k7q", "H", O, "Why did an asteroid impact cause a mass extinction?",
                    [("dust blocked sunlight", ["dust|sunlight|light"]), ("plants died / Earth cooled", ["plant|photosynth|cool|cold|temperature"])],
                    "Dust from the impact blocked sunlight, so plants could not photosynthesise and died, and Earth cooled. Animals lost their food.",
                    hint="Look back at Lesson 14.1.", need=2),
    "s9u14v3k8": mt("s9u14v3k8q", "M", O, "Match each term to its meaning.",
                    [("nebula", "a giant cloud of dust and gas where stars can form"), ("collision theory", "the Moon formed when Theia hit the young Earth"), ("asteroid belt", "between Mars and Jupiter")],
                    hint="One from each lesson.", reason="Key ideas from the whole unit."),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_141 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to our final unit, Unit 14: Astronomy.',
          'How did the Moon form? How are stars born?',
          'And what really happened when a huge asteroid struck Earth 66 million years ago?',
          'Scientists even dream of mining asteroids for materials one day.',
          'Asteroids are rocky objects orbiting the Sun, from about 2 metres to nearly 1000 kilometres across.',
          'Most are in the asteroid belt between Mars and Jupiter, but gravity can pull some onto planets and moons.',
          '66 million years ago, a huge asteroid struck the Gulf of Mexico, leaving a crater 200 kilometres wide.',
          "Dust blocked sunlight, so plants couldn't photosynthesise and temperatures dropped.",
          'Most dinosaurs became extinct in this mass extinction,',
          "though small dinosaurs survived and evolved into today's birds.",
          'In 2021, scientists who had drilled into the crater found asteroid dust inside it, confirming the idea.',
          'A tray is filled with flour and dusted with cocoa powder.',
          'The same marble is dropped from 20 centimetres, and then from 80 centimetres.',
          'Predict: which drop will make the bigger crater? Pause and decide.',
          'Watch. From 20 centimetres, the marble makes a small, shallow crater.',
          'From 80 centimetres it hits much faster: the crater is wider,',
          'and white flour is thrown out in long rays over the cocoa.',
          'Explain what you saw. A marble dropped from higher hits faster, so it carries more kinetic energy.',
          'More energy pushes more flour aside, making a wider crater and throwing material further.',
          'A real asteroid travels at many kilometres per second,',
          'so it carries a huge amount of energy: enough to make the Chicxulub crater, about 200 kilometres wide,',
          'and to throw dust high into the atmosphere. Pause and explain it in your own words.',
]

L1 = lambda a, b=None: " ".join(OLD_141[a:(b or a) + 1])
OLD["14.1"] = ("s9u14_14.1_body.mp3", "s9u14_14.1_body.srt")
VIDEOS["14.1"] = [
    SC("hook", "Questions about space",
       S(L1(4, 5), NOTE("How did the <b>Moon</b> form? How are <b>stars</b> born?", 200, 180, 880, on="Moon")),
       S(L1(6, 7), NOTE("66 million years ago: a huge <b>asteroid</b>", 200, 330, 880, color=RED, on="66")),
       ASK("s9u14v1k1", "", "How many million years ago did a huge asteroid strike Earth?")),
    SC("idea", "Asteroids and the dinosaurs",
       S(L1(8, 9), NOTE("Rocky objects, 2 m to ~1000 km · mostly in the <b>asteroid belt</b>", 140, 150, 1000, color=GREY, id="a1")),
       ASK("s9u14v1k2", "", "Where are most asteroids found?"),
       S(L1(10), NOTE("Gulf of Mexico: a crater <b>200 km</b> wide", 140, 270, 1000, color=ORANGE, on="Gulf", id="a2")),
       ASK("s9u14v1k3", "", "The asteroid struck the Gulf of Mexico. How wide is the crater, in km?"),
       S(L1(11), NOTE("Dust blocked sunlight: no photosynthesis, <b>colder</b>", 140, 390, 1000, color=BLUE, on="Dust", id="a3")),
       ASK("s9u14v1k4", "", "Complete the sentence."),
       S(L1(12, 14), *[OUT(f"a{i}", at=0.1) for i in (1, 2, 3)], NOTE("Mass extinction – small dinosaurs became <b>birds</b>", 140, 150, 1000, color=GREEN, at=0.6, id="a4"),
         NOTE("2021: asteroid dust found in the crater", 140, 290, 1000, color=GREY, on="2021", id="a5")),
       ASK("s9u14v1k5", "", "Match each part of the story to what happened.")),
    SC("example", "Predict, watch, explain: flour craters",
       S(L1(15, 16), ART("cd", crater_drop(), 40, 130, 560), HIDE("cd", "c1"), HIDE("cd", "c2")),
       S(L1(17), NOTE("Which makes the <b>bigger</b> crater?", 140, 500, 1000, color=YEL, on="Predict", id="d0")),
       ASK("s9u14v1k6", "", "PREDICT: the same marble is dropped from 20 cm and from 80 cm. Which makes the bigger crater?"),
       S(L1(18), PA("cd", "m1", DROP_SHORT, 0.5, on="20", fill="forwards"), SHOW("cd", "c1", on="small")),
       S(L1(19, 20), PA("cd", "m2", DROP_LONG, 0.8, on="80", fill="forwards"), SHOW("cd", "c2", on="wider")),
       ASK("s9u14v1k7", "", "Match each drop to the crater it made."),
       S(L1(21, 22), OUT("d0", at=0.1), NOTE("Higher → faster → more <b>kinetic energy</b>", 140, 500, 1000, color=RED, at=0.6, id="d1")),
       S(L1(23, 25), OUT("d1", at=0.1), NOTE("A real asteroid carries <b>huge</b> energy.", 140, 470, 1000, color=ORANGE, at=0.6)),
       ASK("s9u14v1k8", "", "Explain why the higher drop made a bigger crater.")),
]

OLD_142 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'The collision theory explains how the Moon formed. About 4.5 billion years ago,',
          'soon after the Solar System formed, a Mars-sized planet called Theia smashed into the young Earth,',
          'blasting rock and dust into space.',
          'Over time, the debris clumped together into a satellite that cooled to become our Moon.',
          'The evidence: Apollo Moon rocks are very similar to Earth rocks, the Moon has an iron core,',
          "it's less dense than Earth, and its surface was once molten.",
          "NASA's Moon Fact Sheet lists the mean density of each body.",
          'Density tells us how much mass is packed into each cubic centimetre.',
          "Earth's mean density is 5.51 grams per cubic centimetre.",
          "The Moon's is only 3.34, about six tenths of Earth's.",
          'Pause and decide: Earth has a large iron core.',
          "What does the Moon's lower density suggest about its core, and how does this fit the collision theory?",
]

L2 = lambda a, b=None: " ".join(OLD_142[a:(b or a) + 1])
OLD["14.2"] = ("s9u14_14.2.mp3", "s9u14_14.2.srt")
VIDEOS["14.2"] = [
    SC("idea", "How the Moon formed",
       S(L2(1), ART("th", theia(), 40, 140, 600), *[HIDE("th", p) for p in ("flash", "ring", "moon")], NOTE("About <b>4.5 billion</b> years ago", R, 170, 540, color=GREY, on="4.5", id="m1")),
       ASK("s9u14v2k1", "", "About how many billion years ago did the Moon form?"),
       S(L2(2, 3), PA("th", "t", HIT, 1.4, on="smashed", fill="forwards"), SHOW("th", "flash", on="blasting"), NOTE("<b>Theia</b>, a Mars-sized planet", R, 330, 540, color=ORANGE, on="Theia", id="m2")),
       ASK("s9u14v2k2", "", "Name the Mars-sized planet that smashed into the young Earth."),
       S(L2(4), PA("th", "flash", GONE, 0.4, at=0.1, fill="forwards"), PA("th", "t", GONE, 0.4, at=0.1, fill="forwards"), SHOW("th", "ring", on="debris"), SHOW("th", "moon", on="Moon")),
       ASK("s9u14v2k3", "", "Put the collision theory together: match each step to what happened."),
       S(L2(5, 6), OUT("th", at=0.1), OUT("m1", at=0.1), OUT("m2", at=0.1), NOTE("Moon rocks like Earth's · iron core · less dense · once <b>molten</b>", 140, 200, 1000, color=BLUE, at=0.6)),
       ASK("s9u14v2k4", "", "Select ALL the evidence that supports the collision theory.")),
    SC("life", "Real data: density",
       S(L2(7, 8), ART("db", density_bars(), 40, 140, 600), HIDE("db", "v1"), HIDE("db", "v2"), NOTE("Density: mass in each <b>cm³</b>", R, 170, 540, color=GREY, on="Density", id="n1")),
       ASK("s9u14v2k5", "", "Density tells us how much ___ is packed into each cubic centimetre."),
       S(L2(9), PA("db", "b1", GROW, 1.0, on="5.51"), SHOW("db", "v1", on="5.51")),
       S(L2(10), PA("db", "b2", GROW, 1.0, on="3.34"), SHOW("db", "v2", on="3.34")),
       ASK("s9u14v2k6", "", "Match each body to its mean density."),
       S(L2(11, 12), NOTE("A smaller <b>iron core</b>?", R, 330, 540, color=YEL, on="core")),
       ASK("s9u14v2k7", "", "What does the Moon's lower density suggest about its core, and how does this fit the collision theory?")),
]

OLD_143 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'A nebula is a giant cloud of dust and gas, mostly hydrogen. Some, like the Orion Nebula,',
          'are stellar nurseries where stars are born; others, like the Crab Nebula, are the remains of exploded stars.',
          'In a stellar nursery, dust and gas form a clump whose gravity pulls in more matter.',
          'It collapses and heats up, until particles in the core react and a new star begins to shine.',
          'Stars can live for billions of years!',
          'Nebulae are not just pictures in a book. Here are four real examples that astronomers study.',
          'On a dark night you can see the Orion Nebula without a telescope, as a fuzzy patch in the sword of Orion.',
          'Inside it, new stars are forming right now.',
          'The Pillars of Creation are huge columns of dust and gas in the Eagle Nebula.',
          'Space telescopes have photographed young stars forming inside them.',
          'The Crab Nebula is different.',
          'It is the remains of a star that exploded, and the explosion was recorded by astronomers in the year 1054.',
          'Our own Sun formed in the same way, from a collapsing cloud of gas and dust, about 4.6 billion years ago.',
          'So some nebulae are where stars are born, and some are what is left when stars die.',
          'Pause and decide: what force makes a clump of gas in a nebula collapse to form a star?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: Where are most asteroids found? Pause the video now.',
          'Answer: In the asteroid belt between Mars and Jupiter.',
          'Question 2: Why did an asteroid impact cause mass extinction? Pause the video now.',
          'Answer: Dust blocked sunlight, so plants died and Earth cooled.',
          'Question 3: What is the collision theory? Pause the video now.',
          'Answer: The Moon formed when a planet called Theia hit the young Earth.',
          'Question 4: What is a nebula? Pause the video now.',
          'Answer: A giant cloud of dust and gas where stars can form.',
]

L3 = lambda a, b=None: " ".join(OLD_143[a:(b or a) + 1])
OLD["14.3"] = ("s9u14_14.3.mp3", "s9u14_14.3.srt")
VIDEOS["14.3"] = [
    SC("idea", "Nebulae and stars",
       S(L3(1), ART("nb", nebula(), 40, 140, 600), HIDE("nb", "star"), NOTE("A giant cloud of dust and gas, mostly <b>hydrogen</b>", 140, 500, 1000, color=BLUE, on="hydrogen", id="n1")),
       ASK("s9u14v3k1", "", "A nebula is a giant cloud of dust and gas, mostly which element?"),
       S(L3(2), OUT("n1", at=0.1), NOTE("Orion: a <b>nursery</b> · Crab: an exploded star", 140, 500, 1000, color=ORANGE, at=0.6, id="n2")),
       ASK("s9u14v3k2", "", "Match each nebula to what it is."),
       S(L3(3, 4), PA("nb", "clump", SHRINK, 4.0, on="clump", fill="forwards"), SHOW("nb", "star", on="shine", dur=1.2), OUT("n2", at=0.1), NOTE("Gravity pulls it in; it heats up; a <b>star</b> shines.", 140, 500, 1000, color=YEL, at=0.6, id="n3")),
       ASK("s9u14v3k3", "", "Complete the sentences."),
       S(L3(5), OUT("n3", at=0.1), NOTE("Stars live for <b>billions</b> of years.", 140, 500, 1000, color=GREEN, at=0.6, id="n4"))),
    SC("life", "Four real nebulae",
       S(L3(6, 8), NOTE("<b>Orion Nebula</b>: visible by eye; stars forming now", 140, 140, 1000, color=BLUE)),
       ASK("s9u14v3k4", "", "How can you see the Orion Nebula on a dark night?"),
       S(L3(9, 10), NOTE("<b>Pillars of Creation</b>: young stars inside", 140, 250, 1000, color=ORANGE, on="Pillars")),
       S(L3(11, 12), NOTE("<b>Crab Nebula</b>: remains of an exploded star", 140, 360, 1000, color=RED, on="Crab")),
       ASK("s9u14v3k5", "", "In which year did astronomers record the explosion that made the Crab Nebula?"),
       S(L3(13, 15), NOTE("Our <b>Sun</b> formed the same way, 4.6 billion years ago", 140, 470, 1000, color=YEL, on="Sun")),
       ASK("s9u14v3k6", "", "What force makes a clump of gas in a nebula collapse to form a star?")),
    SC("summary", "Your turn to shine",
       S(L3(16), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L3(17), OUT("q0", at=0.1), NOTE('1. Where are most asteroids found?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L3(18), NOTE('In the asteroid belt between Mars and Jupiter.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L3(19), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Why did an asteroid impact cause mass extinction?', 200, 160, 880, color=YEL, id="q2", at=0.6)),
       ASK('s9u14v3k7', "", 'Why did an asteroid impact cause a mass extinction?'),
       S(L3(20), NOTE('Dust blocked sunlight, so plants died and Earth cooled.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L3(21), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. What is the collision theory?', 200, 160, 880, color=YEL, id="q3", at=0.6), wait=3),
       S(L3(22), NOTE('The Moon formed when a planet called Theia hit the young Earth.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L3(23), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. What is a nebula?', 200, 160, 880, color=YEL, id="q4", at=0.6)),
       ASK('s9u14v3k8', "", 'Match each term to its meaning.'),
       S(L3(24), NOTE('A giant cloud of dust and gas where stars can form.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
