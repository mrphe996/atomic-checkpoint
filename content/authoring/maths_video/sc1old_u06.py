# -*- coding: utf-8 -*-
"""Science Stage 1 · Unit 6 lesson videos (Camday's own script, spoken by Ranger Hoot), with moving drawings (art_kids.py, art_matter.py, art_space.py)."""
from maths_video.prim import *
from maths_video.art_kids import sort_board, sort_go, growth, grow_on, season_tree
from maths_video.art_matter import water_cycle, rain
from maths_video.art_space import day_night, spin

VIDEOS = {}
SB, GR, WC, ST, DN = "sb", "gr", "wc", "st", "dn"
WEATHER = ["☀️", "🌧️", "☁️", "🌬️", "❄️"]
WNAMES = ["sunny", "rainy", "cloudy", "windy", "snowy"]
CLOTHES = [("👒", 0), ("☂️", 1), ("🧤", 2), ("🕶️", 0), ("🥾", 2)]
CBINS = ["sunny", "rainy", "snowy"]
SWAY = lambda **k: PA(ST, "lv", [{"transform": "rotate(0deg)"}, {"transform": "rotate(8deg)"}], 0.5, rep="end", dir="alternate", fill="none", nopoint=True, **k)
DAYNIGHT = [("🥣", 0), ("⭐", 1), ("⚽", 0), ("🦉", 1)]

VIDEOS["6.1"] = [
    SC("story", "What shall I wear?",
       S("Each morning, Ella looks out of the window. Yesterday it was sunny. Today the sky is grey.", EMO("👧", 140, 300, 90, on="Ella"), ART(WC, water_cycle(), 520, 150, 460), PA(WC, "cloud", [{"transform": "scale(1)", "filter": "none"}, {"transform": "scale(1.3)", "filter": "brightness(.6)"}], 1.2, fill="both", on="grey")),
       S("What should she wear today? Let's find out.", T("What should she **wear**?", x=80, y=420))),
    SC("recall", "Look outside",
       S("Let's remember. We use our eyes to see what is outside.", EMO("👀", 760, 260, 110), T("**see** outside", x=80, y=210, on="see")),
       S("Quick question. Which sense tells you the wind is cold?", T("cold wind: which sense?", x=80, y=300, w=440, id="q"), wait=3),
       S("Touch! We feel it on our skin.", TICK("q"), B("touch", x=80, y=370, color=GREEN), EMO("✋", 900, 260, 90, at=0.1))),
    SC("idea", "What is the weather like?",
       S("The weather can be sunny, rainy, cloudy, windy or snowy.", ART(GR, growth(WEATHER, WNAMES, row=True), 520, 170, 460), *grow_on(GR, 5, WNAMES, row=True)),
       S("The weather changes from day to day. So we choose clothes to match.", OUT(GR), ART(SB, sort_board(CLOTHES, CBINS), 520, 150, 460), *sort_go(SB, CLOTHES, CBINS, at=0.8), T("weather **changes**", x=80, y=200, on="changes"), T("choose clothes to match", x=80, y=260, w=440, on="clothes"))),
    SC("ido", "Watch me",
       S("Watch me get ready. It is snowy. I need a warm coat, gloves and boots!", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["fl", "lv", "au", "nSp", "nSu", "nAu", "nWi"]), T("snowy", x=80, y=200, on="snowy"), EMO("🧥", 120, 300, 70, on="warm coat"), EMO("🧤", 220, 300, 70, on="gloves"), EMO("🥾", 320, 300, 70, on="boots"))),
    SC("wedo", "Together",
       S("Let's think together. It is hot and sunny. Should you wear a sun hat, or a woolly hat? Think with me.", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["fl", "au", "sn", "nSp", "nSu", "nAu", "nWi"]), EMO("☀️", 940, 170, 80), EMO("👒", 640, 470, 70), EMO("🧶", 760, 470, 70), wait=3),
       S("A sun hat!", B("sun hat", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. It is raining. What should you take outside? Pause the video and choose.", ART(WC, water_cycle(), 520, 150, 460), *rain(WC, on="raining"), pause="6.1-k1", do=[PAUSE("It is raining. What should you take outside?")]),
       S("An umbrella!", B("umbrella", x=80, y=200, color=GREEN), EMO("☂️", 140, 300, 90, at=0.1)),
       S("One more. Which picture shows windy weather? Pause the video and choose.", OUT(WC), ART(GR, growth(["☀️", "🌬️", "❄️"], row=True), 520, 170, 460), pause="6.1-k2", do=[PAUSE("Which picture shows WINDY weather?")]),
       S("This one! The wind blows the trees.", OUT(GR), ART(ST, season_tree(), 520, 150, 460, at=0.1), HIDE(ST, ["fl", "au", "sn", "nSp", "nSu", "nAu", "nWi"]), SWAY(at=0.2), EMO("🌬️", 140, 320, 90, at=0.2))),
    SC("error", "Spot the mistake",
       S("Kiko said: the weather is the same every day. Can you spot the mistake?", T("same every day?", x=80, y=210, id="bad", on="same every day"), wait=3),
       S("The weather changes! Sunny one day, rainy the next.", CROSS("bad", on="changes"), ART(WC, water_cycle(), 520, 150, 460), *rain(WC, on="rainy"), EMO("☀️", 140, 320, 70, on="Sunny"))),
    SC("life", "In real life",
       S("Farmers watch the weather for their crops. Pilots check it before they fly. You can draw a weather chart every day!", EMO("👩‍🌾", 640, 250, 100, on="Farmers"), EMO("✈️", 790, 250, 100, on="Pilots"), ART(GR, growth(WEATHER[:4], ["Mon", "Tue", "Wed", "Thu"], row=True), 520, 360, 460), *grow_on(GR, 4, ["weather chart", "every", "day", "day!"], row=True))),
    SC("story", "Back to Ella",
       S("So the sky is grey, and it starts to rain. Ella takes her umbrella and her boots!", ART(WC, water_cycle(), 520, 150, 460), *rain(WC, on="starts to rain"), EMO("☂️", 140, 300, 90, on="umbrella"), EMO("🥾", 260, 310, 80, on="boots"))),
    SC("summary", "Remember",
       S("Let's remember. Weather can be sunny, rainy, cloudy, windy or snowy.", T("sunny, rainy, cloudy, windy, snowy", x=80, y=190, w=460)),
       S("It changes, so we choose clothes to match.", T("It **changes**: dress to match.", x=80, y=290, w=460))),
]

