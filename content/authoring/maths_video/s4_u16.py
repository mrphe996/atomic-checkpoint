# -*- coding: utf-8 -*-
"""Stage 4 · Unit 16 lesson videos (Camday's own script, spoken by Polly). Helpers and layout rules: prim.py.
CHART draws a bar chart (scale in 5s, 10 px per book, base line y=520); DOTS a dot plot of shoe sizes."""
from maths_video.prim import *

INK = "#1F2A44"
DAYS, BOOKS = ["Mon", "Tue", "Wed", "Thu", "Fri"], [10, 25, 15, 30, 20]
def CHART(x0=200, base=520, unit=10, **k):
    axis = [dict(a="line", x1=x0, y1=base, x2=x0 + 620, y2=base, color=INK, solid=True, **k), dict(a="line", x1=x0, y1=base, x2=x0, y2=base - 32 * unit, color=INK, solid=True, **k)]
    ticks = [T(str(v), x=x0 - 45, y=base - v * unit - 12, **k) for v in range(0, 31, 5)]
    names = [T(d, x=x0 + 40 + i * 115, y=base + 10, **k) for i, d in enumerate(DAYS)]
    return axis + ticks + names
BAR1 = lambda i, x0=200, base=520, unit=10, color="#9EC1F2", **k: dict(a="bar", n=1, k=1, x=x0 + 30 + i * 115, y=base - BOOKS[i] * unit, w=70, h=BOOKS[i] * unit, color=color, shade=0.1, **k)
SIZES, COUNTS = [2, 3, 4, 5, 6], [1, 3, 6, 4, 1]
def DOTS(x0=240, base=470, gap=110, **k):
    out = [dict(a="line", x1=x0 - 40, y1=base + 40, x2=x0 + 4 * gap + 60, y2=base + 40, color=INK, solid=True, **k)]
    out += [T(str(s), x=x0 + i * gap + 10, y=base + 50, **k) for i, s in enumerate(SIZES)]
    return out
def COL(i, x0=240, base=470, gap=110, **k):   # the dots above shoe size SIZES[i]
    return [EMO("🔵", x0 + i * gap, base - j * 46, 36, **k) for j in range(COUNTS[i])]
VIDEOS = {}

