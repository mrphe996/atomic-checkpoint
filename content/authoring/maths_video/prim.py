# -*- coding: utf-8 -*-
"""Shared helpers for the primary (Stage 1–6) maths video scripts. Layout: header to y 60, the guide in the bottom-right corner
(x > 1000, y > 540) and the subtitle bar along the bottom (y > 630): keep pictures in x 60–980, y 140–600."""
T = lambda html, **k: dict(a="text", html=html, **k)
B = lambda html, **k: dict(a="big", html=html, **k)
MATH = lambda html, **k: dict(a="math", html=html, **k)
F = lambda a, b: f"<span class='fr'>$$\\tfrac{{{a}}}{{{b}}}$$</span>"   # an inline fraction, a little larger than KaTeX's text size
BAR = lambda n, k, y, **o: dict(a="bar", n=n, k=k, x=o.pop("x", 300), y=y, w=o.pop("w", 600), h=o.pop("h", 66), **o)
EMO = lambda e, x, y, size=90, **k: dict(a="emoji", html=e, x=x, y=y, size=size, **k)
PAUSE = lambda html: dict(a="pausecard", html=html, at=0.2)
TICK = lambda i, **k: dict(a="tick", id=i, **k)
CROSS = lambda i, **k: dict(a="cross", id=i, **k)
HL = lambda i, **k: dict(a="hl", id=i, **k)
TABLE = lambda head, rows, i, **k: dict(a="table", head=head, rows=rows, id=i, **k)
ROW = lambda i, n, **k: dict(a="row", id=i, i=n, **k)
NL = lambda i, lo, hi, **k: dict(a="nl", id=i, min=lo, max=hi, x0=k.pop("x0", 100), x1=k.pop("x1", 940), y=k.pop("y", 470), **k)
DOT = lambda nl, v, **k: dict(a="dot", nl=nl, v=v, **k)
JUMP = lambda nl, a, b, **k: dict(a="jump", nl=nl, to=b, **{"from": a}, **k)
S = lambda say, *do, **k: dict(dict(say=say, do=list(do)), **k)   # one spoken step and what appears while it is said
SC = lambda kind, title, *steps: dict(kind=kind, title=title, steps=list(steps))
GREEN, RED, BLUE = "#1F9D61", "#E0483E", "#2F6FEB"
SOLID = lambda kind, x, y, w=220, **k: dict(a="fig", fig=dict(kind="solid", solid=kind), x=x, y=y, w=w, **k)
CELLS = lambda cols, rows, x, y, size=50, cells=None, **k: dict(a="grid", cols=cols, rows=rows, x=x, y=y, size=size, cells=cells, **k)
TALLY = lambda n: "".join("<span class='tg'>||||</span>" for _ in range(n // 5)) + "|" * (n % 5)   # tally marks: every fifth crosses the four before it
CLOCK = lambda h, m, x, y, w=540, **k: dict(a="fig", fig=dict(kind="clock", h=h, m=m), x=x, y=y, w=w, **k)   # the clock face sits in the middle of a 3:2 box
