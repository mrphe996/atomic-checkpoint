# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 3 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_kids.py, art_light.py)."""
from maths_video.prim import *
from maths_video.art_kids import sort_board, sort_go, rain_test, rain_on, tear_test, tear, shape_changes, change
from maths_video.art_light import through

VIDEOS = {}
RT, TT, TH, SB, SH = "rt", "tt", "th", "sb", "sh"
MATS = ["metal", "wood", "plastic", "glass", "fabric"]
STUFF = [("🔑", 0), ("🪵", 1), ("🪣", 2), ("🪟", 3), ("🧦", 4)]
SQUISH = [("🧽", 0), ("🥄", 1), ("🟣", 0), ("🪨", 1)]

VIDEOS["3.1"] = [
    SC("story", "A soggy hat",
       S("Jay made a hat out of paper. Then it rained. Now his hat is soggy and torn!", ART(RT, rain_test(), 520, 150, 460), HIDE(RT, ["wet", "rip"]), *[rain_on(RT, on="rained")], SHOW(RT, "wet", on="soggy", pt=True), SHOW(RT, "rip", on="torn")),
       S("Why do we choose different materials? Let's find out.", T("Which **material** for the job?", x=80, y=420, w=460))),
    SC("recall", "Materials",
       S("Let's remember. Things can be made of metal, wood, plastic, glass or fabric.", ART(SB, sort_board(STUFF, MATS), 520, 150, 460), *sort_go(SB, STUFF, MATS, ["metal", "wood", "plastic", "glass", "fabric"])),
       S("Quick question. What is a wooden spoon made of?", EMO("🥄", 140, 300, 70), T("wooden spoon → ?", x=80, y=380, id="q"), wait=3),
       S("Wood!", TICK("q"), B("wood", x=80, y=450, color=GREEN))),
    SC("idea", "Why this material?",
       S("We choose a material because of what it can do.", T("choose by **what it can do**", x=80, y=180, w=440, on="what it can do")),
       S("Waterproof means water cannot get through. Rubber boots are waterproof.", ART(RT, rain_test(), 520, 150, 460), HIDE(RT, ["wet", "rip"]), rain_on(RT, on="Waterproof"), T("**waterproof**", x=80, y=250, on="Waterproof"), EMO("🥾", 960, 520, 60, on="Rubber boots")),
       S("Transparent means you can see through it, like a clear plastic bottle.", OUT(RT), ART(TH, through(), 520, 150, 460), GLOW(TH, "pT", on="see through", pt=True), T("**transparent**", x=80, y=320, on="Transparent")),
       S("Strong materials do not break easily. Absorbent materials soak up water, like a towel.", T("**strong**: hard to break", x=80, y=390, w=440, on="Strong"), T("**absorbent**: soaks up water", x=80, y=450, w=440, on="Absorbent"), EMO("🧻", 960, 520, 60, on="towel"))),
    SC("ido", "Watch me",
       S("Watch me test which material is strongest. I gently pull a tissue, some paper and some fabric. The tissue tears first, then the paper. The fabric does not tear. Fabric is strongest!", ART(TT, tear_test(), 520, 160, 460),
         *tear(TT, "tL", "tR", on="tissue tears"), *tear(TT, "pL", "pR", on="then the paper"), PA(TT, "fab", [{"transform": "scaleX(1)"}, {"transform": "scaleX(1.06)"}], 0.4, rep=4, dir="alternate", fill="none", on="does not tear"),
         B("strongest!", x=80, y=300, color=GREEN, on="Fabric is strongest"))),
    SC("wedo", "Together",
       S("Let's think together. A towel must soak up water. Should it be absorbent, or waterproof? Think with me.", EMO("🧻", 720, 260, 110), wait=3),
       S("Absorbent!", B("absorbent", x=80, y=200, color=GREEN), EMO("💧", 860, 240, 60, id="dr", at=0.1), MOVE("dr", -100, 20, fade=True, at=0.3, dur=0.8))),
    SC("youtry", "Your turn",
       S("Your turn. Which material is best for a raincoat? Paper, wool, or plastic? Pause the video and choose.", EMO("🧥", 720, 260, 110), pause="3.1-k1", do=[PAUSE("Which material is best for a raincoat?")]),
       S("Plastic! It is waterproof.", B("plastic", x=80, y=200, color=GREEN)),
       S("One more. Why is a window made of glass? Pause the video and choose.", EMO("🪟", 720, 440, 100, on="window"), pause="3.1-k2", do=[PAUSE("Why is a window made of glass?")]),
       S("Because you can see through it! Glass is transparent.", B("you can see through it", x=80, y=300, w=440, color=GREEN), ART(TH, through(), 520, 150, 460, at=0.1), GLOW(TH, "pT", on="transparent"))),
    SC("error", "Spot the mistake",
       S("Kiko said: let's make a teapot out of chocolate! Can you spot the mistake?", EMO("🫖", 680, 250, 110), EMO("🍫", 860, 250, 90), T("chocolate teapot?", x=80, y=210, id="bad", on="out of chocolate"), wait=3),
       S("Hot tea would melt the chocolate! A teapot needs a strong material that does not melt, like china or metal.", CROSS("bad", on="melt"), B("china or metal", x=80, y=300, color=GREEN, on="like china"))),
    SC("life", "In real life",
       S("Engineers choose materials for everything. Steel for bridges, because it is strong. Rubber for tyres, because it grips the road.", EMO("🌉", 660, 240, 110, on="bridges"), EMO("🛞", 860, 240, 100, on="tyres"))),
    SC("story", "Back to the hat",
       S("So Jay makes a new hat out of plastic. It is waterproof. Now the rain cannot get in!", ART(RT, rain_test(), 520, 150, 460), HIDE(RT, ["wet", "rip"]), rain_on(RT, at=0.2), GLOW(RT, "d3", on="waterproof"), B("waterproof", x=80, y=210, color=GREEN, on="waterproof"))),
    SC("summary", "Remember",
       S("Let's remember. We choose materials because of what they can do.", T("Choose by **what it can do**.", x=80, y=190)),
       S("Waterproof, transparent, strong, absorbent.", T("**waterproof**, **transparent**, **strong**, **absorbent**", x=80, y=260, w=460))),
]

