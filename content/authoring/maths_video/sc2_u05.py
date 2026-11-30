# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 5 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_force.py, art_kids.py, art_light.py)."""
from maths_video.prim import *
from maths_video.art_force import switch_loop, close, open_, light_up, lights_out
from maths_video.art_kids import sort_board, sort_go
from maths_video.art_light import sources

VIDEOS = {}
SL, SB, SR = "sl", "sb", "sr"
ON = lambda i, **k: light_up(i, ["L1"], ["pLoop"], **k)
ONG = lambda i, **k: [PA(i, "L1g", [{"opacity": 0, "transform": "scale(.5)"}, {"opacity": 1, "transform": "scale(1)"}], 0.4, fill="forwards", nopoint=True, **k)]   # glow only, for scenes that switch off again
USE = [("💡", 0), ("✏️", 1), ("🧊", 0)]
POWER = [("🧊", 0), ("🚗", 1), ("💻", 0), ("🔦", 1)]
SAFE = [("🔌", 1), ("🧑‍🦳", 0), ("💧", 1)]

VIDEOS["5.1"] = [
    SC("story", "A busy kitchen",
       S("In Grandma's kitchen, the fridge hums, the kettle boils, and the radio plays music.", EMO("👵", 140, 300, 90, on="Grandma"), EMO("🧊", 640, 240, 90, on="fridge"), EMO("🫖", 790, 240, 90, on="kettle"), EMO("📻", 930, 240, 90, id="rd", on="radio"), MOVE("rd", 0, -10, on="music", dur=0.3)),
       S("What makes all these things work? Let's find out.", T("What makes them **work**?", x=80, y=420))),
    SC("recall", "Light sources",
       S("Let's remember. A lamp is a light source. It makes its own light.", ART(SR, sources(), 520, 140, 460), HIDE(SR, ["m0", "m1", "m2", "lM", "s0", "s2", "s3", "g0", "g2", "g3"]), GLOW(SR, "s1", on="lamp"), T("lamp: light source", x=80, y=210, on="light source")),
       S("Quick question. Is a candle a light source?", T("candle?", x=80, y=300, id="q"), wait=3),
       S("Yes!", TICK("q"), B("Yes!", x=80, y=370, color=GREEN), SHOW(SR, ["s2", "g2"], at=0.1, pt=True))),
    SC("idea", "Electricity makes things work",
       S("Electricity makes many things work: lights, fridges and computers.", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), *ON(SL, on="Electricity"), B("electricity", x=80, y=190, color=BLUE, on="Electricity")),
       S("Some things get electricity from the mains: a plug in the wall.", OUT(SL), ART(SB, sort_board(POWER, ["mains", "battery"]), 520, 150, 460), *sort_go(SB, POWER, ["mains", "battery"], ["mains", None, "plug", None]), T("**mains**: plug in the wall", x=80, y=360, w=440, on="plug")),
       S("Some get it from a battery, like a toy car or a torch.", *sort_go(SB, POWER, ["mains", "battery"], [None, "toy car", None, "torch"]), T("**battery**: toys, torches", x=80, y=420, w=440, on="toy car"))),
    SC("idea", "Mains electricity is dangerous",
       S("Mains electricity is very strong. It can badly hurt you.", EMO("🔌", 720, 260, 130, id="pl"), EMO("⚡", 860, 220, 90, on="very strong"), T("mains is **dangerous**", x=80, y=190, w=440, color=RED, on="very strong")),
       S("Never put anything into a plug socket. Never touch plugs with wet hands.", EMO("🚫", 720, 260, 140, on="Never put"), T("nothing in a socket", x=80, y=270, on="Never put"), T("no wet hands", x=80, y=330, on="wet hands"), EMO("💧", 860, 420, 70, on="wet hands"))),
    SC("ido", "Watch me",
       S("Watch me sort. A lamp uses electricity. A pencil does not. A fridge uses electricity!", ART(SB, sort_board(USE, ["uses electricity", "does not"]), 520, 150, 460), *sort_go(SB, USE, ["uses electricity", "does not"], ["A lamp", "A pencil", "A fridge"]))),
    SC("wedo", "Together",
       S("Let's think together. Does a skipping rope need electricity? Think with me.", EMO("🪢", 740, 260, 120), wait=3),
       S("No! We use our own muscles.", B("No!", x=80, y=200, color=GREEN), EMO("💪", 900, 260, 90, on="muscles"))),
    SC("youtry", "Your turn",
       S("Your turn. Which one uses electricity? A TV, a book, or a bicycle? Pause the video and choose.", EMO("📺", 640, 250, 80), EMO("📕", 780, 250, 80), EMO("🚲", 920, 250, 80), pause="5.1-k1", do=[PAUSE("Which one uses electricity?")]),
       S("The TV!", B("TV", x=80, y=200, color=GREEN)),
       S("One more. Which one is safe? Pause the video, read the three answers, and choose.", pause="5.1-k2", do=[PAUSE("Which is SAFE?")]),
       S("Asking an adult to plug things in!", B("ask an adult", x=80, y=320, color=GREEN), ART(SB, sort_board(SAFE, ["safe", "not safe"]), 520, 150, 460, at=0.1), *sort_go(SB, SAFE, ["safe", "not safe"], at=0.4))),
    SC("error", "Spot the mistake",
       S("Kiko came out of the bath, and reached for the hair dryer plug with wet hands. Can you spot the mistake?", EMO("🛁", 680, 260, 110), EMO("🔌", 880, 260, 90), T("wet hands + plug?", x=80, y=210, id="bad", on="wet hands"), wait=3),
       S("Stop! Never touch plugs with wet hands. Dry your hands, and ask an adult.", CROSS("bad", on="Never touch"), B("dry hands, ask an adult", x=80, y=300, w=440, color=GREEN, on="Dry your hands"))),
    SC("life", "In real life",
       S("Electricians are trained to work safely with mains electricity. Phones use batteries, so we can carry them anywhere.", EMO("👷", 680, 240, 110, on="Electricians"), EMO("📱", 880, 240, 100, on="Phones"))),
    SC("story", "Back to the kitchen",
       S("So the fridge, kettle and radio all use electricity from the mains. Grandma is careful with the plugs!", EMO("🧊", 640, 240, 80, at=0.1), EMO("🫖", 780, 240, 80, at=0.1), EMO("📻", 920, 240, 80, at=0.1), EMO("🔌", 780, 420, 90, on="mains"), EMO("👵", 140, 300, 90, on="careful"))),
    SC("summary", "Remember",
       S("Let's remember. Electricity makes many things work.", T("**Electricity** makes things work.", x=80, y=190, w=460)),
       S("It comes from the mains, or a battery. Mains electricity is dangerous.", T("**mains** or **battery**", x=80, y=260), T("Mains is **dangerous**!", x=80, y=330, color=RED))),
]

