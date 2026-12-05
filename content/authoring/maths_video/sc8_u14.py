# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 14 Planetary Systems – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 14.1 Galaxies
O = "O1"
AT["14.1"] = {"s8u14v1k1": 28.7, "s8u14v1k2": 44.7, "s8u14v1k3": 59.9, "s8u14v1k4": 74.8, "s8u14v1k5": 91.2, "s8u14v1k6": 111.1, "s8u14v1k7": 142.5}
QS["14.1"] = {
    "s8u14v1k1": fill("s8u14v1k1q", O, "Starlight takes many years to reach us. So when we look at the stars, are we seeing them as they are now, or as they were in the past?", ["the past", "/past|history|long ago|before/i"],
                      "The light left the star long ago.", "We see stars as they were when the light left them – that is cosmic history."),
    "s8u14v1k2": cloze("s8u14v1k2q", O, "Complete the sentence about our galaxy.", "The Milky Way is a {0} galaxy, like a giant spinning pinwheel, containing hundreds of {1} of stars.",
                       [["spiral"], ["billions"]], "It has arms.", "The Milky Way is a spiral galaxy with hundreds of billions of stars."),
    "s8u14v1k3": fill("s8u14v1k3q", O, "Which is our closest major neighbouring galaxy, heading our way?", ["Andromeda", "the Andromeda galaxy", "Andromeda galaxy"],
                      "It starts with A.", "Andromeda – it will take about four billion years to arrive."),
    "s8u14v1k4": mt("s8u14v1k4q", "M", O, "Match each galaxy shape to its description.",
                    [("spiral", "has arms"), ("elliptical", "oval, like a rugby ball"), ("lenticular", "lens-shaped with a bulge in the middle"), ("irregular", "no defined shape")],
                    hint="Lenticular sounds like 'lens'.", reason="Galaxies come in four main shapes."),
    "s8u14v1k5": mt("s8u14v1k5q", "M", O, "Match each word to its meaning.",
                    [("the Universe", "all of space, time, matter and energy"), ("a galaxy", "hundreds of billions of stars, gas and dust"), ("the Local Group", "about 54 galaxies held together by gravity")],
                    hint="From biggest to smallest.", reason="The Milky Way is one of trillions of galaxies in the Universe."),
    "s8u14v1k6": mc("s8u14v1k6q", "M", O, "PREDICT: six dots are drawn on a balloon to stand for galaxies. What will happen to the distances between the dots as it is blown up?",
                    ("Every dot will move further from every other dot.", "Yes – and no dot is at the centre."), [("They will stay the same distance apart.", "The rubber between them stretches."),
                                                                                                     ("They will move closer together.", "Stretching moves them apart."), ("Only the dots near the top will move.", "All the rubber stretches, so all the dots move apart.")],
                    hint="What happens to the rubber?", reason="The balloon models the expanding Universe.", skill="Prediction"),
    "s8u14v1k7": ex("s8u14v1k7q", "H", O, "Explain what the balloon model shows about galaxies.",
                    [("space itself is stretching, like the rubber", ["stretch|space"]), ("so galaxies move apart: the Universe is expanding", ["apart|away|expand"])],
                    "The dots move apart because the rubber stretches. In the same way, space itself is stretching, so distant galaxies move away from us and each other: the Universe is expanding.",
                    hint="What do the rubber and the dots stand for?", need=2),
}

