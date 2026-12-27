# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 9 Chemical Reactions – question pictures (Dec 2026): particle diagrams of reactants and products,
balances for conservation of mass, tubes for colour changes and precipitates, gas tests. Results are never drawn when asked."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u06 import MATTER, FES, SEALED, OPEN, balance
from science_figs.s7_u08 import LIME, SPLINT, BUR

TUBES = lambda *items: {"kind": "tubes", "items": [dict({"label": t}, **({"colour": c} if c else {}), **({"gas": True} if g else {})) for t, c, g in items]}
CO2R = {"kind": "sciMatter", "title": "carbon + oxygen → carbon dioxide", "boxes": [{"t": "carbon", "kind": "atoms", "a": "#4A4A4A"}, {"t": "oxygen", "kind": "mol", "a": "#D64545"}, {"t": "carbon dioxide", "kind": "compound", "a": "#D64545", "b": "#4A4A4A"}]}
MGO = balance({"kind": "sciMatter", "boxes": [{"t": "magnesium", "kind": "atoms", "a": "#B0BEC5"}, {"t": "oxygen", "kind": "mol", "a": "#D64545"}, {"t": "magnesium oxide", "kind": "compound1", "a": "#D64545", "b": "#B0BEC5"}]})
CHANGES = CARDS(("flame", "burning wood"), ("ice", "ice melting"), ("", "baking a cake"), ("paper", "tearing paper"))
GLOW = {"kind": "sciGasTest", "test": "glowing"}
RUST = {"kind": "sciRust", "after": False}
CU = {"kind": "tubes", "items": [{"label": "iron nail", "colour": "#3B8EDB", "metal": "in copper sulfate", "metalColour": "#7D8590"}]}   # a tube prints `metal` under the label
PPT = TUBES(("solution 1", None, False), ("solution 2", None, False), ("mixed", "#F2F2EE", False))

