# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 11 Energy – question pictures (Dec 2026): energy flow (Sankey) diagrams with the asked amount as '?',
echo pictures, objects in the situation. The energy store's name is not written when the question asks for it."""
from science_figs.s7_u01 import CARD, CARDS, BARS


def SK(dev, i, u, w):
    """i, u, w = (text, value) for energy in, useful and wasted"""
    return {"kind": "sciSankey", "device": dev, "input": {"t": i[0], "v": i[1]}, "useful": {"t": u[0], "v": u[1]}, "waste": {"t": w[0], "v": w[1]}}


ECHO = lambda d="": {"kind": "sciEcho", "d": d}
SONAR = lambda d="depth ?": {"kind": "sciEcho", "src": "ship", "d": d}
SOUND = {"kind": "sciSound"}
ENERGY = {"kind": "sciEnergy"}
FOODS = BARS(["apple", "chocolate bar"], [327, 1000], 1200, 200, "Energy stored (kJ)")
SHELF = CARDS(("book", "a book on a low shelf"), ("book", "a book on a high shelf"))

FIGS = {}
for ids, f in [
    # 11.1 Energy stores
    ("u11s1r1", CARDS(("battery", "a battery"), ("car", "a moving car"), ("ice", "a hot drink") if False else ("cup", "a hot drink"), ("book", "a book on a shelf"))),
    ("u11s1r4 u11s1p17", SHELF), ("u11s1r5", CARD("track", "Bouncing on a trampoline")), ("u11s1r7 u11s1a1 u11s1a2", FOODS),
    ("u11s1r8", CARD("ice", "Ice cubes")), ("u11s1p03", CARD("flame", "Fuel burning")),
    ("u11s1p06 u11s1p13", CARD("factory", "A nuclear power station")), ("u11s1p09", CARD("", "Water held behind a dam")), ("u11s1p18", CARD("", "A hydroelectric dam")),
    ("u11s1p10", CARDS(("car", "a speeding truck"), ("bike", "a slow bicycle"))),
    ("u11s1p16", CARDS(("lemon", "lemon"), ("bread", "bread"), ("egg", "egg"))) if False else ("u11s1p16", None),
    ("u11s1a3", CARD("track", "A ball rolling down a hill")), ("u11s1a4", CARDS(("cup", "a cup of hot tea"), ("jug", "a swimming pool of warm water"), ("candle", "a burning candle"))),
    ("s7u11s1h01", CARD("mountain", "A high waterfall")),
    # 11.2 Transferring energy
    ("u11s2r1 v2_s7u11_11_2_02 u11s2a4", CARD("track", "A ball rolling to a stop")), ("u11s2r2 u11s2p23", CARDS(("plug", "a kettle plugged in"), ("sun", "sunlight on a solar panel"), ("hands", "pushing a box"), ("pan", "a pan on a stove"))),
    ("u11s2r3 u11s2a2", CARD("satellite", "A rocket launch")), ("u11s2r4", CARD("book", "Lifting a box onto a shelf")),
    ("u11s2r6", {"kind": "sciLife", "items": [{"a": "tree", "t": "a plant in sunlight"}]}), ("u11s2r7", CARD("cloudrain", "Lightning in a storm")),
    ("u11s2r8", SK("bulb", ("60 J in", 60), ("9 J light", 9), ("heat ?", 51))),
    ("u11s2p05", CARD("plug", "An electric fan")),
    ("u11s2p08", SK("kettle", ("2000 J in", 2000), ("1800 J to the water", 1800), ("wasted ?", 200))),
    ("u11s2p09", CARD("satellite", "Rocket fuel burning")), ("u11s2p11", CARD("factory", "A power station")),
    ("u11s2p12", CARD("track", "A ball thrown upwards")), ("u11s2p14", SK("device", ("500 J in", 500), ("350 J useful", 350), ("wasted ?", 150))),
    ("u11s2p18 u11s2p22", CARD("track", "A swing slowing down")), ("u11s2p21 u11s2a3", CARD("track", "A ball bouncing")),
    ("u11s2a1", CARD("battery", "A battery-powered torch")),
    # 11.3 Efficiency
    ("u11s3r2 u11s3p04 u11s3p14", CARDS(("bulb", "LED"), ("bulb", "filament (tungsten)"), ("bulb", "fluorescent"))),
    ("u11s3r3 u11s3r4 u11s3p08 u11s3p16 u11s3a4", SK("motor", ("energy in", 100), ("useful", 70), ("?", 30))),
    ("u11s3r5", SK("device", ("energy in", 100), ("useful", 70), ("wasted", 30))), ("u11s3r6", CARD("pan", "A kettle boiling water")),
    ("u11s3r7", SK("lamp", ("200 J in", 200), ("light ?", 180), ("heat", 20))), ("u11s3r8 u11s3a1", CARDS(("bulb", "tungsten bulb"), ("bulb", "LED"))),
    ("u11s3p02", CARD("bulb", "A hand held near a glowing lamp")), ("u11s3p05", SK("motor", ("400 J in", 400), ("300 J kinetic", 300), ("wasted ?", 100))),
    ("v2_s7u11_11_3_03", SK("lamp", ("100 J in", 100), ("20 J light", 20), ("80 J heat", 80))), ("u11s3p06", SK("motor", ("400 J in", 400), ("300 J useful", 300), ("100 J wasted", 100))),
    ("u11s3p07", CARD("bike", "A squeaky bicycle chain")), ("u11s3p11", CARD("car", "A car engine")),
    ("u11s3p12", SK("fluorescent lamp", ("50 J in", 50), ("light ?", 40), ("heat", 10))), ("u11s3p13 u11s3p23", CARD("pan", "A kettle")),
    ("u11s3p15", CARD("", "A TV")), ("u11s3p17", CARD("bulb", "A tungsten bulb")),
    ("u11s3a2", SK("tungsten bulb", ("energy in ?", 100), ("light 1000 J", 15), ("heat", 85))), ("u11s3a3", SK("machine", ("input ?", 100), ("useful", 60), ("240 J wasted", 40))),
    ("s7u11s3h01", SK("motor", ("800 J in", 800), ("useful ?", 520), ("280 J wasted", 280))), ("u11s3a5", CARDS(("bulb", "60 W traditional bulb"), ("bulb", "LED bulb"))),
    # 11.4 Sound
    ("u11s4r2", CARD("planet", "Space")),
    ("u11s4r6", ECHO()), ("u11s4r7", SONAR("depth ?")), ("u11s4r8", CARD("", "A recording studio with soft walls")),
    ("u11s4p04", {"kind": "waves", "traces": [{"amp": 1, "cycles": 3, "label": "A"}, {"amp": 3, "cycles": 3, "label": "B"}]}),
    ("u11s4p06 u11s4p05", CARD("ear", "Human hearing")), ("u11s4a2", {"kind": "sciLife", "items": [{"a": "bat", "t": "a bat"}, {"a": "butterfly", "t": "a moth"}]}),
    ("u11s4p08", {"kind": "sciLife", "items": [{"a": "bat", "t": "a bat"}, {"a": "butterfly", "t": "a moth"}]}),
    ("u11s4p09 u11s4p13 u11s4p14", CARDS(("turbine", "wind"), ("solar", "solar"), ("factory", "coal"), ("flame", "natural gas"))),
    ("u11s4p10 u11s4a4", CARD("solar", "Solar panels")), ("u11s4p11", CARD("", "A hydroelectric dam")),
    ("u11s4p15 s7u11s4h01", ECHO("cliff 170 m away")), ("u11s4p23 u11s4a1", SONAR()), ("u11s4a3", CARD("satellite", "Astronauts on a spacewalk")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f

for ids, f in [   # Unit Tests A and B
    ("s7u11v3Aq01", CARD("hands", "A stretched catapult")), ("s7u11v3Aq03", CARD("satellite", "A lift going to the top floor")) if False else ("s7u11v3Aq03", None),
    ("s7u11v3Aq04", CARD("phone", "A phone on its charger")), ("s7u11v3Aq08", CARDS(("turbine", "wind"), ("factory", "coal"), ("flame", "gas"))),
    ("s7u11v3Aq12", SK("kettle", ("200 kJ in", 200), ("180 kJ to the water", 180), ("wasted ?", 20))), ("s7u11v3Aq13 s7u11v3Aq14", CARD("pan", "An electric kettle")),
    ("s7u11v3Aq19 s7u11v3Aq20", CARD("megaphone", "A buzzer and a sound meter")), ("s7u11v3Aq21", CARD("satellite", "Astronauts on a spacewalk")),
    ("s7u11v3Aq22", CARD("car", "A wind-up toy car")), ("s7u11v3Aq23", {"kind": "sciLife", "items": [{"a": "bat", "t": "a bat"}, {"a": "butterfly", "t": "an insect"}]}),
    ("s7u11v3Aq24", ENERGY), ("s7u11v3Aq25", CARD("battery", "A battery-powered torch")),
    ("s7u11v3Bq02", CARD("sun", "The Sun")), ("s7u11v3Bq04", CARD("solar", "Sunlight on a solar panel")), ("s7u11v3Bq08", CARD("scanner", "An ultrasound scan")),
    ("s7u11v3Bq12 s7u11v3Bq13 s7u11v3Bq14", SONAR()), ("s7u11v3Bq19 s7u11v3Bq20", CARD("ruler", "A ruler flicked over a desk edge")),
    ("s7u11v3Bq21", CARD("track", "A child on a slide")), ("s7u11v3Bq22", CARD("thermo", "A house in winter")),
    ("s7u11v3Bq23", {"kind": "sciLife", "items": [{"a": "whale", "t": "whales"}]}), ("s7u11v3Bq24", CARDS(("cloudrain", "tidal"), ("solar", "solar"))),
    ("s7u11v3Bq25", CARD("track", "A ball held at the top of a hill")),
]:
    if f:
        for i in ids.split(): FIGS[i] = f
