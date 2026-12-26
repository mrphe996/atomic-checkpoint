# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 14 Planetary Systems – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc8 import *   # the Stage 8 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 14.1 Galaxies
O = "O1"
AT["14.1"] = {"s8u14v1k1": 28.7, "s8u14v1k2": 44.7, "s8u14v1k3": 59.9, "s8u14v1k4": 74.8, "s8u14v1k5": 91.2, "s8u14v1k6": 111.1, "s8u14v1k7": 142.5}
QS["14.1"] = {
    "s8u14v1k1": fill("s8u14v1k1q", O, "Starlight takes many years to reach us. So when we look at the stars, are we seeing them as they are now, or as they were in the past?", ["the past", "/past|history|long (?:time )?ago|years ago|before/i", "/^\\s*(?:as|how) they (?:were|used to be)\\s*\\.?\\s*$/i"],
                      "When did this light leave the star?", "We see stars as they were when the light left them – that is cosmic history."),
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
    "s8u14v2k1": fill("s8u14v2k1q", "O2", "A planetary system is a star and the objects held in orbit around it by which force?", ["gravity", "gravitational force", "gravitational", "gravitational pull", "gravitational attraction", "force of gravity", "pull of gravity", "the Sun's gravity", "gravity of the Sun", "the star's gravity", "gravity of the star"],
                      "It is a force of attraction.", "Gravity holds planets, moons, comets and asteroids in orbit."),
    "s8u14v2k2": mt("s8u14v2k2q", "M", "O2", "Match each group to its members or meaning.",
                    [("rocky planets", "Mercury, Venus, Earth and Mars"), ("gas planets", "Jupiter, Saturn, Uranus and Neptune"), ("planets without a moon", "Mercury and Venus")],
                    hint="The four rocky planets are the ones nearest the Sun. Two of them have no moon.", reason="Four rocky planets orbit close to the Sun and four gas planets further out. All the planets except Mercury and Venus have moons."),
    "s8u14v2k3": ex("s8u14v2k3q", "M", "O2", "Mercury takes less than a quarter of a year to orbit the Sun, Earth 1 year and Saturn nearly 30. What is the pattern? Then use it: Uranus is further from the Sun than Saturn. Does one orbit of Uranus take more or less than 30 years?",
                    [("the further from the Sun", ["further|farther|distance|away"]), ("the longer it takes to orbit", ["longer|more time|slower|increases", "more (?:years|days|months)", "\\btakes? more\\b", "more slowly"]), ("so Uranus takes more than 30 years (it takes about 84)", ["(?:more|longer|over|greater|higher)(?:(?!less|short|fewer)[^.]){0,25}(?:30|thirty|saturn)|\\b84\\b|uranus[^.]{0,40}(?:more|longer)|(?:^|[.;,] ?|it is |takes )more\\s*(?:[.!]|$)"])],
                    "The further a planet is from the Sun, the longer it takes to complete one orbit. So one orbit of Uranus takes more than 30 years (it takes about 84).",
                    hint="Mercury is closest; Saturn is far out. Where is Uranus?", need=3, skill="Data"),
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
                      "On Earth this word means moving air.", "Earth's magnetic field deflects the solar wind."),
    "s8u14v3k4": mt("s8u14v3k4q", "M", O, "Match each word to its meaning.",
                    [("solar wind", "charged particles from the Sun"), ("aurora", "light given out when the particles collide with atoms in the atmosphere"), ("Earth's magnetic field", "deflects the solar wind")],
                    hint="Auroras are the northern and southern lights.", reason="The field protects us; the solar wind makes auroras."),
    "s8u14v3k5": ex("s8u14v3k5q", "H", O, "Explain how Earth's magnetic field protects life.",
                    [("it deflects the solar wind / charged particles", ["deflect|solar wind|charged particle"]), ("which could strip away the atmosphere and harm life", ["atmosphere|harm|strip|damage"])],
                    "The magnetic field deflects the solar wind, the charged particles from the Sun, which could otherwise strip away our atmosphere and harm life.",
                    hint="What would the solar wind do without the field?", need=2),
    "s8u14v3k6": fill("s8u14v3k6q", O, "Why does a comet's tail point away from the Sun? Because the Sun's ______ pushes the gas and dust away.", ["radiation", "light", "sunlight", "rays", "solar wind", "/^\\s*(?:(?:the|its)\\s+)?(?:(?:solar|light|strong|bright)\\s+)?(?:radiation|light|sunlight|sunshine|rays|sunrays|photons|wind)(?:\\s+(?:pressure|energy|rays|waves))?(?:\\s+and\\s+(?:the\\s+)?(?:solar\\s+)?(?:radiation|light|sunlight|rays|wind))?\\s*\\.?\\s*$/i"],
                      "Two things stream out of the Sun all the time. One of them you can see.", "The Sun's radiation (its light) pushes the dust away, and the solar wind pushes the gas. So the tail points away from the Sun.", mis=[(["gravity", "gravitational pull", "gravitational force"], "Gravity pulls, it does not push."), (["heat", "warmth"], "Heat turns the ice to gas and frees the dust. What pushes them away?")]),
    "s8u14v3k7": mt("s8u14v3k7q", "M", O, "Match each to its description.",
                    [("inner core", "solid"), ("outer core", "liquid iron and nickel that is always moving"), ("magnetic North pole", "wanders tens of kilometres a year")],
                    hint="Which part makes the magnetic field?", reason="The moving liquid outer core makes Earth's magnetic field."),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_141 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 14: Planetary Systems.',
          'The Universe is everything: all of space, time, matter and energy.',
          'Looking at the night sky, you see cosmic history, because starlight takes years to reach us.',
          'But light pollution is hiding the stars.',
          'On a truly dark night, you can see the Milky Way, our home galaxy.',
          "It's a spiral galaxy, like a giant spinning pinwheel, containing hundreds of billions of stars.",
          'Our Sun is on one of its spiral arms, about 27 thousand light years from the centre.',
          'The Milky Way is one of trillions of galaxies.',
          'It belongs to a Local Group of about 54 galaxies held together by gravity. Our closest major neighbour,',
          'Andromeda, is heading our way, but it will take about four billion years to arrive!',
          'Galaxies come in different shapes. Spiral galaxies like ours have arms.',
          'Elliptical galaxies are oval, like rugby balls.',
          'Lenticular galaxies are lens-shaped with a bulge in the middle. Irregular galaxies have no defined shape.',
          'A galaxy contains stars, planetary systems, gas and clouds of stellar dust: tiny specks of ice, carbon,',
          "silicon, oxygen and metals. Unlike house dust, it isn't skin and hair!",
          "It blocks our view, but it's the building block of new planetary systems.",
          'The Universe is also expanding.',
          'Imagine galaxies as dots on a balloon being blown up: they all move further and further apart.',
          'Six dots are drawn on a balloon to stand for galaxies. Then the balloon is blown up.',
          'Predict: what will happen to the distances between the dots? Pause and decide.',
          'Watch. As the balloon is blown up, the dots start to move apart.',
          'When the balloon is fully blown up, every dot is further from every other dot, and no dot is at the centre.',
          'Explain what you saw. The dots move apart because the rubber between them stretches.',
          'In the same way, space itself is stretching, so distant galaxies are moving away from us and from each other.',
          'This is evidence that the Universe is expanding. Pause and explain it in your own words.',
]