VIDEOS["6.2"] = [
    SC("story", "Bedtime",
       S("In the day, Omar plays outside in the light. At night, it is dark, and he goes to bed.", EMO("👦", 140, 300, 90, on="Omar"), ART(DN, day_night(), 520, 130, 440), spin(DN, 6, on="In the day"), EMO("🛏️", 260, 320, 80, on="bed")),
       S("Why is it light in the day, and dark at night? Let's find out.", T("Why **day** and **night**?", x=80, y=420))),
    SC("recall", "Weather",
       S("Let's remember. On a sunny day, the sky is bright.", ART(ST, season_tree(), 520, 150, 460), HIDE(ST, ["fl", "au", "sn", "nSp", "nSu", "nAu", "nWi"]), EMO("☀️", 940, 170, 80, on="sunny"), T("sunny: **bright**", x=80, y=210, on="bright")),
       S("Quick question. What should you wear on a hot, sunny day?", T("hot and sunny → ?", x=80, y=300, id="q"), wait=3),
       S("A sun hat!", TICK("q"), B("sun hat", x=80, y=370, color=GREEN))),
    SC("idea", "The Sun gives us light",
       S("The Sun is a star. It gives us light, and warmth.", ART(DN, day_night(), 520, 130, 440), T("a **star**", x=80, y=190, on="a star"), T("**light** and **warmth**", x=80, y=250, on="light")),
       S("In the day, our part of the Earth faces the Sun. So it is light.", T("day: faces the Sun", x=80, y=330, on="faces the Sun")),
       S("At night, our part faces away from the Sun. So it is dark.", spin(DN, 4, on="faces away"), T("night: faces away", x=80, y=390, on="faces away"))),
    SC("ido", "Watch me",
       S("Watch me look at the sky at bedtime. The Sun has gone. It is dark, and I can see the Moon.", EMO("🌃", 760, 270, 160), T("the Sun has gone", x=80, y=200, on="has gone"), EMO("🌙", 140, 300, 80, on="the Moon"))),
    SC("wedo", "Together",
       S("Let's think together. When do we have breakfast: in the day, or at night? Think with me.", EMO("🥣", 760, 270, 120), wait=3),
       S("In the day! In the morning.", B("day", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What gives us light in the daytime? The Moon, a torch, or the Sun? Pause the video and choose.", EMO("🌙", 640, 250, 80), EMO("🔦", 790, 250, 80), EMO("☀️", 940, 250, 80), pause="6.2-k1", do=[PAUSE("What gives us light in the daytime?")]),
       S("The Sun!", B("the Sun", x=80, y=200, color=GREEN)),
       S("One more. When can you usually see the stars? Pause the video and choose.", EMO("⭐", 790, 450, 90), pause="6.2-k2", do=[PAUSE("When can you usually see the stars?")]),
       S("At night!", B("at night", x=80, y=320, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko wanted to look straight at the Sun, to see it better. Can you spot the mistake?", EMO("☀️", 760, 260, 120), T("look at the Sun?", x=80, y=210, id="bad", on="look straight"), wait=3),
       S("Never look at the Sun! It is so bright, it can hurt your eyes.", CROSS("bad", on="Never look"), B("never look at the Sun", x=80, y=310, w=440, color=RED, on="hurt your eyes"), EMO("😎", 900, 400, 80, on="hurt"))),
    SC("life", "In real life",
       S("Owls and bats wake up at night. Most people sleep at night, and wake up in the day.", ART(SB, sort_board(DAYNIGHT, ["day", "night"]), 520, 150, 460), *sort_go(SB, DAYNIGHT, ["day", "night"], ["the day", "at night", "sleep", "Owls"]), EMO("🦇", 140, 320, 70, on="bats"), EMO("😴", 240, 320, 70, on="sleep"))),
    SC("story", "Back to bedtime",
       S("So in the day, Omar's part of the Earth faces the Sun. At night, it faces away. Good night, Omar!", ART(DN, day_night(), 520, 130, 440), spin(DN, 5, on="faces away"), T("day: faces the Sun", x=80, y=210, on="faces the Sun"), T("night: faces away", x=80, y=270, on="faces away"), EMO("😴", 140, 380, 80, on="Good night"))),
    SC("summary", "Remember",
       S("Let's remember. The Sun gives us light and warmth.", T("The **Sun** gives light and warmth.", x=80, y=190, w=460)),
       S("Day is when we face the Sun. Night is when we face away.", T("**Day**: face the Sun.", x=80, y=270), T("**Night**: face away.", x=80, y=330)),
       S("Never look straight at the Sun.", T("Never look at the Sun!", x=80, y=400, color=RED))),
]
