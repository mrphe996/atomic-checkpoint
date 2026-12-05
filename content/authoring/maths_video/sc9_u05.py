# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 5 Chemical Bonding and Structure of Materials – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop.
5.1 and 5.3 are very short videos, so their pauses come every few sentences."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 5.1 Chemical bonding
O = "O1"
AT["5.1"] = {"s9u05v1k1": 23.7, "s9u05v1k2": 35.3, "s9u05v1k3": 41.5, "s9u05v1k4": 43.8, "s9u05v1k5": 51.8, "s9u05v1k6": 55.9, "s9u05v1k7": 62.4}
QS["5.1"] = {
    "s9u05v1k1": mc("s9u05v1k1q", "M", O, "Diamond and coal are both made of carbon, yet diamond sparkles and coal is dull and crumbly. Why?",
                    ("Their carbon atoms are joined (bonded) in different ways.", "Yes – how atoms are joined changes how a material behaves."),
                    [("Diamond contains a different element.", "Both are carbon."), ("Coal has been burnt.", "Coal is a fuel, but the difference is in the bonding."),
                     ("Diamond is a liquid.", "Diamond is a very hard solid.")],
                    hint="Same atoms – what else can be different?", reason="Chemical bonding decides the structure and properties.", skill="Reasoning"),
    "s9u05v1k2": fill("s9u05v1k2q", O, "Electrons orbit the nucleus in shells, also called energy ______.", ["levels", "level"],
                      "Energy l…", "Shells are also called energy levels."),
    "s9u05v1k3": cloze("s9u05v1k3q", O, "Complete the sentence about neon.", "Neon has a full outer shell of {0} electrons: a {1} electronic configuration.",
                       [["8", "eight"], ["stable"]], "Group 18 atoms hardly react.", "A full outer shell of 8 is stable."),
    "s9u05v1k4": ex("s9u05v1k4q", "H", O, "Explain why Group 18 atoms, like neon, hardly react, but sodium and chlorine do.",
                    [("Group 18 have a full outer shell – stable", ["full|stable|8|eight"]), ("sodium (1) and chlorine (7) do not, so they react to get a full shell", ["sodium|chlorine|not full|not stable|1|7|react"])],
                    "Group 18 atoms already have a full, stable outer shell, so they hardly react. Sodium has one outer electron and chlorine seven, so they are not stable and react to reach a full shell.",
                    hint="Count the outer electrons.", need=2),
    "s9u05v1k5": mt("s9u05v1k5q", "M", O, "Match each atom to its outer shell.",
                    [("sodium", "1 outer electron – not stable"), ("chlorine", "7 outer electrons – not stable"), ("neon", "8 outer electrons – stable")],
                    hint="A full outer shell has 8.", reason="Atoms with incomplete outer shells react to complete them."),
    "s9u05v1k6": fill("s9u05v1k6q", O, "To reach a full outer shell, atoms form chemical ______.", ["bonds", "bond"],
                      "They join together.", "Atoms form chemical bonds to reach a stable outer shell."),
    "s9u05v1k7": mt("s9u05v1k7q", "M", O, "Match each way of bonding to its name.",
                    [("sharing outer electrons", "covalent bonds"), ("losing or gaining electrons", "ionic bonds")],
                    hint="Co- means together, as in sharing.", reason="Covalent = sharing; ionic = transferring electrons."),
}

