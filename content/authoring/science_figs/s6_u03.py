# -*- coding: utf-8 -*-
"""Science Stage 6 Unit 3 – question pictures (Dec 2026); the shared primary rule is in sci_primary.py."""
from science_figs.sci_primary import rule_for
rule = rule_for(6, 3)
FIGS = {}
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("p6u03s1p22", {"kind": "scene", "h": 230, "art": [["@rock", 110, 98, 120], ["@rock", 240, 98, 120], ["@rock", 370, 98, 120]], "text": [["three rock samples", 240, 206, 18]]}),
    ("p6u03s4p10 p6u03s4p11 p6u03s4p06 p6u03s4p14", {"kind": "vfig", "f": "sc6/98dd6346902c"}),
    ("p6u03s1a03", {"kind": "sciCards", "cards": [{"icon": "flask", "t": "melted salol"}]}),
    ("p6u03v3Aq03 p6u03v3Bq22 p6u03s1p09 p6u03s1p04 p6u03s1p05 p6u03s1p06 p6u03s1p07 p6u03s1p08 p6u03s1p11 p6u03s1p12 p6u03s1p13 p6u03s1p14 p6u03s2p01 p6u03s2p05 p6u03s2p06 p6u03s2p07 p6u03s2p08 p6u03s2p09 p6u03s2p18 p6u03s2p22 p6u03s3p01 p6u03s3p02 p6u03s3p03 p6u03s3p04 p6u03s3p07 p6u03s3p08 p6u03s3p13 p6u03s3p14 p6u03s3p15 p6u03s3p18 p6u03s3p22 p6u03s3a01 p6u03v3Aq19 p6u03v3Bq02 p6u03v3Bq04 p6u03v3Bq08 p6u03v3Bq09 p6u03v3Bq10 p6u03v3Bq11 p6u03v3Bq12 p6u03v3Bq25 p6u03v3Aq22", {"kind": "scene", "h": 230, "art": [["@rock", 240, 98, 160]], "text": [["a rock", 240, 206, 18]]}),
    ("p6u03v3Bq19 p6u03v3Bq20", {"kind": "scene", "h": 230, "art": [["@chocolate", 240, 98, 160]], "text": [["chocolate", 240, 206, 18]]}),
    ("p6u03v3Bq16 p6u03v3Bq17 p6u03v3Aq09 p6u03v3Aq10 p6u03v3Aq12 p6u03v3Bq18", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "water through soil"}]}),
    ("p6u03s4p18", {"kind": "cylinder", "min": 0, "max": 100, "major": 20, "minor": 10, "value": 50, "unit": "mL"}),
    ("p6u03s1p01 p6u03s1p02", {"kind": "sciCards", "cards": [{"icon": "globe", "t": "the Earth"}]}),
    ("p6u03v3Bq06", {"kind": "scene", "h": 230, "art": [["@soil", 240, 98, 160]], "text": [["a handful of earth", 240, 206, 18]]}),
    ("p6u03s4p01 p6u03s4p02 p6u03s4p05 p6u03s4p15 p6u03s4p16 p6u03s4p17", {"kind": "scene", "h": 230, "art": [["@soil", 240, 98, 160]], "text": [["soil", 240, 206, 18]]}),
    ("p6u03s4p08 p6u03s3r07", False),
    ("p6u03v3Aq25", {"kind": "sciCards", "cards": [{"icon": "wheat", "t": "fertiliser on a field"}]}),
    ("p6u03s2p13 p6u03v3Aq15 p6u03v3Aq16 p6u03v3Aq17", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "the jar model"}]}),
    ("p6u03v3Bq05", {"kind": "scene", "h": 230, "art": [["@limestone", 240, 98, 160]], "text": [["chalk", 240, 206, 18]]}),
    ("p6u03s3r06", {"kind": "sciCards", "cards": [{"icon": "flame", "t": "heat"}]}),
    ("v2_s6u03_3_2_02 p6u03s2p10 p6u03s2p11 p6u03s2p12 p6u03s2p16 p6u03s2p17 p6u03s2a01 p6u03s2h01 p6u03s3a04", {"kind": "scene", "h": 230, "art": [["@fossil", 240, 98, 160]], "text": [["a fossil", 240, 206, 18]]}),
    ("p6u03s1p15 p6u03s1a01", {"kind": "scene", "h": 230, "art": [["@rock", 150, 98, 140], ["@rock", 330, 98, 140]], "text": [["two rocks", 240, 206, 18]]}),
    ("p6u03s1p16", {"kind": "scene", "h": 230, "ovals": [[240, 98, 96, 66, "#8F959E"], [196, 74, 20, 14, "#F4A6B8"], [244, 62, 18, 12, "#FFFFFF"], [290, 80, 19, 13, "#2B2B2B"], [176, 110, 18, 12, "#FFFFFF"], [222, 98, 20, 14, "#2B2B2B"], [268, 116, 20, 14, "#F4A6B8"], [310, 112, 15, 11, "#FFFFFF"], [212, 136, 19, 12, "#F4A6B8"], [256, 146, 17, 10, "#2B2B2B"], [290, 142, 14, 9, "#FFFFFF"]], "text": [["a rock with big crystals", 240, 206, 18]]}),
    ("p6u03s3p17", {"kind": "scene", "h": 230, "boxes": [[140, 40, 200, 120, "#D9D4CC", "#222"], [142, 58, 196, 10, "#4A4A4A"], [142, 82, 196, 10, "#4A4A4A"], [142, 106, 196, 10, "#4A4A4A"], [142, 130, 196, 10, "#4A4A4A"]], "text": [["gneiss", 240, 206, 18]]}),
    ("p6u03s2p15", {"kind": "scene", "h": 230, "boxes": [[130, 24, 220, 52, "#E0B07A", "#222"], [130, 76, 220, 52, "#B98A5E", "#222"], [130, 128, 220, 52, "#8A8F98", "#222"]], "text": [["layers of rock in a cliff", 240, 206, 18]]}),
    ("p6u03s2a03", {"kind": "scene", "h": 230, "boxes": [[180, 20, 120, 166, "#E3F2FD", "#222"], [182, 96, 116, 28, "#8D6E63"], [182, 124, 116, 28, "#F2D16B"], [182, 152, 116, 32, "#9AA5B1"]], "text": [["Kim's jar", 240, 216, 18]]}),
    ("p6u03s2p14", {"kind": "scene", "h": 230, "boxes": [[180, 20, 120, 166, "#E3F2FD", "#222"], [182, 96, 116, 28, "#8D6E63"], [182, 124, 116, 28, "#F2D16B"], [182, 152, 116, 32, "#9AA5B1"]], "text": [["the jar model", 240, 216, 18]]}),
    ("p6u03s1p18", {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "temperature"}]}),
    ("p6u03s1h01", {"kind": "sciCards", "cards": [{"icon": "volcano", "t": "a volcanic island"}]}),
    ("p6u03s2p03 p6u03s2p04 p6u03v3Bq03", {"kind": "sciCards", "cards": [{"icon": "river", "t": "a river"}]}),
    ("p6u03s3p09", {"kind": "scene", "h": 230, "art": [["@crayon", 240, 98, 160]], "text": [["a crayon", 240, 206, 18]]}),
    ("p6u03s3p11", {"kind": "sciCards", "cards": [{"icon": "house", "t": "a house"}]}),
    ("p6u03s3p12 p6u03s3p16", {"kind": "sciCards", "cards": [{"icon": "statue", "t": "a statue"}]}),
    ("p6u03v3Aq20", {"kind": "sciCards", "cards": [{"icon": "goggles", "t": "goggles"}]}),
]:
    for i in ids.split(): FIGS[i] = f
