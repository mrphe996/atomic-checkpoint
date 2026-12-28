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
CATS = CARD("cat", "Panthera leo and Panthera tigris")

FIGS = {
    # 4.1 Characteristics of living things
    "u4s1r1": MRS, "u4s1r2": MRS, "u4s1r3": MRS, "u4s1p09": ONE("tree"), "u4s1p14": MRS,
    "u4s1r4": CARD("plant", "A plant in a plastic pot"),
    "u4s1r5": CARD("car", "A car"), "u4s1a1": CARD("plug", "A robot vacuum cleaner on its charger"),
    "u4s1r6": ONE("person"), "u4s1p02": ONE("person"), "u4s1p07": ONE("person"),
    "u4s1r8": BARS(["1", "2", "3", "4"], [4, 6, 9, 11], 12, 2, "Bubbles per minute", "Minute"),
    "u4s1p03": {"kind": "animalcell"}, "u4s1p04": ONE("flower"),
    "u4s1p05": ONE("worm", "an earthworm"), "u4s1p10": {"kind": "scene", "h": 190, "art": [["@lizard", 180, 74, 96], ["@lion", 300, 74, 96], ["@tree", 420, 74, 96]], "text": [["ostrich egg", 60, 158, 16], ["lizard", 180, 158, 16], ["lion", 300, 158, 16], ["tree", 420, 158, 16]], "ovals": [[60, 76, 34, 43, "#0B2545"], [60, 76, 31.5, 40.5, "#FFF3DC"]]},
    "u4s1p13": CARD("bug", "A sundew leaf closing over an insect"),
    "u4s1p17": CARD("plant", "A plant on a windowsill"),
    "u4s1p18": CARD("flame", "A fire"),
    "u4s1p23": {"kind": "balloons", "items": [{"label": "yeast + sugar, warm", "balloon": 0.1}, {"label": "sugar only, warm", "balloon": 0.1}]},
    "u4s1a2": CARD("seeds", "Dry seeds in a packet"), "s7u04s1h01": {"kind": "scene", "h": 230, "art": [["@seeds", 240, 98, 160]], "text": [["Dry bean seeds in a packet", 240, 206, 18]]},
    "u4s1a4": LIFE(("cat", "a mammal"), ("lizard", "a reptile")),
    "u4s1a5": LIFE(("tree", "A"), ("mushroom", "B"), ("bacterium", "C"), ("virus", "D")),
    # 4.2 Viruses
    "u4s2r1": VIRUS, "u4s2r2": VIRUS, "u4s2r3": VIRUS, "u4s2r4": VIRUS, "u4s2p01": VIRUS, "u4s2p03": VIRUS, "u4s2p04": VIRUS,
    "u4s2p05": VIRUS, "u4s2p06": VIRUS, "u4s2p07": VIRUS, "u4s2p08": VIRUS, "u4s2p09": VIRUS, "u4s2p13": VIRUS, "u4s2p21": VIRUS, "u4s2p23": VIRUS,
    "v2_s7u04_4_2_02": VIRUS, "u4s2a1": VIRUS, "u4s2a4": VIRUS,
    "u4s2r5": {"title": "not drawn to the same scale", "kind": "sciLife", "items": [{"a": "virus", "t": "virus"}, {"a": "bacterium", "t": "bacterium"}]}, "u4s2p11": VB, "u4s2a2": VB, "u4s2p22": {"title": "not drawn to the same scale", "kind": "sciLife", "items": [{"a": "virus", "t": "virus"}, {"a": "bacterium", "t": "bacterium"}]}, "u4s2a3": {"title": "not drawn to the same scale", "kind": "sciLife", "items": [{"a": "virus", "t": "virus"}, {"a": "bacterium", "t": "bacterium"}]},
    "u4s2r6": {"kind": "sciLife", "items": [{"a": "person", "t": "person A"}, {"a": "virus", "t": "virus"}, {"a": "person", "t": "person B"}]}, "u4s2p10": ONE("person"), "u4s2p18": {"kind": "sciLife", "items": [{"a": "person", "t": "person A"}, {"a": "virus", "t": "virus"}, {"a": "person", "t": "person B"}]},
    # 4.3 How do we classify?
    "u4s3r6": LIFE(("fish", ""), ("bird", ""), ("frog", ""), ("insect", ""), ("fern", ""), ("mushroom", "")),
    "u4s3r8": {"kind": "sciLife", "items": [{"a": "beetle", "t": ""}, {"a": "frog", "t": ""}, {"a": "cat", "t": ""}, {"a": "bird", "t": ""}]},
    "u4s3p01": LIFE(("fish", ""), ("bird", ""), ("spider", ""), ("crab", ""), ("flower", ""), ("fern", "")),
    "v2_s7u04_4_3_03": LIFE(("whale", "whale"), ("shark", "shark")), "u4s4a2": LIFE(("whale", "whale"), ("shark", "shark")),
    "u4s3p06": {"kind": "sciCards", "cards": [{"t": "leopard", "d": "Panthera pardus"}, {"t": "snow leopard", "d": "Panthera uncia"}]},
    "u4s3p08": {"kind": "scene", "h": 230, "art": [["@rooster", 120, 96, 150], ["@hen", 360, 96, 150]], "text": [["rooster", 120, 200, 18], ["hen", 360, 200, 18]]},
    "u4s3p12": LIFE(("tree", ""), ("bird", ""), ("butterfly", ""), ("frog", ""), ("fern", ""), ("mushroom", "")),
    "u4s3p14": {"kind": "sciLife", "items": [{"a": "beetle", "t": ""}, {"a": "frog", "t": ""}, {"a": "cat", "t": ""}, {"a": "bird", "t": ""}]},
    "u4s3a2": {"kind": "scene", "h": 230, "art": [["@lion", 130, 86, 150], ["@tiger", 350, 86, 150]], "text": [["lion", 130, 180, 18], ["Panthera leo", 130, 206, 16], ["tiger", 350, 180, 18], ["Panthera tigris", 350, 206, 16]]},
    "u4s3a3": LIFE(("cat", "cat"), ("bird", "bird"), ("fish", "fish"), ("insect", "insect")),
    "s7u04s3h01": {"kind": "scene", "h": 230, "boxes": [[0, 0, 480, 184, "#CFE8FB"]], "ovals": [[125, 98, 96, 58, "#A9D18E"], [79, 88, 12, 8, "#8B5E34"], [73, 81, 4, 4, "#8B5E34"], [85, 81, 4, 4, "#8B5E34"], [73, 81, 1.6, 1.6, "#111111"], [85, 81, 1.6, 1.6, "#111111"], [133, 72, 12, 8, "#8B5E34"], [127, 65, 4, 4, "#8B5E34"], [139, 65, 4, 4, "#8B5E34"], [127, 65, 1.6, 1.6, "#111111"], [139, 65, 1.6, 1.6, "#111111"], [169, 112, 12, 8, "#8B5E34"], [163, 105, 4, 4, "#8B5E34"], [175, 105, 4, 4, "#8B5E34"], [163, 105, 1.6, 1.6, "#111111"], [175, 105, 1.6, 1.6, "#111111"], [113, 122, 12, 8, "#8B5E34"], [107, 115, 4, 4, "#8B5E34"], [119, 115, 4, 4, "#8B5E34"], [107, 115, 1.6, 1.6, "#111111"], [119, 115, 1.6, 1.6, "#111111"], [355, 98, 96, 58, "#A9D18E"], [309, 88, 12, 8, "#8B5E34"], [303, 81, 4, 4, "#8B5E34"], [315, 81, 4, 4, "#8B5E34"], [303, 81, 1.6, 1.6, "#111111"], [315, 81, 1.6, 1.6, "#111111"], [363, 72, 12, 8, "#8B5E34"], [357, 65, 4, 4, "#8B5E34"], [369, 65, 4, 4, "#8B5E34"], [357, 65, 1.6, 1.6, "#111111"], [369, 65, 1.6, 1.6, "#111111"], [399, 112, 12, 8, "#8B5E34"], [393, 105, 4, 4, "#8B5E34"], [405, 105, 4, 4, "#8B5E34"], [393, 105, 1.6, 1.6, "#111111"], [405, 105, 1.6, 1.6, "#111111"], [343, 122, 12, 8, "#8B5E34"], [337, 115, 4, 4, "#8B5E34"], [349, 115, 4, 4, "#8B5E34"], [337, 115, 1.6, 1.6, "#111111"], [349, 115, 1.6, 1.6, "#111111"]], "lines": [[70, 92, 64, 98, "#8B5E34", 3], [88, 92, 94, 98, "#8B5E34", 3], [124, 76, 118, 82, "#8B5E34", 3], [142, 76, 148, 82, "#8B5E34", 3], [160, 116, 154, 122, "#8B5E34", 3], [178, 116, 184, 122, "#8B5E34", 3], [104, 126, 98, 132, "#8B5E34", 3], [122, 126, 128, 132, "#8B5E34", 3], [300, 92, 294, 98, "#8B5E34", 3], [318, 92, 324, 98, "#8B5E34", 3], [354, 76, 348, 82, "#8B5E34", 3], [372, 76, 378, 82, "#8B5E34", 3], [390, 116, 384, 122, "#8B5E34", 3], [408, 116, 414, 122, "#8B5E34", 3], [334, 126, 328, 132, "#8B5E34", 3], [352, 126, 358, 132, "#8B5E34", 3]], "text": [["island 1", 125, 208, 17], ["island 2", 355, 208, 17]]},
    # 4.4 Plants and animals
    "u4s4r1": PLANTS, "u4s4r2": PLANTS, "u4s4p09": PLANTS, "u4s4p17": PLANTS, "u4s4a5": PLANTS,
    "u4s4r3": VERTS, "u4s4r4": {"kind": "sciLife", "items": [{"a": "fish", "t": ""}, {"a": "frog", "t": ""}, {"a": "lizard", "t": ""}, {"a": "bird", "t": ""}, {"a": "cat", "t": ""}]}, "u4s4p21": VERTS, "u4s4a4": VERTS,
    "u4s4r6": LIFE(("spider", "spider"), ("insect", "insect")), "u4s4p23": LIFE(("spider", "A"), ("insect", "B"), ("butterfly", "C"), ("crab", "D")),
    "u4s4r7": LIFE(("snail", ""), ("cat", ""), ("worm", ""), ("fish", "")), "u4s4p02": ONE("fern"), "u4s4p03": ONE("snail"), "u4s4p18": ONE("lizard"),
    "u4s4p10": LIFE(("snail", "A"), ("cat", "B"), ("worm", "C"), ("fish", "D")),
    "u4s4p12": {"kind": "sciLife", "items": [{"a": "shark", "t": "a shark"}]},
    "u4s4p13": {"kind": "sciLife", "items": [{"a": "mouse", "t": "a small rodent"}]},
    "u4s4p14": {"kind": "sciLife", "items": [{"a": "spider", "t": "spider"}, {"a": "insect", "t": "ant"}, {"a": "crab", "t": "crab"}, {"a": "snail", "t": "snail"}]},
    "u4s4p15": ONE("tree", "a mango tree"), "u4s4p22": ONE("tree"),
    "u4s4a1": LIFE(("bat", "bat"), ("bird", "pigeon")),
    "u4s4a3": LIFE(("cat", "cat"), ("lizard", "island lizard")),
    # 4.5 Using keys
    "u4s5r2": INSECTS, "u4s5r3": INSECTS, "u4s5r7": INSECTS, "u4s5p03": {"kind": "flow", "w": 104, "nodes": [{"x": 250, "y": 28, "t": "Wings?"}, {"x": 130, "y": 104, "t": "Wing cover?"}, {"x": 372, "y": 104, "t": "Long antennae?"}, {"x": 70, "y": 184, "t": "Rounded body?"}, {"x": 190, "y": 184, "t": "moth", "c": "#DFF4EA"}, {"x": 312, "y": 184, "t": "silverfish", "c": "#DFF4EA"}, {"x": 425, "y": 184, "t": "flea", "c": "#DFF4EA"}, {"x": 60, "y": 268, "t": "ladybird", "c": "#DFF4EA"}, {"x": 180, "y": 268, "t": "cockroach", "c": "#DFF4EA"}], "edges": [[0, 1, "yes"], [0, 2, "no"], [1, 3, "yes"], [1, 4, "no"], [2, 5, "yes"], [2, 6, "no"], [3, 7, "yes"], [3, 8, "no"]]}, "u4s5p04": {"kind": "flow", "w": 104, "nodes": [{"x": 250, "y": 28, "t": "Wings?"}, {"x": 130, "y": 104, "t": "Wing cover?"}, {"x": 372, "y": 104, "t": "Long antennae?"}, {"x": 70, "y": 184, "t": "Rounded body?"}, {"x": 190, "y": 184, "t": "moth", "c": "#DFF4EA"}, {"x": 312, "y": 184, "t": "silverfish", "c": "#DFF4EA"}, {"x": 425, "y": 184, "t": "flea", "c": "#DFF4EA"}, {"x": 60, "y": 268, "t": "ladybird", "c": "#DFF4EA"}, {"x": 180, "y": 268, "t": "cockroach", "c": "#DFF4EA"}], "edges": [[0, 1, "yes"], [0, 2, "no"], [1, 3, "yes"], [1, 4, "no"], [2, 5, "yes"], [2, 6, "no"], [3, 7, "yes"], [3, 8, "no"]]},
    "u4s5r5": LIFE(("spider", ""), ("insect", ""), ("crab", "")), "u4s5r6": LIFE(("beetle", ""), ("insect", ""), ("spider", "")),
    "u4s5p05": LIFE(("conifer", "A"), ("conifer", "B"), ("tree", "C")), "u4s5p06": {"kind": "flow", "w": 88, "nodes": [{"x": 210, "y": 24, "t": "Cones?"}, {"x": 100, "y": 94, "t": "yew", "c": "#DFF4EA"}, {"x": 310, "y": 94, "t": "Large cones?"}, {"x": 210, "y": 164, "t": "juniper", "c": "#DFF4EA"}, {"x": 390, "y": 164, "t": "Broad leaves?"}, {"x": 300, "y": 234, "t": "kauri", "c": "#DFF4EA"}, {"x": 430, "y": 234, "t": "Needle-like?"}, {"x": 336, "y": 300, "t": "pine", "c": "#DFF4EA"}, {"x": 430, "y": 300, "t": "cycad", "c": "#DFF4EA"}], "edges": [[0, 1, "no"], [0, 2, "yes"], [2, 3, "no"], [2, 4, "yes"], [4, 5, "yes"], [4, 6, "no"], [6, 7, "yes"], [6, 8, "no"]]},
    "u4s5p08": {"kind": "sciLife", "items": [{"a": "bird", "t": "bird"}, {"a": "fish", "t": "fish"}, {"a": "dog", "t": "dog"}, {"a": "frog", "t": "frog"}]},
    "u4s5p09": ONE("frog"), "u4s5p12": ONE("butterfly"), "u4s5p13": ONE("beetle"), "u4s5p15": ONE("beetle"),
    "u4s5p17": {"kind": "sciLife", "items": [{"a": "fish", "t": "fish"}, {"a": "bird", "t": "bird"}, {"a": "dog", "t": "dog"}]},
    "u4s5p23": LIFE(*[("beetle", "")] * 8, cols=4),
    "u4s5a1": LIFE(("bird", "eagle"), ("shark", "shark"), ("cat", "cat"), ("butterfly", "butterfly")),
    "u4s5a2": {"kind": "scene", "h": 230, "art": [["@tiger", 120, 100, 160], ["@lion", 360, 100, 160]], "text": [["tiger", 120, 206, 18], ["lion", 360, 206, 18]]},
    "u4s5a3": LEAVES,
}