FIGS = {}
for ids, f in [
    # 9.1 Physical and chemical changes
    ("u9s1r1", CARDS(("ice", "ice melting"), ("candle", "a candle burning"), ("paper", "paper tearing"), ("padlock", "a padlock rusting"), ("bread", "bread toasting"))),
    ("v2_s7u09_9_1_01", CARDS(("flame", "burning"), ("cup", "melting"), ("flask", "a colour change"))),
    ("u9s1p09", CARDS(("", "butter melting"), ("flame", "fireworks exploding"), ("beaker", "salt dissolving"), ("bottle", "milk going sour"))),
    ("u9s1p21", CARDS(("candle", "wax melts and sets"), ("match", "a match burns"), ("beaker", "salt dissolves"), ("bottle", "milk goes sour"))),
    ("u9s1r3 u9s1p14", CARD("cup", "Sugar dissolving in tea")), ("u9s1r4", CARD("flame", "Wood burning")),
    ("u9s1r6", CARD("battery", "Recharging a battery")), ("u9s1r8", {"kind": "sciLife", "items": [{"a": "bread", "t": "mould on bread"}]}),
    ("u9s1p05", CARDS(("ice", "an iceberg melting"), ("match", "a match burning"), ("bread", "bread baking"))),
    ("u9s1p06", CARDS(("ice", "ice melting"), ("", "baking a cake"), ("paper", "cutting paper"))),
    ("u9s1p07", CARD("factory", "A fertiliser factory")), ("u9s1p08", CARD("paper", "Tearing paper")),
    ("u9s1p10", {"kind": "heating", "thermometer": True}), ("u9s1p12", CARD("bread", "Toast with a brown crust")),
    ("u9s1p13", CARD("person", "Digesting food")), ("u9s1a1", CARDS(("cup", "dissolving sugar"), ("flame", "burning sugar"))),
    ("u9s1a2", CARDS(("egg", "a hard-boiled egg"), ("", "melted chocolate setting"))), ("u9s1a3", CARD("thermo", "It got hot")),
    ("u9s1a4", {"kind": "pie", "labels": ["chemical 15%", "physical"], "values": [15, 85]}),
    # 9.2 Simple chemical reactions
    ("u9s2r6 u9s2p16 u9s2a4", CO2R), ("u9s2r7", CO2R),
    ("u9s2r3 u9s2p17", CARD("flask", "Zinc in hydrochloric acid")), ("u9s2p12", CO2R),
    ("u9s2r5 u9s2p07", SEALED), ("u9s2r8", CARD("magnifier", "Iron and gold atoms")),
    ("u9s2p03", BUR),
    ("v2_s7u09_9_2_02", SPLINT), ("u9s2p05", FES), ("u9s2a3", FES), ("u9s2p08", CARD("flask", "Hydrogen burning in oxygen")),
    ("u9s2p09", CARD("sun", "A warm day")), ("u9s2p10 u9s2a2", {"kind": "flaskbalance", "cotton": False, "reading": "?", "label": "chalk + vinegar"}),
    ("u9s2p14 u9s2a1", MGO), ("u9s2a5", OPEN),
    # 9.3 Useful and harmful reactions
    ("u9s3r1 u9s3p08 u9s3p22 u9s3a1", CARD("flame", "A fuel burning")), ("u9s3r2", {"kind": "sciLife", "items": [{"a": "tree", "t": "a green plant in sunlight"}]}),
    ("u9s3r3", CARDS(("wheat", "making fertiliser"), ("bridge", "a bridge rusting"), ("car", "fuel burning in an engine"), ("statue", "acid rain on statues"), ("person", "digestion"))),
    ("u9s3p21", CARDS(("car", "petrol burning in an engine"), ("rustynail", "iron railings rusting"), ("wheat", "making fertiliser"), ("statue", "acid rain on a statue"))),
    ("u9s3p23", {"kind": "sciRust", "after": True}), ("u9s3p05 v2_s7u09_9_3_03", CARD("bridge", "A steel bridge")),
    ("u9s3r5 u9s3p14 u9s3p18 u9s3a3", CARD("statue", "Acid rain on a marble statue")),
    ("u9s3r7 u9s3p17", CARD("wheat", "Fertiliser for crops")), ("u9s3r8", CARD("tree", "An acid-damaged forest") if False else CARD("leaf", "An acid-damaged forest")),
    ("u9s3p03 u9s3p10", CARD("bottle", "Plastic bottles")), ("u9s3p07", CARD("", "A zinc-coated watering can")),
    ("u9s3p09", CARDS(("question", "chalk"), ("question", "eggshells"), ("question", "limestone"), ("question", "marble"))) if False else ("u9s3p09", None),
    ("u9s3p11", {"kind": "animalcell"}), ("u9s3p12", CARD("spoon", "Stainless steel")),
    ("u9s3p15 u9s3a5", {"kind": "sciLife", "items": [{"a": "snail", "t": "sea snail shell"}, {"a": "crab", "t": "shellfish"}]}),
    ("u9s3a2", CARD("ship", "Zinc blocks on a ship's steel hull")),
    # 9.4 Has a reaction taken place?
    ("u9s4r8", PPT), ("u9s4r4 u9s4p14", TUBES(("silver nitrate", None, False), ("sodium chloride", None, False), ("mixed", "#F7F7F7", False))),
    ("u9s4r5 u9s4a2 u9s4p07", CU), ("u9s4r6 u9s4a3 u9s4p10 u9s4p04", CARD("flask", "Magnesium ribbon in hydrochloric acid")),
    ("u9s4r7 u9s4p23 u9s4a1 s7u09s4h01", CARDS(("flask", "limewater"), ("flame", "lighted splint"), ("flame", "glowing splint"))),
    ("u9s4p03", CARD("bottle", "Vinegar and baking soda")), ("u9s4p05", LIME), ("u9s4p06", CARD("flask", "Hydrogen peroxide breaking down")),
    ("u9s4p15", CARD("flask", "The reactants are used up")), ("u9s4p16 u9s4p17", GLOW), ("u9s4p18", SPLINT),
    ("v2_s7u09_9_4_04 u9s4a4", TUBES(("bubbles", None, True), ("colour change", "#6CC070", False), ("a solid forms", "#F2F2EE", False))),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u09v3Aq01 s7u09v3Bq01", CHANGES), ("s7u09v3Aq03", MGO), ("s7u09v3Aq04", CO2R),
    ("s7u09v3Aq06", CARD("flame", "Methane burning")), ("s7u09v3Aq07", PPT), ("s7u09v3Aq08", GLOW),
    ("s7u09v3Aq15 s7u09v3Aq16", TUBES(("A", None, False), ("B", None, False), ("C", None, False), ("D", None, False))), ("s7u09v3Aq17", SPLINT), ("s7u09v3Aq18", SPLINT),
    ("s7u09v3Aq19 s7u09v3Aq20", CARD("bike", "A steel bike chain")), ("s7u09v3Aq21", CARD("candle", "A burning candle")),
    ("s7u09v3Aq22", CARD("flame", "Wood burning to ash")), ("s7u09v3Aq23", CARD("statue", "A limestone statue in a city")),
    ("s7u09v3Aq24", CARD("ship", "Zinc blocks on a ship's hull")), ("s7u09v3Aq25", CARDS(("wheat", "making fertiliser"), ("car", "a car rusting"))),
    ("s7u09v3Bq03 s7u09v3Bq04", FES), ("s7u09v3Bq06", CARD("flame", "A fuel burning")), ("s7u09v3Bq07", LIME),
    ("s7u09v3Bq15 s7u09v3Bq16", TUBES(("mixed", "#F2E44A", False))), ("s7u09v3Bq17 s7u09v3Bq18 s7u09v3Bq19", CARDS(("nail", "iron"), ("nail", "steel"), ("spoon", "stainless steel"))),
    ("s7u09v3Bq20", RUST), ("s7u09v3Bq21", TUBES(("a tablet in water", None, True))), ("s7u09v3Bq22", CARD("flame", "Burning fuels")),
    ("s7u09v3Bq23", CO2R), ("s7u09v3Bq24", CARD("can", "A tin-coated steel can with a scratch")), ("s7u09v3Bq25", CARD("egg", "Frying an egg")),
]:
    for i in ids.split(): FIGS[i] = f
