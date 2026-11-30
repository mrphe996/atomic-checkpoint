# -*- coding: utf-8 -*-
"""Stage 5 · Unit 12 lesson videos (Camday's own script, spoken by Zib). Helpers and layout rules: prim.py.
AXES draws chart axes with a y scale; BARS a bar chart (gap=True: gaps between bars); LG the sunflower line graph."""
from maths_video.prim import *

INK = "#1F2A44"
L = lambda x1, y1, x2, y2, color=INK, **k: dict(a="line", x1=x1, y1=y1, x2=x2, y2=y2, color=color, solid=True, **k)
def AXES(x0, base, w, top, step, unit, labels, bw, gap, **k):   # unit = px per 1; labels under each bar slot
    out = [L(x0, base, x0 + w, base, **k), L(x0, base, x0, base - top * unit, **k)]
    out += [T(str(v), x=x0 - 40, y=base - v * unit - 12, **k) for v in range(0, top + 1, step)]
    out += [T(s, x=x0 + gap + i * (bw + gap), y=base + 10, **k) for i, s in enumerate(labels)]
    return out
BAR1 = lambda x, base, v, unit, bw, color="#9EC1F2", **k: dict(a="bar", n=1, k=1, x=x, y=base - v * unit, w=bw, h=v * unit, color=color, shade=0.1, **k)
LUNCH, VOTES = ["pasta", "rice", "soup", "salad"], [14, 10, 6, 10]
def LUNCHCHART(x0=140, base=520, **k):
    return AXES(x0, base, 540, 16, 2, 20, LUNCH, 90, 40, **k)
LBAR = lambda i, x0=140, base=520, **k: BAR1(x0 + 40 + i * 130, base, VOTES[i], 20, 90, **k)
HGROUPS, HCOUNT = ["0–9", "10–19", "20–29", "30–39"], [4, 11, 12, 3]
def HCHART(x0=140, base=520, **k):
    return AXES(x0, base, 480, 12, 2, 28, HGROUPS, 120, 0, **k)
HBAR = lambda i, x0=140, base=520, **k: BAR1(x0 + i * 120, base, HCOUNT[i], 28, 120, **k)
WEEKS = [5, 12, 25, 42, 60, 74, 85]
def LG(x0=140, base=540, **k):   # 80 px per week, 3.6 px per cm
    px = lambda w, h: (x0 + w * 80, base - h * 3.6)
    out = [L(x0, base, x0 + 520, base, **k), L(x0, base, x0, base - 100 * 3.6, **k)]
    out += [T(str(v), x=x0 - 45, y=base - v * 3.6 - 12, **k) for v in range(0, 101, 20)] + [T(str(w), x=x0 + w * 80 - 6, y=base + 10, **k) for w in range(7)]
    return out, px
VIDEOS = {}

