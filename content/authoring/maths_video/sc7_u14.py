# -*- coding: utf-8 -*-
"""Science Stage 7 · Unit 14 Earth and Beyond – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 14.1 The Solar System
O = "O1"
AT["14.1"] = {"s7u14v1k1": 65.0, "s7u14v1k2": 94.5, "s7u14v1k3": 120.5, "s7u14v1k4": 153.0, "s7u14v1k5": 182.4, "s7u14v1k6": 199.4, "s7u14v1k7": 252.3}
QS["14.1"] = {
    "s7u14v1k1": mt("s7u14v1k1q", "M", O, "Match each part of the Solar System to its description.",
                    [("inner planets", "Mercury, Venus, Earth and Mars, made mainly of rock"), ("outer planets", "gas giants made of hydrogen, helium and methane"),
                     ("asteroid belt", "countless pieces of rock between the inner and outer planets")],
                    hint="Rock close to the Sun; gas further out.", reason="Four rocky inner planets, the asteroid belt, then four gas giants."),
    "s7u14v1k2": mc("s7u14v1k2q", "M", O, "We can see Venus, Mars and Jupiter shining at night. Why do planets shine?",
                    ("They reflect sunlight.", "Yes – planets do not give off their own light."), [("They are very hot, glowing gas.", "That describes a star, like the Sun."),
                                                                                         ("They burn fuel on their surface.", "Planets do not give off their own light or heat."), ("They are stars.", "Planets orbit stars; they are not stars.")],
                    hint="Does a planet make its own light?", reason="Stars give out light; planets reflect it.", skill="Reasoning"),
    "s7u14v1k3": ex("s7u14v1k3q", "M", O, "Mercury takes 88 days to orbit the Sun, Earth 365 days and Jupiter 4331 days. What is the pattern between distance from the Sun and the length of a planet's year?",
                    [("the further from the Sun", ["further|farther|distance|away"]), ("the longer the year / orbit takes", ["longer|more days|more time|takes more"])],
                    "The further a planet is from the Sun, the longer its year: it takes longer to go once around the Sun.",
                    hint="Mercury is closest; Jupiter is furthest.", need=2, skill="Data"),
    "s7u14v1k4": cloze("s7u14v1k4q", O, "Complete the sentence.", "A planet stays in orbit because of a balance between the Sun's {0} and the planet's {1}. If it moved too slowly, it would fall into the Sun.",
                       [["gravity", "gravitational force", "pull"], ["speed", "motion", "velocity"]], "What pulls it in? What carries it sideways?", "Gravity pulls the planet in; its speed carries it round."),
    "s7u14v1k5": mt("s7u14v1k5q", "M", O, "Match each word to its meaning.",
                    [("rotation", "one complete spin on its axis: one day"), ("revolution", "one complete orbit of the Sun: one year"), ("moon", "a natural satellite"), ("spacecraft we launch", "an artificial satellite")],
                    hint="Rotate = spin; revolve = go around.", reason="Earth rotates in 24 hours and orbits the Sun in 365¼ days."),
    "s7u14v1k6": fill("s7u14v1k6q", O, "We have seasons because Earth's axis is ______.", ["tilted", "tilting", "tipped", "at an angle"],
                      "Our part of the Earth points towards the Sun for part of the year.", "Earth's tilted axis gives us the seasons."),
    "s7u14v1k7": cloze("s7u14v1k7q", O, "Complete the story of how a star forms.", "It starts with a {0}: a giant cloud of gas and dust. In the hot centre, atoms join into larger atoms: this is nuclear {1}, and a star is born.",
                       [["nebula"], ["fusion"]], "Fission splits atoms; fusion joins them.", "Nebula → protostar → nuclear fusion → star; leftover material forms planets.",
                       mis=[(["fission"], "Fission splits atoms. In stars, atoms join together: fusion.")]),
}

# ---------------------------------------------------------------- 14.2 Gravity and tides
O = "O2"
AT["14.2"] = {"s7u14v2k1": 23.5, "s7u14v2k2": 31.4, "s7u14v2k3": 51.7, "s7u14v2k4": 60.5, "s7u14v2k5": 67.4, "s7u14v2k6": 89.5, "s7u14v2k7": 105.9}
QS["14.2"] = {
    "s7u14v2k1": mc("s7u14v2k1q", "M", O, "Tides are mainly caused by the gravity of the…",
                    ("Moon", "Yes – the Moon's gravity pulls on Earth's oceans."), [("Sun", "The Sun affects tides too, but less, because it is so far away."), ("wind", "Wind makes waves, not tides."),
                                                                             ("Earth's core", "The core's heat does not cause tides.")],
                    hint="Which body pulls the ocean into a bulge facing it?", reason="The Moon's gravity causes the main tidal bulges."),
    "s7u14v2k2": mt("s7u14v2k2q", "M", O, "Match each to its cause.",
                    [("the ocean bulge facing the Moon", "the Moon's gravity pulls the ocean towards it"), ("the bulge on the opposite side", "Earth's rotation makes the ocean fly outwards"),
                     ("two high tides each day", "each place passes through both bulges as Earth turns")],
                    hint="Think of water swinging in a glass.", reason="Two bulges + one rotation a day = two high tides and two low tides."),
    "s7u14v2k3": fill("s7u14v2k3q", O, "About how long is it from one high tide to the next, in hours?", [value(12.5, "hours", "h", "hrs")],
                      "Two high tides in just over a day.", "About 12 and a half hours.", mis=[([value(24)], "There are two high tides a day, so the gap is about half a day.")], skill="Data"),
    "s7u14v2k4": fill("s7u14v2k4q", O, "Use the graph. High tide was 5.0 m and low tide was 1.2 m. What was the tidal range, in m?", [value(3.8, "m", "metres")],
                      "Tidal range = high tide − low tide.", "5.0 − 1.2 = 3.8 m.", mis=[([value(6.2)], "Subtract, do not add.")], skill="Data"),
    "s7u14v2k5": ex("s7u14v2k5q", "M", O, "The Sun is far bigger than the Moon. Why does the Sun affect tides less than the Moon does?",
                    [("the Sun is much further away", ["far|distance|away"]), ("gravity gets weaker with distance", ["weaker|less|distance|further"])],
                    "The Sun is so much further away than the Moon, and gravity gets weaker with distance, so its pull on the oceans is smaller.",
                    hint="Gravity depends on mass AND distance.", need=2),
    "s7u14v2k6": mt("s7u14v2k6q", "M", O, "Match each kind of tide to when it happens.",
                    [("spring tides", "the Sun and Moon are in line, so their pulls combine"), ("neap tides", "the Moon is at right angles to the Sun, so their pulls partly cancel")],
                    hint="Spring tides are the biggest.", reason="In line → very high and very low tides; at right angles → smaller range."),
    "s7u14v2k7": cloze("s7u14v2k7q", O, "Complete the sentence.", "Spring tides happen twice every {0} days, the time the Moon takes to {1} the Earth.",
                       [["28"], ["orbit", "go around", "circle"]], "About one month.", "The Moon orbits Earth in about 28 days, so spring tides come twice a month."),
}

# ---------------------------------------------------------------- 14.3 Eclipses
O = "O3"
AT["14.3"] = {"s7u14v3k1": 10.8, "s7u14v3k2": 23.4, "s7u14v3k3": 45.2, "s7u14v3k4": 57.1, "s7u14v3k5": 71.3, "s7u14v3k6": 82.8, "s7u14v3k7": 93.6}
QS["14.3"] = {
    "s7u14v3k1": mc("s7u14v3k1q", "M", O, "PREDICT: a small Moon ball moves between a torch (the Sun) and a big Earth ball. What will you see on the Earth ball?",
                    ("A small dark shadow on one part of it.", "Yes – the Moon blocks some of the light."), [("The whole Earth ball goes dark.", "The Moon is small, so its shadow covers only a small part."),
                                                                                                   ("Nothing changes.", "The Moon blocks some light, so a shadow forms."), ("The Earth ball glows red.", "That happens to the Moon in a lunar eclipse.")],
                    hint="How big is the Moon compared with the Earth?", reason="A small object blocks some light and casts a small shadow.", skill="Prediction"),
    "s7u14v3k2": fill("s7u14v3k2q", O, "Shadows form because light travels in ______ lines.", ["straight"],
                      "Light cannot bend round the Moon.", "Light travels in straight lines, so the Moon casts a shadow."),
    "s7u14v3k3": ex("s7u14v3k3q", "H", O, "Explain why a total solar eclipse can only be seen from a small part of the Earth.",
                    [("the Moon's shadow covers only a small part of Earth", ["small|part|shadow"]), ("only people in the darkest part / umbra see it total", ["darkest|umbra|total|partial|nearby"])],
                    "The Moon is small, so its shadow covers only a small part of the Earth. Only people in the darkest part of the shadow see a total eclipse; people nearby see a partial one.",
                    hint="Look at the size of the shadow on the Earth ball.", need=2),
    "s7u14v3k4": cloze("s7u14v3k4q", O, "Complete the sentence.", "A solar eclipse happens when the {0} passes between the {1} and the Earth.",
                       [["Moon"], ["Sun"]], "Solar means 'of the Sun'.", "Sun – Moon – Earth in a line: the Moon's shadow falls on Earth.",
                       mis=[(["Sun"], "The Moon is the one in the middle in a solar eclipse.")]),
    "s7u14v3k5": mt("s7u14v3k5q", "M", O, "Match each to its meaning.",
                    [("umbra", "the darkest part of the shadow: a total eclipse"), ("penumbra", "the lighter part of the shadow: a partial eclipse"), ("looking at the Sun", "can permanently damage your eyes")],
                    hint="'Pen-' means almost.", reason="Total eclipse in the umbra; partial in the penumbra. Never look at the Sun."),
    "s7u14v3k6": mt("s7u14v3k6q", "M", O, "Match each to its description.",
                    [("solar eclipse", "the Moon passes between the Sun and Earth"), ("lunar eclipse", "the Moon passes through Earth's shadow"), ("corona", "the Sun's faint outer atmosphere")],
                    hint="Lunar means 'of the Moon'.", reason="In a solar eclipse the Moon is in the middle; in a lunar eclipse the Earth is."),
    "s7u14v3k7": fill("s7u14v3k7q", O, "During a lunar eclipse, what colour does the Moon often look?", ["red", "reddish", "red-orange", "orange"],
                      "Earth's atmosphere removes most of the blue light.", "The Moon often looks red, because Earth's atmosphere bends sunlight onto it and removes most of the blue."),
}

# ---------------------------------------------------------------- 14.4 Developing models of space
O = "O4"
AT["14.4"] = {"s7u14v4k1": 31.2, "s7u14v4k2": 58.6, "s7u14v4k3": 89.1, "s7u14v4k4": 110.0, "s7u14v4k5": 158.5, "s7u14v4k6": 170.4, "s7u14v4k7": 182.1}
QS["14.4"] = {
    "s7u14v4k1": mt("s7u14v4k1q", "M", O, "Match each astronomer to their contribution.",
                    [("Ptolemy", "a geocentric model, with Earth at the centre"), ("ancient Chinese astronomers", "predicted solar eclipses around 2300 BCE"), ("Al-Sijzi", "suggested that the Earth rotates"),
                     ("al-Tusi", "listed 16 problems with Ptolemy's model")],
                    hint="Geo = Earth.", reason="Each scholar built on the work of those before."),
    "s7u14v4k2": cloze("s7u14v4k2q", O, "Complete the sentences.", "Copernicus proposed a {0} model, with the {1} at the centre. Choosing only the evidence that suits your opinion is called {2}.",
                       [["heliocentric", "Sun-centred", "sun-centred"], ["Sun"], ["bias"]], "Helios = Sun.", "Heliocentric = Sun-centred; rejecting evidence you dislike is bias."),
    "s7u14v4k3": mc("s7u14v4k3q", "M", O, "How was Neptune discovered in 1846?",
                    ("Scientists used Newton's laws to predict where it should be, then found it.", "Yes – the prediction came first."),
                    [("Galileo saw it with his first telescope.", "Galileo saw Jupiter's moons; Neptune was found much later."), ("Caroline Herschel found it while looking for comets.", "Caroline Herschel discovered comets; Neptune was predicted with Newton's laws."),
                     ("It was seen by chance from a space probe.", "There were no space probes in 1846.")],
                    hint="Newton's laws of gravity helped.", reason="A model (Newton's laws) made a prediction that was then confirmed by observation.", skill="Reasoning"),
    "s7u14v4k4": mt("s7u14v4k4q", "M", O, "Match each scientist to their discovery.",
                    [("Edwin Hubble", "other galaxies, and an expanding Universe"), ("Stephen Hawking", "black holes give off radiation"), ("Jocelyn Bell Burnell", "pulsars"),
                     ("Caroline Herschel", "comets, and a catalogue system still used today")],
                    hint="Pulsars give off radio waves.", reason="Old ideas are updated when new evidence comes along."),
    "s7u14v4k5": ex("s7u14v4k5q", "H", O, "Why did Galileo's view of moons orbiting Jupiter not fit the old Earth-centred model?",
                    [("in the old model everything orbits the Earth", ["everything orbit|all orbit|earth.*centre|earth-centred|geocentric|orbit the earth|orbits earth"]), ("but these moons orbit Jupiter, not Earth", ["jupiter"])],
                    "In the Earth-centred model, everything orbits the Earth. But Galileo saw moons orbiting Jupiter, so not everything orbits the Earth.",
                    hint="What did the old model say orbits the Earth?", need=2),
    "s7u14v4k6": fill("s7u14v4k6q", O, "What keeps the planets in orbit around the Sun? The Sun's ______, balanced by each planet's speed.", ["gravity", "gravitational force", "pull"],
                      "It is a force of attraction.", "The Sun's gravity, balanced by each planet's speed."),
    "s7u14v4k7": fill("s7u14v4k7q", O, "How many days does Earth take to orbit the Sun once?", ["365.25", "365", "365 and a quarter", "365¼", "/^\\s*(about\\s+)?365(\\.25)?\\s*(days)?\\s*\\.?\\s*$/i"],
                      "That is one year.", "About 365.25 days – one year."),
}
