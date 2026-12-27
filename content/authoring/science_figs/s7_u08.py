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
    ("u8s2r3", LIT1("red", "an alkali")), ("u8s2p11", LIT1("red", "the solution")), ("u8s2p12", LIT2("the solution")), ("u8s2p23", LIT2("each liquid")),
    ("u8s2p09", LIT2("an alkali")),
    ("u8s2r4 u8s2p10", CARD("bottle", "Oven cleaner")), ("u8s2r5 u8s2p18", HZ("corrosive")),
    ("u8s2r8 u8s2p15", CARD("tablet", "Antacid tablets for indigestion")),
    ("u8s2p17", CARD("bug", "A bee sting")),
    ("u8s2a2", CARDS(("flask", "drain cleaner"), ("soap", "soap"))), ("u8s2a3", CARD("soap", "Shampoo, then conditioner")),
    ("u8s2a4", {"kind": "pie", "labels": ["red litmus turned blue", "did not"], "values": [18, 6]}),
    ("u8s2a5", TUBES(("window cleaner", "#2EA67A"), ("oven cleaner", "#C9D93A"))),
    # 8.3 Indicators and pH
    ("u8s3r4 u8s3p18", CARDS(("lemon", "lemon juice"), ("cup", "water"), ("soap", "soap"), ("flask", "drain cleaner"))),
    ("u8s3r5 u8s3p13 u8s3p23 u8s3a3", PH()), ("u8s3r7 u8s3p17", PH()),
    ("u8s3r6", {"kind": "sciLife", "items": [{"a": "flower", "t": "blue hydrangea"}, {"a": "flower", "t": "pink hydrangea"}]}),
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
    ("s7u08v3Bq22", {"kind": "phchart", "plain": True, "marks": [{"ph": 5, "label": "the field"}, {"ph": 6.5, "label": "best for crops"}]}), ("s7u08v3Bq21", {"kind": "phchart", "plain": True, "marks": [{"ph": 5, "label": "the field"}, {"ph": 6.5, "label": "best for crops"}]}), ("s7u08v3Bq23", PH()), ("s7u08v3Bq24", HZ("corrosive")),
    ("s7u08v3Bq25", CARD("flask", "Magnesium ribbon in dilute acid")),
]:
    for i in ids.split(): FIGS[i] = f
