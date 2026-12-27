# -*- coding: utf-8 -*-
"""Science Stage 6 Unit 1 – question pictures (Dec 2026); the shared primary rule is in sci_primary.py."""
from science_figs.sci_primary import rule_for
rule = rule_for(6, 1)
FIGS = {}
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("p6u01s1p15", {"kind": "sciCards", "cards": [{"icon": "track", "t": "exercise"}, {"icon": "heart", "t": "pulse rate"}]}),
    ("p6u01s3p05 p6u01s3p06 v2_s6u01_1_3_03 p6u01s3p04 p6u01v3Aq23", {"kind": "sciCards", "cards": [{"icon": "family", "t": "puberty"}]}),
    ("p6u01s1p16", {"kind": "sciCards", "cards": [{"icon": "track", "t": "exercise"}]}),
    ("p6u01v3Bq18 p6u01v3Bq20", {"kind": "sciCards", "cards": [{"icon": "heart", "t": "the heart"}]}),
    ("p6u01v3Bq06", {"kind": "sciCards", "cards": [{"icon": "shoe", "t": "athlete's foot"}]}),
    ("p6u01s3p01 p6u01s3p02", {"kind": "sciCards", "cards": [{"icon": "family", "t": "a family"}]}),
    ("p6u01s4p05", {"kind": "sciCards", "cards": [{"icon": "bacterium", "t": "bacteria"}]}),
    ("p6u01s4p16 p6u01s4p15 p6u01v3Bq23", {"kind": "scene", "h": 230, "art": [["@mosquito", 240, 98, 160]], "text": [["a mosquito", 240, 206, 18]]}),
    ("p6u01v3Aq06", {"kind": "sciCards", "cards": [{"icon": "bed", "t": "an ill person"}]}),
    ("p6u01s1r06 p6u01s1p37 p6u01s1p33 p6u01s1p34 p6u01s1p35 p6u01s1p36 p6u01s3p33 p6u01s3r08 p6u01s3p35 p6u01s4p37", False),
    ("p6u01s2p29", {"kind": "sciCards", "cards": [{"icon": "person", "t": "ribs"}]}),
    ("p6u01s4r06", {"kind": "sciCards", "cards": [{"icon": "virus", "t": "virus"}]}),
    ("p6u01s4p38", {"kind": "sciCards", "cards": [{"icon": "insect", "t": "vector"}]}),
    ("p6u01s1a02", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}, {"icon": "person", "t": "a human"}]}),
]:
    for i in ids.split(): FIGS[i] = f
