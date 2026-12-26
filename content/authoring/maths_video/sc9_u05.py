# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 5 Chemical Bonding and Structure of Materials – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop.
5.1 and 5.3 are very short videos, so their pauses come every few sentences."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 5.1 Chemical bonding
O = "O1"
AT["5.1"] = {"s9u05v1k1": 23.7, "s9u05v1k2": 35.3, "s9u05v1k3": 41.5, "s9u05v1k4": 43.8, "s9u05v1k5": 51.8, "s9u05v1k6": 55.9, "s9u05v1k7": 62.4}
QS["5.1"] = {
    "s9u05v1k1": mc("s9u05v1k1q", "M", O, "Diamond is carbon and coal is mostly carbon, yet diamond sparkles and coal is dull and crumbly. What explains the difference?",
                    ("Their carbon atoms are joined (bonded) in different ways.", "Yes – how atoms are joined changes how a material behaves."),
                    [("Diamond is made of a different element.", "Diamond is carbon, and coal is mostly carbon."), ("Coal has been burnt.", "Coal is a fuel, but the difference is in the bonding."),
                     ("Diamond is a liquid.", "Diamond is a very hard solid.")],
                    hint="Both have carbon atoms. What else can be different?", reason="Chemical bonding decides the structure and properties.", skill="Reasoning"),
    "s9u05v1k2": fill("s9u05v1k2q", O, "Electrons orbit the nucleus in shells, also called energy ______.", ["levels", "level"],
                      "Energy l…", "Shells are also called energy levels."),
    "s9u05v1k3": cloze("s9u05v1k3q", O, "Complete the sentence about neon.", "Neon has a full outer shell of {0} electrons: a {1} electronic configuration.",
                       [["8", "eight"], ["stable"]], "Group 18 atoms hardly react.", "A full outer shell of 8 is stable."),
    "s9u05v1k4": ex("s9u05v1k4q", "H", O, "Explain why Group 18 atoms, like neon, hardly react, but sodium and chlorine do.",
                    [("Group 18 have a full outer shell – stable", ["full|stable|8|eight"]), ("sodium and chlorine do not, so they react to get a full shell", ["sodium|chlorine|not full|not stable|1|7|react"])],
                    "Group 18 atoms already have a full, stable outer shell, so they hardly react. Sodium and chlorine have no full outer shell, so they react to reach one.",
                    hint="Count the outer electrons.", need=2),
    "s9u05v1k5": mt("s9u05v1k5q", "M", O, "Match each atom to its outer shell.",
                    [("sodium", "1 outer electron – not stable"), ("chlorine", "7 outer electrons – not stable"), ("neon", "8 outer electrons – stable")],
                    hint="For these three atoms a full outer shell has 8 electrons.", reason="Atoms with incomplete outer shells react to complete them."),
    "s9u05v1k6": fill("s9u05v1k6q", O, "To reach a full outer shell, atoms form chemical ______.", ["bonds", "bond", "covalent bonds", "ionic bonds", "covalent or ionic bonds", "bonds with other atoms"],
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
    "s9u05v3k1": fill("s9u05v3k1q", O, "What is an atom that has lost or gained electrons called?", ["ion", "an ion", "ions", "charged ion"],
                      "It has a charge.", "An atom that loses or gains electrons becomes a charged ion."),
    "s9u05v3k2": fill("s9u05v3k2q", O, "Metals lose electrons to form positive ions. What are positive ions called?", ["cations", "cation"],
                      "The word starts with the name of a pet.", "Positive ions are cations."),
    "s9u05v3k3": fill("s9u05v3k3q", O, "Non-metals gain electrons to form negative ions. What are negative ions called?", ["anions", "anion"],
                      "Not cations…", "Negative ions are anions.", mis=[(["cations", "cation"], "Cations are positive: think of the t as a plus sign. What do we call the other kind of ion?")]),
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
    "s9u05v4k5": fill("s9u05v4k5q", O, "Sodium chloride conducts electricity only when melted or ______.", ["dissolved", "in solution", "dissolved in water", "in water", "aqueous", "in water solution", "mixed with water"],
                      "When can its ions move?", "Ions can move when the compound is melted or dissolved."),
    "s9u05v4k6": mt("s9u05v4k6q", "M", O, "Match each solid to its melting point.",
                    [("sulfur", "115 °C"), ("sodium chloride", "801 °C"), ("silicon dioxide", "about 1713 °C"), ("magnesium oxide", "2852 °C")],
                    hint="Small molecules melt at the lowest temperature.", reason="Giant structures need far more energy to break apart.", skill="Data"),
    "s9u05v4k7": fill("s9u05v4k7q", O, "Sulfur melts at only 115 °C. What type of structure does it have? (two words)", ["simple molecular", "molecular", "/simple\\s*(molecular|molecules?|covalent)|small molecules?/i"],
                      "It melts easily, so only weak forces hold its particles together. Which type of structure is not a giant one?", "Sulfur has a simple molecular structure: weak forces between its molecules break easily.", skill="Data",
                      mis=[(["giant molecular", "giant covalent", "giant ionic", "ionic lattice"], "In a giant structure strong bonds hold everything together, so it melts only when it is very hot. 115 °C is low.")]),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_51 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 5: Chemical Bonding and Structure of Materials.',
          'Diamond and coal are both made of carbon, yet one sparkles and the other is dull and crumbly.',
          'The secret is chemical bonding: how atoms are joined changes how materials behave.',
          'Electrons orbit the nucleus in shells, or energy levels. The outer shell matters most.',
          'Group 18 atoms have full outer shells. Helium has two outer electrons. Neon has eight.',
          "That's why they hardly react.",
          'Other atoms, like sodium with one outer electron or chlorine with seven, are not stable, so they react.',
          'To reach a full outer shell, atoms form chemical bonds.',
          'They can share outer electrons, making covalent bonds, or lose or gain electrons, making ionic bonds.',
]

L1 = lambda a, b=None: " ".join(OLD_51[a:(b or a) + 1])
OLD["5.1"] = ("s9u05_5.1_body.mp3", "s9u05_5.1_body.srt")
VIDEOS["5.1"] = [
    SC("hook", "Diamond and coal",
       S(L1(4, 5), NOTE("Diamond and coal: both <b>carbon</b>.", 200, 180, 880, on="Diamond")),
       S(L1(6), NOTE("The secret: <b>chemical bonding</b>.", 200, 330, 880, color=GREEN, on="bonding")),
       ASK("s9u05v1k1", "", "Diamond and coal are both made of carbon, yet diamond sparkles and coal is dull. What explains the difference?")),
    SC("idea", "Full outer shells",
       S(L1(7), ART("ns", neon_sodium_chlorine(), 40, 140, 640), *[HIDE("ns", p) for p in ("na", "cl", "l1", "l2", "l3")], NOTE("Shells are <b>energy levels</b>.", 140, 480, 1000, color=BLUE, on="energy", id="s1")),
       ASK("s9u05v1k2", "", "Electrons orbit the nucleus in shells, also called energy ______."),
       S(L1(8, 9), SHOW("ns", "l1", on="Neon"), OUT("s1", at=0.1), NOTE("Full outer shell (helium 2, neon 8): <b>stable</b>", 140, 480, 1000, color=GREEN, at=0.6, id="s2")),
       ASK("s9u05v1k3", "", "Complete the sentence about neon."),
       S(L1(10), SHOW("ns", "na", on="sodium"), SHOW("ns", "l2", on="sodium"), SHOW("ns", "cl", on="chlorine"), SHOW("ns", "l3", on="chlorine")),
       ASK("s9u05v1k4", "", "Explain why Group 18 atoms, like neon, hardly react, but sodium and chlorine do."),
       ASK("s9u05v1k5", "", "Match each atom to its outer shell."),
       S(L1(11), OUT("s2", at=0.1), NOTE("To get a full shell, atoms form <b>bonds</b>.", 140, 480, 1000, color=ORANGE, at=0.6, id="s3")),
       ASK("s9u05v1k6", "", "To reach a full outer shell, atoms form chemical ______."),
       S(L1(12), OUT("ns", at=0.1), OUT("s3", at=0.1), NOTE("Share electrons: <b>covalent</b>", 140, 200, 1000, color=BLUE, at=0.6), NOTE("Lose or gain electrons: <b>ionic</b>", 140, 340, 1000, color=RED, on="ionic")),
       ASK("s9u05v1k7", "", "Match each way of bonding to its name.")),
]

OLD_52 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'In a covalent bond, two non-metal atoms share a pair of electrons, forming a molecule.',
          'Two hydrogen atoms share their electrons so both get a full shell.',
          "Dot-and-cross diagrams show one atom's electrons as dots, the other's as crosses.",
          'An oxygen atom has 6 outer electrons and needs 2 more.',
          'It shares one pair with each of two hydrogen atoms, making a water molecule with two covalent bonds.',
          'Hydrogen chloride has one covalent bond. Methane has four, because carbon has four outer electrons to share.',
          "That's why carbon forms so many different molecules.",
          'Many substances we meet every day are made of small covalent molecules. Here are four.',
          'Every water molecule has an oxygen atom sharing a pair of electrons with each of two hydrogen atoms.',
          'The bubbles in fizzy drinks are carbon dioxide: a carbon atom joined to two oxygen atoms by covalent bonds.',
          'Natural gas for cooking is mostly methane. Carbon shares its four outer electrons with four hydrogen atoms.',
          'The oxygen we breathe is made of O₂ molecules, where two oxygen atoms share two pairs of electrons.',
          'These small molecules are all gases or liquids at room temperature,',
          'because the forces between the molecules are weak. Pause and think of one more covalent substance.',
]