L1 = lambda a, b=None: " ".join(OLD_141[a:(b or a) + 1])
OLD["14.1"] = ("s8u14_14.1_body.mp3", "s8u14_14.1_body.srt")
VIDEOS["14.1"] = [
    SC("hook", "Looking back in time",
       S(L1(4, 5), NOTE("The <b>Universe</b>: all of space, time, matter and energy.", 200, 180, 880, on="Universe")),
       S(L1(6, 7), NOTE("Starlight takes years to arrive: we see the <b>past</b>.", 200, 330, 880, color=YEL, on="history")),
       ASK("s8u14v1k1", "", "Starlight takes many years to reach us. So when we look at the stars, are we seeing them as they are now, or as they were?")),
    SC("idea", "Galaxies",
       S(L1(8, 9), ART("gx", galaxy(), 40, 140, 600), HIDE("gx", "sun"), PA("gx", "spin", SPIN, 40, rep="end", at=0), NOTE("The <b>Milky Way</b>: a spiral galaxy.", R, 170, 540, color=BLUE, on="spiral", id="x1")),
       S(L1(10), SHOW("gx", "sun", on="Sun"), NOTE("Our Sun: <b>27 000 light years</b> from the centre.", R, 330, 540, color=YEL, on="27", id="x2")),
       ASK("s8u14v1k2", "", "Complete the sentence about our galaxy."),
       S(L1(11, 13), NOTE("<b>Andromeda</b> arrives in about 4 billion years!", R, 470, 540, color=ORANGE, on="Andromeda", id="x3")),
       ASK("s8u14v1k3", "", "Which is our closest major neighbouring galaxy, heading our way?"),
       S(L1(14, 16), OUT("gx", at=0.1), *[OUT(f"x{i}", at=0.1) for i in (1, 2, 3)], ART("gs", galaxy_shapes(), 300, 130, 520, at=0.5),
         SHOW("gs", "g1", on="Spiral"), SHOW("gs", "g2", on="Elliptical"), SHOW("gs", "g3", on="Lenticular"), SHOW("gs", "g4", on="Irregular")),
       ASK("s8u14v1k4", "", "Match each galaxy shape to its description."),
       S(L1(17, 19), OUT("gs", at=0.1), NOTE("<b>Stellar dust</b>: specks of ice, carbon, silicon, metals – building blocks of planets.", 140, 200, 1000, color=GREY, at=0.6, id="x4")),
       ASK("s8u14v1k5", "", "Match each word to its meaning.")),
    SC("example", "Predict, watch, explain: the balloon",
       S(L1(20, 22), ART("bl", balloon(), 40, 140, 620, at=0.5), HIDE("bl", "big"), NOTE("The Universe is <b>expanding</b>.", R, 170, 540, color=BLUE, on="expanding", id="b0")),
       S(L1(23), NOTE("What happens to the <b>distances</b>?", R, 330, 540, color=YEL, on="Predict", id="b1")),
       ASK("s8u14v1k6", "", "PREDICT: six dots are drawn on a balloon to stand for galaxies. What will happen to the distances between the dots?"),
       S(L1(24, 25), SHOW("bl", "big", on="blown", dur=2.0)),
       S(L1(26, 28), OUT("b0", at=0.1), OUT("b1", at=0.1), NOTE("Space itself <b>stretches</b>: galaxies move apart.", R, 170, 540, color=GREEN, on="stretching")),
       ASK("s8u14v1k7", "", "Explain what the balloon model shows about galaxies.")),
]

