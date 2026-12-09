# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 4 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_light.py, art_space.py, art_kids.py)."""
from maths_video.prim import *
from maths_video.art_light import sources, glow_on, puppet, toy_to, through
from maths_video.art_space import shadow, day_night, spin
from maths_video.art_matter import svgv
from maths_video.art_kids import room

VIDEOS = {}
SR, PU, SD, TH, DN = "sr", "pu", "sd", "th", "dn"
TOP, BOT = ["s0", "s1", "s2", "s3", "g0", "g1", "g2", "g3", "lS"], ["m0", "m1", "m2", "lM"]

VIDEOS["4.1"] = [
    SC("story", "Power cut",
       S("One evening, the lights go out at Leila's house. It is very dark! She cannot see her toys.", ART("rm", room(), 520, 150, 460), HIDE("rm", ["dark", "beam"]), SHOW("rm", "dark", on="lights go out", pt=True), EMO("👧", 140, 300, 90, on="Leila")),
       S("What can she use to see? Let's find out.", T("What makes **light**?", x=80, y=420))),
    SC("recall", "Day and night",
       S("Let's remember. In the day, the Sun gives us light.", ART(DN, day_night(), 520, 130, 440), spin(DN, 6), T("day: the **Sun**", x=80, y=210, on="the Sun")),
       S("Quick question. Is it light or dark at night?", T("night → ?", x=80, y=300, id="q"), wait=3),
       S("Dark!", TICK("q"), B("dark", x=80, y=370, color=GREEN))),
    SC("idea", "Light sources make light",
       S("A light source gives out its own light.", ART(SR, sources(), 520, 140, 460), HIDE(SR, TOP + BOT), B("light source", x=80, y=200, color=BLUE, on="light source")),
       S("The Sun, a candle and a lamp are light sources.", SHOW(SR, ["s0", "g0"], on="The Sun", pt=True), SHOW(SR, ["s2", "g2"], on="candle", pt=True), SHOW(SR, ["s1", "g1"], on="lamp", pt=True), glow_on(SR, [0, 1, 2], on="light sources")),
       S("Light from a light source helps our eyes to see things.", T("light helps us **see**", x=80, y=280, on="helps our eyes"), EMO("👀", 140, 380, 70, on="our eyes"))),
    SC("ido", "Watch me",
       S("Watch me test a shiny spoon in a dark box. It does not shine! It only bounces light from somewhere else. So it is not a light source.", EMO("📦", 720, 260, 140), EMO("🥄", 740, 260, 60, id="sp", on="shiny spoon"), T("dark box: no shine", x=80, y=210, on="does not shine"), B("not a light source", x=80, y=290, w=440, color=RED, on="not a light source"))),
    SC("wedo", "Together",
       S("Let's think together. A fire gives out light. Is it a light source? Think with me.", EMO("🔥", 740, 260, 120), wait=3),
       S("Yes!", B("Yes!", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. Which one is a light source? A mirror, a torch, or a book? Pause the video and choose.", EMO("🪞", 640, 250, 80), EMO("🔦", 780, 250, 80), EMO("📕", 920, 250, 80), pause="4.1-k1", do=[PAUSE("Which one is a light source?")]),
       S("The torch!", B("torch", x=80, y=200, color=GREEN)),
       S("One more. In a room with no light at all, what can you see? Pause the video and choose.", EMO("⬛", 760, 450, 110), pause="4.1-k2", do=[PAUSE("In a room with no light at all, what can you see?")]),
       S("Nothing! We need light to see.", B("nothing", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: the Moon is a light source, because it is bright. Can you spot the mistake?", ART(SR, sources(), 520, 140, 460), HIDE(SR, TOP + ["m1", "m2", "lM"]), GLOW(SR, "m0", on="the Moon"), T("Moon = light source?", x=80, y=210, w=420, id="bad", on="the Moon"), wait=3),
       S("The Moon does not make its own light. It bounces back light from the Sun!", CROSS("bad", on="does not make"), SHOW(SR, ["s0", "g0"], on="from the Sun", pt=True), glow_on(SR, [0], on="from the Sun"), SHOW(SR, "lM", on="bounces"))),
    SC("life", "In real life",
       S("Lighthouses shine at night, so ships stay safe. Bike lights help drivers see you.", EMO("🗼", 680, 240, 110, on="Lighthouses"), EMO("🚢", 860, 300, 80, on="ships"), EMO("🚲", 760, 440, 90, on="Bike lights"))),
    SC("story", "Back to Leila",
       S("So Leila switches on a torch. It is a light source. Now she can see!", ART("rm", room(), 520, 150, 460), HIDE("rm", ["beam"]), SHOW("rm", "beam", on="a torch", pt=True), EMO("😊", 140, 400, 80, on="can see"))),
    SC("summary", "Remember",
       S("Let's remember. A light source makes its own light.", T("A **light source** makes light.", x=80, y=190)),
       S("We need light to see. Shiny things only bounce light back.", T("We need **light** to see.", x=80, y=260), T("Shiny things only **bounce** light.", x=80, y=330, w=460))),
]

VIDEOS["4.2"] = [
    SC("story", "Shadow monster",
       S("At bedtime, Ben sees a big dark shape on the wall. Is it a monster?", ART(PU, puppet(), 520, 150, 460), *toy_to(PU, -110, 2.2, on="big dark shape"), EMO("👦", 140, 300, 90, on="Ben")),
       S("What makes the dark shape? Let's find out.", T("What makes the **dark shape**?", x=80, y=420, w=460))),
    SC("recall", "Light sources",
       S("Let's remember. A torch is a light source. It makes its own light.", ART(SR, sources(), 520, 140, 460), HIDE(SR, BOT), glow_on(SR, [3], on="torch"), T("torch: light source", x=80, y=210, on="light source")),
       S("Quick question. Is a lamp a light source?", T("lamp?", x=80, y=300, id="q"), wait=3),
       S("Yes!", TICK("q"), B("Yes!", x=80, y=370, color=GREEN), GLOW(SR, "s1", at=0.1))),
    SC("idea", "Blocking the light",
       S("Light travels from a light source. When something blocks the light, a dark shadow forms behind it.", ART(PU, puppet(), 520, 150, 460), HIDE(PU, ["toy", "sh"]), SHOW(PU, "toy", on="blocks", pt=True), SHOW(PU, "sh", on="dark shadow", pt=True), T("**shadow**", x=80, y=200, on="shadow forms")),
       S("Your body makes a shadow on a sunny day.", OUT(PU), ART(SD, shadow(), 520, 150, 460), HIDE(SD, ["sL", "shL", "lH", "lL", "shH"]), SHOW(SD, "shH", on="shadow", pt=True))),
    SC("ido", "Watch me",
       S("Watch me make a shadow puppet. I put my hands between the torch and the wall. A rabbit shadow!", ART(PU, puppet(), 520, 150, 460), HIDE(PU, ["toy", "sh"]), EMO("🤞", 770, 300, 70, on="my hands"), ART("rb", svgv("0 0 100 100", '<text x="50" y="80" font-size="80" text-anchor="middle" style="filter:brightness(0);opacity:.7">🐇</text>'), 900, 270, 90, on="rabbit shadow"))),
    SC("wedo", "Together",
       S("Let's think together. On a sunny day, where is your shadow? On the side away from the Sun, or towards it? Think with me.", ART(SD, shadow(), 520, 150, 460), HIDE(SD, ["sH", "shH", "shL", "lH", "lL"]), wait=3),
       S("Away from the Sun! The shadow is behind you.", SHOW(SD, "shL", at=0.1, pt=True), B("away from the Sun", x=80, y=200, w=440, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What do you need to make a shadow? Pause the video and choose.", pause="4.2-k1", do=[PAUSE("What do you need to make a shadow?")]),
       S("Light, and an object to block it!", B("light + an object", x=80, y=200, color=GREEN), ART(PU, puppet(), 520, 150, 460, at=0.1)),
       S("One more. Which object will make the darkest shadow? A thin tissue, a wooden block, or clear glass? Pause the video and choose.", OUT(PU), ART(TH, through(), 520, 150, 460), HIDE(TH, ["lT", "lL", "lO"]), pause="4.2-k2", do=[PAUSE("Which object will make the darkest shadow?")]),
       S("The wooden block! It blocks all the light.", B("wooden block", x=80, y=320, color=GREEN), GLOW(TH, "pO", at=0.1, pt=True))),
    SC("error", "Spot the mistake",
       S("Kiko said: clear glass makes a very dark shadow. Can you spot the mistake?", T("clear glass → dark shadow?", x=80, y=210, w=440, id="bad", on="clear glass"), ART(TH, through(), 520, 150, 460), HIDE(TH, ["lT", "lL", "lO"]), wait=3),
       S("Light goes through clear glass. So it makes almost no shadow!", CROSS("bad", on="goes through"), GLOW(TH, "pT", on="goes through", pt=True), B("almost no shadow", x=80, y=300, color=GREEN, on="almost no shadow"))),
    SC("life", "In real life",
       S("Trees give shade on hot days. People long ago used shadows from sticks to tell the time!", EMO("🌳", 680, 240, 130, on="Trees"), EMO("☀️", 900, 160, 70, on="hot days"), EMO("🕰️", 880, 400, 90, on="tell the time"))),
    SC("story", "Back to Ben",
       S("So the monster was a shadow of Ben's teddy, in front of the lamp. No monster after all!", ART(PU, puppet(), 520, 150, 460), *toy_to(PU, -110, 2.2, at=0.1), *toy_to(PU, 0, 1, on="No monster"), B("just a shadow!", x=80, y=320, color=GREEN, on="No monster"))),
    SC("summary", "Remember",
       S("Let's remember. A shadow forms when something blocks light.", T("Block light → **shadow**.", x=80, y=190)),
       S("Things that block all the light make the darkest shadows.", T("Block **all** light → darkest.", x=80, y=260))),
]
