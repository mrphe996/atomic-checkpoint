# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 4 The Structure of an Atom – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 4.1 Structure of an atom
AT["4.1"] = {"s8u04v1k1": 30.9, "s8u04v1k2": 91.7, "s8u04v1k3": 102.4, "s8u04v1k4": 135.4, "s8u04v1k5": 192.7, "s8u04v1k6": 234.4, "s8u04v1k7": 289.3}
QS["4.1"] = {
    "s8u04v1k1": fill("s8u04v1k1q", "O1", "What is the smallest particle of an element that can exist?", ["atom", "an atom", "atoms"],
                      "The ancient Greeks called it 'atomos'.", "Atoms are the smallest particles of an element.", mis=[(["molecule"], "A molecule is atoms joined together. The smallest particle of an element is an atom.")]),
    "s8u04v1k2": mt("s8u04v1k2q", "M", "O1", "Match each particle to its charge and place.",
                    [("proton", "positive, in the nucleus"), ("neutron", "no charge, in the nucleus"), ("electron", "negative, orbiting the nucleus")],
                    hint="Neutrons are neutral.", reason="Equal numbers of protons and electrons make an atom neutral."),
    "s8u04v1k3": mc("s8u04v1k3q", "M", "O2", "PREDICT: a balloon rubbed on dry hair is held near a thin stream of water. What will the water do?",
                    ("bend towards the balloon", "Yes – the charged balloon attracts the water."), [("bend away from the balloon", "The balloon attracts, not repels, the water."),
                                                                                              ("nothing", "The balloon is charged, so it affects the water."), ("stop flowing", "The water keeps flowing, but bends.")],
                    hint="Rubbing gives the balloon a charge.", reason="Opposite charges attract.", skill="Prediction"),
    "s8u04v1k4": ex("s8u04v1k4q", "H", "O2", "Explain why the water bent, and link it to how an atom holds its electrons.",
                    [("balloon is negatively charged / extra electrons", ["negative|electron|charge"]), ("opposite charges attract", ["attract|opposite"]), ("the same force holds electrons round the positive nucleus", ["nucleus|electrostatic|atom|same force"])],
                    "The balloon has extra electrons, so it is negative. It attracts the positive parts of the water, because opposite charges attract. The same electrostatic force holds the negative electrons around the positive nucleus.",
                    hint="Which charges attract?", need=2),
    "s8u04v1k5": cloze("s8u04v1k5q", "O3", "A neutral sodium atom has 11 protons. Complete its electron arrangement.", "It has {0} electrons: {1} in the first shell, 8 in the second and {2} in the third.",
                       [["11"], ["2"], ["1"]], "First shell up to 2, next up to 8.", "Sodium: 2, 8, 1 – 11 electrons.", skill="Application"),
    "s8u04v1k6": mt("s8u04v1k6q", "M", "O3", "Match each element to its symbol.",
                    [("carbon", "C"), ("chlorine", "Cl"), ("helium", "He")],
                    hint="A second letter is always lower case.", reason="Each element has its own symbol: one capital letter, sometimes followed by a small one."),
    "s8u04v1k7": fill("s8u04v1k7q", "O3", "Carbon-12 has 6 neutrons and carbon-14 has 8. What are atoms of the same element with different numbers of neutrons called?", ["isotopes", "isotope"],
                      "It starts with 'iso'.", "Atoms of the same element with different numbers of neutrons are isotopes."),
}

# ---------------------------------------------------------------- 4.2 Development of the atomic model
O = "O4"
AT["4.2"] = {"s8u04v2k1": 22.0, "s8u04v2k2": 52.1, "s8u04v2k3": 67.5, "s8u04v2k4": 102.0, "s8u04v2k5": 104.9, "s8u04v2k6": 131.0, "s8u04v2k7": 142.1}
QS["4.2"] = {
    "s8u04v2k1": fill("s8u04v2k1q", O, "Who suggested the 'plum pudding' model of the atom?", ["Thomson", "J. J. Thomson", "JJ Thomson", "J.J. Thomson", "J J Thomson"],
                      "He had discovered electrons.", "J. J. Thomson: electrons stuck in a positive 'soup'.", mis=[(["Rutherford"], "Rutherford replaced the plum pudding model. It was Thomson's.")]),
    "s8u04v2k2": mt("s8u04v2k2q", "M", O, "Match each scientist to their idea.",
                    [("John Dalton", "atoms are tiny, solid balls"), ("J. J. Thomson", "the plum pudding model"), ("Ernest Rutherford", "a tiny, dense nucleus"), ("Niels Bohr", "electrons in fixed shells"),
                     ("James Chadwick", "discovered the neutron")],
                    hint="From 1803 to 1932.", reason="Each scientist built on the work of those before."),
    "s8u04v2k3": mc("s8u04v2k3q", "M", O, "PREDICT: positive alpha particles are fired at thin gold foil. If the plum pudding model is right, what should happen?",
                    ("They should almost all pass straight through.", "Yes – the positive charge is spread thinly, so nothing could stop them."),
                    [("Many should bounce straight back.", "In the plum pudding model there is nothing dense enough to do that."), ("They should all stick to the foil.", "Alpha particles are moving fast."),
                     ("They should turn into electrons.", "Particles do not change like that.")],
                    hint="In the plum pudding model, the positive charge is spread out thinly.", reason="That is why the bounce-backs were such a surprise.", skill="Prediction"),
    "s8u04v2k4": ex("s8u04v2k4q", "H", O, "Why did Rutherford replace the plum pudding model with the nuclear model?",
                    [("a few particles bounced back / were deflected", ["bounc|back|deflect"]), ("the plum pudding model could not explain it, so there must be a tiny, dense, positive nucleus", ["nucleus|dense|could not|couldn.t|explain"])],
                    "A few alpha particles bounced back, which the plum pudding model could not explain. They must have hit something tiny, dense and positive: the nucleus.",
                    hint="Which observation was the surprise?", need=2),
    "s8u04v2k5": mt("s8u04v2k5q", "M", O, "Match each observation to what it shows.",
                    [("most particles pass straight through", "the atom is mostly empty space"), ("a very few bounce straight back", "there is a tiny, dense, positive nucleus")],
                    hint="Empty space lets things through.", reason="Evidence from the gold foil experiment built the nuclear model."),
    "s8u04v2k6": fill("s8u04v2k6q", O, "Oxygen's atomic number is 8. How many electrons does a neutral oxygen atom have?", [value(8, "electrons")],
                      "Atomic number = number of protons = number of electrons.", "8 electrons: two in the first shell and six in the second.", mis=[([value(6)], "6 is the number in the outer shell. The total is 8.")], skill="Application"),
    "s8u04v2k7": fill("s8u04v2k7q", O, "Which force holds the electrons in an atom? (two words)", ["electrostatic force", "electrostatic", "electrostatic attraction"],
                      "Opposite charges attract.", "The electrostatic force: positive protons attract negative electrons.", mis=[(["nuclear force"], "The nuclear force holds the nucleus together. Electrons are held by the electrostatic force.")]),
}
