# -*- coding: utf-8 -*-
"""Stage 6 · Unit 16 lesson videos (Camday's own script, spoken by Turbo). Helpers and layout rules: prim.py."""
from maths_video.prim import *

VIDEOS = {}

VIDEOS["16.1"] = [
    SC("story", "Speedy sums",
       S("In a maths race, the first question is 25 times 17 times 4. Mia answers in 3 seconds!", EMO("⏱️", 100, 190, 80, on="maths race"), MATH("25 × 17 × 4", x=240, y=210, on="25 times 17")),
       S("What is 25 times 17 times 4? Pause the video and answer.", pause="16.1-k1", do=[PAUSE("Before you read on: 25 × 17 × 4?")])),
    SC("recall", "Order of operations",
       S("Let's remember. Brackets first, then multiply and divide, then add and subtract.", T("**brackets** → × ÷ → + −", x=80, y=190, on="Brackets first")),
       S("Quick question. What is 2 plus 3 times 4?", MATH("2 + 3 × 4 = ?", x=80, y=290, id="q", on="2 plus 3"), wait=4),
       S("14! Multiply first.", TICK("q"), B("14", x=380, y=282, color=GREEN))),
    SC("idea", "Commutative and associative",
       S("We can multiply numbers in any order. That's the commutative law. And we can group them in any way. That's the associative law.", MATH("a × b = b × a", x=80, y=190, on="commutative"), MATH("(a × b) × c = a × (b × c)", x=80, y=250, on="associative")),
       S("So Mia did 25 times 4 first: 100. Then 100 times 17 is 1700!", MATH("25 × 4 = 100", x=80, y=320, on="25 times 4 first"), MATH("100 × 17 = 1700", x=80, y=380, on="1700"))),
    SC("idea", "The distributive law",
       S("The distributive law splits a number up. 6 times 23 is 6 times 20, plus 6 times 3.", MATH("6 × 23 = 6 × 20 + 6 × 3", x=80, y=190, on="6 times 20")),
       S("Your turn. Use it to work out 6 times 23. Pause the video and answer.", MATH("120 + 18 = ?", x=80, y=260), pause="16.1-k2", do=[PAUSE("6 × 23 using the distributive law?")]),
       S("138!", B("138", x=380, y=252, color=GREEN))),
    SC("ido", "Watch me: working backwards",
       S("Watch me work out 4 times 26 plus 4 times 74. Both have 4 times. So it's 4 times, 26 plus 74. That's 4 times 100: 400!", MATH("4 × 26 + 4 × 74", x=80, y=190, on="4 times 26"), MATH("= 4 × (26 + 74)", x=80, y=250, on="26 plus 74"), MATH("= 4 × 100 = 400", x=80, y=310, on="400"))),
    SC("youtry", "Your turn",
       S("Your turn. What is 7 times 38, plus 7 times 62? Pause the video and answer.", MATH("7 × 38 + 7 × 62 = ?", x=80, y=200), pause="16.1-k3", do=[PAUSE("7 × 38 + 7 × 62?")]),
       S("7 times 100: 700!", MATH("7 × (38 + 62) = 700", x=80, y=290, color=GREEN))),
    SC("wedo", "Together: 5 × 13 × 2",
       S("Let's think together. 5 times 13 times 2. Which two numbers should we multiply first? Think with me.", MATH("5 × 13 × 2", x=80, y=200), wait=4),
       S("5 times 2 is 10. 10 times 13 is 130!", MATH("5 × 2 × 13 = 130", x=80, y=290, color=GREEN))),
    SC("youtry", "One more",
       S("Your turn. Brackets first! What is 3 plus 4, in brackets, times 5? Pause the video and answer.", MATH("(3 + 4) × 5 = ?", x=80, y=200), pause="16.1-k4", do=[PAUSE("Quick check: (3 + 4) × 5?")]),
       S("35! 7 times 5.", B("35", x=380, y=192, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko said: 20 take away 5 is the same as 5 take away 20. Can you spot the mistake?", MATH("20 − 5 = 5 − 20?", x=80, y=200, id="bad", on="the same"), wait=4),
       S("The commutative law works for adding and multiplying, but not for subtracting or dividing!", CROSS("bad", on="not for subtracting"), T("✓ + × · ✗ − ÷", x=80, y=300, color=GREEN, on="adding and multiplying"))),
    SC("life", "In real life",
       S("Shopkeepers use these tricks for quick totals. 4 items at 25 dollars? That's 100!", EMO("🛍️", 100, 190, 70, on="Shopkeepers"))),
    SC("story", "Back to the race",
       S("So Mia used the laws of arithmetic: 25 times 4, then times 17. 1700, in 3 seconds!", MATH("25 × 4 × 17 = 1700", x=80, y=200, on="1700"), EMO("🏆", 640, 200, 80, at=0.1))),
    SC("summary", "Remember",
       S("Let's remember. Multiply in any order, and group in any way.", T("**Order** and **grouping** don't matter for ×.", x=80, y=170)),
       S("Split numbers with the distributive law.", T("6 × 23 = 6 × 20 + 6 × 3", x=80, y=230))),
]
