# -*- coding: utf-8 -*-
"""Science Stage 3 Unit 3 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p3u03s1p02 p3u03s1p03 v2_s3u03_3_1_01 p3u03s1p04 p3u03s1p06 p3u03s1p07 p3u03s1p11 p3u03s2p01 p3u03s2p03 v2_s3u03_3_2_02 p3u03s2p04 p3u03s2p05 p3u03s2p08 p3u03s2p10 p3u03s2p11 p3u03s2p19 p3u03s2p20 p3u03s2a01 p3u03s2a02 p3u03s2a03 p3u03s3p03 p3u03s4p04 p3u03s4p09 p3u03s4p10 p3u03s4p19 p3u03s4p20 p3u03s4h01 p3u03v3Aq03 p3u03v3Aq04 p3u03v3Aq08 p3u03v3Aq13 p3u03v3Aq14 p3u03v3Aq16 p3u03v3Aq17 p3u03v3Aq25 p3u03v3Bq04 p3u03v3Bq14 p3u03v3Bq16 p3u03v3Bq17 p3u03v3Bq21 p3u03v3Bq23 p3u03v3Bq25", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "light"}]}),
    ("p3u03s1h01 p3u03v3Bq24", {"kind": "sciCards", "cards": [{"icon": "tree", "t": "a tree"}]}),
    ("p3u03s2p07", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@clock", 240, 88, 132]], "text": [["the time", 240, 176, 18]]}),
    ("v2_s3u03_3_3_03 p3u03s3a02 p3u03s3a03 p3u03s4p01 p3u03s4p07 p3u03s4a01 p3u03v3Aq21 p3u03v3Aq22 p3u03v3Bq06 p3u03v3Bq22", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@torch", 240, 88, 132]], "text": [["a torch", 240, 176, 18]]}),
    ("p3u03s3p10", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@lunch", 240, 88, 132]], "text": [["a lunch box", 240, 176, 18]]}),
    ("p3u03s3p11", {"kind": "sciCards", "cards": [{"icon": "jellyfish", "t": "a jellyfish"}]}),
    ("p3u03s3a01", {"kind": "sciCards", "cards": [{"icon": "car", "t": "a car"}]}),
    ("p3u03s3h01", {"kind": "sciCards", "cards": [{"icon": "bus", "t": "a bus"}]}),
    ("p3u03s4p03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@bathroom", 240, 88, 132]], "text": [["a bathroom", 240, 176, 18]]}),
    ("v2_s3u03_3_4_04", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@window", 240, 88, 132]], "text": [["a window", 240, 176, 18]]}),
    ("p3u03s4p06 p3u03s4a02 p3u03v3Aq07 p3u03v3Bq07", {"kind": "sciCards", "cards": [{"icon": "paper", "t": "paper"}]}),
    ("p3u03s4p11", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "a night light"}]}),
    ("p3u03s4a03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@bedroom", 240, 88, 132]], "text": [["a bedroom", 240, 176, 18]]}),
    ("p3u03v3Aq18 p3u03v3Aq19 p3u03v3Aq20", {"kind": "sciCards", "cards": [{"icon": "bed", "t": "a bedroom"}]}),
    ("p3u03v3Aq23", {"kind": "sciCards", "cards": [{"icon": "sun", "t": "the Sun"}]}),
    ("p3u03v3Bq03", {"kind": "sciCards", "cards": [{"icon": "cat", "t": "a cat"}]}),
    ("p3u03v3Bq05", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}]}),
    ("p3u03v3Bq18 p3u03v3Bq19 p3u03v3Bq20", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@lamp", 240, 88, 132]], "text": [["a lamp", 240, 176, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
