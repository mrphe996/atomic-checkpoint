# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 5 Mixtures and solutions – question pictures (Dec 2026): lettered filtration, distillation and evaporation
set-ups (the part names are often the answer), chromatograms drawn from the question's own data, particle boxes, the solubility
curve that s3a02 refers to ("From the graph" had no graph)."""
from science_figs.s7_u01 import CARD, CARDS

FILT, DIST, EVAP = {"kind": "filtration", "letters": True}, {"kind": "distillation", "letters": True}, {"kind": "evaporation", "letters": True}
MATTER = {"kind": "sciMatter", "boxes": [{"t": "P", "kind": "atoms", "a": "#B0BEC5"}, {"t": "Q", "kind": "compound", "a": "#B0BEC5", "b": "#D64545"},
                                          {"t": "R", "kind": "mixture", "a": "#B0BEC5", "b": "#D64545"}]}
CHROM = {"kind": "chromatogram", "samples": [[0.3, 0.55, 0.8], [0.3], [0.55], [0.8]], "labels": ["ink", "A", "B", "C"]}
CRIME = {"kind": "chromatogram", "samples": [[0.35, 0.7], [0.5], [0.35, 0.7], [0.2, 0.6]], "labels": ["crime ink", "pen 1", "pen 2", "pen 3"]}
SWEET = {"kind": "chromatogram", "samples": [[0.25, 0.6], [0.25], [0.4], [0.6]], "labels": ["X", "A", "B", "C"]}  # spots at 2.5, 4.0, 6.0 cm of 10 cm
E_NUM = {"kind": "chromatogram", "samples": [[0.4], [0.65], [0.9], [0.0, 0.4, 0.9]], "labels": ["E102", "E110", "E133", "sweet X"], "front": 1}   # the solvent moved 10.0 cm, further than every spot
KNO3 = {"kind": "linegraph", "x": {"min": 0, "max": 100, "step": 20, "label": "Temperature (°C)"}, "y": {"min": 0, "max": 250, "step": 50, "label": "Solubility (g per 100 g water)"},
        "series": [{"pts": [[0, 13], [20, 32], [40, 64], [60, 110], [80, 169], [100, 246]], "label": "potassium nitrate"}]}
TEA = CARDS(("thermo", "hot tea"), ("ice", "iced tea"))
RING, MEDS = CARD("ring", "Gold jewellery"), CARD("tablet", "Medicines")
FIGS = {}
for ids, f in [
    # 5.1 Pure substances and mixtures
    ("s8u05s1r03 s8u05s1p06", CARD("cup", "Sugar dissolved in water")), ("s8u05s1r04 s8u05s1a03", MATTER), ("s8u05s1r05", CARD("coin", "A bronze coin, 75 g")),
    ("s8u05s1r06", MEDS), ("s8u05s1r07", CARD("bottle", "Bottled water with added minerals")),
    ("s8u05s1p16 s8u05s1a01 s8u05s1h01 s8u05s1a05", RING),
    # 5.2 Separating mixtures
    ("s8u05s2r02 s8u05s2p02 s8u05s2p18 s8u05s2a02", FILT), ("s8u05s2r04 s8u05s2r05 s8u05s2p10", CHROM),
    ("s8u05s2r08", {"kind": "chromatogram", "samples": [[0.5]], "labels": ["food colouring"]}), ("s8u05s2r06 s8u05s2p05 s8u05s2p06 s8u05s2p08 s8u05s2a04", DIST),
    ("s8u05s2r07", CARD("rice", "Rice with small stones in it")), ("s8u05s2p04", EVAP), ("s8u05s2a01", CRIME),
    # 5.3 Solutions
    ("s8u05s3r01", CARD("beaker", "5 g of sugar in 100 cm³ of solution")), ("s8u05s3p08", CARD("beaker", "10 g of salt in 200 cm³ of solution")),
    ("s8u05s3p15", CARD("beaker", "12 g of salt in 300 cm³ of solution")), ("s8u05s3p23", CARD("beaker", "25 g of sugar in 250 cm³ of solution")),
    ("s8u05s3h01", CARD("beaker", "15 g of sugar stirred into 250 g of water")), ("s8u05s3r04", TEA), ("s8u05s3r06", CARD("lemon", "Lemonade")),
    ("v2_s8u05_5_3_04", CARD("cup", "Sugar stirred into a cup of water")), ("s8u05s3a02 s8u05s3a03", KNO3),
    # Unit Tests
    ("s8u05v3Aq02", CARD("cup", "Salty water")), ("s8u05v3Aq03", CARD("apple", "A fruit salad")), ("s8u05v3Aq04", CARD("ring", "A sample of gold")),
    ("s8u05v3Aq06", CHROM), ("s8u05v3Aq07", CARD("lemon", "Kim's lemonade")), ("s8u05v3Aq14", MEDS), ("s8u05v3Aq15 s8u05v3Aq16 s8u05v3Aq17", SWEET),
    ("s8u05v3Aq24", CARD("pan", "Sugar in a pan of water")), ("s8u05v3Aq25", FILT), ("s8u05v3Bq02", CARD("cup", "A cup of tea")),
    ("s8u05v3Bq15 s8u05v3Bq16 s8u05v3Bq17 s8u05v3Bq18", CARDS(("beaker", "50 cm³ of water"), ("thermo", "different temperatures"))),
    ("s8u05v3Bq19 s8u05v3Bq20", CRIME), ("s8u05v3Bq21p", E_NUM), ("s8u05v3Bq23", TEA),
    ("s8u05s1p01 s8u05s1p08 s8u05s1p09 s8u05s1p14 s8u05s1p15 s8u05s1r08 s8u05v3Aq01 s8u05v3Bq22", MATTER), ("s8u05s1p11 s8u05s1p13", CARD("scales", "Weighing a sample")),
    ("s8u05s1a02", CARD("scales", "250 g of rock salt")), ("v2_s8u05_5_1_01", CARD("thermo", "Pure water and salty water heated")), ("s8u05s2p12", CHROM),
    ("s8u05s2h01", {"kind": "chromatogram", "samples": [[0.0]], "labels": ["marker ink"]}), ("s8u05s3r05 s8u05s3p02 s8u05s3p13 s8u05s3a04 s8u05s3h02 s8u05v3Bq07", CARD("beaker", "A solution")),
    ("s8u05s3r07 s8u05s3p18", CARDS(("beaker", "water"), ("thermo", "different temperatures"))),
]:
    for i in ids.split(): FIGS[i] = f