VIDEOS["16.1"] = [
    SC("story", "Books read",
       S("A class counted their library books. Monday 10, Tuesday 25, Wednesday 15, Thursday 30, and Friday 20.", EMO("📚", 100, 190, 70, on="library books"), T("Mon **10**", x=220, y=180, on="Monday 10"), T("Tue **25**", x=380, y=180, on="Tuesday 25"), T("Wed **15**", x=540, y=180, on="Wednesday 15"), T("Thu **30**", x=700, y=180, on="Thursday 30"), T("Fri **20**", x=860, y=180, on="Friday 20")),
       S("What's a good way to show this, so the busiest day jumps out? A bar chart or pictogram, or a list of words? Pause the video and choose.", pause="16.1-k1", do=[PAUSE("A good way to show the books: a bar chart or pictogram, or a list of words?")])),
    SC("recall", "Counting in 5s",
       S("Let's remember counting in 5s. 5, 10, 15, 20, 25.", MATH("5, 10, 15, 20, 25", x=80, y=190, on="5, 10"), EMO("✋✋✋✋✋", 520, 180, 50, each=["5,", "10,", "15,", "20,", "25."], count=True)),
       S("Quick question. Count in 5s: 25, 30. What comes next?", MATH("25, 30, ?", x=80, y=290, id="q", on="25, 30"), wait=4),
       S("35!", TICK("q"), B("35", x=360, y=282, color=GREEN))),
    SC("idea", "Pictograms",
       S("In a pictogram, one picture stands for several things. Always check the key! Here, one book picture means 5 books.", TABLE(["Day", "Books (📕 = 5)"], [["Mon", "📕📕"], ["Tue", "📕📕📕📕📕"], ["Wed", "📕📕📕"], ["Thu", "📕📕📕📕📕📕"], ["Fri", "📕📕📕📕"]], "t", x=80, y=150), *[ROW("t", i, at=0.6 + 0.3 * i) for i in range(5)], CELL("t", -1, 1, on="check the key", out=2)),
       S("Thursday has the most: 6 pictures. 6 times 5 is 30 books.", CELL("t", 3, 1, on="Thursday", color=GREEN, out=2), MATH("6 × 5 = 30", x=600, y=280, color=GREEN, on="6 times")),
       S("Your turn. Friday has 4 book pictures. How many books is that? Pause the video and choose.", pause="16.1-k2", do=[PAUSE("📕 = 5 books. Friday has 📕📕📕📕. How many books?")]),
       S("20! 4 times 5.", CELL("t", 4, 1, at=0.1, color=GREEN), MATH("4 × 5 = 20", x=600, y=360, color=GREEN))),
    SC("idea", "Bar charts",
       S("A bar chart has a scale. It can go up in 2s, 5s or 10s. This one goes up in 5s.", *CHART(on="scale"), RING(x=130, y=200, w=60, h=330, on="up in 5s", color=BLUE, out=2)),
       S("Read where the top of each bar meets the scale. Tuesday's bar reaches 25.", *[BAR1(i, on="top of each") for i in (0, 2, 3, 4)], BAR1(1, color="#F9C74F", on="Tuesday's"), dict(a="line", x1=200, y1=270, x2=385, y2=270, color=RED, on="reaches 25"))),
    SC("ido", "Watch me: half a picture",
       S("Watch me read a different pictogram. Here, one book means 4. The row has 3 books, and half a book.", T("key: 📕 = **4**", x=80, y=190, on="one book means"), B("📕📕📕 + half 📕", x=80, y=270, on="3 books")),
       S("3 times 4 is 12. Half of 4 is 2. So it's 14 books.", MATH("3 × 4 = 12", x=80, y=360, on="3 times"), MATH("½ of 4 = 2", x=400, y=360, on="Half of"), MATH("12 + 2 = 14", x=80, y=440, color=GREEN, on="So it's"))),
    SC("wedo", "Together: halfway",
       S("Let's read a scale that goes up in 2s, together. A bar stops halfway between 8 and 10. Half of 2 is 1. So what's the value? Think with me.", NL("n", 0, 12, y=440, every=2, on="up in 2s"), DOT("n", 9, label="?", on="halfway"), JUMP("n", 8, 9, label="½ step", on="Half of 2"), wait=4),
       S("9!", B("9", x=80, y=200, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. On a scale in 2s, what is halfway between 8 and 10? Pause the video and choose.", pause="16.1-k3", do=[PAUSE("Scale in 2s: halfway between 8 and 10 = ?")]),
       S("9.", B("9", x=80, y=190, color=GREEN)),
       S("One more. How many more books were read on Thursday than on Monday? Pause here if you need more time.", *CHART(at=0.1), *[BAR1(i, at=0.1) for i in range(5)], T("Thu − Mon = ?", x=760, y=230, id="q", on="Thursday than"), wait=10),
       S("20! 30 take away 10.", TICK("q"), B("20", x=780, y=300, color=GREEN))),
    SC("error", "Spot the mistake",
       S("One book picture means 5 books. Wednesday has 3 pictures. Kiko said Wednesday is 3 books. Can you spot the mistake?", T("key: 📕 = **5**", x=80, y=190, on="means 5"), B("📕📕📕", x=80, y=260, on="3 pictures"), T("= 3 books", x=340, y=270, id="bad", on="Kiko said"), wait=4),
       S("Kiko forgot the key! Each picture is 5 books. 3 times 5 is 15.", CROSS("bad", on="forgot the key"), MATH("3 × 5 = 15", x=80, y=350, color=GREEN, on="3 times")),
       S("Remember: always check what one picture is worth.", T("Always check the **key**!", x=80, y=420, color=RED)),
       S("Quick check. One book picture is 5. How many is 3 book pictures? Pause the video and choose.", pause="16.1-k4", do=[PAUSE("Quick check: 📕 = 5. 📕📕📕 = ?")]),
       S("15!", B("15", x=560, y=410, color=GREEN))),
    SC("life", "In real life",
       S("Schools, sports clubs and shops use charts to show what's popular.", EMO("🏫⚽🛒", 100, 190, 70, each=["Schools,", "sports", "shops"])),
       S("A shop might see that Saturday is its busiest day!", EMO("📈", 100, 310, 70, on="busiest"), T("Saturday: **busiest**", x=220, y=330, on="Saturday"))),
    SC("story", "Back to the books",
       S("So a bar chart shows it clearly. Thursday was the busiest day, with 30 books!", *CHART(at=0.1), *[BAR1(i, at=0.2) for i in (0, 1, 2, 4)], BAR1(3, color="#F9C74F", on="Thursday"), EMO("🏆", 560, 160, 50, on="busiest")),
       S("Happy reading!", EMO("📖", 860, 300, 60, id="b"), MOVE("b", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. In a pictogram, multiply the pictures by the key.", T("Pictogram: pictures **×** the key.", x=80, y=180)),
       S("In a bar chart, read the scale. It might go up in 2s, 5s or 10s.", T("Bar chart: read the **scale** (2s, 5s, 10s).", x=80, y=250)),
       S("Halfway between two lines is half a step.", T("Halfway = **half a step**.", x=80, y=320))),
]

VIDEOS["16.2"] = [
    SC("story", "Shoe sizes",
       S("A shoe shop wants to know which children's size to order the most of. They record the shoe sizes of 15 children.", EMO("👟", 100, 190, 70, on="shoe shop"), EMO("🧒🧒🧒🧒🧒", 220, 200, 44, on="15 children", seq=0.1), T("15 children", x=520, y=210, on="15 children")),
       S("What's a quick way to show the sizes? A dot plot, or a timetable? Pause the video and choose.", pause="16.2-k1", do=[PAUSE("A quick way to show shoe sizes: a dot plot, or a timetable?")])),
    SC("recall", "Most common",
       S("Let's remember. In 2, 3, 3, 5, the number 3 appears the most.", MATH("2, 3, 3, 5", x=80, y=190, on="In 2"), RING(x=130, y=180, w=80, h=60, on="appears the most", color=GREEN)),
       S("Quick question. Which number appears most in 4, 6, 6, 6, 7?", MATH("4, 6, 6, 6, 7", x=80, y=290, id="q", on="4, 6"), wait=4),
       S("6!", TICK("q"), B("6", x=440, y=282, color=GREEN))),
    SC("idea", "Dot plots",
       S("A dot plot puts one dot above a number line for each child. Size 2: 1 dot. Size 3: 3 dots. Size 4: 6 dots. Size 5: 4 dots. Size 6: 1 dot.", *DOTS(on="number line"), *COL(0, on="Size 2"), *COL(1, on="Size 3"), *COL(2, on="Size 4"), *COL(3, on="Size 5"), *COL(4, on="Size 6")),
       S("Size 4 has the tallest column. So the shop should order most size 4 shoes!", RING(x=455, y=225, w=70, h=290, on="tallest", color=GREEN), EMO("👟", 820, 200, 60, on="order most")),
       S("Your turn. How many children wear size 4? Pause the video and choose.", pause="16.2-k2", do=[PAUSE("Look at the dot plot. How many children wear size 4?")]),
       S("6 children!", B("6", x=820, y=300, color=GREEN))),
    SC("idea", "The mode",
       S("The mode is the value that appears most often. Here, the mode is size 4.", T("**mode** = the most common value", x=80, y=190, on="The mode"), B("mode = 4", x=80, y=270, color=GREEN, on="size 4")),
       S("We can use the mode to compare groups. If class A's mode is 4, and class B's mode is 5, class B tends to have bigger feet!", T("class A: mode **4**", x=80, y=360, on="class A's"), T("class B: mode **5**", x=80, y=420, on="class B's"), EMO("🦶", 520, 400, 60, on="bigger feet"))),
    SC("ido", "Watch me: a list",
       S("Watch me find the mode of these goals: 0, 2, 1, 2, 3, 2, 1. 2 appears 3 times. That's the most. So the mode is 2.", MATH("0, 2, 1, 2, 3, 2, 1", x=80, y=190, on="0, 2"), RING(x=115, y=180, w=40, h=60, on="2 appears", color=BLUE, out=2), RING(x=225, y=180, w=40, h=60, on="2 appears", color=BLUE, out=2), RING(x=312, y=180, w=40, h=60, on="3 times", color=BLUE, out=2), B("mode = 2", x=80, y=290, color=GREEN, on="So the mode"))),
    SC("wedo", "Together: count them all",
       S("Let's count all the children on the dot plot together. 1, plus 3, plus 6, plus 4, plus 1. How many? Think with me.", *DOTS(at=0.1), *[e for i in range(5) for e in COL(i, at=0.1)], MATH("1 + 3 + 6 + 4 + 1 = ?", x=80, y=170, on="1, plus"), wait=4),
       S("15 children!", MATH("= 15", x=560, y=170, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. How many children are there altogether? Pause the video and answer.", pause="16.2-k3", do=[PAUSE("How many children are in the dot plot altogether?")]),
       S("15.", B("15", x=80, y=190, color=GREEN)),
       S("One more. How many children wear size 3 or smaller? Pause here if you need more time.", *DOTS(at=0.1), *[e for i in range(5) for e in COL(i, at=0.1)], T("size 3 or smaller?", x=600, y=170, id="q", on="size 3"), wait=10),
       S("4! 1 child in size 2, and 3 in size 3.", TICK("q"), RING(x=195, y=330, w=200, h=200, at=0.2, color=GREEN), B("4", x=600, y=240, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko found the mode of the shoe sizes. He said the mode is 6, because the tallest column has 6 dots. Can you spot the mistake?", *DOTS(at=0.1), *[e for i in range(5) for e in COL(i, at=0.1)], T("mode = 6", x=600, y=170, id="bad", on="mode is 6"), wait=4),
       S("6 is how many children. The mode is the size: size 4!", CROSS("bad", on="how many"), RING(x=455, y=225, w=70, h=290, on="the size", color=GREEN), T("mode = **4**", x=600, y=240, color=GREEN, on="size 4")),
       S("Remember: the mode is the value, not how many times it appears.", T("Mode = the **value**, not the count.", x=80, y=150, color=RED)),
       S("Quick check. What is the mode of the shoe sizes? Pause the video and choose.", pause="16.2-k4", do=[PAUSE("Quick check: the mode of the shoe sizes?")]),
       S("Size 4!", B("4", x=800, y=240, color=GREEN))),
    SC("life", "In real life",
       S("Shops order the most common sizes, so they don't run out.", EMO("👕👟", 100, 190, 70, on="most common", seq=0.3), T("order the **mode**", x=300, y=210, on="most common")),
       S("And teachers compare test results using the mode.", EMO("📝", 100, 310, 70, on="test results"), T("class A mode **7** · class B mode **9**", x=220, y=330, on="mode"))),
    SC("story", "Back to the shoe shop",
       S("So the dot plot shows that size 4 is the mode. The shop should order the most size 4 shoes!", *DOTS(at=0.1), *[e for i in range(5) for e in COL(i, at=0.1)], RING(x=455, y=225, w=70, h=290, on="size 4", color=GREEN), T("mode = **4**", x=700, y=200, color=GREEN, on="mode")),
       S("Size 4, coming up!", EMO("👟👟", 700, 290, 60, at=0.1, seq=0.3))),
    SC("summary", "Remember",
       S("Let's remember. A dot plot shows one dot for each value.", T("**Dot plot**: one dot per value.", x=80, y=180)),
       S("The mode is the most common value.", T("**Mode**: the most common value.", x=80, y=250)),
       S("Use the mode to compare groups.", T("Use the mode to **compare**.", x=80, y=320))),
]
