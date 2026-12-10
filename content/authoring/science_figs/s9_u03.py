# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 3 Genes, inheritance and populations – question pictures (Dec 2026): an empty sex-chromosome grid,
the heights chart and rabbit graph the r-questions use (from the Read page), organisms and context cards for variation,
natural selection and populations. The sperm's X/Y header is not shown where the question asks what a sperm carries."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import LIFE, ONE

GRID = {"kind": "punnett", "cells": [["", ""], ["", ""]]}
HEIGHTS = {"kind": "barchart", "labels": ["140–144", "145–149", "150–154", "155–159", "160–164", "165–169"], "values": [2, 5, 9, 8, 4, 2], "ymax": 10, "step": 2, "ylabel": "number of students", "xlabel": "height (cm)"}
RABBITS = {"kind": "linegraph", "x": {"min": 0, "max": 8, "step": 1, "label": "time (years)"}, "y": {"min": 0, "max": 500, "step": 100, "label": "number of rabbits"},
           "series": [{"pts": [[0, 20], [1, 45], [2, 110], [3, 240], [4, 380], [5, 450], [6, 465], [7, 470], [8, 468]]}]}
CELL = CARD("person", "A human body cell")
DNA = CARD("magnifier", "Scientists studying DNA")
MUM, TWINS, FAMILY = CARD("family", "A pregnant mother"), CARD("family", "Twins"), CARD("family", "Brothers and sisters")
HYD = CARD("flower", "Hydrangea flowers in different soils")
MICE = LIFE(("mouse", "mice"), ("owl", "owl"))
BACT = ONE("bacterium", "bacteria")
NETS = CARD("insect", "Mosquitoes and bed nets")
MOTH = ONE("butterfly", "peppered moths")
ENDANGERED = ONE("panda", "an endangered species")
FIGS = {}
for ids, f in [
    # 3.1 Chromosomes, genes and DNA
    ("s9u03v1k1q s9u03s1r02 s9u03s1p22 s9u03s1a01 s9u03s1h01 s9u03v1k4q", CELL), ("s9u03s1p02", ONE("camel", "a camel")), ("s9u03s1a04", CARD("", "39 pairs of chromosomes")),
    ("s9u03s1r03 s9u03s1r04 s9u03s1r08 s9u03s1p09 s9u03s1p10 s9u03s1p11 s9u03s1p12 s9u03s1a02 s9u03v1k5q s9u03v1k7q s9u03s1p17", DNA), ("s9u03s1a03 s9u03s1p13", CARD("heart", "A genetic disorder")),
    # 3.2 Inheritance and fetal development
    ("s9u03s2r04 s9u03r21 s9u03v2k1q s9u03v2k2q s9u03s2p21 s9u03s2a03 s9u03s2p05", GRID), ("s9u03v2k3q s9u03s2a01 s9u03s2r02", CELL),
    ("s9u03s2r06 s9u03s2r08 v2_s9u03_3_2_03 s9u03s2p10 s9u03s2p11 s9u03s2p12 s9u03s2p08 s9u03s2p09 s9u03v2k6q", MUM), ("s9u03s2p13 s9u03v2k7q", CARD("apple", "A healthy diet in pregnancy")),
    ("s9u03s2p15", CARD("cigarette", "Smoking in pregnancy")), ("s9u03s2a02", CARD("bottle", "Alcohol in pregnancy")), ("s9u03s2r07 s9u03s2p14 s9u03s2p18 s9u03s2a04", TWINS),
    # 3.3 Variation
    ("s9u03r32 s9u03v3k5q s9u03v3k7q", HEIGHTS), ("s9u03s3r02 s9u03v3k4q s9u03s3p06 s9u03s3a01", HYD), ("s9u03s3r04 s9u03v3k2q", FAMILY), ("s9u03s3r08 s9u03s3p22 s9u03s3a02", TWINS),
    ("s9u03s3p07", CARD("wheat", "Crops given more fertiliser")), ("s9u03s3p10", CARD("sun", "A suntan")), ("s9u03s3p08", CARD("hands", "A scar")), ("s9u03s3p04", CARD("track", "Exercise")),
    ("s9u03s3a03", CARD("leaf", "Leaves in one field")), ("s9u03s3h01 s9u03s3h01f", CARD("beans", "Peas in 20 pods")), ("s9u03s3a04", FAMILY),
    # 3.4 Natural selection
    ("s9u03v4k1q s9u03v4k2q s9u03v4k3q", CARD("grass", "Red and green paper worms on grass")), ("s9u03s4r02 s9u03v4k4q s9u03s4p05 s9u03s4a04", MICE),
    ("s9u03s4r04 s9u03s4r07 s9u03v4k6q s9u03s4p07 s9u03s4p14 s9u03s4a05 s9u03s4a02 s9u03s4a03", BACT), ("s9u03s4r08 s9u03r41 s9u03v5k7q s9u03s4p08 s9u03s4p10", NETS),
    ("s9u03s4a01", MOTH), ("s9u03s4p04", ONE("bird", "finches")), ("s9u03s4h01", ONE("rabbit", "an Arctic hare")), ("v2_s9u03_3_4_05", ONE("rabbit", "rabbits in a cold winter")),
    # 3.5 Populations and environment
    ("s9u03r51 s9u03r52 s9u03v5k4q s9u03v5k5q s9u03s5p22 s9u03s5a04", RABBITS), ("s9u03s5r08 s9u03s5p15", CARD("fish", "A coral reef")),
    ("s9u03s5p12 s9u03s5a02", CARD("ship", "Fishing boats")), ("s9u03s5p05 s9u03s5p18", CARD("tree", "Forests cut down")), ("s9u03s5p11", CARD("flame", "A forest fire")),
    ("s9u03s5a01 s9u03s5a03", ENDANGERED), ("s9u03s5r04", ONE("rabbit", "a population in a habitat")), ("v2_s9u03_3_5_06", CARD("flower", "Plants and their pollinating insects")),
    # Unit Tests
    ("s9u03v3Aq02", CELL), ("s9u03v3Aq06 s9u03v3Bq05 s9u03v3Bq06", MUM), ("s9u03v3Aq12 s9u03v3Aq13 s9u03v3Aq14", NETS), ("s9u03v3Aq15 s9u03v3Aq16 s9u03v3Aq17 s9u03v3Aq18", CARD("leaf", "Ivy leaves in sun and shade")),
    ("s9u03v3Aq19 s9u03v3Aq20 s9u03v3Bq21", BACT), ("s9u03v3Aq21", GRID), ("s9u03v3Aq22", CARD("cigarette", "Smoking in pregnancy")), ("s9u03v3Aq23", TWINS),
    ("s9u03v3Aq24 s9u03v3Bq25", ENDANGERED), ("s9u03v3Aq25", CARD("flame", "A forest fire")), ("s9u03v3Bq07", CARD("plant", "Identical clones in rich and poor soil")),
    ("s9u03v3Bq12 s9u03v3Bq13 s9u03v3Bq14", MOTH), ("s9u03v3Bq15 s9u03v3Bq16 s9u03v3Bq17 s9u03v3Bq18", CARD("hands", "Measuring hand spans")), ("s9u03v3Bq19 s9u03v3Bq20", CARD("wheat", "A wheat field attacked by a fungus")),
    ("s9u03v3Bq22", FAMILY), ("s9u03v3Bq23", CARD("bottle", "Alcohol in pregnancy")), ("s9u03v3Bq24", ONE("fish", "fish in a lake")),
    ("s9u03s5r05 s9u03s5p14 s9u03s5p01", ONE("rabbit", "a population of rabbits")), ("s9u03s5p13", CARD("tree", "A protected forest")), ("s9u03s5p10", ONE("horse", "a herd")),
    ("s9u03s4r05 s9u03s4p01 s9u03s4p09 s9u03s4p13 s9u03s4p15", MICE), ("s9u03s4r06", ONE("bird", "finches")), ("s9u03s3r05 s9u03s3p01 s9u03s3p11", FAMILY),
]:
    for i in ids.split(): FIGS[i] = f
