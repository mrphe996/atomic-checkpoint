# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 4 Classifying Living Things – question pictures (Dec 2026).
Organisms are drawn (sciLife); where the question asks for a group or a name, they carry letters or the plain common name only."""
from science_figs.s7_u01 import CARD, BARS


def LIFE(*items, title=None, cols=None):
    o = {"kind": "sciLife", "items": [{"a": a, "t": t} for a, t in items]}
    if title: o["title"] = title
    if cols: o["cols"] = cols
    return o


def ONE(a, t=""):
    return LIFE((a, t))


MRS = LIFE(("cat", "cat"), ("flower", "plant"), ("mushroom", "mushroom"), ("bacterium", "bacterium"))
VIRUS, BACT = ONE("virus", "a virus particle"), ONE("bacterium", "a bacterium")
VB = LIFE(("virus", "virus"), ("bacterium", "bacterium"))
YEAST3 = {"kind": "balloons", "items": [{"label": "warm water + sugar", "balloon": 0.1}, {"label": "warm water, no sugar", "balloon": 0.1}, {"label": "ice water + sugar", "balloon": 0.1}]}
INSECTS = LIFE(("butterfly", "A"), ("beetle", "B"), ("insect", "C"), ("spider", "D"))
VERTS = LIFE(("fish", "A"), ("frog", "B"), ("lizard", "C"), ("bird", "D"), ("cat", "E"))
PLANTS = LIFE(("moss", "moss"), ("fern", "fern"), ("conifer", "conifer"), ("flower", "flowering plant"))
LEAVES = LIFE(("leafAsh", "A"), ("leafHolly", "B"), ("leafBeech", "C"), ("leafMaple", "D"))
CATS = CARD("magnifier", "Panthera leo and Panthera tigris")

FIGS = {
    # 4.1 Characteristics of living things
    "u4s1r1": MRS, "u4s1r2": MRS, "u4s1r3": MRS, "u4s1p09": ONE("tree"), "u4s1p14": MRS,
    "u4s1r4": CARD("plant", "A plant in a plastic pot"),
    "u4s1r5": CARD("car", "A car"), "u4s1a1": CARD("plug", "A robot vacuum cleaner on its charger"),
    "u4s1r6": ONE("person"), "u4s1p02": ONE("person"), "u4s1p07": ONE("person"),
    "u4s1r8": BARS(["1", "2", "3", "4"], [4, 6, 9, 11], 12, 2, "Bubbles per minute", "Minute"),
    "u4s1p03": {"kind": "animalcell"}, "u4s1p04": ONE("flower"),
    "u4s1p05": ONE("worm", "an earthworm"), "u4s1p10": ONE("bird", "an ostrich and its egg"),
    "u4s1p13": CARD("bug", "A sundew leaf closing over an insect"),
    "u4s1p17": CARD("plant", "A plant on a windowsill"),
    "u4s1p18": CARD("flame", "A fire"),
    "u4s1p23": {"kind": "balloons", "items": [{"label": "yeast + sugar, warm", "balloon": 0.1}, {"label": "sugar only, warm", "balloon": 0.1}]},
    "u4s1a2": CARD("wheat", "Dry seeds in a packet"), "s7u04s1h01": CARD("wheat", "A dry bean seed in a packet"),
    "u4s1a4": LIFE(("cat", "a mammal"), ("lizard", "a reptile")),
    "u4s1a5": LIFE(("tree", "A"), ("mushroom", "B"), ("bacterium", "C"), ("virus", "D")),
    # 4.2 Viruses
    "u4s2r1": VIRUS, "u4s2r2": VIRUS, "u4s2r3": VIRUS, "u4s2r4": VIRUS, "u4s2p01": VIRUS, "u4s2p03": VIRUS, "u4s2p04": VIRUS,
    "u4s2p05": VIRUS, "u4s2p06": VIRUS, "u4s2p07": VIRUS, "u4s2p08": VIRUS, "u4s2p09": VIRUS, "u4s2p13": VIRUS, "u4s2p21": VIRUS, "u4s2p23": VIRUS,
    "v2_s7u04_4_2_02": VIRUS, "u4s2a1": VIRUS, "u4s2a4": VIRUS,
    "u4s2r5": VB, "u4s2p11": VB, "u4s2a2": VB, "u4s2p22": VB, "u4s2a3": VB,
    "u4s2r6": ONE("person", "a sneeze"), "u4s2p10": ONE("person"), "u4s2p18": ONE("person", "a sneeze"),
    # 4.3 How do we classify?
    "u4s3r6": LIFE(("fish", ""), ("bird", ""), ("frog", ""), ("insect", ""), ("fern", ""), ("mushroom", "")),
    "u4s3r8": LIFE(("beetle", "A"), ("beetle", "B")),
    "u4s3p01": LIFE(("fish", ""), ("bird", ""), ("spider", ""), ("crab", ""), ("flower", ""), ("fern", "")),
    "v2_s7u04_4_3_03": LIFE(("whale", "whale"), ("shark", "shark")), "u4s4a2": LIFE(("whale", "whale"), ("shark", "shark")),
    "u4s3p06": LIFE(("cat", "leopard"), ("cat", "snow leopard")),
    "u4s3p08": LIFE(("bird", "rooster"), ("bird", "hen")),
    "u4s3p12": LIFE(("tree", ""), ("bird", ""), ("butterfly", ""), ("frog", ""), ("fern", ""), ("mushroom", "")),
    "u4s3p14": LIFE(("beetle", "green beetle"), ("beetle", "green beetle")),
    "u4s3a2": CATS,
    "u4s3a3": LIFE(("cat", "cat"), ("bird", "bird"), ("fish", "fish"), ("insect", "insect")),
    "s7u04s3h01": ONE("frog", "a tiny brown frog"),
    # 4.4 Plants and animals
    "u4s4r1": PLANTS, "u4s4r2": PLANTS, "u4s4p09": PLANTS, "u4s4p17": PLANTS, "u4s4a5": PLANTS,
    "u4s4r3": VERTS, "u4s4r4": VERTS, "u4s4p21": VERTS, "u4s4a4": VERTS,
    "u4s4r6": LIFE(("spider", "spider"), ("insect", "insect")), "u4s4p23": LIFE(("spider", "A"), ("insect", "B"), ("butterfly", "C"), ("crab", "D")),
    "u4s4r7": LIFE(("snail", ""), ("cat", ""), ("worm", ""), ("fish", "")), "u4s4p02": ONE("fern"), "u4s4p03": ONE("snail"), "u4s4p18": ONE("lizard"),
    "u4s4p10": LIFE(("snail", "A"), ("cat", "B"), ("worm", "C"), ("fish", "D")),
    "u4s4p12": ONE("shark", "a great hammerhead shark"),
    "u4s4p13": ONE("rabbit", "a small rodent on a low island"),
    "u4s4p14": LIFE(("spider", "A"), ("insect", "B"), ("crab", "C"), ("snail", "D")),
    "u4s4p15": ONE("tree", "a mango tree"), "u4s4p22": ONE("tree"),
    "u4s4a1": LIFE(("bat", "bat"), ("bird", "pigeon")),
    "u4s4a3": LIFE(("cat", "cat"), ("lizard", "island lizard")),
    # 4.5 Using keys
    "u4s5r2": INSECTS, "u4s5r3": INSECTS, "u4s5r7": INSECTS, "u4s5p03": INSECTS, "u4s5p04": INSECTS,
    "u4s5r5": LIFE(("spider", ""), ("insect", ""), ("crab", "")), "u4s5r6": LIFE(("beetle", ""), ("insect", ""), ("spider", "")),
    "u4s5p05": LIFE(("conifer", "A"), ("conifer", "B"), ("tree", "C")), "u4s5p06": LIFE(("conifer", "A"), ("conifer", "B"), ("tree", "C")),
    "u4s5p08": LIFE(("bird", "bird"), ("fish", "fish"), ("cat", "dog"), ("frog", "frog")),
    "u4s5p09": ONE("frog"), "u4s5p12": ONE("butterfly"), "u4s5p13": ONE("beetle"), "u4s5p15": ONE("beetle"),
    "u4s5p17": LIFE(("fish", "fish"), ("bird", "bird"), ("cat", "dog")),
    "u4s5p23": LIFE(*[("beetle", "")] * 8, cols=4),
    "u4s5a1": LIFE(("bird", "eagle"), ("shark", "shark"), ("cat", "cat"), ("butterfly", "butterfly")),
    "u4s5a2": LIFE(("cat", "tiger"), ("cat", "lion")),
    "u4s5a3": LEAVES,
}

FIGS.update({   # Unit Tests A and B
    "s7u04v3Aq01": ONE("flower", "a sunflower"), "s7u04v3Aq02": ONE("person"), "s7u04v3Aq03": VIRUS,
    "s7u04v3Aq05": CATS, "s7u04v3Aq06": PLANTS,
    "s7u04v3Aq08": LIFE(("crab", "A"), ("worm", "B"), ("snail", "C"), ("jellyfish", "D")),
    "s7u04v3Aq15": CARD("wheat", "A small brown seed"), "s7u04v3Aq16": CARD("wheat", "Two identical seeds: one damp, one dry"), "s7u04v3Aq17": ONE("flower", "a seedling"),
    "s7u04v3Aq18": LIFE(("fish", "goldfish"), ("frog", "frog"), ("lizard", "lizard"), ("bird", "budgie"), ("rabbit", "hamster")),
    "s7u04v3Aq19": LIFE(("fish", "goldfish"), ("frog", "frog"), ("lizard", "lizard"), ("bird", "budgie"), ("rabbit", "hamster")),
    "s7u04v3Aq20": LIFE(("frog", "frog"), ("lizard", "lizard")),
    "s7u04v3Aq21": VIRUS, "s7u04v3Aq22": VIRUS, "s7u04v3Aq24": ONE("whale", "a whale"), "s7u04v3Aq25": CATS, "s7u04v3Bq03": VIRUS, "s7u04v3Bq06": PLANTS,
    "s7u04v3Bq08": ONE("snail", "a slug is like a snail with no shell"),
    "s7u04v3Bq15": YEAST3, "s7u04v3Bq16": YEAST3, "s7u04v3Bq17": YEAST3,
    "s7u04v3Bq18": ONE("insect", "the unknown animal"), "s7u04v3Bq19": LIFE(("insect", "unknown animal"), ("spider", "spider")), "s7u04v3Bq20": ONE("insect", "the unknown animal"),
    "s7u04v3Bq21": VB, "s7u04v3Bq22": VIRUS, "s7u04v3Bq24": ONE("bat", "a bat"), "s7u04v3Bq25": CARD("car", "A car"),
})
