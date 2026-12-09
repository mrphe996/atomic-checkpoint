# -*- coding: utf-8 -*-
"""Science Stage 2 · Unit 6 lesson videos (Camday's own script, spoken by Captain Pearl), with moving drawings (art_kids.py, art_earth.py, art_matter.py)."""
from maths_video.prim import *
from maths_video.art_kids import soil_zoom, season_tree, fall, gauge, rise, drip, sort_board, sort_go
from maths_video.art_earth import soil_layers
from maths_video.art_matter import rain, water_cycle
from maths_video.art_body import cycle4, go_cycle

VIDEOS = {}
SZ, SL, ST, GA, SB, CY = "sz", "sl", "st", "ga", "sb", "cy"
OFF = lambda i, p, **k: PA(i, p, [{"opacity": 1}, {"opacity": 0}], 0.5, fill="both", nopoint=True, **k)
NAMES = ["nSp", "nSu", "nAu", "nWi"]
FEEL = [("🧱", 0), ("🧸", 1), ("🪨", 0), ("🧽", 1)]
SEASON_PARTS = ["fl", "lv", "au", "sn"] + NAMES

VIDEOS["6.1"] = [
    SC("story", "Rock hunt",
       S("At the beach, Mei finds smooth pebbles, rough rocks and soft sand.", EMO("👧", 140, 300, 90, on="Mei"), EMO("🪨", 640, 240, 80, on="pebbles"), EMO("⛰️", 790, 220, 110, on="rough rocks"), EMO("🏖️", 930, 240, 90, on="sand")),
       S("Where do rocks and soil come from? Let's find out.", T("What are **rocks** and **soil**?", x=80, y=420, w=460))),
    SC("recall", "Materials",
       S("Let's remember. Materials can be hard or soft, rough or smooth.", ART(SB, sort_board(FEEL, ["hard", "soft"]), 520, 150, 460), *sort_go(SB, FEEL, ["hard", "soft"], [None, "soft", "hard or", None]), T("hard or soft", x=80, y=190, on="hard or soft")),
       S("Quick question. Is a brick hard or soft?", T("brick → ?", x=80, y=300, id="q"), wait=3),
       S("Hard!", TICK("q"), B("hard", x=80, y=370, color=GREEN), *sort_go(SB, FEEL, ["hard", "soft"], ["Hard", None, None, None]))),
    SC("idea", "Rocks are everywhere",
       S("Rocks are hard, natural materials from the ground. Some are rough, some are smooth.", ART(SL, soil_layers(), 520, 150, 460), HIDE(SL, ["l1", "l2", "l3"]), SHOW(SL, "l3", on="from the ground", pt=True), T("**rocks**: hard, from the ground", x=80, y=190, w=440, on="Rocks are hard"), EMO("🪨", 130, 300, 70, on="rough"), EMO("⚪", 250, 300, 56, on="smooth")),
       S("We use rock to build houses and walls.", EMO("🏠", 140, 420, 80, on="houses"), EMO("🧱", 260, 420, 80, on="walls"))),
    SC("idea", "Soil",
       S("Soil is made of tiny bits of rock, mixed with bits of dead plants.", ART(SZ, soil_zoom(), 520, 150, 460), HIDE(SZ, ["gr", "lf", "wm", "lGr", "lLf"]), SHOW(SZ, ["gr", "lGr"], on="tiny bits", pt=True), SHOW(SZ, ["lf", "lLf"], on="dead plants", pt=True), B("soil", x=80, y=190, color=BLUE, on="Soil is made")),
       S("Worms help to mix the soil.", SHOW(SZ, "wm", on="Worms", pt=True), PA(SZ, "wm", [{"transform": "translateX(0)"}, {"transform": "translateX(60px)"}], 1.2, rep=3, dir="alternate", fill="none", on="mix"))),
    SC("ido", "Watch me",
       S("Watch me look closely at soil with a magnifying glass. I see tiny grains of rock, and bits of old leaves!", ART(SZ, soil_zoom(), 520, 150, 460), HIDE(SZ, ["gr", "lf", "wm", "lGr", "lLf"]), SHOW(SZ, ["gr", "lGr"], on="tiny grains", pt=True), SHOW(SZ, ["lf", "lLf"], on="old leaves", pt=True), T("tiny grains of rock", x=80, y=210, on="tiny grains"), T("bits of old leaves", x=80, y=270, on="old leaves"))),
    SC("wedo", "Together",
       S("Let's think together. Sand on a beach is made of tiny bits of what? Think with me.", EMO("🏖️", 740, 260, 120), wait=3),
       S("Rock! Sand is tiny bits of rock.", B("rock", x=80, y=200, color=GREEN), EMO("🪨", 900, 300, 50, id="rk", at=0.1), MOVE("rk", -120, 0, at=0.4, dur=1, fade=True))),
    SC("youtry", "Your turn",
       S("Your turn. Which is made from rock? A teddy, a T-shirt, or a statue? Pause the video and choose.", EMO("🧸", 640, 250, 80), EMO("👕", 780, 250, 80), EMO("🗿", 920, 250, 80), pause="6.1-k1", do=[PAUSE("Which is made from rock?")]),
       S("The statue!", B("statue", x=80, y=200, color=GREEN)),
       S("One more. What do plants grow in? Rock, soil, or glass? Pause the video and choose.", EMO("🌱", 780, 440, 90), pause="6.1-k2", do=[PAUSE("What do plants grow in?")]),
       S("Soil!", B("soil", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: soil is just dirt, with nothing in it. Can you spot the mistake?", T("soil = nothing in it?", x=80, y=210, w=420, id="bad", on="just dirt"), ART(SZ, soil_zoom(), 520, 150, 460), HIDE(SZ, ["gr", "lf", "wm", "lGr", "lLf"]), wait=3),
       S("Soil has tiny bits of rock, bits of dead plants, and tiny animals like worms!", CROSS("bad", on="tiny bits"), SHOW(SZ, ["gr", "lGr"], on="tiny bits", pt=True), SHOW(SZ, ["lf", "lLf"], on="dead plants", pt=True), SHOW(SZ, "wm", on="worms", pt=True))),
    SC("life", "In real life",
       S("Farmers need good soil to grow food. Builders use rock like granite and marble.", EMO("👩‍🌾", 660, 240, 110, on="Farmers"), EMO("🌽", 800, 260, 80, on="grow food"), EMO("🏛️", 920, 240, 100, on="marble"))),
    SC("story", "Back to the beach",
       S("So Mei's pebbles and rocks came from the ground. And the sand is tiny bits of rock!", ART(SL, soil_layers(), 520, 150, 460), HIDE(SL, ["l1", "l2"]), GLOW(SL, "l3", on="from the ground"), B("tiny bits of rock", x=80, y=210, color=GREEN, on="tiny bits"))),
    SC("summary", "Remember",
       S("Let's remember. Rocks are hard, natural materials.", T("**Rocks**: hard, natural.", x=80, y=190)),
       S("Soil is tiny bits of rock and dead plants. Plants grow in it.", T("**Soil**: rock bits + dead plants.", x=80, y=260, w=460))),
]

VIDEOS["6.2"] = [
    SC("story", "A year in the park",
       S("Ravi visits the same tree all year. Sometimes it has flowers. Sometimes it is bare.", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, SEASON_PARTS), SHOW(ST, ["lv", "fl"], on="flowers", pt=True), OFF(ST, ["lv", "fl"], on="bare"), EMO("👦", 140, 300, 90, on="Ravi")),
       S("Why does the tree change? Let's find out.", T("Why does it **change**?", x=80, y=420))),
    SC("recall", "Weather",
       S("Let's remember. The weather can be sunny, rainy, windy or snowy.", ART("wc", water_cycle(), 520, 150, 460), *rain("wc", on="rainy"), EMO("☀️", 120, 300, 60, on="sunny"), EMO("🌬️", 200, 300, 60, on="windy"), EMO("❄️", 280, 300, 60, on="snowy")),
       S("Quick question. What do you wear on a snowy day?", T("snowy → ?", x=80, y=390, id="q"), wait=3),
       S("A warm coat!", TICK("q"), B("warm coat", x=80, y=460, color=GREEN))),
    SC("idea", "Four seasons",
       S("In many places there are four seasons. Spring, summer, autumn and winter.", ART(CY, cycle4(["🌷", "☀️", "🍁", "⛄"], ["spring", "summer", "autumn", "winter"]), 560, 120, 380), *go_cycle(CY, ["Spring", "summer", "autumn", "winter"])),
       S("Summer is usually warmest. Winter is usually coldest.", GLOW(CY, "c1", on="warmest"), T("summer: **warmest**", x=80, y=200, on="warmest"), GLOW(CY, "c3", on="coldest"), T("winter: **coldest**", x=80, y=260, on="coldest")),
       S("Some countries have a rainy season, and a dry season.", T("rainy season, dry season", x=80, y=330, w=440, on="rainy season"))),
    SC("idea", "Measuring the weather",
       S("A thermometer is a weather tool. A rain gauge collects rain, so we can see how much fell.", EMO("🌡️", 140, 300, 90, on="thermometer"), ART(GA, gauge(), 520, 150, 460), drip(GA, on="collects rain"), rise(GA, 1.0, on="how much fell"), T("**rain gauge**", x=80, y=200, on="rain gauge"))),
    SC("ido", "Watch me",
       S("Watch me read a rain gauge. On Monday it rained a little. On Tuesday, a lot! The water is higher.", ART(GA, gauge(), 520, 150, 460), rise(GA, 0.5, on="Monday"), T("Monday: a little", x=80, y=210, on="Monday"), drip(GA, on="Tuesday"), rise(GA, 1.6, on="a lot"), T("Tuesday: a lot!", x=80, y=270, on="Tuesday"), GLOW(GA, "wtr", on="higher"))),
    SC("wedo", "Together",
       S("Let's think together. Flowers start to grow, and baby lambs are born. Which season is it? Think with me.", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["au", "sn"] + NAMES), EMO("🐑", 960, 500, 60), wait=3),
       S("Spring!", B("spring", x=80, y=200, color=GREEN), SHOW(ST, "nSp", at=0.1, pt=True))),
    SC("youtry", "Your turn",
       S("Your turn. In which season do leaves fall from many trees? Pause the video and choose.", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["fl", "lv", "sn"] + NAMES), pause="6.2-k1", do=[PAUSE("In which season do leaves fall from many trees?")]),
       S("Autumn!", B("autumn", x=80, y=200, color=GREEN), SHOW(ST, "nAu", at=0.1), fall(ST, at=0.2)),
       S("One more. What does a thermometer measure? Pause the video and choose.", EMO("🌡️", 140, 440, 80), pause="6.2-k2", do=[PAUSE("What does a thermometer measure?")]),
       S("How hot or cold it is!", B("how hot or cold", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: winter is usually the warmest season. Can you spot the mistake?", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["fl", "lv", "au"] + NAMES), T("winter = warmest?", x=80, y=210, id="bad", on="warmest season"), wait=3),
       S("Winter is usually the coldest. Summer is usually the warmest!", CROSS("bad", on="coldest"), SHOW(ST, "nWi", on="coldest"), B("summer = warmest", x=80, y=300, color=GREEN, on="Summer"))),
    SC("life", "In real life",
       S("Farmers plant seeds in spring, and pick crops in autumn. Weather reporters use thermometers every day.", EMO("👩‍🌾", 660, 240, 110, on="Farmers"), EMO("🌱", 800, 260, 70, on="seeds"), EMO("🌾", 900, 260, 80, on="crops"), EMO("📺", 780, 430, 90, on="Weather reporters"))),
    SC("story", "Back to the tree",
       S("So Ravi's tree has flowers in spring, green leaves in summer, falling leaves in autumn, and bare branches in winter!", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, SEASON_PARTS),
         SHOW(ST, ["lv", "fl", "nSp"], on="spring", pt=True), OFF(ST, ["fl", "nSp"], on="green leaves"), SHOW(ST, "nSu", on="summer"),
         OFF(ST, ["lv", "nSu"], on="falling"), SHOW(ST, ["au", "nAu"], on="falling"), fall(ST, on="autumn"),
         SHOW(ST, ["sn", "nWi"], on="winter", pt=True), OFF(ST, "nAu", on="winter"))),
    SC("summary", "Remember",
       S("Let's remember. The four seasons are spring, summer, autumn and winter.", T("**spring**, **summer**, **autumn**, **winter**", x=80, y=190, w=460)),
       S("We measure the weather with a thermometer and a rain gauge.", T("**thermometer**, **rain gauge**", x=80, y=300))),
]
