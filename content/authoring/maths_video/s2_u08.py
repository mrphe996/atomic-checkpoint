# -*- coding: utf-8 -*-
"""Stage 2 · Unit 8 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["8.1"] = [
    SC("story", "The bird count",
       S("Class 2 count the birds in the playground. They make a mark for each bird they see.", EMO("🐦", 700, 160, 56, id="b1", on="birds"), EMO("🐦", 820, 220, 56, on="playground"), EMO("🐦", 760, 300, 56, on="mark"), EMO("📋", 100, 190, 90, on="mark")),
       S("These marks are called tally marks.", T("tally marks", x=240, y=220, on="tally"))),
    SC("idea", "Tally marks",
       S("We make a tally mark for each thing we count: 1, 2, 3, 4.", EMO("||||", 100, 180, 80, id="m4", each=["1,", "2,", "3,", "4."], count=True)),
       S("Every fifth mark goes across the other four. Now we can count in 5s.", MOVE("m4", 0, 0, fade=True, dur=0.3, on="fifth"), T(f"<span style='font-size:80px'>{TALLY(5)}</span>", x=100, y=160, on="fifth"), T("= 5", x=320, y=200, on="count in 5s"), T(f"<span style='font-size:60px'>{TALLY(5)}{TALLY(3)}</span>", x=100, y=330, on="Now"), T("5, 6, 7, **8**", x=460, y=360, on="count in 5s")),
       S("Your turn. How many does this tally show? Pause the video and choose.", pause="8.1-k1", do=[PAUSE(f"How many does this tally show? {TALLY(5)}{TALLY(3)}")]),
       S("8! 5, then 6, 7, 8.", B("8", x=460, y=430, color=GREEN))),
    SC("idea", "When one picture stands for 2",
       S("In some pictograms, one picture stands for 2. Always read the key.", T("Key: ⚽ = **2** children", x=100, y=190, id="k", on="Always"), RING("k", on="key")),
       S("So 3 balls show 2, 4, 6. That is 6 children. Half a ball stands for 1.", EMO("⚽⚽⚽", 100, 290, 64, each=["2,", "4,", "6."]), T("2, 4, **6**", x=420, y=300, on="2,"), T("½ ball = 1 child", x=100, y=400, on="Half"))),
    SC("youtry", "Your turn",
       S("Your turn. The key says one ball is 2 children. How many children do 3 balls show? Pause the video and choose.", pause="8.1-k2", do=[PAUSE("Key: ⚽ = 2 children. ⚽⚽⚽ shows how many children?")]),
       S("6! Count in 2s: 2, 4, 6.", EMO("⚽⚽⚽", 100, 200, 64, each=["2,", "4,", "6."]), B("6", x=420, y=200, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko read 3 balls as 3 children. Can you spot the mistake?", EMO("⚽⚽⚽", 100, 190, 64, on="3 balls"), T("Kiko: 3 children", x=420, y=210, id="bad", on="3 children"), wait=3),
       S("He forgot the key! Each ball is 2 children, so 3 balls are 6 children.", CROSS("bad"), T("Key: ⚽ = **2**", x=100, y=300, id="k", on="key"), RING("k", on="key"), B("6 children", x=420, y=300, color=GREEN, on="6 children"))),
    SC("life", "In real life",
       S("We use tallies to count votes, cars or birds.", EMO("🚗", 100, 190, 64, on="cars"), T(f"<span style='font-size:56px'>{TALLY(5)}{TALLY(2)}</span>", x=220, y=180, on="cars")),
       S("And a pictogram makes the results easy to see!", EMO("🍎🍎🍎", 100, 320, 56, on="pictogram", seq=0.2), EMO("🍌🍌", 100, 390, 56, on="results", seq=0.2))),
    SC("summary", "Remember",
       S("Let's remember. Every fifth tally mark goes across the other four.", T(f"<span style='font-size:70px'>{TALLY(5)}</span> = 5", x=100, y=180, on="fifth")),
       S("In a pictogram, always read the key.", T("Read the **key**!", x=100, y=320))),
]

VIDEOS["8.2"] = [
    SC("story", "Favourite pets",
       S("Class 2 vote for their favourite pet: dogs, cats or fish.", EMO("🐶", 100, 190, 72, on="dogs"), EMO("🐱", 240, 190, 72, on="cats"), EMO("🐟", 380, 190, 72, on="fish")),
       S("We can show the votes on a block graph.", T("a block graph", x=100, y=320))),
    SC("idea", "Block graphs",
       S("A block graph shows each vote as a block. Dogs 6, cats 4, fish 2.", BLOCKS("g", 120, 150, ["dogs", "cats", "fish"], [6, 4, 2], size=48, max=8, each=["Dogs", "cats", "fish"], colors=[BLUE, "#E0A100", GREEN])),
       S("The tallest column is the most popular. Read across from the top to the scale.", RING("g.0", on="tallest", color=GREEN), T("dogs: the **most**", x=600, y=200, on="most popular"), RING("g.1", on="Read across", color=BLUE, out=2.5)),
       S("Your turn. How many children chose cats? Pause the video and choose.", pause="8.2-k1", do=[PAUSE("How many children chose cats?")]),
       S("4! Read across from the top of the cats column.", RING("g.1", on="top", color=GREEN), B("cats = 4", x=600, y=300, color=GREEN))),
    SC("idea", "Carroll diagrams",
       S("A Carroll diagram sorts things by a rule. The rule here is even or not even.", RING(x=100, y=230, w=240, h=200, color="#1B2433", pad=0, on="Carroll"), RING(x=360, y=230, w=240, h=200, color="#1B2433", pad=0, on="Carroll"), T("even", x=180, y=180, on="even"), T("not even", x=420, y=180, on="not even"), T("rule: **even?**", x=660, y=200, on="rule")),
       S("8 is even. 5 is not even. 12 is even.", B("8", x=760, y=300, id="a", on="8 is"), MOVE("a", -600, -40, on="8 is"), B("5", x=820, y=300, id="b", on="5 is"), MOVE("b", -400, -40, on="5 is"), B("12", x=880, y=300, id="c", on="12 is"), MOVE("c", -640, 60, on="12 is"))),
    SC("youtry", "Your turn",
       S("Your turn. Where does 14 go? Pause the video and choose.", pause="8.2-k2", do=[PAUSE("Where does 14 go: even or not even?")]),
       S("Even! 14 ends in 4, so it shares into 2 equal groups.", TABLE(["even", "not even"], [["   14   ", "            "]], "t", x=100, y=190), ROW("t", 0, on="Even"), RING(x=110, y=250, w=130, h=60, on="ends in 4", color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko put 7 in the even box. Can you spot the mistake?", TABLE(["even", "not even"], [["   7   ", "            "]], "t", x=100, y=190), ROW("t", 0, on="7 in"), T("Kiko: 7 is even", x=560, y=210, id="bad", on="Kiko"), wait=3),
       S("7 is odd. It has one left over, so it goes in not even.", CROSS("bad"), EMO("⚫⚫⚫", 560, 300, 40, on="one left"), EMO("⚫⚫⚫", 560, 350, 40, on="one left"), EMO("🔴", 720, 325, 40, id="r", on="left over"), RING("r", on="left over"), T("→ **not even**", x=560, y=420, color=GREEN, on="not even"))),
    SC("life", "In real life",
       S("Block graphs help us choose. Which snack do most children like?", BLOCKS("s", 120, 160, ["🍎", "🍪", "🍌"], [3, 5, 2], size=44, max=6, each=["Block", "snack", "children"], colors=[RED, "#A0522D", "#E0A100"])),
       S("The tallest column wins. Cookies!", RING("s.1", on="tallest", color=GREEN), T("🍪 wins!", x=560, y=240, color=GREEN, on="Cookies"))),
    SC("summary", "Remember",
       S("Let's remember. In a block graph, the tallest column is the most.", T("Tallest column = **most**.", x=100, y=190)),
       S("A Carroll diagram sorts things by a rule.", T("**Carroll diagram**: sort by a rule.", x=100, y=270))),
]
