# -*- coding: utf-8 -*-
"""Stage 2 · Unit 4 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["4.1"] = [
    SC("story", "The birthday cake",
       S("It is Sam's birthday! Four friends want to share one round cake.", EMO("🎂", 100, 180, 100, on="birthday"), EMO("🧒👧👦🧒", 300, 200, 64, on="Four friends", seq=0.2), PIE("c", 700, 160, (1,), r=110, base="#F5D0E0", on="round cake")),
       S("How can they cut it fairly?", T("Cut it fairly!", x=100, y=380))),
    SC("idea", "Halves and quarters",
       S("A half is 1 of 2 equal parts.", PIE("h", 100, 160, (1, 1), r=110), SPLIT("h", 20, on="2 equal"), SHADE("h", 0, on="1 of"), T(f"a half = {F(1, 2)}", x=100, y=420, on="A half")),
       S("A quarter is 1 of 4 equal parts.", PIE("q", 420, 160, (1, 1, 1, 1), r=110), SPLIT("q", 20, on="4 equal"), SHADE("q", 0, on="1 of"), T(f"a quarter = {F(1, 4)}", x=420, y=420, on="A quarter")),
       S("Three quarters is 3 of 4 equal parts.", PIE("t", 740, 160, (1, 1, 1, 1), r=110), SHADE("t", 0, 1, 2, on="3 of", seq=0.4), T(f"three quarters = {F(3, 4)}", x=700, y=420, on="Three quarters")),
       S("Your turn. What fraction is shaded? Pause the video and choose.", pause="4.1-k1", do=[PAUSE("What fraction is shaded?")]),
       S("Three quarters! 3 of the 4 equal parts are shaded.", RING("t", on="3 of", color=GREEN))),
    SC("ido", "Watch me: quarter the cake",
       S("Watch me cut the cake into quarters. One cut makes halves. Another cut makes quarters.", PIE("c", 100, 160, (1,), r=130, base="#F5D0E0"), PIE("c2", 100, 160, (1, 1), r=130, base="#F5D0E0", on="One cut"), MOVE("c", 0, 0, fade=True, dur=0.3, on="One cut"), PIE("c4", 100, 160, (1, 1, 1, 1), r=130, base="#F5D0E0", on="Another cut"), MOVE("c2", 0, 0, fade=True, dur=0.3, on="Another cut"), SPLIT("c4", 26, on="makes quarters")),
       S("Each friend gets a quarter.", EMO("🧒", 470, 160, 56, on="Each"), EMO("👧", 560, 160, 56, on="friend"), EMO("👦", 470, 320, 56, on="gets"), EMO("🧒", 560, 320, 56, on="quarter"), T(f"each gets {F(1, 4)}", x=680, y=240, color=GREEN, on="quarter"))),
    SC("youtry", "Your turn",
       S("Your turn. Does the shaded part show a quarter? Pause the video and choose.", pause="4.1-k2", do=[PAUSE("Does the shaded part show a quarter?")]),
       S("No! The parts are not equal, so it is not a quarter.", PIE("u", 100, 160, (3, 1, 1, 1), r=130, shade=(1,)), SPLIT("u", 20, on="not equal"), T("parts not **equal** ✗", x=480, y=240, color=RED, on="not equal"))),
    SC("error", "Spot the mistake",
       S("Kiko cut a pizza into 4 pieces. One is very big. He says each piece is a quarter. Can you spot the mistake?", PIE("p", 100, 160, (5, 1, 1, 1), r=130, base="#F7C873", on="4 pieces"), SPLIT("p", 20, on="very big"), T("Kiko: quarters", x=480, y=220, id="bad", on="He says"), wait=3),
       S("Quarters must be equal! These pieces are different sizes.", CROSS("bad"), T("Quarters must be **equal**.", x=480, y=310, color=RED, on="equal"), PIE("ok", 780, 380, (1, 1, 1, 1), r=70, base="#F7C873", on="different"), SPLIT("ok", 12, on="sizes"))),
    SC("life", "In real life",
       S("We use fractions every day. Half an apple for you, half for me!", EMO("🍎", 100, 190, 80, id="a", on="Half an apple"), PIE("ap", 300, 180, (1, 1), r=60, base="#F26B5B", on="half for me"), SPLIT("ap", 20, on="half for me")),
       S("A quarter of an hour is 15 minutes.", CLK("c", 3, 0, 600, 160, r=110), CLOCKTO("c", 3, 15, on="15 minutes", dur=1.5), T(f"{F(1, 4)} hour = 15 min", x=100, y=360, on="15 minutes"))),
    SC("summary", "Remember",
       S("Let's remember. A half is 1 of 2 equal parts. A quarter is 1 of 4 equal parts.", PIE("h", 100, 180, (1, 1), r=70, shade=(0,), on="A half"), T(F(1, 2), x=130, y=340, on="A half"), PIE("q", 300, 180, (1, 1, 1, 1), r=70, shade=(0,), on="A quarter"), T(F(1, 4), x=330, y=340, on="A quarter")),
       S("The parts must always be equal.", T("Parts must be **equal**.", x=100, y=430))),
]

VIDEOS["4.2"] = [
    SC("story", "Strawberries to share",
       S("Grandma picks 12 strawberries. She shares them between 4 children.", EMO("👵", 100, 180, 80), EMO("🍓🍓🍓🍓🍓🍓🍓🍓🍓🍓🍓🍓", 220, 200, 44, on="12 strawberries", seq=0.08), EMO("🧒👧👦🧒", 100, 320, 64, on="4 children", seq=0.2)),
       S("How many strawberries does each child get?", T(f"{F(1, 4)} of 12 = ?", x=100, y=440))),
    SC("idea", "Sharing to find a fraction",
       S("To find a quarter of 12, share 12 into 4 equal groups.", *[EMO("🍓", 300 + i * 52, 180, 44, id=f"s{i}") for i in range(12)], *[MOVE(f"s{i}", 100 + (i % 4) * 220 + (i // 4) * 52 - (300 + i * 52), 140, on="4 equal", dur=0.6) for i in range(12)]),
       S("There are 3 in each group. So a quarter of 12 is 3.", RING(x=96, y=316, w=160, h=60, on="3 in", color=GREEN), MATH(f"{F(1, 4)} of 12 = 3", x=100, y=440, color=GREEN, on="So a quarter")),
       S("Three quarters of 12 is 3 groups. That is 9.", RING(x=96, y=304, w=600, h=84, on="3 groups", color=BLUE), MATH(f"{F(3, 4)} of 12 = 9", x=520, y=440, color=BLUE, on="That is 9"))),
    SC("wedo", "Together",
       S("Let's find half of 14 together. Share 14 into 2 equal groups.", EMO("🍓🍓🍓🍓🍓🍓🍓", 100, 200, 44, on="2 equal", seq=0.1), EMO("🍓🍓🍓🍓🍓🍓🍓", 560, 200, 44, on="groups", seq=0.1), wait=3),
       S("7 in each group. Half of 14 is 7!", RING(x=96, y=192, w=400, h=64, on="7 in", color=GREEN), MATH(f"{F(1, 2)} of 14 = 7", x=100, y=320, color=GREEN, on="Half of"))),
    SC("youtry", "Your turn",
       S("Your turn. What is half of 14? Pause the video and choose.", pause="4.2-k1", do=[PAUSE("What is half of 14?")]),
       S("7! 7 and 7 make 14.", MATH("7 + 7 = 14", x=100, y=200, color=GREEN, on="7 and"))),
    SC("idea", "Half of a half",
       S("A quarter is half of a half. Half of 20 is 10.", EMO("🔟🔟", 100, 200, 56, id="a", on="Half of 20"), RING(x=96, y=192, w=80, h=76, on="is 10", color=BLUE), MATH(f"{F(1, 2)} of 20 = 10", x=400, y=200, on="Half of 20")),
       S("And half of 10 is 5. So a quarter of 20 is 5.", EMO("🖐️", 100, 300, 56, on="half of 10"), MATH(f"{F(1, 2)} of 10 = 5", x=400, y=290, on="half of 10"), MATH(f"{F(1, 4)} of 20 = 5", x=400, y=380, color=GREEN, on="So a quarter"))),
    SC("youtry", "Your turn",
       S("Your turn. What is a quarter of 8? Pause the video and choose.", pause="4.2-k2", do=[PAUSE("What is a quarter of 8?")]),
       S("2! Half of 8 is 4, and half of 4 is 2.", EMO("🍓🍓", 100, 200, 44, seq=0.1), EMO("🍓🍓", 260, 200, 44, seq=0.1), EMO("🍓🍓", 420, 200, 44, seq=0.1), EMO("🍓🍓", 580, 200, 44, seq=0.1), RING(x=96, y=192, w=130, h=64, on="half of 4", color=GREEN), MATH(f"{F(1, 4)} of 8 = 2", x=100, y=320, color=GREEN, on="is 2."))),
    SC("error", "Spot the mistake",
       S("Kiko says a quarter of 12 is 4, because a quarter has a 4. Can you spot the mistake?", MATH(f"{F(1, 4)} of 12 = 4", x=100, y=190, id="bad"), wait=3),
       S("A quarter means 4 equal groups. 12 shared into 4 groups is 3 in each.", CROSS("bad"), EMO("🍓🍓🍓", 100, 300, 40, on="4 equal"), EMO("🍓🍓🍓", 290, 300, 40, on="4 equal"), EMO("🍓🍓🍓", 480, 300, 40, on="groups."), EMO("🍓🍓🍓", 670, 300, 40, on="groups."), MATH(f"{F(1, 4)} of 12 = 3", x=100, y=400, color=GREEN, on="3 in"))),
    SC("life", "In real life",
       S("Half of 10 pencils is 5 pencils.", EMO("✏️✏️✏️✏️✏️", 100, 190, 44, seq=0.1), EMO("✏️✏️✏️✏️✏️", 420, 190, 44, on="is 5", seq=0.1), MATH(f"{F(1, 2)} of 10 = 5", x=760, y=190, on="is 5")),
       S("And a quarter of 4 cookies is 1 cookie!", EMO("🍪", 100, 310, 56, on="quarter"), EMO("🍪🍪🍪", 260, 310, 56, on="4 cookies"), RING(x=96, y=304, w=80, h=76, on="1 cookie", color=GREEN))),
    SC("summary", "Remember",
       S("Let's remember. To find a fraction of an amount, share it into equal groups.", T("Share into **equal groups**.", x=100, y=190)),
       S("A quarter is half of a half.", T(f"{F(1, 4)} = half of a half", x=100, y=270))),
]
