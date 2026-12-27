# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 3 Cells – question pictures (Dec 2026). Cell and microscope drawings are unlabelled or carry
letters when the question asks for a part's name; names appear only when the question asks about the part's job."""
from science_figs.s7_u01 import CARD, BARS

A_PC = {"wall": [240, 40], "membrane": [396, 120], "cytoplasm": [130, 206], "nucleus": [118, 110], "vacuole": [250, 160], "chloroplast": [372, 80], "mito": [300, 248]}
A_AC = {"membrane": [118, 240], "cytoplasm": [300, 110], "nucleus": [240, 160], "mito": [330, 190]}
A_MS = {"eyepiece": [143, 26], "objective": [191, 150], "stage": [270, 184], "clips": [182, 174], "diaphragm": [198, 196], "light": [198, 252], "coarse": [318, 210], "fine": [322, 244], "arm": [312, 140], "base": [150, 293]}
NAMES = {"wall": "cell wall", "membrane": "cell membrane", "cytoplasm": "cytoplasm", "nucleus": "nucleus", "vacuole": "vacuole", "chloroplast": "chloroplast", "mito": "mitochondrion",
         "eyepiece": "eyepiece lens", "objective": "objective lens", "stage": "stage", "clips": "clips", "diaphragm": "diaphragm", "light": "lamp", "coarse": "coarse focus", "fine": "fine focus", "arm": "arm", "base": "base"}


def LAB(base, anchors, texts, s=0.62, title=None):
    """the base picture with pointer labels: texts = {anchor: text}"""
    return dict({"kind": "sciLabel", "base": base, "s": s, "labels": [[*anchors[k], t] for k, t in texts.items()]}, **({"title": title} if title else {}))


def LETTERS(base, anchors, keys, **k):
    return LAB(base, anchors, {key: chr(65 + i) for i, key in enumerate(keys)}, **k)


PC, AC = {"kind": "plantcell"}, {"kind": "animalcell"}
PC_L = LETTERS("plantcell", A_PC, ["nucleus", "vacuole", "chloroplast", "wall", "mito"])
AC_L = LETTERS("animalcell", A_AC, ["nucleus", "cytoplasm", "membrane", "mito"])
PC_N = LAB("plantcell", A_PC, {k: NAMES[k] for k in A_PC})
MS = {"kind": "microscope"}
MS_N = LAB("microscope", A_MS, {k: NAMES[k] for k in ("eyepiece", "objective", "stage", "light", "coarse", "fine")})
MAG = LAB("microscope", A_MS, {"eyepiece": "eyepiece ×10", "objective": "objective ×40"})
BOTH = {"kind": "cellsAB"}
ROW4 = {"kind": "row", "items": [{"kind": "roothair"}, {"kind": "neurone"}, {"kind": "ciliated"}, {"kind": "palisade"}], "caps": ["root hair cell", "neurone", "ciliated cell", "palisade cell"]}
ROW4L = dict(ROW4, caps=["A", "B", "C", "D"])
RH, NEU, CIL, PAL, LEAF = {"kind": "roothair"}, {"kind": "neurone"}, {"kind": "ciliated"}, {"kind": "palisade"}, {"kind": "leafsection"}
RBC, RBCS = {"kind": "rbc"}, {"kind": "rbc", "sickle": True}
STAIN = {"kind": "stainsetup"}
BODY, PLANT = {"kind": "body"}, {"kind": "plant"}

FIGS = {
    # 3.1
    "s31r4": {"kind": "scene", "h": 230, "art": [["@microscope", 240, 98, 160]], "text": [["A thin slice of cork under Hooke's microscope", 240, 206, 17]]},
    "s31r6": MAG, "v2_s7u03_3_1_01": MAG, "s31p11": MAG,
    "s31r7": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[143, 26, "eyepiece lens"], [191, 150, "objective lens"], [142, 184, "stage", "l"], [198, 252, "lamp"], [318, 210, "coarse focus"], [322, 244, "fine focus"]]}, "s31r8": MS, "s31p05": MS, "s31p18": MS, "s31p07": BOTH, "s31p08": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[143, 26, "eyepiece lens"], [191, 150, "objective lens"], [142, 184, "stage", "l"], [198, 252, "lamp"], [318, 210, "coarse focus"], [322, 244, "fine focus"]]}, "s31p15": PC,
    "s31p09": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[192, 168, "specimen on the slide", "l"], [198, 252, "lamp"]]},
    "s31p10": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[198, 252, "mirror or lamp"]]},
    "s31p17": LAB("microscope", A_MS, {"objective": "×10 changed to ×40"}),
    "s31p24": STAIN, "s31a3": {"kind": "row", "items": [{"kind": "microviews", "vb": "320 62 150 181"}, {"kind": "scene", "ovals": [[240, 150, 71.5, 71.5, "#263238"], [240, 150, 64.5, 64.5, "#FFFDE7"]], "vb": "165 62 150 181"}], "caps": ["student 1", "student 2"]}, "s31a6": AC,
    # 3.2
    "s32r4": {"kind": "row", "items": [{"kind": "plantcell", "vb": "55 -64 370 448"}, {"kind": "animalcell", "vb": "55 -64 370 448"}], "caps": ["plant cell", "animal cell"]}, "s32r7": {"kind": "row", "items": [{"kind": "plantcell", "vb": "55 -64 370 448"}, {"kind": "animalcell", "vb": "55 -64 370 448"}], "caps": ["plant cell", "animal cell"]}, "s32r5": {"kind": "plantAB"}, "s32r8": PC, "s32p01": PC_N,
    "s32p02": LAB("plantcell", A_PC, {"wall": "cell wall"}), "s32p03": STAIN, "s32p12": STAIN, "s32p13": STAIN, "s32p23": STAIN, "s32a3": STAIN,
    "s32p04": {"kind": "scene", "h": 260, "boxes": [[150, 196, 180, 12, "#A1887F"]], "ovals": [[206, 160, 34, 13, "#4CAF50"], [276, 136, 34, 13, "#4CAF50"], [206, 106, 32, 12, "#4CAF50"], [274, 78, 30, 12, "#4CAF50"], [240, 34, 14, 18, "#4CAF50"]], "lines": [[241, 196, 241, 40, "#2E7D32", 7], [232, 186, 250, 177, "#E8912D", 6], [232, 169, 250, 160, "#E8912D", 6], [232, 152, 250, 143, "#E8912D", 6], [232, 135, 250, 126, "#E8912D", 6], [232, 118, 250, 109, "#E8912D", 6], [232, 101, 250, 92, "#E8912D", 6], [232, 84, 250, 75, "#E8912D", 6], [232, 67, 250, 58, "#E8912D", 6], [250, 58, 276, 46, "#E8912D", 5], [276, 46, 296, 50, "#E8912D", 5], [232, 152, 206, 140, "#E8912D", 5], [206, 140, 184, 146, "#E8912D", 5], [314, 58, 300, 51, "#222", 2], [150, 96, 176, 104, "#222", 2]], "text": [["dodder", 346, 60, 17], ["another plant", 92, 92, 17], ["Dodder has no green parts. It grows on another plant.", 240, 234, 16]]},
    "s32p06": PC, "s32p07": MS, "s32p14": AC, "s32p15": {"kind": "plantcell"}, "s32p16": AC, "s32a1": {"kind": "scene", "h": 226, "boxes": [[22, 34, 142, 76, "#FBF1D2", "#8A6D3B"], [168, 34, 142, 76, "#FBF1D2", "#8A6D3B"], [314, 34, 142, 76, "#FBF1D2", "#8A6D3B"], [22, 114, 142, 76, "#FBF1D2", "#8A6D3B"], [168, 114, 142, 76, "#FBF1D2", "#8A6D3B"], [314, 114, 142, 76, "#FBF1D2", "#8A6D3B"]], "ovals": [[138, 90, 10, 10, "#B98A4B"], [50, 54, 6, 6, "#1B2A6B"], [82, 78, 6, 6, "#1B2A6B"], [66, 92, 6, 6, "#1B2A6B"], [106, 56, 6, 6, "#1B2A6B"], [284, 90, 10, 10, "#B98A4B"], [430, 90, 10, 10, "#B98A4B"], [354, 58, 6, 6, "#1B2A6B"], [384, 90, 6, 6, "#1B2A6B"], [414, 64, 6, 6, "#1B2A6B"], [138, 134, 10, 10, "#B98A4B"], [284, 134, 10, 10, "#B98A4B"], [198, 164, 6, 6, "#1B2A6B"], [234, 132, 6, 6, "#1B2A6B"], [220, 168, 6, 6, "#1B2A6B"], [264, 172, 6, 6, "#1B2A6B"], [190, 138, 6, 6, "#1B2A6B"], [430, 134, 10, 10, "#B98A4B"]]}, "s32a5": {"kind": "plantcell"},
    # 3.3
    "s33r3": RBC, "s33p08": RBC, "s33p25": RBC, "s33a1": RBC, "s33a3": RBCS,
    "s33r4": ROW4, "s33r8": ROW4, "s33p04": ROW4, "s33p07": ROW4, "s33p14": ROW4, "s33p16": ROW4,
    "s33r5": LEAF, "s33a7": LEAF, "s33r6": CIL, "s33p11": CIL, "s33r7": NEU, "s33p03": NEU,
    "s33p01": RH, "v2_s7u03_3_3_05": RH, "s33p09": RH, "s33a4": RH, "s33a6": RH,
    "s33p06": {"kind": "sciArm", "bent": True}, "s33p18": PAL,
    "s33p24": {"kind": "row", "items": [RH, PAL], "caps": ["root hair cell", "palisade cell"]},
    # 3.4
    "s34r4": BODY, "s34p05": BODY, "s34p11": BODY, "s34p12": BODY, "s34p13": BODY, "s34p18": BODY, "s34a4": BODY,
    "s34r5": PLANT, "s34p01": PLANT, "s34p06": PLANT, "s34p16": PLANT,
    "s34r7": LEAF, "s34p02": LEAF, "s34r8": {"kind": "sciLife", "items": [{"a": "jellyfish", "t": "jellyfish"}]}, "s34p07": {"kind": "plantAB"}, "s34p24": CIL,
}

FIGS.update({   # Unit Tests A and B (letters, never names, where a part is asked for)
    "s7u03v3Aq03": {"kind": "animalcell"}, "s7u03v3Aq04": {"kind": "animalcell"}, "s7u03v3Aq05": {"kind": "animalcell"}, "s7u03v3Aq06": {"kind": "row", "items": [{"kind": "plantcell", "vb": "55 -64 370 448"}, {"kind": "animalcell", "vb": "55 -64 370 448"}], "caps": ["plant cell", "animal cell"]},
    "s7u03v3Aq02": CARD("bacterium", "Bacteria"),
    "s7u03v3Aq08": {"kind": "scene", "h": 230, "art": [["@microscope", 240, 98, 160]], "text": [["Cork seen through a microscope, 1665", 240, 206, 18]]},
    "s7u03v3Aq11": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "fill": "#FFF4D6"}] * 16, "total": "16 cells across the field of view, 1.6 mm"}]},
    "s7u03v3Aq15": STAIN, "s7u03v3Aq16": STAIN, "s7u03v3Aq17": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[143, 26, "eyepiece lens"], [191, 150, "objective lens"], [142, 184, "stage", "l"], [198, 252, "lamp"], [318, 210, "coarse focus"], [322, 244, "fine focus"]]}, "s7u03v3Aq19": AC, "s7u03v3Aq20": AC,
    "s7u03v3Aq24": BODY, "s7u03v3Aq25": MS,
    "s7u03v3Bq02": {"kind": "scene", "h": 230, "art": [["@microscope", 240, 98, 160]], "text": [["Looking for microorganisms", 240, 206, 18]]}, "s7u03v3Bq03": {"kind": "animalcell"}, "s7u03v3Bq04": {"kind": "plantcell"}, "s7u03v3Bq05": {"kind": "plantcell"}, "s7u03v3Bq06": {"kind": "row", "items": [{"kind": "plantcell", "vb": "55 -64 370 448"}, {"kind": "animalcell", "vb": "55 -64 370 448"}], "caps": ["plant cell", "animal cell"]},
    "s7u03v3Bq07": BODY, "s7u03v3Bq09": MS, "s7u03v3Bq15": STAIN, "s7u03v3Bq16": STAIN, "s7u03v3Bq17": STAIN, "s7u03v3Bq18": {"kind": "sciLabel", "base": "microscope", "s": 0.62, "labels": [[143, 26, "eyepiece lens"], [191, 150, "objective lens"], [142, 184, "stage", "l"], [198, 252, "lamp"], [318, 210, "coarse focus"], [322, 244, "fine focus"]]},
    "s7u03v3Bq19": {"kind": "scene", "h": 230, "ovals": [[220, 100, 86, 86, "#0B2545"], [220, 100, 83, 83, "#FFFFFF"], [232, 92, 22, 22, "#0B2545"], [232, 92, 19, 19, "#CFC5E8"]], "art": [["@pencil", 352, 132, 74]], "text": [["a student's drawing of a cell", 240, 212, 16]]}, "s7u03v3Bq20": AC, "s7u03v3Bq22": RBC, "s7u03v3Bq24": PLANT, "s7u03v3Bq25": BODY,
})
