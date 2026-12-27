# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 13 Earth Processes – question pictures (Dec 2026): the Earth's layers (letters when a layer is asked for),
plate boundaries seen from above, the water cycle with lettered arrows, air composition, the Mauna Loa CO2 graph."""
from science_figs.s7_u01 import CARD, CARDS, BARS, CO2

EARTH_L, EARTH_N = {"kind": "sciEarth", "letters": True}, {"kind": "sciEarth", "names": True}
WATER = {"kind": "sciWater"}
BND = lambda t, l=("plate", "plate"): {"kind": "sciBoundary", "type": t, "labels": list(l)}
CONV = {"kind": "plates", "boundary": "convergent"}
AIRBARS = BARS(["nitrogen", "oxygen", "argon", "CO₂"], [78, 21, 0.9, 0.04], 80, 20, "% of dry air")
GREEN = {"kind": "sciGreenhouse"}

FIGS = {}
for ids, f in [
    # 13.1 Structure of the Earth
    ("v2_s7u13_13_1_01", EARTH_L),
    ("u13s1r5 u13s1p08 u13s1p16", CARD("mountain", "Continents and ocean floor")), ("u13s1r7 u13s1p11 u13s1p17", {"kind": "globe"}) if False else ("u13s1r7 u13s1p11 u13s1p17", CARD("globe", "The Earth's surface")),
    ("u13s1p06 u13s1p07 u13s1p14 u13s1a3", BND("apart")),
    ("u13s1p09", CARD("volcano", "Hot springs and geothermal power")), ("u13s1a1 s7u13s2h02", CARD("globe", "South America and Africa on a map")),
    ("u13s1a4", EARTH_N),
    # 13.2 Movement of tectonic plates
    ("u13s2r1 u13s2p11 u13s2p23", CARDS(("", "A: plates move apart"), ("", "B: plates move together"), ("", "C: plates slide past"))) if False else ("u13s2r1", None),
    ("u13s2r3 u13s2a4 u13s2p17", BND("past")), ("u13s2r4 u13s2r5 u13s2p06 u13s2p09", CARD("volcano", "A volcano erupting")),
    ("u13s2r2 u13s2p02 u13s2p04 u13s2a2 s7u13s2h01", CARD("mountain", "An earthquake shakes a town")),
    ("u13s2p14", BND("together", ("Indian Plate", "Eurasian Plate"))),
    ("u13s2r8 v2_s7u13_13_2_02 u13s2p16", CARD("globe", "Earthquakes and volcanoes on a world map")),
    ("u13s2p07 u13s2p15", CARD("volcano", "Mount Vesuvius, Italy")), ("u13s2p08", CARD("volcano", "Active volcanoes")), ("u13s2p10", BND("apart")),
    ("u13s2p12", CARD("volcano", "A geothermal power plant")), ("u13s2a1", CARDS(("volcano", "a volcano"), ("mountain", "fold mountains"))), ("u13s2a3", CARD("volcano", "Farms near a volcano")),
    # 13.3 The Earth's atmosphere
    ("u13s3r3 u13s3r8", CARD("cloudrain", "A humid day")), ("u13s3r4", CARDS(("volcano", "a volcano erupting"), ("factory", "a factory chimney"), ("car", "car exhaust"), ("leaf", "living things respiring"))),
    ("u13s3r5", CARD("smoke", "A forest being cleared and burned")), ("u13s3p15", GREEN), ("u13s3r7", CARD("car", "Traffic in a city")),
    ("u13s3p06", CARD("volcano", "A volcanic eruption")), ("u13s3p07 u13s3p18 u13s3a3", CARD("satellite", "OCO-3 on the space station")),
    ("u13s3p08", CARD("factory", "Burning fossil fuels")), ("u13s3p10 u13s3p11 u13s3p21", AIRBARS),
    ("u13s3p22 u13s3a5", CO2), ("u13s3a2", {"kind": "linegraph", "x": {"min": 2016, "max": 2020, "step": 1, "label": "Year"}, "y": {"min": 395, "max": 420, "step": 5, "label": "CO₂ in air (parts per million)"}, "series": [{"dots": False, "pts": [[2016, 402.6], [2016.37, 407.7], [2016.71, 401.0], [2017, 406.2], [2017.37, 409.7], [2017.71, 403.4], [2018, 408.0], [2018.37, 411.2], [2018.71, 405.5], [2019, 410.9], [2019.37, 414.7], [2019.71, 408.5], [2020, 413.4]]}]}), ("u13s3p13", CARD("leaf", "A tropical forest")), ("u13s3a1", CARD("car", "A busy city")),
    # 13.4 The water cycle
    ("u13s4r2 u13s4p07", WATER), ("u13s4r3 u13s4r4 u13s4r5", CARD("cloudrain", "Clouds and rain")),
    ("u13s4r7", WATER), ("u13s4r8 u13s4p09 u13s4a1", CARD("beaker", "Warm water in a glass, cling film and ice on top")),
    ("v2_s7u13_13_4_04 u13s4p11", CARD("sun", "A puddle on a sunny day")), ("u13s4p08", WATER),
    ("u13s4p12", BARS(["M", "T", "W", "T", "F", "S", "S"], [0, 12, 3, 0, 8, 10, 2], 15, 5, "Rain (mm)")), ("u13s4p15 s7u13s4h01", CARD("cloudrain", "Snow or rain?")),
    ("u13s4a2", CARD("leaf", "A forest")), ("u13s4a3", CARD("", "A 20 m² roof in the rain")), ("u13s4a4", WATER),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u13v3Bq01", EARTH_L), ("s7u13v3Aq04 s7u13v3Bq04", CARD("mountain", "An earthquake under a town")),
    ("s7u13v3Aq07", WATER),
    ("s7u13v3Aq15 s7u13v3Aq16", EARTH_N), ("s7u13v3Aq17 s7u13v3Aq18 s7u13v3Aq19 s7u13v3Aq20", CARD("sun", "Dishes of water around the school")),
    ("s7u13v3Aq21", {"kind": "plates", "boundary": "divergent"}), ("s7u13v3Aq22", BND("apart")), ("s7u13v3Aq24", WATER),
    ("s7u13v3Aq25", CARD("volcano", "A large eruption")), ("s7u13v3Bq02 s7u13v3Bq03", CARD("globe", "The Earth's crust")),
    ("s7u13v3Bq05", CARD("globe", "Earthquakes and volcanoes on a world map")), ("s7u13v3Bq06", CARD("", "A diver's air tank")),
    ("s7u13v3Bq07", CARD("cloudrain", "A damp, sticky day")), ("s7u13v3Bq15 s7u13v3Bq16 s7u13v3Bq17", CARD("hands", "Layers of clay pressed from both ends")),
    ("s7u13v3Bq18 s7u13v3Bq19 s7u13v3Bq20", CARD("sun", "A sealed bag of water on a sunny window")), ("s7u13v3Bq21", BND("together", ("Indian Plate", "Eurasian Plate"))),
    ("s7u13v3Bq22", CARDS(("factory", "burning fossil fuels"), ("leaf", "cutting down forests"))), ("s7u13v3Bq23", EARTH_N),
    ("s7u13v3Bq24", CARDS(("cloudrain", "a concrete town on a hill"), ("leaf", "a forest village"))), ("s7u13v3Bq25", CARDS(("volcano", "volcanoes"), ("person", "animals"), ("factory", "factories"))),
]:
    for i in ids.split(): FIGS[i] = f
FIGS["u13s1r5"] = {"kind": "scene", "h": 230, "boxes": [[30, 120, 420, 62, "#E0855B"], [240, 70, 210, 30, "#7FC0EE"], [240, 98, 210, 24, "#A9B2C3"], [30, 52, 212, 96, "#C9A66B"]], "lines": [[240, 54, 240, 148, "#5B3A1E", 2]], "text": [["continental crust", 136, 104, 16], ["sea", 345, 85, 15], ["oceanic crust", 345, 111, 14], ["mantle", 345, 154, 16], ["Continents and ocean floor", 240, 208, 18]]}
FIGS["u13s1p09"] = {"kind": "scene", "h": 230, "art": [["@hotsprings", 240, 98, 160]], "text": [["Hot springs use geothermal energy", 240, 206, 18]]}
FIGS["u13s2r2"] = {"kind": "scene", "h": 230, "art": [["@earthquake", 240, 98, 160]], "text": [["An earthquake shakes a town", 240, 206, 18]]}
FIGS["u13s2p04"] = {"kind": "scene", "h": 230, "art": [["@earthquake", 240, 98, 160]], "text": [["An earthquake shakes a town", 240, 206, 18]]}
FIGS["s7u13s2h01"] = {"kind": "scene", "h": 230, "art": [["@earthquake", 240, 98, 160]], "text": [["An earthquake shakes a town", 240, 206, 18]]}
FIGS["u13s2a2"] = {"kind": "scene", "h": 230, "art": [["@earthquake", 240, 98, 160]], "text": [["An earthquake shakes a town", 240, 206, 18]]}
FIGS["u13s2a3"] = {"kind": "scene", "h": 190, "art": [["@activevolcano", 120, 78, 92], ["@house", 360, 78, 92]], "text": [["an active volcano", 120, 154, 17], ["people's homes", 360, 154, 17]]}
FIGS["u13s2p12"] = {"kind": "scene", "h": 230, "boxes": [[150, 84, 130, 82, "#E7EBF2", "#222222"], [168, 104, 24, 24, "#9BD0F5", "#222222"], [206, 104, 24, 24, "#9BD0F5", "#222222"], [300, 62, 46, 104, "#D5DDE8", "#222222"], [100, 164, 290, 10, "#7DB36A"]], "ovals": [[324, 46, 22, 12, "#D9E0E8"], [344, 32, 20, 11, "#E3E8EF"], [366, 20, 16, 9, "#EDF1F5"]], "text": [["A geothermal power plant", 240, 206, 18]]}
FIGS["u13s3r4"] = CARDS(("volcano", "volcanic eruption"), ("car", "car exhaust"), ("dog", "animals respiring"), ("factory", "power station"))
FIGS["u13s3r5"] = {"kind": "scene", "h": 190, "art": [["@wildfire", 120, 78, 92], ["@tree", 360, 78, 92]], "text": [["burning forests", 120, 154, 17], ["planting trees", 360, 154, 17]]}
FIGS["u13s3r8"] = CARD("sun", "A warm, humid day")
FIGS["u13s3p07"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["OCO-3 on the space station", 240, 206, 18]]}
FIGS["u13s3p18"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["OCO-3 on the space station", 240, 206, 18]]}
FIGS["u13s3a3"] = {"kind": "scene", "h": 230, "art": [["@satellite", 240, 98, 160]], "text": [["OCO-3 on the space station", 240, 206, 18]]}
FIGS["u13s3p13"] = {"kind": "scene", "h": 210, "art": [["@tree", 130, 86, 120], ["@tree", 240, 86, 120], ["@tree", 350, 86, 120]], "text": [["A tropical forest", 240, 188, 18]]}
FIGS["u13s3a1"] = {"kind": "scene", "h": 230, "art": [["@trafficjam", 240, 98, 160]], "text": [["Traffic in a busy city", 240, 206, 18]]}
FIGS["u13s4a3"] = CARDS(("cloudrain", "15 mm of rain"), ("house", "a 20 m² roof"))
FIGS["u13s4a1"] = CARDS(("beaker", "a glass of warm water"), ("ice", "ice cubes"))
FIGS["u13s4a2"] = {"kind": "scene", "h": 230, "art": [["@deforestation", 240, 98, 160]], "text": [["Cutting down a forest", 240, 206, 18]]}
FIGS["s7u13v3Aq17"] = {"kind": "scene", "h": 190, "ovals": [[84, 92, 54, 20, "#5B6478"], [84, 88, 54, 20, "#E7EBF2"], [84, 88, 44, 15, "#8CC8F0"], [240, 92, 54, 20, "#5B6478"], [240, 88, 54, 20, "#E7EBF2"], [240, 88, 44, 15, "#8CC8F0"], [396, 92, 54, 20, "#5B6478"], [396, 88, 54, 20, "#E7EBF2"], [396, 88, 44, 15, "#8CC8F0"]], "text": [["dish 1", 84, 140, 17], ["dish 2", 240, 140, 17], ["dish 3", 396, 140, 17], ["dishes of water in different places in school", 240, 172, 16]]}
FIGS["s7u13v3Aq18"] = {"kind": "scene", "h": 190, "ovals": [[84, 92, 54, 20, "#5B6478"], [84, 88, 54, 20, "#E7EBF2"], [84, 88, 44, 15, "#8CC8F0"], [240, 92, 54, 20, "#5B6478"], [240, 88, 54, 20, "#E7EBF2"], [240, 88, 44, 15, "#8CC8F0"], [396, 92, 54, 20, "#5B6478"], [396, 88, 54, 20, "#E7EBF2"], [396, 88, 44, 15, "#8CC8F0"]], "text": [["dish 1", 84, 140, 17], ["dish 2", 240, 140, 17], ["dish 3", 396, 140, 17], ["dishes of water in different places in school", 240, 172, 16]]}
FIGS["s7u13v3Aq19"] = {"kind": "scene", "h": 190, "ovals": [[84, 92, 54, 20, "#5B6478"], [84, 88, 54, 20, "#E7EBF2"], [84, 88, 44, 15, "#8CC8F0"], [240, 92, 54, 20, "#5B6478"], [240, 88, 54, 20, "#E7EBF2"], [240, 88, 44, 15, "#8CC8F0"], [396, 92, 54, 20, "#5B6478"], [396, 88, 54, 20, "#E7EBF2"], [396, 88, 44, 15, "#8CC8F0"]], "text": [["dish 1", 84, 140, 17], ["dish 2", 240, 140, 17], ["dish 3", 396, 140, 17], ["dishes of water in different places in school", 240, 172, 16]]}
FIGS["s7u13v3Aq20"] = {"kind": "scene", "h": 190, "ovals": [[84, 92, 54, 20, "#5B6478"], [84, 88, 54, 20, "#E7EBF2"], [84, 88, 44, 15, "#8CC8F0"], [240, 92, 54, 20, "#5B6478"], [240, 88, 54, 20, "#E7EBF2"], [240, 88, 44, 15, "#8CC8F0"], [396, 92, 54, 20, "#5B6478"], [396, 88, 54, 20, "#E7EBF2"], [396, 88, 44, 15, "#8CC8F0"]], "text": [["dish 1", 84, 140, 17], ["dish 2", 240, 140, 17], ["dish 3", 396, 140, 17], ["dishes of water in different places in school", 240, 172, 16]]}
FIGS["s7u13v3Bq04"] = {"kind": "scene", "h": 230, "boxes": [[50, 74, 380, 110, "#B08D5E"], [50, 70, 380, 9, "#7DB36A"]], "art": [["@house", 206, 42, 56], ["@house", 274, 42, 56]], "lines": [[240, 82, 240, 148, "#222222", 3]], "ovals": [[240, 160, 11, 11, "#222222"], [240, 160, 8, 8, "#E5484D"]], "text": [["15 km", 276, 116, 16], ["?", 268, 164, 20], ["The rocks first broke here", 240, 208, 17]]}
FIGS["s7u13v3Bq06"] = {"kind": "scene", "h": 230, "art": [["@diver", 240, 98, 160]], "text": [["A diver with an air tank", 240, 206, 18]]}
FIGS["s7u13v3Bq07"] = CARD("report", "Weather report: the air feels damp and sticky")
FIGS["s7u13v3Bq16"] = {"kind": "scene", "h": 200, "boxes": [[130, 44, 220, 22, "#E57373", "#8E3B3B"], [130, 66, 220, 22, "#F7D35A", "#8E3B3B"], [130, 88, 220, 22, "#64B5F6", "#8E3B3B"], [130, 110, 220, 22, "#81C784", "#8E3B3B"]], "arrows": [[34, 88, 114, 88, "#222222"], [446, 88, 366, 88, "#222222"]], "text": [["Layers of clay pressed from both ends", 240, 172, 17]]}
FIGS["s7u13v3Bq17"] = {"kind": "scene", "h": 200, "boxes": [[130, 44, 220, 22, "#E57373", "#8E3B3B"], [130, 66, 220, 22, "#F7D35A", "#8E3B3B"], [130, 88, 220, 22, "#64B5F6", "#8E3B3B"], [130, 110, 220, 22, "#81C784", "#8E3B3B"]], "arrows": [[34, 88, 114, 88, "#222222"], [446, 88, 366, 88, "#222222"]], "text": [["Layers of clay pressed from both ends", 240, 172, 17]]}
FIGS["s7u13v3Bq18"] = {"kind": "scene", "h": 230, "boxes": [[120, 8, 240, 172, "#DDF1FC", "#8A5A3B"], [186, 40, 108, 124, "#F7FCFF", "#5B6478"], [190, 122, 100, 38, "#8CC8F0"], [222, 30, 36, 16, "#F2D49B", "#B08D5E"]], "ovals": [[154, 40, 16, 16, "#F3BF69"]], "lines": [[154, 16, 154, 10, "#F08A4B", 3], [131, 40, 126, 40, "#F08A4B", 3], [137, 23, 133, 19, "#F08A4B", 3], [171, 57, 175, 61, "#F08A4B", 3], [137, 57, 133, 61, "#F08A4B", 3], [154, 63, 154, 68, "#F08A4B", 3]], "text": [["A sealed bag of water on a sunny window", 240, 206, 17]]}
FIGS["s7u13v3Bq19"] = {"kind": "scene", "h": 230, "boxes": [[120, 8, 240, 172, "#DDF1FC", "#8A5A3B"], [186, 40, 108, 124, "#F7FCFF", "#5B6478"], [190, 122, 100, 38, "#8CC8F0"], [222, 30, 36, 16, "#F2D49B", "#B08D5E"]], "ovals": [[154, 40, 16, 16, "#F3BF69"]], "lines": [[154, 16, 154, 10, "#F08A4B", 3], [131, 40, 126, 40, "#F08A4B", 3], [137, 23, 133, 19, "#F08A4B", 3], [171, 57, 175, 61, "#F08A4B", 3], [137, 57, 133, 61, "#F08A4B", 3], [154, 63, 154, 68, "#F08A4B", 3]], "text": [["A sealed bag of water on a sunny window", 240, 206, 17]]}
FIGS["s7u13v3Bq20"] = {"kind": "scene", "h": 230, "boxes": [[120, 8, 240, 172, "#DDF1FC", "#8A5A3B"], [186, 40, 108, 124, "#F7FCFF", "#5B6478"], [190, 122, 100, 38, "#8CC8F0"], [222, 30, 36, 16, "#F2D49B", "#B08D5E"]], "ovals": [[154, 40, 16, 16, "#F3BF69"]], "lines": [[154, 16, 154, 10, "#F08A4B", 3], [131, 40, 126, 40, "#F08A4B", 3], [137, 23, 133, 19, "#F08A4B", 3], [171, 57, 175, 61, "#F08A4B", 3], [137, 57, 133, 61, "#F08A4B", 3], [154, 63, 154, 68, "#F08A4B", 3]], "text": [["A sealed bag of water on a sunny window", 240, 206, 17]]}
FIGS["s7u13v3Bq22"] = {"kind": "scene", "h": 190, "art": [["@factory", 120, 78, 92], ["@deforestation", 360, 78, 92]], "text": [["burning fossil fuels", 120, 154, 17], ["cutting down forests", 360, 154, 17]]}
FIGS["s7u13v3Bq24"] = CARDS(("city", "a concrete town on a hill"), ("tree", "a forest village"))
FIGS["s7u13v3Bq25"] = {"kind": "scene", "h": 200, "art": [["@leaf", 60, 74, 88], ["@heavyrain", 180, 74, 88], ["@groundcrack", 300, 74, 88], ["@dog", 420, 74, 88]], "text": [["photosynthesis", 60, 142, 14], ["rain", 180, 142, 14], ["plate", 300, 142, 14], ["movement", 300, 159, 14], ["respiration", 420, 142, 14], ["by animals", 420, 159, 14]]}
FIGS["s7u13v3Aq04"] = CARD("volcano", "A volcano erupting")
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("u13s1r2 u13s1r3 u13s1r4 u13s1a2 u13s1p02 u13s1p04 u13s1p05 u13s1p10 u13s1p13", {"kind": "sciEarth", "names": True}),
    ("v2_s7u13_13_1_01 s7u13v3Aq01 s7u13v3Aq02 s7u13v3Aq03 s7u13v3Bq01", {"kind": "scene", "h": 250, "ovals": [[240, 125, 114, 114, "#3A7BD5"], [240, 125, 111, 111, "#8D6E63"], [240, 125, 95, 95, "#F4A259"], [240, 125, 52, 52, "#E9573F"], [240, 125, 24, 24, "#FDD835"]]}),
    ("u13s4r7 u13s4p16 u13s4a4 u13s4p08 u13s4p13 s7u13v3Aq07", {"kind": "sciWater", "labels": ["1", "2", "3", "4"]}),
    ("u13s3n20", {"kind": "cans", "heater": True, "items": [{"label": "ordinary air", "colour": "#EAF4FF"}, {"label": "extra carbon dioxide", "colour": "#EAF4FF"}]}),
]:
    for i in ids.split(): FIGS[i] = f
