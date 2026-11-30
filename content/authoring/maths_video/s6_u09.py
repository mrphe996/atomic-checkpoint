# -*- coding: utf-8 -*-
"""Stage 6 · Unit 9 lesson videos (Camday's own script, spoken by Turbo). Helpers and layout rules: prim.py."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["9.1"] = [
    SC("story", "The prize spinner",
       S("At the school fair, a spinner has 8 equal parts: 1 gold, 4 red and 3 blue. Land on gold, and you win the big prize!", PIE("sp", 640, 260, parts=(1, 1, 1, 1, 1, 1, 1, 1), r=150, shade=(0,), on="8 equal parts"), T("1 gold · 4 red · 3 blue", x=80, y=190, on="1 gold")),
       S("What is the chance of gold? Pause the video and answer.", pause="9.1-k1", do=[PAUSE("Before you read on: chance of gold? Give your answer as a fraction in its simplest form.")])),
    SC("recall", "Fractions and percentages",
       S("Let's remember. 1 half is 50 percent. 1 quarter is 25 percent.", MATH(F(1, 2) + " = 50%  ·  " + F(1, 4) + " = 25%", x=80, y=190, on="1 half")),
       S("Quick question. What is 4 eighths in its simplest form?", MATH(F(4, 8) + " = ?", x=80, y=290, id="q", on="4 eighths"), wait=4),
       S("1 half!", TICK("q"), MATH(F(1, 2), x=380, y=280, color=GREEN))),
    SC("idea", "Likelihood as a number",
       S("Chance goes from impossible, which is 0, to certain, which is 1. Even chance is in the middle: 1 half.", NL("cl", 0, 1, y=300), T("impossible", x=60, y=340, on="impossible"), T("even", x=470, y=340, on="Even chance"), T("certain", x=880, y=340, on="certain")),
       S("Count the equal parts. 1 of the 8 parts is gold, so the chance of gold is 1 eighth.", MATH("P(gold) = " + F(1, 8), x=80, y=190, on="1 eighth")),
       S("Red has 4 parts out of 8. Your turn. What is the chance of red, as a percentage? Pause the video and answer.", pause="9.1-k2", do=[PAUSE("Chance of red as a percentage?")]),
       S("4 eighths is 1 half, which is 50 percent!", MATH(F(4, 8) + " = " + F(1, 2) + " = 50%", x=80, y=420, color=GREEN))),
    SC("idea", "Predicting",
       S("If we spin many times, we can predict the results. Gold is 1 eighth of the spinner, so we expect gold about 1 eighth of the time.", MATH(F(1, 8) + " of the spins", x=80, y=190, on="1 eighth of the time")),
       S("Your turn. How many golds do we expect in 40 spins? Pause the video and answer.", pause="9.1-k3", do=[PAUSE("Expected golds in 40 spins?")]),
       S("40 divided by 8 is 5. We expect about 5 golds!", MATH(F(1, 8) + "× 40 = 5", x=80, y=300, color=GREEN))),
    SC("ido", "Watch me: blue",
       S("Watch me find the chance of blue. 3 parts out of 8: 3 eighths. In 80 spins, 80 divided by 8 is 10, times 3 is 30. We expect about 30 blues.", MATH("P(blue) = " + F(3, 8), x=80, y=190, on="3 eighths"), MATH("80 ÷ 8 × 3 = 30", x=80, y=280, on="80 divided"))),
    SC("wedo", "Together: a bag of counters",
       S("Let's think together. A bag has 2 green counters and 8 yellow. What is the chance of green? Think with me.", T("🟢🟢🟡🟡🟡🟡🟡🟡🟡🟡", x=80, y=190), wait=4),
       S("2 out of 10: 2 tenths, which is 1 fifth!", MATH(F(2, 10) + " = " + F(1, 5), x=80, y=290, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. A dice has 6 faces. What is the chance of rolling a 6? Pause the video and answer.", EMO("🎲", 600, 200, 100), pause="9.1-k4", do=[PAUSE("Quick check: chance of a 6 on a dice? Give your answer as a fraction in its simplest form.")]),
       S("1 sixth!", MATH(F(1, 6), x=80, y=200, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: there are 3 colours, so the chance of gold is 1 third. Can you spot the mistake?", MATH("P(gold) = " + F(1, 3) + "?", x=80, y=200, id="bad", on="1 third"), wait=4),
       S("The colours are not equally likely! Count equal parts: gold is 1 part of 8, so 1 eighth.", CROSS("bad", on="not equally"), MATH(F(1, 8), x=80, y=300, color=GREEN, on="1 eighth"))),
    SC("life", "In real life",
       S("Weather forecasters say things like: 70 percent chance of rain. That means rain is likely!", EMO("🌧️", 100, 190, 70, on="70 percent"), T("70% → likely", x=220, y=210, on="likely"))),
    SC("story", "Back to the fair",
       S("So the chance of gold is 1 eighth. In 40 spins, about 5 people win the big prize!", PIE("sp2", 640, 260, parts=(1, 1, 1, 1, 1, 1, 1, 1), r=150, shade=(0,), at=0.1), MATH(F(1, 8) + " · 5  in 40", x=80, y=200, on="1 eighth"))),
    SC("summary", "Remember",
       S("Let's remember. Chance goes from 0, impossible, to 1, certain.", T("0 impossible → 1 **certain**.", x=80, y=170)),
       S("Count equal parts to find a chance.", T("Count **equal parts**.", x=80, y=230)),
       S("Multiply by the number of tries to predict.", T("Chance × tries = **prediction**.", x=80, y=290))),
]
