# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 11 Magnetism – question pictures (Dec 2026): a bar magnet (field lines only where the strongest place is
not the answer), a plotting compass, the electromagnet set-up for the paper-clip investigations, the graph s2a03 refers to,
and the devices (MRI scanner, loudspeaker, maglev train, door lock, scrapyard)."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import ONE

BAR, COMPASS, EM = {"kind": "barmagnet"}, {"kind": "barmagnet", "compass": True}, {"kind": "electromagnet"}
EARTH, MAGLEV = CARD("globe", "The Earth"), CARD("train", "A maglev train")
CRANE, SPEAKER, MRI = CARD("car", "A scrapyard crane lifting old cars"), CARD("music", "A loudspeaker"), CARD("scanner", "An MRI scanner")
CANS, LOCK = CARD("can", "Steel and aluminium cans mixed together"), CARD("padlock", "A magnetic door lock")
# s2a03 'From the graph': s2p18's results (25 turns -> about 11 clips)
CLIPS = {"kind": "linegraph", "x": {"min": 0, "max": 40, "step": 10, "label": "Number of turns"}, "y": {"min": 0, "max": 20, "step": 4, "label": "Paper clips picked up"},
         "series": [{"pts": [[10, 4], [20, 9], [30, 13], [40, 18]]}]}
FIGS = {}
for ids, f in [
    # 11.1 Magnets and magnetic fields
    ("s8u11s1r03 s8u11s1r07", BAR), ("s8u11s1r04 s8u11s1p13 s8u11s1a05 s8u11v1k7q s8u11v3Aq23 s8u11v3Bq05 s8u11v3Bq22", EARTH), ("s8u11s1r08", CARD("map", "A map with north marked")),
    ("s8u11s1p06", CARD("hammer", "Hammering a magnet")), ("s8u11s1p14 s8u11v3Aq25", ONE("bird", "a migrating bird")), ("s8u11s1p15 s8u11s1a02", MAGLEV),
    ("s8u11s1a01 s8u11v3Aq15 s8u11v3Aq16 s8u11v3Aq17", COMPASS), ("s8u11v3Aq02", CARD("train", "Two toy trains with magnets")), ("s8u11v3Aq05", CARD("planet", "Mars")),
    # 11.2 Electromagnets
    ("s8u11s2r01 s8u11s2r05 s8u11s2r06 s8u11s2r07 s8u11s2r08 v2_s8u11_11_2_02 s8u11s2p06 s8u11s2p09 s8u11s2p10 s8u11s2p11 s8u11s2p14 s8u11s2p12 s8u11s2p13", EM),
    ("s8u11s2a01 s8u11s2a02 s8u11s2a04 s8u11s2h01 s8u11s2h02 s8u11s2h03f s8u11r21 s8u11v2k5q s8u11v2k6q s8u11v2k7q s8u11v3k6q", EM), ("s8u11s2a03", CLIPS),
    ("s8u11v3Aq09 s8u11v3Aq10 s8u11v3Aq11 s8u11v3Aq12 s8u11v3Aq18 s8u11v3Aq19 s8u11v3Aq20 s8u11v3Bq15 s8u11v3Bq16 s8u11v3Bq17 s8u11v3Bq18 s8u11v3Bq24", EM),
    # 11.3 Uses of electromagnets
    ("s8u11s3r02 s8u11v3k7q v2_s8u11_11_3_03 s8u11v3Aq21", CRANE), ("s8u11s3r03 s8u11v3k1q s8u11s3a04 s8u11v3Aq24 s8u11s3p02", SPEAKER),
    ("s8u11s3r04 s8u11s3r08 s8u11v3Bq21 s8u11s3a03 s8u11s3p05", CANS), ("s8u11s3r05 s8u11v3k3q s8u11s3p06 s8u11s3p07 s8u11s3p08 s8u11s3a01 s8u11v3Bq23", MRI),
    ("s8u11s3r06 s8u11s3p12", CARD("turbine", "A power station generator")), ("s8u11s3p03", CARD("laptop", "A computer")), ("s8u11s3p21", CARD("house", "An electric doorbell")),
    ("s8u11s3p10", MAGLEV), ("s8u11s3p11 s8u11r31 s8u11v3k5q", LOCK),
    ("s8u11s1p02 s8u11s1p03 s8u11s1p17 s8u11v1k3q", BAR), ("s8u11s1r06", EM), ("s8u11s3p09", CARD("house", "An electric bell")),
    ("s8u11s3p01", CARD("car", "Electric motors")), ("s8u11s3p14", CRANE),
]:
    for i in ids.split(): FIGS[i] = f
