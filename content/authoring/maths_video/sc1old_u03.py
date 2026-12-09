# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 3 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_kids.py)."""
from maths_video.prim import *
from maths_video.art_kids import sort_board, sort_go
from maths_video.art_matter import svgv

VIDEOS = {}
SB, SH, GR = "sb", "sh", "gr"
LUNCH = [("🥄", 0), ("🥛", 1), ("🪵", 2)]
LMATS = ["metal", "glass", "wood"]
MATS = ["metal", "wood", "plastic", "glass", "fabric"]
SPOONS = [("🥄", 0), ("🥢", 1), ("🍴", 2)]
FEEL = [("🪨", 0), ("☁️", 1), ("🧸", 1), ("🧱", 0)]
SAFE_FEEL = [("🛏️", 1), ("🛣️", 0), ("🛋️", 1), ("🏠", 0)]

VIDEOS["3.1"] = [
    SC("story", "Lunch time",
       S("At lunch, Ben has a metal spoon, a glass cup and a wooden table.", EMO("👦", 140, 300, 90, on="Ben"), ART(SB, sort_board(LUNCH, LMATS), 520, 150, 460), HIDE(SB, ["b0", "b1", "b2"]), GLOW(SB, "i0", on="metal spoon"), GLOW(SB, "i1", on="glass cup"), GLOW(SB, "i2", on="wooden table")),
       S("What is each thing made of? Let's find out.", SHOW(SB, ["b0", "b1", "b2"], stag=0.3, on="made of"), T("What is it **made of**?", x=80, y=420))),
    SC("recall", "Using our senses",
       S("Let's remember. We can look at things, and touch them, to find out about them.", EMO("👀", 680, 240, 90, on="look"), EMO("✋", 840, 240, 90, on="touch")),
       S("Quick question. Which sense tells you a stone is hard?", EMO("🪨", 760, 440, 90), T("A stone is hard. Which sense?", x=80, y=300, w=440, id="q"), wait=3),
       S("Touch!", TICK("q"), B("touch", x=80, y=380, color=GREEN))),
    SC("idea", "Objects and materials",
       S("An object is a thing, like a spoon. The material is what it is made of.", T("**object** = a thing", x=80, y=190, on="An object"), T("**material** = what it is made of", x=80, y=250, w=440, on="The material"), EMO("🥄", 760, 280, 130, id="spn", on="like a spoon")),
       S("A spoon can be made of metal, wood or plastic.", OUT("spn"), ART(SB, sort_board(SPOONS, ["metal", "wood", "plastic"]), 520, 150, 460), *sort_go(SB, SPOONS, ["metal", "wood", "plastic"], ["metal", "wood", "plastic"])),
       S("Other materials are glass, like a mirror, and fabric, like a T-shirt.", OUT(SB), EMO("🪞", 700, 300, 100, on="glass"), EMO("👕", 880, 300, 100, on="fabric"), T("**glass**: mirror", x=80, y=330, on="glass"), T("**fabric**: T-shirt", x=80, y=390, on="fabric"))),
    SC("ido", "Watch me",
       S("Watch me look at a chair. It has wooden legs, and a fabric seat. One object can have two materials!", EMO("🪑", 760, 280, 160), T("legs: **wood**", x=80, y=190, on="wooden legs"), T("seat: **fabric**", x=80, y=250, on="fabric seat"), B("two materials!", x=80, y=330, color=GREEN, on="two materials"))),
    SC("wedo", "Together",
       S("Let's think together. What is a key made of? Think with me.", EMO("🔑", 760, 280, 120), wait=3),
       S("Metal!", B("metal", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What is a window made of? Pause the video and choose.", EMO("🪟", 760, 260, 110, on="window"), pause="3.1-k1", do=[PAUSE("What is a window made of?")]),
       S("Glass! We can see through it.", B("glass", x=80, y=200, color=GREEN)),
       S("One more. Which object is made of fabric? A sock, a key, or a pencil? Pause the video and choose.", EMO("🧦", 640, 450, 80), EMO("🔑", 790, 450, 80), EMO("✏️", 940, 450, 80), pause="3.1-k2", do=[PAUSE("Which object is made of fabric?")]),
       S("The sock!", B("sock", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: all chairs are made of wood. Can you spot the mistake?", EMO("🪑", 760, 280, 130), T("all chairs are wood?", x=80, y=220, id="bad", on="all chairs"), wait=3),
       S("Chairs can be wood, metal or plastic! Look closely, and feel it if you can.", CROSS("bad", on="Chairs can be"), T("wood, metal, plastic", x=80, y=310, color=GREEN, on="wood, metal"))),
    SC("life", "In real life",
       S("Builders choose materials. Glass for windows, so we can see out. Bricks for walls, to keep us safe.", EMO("👷", 640, 260, 100, on="Builders"), EMO("🪟", 790, 260, 100, on="Glass"), EMO("🧱", 940, 260, 100, on="Bricks"))),
    SC("story", "Back to lunch",
       S("So Ben's spoon is metal, his cup is glass, and his table is wood. Lots of materials at lunch!", ART(SB, sort_board(LUNCH, LMATS), 520, 150, 460), *sort_go(SB, LUNCH, LMATS, ["spoon is metal", "cup is glass", "table is wood"]))),
    SC("summary", "Remember",
       S("Let's remember. An object is a thing. A material is what it is made of.", T("**Object** = thing.", x=80, y=190), T("**Material** = what it is made of.", x=80, y=250, w=460)),
       S("Materials include metal, wood, plastic, glass and fabric.", T("metal, wood, plastic, glass, fabric", x=80, y=330, w=460))),
]

VIDEOS["3.2"] = [
    SC("story", "The feely bag",
       S("Mia puts her hand in a feely bag. She feels something soft, and something hard.", EMO("👧", 140, 300, 90, on="Mia"), EMO("👜", 760, 280, 150, id="bag", on="feely bag"), MOVE("bag", 0, -8, on="soft", dur=0.3), MOVE("bag", 0, 0, on="hard", dur=0.3), T("soft?", x=80, y=200, on="soft"), T("hard?", x=260, y=200, on="hard")),
       S("How can we describe materials? Let's find out.", T("How do we **describe** materials?", x=80, y=420, w=460))),
    SC("recall", "Materials",
       S("Let's remember. A spoon can be metal, wood or plastic.", ART(SB, sort_board(SPOONS, ["metal", "wood", "plastic"]), 520, 150, 460), *sort_go(SB, SPOONS, ["metal", "wood", "plastic"], ["metal", "wood", "plastic"])),
       S("Quick question. What is a sock made of?", EMO("🧦", 140, 330, 80), T("A sock is …?", x=80, y=420, id="q"), wait=3),
       S("Fabric!", TICK("q"), B("fabric", x=80, y=480, color=GREEN))),
    SC("idea", "How does it feel? How does it look?",
       S("We describe materials with words. Hard or soft.", T("**hard** or **soft**", x=80, y=190, on="Hard or soft"), ART(SB, sort_board(FEEL, ["hard", "soft"]), 520, 150, 460), *sort_go(SB, FEEL, ["hard", "soft"], at=0.6)),
       S("Rough or smooth.", T("**rough** or **smooth**", x=80, y=250, on="Rough")),
       S("Shiny or dull.", T("**shiny** or **dull**", x=80, y=310, on="Shiny")),
       S("A rock is hard and rough. Cotton wool is soft. A new coin is shiny.", OUT(SB), EMO("🪨", 640, 280, 90, on="A rock"), EMO("☁️", 790, 280, 90, on="Cotton wool"), EMO("🪙", 940, 280, 90, id="cn", on="new coin"), MOVE("cn", 0, -10, on="shiny", dur=0.3))),
    SC("ido", "Watch me",
       S("Watch me test a sponge. I press it. It squashes! So it is soft.", ART(SH, svgv("0 0 300 220", '<g data-p="sp" data-o="50% 100%"><text x="150" y="190" font-size="150" text-anchor="middle">🧽</text></g><text x="230" y="60" font-size="70" data-p="hd">✋</text>'), 560, 170, 380), PA(SH, "sp", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.55)"}], 0.6, rep=2, dir="alternate", fill="none", on="I press"), T("press it: squashes", x=80, y=210, on="It squashes"), B("soft", x=80, y=290, color=GREEN, on="So it"))),
    SC("wedo", "Together",
       S("Let's think together. Run your hand over a glass window. Does it feel rough, or smooth? Think with me.", EMO("🪟", 760, 260, 120), EMO("✋", 640, 300, 70, id="hd"), MOVE("hd", 220, 0, at=0.5, dur=1.6), wait=3),
       S("Smooth!", B("smooth", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Which one is soft? A rock, a pillow, or a key? Pause the video and choose.", EMO("🪨", 640, 250, 80), EMO("🛏️", 790, 250, 80), EMO("🔑", 940, 250, 80), pause="3.2-k1", do=[PAUSE("Which one is soft?")]),
       S("The pillow!", B("pillow", x=80, y=200, color=GREEN)),
       S("One more. You press a brick, and it does not squash. Is the brick hard, or soft? Pause the video and choose.", EMO("🧱", 760, 450, 100, on="press a brick"), pause="3.2-k2", do=[PAUSE("You press a brick and it does not squash. The brick is…")]),
       S("Hard!", B("hard", x=80, y=300, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: a teddy is hard, because it is big. Can you spot the mistake?", EMO("🧸", 760, 280, 150, id="td"), T("big, so hard?", x=80, y=220, id="bad", on="is hard"), wait=3),
       S("Size does not tell us! Press it. A teddy squashes, so it is soft.", CROSS("bad", on="Size does not"), MOVE("td", 0, 20, on="squashes", dur=0.4), B("teddy is soft", x=80, y=310, color=GREEN, on="so it is soft"))),
    SC("life", "In real life",
       S("We choose soft materials for beds and pillows, and hard materials for floors and roads.", ART(SB, sort_board(SAFE_FEEL, ["hard", "soft"]), 520, 150, 460), *sort_go(SB, SAFE_FEEL, ["hard", "soft"], ["beds", "roads", "pillows", "floors"]))),
    SC("story", "Back to the feely bag",
       S("So Mia felt a soft sock, and a hard stone. Now she has words to describe them!", EMO("🧦", 680, 280, 100, on="soft sock"), T("soft", x=80, y=220, on="soft sock"), EMO("🪨", 860, 280, 100, on="hard stone"), T("hard", x=80, y=280, on="hard stone"))),
    SC("summary", "Remember",
       S("Let's remember. Materials can be hard or soft, rough or smooth, shiny or dull.", T("**hard/soft**, **rough/smooth**, **shiny/dull**", x=80, y=190, w=460)),
       S("Test by looking, and by touching.", T("**Look** and **touch** to test.", x=80, y=300))),
]
