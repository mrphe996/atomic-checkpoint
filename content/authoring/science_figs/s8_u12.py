# -*- coding: utf-8 -*-
"""Science Stage 8 Unit 12 Energy resources – question pictures (Dec 2026): the place or machine a question names (power
stations, turbines, solar panels, dams, hospitals, data centres), black and shiny cans in the sun, and the two charts r11 and r21
refer to (none was shown): world energy shares adding to 80% fossil, and the IPCC CO₂ per kWh bars already used in s2p22.
No picture where it would name the resource that is the answer."""
from science_figs.s7_u01 import CARD, CARDS

SOLAR, WIND = CARD("solar", "Solar panels"), CARD("turbine", "Wind turbines")
COAL, NUCLEAR = CARD("factory", "A coal power station"), CARD("factory", "A nuclear power station")
HOSPITAL, DATA = CARD("heart", "A hospital"), CARD("laptop", "A data centre")
FIRE, CITY, LEAF = CARD("flame", "Wood burning"), CARD("city", "A city"), CARD("leaf", "Biomass")
PIE = {"kind": "pie", "labels": ["oil 31%", "coal 27%", "gas 22%", "nuclear 4%", "renewables 16%"], "values": [31, 27, 22, 4, 16]}
CO2 = {"kind": "barchart", "labels": ["coal", "natural gas", "solar PV", "nuclear", "wind"], "values": [820, 490, 48, 12, 11], "ymax": 900, "step": 150, "ylabel": "CO₂ per kWh over whole life (g)"}
CANS = {"kind": "cans", "items": [{"label": "matt black can", "colour": "#222"}, {"label": "shiny silver can", "colour": "#D9DEE4"}]}
FIGS = {}
for ids, f in [
    # 12.1 Energy and society
    ("s8u12v1k1q s8u12s1r06 s8u12s1p07 s8u12s1p08 s8u12v3Aq06", SOLAR), ("s8u12v1k2q s8u12s1r08 s8u12s1p12", FIRE), ("s8u12v1k6q s8u12s1r04 s8u12s1p11", CITY),
    ("s8u12v1k7q s8u12s1p14 s8u12v3Bq25", HOSPITAL), ("s8u12v1k4q", CARDS(("house", "homes"), ("factory", "industry"), ("car", "transport"), ("heart", "healthcare"))),
    ("s8u12s1r07 s8u12s1p22 s8u12s1a01", CARDS(("laptop", "computers"), ("car", "cars"), ("city", "growing cities"))), ("s8u12s1p05 s8u12v3Aq25", DATA),
    ("s8u12s1p06", CARD("wheat", "A farm")), ("s8u12s1p10", CARD("pan", "Cooking at home")), ("s8u12s1a02", CARD("bulb", "Electricity at home")), ("s8u12s1a03", CARD("battery", "Cells")),
    ("s8u12r11", PIE),
    # 12.2 Non-renewable resources
    ("s8u12v2k3q s8u12s2r03 v2_s8u12_12_2_02 s8u12v3Aq03 s8u12v3Aq21", COAL), ("s8u12v2k6q", CARDS(("solar", "solar"), ("turbine", "wind"), ("factory", "nuclear"))),
    ("s8u12v2k7q s8u12s2r04 s8u12s2r07 s8u12s2p12 s8u12s2p13 s8u12s2p23 s8u12s2a04 s8u12v3Aq22 s8u12v3Bq23", NUCLEAR), ("s8u12s2r08", CARD("mountain", "Fracking for gas")),
    ("s8u12s2p14", CARD("river", "A river beside a power station")), ("s8u12s2a01 s8u12s2a03", CARDS(("factory", "a coal power station"), ("factory", "a nuclear power station"))),
    ("s8u12s2a02", CARD("factory", "A power station")), ("s8u12s2a05 s8u12r21", CO2), ("s8u12v3Aq05", CARD("factory", "Smoke from burning coal")), ("s8u12v3Bq21", CARD("factory", "A gas-fired power station")),
    # 12.3 Renewable resources
    ("s8u12v3k2q s8u12s3r07", CARD("solar", "Solar power at night")), ("s8u12v3k3q s8u12v3k5q", CANS), ("s8u12v3k7q s8u12s3r08 s8u12v3Aq08", LEAF),
    ("s8u12s3r04 s8u12s3p02 s8u12v3Bq22 s8u12v3Aq13 s8u12v3Aq14 s8u12v3Bq15 s8u12v3Bq16 s8u12v3Bq17 s8u12v3Bq18", WIND),
    ("s8u12s3r05 s8u12s3p01 v2_s8u12_12_3_03 s8u12s3p11 s8u12s3p12 s8u12v3Bq06 s8u12v3Aq15 s8u12v3Aq16 s8u12v3Aq17 s8u12v3Aq18", SOLAR),
    ("s8u12s3a01", CARDS(("turbine", "strong winds"), ("sun", "sunny days"))), ("s8u12s3a02 s8u12r32", CARDS(("solar", "solar panels"), ("turbine", "wind turbines"))),
    ("s8u12s3a03", CARD("bottle", "An 'eco' bottle")), ("s8u12v3Aq19 s8u12v3Aq20", CARD("school", "A school's energy plans")), ("s8u12v3Aq23", CARD("wheat", "Crops for biofuel")),
    ("s8u12v3Aq24", CARD("river", "A hydroelectric dam")), ("s8u12v3Bq19 s8u12v3Bq20", CARDS(("sun", "sunny"), ("turbine", "windy"), ("river", "a fast river"))),
    ("s8u12v3Bq24", CARD("flame", "Burning wood")),
    ("s8u12v1k3q", CARDS(("sun", "the Sun"), ("flame", "a fuel"))), ("s8u12s1p18", SOLAR), ("s8u12s3p03 s8u12s3a04", WIND), ("s8u12v2k2q s8u12v2k4q s8u12s2r01 s8u12s2p05", COAL),
    ("s8u12s2p11", NUCLEAR), ("s8u12s3r02", CARDS(("solar", "solar"), ("turbine", "wind"), ("river", "hydroelectric"))), ("s8u12s3p10", CARD("newspaper", "An advert")),
    ("s8u12s3p18", CARD("river", "A hydroelectric dam")),
]:
    for i in ids.split(): FIGS[i] = f
