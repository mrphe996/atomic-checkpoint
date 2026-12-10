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
    ("u13s1r2 u13s1r3 u13s1r4 u13s1p04 u13s1p05 u13s1p10 u13s1p13 v2_s7u13_13_1_01 u13s1p02 u13s1a2", EARTH_L),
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
    ("u13s3p22 u13s3a2 u13s3a5", CO2), ("u13s3p13", CARD("leaf", "A tropical forest")), ("u13s3a1", CARD("car", "A busy city")),
    # 13.4 The water cycle
    ("u13s4r2 u13s4p07 u13s4p13", WATER), ("u13s4r3 u13s4r4 u13s4r5", CARD("cloudrain", "Clouds and rain")),
    ("u13s4r7", WATER), ("u13s4r8 u13s4p09 u13s4a1", CARD("beaker", "Warm water in a glass, cling film and ice on top")),
    ("v2_s7u13_13_4_04 u13s4p11", CARD("sun", "A puddle on a sunny day")), ("u13s4p08 u13s4p16", WATER),
    ("u13s4p12", BARS(["M", "T", "W", "T", "F", "S", "S"], [0, 12, 3, 0, 8, 10, 2], 15, 5, "Rain (mm)")), ("u13s4p15 s7u13s4h01", CARD("cloudrain", "Snow or rain?")),
    ("u13s4a2", CARD("leaf", "A forest")), ("u13s4a3", CARD("", "A 20 m² roof in the rain")), ("u13s4a4", WATER),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u13v3Aq01 s7u13v3Aq02 s7u13v3Aq03 s7u13v3Bq01", EARTH_L), ("s7u13v3Aq04 s7u13v3Bq04", CARD("mountain", "An earthquake under a town")),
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