L2 = lambda a, b=None: " ".join(OLD_52[a:(b or a) + 1])
OLD["5.2"] = ("s9u05_5.2.mp3", "s9u05_5.2.srt")
VIDEOS["5.2"] = [
    SC("idea", "Covalent bonds",
       S(L2(1, 2), ART("hp", hydrogen_pair(), 40, 150, 560), HIDE("hp", "share"), HIDE("hp", "lab"), PA("hp", "a", JOIN_A, 1.2, on="share", fill="forwards"), PA("hp", "b", JOIN_B, 1.2, on="share", fill="forwards"),
         SHOW("hp", "share", on="full"), SHOW("hp", "lab", on="full"), NOTE("Non-metals <b>share a pair</b> of electrons.", R, 170, 540, color=BLUE, on="pair", id="c1")),
       ASK("s9u05v2k1", "", "In a covalent bond, two non-metal atoms share a ______ of electrons."),
       S(L2(3), NOTE("Dots: one atom · crosses: the other", R, 330, 540, color=RED, on="dots", id="c2")),
       ASK("s9u05v2k2", "", "What does a dot-and-cross diagram show?"),
       S(L2(4, 5), OUT("hp", at=0.1), OUT("c1", at=0.1), OUT("c2", at=0.1), ART("dc", dot_cross(), 40, 140, 640, at=0.5), HIDE("dc", "pairs"), HIDE("dc", "lab"), SHOW("dc", "pairs", on="shares"), SHOW("dc", "lab", on="water")),
       ASK("s9u05v2k3", "", "Oxygen has 6 outer electrons and needs 2 more. It shares one pair with each of how many hydrogen atoms?"),
       S(L2(6), NOTE("HCl: <b>1</b> bond · CH₄: <b>4</b> bonds", 140, 490, 1000, color=GREEN, on="Methane", id="c3")),
       ASK("s9u05v2k4", "", "Match each molecule to its number of covalent bonds."),
       S(L2(7), OUT("c3", at=0.1), NOTE("Carbon shares <b>four</b>: so many molecules", 140, 490, 1000, color=ORANGE, at=0.6, id="c4")),
       ASK("s9u05v2k5", "", "Explain why carbon can form so many different molecules.")),
    SC("life", "Four everyday molecules",
       S(L2(8, 9), NOTE("<b>Water</b>: O shares with two H", 140, 140, 1000, color=BLUE)),
       S(L2(10), NOTE("<b>Carbon dioxide</b>: C joined to two O", 140, 250, 1000, color=GREY, on="bubbles")),
       S(L2(11), NOTE("<b>Methane</b>: C shares four with four H", 140, 360, 1000, color=ORANGE, on="methane")),
       S(L2(12), NOTE("<b>Oxygen</b>: O₂ shares two pairs", 140, 470, 1000, color=RED, on="oxygen")),
       ASK("s9u05v2k6", "", "Match each everyday molecule to its structure."),
       S(L2(13, 14)),
       ASK("s9u05v2k7", "", "Complete the sentence.")),
]

