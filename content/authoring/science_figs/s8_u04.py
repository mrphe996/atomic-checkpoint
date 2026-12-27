# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 4 Atoms – question pictures (Dec 2026): shell diagrams of the atom a question names and the gold-foil
experiment. No atom is drawn where its numbers or charges are the answer (charges, nucleus contents, shell counts)."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s8_u01 import ART

NA = {"kind": "atom", "p": 11, "n": 12, "shells": [2, 8, 1]}
C = {"kind": "atom", "p": 6, "n": 6, "shells": [2, 4]}
NE = {"kind": "atom", "p": 10, "n": 10, "shells": [2, 8]}
PLAIN = {"kind": "atom", "shells": [2, 8, 1], "plain": True}  # no charges, no counts
GOLD = {"kind": "sciGoldFoil"}
CAN = CARDS(("can", "an empty drinks can"), ("", "a balloon rubbed on hair"))
FIGS = {}
for ids, f in [
    ("s8u04s1r05 s8u04v3Aq04 s8u04v3Bq22", NA), ("s8u04s1a03", NA), ("s8u04s1a01", C), ("s8u04v3Bq24", NE),
    ("s8u04s1p09 s8u04v3Aq15 s8u04v3Aq16 s8u04v3Aq17", CAN),
    ("s8u04s2r03 s8u04s2r04 v2_s8u04_4_2_03 s8u04s2p09 s8u04s2p12 s8u04s2a02 s8u04s2a04 s8u04s2a05 s8u04s2a06 s8u04s2h01 s8u04s2h02", GOLD),
    ("s8u04v3Aq13 s8u04v3Aq14 s8u04v3Aq22 s8u04v3Bq15 s8u04v3Bq16 s8u04v3Bq17 s8u04v3Bq21", GOLD),
    ("s8u04s1r01", dict(PLAIN, shells=[2, 1])), ("s8u04s1r04 s8u04s1r07 s8u04s1p02 s8u04s1p04 s8u04s1p05 s8u04s1p07 s8u04s1a02 v2_s8u04_4_1_01 s8u04s2r05 s8u04s2p07 s8u04s2p13", PLAIN),
    ("s8u04v3Aq01 s8u04v3Aq03 s8u04v3Aq21 s8u04v3Aq25 s8u04v3Bq01", PLAIN),
    ("s8u04s2r08 s8u04s2p05 s8u04s2p14 s8u04s2p15 v2_s8u04_4_2_04 s8u04s2a01 s8u04v3Aq23", GOLD),
    ("s8u04v3Bq25", ART("stadium", "a stadium as a model of an atom")),
    ("s8u04v3Bq23", {"kind": "atom", "p": "?", "n": "?", "shells": [2, 8, 8]}),
    ("s8u04s1p13", dict(PLAIN, shells=[2, 8, 7])), ("s8u04s1p08", CARD("hands", "A balloon rubbed on hair")),
]:
    for i in ids.split(): FIGS[i] = f