VIDEOS["12.1"] = [
    SC("story", "Lunch choices",
       S("The school kitchen asks 40 pupils what they want for lunch: pasta, rice, soup or salad.", EMO("🍝", 100, 190, 60, on="pasta"), EMO("🍚", 190, 190, 60, on="rice"), EMO("🍲", 280, 190, 60, on="soup"), EMO("🥗", 370, 190, 60, on="salad"), T("**40** pupils", x=480, y=210, on="40 pupils")),
       S("How could the cook show the answers, so they're easy to read? Pause the video and choose.", pause="12.1-k1", do=[PAUSE("A good way to show the choices: a bar chart, or a long list of names?")])),
    SC("recall", "Tally and frequency",
       S("Let's remember. A tally bundle is 5. So this tally shows 8.", T(TALLY(8) + " = **8**", x=80, y=190, on="this tally")),
       S("Quick question. How many does this tally show?", T(TALLY(11), x=80, y=280, id="q", on="How many"), wait=4),
       S("11!", TICK("q"), B("11", x=380, y=272, color=GREEN))),
    SC("idea", "Tables and bar charts",
       S("Record the data in a frequency table. Pasta 14, rice 10, soup 6, salad 10.", TABLE(["Lunch", "Frequency"], [["pasta", "14"], ["rice", "10"], ["soup", "6"], ["salad", "10"]], "t", x=740, y=150, on="frequency table"), ROW("t", 0, on="Pasta 14"), ROW("t", 1, on="rice 10"), ROW("t", 2, on="soup 6"), ROW("t", 3, on="salad 10")),
       S("Then draw a bar chart: equal bars, a labelled scale, and gaps between the bars. Pasta is the most popular. It's the mode!", *LUNCHCHART(on="bar chart"), *[LBAR(i, on="equal bars") for i in (1, 2, 3)], LBAR(0, color="#F9C74F", on="Pasta is"), T("mode", x=180, y=200, color=GREEN, on="the mode")),
       S("Your turn. How many pupils chose rice or salad? Pause the video and answer.", pause="12.1-k2", do=[PAUSE("Pupils who chose rice or salad?")]),
       S("20! 10 plus 10.", B("20", x=780, y=480, color=GREEN))),
    SC("idea", "Pictograms and dot plots",
       S("A pictogram uses a symbol with a key. If one circle is 4 pupils, then 2 circles and a half is 10.", T("key: ● = **4** pupils", x=80, y=170, on="with a key"), T("●● ◐", x=80, y=240, on="2 circles"), MATH("4 + 4 + 2 = 10", x=300, y=240, on="is 10")),
       S("A dot plot puts one dot above a number line for each value. It's good for small numbers, like shoe sizes.", NL("n", 2, 6, y=500, x0=140, x1=620, on="dot plot"), *[EMO("🔵", 140 + 120 * c - 16, 500 - 40 - 36 * r, 32, on="each value") for c, n in enumerate([1, 3, 4, 2, 1]) for r in range(n)], T("shoe sizes", x=680, y=480, on="shoe sizes"))),
    SC("ido", "Watch me: a half symbol",
       S("Watch me read a pictogram. The key says one star is 6. There are 3 stars and a half. 3 times 6 is 18. Half of 6 is 3. So it's 21.", T("key: ★ = **6**", x=80, y=170, on="one star"), T("★★★ ½", x=80, y=240, on="3 stars"), MATH("3 × 6 = 18", x=80, y=320, on="3 times 6"), MATH("½ of 6 = 3", x=380, y=320, on="Half of 6"), B("21", x=80, y=400, color=GREEN, on="So it's"))),
    SC("wedo", "Together: more pasta than soup",
       S("Let's read the bar chart together. Pasta is 14. Soup is 6. How many more chose pasta than soup? Think with me.", *LUNCHCHART(at=0.1), *[LBAR(i, at=0.1) for i in range(4)], RING(x=175, y=230, w=100, h=300, on="Pasta is", color=BLUE), RING(x=435, y=390, w=100, h=140, on="Soup is", color=BLUE), wait=4),
       S("8 more!", B("8", x=760, y=230, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. One star is 6. What do 3 stars and a half show? Pause the video and answer.", pause="12.1-k3", do=[PAUSE("★ = 6. ★★★ and a half = ?")]),
       S("21.", B("21", x=80, y=190, color=GREEN)),
       S("One more. One circle is 4. What do 4 circles show? Pause here if you need more time.", T("● = 4 · ●●●● = ?", x=80, y=290, id="q", on="4 circles"), wait=10),
       S("16!", TICK("q"), B("16", x=420, y=282, color=GREEN))),
    SC("error", "Spot the mistake",
       S("The key says one square is 5 cars. A row has 3 squares. Kiko said it shows 3 cars. Can you spot the mistake?", T("key: ■ = **5** cars", x=80, y=170, on="one square"), T("■■■", x=80, y=240, on="3 squares"), T("= 3 cars", x=240, y=240, id="bad", on="3 cars"), wait=4),
       S("Kiko ignored the key! Each square is 5 cars. 3 times 5 is 15 cars.", CROSS("bad", on="ignored the key"), MATH("3 × 5 = 15", x=80, y=320, color=GREEN, on="3 times 5")),
       S("Remember: always check the key, or the scale.", T("Always check the **key**.", x=80, y=410, color=RED)),
       S("Quick check. One square is 5. What do 3 squares show? Pause the video and answer.", pause="12.1-k4", do=[PAUSE("Quick check: ■ = 5. ■■■ = ?")]),
       S("15!", B("15", x=560, y=312, color=GREEN))),
    SC("life", "In real life",
       S("News reports, sports tables and science projects all show data in charts.", EMO("📰", 100, 190, 70, on="News"), EMO("🏆", 220, 190, 70, on="sports"), EMO("🔬", 340, 190, 70, on="science")),
       S("A chart shows the answer at a glance!", EMO("📊", 100, 310, 70, on="at a glance"))),
    SC("story", "Back to the kitchen",
       S("So a bar chart shows the choices clearly. Pasta is the favourite!", *LUNCHCHART(at=0.1), *[LBAR(i, at=0.1) for i in (1, 2, 3)], LBAR(0, color="#F9C74F", on="Pasta is"), B("pasta!", x=760, y=230, color=GREEN, on="favourite")),
       S("Pasta for everyone!", EMO("🍝", 780, 330, 60, id="p"), MOVE("p", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Record data in a frequency table.", T("Record in a **frequency table**.", x=80, y=170)),
       S("Bar charts have equal bars, a scale, and gaps.", T("**Bar charts**: equal bars, a scale, gaps.", x=80, y=230)),
       S("Always check the key, or the scale.", T("Check the **key** or **scale**.", x=80, y=290)),
       S("And the tallest bar is the mode.", T("Tallest bar = **mode**.", x=80, y=350))),
]

LGA, PX = LG()
LGB, _ = LG(at=0.1)
VIDEOS["12.2"] = [
    SC("story", "Plant growth",
       S("A class measures a sunflower every week. They also measure 30 seedlings, all on one day.", EMO("🌻", 100, 190, 70, on="sunflower"), T("every **week**", x=220, y=200, on="every week"), EMO("🌱", 100, 300, 60, on="30 seedlings"), T("**30** seedlings, one day", x=220, y=310, on="one day")),
       S("Which graph should show the sunflower's height each week? Pause the video and choose.", pause="12.2-k1", do=[PAUSE("Weekly heights of one plant need a… line graph, or pictogram?")])),
    SC("recall", "Reading scales",
       S("Let's remember. On a scale in 10s, halfway between 40 and 50 is 45.", NL("n", 30, 60, y=280, every=10, on="scale in 10s"), DOT("n", 45, label="45", on="halfway")),
       S("Quick question. What is halfway between 20 and 40?", MATH("20 … ? … 40", x=80, y=400, id="q", on="halfway between 20"), wait=4),
       S("30!", TICK("q"), B("30", x=400, y=392, color=GREEN))),
    SC("idea", "Grouped data",
       S("When data has lots of different values, put it into equal groups: 0 to 9, 10 to 19, 20 to 29, and 30 to 39.", TABLE(["Height (cm)", "Frequency"], [["0–9", "4"], ["10–19", "11"], ["20–29", "12"], ["30–39", "3"]], "t", x=720, y=150, on="equal groups"), ROW("t", 0, on="0 to 9"), ROW("t", 1, on="10 to 19"), ROW("t", 2, on="20 to 29"), ROW("t", 3, on="30 to 39")),
       S("A frequency diagram is a bar chart of the groups, with no gaps between the bars.", *HCHART(on="frequency diagram"), *[HBAR(i, on="no gaps") for i in range(4)]),
       S("Your turn. How many seedlings are there in all the groups? Pause the video and answer.", pause="12.2-k2", do=[PAUSE("Seedlings in all groups: 4 + 11 + 12 + 3 = ?")]),
       S("30!", B("30", x=780, y=480, color=GREEN))),
    SC("idea", "Line graphs",
       S("A line graph shows how something changes over time. Plot a point for each week, then join them up.", *LGA, *[EMO("🔴", PX(w, h)[0] - 10, PX(w, h)[1] - 10, 20, on="Plot a point") for w, h in enumerate(WEEKS)], *[L(*PX(w, WEEKS[w]), *PX(w + 1, WEEKS[w + 1]), color=RED, on="join them") for w in range(6)], T("week", x=680, y=560, on="over time")),
       S("The fastest growth was between week 3 and week 4: from 42 to 60. That's 18 centimetres!", RING(x=PX(3, 0)[0] - 20, y=PX(0, 64)[1], w=120, h=90, on="fastest growth", color=GREEN), MATH("60 − 42 = 18", x=720, y=200, color=GREEN, on="18 centimetres"))),
    SC("ido", "Watch me: read week 5",
       S("Watch me read the height at week 5. Go up from week 5 to the line. Then across to the scale. It's 74 centimetres.", *LGB, *[L(*PX(w, WEEKS[w]), *PX(w + 1, WEEKS[w + 1]), color=RED, at=0.1) for w in range(6)], dict(a="line", x1=PX(5, 0)[0], y1=PX(5, 0)[1], x2=PX(5, 74)[0], y2=PX(5, 74)[1], color=BLUE, on="Go up"), dict(a="line", x1=PX(5, 74)[0], y1=PX(5, 74)[1], x2=PX(0, 74)[0], y2=PX(0, 74)[1], color=BLUE, on="across to"), B("74 cm", x=720, y=220, color=GREEN, on="74 centimetres"))),
    SC("wedo", "Together: 10 to 29",
       S("Let's read the frequency diagram together. How many seedlings are 10 to 29 centimetres? That's 11, plus 12. Think with me.", *HCHART(at=0.1), *[HBAR(i, at=0.1) for i in range(4)], RING(x=255, y=170, w=250, h=360, on="10 to 29", color=BLUE), MATH("11 + 12 = ?", x=720, y=200, on="11, plus 12"), wait=4),
       S("23!", B("23", x=720, y=280, color=GREEN))),
    SC("youtry", "Your turn",
       S("Your turn. How much did the sunflower grow from week 3 to week 4? Pause the video and answer.", pause="12.2-k3", do=[PAUSE("Growth from week 3 to week 4 (cm)?")]),
       S("18 centimetres.", B("18 cm", x=80, y=190, color=GREEN)),
       S("One more. How tall was it at week 6? Pause here if you need more time.", T("height at week 6?", x=80, y=290, id="q", on="week 6"), wait=10),
       S("85 centimetres!", TICK("q"), B("85 cm", x=420, y=282, color=GREEN))),
    SC("error", "Spot the mistake",
       S("Kiko grouped ages like this: 0 to 10, 10 to 20, 20 to 30. Can you spot the mistake?", T("0–10 · 10–20 · 20–30", x=80, y=190, id="bad", on="0 to 10"), wait=4),
       S("The groups overlap! Where does age 10 go? Each value must fit in exactly one group: 0 to 9, 10 to 19, 20 to 29.", CROSS("bad", on="overlap"), RING(x=145, y=180, w=50, h=50, on="age 10", color=RED), T("0–9 · 10–19 · 20–29", x=80, y=280, color=GREEN, on="0 to 9")),
       S("Remember: groups must not overlap.", T("Groups must **not overlap**.", x=80, y=370, color=RED)),
       S("Quick check. Groups 0 to 10 and 10 to 20. Are they fine, or overlapping? Pause the video and choose.", pause="12.2-k4", do=[PAUSE("Quick check: groups 0–10 and 10–20 are… overlapping (wrong), or fine?")]),
       S("Overlapping! That's wrong.", B("overlapping", x=560, y=280, color=RED))),
    SC("life", "In real life",
       S("Doctors use line graphs to track a baby's growth. Weather reports show temperatures over a week.", EMO("👶", 100, 190, 70, on="baby"), EMO("🌡️", 220, 190, 70, on="temperatures"), EMO("📈", 340, 190, 70, on="line graphs")),
       S("Line graphs show change. Frequency diagrams show groups.", T("change → **line graph** · groups → **frequency diagram**", x=100, y=320, on="Line graphs"))),
    SC("story", "Back to the sunflower",
       S("So the sunflower's weekly height needs a line graph. The 30 seedlings need a frequency diagram.", *LGB, *[L(*PX(w, WEEKS[w]), *PX(w + 1, WEEKS[w + 1]), color=RED, at=0.1) for w in range(6)], B("line graph", x=720, y=220, color=GREEN, on="line graph"), T("seedlings → **frequency diagram**", x=700, y=320, on="frequency diagram")),
       S("Grow, grow, grow!", EMO("🌻", 760, 420, 60, id="s"), MOVE("s", 0, -20, at=0.1, dur=0.5))),
    SC("summary", "Remember",
       S("Let's remember. Put lots of values into equal groups.", T("Lots of values → **equal groups**.", x=80, y=170)),
       S("A frequency diagram has no gaps between the bars.", T("**Frequency diagram**: no gaps.", x=80, y=230)),
       S("A line graph shows change over time.", T("**Line graph**: change over time.", x=80, y=290)),
       S("And groups must not overlap.", T("Groups must **not overlap**.", x=80, y=350))),
]