OLD_53 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'An atom that loses or gains electrons becomes a charged ion.',
          'Metals lose electrons to form positive ions, or cations: sodium loses one.',
          'Non-metals gain electrons to form negative ions, or anions: chlorine gains one.',
          'Opposite charges attract. This electrostatic attraction between oppositely charged ions is an ionic bond,',
          'forming sodium chloride: table salt.',
          'Magnesium loses two electrons, so it bonds with two chloride ions to make magnesium chloride.',
]

L3 = lambda a, b=None: " ".join(OLD_53[a:(b or a) + 1])
OLD["5.3"] = ("s9u05_5.3.mp3", "s9u05_5.3.srt")
VIDEOS["5.3"] = [
    SC("idea", "Ionic bonds",
       S(L3(1), ART("it", ion_transfer(), 40, 140, 640), HIDE("it", "na_p"), HIDE("it", "cl_m"), NOTE("Lose or gain electrons: an <b>ion</b>", 140, 490, 1000, color=BLUE, on="ion", id="i1")),
       ASK("s9u05v3k1", "", "What is an atom that has lost or gained electrons called?"),
       S(L3(2), PA("it", "e", HOP, 1.4, on="loses", fill="forwards"), SHOW("it", "na_p", on="cations"), OUT("i1", at=0.1), NOTE("Positive ions: <b>cations</b>", 140, 490, 1000, color=RED, at=0.6, id="i2")),
       ASK("s9u05v3k2", "", "Metals lose electrons to form positive ions. What are positive ions called?"),
       S(L3(3), SHOW("it", "cl_m", on="anions"), OUT("i2", at=0.1), NOTE("Negative ions: <b>anions</b>", 140, 490, 1000, color=BLUE, at=0.6, id="i3")),
       ASK("s9u05v3k3", "", "Non-metals gain electrons to form negative ions. What are negative ions called?"),
       S(L3(4), OUT("i3", at=0.1), NOTE("Opposite charges attract: an <b>ionic bond</b>", 140, 490, 1000, color=GREEN, at=0.6, id="i4")),
       ASK("s9u05v3k4", "", "What holds the ions together in an ionic bond?"),
       S(L3(5), OUT("i4", at=0.1), NOTE("Sodium chloride: <b>table salt</b>", 140, 490, 1000, color=GREY, at=0.6, id="i5")),
       ASK("s9u05v3k5", "", "Match each atom to the ion it forms."),
       S(L3(6), OUT("it", at=0.1), OUT("i5", at=0.1), NOTE("Mg loses <b>two</b> → bonds with <b>two</b> Cl⁻: magnesium chloride", 140, 200, 1000, color=ORANGE, at=0.6)),
       ASK("s9u05v3k6", "", "Magnesium loses two electrons, and each chlorine atom gains one. How many chloride ions bond with one magnesium ion?"),
       ASK("s9u05v3k7", "", "Match each kind of element to what it does in ionic bonding.")),
]

