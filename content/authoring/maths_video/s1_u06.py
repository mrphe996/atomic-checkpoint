# -*- coding: utf-8 -*-
"""Stage 1 · Unit 6 lesson videos (Camday's own script, spoken by Spike). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["6.1"] = [
    SC("story", "The snake race",
       S("Zoe and Max make play-dough snakes. Whose snake is longer?", T("Zoe", x=100, y=200, on="Zoe"), EMO("🟩🟩🟩🟩🟩🟩", 220, 195, 44, on="Zoe", seq=0.12), T("Max", x=100, y=280, on="Max"), EMO("🟧🟧🟧🟧", 220, 275, 44, on="snakes", seq=0.12), T("Whose snake is **longer**?", x=100, y=380, on="Whose"))),
    SC("idea", "Comparing lengths",
       S("We use words like longer, shorter and taller.", T("longer", x=100, y=190, on="longer"), T("shorter", x=280, y=190, on="shorter"), T("taller", x=480, y=190, on="taller")),
       S("Line things up at one end to compare fairly. This blue line is longer than the red line.", EMO("🟦🟦🟦🟦🟦🟦🟦", 100, 280, 44), EMO("🟥🟥🟥🟥", 260, 340, 44, id="red"), MOVE("red", -160, 0, on="one end"), RING(x=94, y=268, w=8, h=120, on="one end", color=GREEN, pad=4), T("blue is **longer**", x=560, y=300, color=GREEN, on="blue")),
       S("Your turn. The blue line is 7 cubes. The red line is 4 cubes. Which is longer? Pause the video and choose.", pause="6.1-k1", do=[PAUSE("The blue line is 7 cubes. The red line is 4 cubes. Which is longer?")]),
       S("Blue! 7 cubes is longer than 4 cubes.", MATH("7 > 4", x=560, y=380, color=GREEN))),
    SC("ido", "Watch me: measure with cubes",
       S("Watch me measure a pencil with cubes. I put cubes along it, with no gaps.", EMO("✏️", 100, 180, 80, id="p"), MOVE("p", 0, 0, rot=45, dur=0.6), EMO("🟦🟦🟦🟦🟦", 100, 280, 44, id="cb", on="cubes along", seq=0.3)),
       S("I count the cubes: 1, 2, 3, 4, 5. The pencil is 5 cubes long.", COUNT("cb", "1,", "2,", "3,", "4,", "5."), T("**5 cubes** long", x=500, y=290, color=GREEN, on="The pencil"))),
    SC("youtry", "Your turn",
       S("Your turn. How many cubes long is the line? Pause the video and choose.", pause="6.1-k2", do=[PAUSE("How many cubes long is the line? 🟦🟦🟦🟦🟦🟦")]),
       S("6 cubes! Count each cube once.", EMO("🟦🟦🟦🟦🟦🟦", 100, 200, 44, seq=0.35, count=True, on="Count"), T("**6 cubes**", x=500, y=210, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko says his snake is longer. But he did not line them up at the same end! Can you spot the mistake?", EMO("🟩🟩🟩", 300, 190, 44, id="g"), EMO("🟨🟨🟨🟨", 100, 250, 44), T("Kiko: green is longer", x=500, y=210, id="bad", on="Kiko"), RING(x=94, y=180, w=210, h=130, on="same end", color=RED), wait=3),
       S("Line them up at one end. Now we see: yellow is longer!", CROSS("bad"), MOVE("g", -200, 0, on="Line them"), RING(x=262, y=244, w=60, h=60, on="yellow", color=GREEN), T("yellow is **longer**", x=500, y=300, color=GREEN, on="yellow"))),
    SC("life", "In real life",
       S("We compare lengths every day. Who is the tallest in your family?", EMO("👨👩👦", 100, 190, 80, id="f"), COUNT("f", on="tallest", seq=0.3, count=False), T("tallest?", x=420, y=210, on="tallest")),
       S("And which scarf is longer for a cold day?", EMO("🧣", 100, 310, 80, on="scarf"), EMO("🧣", 220, 330, 56, on="longer"), T("longer scarf", x=340, y=330, on="longer"))),
    SC("summary", "Remember",
       S("Let's remember. Line things up at one end to compare.", T("Line up at **one end**.", x=100, y=190), EMO("🟦🟦🟦🟦🟦", 100, 300, 40), EMO("🟥🟥🟥", 250, 350, 40, id="r"), MOVE("r", -150, 0, on="one end")),
       S("We can measure with cubes. Count each cube once.", T("Measure with **cubes**.", x=100, y=480), COUNT("r", on="Count", seq=0.3))),
]

VIDEOS["6.2"] = [
    SC("story", "The picnic basket",
       S("Grandpa packs a picnic. He has a big melon and a little grape.", EMO("👴", 100, 190, 90), EMO("🧺", 260, 200, 80), EMO("🍉", 900, 190, 90, id="m", on="melon"), MOVE("m", -480, 0, on="melon", dur=1), EMO("🍇", 900, 300, 60, id="g", on="grape"), MOVE("g", -360, -90, on="grape", dur=1)),
       S("Which one is heavier? Let's find out.", T("Which is **heavier**?", x=100, y=360))),
    SC("idea", "Heavier and lighter",
       S("A thing that is harder to lift is heavier. An elephant is heavier than a feather!", EMO("🐘", 100, 190, 90, on="elephant"), EMO("🪶", 300, 210, 60, on="feather"), T("heavier", x=100, y=300, on="heavier than"), T("lighter", x=300, y=300, on="feather")),
       S("On a balance, the heavier side goes down.", BAL("b", 520, 170, l="🐘", r="🪶", on="balance"), TILT("b", 14, on="goes down")),
       S("Your turn. Which is heavier? Pause the video and choose.", pause="6.2-k1", do=[PAUSE("Which is heavier: an elephant 🐘 or a feather 🪶?")]),
       S("The elephant! It is much harder to lift.", T("🐘 is **heavier**", x=100, y=400, color=GREEN))),
    SC("idea", "Full and empty",
       S("A cup is full when no more will fit. It is empty when there is nothing in it.", EMO("🥛", 100, 190, 90, on="full"), T("full", x=100, y=300, on="full"), EMO("🫙", 400, 190, 90, on="empty"), T("empty", x=400, y=300, on="empty")),
       S("Half full is in between.", T("**half full** is in between", x=100, y=380), RING(x=240, y=180, w=120, h=110, on="in between", color=BLUE), EMO("🥤", 260, 190, 80, on="in between"))),
    SC("youtry", "Your turn",
       S("Your turn. A jug has nothing in it. It is… Pause the video and choose.", pause="6.2-k2", do=[PAUSE("A jug has nothing in it. It is…")]),
       S("Empty! There is nothing in it.", EMO("🫙", 100, 190, 100), B("empty", x=260, y=210, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko says a big balloon is heavier than a small rock, because it is bigger. Is he right?", EMO("🎈", 100, 190, 100, on="balloon"), EMO("🪨", 300, 230, 60, on="rock"), T("Kiko: balloon is heavier", x=440, y=220, id="bad", on="because"), wait=3),
       S("No! Big things can be light. Feel it, or use a balance. The rock is heavier.", CROSS("bad"), BAL("b", 520, 290, l="🎈", r="🪨", on="balance"), TILT("b", -14, on="rock is", down="r"), T("The rock is **heavier**.", x=100, y=420, color=GREEN, on="rock is"))),
    SC("life", "In real life",
       S("At the shop, a bag of potatoes is heavy. A bag of crisps is light.", EMO("🥔", 100, 190, 80, on="potatoes"), T("heavy", x=220, y=210, on="heavy"), EMO("🍿", 460, 190, 80, on="crisps"), T("light", x=580, y=210, on="light")),
       S("And we fill a bath until it is nearly full!", EMO("🛁", 100, 310, 80, on="bath"), EMO("💧💧💧", 220, 320, 50, on="fill", seq=0.25), T("nearly full", x=440, y=330, on="nearly"))),
    SC("summary", "Remember",
       S("Let's remember. On a balance, the heavier side goes down.", T("The **heavier** side goes down.", x=100, y=190), BAL("b", 600, 220, l="🍉", r="🍇", on="balance"), TILT("b", 14, on="goes down")),
       S("Full, half full and empty.", T("full", x=100, y=280, on="Full"), T("half full", x=200, y=280, on="half"), T("empty", x=360, y=280, on="empty"))),
]
