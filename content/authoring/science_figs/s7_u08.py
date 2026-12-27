# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 8 Acids and Alkalis – question pictures (Dec 2026).
Litmus papers and indicator tubes show the colour BEFORE ('?' after) when the question asks for the change; the pH chart is
'plain' (no 'acid / neutral / alkali' words) and is left out where its colours would give the answer."""
from science_figs.s7_u01 import CARD, CARDS, HZ

LIT2 = lambda liquid: {"kind": "sciLitmus", "strips": [{"from": "blue", "to": "?"}, {"from": "red", "to": "?"}], "liquid": liquid}
LIT1 = lambda frm, liquid: {"kind": "sciLitmus", "strips": [{"from": frm, "to": "?"}], "liquid": liquid}
LIME = {"kind": "sciGasTest", "test": "limewater"}
SPLINT = {"kind": "sciGasTest", "test": "splint"}
BUR = {"kind": "sciBurette", "reading": "alkali"}
PH = lambda *m: {"kind": "phchart", "plain": True, "marks": [{"ph": p, "label": t} for p, t in m]}
HOUSE = CARDS(("lemon", "lemon juice"), ("bottle", "vinegar"), ("soap", "soap"), ("flask", "oven cleaner"))
TUBES = lambda *items: {"kind": "tubes", "items": [{"label": t, "colour": c} for t, c in items]}
CLEAR = "#EAF4FF"

FIGS = {}
for ids, f in [
    # 8.1 What are acids?
    ("u8s1r1 u8s1p04 v2_s7u08_8_1_01", CARDS(("lemon", "lemons"), ("bottle", "vinegar"), ("pill", "vitamin C tablets"), ("flex", "muscles"))),
    ("u8s1r2 u8s1r6 u8s1p10 u8s1p17", HZ("corrosive")), ("u8s1p08", HZ("corrosive")),
    ("u8s1r4 u8s1a1 u8s1p23", CARD("flask", "Marble chips fizzing in acid")),
    ("u8s1r5 u8s1a3", CARD("flask", "Magnesium ribbon in dilute acid")),
    ("u8s1r8", {"kind": "sciGasTest", "test": "limewater", "milky": True}),
    ("u8s1p18", SPLINT), ("u8s1p16", CARDS(("flask", "limewater"), ("flame", "lighted splint"), ("flame", "glowing splint"))),
    ("u8s1r7 u8s1a2 u8s1p15", CARD("factory", "Acid rain from burning fossil fuels")),
    ("u8s1p02", LIT1("blue", "an acid")), ("u8s1p13", LIT2("an acid")),
    ("u8s1p05", CARD("flex", "Muscles working hard")), ("u8s1p06", CARD("wheat", "Fertiliser for crops")),
    ("u8s1p07 u8s1a5", CARD("cloudrain", "Rainwater")), ("u8s1p09", CARD("battery", "A car battery")),
    ("u8s1p12 u8s1a4", CARD("stomach", "The stomach makes acid")),
    ("u8s1p14", BUR),
    # 8.2 What are alkalis?
    ("u8s2r1 u8s2p06", BUR), ("u8s2r2 u8s2p16 v2_s7u08_8_2_02", HOUSE),
    ("u8s2r3", LIT1("red", "an alkali")), ("u8s2p11", LIT1("red", "the solution")), ("u8s2p12", LIT2("the solution")), ("u8s2p23 u8s2a1", LIT2("each liquid")),
    ("u8s2p09", LIT2("an alkali")),
    ("u8s2r4 u8s2p10", CARD("bottle", "Oven cleaner")), ("u8s2r5 u8s2p08 u8s2p18", HZ("corrosive")),
    ("u8s2r8 u8s2p15", CARD("tablet", "Antacid tablets for indigestion")),
    ("u8s2p17", CARD("bug", "A bee sting")),
    ("u8s2a2", CARDS(("flask", "drain cleaner"), ("soap", "soap"))), ("u8s2a3", CARD("soap", "Shampoo, then conditioner")),
    ("u8s2a4", {"kind": "pie", "labels": ["red litmus turned blue", "did not"], "values": [18, 6]}),
    ("u8s2a5", TUBES(("window cleaner", "#2EA67A"), ("oven cleaner", "#C9D93A"))),
    # 8.3 Indicators and pH
    ("u8s3r4 u8s3p18", CARDS(("lemon", "lemon juice"), ("cup", "water"), ("soap", "soap"), ("flask", "drain cleaner"))),
    ("u8s3r5 u8s3p13 u8s3p23 u8s3a3", PH()), ("u8s3r7 u8s3p17", PH()),
    ("u8s3r6 u8s3p15 u8s3a1", {"kind": "sciLife", "items": [{"a": "flower", "t": "blue hydrangea"}, {"a": "flower", "t": "pink hydrangea"}]}),
    ("u8s3r8", CARD("scanner", "A hospital MRI scanner")),
    ("u8s3p08", CARDS(("person", "stomach acid"), ("lemon", "lemon juice"), ("cup", "water"), ("soap", "soap"))),
    ("u8s3p09", CARDS(("cup", "milk"), ("cup", "water"), ("soap", "soap"), ("flask", "drain cleaner"))),
    ("u8s3p10", CARD("cup", "A cup of coffee")),
    ("u8s3p12", CARD("leaf", "Red cabbage leaves")),
    ("u8s3p14", PH((3, "start"), (7, "end"))), ("u8s3a2", PH((2, "acid 1"), (5, "acid 2"))), ("u8s3a4", PH((3, "pH 3"), (6, "pH 6"))),
    ("u8s3p16", CARD("scanner", "An MRI scan")),
    # 8.4 Neutralisation
    ("u8s4r1 u8s4r4 u8s4r6 u8s4p06 u8s4p10 u8s4p15 u8s4a1", BUR),
    ("u8s4r5 u8s4p14 u8s4a3", CARD("factory", "A power station chimney")),
    ("u8s4r7", CARDS(("stomach", "indigestion"), ("wheat", "acidic soil"), ("bug", "a bee sting"))),
    ("u8s4p03 u8s4a2", CARD("stomach", "Indigestion")), ("u8s4p05 u8s4p11", CARD("wheat", "A farmer's field")),
    ("v2_s7u08_8_4_04", BUR), ("v2_s7u08_8_4_05", CARD("bug", "A bee sting")),
    ("u8s4p09", CARD("soap", "Shampoo")),
    ("u8s4p12", CARD("tablet", "Antacid with a carbonate")),
    ("u8s4p16", BUR), ("u8s4p23", {"kind": "evaporation"}),
    ("u8s4a4", {"kind": "linegraph", "x": {"min": 0, "max": 30, "step": 5, "label": "Alkali added (cm³)"}, "y": {"min": 0, "max": 14, "step": 2, "label": "pH"},
                "series": [{"pts": [[0, 1], [5, 1.5], [10, 3], [15, 7], [20, 11], [25, 12], [30, 12.5]]}]}),
]:
    for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u08v3Aq01", CARD("lemon", "Lemons")), ("s7u08v3Aq02", LIT1("blue", "an acid")), ("s7u08v3Aq03", CARD("flask", "Magnesium in acid")),
    ("s7u08v3Aq04", HOUSE), ("s7u08v3Aq06", PH((7, "pH 7"))), ("s7u08v3Aq07", CARD("leaf", "A vegetable indicator")),
    ("s7u08v3Aq08", BUR), ("s7u08v3Aq15", LIME), ("s7u08v3Aq16 s7u08v3Aq17", CARD("flask", "A marble chip fizzing in acid")),
    ("s7u08v3Aq18 s7u08v3Aq19 s7u08v3Aq20", CARD("leaf", "Red cabbage indicator")),
    ("s7u08v3Aq21", CARD("tablet", "An antacid tablet")), ("s7u08v3Aq22", CARD("cloudrain", "An acidic lake")),
    ("s7u08v3Aq23", HZ("corrosive")), ("s7u08v3Aq24", CARD("bottle", "Oven cleaner")),
    ("s7u08v3Aq25", {"kind": "sciLife", "items": [{"a": "flower", "t": "blue hydrangea"}, {"a": "flower", "t": "pink hydrangea"}]}),
    ("s7u08v3Bq01", CARD("bottle", "Vinegar")), ("s7u08v3Bq02", {"kind": "sciGasTest", "test": "splint", "pop": True}),
    ("s7u08v3Bq04", {"kind": "sciLitmus", "strips": [{"from": "red", "to": "blue"}, {"from": "blue"}], "liquid": "the liquid"}),
    ("s7u08v3Bq06", PH((1, "pH 1"))), ("s7u08v3Bq08", CARD("bug", "A bee sting")),
    ("s7u08v3Bq15 s7u08v3Bq16 s7u08v3Bq17", dict(BUR, reading="acid", flask="tablet in water")), ("s7u08v3Bq18", LIME), ("s7u08v3Bq19", SPLINT), ("s7u08v3Bq20", LIME),
    ("s7u08v3Bq21 s7u08v3Bq22", PH((5, "the field"), (6, ""), (7, ""))), ("s7u08v3Bq23", PH()), ("s7u08v3Bq24", HZ("corrosive")),
    ("s7u08v3Bq25", CARD("flask", "Magnesium ribbon in dilute acid")),
]:
    for i in ids.split(): FIGS[i] = f
