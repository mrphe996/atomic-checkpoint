# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 7 Salts – question pictures (Dec 2026): acids and reactants in tubes before the reaction (no
fizzing drawn where the gas or the result is asked), the gas tests without their result, filtration and evaporation with
letters only, and salts named without their uses. No step-by-step method is drawn for ordering questions."""
from science_figs.s7_u01 import CARD, CARDS

ACID = lambda m, a: {"label": m, "colour": "#EEF4F8", "metal": a, "metalColour": {"copper": "#C46A3A", "iron": "#7D8590", "silver": "#C9CED6"}.get(m, "#A9B3BE")}
SOLID = lambda m, a, gas=False: dict({"label": m, "colour": "#EEF4F8", "solution": a, "solid": True}, **({"gas": True} if gas else {}))
TUBES = lambda *items: {"kind": "tubes", "items": list(items)}
ACIDS = CARDS(("bottle", "hydrochloric acid"), ("bottle", "sulfuric acid"), ("bottle", "nitric acid"))
NEUTRAL = CARDS(("bottle", "acid"), ("beaker", "alkali"))
SALTS = CARDS(("wheat", "ammonium nitrate"), ("pill", "calcium sulfate"), ("cup", "sodium chloride"))
METALS = TUBES(*[ACID(m, "hydrochloric acid") for m in ("magnesium", "zinc", "iron", "copper")])
CUSO4 = CARD("beaker", "Making copper sulfate crystals")
EXCESS = CARD("beaker", "Copper carbonate added to warm sulfuric acid")
LIME, SPLINT = {"kind": "sciGasTest", "test": "limewater"}, {"kind": "sciGasTest", "test": "splint"}
FILT, EVAP = {"kind": "filtration", "letters": True}, {"kind": "evaporation", "letters": True}
FIGS = {}
for ids, f in [
    # 7.1 What are salts?
    ("v1k1q s1r03", SALTS), ("s1r01 v1k6q s1p11 s1p12 s1p13 v3Aq04 v3Bq01", ACIDS),
    ("v1k3q s1r05 s1p14 v1k5q v2__7_1_01 s1p10 s1p09 s1r06 s1r04 s1p22 v1k2q s1a03 v3Aq21 s1r07 s1p08 s1p16 s1r02 s1p21 r11 v3Aq01 v3Bq02 v3Bq04 v3Bq05", NEUTRAL),
    ("v3Aq19 v3Aq20", CARDS(("beaker", "sodium hydroxide"), ("bottle", "hydrochloric acid"))),
    ("v1k7q s1p02", EVAP), ("s1p03", CARD("car", "A road in winter")), ("s1p04", CARD("fish", "Salted fish")), ("s1p05 v3Aq23", CARD("cake", "A cake rising in the oven")),
    ("s1p06 v3Aq02", CARD("", "A plaster cast on a broken arm")), ("s1p07 v3Aq03 v3Bq22", CARD("wheat", "Fertiliser on a field")), ("v3Bq03", CARD("fish", "Seasoning food")),
    ("v3Bq25", CARD("", "Fireworks")), ("v3Aq05", CARD("pill", "Indigestion tablets")),
    ("s1r08 v3Aq08", CARD("beaker", "Copper oxide: a black powder that does not dissolve in water")),
    ("s1h01", CARD("beaker", "A green powder fizzes in sulfuric acid")), ("s1a01 s1a02 s1a04 v3Bq24", NEUTRAL),
    ("v2__7_1_02", TUBES(SOLID("a metal carbonate", "acid"))),
    # 7.2 How are salts prepared?
    ("v2k1q", TUBES(ACID("magnesium", "acid"), SOLID("marble chips", "acid"))),
    ("s2p06 s2r06 xq02b v3Bq19 v3Bq20", TUBES(ACID("magnesium", "hydrochloric acid"))),
    ("s2p07 s2p08 v2k4q v3Bq07 v3Bq21 s2h02 xq02c", METALS), ("s2r07", CARD("bottle", "Sodium and dilute acid")),
    ("s2p01", CARD("", "A seashell")), ("s2p02 v3Bq06", CARD("bottle", "Vinegar dripped onto limestone")),
    ("s2p14", LIME), ("s2p15", SPLINT),
    ("r21 s2p16 s2r05 v2k6q s2p03 v3Aq06", TUBES(SOLID("marble chips", "nitric acid"), SOLID("marble chips", "hydrochloric acid"))),
    ("v2k2q s2r01 s2p18 s2p04", TUBES(ACID("zinc", "hydrochloric acid"), SOLID("calcium carbonate", "hydrochloric acid"))),
    ("s2p05 v2k3q v3Aq22 v2k7q", CARD("beaker", "A carbonate added to sulfuric acid")),
    ("s2p09 v3Bq08", FILT), ("s2r08 s2a03 v2__7_2_04 v3Aq17 s2p11", EVAP), ("s2p12 v3Bq23", CARD("", "Crystals left on filter paper")),
    ("s2r02 s2p23 s2h01 v3Aq15 v2k5q s2p17", CUSO4), ("s2r04 r22 s2p13 v2__7_2_03 v3Aq16 v3Aq24", EXCESS),
    ("v3Aq07", CARD("bottle", "A galvanised bucket with spilt acid")), ("v3Aq25", CARD("beaker", "Making zinc sulfate")),
    ("s2a01 s2a04 s2a05", CARD("beaker", "Making a pure, dry salt")), ("s2a02", CARD("beaker", "Copper carbonate added to 50 cm³ of acid")),
    ("v3Bq15 v3Bq16 v3Bq17 v3Bq18", CARD("goggles", "Zinc carbonate added to sulfuric acid")),
]:
    for i in ids.split(): FIGS["s9u07" + i if not i.startswith("v2__") else "v2_s9u07_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u07v3Bq04", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "A base dissolving in water"}]}),
    ("s9u07s2p02", {"kind": "sciCards", "cards": [{"icon": "bottle", "t": "A seashell in vinegar"}]}),
    ("s9u07v3Aq05", {"kind": "sciCards", "cards": [{"icon": "tablet", "t": "Indigestion tablets"}]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u07s1p02 v2_s9u07_7_2_04 s9u07s2p11 s9u07s2a03 s9u07v3Aq17", {"kind": "evaporation"}),
    ("s9u07s2r08", {"kind": "filtration", "residue": "excess solid", "filtrate": "blue filtrate"}),
    ("s9u07v3Bq08", {"kind": "filtration", "residue": "solid", "filtrate": "liquid"}),
]:
    for i in ids.split(): FIGS[i] = f
