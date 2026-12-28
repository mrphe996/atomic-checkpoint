# -*- coding: utf-8 -*-
"""Science Stage 9 Unit 10 Thermal energy – question pictures (Dec 2026): the tea cooling graph only where its own numbers
are used, the conducting rods (pins still in place where the result is predicted), and the everyday situations as cards.
The lamp chart, the convection diagram and the thermometer are left out where they would show the answer."""
from science_figs.s7_u01 import CARD, CARDS

TEA = {"kind": "linegraph", "x": {"min": 0, "max": 60, "step": 10, "label": "time (minutes)"}, "y": {"min": 20, "max": 90, "step": 10, "label": "temperature (°C)"},
       "series": [{"pts": [[0, 85], [5, 70], [10, 59], [20, 45], [30, 36], [40, 31], [50, 27], [60, 25]]}]}
LAMPS = {"kind": "barchart", "labels": ["filament: light", "filament: heat", "LED: light", "LED: heat"], "values": [10, 90, 75, 25], "ymax": 100, "step": 20,
         "ylabel": "energy (J per 100 J supplied)", "xlabel": "output"}
RODS = lambda fallen: {"kind": "rods", "metals": ["copper", "steel", "glass"], "fallen": fallen}
BATH = CARDS(("", "a bathtub"), ("cup", "a cup of water"))
KETTLE = CARD("", "An electric kettle heating water")
FLASK = CARD("bottle", "A vacuum flask")
CHIP = CARD("laptop", "A computer chip with a heat sink")
WASH = CARD("shirt", "Washing on a line")
PIE = CARD("cake", "A freshly baked pie cooling in a room")
FIGS = {}
for ids, f in [
    # 10.1 Heat and temperature
    ("v1k2q s1r02 v2__10_1_01 s1p06 s1a02 v3Aq01 v3Bq03 s1p13", BATH), ("s1p21", CARDS(("", "a swimming pool at 25 °C"), ("cup", "a cup of tea at 80 °C"))),
    ("s1r08 s1p17 v3Aq03 s1p08", KETTLE), ("v1k5q s1r07 s1p11 s1a03", CARD("", "Drilling a cannon")), ("s1p14", CARD("ice", "Ice melting in a hand")),
    ("s1p12 v2__10_2_02 s1p05 s1r06", CARD("cup", "A hot drink left in a room")), ("s1a01 v3Bq22", CARD("flame", "A sparkler")),
    ("s1r03 s1p22 s1a04", CARD("cup", "Mixing hot and cold water")), ("s1p10", CARD("pan", "Water boiling in a pan")),
    # 10.2 Energy conservation
    ("v2k3q s2r03 s2p02 s2p14", CARD("", "A swinging pendulum")), ("s2a03", CARD("", "A bouncing ball")), ("s2r07 s2a01", CARD("", "An electric motor")),
    ("s2p13", CARD("car", "A car engine")), ("s2h01 s2a02 v2k4q", CARD("bulb", "A lamp")), ("s2p15 s2r08 v2k7q", LAMPS),
    ("r21 s2p18", KETTLE), ("s2a04", CARD("", "A machine said to give out more energy than it takes in")),
    # 10.3 Heat dissipation
    ("r31", TEA), ("s3r02 s3p01 s3p11 s3r07 v3k1q", PIE),
    ("v3k3q s3r06 s3p05 s3a01 v3Aq22", FLASK), ("v3k4q s3r08", CARD("", "An African elephant's ears")), ("s3a04", CARDS(("", "an Arctic fox"), ("", "a desert fox"))),
    ("v2__10_3_03 s3p06 s3p07 s3p10 s3p21 s3a03 s3p08", CHIP), ("s3r04", CARD("ice", "An ice pack on an injury")), ("s3p12", CARD("shirt", "Layers of winter clothes")),
    ("s3p14", CARD("pan", "A pan with a lid")), ("s3p09", CARD("cup", "A cool drink on a hot day")),
    # 10.4 How is thermal energy transferred?
    ("v4k1q", RODS([0, 0, 0])), ("v4k2q", RODS([3, 1, 0])), ("v2__10_4_04 s4r08", CARDS(("spoon", "a metal spoon"), ("spoon", "a wooden spoon"))),
    ("s4p10 v3Aq25 s4h02", CARD("pan", "A saucepan with a plastic handle")), ("s4p18 s4a04", CARDS(("", "a black can"), ("", "a silver can"))),
    ("s4p13", CARD("", "An emergency blanket")), ("s4p14 v3Bq07", CARD("house", "A house in a hot country")), ("s4a02", CARD("sun", "Solar water heater panels on a roof")),
    ("s4a03 v3Bq25", CARDS(("", "a metal bench"), ("", "a wooden bench"))), ("s4a01 v3Bq21", CARD("house", "A double-glazed window")),
    ("s4p09 v3Bq24", CARD("sun", "The Sun and the Earth")), ("s4p11", CARD("house", "A heater low down in a room")), ("s4p12", CARD("", "A fridge with the freezer at the top")),
    ("s4h01", CARD("", "Standing in air at 5 °C")), ("v3Bq19 v3Bq20", CARD("flame", "Water heated with purple crystals at the bottom")),
    # 10.5 Cooling by evaporation
    ("s5r02 s5r08 v3Aq19 v3Aq20", CARD("", "A thermometer bulb wrapped in wet cotton")), ("s5r03 r51 s5p22 v5k7q v3Aq24", WASH),
    ("v5k3q s5r04 v2__10_5_05 s5a03 s5p11", CARD("", "Sweating while running")), ("s5p04 v3Bq23", CARD("dog", "A dog panting")),
    ("s5p05 s5p21", CARD("", "A clay water pot")), ("s5p06", CARD("", "Getting out of a swimming pool")), ("s5p03 v3Bq08", CARD("sun", "A puddle")),
    ("s5p13", CARD("bottle", "Perfume")), ("s5p15", CARD("bottle", "A wet cloth around a bottle")), ("s5p12", CARD("", "Fanning yourself")),
    ("v3Bq15 v3Bq16 v3Bq17 v3Bq18 s5a01 s5a02", CARD("cup", "Dishes of water with different surface areas")), ("s5h01", CARDS(("bottle", "hand gel"), ("cup", "water"))),
    ("s5a04", CARD("bottle", "A liquid in a sealed jar")),
]:
    for i in ids.split(): FIGS["s9u10" + i if not i.startswith("v2__") else "v2_s9u10_" + i[4:]] = f