OLD_142 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'A planetary system is one star and all the objects held in orbit around it by gravity: planets, moons,',
          'comets, asteroids and tiny bits of ice and rock. Ours is the Solar System, with the Sun at its centre.',
          'Eight planets orbit the Sun in elliptical paths.',
          'Mercury, Venus, Earth and Mars are rocky planets; Jupiter, Saturn, Uranus and Neptune are gas planets.',
          'All except Mercury and Venus have moons.',
          'Planets and moons are non-luminous: we see them because they reflect sunlight.',
          'Moving air bends starlight, making stars appear to twinkle.',
          'Astronomers have found over four thousand other stars with planets, called exoplanets.',
          "NASA's planetary fact sheet gives the time each planet takes to travel once around the Sun,",
          'measured in Earth years.',
          'Mercury takes less than a quarter of a year, Earth takes one year, and Mars almost two.',
          'But Jupiter takes about 12 years and Saturn nearly 30.',
          "Pause and decide: what is the pattern between a planet's distance from the Sun and the time it takes to complete one orbit?",
          'About 4.6 billion years ago, the Solar System formed from a nebula: a giant cloud of gas and stellar dust.',
          'Gravity pulled it inwards and it began to spin, forming a hot protostar at the centre, which became the Sun.',
          'Around it, dust and rock stuck together into protoplanets, which grew into planets.',
          'Rocks left over became asteroids. Most orbit between Mars and Jupiter, in the asteroid belt,',
          "where Jupiter's strong gravity stopped them forming a planet.",
          'Dwarf planets are bigger than asteroids but smaller than planets, and gravity has rounded their shape.',
          'Pluto was reclassified as a dwarf planet in 2006. Beyond Neptune lies the Kuiper Belt, full of icy objects.',
          'Comets are made of ice, dust and rock and follow very long, thin orbits.',
          "Near the Sun, the ice turns to gas, releasing dust that the Sun's radiation pushes into a tail.",
          "So a comet's tail always points away from the Sun.",
]

