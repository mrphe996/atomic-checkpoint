# -*- coding: utf-8 -*-
"""Science Stage 8 · Unit 6 Chemical Reactivity – questions for the old lesson videos in the new frame (tools/maths_video/reframe.py).
AT[sec] = {stop id: pause time in the OLD video, seconds} (reframe.py moves it by the new intro); QS[sec] = the question at each stop."""
from maths_video.sci import *
from c_kit import ms

VIDEOS, QS, PRAC, AT = {}, {}, {}, {}

# ---------------------------------------------------------------- 6.1 Metals and oxygen
O = "O1"
AT["6.1"] = {"s8u06v1k1": 43.3, "s8u06v1k2": 76.8, "s8u06v1k3": 93.1, "s8u06v1k4": 108.4, "s8u06v1k5": 125.1, "s8u06v1k6": 140.7, "s8u06v1k7": 161.8}
QS["6.1"] = {
    "s8u06v1k1": mc("s8u06v1k1q", "M", O, "PREDICT: strips of magnesium, copper and gold are held in a hot flame. Which will react most strongly with oxygen?",
                    ("magnesium", "Yes – it burns with a dazzling white flame."), [("copper", "Copper reacts only slowly, on its surface."), ("gold", "Gold does not react with oxygen at all."),
                                                                                 ("all the same", "They have very different reactivities.")],
                    hint="Which metal is used in sparklers and flares?", reason="Magnesium is much more reactive than copper or gold.", skill="Prediction"),
    "s8u06v1k2": mt("s8u06v1k2q", "M", O, "Match each metal to what happened in the flame.",
                    [("magnesium", "burned with a dazzling white flame"), ("copper", "its surface turned black"), ("gold", "did not change")],
                    hint="Most reactive → least reactive.", reason="Magnesium > copper > gold in reactivity with oxygen."),
    "s8u06v1k3": cloze("s8u06v1k3q", O, "Complete the general word equation.", "metal + {0} → metal {1}",
                       [["oxygen"], ["oxide"]], "What does a metal react with in a flame?", "metal + oxygen → metal oxide, e.g. magnesium + oxygen → magnesium oxide."),
    "s8u06v1k4": fill("s8u06v1k4q", O, "Iron reacts slowly with oxygen (and water) over time. What does this form?", ["rust", "iron oxide", "hydrated iron oxide"],
                      "It is orange-brown and flaky.", "Iron slowly reacts to form rust."),
    "s8u06v1k5": fill("s8u06v1k5q", O, "Name one metal that does not react with oxygen, even when heated.", ["gold", "silver"],
                      "They keep their shine – perfect for jewellery.", "Silver and gold do not react with oxygen, even when heated.", mis=[(["copper"], "Copper reacts slowly when heated, forming black copper oxide.")]),
    "s8u06v1k6": ex("s8u06v1k6q", "H", O, "Electrolysis of iron oxide is more expensive than using a blast furnace. When could it still be the better choice? Explain.",
                    [("a blast furnace releases lots of carbon dioxide, a greenhouse gas", ["carbon dioxide|co2|greenhouse"]), ("electrolysis is better when the electricity is from renewable sources", ["renewable|solar|wind|sustainable|green"])],
                    "A blast furnace releases lots of carbon dioxide, a greenhouse gas. Electrolysis is more sustainable when its electricity comes from renewable sources.",
                    hint="Think about greenhouse gases and where the electricity comes from.", need=2),
    "s8u06v1k7": mt("s8u06v1k7q", "M", O, "Match each method or metal to its description.",
                    [("blast furnace", "ore reacts with carbon monoxide, releasing lots of carbon dioxide"), ("electrolysis", "an electric current splits molten iron oxide"),
                     ("sodium and potassium", "can only be extracted by electrolysis")],
                    hint="Very reactive metals need the most energy to extract.", reason="Iron can be extracted by a blast furnace or by electrolysis."),
}

