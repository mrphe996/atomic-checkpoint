# -*- coding: utf-8 -*-
"""Stage 5 · Unit 4 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
CHART draws the shoe-size bar chart (40 px per pair, base line y=500); ROWV writes values in a row as separate items v0, v1 …"""
from maths_video.prim import *

INK = "#1F2A44"
SIZES, PAIRS = ["3", "4", "5", "6", "7"], [1, 2, 4, 2, 1]
def CHART(x0=140, base=500, unit=50, **k):
    out = [dict(a="line", x1=x0, y1=base, x2=x0 + 560, y2=base, color=INK, solid=True, **k), dict(a="line", x1=x0, y1=base, x2=x0, y2=base - 5 * unit, color=INK, solid=True, **k)]
    out += [T(str(v), x=x0 - 30, y=base - v * unit - 12, **k) for v in range(0, 6)] + [T(s, x=x0 + 60 + i * 105, y=base + 10, **k) for i, s in enumerate(SIZES)]
    return out
BAR1 = lambda i, x0=140, base=500, unit=50, color="#9EC1F2", **k: dict(a="bar", n=1, k=1, x=x0 + 30 + i * 105, y=base - PAIRS[i] * unit, w=70, h=PAIRS[i] * unit, color=color, shade=0.1, **k)
def ROWV(vals, x=80, y=200, gap=80, p="v", **k):
    return [MATH(str(v), x=x + i * gap, y=y, id=f"{p}{i}", **k) for i, v in enumerate(vals)]
VIDEOS = {}