L2 = lambda a, b=None: " ".join(OLD_142[a:(b or a) + 1])
OLD["14.2"] = ("s8u14_14.2.mp3", "s8u14_14.2.srt")
VIDEOS["14.2"] = [
    SC("idea", "The Solar System",
       S(L2(1, 2), ART("ss", solar_system(), 40, 140, 600), NOTE("A star + everything held in orbit by <b>gravity</b>.", R, 170, 540, color=BLUE, on="gravity", id="s1")),
       ASK("s8u14v2k1", "", "A planetary system is a star and the objects held in orbit around it by which force?"),
       S(L2(3, 5), NOTE("Rocky: Mercury–Mars · Gas: <b>Jupiter–Neptune</b>", R, 330, 540, color=ORANGE, on="rocky", id="s2")),
       ASK("s8u14v2k2", "", "Match each group to its members or meaning."),
       S(L2(6, 8), OUT("s1", at=0.1), OUT("s2", at=0.1), NOTE("Planets <b>reflect</b> sunlight. Moving air makes stars <b>twinkle</b>.", R, 170, 540, color=YEL, at=0.6, id="s3"), NOTE("Over 4000 stars with <b>exoplanets</b>", R, 330, 540, color=GREEN, on="exoplanets", id="s4"))),
    SC("life", "Real data: time for one orbit",
       S(L2(9, 10), ART("ob", orbit_bars(), 40, 140, 680, at=0.5), *[HIDE("ob", f"v{i}") for i in range(1, 6)]),
       S(L2(11), PA("ob", "b1", GROWX, 0.4, on="Mercury"), SHOW("ob", "v1", on="quarter"), PA("ob", "b2", GROWX, 0.4, on="Earth"), SHOW("ob", "v2", on="one"), PA("ob", "b3", GROWX, 0.5, on="Mars"), SHOW("ob", "v3", on="two")),
       S(L2(12), PA("ob", "b4", GROWX, 1.0, on="Jupiter"), SHOW("ob", "v4", on="12"), PA("ob", "b5", GROWX, 1.4, on="Saturn"), SHOW("ob", "v5", on="30")),
       S(L2(13), NOTE("Further out → <b>longer</b> orbit", 780, 470, 460, color=YEL, on="pattern")),
       ASK("s8u14v2k3", "", "Mercury takes less than a quarter of a year to orbit the Sun, Earth 1 year and Saturn nearly 30. Explain the pattern.")),
    SC("idea", "How the Solar System formed",
       S(L2(14), NOTE("4.6 billion years ago: a <b>nebula</b> of gas and dust", 140, 150, 1000, color=GREY, at=0.6, id="f1")),
       S(L2(15), NOTE("Gravity pulled it in → a hot <b>protostar</b> → the Sun", 140, 290, 1000, color=ORANGE, on="protostar", id="f2")),
       S(L2(16), NOTE("Dust and rock → <b>protoplanets</b> → planets", 140, 430, 1000, color=BLUE, on="protoplanets", id="f3")),
       ASK("s8u14v2k4", "", "Complete how the Solar System formed."),
       S(L2(17, 18), *[OUT(f"f{i}", at=0.1) for i in (1, 2, 3)], NOTE("<b>Asteroid belt</b>: Jupiter's gravity stopped a planet forming.", 140, 150, 1000, color=GREY, at=0.6, id="f4")),
       ASK("s8u14v2k5", "", "Why do most asteroids orbit in a belt between Mars and Jupiter?"),
       S(L2(19, 20), NOTE("<b>Dwarf planets</b> like Pluto (2006) · the Kuiper Belt", 140, 290, 1000, color=BLUE, on="Dwarf", id="f5")),
       ASK("s8u14v2k6", "", "In 2006, Pluto was reclassified. What is it now?"),
       S(L2(21, 23), OUT("f4", at=0.1), OUT("f5", at=0.1), ART("cm", comet(), 40, 140, 600, at=0.5), *[HIDE("cm", f"c{i}") for i in (1, 2, 3)],
         SHOW("cm", "c1", on="Comets"), SHOW("cm", "c2", on="ice"), SHOW("cm", "c3", on="tail"), NOTE("The tail points <b>away from the Sun</b>.", R, 170, 540, color=YEL, on="away")),
       ASK("s8u14v2k7", "", "Match each object to its description.")),
]

