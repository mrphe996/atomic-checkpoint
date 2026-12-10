# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 10 Light – question pictures (Dec 2026): a mirror with only the incident ray (no reflected ray where the
angle of reflection is asked), a glass block, a prism (only where the order of colours is not the answer), and the coloured
objects a question names, drawn in white light. No colour-mixing diagram, because it would give the mixing answers."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import ONE

def MIR(i): return {"kind": "mirror", "i": i, "reflected": False}
MIRROR = {"kind": "mirror", "i": 40}
BLOCK, PRISM = {"kind": "glassblock"}, {"kind": "prism"}
STORM = CARD("bolt", "Lightning and thunder")
MOON = CARD("planet", "The Moon")
APPLE, LEAF, SHIRT = CARD("apple", "A red apple"), CARD("leaf", "A green leaf"), CARD("", "A red shirt")
STRAW = CARD("", "A straw in a glass of water")
FIGS = {}
for ids, f in [
    # 10.1 Light
    ("s8u10s1r03", CARDS(("sun", "the Sun"), ("book", "a book"))), ("s8u10s1r04", CARD("hands", "A shadow on a wall")), ("s8u10s1r05 s8u10s1p22 s8u10v1k2q s8u10v3Bq02", MOON),
    ("s8u10s1r06 v2_s8u10_10_1_01 s8u10r11 s8u10v1k5q s8u10v1k7q s8u10v3Aq23", STORM), ("s8u10s1r07 s8u10s1a03", CARD("magnifier", "A magnifying glass in sunlight")),
    ("s8u10s1r08 s8u10s1a1", CARD("solar", "Solar panels")), ("s8u10s1a2", CARD("house", "White houses in a hot country")), ("s8u10s1a3 s8u10s1a04", CARD("book", "A page of a book")),
    ("s8u10s1p06", CARD("insect", "Fireflies")), ("s8u10s1a02", CARD("sun", "A star 4 light years away")), ("s8u10v1k3q s8u10s1a01", CARD("candle", "A candle behind three cards")),
    ("s8u10s1p05", CARD("sun", "The Sun")), ("s8u10s1p14", CARD("satellite", "Space")),
    # 10.2 Reflection
    ("s8u10s2r01", MIR(35)), ("s8u10s2f1", MIR(25)), ("v2_s8u10_10_2_02", MIR(30)), ("s8u10r21 s8u10v2k2q", MIR(50)), ("s8u10s2p01 s8u10v3Aq09 s8u10v3Aq10 s8u10v3Aq11 s8u10v3Bq19 s8u10v3Bq20", MIRROR),
    ("s8u10s2r04", ONE("person", "a girl in front of a mirror")), ("s8u10s2r08 s8u10s2a1", CARD("hands", "Raising your right hand at a mirror")), ("s8u10s2p14", CARD("", "An ambulance")),
    ("s8u10s2p15", CARD("book", "A sheet of paper")), ("s8u10s2a03", CARD("car", "A road sign at night")),
    # 10.3 Refraction
    ("s8u10s3r04", CARD("pencil", "A pencil in a glass of water")), ("v2_s8u10_10_3_03 s8u10v3Bq22", STRAW), ("s8u10s3r06 s8u10v3k5q s8u10s3p13", ONE("fish", "a fish in a pond")), ("s8u10s3r07 s8u10s3a3 s8u10s3a01 s8u10s3h01 s8u10s3r02", BLOCK),
    ("s8u10v3Aq12 s8u10v3Aq13 s8u10v3Aq14 s8u10v3Bq15 s8u10v3Bq16 s8u10v3Bq17 s8u10v3Bq18", BLOCK), ("s8u10s3a1", CARD("river", "A pond 1.5 m deep")),
    ("s8u10s3p08 s8u10s3p09", CARD("camera", "A camera")), ("s8u10s3p10 s8u10v3Aq21", CARD("river", "A swimming pool")), ("s8u10v3k4q", CARD("coin", "A coin in a cup")),
    ("s8u10s3a03", CARD("ring", "A diamond")),
    # 10.4 Dispersion
    ("s8u10s4r03 s8u10s4r04 s8u10s4a1 v2_s8u10_10_4_04 s8u10s4p01 s8u10s4p04 s8u10s4p06 s8u10s4p07 s8u10s4p10 s8u10s4p11 s8u10s4p12 s8u10s4f1 s8u10s4h01", PRISM),
    ("s8u10v3Aq15 s8u10v3Aq16 s8u10v3Aq17 s8u10v3Bq06 s8u10v3Bq25", PRISM), ("s8u10s4r08 s8u10s4a01 s8u10s4a3 s8u10v3Aq24 s8u10v4k4q", CARDS(("sun", "the Sun"), ("cloudrain", "rain"))),
    ("s8u10s4p14", CARD("soap", "Soap bubbles")),
    # 10.5 Colour
    ("s8u10v5k2q s8u10v5k4q s8u10s5r04 s8u10v3Aq08", APPLE), ("s8u10s5a3 s8u10s5a01 s8u10v3Bq24", LEAF), ("s8u10s5a1 v2_s8u10_10_5_05 s8u10s5p10", SHIRT),
    ("s8u10s5r08 s8u10v3Aq18", CARD("", "A white T-shirt")), ("s8u10v3Aq19 s8u10v3Aq20", CARD("", "A red bus")), ("s8u10v5k5q", CARD("", "A blue car")),
    ("s8u10s5p22 s8u10s5a02", CARD("meat", "A meat counter")), ("s8u10s5a03 s8u10r51", CARD("", "A yellow T-shirt")), ("s8u10v5k1q", CARD("", "A green cloth")),
    ("s8u10s5a2 s8u10v3Aq25", CARD("bulb", "Stage lights on a white wall")),
    ("s8u10s1f5 s8u10s1p09", CARD("sun", "Sunlight reaching Earth")), ("s8u10s1p10 s8u10s1p11", CARD("sun", "A distant star")),
    ("s8u10s2r06", CARD("book", "A sheet of paper")), ("s8u10s2r07 s8u10s2p08 s8u10s2p09 s8u10s2p17 s8u10v2k7q", ONE("person", "a girl in front of a mirror")),
    ("s8u10s2a3", CARDS(("book", "a page"), ("", "a mirror"))), ("s8u10s2p10", CARD("hands", "Your image in a mirror")),
    ("s8u10s2p11 s8u10v2k4q s8u10s2a04", ONE("person", "standing in front of a mirror")), ("s8u10s2p22 s8u10v2k5q", MIRROR), ("s8u10v2k3q", CARD("river", "A pond on a still day and a windy day")),
    ("s8u10s3m2", CARDS(("camera", "a camera"), ("magnifier", "a magnifying glass"))), ("s8u10s3p14", CARD("", "Glasses")), ("s8u10s3p15", BLOCK), ("s8u10s3r08", CARD("sun", "Stars at night")),
    ("s8u10s4r05 s8u10s4r07 s8u10s4a04 s8u10v4k3q", CARD("cloudrain", "Sunlight in a raindrop")), ("s8u10s4p09", CARDS(("sun", "the Sun"), ("cloudrain", "rain"))),
    ("s8u10s4p17 s8u10s4p18 s8u10s4m2 s8u10v4k7q", PRISM), ("s8u10s4a2", CARD("ring", "A diamond")), ("s8u10s4a05", CARD("sun", "The blue sky")),
    ("s8u10s5m1 s8u10s5p01", CARDS(("apple", "a red apple"), ("leaf", "a green leaf"))), ("s8u10s5h01", LEAF),
    ("s8u10s5p15 s8u10v5k6q s8u10s5r05 s8u10s5p04 s8u10s5p06", CARD("bulb", "Coloured spotlights")), ("s8u10s5r06 s8u10s5p08 s8u10s5p11 s8u10s5p12 s8u10v3Bq08", CARD("bulb", "A coloured filter over a lamp")),
    ("s8u10s5r07 s8u10s5p09", CARD("newspaper", "Colour printing")), ("s8u10s5p07", CARD("laptop", "A screen")), ("s8u10s5p02 s8u10s5p03", CARD("book", "White paper and black paper")),
    ("s8u10v3Bq12 s8u10v3Bq13 s8u10v3Bq14", CARD("bulb", "Cards lit by coloured lights")),
    ("s8u10s3p02 s8u10s3p03 s8u10s3p04 s8u10s3f1 s8u10s3f5 s8u10s3r03", BLOCK), ("s8u10s4r06 s8u10s1p01 s8u10s1p02 s8u10s1f2", CARD("sun", "Sunlight")),
]:
    for i in ids.split(): FIGS[i] = f