FIGS["u9s1p09"] = CARDS(("pan", "butter melting"), ("fireworks", "fireworks exploding"), ("beaker", "salt dissolving"), ("milk", "milk going sour"))
FIGS["u9s1p13"] = CARD("person", "The human body")
FIGS["u9s1p21"] = CARDS(("candle", "wax melts and sets"), ("match", "a match burns"), ("beaker", "salt dissolves"), ("milk", "milk goes sour"))
FIGS["u9s1a1"] = CARDS(("beaker", "dissolving sugar"), ("flame", "burning sugar"))
FIGS["u9s1a2"] = {"kind": "scene", "h": 190, "art": [["@egg", 120, 78, 92], ["@chocolate", 360, 78, 92]], "text": [["a hard-boiled egg", 120, 154, 17], ["melted chocolate setting", 360, 154, 17]]}
FIGS["u9s1p05"] = {"kind": "scene", "h": 190, "art": [["@bread", 60, 78, 92], ["@fire", 180, 78, 92], ["@glacier", 300, 78, 92], ["@rustynail", 420, 78, 92]], "text": [["toast browning", 60, 154, 15], ["wood burning", 180, 154, 15], ["iceberg melting", 300, 154, 15], ["iron rusting", 420, 154, 15]]}
FIGS["u9s1p06"] = CARDS(("carrot", "chopping carrots"), ("pan", "boiling water"), ("ice", "freezing juice"), ("cake", "baking a cake"))
FIGS["u9s1p07"] = CARD("wheat", "Fertiliser feeds crops")
FIGS["u9s1p12"] = {"kind": "scene", "h": 230, "art": [["@bread", 240, 98, 160]], "text": [["Toast with a brown crust", 240, 206, 18]]}
FIGS["u9s1p14"] = CARD("beaker", "Salt dissolving in water")
FIGS["u9s3r5"] = {"kind": "scene", "h": 230, "boxes": [[104, 28, 104, 128, "#EFEDE7", "#222222"], [272, 28, 104, 128, "#8D939E", "#222222"], [60, 152, 360, 10, "#7DB36A"]], "lines": [[128, 62, 150, 62, "#D5D2C9", 4], [160, 62, 182, 62, "#D9D6CE", 4], [126, 84, 166, 84, "#D9D6CE", 4], [134, 106, 178, 106, "#D5D2C9", 4], [296, 92, 352, 92, "#222222", 4], [296, 112, 352, 112, "#222222", 4]], "text": [["1850", 324, 66, 22], ["marble", 156, 182, 16], ["letters worn away", 156, 200, 14], ["granite", 324, 182, 16], ["letters still sharp", 324, 200, 14]]}
FIGS["u9s3r8"] = {"kind": "scene", "h": 230, "boxes": [[50, 164, 380, 12, "#A58B6A"]], "lines": [[110, 166, 110, 52, "#7A5A40", 8], [110, 120, 80, 92, "#7A5A40", 5], [110, 104, 138, 78, "#7A5A40", 5], [110, 84, 90, 58, "#7A5A40", 4], [110, 72, 128, 46, "#7A5A40", 4], [200, 166, 200, 52, "#7A5A40", 8], [200, 120, 170, 92, "#7A5A40", 5], [200, 104, 228, 78, "#7A5A40", 5], [200, 84, 180, 58, "#7A5A40", 4], [200, 72, 218, 46, "#7A5A40", 4], [290, 166, 290, 52, "#7A5A40", 8], [290, 120, 260, 92, "#7A5A40", 5], [290, 104, 318, 78, "#7A5A40", 5], [290, 84, 270, 58, "#7A5A40", 4], [290, 72, 308, 46, "#7A5A40", 4], [380, 166, 380, 52, "#7A5A40", 8], [380, 120, 350, 92, "#7A5A40", 5], [380, 104, 408, 78, "#7A5A40", 5], [380, 84, 360, 58, "#7A5A40", 4], [380, 72, 398, 46, "#7A5A40", 4]], "text": [["An acid-damaged forest", 240, 206, 18]]}
FIGS["v2_s7u09_9_3_03"] = CARDS(("flame", "burning fuel to cook"), ("bridge", "iron rusting on a bridge"), ("cake", "baking a cake"))
FIGS["u9s4r7"] = {"kind": "tubes", "items": [{"label": "magnesium", "colour": "#F4F8FC", "solution": "in dilute acid", "gas": True}, {"label": "vinegar", "colour": "#F4F8FC", "solution": "on baking soda", "gas": True}, {"label": "hydrogen peroxide", "colour": "#F4F8FC", "solution": "breaking down", "gas": True}]}
FIGS["s7u09s4h01"] = {"kind": "tubes", "items": [{"label": "A", "colour": "#F4F8FC"}, {"label": "B", "colour": "#F4F8FC"}, {"label": "C", "colour": "#F4F8FC"}, {"label": "D", "colour": "#F4F8FC"}]}
FIGS["u9s4a1"] = {"kind": "tubes", "items": [{"label": "gas 1", "colour": "#F4F8FC"}, {"label": "gas 2", "colour": "#F4F8FC"}, {"label": "gas 3", "colour": "#F4F8FC"}]}
FIGS["u9s4p23"] = {"kind": "scene", "h": 200, "boxes": [[58, 28, 44, 112, "#FFFFFF", "#222222"], [61, 74, 38, 63, "#E6F2FA"]], "lines": [[240, 140, 240, 72, "#B98B4E", 9], [400, 140, 400, 72, "#B98B4E", 9], [400, 74, 400, 70, "#E5484D", 13], [400, 72, 400, 71, "#FFB74D", 6]], "ovals": [[240, 50, 14, 24, "#F08A4B"], [240, 56, 7, 13, "#F7D35A"]], "text": [["limewater", 80, 170, 17], ["lighted splint", 240, 170, 17], ["glowing splint", 400, 170, 17]]}
FIGS["s7u09v3Aq01"] = {"kind": "scene", "h": 190, "art": [["@bread", 60, 78, 92], ["@butter", 180, 78, 92], ["@sugar", 300, 78, 92], ["@paper", 420, 78, 92]], "text": [["toasting bread", 60, 154, 15], ["melting butter", 180, 154, 15], ["sugar in tea", 300, 154, 15], ["cutting paper", 420, 154, 15]]}
FIGS["s7u09v3Bq01"] = {"kind": "scene", "h": 190, "art": [["@fire", 60, 78, 92], ["@cooking", 180, 78, 92], ["@rustynail", 300, 78, 92], ["@pot", 420, 78, 92]], "text": [["wood burning", 60, 154, 15], ["egg frying", 180, 154, 15], ["iron rusting", 300, 154, 15], ["water boiling", 420, 154, 15]]}
FIGS["s7u09v3Bq17"] = CARDS(("nail", "iron"), ("nail", "steel"), ("nail", "stainless steel"))
FIGS["s7u09v3Bq18"] = CARDS(("nail", "iron"), ("nail", "steel"), ("nail", "stainless steel"))
FIGS["s7u09v3Bq19"] = CARDS(("nail", "iron"), ("nail", "steel"), ("nail", "stainless steel"))
FIGS["u9s3p17"] = CARD("wheat", "A farmer's field")
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s7u09v3Aq17", {"kind": "scene", "h": 226, "boxes": [[209, 84, 62, 86, "#DCEBFA"], [218, 166, 44, 12, "#DCEBFA"]], "ovals": [[228, 168, 8, 6, "#7D8797"], [242, 170, 8, 6, "#7D8797"], [254, 166, 7, 6, "#7D8797"], [226, 146, 5, 5, "#5B86D6"], [226, 146, 3.6, 3.6, "#FFFFFF"], [240, 132, 5, 5, "#5B86D6"], [240, 132, 3.6, 3.6, "#FFFFFF"], [254, 148, 5, 5, "#5B86D6"], [254, 148, 3.6, 3.6, "#FFFFFF"], [232, 112, 5, 5, "#5B86D6"], [232, 112, 3.6, 3.6, "#FFFFFF"], [248, 104, 5, 5, "#5B86D6"], [248, 104, 3.6, 3.6, "#FFFFFF"], [238, 152, 5, 5, "#5B86D6"], [238, 152, 3.6, 3.6, "#FFFFFF"]], "lines": [[207, 24, 207, 164, "#0B2545", 3], [273, 24, 273, 164, "#0B2545", 3], [207, 164, 218, 179, "#0B2545", 3], [218, 179, 262, 179, "#0B2545", 3], [262, 179, 273, 164, "#0B2545", 3]], "text": [["zinc in an acid", 240, 208, 18]]}),
    ("s7u09v3Bq20", {"kind": "sciCards", "cards": [{"icon": "nail", "t": "at the start"}, {"icon": "rustynail", "t": "after a month outside"}]}),
]:
    for i in ids.split(): FIGS[i] = f