# ---------------------------------------------------------------- 5.2 Covalent bonding
O = "O2"
AT["5.2"] = {"s9u05v2k1": 9.0, "s9u05v2k2": 14.5, "s9u05v2k3": 25.3, "s9u05v2k4": 32.6, "s9u05v2k5": 36.4, "s9u05v2k6": 66.5, "s9u05v2k7": 82.0}
QS["5.2"] = {
    "s9u05v2k1": fill("s9u05v2k1q", O, "In a covalent bond, two non-metal atoms share a ______ of electrons.", ["pair"],
                      "Two electrons.", "A covalent bond is a shared pair of electrons."),
    "s9u05v2k2": mc("s9u05v2k2q", "M", O, "What does a dot-and-cross diagram show?",
                    ("One atom's electrons as dots and the other atom's as crosses.", "Yes – so you can see where each shared electron came from."),
                    [("Protons as dots and neutrons as crosses.", "It shows electrons only."), ("Which atoms are heavier.", "It shows electrons, not mass."), ("How fast the atoms move.", "It shows how electrons are shared.")],
                    hint="It is about electrons.", reason="Dots and crosses show which atom each electron came from.", skill="Knowledge"),
    "s9u05v2k3": fill("s9u05v2k3q", O, "Oxygen has 6 outer electrons and needs 2 more. It shares one pair with each of two hydrogen atoms. How many covalent bonds are in a water molecule?", [value(2, "bonds", "covalent bonds")],
                      "One shared pair = one covalent bond.", "Two shared pairs = two covalent bonds.", mis=[([value(3)], "Count the shared pairs: one with each hydrogen.")], skill="Application"),
    "s9u05v2k4": mt("s9u05v2k4q", "M", O, "Match each molecule to its number of covalent bonds.",
                    [("hydrogen chloride", "1"), ("water", "2"), ("methane", "4")],
                    hint="Carbon has four outer electrons to share.", reason="The number of bonds depends on how many electrons each atom needs.", skill="Application"),
    "s9u05v2k5": ex("s9u05v2k5q", "H", O, "Explain why carbon can form so many different molecules.",
                    [("carbon has four outer electrons", ["four|4"]), ("so it can form four covalent bonds, with many atoms", ["bond|share|many|chain"])],
                    "Carbon has four outer electrons to share, so it can form four covalent bonds with other carbon atoms and many other elements.",
                    hint="How many bonds can one carbon atom make?", need=2),
    "s9u05v2k6": mt("s9u05v2k6q", "M", O, "Match each everyday molecule to its structure.",
                    [("carbon dioxide", "a carbon atom bonded to two oxygen atoms"), ("methane", "a carbon atom sharing electrons with four hydrogen atoms"), ("oxygen, O₂", "two oxygen atoms sharing two pairs of electrons")],
                    hint="O₂ has a double bond.", reason="These small molecules are held together by covalent bonds."),
    "s9u05v2k7": cloze("s9u05v2k7q", O, "Complete the sentence.", "Small covalent molecules are gases or liquids at room temperature, because the forces between the molecules are {0}.",
                       [["weak"]], "Not the bonds inside – the forces between molecules.", "Weak forces between molecules → low melting and boiling points."),
}

# ---------------------------------------------------------------- 5.3 Ionic bonding
O = "O3"
AT["5.3"] = {"s9u05v3k1": 3.5, "s9u05v3k2": 8.0, "s9u05v3k3": 13.5, "s9u05v3k4": 20.7, "s9u05v3k5": 22.9, "s9u05v3k6": 24.8, "s9u05v3k7": 28.9}
QS["5.3"] = {
    "s9u05v3k1": fill("s9u05v3k1q", O, "What is an atom that has lost or gained electrons called?", ["ion", "an ion"],
                      "It has a charge.", "An atom that loses or gains electrons becomes a charged ion."),
    "s9u05v3k2": fill("s9u05v3k2q", O, "Metals lose electrons to form positive ions. What are positive ions called?", ["cations", "cation"],
                      "Cat-ions are 'paws-itive'.", "Positive ions are cations."),
    "s9u05v3k3": fill("s9u05v3k3q", O, "Non-metals gain electrons to form negative ions. What are negative ions called?", ["anions", "anion"],
                      "Not cations…", "Negative ions are anions.", mis=[(["cations", "cation"], "Cations are positive. Negative ions are anions.")]),
    "s9u05v3k4": ex("s9u05v3k4q", "H", O, "What holds the ions together in an ionic bond?",
                    [("electrostatic attraction", ["electrostatic|attract"]), ("between oppositely charged ions", ["opposite|positive.*negative|negative.*positive"])],
                    "An ionic bond is the electrostatic attraction between oppositely charged ions, such as Na⁺ and Cl⁻.",
                    hint="Opposite charges…", need=2),
    "s9u05v3k5": mt("s9u05v3k5q", "M", O, "Match each atom to the ion it forms.",
                    [("sodium", "loses one electron: Na⁺"), ("chlorine", "gains one electron: Cl⁻"), ("magnesium", "loses two electrons: Mg²⁺")],
                    hint="Metals lose, non-metals gain.", reason="The charge equals the number of electrons lost or gained."),
    "s9u05v3k6": mc("s9u05v3k6q", "H", O, "Magnesium loses two electrons, and each chlorine atom gains one. How many chloride ions bond with one magnesium ion?",
                    ("two", "Yes – two Cl⁻ balance one Mg²⁺, making MgCl₂."), [("one", "One Cl⁻ only takes one of the two electrons."), ("three", "Two electrons → two chloride ions."),
                                                                             ("none", "Mg²⁺ and Cl⁻ attract each other.")],
                    hint="The charges must balance.", reason="Mg²⁺ + 2 Cl⁻ → MgCl₂.", skill="Reasoning"),
    "s9u05v3k7": mt("s9u05v3k7q", "M", O, "Match each kind of element to what it does in ionic bonding.",
                    [("metals", "lose electrons to form positive ions"), ("non-metals", "gain electrons to form negative ions")],
                    hint="Sodium is a metal; chlorine is a non-metal.", reason="Ionic bonds form between metals and non-metals."),
}

