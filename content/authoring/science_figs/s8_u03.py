# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 3 Ecosystems – question pictures (Dec 2026): the organisms and places a question names, food chains
without values, pollution scenes. Skipped where the picture would give the answer (which ecosystem, which factor, orders)."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import LIFE, ONE
from science_figs.s7_u05 import CHAIN
from science_figs.s8_u01 import ART, SCENE

POND = LIFE(("frog", "frogs"), ("fish", "fish"), ("insect", "insects"), ("seaweed", "water plants"))
FROGS = LIFE(("frog", ""), ("frog", ""), ("frog", ""))
DOLPHIN = {"kind": "vfig", "f": "sc8/a50418ccc4d4"}   # the dolphin of the film (the icon "whale" is a whale)
HORNETS = CARD("map", "Tracking Asian hornets")
LAWN = SCENE([["@grass", 120, 140, 110], ["@flower", 290, 96, 96], ["@flower", 360, 90, 108], ["@flower", 425, 98, 92], ["@grass", 330, 140, 110], ["@grass", 400, 140, 110]], [["mown lawn", 120, 212, 18], ["unmown meadow", 360, 212, 18]])
SEEDS = CARD("seeds", "Seeds stored in a seed bank")
FOREST_CUT = ART("deforestation", "a forest being cut down")
FERT = CARD("wheat", "Fertiliser washing from fields into a lake")
PERCH = ONE("fish", "Nile perch")
OILBIRD = CARDS(("ship", "an oil spill at sea"), ("bird", "a seabird"))
CHAIN4 = CHAIN(("phyto", "plankton"), ("fish", "small fish"), ("fish", "large fish"), ("bird", "fish-eating bird"))
IMPACTS = CARDS(("tree", "forest cleared for farms"), ("ship", "fishing boats"), ("fish", "Nile perch"), ("", "oil spill"))
FIGS = {}
for ids, f in [
    # 3.1 Ecosystems and habitats
    ("s8u03s1r02 s8u03s1p07", ONE("beetle", "a beetle")), ("s8u03s1r04 s8u03s1p10 s8u03s1p11", DOLPHIN),
    ("s8u03s1r06 s8u03s1p15 s8u03s1a01 s8u03s1a05", SEEDS), ("s8u03s1r08", LIFE(("tree", "a plant"), ("butterfly", "an insect"), ("bird", "a bird"))),
    ("s8u03s1p03", LIFE(("tree", ""), ("conifer", "a forest"), ("tree", ""))), ("s8u03s1p04", ONE("grass", "a grassland")), ("s8u03s1p06", CARD("globe", "The Earth from space")),
    ("v2_s8u03_3_1_01", CHAIN(("insect", "insects"), ("frog", "frogs"))), ("s8u03s1p12", ONE("fern", "a resurrection plant")),
    ("s8u03s1p13", ONE("flower", "flowering plants")),
    # 3.2 Human impact on ecosystems
    ("s8u03s2r01 s8u03s2p23", IMPACTS), ("s8u03s2r02 s8u03s2p05", PERCH), ("s8u03s2r04", FERT), ("s8u03s2r05 v2_s8u03_3_2_03", FOREST_CUT),
    ("s8u03s2r06 s8u03s2a03", CHAIN4), ("s8u03s2r08", CHAIN(("phyto", "plankton"), ("fish", "small fish"), ("bird", "fish-eating bird"))), ("s8u03s2a02", CHAIN(("phyto", "plankton"), ("fish", "small fish"))),
    ("s8u03s2h02", CHAIN(("phyto", "plankton"), ("fish", "small fish"), ("fish", "tuna"))),
    ("s8u03s2p02", LIFE(("bat", "bats"), ("tree", "banyan tree"))), ("s8u03s2p03", LIFE(("bat", "fruit bats"), ("tree", "banyan tree"))), ("s8u03s2a01", LIFE(("tree", "banyan tree"), ("bat", "fruit bats"), ("bird", "hawks"))),
    ("s8u03s2p06", HORNETS), ("s8u03s2p07", CARDS(("ship", "a ship"), ("mouse", "a rat"))), ("s8u03s2p08", ART("wolf", "a grey wolf", 150)),
    ("s8u03s2p09", CARD("bin", "Rubbish in a landfill")), ("s8u03s2p10", CARD("factory", "Smoke from a factory")), ("s8u03s2p11", OILBIRD),
    ("s8u03s2p12", ONE("turtle", "a sea turtle")), ("s8u03s2p16", CARDS(("bin", "litter"), ("car", "car exhaust"), ("wheat", "fertiliser runoff"))),
    ("s8u03s2h01", LIFE(("snail", "golden apple snail"), ("bird", "duck"), ("grass", "young rice"))),
    # Unit Tests
    ("s8u03v3Aq01", FROGS), ("s8u03v3Aq02", POND), ("s8u03v3Aq04", ONE("camel", "a camel")), ("s8u03v3Aq06", CARD("ship", "Fishing boats")),
    ("s8u03v3Aq07 s8u03v3Bq21", FERT), ("s8u03v3Aq08", PERCH), ("s8u03v3Aq09 s8u03v3Aq10 s8u03v3Aq11 s8u03v3Bq23", CHAIN4),
    ("s8u03v3Aq15 s8u03v3Aq16 s8u03v3Aq17 s8u03v3Aq18", ONE("flower", "a daisy")), ("s8u03v3Aq19 s8u03v3Aq20 s8u03v3Bq04", SEEDS),
    ("s8u03v3Aq21", FOREST_CUT), ("s8u03v3Aq23", SCENE([["@wolf", 130, 98, 140], ["@tree", 300, 120, 90], ["@tree", 380, 120, 90]], [["wolves", 130, 206, 18], ["young trees", 340, 206, 18]])), ("s8u03v3Aq24", ONE("bird", "a seabird")),
    ("s8u03v3Bq01", LIFE(("fish", "reef fish"), ("crab", "crab"), ("seaweed", "seaweed"))), ("s8u03v3Bq03", ONE("whale", "a whale")),
    ("s8u03v3Bq05", CARD("mountain", "A seed vault inside an Arctic mountain")), ("s8u03v3Bq06", CARD("car", "Roads through a forest")),
    ("s8u03v3Bq07", CARD("factory", "Burning fossil fuels")), ("s8u03v3Bq08", OILBIRD),
    ("s8u03v3Bq12 s8u03v3Bq13 s8u03v3Bq14", CARDS(("factory", "a factory"), ("river", "the stream below it"))),
    ("s8u03v3Bq15 s8u03v3Bq16 s8u03v3Bq17 s8u03v3Bq18", LAWN),
    ("s8u03v3Bq19 s8u03v3Bq20", HORNETS), ("s8u03v3Bq22", SCENE([["@dolphin", 90, 90, 130], ["@dolphin", 240, 90, 130], ["@dolphin", 390, 90, 130]], [["a pod of dolphins", 240, 186, 18]], 220)),
]:
    for i in ids.split(): FIGS[i] = f