OLD_54 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Electrodes connected to a bulb are dipped into solid salt crystals, a salt solution, and a sugar solution.',
          'Predict: in which will the bulb light? Pause and decide.',
          'Watch. The circuit is completed in each beaker in turn.',
          'Only the salt solution lights the bulb. Solid salt and the sugar solution do not.',
          'Explain what you saw. Salt is an ionic compound.',
          'In the solid, its ions are fixed in a lattice and cannot move.',
          'Dissolved in water, the ions are free to move and carry charge, so the solution conducts.',
          'Sugar is made of covalent molecules with no charge, so its solution does not conduct.',
          'Pause and explain it in your own words.',
          'Substances made of small, separate molecules, like bromine, oxygen, carbon dioxide and water,',
          "have a simple molecular structure. They have low melting and boiling points and don't conduct electricity.",
          'Bromine boils at just 59 degrees Celsius.',
          'In giant covalent structures, atoms form a huge network of bonds.',
          "In diamond, each carbon bonds to four others, so it's extremely hard.",
          "In graphite, each bonds to three, in sliding layers, so it's soft and conducts electricity.",
          'Ionic compounds like sodium chloride form a giant ionic lattice held by strong electrostatic forces,',
          'so they have high melting points.',
          'They conduct electricity only when melted or dissolved, because then the ions can move.',
          'Here are the melting points of four solids, from published chemistry data.',
          'Sulfur, made of small molecules, melts at only 115 degrees Celsius.',
          'Sodium chloride melts at 801, silicon dioxide, found in sand, at about 1713, and magnesium oxide at 2852.',
          'Pause and decide: why does sulfur melt at such a low temperature compared with the other three?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: Why is neon unreactive? Pause the video now.',
          'Answer: It has a full outer shell of electrons.',
          'Question 2: What is a covalent bond? Pause the video now.',
          'Answer: A shared pair of electrons between non-metal atoms.',
          'Question 3: What is a negative ion called? Pause the video now.',
          'Answer: An anion.',
          'Question 4: Why is graphite soft but diamond hard? Pause the video now.',
          "Answer: Graphite's layers slide; diamond's atoms each have four strong bonds.",
]

