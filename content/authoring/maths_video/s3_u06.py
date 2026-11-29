# -*- coding: utf-8 -*-
"""Stage 3 · Unit 6 lesson videos (Camday's own script, spoken by Waddles). See tools/maths_video/build.py for the format.
Primary videos: slow sentences, a story at the start, middle and end, I do / We do / You try, a mistake to spot, and
`wait` (seconds of thinking time) after every question: 3–5 s for a quick one, 8–12 s after "Pause here if you need more time."
The guide stands in the bottom-right corner (x > 1000, y > 540): keep pictures out of that corner."""
T = lambda html, **k: dict(a="text", html=html, **k)
B = lambda html, **k: dict(a="big", html=html, **k)
MATH = lambda html, **k: dict(a="math", html=html, **k)
F = lambda a, b: f"$$\\tfrac{{{a}}}{{{b}}}$$"
BAR = lambda n, k, y, **o: dict(a="bar", n=n, k=k, x=o.pop("x", 300), y=y, w=o.pop("w", 600), h=o.pop("h", 66), **o)

VIDEOS = {}

VIDEOS["6.2"] = [
    dict(kind="story", title="Two chocolate bars", steps=[
        dict(say="I have two chocolate bars. They are exactly the same size.",
             do=[dict(a="emoji", html="🍫", x=860, y=150, size=110), T("Bar A", x=80, y=212), BAR(1, 0, 200), T("Bar B", x=80, y=352, at=0.6), BAR(1, 0, 340, at=0.6)]),
        dict(say="I cut bar A into 2 equal pieces. I eat 1 piece.",
             do=[BAR(2, 1, 200, color="#F2B880", shade=1.6)]),
        dict(say="I cut bar B into 4 equal pieces. I eat 2 pieces.",
             do=[BAR(4, 2, 340, color="#F2B880", shade=1.6)]),
        dict(say="Did I eat more of bar A, or more of bar B? Pause the video and think.", pause="6.2-k1",
             do=[dict(a="pausecard", html="Which bar did Waddles eat more of: bar A, bar B, or the same?", at=0.2)]),
    ]),
    dict(kind="recall", title="Halves and quarters", steps=[
        dict(say="First, let's remember. When we cut a whole into 2 equal parts, each part is one half.",
             do=[BAR(2, 1, 190, shade=2.4), MATH(F(1, 2), x=180, y=196, at=2.6)]),
        dict(say="When we cut a whole into 4 equal parts, each part is one quarter.",
             do=[BAR(4, 1, 330, shade=2.2), MATH(F(1, 4), x=180, y=336, at=2.4)]),
        dict(say="Look. If I cut one half into 2 equal parts, I get 2 quarters. A quarter is half of a half.",
             do=[dict(a="line", x1=600, y1=170, y2=420, at=1.0), T("half of a half = a quarter", x=300, y=440, at=2.6)]),
        dict(say="Quick question. How many quarters make one half?", wait=4,
             do=[T("How many quarters make $$\\tfrac{1}{2}$$?", x=80, y=520, id="q")]),
        dict(say="Two! Two quarters make one half.",
             do=[dict(a="tick", id="q"), B("2", x=600, y=512, color="#1F9D61")]),
    ]),
    dict(kind="idea", title="Same amount, different look", steps=[
        dict(say="Now back to my chocolate. Let's put bar A on top of bar B.",
             do=[T("A", x=240, y=172), BAR(2, 1, 160, color="#F2B880", shade=0.4), T("B", x=240, y=282, at=0.4), BAR(4, 2, 270, color="#F2B880", shade=0.8, at=0.4)]),
        dict(say="Look at the parts I ate. They stop at exactly the same place. I ate the same amount of each bar!",
             do=[dict(a="line", x1=600, y1=140, y2=360, at=1.2)]),
        dict(say="One half and two quarters are the same amount. We call them equivalent fractions.",
             do=[MATH(f"{F(1, 2)} = {F(2, 4)}", x=380, y=390), B("equivalent = the same amount", x=80, y=480, at=2.8)]),
        dict(say="Equivalent fractions look different, but they are the same amount.",
             do=[]),
        dict(say="Your turn. Two quarters is the same as which fraction? Pause the video and choose.", pause="6.2-k2",
             do=[dict(a="pausecard", html="$$\\tfrac{2}{4}$$ is the same as… $$\\tfrac{1}{2}$$ or $$\\tfrac{1}{4}$$?", at=0.2)]),
    ]),
    dict(kind="ido", title="Watch me: one quarter = ? eighths", steps=[
        dict(say="Watch me first. One quarter is the same as how many eighths?",
             do=[MATH(f"{F(1, 4)} = $$\\tfrac{{?}}{{8}}$$", x=80, y=160, id="q")]),
        dict(say="I draw two bars the same size. I shade one quarter of the top bar.",
             do=[BAR(4, 1, 250, shade=1.8)]),
        dict(say="I cut the bottom bar into 8 equal parts. I shade the same amount as the top bar.",
             do=[BAR(8, 2, 360, shade=2.2), dict(a="line", x1=450, y1=230, y2=450, at=3.2)]),
        dict(say="I shaded 2 parts. So one quarter is the same as two eighths.",
             do=[MATH(f"{F(1, 4)} = {F(2, 8)}", x=80, y=470, color="#1F9D61")]),
        dict(say="There is a quick way, too. 8 is double 4. So I double the top as well. 1 doubled is 2.",
             do=[MATH("$$\\tfrac{1\\times2}{4\\times2} = \\tfrac{2}{8}$$", x=520, y=470, at=0.5)]),
    ]),
    dict(kind="wedo", title="Together: three quarters = ? eighths", steps=[
        dict(say="Now let's do one together. Three quarters is the same as how many eighths?",
             do=[MATH(f"{F(3, 4)} = $$\\tfrac{{?}}{{8}}$$", x=80, y=160)]),
        dict(say="First, we shade three quarters of the top bar.",
             do=[BAR(4, 3, 250, shade=1.2)]),
        dict(say="Next, we cut the bottom bar into 8 equal parts. How many parts must we shade to match? Think with me.", wait=4,
             do=[BAR(8, 0, 360, at=1.0), dict(a="line", x1=750, y1=230, y2=450, at=2.0)]),
        dict(say="Six parts! Three quarters is the same as six eighths.",
             do=[BAR(8, 6, 360, shade=0.2), MATH(f"{F(3, 4)} = {F(6, 8)}", x=80, y=470, color="#1F9D61", at=1.6)]),
        dict(say="Check it the quick way. Double the top, and double the bottom. 3 doubled is 6. 4 doubled is 8.",
             do=[MATH("$$\\tfrac{3\\times2}{4\\times2} = \\tfrac{6}{8}$$", x=520, y=470, at=0.5)]),
    ]),
    dict(kind="youtry", title="Your turn", steps=[
        dict(say="Your turn. One half is the same as how many sixths? Pause the video and answer.", pause="6.2-k3",
             do=[dict(a="pausecard", html="$$\\tfrac{1}{2} = \\tfrac{?}{6}$$", at=0.2)]),
        dict(say="Let's check. Shade one half of the top bar. Cut the bottom bar into 6 parts, and shade to the same place. That is 3 parts.",
             do=[MATH(f"{F(1, 2)} = $$\\tfrac{{?}}{{6}}$$", x=80, y=160), BAR(2, 1, 250, shade=1.6, at=0.6), BAR(6, 3, 360, shade=4.4, at=3.0), dict(a="line", x1=600, y1=230, y2=450, at=5.6)]),
        dict(say="So one half is the same as three sixths.",
             do=[MATH(f"{F(1, 2)} = {F(3, 6)}", x=80, y=470, color="#1F9D61")]),
        dict(say="One more. One half is the same as how many tenths? Pause here if you need more time.", wait=10,
             do=[MATH("$$\\tfrac{1}{2} = \\tfrac{?}{10}$$", x=520, y=470, id="q2")]),
        dict(say="Five tenths! Half of 10 is 5. So one half is the same as five tenths.",
             do=[dict(a="tick", id="q2"), MATH(F(5, 10), x=760, y=470, color="#1F9D61")]),
    ]),
    dict(kind="error", title="Spot the mistake", steps=[
        dict(say="My friend Kiko wrote this. One half is the same as one quarter. Can you spot the mistake?", wait=4,
             do=[MATH(f"{F(1, 2)} = {F(1, 4)}", x=80, y=170, id="bad")]),
        dict(say="Kiko only changed the bottom number. Look at the bars. One quarter is smaller than one half!",
             do=[dict(a="cross", id="bad"), BAR(2, 1, 270, shade=1.6), BAR(4, 1, 380, shade=2.2)]),
        dict(say="Remember: do the same to the top and the bottom.",
             do=[B("Do the same to the top and the bottom.", x=80, y=480, color="#E0483E")]),
        dict(say="Quick check. One half is the same as how many quarters? Pause the video and answer.", pause="6.2-k4",
             do=[dict(a="pausecard", html="Quick check: $$\\tfrac{1}{2} = \\tfrac{?}{4}$$", at=0.2)]),
        dict(say="Two quarters. One half is the same as two quarters.",
             do=[MATH(f"{F(1, 2)} = {F(2, 4)}", x=560, y=170, color="#1F9D61", at=0.1)]),
    ]),
    dict(kind="story", title="Back to my chocolate", steps=[
        dict(say="So, did I eat more of bar A or bar B? Neither! I ate exactly the same amount of each bar.",
             do=[dict(a="emoji", html="🍫", x=860, y=150, size=110), BAR(2, 1, 200, color="#F2B880", shade=0.3), BAR(4, 2, 310, color="#F2B880", shade=0.5)]),
        dict(say="One half is the same as two quarters. It does not matter how the bar is cut.",
             do=[MATH(f"{F(1, 2)} = {F(2, 4)}", x=380, y=420)]),
    ]),
    dict(kind="summary", title="Remember", steps=[
        dict(say="Let's remember. Equivalent fractions are the same amount.",
             do=[T("Equivalent fractions are **the same amount**.", x=80, y=170)]),
        dict(say="One half is the same as two quarters, three sixths, four eighths and five tenths.",
             do=[MATH(f"{F(1, 2)} = {F(2, 4)} = {F(3, 6)} = {F(4, 8)} = {F(5, 10)}", x=80, y=250)]),
        dict(say="To find one, do the same to the top and the bottom.",
             do=[T("Do the same to **the top and the bottom**.", x=80, y=350)]),
        dict(say="Next time you share a pizza, look! Half a pizza is the same as two quarters, however you cut it.",
             do=[dict(a="emoji", html="🍕", x=700, y=400, size=110)]),
    ]),
]
