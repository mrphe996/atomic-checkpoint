# -*- coding: utf-8 -*-
"""Science Stage 3 Unit 6 – question pictures (Dec 2026). Every picture was read against its words on 27 Dec 2026 and this list is
complete: a question that is not named here has no picture from the tool. The keyword rule of sci_primary.py does not run for this unit."""
FIGS = {}
for ids, f in [
    ("p3u06s1p03 p3u06s1p06", {"kind": "sciCards", "cards": [{"icon": "sun", "t": "the Sun"}]}),
    ("p3u06s1p04 p3u06s1p07 p3u06s1p19 p3u06s2p03 p3u06s2p06 p3u06s2p07 p3u06s2a01 p3u06s2a02 p3u06s3p07 p3u06v3Aq04 p3u06v3Aq08 p3u06v3Aq23 p3u06v3Bq04", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonfull", 240, 88, 132]], "text": [["the Moon", 240, 176, 18]]}),
    ("p3u06s1p08 p3u06s2p04", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@astronaut", 240, 88, 132]], "text": [["an astronaut", 240, 176, 18]]}),
    ("p3u06s1p10", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@ball", 240, 88, 132]], "text": [["a ball", 240, 176, 18]]}),
    ("p3u06s1p11 p3u06s1a01 p3u06s1a02 p3u06s1a03 p3u06v3Bq02", {"kind": "sciCards", "cards": [{"icon": "planet", "t": "space"}]}),
    ("p3u06s2p01", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@telescope", 240, 88, 132]], "text": [["a telescope", 240, 176, 18]]}),
    ("p3u06s2p10", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@astronaut", 240, 88, 132]], "text": [["on the Moon", 240, 176, 18]]}),
    ("p3u06s2p11 p3u06s2p19 p3u06s2p20", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"], [130, 112, 220, 40, "#FFFFFF", "#8B5A2B"]], "ovals": [[240, 34, 18, 14, "#222"], [240, 34, 15.5, 11.5, "#3B7DD8"]], "arrows": [[240, 58, 240, 100, "#8A94A6"]], "text": [["flour", 240, 133, 15], ["a marble falls into a tray of flour", 240, 174, 16]]}),
    ("p3u06s3p02 v2_s3u06_6_3_03 p3u06s3p09 p3u06s3a02 p3u06s3h02 p3u06v3Bq07", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonfull", 240, 88, 132]], "text": [["a full moon", 240, 176, 18]]}),
    ("p3u06s3p06", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@banana", 240, 88, 132]], "text": [["a banana", 240, 176, 18]]}),
    ("p3u06s3p19 p3u06v3Aq12 p3u06v3Aq13 p3u06v3Aq14 p3u06v3Aq25", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moon", 240, 88, 132]], "text": [["the Moon", 240, 176, 18]]}),
    ("p3u06s3a01", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonwancrescent", 240, 88, 132]], "text": [["the Moon tonight", 240, 176, 18]]}),
    ("p3u06v3Aq01", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@satellite", 240, 88, 132]], "text": [["photos from space", 240, 176, 18]]}),
    ("p3u06v3Aq09 p3u06v3Aq10 p3u06v3Aq11", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonfull", 90, 96, 44], ["@globe", 200, 90, 84], ["@sun", 360, 84, 150]], "text": [["the Moon", 90, 174, 15], ["the Earth", 200, 174, 15], ["the Sun", 360, 174, 15]]}),
    ("p3u06v3Aq15 p3u06v3Aq16 p3u06v3Bq05", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "light"}]}),
    ("p3u06v3Bq01", {"kind": "scene", "h": 200, "boxes": [[8, 8, 149.3, 184, "#F4F7FB", "#C9D4E3"], [165.3, 8, 149.3, 184, "#F4F7FB", "#C9D4E3"], [322.7, 8, 149.3, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@globe", 82.7, 88, 112], ["@moonfull", 240, 88, 112], ["@sun", 397.3, 88, 112]], "text": [["the Earth", 82.7, 176, 15], ["the Moon", 240, 176, 15], ["the Sun", 397.3, 176, 15]]}),
    ("p3u06v3Bq06", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonwaxcrescent", 240, 88, 132]], "text": [["the Moon", 240, 176, 18]]}),
    ("p3u06v3Bq09 p3u06v3Bq10 p3u06v3Bq11", {"kind": "scene", "h": 200, "boxes": [[8, 8, 228, 184, "#F4F7FB", "#C9D4E3"], [244, 8, 228, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@globe", 122, 88, 124], ["@moonfull", 358, 88, 124]], "text": [["the Earth", 122, 176, 17], ["the Moon", 358, 176, 17]]}),
    ("p3u06v3Bq15 p3u06v3Bq16 p3u06v3Bq17", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "ovals": [[130, 86, 60, 60, "#222"], [130, 86, 57, 57, "#B7C4D6"], [270, 106, 38, 38, "#222"], [270, 106, 35, 35, "#B7C4D6"], [370, 126, 18, 18, "#222"], [370, 126, 15, 15, "#B7C4D6"]], "text": [["three balls", 240, 174, 16]]}),
    ("p3u06v3Bq18 p3u06v3Bq19 p3u06v3Bq20", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"], [130, 112, 220, 40, "#FFFFFF", "#8B5A2B"]], "ovals": [[240, 34, 18, 14, "#222"], [240, 34, 15.5, 11.5, "#8A94A6"]], "arrows": [[240, 58, 240, 100, "#8A94A6"]], "text": [["flour", 240, 133, 15], ["a pebble falls into a tray of flour", 240, 174, 16]]}),
    ("p3u06v3Bq24", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@moonnew", 240, 88, 132]], "text": [["a new Moon", 240, 176, 18]]}),
    ("p3u06v3Bq25", {"kind": "scene", "h": 200, "boxes": [[8, 8, 464, 184, "#F4F7FB", "#C9D4E3"]], "art": [["@footprint", 240, 88, 132]], "text": [["footprints", 240, 176, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
