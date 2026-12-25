# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 5 Food Chains and Food Webs – question pictures (Dec 2026): drawn organisms joined by arrows
(food → eater). A position the question asks about is left as '?' with no drawing."""
from science_figs.s7_u01 import CARD, BARS
from science_figs.s7_u04 import LIFE, ONE


def CHAIN(*items, title=None):
    o = {"kind": "sciWeb", "chain": [{"a": a, "t": t} if a else {"t": "?"} for a, t in items]}
    if title: o["title"] = title
    return o


def WEB(nodes, edges, title=None):
    o = {"kind": "sciWeb", "nodes": [dict({"t": t, "x": x, "y": y}, **({"a": a} if a else {})) for a, t, x, y in nodes], "edges": edges}
    if title: o["title"] = title
    return o


GWEB = WEB([("grass", "grass", .5, 1), ("insect", "grasshopper", .15, .68), ("rabbit", "rabbit", .85, .68), ("spider", "spider", 0, .25),
            ("frog", "frog", .33, .35), ("snake", "snake", .55, 0), ("bird", "hawk", 1, 0)], [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]])
FIELD5 = WEB([("grass", "grass", .5, 1), ("rabbit", "rabbits", .2, .55), ("insect", "grasshoppers", .8, .55), ("fox", "foxes", 0, 0), ("bird", "eagles", .45, 0), ("bird", "birds", 1, .1)],
             [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 4]])
MICROBES = LIFE(("bacterium", "bacteria"), ("mushroom", "fungi"), ("yeast", "yeast"), ("virus", "viruses"))
DECAY = LIFE(("leaf", "dead leaves"), ("mushroom", "fungi"), ("bacterium", "bacteria"), ("worm", "earthworm"))
LEAFBAGS = CARD("leaf", "Leaves in mesh bags buried in soil")
MOULD = ONE("bread", "mouldy bread")
JELLY = CHAIN(("phyto", "phytoplankton"), ("jellyfish", "jellyfish"), ("turtle", "turtle"))
OCEAN = WEB([("phyto", "phytoplankton", .5, 1), ("jellyfish", "jellyfish", .15, .5), ("fish", "small fish", .85, .5), ("turtle", "turtles", 0, 0), ("whale", "whales and seals", .85, 0)],
            [[0, 1], [0, 2], [1, 3], [2, 4]])

FIGS = {
    # 5.1 Microorganisms as decomposers
    "u5s1r1": MICROBES, "u5s1r2": MICROBES, "u5s1r3": MICROBES, "u5s1p04": MICROBES, "u5s1a3": LIFE(("yeast", "yeast"), ("bread", "bread"), ("bacterium", "yoghurt bacteria")),
    "u5s1r4": DECAY, "u5s1r7": DECAY, "u5s1p08": DECAY, "u5s1p09": DECAY, "u5s1p18": DECAY, "v2_s7u05_5_1_02": DECAY,
    "u5s1r6": LEAFBAGS, "u5s1p13": LEAFBAGS, "u5s1a1": LEAFBAGS,
    "u5s1p02": ONE("bacterium", "Salmonella bacteria"), "u5s1p03": MOULD, "u5s1p17": MOULD, "s7u05s1h02": MOULD,
    "v2_s7u05_5_1_01": LIFE(("leaf", "leaf in dry sand"), ("leaf", "leaf in damp soil")),
    "u5s1p06": ONE("person"), "u5s1p10": ONE("worm", "earthworm"),
    "u5s1p11": LIFE(("tree", ""), ("rabbit", ""), ("grass", ""), ("mushroom", "")), "u5s1p12": LIFE(("tree", ""), ("rabbit", ""), ("grass", ""), ("mushroom", "")),
    "u5s1p14": BARS(["at the start", "later"], [200, 110], 220, 40, "Mass of leaves (g)"),
    "u5s1p15": GWEB,
    "u5s1a2": {"kind": "linegraph", "x": {"min": 0, "max": 9, "step": 1, "label": "Time (months)"}, "y": {"min": 0, "max": 80, "step": 20, "label": "Mass lost (%)"}, "series": [{"pts": [[0, 0], [1, 20], [3, 45], [6, 61], [9, 70]]}]},
    "u5s1a4": ONE("bacterium", "one bacterium"),
    # 5.2 Food chains and food webs
    "u5s2r1": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "u5s2r2": LIFE(("leaf", "banana leaves"), ("insect", "termites"), ("lizard", "chameleons"), ("snake", "pythons")),
    "u5s2r3": CHAIN(("phyto", "phytoplankton"), ("shrimp", "zooplankton"), ("fish", "fish"), ("shark", "shark")),
    "u5s2r4": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "u5s2r5": GWEB, "u5s2r6": GWEB, "u5s2r7": GWEB, "u5s2p12": GWEB, "u5s2p13": GWEB, "u5s2a1": GWEB,
    "u5s2r8": CHAIN(("shrimp", "small animals"), ("fish", "fish"), ("bird", "penguin")),
    "u5s2p01": ONE("tree"), "u5s2p03": ONE("person"), "u5s2p05": ONE("flower"),
    "v2_s7u05_5_2_03": CHAIN(("seeds", "seeds"), ("mouse", "mice"), ("owl", "owls")),
    "v2_s7u05_5_2_04": CHAIN(("grass", "grass"), ("insect", "grasshopper"), ("frog", "frog"), ("snake", "snake"), ("bird", "hawk")),
    "u5s2p07": ONE("tree", "a copper beech has red leaves"),
    "u5s2p08": LIFE(("tree", "mangrove plants"), ("crab", "crab"), ("bird", "kingfisher"), ("snake", "python")),
    "u5s2p09": CHAIN(("tree", "mangrove"), ("crab", "crab"), ("bird", "kingfisher"), ("snake", "python")),
    "u5s2p11": GWEB, "u5s2p14": DECAY,
    "u5s2p15": ONE("jellyfish", "jellyfish swarm"), "u5s2p16": OCEAN, "u5s2a3": OCEAN,
    "u5s2p17": CARD("bottle", "A cup made of PLA plastic"),
    "u5s2p18": CHAIN(("mouse", "squirrel"), ("snake", "pit viper"), ("bird", "eagle")),
    "u5s2a2": CHAIN(("grass", "grass"), ("rabbit", "rabbits"), ("fox", "foxes")),
    "u5s2a4": CHAIN(("algae", "algae"), ("shrimp", "shrimp"), ("jellyfish", "jellyfish"), ("turtle", "turtle"), ("shark", "shark")),
    "s7u05s2h02": DECAY, "u5s2a5": FIELD5,
}

FIGS.update({   # Unit Tests A and B
    "s7u05v3Aq01": LIFE(("bread", "A"), ("bacterium", "B"), ("algae", "C"), ("virus", "D")),
    "s7u05v3Aq02": ONE("bacterium", "Salmonella"), "s7u05v3Aq03": DECAY,
    "s7u05v3Aq04": CHAIN(("leaf", "leaf"), ("caterpillar", "caterpillar")), "s7u05v3Aq05": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "s7u05v3Aq06": CHAIN(("rabbit", "rabbit"), ("fox", "fox")), "s7u05v3Aq07": ONE("bread", "bread dough rising") if False else CARD("bread", "Bread dough rising"),
    "s7u05v3Aq08": CHAIN(("shrimp", "tiny sea animals"), ("fish", "fish")),
    "s7u05v3Aq19": LIFE(("bird", "seagulls"), ("crab", "crabs"), ("snail", "periwinkles"), ("seaweed", "seaweed")),
    "s7u05v3Aq20": DECAY,
    "s7u05v3Aq21": CHAIN(("leaf", "crop"), ("aphid", "aphids"), ("ladybird", "ladybirds")), "s7u05v3Aq22": CHAIN(("leaf", "crop"), ("aphid", "aphids"), ("ladybird", "ladybirds")),
    "s7u05v3Aq23": DECAY, "s7u05v3Aq24": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "s7u05v3Aq25": CHAIN(("shrimp", "tiny sea animals"), ("fish", "small fish"), ("fish", "large fish")),
    "s7u05v3Bq01": LIFE(("algae", "A"), ("bacterium", "B"), ("mushroom", "C"), ("virus", "D")),
    "s7u05v3Bq02": LIFE(("bacterium", "bacteria"), ("bottle", "milk")) if False else ONE("bacterium", "bacteria"),
    "s7u05v3Bq03": DECAY, "s7u05v3Bq04": ONE("rabbit"),
    "s7u05v3Bq05": CHAIN(("leaf", "leaves"), ("caterpillar", "caterpillar"), ("bird", "blue tit"), ("bird", "sparrowhawk")),
    "s7u05v3Bq06": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")), "s7u05v3Bq07": GWEB, "s7u05v3Bq08": ONE("jellyfish", "jellyfish"),
    "s7u05v3Bq15": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")), "s7u05v3Bq16": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")),
    "s7u05v3Bq17": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")), "s7u05v3Bq18": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")),
    "s7u05v3Bq19": LIFE(("shark", ""), ("phyto", ""), ("fish", ""), ("shrimp", "")),
    "s7u05v3Bq20": ONE("bacterium", "soil microorganisms"),
    "s7u05v3Bq21": CHAIN(("worm", "insect larvae"), ("fish", "fish"), ("cat", "otters")), "s7u05v3Bq22": CHAIN(("worm", "insect larvae"), ("fish", "fish"), ("cat", "otters")),
    "s7u05v3Bq23": LIFE(("bacterium", "bacteria in yoghurt"), ("bacterium", "bacteria in soil")), "s7u05v3Bq25": LIFE(("tree", "a dead tree"), ("mushroom", "fungi"), ("bacterium", "bacteria")),
})