L4 = lambda a, b=None: " ".join(OLD_54[a:(b or a) + 1])
OLD["5.4"] = ("s9u05_5.4.mp3", "s9u05_5.4.srt")
VIDEOS["5.4"] = [
    SC("example", "Predict, watch, explain: which conducts?",
       S(L4(1, 2), ART("cd", conduct(), 40, 130, 640), HIDE("cd", "glow"), NOTE("In which will the bulb <b>light</b>?", 140, 500, 1000, color=YEL, on="Predict", id="k0")),
       ASK("s9u05v4k1", "", "PREDICT: electrodes and a bulb are dipped into solid salt, salt solution and sugar solution. Select ALL where the bulb lights."),
       S(L4(3, 4), SHOW("cd", "glow", on="salt solution")),
       S(L4(5, 7), OUT("k0", at=0.1), NOTE("Dissolved ions are <b>free to move</b>.", 140, 500, 1000, color=BLUE, at=0.6, id="k1")),
       S(L4(8, 9), OUT("k1", at=0.1), NOTE("Sugar: molecules with <b>no charge</b>", 140, 500, 1000, color=GREY, at=0.6, id="k2")),
       ASK("s9u05v4k2", "", "Explain why only the salt solution conducted.")),
    SC("idea", "Structures",
       S(L4(10, 11), NOTE("<b>Simple molecular</b>: low melting points, don't conduct", 140, 150, 1000, color=BLUE, id="t1")),
       S(L4(12), NOTE("Bromine boils at just <b>59 °C</b>", 140, 270, 1000, color=ORANGE, on="59", id="t2")),
       ASK("s9u05v4k3", "", "Complete the sentence."),
       S(L4(13, 15), OUT("t1", at=0.1), OUT("t2", at=0.1), ART("lt", lattices(), 40, 140, 640, at=0.5), PA("lt", "slide", SLIDE_X, 1.6, rep="end", on="sliding", fill="forwards"),
         NOTE("<b>Giant covalent</b>: a huge network of bonds", 140, 470, 1000, color=GREEN, on="network", id="t3")),
       ASK("s9u05v4k4", "", "Match each giant structure to its properties."),
       S(L4(16, 18), OUT("lt", at=0.1), OUT("t3", at=0.1), NOTE("<b>Giant ionic</b> lattice: high melting point", 140, 150, 1000, color=RED, at=0.6, id="t4"),
         NOTE("Conducts only when <b>melted or dissolved</b>", 140, 270, 1000, color=BLUE, on="melted", id="t5")),
       ASK("s9u05v4k5", "", "Sodium chloride conducts electricity only when melted or ______.")),
    SC("life", "Real data: melting points",
       S(L4(19), ART("m4", melt4(), 40, 140, 640), *[HIDE("m4", f"v{i}") for i in range(1, 5)]),
       S(L4(20), PA("m4", "b1", GROW, 0.6, on="Sulfur"), SHOW("m4", "v1", on="115")),
       S(L4(21), *[PA("m4", f"b{i}", GROW, 0.8, on=w) for i, w in ((2, "chloride"), (3, "dioxide"), (4, "magnesium"))], *[SHOW("m4", f"v{i}", on=w) for i, w in ((2, "801"), (3, "1713"), (4, "2852"))]),
       ASK("s9u05v4k6", "", "Match each solid to its melting point."),
       S(L4(22), NOTE("Why so low?", 780, 160, 460, color=YEL, on="decide")),
       ASK("s9u05v4k7", "", "Sulfur melts at only 115 °C. What type of structure does it have?")),
    SC("summary", "Your turn to shine",
       S(L4(23), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L4(24), OUT("q0", at=0.1), NOTE('1. Why is neon unreactive?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L4(25), NOTE('It has a full outer shell of electrons.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L4(26), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. What is a covalent bond?', 200, 160, 880, color=YEL, id="q2", at=0.6), wait=3),
       S(L4(27), NOTE('A shared pair of electrons between non-metal atoms.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L4(28), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. What is a negative ion called?', 200, 160, 880, color=YEL, id="q3", at=0.6), wait=3),
       S(L4(29), NOTE('An anion.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L4(30), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why is graphite soft but diamond hard?', 200, 160, 880, color=YEL, id="q4", at=0.6), wait=3),
       S(L4(31), NOTE("Graphite's layers slide; each carbon in diamond has four strong bonds.", 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
