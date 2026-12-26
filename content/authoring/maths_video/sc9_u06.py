# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 6 Displacement Reactions – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}
from maths_video.lib_sc9 import *   # the Stage 9 drawing library
R = 690   # the explanation cards sit right of the drawings
OLD = {}

# ---------------------------------------------------------------- 6.1 Describing chemical reactions
O = "O1"
AT["6.1"] = {"s9u06v1k1": 29.8, "s9u06v1k2": 44.1, "s9u06v1k3": 56.3, "s9u06v1k4": 70.6, "s9u06v1k5": 86.9, "s9u06v1k6": 98.7, "s9u06v1k7": 118.4}
QS["6.1"] = {
    "s9u06v1k1": ex("s9u06v1k1q", "H", "O1", "Heavy metals like lead and mercury are toxic. Explain how adding a more reactive metal can clean polluted water.",
                    [("the more reactive metal displaces the toxic metal from its compound", ["displace|push|more reactive|replace"]), ("so the toxic metal comes out of solution and can be removed", ["out of solution|remove|filter|collect|solid"])],
                    "A more reactive metal displaces the toxic metal from its compound, pushing it out of solution as a solid, so it can be filtered out of the water.",
                    hint="This is a displacement reaction.", need=2),
    "s9u06v1k2": cloze("s9u06v1k2q", O, "Complete the sentences.", "In a reaction, the atoms of the reactants {0} and bond in new ways. Two hydrogen molecules react with one oxygen molecule to form {1} water molecules.",
                       [["rearrange", "re-arrange", "are rearranged"], ["2", "two"]], "Count the hydrogen atoms: 4.", "Atoms rearrange; 2H₂ + O₂ → 2H₂O."),
    "s9u06v1k3": mt("s9u06v1k3q", "M", O, "Match each to its meaning.",
                    [("word equation", "uses names: hydrogen + oxygen → water"), ("symbol equation", "uses symbols and formulae: 2H₂ + O₂ → 2H₂O"), ("the arrow", "shows the direction of the reaction")],
                    hint="Chemists all over the world understand symbols.", reason="Reactants on the left, products on the right."),
    "s9u06v1k4": fill("s9u06v1k4q", O, "The formula of water is H₂O. How many hydrogen atoms are there for every oxygen atom?", [value(2, "atoms", "hydrogen atoms")],
                      "The small number after H.", "H₂O: two hydrogen atoms for every oxygen atom."),
    "s9u06v1k5": mc("s9u06v1k5q", "M", O, "PREDICT: magnesium is heated in a crucible, letting air in now and then. After the reaction, the mass will be…",
                    ("higher", "Yes – it rose from 25.24 g to 25.40 g."), [("lower", "Nothing escapes as a gas; oxygen from the air is added."), ("the same", "Oxygen atoms from the air join the magnesium."),
                                                                         ("zero", "A white powder is left.")],
                    hint="Where does the oxygen come from?", reason="Magnesium + oxygen (from air) → magnesium oxide, which is heavier.", skill="Prediction"),
    "s9u06v1k6": fill("s9u06v1k6q", O, "The crucible and contents weighed 25.24 g before and 25.40 g after heating. By how much did the mass increase, in g?", [value(0.16, "g", "grams")],
                      "After − before.", "25.40 − 25.24 = 0.16 g: the mass of oxygen that joined the magnesium.", mis=[([value(50.64)], "Subtract, do not add.")], skill="Data"),
    "s9u06v1k7": mt("s9u06v1k7q", "M", O, "Match each substance to its part in the crucible experiment.",
                    [("magnesium", "the reactant that glows brilliant white"), ("oxygen", "comes from the air and joins the magnesium"), ("magnesium oxide", "the white powder product, heavier than the magnesium")],
                    hint="2Mg + O₂ → 2MgO.", reason="No atoms are made or destroyed: the oxygen atoms account for the extra mass."),
}

