# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 14 Earth and Beyond – question pictures (Dec 2026): the Solar System (letters when planets are asked for),
orbits, tides, eclipses without their explaining title, the old and new models of the Solar System only where they are not the answer."""
from science_figs.s7_u01 import CARD, CARDS, BARS
from science_figs.s7_u10 import ORB

SOLAR, SOLAR_L = {"kind": "orbits"}, {"kind": "orbits", "letters": True}
TIDES = {"kind": "sciTides", "sun": "line"}
TIDES2 = {"kind": "row", "items": [{"kind": "sciTides", "sun": "line"}, {"kind": "sciTides", "sun": "right"}], "caps": ["A", "B"]}
ECL_S, ECL_L = {"kind": "sciEclipse", "type": "solar", "plain": True}, {"kind": "sciEclipse", "type": "lunar", "plain": True}
MODELS = {"kind": "sciModels"}
SUNANGLE = {"kind": "sciSunAngle"}
TIDEGRAPH = {"kind": "linegraph", "x": {"min": 0, "max": 24, "step": 4, "label": "Time (hours after midnight)"}, "y": {"min": 0, "max": 6, "step": 1, "label": "Water depth (m)"},
             "series": [{"pts": [[0, 3.5], [3, 1.5], [6, 4.5], [9.2, 1.5], [12.4, 4.5], [15.6, 1.5], [18.6, 4.5], [21.8, 1.5], [24, 3.5]]}]}

FIGS = {}
for ids, f in [
    # 14.1 The Solar System
    ("u14s1r1", SOLAR_L), ("u14s1r2 u14s1p23 u14s1r8", SOLAR), ("u14s1r3 u14s1p12 u14s1a2", ORB("Sun", "Earth")),
    ("u14s1r4 u14s1p15 u14s1p18 u14s1a3", ORB("Sun", "Earth")), ("u14s1r5 u14s1a1", SUNANGLE), ("u14s1r6 u14s1a4 s7u14s1h01", CARD("planet", "A cloud of dust and gas in space")),
    ("u14s1p03", SOLAR_L), ("u14s1p04 u14s1p09 u14s1p10", SOLAR), ("v2_s7u14_14_1_01", CARD("sun", "Sunrise in the east")),
    ("u14s1p07", ORB("Sun", "Earth")), ("u14s1p08", ORB("Earth", "Moon")), ("u14s1p13", CARD("sun", "Inside the Sun")), ("u14s1p14", CARD("planet", "The young Solar System")),
    ("u14s1p17", CARD("hands", "A heavy ball on a stretched cloth, small balls rolling round it")), ("u14s1a5", SOLAR),
    # 14.2 Gravity and tides
    ("u14s2r3 u14s2p09", TIDES2), ("u14s2r4 s7u14s2h01", TIDES), ("u14s2r5 u14s2p15", CARDS(("sun", "the Sun"), ("planet", "the Moon"))),
    ("u14s2r7 u14s2p14 u14s2a1 u14s2a5", TIDES2), ("u14s2r8 u14s2a2", CARD("ship", "A large ship entering a port")), ("u14s2p03 u14s2p11", ORB("Sun", "Earth")),
    ("u14s2p04 u14s2p10", ORB("Earth", "Moon")), ("u14s2p08", CARD("cloudrain", "Homes on the coast")), ("u14s2p16", TIDES2), ("u14s2p17", CARD("turbine", "A tidal power station")),
    ("u14s2a3", CARD("cloudrain", "Rising sea level")), ("u14s2a4", TIDES),
    # 14.3 Eclipses
    ("u14s3r3 u14s3p21", {"kind": "row", "items": [ECL_S, ECL_L], "caps": ["A", "B"]}), ("u14s3r5 u14s3p23", ECL_L), ("u14s3r6", CARD("sun", "A shadow on a sunny day")),
    ("u14s3r8", CARD("sun", "A solar eclipse in the sky")), ("u14s3p04 u14s3p07", CARD("sun", "A total solar eclipse")), ("u14s3p10", {"kind": "row", "items": [ECL_S, ECL_L], "caps": ["A", "B"]}),
    ("u14s3p13", ECL_S), ("u14s3p14", ECL_L), ("u14s3p16", CARD("book", "Ancient Chinese records")), ("u14s3p17", CARD("clock", "A total eclipse: 4 min 30 s")),
    ("u14s3a1", ORB("Earth", "Moon")), ("u14s3a3 u14s3a4", CARDS(("sun", "the Sun"), ("planet", "the Moon"))), ("s7u14s3h01", ECL_L),
    # 14.4 Developing models of space
    ("u14s4r3 u14s4r4 u14s4p17 u14s4p21", None), ("u14s4r5", CARD("magnifier", "Galileo's telescope: moons around Jupiter")),
    ("u14s4r8 u14s4p22 u14s4p14", SOLAR),
    ("u14s4a1", MODELS), ("u14s4a2", CARD("planet", "Venus shows phases like the Moon")),
    ("u14s4p07", SOLAR), ("u14s4p09", CARD("planet", "A black hole")), ("u14s4p10", CARD("satellite", "A radio telescope")),
    ("u14s4p16", CARD("book", "A catalogue of stars")), ("u14s4p18", CARD("book", "Astronomy books")), ("u14s4a3", CARD("book", "1543 and 1687")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u14v3Aq02 s7u14v3Bq02", SOLAR_L), ("s7u14v3Aq03 s7u14v3Bq03", ORB("Sun", "Earth")), ("s7u14v3Aq04", CARD("ship", "The sea rising and falling")),
    ("s7u14v3Aq06", CARD("sun", "The sky going dark in the daytime")),
    ("s7u14v3Aq15 s7u14v3Aq16 s7u14v3Aq17", CARDS(("globe", "football (Earth)"), ("bulb", "lamp (Sun)"), ("", "tennis ball (Moon)"))),
    ("s7u14v3Aq18 s7u14v3Aq19 s7u14v3Aq20", SUNANGLE), ("s7u14v3Aq21", TIDES2), ("s7u14v3Aq22", ECL_L), ("s7u14v3Aq23", CARD("sun", "A solar eclipse")),
    ("s7u14v3Aq24", CARD("magnifier", "Moons orbiting Jupiter")), ("s7u14v3Aq25", CARD("planet", "A cloud of dust and gas")),
    ("s7u14v3Bq01", SOLAR), 
    ("s7u14v3Bq18 s7u14v3Bq19 s7u14v3Bq20", ORB("Earth", "Moon")), ("s7u14v3Bq21", ORB("Sun", "Earth")), ("s7u14v3Bq22", MODELS),
    ("s7u14v3Bq24", ECL_S), ("s7u14v3Bq25", CARD("planet", "A nebula")),
]:
    for i in ids.split(): FIGS[i] = f
