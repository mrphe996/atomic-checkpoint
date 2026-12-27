# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 7 Energy changes – question pictures (Dec 2026): the everyday object or set-up the question names
(hand warmers, ice, ovens, cups and thermometers). Nothing shows hot or cold where 'exothermic or endothermic' is the answer."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import ART, SCENE

ICE = CARD("ice", "Water and ice")
WARMER = SCENE([], [["a hand warmer with a metal disc", 240, 196, 18]], 220, boxes=[[156, 44, 168, 106, "#F28B82", "#222"]], ovals=[[290, 72, 14, 14, "#222"], [290, 72, 12, 12, "#D9DEE4"]])
CUP = SCENE([["@thermometer", 360, 92, 130]], [["a polystyrene cup", 150, 206, 18], ["a thermometer", 360, 206, 18]],
            lines=[[104, 40, 120, 160, "#222", 4], [120, 160, 180, 160, "#222", 4], [180, 160, 196, 40, "#222", 4], [98, 40, 202, 40, "#222", 6], [113, 92, 187, 92, "#4F8FD8", 3]])
SALTS = CARDS(("beaker", "50 cm³ of water"), ("thermo", "a thermometer"))
LIGHT = CARDS(("sun", "sunlight"), ("plant", "a green plant"))
OVEN = SCENE([], [["a cake baking in an oven", 240, 206, 18]], boxes=[[140, 14, 200, 160, "#D9DEE4", "#222"], [162, 52, 156, 106, "#FFE3A6", "#222"], [204, 104, 72, 34, "#C98A4B", "#222"]],
             lines=[[162, 140, 318, 140, "#222", 3], [204, 104, 276, 104, "#8B5A2B", 6]], ovals=[[172, 33, 7, 7, "#222"], [196, 33, 7, 7, "#222"]])
FUEL = CARDS(("can", "a can of water"), ("flame", "1 g of fuel burning"))
FIGS = {}
for ids, f in [
    # 7.1 Exothermic changes
    ("s8u07s1r04", CARD("hands", "A setting plaster cast")), ("s8u07s1r05 s8u07s1a01", ICE), ("s8u07s1r06", CARD("hands", "An instant heat pack")),
    ("s8u07s1r08", CARD("house", "A family using a biogas digester")), ("s8u07s1p03", CARD("flame", "Wood burning")), ("s8u07s1p04", CARD("fireworks", "A sparkler")),
    ("v2_s8u07_7_1_01 s8u07s1a03", CARD("thermo", "A thermometer in a reaction mixture")), ("s8u07s1p09", CARD("rustynail", "Iron rusting")),
    ("s8u07s1p13", CARD("beaker", "Calcium chloride dissolving in water")), ("s8u07s1p14 s8u07s1p15 s8u07s1h02", WARMER), ("s8u07s1p23", CUP),
    ("s8u07s1a02", CARD("thermo", "From 18.5 °C to 31.0 °C")), ("s8u07s1a04", CARD("flame", "A fuel burning in oxygen")),
    # 7.2 Endothermic changes
    ("s8u07s2r04", CARD("soap", "Hand sanitiser")), ("s8u07s2r05", CARD("flame", "Heating green copper carbonate")), ("s8u07s2r06 s8u07s2p05", LIGHT),
    ("s8u07s2r08", CARD("bread", "Bread baking in an oven")), ("v2_s8u07_7_2_03", CARD("hands", "A cold pack")), ("v2_s8u07_7_2_04 s8u07s2p06", ICE),
    ("s8u07s2a01 s8u07s2a05", SALTS), ("s8u07s2a02", CARD("thermo", "A cold pack starting at 22 °C")), ("s8u07s2h02", CARDS(("thermo", "a dry thermometer"), ("thermo", "a thermometer in a wet cloth"))),
    # Unit Tests
    ("s8u07v3Aq04", ICE), ("s8u07v3Aq05", CARDS(("bulb", "a lamp"), ("seaweed", "a water plant"))), ("s8u07v3Aq07", CARD("track", "Sweating while running")), ("s8u07v3Aq13 s8u07v3Aq14", SALTS),
    ("s8u07v3Aq15 s8u07v3Aq16 s8u07v3Aq17", CUP), ("s8u07v3Aq18 s8u07v3Aq19 s8u07v3Aq20", FUEL), ("s8u07v3Aq22", CARD("hands", "Perfume on the wrist")),
    ("s8u07v3Aq24", CARD("tent", "A camping cool box")), ("s8u07v3Aq25", CARD("pan", "A pan of water on a gas hob")), ("s8u07v3Bq04", CARD("ice", "Salt spread on an icy path")),
    ("s8u07v3Bq05 s8u07v3Bq25", OVEN), ("s8u07v3Bq08", CARD("rustynail", "Iron rusting")), ("s8u07v3Bq12 s8u07v3Bq13 s8u07v3Bq14", CARD("thermo", "Stearic acid cooling")),
    ("s8u07v3Bq15 s8u07v3Bq16 s8u07v3Bq17 s8u07v3Bq18", SALTS), ("s8u07v3Bq19 s8u07v3Bq20", CARD("seeds", "Germinating peas in a flask")),
    ("s8u07v3Bq21p", WARMER), ("s8u07v3Bq22", SCENE([["@blossom", 160, 98, 140], ["@icecrystals", 330, 98, 130]], [["fruit buds", 160, 206, 18], ["a frosty night", 330, 206, 18]])), ("s8u07v3Bq24", ART("cement", "a concrete mix", 150)),
    ("s8u07s1p06", CARD("beaker", "An acid and an alkali mixed")), ("s8u07s1p10", CARD("track", "Running")), ("s8u07s1p12 s8u07s2a03", ICE), ("s8u07s1r03 s8u07s2r03", SALTS), ("s8u07s2p14", CARD("beaker", "Water evaporating")),
]:
    for i in ids.split(): FIGS[i] = f