VIDEOS["4.1"] = [
    SC("story", "Shoe shop order",
       S("A shop sold these trainer sizes on Saturday: 4, 5, 5, 6, 5, 3, 4, 5, 6, 7.", EMO("👟", 100, 190, 70, on="trainer"), MATH("4, 5, 5, 6, 5, 3, 4, 5, 6, 7", x=220, y=200, on="4, 5")),
       S("The manager can only order more of one size. Which size should she choose? Pause the video and answer.", pause="4.1-k1", do=[PAUSE("Before you read on: which size should she order?")])),
    SC("recall", "Tally charts",
       S("Let's remember. A tally chart counts how many times each value appears.", T("Count how often each value appears.", x=80, y=190, on="tally chart")),
       S("Quick question. How many times does 5 appear in 4, 5, 5, 6, 5?", MATH("4, 5, 5, 6, 5", x=80, y=280, id="q", on="4, 5, 5"), wait=4),
       S("3 times!", TICK("q"), B("3", x=420, y=272, color=GREEN))),
    SC("idea", "The mode",
       S("The mode is the value that appears most often. Let's count the sizes. Size 3: 1. Size 4: 2. Size 5: 4. Size 6: 2. Size 7: 1.", T("**mode** = most often", x=640, y=170, on="The mode"), *CHART(on="count the sizes"), BAR1(0, on="Size 3"), BAR1(1, on="Size 4"), BAR1(2, on="Size 5"), BAR1(3, on="Size 6"), BAR1(4, on="Size 7")),
       S("Size 5 has the tallest bar. So the mode is size 5. Order more of that!", BAR1(2, color="#F9C74F", on="tallest bar"), B("mode = 5", x=740, y=250, color=GREEN, on="the mode is")),
       S("Your turn. How many pairs of size 4 were sold? Pause the video and answer.", pause="4.1-k2", do=[PAUSE("How many pairs of size 4 were sold?")]),
       S("2!", B("2", x=740, y=340, color=GREEN))),
    SC("idea", "Two modes, or none",
       S("If two values are equally most common, there are two modes. In 2, 2, 3, 3, 4, the modes are 2 and 3.", MATH("2, 2, 3, 3, 4", x=80, y=180, on="In 2"), T("modes **2** and **3**", x=420, y=190, color=GREEN, on="modes are")),
       S("If every value appears once, there is no mode.", MATH("1, 2, 3, 4, 5", x=80, y=270, on="every value"), T("**no mode**", x=420, y=280, color=RED, on="no mode")),
       S("And the mode works for words too, like the most popular pet!", EMO("🐶🐱🐟", 80, 350, 50, on="words", seq=0.2), T("modal pet", x=320, y=370, on="popular pet"))),
    SC("ido", "Watch me: pets",
       S("Watch me find the mode of these pets: dog, cat, fish, dog, cat, dog. Dog appears 3 times. Cat 2. Fish 1. So the mode is dog.", T("dog, cat, fish, dog, cat, dog", x=80, y=180, on="dog, cat"), TABLE(["Pet", "Tally"], [["🐶 dog", "3"], ["🐱 cat", "2"], ["🐟 fish", "1"]], "t", x=80, y=250, on="Dog appears"), ROW("t", 0, on="Dog appears"), ROW("t", 1, on="Cat 2"), ROW("t", 2, on="Fish 1"), B("mode = dog", x=420, y=300, color=GREEN, on="So the mode"))),
    SC("wedo", "Together: test scores",
       S("Let's find the mode of these scores together: 8, 9, 8, 10, 9. 8 appears twice. 9 appears twice. 10 once. Think with me.", MATH("8, 9, 8, 10, 9", x=80, y=180, on="8, 9"), T("8: **2** · 9: **2** · 10: **1**", x=80, y=270, on="8 appears"), wait=4),
       S("Two modes: 8 and 9!", B("8 and 9", x=80, y=350, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. 2, 2, 3, 3, 4. Does it have two modes, or no mode? Pause the video and choose.", pause="4.1-k3", do=[PAUSE("2, 2, 3, 3, 4 has… two modes, or no mode?")]),
       S("Two modes.", B("two modes", x=80, y=190, color=GREEN)),
       S("One more. What is the mode of bus, car, walk, car, bike, car? Pause here if you need more time.", T("bus, car, walk, car, bike, car", x=80, y=280, id="q", on="bus, car"), wait=10),
       S("Car! It appears 3 times.", TICK("q"), B("car", x=80, y=350, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko found the mode of the shoe sizes. He said the mode is 4, because size 5 appears 4 times. Can you spot the mistake?", *CHART(at=0.1), *[BAR1(i, at=0.1) for i in range(5)], T("mode = 4", x=740, y=200, id="bad", on="mode is 4"), wait=4),
       S("4 is how many times! The mode is the value: size 5.", CROSS("bad", on="how many times"), BAR1(2, color="#F9C74F", on="the value"), B("mode = 5", x=740, y=270, color=GREEN, on="size 5")),
       S("Remember: the mode is the most common value, not its frequency.", T("Mode = the **value**, not the count.", x=80, y=580, color=RED)),
       S("Quick check. 1, 2, 3. Does it have no mode, or mode 2? Pause the video and choose.", pause="4.1-k4", do=[PAUSE("Quick check: 1, 2, 3 has… no mode, or mode 2?")]),
       S("No mode! Each value appears once.", B("no mode", x=740, y=360, color=GREEN))),
    SC("life", "In real life",
       S("Shops use the mode to choose which sizes and flavours to stock the most.", EMO("👕", 100, 190, 70, on="sizes"), EMO("🍦", 220, 190, 70, on="flavours")),
       S("The most popular ice cream flavour gets the biggest tub!", T("modal flavour → **biggest tub**", x=100, y=320, on="most popular"))),
    SC("story", "Back to the shoe shop",
       S("So the manager should order more size 5 trainers. It's the mode!", *CHART(at=0.1), *[BAR1(i, at=0.1) for i in (0, 1, 3, 4)], BAR1(2, color="#F9C74F", on="size 5"), B("order size 5", x=740, y=200, color=GREEN, on="the mode")),
       S("Size 5, coming up!", EMO("👟", 760, 300, 60, id="s"), MOVE("s", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. The mode is the most common value.", T("**Mode** = most common value.", x=80, y=170)),
       S("There can be two modes, or none.", T("There can be **two** modes, or **none**.", x=80, y=230)),
       S("It works for words and numbers.", T("Works for **words** and **numbers**.", x=80, y=290)),
       S("And the tallest bar shows the mode.", T("**Tallest bar** = mode.", x=80, y=350))),
]

TIMES = [18, 15, 21, 16, 19, 17, 25]
ORDER = sorted(TIMES)
VIDEOS["4.2"] = [
    SC("story", "Middle runner",
       S("Seven children run 100 metres. Their times in seconds are 18, 15, 21, 16, 19, 17 and 25.", EMO("🏃", 100, 190, 70, on="run 100"), EMO("⏱️", 200, 190, 70, on="times"), MATH("18, 15, 21, 16, 19, 17, 25", x=320, y=200, on="18, 15")),
       S("Which time is in the middle? Pause the video and answer.", pause="4.2-k1", do=[PAUSE("Before you read on: which time is in the middle?")])),
    SC("recall", "Ordering",
       S("Let's remember. To order 18, 15 and 21, start with the smallest: 15, 18, 21.", MATH("18, 15, 21 → 15, 18, 21", x=80, y=190, on="order 18")),
       S("Quick question. What is the smallest of the seven times?", MATH("18, 15, 21, 16, 19, 17, 25", x=80, y=280, id="q", on="smallest"), wait=4),
       S("15!", TICK("q"), B("15", x=80, y=350, color=GREEN))),
    SC("idea", "The median",
       S("The median is the middle value, when the data is in order. First, put the times in order: 15, 16, 17, 18, 19, 21, 25.", T("**median** = middle value **in order**", x=80, y=170, on="The median"), *ROWV(ORDER, y=240, on="put the times")),
       S("Now cross off one from each end, until you reach the middle. 15 and 25. 16 and 21. 17 and 19.", MOVE("v0", 0, 0, fade=True, dur=0.3, on="15 and"), MOVE("v6", 0, 0, fade=True, dur=0.3, on="and 25"), MOVE("v1", 0, 0, fade=True, dur=0.3, on="16 and"), MOVE("v5", 0, 0, fade=True, dur=0.3, on="and 21"), MOVE("v2", 0, 0, fade=True, dur=0.3, on="17 and"), MOVE("v4", 0, 0, fade=True, dur=0.3, on="and 19")),
       S("18 is left. So the median is 18 seconds! The slow 25 doesn't change it.", RING(x=305, y=230, w=60, h=60, on="18 is left", color=GREEN), B("median = 18 s", x=80, y=330, color=GREEN, on="the median is")),
       S("Your turn. With 7 values, how many values are on each side of the median? Pause the video and answer.", pause="4.2-k2", do=[PAUSE("7 values: how many are on each side of the median?")]),
       S("3 on each side!", B("3", x=500, y=330, color=GREEN))),
    SC("idea", "An even number of values",
       S("With an even number of values, there are two middle values. The median is halfway between them.", TABLE(["Data in order", "Middle values", "Median"], [["3, 5, 8, 10", "5 and 8", "6.5"], ["12, 14, 14, 20", "14 and 14", "14"], ["2, 4, 6, 8, 10, 12", "6 and 8", "7"]], "t", x=80, y=170, on="two middle")),
       S("3, 5, 8, 10: the middle two are 5 and 8. Halfway is 6.5.", ROW("t", 0, on="3, 5"), NL("n", 4, 9, y=470, step=0.5, every=1, on="Halfway"), DOT("n", 5, label="5", on="5 and 8"), DOT("n", 8, label="8", on="5 and 8"), DOT("n", 6.5, label="6.5", on="6.5")),
       S("12, 14, 14, 20 has a median of 14. And 2, 4, 6, 8, 10, 12 has a median of 7.", ROW("t", 1, on="12, 14"), ROW("t", 2, on="2, 4"))),
    SC("ido", "Watch me: 7, 1, 4, 10",
       S("Watch me find the median of 7, 1, 4, 10. First I order them: 1, 4, 7, 10.", MATH("7, 1, 4, 10", x=80, y=170, on="7, 1"), *ROWV([1, 4, 7, 10], y=260, on="order them")),
       S("The middle two are 4 and 7. Halfway between them is 5.5.", RING(x=150, y=250, w=40, h=60, on="middle two", color=BLUE), RING(x=230, y=250, w=40, h=60, on="middle two", color=BLUE), MATH("(4 + 7) ÷ 2 = 5.5", x=80, y=350, on="Halfway"), B("median = 5.5", x=80, y=430, color=GREEN, on="5.5"))),
    SC("wedo", "Together: 30, 12, 25, 18, 40",
       S("Let's find the median of 30, 12, 25, 18, 40 together. In order: 12, 18, 25, 30, 40. Cross off the ends. Think with me.", MATH("30, 12, 25, 18, 40", x=80, y=170, on="30, 12"), *ROWV([12, 18, 25, 30, 40], y=260, on="In order"), MOVE("v0", 0, 0, fade=True, dur=0.3, on="Cross off"), MOVE("v4", 0, 0, fade=True, dur=0.3, on="Cross off"), MOVE("v1", 0, 0, fade=True, dur=0.3, on="the ends"), MOVE("v3", 0, 0, fade=True, dur=0.3, on="the ends"), wait=4),
       S("25!", B("25", x=80, y=350, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What is the median of 3, 5, 8, 10? Pause the video and answer.", pause="4.2-k3", do=[PAUSE("Median of 3, 5, 8, 10?")]),
       S("6.5.", B("6.5", x=80, y=190, color=GREEN)),
       S("One more. What is the median of 9, 3, 6, 2, 8? Pause here if you need more time.", MATH("9, 3, 6, 2, 8", x=80, y=280, id="q", on="9, 3"), wait=10),
       S("6! In order: 2, 3, 6, 8, 9.", TICK("q"), MATH("2, 3, 6, 8, 9", x=80, y=350, on="In order"), B("6", x=440, y=342, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko found the median of the running times. He took the middle of the list: 16. Can you spot the mistake?", MATH("18, 15, 21, 16, 19, 17, 25", x=80, y=190, on="running times"), RING(x=300, y=180, w=50, h=60, on="middle of the list", color=RED), T("median = 16", x=80, y=270, id="bad", on="16"), wait=4),
       S("Kiko forgot to order the times first! In order, the middle is 18.", CROSS("bad", on="forgot"), MATH("15, 16, 17, 18, 19, 21, 25", x=80, y=340, on="In order"), B("18", x=640, y=332, color=GREEN, on="the middle is")),
       S("Remember: always order first.", T("Always **order** first!", x=80, y=430, color=RED)),
       S("Quick check. What is the median of 1, 2, 3? Pause the video and answer.", pause="4.2-k4", do=[PAUSE("Quick check: median of 1, 2, 3?")]),
       S("2!", B("2", x=640, y=420, color=GREEN))),
    SC("life", "In real life",
       S("House prices and incomes are often described by the median.", EMO("🏠", 100, 190, 70, on="House prices"), EMO("💰", 220, 190, 70, on="incomes")),
       S("A few very big values don't pull the median up!", T("big values don't **distort** the median", x=100, y=320, on="very big"))),
    SC("story", "Back to the race",
       S("So the middle time is 18 seconds: the median!", *ROWV(ORDER, at=0.1), RING(x=305, y=190, w=60, h=60, on="18 seconds", color=GREEN), B("median = 18 s", x=80, y=300, color=GREEN, on="the median")),
       S("Great running!", EMO("🏅", 700, 320, 60, id="m"), MOVE("m", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. The median is the middle value in order.", T("**Median** = middle value in order.", x=80, y=170)),
       S("Always order first!", T("**Order** first!", x=80, y=230)),
       S("With an even number of values, go halfway between the middle two.", T("Even count → **halfway** between the middle two.", x=80, y=290)),
       S("And one extreme value doesn't change it much.", T("Not changed much by **one extreme** value.", x=80, y=350))),
]