# ---------------------------------------------------------------- 6.2 Metals and water
O = "O2"
AT["6.2"] = {"s8u06v2k1": 12.6, "s8u06v2k2": 21.5, "s8u06v2k3": 27.0, "s8u06v2k4": 39.2, "s8u06v2k5": 46.8, "s8u06v2k6": 63.7, "s8u06v2k7": 80.7}
QS["6.2"] = {
    "s8u06v2k1": cloze("s8u06v2k1q", O, "Complete the general word equation.", "metal + water → metal {0} + {1}",
                       [["hydroxide"], ["hydrogen"]], "A gas is given off.", "metal + water → metal hydroxide + hydrogen."),
    "s8u06v2k2": mt("s8u06v2k2q", "M", O, "Match each metal to how it reacts with cold water.",
                    [("potassium", "whizzes around violently; the hydrogen may burn"), ("calcium", "reacts steadily, forming a milky precipitate"), ("magnesium", "reacts only slowly")],
                    hint="Potassium is the most reactive.", reason="The more reactive the metal, the more violent the reaction with water."),
    "s8u06v2k3": fill("s8u06v2k3q", O, "The solutions made when metals react with water are tested with Universal Indicator. Are they acidic, neutral or alkaline?", ["alkaline", "alkali"],
                      "Metal hydroxides…", "Metal hydroxide solutions are alkaline.", mis=[(["acidic", "acid"], "Metal hydroxides are alkalis.")]),
    "s8u06v2k4": fill("s8u06v2k4q", O, "Heated magnesium forms magnesium oxide with steam instead of the hydroxide. What is an unexpected result like this called?", ["anomaly", "an anomaly", "anomalous result", "anomalous"],
                      "It starts with 'anom…'.", "An unexpected result is an anomaly."),
    "s8u06v2k5": ms("s8u06v2k5q", "M", O, "Select ALL the metals that do not react with water at all.", ["copper", "silver", "gold"],
                    [("calcium", "Calcium reacts steadily with cold water."), ("zinc", "Zinc reacts with hot water.")],
                    reason="The least reactive metals do not react with water.", skill="Knowledge"),
    "s8u06v2k6": mc("s8u06v2k6q", "M", O, "The volume of hydrogen from calcium rises quickly, then levels off at about 80 cm³. Why does it level off?",
                    ("The calcium is used up.", "Yes – no calcium left, so no more hydrogen."), [("The water boils away.", "The water is still there; the calcium has run out."),
                                                                                         ("Hydrogen dissolves in the water.", "It levels off because the reaction has stopped."), ("The measuring cylinder is full.", "80 cm³ is the total made, not the size of the cylinder.")],
                    hint="What is needed for the reaction to keep going?", reason="The reaction stops when a reactant is used up.", skill="Data"),
    "s8u06v2k7": mt("s8u06v2k7q", "M", O, "The same mass of each metal is put in cold water. Match each metal to the hydrogen it made.",
                    [("calcium", "about 80 cm³"), ("magnesium", "less than 1 cm³ in five minutes")],
                    hint="Which is more reactive with water?", reason="More hydrogen, faster → more reactive: calcium is more reactive than magnesium.", skill="Data"),
}

# ---------------------------------------------------------------- 6.3 Metals and dilute acids
O = "O3"
AT["6.3"] = {"s8u06v3k1": 11.6, "s8u06v3k2": 16.8, "s8u06v3k3": 27.0, "s8u06v3k4": 32.2, "s8u06v3k5": 41.1, "s8u06v3k6": 51.0, "s8u06v3k7": 75.9}
QS["6.3"] = {
    "s8u06v3k1": mt("s8u06v3k1q", "M", O, "Match each acid to the salts it makes.",
                    [("hydrochloric acid", "chlorides"), ("sulfuric acid", "sulfates"), ("nitric acid", "nitrates")],
                    hint="Look at the middle of each acid's name.", reason="The salt depends on the acid."),
    "s8u06v3k2": cloze("s8u06v3k2q", O, "Complete the general word equation.", "metal + dilute acid → a metal {0} + {1}",
                       [["salt"], ["hydrogen"]], "The same gas as with water.", "metal + acid → salt + hydrogen."),
    "s8u06v3k3": mc("s8u06v3k3q", "M", O, "Magnesium, zinc and copper are put in dilute hydrochloric acid. Which reacts most vigorously?",
                    ("magnesium", "Yes – it fizzes vigorously."), [("zinc", "Zinc reacts, but more slowly."), ("copper", "Copper does not react at all."), ("all the same", "They are different in reactivity.")],
                    hint="Which is highest in the reactivity series?", reason="Magnesium > zinc > copper.", skill="Application"),
    "s8u06v3k4": ex("s8u06v3k4q", "M", O, "Why do aluminium drinks cans need a plastic lining inside?",
                    [("fizzy drinks are acidic", ["acid"]), ("acid would react with the aluminium / the lining stops the reaction", ["react|lining|protect|stop|corrode"])],
                    "Fizzy drinks are acidic, and the acid would react with the aluminium, so a plastic lining keeps them apart.",
                    hint="Fizzy drinks contain carbonic acid.", need=2),
    "s8u06v3k5": fill("s8u06v3k5q", O, "Gold does not react with dilute acids, water or oxygen. What do we call a substance that does not react with other substances?", ["inert"],
                      "It starts with 'in…'.", "A substance that does not react is inert."),
    "s8u06v3k6": fill("s8u06v3k6q", O, "A reaction makes a mixture of products, but only one is wanted. What are the unwanted substances called?", ["impurities", "impurity"],
                      "They make the product less pure.", "Unwanted substances are impurities, and they must be removed, e.g. from medicines."),
    "s8u06v3k7": mt("s8u06v3k7q", "M", O, "The same mass of each metal powder is added to the same acid. Match each metal to its temperature rise.",
                    [("magnesium", "18 °C"), ("zinc", "6 °C"), ("iron", "3 °C"), ("copper", "no change")],
                    hint="The more reactive, the more heat released.", reason="A bigger temperature rise means a more vigorous reaction, so it can order the metals.", skill="Data"),
}