# ---------------------------------------------------------------- 6.2 Displacement reactions
AT["6.2"] = {"s9u06v2k1": 14.7, "s9u06v2k2": 28.6, "s9u06v2k3": 57.8, "s9u06v2k4": 71.2, "s9u06v2k5": 97.9, "s9u06v2k6": 147.4, "s9u06v2k7": 151.7}
QS["6.2"] = {
    "s9u06v2k1": mc("s9u06v2k1q", "M", "O2", "Which of these is the least reactive?",
                    ("gold", "Yes – it does not even react with acids."), [("potassium", "Potassium reacts violently with cold water."), ("iron", "Iron reacts slowly."), ("sodium", "Sodium is very reactive.")],
                    hint="Why does gold jewellery stay shiny?", reason="Gold is at the bottom of the reactivity series.", skill="Knowledge"),
    "s9u06v2k2": ex("s9u06v2k2q", "H", "O2", "Explain why potassium is more reactive than sodium.",
                    [("potassium has more shells, so its outer electron is further from the nucleus", ["shell|further|farther|bigger|distance"]), ("so the outer electron is easier to lose", ["easier|lose|lost|held less"])],
                    "Potassium has more shells, so its outer electron is further from the nucleus and easier to lose. Reactivity depends on how easily a metal loses its outer electrons.",
                    hint="Where is the outer electron?", need=2),
    "s9u06v2k3": cloze("s9u06v2k3q", "O3", "Complete the word equation.", "copper + silver nitrate → copper {0} + {1}",
                       [["nitrate"], ["silver"]], "A + BC → AC + B: here copper is A. What are B and C?", "copper + silver nitrate → copper nitrate + silver (blue solution, silver crystals)."),
    "s9u06v2k4": mt("s9u06v2k4q", "M", "O3", "Match each experiment to what happens.",
                    [("iron nail in copper sulfate", "brown copper coats the nail; the solution turns green"), ("copper in silver nitrate", "the solution turns blue and silver crystals appear"), ("silver in copper nitrate", "nothing happens")],
                    hint="Only a more reactive metal can displace.", reason="A more reactive metal displaces a less reactive one from its compound.", skill="Application"),
    "s9u06v2k5": mt("s9u06v2k5q", "M", "O3", "Use the reactivity series. Match each mixture to the result.",
                    [("zinc + calcium chloride", "no reaction"), ("magnesium + copper sulfate", "magnesium sulfate + copper"), ("aluminium + iron oxide", "aluminium oxide + molten iron")],
                    hint="Is the free element higher than the one in the compound?", reason="The aluminium–iron oxide reaction is used in thermite welding.", skill="Application"),
    "s9u06v2k6": fill("s9u06v2k6q", "O3", "Waste from mines contains copper compounds. Scrap iron is added. Which metal is displaced, so it can be collected and reused?", ["copper", "Cu"],
                      "Iron is more reactive than…", "Iron displaces copper from its compounds.", mis=[(["iron"], "Iron does the displacing. Which metal was in the compounds before?")]),
    "s9u06v2k7": fill("s9u06v2k7q", "O3", "Will copper displace iron from iron sulfate solution? Answer yes or no.", ["no", "/^\\s*(?:no\\b(?!\\s+(?:idea|clue|doubt|problem)\\b)|nope\\b|it (?:will not|won'?t|cannot|can'?t))(?!.*\\byes\\b)/i"],
                      "Is copper above or below iron in the series?", "No – copper is less reactive than iron, so it cannot displace it.", mis=[(["yes"], "Only a more reactive metal can displace another. Is copper above or below iron in the series?")]),
}


