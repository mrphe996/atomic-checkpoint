# -*- coding: utf-8 -*-
"""Science Stage 4 Unit 5 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p4u05s1p01 p4u05s1p07 p4u05s2p03 v2_s4u05_5_2_02 p4u05s2p07 p4u05s2p09 p4u05s2p10 p4u05s2p12 p4u05s2a03 p4u05s3p01 p4u05s3p02 v2_s4u05_5_3_03 p4u05s3p06 p4u05s3p07 p4u05s3p10 p4u05s3p12 p4u05s3p19 p4u05s3p20 p4u05s3a01 p4u05s3a02 p4u05s5p08 p4u05s6p02 p4u05s6p03 p4u05s6p04 p4u05s6p05 p4u05s6p07 p4u05s6p08 p4u05s6p11 p4u05s6p12 p4u05s6p19 p4u05s6p20 p4u05s6a01 p4u05s6a02 p4u05s6a03 p4u05v3Aq02 p4u05v3Aq04 p4u05v3Aq08 p4u05v3Aq14 p4u05v3Aq15 p4u05v3Aq18 p4u05v3Aq19 p4u05v3Bq01 p4u05v3Bq18 p4u05v3Bq20 p4u05v3Bq21 p4u05v3Bq23", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "light"}]}),
    ("p4u05s1p05", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@night", 240, 88, 132]], "text": [["night", 240, 176, 18]]}),
    ("p4u05s1p08", {"kind": "sciCards", "cards": [{"icon": "car", "t": "a car"}]}),
    ("p4u05s1p11", {"kind": "sciCards", "cards": [{"icon": "insect", "t": "insects"}]}),
    ("p4u05s1p12 p4u05s4p02 p4u05s4p03 v2_s4u05_5_4_04 p4u05s4p06 p4u05s4p07 p4u05s4p09 p4u05s4p10 p4u05s4p11 p4u05s4p12 p4u05s4p19 p4u05s4a01 p4u05s4a03 p4u05s5a02 p4u05v3Bq05", {"kind": "sciCards", "cards": [{"icon": "planet", "t": "space"}]}),
    ("p4u05s1a02 p4u05s3p04", {"kind": "sciCards", "cards": [{"icon": "cat", "t": "a cat"}]}),
    ("p4u05s2p02 p4u05s6h01", {"kind": "sciCards", "cards": [{"icon": "tree", "t": "a tree"}]}),
    ("p4u05s2h01", {"kind": "sciCards", "cards": [{"icon": "cup", "t": "a cup"}]}),
    ("p4u05s3p09 p4u05s3a03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@spoon", 240, 88, 132]], "text": [["a spoon", 240, 176, 18]]}),
    ("p4u05s4p04", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@star", 240, 88, 132]], "text": [["a star", 240, 176, 18]]}),
    ("p4u05s4a02 p4u05s5p01 p4u05s5p03 p4u05s5p07 p4u05s5p10 p4u05s5p11 v2_s4u05_5_6_06 p4u05s6p10 p4u05v3Aq05 p4u05v3Aq13 p4u05v3Bq11 p4u05v3Bq24", {"kind": "sciCards", "cards": [{"icon": "sun", "t": "the Sun"}]}),
    ("p4u05v3Aq07 p4u05v3Bq06 p4u05v3Bq07", {"kind": "sciCards", "cards": [{"icon": "globe", "t": "the Earth"}]}),
    ("p4u05v3Bq15 p4u05v3Bq16 p4u05v3Bq17", {"kind": "scene", "h": 200, "boxes": [[8, 8, 228, 184, "#F4F7FB", "#C9D4E3"], [244, 8, 228, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@torch", 122, 88, 124], ["@globe", 358, 88, 124]], "text": [["a torch", 122, 176, 17], ["a globe", 358, 176, 17]]}),
    ("p4u05v3Bq19", {"kind": "sciCards", "cards": [{"icon": "ruler", "t": "measuring"}]}),
]:
    for i in ids.split(): FIGS[i] = f
