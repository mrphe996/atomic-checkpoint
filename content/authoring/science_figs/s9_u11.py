# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 11 Sound – question pictures (Dec 2026): unlabelled waveforms on a grid, wave pairs in or out of
phase without their sum (the sum is what is asked), the speed-of-sound chart where speeds are needed, the echo set-up,
and the sound sources as cards. The labelled sound-wave diagram and the decibel chart are left out: they show the answers."""
from science_figs.s7_u01 import CARD, CARDS

WAVE = {"kind": "waves", "traces": [{"amp": 2, "cycles": 2}]}
PAIR = lambda a, b: {"kind": "waves", "traces": [{"amp": a, "cycles": 2, "label": "1"}, {"amp": b, "cycles": 2, "label": "2"}]}
SPEED = {"kind": "barchart", "labels": ["air", "water", "wood", "steel"], "values": [340, 1500, 3800, 5900], "ymax": 6000, "step": 1000, "ylabel": "speed (m/s)", "xlabel": "material"}
ECHO = {"kind": "sciEcho"}
JAR = CARD("", "A bell ringing in a jar as the air is pumped out")
SPACE = CARD("", "Astronauts on a spacewalk")
PHONES = CARD("ear", "Noise-cancelling headphones")
SPEAKERS = CARD("music", "Two loudspeakers playing the same note")
FIGS = {}
for ids, f in [
    # 11.1 Sound production
    ("v1k4q v1k5q s1p15 s1a01 v3Aq19 v3Aq20", JAR), ("s1r04 s1p06 r11 s1p14 v4k6q v3Aq03 s1p04 v1k3q", SPACE),
    ("v1k7q s1r03 s1a02 s1r07", SPEED), ("s1p08 v3Bq24", CARD("music", "A drum")), ("s1p11 s1a04", CARD("ear", "An ear against a table")),
    ("s1p12 v3Bq21", CARD("whale", "Whales underwater")), ("s1a03", CARD("", "A firework")), ("v3Aq25", CARD("", "Lightning and thunder")),
    ("xq02a xq02b xq02c v3Bq15 v3Bq16 v3Bq17 v3Bq18", ECHO), ("v3Aq01", CARD("guitar", "A guitar")), ("s1p22 v3Aq21", CARD("music", "A loudspeaker")),
    # 11.2 Sound waves and waveforms
    ("s2r01 v2k1q v2k2q s2p09 s2p10 s2p11 v3Aq04 v3Aq05 s2p12 s2p13 v3Bq01 v2__11_2_02 v2__11_2_03 s2r08 s2a01 v2k3q s2p06 s2p03 s2p04 s2r06", WAVE),
    ("v2k4q s2r04 s2p05", CARDS(("", "a violin"), ("guitar", "a bass guitar"))), ("s2a03 v3Bq25", CARD("hammer", "A worker using a jackhammer")),
    ("s2a05", CARD("factory", "A noisy workplace")), ("s2p15 v3Bq06", CARD("dog", "A dog listening")),
    ("s2p22 s2p23", CARD("music", "A tuning fork")), ("s2h01", CARD("music", "A loudspeaker cone")), ("v3Bq19 v3Bq20", CARD("", "A rubber band stretched over a box")),
    ("v3Aq23", CARD("", "A violinist pressing a string")),
    # 11.3 Sound wave interference
    ("s4r02 v4k1q s4r06 s4p10 v4k2q", PAIR(1.2, 1.2)), ("v2__11_4_04 s4r07 r41 s4p12 v4k3q s4p03 s4h01", PAIR(1.2, -1.2)),
    ("s4p21", PAIR(2, 3)), ("s4p14", PAIR(3, -1)),
    ("v4k4q s4r04 s4r08 s4p06 s4p08 s4p17 s4p22 s4a03 v3Aq22", PHONES), ("s4p09 s4a01 s4a04 v3Bq22 v3Bq08", SPEAKERS),
]:
    for i in ids.split(): FIGS["s9u11" + i if not i.startswith("v2__") else "v2_s9u11_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u11v3Aq03", {"kind": "scene", "h": 230, "art": [["@astronaut", 240, 98, 160]], "text": [["astronauts on the Moon", 240, 206, 18]]}),
    ("s9u11s1p22 s9u11v3Aq21", {"kind": "sciCards", "cards": [{"icon": "megaphone", "t": "A loudspeaker"}]}),
    ("s9u11s2p23", {"kind": "sciCards", "cards": [{"icon": "ear", "t": "Can you hear it?"}]}),
    ("s9u11s4r04 s9u11s4r08 s9u11s4p08 s9u11s4a03 s9u11s4p17 s9u11s4p22 s9u11v3Aq22", {"kind": "scene", "h": 230, "art": [["@headphones", 240, 98, 160]], "text": [["noise-cancelling headphones", 240, 206, 18]]}),
    ("s9u11v3Bq24", {"kind": "scene", "h": 230, "art": [["@drum", 130, 98, 170], ["@drum", 360, 122, 96]], "text": [["a large drum", 130, 206, 18], ["a small drum", 360, 206, 18]]}),
    ("s9u11s2p22", {"kind": "scene", "h": 230, "lines": [[212, 26, 212, 104, "#8A8F98", 12], [268, 26, 268, 104, "#8A8F98", 12], [212, 104, 240, 128, "#8A8F98", 12], [268, 104, 240, 128, "#8A8F98", 12], [240, 128, 240, 184, "#8A8F98", 12]], "text": [["a tuning fork", 240, 216, 18]]}),
    ("s9u11s1r05", {"kind": "scene", "h": 230, "ovals": [[196, 46, 7, 4, "#D9B45B"], [214, 30, 7, 4, "#D9B45B"], [232, 42, 7, 4, "#D9B45B"], [222, 54, 7, 4, "#D9B45B"], [202, 60, 7, 4, "#D9B45B"], [244, 24, 7, 4, "#D9B45B"]], "art": [["@drum", 240, 112, 170]], "text": [["rice on a drum skin", 240, 216, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s9u11xq02a s9u11xq02b s9u11xq02c s9u11v3Bq15 s9u11v3Bq16 s9u11v3Bq17 s9u11v3Bq18", {"kind": "sciEcho", "to": "wall"}),
]:
    for i in ids.split(): FIGS[i] = f
