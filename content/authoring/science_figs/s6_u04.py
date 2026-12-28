# -*- coding: utf-8 -*-
"""Science Stage 6 Unit 4 – question pictures (Dec 2026); the shared primary rule is in sci_primary.py."""
from science_figs.sci_primary import rule_for
rule = rule_for(6, 4)
FIGS = {}
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("p6u04s2p03", {"kind": "sciCards", "cards": [{"icon": "river", "t": "a river"}]}),
    ("v2_s6u04_4_1_01 p6u04s2p07 p6u04s1p07 p6u04s1p05", {"kind": "vfig", "f": "sc6/fd623da1dc75"}),
    ("p6u04s1p04", {"kind": "sciCards", "cards": [{"icon": "caterpillar", "t": "a caterpillar"}]}),
    ("p6u04s2p04", {"kind": "sciCards", "cards": [{"icon": "bird", "t": "a big bird"}]}),
    ("p6u04s2p08", {"kind": "sciCards", "cards": [{"icon": "factory", "t": "a factory by a river"}]}),
    ("p6u04s2p09", {"kind": "vfig", "f": "sc6/d354debdacc0"}),
    ("p6u04s2a04", {"kind": "scene", "h": 230, "art": [["@plasticbottle", 240, 98, 160]], "text": [["a plastic bottle", 240, 206, 18]]}),
    ("p6u04s2p22 p6u04s2p23", {"kind": "scene", "h": 230, "art": [["@lake", 240, 98, 160]], "text": [["a lake", 240, 206, 18]]}),
    ("p6u04v3Aq09 p6u04v3Aq10 p6u04v3Aq12 p6u04v3Aq11", {"kind": "scene", "h": 230, "art": [["@pond", 240, 98, 160]], "text": [["a pond", 240, 206, 18]]}),
    ("p6u04v3Bq14", {"kind": "sciCards", "cards": [{"icon": "snake", "t": "a snake"}]}),
    ("p6u04s2p11", {"kind": "sciCards", "cards": [{"icon": "ship", "t": "an oil spill at sea"}]}),
    ("p6u04v3Bq17 p6u04v3Bq16 p6u04v3Bq18", {"kind": "scene", "h": 230, "art": [["@pond", 240, 98, 160]], "text": [["a school pond", 240, 206, 18]]}),
    ("p6u04s2p17", {"kind": "scene", "h": 230, "art": [["@eagle", 240, 98, 160]], "text": [["an eagle", 240, 206, 18]]}),
    ("p6u04s1p33", {"kind": "sciCards", "cards": [{"icon": "rabbit", "t": "herbivore"}]}),
    ("p6u04s1p34", {"kind": "sciCards", "cards": [{"icon": "fox", "t": "predator"}]}),
    ("p6u04s2p30", {"kind": "sciCards", "cards": [{"icon": "factory", "t": "pollution"}]}),
    ("p6u04s1p09 p6u04s1p18 p6u04v3Aq25 p6u04v3Bq05", {"kind": "scene", "h": 190, "arrows": [[108, 84, 134, 84, "#222"], [226, 84, 254, 84, "#222"], [348, 84, 376, 84, "#222"]], "art": [["@grass", 56, 84, 84], ["@caterpillar", 178, 84, 84], ["@frog", 300, 84, 84], ["@snake", 422, 84, 84]], "text": [["a food chain", 240, 170, 18]]}),
    ("p6u04s1p10 p6u04s2p12 p6u04s2p15", {"kind": "vfig", "f": "sc6/d4f1abe1f553"}),
    ("p6u04s1p03", {"kind": "sciCards", "cards": [{"icon": "grass", "t": "grass"}, {"icon": "rabbit", "t": "rabbit"}, {"icon": "tree", "t": "oak tree"}, {"icon": "fox", "t": "fox"}, {"icon": "seaweed", "t": "seaweed"}]}),
    ("p6u04s1p24", {"kind": "sciCards", "cards": [{"icon": "owl", "t": "owl"}, {"icon": "grass", "t": "grass"}, {"icon": "fox", "t": "fox"}, {"icon": "rabbit", "t": "rabbit"}]}),
    ("p6u04s1p14", {"kind": "sciCards", "cards": [{"icon": "grass", "t": "grass"}, {"icon": "rabbit", "t": "rabbit"}, {"icon": "fox", "t": "fox"}], "title": "in a field"}),
    ("p6u04s1p17", {"kind": "sciCards", "cards": [{"icon": "fox", "t": "fox"}, {"icon": "grass", "t": "grass"}, {"icon": "rabbit", "t": "rabbit"}]}),
    ("p6u04s2p01", {"kind": "scene", "h": 230, "art": [["@farmer", 240, 98, 160]], "text": [["a farmer", 240, 206, 18]]}),
    ("p6u04s2p02 p6u04s2p14", {"kind": "scene", "h": 230, "art": [["@pollution", 240, 98, 160]], "text": [["pollution", 240, 206, 18]]}),
    ("p6u04s2p05", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}]}),
    ("p6u04s2p18", False),
    ("p6u04v3Bq03", {"kind": "sciCards", "cards": [{"icon": "caterpillar", "t": "a caterpillar"}, {"icon": "mushroom", "t": "a mushroom"}, {"icon": "tree", "t": "an oak tree"}, {"icon": "fox", "t": "a fox"}]}),
    ("p6u04v3Bq21", {"kind": "scene", "h": 230, "art": [["@wolf", 240, 98, 160]], "text": [["a wolf", 240, 206, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
