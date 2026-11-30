# -*- coding: utf-8 -*-
"""Stage 2 · Unit 7 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
VIDEOS = {}

VIDEOS["7.1"] = [
    SC("story", "The swimming lesson",
       S("Ana's swimming lesson starts at quarter past 4. Her friend comes at quarter to 5.", EMO("🏊‍♀️", 100, 190, 80, on="swimming"), CLK("c", 4, 0, 600, 150, r=130), CLOCKTO("c", 4, 15, on="quarter past 4", dur=1.2), CLOCKTO("c", 4, 45, on="quarter to 5", dur=1.6)),
       S("What do quarter past and quarter to mean?", T("quarter past · quarter to", x=100, y=340))),
    SC("idea", "Quarter past",
       S("When the long hand points to 3, it has gone a quarter of the way round. It is quarter past.", CLK("c", 4, 0, 80, 150), CLOCKTO("c", 4, 15, on="points to 3", dur=1.4), PIE("q", 80, 150, (1, 3), r=150, base="rgba(255,255,255,0)", color="rgba(47,111,235,.25)", shade=(), nopoint=True), SHADE("q", 0, on="a quarter"), T("long hand on **3** → quarter past", x=480, y=200, on="It is quarter")),
       S("The short hand is just past 4. It is quarter past 4.", POINT("c.h", on="short hand"), B("quarter past 4", x=480, y=290, color=GREEN, on="It is quarter")),
       S("Your turn. What time is it? Pause the video and choose.", pause="7.1-k1", do=[PAUSE("What time is it?")]),
       S("Quarter past 4! Long hand on 3, short hand just past 4.", POINT("c.m", on="Long hand"), POINT("c.h", on="short hand"))),
    SC("idea", "Quarter to",
       S("When the long hand points to 9, there is a quarter to go. It is quarter to the next hour.", CLK("c", 5, 0, 80, 150), CLOCKTO("c", 5, 45, on="points to 9", dur=2), T("long hand on **9** → quarter to", x=480, y=200, on="quarter to go")),
       S("The short hand is nearly at 6. It is quarter to 6.", POINT("c.h", on="nearly at 6"), B("quarter to 6", x=480, y=290, color=GREEN, on="It is quarter")),
       S("Your turn. What time is it? Pause the video and choose.", pause="7.1-k2", do=[PAUSE("What time is it?")]),
       S("Quarter to 6! Say the hour that is coming next.", T("say the **next** hour", x=480, y=380, on="hour that"))),
    SC("error", "Spot the mistake",
       S("Kiko looked at this clock and said quarter to 5. Can you spot the mistake?", CLK("c", 5, 45, 80, 150), T("Kiko: quarter to 5", x=480, y=200, id="bad", on="said"), wait=3),
       S("The short hand is nearly at 6, not past 5. So it is quarter to 6!", CROSS("bad"), RING("c.h", on="short hand", color=GREEN, pad=6), B("quarter to 6", x=480, y=290, color=GREEN, on="So it is"))),
    SC("life", "In real life",
       S("Lunch might be at quarter past 12.", EMO("🍱", 100, 190, 80, on="Lunch"), CLK("c", 12, 0, 600, 160, r=110), CLOCKTO("c", 12, 15, on="quarter past", dur=1.2)),
       S("And the bus might come at quarter to 8.", EMO("🚌", 100, 320, 80, on="bus"), CLOCKTO("c", 7, 45, on="quarter to 8", dur=2.4))),
    SC("summary", "Remember",
       S("Let's remember. Long hand on 3 is quarter past.", T("on **3**: quarter past", x=100, y=190), CLK("c", 2, 0, 700, 160, r=120, on="Long hand"), CLOCKTO("c", 2, 15, on="quarter past", dur=1)),
       S("Long hand on 9 is quarter to the next hour.", T("on **9**: quarter to", x=100, y=270), CLOCKTO("c", 2, 45, on="quarter to", dur=1.4))),
]

VIDEOS["7.2"] = [
    SC("story", "Birthday months",
       S("Tom's birthday is in April. Mia's birthday is in December. Whose comes first in the year?", EMO("🎂", 100, 190, 80, on="birthday"), T("Tom: **April**", x=220, y=200, on="April"), T("Mia: **December**", x=220, y=260, on="December")),
       S("Let's learn the months of the year.", T("12 months", x=100, y=360))),
    SC("idea", "Months of the year",
       S("There are 12 months in a year. " + ", ".join(MONTHS) + ".", *[T(m, x=90 + (i % 4) * 230, y=180 + (i // 4) * 60, on=m, id="m" + str(i)) for i, m in enumerate(MONTHS)]),
       S("Your turn. Which month comes after March? Pause the video and choose.", pause="7.2-k1", do=[PAUSE("Which month comes after March?")]),
       S("April! March, then April.", POINT("m2", on="March"), RING("m3", on="April.", color=GREEN))),
    SC("idea", "Units of time",
       S("60 minutes make 1 hour. 24 hours make 1 day. 7 days make 1 week.", MATH("60 minutes = 1 hour", x=100, y=190, on="60 minutes"), MATH("24 hours = 1 day", x=100, y=270, on="24 hours"), MATH("7 days = 1 week", x=100, y=350, on="7 days"), CLK("c", 3, 0, 720, 170, r=110, on="60 minutes"), CLOCKTO("c", 4, 0, on="1 hour", dur=1.5)),
       S("Brushing your teeth takes minutes. A film takes hours.", EMO("🪥", 100, 440, 64, on="Brushing"), T("minutes", x=200, y=455, on="minutes"), EMO("🎬", 420, 440, 64, on="film"), T("hours", x=520, y=455, on="hours"))),
    SC("youtry", "Your turn",
       S("Your turn. How long does it take to brush your teeth? Pause the video and choose.", pause="7.2-k2", do=[PAUSE("How long does it take to brush your teeth?")]),
       S("About 2 minutes! 2 hours would be far too long.", EMO("🪥", 100, 190, 80), B("2 minutes", x=240, y=200, color=GREEN, on="2 minutes"), T("2 hours ✗", x=240, y=300, color=RED, on="2 hours"))),
    SC("error", "Spot the mistake",
       S("Kiko says there are 10 months in a year. Can you spot the mistake?", T("Kiko: 10 months", x=100, y=190, id="bad"), wait=3),
       S("Let's count them. There are 12 months!", CROSS("bad"), EMO("📅📅📅📅📅📅📅📅📅📅📅📅", 100, 290, 44, on="count them", seq=0.15, count=True), B("12 months", x=100, y=400, color=GREEN, on="12 months"))),
    SC("life", "In real life",
       S("A school day lasts about 6 hours.", EMO("🏫", 100, 190, 80, on="school"), T("about **6 hours**", x=220, y=210, on="6 hours")),
       S("And summer holidays can last a few weeks!", EMO("🏖️", 100, 310, 80, on="summer"), T("a few **weeks**", x=220, y=330, on="weeks"))),
    SC("summary", "Remember",
       S("Let's remember. There are 12 months in a year.", T("**12** months in a year", x=100, y=190)),
       S("60 minutes is 1 hour. 24 hours is 1 day. 7 days is 1 week.", T("60 min = 1 hour", x=100, y=270, on="60"), T("24 hours = 1 day", x=100, y=330, on="24"), T("7 days = 1 week", x=100, y=390, on="7 days"))),
]
