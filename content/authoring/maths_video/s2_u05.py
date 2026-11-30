# -*- coding: utf-8 -*-
"""Stage 2 · Unit 5 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
import math
from maths_video.prim import *

REG = lambda n: [[2 + 2 * math.sin(2 * math.pi * i / n + math.pi / n), 2 - 2 * math.cos(2 * math.pi * i / n + math.pi / n)] for i in range(n)]   # regular n-gon in a 4 × 4 box, flat side at the bottom
def CORNERS(pts, x, y, k, *words, **o):   # a red dot pops on each vertex as its word is said
    return [EMO("🔴", x + u * k - 13, y + v * k - 13, 22, on=w, **o) for (u, v), w in zip(pts, words)]
VIDEOS = {}

VIDEOS["5.1"] = [
    SC("story", "The road signs",
       S("On the way to school, Ben sees road signs. A stop sign has 8 sides!", EMO("🚸", 100, 190, 80, on="road signs"), EMO("🛑", 300, 190, 90, on="stop sign"), POLY("o", REG(8), 520, 150, 55, on="8 sides")),
       S("Let's learn about sides and vertices.", T("sides and vertices", x=100, y=420))),
    SC("idea", "Sides and vertices",
       S("A side is a straight line. A vertex is a corner where two sides meet.", POLY("sq", [[0, 0], [3, 0], [3, 3], [0, 3]], 100, 170, 60, each=["side", "straight"]), *CORNERS([[0, 0]], 100, 170, 60, "vertex"), T("**side**", x=330, y=200, on="side"), T("**vertex** = corner", x=330, y=260, on="vertex")),
       S("A pentagon has 5 sides and 5 vertices.", POLY("p", REG(5), 640, 170, 55, each=["pentagon", "5 sides", "and", "5", "vertices"]), T("pentagon: **5**", x=660, y=420, on="pentagon"))),
    SC("idea", "Hexagon and octagon",
       S("A hexagon has 6 sides. An octagon has 8 sides.", POLY("h", REG(6), 100, 170, 55, on="hexagon", seq=0.25), T("hexagon: **6**", x=110, y=420, on="6 sides"), POLY("o", REG(8), 480, 170, 55, on="octagon", seq=0.2), T("octagon: **8**", x=490, y=420, on="8 sides")),
       S("Your turn. How many sides does this shape have? Pause the video and choose.", pause="5.1-k1", do=[PAUSE("How many sides does this shape have?")]),
       S("6 sides! It is a hexagon.", RING("h", on="6 sides", color=GREEN))),
    SC("ido", "Watch me: mark where you start",
       S("Watch me count the sides of a hexagon. I mark where I start, then count round: 1, 2, 3, 4, 5, 6.", POLY("h", REG(6), 120, 160, 70, each=["1,", "2,", "3,", "4,", "5,", "6."]), EMO("⭐", 230, 430, 40, on="mark")),
       S("Back at the start. 6 sides!", B("6 sides", x=520, y=260, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What is this shape? Pause the video and choose.", pause="5.1-k2", do=[PAUSE("What is this shape?")]),
       S("A pentagon! It has 5 sides.", POLY("p", REG(5), 120, 170, 60, each=["5", "sides."]), B("pentagon", x=480, y=240, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko counted the sides of a pentagon and got 6. Can you spot the mistake?", POLY("p", REG(5), 120, 170, 60, each=["counted", "the", "sides", "of a", "pentagon"]), T("Kiko: 6", x=480, y=220, id="bad", on="got 6"), wait=3),
       S("Kiko counted one side twice! Mark where you start so you know when to stop.", CROSS("bad"), EMO("⭐", 230, 440, 40, on="Mark"), T("**5** sides", x=480, y=310, color=GREEN, on="Mark"))),
    SC("life", "In real life",
       S("Shapes are all around us. A honeycomb is made of hexagons.", EMO("🐝", 100, 190, 72, on="honeycomb"), POLY("h1", REG(6), 260, 170, 30, on="hexagons"), POLY("h2", REG(6), 380, 170, 30, on="hexagons"), POLY("h3", REG(6), 320, 270, 30, on="hexagons")),
       S("And a stop sign is an octagon!", EMO("🛑", 600, 200, 90, on="stop"), T("octagon", x=720, y=230, on="octagon"))),
    SC("summary", "Remember",
       S("Let's remember. A vertex is a corner where two sides meet.", T("**vertex** = corner", x=100, y=190)),
       S("Pentagon: 5 sides. Hexagon: 6 sides. Octagon: 8 sides.", T("pentagon **5**", x=100, y=270, on="Pentagon"), T("hexagon **6**", x=360, y=270, on="Hexagon"), T("octagon **8**", x=600, y=270, on="Octagon"))),
]

NET = [(1, 0), (0, 1), (1, 1), (2, 1), (3, 1), (1, 2)]   # a cube net, face by face
VIDEOS["5.2"] = [
    SC("story", "The present",
       S("Lily wraps a present. It is a box shaped like a cube.", EMO("🎁", 100, 190, 100, on="present"), EMO("📦", 300, 200, 90, on="box"), T("a **cube**", x=440, y=220, on="cube")),
       S("How many faces does it have? Let's find out.", T("How many faces?", x=100, y=380))),
    SC("idea", "Faces of 3D shapes",
       S("A face is a flat surface. If we unfold a cube, we can count its faces: 1, 2, 3, 4, 5, 6.", *[EMO("🟦", 160 + c * 74, 160 + r * 74, 60, on=w) for (c, r), w in zip(NET, ["1,", "2,", "3,", "4,", "5,", "6."])], *[T(str(i + 1), x=184 + c * 74, y=176 + r * 74, on=w, color="#fff") for i, ((c, r), w) in enumerate(zip(NET, ["1,", "2,", "3,", "4,", "5,", "6."]))]),
       S("A cube has 6 square faces. A cuboid has 6 faces too.", B("cube: 6 faces", x=560, y=200, color=GREEN, on="cube has"), T("cuboid: 6 faces", x=560, y=290, on="cuboid")),
       S("A cylinder has 2 flat circle faces and a curved surface. A sphere has no flat faces.", EMO("🥫", 560, 360, 64, on="cylinder"), T("2 flat faces", x=660, y=380, on="2 flat"), EMO("⚽", 560, 450, 56, on="sphere"), T("no flat faces", x=660, y=460, on="no flat"))),
    SC("youtry", "Your turn",
       S("Your turn. How many faces does a cube have? Pause the video and choose.", pause="5.2-k1", do=[PAUSE("How many faces does a cube have?")]),
       S("6 faces! Top, bottom and 4 around the sides.", EMO("🎲", 100, 190, 100), T("top, bottom + 4 sides = **6**", x=260, y=220, color=GREEN, on="Top"))),
    SC("idea", "Line of symmetry",
       S("A shape is symmetrical if a line splits it into two halves that match, like a mirror.", EMO("🦋", 120, 170, 200, id="b"), RING(x=218, y=170, w=4, h=210, on="line", color=BLUE, pad=2), T("mirror line", x=420, y=200, on="mirror")),
       S("A butterfly is symmetrical. Both wings are the same.", RING(x=110, y=170, w=110, h=200, on="Both", out=1, color=GREEN), RING(x=222, y=170, w=110, h=200, on="wings", out=1, color=GREEN), T("both halves **match**", x=420, y=280, color=GREEN, on="same"))),
    SC("youtry", "Your turn",
       S("Your turn. Which picture is symmetrical? Pause the video and choose.", pause="5.2-k2", do=[PAUSE("Which picture is symmetrical? 👉 👟 🦋")]),
       S("The butterfly! A pointing hand and a shoe do not match on both sides.", EMO("👉", 100, 200, 80, on="pointing"), EMO("👟", 260, 200, 80, on="shoe"), EMO("🦋", 420, 190, 90, id="b", on="butterfly"), RING("b", on="butterfly", color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko says a sphere has 1 flat face. Can you spot the mistake?", EMO("⚽", 100, 190, 90, id="s", on="sphere"), T("Kiko: 1 flat face", x=260, y=220, id="bad", on="1 flat"), wait=3),
       S("A sphere is curved all over. It has no flat faces at all!", CROSS("bad"), MOVE("s", 300, 120, rot=360, on="curved", dur=1.2), T("**0** flat faces", x=260, y=310, color=GREEN, on="no flat"))),
    SC("life", "In real life",
       S("Symmetry is everywhere. Look at a leaf or a face.", EMO("🍃", 100, 190, 80, on="leaf"), EMO("🙂", 260, 190, 80, on="face"), RING(x=297, y=186, w=4, h=90, on="face", color=BLUE, pad=2)),
       S("And dice are cubes with 6 faces!", EMO("🎲🎲", 100, 320, 72, on="dice"), T("6 faces", x=320, y=340, on="6 faces"))),
    SC("summary", "Remember",
       S("Let's remember. A face is a flat surface. A cube has 6 faces.", T("**cube**: 6 faces", x=100, y=190)),
       S("A symmetrical shape has two matching halves.", T("**symmetry**: two matching halves", x=100, y=270), EMO("🦋", 640, 230, 100, on="matching"))),
]