# ---------------------------------------------------------------- 6.4 The reactivity series
O = "O4"
AT["6.4"] = {"s8u06v4k1": 16.5, "s8u06v4k2": 32.2, "s8u06v4k3": 61.7, "s8u06v4k4": 93.0, "s8u06v4k5": 107.0, "s8u06v4k6": 118.0, "s8u06v4k7": 128.2}
QS["6.4"] = {
    "s8u06v4k1": cloze("s8u06v4k1q", O, "Complete the reactivity series.", "Most reactive: {0}, sodium, calcium, magnesium, zinc, iron, copper, silver, and least reactive: {1}.",
                       [["potassium"], ["gold"]], "The one stored in oil is at the top.", "Potassium is the most reactive; gold is the least."),
    "s8u06v4k2": mt("s8u06v4k2q", "M", O, "Match each to how it uses metals.",
                    [("galvanised steel", "a zinc coating keeps air and water away from the iron"), ("catalytic converter", "platinum, palladium and rhodium speed up reactions in exhaust gases"),
                     ("a catalyst", "speeds up a reaction without being changed itself")],
                    hint="Galvanising uses zinc.", reason="The reactivity series helps us choose metals for jobs."),
    "s8u06v4k3": mc("s8u06v4k3q", "M", O, "PREDICT: zinc is put in copper sulfate solution, and copper is put in zinc sulfate solution. Where will a reaction happen?",
                    ("only with zinc in copper sulfate", "Yes – zinc is more reactive, so it displaces copper."), [("only with copper in zinc sulfate", "Copper is less reactive, so it cannot displace zinc."),
                                                                                                       ("in both beakers", "Only the more reactive metal can displace the other."), ("in neither beaker", "Zinc is more reactive than copper, so one reaction does happen.")],
                    hint="Which metal is higher in the reactivity series?", reason="A more reactive metal displaces a less reactive one from its compound.", skill="Prediction"),
    "s8u06v4k4": ex("s8u06v4k4q", "H", O, "Explain why the zinc became coated with copper, but nothing happened to the copper strip. Include the word equation.",
                    [("zinc is more reactive than copper", ["more reactive|reactive"]), ("zinc displaces/pushes copper out; zinc + copper sulfate → zinc sulfate + copper", ["displac|push|zinc sulfate"])],
                    "Zinc is more reactive than copper, so it pushes copper out of its compound: zinc + copper sulfate → zinc sulfate + copper. Copper is less reactive, so it cannot displace zinc.",
                    hint="This is a displacement reaction.", need=2),
    "s8u06v4k5": cloze("s8u06v4k5q", O, "Write the word equation for magnesium burning in oxygen.", "magnesium + oxygen → {0}",
                       [["magnesium oxide"]], "metal + oxygen → metal oxide.", "magnesium + oxygen → magnesium oxide."),
    "s8u06v4k6": mt("s8u06v4k6q", "M", O, "Use the reactivity series. Match each mixture to what happens.",
                    [("zinc + copper sulfate", "zinc sulfate + copper"), ("copper + zinc sulfate", "no reaction"), ("magnesium + copper sulfate", "magnesium sulfate + copper")],
                    hint="Is the metal more reactive than the one in the compound?", reason="Only a more reactive metal can displace a less reactive one.", skill="Application"),
    "s8u06v4k7": fill("s8u06v4k7q", O, "What salt forms when zinc reacts with dilute hydrochloric acid?", ["zinc chloride"],
                      "Hydrochloric acid makes chlorides.", "Zinc chloride (plus hydrogen gas).", mis=[(["zinc sulfate"], "Sulfuric acid makes sulfates. Hydrochloric acid makes chlorides.")]),
}
