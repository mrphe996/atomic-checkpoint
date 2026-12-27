# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 14 Space – question pictures (Dec 2026): galaxy shapes lettered A–D with no names (sciSpace), a night sky,
the balloon model, a comet with no tail (tail direction is asked), the Solar System sketch (not where the asteroid belt's place or
the planet count is asked), and the Earth's layers by name only."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import SCENE
from science_figs.s8_u11 import MARS

GAL, SKY, BALLOON = {"kind": "sciSpace", "mode": "galaxies"}, {"kind": "sciSpace"}, {"kind": "sciSpace", "mode": "balloon"}
COMET = {"kind": "sciSpace", "mode": "comet", "tail": False}
ORB, LAYERS = {"kind": "orbits"}, {"kind": "sciEarth", "names": True}
EARTH, SUNEARTH = CARD("globe", "The Earth"), CARDS(("sun", "the Sun"), ("globe", "the Earth"))
FIGS = {}
for ids, f in [
    # 14.1 Galaxies and the Universe
    ("s8u14v1k1q s8u14s1r02 s8u14s1r03 s8u14s1r04 s8u14s1p22 s8u14s1a01 s8u14s1p21 s8u14s1r07 s8u14s1p01 s8u14s1p06 s8u14s1p10 s8u14s1p11", SKY),
    ("s8u14s1p12 s8u14s1p15 s8u14s1a02 s8u14s1h01 s8u14s1p02 s8u14v3Aq03 s8u14v3Aq23 s8u14v3Bq09 s8u14v3Bq10 s8u14v3Bq11 s8u14v3Bq25", SKY),
    ("s8u14v1k4q s8u14s1r01 s8u14s1p05 s8u14v3Bq01 s8u14v3Bq18 s8u14v3Bq19", GAL), ("s8u14v1k6q s8u14v1k7q s8u14s1r08 s8u14s1a04", BALLOON),
    ("s8u14s1p03", CARD("city", "City lights at night")), ("s8u14s1a03", CARD("mountain", "Stargazing on a mountain")),
    # 14.2 The Solar System
    ("s8u14v2k1q s8u14v2k3q s8u14v2k5q s8u14s2r05 s8u14s2p04 s8u14s2p14 s8u14s2a02 s8u14s2a04 s8u14s2h01 s8u14s2a05 s8u14r21 s8u14v3Aq24 s8u14v3Bq21", ORB),
    ("s8u14s2r04 s8u14s2p12 s8u14s2a03 s8u14r22 s8u14v3k6q s8u14v3Aq18 s8u14v3Aq19 s8u14v3Aq20 s8u14v3Bq05 s8u14v3Bq06", COMET),
    ("s8u14s2r08", {"kind": "vfig", "f": "sc8/e1a49c99de60"}),   # no names: "asteroid belt" between Mars and Jupiter is the answer
    ("s8u14s2r07 s8u14s2p05 v2_s8u14_14_2_03 s8u14s2p23", SKY),
    # 14.3 Earth's magnetic field
    ("s8u14s3r05 s8u14s3p01 s8u14s3p14 s8u14s3p17 s8u14s3r06 s8u14r31 s8u14s3p10 s8u14s3a04 s8u14s3h01", LAYERS),
    ("s8u14s3r08 s8u14s3p21 s8u14s3a03 s8u14s3p11 s8u14v3Bq22 s8u14s3r03 s8u14s3p04 s8u14s3p22 s8u14v3k2q s8u14v3Bq07", EARTH),
    ("s8u14s3r04", SCENE([["@map", 130, 100, 150], ["@compass", 350, 100, 150]], [["a hiker's map", 130, 206, 18], ["a compass", 350, 206, 18]], 226)),
    ("s8u14s3r07 s8u14v3k5q v2_s8u14_14_3_04 s8u14s3p15 s8u14s3p07 s8u14s3p13 s8u14s3p16", SUNEARTH), ("s8u14s3p03", CARD("sun", "The Sun")),
    ("s8u14s3p06 s8u14v3Bq08", SCENE([], [["a spacecraft with a solar sail", 240, 216, 18]], 236, boxes=[[30, 14, 420, 178, "#141B33"], [170, 33, 140, 140, "#D9DEE6", "#fff"], [231, 94, 18, 18, "#F3BF69", "#222"]],
        ovals=[[x, y, 2, 2, "#fff"] for x, y in ((70, 50), (110, 140), (360, 40), (400, 120), (340, 170), (60, 100), (420, 70))],
        lines=[[a, b, c, d, "#7A869C", 3] for a, b, c, d in ((171, 34, 230, 93), (309, 34, 250, 93), (171, 172, 230, 113), (309, 172, 250, 113))])), ("s8u14s3a01", MARS), ("s8u14v3Aq21", EARTH),
    ("s8u14s3a02", CARD("map", "A map for compass navigation")), ("s8u14v3Aq15 s8u14v3Aq16 s8u14v3Aq17", {"kind": "barmagnet"}),
]:
    for i in ids.split(): FIGS[i] = f
