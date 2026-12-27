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
