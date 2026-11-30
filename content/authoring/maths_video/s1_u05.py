# -*- coding: utf-8 -*-
"""Stage 1 · Unit 5 lesson videos (Camday's own script, spoken by Spike). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.15 × its size wide."""
from maths_video.prim import *

TRI = [[0, 3.4], [4, 3.4], [2, 0]]
TRI_DOWN = [[0, 0], [4, 0], [2, 3.4]]
SQ = [[0, 0], [3, 0], [3, 3], [0, 3]]
RECT = [[0, 0], [5, 0], [5, 2.5], [0, 2.5]]
VIDEOS = {}

VIDEOS["5.1"] = [
    SC("story", "The shape hunt",
       S("Mia goes on a shape hunt in her house. She finds a clock, a window and a slice of cake.", EMO("👧", 100, 200, 90, id="m"), MOVE("m", 120, 0, on="shape hunt", dur=1.2), EMO("🕰️", 400, 190, 80, on="clock"), EMO("🪟", 580, 190, 80, on="window"), EMO("🍰", 760, 190, 80, on="cake")),
       S("What shapes can she see? Let's find out.", RING(x=390, y=180, w=100, h=100, on="shapes", out=0.8), RING(x=570, y=180, w=100, h=100, on="see", out=0.8), RING(x=750, y=180, w=100, h=100, on="find", out=0.8), T("What shapes can you see?", x=100, y=360, on="Let's"))),
    SC("idea", "Flat shapes",
       S("A circle is round. A triangle has 3 straight sides.", FIG("circle", 40, 150, 260, on="circle"), POLY("tri", TRI, 380, 160, 50, on="triangle", each=["3", "straight", "sides"])),
       S("A square has 4 sides, all the same length. A rectangle has 4 sides: two long and two short.", POLY("sq", SQ, 640, 160, 50, on="square", each=["4 sides", "all", "same", "length"]), POLY("re", RECT, 380, 400, 46, on="rectangle", each=["4 sides:", "two long", "and two", "short."])),
       S("Your turn. What is this shape? Pause the video and choose.", pause="5.1-k1", do=[PAUSE("What is this shape?")]),
       S("A triangle! It has 3 straight sides.", RING("tri", on="triangle", color=GREEN), T("**triangle**: 3 sides", x=900, y=200, color=GREEN, on="3 straight"))),
    SC("ido", "Watch me: count the sides",
       S("Watch me count the sides of a square. I put my finger on one side and go round: 1, 2, 3, 4.", POLY("sq", SQ, 120, 170, 80, on="square", each=["1,", "2,", "3,", "4."])),
       S("A square has 4 sides.", B("4 sides", x=480, y=260, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. How many sides does a square have? Pause the video and choose.", pause="5.1-k2", do=[PAUSE("How many sides does a square have?")]),
       S("4 sides, all the same length.", POLY("sq", SQ, 120, 170, 70, each=["4", "sides", "same", "length"]), B("4", x=480, y=220, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko turned a triangle upside down. He says it is not a triangle any more. Is he right?", POLY("t", TRI, 120, 170, 60), MOVE("t", 0, 0, rot=180, on="upside down", dur=1.2), T("Kiko: not a triangle", x=480, y=220, id="bad", on="He says"), wait=3),
       S("No! It still has 3 straight sides. A turned shape keeps its name.", CROSS("bad"), MOVE("t", 0, 0, fade=True, dur=0.4), POLY("t2", TRI_DOWN, 120, 170, 60, each=["3", "straight", "sides."]), T("Still a **triangle**!", x=480, y=310, color=GREEN, on="keeps"))),
    SC("life", "In real life",
       S("Shapes are all around us. A wheel is a circle. A door is a rectangle.", EMO("🛞", 100, 190, 80, id="wh", on="wheel"), MOVE("wh", 120, 0, rot=360, on="wheel", dur=1.4), T("circle", x=340, y=210, on="circle"), EMO("🚪", 560, 190, 80, on="door"), T("rectangle", x=680, y=210, on="rectangle")),
       S("And a slice of pizza looks like a triangle!", EMO("🍕", 100, 310, 80, on="pizza"), POLY("p", TRI, 240, 300, 26, on="triangle"), T("triangle", x=380, y=330, on="triangle"))),
    SC("summary", "Remember",
       S("Let's remember. A circle is round. A triangle has 3 sides.", T("**circle**: round · **triangle**: 3 sides", x=100, y=190)),
       S("A square and a rectangle have 4 sides.", T("**square** and **rectangle**: 4 sides", x=100, y=270), POLY("s", SQ, 140, 360, 40, on="square"), POLY("r", RECT, 340, 380, 34, on="rectangle"))),
]

VIDEOS["5.2"] = [
    SC("story", "The toy box",
       S("Leo tidies his toy box. He finds a ball, a dice and a box of crayons.", EMO("🧸", 100, 180, 90), EMO("⚽", 300, 190, 80, on="ball"), EMO("🎲", 460, 190, 80, on="dice"), EMO("📦", 620, 190, 80, on="crayons")),
       S("Which toys can roll? Which toys can stack? Let's find out.", T("Roll or stack?", x=100, y=330, on="roll"))),
    SC("idea", "Solid shapes",
       S("A ball is a sphere. A dice is a cube.", EMO("⚽", 100, 190, 80, on="ball"), T("sphere", x=200, y=210, on="sphere"), EMO("🎲", 460, 190, 80, on="dice"), T("cube", x=560, y=210, on="cube")),
       S("A tin is a cylinder. An ice cream cone is a cone. A cereal box is a cuboid.", EMO("🥫", 100, 300, 80, on="tin"), T("cylinder", x=200, y=320, on="cylinder"), EMO("🍦", 460, 300, 80, on="ice"), T("cone", x=560, y=320, on="cone."), EMO("📦", 100, 410, 80, on="cereal"), T("cuboid", x=200, y=430, on="cuboid")),
       S("Your turn. What shape is a dice? Pause the video and choose.", pause="5.2-k1", do=[PAUSE("What shape is a dice?")]),
       S("A cube! It has flat square faces.", RING(x=450, y=180, w=230, h=100, on="cube", color=GREEN), T("🎲 = **cube**", x=740, y=210, color=GREEN, on="flat"))),
    SC("idea", "Roll or stack?",
       S("Shapes with curved surfaces can roll, like a sphere and a cylinder.", EMO("⚽", 100, 190, 80, id="b", on="sphere"), EMO("🥫", 100, 300, 80, id="c", on="cylinder"), MOVE("b", 520, 0, rot=540, on="roll", dur=2), MOVE("c", 520, 0, rot=540, on="cylinder", dur=2), T("roll", x=760, y=250, on="cylinder")),
       S("Shapes with flat faces can stack, like a cube and a cuboid. A cylinder can do both!", EMO("📦", 100, 470, 64, id="s1", on="cube"), EMO("📦", 300, 470, 64, id="s2", on="cuboid"), MOVE("s2", -200, -74, on="cuboid", dur=0.9), T("stack", x=220, y=440, on="stack"))),
    SC("youtry", "Your turn",
       S("Your turn. Which shape rolls in every direction? Pause the video and choose.", pause="5.2-k2", do=[PAUSE("Which shape rolls in every direction?")]),
       S("A sphere! It is curved all over.", EMO("⚽", 400, 260, 90, id="b"), MOVE("b", 220, -60, rot=360, on="sphere", dur=0.9), MOVE("b", -260, 90, rot=0, on="curved", dur=0.9), T("⚽ **sphere** rolls every way", x=100, y=190, color=GREEN, on="sphere"))),
    SC("error", "Spot the mistake",
       S("Kiko tried to stack two balls. Can you spot the mistake?", EMO("⚽", 120, 260, 72), EMO("⚽", 120, 180, 72, id="top", on="stack"), T("Kiko: stack the balls", x=300, y=230, id="bad", on="Kiko"), wait=3),
       S("A sphere has no flat face, so it rolls off! Use cubes to stack.", CROSS("bad"), MOVE("top", 240, 90, rot=300, on="rolls off", dur=1), EMO("📦", 140, 420, 64, on="cubes"), EMO("📦", 140, 350, 64, on="stack."), T("Stack **cubes**, not spheres.", x=300, y=400, color=GREEN, on="Use"))),
    SC("life", "In real life",
       S("Solid shapes are all around us. A tin of beans is a cylinder.", EMO("🥫", 100, 190, 80, on="tin"), T("cylinder", x=220, y=210, on="cylinder")),
       S("A party hat is a cone. And a present is a cuboid!", EMO("🥳", 100, 300, 80, on="party"), T("cone", x=220, y=320, on="cone."), EMO("🎁", 460, 300, 80, on="present"), T("cuboid", x=580, y=320, on="cuboid"))),
    SC("summary", "Remember",
       S("Let's remember. Sphere, cube, cylinder, cone and cuboid.", T("sphere", x=100, y=190, on="Sphere"), T("cube", x=260, y=190, on="cube"), T("cylinder", x=380, y=190, on="cylinder"), T("cone", x=560, y=190, on="cone"), T("cuboid", x=680, y=190, on="cuboid")),
       S("Curved shapes roll. Flat faces stack.", T("**Curved** rolls. **Flat** stacks.", x=100, y=270), EMO("⚽", 100, 350, 64, id="b", on="roll"), MOVE("b", 300, 0, rot=360, on="roll", dur=1.2))),
]