FIGS["u8s1r1"] = {"kind": "sciCards", "cards": [{"icon": "lemon", "t": "lemons"}, {"icon": "bottle", "t": "vinegar"}, {"icon": "stomach", "t": "stomach"}, {"icon": "cup", "t": "fizzy drink"}, {"icon": "battery", "t": "car battery"}], "cols": 5}
FIGS["u8s1p04"] = CARD("tablet", "vitamin C tablets")
FIGS["u8s1a2"] = CARD("statue", "An old marble statue in a busy city")
FIGS["u8s1p05"] = {"kind": "scene", "h": 230, "art": [["@muscle", 240, 98, 160]], "text": [["Muscles working hard", 240, 206, 18]]}
FIGS["u8s1p06"] = CARD("flask", "Nitric acid")
FIGS["u8s3r4"] = {"kind": "sciCards", "cards": [{"icon": "spoon", "t": "baking soda"}, {"icon": "battery", "t": "battery acid"}, {"icon": "flask", "t": "drain cleaner"}, {"icon": "lemon", "t": "lemon juice"}, {"icon": "beaker", "t": "pure water"}], "cols": 5}
FIGS["u8s3p18"] = {"kind": "sciCards", "cards": [{"icon": "battery", "t": "battery acid"}, {"icon": "flask", "t": "drain cleaner"}, {"icon": "milk", "t": "milk"}, {"icon": "soap", "t": "soap"}, {"icon": "bottle", "t": "vinegar"}], "cols": 5}
FIGS["u8s3p10"] = {"kind": "scene", "h": 230, "art": [["@hotdrink", 240, 98, 160]], "text": [["A cup of coffee", 240, 206, 18]]}
FIGS["u8s3p12"] = {"kind": "scene", "h": 230, "ovals": [[240, 94, 76, 64, "#5B2A6E"], [210, 100, 46, 50, "#7E3F97"], [270, 100, 46, 50, "#7E3F97"], [240, 106, 46, 50, "#9C5BB5"]], "lines": [[240, 154, 240, 66, "#EAD5F2", 4], [240, 126, 208, 96, "#EAD5F2", 3], [240, 126, 272, 96, "#EAD5F2", 3], [240, 100, 218, 76, "#EAD5F2", 3], [240, 100, 262, 76, "#EAD5F2", 3]], "text": [["Red cabbage", 240, 206, 18]], "src": "sf"}
FIGS["u8s4p14"] = {"kind": "scene", "h": 230, "art": [["@lake", 240, 98, 160]], "text": [["A lake after acid rain", 240, 206, 18]]}
FIGS["u8s4a3"] = {"kind": "scene", "h": 230, "art": [["@lake", 240, 98, 160]], "text": [["A lake of 7.5 hectares", 240, 206, 18]]}
FIGS["u8s4r7"] = CARDS(("stomach", "indigestion"), ("wheat", "acidic soil"), ("factory", "power-station gases"), ("soap", "alkaline shampoo"))
FIGS["s7u08v3Aq04"] = CARDS(("bottle", "vinegar"), ("soap", "soap"), ("lemon", "lemon juice"), ("can", "cola"))
FIGS["s7u08v3Aq18"] = {"kind": "scene", "h": 230, "boxes": [[188, 36, 104, 126, "#FFFFFF", "#222222"], [192, 82, 96, 76, "#7E3F97"]], "text": [["Red cabbage indicator", 240, 206, 18]]}
FIGS["s7u08v3Aq19"] = {"kind": "tubes", "items": [{"label": "vinegar", "colour": "#F48FB1"}, {"label": "soapy water", "colour": "#81C784"}, {"label": "lemon juice: ?", "colour": "#F3F5F8"}]}
FIGS["s7u08v3Aq20"] = {"kind": "scene", "h": 230, "boxes": [[188, 36, 104, 126, "#FFFFFF", "#222222"], [192, 82, 96, 76, "#7E3F97"]], "text": [["Red cabbage indicator", 240, 206, 18]]}
FIGS["s7u08v3Aq22"] = {"kind": "scene", "h": 230, "art": [["@lake", 240, 98, 160]], "text": [["An acidic lake", 240, 206, 18]]}
FIGS["s7u08v3Bq08"] = {"kind": "scene", "h": 230, "art": [["@bee", 240, 98, 160]], "text": [["A bee sting", 240, 206, 18]]}
FIGS["s7u08v3Bq25"] = {"kind": "scene", "h": 230, "boxes": [[176, 58, 128, 108, "#FFFFFF", "#222222"], [180, 96, 120, 66, "#E3F1FA"]], "lines": [[262, 14, 240, 74, "#8A94A6", 7]], "text": [["magnesium ribbon", 352, 34, 16], ["dilute acid", 352, 132, 16], ["Magnesium ribbon and dilute acid", 240, 206, 18]]}
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u8s2p08", {"kind": "sciCards", "cards": [{"icon": "bottle", "t": "a strong alkali"}]}),
    ("s7u08v3Aq23", {"kind": "sciCards", "cards": [{"icon": "nolabel", "t": "concentrated acid"}]}),
    ("s7u08v3Bq24", {"kind": "sciCards", "cards": [{"icon": "bottle", "t": "a clear cleaning solution", "d": "pH 13"}]}),
    ("u8s4p23", {"kind": "scene", "h": 220, "boxes": [[70, 92, 100, 76, "#D6ECFF"], [323, 154, 14, 14, "#FFFFFF", "#8A94A6"], [339, 154, 14, 14, "#FFFFFF", "#8A94A6"], [355, 154, 14, 14, "#FFFFFF", "#8A94A6"], [371, 154, 14, 14, "#FFFFFF", "#8A94A6"], [387, 154, 14, 14, "#FFFFFF", "#8A94A6"], [403, 154, 14, 14, "#FFFFFF", "#8A94A6"], [331, 140, 14, 14, "#FFFFFF", "#8A94A6"], [347, 140, 14, 14, "#FFFFFF", "#8A94A6"], [363, 140, 14, 14, "#FFFFFF", "#8A94A6"], [379, 140, 14, 14, "#FFFFFF", "#8A94A6"], [395, 140, 14, 14, "#FFFFFF", "#8A94A6"], [347, 126, 14, 14, "#FFFFFF", "#8A94A6"], [363, 126, 14, 14, "#FFFFFF", "#8A94A6"], [379, 126, 14, 14, "#FFFFFF", "#8A94A6"]], "lines": [[68, 50, 68, 168, "#0B2545", 3], [68, 168, 172, 168, "#0B2545", 3], [172, 168, 172, 50, "#0B2545", 3]], "arrows": [[196, 110, 286, 110, "#0B2545"]], "text": [["how?", 241, 84, 18], ["neutral solution", 120, 196, 16], ["dry salt crystals", 372, 196, 16]]}),
    ("s7u08v3Aq15", {"kind": "scene", "h": 226, "boxes": [[209, 84, 62, 86, "#DCEBFA"], [218, 166, 44, 12, "#DCEBFA"]], "ovals": [[240, 167, 14, 9, "#7D8797"], [240, 167, 12, 7, "#F4F1EA"], [226, 146, 5, 5, "#5B86D6"], [226, 146, 3.6, 3.6, "#FFFFFF"], [240, 132, 5, 5, "#5B86D6"], [240, 132, 3.6, 3.6, "#FFFFFF"], [254, 148, 5, 5, "#5B86D6"], [254, 148, 3.6, 3.6, "#FFFFFF"], [232, 112, 5, 5, "#5B86D6"], [232, 112, 3.6, 3.6, "#FFFFFF"], [248, 104, 5, 5, "#5B86D6"], [248, 104, 3.6, 3.6, "#FFFFFF"], [238, 152, 5, 5, "#5B86D6"], [238, 152, 3.6, 3.6, "#FFFFFF"]], "lines": [[207, 24, 207, 164, "#0B2545", 3], [273, 24, 273, 164, "#0B2545", 3], [207, 164, 218, 179, "#0B2545", 3], [218, 179, 262, 179, "#0B2545", 3], [262, 179, 273, 164, "#0B2545", 3]], "text": [["a marble chip in dilute acid", 240, 208, 18]]}),
    ("u8s3p15 u8s3a1", {"kind": "scene", "h": 230, "boxes": [[117, 110, 6, 70, "#3FA34D"], [357, 110, 6, 70, "#3FA34D"]], "ovals": [[98, 148, 20, 8, "#4CB35A"], [142, 158, 20, 8, "#4CB35A"], [120, 80, 44, 40, "#5B86D6"], [90, 72, 9, 9, "#8FB4F0"], [108, 52, 9, 9, "#8FB4F0"], [132, 52, 9, 9, "#8FB4F0"], [150, 72, 9, 9, "#8FB4F0"], [98, 94, 9, 9, "#8FB4F0"], [120, 74, 9, 9, "#8FB4F0"], [142, 94, 9, 9, "#8FB4F0"], [112, 106, 9, 9, "#8FB4F0"], [132, 108, 9, 9, "#8FB4F0"], [106, 72, 9, 9, "#8FB4F0"], [134, 70, 9, 9, "#8FB4F0"], [338, 148, 20, 8, "#4CB35A"], [382, 158, 20, 8, "#4CB35A"], [360, 80, 44, 40, "#E27AA6"], [330, 72, 9, 9, "#F7B0CC"], [348, 52, 9, 9, "#F7B0CC"], [372, 52, 9, 9, "#F7B0CC"], [390, 72, 9, 9, "#F7B0CC"], [338, 94, 9, 9, "#F7B0CC"], [360, 74, 9, 9, "#F7B0CC"], [382, 94, 9, 9, "#F7B0CC"], [352, 106, 9, 9, "#F7B0CC"], [372, 108, 9, 9, "#F7B0CC"], [346, 72, 9, 9, "#F7B0CC"], [374, 70, 9, 9, "#F7B0CC"]], "text": [["blue hydrangea", 120, 200, 16], ["pink hydrangea", 360, 200, 16]]}),
    ("s7u08v3Aq25", {"kind": "scene", "h": 230, "boxes": [[57, 110, 6, 70, "#3FA34D"], [177, 110, 6, 70, "#3FA34D"], [297, 110, 6, 70, "#3FA34D"], [417, 110, 6, 70, "#3FA34D"]], "ovals": [[38, 148, 20, 8, "#4CB35A"], [82, 158, 20, 8, "#4CB35A"], [60, 80, 44, 40, "#5B86D6"], [30, 72, 9, 9, "#8FB4F0"], [48, 52, 9, 9, "#8FB4F0"], [72, 52, 9, 9, "#8FB4F0"], [90, 72, 9, 9, "#8FB4F0"], [38, 94, 9, 9, "#8FB4F0"], [60, 74, 9, 9, "#8FB4F0"], [82, 94, 9, 9, "#8FB4F0"], [52, 106, 9, 9, "#8FB4F0"], [72, 108, 9, 9, "#8FB4F0"], [46, 72, 9, 9, "#8FB4F0"], [74, 70, 9, 9, "#8FB4F0"], [158, 148, 20, 8, "#4CB35A"], [202, 158, 20, 8, "#4CB35A"], [180, 80, 44, 40, "#E27AA6"], [150, 72, 9, 9, "#F7B0CC"], [168, 52, 9, 9, "#F7B0CC"], [192, 52, 9, 9, "#F7B0CC"], [210, 72, 9, 9, "#F7B0CC"], [158, 94, 9, 9, "#F7B0CC"], [180, 74, 9, 9, "#F7B0CC"], [202, 94, 9, 9, "#F7B0CC"], [172, 106, 9, 9, "#F7B0CC"], [192, 108, 9, 9, "#F7B0CC"], [166, 72, 9, 9, "#F7B0CC"], [194, 70, 9, 9, "#F7B0CC"], [278, 148, 20, 8, "#4CB35A"], [322, 158, 20, 8, "#4CB35A"], [300, 80, 44, 40, "#D5DBE5"], [270, 72, 9, 9, "#FFFFFF"], [288, 52, 9, 9, "#FFFFFF"], [312, 52, 9, 9, "#FFFFFF"], [330, 72, 9, 9, "#FFFFFF"], [278, 94, 9, 9, "#FFFFFF"], [300, 74, 9, 9, "#FFFFFF"], [322, 94, 9, 9, "#FFFFFF"], [292, 106, 9, 9, "#FFFFFF"], [312, 108, 9, 9, "#FFFFFF"], [286, 72, 9, 9, "#FFFFFF"], [314, 70, 9, 9, "#FFFFFF"], [398, 148, 20, 8, "#4CB35A"], [442, 158, 20, 8, "#4CB35A"], [420, 80, 44, 40, "#D5DBE5"], [390, 72, 9, 9, "#FFFFFF"], [408, 52, 9, 9, "#FFFFFF"], [432, 52, 9, 9, "#FFFFFF"], [450, 72, 9, 9, "#FFFFFF"], [398, 94, 9, 9, "#FFFFFF"], [420, 74, 9, 9, "#FFFFFF"], [442, 94, 9, 9, "#FFFFFF"], [412, 106, 9, 9, "#FFFFFF"], [432, 108, 9, 9, "#FFFFFF"], [406, 72, 9, 9, "#FFFFFF"], [434, 70, 9, 9, "#FFFFFF"]], "text": [["variety 1", 60, 200, 15], ["pH 5", 60, 220, 15], ["variety 1", 180, 200, 15], ["pH 7", 180, 220, 15], ["variety 2", 300, 200, 15], ["pH 5", 300, 220, 15], ["variety 2", 420, 200, 15], ["pH 7", 420, 220, 15]]}),
    ("u8s1p13", {"kind": "scene", "h": 300, "boxes": [[22, 166, 196, 95, "#EAF4FF"], [102, 40, 36, 122, "#4F7FD9", "#0B2545"], [102, 160, 36, 70, "#FFFFFF", "#0B2545"], [262, 166, 196, 95, "#EAF4FF"], [342, 40, 36, 122, "#E0574F", "#0B2545"], [342, 160, 36, 70, "#FFFFFF", "#0B2545"]], "lines": [[20, 146, 20, 262, "#6B7A90", 4], [20, 262, 220, 262, "#6B7A90", 4], [220, 262, 220, 146, "#6B7A90", 4], [260, 146, 260, 262, "#6B7A90", 4], [260, 262, 460, 262, "#6B7A90", 4], [460, 262, 460, 146, "#6B7A90", 4]], "text": [["blue litmus", 120, 22, 17], ["an acid", 120, 284, 17], ["?", 120, 196, 24], ["red litmus", 360, 22, 17], ["an acid", 360, 284, 17], ["?", 360, 196, 24]]}),
    ("u8s2p12", {"kind": "scene", "h": 300, "boxes": [[22, 166, 196, 95, "#EAF4FF"], [102, 40, 36, 122, "#4F7FD9", "#0B2545"], [102, 160, 36, 70, "#FFFFFF", "#0B2545"], [262, 166, 196, 95, "#EAF4FF"], [342, 40, 36, 122, "#E0574F", "#0B2545"], [342, 160, 36, 70, "#FFFFFF", "#0B2545"]], "lines": [[20, 146, 20, 262, "#6B7A90", 4], [20, 262, 220, 262, "#6B7A90", 4], [220, 262, 220, 146, "#6B7A90", 4], [260, 146, 260, 262, "#6B7A90", 4], [260, 262, 460, 262, "#6B7A90", 4], [460, 262, 460, 146, "#6B7A90", 4]], "text": [["blue litmus", 120, 22, 17], ["the solution", 120, 284, 17], ["?", 120, 196, 24], ["red litmus", 360, 22, 17], ["the solution", 360, 284, 17], ["?", 360, 196, 24]]}),
    ("u8s2a1 u8s2p23", {"kind": "scene", "h": 300, "boxes": [[22, 166, 196, 95, "#EAF4FF"], [102, 40, 36, 122, "#4F7FD9", "#0B2545"], [102, 160, 36, 70, "#FFFFFF", "#0B2545"], [262, 166, 196, 95, "#EAF4FF"], [342, 40, 36, 122, "#E0574F", "#0B2545"], [342, 160, 36, 70, "#FFFFFF", "#0B2545"]], "lines": [[20, 146, 20, 262, "#6B7A90", 4], [20, 262, 220, 262, "#6B7A90", 4], [220, 262, 220, 146, "#6B7A90", 4], [260, 146, 260, 262, "#6B7A90", 4], [260, 262, 460, 262, "#6B7A90", 4], [460, 262, 460, 146, "#6B7A90", 4]], "text": [["blue litmus", 120, 22, 17], ["each liquid", 120, 284, 17], ["?", 120, 196, 24], ["red litmus", 360, 22, 17], ["each liquid", 360, 284, 17], ["?", 360, 196, 24]]}),
    ("u8s2p09", {"kind": "scene", "h": 300, "boxes": [[22, 166, 196, 95, "#EAF4FF"], [102, 40, 36, 122, "#4F7FD9", "#0B2545"], [102, 160, 36, 70, "#FFFFFF", "#0B2545"], [262, 166, 196, 95, "#EAF4FF"], [342, 40, 36, 122, "#E0574F", "#0B2545"], [342, 160, 36, 70, "#FFFFFF", "#0B2545"]], "lines": [[20, 146, 20, 262, "#6B7A90", 4], [20, 262, 220, 262, "#6B7A90", 4], [220, 262, 220, 146, "#6B7A90", 4], [260, 146, 260, 262, "#6B7A90", 4], [260, 262, 460, 262, "#6B7A90", 4], [460, 262, 460, 146, "#6B7A90", 4]], "text": [["blue litmus", 120, 22, 17], ["an alkali", 120, 284, 17], ["?", 120, 196, 24], ["red litmus", 360, 22, 17], ["an alkali", 360, 284, 17], ["?", 360, 196, 24]]}),
    ("s7u08v3Bq04", {"kind": "scene", "h": 300, "boxes": [[22, 166, 196, 95, "#EAF4FF"], [102, 40, 36, 122, "#E0574F", "#0B2545"], [102, 160, 36, 70, "#4F7FD9", "#0B2545"], [262, 166, 196, 95, "#EAF4FF"], [342, 40, 36, 122, "#4F7FD9", "#0B2545"], [342, 160, 36, 70, "#4F7FD9", "#0B2545"]], "lines": [[20, 146, 20, 262, "#6B7A90", 4], [20, 262, 220, 262, "#6B7A90", 4], [220, 262, 220, 146, "#6B7A90", 4], [260, 146, 260, 262, "#6B7A90", 4], [260, 262, 460, 262, "#6B7A90", 4], [460, 262, 460, 146, "#6B7A90", 4]], "text": [["red litmus", 120, 22, 17], ["the liquid", 120, 284, 17], ["blue litmus", 360, 22, 17], ["the liquid", 360, 284, 17]]}),
]:
    for i in ids.split(): FIGS[i] = f