# ---------------------------------------------------------------- the videos, rebuilt on the old voice (user, 11 Dec)
OLD_61 = [None] * 4 + [   # the old recording, line by line (index = the line number in the full .srt)
          'Welcome to Unit 6: Displacement Reactions.',
          'Heavy metals like lead, cadmium and mercury are toxic even in tiny amounts.',
          'To clean polluted water, we can add a more reactive metal that pushes the toxic metal out of solution.',
          "That's a displacement reaction!",
          'In a chemical reaction,',
          'the atoms of the reactants rearrange and bond in new ways to form products with different properties.',
          'Here, two hydrogen molecules react with one oxygen molecule to form two water molecules.',
          'A word equation summarises this using names: hydrogen plus oxygen gives water.',
          'Reactants go on the left, products on the right, and the arrow shows the direction of the reaction.',
          'A symbol equation uses chemical symbols and formulae: two H two, plus O two, gives two H two O.',
          'Chemists all over the world understand it,',
          'and the formula of water shows two hydrogen atoms for every oxygen atom.',
          'A coil of magnesium ribbon is put in a crucible with a lid and weighed: 25.24 grams.',
          'It is heated strongly, lifting the lid slightly now and then to let air in.',
          'Predict: after the reaction, will the mass be higher, lower or the same? Pause and decide.',
          'Watch. The magnesium glows brilliant white inside the crucible.',
          'A white powder is left. The crucible and its contents now weigh 25.40 grams.',
          'Explain what you saw.',
          'Magnesium has reacted with oxygen from the air to form magnesium oxide: two Mg plus O two gives two MgO.',
          'The oxygen atoms have joined the magnesium,',
          'so the solid product is heavier than the magnesium we started with. No atoms are made or destroyed.',
          'Pause and explain it in your own words.',
]

L1 = lambda a, b=None: " ".join(OLD_61[a:(b or a) + 1])
OLD["6.1"] = ("s9u06_6.1_body.mp3", "s9u06_6.1_body.srt")
VIDEOS["6.1"] = [
    SC("hook", "Cleaning polluted water",
       S(L1(4, 5), NOTE("Lead, cadmium, mercury: toxic in <b>tiny amounts</b>.", 200, 180, 880, on="Heavy")),
       S(L1(6, 7), NOTE("A more reactive metal <b>pushes them out</b>: displacement.", 200, 330, 880, color=GREEN, on="displacement")),
       ASK("s9u06v1k1", "", "Heavy metals like lead and mercury are toxic. Explain how adding a more reactive metal can clean polluted water.")),
    SC("idea", "Equations",
       S(L1(8, 10), ART("we", water_eq(), 40, 140, 600), HIDE("we", "arr"), HIDE("we", "rhs"), SHOW("we", "arr", on="form"), SHOW("we", "rhs", on="water")),
       S(L1(11, 12), NOTE("hydrogen + oxygen → water", R, 170, 540, color=BLUE, on="hydrogen", id="q1"), NOTE("Reactants <b>left</b> · products <b>right</b>", R, 300, 540, color=GREEN, on="Reactants", id="q2")),
       ASK("s9u06v1k2", "", "Complete the sentences."),
       ASK("s9u06v1k3", "", "Match each to its meaning."),
       S(L1(13, 15), OUT("q1", at=0.1), OUT("q2", at=0.1), NOTE("2H₂ + O₂ → 2H₂O", R, 170, 540, color=RED, at=0.6), NOTE("H₂O: <b>two</b> H for every O", R, 300, 540, color=ORANGE, on="formula")),
       ASK("s9u06v1k4", "", "The formula of water is H₂O. How many hydrogen atoms are there for every oxygen atom?")),
    SC("example", "Predict, watch, explain: heating magnesium",
       S(L1(16, 17), ART("cr", crucible(), 40, 140, 640), *[HIDE("cr", p) for p in ("glow", "powder", "m2")]),
       S(L1(18), NOTE("Higher, lower or the same?", 140, 500, 1000, color=YEL, on="Predict", id="c0")),
       ASK("s9u06v1k5", "", "PREDICT: magnesium is heated in a crucible, letting air in now and then. Will the mass be higher, lower or the same?"),
       S(L1(19), SHOW("cr", "glow", on="glows"), PA("cr", "glow", [{"opacity": 0.6}, {"opacity": 1}], 0.5, rep="end", on="glows", fill="forwards")),
       S(L1(20), PA("cr", "glow", GONE, 0.4, at=0.2, fill="forwards"), SHOW("cr", "powder", on="powder"), SHOW("cr", "m2", on="25.40")),
       ASK("s9u06v1k6", "", "The crucible and contents weighed 25.24 g before and 25.40 g after heating. By how many grams did the mass increase?"),
       S(L1(21, 22), OUT("c0", at=0.1), NOTE("2Mg + O₂ → 2MgO", 140, 500, 1000, color=GREEN, at=0.6, id="c1")),
       S(L1(23, 25), OUT("c1", at=0.1), NOTE("Oxygen atoms joined: <b>heavier</b>. No atoms made or lost.", 140, 500, 1000, color=BLUE, at=0.6)),
       ASK("s9u06v1k7", "", "Match each substance to its part in the crucible experiment.")),
]

