# -*- coding: utf-8 -*-
"""English Stage 6 · Unit 9 Art and Creativity lesson videos (Camday's own script, spoken by Bao). Helpers and layout rules: prim.py."""
from maths_video.prim import *
from maths_video.esl import videos

VIDEOS = videos(6, 9, skip=("9.1",))   # 9.1 is the hand-made pilot below

VIDEOS["9.1"] = [
    SC("hook", "The Art Quarter",
       S("Noor and Leo walk into the Art Quarter of the Future City. Look! There is art everywhere.", EMO("🏙️", 640, 160, 170), EMO("🧒", -120, 330, 90, id="noor"), EMO("👦", -240, 330, 90, id="leo"), MOVE("noor", 360, 0, on="walk", dur=1.6), MOVE("leo", 400, 0, on="walk", dur=1.8), EMO("🎨", 860, 360, 80, on="everywhere"), EMO("🗿", 960, 220, 80, on="everywhere")),
       S("Professor Quill's next clue is hidden in a piece of public art. Public art is open to everyone, in streets, parks and squares.", EMO("🗝️", 120, 170, 80, id="key"), T("**public** = open to everyone", x=100, y=440, on="open to everyone"), EMO("🌳🏛️🛣️", 600, 460, 64, on="streets", seq=0.3))),
    SC("idea", "Words for art",
       S("A sculpture is made from stone, metal or wood. You can walk around it.", EMO("🗿", 120, 180, 110, id="sc"), T("**sculpture**", x=280, y=200), T("stone · metal · wood", x=280, y=260, color=GREY, on="stone")),
       S("A mural is a large painting on a wall.", EMO("🖼️", 120, 330, 100), T("**mural**", x=280, y=350), T("a large painting on a wall", x=280, y=410, color=GREY, on="large")),
       S("And an installation is made for one space, often with many objects.", EMO("🧩", 640, 180, 100), T("**installation**", x=780, y=200), T("many objects, one space", x=780, y=260, color=GREY, on="many objects")),
       S("Quick check. Pause the video and choose.", pause="9.1-k1", do=[PAUSE("Which word means “a work of art made from stone, metal or wood”?")]),
       S("Sculpture! You can touch it and walk around it.", RING("sc"), B("✔ sculpture", x=640, y=380, color=GREEN, on="Sculpture"))),
    *__import__("maths_video.esl", fromlist=["x"]).words_in_action(6, __import__("stage6").UNITS[8][3][0]),
    SC("story", "Lina's blog",
       S("Lina writes a blog about the Art Quarter. Listen to her first line.", EMO("👧", 120, 190, 100), EMO("💻", 260, 210, 80)),
       S("I have lived in the Art Quarter since I was born, and I have watched it change.", T("“I **have lived** here **since** I was born.”", x=100, y=340, id="l1"), HL("l1", on="since")),
       S("Ten years ago, the streets were grey. Now there is art everywhere.", EMO("🏚️", 140, 450, 80, id="grey"), T("10 years ago: grey", x=260, y=470, color=GREY), EMO("🎨🗿🖼️", 640, 450, 70, on="Now", seq=0.3), T("now: art everywhere", x=640, y=530, on="Now"))),
    SC("idea", "For or since?",
       S("Lina's sentence uses the present perfect. It started in the past and it is still true now.", T("**have / has** + past participle", x=100, y=190), T("started in the past → still true now", x=100, y=250, color=GREY, on="started")),
       S("Look at the whale sculpture. It came to the square in 2019, and it is still there today.", EMO("🐋", 100, 330, 90), NL("tl", 2015, 2026, x0=260, x1=1000, y=380), DOT("tl", 2019, on="2019"), DOT("tl", 2026, on="today")),
       S("We say: it has stood here since 2019. Since goes with a point in time.", JUMP("tl", 2019, 2026, on="since 2019"), T("**since** + a point in time: since 2019, since Monday", x=100, y=470, on="Since goes")),
       S("Or we count the years. It has stood here for seven years. For goes with a length of time.", T("**for** + a length of time: for seven years, for a week", x=100, y=530, color=BLUE, on="For goes"))),
    SC("wedo", "Together",
       S("Let's try together. The mural has been on this wall, blank, twelve years. For or since?", EMO("🖼️", 100, 200, 90), T("The mural has been here ___ twelve years.", x=230, y=220, id="q1"), wait=3),
       S("For! Twelve years is a length of time.", B("for twelve years", x=230, y=300, color=GREEN), TICK("q1")),
       S("The artists have decorated the old bus station, blank, last summer.", EMO("🚌🧶", 100, 400, 70), T("…the old bus station ___ last summer.", x=260, y=420, id="q2"), wait=3),
       S("Since! Last summer is a point in time.", B("since last summer", x=260, y=490, color=GREEN), TICK("q2"))),
    SC("error", "Spot the mistake",
       S("Leo writes: I have lived here since five years. Can you spot the mistake?", EMO("👦", 100, 200, 90), T("I have lived here **since** five years.", x=230, y=220, id="bad"), wait=3),
       S("Five years is a length of time, so we need for. I have lived here for five years.", CROSS("bad"), B("I have lived here for five years.", x=230, y=320, color=GREEN, on="I have lived here for"))),
    SC("youtry", "Your turn",
       S("Now think about Lina's blog. Pause the video and choose.", pause="9.1-k2", do=[PAUSE("How long has Lina lived in the Art Quarter?")]),
       S("Since she was born! She has lived there all her life.", EMO("👧", 100, 200, 100), B("since she was born", x=240, y=220, color=GREEN))),
    SC("life", "In real life",
       S("Some public art is very old. The Statue of Liberty has stood in New York since 1886.", EMO("🗽", 100, 190, 110), T("since **1886**", x=260, y=220, on="1886")),
       S("That means it has stood there for more than one hundred and forty years!", T("for **140+ years**", x=260, y=290, color=BLUE, on="one hundred"))),
    SC("summary", "Remember",
       S("Let's remember. Use the present perfect for something that started in the past and is still true.", T("**have / has** + past participle", x=100, y=190)),
       S("Since plus a point in time. For plus a length of time. Now find the clue in the lesson and write about your own piece of public art!", T("**since** 2019 · **for** seven years", x=100, y=270), EMO("🗝️", 820, 250, 90, on="clue"))),
]
