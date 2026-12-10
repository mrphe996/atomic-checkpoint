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
    "s31r4": CARD("magnifier", "A thin slice of cork under Hooke's microscope"),
    "s31r6": MAG, "v2_s7u03_3_1_01": MAG, "s31p11": MAG,
    "s31r7": MS_N, "s31r8": MS, "s31p05": MS, "s31p18": MS, "s31p07": BOTH, "s31p08": MS_N, "s31p15": PC,
    "s31p09": LAB("microscope", A_MS, {"stage": "specimen on the slide", "light": "lamp"}),
    "s31p10": LAB("microscope", A_MS, {"light": "mirror"}),
    "s31p17": LAB("microscope", A_MS, {"objective": "×10 changed to ×40"}),
    "s31p24": STAIN, "s31a3": {"kind": "microviews"}, "s31a6": AC,
    # 3.2
    "s32r4": BOTH, "s32r7": BOTH, "s32r5": {"kind": "plantAB"}, "s32r8": PC, "s32p01": PC_N,
    "s32p02": LAB("plantcell", A_PC, {"wall": "cell wall"}), "s32p03": STAIN, "s32p12": STAIN, "s32p13": STAIN, "s32p23": STAIN, "s32a3": STAIN,
    "s32p04": CARD("sadplant", "Dodder", "a plant with no green parts, growing on another plant"),
    "s32p06": PC, "s32p07": MS, "s32p14": AC, "s32p15": PC_L, "s32p16": AC, "s32a1": PC, "s32a5": PC_L,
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
    "s34r7": LEAF, "s34p02": LEAF, "s34r8": {"kind": "polyp"}, "s34p07": {"kind": "plantAB"}, "s34p24": CIL,
}

FIGS.update({   # Unit Tests A and B (letters, never names, where a part is asked for)
    "s7u03v3Aq03": AC_L, "s7u03v3Aq04": AC_L, "s7u03v3Aq05": AC_L, "s7u03v3Aq06": BOTH,
    "s7u03v3Aq02": CARD("bacterium", "Bacteria"),
    "s7u03v3Aq08": CARD("magnifier", "Cork seen through a microscope, 1665"),
    "s7u03v3Aq11": {"kind": "bars", "rows": [{"segs": [{"t": "", "w": 1, "fill": "#FFF4D6"}] * 16, "total": "16 cells across the field of view, 1.6 mm"}]},
    "s7u03v3Aq15": STAIN, "s7u03v3Aq16": STAIN, "s7u03v3Aq17": MS_N, "s7u03v3Aq19": AC, "s7u03v3Aq20": AC,
    "s7u03v3Aq24": BODY, "s7u03v3Aq25": MS,
    "s7u03v3Bq02": CARD("bacterium", "Microorganisms"), "s7u03v3Bq03": AC_L, "s7u03v3Bq04": PC_L, "s7u03v3Bq05": PC_L, "s7u03v3Bq06": BOTH,
    "s7u03v3Bq07": BODY, "s7u03v3Bq09": MS, "s7u03v3Bq15": STAIN, "s7u03v3Bq16": STAIN, "s7u03v3Bq17": STAIN, "s7u03v3Bq18": MS_N,
    "s7u03v3Bq19": PC, "s7u03v3Bq20": AC, "s7u03v3Bq22": RBC, "s7u03v3Bq24": PLANT, "s7u03v3Bq25": BODY,
})
