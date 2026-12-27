# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 2 Human Body Systems – question pictures (Dec 2026): arm muscles, the bell-jar lung model (letters when
a part is asked for), an alveolus, the heart with lettered chambers, blood cells, the body's organs."""
from science_figs.s7_u01 import CARD, CARDS, BARS
from science_figs.s8_u01 import ART

ARM = ARMB = {"kind": "vfig", "f": "sc8/440d6ad87027"}   # the arm of the film with its two muscles named: sciArm prints words that the questions ask for
LUNG, LUNGL = {"kind": "lungmodel"}, {"kind": "lungmodel", "letters": True}
ALV, ALVL = {"kind": "sciAlveolus"}, {"kind": "sciAlveolus", "letters": True}
HEART, BODY, RBC = {"kind": "sciHeart"}, {"kind": "body"}, {"kind": "rbc"}
LIME = {"kind": "sciGasTest", "test": "limewater"}
FIGS = {}
for ids, f in [
    # 2.1 The musculoskeletal system
    ("s8u02s1r02 s8u02s1r05 v2_s8u02_2_1_01 s8u02s1p05 s8u02s1p06 s8u02s1p14 s8u02s1p16 s8u02s1a02 s8u02s1a04", ARM),
    ("s8u02s1r04 v2_s8u02_2_1_02 s8u02s1p08", ARMB) if False else ("s8u02s1r04", ARMB),
    ("s8u02s1r03", BODY), ("s8u02s1r07 s8u02s1a01", {"kind": "vfig", "f": "sc8/f14df7e9d5cd"}), ("s8u02s1r08 s8u02s1p03", CARDS(("", "hip"), ("", "knee"), ("", "shoulder"))) if False else ("s8u02s1r08", None),
    ("s8u02s1p09 s8u02s1p15", CARD("family", "From baby to old age")), ("s8u02s1p10 s8u02s1a03", ART("bones", "bones")),
    # 2.2 The respiratory system
    ("s8u02s2r02 s8u02s2r08 v2_s8u02_2_2_03 s8u02s2p05 s8u02s2a01", LUNGL), ("s8u02s2r04 s8u02s2p11", ALVL),
    ("s8u02s2r05 s8u02s2p16", CARDS(("cloudrain", "breathing"), ("flex", "respiration in cells"))) if False else ("s8u02s2r05", None),
    ("s8u02s2r06 s8u02s2r07 s8u02s2p14 s8u02s2a03", {"kind": "animalcell"}), ("s8u02s2p07 v2_s8u02_2_2_04", BARS(["oxygen in", "oxygen out"], [21, 0], 25, 5, "% of the air")) if False else ("v2_s8u02_2_2_04", ALV),
    ("s8u02s2p08", CARD("", "A mirror misted by breath")), ("s8u02s2p13", CARD("bread", "Starch in food")), ("s8u02s2p15", dict(LIME, tube="gas from the seeds")),
    ("s8u02s2a02", CARD("cloudrain", "6 litres of air a minute")) if False else ("s8u02s2a02", LUNG), ("s8u02s2a04", CARD("track", "Hard exercise")),
    ("s8u02s2h03", CARD("family", "300 people in each age group")), ("s8u02s2h05", {"kind": "balloons", "items": [{"label": "yeast + sugar", "balloon": 0.1}, {"label": "yeast, no sugar", "balloon": 0.1}]}),
    # 2.3 The circulatory system
    ("s8u02s3r04", RBC), ("s8u02s3r05 s8u02s3p02 s8u02s3p16", HEART), ("s8u02s3r06 s8u02s3p07", CARD("bacterium", "A pathogen in the blood")),
    ("s8u02s3r07 s8u02s3p10 s8u02s3p11 s8u02s3p18 s8u02s3a03 s8u02s3a05", CARD("heart", "Giving blood")), ("v2_s8u02_2_3_05 s8u02s3p23", CARD("heart", "Heart rate during exercise")),
    ("s8u02s3p06", RBC), ("s8u02s3p08", CARD("hands", "A cut on the skin")), ("s8u02s3p13", CARD("car", "Roads and traffic")),
    ("s8u02s3a01", CARD("heart", "Losing blood")), ("s8u02s3a02", {"kind": "pie", "labels": ["red blood cells 41%", "the rest"], "values": [41, 59]}), ("s8u02s3a04", CARD("mountain", "Living high in the mountains")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests
    ("s8u02v3Aq05", {"kind": "animalcell"}), ("s8u02v3Aq06", CARD("heart", "A pulse at the wrist")), ("s8u02v3Aq07", ART("plaster", "a plaster for a cut", 130)),
    ("s8u02v3Aq15 s8u02v3Aq16 s8u02v3Aq17", {"kind": "sciCards", "cards": [{"icon": "person", "t": "Ama breathes out", "d": "at rest, then after exercise"}, {"icon": "beaker", "t": "into limewater"}]}), ("s8u02v3Aq18 s8u02v3Aq19 s8u02v3Aq20", ARMB), ("s8u02v3Aq21", ALV), ("s8u02v3Aq22", LUNGL),
    ("s8u02v3Aq23", CARD("track", "A runner")), ("s8u02v3Aq24", HEART), ("s8u02v3Bq01", CARDS(("bike", "a cyclist's helmet"), ("", "a chest guard"), ("", "a back brace"))),
    ("s8u02v3Bq03", ARMB), ("s8u02v3Bq06", CARD("heart", "the heart")), ("s8u02v3Bq15 s8u02v3Bq16 s8u02v3Bq17", CARD("heart", "Resting pulse")),
    ("s8u02v3Bq18 s8u02v3Bq19 s8u02v3Bq20", LUNGL), ("s8u02v3Bq21", ART("ankle", "the ankle", 150)), ("s8u02v3Bq22", CARD("mountain", "Living high in the mountains")),
    ("s8u02v3Bq23", ALV), ("s8u02v3Bq24", ART("sprint", "a sprint")), ("s8u02v3Bq25", BODY),
]:
    for i in ids.split(): FIGS[i] = f
