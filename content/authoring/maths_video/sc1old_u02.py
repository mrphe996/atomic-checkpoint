# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 2 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_kids.py, art_skel.py)."""
from maths_video.prim import *
from maths_video.art_kids import body, growth, grow_on, sort_board, sort_go
from maths_video.art_skel import arm, bend

VIDEOS = {}
BD, AR, GR, SB = "bd", "ar", "gr", "sb"
LABS = ["lHead", "lArm", "lHand", "lLeg", "lFoot"]
SENSES = ["see", "hear", "smell", "taste", "touch"]
MARKET = [("🍎", 0), ("🗣️", 1), ("🍞", 2)]
ALL5 = [("🌈", 0), ("🔔", 1), ("🌹", 2), ("🍋", 3), ("🐱", 4)]

VIDEOS["2.1"] = [
    SC("story", "Dance time",
       S("Leo loves to dance. He waves his arms, bends his knees and jumps!", ART(BD, body(), 560, 130, 380), HIDE(BD, LABS), PA(BD, "arm", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.8)"}], 0.3, rep=6, dir="alternate", fill="none", on="waves"),
         PA(BD, "leg", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.85)"}], 0.3, rep=2, dir="alternate", fill="none", on="bends"), EMO("🕺", 140, 300, 100, id="l", on="Leo"), MOVE("l", 0, -40, on="jumps", dur=0.4), MOVE("l", 0, 0, on="jumps", at=0.5, dur=0.4)),
       S("Which body parts does he use? Let's find out.", T("Which **body parts**?", x=80, y=420))),
    SC("recall", "Look at me",
       S("Let's remember. We are living things. We grow bigger every year.", ART(GR, growth(["👶", "🧒", "🧑"]), 520, 160, 460), *grow_on(GR, 3, ["living", "bigger", "every year"])),
       S("Quick question. Do people grow?", T("Do people grow?", x=80, y=360, id="q"), wait=3),
       S("Yes!", TICK("q"), B("Yes!", x=80, y=430, color=GREEN))),
    SC("idea", "Parts of the body",
       S("We all have a head, two arms and two hands.", ART(BD, body(), 560, 130, 380), HIDE(BD, LABS), SHOW(BD, "lHead", on="a head", pt=True), GLOW(BD, "head", on="a head"), SHOW(BD, "lArm", on="two arms", pt=True), GLOW(BD, "arm", on="two arms"), SHOW(BD, "lHand", on="two hands", pt=True), GLOW(BD, "hand", on="two hands"), T("**head**, **arms**, **hands**", x=80, y=190, w=440, on="a head")),
       S("We have two legs and two feet.", SHOW(BD, "lLeg", on="two legs", pt=True), GLOW(BD, "leg", on="two legs"), SHOW(BD, "lFoot", on="two feet", pt=True), GLOW(BD, "foot", on="two feet"), T("**legs**, **feet**", x=80, y=250, on="two legs")),
       S("Our arms bend at the elbows. Our legs bend at the knees.", OUT(BD), ART(AR, arm(), 560, 150, 400), HIDE(AR, ["lBi", "lTri", "lJ"]), *bend(AR, on="elbows"), T("arms bend at the **elbows**", x=80, y=330, w=440, on="elbows"), T("legs bend at the **knees**", x=80, y=390, w=440, on="knees"))),
    SC("ido", "Watch me",
       S("Watch me count in pairs. Two eyes. Two ears. Two arms. Two legs. Lots of body parts come in twos!", ART(GR, growth(["👀", "👂", "💪", "🦵"], ["2 eyes", "2 ears", "2 arms", "2 legs"], row=True), 520, 180, 460), *grow_on(GR, 4, ["Two eyes", "Two ears", "Two arms", "Two legs"], row=True), B("twos!", x=80, y=300, color=GREEN, on="in twos"))),
    SC("wedo", "Together",
       S("Let's think together. Which part do we use to hold a cup? Think with me.", EMO("☕", 760, 280, 110), wait=3),
       S("Our hands!", B("hands", x=80, y=200, color=GREEN), ART(BD, body(), 560, 130, 380, at=0.1), HIDE(BD, ["lHead", "lArm", "lLeg", "lFoot"]), GLOW(BD, "hand", at=0.3, pt=True))),
    SC("youtry", "Your turn",
       S("Your turn. Which part do you stand on? Your foot, your head, or your hand? Pause the video and choose.", EMO("🦶", 640, 250, 80, on="Your foot"), EMO("🙂", 790, 250, 80, on="your head"), EMO("✋", 940, 250, 80, on="your hand"), pause="2.1-k1", do=[PAUSE("Which part do you stand on?")]),
       S("Your feet! We stand and walk on our feet.", B("foot", x=80, y=320, color=GREEN)),
       S("One more. How many legs do you have? Pause the video and choose.", pause="2.1-k2", do=[PAUSE("How many legs do you have?")]),
       S("2 legs!", B("2", x=300, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: our legs bend at the elbows. Can you spot the mistake?", T("legs bend at the elbows?", x=80, y=210, w=440, id="bad", on="bend at the elbows"), wait=3),
       S("Legs bend at the knees! Arms bend at the elbows.", CROSS("bad", on="Legs bend"), B("legs: knees", x=80, y=300, color=GREEN, on="the knees"), T("arms: elbows", x=80, y=380, on="Arms bend"), ART(AR, arm(), 560, 150, 400), HIDE(AR, ["lBi", "lTri", "lJ"]), *bend(AR, on="Arms bend"))),
    SC("life", "In real life",
       S("We use our bodies all day. Legs to run, hands to write, and arms to hug!", EMO("🏃", 640, 250, 100, on="run"), EMO("✍️", 790, 250, 100, on="write"), EMO("🤗", 940, 250, 100, on="hug"))),
    SC("story", "Back to the dance",
       S("So Leo uses his arms, his knees and his legs. Body parts help us dance!", ART(BD, body(), 560, 130, 380), HIDE(BD, ["lHead", "lHand", "lFoot"]), SHOW(BD, "lArm", on="his arms", pt=True), SHOW(BD, "lLeg", on="his legs", pt=True),
         PA(BD, "arm", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.8)"}], 0.3, rep=8, dir="alternate", fill="none", on="dance"))),
    SC("summary", "Remember",
       S("Let's remember. We have a head, arms, hands, legs and feet.", T("**head**, **arms**, **hands**, **legs**, **feet**", x=80, y=190, w=460)),
       S("Many body parts come in twos.", T("Many come in **twos**.", x=80, y=280)),
       S("Arms bend at the elbows, and legs bend at the knees.", T("**Elbows** and **knees** bend.", x=80, y=340))),
]

VIDEOS["2.2"] = [
    SC("story", "At the market",
       S("Zara is at the market. She sees red apples. She hears people talking. She smells fresh bread!", EMO("👧", 140, 300, 90, on="Zara"), ART(SB, sort_board(MARKET, SENSES[:3]), 520, 150, 460), *sort_go(SB, MARKET, SENSES[:3], ["sees", "hears", "smells"])),
       S("How does she find out about the world? Let's see.", T("How does she **find out**?", x=80, y=420))),
    SC("recall", "Body parts",
       S("Let's remember. Our head has eyes, ears, a nose and a mouth.", ART(GR, growth(["👀", "👂", "👃", "👄"], ["eyes", "ears", "nose", "mouth"], row=True), 520, 180, 460), *grow_on(GR, 4, ["eyes", "ears", "a nose", "mouth"], row=True)),
       S("Quick question. What do we see with?", T("We see with our …?", x=80, y=320, id="q"), wait=3),
       S("Our eyes!", TICK("q"), B("eyes", x=80, y=390, color=GREEN))),
    SC("idea", "Five senses",
       S("We have five senses. We see with our eyes.", ART(SB, sort_board(ALL5, SENSES), 520, 150, 460), *sort_go(SB, ALL5, SENSES, ["see", None, None, None, None]), T("5 **senses**", x=80, y=190, on="five senses"), T("**see**: eyes", x=80, y=250, on="see")),
       S("We hear with our ears. We smell with our nose.", *sort_go(SB, ALL5, SENSES, [None, "ears", None, None, None]), T("**hear**: ears", x=80, y=300, on="hear"), *sort_go(SB, ALL5, SENSES, [None, None, "nose", None, None]), T("**smell**: nose", x=80, y=350, on="smell")),
       S("We taste with our tongue. And we touch with our skin.", *sort_go(SB, ALL5, SENSES, [None, None, None, "tongue", None]), T("**taste**: tongue", x=80, y=400, on="taste"), *sort_go(SB, ALL5, SENSES, [None, None, None, None, "skin"]), T("**touch**: skin", x=80, y=450, on="touch"))),
    SC("ido", "Watch me",
       S("Watch me eat an orange. I see it is orange. I smell it. I taste it is sweet. I use more than one sense!", EMO("🍊", 760, 270, 140, id="o"), MOVE("o", 0, -20, on="I smell", dur=0.4), T("**see**", x=80, y=190, on="I see"), T("**smell**", x=80, y=250, on="I smell"), T("**taste**", x=80, y=310, on="I taste"), B("more than one!", x=80, y=380, color=GREEN, on="more than one"))),
    SC("wedo", "Together",
       S("Let's think together. A soft kitten. Which sense tells you it is soft? Think with me.", EMO("🐱", 760, 280, 120), wait=3),
       S("Touch!", B("touch", x=80, y=200, color=GREEN), EMO("✋", 640, 300, 80, id="h", at=0.1), MOVE("h", 60, 0, at=0.3, dur=0.6))),
    SC("youtry", "Your turn",
       S("Your turn. Which body part do you use to hear? Pause the video and choose.", EMO("🔔", 760, 260, 100), pause="2.2-k1", do=[PAUSE("Which body part do you use to hear?")]),
       S("Your ears!", B("ears", x=80, y=200, color=GREEN)),
       S("One more. You eat a lemon. Which sense tells you it is sour? Pause the video and choose.", EMO("🍋", 760, 440, 100, on="lemon"), pause="2.2-k2", do=[PAUSE("You eat a lemon. Which sense tells you it is sour?")]),
       S("Taste! Your tongue tastes the sour lemon.", B("taste", x=80, y=300, color=GREEN), EMO("👅", 900, 440, 70, at=0.1))),
    SC("error", "Spot the mistake",
       S("Kiko said: we smell with our ears. Can you spot the mistake?", EMO("👂", 760, 260, 110), T("smell with our ears?", x=80, y=210, id="bad", on="smell with our ears"), wait=3),
       S("We smell with our nose! We hear with our ears.", CROSS("bad", on="our nose"), B("smell: nose", x=80, y=300, color=GREEN, on="our nose"), EMO("👃", 900, 260, 110, on="our nose"))),
    SC("life", "In real life",
       S("Our senses keep us safe. We hear a car horn. We smell smoke. We feel a hot cup.", EMO("🚗", 640, 250, 90, on="car horn"), EMO("💨", 790, 250, 90, on="smoke"), EMO("☕", 940, 250, 90, on="hot cup"), EMO("⚠️", 790, 420, 80, on="safe"))),
    SC("story", "Back to the market",
       S("So Zara uses her eyes to see, her ears to hear, and her nose to smell. Her senses tell her about the world!", ART(SB, sort_board(MARKET, SENSES[:3]), 520, 150, 460), *sort_go(SB, MARKET, SENSES[:3], ["to see", "to hear", "to smell"]), B("senses!", x=80, y=200, color=GREEN, on="Her senses"))),
    SC("summary", "Remember",
       S("Let's remember. We have five senses.", T("We have **5 senses**.", x=80, y=170)),
       S("See, hear, smell, taste and touch.", T("**see**, **hear**, **smell**, **taste**, **touch**", x=80, y=240, w=460)),
       S("We often use more than one sense at a time.", T("Use **more than one** at a time.", x=80, y=340, w=460))),
]