# 27 Dec 2026, read against their words: these stand in place of the pictures above (False = no picture)
for ids, f in [
    ("s9u10s1r02", {"kind": "sciCards", "cards": [{"icon": "", "t": "a lake at 15 °C"}, {"icon": "", "t": "a kettle of water at 95 °C"}]}),
    ("v2_s9u10_10_1_01", {"kind": "scene", "h": 230, "art": [["@bath", 130, 98, 160], ["@hotdrink", 360, 112, 110]], "text": [["a bath at 60 °C", 130, 206, 18], ["a cup of tea at 60 °C", 360, 206, 18]]}),
    ("s9u10s1a02", {"kind": "sciCards", "cards": [{"icon": "", "t": "1 kg of water at 50 °C"}, {"icon": "", "t": "2 kg of water at 50 °C"}]}),
    ("s9u10s2n10", {"kind": "sciCards", "cards": [{"icon": "phone", "t": "A phone running out of charge"}]}),
    ("s9u10s3p14", {"kind": "scene", "h": 230, "art": [["@lid", 240, 98, 160]], "text": [["a pan with a lid", 240, 206, 18]]}),
    ("v2_s9u10_10_4_04", {"kind": "scene", "h": 230, "ovals": [[350, 52, 18, 25, "#B9824F"]], "lines": [[350, 74, 350, 162, "#B9824F", 10]], "art": [["@spoon", 130, 98, 150]], "text": [["a metal spoon", 130, 206, 18], ["a wooden spoon", 350, 206, 18]]}),
    ("s9u10s4h02", {"kind": "sciCards", "cards": [{"icon": "pan", "t": "A steel pot with a wooden handle"}]}),
    ("s9u10s5a01 s9u10v3Bq15 s9u10v3Bq16 s9u10v3Bq17 s9u10v3Bq18", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "Dishes of water with different surface areas"}]}),
    ("s9u10s5a02", {"kind": "sciCards", "cards": [{"icon": "beaker", "t": "A dish of water"}]}),
    ("s9u10s5p03 s9u10v3Bq08", {"kind": "sciCards", "cards": [{"icon": "cloudrain", "t": "A puddle after rain"}]}),
    ("s9u10v3Bq03", {"kind": "scene", "h": 230, "art": [["@hotdrink", 130, 124, 84], ["@hotdrink", 345, 98, 150]], "text": [["a small cup of tea", 130, 206, 18], ["a large cup of tea", 345, 206, 18]]}),
    ("s9u10s1p05 s9u10s1p12 v2_s9u10_10_2_02", {"kind": "scene", "h": 230, "art": [["@hotdrink", 240, 98, 160]], "text": [["a hot drink left in a room", 240, 206, 18]]}),
]:
    for i in ids.split(): FIGS[i] = f
