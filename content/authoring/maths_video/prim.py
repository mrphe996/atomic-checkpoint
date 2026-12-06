# -*- coding: utf-8 -*-
"""Shared helpers for the primary (Stage 1–6) maths video scripts. Layout: header to y 60, the guide in the bottom-right corner
(x > 1000, y > 540) and the subtitle bar along the bottom (y > 630): keep pictures in x 60–980, y 140–600."""
T = lambda html, **k: dict(a="text", html=html, **k)
B = lambda html, **k: dict(a="big", html=html, **k)
MATH = lambda html, **k: dict(a="math", html=html, **k)
F = lambda a, b: f"<span class='fr'>$$\\tfrac{{{a}}}{{{b}}}$$</span>"   # an inline fraction, a little larger than KaTeX's text size
BAR = lambda n, k, y, **o: dict(a="bar", n=n, k=k, x=o.pop("x", 300), y=y, w=o.pop("w", 600), h=o.pop("h", 66), **o)
EMO = lambda e, x, y, size=90, **k: dict(a="emoji", html=e, x=x, y=y, size=size, **k)
PICT = lambda name, x, y, size=160, **k: dict(a="pict", name=name, x=x, y=y, size=size, **k)   # a Camday drawing that moves (web/art1.js)
PAUSE = lambda html: dict(a="pausecard", html=html, at=0.2)
TICK = lambda i, **k: dict(a="tick", id=i, **k)
CROSS = lambda i, **k: dict(a="cross", id=i, **k)
HL = lambda i, **k: dict(a="hl", id=i, **k)
TABLE = lambda head, rows, i, **k: dict(a="table", head=head, rows=rows, id=i, **k)
ROW = lambda i, n, **k: dict(a="row", id=i, i=n, **k)
NL = lambda i, lo, hi, **k: dict(a="nl", id=i, min=lo, max=hi, x0=k.pop("x0", 100), x1=k.pop("x1", 940), y=k.pop("y", 470), **k)
DOT = lambda nl, v, **k: dict(a="dot", nl=nl, v=v, **k)
JUMP = lambda nl, a, b, **k: dict(a="jump", nl=nl, to=b, **{"from": a}, **k)
S = lambda say, *do, **k: dict(dict(say=say, **k), do=list(do) + k.get("do", []))   # one spoken step and what appears while it is said (do=[...] adds to the actions)
SC = lambda kind, title, *steps: dict(kind=kind, title=title, steps=list(steps))
GREEN, RED, BLUE = "#1F9D61", "#E0483E", "#2F6FEB"
SOLID = lambda kind, x, y, w=220, **k: dict(a="fig", fig=dict(kind="solid", solid=kind), x=x, y=y, w=w, **k)
CELLS = lambda cols, rows, x, y, size=50, cells=None, **k: dict(a="grid", cols=cols, rows=rows, x=x, y=y, size=size, cells=cells, **k)
TALLY = lambda n: "".join("<span class='tg'>||||</span>" for _ in range(n // 5)) + "|" * (n % 5)   # tally marks: every fifth crosses the four before it
CLOCK = lambda h, m, x, y, w=540, **k: dict(a="fig", fig=dict(kind="clock", h=h, m=m), x=x, y=y, w=w, **k)   # the clock face sits in the middle of a 3:2 box
FIG = lambda kind, x, y, w=360, **k: dict(a="fig", fig=dict(kind=kind, **{p: k.pop(p) for p in list(k) if p not in ("at", "id", "out", "big", "on", "nopoint")}), x=x, y=y, w=w, **k)   # any web/figures*.js figure
COUNT = lambda i, *words, **k: dict(a="count", id=i, **(dict(each=list(words)) if words else {}), **k)   # point at the emojis of item i one by one, as these words are said, numbering them
# young learners' moving widgets (engine.js, Stage 1–2)
TF = lambda i, x, y, n=0, **k: dict(a="tf", id=i, x=x, y=y, n=n, **k)                       # ten frame (of=20 for two); cell=78 px
TFILL = lambda i, n, *words, **k: dict(a="tfill", id=i, n=n, **(dict(each=list(words)) if words else {}), **k)   # n more dots pop in, one per word
TCOUNT = lambda i, *words, **k: dict(a="tcount", id=i, **(dict(each=list(words)) if words else {}), **k)          # number the dots already there
RING = lambda i=None, **k: dict(a="ring", **(dict(id=i) if i else {}), **k)                 # circle round item i (row=r of a ten frame) or x, y, w, h
MOVE = lambda i, dx=0, dy=0, **k: dict(a="move", id=i, dx=dx, dy=dy, **k)                   # slide item i (fade=True: and vanish)
POLY = lambda i, pts, x, y, scale=60, **k: dict(a="poly", id=i, pts=pts, x=x, y=y, scale=scale, **k)   # shape; each=[words]: trace and number its sides as they are said
CLK = lambda i, h, m, x, y, r=150, **k: dict(a="clk", id=i, h=h, m=m, x=x, y=y, r=r, **k)
CLOCKTO = lambda i, h, m, **k: dict(a="clockto", id=i, h=h, m=m, **k)                     # hands turn forwards to h:m
PIE = lambda i, x, y, parts=(1, 1), r=130, shade=(), **k: dict(a="pie", id=i, x=x, y=y, parts=list(parts), r=r, shade=list(shade), **k)
SPLIT = lambda i, gap=24, **k: dict(a="split", id=i, gap=gap, **k)                         # pull the parts apart
SHADE = lambda i, *idx, **k: dict(a="shade", id=i, i=list(idx), **k)
BAL = lambda i, x, y, l="", r="", **k: dict(a="bal", id=i, x=x, y=y, l=l, r=r, **k)
TILT = lambda i, deg, **k: dict(a="tilt", id=i, deg=deg, **k)                              # + = left pan goes down
POINT = lambda i, **k: dict(a="point", id=i, **k)
GREY = "#8A94A6"
BLOCKS = lambda i, x, y, labels, values, **k: dict(a="blocks", id=i, x=x, y=y, labels=list(labels), values=list(values), **k)   # block graph; each=[words]: column i grows as word i is said
CELL = lambda i, r, c, **k: dict(a="ring", id=i, cell=[r, c], **k)   # ring round one cell of table i (row r of the body, -1 = the header; column c)
# science drawings (engine.js art): an SVG whose parts carry data-p="name" (data-o = transform origin, default centre)
ART = lambda i, svg, x, y, w, **k: dict(a="art", id=i, svg=svg, x=x, y=y, w=w, **k)
PA = lambda i, p, kf, dur=0.6, **k: dict(a="pa", art=i, p=p, kf=kf, dur=dur, **k)          # animate part(s) p; rep=n or "end" (until the scene ends), dir="alternate", stag=s between parts, pt=True: point at it
SHOW = lambda i, p, **k: PA(i, p, [{"opacity": 0, "transform": "scale(.85)"}, {"opacity": 1, "transform": "none"}], k.pop("dur", 0.5), **k)   # parts that SHOW are hidden until then
GLOW = lambda i, p, **k: PA(i, p, [{"filter": "none"}, {"filter": "drop-shadow(0 0 12px #FFB800) drop-shadow(0 0 5px #FFB800) brightness(1.12)"}, {"filter": "none"}], k.pop("dur", 1.2), fill="none", **k)
BEAT = lambda i, p="heart", dur=0.8, s=1.1, **k: PA(i, p, [{"transform": "scale(1)"}, {"transform": f"scale({s})", "offset": 0.25}, {"transform": "scale(1)", "offset": 0.5}, {"transform": "scale(1)"}], dur, fill="none", **k)
FLOW = lambda i, path, n=8, color="#E0483E", lap=4, **k: dict(a="flow", art=i, path=path, n=n, color=color, lap=lap, **k)   # dots going round path; fade=True: each dot goes once along it, start to end
DRAW = lambda i, p, dur=1.2, **k: dict(a="draw", art=i, p=p, dur=dur, **k)                # stroke drawn on (arrows, outlines)
OUT = lambda i, **k: dict(a="fadeout", id=i, **k)   # fade a whole item (an ART) away
HIDE = lambda i, p, **k: PA(i, p, [{"opacity": 0}, {"opacity": 0}], 0.05, fill="both", at=0, nopoint=True, **k)   # keep parts hidden for the whole scene (a later SHOW still brings them in)