OLD_62 = [None] * 1 + [   # the old recording, line by line (index = the line number in the full .srt)
          'The reactivity series lists elements from most to least reactive.',
          'Potassium reacts violently even with cold water, iron reacts slowly,',
          "and gold is so unreactive it won't even react with acids. That's why gold and silver jewellery stays shiny.",
          "A metal's reactivity depends on how easily it loses its outer electrons.",
          'Potassium is more reactive than sodium because it has more shells,',
          'so its outer electron is further from the nucleus and easier to lose.',
          'In a displacement reaction, a more reactive element displaces, or pushes out,',
          'a less reactive element from its compound. If A is more reactive than B, then A plus BC gives AC plus B.',
          'Drop copper into silver nitrate solution. Copper is more reactive than silver,',
          'so it displaces it: the solution turns blue as copper nitrate forms, and silver crystals appear.',
          'Put silver into copper nitrate, and nothing happens, because silver is less reactive.',
          'Hang a clean iron nail in blue copper sulfate solution.',
          'A brown coating of copper forms on the nail, and the solution turns green as iron sulfate forms.',
          'Iron is above copper in the reactivity series.',
          'Displacement reactions are useful. In thermite welding, aluminium powder reacts with iron oxide.',
          'Aluminium is more reactive, so it takes the oxygen, producing aluminium oxide and molten iron,',
          'which welds railway rails together.',
          'We can predict reactions with the reactivity series. Zinc in calcium chloride?',
          'No reaction: calcium is more reactive. Magnesium in copper sulfate? Yes: magnesium is higher.',
          'Displacement reactions are used in industry and to clean up the environment. Here are four examples.',
          'In thermite welding, aluminium displaces iron from iron oxide.',
          'The reaction is so hot that the iron is molten and fills the gap between two rails.',
          'Waste solutions from mines contain copper compounds.',
          'Adding scrap iron displaces the copper, so it can be collected and reused.',
          'Factory waste water can contain toxic metals.',
          'A more reactive metal displaces them so they can be filtered out of the water.',
          'Jewellers know that gold and silver are near the bottom of the reactivity series,',
          'so they are not attacked by most solutions.',
          'In each case, a more reactive metal displaces a less reactive one.',
          'Pause and predict: will copper displace iron from iron sulfate?',
          'Now it is your turn to shine! Pause the video after each question and try to answer it first.',
          'Question 1: What are the substances at the start of a reaction called? Pause the video now.',
          'Answer: Reactants.',
          'Question 2: What is a displacement reaction? Pause the video now.',
          'Answer: A more reactive element pushes a less reactive one out of its compound.',
          'Question 3: Will silver react with copper nitrate solution? Why? Pause the video now.',
          'Answer: No, silver is less reactive than copper.',
          'Question 4: Why does an iron nail turn brown in copper sulfate? Pause the video now.',
          'Answer: Iron displaces copper, which coats the nail.',
]

