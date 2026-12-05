# -*- coding: utf-8 -*-
"""Science Stage 9 · Unit 6 Displacement Reactions – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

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
                       [["nitrate"], ["silver"]], "Copper is more reactive, so it pushes out the silver.", "copper + silver nitrate → copper nitrate + silver (blue solution, silver crystals)."),
    "s9u06v2k4": mt("s9u06v2k4q", "M", "O3", "Match each experiment to what happens.",
                    [("iron nail in copper sulfate", "brown copper coats the nail; the solution turns green"), ("copper in silver nitrate", "the solution turns blue and silver crystals appear"), ("silver in copper nitrate", "nothing happens")],
                    hint="Only a more reactive metal can displace.", reason="A more reactive metal displaces a less reactive one from its compound.", skill="Application"),
    "s9u06v2k5": mt("s9u06v2k5q", "M", "O3", "Use the reactivity series. Match each mixture to the result.",
                    [("zinc + calcium chloride", "no reaction"), ("magnesium + copper sulfate", "magnesium sulfate + copper"), ("aluminium + iron oxide", "aluminium oxide + molten iron")],
                    hint="Is the free element higher than the one in the compound?", reason="The aluminium–iron oxide reaction is used in thermite welding.", skill="Application"),
    "s9u06v2k6": fill("s9u06v2k6q", "O3", "Waste from mines contains copper compounds. Scrap iron is added. Which metal is displaced, so it can be collected and reused?", ["copper"],
                      "Iron is more reactive than…", "Iron displaces copper from its compounds.", mis=[(["iron"], "Iron does the displacing; copper is pushed out.")]),
    "s9u06v2k7": fill("s9u06v2k7q", "O3", "Will copper displace iron from iron sulfate solution? Answer yes or no.", ["no"],
                      "Is copper above or below iron in the series?", "No – copper is less reactive than iron, so it cannot displace it.", mis=[(["yes"], "Copper is BELOW iron, so it cannot displace it.")]),
}
