# -*- coding: utf-8 -*-
"""Science Stage 4 Unit 1 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p4u01s1p02 p4u01s1p03 p4u01s1p05 p4u01s1p07 p4u01s1p08 p4u01s1p10 p4u01s1p11 p4u01s2p01 p4u01s2p02 p4u01s2p03 p4u01s2p06 p4u01s2p09 p4u01s2p11 p4u01s2p12 p4u01s2p19 p4u01s2a01 p4u01s2a02 p4u01s3p01 p4u01s3p02 p4u01s3p03 p4u01s3p05 p4u01s3p12 p4u01s3p20 p4u01s3a02 p4u01s3a03 p4u01v3Aq02 p4u01v3Aq04 p4u01v3Aq05 p4u01v3Aq18 p4u01v3Bq01 p4u01v3Bq02 p4u01v3Bq21", {"kind": "sciCards", "cards": [{"icon": "person", "t": "the body"}]}),
    ("p4u01s1a01", {"kind": "sciCards", "cards": [{"icon": "family", "t": "growing up"}]}),
    ("p4u01s2p05 p4u01v3Aq25", {"kind": "sciCards", "cards": [{"icon": "jellyfish", "t": "a jellyfish"}]}),
    ("p4u01s3p06 p4u01s3p09 p4u01v3Bq25", {"kind": "sciCards", "cards": [{"icon": "track", "t": "exercise"}]}),
    ("p4u01s3p11", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@kangaroo", 240, 88, 132]], "text": [["a kangaroo", 240, 176, 18]]}),
    ("p4u01s4p02", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@skeleton", 240, 88, 132]], "text": [["a skeleton", 240, 176, 18]]}),
    ("p4u01s4p03 v2_s4u01_1_4_04", {"kind": "sciCards", "cards": [{"icon": "snail", "t": "a snail"}]}),
    ("p4u01s4p07 p4u01v3Bq06 p4u01v3Bq24", {"kind": "sciCards", "cards": [{"icon": "insect", "t": "insects"}]}),
    ("p4u01s4p11", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@rock", 240, 88, 132]], "text": [["a stone", 240, 176, 18]]}),
    ("p4u01s4a01 p4u01v3Aq07", {"kind": "sciCards", "cards": [{"icon": "crab", "t": "a crab"}]}),
    ("p4u01s5p01 p4u01s5p03 p4u01s5p04 p4u01s5p05 p4u01s5p07 p4u01s5p08 p4u01s5p09 p4u01s5p10 p4u01s5p19 p4u01s5p20 p4u01v3Aq08 p4u01v3Aq15 p4u01v3Aq17 p4u01v3Bq15 p4u01v3Bq16 p4u01v3Bq23", {"kind": "sciCards", "cards": [{"icon": "bacterium", "t": "microbes"}]}),
    ("p4u01s5a01", {"kind": "sciCards", "cards": [{"icon": "jug", "t": "water"}]}),
    ("p4u01s5a02", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@mask", 240, 88, 132]], "text": [["a mask", 240, 176, 18]]}),
    ("p4u01s5a03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@sneeze", 240, 88, 132]], "text": [["a sneeze", 240, 176, 18]]}),
    ("p4u01s5h01", {"kind": "sciCards", "cards": [{"icon": "pill", "t": "tablets"}]}),
    ("p4u01v3Aq23", {"kind": "sciCards", "cards": [{"icon": "pill", "t": "medicines"}]}),
    ("p4u01v3Bq07", {"kind": "sciCards", "cards": [{"icon": "stomach", "t": "a sore tummy"}]}),
    ("p4u01v3Bq14", {"kind": "sciCards", "cards": [{"icon": "worm", "t": "a worm"}]}),
    ("p4u01v3Bq17", {"kind": "sciCards", "cards": [{"icon": "soap", "t": "soap"}]}),
]:
    for i in ids.split(): FIGS[i] = f
