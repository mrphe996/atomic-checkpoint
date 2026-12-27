# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 11 Magnetism – question pictures (Dec 2026): a bar magnet (field lines only where the strongest place is
not the answer), a plotting compass, the electromagnet set-up for the paper-clip investigations, the graph s2a03 refers to,
and the devices (MRI scanner, loudspeaker, maglev train, door lock, scrapyard)."""
from science_figs.s7_u01 import CARD, CARDS
from science_figs.s7_u04 import ONE
from science_figs.s8_u01 import ART, SCENE

BAR, COMPASS, EM = {"kind": "barmagnet"}, {"kind": "barmagnet", "compass": True}, {"kind": "electromagnet"}
EARTH = CARD("globe", "The Earth")
MAGLEV = SCENE([], [["a maglev train", 240, 194, 18]], 214, ovals=[[318, 94, 62, 30, "#222"], [318, 94, 59, 27, "#E8EDF3"], [310, 94, 58, 28.5, "#E8EDF3"]],   # no wheels, no rails
               boxes=[[40, 116, 400, 14, "#9AA8B8", "#222"], [96, 130, 16, 36, "#9AA8B8", "#222"], [232, 130, 16, 36, "#9AA8B8", "#222"], [368, 130, 16, 36, "#9AA8B8", "#222"], [96, 64, 224, 60, "#E8EDF3", "#222"]]
               + [[x, 78, 26, 18, "#7FB3E8", "#222"] for x in (112, 150, 188, 226)])
CRANE = SCENE([["@truck", 236, 188, 116]], [["an electromagnet on a scrapyard crane", 240, 250, 18]], 266, lines=[[214, 34, 214, 84, "#222", 4]],
              boxes=[[60, 26, 16, 190, "#F3BF69", "#222"], [44, 18, 216, 16, "#F3BF69", "#222"], [168, 84, 92, 18, "#6B7A90", "#222"], [176, 102, 34, 18, "#B5651D", "#222"], [206, 102, 44, 26, "#9AA8B8", "#222"], [30, 216, 80, 12, "#6B7A90", "#222"]])
SPEAKER = SCENE([], [["a loudspeaker", 240, 206, 18]], 226, boxes=[[184, 18, 112, 158, "#4A5568", "#222"]],
                ovals=[[240, 122, 42, 42, "#222"], [240, 122, 38, 38, "#B0BEC5"], [240, 122, 14, 14, "#222"], [240, 50, 20, 20, "#222"], [240, 50, 17, 17, "#B0BEC5"], [240, 50, 6, 6, "#222"]])
MRI = SCENE([], [["an MRI scanner", 240, 206, 18]], 226, ovals=[[240, 92, 84, 84, "#222"], [240, 92, 80, 80, "#E8EDF3"], [240, 92, 48, 48, "#222"], [240, 92, 44, 44, "#33415C"]],
            lines=[[110, 122, 370, 122, "#222", 18], [112, 122, 368, 122, "#7FB3E8", 12], [130, 130, 130, 176, "#222", 6], [350, 130, 350, 176, "#222", 6]])
SCRAP = SCENE([], [["iron and copper scraps", 240, 176, 18]], 196, boxes=[[120, 84, 58, 30, "#9AA8B8", "#222"], [168, 54, 44, 34, "#C46A3A", "#222"], [186, 98, 70, 26, "#9AA8B8", "#222"], [232, 48, 30, 44, "#9AA8B8", "#222"], [262, 92, 46, 32, "#C46A3A", "#222"], [300, 60, 62, 26, "#C46A3A", "#222"]])
TRAINS = SCENE([["@train", 104, 98, 150], ["@train", 376, 98, 150, "flip"]], [["N", 179, 117, 18], ["N", 301, 117, 18], ["two toy trains with magnets", 240, 206, 18]], 226, boxes=[[164, 104, 30, 24, "#FF9A9A", "#222"], [286, 104, 30, 24, "#FF9A9A", "#222"]])
MARS = SCENE([], [["Mars", 240, 206, 18]], 226, ovals=[[240, 96, 72, 72, "#222"], [240, 96, 69, 69, "#C1440E"], [216, 76, 14, 8, "#9B3410"], [268, 110, 18, 10, "#9B3410"], [232, 130, 10, 6, "#9B3410"], [240, 32, 24, 6, "#fff"]])
CANS, LOCK = CARDS(("can", "a steel can"), ("can", "an aluminium can")), CARD("padlock", "A magnetic door lock")
# s2a03 'From the graph': 28 turns lies between two points, so the line has to be read
CLIPS = {"kind": "linegraph", "x": {"min": 0, "max": 56, "step": 7, "label": "Number of turns"}, "y": {"min": 0, "max": 16, "step": 2, "label": "Paper clips picked up"},
         "series": [{"pts": [[7, 1], [21, 5], [35, 9], [49, 13]]}]}
FIGS = {}
for ids, f in [
    # 11.1 Magnets and magnetic fields
    ("s8u11s1r03 s8u11s1r07", BAR), ("s8u11s1r04 s8u11s1p13 s8u11s1a05 s8u11v1k7q s8u11v3Aq23 s8u11v3Bq05 s8u11v3Bq22", EARTH), ("s8u11s1r08", CARD("map", "A map with north marked")),
    ("s8u11s1p06", CARD("hammer", "Hammering a magnet")), ("s8u11s1p14 s8u11v3Aq25", ONE("bird", "a migrating bird")), ("s8u11s1p15 s8u11s1a02", MAGLEV),
    ("s8u11s1a01 s8u11v3Aq15 s8u11v3Aq16 s8u11v3Aq17", COMPASS), ("s8u11v3Aq02", TRAINS), ("s8u11v3Aq05", MARS),
    # 11.2 Electromagnets
    ("s8u11s2r01 s8u11s2r05 s8u11s2r06 s8u11s2r07 s8u11s2r08 v2_s8u11_11_2_02 s8u11s2p06 s8u11s2p09 s8u11s2p10 s8u11s2p11 s8u11s2p14 s8u11s2p12 s8u11s2p13", EM),
    ("s8u11s2a01 s8u11s2a02 s8u11s2a04 s8u11s2h01 s8u11s2h02 s8u11s2h03f s8u11r21 s8u11v2k5q s8u11v2k6q s8u11v2k7q s8u11v3k6q", EM), ("s8u11s2a03", CLIPS),
    ("s8u11v3Aq09 s8u11v3Aq10 s8u11v3Aq11 s8u11v3Aq12 s8u11v3Aq18 s8u11v3Aq19 s8u11v3Aq20 s8u11v3Bq15 s8u11v3Bq16 s8u11v3Bq17 s8u11v3Bq18 s8u11v3Bq24", EM),
    # 11.3 Uses of electromagnets
    ("s8u11s3r02 s8u11v3k7q v2_s8u11_11_3_03", CRANE), ("s8u11v3k1q s8u11s3a04 s8u11s3p02", SPEAKER),
    ("s8u11s3r03", SCENE([["@door", 150, 98, 140], ["@idcard", 330, 98, 130]], [["a security door", 150, 206, 18], ["a card", 330, 206, 18]])),
    ("s8u11v3Aq21", {"kind": "row", "h": 230, "items": [BAR, EM], "caps": ["A permanent magnet", "An electromagnet"]}),
    ("s8u11s3r04 s8u11s3r08 s8u11v3Bq21", CANS), ("s8u11s3p05", CARD("bin", "Mixed waste")), ("s8u11s3a03", SCRAP), ("s8u11v3Aq24 s8u11s3r05 s8u11v3k3q s8u11s3p06 s8u11s3p07 s8u11s3p08 s8u11s3a01 s8u11v3Bq23", MRI),
    ("s8u11s3r06 s8u11s3p12", CARD("factory", "A power station")), ("s8u11s3p03", CARD("laptop", "A computer")), ("s8u11s3p21", ART("bell", "an electric doorbell", 140)),
    ("s8u11s3p10", MAGLEV), ("s8u11s3p11 s8u11r31 s8u11v3k5q", LOCK),
    ("s8u11s1p02 s8u11s1p03 s8u11s1p17 s8u11v1k3q", BAR), ("s8u11s1r06", EM), ("s8u11s3p09", ART("bell", "an electric bell", 140)),
    ("s8u11s3p01", CARD("car", "An electric car")), ("s8u11s3p14", CRANE),
]:
    for i in ids.split(): FIGS[i] = f