# ---------------------------------------------------------------- 14.2 Planetary systems
AT["14.2"] = {"s8u14v2k1": 12.6, "s8u14v2k2": 31.2, "s8u14v2k3": 68.0, "s8u14v2k4": 82.4, "s8u14v2k5": 97.9, "s8u14v2k6": 112.0, "s8u14v2k7": 126.4}
QS["14.2"] = {
    "s8u14v2k1": fill("s8u14v2k1q", "O2", "A planetary system is a star and the objects held in orbit around it by which force?", ["gravity", "gravitational force", "gravitational"],
                      "It is a force of attraction.", "Gravity holds planets, moons, comets and asteroids in orbit."),
    "s8u14v2k2": mt("s8u14v2k2q", "M", "O2", "Match each group to its members or meaning.",
                    [("rocky planets", "Mercury, Venus, Earth and Mars"), ("gas planets", "Jupiter, Saturn, Uranus and Neptune"), ("exoplanets", "planets that orbit other stars")],
                    hint="Exo- means outside.", reason="Eight planets orbit the Sun; thousands more orbit other stars."),
    "s8u14v2k3": ex("s8u14v2k3q", "M", "O2", "Mercury takes less than a quarter of a year to orbit the Sun, Earth 1 year and Saturn nearly 30. What is the pattern?",
                    [("the further from the Sun", ["further|farther|distance|away"]), ("the longer it takes to orbit", ["longer|more time|slower"])],
                    "The further a planet is from the Sun, the longer it takes to complete one orbit.",
                    hint="Mercury is closest; Saturn is far out.", need=2, skill="Data"),
    "s8u14v2k4": cloze("s8u14v2k4q", "O2", "Complete how the Solar System formed.", "A spinning cloud of gas and dust formed a hot {0} at its centre, which became the {1}. Around it, dust and rock stuck together into planets.",
                       [["protostar"], ["Sun"]], "Proto- means first or early.", "Nebula → protostar → Sun; protoplanets → planets."),
    "s8u14v2k5": mc("s8u14v2k5q", "M", "O3", "Why do most asteroids orbit in a belt between Mars and Jupiter?",
                    ("Jupiter's strong gravity stopped them forming a planet.", "Yes – they are leftover rocks that never joined up."), [("They are pieces of a planet that exploded.", "They are leftovers that never formed a planet."),
                                                                                                                         ("The Sun's heat melts them anywhere else.", "Asteroids are rock; the reason is Jupiter's gravity."), ("They are moons of Mars.", "They orbit the Sun, not Mars.")],
                    hint="Jupiter is the biggest planet.", reason="Jupiter's gravity kept the rocks from clumping into a planet.", skill="Reasoning"),
    "s8u14v2k6": fill("s8u14v2k6q", "O2", "In 2006, Pluto was reclassified. What is it now?", ["dwarf planet", "a dwarf planet"],
                      "Bigger than an asteroid, smaller than a planet.", "Pluto is a dwarf planet: rounded by gravity, but smaller than a planet."),
    "s8u14v2k7": mt("s8u14v2k7q", "M", "O3", "Match each object to its description.",
                    [("comet", "ice, dust and rock in a very long, thin orbit"), ("asteroid", "leftover rock, mostly between Mars and Jupiter"), ("dwarf planet", "bigger than an asteroid and rounded by gravity")],
                    hint="Which one grows a tail near the Sun?", reason="A comet's tail always points away from the Sun, pushed by its radiation."),
}

# ---------------------------------------------------------------- 14.3 The Earth's magnetic field
O = "O4"
AT["14.3"] = {"s8u14v3k1": 10.1, "s8u14v3k2": 22.0, "s8u14v3k3": 29.5, "s8u14v3k4": 39.7, "s8u14v3k5": 45.3, "s8u14v3k6": 77.3, "s8u14v3k7": 87.4}
QS["14.3"] = {
    "s8u14v3k1": cloze("s8u14v3k1q", O, "Complete the sentence.", "Molten {0} and nickel moving in the outer core create electric {1}, which produce Earth's magnetic field.",
                       [["iron"], ["currents", "current"]], "The outer core is liquid metal.", "Moving molten iron and nickel → electric currents → magnetic field."),
    "s8u14v3k2": mc("s8u14v3k2q", "M", O, "Is Earth's magnetic North pole exactly at the geographic North Pole?",
                    ("No – it is not at the geographic pole, and it wanders tens of kilometres a year.", "Yes – that is why maps show the difference."),
                    [("Yes – they are always in exactly the same place.", "They are in different places, and the magnetic pole moves."), ("It is at the South Pole.", "It is in the far north, but not at the geographic pole."),
                     ("Earth has no magnetic poles.", "Earth's field is shaped like a bar magnet's, with two poles.")],
                    hint="Compasses point to the magnetic pole.", reason="The magnetic North pole wanders.", skill="Knowledge"),
    "s8u14v3k3": fill("s8u14v3k3q", O, "The stream of charged particles from the Sun is called the solar ______.", ["wind"],
                      "It also pushes solar sails.", "Earth's magnetic field deflects the solar wind."),
    "s8u14v3k4": mt("s8u14v3k4q", "M", O, "Match each word to its meaning.",
                    [("solar wind", "charged particles from the Sun"), ("aurora", "light given out when the particles collide with atoms in the atmosphere"), ("Earth's magnetic field", "deflects the solar wind")],
                    hint="Auroras are the northern and southern lights.", reason="The field protects us; the solar wind makes auroras."),
    "s8u14v3k5": ex("s8u14v3k5q", "H", O, "Explain how Earth's magnetic field protects life.",
                    [("it deflects the solar wind / charged particles", ["deflect|solar wind|charged particle"]), ("which could strip away the atmosphere and harm life", ["atmosphere|harm|strip|damage"])],
                    "The magnetic field deflects the solar wind, the charged particles from the Sun, which could otherwise strip away our atmosphere and harm life.",
                    hint="What would the solar wind do without the field?", need=2),
    "s8u14v3k6": fill("s8u14v3k6q", O, "Which way does a comet's tail always point?", ["away from the Sun", "/away( from)?( the)? sun/i"],
                      "The Sun's radiation pushes the dust.", "A comet's tail always points away from the Sun.", mis=[(["towards the Sun"], "The Sun's radiation pushes the dust AWAY from the Sun.")]),
    "s8u14v3k7": mt("s8u14v3k7q", "M", O, "Match each to its description.",
                    [("inner core", "solid"), ("outer core", "liquid iron and nickel that is always moving"), ("magnetic North pole", "wanders tens of kilometres a year")],
                    hint="Which part makes the magnetic field?", reason="The moving liquid outer core makes Earth's magnetic field."),
}