VIDEOS["3.2"] = [
    SC("story", "Play dough day",
       S("Rosa has play dough. She rolls it into a snake, then squashes it flat like a pancake!", ART(SH, shape_changes(), 520, 150, 460), HIDE(SH, ["lSt", "lBd", "lTw", "lSq"]), PA(SH, "sq", [{"transform": "scale(1,1)"}, {"transform": "scale(1.6,.6)"}], 0.7, fill="both", on="rolls"), change(SH, "sq", on="squashes")),
       S("How can we change the shape of materials? Let's find out.", T("How can we change **shape**?", x=80, y=420))),
    SC("recall", "Materials do jobs",
       S("Let's remember. A raincoat must be waterproof.", EMO("🧥", 720, 260, 100), T("raincoat: **waterproof**", x=80, y=210, on="waterproof")),
       S("Quick question. A towel soaks up water. What is that word?", EMO("🧻", 880, 260, 90), T("soaks up water → ?", x=80, y=300, id="q"), wait=3),
       S("Absorbent!", TICK("q"), B("absorbent", x=80, y=370, color=GREEN))),
    SC("idea", "Squash, bend, twist, stretch",
       S("We can change the shape of some materials. We can squash play dough.", ART(SH, shape_changes(), 520, 150, 460), HIDE(SH, ["lSq", "lSt", "lBd", "lTw"]), change(SH, "sq", on="squash play"), SHOW(SH, "lSq", on="squash play", nopoint=True), T("**squash**", x=80, y=200, on="squash play")),
       S("We can bend a straw.", change(SH, "bd", on="bend"), SHOW(SH, "lBd", on="bend", nopoint=True), T("**bend**", x=80, y=260, on="bend")),
       S("We can twist a towel.", change(SH, "tw", on="twist"), SHOW(SH, "lTw", on="twist", nopoint=True), T("**twist**", x=80, y=320, on="twist")),
       S("And we can stretch a balloon when we blow it up. It gets bigger!", change(SH, "st", on="stretch"), SHOW(SH, "lSt", on="stretch", nopoint=True), T("**stretch**", x=80, y=380, on="stretch"), EMO("🎈", 980, 520, 50, id="b", on="balloon"))),
    SC("ido", "Watch me",
       S("Watch me bend a metal spoon? No! It is too strong for my hands. Not every material changes shape easily.", EMO("🥄", 720, 250, 120, id="sp"), MOVE("sp", 0, 0, rot=8, on="bend", dur=0.3), MOVE("sp", 0, 0, rot=0, on="No!", dur=0.3), B("not every material changes!", x=80, y=290, w=440, color=RED, on="Not every"))),
    SC("wedo", "Together",
       S("Let's think together. You turn a wet cloth round and round to squeeze out water. What are you doing? Think with me.", EMO("🧽", 720, 260, 100), wait=3),
       S("Twisting!", B("twisting", x=80, y=200, color=GREEN), ART(SH, shape_changes(), 520, 150, 460, at=0.1), HIDE(SH, ["sq", "st", "bd", "lSq", "lSt", "lBd"]), change(SH, "tw", at=0.4))),
    SC("youtry", "Your turn",
       S("Your turn. You pull an elastic band so it gets longer. What are you doing? Pause the video and choose.", EMO("➰", 720, 260, 100), pause="3.2-k1", do=[PAUSE("You pull an elastic band so it gets longer. What are you doing?")]),
       S("Stretching!", B("stretching", x=80, y=200, color=GREEN)),
       S("One more. Which one can you squash easily? A spoon, a rock, or a sponge? Pause the video and choose.", EMO("🥄", 640, 440, 80), EMO("🪨", 780, 440, 80), EMO("🧽", 920, 440, 80), pause="3.2-k2", do=[PAUSE("Which one can you squash easily?")]),
       S("The sponge!", B("sponge", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko tried to bend a glass, to make it a new shape. Can you spot the mistake?", EMO("🥛", 720, 250, 110), T("bend a glass?", x=80, y=210, id="bad", on="bend a glass"), wait=3),
       S("Glass does not bend. If you push hard, it can break! Be careful.", CROSS("bad", on="does not bend"), B("glass breaks!", x=80, y=300, color=RED, on="break"))),
    SC("life", "In real life",
       S("Bakers squash and stretch dough to make bread. Hair bands stretch to hold our hair.", EMO("🥖", 680, 240, 110, on="Bakers"), EMO("🎀", 880, 240, 100, on="Hair bands"))),
    SC("story", "Back to Rosa",
       S("So Rosa squashed, rolled and stretched her play dough. It changes shape easily!", ART(SB, sort_board(SQUISH, ["changes shape", "stays the same"]), 520, 150, 460), *sort_go(SB, SQUISH, ["changes shape", "stays the same"], at=0.2))),
    SC("summary", "Remember",
       S("Let's remember. We can squash, bend, twist and stretch some materials.", T("**squash**, **bend**, **twist**, **stretch**", x=80, y=190, w=460)),
       S("Some materials, like stone and glass, do not change shape. They may break.", T("Stone and glass may **break**.", x=80, y=260))),
]
