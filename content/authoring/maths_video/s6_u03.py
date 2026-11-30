# -*- coding: utf-8 -*-
"""Stage 6 · Unit 3 lesson video (Camday's own script, spoken by Turbo). Helpers and layout rules: prim.py.
ROWV writes values in a row as separate items, so they can be faded or ringed one by one."""
from maths_video.prim import *

def ROWV(vals, x=80, y=200, gap=70, p="v", **k):
    return [MATH(str(v), x=x + i * gap, y=y, id=f"{p}{i}", **k) for i, v in enumerate(vals)]
VIDEOS = {}

VIDEOS["3.1"] = [
    SC("story", "Picking a player",
       S("A coach must choose one basketball player for the final. In the last five games, Ana scored 8, 12, 10, 12, 8. Bo scored 2, 20, 4, 18, 6.", EMO("🏀", 100, 180, 60, on="basketball"), T("Ana", x=200, y=200, on="Ana scored"), MATH("8, 12, 10, 12, 8", x=290, y=190, on="8, 12"), T("Bo", x=200, y=290, on="Bo scored"), MATH("2, 20, 4, 18, 6", x=290, y=280, on="2, 20")),
       S("Who is more reliable? Pause the video and choose.", pause="3.1-k1", do=[PAUSE("Who is more reliable: Ana, or Bo?")])),
    SC("recall", "Ordering numbers",
       S("Let's remember. In order, 12, 8, 10, 8, 12 is 8, 8, 10, 12, 12.", MATH("8, 8, 10, 12, 12", x=80, y=190, on="In order")),
       S("Quick question. What is the middle number of 3, 9, 5, 7, 4, once they're in order?", MATH("3, 9, 5, 7, 4", x=80, y=280, id="q", on="3, 9"), wait=4),
       S("5! In order: 3, 4, 5, 7, 9.", TICK("q"), MATH("3, 4, 5, 7, 9", x=80, y=350, color=GREEN))),
    SC("idea", "Three averages",
       S("An average is one number that represents a whole set of data. There are three kinds.", T("**average**: one number for the whole set", x=80, y=170, on="An average")),
       S("The mode is the most common value. The median is the middle value, in order. And the mean is the total, divided by how many.", TABLE(["Average", "How", "Ana", "Bo"], [["mode", "most common", "8 and 12", "none"], ["median", "middle, in order", "10", "6"], ["mean", "total ÷ how many", "50 ÷ 5 = 10", "50 ÷ 5 = 10"]], "t", x=80, y=230, on="The mode"), ROW("t", 0, on="The mode"), ROW("t", 1, on="The median"), ROW("t", 2, on="the mean")),
       S("Ana and Bo both have a mean of 10!", CELL("t", 2, 2, on="both have", color=GREEN, out=2), CELL("t", 2, 3, on="both have", color=GREEN, out=2)),
       S("Your turn. What is Bo's median? Pause the video and answer.", pause="3.1-k2", do=[PAUSE("Bo's median? (2, 20, 4, 18, 6)")]),
       S("6! In order: 2, 4, 6, 18, 20.", MATH("2, 4, 6, 18, 20", x=80, y=450, color=GREEN))),
    SC("idea", "The range",
       S("The range shows how spread out the data is. It's the largest take away the smallest.", T("**range** = largest − smallest", x=80, y=170, on="The range")),
       S("Ana: 12 take away 8 is 4. Bo: 20 take away 2 is 18.", NL("a", 0, 20, y=290, every=2, on="Ana:"), DOT("a", 8, label="8", on="Ana:"), DOT("a", 12, label="12", on="Ana:"), JUMP("a", 8, 12, label="4", on="is 4"), NL("b", 0, 20, y=560, every=2, on="Bo:"), DOT("b", 2, label="2", on="Bo:"), DOT("b", 20, label="20", on="Bo:"), JUMP("b", 2, 20, label="18", on="is 18")),
       S("Same mean, but Ana's small range shows she's more consistent. A safer choice!", T("small range → **consistent**", x=560, y=170, color=GREEN, on="more consistent"))),
    SC("ido", "Watch me: the mean",
       S("Watch me find the mean of 4, 7, 9 and 12. Add them: 32. There are 4 numbers. 32 divided by 4 is 8.", MATH("4 + 7 + 9 + 12 = 32", x=80, y=180, on="Add them"), MATH("32 ÷ 4 = 8", x=80, y=260, on="divided by 4"), B("mean = 8", x=80, y=340, color=GREEN, on="is 8"))),
    SC("wedo", "Together: the range",
       S("Let's find the range of 15, 4, 22 and 9 together. The largest is 22. The smallest is 4. 22 take away 4 is? Think with me.", MATH("15, 4, 22, 9", x=80, y=180, on="15, 4"), MATH("22 − 4 = ?", x=80, y=260, on="22 take away"), wait=4),
       S("18!", B("18", x=340, y=252, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. What is Bo's range? Pause the video and answer.", pause="3.1-k3", do=[PAUSE("Bo's range? (2, 20, 4, 18, 6)")]),
       S("18.", B("18", x=80, y=190, color=GREEN)),
       S("One more. What is the mean of 4, 7, 9 and 12? Pause here if you need more time.", MATH("mean of 4, 7, 9, 12?", x=80, y=280, id="q", on="mean of 4"), wait=10),
       S("8!", TICK("q"), B("8", x=540, y=272, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko found the median of 9, 2, 7, 4, 5. He took the middle number, 7. Can you spot the mistake?", *ROWV([9, 2, 7, 4, 5], y=180, on="9, 2"), RING(x=210, y=170, w=50, h=60, on="middle number", color=RED), T("median = 7", x=480, y=190, id="bad", on="7."), wait=4),
       S("He forgot to order! In order: 2, 4, 5, 7, 9. The middle is 5.", CROSS("bad", on="forgot"), *ROWV([2, 4, 5, 7, 9], y=290, p="o", on="In order"), RING(x=210, y=280, w=50, h=60, on="The middle", color=GREEN), B("5", x=480, y=290, color=GREEN, on="is 5")),
       S("Remember: always put the data in order first.", T("**Order** first!", x=80, y=400, color=RED)),
       S("Quick check. What is the mean of 6, 8 and 10? Pause the video and answer.", pause="3.1-k4", do=[PAUSE("Quick check: mean of 6, 8, 10?")]),
       S("8! 24 divided by 3.", B("8", x=700, y=290, color=GREEN))),
    SC("life", "In real life",
       S("Sports coaches, scientists and teachers use averages and range.", EMO("🏅", 100, 190, 70, on="Sports"), EMO("🔬", 220, 190, 70, on="scientists"), EMO("🧑‍🏫", 340, 190, 70, on="teachers")),
       S("A weather report gives the mean temperature, and the range from coldest to hottest!", EMO("🌡️", 100, 310, 70, on="weather"), T("mean · range", x=220, y=330, on="mean temperature"))),
    SC("story", "Back to the coach",
       S("So Ana and Bo have the same mean, 10. But Ana's range is only 4, while Bo's is 18. Ana is the more reliable choice!", T("Ana: mean **10**, range **4**", x=100, y=200, color=GREEN, on="Ana's range"), T("Bo: mean **10**, range **18**", x=100, y=270, on="Bo's is"), EMO("🏀", 560, 190, 60, on="reliable")),
       S("Go, Ana!", EMO("🏆", 700, 320, 60, id="t"), MOVE("t", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. The mode is the most common value.", T("**Mode**: most common.", x=80, y=170)),
       S("The median is the middle value, in order.", T("**Median**: middle, in order.", x=80, y=230)),
       S("The mean is the total, divided by how many.", T("**Mean**: total ÷ how many.", x=80, y=290)),
       S("And the range is largest take away smallest.", T("**Range**: largest − smallest.", x=80, y=350))),
]