OLD_143 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Earth has a solid inner core and a liquid outer core of molten iron and nickel.',
          'This molten metal is always moving, creating electric currents that produce a magnetic field.',
          "So Earth's core acts like a giant magnet, with a field reaching far into space.",
          "The magnetic North pole isn't at the geographic pole, and it wanders by tens of kilometres a year.",
          'The field deflects the solar wind,',
          'charged particles from the Sun that could strip away our atmosphere and harm life.',
          'The solar wind also creates beautiful auroras, the northern and southern lights,',
          'when its particles collide with atoms in the atmosphere and give out light.',
          'And spacecraft can use solar sails, pushed by the solar wind, to travel through space.',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: What is the Milky Way? Pause the video now.',
          'Answer: A spiral galaxy of billions of stars, including the Sun.',
          'Question 2: Name the four shapes of galaxies. Pause the video now.',
          'Answer: Spiral, elliptical, lenticular and irregular.',
          "Question 3: Why does a comet's tail point away from the Sun? Pause the video now.",
          "Answer: The Sun's radiation pushes the dust away.",
          "Question 4: What causes Earth's magnetic field? Pause the video now.",
          'Answer: Moving molten iron and nickel in the outer core.',
]

L3 = lambda a, b=None: " ".join(OLD_143[a:(b or a) + 1])
OLD["14.3"] = ("s8u14_14.3.mp3", "s8u14_14.3.srt")
VIDEOS["14.3"] = [
    SC("idea", "Earth's magnetic field",
       S(L3(1, 3), ART("fd", field(), 40, 140, 600), HIDE("fd", "lab"), *[SHOW("fd", p, dur=0.1, on="magnetic") for p in ("f1", "f2", "f3", "g1", "g2", "g3")],
         *[DRAW("fd", p, 1.8, on="magnetic") for p in ("f1", "f2", "f3", "g1", "g2", "g3")], NOTE("Moving molten <b>iron and nickel</b> → a giant magnet", R, 170, 540, color=ORANGE, on="molten", id="e1")),
       ASK("s8u14v3k1", "", "Complete the sentence."),
       S(L3(4), NOTE("Magnetic North <b>wanders</b> – not at the geographic pole.", R, 330, 540, color=BLUE, on="wanders", id="e2")),
       ASK("s8u14v3k2", "", "Is Earth's magnetic North pole exactly at the geographic North Pole?"),
       S(L3(5, 6), OUT("e1", at=0.1), OUT("e2", at=0.1), NOTE("It deflects the <b>solar wind</b>.", R, 170, 540, color=RED, at=0.6, id="e3")),
       ASK("s8u14v3k3", "", "The stream of charged particles from the Sun is called the solar ______."),
       S(L3(7, 8), NOTE("Particles hit atoms: <b>auroras</b>.", R, 330, 540, color=GREEN, on="auroras", id="e4")),
       ASK("s8u14v3k4", "", "Match each word to its meaning."),
       S(L3(9), NOTE("<b>Solar sails</b> are pushed by sunlight.", R, 470, 540, color=YEL, on="sails", id="e5")),
       ASK("s8u14v3k5", "", "Explain how Earth's magnetic field protects life.")),
    SC("summary", "Your turn to shine",
       S(L3(10), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L3(11), OUT("q0", at=0.1), NOTE('1. What is the Milky Way?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L3(12), NOTE('A spiral galaxy of billions of stars, including the Sun.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L3(13), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. Name the four shapes of galaxies.', 200, 160, 880, color=YEL, id="q2", at=0.6), wait=3),
       S(L3(14), NOTE('Spiral, elliptical, lenticular and irregular.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L3(15), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE("3. Why does a comet's tail point away from the Sun?", 200, 160, 880, color=YEL, id="q3", at=0.6)),
       ASK("s8u14v3k6", "", "Why does a comet's tail point away from the Sun? Because the Sun's ______ pushes the gas and dust away."),
       S(L3(16), NOTE("The Sun's radiation pushes the dust away.", 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L3(17), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE("4. What causes Earth's magnetic field?", 200, 160, 880, color=YEL, id="q4", at=0.6)),
       ASK('s8u14v3k7', "", 'Match each to its description.'),
       S(L3(18), NOTE('Moving molten iron and nickel in the outer core.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
