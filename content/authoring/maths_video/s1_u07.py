# -*- coding: utf-8 -*-
"""Stage 1 · Unit 7 lesson videos (Camday's own script, spoken by Spike). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEK = lambda y=190, **k: [T(d, x=100 + (i % 4) * 220, y=y if i < 4 else y + 60, on=d, id="d" + str(i), **k) for i, d in enumerate(DAYS)]
VIDEOS = {}

VIDEOS["7.1"] = [
    SC("story", "Nina's busy week",
       S("Nina has swimming on Monday and a party on Saturday. She loves her busy week!", EMO("🏊", 100, 190, 80, on="swimming"), T("Monday", x=220, y=210, on="Monday"), EMO("🎉", 480, 190, 80, on="party"), T("Saturday", x=600, y=210, on="Saturday"), EMO("👧", 100, 320, 80, id="n", on="loves"), MOVE("n", 0, -20, on="busy", dur=0.4)),
       S("Let's learn the days of the week.", T("The days of the week", x=100, y=430))),
    SC("idea", "Seven days",
       S("There are 7 days in a week. Monday, Tuesday, Wednesday, Thursday, Friday, Saturday, Sunday.", *WEEK(), B("7 days", x=100, y=330, color=GREEN, on="7 days")),
       S("Then Monday comes again.", T("… then **Monday** again", x=100, y=420), RING("d0", on="Monday", color=BLUE)),
       S("Your turn. Which day comes after Tuesday? Pause the video and choose.", pause="7.1-k1", do=[PAUSE("Which day comes after Tuesday?")]),
       S("Wednesday! Monday, Tuesday, Wednesday.", POINT("d0", on="Monday,"), POINT("d1", on="Tuesday,"), RING("d2", on="Wednesday.", color=GREEN), T("Tuesday → **Wednesday**", x=100, y=490, color=GREEN, on="Wednesday!"))),
    SC("idea", "Before and after",
       S("We do things in order. First, we wake up. Next, we eat breakfast.", EMO("⏰", 100, 190, 80, on="wake"), T("first", x=110, y=290, on="First"), EMO("🥣", 300, 190, 80, on="breakfast"), T("next", x=310, y=290, on="Next")),
       S("Then we go to school. Last, we go to bed.", EMO("🏫", 500, 190, 80, on="school"), T("then", x=510, y=290, on="Then"), EMO("🛏️", 700, 190, 80, on="bed"), T("last", x=710, y=290, on="Last"), EMO("➡️", 400, 360, 50, id="arr", on="Then"), MOVE("arr", 340, 0, on="Then", dur=2))),
    SC("youtry", "Your turn",
       S("Your turn. What do you usually do first in the day? Pause the video and choose.", pause="7.1-k2", do=[PAUSE("What do you usually do first in the day?")]),
       S("Wake up! That comes first.", EMO("⏰", 100, 190, 80, id="c"), MOVE("c", 0, 0, rot=20, dur=0.2), MOVE("c", 0, 0, rot=0, on="That", dur=0.3), T("**wake up** first", x=220, y=210, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko says Friday comes after Saturday. Can you spot the mistake?", T("Kiko: Saturday, then Friday", x=100, y=190, id="bad"), wait=3),
       S("Friday comes before Saturday. Thursday, Friday, Saturday!", CROSS("bad"), T("Thursday", x=100, y=300, on="Thursday"), T("Friday", x=290, y=300, on="Friday,", id="f"), T("Saturday", x=440, y=300, on="Saturday!"), RING("f", on="before", color=GREEN))),
    SC("life", "In real life",
       S("Many children go to school from Monday to Friday.", EMO("🎒", 100, 190, 80, id="bag"), MOVE("bag", 420, 0, on="Monday", dur=2.2), T("Monday to Friday", x=100, y=300, on="Monday")),
       S("Saturday and Sunday are the weekend. Time to play!", EMO("🛝", 100, 380, 80, on="weekend"), T("the weekend", x=220, y=400, on="weekend"), EMO("⚽", 520, 380, 64, id="b", on="play"), MOVE("b", 200, 0, rot=360, on="play", dur=1))),
    SC("summary", "Remember",
       S("Let's remember. There are 7 days in a week.", T("**7 days** in a week", x=100, y=190), *[T(d[:3], x=100 + i * 120, y=270, on="7 days") for i, d in enumerate(DAYS)]),
       S("First, next, then and last tell us the order.", T("first", x=100, y=360, on="First"), T("next", x=220, y=360, on="next"), T("then", x=340, y=360, on="then"), T("last", x=460, y=360, on="last"))),
]

VIDEOS["7.2"] = [
    SC("story", "Time for the park",
       S("Mum says: we go to the park at 3 o'clock. How do we know when it is 3 o'clock?", EMO("🌳", 100, 190, 80, on="park"), CLK("c", 12, 0, 460, 150), CLOCKTO("c", 3, 0, on="3 o'clock", dur=2)),
       S("Let's read the clock!", T("Read the clock", x=100, y=330), POINT("c", on="clock"))),
    SC("idea", "The clock",
       S("A clock has a short hand for the hour and a long hand for the minutes.", CLK("c", 3, 0, 80, 150), RING("c.h", on="short hand", color=RED, pad=6), T("**short** hand: the hour", x=480, y=200, on="short"), RING("c.m", on="long hand", color=BLUE, pad=6), T("**long** hand: the minutes", x=480, y=260, on="long")),
       S("When the long hand points to 12, it is o'clock. The short hand points to 3. It is 3 o'clock.", POINT("c.m", on="points to 12"), POINT("c.h", on="short hand"), B("3 o'clock", x=480, y=340, color=GREEN, on="It is 3")),
       S("Your turn. What time is it? Pause the video and choose.", pause="7.2-k1", do=[PAUSE("What time is it?")]),
       S("3 o'clock! Long hand on 12, short hand on 3.", POINT("c.m", on="Long hand"), POINT("c.h", on="short hand"), T("long hand on **12** → o'clock", x=480, y=430))),
    SC("idea", "Half past",
       S("When the long hand points to 6, it has gone half way round. It is half past.", CLK("c", 7, 0, 80, 150), CLOCKTO("c", 7, 30, on="half way", dur=2.2), T("long hand on **6** → half past", x=480, y=200, on="It is half")),
       S("The short hand is half way between 7 and 8. It is half past 7.", POINT("c.h", on="short hand"), B("half past 7", x=480, y=290, color=GREEN, on="It is half"))),
    SC("youtry", "Your turn",
       S("Your turn. What time is it? Pause the video and choose.", pause="7.2-k2", do=[PAUSE("What time is it?")]),
       S("Half past 7! Long hand on 6, short hand after 7.", CLK("c", 7, 30, 80, 150), POINT("c.m", on="Long hand"), POINT("c.h", on="short hand"), B("half past 7", x=480, y=220, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko looked at this clock. He said it is 12 o'clock. Can you spot the mistake?", CLK("c", 4, 0, 80, 150), T("Kiko: 12 o'clock", x=480, y=200, id="bad", on="He said"), POINT("c.m", on="12 o'clock"), wait=3),
       S("Kiko read the long hand! The short hand tells the hour. It points to 4. It is 4 o'clock.", CROSS("bad"), RING("c.m", on="long hand", color=RED, out=1.5, pad=6), RING("c.h", on="short hand", color=GREEN, pad=6), B("4 o'clock", x=480, y=290, color=GREEN, on="It is 4"))),
    SC("life", "In real life",
       S("Clocks help us every day. School starts at 8 o'clock.", CLK("c", 7, 0, 600, 150, r=110), EMO("🏫", 100, 190, 80, on="School"), CLOCKTO("c", 8, 0, on="8 o'clock", dur=1.4), T("**8 o'clock**", x=220, y=210, on="8 o'clock")),
       S("And bedtime might be half past 7!", EMO("🛏️", 100, 310, 80, on="bedtime"), CLOCKTO("c", 7, 30, on="bedtime", dur=2.4), T("**half past 7**", x=220, y=330, on="half past"))),
    SC("summary", "Remember",
       S("Let's remember. The short hand tells the hour. The long hand tells the minutes.", T("**short** = hour · **long** = minutes", x=100, y=190), CLK("c", 3, 0, 700, 170, r=120, on="short hand"), RING("c.h", on="short hand", pad=6, out=2), RING("c.m", on="long hand", color=BLUE, pad=6)),
       S("Long hand on 12 is o'clock. Long hand on 6 is half past.", T("on 12: **o'clock** · on 6: **half past**", x=100, y=270), CLOCKTO("c", 3, 30, on="on 6", dur=1.6))),
]