FIGS.update({   # Unit Tests A and B
    "s7u04v3Aq01": ONE("flower", "a sunflower"), "s7u04v3Aq02": ONE("person"), "s7u04v3Aq03": VIRUS,
    "s7u04v3Aq05": {"kind": "scene", "h": 230, "art": [["@lion", 240, 98, 160]], "text": [["Panthera leo", 240, 206, 18]]}, "s7u04v3Aq06": PLANTS,
    "s7u04v3Aq08": {"kind": "sciLife", "items": [{"a": "crab", "t": "crab"}, {"a": "worm", "t": "earthworm"}, {"a": "snail", "t": "snail"}, {"a": "jellyfish", "t": "jellyfish"}]},
    "s7u04v3Aq15": {"kind": "scene", "h": 200, "ovals": [[240, 84, 54.400000000000006, 35.2, "#4E342E"], [240, 84, 48.0, 28.8, "#9C6B3C"], [225.6, 74.4, 14.4, 6.4, "#C49A6C"]], "text": [["A small brown object from the garden", 240, 172, 18]]}, "s7u04v3Aq16": {"kind": "scene", "h": 220, "boxes": [[290, 58, 140, 84, "#F3E9D2", "#8A5A3B"]], "ovals": [[120, 122, 86, 24, "#8A94A6"], [120, 116, 86, 24, "#BFE3F7"], [120, 104, 34, 22, "#4E342E"], [120, 104, 30, 18, "#9C6B3C"], [111, 98, 9, 4, "#C49A6C"], [360, 112, 34, 22, "#4E342E"], [360, 112, 30, 18, "#9C6B3C"], [351, 106, 9, 4, "#C49A6C"]], "text": [["damp", 120, 176, 18], ["in a dry box", 360, 176, 18], ["two identical seeds", 240, 204, 16]]}, "s7u04v3Aq17": {"kind": "sciCards", "cards": [{"icon": "plant", "t": "a seedling"}]},
    "s7u04v3Aq18": {"kind": "scene", "h": 170, "art": [["@fish", 48, 66, 90], ["@frog", 144, 66, 90], ["@lizard", 240, 66, 90], ["@bird", 336, 66, 90], ["@hamster", 432, 66, 90]], "text": [["goldfish", 48, 142, 16], ["frog", 144, 142, 16], ["lizard", 240, 142, 16], ["budgie", 336, 142, 16], ["hamster", 432, 142, 16]]},
    "s7u04v3Aq19": {"kind": "scene", "h": 170, "art": [["@fish", 48, 66, 90], ["@frog", 144, 66, 90], ["@lizard", 240, 66, 90], ["@bird", 336, 66, 90], ["@hamster", 432, 66, 90]], "text": [["goldfish", 48, 142, 16], ["frog", 144, 142, 16], ["lizard", 240, 142, 16], ["budgie", 336, 142, 16], ["hamster", 432, 142, 16]]},
    "s7u04v3Aq20": LIFE(("frog", "frog"), ("lizard", "lizard")),
    "s7u04v3Aq21": VIRUS, "s7u04v3Aq22": VIRUS, "s7u04v3Aq24": ONE("whale", "a whale"), "s7u04v3Aq25": CATS, "s7u04v3Bq03": VIRUS, "s7u04v3Bq06": PLANTS,
    "s7u04v3Bq08": {"kind": "scene", "h": 210, "ovals": [[232, 128, 122, 19, "#C9A27A"], [205, 114, 62, 20, "#B98B5E"], [338, 116, 24, 17, "#C9A27A"], [362, 74, 5, 5, "#0B2545"], [344, 72, 5, 5, "#0B2545"]], "lines": [[350, 104, 362, 76, "#0B2545", 3], [338, 102, 344, 74, "#0B2545", 3]], "text": [["a slug", 240, 184, 18]]},
    "s7u04v3Bq15": YEAST3, "s7u04v3Bq16": YEAST3, "s7u04v3Bq17": YEAST3,
    "s7u04v3Bq18": ONE("insect", "the unknown animal"), "s7u04v3Bq19": LIFE(("insect", "unknown animal"), ("spider", "spider")), "s7u04v3Bq20": ONE("insect", "the unknown animal"),
    "s7u04v3Bq21": VB, "s7u04v3Bq22": VIRUS, "s7u04v3Bq24": ONE("bat", "a bat"), "s7u04v3Bq25": CARD("car", "A car"),
})
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u4s1n03", {"kind": "scene", "h": 230, "art": [["@tortoise", 240, 100, 170]], "text": [["a tortoise", 240, 206, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
