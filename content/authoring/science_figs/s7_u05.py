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
    "u5s1r1": MICROBES, "u5s1r2": MICROBES, "u5s1r3": MICROBES, "u5s1p04": MICROBES, "u5s1a3": {"kind": "sciLife", "items": [{"a": "yeast", "t": "yeast"}, {"a": "bacterium", "t": "bacteria"}]},
    "u5s1r4": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "u5s1r7": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "u5s1p08": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "u5s1p09": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "u5s1p18": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "v2_s7u05_5_1_02": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]},
    "u5s1r6": LEAFBAGS, "u5s1p13": LEAFBAGS, "u5s1a1": LEAFBAGS,
    "u5s1p02": ONE("bacterium", "Salmonella bacteria"), "u5s1p03": MOULD, "u5s1p17": MOULD, "s7u05s1h02": MOULD,
    "v2_s7u05_5_1_01": LIFE(("leaf", "leaf in dry sand"), ("leaf", "leaf in damp soil")),
    "u5s1p06": ONE("person"), "u5s1p10": ONE("worm", "earthworm"),
    "u5s1p11": LIFE(("tree", ""), ("rabbit", ""), ("grass", ""), ("mushroom", "")), "u5s1p12": LIFE(("tree", ""), ("rabbit", ""), ("grass", ""), ("mushroom", "")),
    "u5s1p14": {"kind": "barchart", "labels": ["at the start", "later"], "values": [200, 110], "ymax": 220, "step": 20, "ylabel": "Mass of leaves (g)", "xlabel": ""},
    "u5s1p15": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]},
    "u5s1a2": {"kind": "linegraph", "x": {"min": 0, "max": 9, "step": 1, "label": "Time (months)"}, "y": {"min": 0, "max": 80, "step": 10, "label": "Mass lost (%)"}, "series": [{"pts": [[0, 0], [1, 20], [3, 45], [6, 61], [9, 70]]}]},
    "u5s1a4": ONE("bacterium", "one bacterium"),
    # 5.2 Food chains and food webs
    "u5s2r1": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "u5s2r2": {"kind": "sciLife", "items": [{"a": "snake", "t": "pythons"}, {"a": "leaf", "t": "banana leaves"}, {"a": "lizard", "t": "chameleons"}, {"a": "insect", "t": "termites"}]},
    "u5s2r3": CHAIN(("phyto", "phytoplankton"), ("shrimp", "zooplankton"), ("fish", "fish"), ("shark", "shark")),
    "u5s2r4": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "u5s2r5": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2r6": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2r7": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2p12": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2p13": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2a1": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]},
    "u5s2r8": {"kind": "flow", "w": 118, "vb": "0 100 480 120", "nodes": [{"x": 70, "y": 160, "t": "small animals"}, {"x": 240, "y": 160, "t": "fish"}, {"x": 410, "y": 160, "t": "penguin"}], "edges": [[0, 1, ""], [1, 2, ""]]},
    "u5s2p01": ONE("tree"), "u5s2p03": ONE("person"), "u5s2p05": ONE("flower"),
    "v2_s7u05_5_2_03": CHAIN(("seeds", "seeds"), ("mouse", "mice"), ("owl", "owls")),
    "v2_s7u05_5_2_04": CHAIN(("grass", "grass"), ("insect", "grasshopper"), ("frog", "frog"), ("snake", "snake"), ("bird", "hawk")),
    "u5s2p07": {"kind": "scene", "h": 230, "boxes": [[230, 120, 20, 66, "#8B5A2B"]], "ovals": [[196, 98, 44, 40, "#7B2D3B"], [284, 98, 44, 40, "#7B2D3B"], [240, 70, 54, 50, "#8E3546"]], "text": [["a copper beech", 240, 208, 18]]},
    "u5s2p08": {"kind": "sciLife", "items": [{"a": "bird", "t": "kingfisher"}, {"a": "snake", "t": "python"}, {"a": "tree", "t": "mangrove plants"}, {"a": "crab", "t": "crab"}]},
    "u5s2p09": CHAIN(("tree", "mangrove"), ("crab", "crab"), ("bird", "kingfisher"), ("snake", "python")),
    "u5s2p11": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "u5s2p14": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]},
    "u5s2p15": {"cols": 4, "title": "a swarm of jellyfish", "kind": "sciLife", "items": [{"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}, {"a": "jellyfish", "t": ""}]}, "u5s2p16": {"kind": "sciWeb", "nodes": [{"t": "phytoplankton", "x": 0.02, "y": 0.5, "a": "phyto"}, {"t": "jellyfish", "x": 0.45, "y": 0.12, "a": "jellyfish"}, {"t": "small fish", "x": 0.45, "y": 0.88, "a": "fish"}, {"t": "turtles", "x": 0.93, "y": 0.12, "a": "turtle"}, {"t": "whales and seals", "x": 0.93, "y": 0.88, "a": "whale"}], "edges": [[0, 1], [0, 2], [1, 3], [2, 4]]}, "u5s2a3": {"kind": "sciWeb", "nodes": [{"t": "phytoplankton", "x": 0.02, "y": 0.5, "a": "phyto"}, {"t": "jellyfish", "x": 0.45, "y": 0.12, "a": "jellyfish"}, {"t": "small fish", "x": 0.45, "y": 0.88, "a": "fish"}, {"t": "turtles", "x": 0.93, "y": 0.12, "a": "turtle"}, {"t": "whales and seals", "x": 0.93, "y": 0.88, "a": "whale"}], "edges": [[0, 1], [0, 2], [1, 3], [2, 4]]},
    "u5s2p17": CARD("bottle", "A cup made of PLA plastic"),
    "u5s2p18": {"kind": "scene", "h": 200, "art": [["@squirrel", 80, 84, 104], ["@snake", 240, 84, 104], ["@eagle", 400, 84, 104]], "text": [["squirrel", 80, 172, 17], ["pit viper", 240, 172, 17], ["eagle", 400, 172, 17]], "arrows": [[136, 84, 184, 84, "#0B2545"], [296, 84, 344, 84, "#0B2545"]]},
    "u5s2a2": CHAIN(("grass", "grass"), ("rabbit", "rabbits"), ("fox", "foxes")),
    "u5s2a4": CHAIN(("algae", "algae"), ("shrimp", "shrimp"), ("jellyfish", "jellyfish"), ("turtle", "turtle"), ("shark", "shark")),
    "s7u05s2h02": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "u5s2a5": FIELD5,
}

FIGS.update({   # Unit Tests A and B
    "s7u05v3Aq01": {"cols": 2, "kind": "sciCards", "cards": [{"icon": "bug", "t": "amoeba"}, {"icon": "bread", "t": "bread mould"}, {"icon": "bacterium", "t": "yoghurt bacterium"}, {"icon": "seaweed", "t": "pondweed"}]},
    "s7u05v3Aq02": ONE("bacterium", "Salmonella"), "s7u05v3Aq03": {"kind": "sciLife", "items": [{"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}]},
    "s7u05v3Aq04": CHAIN(("leaf", "leaf"), ("caterpillar", "caterpillar")), "s7u05v3Aq05": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "s7u05v3Aq06": CHAIN(("rabbit", "rabbit"), ("fox", "fox")), "s7u05v3Aq07": {"kind": "scene", "h": 230, "art": [["@loaf", 240, 98, 160]], "text": [["Making bread", 240, 206, 18]]},
    "s7u05v3Aq08": CHAIN(("shrimp", "tiny sea animals"), ("fish", "fish")),
    "s7u05v3Aq19": {"kind": "sciLife", "items": [{"a": "crab", "t": "crabs"}, {"a": "seaweed", "t": "seaweed"}, {"a": "bird", "t": "seagulls"}, {"a": "snail", "t": "periwinkles"}]},
    "s7u05v3Aq20": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]},
    "s7u05v3Aq21": CHAIN(("leaf", "crop"), ("aphid", "aphids"), ("ladybird", "ladybirds")), "s7u05v3Aq22": CHAIN(("leaf", "crop"), ("aphid", "aphids"), ("ladybird", "ladybirds")),
    "s7u05v3Aq23": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "s7u05v3Aq24": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")),
    "s7u05v3Aq25": {"kind": "sciLife", "items": [{"a": "shrimp", "t": "tiny sea animals"}, {"a": "fish", "t": "a large fish"}]},
    "s7u05v3Bq01": {"kind": "sciCards", "cards": [{"icon": "bug", "t": "amoeba"}, {"icon": "algae", "t": "algae"}]},
    "s7u05v3Bq02": LIFE(("bacterium", "bacteria"), ("bottle", "milk")) if False else ONE("bacterium", "bacteria"),
    "s7u05v3Bq03": {"kind": "sciLife", "items": [{"a": "leafMaple", "t": "dead leaves"}, {"a": "mushroom", "t": "fungi"}, {"a": "bacterium", "t": "bacteria"}, {"a": "worm", "t": "earthworm"}]}, "s7u05v3Bq04": ONE("rabbit"),
    "s7u05v3Bq05": CHAIN(("leaf", "leaves"), ("caterpillar", "caterpillar"), ("bird", "blue tit"), ("bird", "sparrowhawk")),
    "s7u05v3Bq06": CHAIN(("grass", "grass"), ("rabbit", "rabbit"), ("fox", "fox")), "s7u05v3Bq07": {"kind": "sciWeb", "nodes": [{"t": "grass", "x": 0.52, "y": 1, "a": "grass"}, {"t": "grasshopper", "x": 0.22, "y": 0.9, "a": "insect"}, {"t": "rabbit", "x": 0.82, "y": 0.66, "a": "rabbit"}, {"t": "spider", "x": 0, "y": 0.62, "a": "spider"}, {"t": "frog", "x": 0.36, "y": 0.3, "a": "frog"}, {"t": "snake", "x": 0.6, "y": 0, "a": "snake"}, {"t": "hawk", "x": 1, "y": 0.08, "a": "bird"}], "edges": [[0, 1], [0, 2], [1, 4], [1, 3], [3, 4], [4, 5], [2, 5], [2, 6], [5, 6]]}, "s7u05v3Bq08": {"kind": "sciCards", "cards": [{"icon": "thermo", "t": "warmer seas"}, {"icon": "fish", "t": "fewer fish predators"}]},
    "s7u05v3Bq15": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")), "s7u05v3Bq16": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")),
    "s7u05v3Bq17": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")), "s7u05v3Bq18": LIFE(("leaf", "unheated soil"), ("leaf", "heated soil")),
    "s7u05v3Bq19": {"cols": 3, "kind": "sciCards", "cards": [{"icon": "shrimp", "t": "krill"}, {"icon": "whale", "t": "orca"}, {"icon": "phyto", "t": "phytoplankton"}, {"icon": "", "t": "seal"}, {"icon": "fish", "t": "cod"}]},
    "s7u05v3Bq20": {"kind": "sciCards", "cards": [{"icon": "hands", "t": "washing hands after the experiment"}]},
    "s7u05v3Bq21": {"kind": "flow", "w": 118, "vb": "0 100 480 120", "nodes": [{"x": 69, "y": 160, "t": "insect larvae"}, {"x": 240, "y": 160, "t": "fish"}, {"x": 411, "y": 160, "t": "otters"}], "edges": [[0, 1, ""], [1, 2, ""]]}, "s7u05v3Bq22": {"kind": "flow", "w": 118, "vb": "0 100 480 120", "nodes": [{"x": 69, "y": 160, "t": "insect larvae"}, {"x": 240, "y": 160, "t": "fish"}, {"x": 411, "y": 160, "t": "otters"}], "edges": [[0, 1, ""], [1, 2, ""]]},
    "s7u05v3Bq23": {"kind": "sciLife", "items": [{"a": "bacterium", "t": "bacteria"}]}, "s7u05v3Bq25": {"kind": "scene", "h": 230, "art": [["@log", 120, 94, 150], ["@seedling", 360, 94, 150]], "text": [["a fallen branch", 120, 200, 17], ["new plants", 360, 200, 17]]},
})
