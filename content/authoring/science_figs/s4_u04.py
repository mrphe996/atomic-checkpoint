# -*- coding: utf-8 -*-
"""Science Stage 4 Unit 4 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p4u04s1p01 v2_s4u04_4_1_01 p4u04s1p04 p4u04s1p05 p4u04s1p09 p4u04s1p10 p4u04s1p12 p4u04s1p19 p4u04s1a01 p4u04s1a02 p4u04s1a03 p4u04v3Aq01 p4u04v3Aq02 p4u04v3Aq22 p4u04v3Bq01 p4u04v3Bq09 p4u04v3Bq10 p4u04v3Bq11", {"kind": "sciCards", "cards": [{"icon": "globe", "t": "the Earth"}]}),
    ("p4u04s1p02", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@peach", 240, 88, 132]], "text": [["a peach", 240, 176, 18]]}),
    ("p4u04s2p01 v2_s4u04_4_2_02 p4u04s2p04 p4u04s2p05 p4u04s2p06 p4u04s2p09 p4u04s2p10 p4u04s2p11 p4u04s2p12 p4u04s2p19 p4u04s2p20 p4u04s2a01 p4u04s2a02 p4u04s2a03 p4u04v3Aq03 p4u04v3Aq04 p4u04v3Aq18 p4u04v3Aq19 p4u04v3Aq24 p4u04v3Bq04", {"kind": "sciCards", "cards": [{"icon": "volcano", "t": "a volcano"}]}),
    ("p4u04s3p01 v2_s4u04_4_3_03 p4u04s3p04 p4u04s3p05 p4u04s3p09 p4u04s3p11 p4u04s3p12 p4u04s3a01 p4u04s3h01 p4u04v3Aq06 p4u04v3Aq23", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@earthquake", 240, 88, 132]], "text": [["an earthquake", 240, 176, 18]]}),
    ("p4u04s3p07 p4u04v3Bq05", {"kind": "sciCards", "cards": [{"icon": "house", "t": "a house"}]}),
    ("p4u04s3p10 p4u04s3p19 p4u04s3p20", {"kind": "sciCards", "cards": [{"icon": "city", "t": "towers"}]}),
    ("p4u04s3a02 p4u04v3Bq24", {"kind": "sciCards", "cards": [{"icon": "city", "t": "tall buildings"}]}),
    ("p4u04s4p01 p4u04s4p02 p4u04s4p04 p4u04s4p09 p4u04s4p19 p4u04v3Aq07 p4u04v3Aq21 p4u04v3Bq07 p4u04v3Bq16 p4u04v3Bq17 p4u04v3Bq21 p4u04v3Bq23", {"kind": "sciCards", "cards": [{"icon": "tree", "t": "a habitat"}]}),
    ("p4u04s4p05 p4u04s4p07 p4u04s4a01 p4u04s4h01", {"kind": "sciCards", "cards": [{"icon": "tree", "t": "a tree"}]}),
    ("p4u04s4p10", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@polarbear", 240, 88, 132]], "text": [["a polar bear", 240, 176, 18]]}),
    ("p4u04s4p11 p4u04s4a03", {"kind": "sciCards", "cards": [{"icon": "plant", "t": "a plant"}]}),
    ("p4u04s4p12", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@camel", 240, 88, 132]], "text": [["a camel", 240, 176, 18]]}),
    ("p4u04s4a02 p4u04v3Aq25", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}]}),
    ("p4u04v3Aq08", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@drought", 240, 88, 132]], "text": [["very dry land", 240, 176, 18]]}),
    ("p4u04v3Aq12 p4u04v3Aq13 p4u04v3Aq14", {"kind": "scene", "h": 200, "boxes": [[8, 8, 228, 184, "#F4F7FB", "#C9D4E3"], [244, 8, 228, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@camel", 122, 88, 124], ["@polarbear", 358, 88, 124]], "text": [["a camel", 122, 176, 17], ["a polar bear", 358, 176, 17]]}),
    ("p4u04v3Aq15 p4u04v3Aq16 p4u04v3Aq17", {"kind": "sciCards", "cards": [{"icon": "egg", "t": "an egg"}]}),
    ("p4u04v3Bq03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@crater", 240, 88, 132]], "text": [["a mountain with an opening", 240, 176, 18]]}),
    ("p4u04v3Bq06", {"kind": "sciCards", "cards": [{"icon": "ice", "t": "ice"}]}),
    ("p4u04v3Bq18 p4u04v3Bq19 p4u04v3Bq20", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"], [96, 46, 140, 90, "#C99A5B", "#7A5230"], [244, 46, 140, 90, "#D9B27C", "#7A5230"]], "text": [["two pieces of cardboard on a table", 240, 170, 16]]}),
]:
    for i in ids.split(): FIGS[i] = f
