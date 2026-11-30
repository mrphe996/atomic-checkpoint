# -*- coding: utf-8 -*-
"""Stage 2 · Unit 2 lesson videos (Camday's own script, spoken by Clawdia). Helpers and layout rules: prim.py.
Emoji layout: one emoji is about 1.25 × its size wide."""
from maths_video.prim import *

TEN, ONE = "🔟", "🟡"
VIDEOS = {}

VIDEOS["2.1"] = [
    SC("story", "The bead jars",
       S("Max has 34 beads. His sister gives him 25 more beads.", EMO("🫙", 100, 190, 90, on="Max"), T("**34** beads", x=230, y=210, on="34"), EMO("🫙", 560, 190, 90, on="sister"), T("**25** more", x=690, y=210, on="25")),
       S("How many beads does he have now?", MATH("34 + 25 = ?", x=100, y=340))),
    SC("idea", "Add the tens, then the ones",
       S("To add 34 plus 25, first add the tens. 30 plus 20 is 50.", EMO(TEN * 3, 100, 180, 52, id="a", on="34 plus"), EMO(TEN * 2, 470, 180, 52, id="b", on="plus 25"), RING("a", on="the tens", out=2), RING("b", on="the tens", out=2), MOVE("b", -100, 0, on="30 plus"), MATH("30 + 20 = 50", x=640, y=180, on="is 50")),
       S("Then add the ones. 4 plus 5 is 9.", EMO(ONE * 4, 100, 280, 44, on="4 plus", seq=0.15), EMO(ONE * 5, 340, 280, 44, on="plus 5", seq=0.15), MATH("4 + 5 = 9", x=640, y=270, on="is 9")),
       S("So 34 plus 25 is 59.", MATH("34 + 25 = 59", x=100, y=400, color=GREEN), RING(x=630, y=170, w=260, h=170, on="is 59", color=GREEN)),
       S("Your turn. What is 23 plus 14? Pause the video and choose.", pause="2.1-k1", do=[PAUSE("23 + 14 = ?")]),
       S("37! 20 plus 10 is 30, and 3 plus 4 is 7.", MATH("20 + 10 = 30", x=100, y=470, on="20 plus"), MATH("3 + 4 = 7", x=480, y=470, on="3 plus"), B("37", x=800, y=460, color=GREEN, on="is 7"))),
    SC("idea", "Use what you know",
       S("If 7 plus 3 is 10, then 17 plus 3 is 20.", MATH("7 + 3 = 10", x=100, y=190), MATH("17 + 3 = 20", x=100, y=270, on="17 plus"), NL("n", 10, 20, y=470, on="then"), DOT("n", 17, on="17 plus"), JUMP("n", 17, 20, on="is 20")),
       S("And 70 plus 30 is 100. Use the facts you know!", MATH("70 + 30 = 100", x=100, y=350, color=GREEN, on="70 plus"), T("7 tens + 3 tens = 10 tens", x=520, y=360, on="Use"))),
    SC("wedo", "Together",
       S("Let's do one together. 60 plus what makes 100? Think about 6 plus what makes 10.", MATH("60 + ? = 100", x=100, y=190), MATH("6 + ? = 10", x=100, y=270, on="Think"), TF("tf", 560, 180, cell=56), TFILL("tf", 6, on="6 plus", seq=0.1), wait=3),
       S("6 plus 4 is 10, so 60 plus 40 is 100!", TFILL("tf", 4, on="plus 4", seq=0.15, color=BLUE), MATH("60 + 40 = 100", x=100, y=350, color=GREEN, on="so 60"))),
    SC("youtry", "Your turn",
       S("Your turn. 60 plus what makes 100? Pause the video and choose.", pause="2.1-k2", do=[PAUSE("60 + ? = 100")]),
       S("40! 6 tens and 4 tens make 10 tens.", EMO(TEN * 6, 100, 200, 48, seq=0.1), EMO(TEN * 4, 100, 270, 48, on="4 tens", seq=0.15), B("40", x=500, y=200, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko added 34 plus 25 and got 95. Can you spot the mistake?", MATH("34 + 25 = 95", x=100, y=190, id="bad"), wait=3),
       S("Kiko mixed up the tens and the ones! 5 tens and 9 ones is 59, not 95.", CROSS("bad"), EMO(TEN * 5, 100, 290, 48, on="5 tens", seq=0.12), EMO(ONE * 9, 100, 350, 40, on="9 ones", seq=0.08), MATH("= 59", x=560, y=300, color=GREEN, on="is 59"))),
    SC("life", "In real life",
       S("We add when we shop. A ball costs 25 cents and a pen costs 12 cents.", EMO("⚽", 100, 190, 72, on="ball"), T("25c", x=200, y=210, on="25"), EMO("🖊️", 400, 190, 72, on="pen"), T("12c", x=500, y=210, on="12")),
       S("Together they cost 37 cents!", MATH("25 + 12 = 37", x=100, y=320, color=GREEN, on="37"))),
    SC("story", "Back to Max",
       S("So how many beads does Max have? 34 plus 25 is 59 beads!", MATH("34 + 25 = 59", x=100, y=200, color=GREEN, on="34 plus"), EMO("🫙", 560, 180, 90, id="j", on="59"), MOVE("j", 0, -20, on="beads!", dur=0.4))),
    SC("summary", "Remember",
       S("Let's remember. Add the tens, then add the ones.", T("Add the **tens**, then the **ones**.", x=100, y=190)),
       S("Use facts you know: 7 plus 3 helps with 70 plus 30.", T("7 + 3 = 10 → 70 + 30 = 100", x=100, y=270))),
]

VIDEOS["2.2"] = [
    SC("story", "The cupcake sale",
       S("The class baked 57 cupcakes for a sale. They sold 23.", EMO("🧁", 100, 190, 80, on="57"), T("**57** cupcakes", x=220, y=210, on="57"), EMO("💰", 560, 190, 80, on="sold"), T("sold **23**", x=680, y=210, on="sold")),
       S("How many are left?", MATH("57 − 23 = ?", x=100, y=340))),
    SC("idea", "Take the tens, then the ones",
       S("For 57 take away 23, first take the tens. 50 take away 20 is 30.", EMO(TEN * 5, 100, 180, 52, id="t"), EMO(TEN * 2, 302, 180, 52, id="tt"), MOVE("tt", 500, 0, on="take the tens", fade=True, dur=1.2), MATH("50 − 20 = 30", x=640, y=180, on="is 30")),
       S("Then the ones. 7 take away 3 is 4.", EMO(ONE * 4, 100, 280, 44), EMO(ONE * 3, 320, 280, 44, id="oo"), MOVE("oo", 500, 0, on="take away 3", fade=True, dur=1.2), MATH("7 − 3 = 4", x=640, y=270, on="is 4")),
       S("So 57 take away 23 is 34.", MATH("57 − 23 = 34", x=100, y=400, color=GREEN)),
       S("Your turn. What is 48 take away 15? Pause the video and choose.", pause="2.2-k1", do=[PAUSE("48 − 15 = ?")]),
       S("33! 40 take away 10 is 30, and 8 take away 5 is 3.", MATH("40 − 10 = 30", x=100, y=470, on="40 take"), MATH("8 − 5 = 3", x=480, y=470, on="8 take"), B("33", x=800, y=460, color=GREEN, on="is 3."))),
    SC("idea", "Check with adding",
       S("We can check by adding. 57 take away 23 is 34.", MATH("57 − 23 = 34", x=100, y=190, id="s")),
       S("Check: 34 plus 23 is 57. It matches!", MATH("34 + 23 = 57", x=100, y=280, id="c", on="Check"), TICK("c", on="matches"))),
    SC("youtry", "Your turn",
       S("Your turn. Which addition checks 65 take away 21 is 44? Pause the video and choose.", pause="2.2-k2", do=[PAUSE("Which addition checks 65 − 21 = 44?")]),
       S("44 plus 21 is 65. Add the answer and the number taken away.", MATH("44 + 21 = 65", x=100, y=190, color=GREEN, id="a"), RING(x=100, y=186, w=50, h=56, on="the answer", out=1.6), RING(x=196, y=186, w=50, h=56, on="taken away", color=BLUE))),
    SC("error", "Spot the mistake",
       S("Kiko worked out 57 take away 23 and got 30. Can you spot the mistake?", MATH("57 − 23 = 30", x=100, y=190, id="bad"), wait=3),
       S("Kiko forgot the ones! 7 take away 3 is 4, so the answer is 34.", CROSS("bad"), MATH("7 − 3 = 4", x=100, y=290, on="7 take"), MATH("57 − 23 = 34", x=100, y=370, color=GREEN, on="so the"))),
    SC("life", "In real life",
       S("You have 50 cents. You buy a drink for 20 cents.", EMO("🪙🪙🪙🪙🪙", 100, 190, 56, on="50", seq=0.12), EMO("🧃", 520, 190, 72, on="drink")),
       S("You have 30 cents left!", MATH("50 − 20 = 30", x=100, y=320, color=GREEN, on="30"))),
    SC("story", "Back to the sale",
       S("So how many cupcakes are left? 57 take away 23 is 34 cupcakes!", MATH("57 − 23 = 34", x=100, y=200, color=GREEN, on="57 take"), EMO("🧁🧁🧁", 560, 190, 64, on="34", seq=0.2))),
    SC("summary", "Remember",
       S("Let's remember. Take away the tens, then the ones.", T("Take the **tens**, then the **ones**.", x=100, y=190)),
       S("Check a take away by adding.", T("57 − 23 = 34 ✓ 34 + 23 = 57", x=100, y=270))),
]
