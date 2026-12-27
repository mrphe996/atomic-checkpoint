# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 1 Diet and Growth – question pictures (Dec 2026): the foods, drinks and habits the question names.
A food is not drawn when it is the answer; food test colours are not drawn when they are asked for."""
from science_figs.s7_u01 import CARD, CARDS, BARS

FOODS = CARDS(("rice", "rice"), ("meat", "chicken"), ("oil", "olive oil"), ("strawberry", "strawberries"))
PLATE = CARD("plate", "A meal on a plate")
# drawings of the house set (art*.js) with their words: SCENE([["@name", x, y, size]], [[words, x, y, size]]); ART = one drawing
SCENE = lambda art, text, h=230, **k: dict({"kind": "scene", "h": h, "text": text}, **({"art": art} if art else {}), **k)
ART = lambda name, words, size=160: SCENE([["@" + name, 240, 98, size]], [[words, 240, 206, 18]])
TUBES = lambda *t: {"kind": "tubes", "items": [{"label": x} for x in t]}
FIGS = {}
for ids, f in [
    # 1.1 Nutrients in food
    ("s8u01s1r01 s8u01s1p16", CARDS(("bread", "bread"), ("meat", "chicken"), ("oil", "cooking oil"), ("strawberry", "fruit"))),
    ("s8u01s1r03 s8u01s1p04 s8u01s1a01", CARDS(("oil", "fat"), ("bread", "carbohydrate"))), ("s8u01s1r04", CARDS(("carrot", "vitamin A"), ("strawberry", "vitamin C"), ("sun", "vitamin D"), ("milk", "calcium"))),
    ("s8u01s1r06", CARD("bread", "Wholemeal bread")), ("s8u01s1r07 s8u01s1p13", {"kind": "rbc"}), ("s8u01s1r08 s8u01s1p17", ART("starve", "no food for a long time")),
    ("s8u01s1p03", CARD("cake", "Sweet food")), ("v2_s8u01_1_1_01", CARD("bread", "Bread and a drop of iodine")), ("s8u01s1p05", CARD("beans", "Peas and beans")),
    ("s8u01s1p07", CARD("oil", "Fats and oils")), ("s8u01s1p09", CARD("carrot", "Carrots")),
    ("s8u01s1p11", CARD("person", "Outdoors in the sunshine")) if False else ("s8u01s1p11", None), ("s8u01s1p14 s8u01s1p18", CARD("jug", "A jug of water")),
    ("s8u01s1p21 s8u01s1p22", TUBES("A", "B", "C")), ("s8u01s1p23", CARDS(("oil", "fat 5 g"), ("bread", "carbohydrate 20 g"))),
    ("s8u01s1a02", CARDS(("oil", "fat 12 g"), ("bread", "carbohydrate 20 g"))), ("s8u01s1a03", CARD("pill", "Vitamin tablets")), ("s8u01s1a04", CARDS(("beans", "beans"), ("leaf", "spinach"), ("cup", "orange juice"))),
    ("s8u01s1h01", SCENE([["@rice", 90, 88, 120], ["@sweets", 240, 88, 120], ["@chips", 390, 88, 120]], [["white rice", 90, 180, 18], ["sweets", 240, 180, 18], ["fried snacks", 390, 180, 18]], 210)),
    # 1.2 A balanced diet
    ("s8u01s2r01 s8u01s2p09 s8u01s2p15", BARS(["energy in", "energy used"], [8500, 9300], 10000, 2000, "kJ per day")) if False else ("s8u01s2p15", BARS(["energy eaten", "energy used"], [8500, 9300], 10000, 2000, "kJ per day")),
    ("s8u01s2r04", CARDS(("person", "a teenager"), ("person", "an older adult"))), ("s8u01s2r07", CARD("heart", "Health and weight")),
    ("s8u01s2r08 v2_s8u01_1_2_04 s8u01s2a01", CARDS(("track", "plays sport every day"), ("laptop", "sits at a desk"))),
    ("s8u01s2p02", CARD("can", "A can of food")), ("s8u01s2p04", CARDS(("jug", "water"), ("bottle", "fizzy drink"), ("milk", "juice"))),
    ("s8u01s2p05", CARD("bread", "Wholegrain bread")), ("v2_s8u01_1_2_03", CARDS(("rice", "rice"), ("bread", "bread"))),
    ("s8u01s2p06", CARDS(("oil", "olive oil"), ("pan", "reused frying fat"))), ("s8u01s2p10", CARD("milk", "Calcium")),
    ("s8u01s2p12", CARDS(("rice", "brown rice"), ("LIFEfish", "fish"), ("carrot", "vegetables"))) if False else ("s8u01s2p12", PLATE),
    ("s8u01s2p16 s8u01s2a03 s8u01s2r05", CARD("plate", "What we eat")), ("s8u01s2a02 s8u01s2a05", SCENE([], [["Nutrition", 240, 38, 16], ["energy", 240, 66, 14], ["fat", 240, 90, 14], ["carbohydrate", 240, 114, 14], ["protein", 240, 138, 14], ["a food label", 240, 192, 18]], 214,
        boxes=[[160, 16, 160, 142, "#fff", "#222"]], lines=[[162, 53, 318, 53, "#222", 3], [170, 78, 310, 78, "#9AA8B8", 1.5], [170, 102, 310, 102, "#9AA8B8", 1.5], [170, 126, 310, 126, "#9AA8B8", 1.5]])),
    ("s8u01s2h02", ART("swim", "swims every evening")),
    # 1.3 Healthy and unhealthy habits
    ("s8u01s3r02 s8u01s3p08 s8u01s3p09 s8u01s3p10 s8u01s3a02", CARD("cigarette", "Tobacco smoke")), ("v2_s8u01_1_3_06 s8u01s3r08", CARD("cigarette", "Smoking")),
    ("s8u01s3r04 s8u01s3p04 s8u01s3p17", CARD("track", "An exercise session")), ("s8u01s3r06 s8u01s3a01", CARD("wheat", "Cattle on a farm")),
    ("s8u01s3r07 s8u01s3p13 s8u01s3p18", CARD("meat", "A plant-based burger")), ("s8u01s3p01", CARD("track", "Regular exercise")), ("s8u01s3p05", CARD("cake", "Sugary food")),
    ("v2_s8u01_1_3_05", CARD("oil", "Fat in food")), ("s8u01s3p06", CARD("milk", "Protein, calcium and vitamin D")), ("s8u01s3p11", CARD("smoke", "Vaping")),
    ("s8u01s3p12", CARD("leaf", "Forests cleared for grazing")), ("s8u01s3p15 s8u01s3r01 s8u01s3p23", CARDS(("track", "exercising"), ("bed", "sleeping"), ("jug", "drinking water"), ("cigarette", "smoking"))),
    ("s8u01s3a04", {"kind": "linegraph", "x": {"min": 0, "max": 6, "step": 1, "label": "Exercise (hours per week)"}, "y": {"min": 50, "max": 90, "step": 10, "label": "Resting heart rate (beats/min)"}, "series": [{"pts": [[0, 82], [1, 78], [2, 74], [3, 70], [4, 67], [5, 64], [6, 62]]}]}),
    ("s8u01s3h02", SCENE([], [["a paper tube", 240, 66, 18], ["masses", 312, 168, 18]], boxes=[[84, 104, 34, 96, "#B7A48C", "#222"], [362, 104, 34, 96, "#B7A48C", "#222"], [70, 84, 340, 20, "#FFF8E7", "#222"], [212, 142, 56, 40, "#6B7A90", "#222"]], lines=[[240, 104, 240, 142, "#222", 3]])),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests
    ("s8u01v3Aq01", CARD("flex", "A weightlifter")), ("s8u01v3Aq02", {"kind": "rbc"}), ("s8u01v3Aq03", CARD("ship", "Sailors on a long voyage")),
    ("s8u01v3Aq04", CARD("bread", "Wholemeal food")), ("s8u01v3Aq06", CARD("plate", "Diet")), ("s8u01v3Aq08", CARD("bed", "Sleep")),
    ("s8u01v3Aq15 s8u01v3Aq16 s8u01v3Aq17", CARDS(("rice", "rice"), ("potato", "potato"), ("egg", "egg white"), ("cheese", "butter"))),
    ("s8u01v3Aq18 s8u01v3Aq19 s8u01v3Aq20", CARD("flame", "Burning a snack under a tube of water")), ("s8u01v3Aq21", BARS(["energy eaten", "energy used"], [12000, 9000], 14000, 2000, "kJ per day")),
    ("s8u01v3Aq22", CARD("cloudrain", "A place with little sunshine")), ("s8u01v3Aq23", CARD("track", "Warming up before a match")), ("s8u01v3Aq24", CARD("cigarette", "Smoking and sport")),
    ("s8u01v3Aq25", CARDS(("carrot", "local vegetables"), ("meat", "imported beef"), ("plane", "food flown in"))),
    ("s8u01v3Bq01", ART("basket", "a shopping basket")),
    ("s8u01v3Bq07", CARD("plate", "A balanced meal")),
    ("s8u01v3Bq15 s8u01v3Bq16 s8u01v3Bq17 s8u01v3Bq18", CARD("heart", "Pulse rate after exercise")), ("s8u01v3Bq19 s8u01v3Bq20", SCENE([["@orange", 140, 98, 140], ["@apple", 340, 98, 140]], [["orange juice", 140, 206, 18], ["apple juice", 340, 206, 18]])),
    ("s8u01v3Bq21", CARD("rice", "A diet of mostly rice")), ("s8u01v3Bq22", CARD("bed", "A teenager asleep")), ("s8u01v3Bq23", CARDS(("beans", "beans"), ("rice", "rice"), ("apple", "apples"))),
    ("s8u01v3Bq24", CARD("meat", "Beef")), ("s8u01v3Bq25", ART("shiver", "feeling cold")),
]:
    for i in ids.split(): FIGS[i] = f