# ---------------------------------------------------------------- 5.4 Structures and properties
O = "O4"
AT["5.4"] = {"s9u05v4k1": 10.3, "s9u05v4k2": 43.1, "s9u05v4k3": 59.4, "s9u05v4k4": 74.5, "s9u05v4k5": 89.5, "s9u05v4k6": 107.7, "s9u05v4k7": 114.9}
QS["5.4"] = {
    "s9u05v4k1": ms("s9u05v4k1q", "M", O, "PREDICT: electrodes and a bulb are dipped into solid salt, salt solution and sugar solution. Select ALL that will light the bulb.", ["salt solution"],
                    [("solid salt crystals", "In the solid, the ions are fixed and cannot move."), ("sugar solution", "Sugar molecules have no charge.")],
                    hint="Something charged must be able to move.", reason="Only the dissolved ions can move and carry charge.", skill="Prediction"),
    "s9u05v4k2": ex("s9u05v4k2q", "H", O, "Explain why only the salt solution conducted.",
                    [("in solid salt the ions are fixed in a lattice", ["fixed|lattice|cannot move|can.t move"]), ("dissolved, the ions are free to move and carry charge", ["free|move|dissolv"]), ("sugar has no ions / no charge", ["sugar|no charge|covalent|molecule"])],
                    "Salt is ionic. In the solid its ions are fixed in a lattice, but dissolved in water they are free to move and carry charge, so the solution conducts. Sugar is made of covalent molecules with no charge.",
                    hint="What must move to carry a current?", need=2),
    "s9u05v4k3": cloze("s9u05v4k3q", O, "Complete the sentence.", "Simple molecular substances have {0} melting and boiling points and do not conduct {1}.",
                       [["low"], ["electricity"]], "Bromine boils at just 59 °C.", "Weak forces between molecules → low melting and boiling points; no charged particles → no conduction."),
    "s9u05v4k4": mt("s9u05v4k4q", "M", O, "Match each giant structure to its properties.",
                    [("diamond", "each carbon bonds to four others, so it is extremely hard"), ("graphite", "each carbon bonds to three, in sliding layers: soft and conducts"),
                     ("sodium chloride", "a giant ionic lattice with a high melting point")],
                    hint="Which one is used in pencils?", reason="Structure decides properties."),
    "s9u05v4k5": fill("s9u05v4k5q", O, "Sodium chloride conducts electricity only when melted or ______.", ["dissolved", "in solution", "dissolved in water"],
                      "When can its ions move?", "Ions can move when the compound is melted or dissolved."),
    "s9u05v4k6": mt("s9u05v4k6q", "M", O, "Match each solid to its melting point.",
                    [("sulfur", "115 °C"), ("sodium chloride", "801 °C"), ("silicon dioxide", "about 1713 °C"), ("magnesium oxide", "2852 °C")],
                    hint="Small molecules melt at the lowest temperature.", reason="Giant structures need far more energy to break apart.", skill="Data"),
    "s9u05v4k7": fill("s9u05v4k7q", O, "Sulfur melts at only 115 °C. What type of structure does it have? (two words)", ["simple molecular", "/simple\\s*(molecular|molecules?)|small molecules?|molecular/i"],
                      "It is made of small, separate molecules.", "Sulfur has a simple molecular structure: weak forces between its molecules break easily.", skill="Data"),
}
