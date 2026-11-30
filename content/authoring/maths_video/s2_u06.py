# -*- coding: utf-8 -*-
"""Stage 2 · Unit 6 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["6.1"] = [
    SC("story", "The measuring day",
       S("Today Class 2 measure things. A pencil, a table and a bus!", EMO("📏", 100, 190, 80, on="measure"), EMO("✏️", 280, 190, 72, on="pencil"), EMO("🪑", 440, 190, 72, on="table"), EMO("🚌", 600, 180, 90, on="bus")),
       S("Which unit should we use for each one?", T("cm or m?", x=100, y=340))),
    SC("idea", "Units of length",
       S("Short things are measured in centimetres. A pencil is about 15 centimetres.", EMO("✏️", 100, 190, 64, id="p", on="pencil"), MOVE("p", 0, 0, rot=90, on="pencil", dur=0.5), T("**cm**: short things", x=260, y=200, on="centimetres"), T("pencil ≈ **15 cm**", x=260, y=260, on="15")),
       S("Long things are measured in metres. A bus is about 12 metres.", EMO("🚌", 900, 340, 90, id="b", on="Long"), MOVE("b", -800, 0, on="metres", dur=1.6), T("**m**: long things", x=260, y=350, on="metres"), T("bus ≈ **12 m**", x=260, y=410, on="12")),
       S("1 metre is 100 centimetres.", MATH("1 m = 100 cm", x=600, y=200, color=GREEN)),
       S("Your turn. Which would you measure in metres? Pause the video and choose.", pause="6.1-k1", do=[PAUSE("Which would you measure in METRES? 🐞 ladybird, 🚌 bus or ✏️ pencil?")]),
       S("The bus! It is very long.", RING("b", on="bus", color=GREEN))),
    SC("idea", "Reading a ruler",
       S("To measure with a ruler, line one end up with 0.", NL("r", 0, 15, x0=100, x1=850, y=420), EMO("🖍️", 760, 300, 64, id="c"), MOVE("c", -660, 70, on="line one", dur=1), RING(x=100, y=380, w=4, h=60, on="0.", pad=6)),
       S("Then read the number at the other end. This crayon is 9 centimetres long.", DOT("r", 9, on="other end", color=GREEN), JUMP("r", 0, 9, on="This crayon", dur=1.6), B("9 cm", x=600, y=200, color=GREEN, on="9 centimetres"))),
    SC("youtry", "Your turn",
       S("Your turn. A crayon starts at 0 and ends at the arrow. How long is it? Pause the video and choose.", pause="6.1-k2", do=[PAUSE("A crayon starts at 0 and ends at the arrow. How long is it, in cm?")]),
       S("9 centimetres! Read the number at the end.", NL("r", 0, 15, x0=100, x1=850, y=420), DOT("r", 9, on="Read", color=GREEN), B("9 cm", x=100, y=200, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko measured a crayon but started at 2, not 0. He says it is 9 centimetres. Can you spot the mistake?", NL("r", 0, 15, x0=100, x1=850, y=420), EMO("🖍️", 216, 360, 56, on="started at 2"), DOT("r", 2, on="started at 2", color=RED), DOT("r", 9, on="He says", color=RED), T("Kiko: 9 cm", x=100, y=200, id="bad", on="He says"), wait=3),
       S("Start at 0! From 2 to 9 is only 7 centimetres.", CROSS("bad"), JUMP("r", 2, 9, on="From 2", dur=1.5), B("7 cm", x=100, y=280, color=GREEN, on="7 centimetres"))),
    SC("life", "In real life",
       S("We measure every day. A door is about 2 metres tall.", EMO("🚪", 100, 180, 100, on="door"), T("about **2 m**", x=240, y=210, on="2 metres")),
       S("And your hand is about 10 centimetres wide!", EMO("✋", 100, 320, 80, on="hand"), T("about **10 cm**", x=240, y=340, on="10 centimetres"))),
    SC("summary", "Remember",
       S("Let's remember. Short things in centimetres. Long things in metres.", T("short → **cm** · long → **m**", x=100, y=190)),
       S("Line up the end with 0 on the ruler.", T("Start at **0**.", x=100, y=270), NL("r", 0, 10, x0=100, x1=700, y=420, on="ruler"), DOT("r", 0, on="0", color=GREEN))),
]

VIDEOS["6.2"] = [
    SC("story", "The kitchen",
       S("Dad is cooking. He weighs flour and fills a jug with milk.", EMO("👨‍🍳", 100, 180, 90), EMO("🌾", 300, 190, 72, on="flour"), BAL("b", 560, 150, l="🌾", r="", on="weighs"), EMO("🥛", 300, 300, 72, on="milk")),
       S("We need units to measure mass and capacity.", T("mass and capacity", x=100, y=440))),
    SC("idea", "Grams and kilograms",
       S("Light things are measured in grams. A pencil is a few grams.", EMO("✏️", 100, 190, 64, on="Light"), T("**g**: light things", x=240, y=200, on="grams")),
       S("Heavier things are measured in kilograms. A big bag of rice is a few kilograms.", EMO("🍚", 100, 290, 72, on="rice"), T("**kg**: heavy things", x=240, y=300, on="kilograms"), BAL("b", 640, 180, l="🍚", r="✏️", on="Heavier"), TILT("b", 14, on="kilograms")),
       S("1 kilogram is 1000 grams.", MATH("1 kg = 1000 g", x=100, y=420, color=GREEN)),
       S("Your turn. Which unit would you use for the mass of a dog? Pause the video and choose.", pause="6.2-k1", do=[PAUSE("Which unit would you use for the mass of a dog?")]),
       S("Kilograms! A dog is quite heavy.", EMO("🐕", 100, 480, 72, on="dog"), T("**kg**", x=220, y=500, color=GREEN, on="Kilograms"))),
    SC("idea", "Millilitres and litres",
       S("Small amounts of liquid are measured in millilitres. A spoon holds about 5 millilitres.", EMO("🥄", 100, 190, 72, on="spoon"), T("**ml**: small amounts", x=240, y=200, on="millilitres")),
       S("Large amounts are measured in litres. A big jug holds about 1 litre.", EMO("🫗", 100, 290, 80, on="jug"), T("**l**: large amounts", x=240, y=300, on="litres"), MATH("1 l = 1000 ml", x=640, y=300, color=GREEN, on="1 litre"))),
    SC("youtry", "Your turn",
       S("Your turn. Which holds about 1 litre? Pause the video and choose.", pause="6.2-k2", do=[PAUSE("Which holds about 1 litre? a swimming pool, a big jug or a teaspoon?")]),
       S("A big jug! A swimming pool holds much more, and a teaspoon much less.", EMO("🫗", 100, 190, 90, id="j", on="big jug"), RING("j", on="big jug", color=GREEN), EMO("🏊", 300, 190, 72, on="swimming pool"), EMO("🥄", 460, 190, 64, on="teaspoon"))),
    SC("error", "Spot the mistake",
       S("Kiko says his pet hamster weighs 2 kilograms. Can you spot the mistake?", EMO("🐹", 100, 190, 80, on="hamster"), T("Kiko: 2 kg", x=240, y=210, id="bad", on="2 kilograms"), wait=3),
       S("A hamster is very light! We measure it in grams. It weighs about 100 grams.", CROSS("bad"), BAL("b", 560, 170, l="🐹", r="🍚", on="light"), TILT("b", -14, on="light", down="r"), T("about **100 g**", x=240, y=300, color=GREEN, on="100 grams"))),
    SC("life", "In real life",
       S("Look at the shop. Apples are sold in kilograms.", EMO("🍎🍎🍎", 100, 190, 64, on="Apples", seq=0.2), T("**kg**", x=360, y=210, on="kilograms")),
       S("And juice comes in litre bottles!", EMO("🧃", 100, 310, 72, on="juice"), T("**1 l**", x=220, y=330, on="litre"))),
    SC("summary", "Remember",
       S("Let's remember. Mass is measured in grams and kilograms.", T("mass: **g** and **kg**", x=100, y=190)),
       S("Capacity is measured in millilitres and litres.", T("capacity: **ml** and **l**", x=100, y=270))),
]
