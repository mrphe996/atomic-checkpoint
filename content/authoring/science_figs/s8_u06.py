# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 6 Reactions of metals – question pictures (Dec 2026): test tubes of metals in water, acid or salt
solution drawn before anything happens (no bubbles, no coating, so no result is given away), the reactivity series as a plain
ladder only where the question says to use it, and everyday objects (coins, rings, cans, cars, blast furnace)."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import SCENE

def TUBES(liquid, *metals):
    return {"kind": "tubes", "items": [{"label": m, "metal": "metal " + m, "solution": liquid} if len(m) == 1 else dict({"label": "", "metal": m, "solution": liquid}, **({"metalColour": "#C46A3A"} if m == "copper" else {})) for m in metals]}   # copper is not grey
ACID4 = TUBES("dilute acid", "magnesium", "zinc", "iron", "copper")
WATER3 = TUBES("water", "calcium", "magnesium", "copper")
SERIES = {"kind": "sciSeries", "metals": ["potassium", "sodium", "calcium", "magnesium", "aluminium", "zinc", "iron", "lead", "copper", "silver", "gold"]}
OIL = CARD("oil", "Sodium kept in a jar of oil")
MGHEAT = CARD("flame", "Magnesium ribbon heated in air")
FURNACE = CARD("factory", "A blast furnace")
TWO_WAYS = CARDS(("factory", "blast furnace"), ("bolt", "electrolysis"))
CAR = CARD("car", "A car with a catalytic converter")
PIPES = CARD("house", "Water pipes in a house")
ZINC_COAT = CARD("nail", "Steel coated with zinc")
UI = {"kind": "phchart", "plain": True}
FIGS = {}
for ids, f in [
    # 6.1 Metals and oxygen
    ("s8u06s1r02 v2_s8u06_6_1_01", MGHEAT), ("s8u06s1r03 s8u06s1p22", OIL), ("s8u06s1r05 s8u06s1r08 s8u06s1p23 s8u06s1a04", TWO_WAYS),
    ("s8u06s1r06", CARDS(("ring", "a gold ring"), ("coin", "silver coins"))), ("s8u06s1r07", CARD("mountain", "Iron ore (haematite)")),
    ("s8u06s1p08 s8u06s1p09", FURNACE), ("s8u06s1p11", CARD("bolt", "Electrolysis of molten iron oxide")), ("s8u06s1p12 s8u06s1p13", CAR),
    ("s8u06s1a01", CARDS(("solar", "solar power"), ("factory", "a steelworks"))), ("s8u06s1a02", CARDS(("rustynail", "rusty iron"), ("ring", "a gold ring"))),
    ("s8u06s1h01", CARDS(("nail", "iron nails"), ("thermo", "warm or cold"))),
    # 6.2 Metals and water
    ("s8u06s2r02 s8u06s2p03 s8u06s2p06 s8u06s2p12 s8u06s2p13", WATER3), ("s8u06s2r05 s8u06s2p15", TUBES("water", "calcium")),
    ("s8u06s2r06 s8u06s2p22", UI), ("s8u06s2r04 s8u06s2p04", CARD("flame", "Magnesium heated in steam")), ("s8u06s2a04", TUBES("water", "copper")),
    ("s8u06s2h01", PIPES),
    # 6.3 Metals and dilute acids
    ("s8u06s3r02 s8u06s3p01 s8u06s3p14 v2_s8u06_6_3_03 s8u06s3p17 s8u06s3p18 s8u06s3a01 s8u06s3h02", ACID4),
    ("s8u06s3r05", TUBES("hydrochloric acid", "zinc")), ("s8u06s3p02", TUBES("hydrochloric acid", "magnesium")), ("s8u06s3p03", TUBES("dilute acid", "copper")),
    ("s8u06s3p11", TUBES("sulfuric acid", "iron")), ("s8u06s3a03", TUBES("dilute acid", "magnesium")), ("s8u06s3r04 s8u06s3p12", CARD("can", "A fizzy drink in an aluminium can")),
    ("s8u06s3r07", CARD("tablet", "Medicines")),
    # 6.4 The reactivity series
    ("s8u06s4r02 s8u06s4p02 s8u06s4p03 s8u06s4p17 s8u06s4p23 s8u06s4a01 s8u06s4a05", SERIES), ("s8u06s4r04 s8u06s4a02", ZINC_COAT),
    ("s8u06s4r05 s8u06s4r06 s8u06s4r08 s8u06s4p08 s8u06s4p14", CAR),
    ("s8u06s4p09", SCENE([], [["a piece of platinum", 240, 122, 18]], 150, boxes=[[170, 34, 140, 60, "#C9D1DA", "#222"]])), ("v2_s8u06_6_4_04", PIPES), ("s8u06s4a04", CARD("coin", "Coins")),
    ("s8u06s4h01", ACID4),
    # Unit Tests
    ("s8u06v3Aq01", MGHEAT), ("s8u06v3Aq02", OIL), ("s8u06v3Aq04", TUBES("water", "calcium")), ("s8u06v3Aq05", TUBES("hydrochloric acid", "magnesium")),
    ("s8u06v3Aq06", CARD("ring", "Gold jewellery")), ("s8u06v3Aq08 s8u06v3Bq22", TWO_WAYS), ("s8u06v3Aq12 s8u06v3Aq14", SERIES),
    ("s8u06v3Aq13", TUBES("copper sulfate", "iron")), ("s8u06v3Aq15 s8u06v3Aq16 s8u06v3Aq17", CARD("flame", "Magnesium ribbon heated in steam")),
    ("s8u06v3Aq18 s8u06v3Aq19 s8u06v3Aq20", TUBES("sulfuric acid", "magnesium", "zinc", "iron", "copper")), ("s8u06v3Aq21", FURNACE),
    ("s8u06v3Aq22", CARD("ship", "Magnesium blocks on a steel hull")), ("s8u06v3Aq23", CAR), ("s8u06v3Bq02", CARD("coin", "Ancient coins")),
    ("s8u06v3Bq09 s8u06v3Bq10 s8u06v3Bq11 s8u06v3Bq12", TUBES("copper sulfate", "magnesium", "zinc", "iron", "silver")),
    ("s8u06v3Bq15 s8u06v3Bq17 s8u06v3Bq18", TUBES("acid", "zinc", "zinc", "zinc")), ("s8u06v3Bq19 s8u06v3Bq20", TUBES("water", "X", "Y", "Z")),
    ("s8u06v3Bq21", TUBES("hydrochloric acid", "magnesium", "silver")), ("s8u06v3Bq23", PIPES), ("s8u06v3Bq24", TUBES("iron chloride", "zinc")),
    ("s8u06s1a03 s8u06s2a02 s8u06s4p06 s8u06s4p13", SERIES), ("s8u06s2r01 s8u06s2p18 s8u06s2p21", WATER3), ("s8u06s2a03", CARD("goggles", "Safety goggles")),
    ("s8u06s3p10 s8u06s3a02", CARD("tablet", "A medicine")),
]:
    for i in ids.split(): FIGS[i] = f
