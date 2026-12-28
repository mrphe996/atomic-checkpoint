# -*- coding: utf-8 -*-
"""Science Stage 3 Unit 1 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p3u01s1p05", {"kind": "sciCards", "cards": [{"icon": "fish", "t": "a fish"}]}),
    ("p3u01s1p06 p3u01s1p08 p3u01s1a02 p3u01s2p01 p3u01s2p02 p3u01s2p03 v2_s3u01_1_2_02 p3u01s2p05 p3u01s2p07 p3u01s2p08 p3u01s2p09 p3u01s2p10 p3u01s2p19 p3u01s2a01 p3u01s2a03 p3u01s2h01 p3u01s3p02 p3u01s3p03 v2_s3u01_1_3_03 p3u01s3p05 p3u01s3p09 p3u01s3p11 p3u01s3p19 p3u01s3p20 p3u01s3a02 p3u01s4p02 v2_s3u01_1_4_04 p3u01s4p04 p3u01s4p07 p3u01s4p09 p3u01s4p11 p3u01s4p20 p3u01s4a01 p3u01s4a02 p3u01s4a03 p3u01v3Aq05 p3u01v3Aq06 p3u01v3Aq07 p3u01v3Aq19 p3u01v3Aq23 p3u01v3Aq25 p3u01v3Bq03 p3u01v3Bq04 p3u01v3Bq07 p3u01v3Bq08 p3u01v3Bq15 p3u01v3Bq17 p3u01v3Bq22 p3u01v3Bq23", {"kind": "sciCards", "cards": [{"icon": "plant", "t": "a plant"}]}),
    ("p3u01s1p11 p3u01v3Aq04 p3u01v3Bq09 p3u01v3Bq10 p3u01v3Bq11 p3u01v3Bq12", {"kind": "sciCards", "cards": [{"icon": "seeds", "t": "seeds"}]}),
    ("p3u01s1a01 p3u01s3a01 p3u01v3Bq25", {"kind": "sciCards", "cards": [{"icon": "tree", "t": "a tree"}]}),
    ("p3u01s2p04", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@carrot", 240, 88, 132]], "text": [["a carrot", 240, 176, 18]]}),
    ("p3u01s2p11 p3u01s3p04 p3u01s4p19 p3u01v3Aq13 p3u01v3Aq14 p3u01v3Bq05", {"kind": "sciCards", "cards": [{"icon": "leaf", "t": "a leaf"}]}),
    ("p3u01s2a02", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@broccoli", 240, 88, 132]], "text": [["broccoli", 240, 176, 18]]}),
    ("p3u01s3p07", {"kind": "sciCards", "cards": [{"icon": "flower", "t": "a flower"}]}),
    ("p3u01s3p10", {"kind": "sciCards", "cards": [{"icon": "grass", "t": "grass"}]}),
    ("p3u01s3h01", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@seedling", 240, 88, 132]], "text": [["a bean plant", 240, 176, 18]]}),
    ("p3u01s4p03", {"kind": "scene", "h": 200, "boxes": [[8, 8, 228, 184, "#F4F7FB", "#C9D4E3"], [244, 8, 228, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@wilt", 122, 88, 124], ["@potplant", 358, 88, 124]], "text": [["plant A", 122, 176, 17], ["plant B", 358, 176, 17]]}),
    ("p3u01s4p05 p3u01v3Bq02", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@cactus", 240, 88, 132]], "text": [["a cactus", 240, 176, 18]]}),
    ("p3u01s4p10 p3u01v3Aq03", {"kind": "sciCards", "cards": [{"icon": "jug", "t": "water"}]}),
    ("p3u01v3Aq01", {"kind": "sciCards", "cards": [{"icon": "leafMaple", "t": "a dry leaf"}]}),
    ("p3u01v3Aq15 p3u01v3Aq16 p3u01v3Aq17", {"kind": "scene", "h": 200, "boxes": [[8, 8, 228, 184, "#F4F7FB", "#C9D4E3"], [244, 8, 228, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@potplant", 122, 88, 124], ["@potplant", 358, 88, 124]], "text": [["plant 1", 122, 176, 17], ["plant 2", 358, 176, 17]]}),
    ("p3u01v3Aq24", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@potato", 240, 88, 132]], "text": [["a potato", 240, 176, 18]]}),
    ("p3u01v3Bq16", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "light"}]}),
    ("p3u01v3Bq18 p3u01v3Bq19 p3u01v3Bq20", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"], [205, 96, 70, 62, "#EAF4FF", "#1F2A37"], [209, 112, 62, 43, "#5FA8E8"]], "lines": [[240, 74, 240, 150, "#3FA34D", 6]], "ovals": [[240, 40, 13, 15, "#222"], [240, 40, 11, 13, "#FFFFFF"], [262, 54, 14, 13, "#222"], [262, 54, 12, 11, "#FFFFFF"], [254, 78, 13, 13, "#222"], [254, 78, 11, 11, "#FFFFFF"], [226, 78, 13, 13, "#222"], [226, 78, 11, 11, "#FFFFFF"], [218, 54, 14, 13, "#222"], [218, 54, 12, 11, "#FFFFFF"], [240, 60, 11, 11, "#222"], [240, 60, 9, 9, "#FFD54A"]], "text": [["a white flower in blue water", 240, 176, 16]]}),
]:
    for i in ids.split(): FIGS[i] = f