VIDEOS["5.2"] = [
    SC("story", "The broken torch",
       S("Kai's torch will not light up. He opens it. The wire has come loose!", EMO("👦", 140, 300, 90, on="Kai"), ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), open_(SL, on="come loose", pt=True), T("loose wire!", x=80, y=200, on="come loose")),
       S("Why does the torch need the wire? Let's find out.", T("Why the **wire**?", x=80, y=420))),
    SC("recall", "Electricity",
       S("Let's remember. A torch gets electricity from a battery.", EMO("🔦", 680, 260, 110), EMO("🔋", 860, 260, 100, on="battery"), T("torch: **battery**", x=80, y=210, on="battery")),
       S("Quick question. Is mains electricity safe to play with?", T("play with mains?", x=80, y=300, id="q"), wait=3),
       S("No! It is dangerous.", TICK("q"), B("No!", x=80, y=370, color=RED))),
    SC("idea", "A complete loop",
       S("A circuit is a loop. Electricity flows from the battery, along a wire, through the bulb, and back to the battery.", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), B("circuit", x=80, y=190, color=BLUE, on="A circuit"), *ON(SL, on="flows from")),
       S("Electricity can only flow all the way round a complete loop.", T("it needs a **complete** loop", x=80, y=270, w=440, on="complete loop"))),
    SC("ido", "Watch me",
       S("Watch me follow the loop. I put my finger on the battery, and follow the wires. I get back to the battery with no gap. It's complete!", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), GLOW(SL, "pLoop", on="finger"), FLOW(SL, "pLoop", n=1, color="#E0483E", lap=6, fade=True, r=14, on="follow the wires"), B("complete!", x=80, y=300, color=GREEN, on="complete"))),
    SC("wedo", "Together",
       S("Let's think together. The bulb is lit. Is the circuit complete? Think with me.", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), *ON(SL, at=0.1), wait=3),
       S("Yes! The loop has no gaps.", B("Yes!", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Will the bulb light if there is a gap in the circuit? Pause the video and choose.", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), open_(SL, at=0.2, pt=True), pause="5.2-k1", do=[PAUSE("Will the bulb light if there is a gap in the circuit?")]),
       S("No!", B("No", x=80, y=200, color=RED)),
       S("One more. Which part pushes electricity round the circuit? The wire, the bulb, or the battery? Pause the video and choose.", close(SL, at=0.1), pause="5.2-k2", do=[PAUSE("Which part pushes electricity round the circuit?")]),
       S("The battery!", B("battery", x=80, y=320, color=GREEN), *ON(SL, at=0.2))),
    SC("error", "Spot the mistake",
       S("Kiko joined a battery and a bulb with only one wire. The bulb did not light. He said the bulb is broken. Can you spot the mistake?", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), open_(SL, at=0.1), T("one wire, bulb broken?", x=80, y=210, w=440, id="bad", on="one wire"), wait=3),
       S("There is a gap! He needs two wires, to make a complete loop.", CROSS("bad", on="There is a gap"), GLOW(SL, "lever", on="gap"), close(SL, on="two wires"), *ON(SL, on="complete loop"), B("two wires, full loop", x=80, y=300, w=440, color=GREEN, on="two wires"))),
    SC("life", "In real life",
       S("Every torch, toy and phone has a circuit inside. A switch makes a gap, to turn things off!", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), close(SL, at=0), *ONG(SL, at=0.1), GLOW(SL, "lever", on="A switch"), open_(SL, on="turn things off"), *lights_out(SL, ["L1"], on="turn things off"))),
    SC("story", "Back to the torch",
       S("So Kai fixes the loose wire. The loop is complete, and the torch lights up!", ART(SL, switch_loop(), 520, 150, 460), HIDE(SL, ["big"]), open_(SL, at=0), close(SL, on="fixes"), *ON(SL, on="lights up"))),
    SC("summary", "Remember",
       S("Let's remember. A circuit is a complete loop.", T("A **circuit** is a complete loop.", x=80, y=190, w=460)),
       S("Battery, wires and bulb. A gap means no light.", T("A **gap**: no light.", x=80, y=260))),
]
