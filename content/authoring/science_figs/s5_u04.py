# -*- coding: utf-8 -*-
"""Science Stage 5 Unit 4 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p5u04s1r06", {"kind": "sciCards", "cards": [{"icon": "stomach", "t": "stomach"}]}),
    ("p5u04s1r07", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@gutsmall", 240, 88, 132]], "text": [["small intestine", 240, 176, 18]]}),
    ("p5u04s1r08", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@nutrient", 240, 88, 132]], "text": [["nutrients", 240, 176, 18]]}),
    ("p5u04s1p03 p5u04s1p04 p5u04s1p05 p5u04s1p07 p5u04s1p14 p5u04s1p18 p5u04s1p19 p5u04s1r05 p5u04s1a03 p5u04s1a04 p5u04s1h01 p5u04v3Aq01 p5u04v3Aq02 p5u04v3Aq19 p5u04v3Aq20 p5u04v3Bq24", {"kind": "sciCards", "cards": [{"icon": "stomach", "t": "digestion"}]}),
    ("p5u04s1p06 p5u04s2p01 p5u04s2p03 p5u04s2p04 p5u04s2p05 p5u04s2p07 p5u04s2p08 p5u04s2p09 p5u04s2p10 p5u04s2p14 p5u04s2p18 p5u04s2a03 p5u04s2a04 p5u04v3Aq03 p5u04v3Aq06 p5u04v3Bq17", {"kind": "sciCards", "cards": [{"icon": "plate", "t": "a healthy meal"}]}),
    ("p5u04s1p09 p5u04s1p10 p5u04s1p11 p5u04v3Aq04 p5u04v3Aq05 p5u04v3Aq08 p5u04v3Bq03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@teeth", 240, 88, 132]], "text": [["teeth", 240, 176, 18]]}),
    ("p5u04s1p12", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@dog", 240, 88, 132]], "text": [["a dog", 240, 176, 18]]}),
    ("p5u04s1p13", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@tooth", 240, 88, 132]], "text": [["a tooth", 240, 176, 18]]}),
    ("p5u04s1p27", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@gutoesophagus", 240, 88, 132]], "text": [["oesophagus", 240, 176, 18]]}),
    ("p5u04s1p28", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@gutlarge", 240, 88, 132]], "text": [["large intestine", 240, 176, 18]]}),
    ("p5u04s1p29", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@tooth", 240, 88, 132]], "text": [["molars", 240, 176, 18]]}),
    ("p5u04s2r05", {"kind": "sciCards", "cards": [{"icon": "plate", "t": "balanced diet"}]}),
    ("p5u04s2r07", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "proteins"}]}),
    ("p5u04s2r08", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@orange", 240, 88, 132]], "text": [["vitamins", 240, 176, 18]]}),
    ("p5u04s2p06 p5u04v3Bq02", {"kind": "sciCards", "cards": [{"icon": "jug", "t": "water"}]}),
    ("p5u04s2p12 p5u04v3Bq25", {"kind": "sciCards", "cards": [{"icon": "track", "t": "exercise"}]}),
    ("p5u04s2p13 p5u04v3Bq05", {"kind": "sciCards", "cards": [{"icon": "apple", "t": "fruit"}]}),
    ("p5u04s2p26", {"kind": "sciCards", "cards": [{"icon": "milk", "t": "dairy"}]}),
    ("p5u04s2r06", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@carbohydrate", 240, 88, 132]], "text": [["carbohydrates", 240, 176, 18]]}),
    ("p5u04s2h01", {"kind": "sciCards", "cards": [{"icon": "can", "t": "a tin of beans"}]}),
    ("p5u04v3Aq07 p5u04v3Bq22", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@bread", 240, 88, 132]], "text": [["bread", 240, 176, 18]]}),
    ("p5u04v3Aq09 p5u04v3Aq10 p5u04v3Aq11 p5u04v3Aq12", {"kind": "sciCards", "cards": [{"icon": "report", "t": "a food diary"}]}),
    ("p5u04v3Aq15 p5u04v3Aq16 p5u04v3Aq17 p5u04v3Aq18", {"kind": "sciCards", "cards": [{"icon": "egg", "t": "an egg"}, {"icon": "cup", "t": "a drink"}]}),
    ("p5u04v3Aq23", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@lion", 240, 88, 132]], "text": [["a lion", 240, 176, 18]]}),
    ("p5u04v3Bq06", {"kind": "sciCards", "cards": [{"icon": "person", "t": "the body"}]}),
    ("p5u04v3Bq07", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}]}),
    ("p5u04v3Bq09 p5u04v3Bq10 p5u04v3Bq11 p5u04v3Bq12", {"kind": "sciCards", "cards": [{"icon": "wheat", "t": "cereal"}, {"icon": "milk", "t": "milk"}]}),
    ("p5u04v3Bq19 p5u04v3Bq20", {"kind": "sciCards", "cards": [{"icon": "cup", "t": "a drink"}]}),
    ("p5u04v3Bq23", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@cow", 240, 88, 132]], "text": [["a cow", 240, 176, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
