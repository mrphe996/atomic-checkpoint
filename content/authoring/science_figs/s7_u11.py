# -*- coding: utf-8 -*-
"""Science Stage 7 Unit 11 Energy – question pictures (Dec 2026): energy flow (Sankey) diagrams with the asked amount as '?',
echo pictures, objects in the situation. The energy store's name is not written when the question asks for it."""
from science_figs.s7_u01 import CARD, CARDS, BARS


def SK(dev, i, u, w):
    """i, u, w = (text, value) for energy in, useful and wasted"""
    return {"kind": "sciSankey", "device": dev, "input": {"t": i[0], "v": i[1]}, "useful": {"t": u[0], "v": u[1]}, "waste": {"t": w[0], "v": w[1]}}


ECHO = lambda d="": {"kind": "sciEcho", "d": d}
SONAR = lambda d="depth ?": {"kind": "row", "items": [{"kind": "sciEcho", "src": "ship", "d": d}]}   # inside a row: publish_science_figs writes "src": "sf" on the outer picture and would turn the ship into a person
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
    ("u11s3p12", SK("example lamp", ("50 J in", 50), ("light ?", 40), ("heat", 10))), ("u11s3p13 u11s3p23", CARD("pan", "A kettle")),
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
FIGS["u11s1r1"] = {"kind": "scene", "h": 190, "art": [["@truck", 48, 74, 76], ["@book", 144, 48, 54], ["@battery", 240, 74, 76], ["@spring", 336, 74, 76], ["@geyser", 432, 74, 76]], "text": [["a speeding", 48, 142, 14], ["truck", 48, 159, 14], ["a book on a", 144, 142, 14], ["high shelf", 144, 159, 14], ["a battery", 240, 142, 14], ["a stretched", 336, 142, 14], ["spring", 336, 159, 14], ["a hot", 432, 142, 14], ["geyser", 432, 159, 14]], "lines": [[110, 80, 178, 80, "#8A5A3B", 7], [144, 86, 144, 112, "#8A94A6", 2], [110, 116, 178, 116, "#6B7A90", 3]]}
FIGS["u11s1a3"] = {"kind": "scene", "h": 230, "lines": [[24, 58, 96, 58, "#5E8A33", 9], [96, 58, 384, 166, "#5E8A33", 9], [384, 166, 460, 166, "#5E8A33", 9]], "ovals": [[88, 38, 16, 16, "#222222"], [88, 38, 13.5, 13.5, "#F28C28"], [246, 92, 16, 16, "#222222"], [246, 92, 13.5, 13.5, "#F28C28"]], "text": [["at the top: 40 J", 180, 34, 16], ["halfway down", 326, 86, 16], ["A ball rolls down a hill", 240, 206, 18]]}
FIGS["u11s1a4"] = {"kind": "scene", "h": 200, "art": [["@hotdrink", 60, 74, 88], ["@icecube", 300, 74, 88], ["@spark", 420, 74, 88]], "text": [["a cup of", 60, 142, 14], ["boiling water", 60, 159, 14], ["a swimming pool", 180, 142, 14], ["of warm water", 180, 159, 14], ["an ice cube", 300, 142, 14], ["a spark", 420, 142, 14]], "boxes": [[124, 46, 112, 62, "#6EC3F0", "#222222"]], "lines": [[134, 66, 152, 66, "#FFFFFF", 3], [160, 82, 182, 82, "#FFFFFF", 3], [136, 94, 154, 94, "#FFFFFF", 3], [212, 32, 212, 76, "#5B6478", 4], [226, 32, 226, 76, "#5B6478", 4], [212, 44, 226, 44, "#5B6478", 3], [212, 56, 226, 56, "#5B6478", 3], [212, 68, 226, 68, "#5B6478", 3]]}
FIGS["s7u11s1h01"] = {"kind": "scene", "h": 230, "boxes": [[84, 34, 122, 140, "#8D939E", "#5B6478"], [84, 24, 150, 14, "#4F9FDC"], [204, 24, 34, 146, "#9BD0F5"], [176, 158, 230, 18, "#4F9FDC"]], "lines": [[212, 40, 212, 150, "#FFFFFF", 3], [221, 34, 221, 146, "#FFFFFF", 3], [230, 40, 230, 150, "#FFFFFF", 3]], "ovals": [[222, 158, 30, 9, "#EAF6FF"]], "text": [["top", 276, 34, 16], ["bottom", 330, 146, 16], ["A high waterfall", 240, 206, 18]]}
FIGS["u11s1p17"] = {"kind": "scene", "h": 230, "lines": [[60, 170, 420, 170, "#8A94A6", 6], [270, 52, 410, 52, "#8A5A3B", 9]], "art": [["@book", 130, 136, 64], ["@book", 340, 24, 50]], "arrows": [[190, 140, 190, 60, "#3B7DD8"]], "text": [["on the floor", 130, 196, 16], ["on a high shelf", 340, 82, 16]]}
FIGS["u11s2r3"] = {"kind": "scene", "h": 230, "art": [["@rocket", 240, 98, 160]], "text": [["A rocket launch", 240, 206, 18]]}
FIGS["u11s2p21"] = CARD("football", "A ball is dropped and bounces")
FIGS["u11s2p23"] = {"kind": "scene", "h": 200, "art": [["@phone", 60, 74, 88], ["@leaf", 180, 74, 88], ["@cooking", 300, 74, 88], ["@trolley", 420, 74, 88]], "text": [["a phone", 60, 142, 13], ["charging", 60, 159, 13], ["sunlight", 180, 142, 13], ["warming a leaf", 180, 159, 13], ["a hot pan warming", 300, 142, 13], ["its handle", 300, 159, 13], ["pushing", 420, 142, 13], ["a trolley", 420, 159, 13]]}
FIGS["u11s2a1"] = {"kind": "scene", "h": 230, "art": [["@torch", 240, 98, 160]], "text": [["A battery-powered torch", 240, 206, 18]]}
FIGS["s7u11v3Aq25"] = {"kind": "scene", "h": 230, "art": [["@torch", 240, 98, 160]], "text": [["A battery-powered torch", 240, 206, 18]]}
FIGS["u11s3p13"] = {"kind": "scene", "h": 230, "boxes": [[184, 66, 112, 88, "#C9D4E3", "#222222"], [170, 156, 140, 11, "#3A3F4B", "#222222"], [202, 52, 76, 13, "#8A94A6", "#222222"], [233, 40, 14, 11, "#3A3F4B", "#222222"]], "lines": [[182, 92, 154, 72, "#222222", 11], [298, 80, 328, 80, "#3A3F4B", 9], [328, 80, 328, 138, "#3A3F4B", 9], [328, 138, 298, 138, "#3A3F4B", 9]], "text": [["A kettle", 240, 206, 18]]}
FIGS["u11s3p23"] = {"kind": "scene", "h": 230, "boxes": [[184, 66, 112, 88, "#C9D4E3", "#222222"], [170, 156, 140, 11, "#3A3F4B", "#222222"]], "lines": [[182, 92, 154, 72, "#222222", 11], [298, 80, 328, 80, "#3A3F4B", 9], [328, 80, 328, 138, "#3A3F4B", 9], [328, 138, 298, 138, "#3A3F4B", 9]], "text": [["Kettle B: no lid, a thin metal body", 240, 206, 18]]}
FIGS["u11s3p14"] = {"kind": "scene", "h": 190, "boxes": [[60, 82, 40, 26, "#D5DDE8", "#222222"], [69, 108, 22, 16, "#8A94A6", "#222222"], [342, 66, 116, 18, "#FFFFFF", "#222222"], [334, 62, 12, 26, "#8A94A6", "#222222"], [454, 62, 12, 26, "#8A94A6", "#222222"]], "ovals": [[80, 56, 33, 33, "#222222"], [80, 56, 30, 30, "#FFFBE6"]], "art": [["@bulb", 240, 74, 100]], "text": [["LED", 80, 150, 16], ["tungsten", 240, 150, 16], ["fluorescent", 400, 150, 16]]}
FIGS["u11s3a1"] = {"kind": "scene", "h": 190, "boxes": [[340, 82, 40, 26, "#D5DDE8", "#222222"], [349, 108, 22, 16, "#8A94A6", "#222222"]], "ovals": [[360, 56, 33, 33, "#222222"], [360, 56, 30, 30, "#FFFBE6"]], "art": [["@bulb", 120, 74, 100]], "text": [["tungsten bulb", 120, 150, 16], ["LED", 360, 150, 16]]}
FIGS["u11s3a5"] = {"kind": "scene", "h": 190, "boxes": [[340, 82, 40, 26, "#D5DDE8", "#222222"], [349, 108, 22, 16, "#8A94A6", "#222222"]], "ovals": [[360, 56, 33, 33, "#222222"], [360, 56, 30, 30, "#FFFBE6"]], "art": [["@bulb", 120, 74, 100]], "text": [["60 W traditional bulb", 120, 150, 16], ["LED bulb", 360, 150, 16]]}
FIGS["u11s4a3"] = {"kind": "scene", "h": 230, "art": [["@spacewalk", 165, 90, 150], ["@astronaut", 315, 90, 150]], "text": [["Astronauts on a spacewalk", 240, 206, 18]]}
FIGS["s7u11v3Aq01"] = {"kind": "scene", "h": 230, "lines": [[196, 176, 196, 112, "#8A5A3B", 13], [196, 112, 166, 58, "#8A5A3B", 11], [196, 112, 226, 58, "#8A5A3B", 11], [166, 60, 338, 92, "#D64545", 5], [226, 60, 338, 92, "#D64545", 5]], "ovals": [[342, 94, 13, 13, "#222222"], [342, 94, 11, 11, "#8A94A6"]], "text": [["A stretched catapult", 240, 206, 18]]}
FIGS["s7u11v3Aq13"] = {"kind": "scene", "h": 230, "boxes": [[184, 66, 112, 88, "#C9D4E3", "#222222"], [170, 156, 140, 11, "#3A3F4B", "#222222"], [202, 52, 76, 13, "#8A94A6", "#222222"], [233, 40, 14, 11, "#3A3F4B", "#222222"]], "lines": [[182, 92, 154, 72, "#222222", 11], [298, 80, 328, 80, "#3A3F4B", 9], [328, 80, 328, 138, "#3A3F4B", 9], [328, 138, 298, 138, "#3A3F4B", 9]], "text": [["An electric kettle", 240, 206, 18]]}
FIGS["s7u11v3Aq14"] = {"kind": "scene", "h": 230, "boxes": [[184, 66, 112, 88, "#C9D4E3", "#222222"], [170, 156, 140, 11, "#3A3F4B", "#222222"], [202, 52, 76, 13, "#8A94A6", "#222222"], [233, 40, 14, 11, "#3A3F4B", "#222222"]], "lines": [[182, 92, 154, 72, "#222222", 11], [298, 80, 328, 80, "#3A3F4B", 9], [328, 80, 328, 138, "#3A3F4B", 9], [328, 138, 298, 138, "#3A3F4B", 9]], "text": [["An electric kettle", 240, 206, 18]]}
FIGS["s7u11v3Aq19"] = {"kind": "scene", "h": 200, "ovals": [[120, 86, 58, 58, "#5B3A1E"], [120, 86, 55, 55, "#D7A86E"], [120, 86, 36, 36, "#222222"], [120, 86, 33, 33, "#F2C94C"], [120, 86, 9, 9, "#222222"]], "boxes": [[318, 32, 84, 112, "#E6ECF3", "#222222"], [330, 46, 60, 34, "#DFF3E2", "#5B6478"]], "arrows": [[196, 86, 298, 86, "#3B7DD8"]], "lines": [[342, 102, 378, 102, "#8A94A6", 4], [342, 116, 378, 116, "#8A94A6", 4]], "text": [["? dB", 360, 64, 16], ["sound", 246, 68, 15], ["a buzzer wrapped in a material", 128, 174, 15], ["sound meter", 360, 174, 15]]}
FIGS["s7u11v3Aq20"] = {"kind": "scene", "h": 200, "ovals": [[120, 86, 58, 58, "#5B3A1E"], [120, 86, 55, 55, "#D7A86E"], [120, 86, 36, 36, "#222222"], [120, 86, 33, 33, "#F2C94C"], [120, 86, 9, 9, "#222222"]], "boxes": [[318, 32, 84, 112, "#E6ECF3", "#222222"], [330, 46, 60, 34, "#DFF3E2", "#5B6478"]], "arrows": [[196, 86, 298, 86, "#3B7DD8"]], "lines": [[342, 102, 378, 102, "#8A94A6", 4], [342, 116, 378, 116, "#8A94A6", 4]], "text": [["? dB", 360, 64, 16], ["sound", 246, 68, 15], ["a buzzer wrapped in a material", 128, 174, 15], ["sound meter", 360, 174, 15]]}
FIGS["s7u11v3Bq22"] = CARD("house", "A house in winter")
FIGS["s7u11v3Bq24"] = {"kind": "vfig", "f": "sc7/5d6537ecae7f"}
FIGS["s7u11v3Bq25"] = {"kind": "scene", "h": 230, "lines": [[24, 58, 96, 58, "#5E8A33", 9], [96, 58, 384, 166, "#5E8A33", 9], [384, 166, 460, 166, "#5E8A33", 9]], "ovals": [[82, 36, 18, 18, "#222222"], [82, 36, 15.5, 15.5, "#F28C28"]], "text": [["A ball held at the top of a hill", 240, 206, 18]]}
FIGS["s7u11v3Aq08"] = CARDS(("factory", "coal"), ("flame", "natural gas"), ("turbine", "wind"), ("factory", "oil"))
# 27 Dec 2026, drawings read against their words: these stand in place of the pictures above
for ids, f in [
    ("s7u11v3Aq24", {"kind": "sciCards", "cards": [{"icon": "factory", "t": "a power station that burns coal"}]}),
    ("u11s2r6", {"kind": "sciCards", "cards": [{"icon": "sun", "t": "sunlight"}, {"icon": "plant", "t": "a growing plant"}]}),
]:
    for i in ids.split(): FIGS[i] = f