L2 = lambda a, b=None: " ".join(OLD_62[a:(b or a) + 1])
OLD["6.2"] = ("s9u06_6.2.mp3", "s9u06_6.2.srt")
VIDEOS["6.2"] = [
    SC("idea", "The reactivity series",
       S(L2(1, 3), ART("sr", series(), 40, 120, 600), NOTE("Gold stays <b>shiny</b>.", R, 170, 540, color=YEL, on="gold", id="r1")),
       ASK("s9u06v2k1", "", "Which of these is the least reactive?"),
       S(L2(4, 6), NOTE("More shells → outer electron <b>easier to lose</b>", R, 330, 540, color=RED, on="shells", id="r2")),
       ASK("s9u06v2k2", "", "Explain why potassium is more reactive than sodium.")),
    SC("idea", "Displacement reactions",
       S(L2(7, 8), NOTE("A + BC → AC + B, if A is <b>more reactive</b>", 140, 470, 1000, color=GREEN, id="d0")),
       ASK("s9u06v2k3", "", "Complete the word equation."),
       S(L2(9, 10), OUT("d0", at=0.1), ART("cs", copper_silver(), 40, 130, 600, at=0.5), HIDE("cs", "blue"), HIDE("cs", "xtal"), SHOW("cs", "blue", on="blue", dur=2.0), SHOW("cs", "xtal", on="crystals", dur=1.2)),
       S(L2(11), NOTE("Silver in copper nitrate: <b>nothing</b>", R, 170, 540, color=GREY, on="nothing", id="d1")),
       S(L2(12, 14), OUT("cs", at=0.1), OUT("d1", at=0.1), ART("nc", nail_copper(), 40, 130, 600, at=0.5), HIDE("nc", "coat"), SHOW("nc", "green", dur=0.1, at=0),
         PA("nc", "blue", FADE_BLUE, 3.0, on="green", fill="forwards"), SHOW("nc", "coat", on="brown", dur=1.6)),
       ASK("s9u06v2k4", "", "Match each experiment to what happens."),
       S(L2(15, 17), OUT("nc", at=0.1), NOTE("<b>Thermite</b>: aluminium takes oxygen from iron oxide → molten iron", 140, 200, 1000, color=ORANGE, at=0.6, id="d2")),
       S(L2(18, 19), NOTE("Zn + CaCl₂: <b>no</b> · Mg + CuSO₄: <b>yes</b>", 140, 340, 1000, color=BLUE, on="Zinc", id="d3")),
       ASK("s9u06v2k5", "", "Use the reactivity series. Match each mixture to the result.")),
    SC("life", "Displacement at work",
       S(L2(20, 22), NOTE("<b>Welding rails</b>: molten iron fills the gap", 140, 140, 1000, color=ORANGE)),
       S(L2(23, 24), NOTE("<b>Mine waste</b>: scrap iron recovers copper", 140, 250, 1000, color=GREY, on="Waste")),
       ASK("s9u06v2k6", "", "Waste from mines contains copper compounds. Scrap iron is added. Which metal is displaced?"),
       S(L2(25, 26), NOTE("<b>Waste water</b>: toxic metals pushed out, filtered", 140, 360, 1000, color=BLUE, on="Factory")),
       S(L2(27, 30), NOTE("<b>Jewellery</b>: gold and silver near the bottom", 140, 470, 1000, color=YEL, on="Jewellers")),
       ASK("s9u06v2k7", "", "Will copper displace iron from iron sulfate solution? Answer yes or no, and give a reason.")),
    SC("summary", "Your turn to shine",
       S(L2(31), NOTE("Answer each question <b>before</b> you hear the answer.", 200, 200, 880, on="Pause", id="q0")),
       S(L2(32), OUT("q0", at=0.1), NOTE('1. What are the substances at the start of a reaction called?', 200, 160, 880, color=YEL, id="q1", at=0.6), wait=3),
       S(L2(33), NOTE('Reactants.', 200, 290, 880, color=GREEN, id="a1", on="Answer")),
       S(L2(34), OUT("q1", at=0.1), OUT("a1", at=0.1), NOTE('2. What is a displacement reaction?', 200, 160, 880, color=YEL, id="q2", at=0.6), wait=3),
       S(L2(35), NOTE('A more reactive element pushes a less reactive one out of its compound.', 200, 290, 880, color=GREEN, id="a2", on="Answer")),
       S(L2(36), OUT("q2", at=0.1), OUT("a2", at=0.1), NOTE('3. Will silver react with copper nitrate? Why?', 200, 160, 880, color=YEL, id="q3", at=0.6), wait=3),
       S(L2(37), NOTE('No: silver is less reactive than copper.', 200, 290, 880, color=GREEN, id="a3", on="Answer")),
       S(L2(38), OUT("q3", at=0.1), OUT("a3", at=0.1), NOTE('4. Why does an iron nail turn brown in copper sulfate?', 200, 160, 880, color=YEL, id="q4", at=0.6), wait=3),
       S(L2(39), NOTE('Iron displaces copper, which coats the nail.', 200, 290, 880, color=GREEN, id="a4", on="Answer")),
       ),
]
