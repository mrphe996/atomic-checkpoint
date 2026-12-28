# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 6 Materials and Their Structure – question pictures (Dec 2026).
Particle boxes carry letters (A, B, C) when the question asks which state it is; the Periodic Table is 'plain' (no metal colours,
no key) when the question asks about metals, groups or periods; temperatures are a number line with the melting and boiling points."""
from science_figs.s7_u01 import CARD, BARS


def PART(*boxes):
    return {"kind": "particles", "boxes": [dict({"state": st}, **({"label": lb} if lb else {})) for st, lb in boxes]}


# one colour for one element, the same before and after a reaction: a (and b, c) of a sciMatter box by its name
_H, _O, _C, _N, _MG, _NA, _CL, _HE, _NE = "#B0BEC5", "#D64545", "#4A4A4A", "#3A7BD5", "#8FA3AD", "#8A5CD1", "#4CAF50", "#F3BF69", "#E07B39"
_ELEMENTS = [("hydrogen", dict(a=_H)), ("water", dict(a=_H, b=_O)), ("carbon dioxide", dict(a=_O, b=_C)), ("carbon", dict(a=_C)), ("CO", dict(a=_O, b=_C)), ("N₂", dict(a=_N)), ("sodium chloride", dict(a=_CL, b=_NA)),
             ("sodium", dict(a=_NA)), ("chlorine", dict(a=_CL)), ("magnesium oxide", dict(a=_O, b=_MG)), ("magnesium", dict(a=_MG)), ("oxygen", dict(a=_O)), ("helium + neon", dict(a=_HE, c=_NE)), ("helium", dict(a=_HE)), ("neon", dict(a=_NE))]


def colour(box):
    if not {"a", "b", "c"} & set(box): box.update(next((c for name, c in _ELEMENTS if str(box.get("t", "")).startswith(name)), {}))
    return box


# as many atoms of each element before a reaction as after it (n particles in a box, else six): three molecules of the gas give six particles of the product, three iron and three sulfur atoms give three of iron sulfide
def balance(fig):
    b = fig.get("boxes") or [{}]; made = str(b[-1].get("t", ""))
    if (len(b) == 3 and made.startswith(("water", "copper oxide", "magnesium oxide", "sodium chloride"))) or (len(b) == 2 and made.startswith("iron sulfide")): b[1]["n"] = 3
    return fig


def MATTER(*boxes, title=None):
    o = {"kind": "sciMatter", "boxes": [colour({"t": t, "kind": k}) for k, t in boxes]}
    if title: o["title"] = title
    return balance(o)


def OZONE(name): return {"kind": "sciMatter", "boxes": [colour({"t": "oxygen, O₂", "kind": "mol"}), {"t": name, "kind": "list", "a": _O, "n": 4, "spots": ["aaa"] * 4}]}   # three oxygen atoms joined, never single atoms


def PT(*mark, plain=True):
    o = {"kind": "sciPeriodic", "plain": plain}
    if mark: o["mark"] = list(mark)
    return o


def TEMPS(mp, bp, at=None, lo=None, hi=None):
    lo = lo if lo is not None else min(mp, at if at is not None else mp) - 40
    hi = hi if hi is not None else max(bp, at if at is not None else bp) + 40
    marks = [[mp, f"melting point {mp} °C"], [bp, f"boiling point {bp} °C"]] + ([[at, f"the temperature: {at} °C", "#D64545"]] if at is not None else [])
    raw = (hi - lo) / 8; step = next(m * 10 ** e for e in range(-1, 5) for m in (1, 2, 5) if m * 10 ** e >= raw)
    lo, hi = step * (lo // step), -step * (-hi // step)
    return {"kind": "sciTempScale", "min": lo, "max": hi, "step": step, "marks": marks}


S3L = PART(("solid", "A"), ("liquid", "B"), ("gas", "C"))
S3N = PART(("solid", "solid"), ("liquid", "liquid"), ("gas", "gas"))
SYR = PART(("gas", "air in a syringe"), ("liquid", "water in a syringe"))
SAME = dict(S3L, n=15)   # one substance or one sample that changes its state: the same 15 particles in every box
COOLER = lambda a, b: {"kind": "particles", "boxes": [{"state": "gas", "label": a}, {"state": "gas", "label": b, "size": 0.8}]}   # a balloon that cools: the same particles in less space
KINDS = lambda *t: MATTER(*zip(("atoms", "compound", "mixture"), t))   # element, compound, mixture; "" where that word is an answer
HEAT = {"kind": "linegraph", "x": {"min": 0, "max": 18, "step": 2, "label": "Time (min)"}, "y": {"min": -20, "max": 120, "step": 20, "label": "Temperature (°C)"},
        "series": [{"pts": [[0, -20], [2, 0], [6, 0], [10, 100], [16, 100], [18, 120]]}]}
WAX = {"kind": "linegraph", "x": {"min": 0, "max": 12, "step": 2, "label": "Time (min)"}, "y": {"min": 0, "max": 100, "step": 20, "label": "Temperature (°C)"},
       "series": [{"pts": [[0, 20], [3, 60], [8, 60], [12, 90]]}]}
GLASS = {"kind": "sciGlass"}
AM = MATTER(("atoms", "A"), ("mol", "B"))
ELEM = MATTER(("atoms", "element (atoms)"), ("mol", "element (molecules)"), ("compound", "compound"))
CMP = MATTER(("mol", "hydrogen (H₂)"), ("mol", "oxygen (O₂)"), ("compound", "water (H₂O)"))
FES = balance({"kind": "sciMatter", "boxes": [{"t": "iron and sulfur mixed", "kind": "mixel", "a": "#8A97A8", "c": "#F3D34A"}, {"t": "iron sulfide", "kind": "compound1", "a": "#F3D34A", "b": "#8A97A8"}]})
ALLOY = {"kind": "sciAlloy"}
SEALED = {"kind": "flaskbalance", "bung": True, "reading": "?"}
OPEN = {"kind": "flaskbalance", "cotton": False, "reading": "?"}
AIR = {"kind": "pie", "labels": ["nitrogen 78%", "oxygen 21%", "other gases 1%"], "values": [78, 21, 1]}
LETTERS4 = MATTER(("atoms", "A"), ("mol", "B"), ("compound", "C"), ("mixture", "D"))

FIGS = {}
for ids, f in [
    # 6.1 Solids, liquids and gases
    ("u6s1r1 u6s1r2 s7u06s1f1 s7u06s1f2 s7u06s1f3 u6s1p01 u6s1p02 u6s1p04 u6s1p05 u6s1p07 u6s1p13 u6s1p15 u6s1p18", S3L), ("u6s1p16", SAME),
    ("u6s1r3 v2_s7u06_6_1_01 u6s1p14 u6s1p23 u6s1a4 s7u06s1a1 u6s1r6 u6s1p11 u6s1a3 s7u06s1a3 s7u06s1m1", S3N),
    ("u6s1a1", PART(("gas", "perfume particles in the air"))),
    ("s7u06s1a2", COOLER("warm room", "cold room")),
    ("u6s1a5", PART(("gas", "a gas in a box"))),
    ("u6s1r8 s7u06s1f4", CARD("magnifier", "Pollen grains in water, seen through a microscope")),
    ("u6s1p10", CARD("magnifier", "Tiny grains jiggling in water")),
    ("s7u06s1h01", CARD("", "Dry sand poured into a jar")),
    ("u6s1a2", dict(PART(("liquid", "water"), ("gas", "steam")), n=15)),
    # 6.2 Changes of state
    ("u6s2r1 u6s2r2 u6s2r4 s7u06s2f1 s7u06s2f5 u6s2p07 u6s2p08 u6s2p14 u6s2p18 s7u06s2m2 u6s2p09 u6s2p17", SAME),
    ("u6s2r8 s7u06s2m1 u6s2a4 u6s2p15", HEAT),
    ("s7u06s2a2", WAX),
    ("u6s2r7 s7u06s2a3 s7u06s2h02", GLASS),
    ("u6s2r5 u6s2p10", {"kind": "heating", "thermometer": True}),
    ("u6s2p11", TEMPS(-39, 357, 20, -100, 400)), ("u6s2p12", TEMPS(801, 1413, 20, 0, 1600)), ("u6s2p23", TEMPS(-7, 59, None, -40, 100)), ("u6s2a3", TEMPS(-218, -183, -200, -230, -170)),
    ("s7u06s2a1 u6s2p06", CARD("sun", "Wet washing drying on a cool, windy day")),
    ("u6s2a2", CARD("thermo", "Sweat drying on skin")), ("u6s2a1", KINDS("element", "compound", "")),
    # 6.3 Elements, atoms and molecules
    ("u6s3r1 u6s3r6 s7u06s3m1 u6s3p24 u6s3p07 s7u06s3a3 u6s3a2", ELEM),
    ("u6s3r8", CMP), ("s7u06s3f1", AM),
    ("v2_s7u06_6_3_03", MATTER(("mol", "oxygen gas, O₂"))), ("s7u06s3a1", OZONE("?")), ("u6s3a1", OZONE("ozone, O₃")),
    ("u6s3p09", ALLOY), ("u6s3r3 u6s3p18 s7u06s3m2", PT(plain=False)),
    ("u6s3a4", {"kind": "animalcell"}), ("u6s3p08", MATTER(("mol", "N₂"))),
    # 6.4 The Periodic Table
    ("u6s4r2 u6s4r3 u6s4p01 s7u06s4f3 s7u06s4f5 u6s4p06 u6s4p09 u6s4p11 u6s4p15 u6s4p18 v2_s7u06_6_4_04 u6s4r6 s7u06s4a3 u6s4a4 s7u06s4m2 s7u06s4f2 u6s4p02 u6s4p14", PT()),
    ("u6s4r4", PT("Mg", "Ca")), ("u6s4r8", PT("Ca")), ("s7u06s4f4", PT("Mg")), ("s7u06s4a1", PT("Li", "K")), ("u6s4a2", PT("Ca", "Sr")),
    ("u6s4p07", CARD("plug", "Copper wires inside a cable")), ("u6s4p13", CARD("pencil", "Graphite (carbon) in a pencil")), ("u6s4p12", KINDS("element", "", "mixture")),
    # 6.5 Compounds
    ("u6s5r1 u6s5r6 u6s5p06 s7u06s5m1 u6s5p14", CMP), ("u6s5r3 v2_s7u06_6_5_05", MATTER(("atoms", "sodium (metal)"), ("mol", "chlorine (gas)"), ("compound1", "sodium chloride"))),
    ("u6s5r5 u6s5p15", SEALED), ("u6s5p16", CARD("candle", "A burning candle")), ("s7u06s5a1 s7u06s5a2 u6s5a2 u6s5a5", OPEN),
    ("u6s5r4 s7u06s5f4", MATTER(("atoms", "carbon"), ("mol", "oxygen"), ("compound", "carbon dioxide"))),
    ("u6s5p08", MATTER(("atoms", "magnesium 12 g"), ("mol", "oxygen 8 g"), ("compound1", "magnesium oxide ?"))),
    ("u6s5p09 u6s5p21 s7u06s5a3 u6s5p22 s7u06s5f5", FES),
    ("u6s5a3", MATTER(("compound1", "CO"), ("compound", "CO₂"))),
    ("u6s5p03", CARD("ice", "Dry ice: solid carbon dioxide at −78 °C")),
    # 6.6 Mixtures
    ("u6s6r1 u6s6r5 u6s6p11 u6s6p18 s7u06s6a3 s7u06s6h01 u6s6p08", FES), ("s7u06s6a2", MATTER(("atoms", "helium"), ("atoms", "neon"), ("mixel", "helium + neon"))),
    ("u6s6r4 u6s6p01 u6s6a3 s7u06s6f2", ALLOY),
    ("u6s6p17", AIR), ("u6s6p21", {"kind": "evaporation"}), ("u6s6p12", PART(("mixture", "sugar water"))),
    ("s7u06s6m2", KINDS("element", "compound", "mixture")), ("u6s6p13", KINDS("element", "compound", "")), ("u6s6p04", KINDS("", "compound", "mixture")),
    ("u6s6p23 u6s6a4 u6s6p07", TEMPS(0, 100, None, -20, 120)), ("u6s6r8", {"kind": "sciTempScale", "min": 60, "max": 110, "step": 10, "marks": [[78, "starts to boil at 78 °C"], [96, "still boiling at 96 °C"]]}),
]:
    for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u06v3Aq01 s7u06v3Aq02 s7u06v3Bq01 s7u06v3Bq02", S3L), ("s7u06v3Aq03", GLASS), ("s7u06v3Aq04", CARD("scales", "A bag of nails labelled 'Fe'")),
    ("s7u06v3Aq06 s7u06v3Bq06", PT()), ("s7u06v3Aq08", ALLOY),
    ("s7u06v3Aq15 s7u06v3Aq17", SEALED), ("s7u06v3Aq16", OPEN), ("s7u06v3Aq18 s7u06v3Aq19 s7u06v3Aq20 s7u06v3Bq23", FES),
    ("s7u06v3Aq21", COOLER("balloon before", "balloon after the freezer")), ("s7u06v3Aq22 s7u06v3Bq25", S3N),
    ("s7u06v3Aq23", CMP), ("s7u06v3Bq03", CARD("sun", "A puddle drying on a warm day")),
    ("s7u06v3Bq08", PART(("mixture", "sea water"))),
    ("s7u06v3Bq17", {"kind": "sciDiffuse", "stage": 0.5}),
    ("s7u06v3Bq18 s7u06v3Bq19", CARD("ice", "Ice in a sealed bag on a balance")), ("s7u06v3Bq20", dict(PART(("solid", "ice"), ("liquid", "water")), n=15)),
    ("s7u06v3Bq21", PT()), ("s7u06v3Bq24", CARD("magnifier", "Smoke particles seen through a microscope")),
]:
    for i in ids.split(): FIGS[i] = f
FIGS["u6s1r8"] = {"kind": "scene", "h": 230, "art": [["@microscope", 240, 98, 160]], "text": [["Pollen grains in water, seen through a microscope", 240, 206, 17]]}
FIGS["s7u06s1f4"] = {"kind": "scene", "h": 230, "art": [["@microscope", 240, 98, 160]], "text": [["Grains in water, seen through a microscope", 240, 206, 17]]}
FIGS["s7u06s1h01"] = {"kind": "scene", "h": 230, "boxes": [[186, 62, 108, 116, "#F4FAFF", "#222222"], [190, 112, 100, 62, "#E9C46A"], [180, 54, 120, 12, "#FFFFFF"]], "lines": [[240, 18, 240, 108, "#E9C46A", 9], [214, 112, 266, 112, "#E9C46A", 8], [180, 64, 186, 64, "#222222", 3], [294, 64, 300, 64, "#222222", 3]], "text": [["Dry sand poured into a jar", 240, 208, 18]]}
FIGS["s7u06s2a1"] = {"kind": "scene", "h": 230, "art": [["@tshirt", 240, 98, 160]], "text": [["Wet washing drying on a cool, windy day", 240, 206, 18]]}
FIGS["s7u06v3Aq04"] = CARD("nail", "A bag of nails labelled 'Fe'")
FIGS["u6s4p07"] = {"kind": "scene", "h": 230, "art": [["@wire", 240, 98, 160]], "text": [["Copper wires inside a cable", 240, 206, 18]]}
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u6s6r6 s7u06s6a1 u6s6p03 u6s6p14 u6s6a1 u6s6a2 s7u06v3Aq25", {"kind": "row", "h": 212, "items": [{"kind": "sciAlloy", "vb": "0 6 480 212"}]}),
    ("s7u06s6f1", {"kind": "row", "h": 170, "items": [{"kind": "sciAlloy", "vb": "0 50 480 170"}]}),
    ("s7u06v3Bq15 s7u06v3Bq16 s7u06v3Bq17", {"kind": "scene", "h": 236, "boxes": [[70, 76, 120, 110, "#D6ECFF"], [290, 76, 120, 110, "#CFA3E0"], [122, 172, 16, 12, "#6A1B9A"]], "lines": [[68, 40, 68, 186, "#0B2545", 3], [68, 186, 192, 186, "#0B2545", 3], [192, 186, 192, 40, "#0B2545", 3], [288, 40, 288, 186, "#0B2545", 3], [288, 186, 412, 186, "#0B2545", 3], [412, 186, 412, 40, "#0B2545", 3]], "text": [["at the start", 130, 214, 16], ["after an hour", 350, 214, 16]]}),
    ("s7u06s4f1", {"kind": "sciPeriodic", "plain": True, "title": "The zigzag line goes down like stairs from B to Te"}),
]:
    for i in ids.split(): FIGS[i] = f
