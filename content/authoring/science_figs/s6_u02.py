# -*- coding: utf-8 -*-
"""Science Stage 6 Unit 2 – question pictures (Dec 2026); the shared primary rule is in sci_primary.py."""
from science_figs.sci_primary import rule_for
rule = rule_for(6, 2)
FIGS = {}
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("p6u02s2p12 p6u02s2p14 p6u02s2p16", {"kind": "sciCards", "cards": [{"icon": "cup", "t": "the cup test"}]}),
    ("p6u02s3p06", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "salt in water"}]}),
    ("p6u02s3p10", {"kind": "scene", "h": 230, "art": [["@salt", 240, 98, 160]], "text": [["sea salt", 240, 206, 18]]}),
    ("p6u02s3p14", {"kind": "sciCards", "cards": [{"icon": "flask", "t": "an experiment"}]}),
    ("p6u02s3p16", {"kind": "sciCards", "cards": [{"icon": "cup", "t": "sugar in water"}]}),
    ("p6u02s3a02", {"kind": "sciCards", "cards": [{"icon": "clock", "t": "time to dissolve"}]}),
    ("p6u02v3Bq22", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "salty water"}]}),
    ("p6u02s1p09", {"kind": "sciCards", "cards": [{"icon": "scales", "t": "a balloon full of air"}]}),
    ("p6u02s1a04", {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "100 °C"}]}),
    ("p6u02s1p10 p6u02s1p16 p6u02s1p17", {"kind": "sciCards", "cards": [{"icon": "pan", "t": "hot water"}]}),
    ("p6u02s1p13 p6u02v3Aq03 p6u02s3p05", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "water"}]}),
    ("p6u02s2p03", {"kind": "vfig", "f": "sc6/ece22954c1d9"}),
    ("p6u02s2p17", {"kind": "sciCards", "cards": [{"icon": "cup", "t": "a drink with a lid"}]}),
    ("p6u02s2h01", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "on a metal plate"}, {"icon": "ice", "t": "on a plastic plate"}]}),
    ("p6u02v3Aq04", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "heat"}]}),
    ("p6u02s2p11", {"kind": "scene", "h": 230, "art": [["@jumper", 240, 98, 160]], "text": [["a woollen jumper", 240, 206, 18]]}),
    ("p6u02s4a04", {"kind": "sciCards", "cards": [{"icon": "rice", "t": "salt and sand"}]}),
    ("p6u02v3Bq08", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "burning wood"}]}),
    ("p6u02v3Bq19 p6u02v3Bq20", {"kind": "scene", "h": 230, "art": [["@slice", 240, 98, 160]], "text": [["slices of bread", 240, 206, 18]]}),
    ("p6u02s2p31", {"kind": "sciCards", "cards": [{"icon": "nail", "t": "metal"}]}),
    ("p6u02s2r06", False),
    ("p6u02s4p29", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "irreversible"}]}),
    ("p6u02s4p30", {"kind": "sciCards", "cards": [{"icon": "rustynail", "t": "rusting"}]}),
    ("p6u02s1p04", {"kind": "sciCards", "cards": [{"icon": "hands", "t": "chocolate in your hand"}]}),
    ("p6u02s1p22 p6u02s1p05", {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "melting points"}]}),
    ("v2_s6u02_2_1_01 p6u02s2p04", {"kind": "scene", "h": 230, "art": [["@material", 240, 98, 160]], "text": [["materials", 240, 206, 18]]}),
    ("p6u02s1p01 p6u02s1p02", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "ice"}, {"icon": "jug", "t": "water"}]}),
    ("p6u02s1p06 p6u02s1p15", {"kind": "sciCards", "cards": [{"icon": "jug", "t": "water"}]}),
    ("p6u02s1p14", {"kind": "sciCards", "cards": [{"icon": "shirt", "t": "wet washing"}]}),
    ("p6u02s1a03", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "ice"}]}),
    ("p6u02s2p18", {"kind": "scene", "h": 230, "art": [["@teapot", 240, 98, 160]], "text": [["a teapot", 240, 206, 18]]}),
    ("p6u02v3Aq10", {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "80 °C"}]}),
    ("p6u02v3Aq23", {"kind": "sciCards", "cards": [{"icon": "pan", "t": "a hot pan"}]}),
    ("p6u02v3Bq15", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "an ice cube"}]}),
]:
    for i in ids.split(): FIGS[i] = f
