# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 14 Space – question pictures (Dec 2026): the Earth–Moon density chart where densities are needed,
the solar system orbits where the asteroid belt is not the answer, a night sky for the nebula questions, and the impact,
Moon-forming collision and models as cards. The step-by-step flow diagrams are left out: they give the order away."""
from science_figs.s7_u01 import CARD, CARDS

DENS = {"kind": "barchart", "labels": ["Earth", "Moon"], "values": [5.5, 3.3], "ymax": 6, "step": 1, "ylabel": "density (g/cm³)", "xlabel": "body"}
SKY = {"kind": "sciSpace"}
HIT = CARD("", "An asteroid hitting the Earth")
FLOUR = CARD("", "A marble dropped into a tray of flour")
THEIA = CARD("planet", "A planet crashing into the young Earth")
ROCKS = CARD("", "Moon rocks brought back by the Apollo astronauts")
FIGS = {}
for ids, f in [
    # 14.1 Asteroid collision with Earth
    ("v1k3q s1r04 r11 s1p05 s1p06 s1p07 s1p11 s1p17 v3k7q v3Aq21 s1a04 s1a05 v3Bq03 v3Aq25 v2__14_1_01 v1k5q s1p18 s1p01 s1a02", HIT),
    ("s1r07 s1p03", CARD("", "The Chicxulub crater")), ("v1k6q v1k7q v1k8q s1p23", FLOUR), ("s1p09 s1r05 v3Aq01 s1p13 s1p04", {"kind": "orbits"}),
    ("s1r08 s1p08 s1a01 v3Bq21", CARD("bird", "A bird")), ("s1p12 s1a03", CARD("", "Craters on the Moon")), ("s1p10", CARD("planet", "Mining an asteroid")),
    ("s1p14 v3Bq24", CARD("planet", "Tracking a near-Earth asteroid")), ("v3Bq02", CARD("", "A rock from space lying on the ground")),
    # 14.2 The formation of the Moon
    ("v2k1q v2k2q v2k3q s2r05 s2r06 s2r07 s2p02 s2p03 s2p10 s2p14 s2p07 v3Aq04 v3Aq05 v3Bq04 s2h01 s2p11 s2p04 v3Bq22 s2p13 s2a03 v3Aq24 s2p09", THEIA),
    ("s2r04 v2__14_2_02 v3Bq20 v3Aq23 s2a04 v2k4q s2p16", ROCKS), ("r21 s2r03 s2a01 s2r08 v2k7q s2p06 v2k5q", DENS),
    ("v3Bq18 v3Bq19", CARD("", "Comparing Moon rock with Earth rock")), ("s2a02 s2p15 s2p01", CARDS(("planet", "the Earth"), ("", "the Moon"))),
    # 14.3 Nebulae: where stars are born
    ("v3k1q s3r05 s3r06 v3Aq06 v3Bq06 s3p09 s3p08 s3r02 s3p21 v3Bq25 v3Bq23 s3a03 v3Aq19 s3p02 s3p11 s3a02 s3a04 v3k4q s3p10 s3p05 v3k2q s3r03 s3p06 v3Aq20 s3r08 s3p12 s3p15 s3a01 v3k5q s3p22", SKY),
    ("v3Bq15 v3Bq16 v3Bq17", CARD("", "Iron filings pulled together by a magnet")),
]:
    for i in ids.split(): FIGS["s9u14" + i if not i.startswith("v2__") else "v2_s9u14_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u14s1p10", {"kind": "scene", "h": 230, "boxes": [[90, 14, 300, 162, "#0B1630"]], "ovals": [[120, 40, 2, 2, "#FFF6C8"], [160, 140, 2, 2, "#FFF6C8"], [200, 30, 2, 2, "#FFF6C8"], [300, 34, 2, 2, "#FFF6C8"], [350, 60, 2, 2, "#FFF6C8"], [366, 130, 2, 2, "#FFF6C8"], [320, 160, 2, 2, "#FFF6C8"], [110, 100, 2, 2, "#FFF6C8"]], "art": [["@rock", 240, 92, 120]], "text": [["mining an asteroid", 240, 206, 18]]}),
    ("s9u14s1p14", {"kind": "scene", "h": 230, "boxes": [[90, 14, 300, 162, "#0B1630"]], "ovals": [[120, 40, 2, 2, "#FFF6C8"], [160, 140, 2, 2, "#FFF6C8"], [200, 30, 2, 2, "#FFF6C8"], [300, 34, 2, 2, "#FFF6C8"], [350, 60, 2, 2, "#FFF6C8"], [366, 130, 2, 2, "#FFF6C8"], [320, 160, 2, 2, "#FFF6C8"], [110, 100, 2, 2, "#FFF6C8"]], "art": [["@rock", 240, 92, 120]], "text": [["an asteroid", 240, 206, 18]]}),
    ("s9u14v3Bq24", {"kind": "scene", "h": 230, "boxes": [[90, 14, 300, 162, "#0B1630"]], "ovals": [[120, 40, 2, 2, "#FFF6C8"], [160, 140, 2, 2, "#FFF6C8"], [200, 30, 2, 2, "#FFF6C8"], [300, 34, 2, 2, "#FFF6C8"], [350, 60, 2, 2, "#FFF6C8"], [366, 130, 2, 2, "#FFF6C8"], [320, 160, 2, 2, "#FFF6C8"], [110, 100, 2, 2, "#FFF6C8"]], "art": [["@rock", 240, 92, 120]], "text": [["a near-Earth asteroid", 240, 206, 18]]}),
    ("s9u14s2p14 s9u14s2p04 s9u14s2p13 s9u14s2p09 s9u14s2p10 s9u14s2p11 s9u14s2a03 s9u14s2h01 s9u14v3Aq24", {"kind": "scene", "h": 230, "boxes": [[60, 14, 360, 162, "#0B1630"]], "ovals": [[90, 40, 2, 2, "#FFF6C8"], [130, 150, 2, 2, "#FFF6C8"], [380, 140, 2, 2, "#FFF6C8"], [400, 40, 2, 2, "#FFF6C8"], [190, 96, 64, 64, "#C97B3D"], [286, 72, 34, 34, "#9AA3AE"]], "text": [["the young Earth", 185, 206, 18], ["another planet", 345, 206, 18]]}),
    ("s9u14s2a02", {"kind": "sciCards", "cards": [{"icon": "globe", "t": "the Earth"}, {"icon": "", "t": "the Moon"}]}),
]:
    for i in ids.split(): FIGS[i] = f
