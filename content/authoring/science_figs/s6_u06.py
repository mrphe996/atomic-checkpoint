# -*- coding: utf-8 -*-
"""Science Stage 6 Unit 6 – question pictures (Dec 2026); the shared primary rule is in sci_primary.py."""
from science_figs.sci_primary import rule_for
rule = rule_for(6, 6)
FIGS = {}
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("p6u06s2p02 p6u06v3Aq04", {"kind": "scene", "h": 230, "boxes": [[196, 84, 88, 82, "#BFE0FA"]], "lines": [[188, 34, 194, 168, "#222", 5], [292, 34, 286, 168, "#222", 5], [194, 168, 286, 168, "#222", 5], [196, 84, 284, 84, "#4A90D9", 3], [274, 14, 256, 84, "#E5484D", 9], [242, 86, 226, 158, "#E5484D", 9]], "text": [["a straw in water", 240, 206, 18]]}),
    ("p6u06s1a03", {"kind": "sciCards", "cards": [{"icon": "house", "t": "a dim room at night"}]}),
    ("p6u06s2p16", {"kind": "sciCards", "cards": [{"icon": "cloudrain", "t": "rain at night"}]}),
    ("p6u06v3Aq21", {"kind": "sciCards", "cards": [{"icon": "cloudrain", "t": "a shower of rain"}]}),
    ("p6u06s3p09 p6u06s3p05 p6u06s3p22 p6u06s3a04", {"kind": "sciCards", "cards": [{"icon": "planet", "t": "space"}]}),
    ("p6u06s3p17", {"kind": "scene", "h": 130, "art": [["@moonnew", 44, 50, 50], ["@moonwaxcrescent", 100, 50, 50], ["@moonfirstquarter", 156, 50, 50], ["@moonwaxgibbous", 212, 50, 50], ["@moonfull", 268, 50, 50], ["@moonwangibbous", 324, 50, 50], ["@moonlastquarter", 380, 50, 50], ["@moonwancrescent", 436, 50, 50]], "text": [["the Moon's phases", 240, 106, 18]]}),
    ("p6u06v3Bq12 p6u06v3Bq13 p6u06v3Bq14", {"kind": "scene", "h": 140, "art": [["@moonnew", 60, 58, 76], ["@moonfirstquarter", 150, 58, 76], ["@moonfull", 240, 58, 76], ["@moonlastquarter", 330, 58, 76], ["@moonnew", 420, 58, 76]], "text": [["day 1", 60, 118, 17], ["day 8", 150, 118, 17], ["day 15", 240, 118, 17], ["day 22", 330, 118, 17], ["day 29", 420, 118, 17]]}),
    ("p6u06s1p18", {"kind": "sciCards", "cards": [{"icon": "family", "t": "a crowd at a parade"}]}),
    ("p6u06v3Aq03", {"kind": "scene", "h": 230, "art": [["@mirror", 165, 98, 150], ["@mirror", 315, 98, 150]], "text": [["two mirrors", 240, 206, 18]]}),
    ("p6u06s2p07", {"kind": "sciCards", "cards": [{"icon": "bulb", "t": "light"}]}),
    ("p6u06s1r06 p6u06s1r08 p6u06s2r07 p6u06s3r08 p6u06s3p30", False),
    ("p6u06s2r06", {"kind": "sciCards", "cards": [{"icon": "magnifier", "t": "lens"}]}),
    ("p6u06s3p29", {"kind": "sciCards", "cards": [{"icon": "sun", "t": "star"}]}),
]:
    for i in ids.split(): FIGS[i] = f
