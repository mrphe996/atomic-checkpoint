# -*- coding: utf-8 -*-
"""Shared helpers for the Lower Secondary Science videos (sc7–sc9, spoken by Alice). Format: tools/maths_video/build.py.

Layout (no guide, no burned-in captions): header to y 60, pictures and text in x 40–1240, y 80–700.
Drawings are SVGs built from numbers (graphs, journeys, particles, apparatus), so values, scales and units are exact.
Every part that moves carries data-p and is animated on its own (prim.PA); a data-p element never has a transform attribute.

A unit file sc{stage}_uNN.py defines, per lesson:
  VIDEOS[sec] = [SC(kind, title, S(say, *actions, pause=stop id), …), …]
  QS[sec]     = {stop id: question}   the pause questions, in the order the video asks them (≥ 7: fill in, match, predict/read/explain)
  PRAC[sec]   = [questions]           new Practice (fill in, match, use it in a new situation)
tools/maths_video/sci_apply.py puts QS and PRAC into the lesson once its video is in the video storage."""
from maths_video.prim import *   # T, B, S, SC, ART, PA, SHOW, GLOW, DRAW, FLOW, OUT, HIDE, TABLE, ROW, EMO, TICK, CROSS, FIG …
from maths_video.art_body import svg, label, INK, RED, BLUE, YEL, GREEN, SW
from c_kit import mc, mt, ex, nm, gd

GREY, PALE = "#8A94A6", "#EEF2F8"
B = lambda html, **k: dict(a="text", html=f"<span style='font-size:36px;font-weight:800'>{html}</span>", **k)   # a key sentence (prim's 46 px B is too wide beside a drawing)
GRAPH = lambda x, y, w, xa, ya, series, **k: dict(a="fig", fig=dict(kind="linegraph", x=xa, y=ya, series=series), x=x, y=y, w=w, **k)   # a still line graph (web/figures*.js)
NOTE = lambda html, x, y, w, color="#2F6FEB", **k: dict(a="text", html=(f"<div style='background:#fff;border-radius:22px;padding:16px 24px 16px 26px;border-left:10px solid {color};"
    f"box-shadow:0 5px 0 rgba(27,36,51,.07),0 12px 26px rgba(27,36,51,.10);font-size:32px;line-height:1.32;font-weight:600'>{html}</div>"), x=x, y=y, w=w, **k)   # a soft explanation card (user, 11 Dec: bigger words, friendlier boxes)
ASK = lambda sid, say, html, **k: S(say, pause=sid, do=[PAUSE(html)] + k.pop("do", []), **k)   # a pause question: the card shows while it is asked


# ---------------------------------------------------------------- questions (typed answers are marked by shared/grade-core.js typedOk)
def _flat(xs): return [y for x in xs for y in (x if isinstance(x, list) else [x])]


def fill(id, obj, prompt, accept, hint, reason, mis=None, diff="M", skill="Knowledge", **kw):
    """type a word, value or unit; accept: answers (case and small slips forgiven; a "/regex/" for numbers with units).
    mis: [([wrong answers], feedback)] for a typical wrong answer"""
    q = {"id": id, "type": "short", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "accept": _flat(accept), "hint": hint, "reason": reason}
    if mis: q["mis"] = [[_flat(a), fb] for a, fb in mis]
    q.update(kw); return q


def cloze(id, obj, prompt, text, blanks, hint, reason, mis=None, diff="M", skill="Knowledge", **kw):
    """text with {0}, {1} … gaps; blanks: the accepted answers of each gap"""
    q = {"id": id, "type": "cloze", "prompt": prompt, "diff": diff, "obj": obj, "skill": skill, "text": text, "blanks": [_flat(b) for b in blanks], "hint": hint, "reason": reason}
    if mis: q["mis"] = [[_flat(a), fb] for a, fb in mis]
    q.update(kw); return q


def value(v, *units):
    """[model answer, /regex/] accepting the number v alone or with one of these units (spaces and a trailing full stop allowed);
    the model answer (with the first unit) is what the marker shows and checks"""
    import re
    num = re.escape(str(v)); u = "|".join(re.escape(x).replace("\\ ", "\\s*") for x in units)
    rx = f"/^\\s*{num}\\s*({u})?\\s*\\.?\\s*$/i" if units else f"/^\\s*{num}\\s*\\.?\\s*$/"
    return [f"{v} {units[0]}" if units else str(v), rx]


# ---------------------------------------------------------------- a journey: vehicles on a road above, their distance–time graph below
class Journey:
    """series: [dict(pts=[(t, d), …], name, color)] – one lane on the road and one line on the graph each.
    k: seconds of video per unit of graph time while a vehicle drives (the same for every part, so a faster part looks faster).
    The drawing is 1000 × 690 units: road y 30–160 with a stopwatch on the right, graph below (origin 150, 610)."""
    RX0, RX1, GX0, GY0, GW, GH = 80, 840, 150, 610, 790, 380

    def __init__(self, series, tmax, dmax, tstep, dstep, tlab, dlab, k=0.1, who="car"):
        self.S, self.tmax, self.dmax, self.tstep, self.dstep, self.tlab, self.dlab, self.k, self.who = series, tmax, dmax, tstep, dstep, tlab, dlab, k, who
        self.base = [0] * len(series)
        if len(series) > 2: self.GY0 = Journey.GY0 + 62 * (len(series) - 2)   # a third lane pushes the graph down

    rx = lambda self, d: self.RX0 + d / self.dmax * (self.RX1 - self.RX0)
    gx = lambda self, t: self.GX0 + t / self.tmax * self.GW
    gy = lambda self, d: self.GY0 - d / self.dmax * self.GH
    lane = lambda self, j: 112 if len(self.S) == 1 else 82 + j * 62

    def vehicle(self, j, x, y, c):
        who = self.S[j].get("who", self.who)
        if who not in ("walker", "car"):   # an emoji animal, turned to face the way it runs
            return f'<g data-p="car{j}"><text x="{-(x - 4)}" y="{y + 8}" font-size="60" text-anchor="end" transform="scale(-1,1)">{who}</text></g>'
        if who == "walker":   # a person walking: head, body, legs
            return (f'<g data-p="car{j}"><circle cx="{x - 20}" cy="{y - 42}" r="11" fill="{c}" {SW}/><path d="M{x - 20} {y - 31} L{x - 20} {y - 6} M{x - 20} {y - 6} L{x - 30} {y + 12} M{x - 20} {y - 6} L{x - 8} {y + 12} M{x - 33} {y - 24} L{x - 7} {y - 21}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')
        return (f'<g data-p="car{j}"><rect x="{x - 104}" y="{y - 30}" width="104" height="30" rx="9" fill="{c}" {SW}/>'
                f'<path d="M{x - 84} {y - 30} L{x - 70} {y - 50} L{x - 34} {y - 50} L{x - 20} {y - 30} Z" fill="#DDEBFF" {SW}/>'
                f'<circle cx="{x - 80}" cy="{y + 2}" r="12" fill="{INK}"/><circle cx="{x - 24}" cy="{y + 2}" r="12" fill="{INK}"/></g>')

    def svg(self, done=None, reads=(), marks=False, lines=True, road=True):
        """done[j]: how many parts of series j are already drawn (default: none, the vehicle at the start); reads: [(j, point index)]
        dashed reading lines, hidden until SHOWn as part rd{j}_{i}; marks: letters A, B, C … at the points (parts pt{j}_{i})"""
        done = done or [0] * len(self.S); self.base = list(done); o = []
        if not road: done = [len(x["pts"]) - 1 for x in self.S]; self.base = list(done)   # a still graph: every line drawn, no road
        if road: self.scenery(o)
        # graph axes, grid, scale
        t = 0
        while t <= self.tmax + 1e-9:
            x = self.gx(t); o.append(f'<line x1="{x}" y1="{self.GY0}" x2="{x}" y2="{self.GY0 - self.GH}" stroke="#E3E8F0" stroke-width="2"/>' + label(x, self.GY0 + 36, f"{t:g}", size=28)); t += self.tstep
        d = 0
        while d <= self.dmax + 1e-9:
            y = self.gy(d); o.append(f'<line x1="{self.GX0}" y1="{y}" x2="{self.GX0 + self.GW}" y2="{y}" stroke="#E3E8F0" stroke-width="2"/>' + label(self.GX0 - 14, y + 10, f"{d:g}", size=28, anchor="end")); d += self.dstep
        o.append(f'<path d="M{self.GX0} {self.GY0 - self.GH - 20} L{self.GX0} {self.GY0} L{self.GX0 + self.GW + 20} {self.GY0}" fill="none" stroke="{INK}" stroke-width="5"/>')
        o.append(label(self.GX0 + self.GW / 2, self.GY0 + 76, self.tlab, size=30) + f'<text x="34" y="{self.GY0 - self.GH / 2}" font-size="30" text-anchor="middle" transform="rotate(-90 34 {self.GY0 - self.GH / 2})">{self.dlab}</text>')
        for j, s in enumerate(self.S):
            c, P = s.get("color", BLUE), s["pts"]
            for i in range(len(P) - 1):
                (t0, d0), (t1, d1) = P[i], P[i + 1]; shown = i < done[j] and lines
                o.append(f'<path data-p="seg{j}_{i} seg{j}" d="M{self.gx(t0):.1f} {self.gy(d0):.1f} L{self.gx(t1):.1f} {self.gy(d1):.1f}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="{0 if shown else 1}" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round"/>')
            for (jj, i) in reads:
                if jj != j: continue
                t_, d_ = P[i]; x, y = self.gx(t_), self.gy(d_)
                o.append(f'<g data-p="rd{j}_{i}" style="opacity:0"><path d="M{x} {self.GY0} L{x} {y} L{self.GX0} {y}" fill="none" stroke="{c}" stroke-width="4" stroke-dasharray="10 8"/>'
                         f'<rect x="{self.GX0 + 8}" y="{y - 40}" width="{len(f"{d_:g}") * 17 + 20}" height="34" rx="8" fill="#fff" stroke="{c}" stroke-width="3"/>{label(self.GX0 + 18, y - 13, f"{d_:g}", size=26, anchor="start", fill=c)}</g>')
            if marks:
                for i, (t_, d_) in enumerate(P):
                    o.append(f'<g data-p="pt{j}_{i}" style="opacity:0"><circle cx="{self.gx(t_)}" cy="{self.gy(d_)}" r="9" fill="{c}"/>{label(self.gx(t_) - 4, self.gy(d_) - 18, "ABCDEFGH"[i], size=30)}</g>')
            t0, d0 = P[done[j]]
            if not road: continue
            o.append(f'<circle data-p="dot{j}" cx="{self.gx(t0):.1f}" cy="{self.gy(d0):.1f}" r="12" fill="{c}" stroke="#fff" stroke-width="4"/>')
            y = self.lane(j); o.append(self.vehicle(j, self.rx(d0), y, c))
        return svg(1000, self.GY0 + 80, "".join(o)) if road else f'<svg viewBox="0 {self.GY0 - self.GH - 40} 1000 {self.GH + 120}" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'

    def scenery(self, o):
        """the road with distance marks, and a stopwatch"""
        o.append(f'<rect x="40" y="30" width="840" height="{70 + 62 * (len(self.S) - 1) + 60}" rx="16" fill="{PALE}"/>')
        for j in range(len(self.S)):
            y = self.lane(j); o.append(f'<line x1="{self.RX0 - 10}" y1="{y + 16}" x2="{self.RX1 + 20}" y2="{y + 16}" stroke="{GREY}" stroke-width="5" stroke-dasharray="18 12"/>')
        top = 30 + 70 + 62 * (len(self.S) - 1) + 60
        d = 0
        while d <= self.dmax + 1e-9:
            o.append(f'<line x1="{self.rx(d)}" y1="{top - 14}" x2="{self.rx(d)}" y2="{top}" stroke="{INK}" stroke-width="3"/>'); d += self.dstep
        # stopwatch: the hand turns once while the graph's time axis is crossed
        o.append(f'<circle cx="935" cy="95" r="50" fill="#fff" {SW}/><rect x="925" y="34" width="20" height="14" rx="3" fill="{INK}"/>'
                 + "".join(f'<line x1="{935 + 40 * __import__("math").sin(a * 0.5236)}" y1="{95 - 40 * __import__("math").cos(a * 0.5236)}" x2="{935 + 46 * __import__("math").sin(a * 0.5236)}" y2="{95 - 46 * __import__("math").cos(a * 0.5236)}" stroke="{INK}" stroke-width="3"/>' for a in range(12))
                 + f'<g data-p="hand" data-o="50% 100%"><line x1="935" y1="95" x2="935" y2="57" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g><circle cx="935" cy="95" r="6" fill="{INK}"/>')

    def drive(self, art, j, i, **k):
        """series j goes from point i to point i+1: the vehicle along the road, the dot along the graph and the line drawn behind it,
        all at the same steady rate (k seconds per unit of time), while the stopwatch hand turns"""
        P, b = self.S[j]["pts"], self.base[j]
        (t0, d0), (t1, d1), (tb, db) = P[i], P[i + 1], P[b]
        dur = max(0.4, (t1 - t0) * self.k); fill = "both" if i == b else "forwards"
        mv = lambda t, d: f"translate({self.gx(t) - self.gx(tb):.1f}px,{self.gy(d) - self.gy(db):.1f}px)"
        rd = lambda d: self.move(d, db)
        ang = lambda t: f"rotate({(t - tb) / self.tmax * 360:.1f}deg)"
        out = [PA(art, f"car{j}", [{"transform": rd(d0)}, {"transform": rd(d1)}], dur, ease="linear", fill=fill, **k),
               PA(art, f"dot{j}", [{"transform": mv(t0, d0)}, {"transform": mv(t1, d1)}], dur, ease="linear", fill=fill, nopoint=True, **k),
               PA(art, f"seg{j}_{i}", [{"strokeDashoffset": 1}, {"strokeDashoffset": 0}], dur, ease="linear", nopoint=True, **k)]
        if j == 0: out.append(PA(art, "hand", [{"transform": ang(t0)}, {"transform": ang(t1)}], dur, ease="linear", fill=fill, nopoint=True, **k))
        return out

    def move(self, d, db):
        """how the vehicle has moved from its drawn place (value db) when the value is d"""
        return f"translate({self.rx(d) - self.rx(db):.1f}px,0px)"

    def time(self, j, i):
        """video seconds that drive(…, j, i) lasts"""
        P = self.S[j]["pts"]; return max(0.4, (P[i + 1][0] - P[i][0]) * self.k)


# ---------------------------------------------------------------- particles: syringes, brakes, Brownian motion, particle size
import random as _r


def syringe(kind, push=0.5):
    """a sealed syringe lying flat (600 × 170): kind air / water / sand. Parts: plg (the plunger), a0 … (air particles).
    squash(art, kind) pushes the plunger: air shrinks to `push` of its length, water and sand do not move."""
    o = [f'<rect x="56" y="40" width="400" height="84" rx="10" fill="#fff" {SW}/><rect x="40" y="58" width="22" height="48" rx="6" fill="{INK}"/>']
    if kind == "air":
        _r.seed(3)
        for i in range(9):
            x, y = 80 + i * 40 + _r.randint(-8, 8), 60 + _r.randint(0, 44)
            o.append(f'<circle data-p="a{i}" cx="{x}" cy="{y}" r="11" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>')
    elif kind == "water":
        o += [f'<circle cx="{76 + c * 26 + (r % 2) * 13}" cy="{56 + r * 24}" r="12" fill="{BLUE}" stroke="{INK}" stroke-width="2"/>' for r in range(3) for c in range(14)]
    else:
        _r.seed(5)
        o += [f'<path d="M{x - 11} {y} L{x - 3} {y - 11} L{x + 10} {y - 6} L{x + 9} {y + 8} L{x - 4} {y + 11} Z" fill="#D9A857" stroke="{INK}" stroke-width="2"/>' for r in range(3) for c in range(14) for x, y in [(76 + c * 26 + (r % 2) * 10, 58 + r * 24 + _r.randint(-2, 2))]]
    o.append(f'<g data-p="plg"><rect x="438" y="46" width="16" height="72" rx="4" fill="{GREY}" {SW}/><rect x="452" y="74" width="120" height="16" fill="{GREY}" {SW}/><rect x="566" y="46" width="16" height="72" rx="4" fill="{GREY}" {SW}/></g>')
    o.append(label(300, 160, kind, size=30))
    return svg(600, 170, "".join(o))


def squash(art, kind, push=0.5, dur=2.0, **k):
    if kind != "air":   # the plunger only shakes: there is no space to squash
        return [PA(art, "plg", [{"transform": "translateX(0)"}, {"transform": "translateX(-5px)"}, {"transform": "translateX(0)"}], 0.25, rep=4, **k)]
    _r.seed(3); xs = [80 + i * 40 + _r.randint(-8, 8) for i in range(9)]; _r.seed(3)
    end = 62 + (438 - 62) * push
    out = [PA(art, "plg", [{"transform": "translateX(0)"}, {"transform": f"translateX({end - 438:.0f}px)"}], dur, **k)]
    for i, x in enumerate(xs):
        nx = 62 + (x - 62) * (end - 62) / (438 - 62)
        out.append(PA(art, f"a{i}", [{"transform": "translateX(0)"}, {"transform": f"translateX({nx - x:.0f}px)"}], dur, **k))
    return out


def brakes(bubble=False):
    """car brakes (900 × 300): pedal → liquid in a pipe → brake pad on the wheel. Parts: pedal, mp (piston at the pedal), bp (piston and pad), bub (an air bubble)."""
    o = [f'<path d="M190 120 L790 120 L790 180 L190 180 Z" fill="#CFE6FB" {SW}/>',
         f'<g data-p="mp"><rect x="150" y="124" width="46" height="52" rx="6" fill="{GREY}" {SW}/></g>',
         f'<g data-p="pedal" data-o="50% 100%"><rect x="70" y="40" width="24" height="200" rx="10" fill="{INK}"/><rect x="40" y="30" width="80" height="26" rx="8" fill="{INK}"/><rect x="94" y="140" width="60" height="20" fill="{INK}"/></g>',
         f'<circle cx="860" cy="150" r="110" fill="#fff" {SW}/><circle cx="860" cy="150" r="34" fill="{GREY}" {SW}/>',
         f'<g data-p="bp"><rect x="786" y="124" width="30" height="52" rx="6" fill="{GREY}" {SW}/><rect x="812" y="104" width="12" height="92" rx="4" fill="{RED}" {SW}/></g>',
         label(470, 230, "brake liquid", size=30), label(80, 290, "pedal", size=30), label(860, 290, "wheel", size=30)]
    if bubble: o.append(f'<g data-p="bub"><ellipse cx="480" cy="150" rx="70" ry="24" fill="#fff" stroke="{INK}" stroke-width="3"/>{label(480, 160, "air", size=26)}</g>')
    return svg(980, 300, "".join(o))


def press(art, bubble=False, dur=1.4, **k):
    out = [PA(art, "pedal", [{"transform": "rotate(0deg)"}, {"transform": "rotate(14deg)"}], dur, **k),
           PA(art, "mp", [{"transform": "translateX(0)"}, {"transform": "translateX(40px)"}], dur, **k),
           PA(art, "bp", [{"transform": "translateX(0)"}, {"transform": f"translateX({4 if bubble else 30}px)"}], dur, **k)]
    if bubble: out.append(PA(art, "bub", [{"transform": "scaleX(1)"}, {"transform": "scaleX(.45)"}], dur, **k))
    return out


def brownian():
    """a pollen grain in water (520 × 400) with fast, small water particles: grain = part grain, w0 … = paths for FLOW"""
    _r.seed(11)
    o = [f'<rect x="10" y="10" width="500" height="380" rx="20" fill="#EAF4FD" {SW}/>', f'<g data-p="grain"><circle cx="260" cy="200" r="54" fill="#F2C14E" {SW}/>' + label(260, 210, "pollen", size=24) + '</g>']
    for i in range(8):
        pts = [(_r.randint(40, 480), _r.randint(40, 360)) for _ in range(4)]
        o.append(f'<path data-p="w{i}" d="M{pts[0][0]} {pts[0][1]} ' + " ".join(f"L{x} {y}" for x, y in pts[1:]) + ' Z" fill="none"/>')
    return svg(520, 400, "".join(o))


def jitter(art, p="grain", dur=6, **k):
    _r.seed(4); kf = [{"transform": "translate(0px,0px)"}] + [{"transform": f"translate({_r.randint(-16, 16)}px,{_r.randint(-14, 14)}px)"} for _ in range(14)] + [{"transform": "translate(0px,0px)"}]
    return [PA(art, p, kf, dur, ease="linear", **k)] + [FLOW(art, f"w{i}", n=2, color=BLUE, lap=1.2 + i % 3 * 0.25, r=7, **k) for i in range(8)]


def same_size():
    """liquid water and steam side by side (760 × 330): the particles are the same size, only further apart. Parts: ringL, ringG (rings round one particle)"""
    _r.seed(8)
    liq = [(60 + c * 42 + (r % 2) * 18, 130 + r * 38) for r in range(4) for c in range(7)]
    gas = [(430 + _r.randint(0, 270), 40 + _r.randint(0, 230)) for _ in range(7)]
    o = [f'<rect x="20" y="20" width="330" height="280" rx="16" fill="#fff" {SW}/><rect x="400" y="20" width="330" height="280" rx="16" fill="#fff" {SW}/>']
    o += [f'<circle cx="{x}" cy="{y}" r="17" fill="{BLUE}" stroke="{INK}" stroke-width="3"/>' for x, y in liq + gas]
    o += [f'<circle data-p="ringL" cx="{liq[9][0]}" cy="{liq[9][1]}" r="26" fill="none" stroke="{RED}" stroke-width="5" style="opacity:0"/>',
          f'<circle data-p="ringG" cx="{gas[2][0]}" cy="{gas[2][1]}" r="26" fill="none" stroke="{RED}" stroke-width="5" style="opacity:0"/>',
          label(185, 328, "liquid water", size=28), label(565, 328, "steam (gas)", size=28)]
    return svg(760, 340, "".join(o))


# ---------------------------------------------------------------- rate of reaction: flasks with gas syringes above a volume–time graph
class Rate(Journey):
    """series: [dict(pts=[(t, volume), …], name, color, solid="powder"/"lumps")]: one flask + gas syringe per row, above the graph.
    drive(art, j, i) moves syringe j's plunger out as the gas is made, while its line is drawn and bubbles rise (same API as Journey).
    Drawing: 1000 × 730, apparatus rows y 10–270, graph origin (150, 650)."""
    GY0, GH, PL = 650, 320, 300   # PL: how far a plunger moves for the graph's full volume

    def rx(self, v): return 214 + v / self.dmax * self.PL
    def lane(self, j): return 20 + j * 128

    def drive(self, art, j, i, **k):
        out = Journey.drive(self, art, j, i, **k); dv = self.S[j]["pts"][i + 1][1] - self.S[j]["pts"][i][1]
        return out + ([FLOW(art, f"b{j}_{n}", n=1, color="#fff", lap=0.8 + n * 0.15, r=6, fade=True, **dict(k, rep=max(1, round(dv / 3)))) for n in range(3)] if dv > 0 else [])

    def scenery(self, o):
        for j, s in enumerate(self.S):
            y, c = self.lane(j), s.get("color", BLUE)
            o.append(f'<path d="M80 {y} L80 {y + 30} L40 {y + 108} L160 {y + 108} L120 {y + 30} L120 {y}" fill="#fff" {SW}/><path d="M56 {y + 72} L144 {y + 72} L156 {y + 104} L44 {y + 104} Z" fill="#CFE6FB"/>')
            if s.get("solid") == "powder": o += [f'<circle cx="{62 + n * 8}" cy="{y + 100 - (n % 3) * 3}" r="4" fill="#E9E9E9" stroke="{INK}" stroke-width="1.5"/>' for n in range(10)]
            else: o.append(f'<rect x="84" y="{y + 84}" width="32" height="18" rx="4" fill="#E9E9E9" {SW}/>')
            o += [f'<path data-p="b{j}_{n}" d="M{88 + n * 12} {y + 98} L{90 + n * 12} {y + 74}" fill="none"/>' for n in range(3)]
            o.append(f'<path d="M100 {y} L100 {y - 8} L200 {y - 8} L200 {y + 30}" fill="none" stroke="{INK}" stroke-width="5"/><rect x="196" y="{y + 18}" width="{self.PL + 40}" height="40" rx="6" fill="#fff" {SW}/>')
            o += [f'<line x1="{self.rx(v)}" y1="{y + 18}" x2="{self.rx(v)}" y2="{y + 30}" stroke="{INK}" stroke-width="2"/>' for v in range(0, int(self.dmax) + 1, int(self.dstep))]
            o.append(label(20, y + 78, s.get("name", "")[:1], size=40, fill=c))   # the run's letter beside its flask (the moving plunger needs the space on the right)
        o.append(f'<circle cx="920" cy="120" r="50" fill="#fff" {SW}/><g data-p="hand" data-o="50% 100%"><line x1="920" y1="120" x2="920" y2="80" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g><circle cx="920" cy="120" r="6" fill="{INK}"/>')

    def vehicle(self, j, x, y, c):
        return f'<g data-p="car{j}"><rect x="{x - 8}" y="{y + 20}" width="10" height="36" fill="{c}" rx="2"/><rect x="{x}" y="{y + 33}" width="{self.PL + 60}" height="10" fill="{GREY}"/><rect x="{x + self.PL + 56}" y="{y + 22}" width="10" height="32" rx="3" fill="{GREY}"/></g>'


def surface():
    """one lump beside the same amount cut into 16 small pieces (900 × 330): the exposed edges are parts edgeL / edgeR, acid particles fly on paths aL*, aR*"""
    _r.seed(2)
    o = [f'<rect x="20" y="20" width="400" height="290" rx="16" fill="#EAF4FD"/><rect x="480" y="20" width="400" height="290" rx="16" fill="#EAF4FD"/>',
         f'<rect x="140" y="85" width="160" height="160" fill="#E9E9E9" {SW}/><rect data-p="edgeL" x="140" y="85" width="160" height="160" fill="none" stroke="{RED}" stroke-width="7" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>']
    for r in range(4):
        for c in range(4):
            x, y = 540 + c * 75, 50 + r * 62
            o.append(f'<rect x="{x}" y="{y}" width="40" height="40" fill="#E9E9E9" {SW}/><rect data-p="edgeR" x="{x}" y="{y}" width="40" height="40" fill="none" stroke="{RED}" stroke-width="5" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>')
    for side, x0 in (("L", 30), ("R", 490)):
        for i in range(5):
            pts = [(x0 + _r.randint(10, 370), _r.randint(35, 295)) for _ in range(3)]
            o.append(f'<path data-p="a{side}{i}" d="M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]} L{pts[2][0]} {pts[2][1]} Z" fill="none"/>')
    o += [label(220, 300, "one lump", size=26), label(680, 300, "the same lump in 16 pieces", size=26)]
    return svg(900, 330, "".join(o))


def outline(art, p, dur=1.5, **k):
    return PA(art, p, [{"strokeDashoffset": 1}, {"strokeDashoffset": 0}], dur, stag=0.05, **k)


def two_boxes(left, right, nl=6, nr=6, lapl=3.0, lapr=1.0):
    """two particle boxes (900 × 320) to compare: particles fly on paths pL*, pR* (animate with buzz)"""
    _r.seed(6)
    o = [f'<rect x="20" y="20" width="400" height="260" rx="16" fill="#fff" {SW}/><rect x="480" y="20" width="400" height="260" rx="16" fill="#fff" {SW}/>']
    for side, x0, n in (("L", 30, nl), ("R", 490, nr)):
        for i in range(n):
            pts = [(x0 + _r.randint(20, 360), _r.randint(40, 260)) for _ in range(3)]
            o.append(f'<path data-p="p{side}{i}" d="M{pts[0][0]} {pts[0][1]} L{pts[1][0]} {pts[1][1]} L{pts[2][0]} {pts[2][1]} Z" fill="none"/>')
    o += [label(220, 315, left, size=28), label(680, 315, right, size=28)]
    return svg(900, 330, "".join(o))


def buzz(art, nl, nr, lapl, lapr, colors=(BLUE, RED), **k):
    return [FLOW(art, f"pL{i}", n=1, color=colors[0], lap=lapl + i % 3 * 0.2, r=12, rep="end", **k) for i in range(nl)] + \
           [FLOW(art, f"pR{i}", n=1, color=colors[1], lap=lapr + i % 3 * 0.1, r=12, rep="end", **k) for i in range(nr)]


def gates():
    """a trolley on a track through two light gates 1 m apart (1000 × 300). Parts: tro (the trolley), beam1, beam2 (light beams), hand (stopwatch hand)"""
    o = [f'<rect x="20" y="210" width="900" height="16" rx="6" fill="{GREY}"/>']
    for i, x in enumerate((300, 700)):
        o.append(f'<rect x="{x - 12}" y="60" width="24" height="150" rx="6" fill="{INK}"/><rect x="{x + 40}" y="60" width="24" height="150" rx="6" fill="{INK}"/>'
                 f'<line data-p="beam{i + 1}" x1="{x + 12}" y1="150" x2="{x + 40}" y2="150" stroke="{RED}" stroke-width="8" style="opacity:.35"/>' + label(x + 26, 50, f"gate {i + 1}", size=26))
    o.append(f'<path d="M314 250 L714 250" stroke="{INK}" stroke-width="3" marker-end="url(#gm)" marker-start="url(#gm)"/><defs><marker id="gm" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 Z" fill="{INK}"/></marker></defs>' + label(514, 285, "1 m", size=28))
    o.append(f'<g data-p="tro"><rect x="60" y="150" width="140" height="50" rx="8" fill="{BLUE}" {SW}/><rect x="186" y="140" width="14" height="30" fill="{YEL}" {SW}/><circle cx="90" cy="205" r="12" fill="{INK}"/><circle cx="170" cy="205" r="12" fill="{INK}"/></g>')
    o.append(f'<circle cx="900" cy="90" r="50" fill="#fff" {SW}/><g data-p="hand" data-o="50% 100%"><line x1="900" y1="90" x2="900" y2="52" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g><circle cx="900" cy="90" r="6" fill="{INK}"/>')
    return svg(1000, 300, "".join(o))


def roll(art, dur=3.0, **k):
    """the trolley runs through both gates at a steady speed; each beam flashes as the front of the trolley cuts it"""
    out = [PA(art, "tro", [{"transform": "translateX(0)"}, {"transform": "translateX(640px)"}], dur, ease="linear", **k)]
    at = k.pop("at", 0.15); k.pop("on", None)
    for i, x in enumerate((312, 712)):
        t = at + dur * (x - 200) / 640
        out.append(PA(art, f"beam{i + 1}", [{"opacity": .35}, {"opacity": 1}, {"opacity": 1}], 0.5, at=t, fill="forwards", **k))
    return out


# ---------------------------------------------------------------- forces: arrows on a crate, tug of war, falling cones, beams that balance
def _arrow(x1, y1, x2, y2, c, w, p=None, hidden=False, txt=None, tx=None, ty=None):
    import math
    a = math.atan2(y2 - y1, x2 - x1); hx, hy = x2 - 22 * math.cos(a), y2 - 22 * math.sin(a); n = (-math.sin(a) * 13, math.cos(a) * 13)
    body = (f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{hx:.0f}" y2="{hy:.0f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2:.0f} {y2:.0f} L{hx + n[0]:.0f} {hy + n[1]:.0f} L{hx - n[0]:.0f} {hy - n[1]:.0f} Z" fill="{c}"/>' + (label(tx, ty, txt, size=28, fill=c) if txt else ""))
    return f'<g{f" data-p={chr(34)}{p}{chr(34)}" if p else ""}{" style=" + chr(34) + "opacity:0" + chr(34) if hidden else ""}>{body}</g>'


def crate(forces, scale=2.0, res=None, thing="crate"):
    """a box (or a lorry) with force arrows (1000 × 360); forces: [(direction "left"/"right"/"up"/"down", newtons, label, part)];
    arrow length = newtons × scale; parts start hidden (SHOW them). res: (direction, newtons, label) drawn as part `res` (hidden)"""
    cx, cy = 500, 180; o = []
    if thing == "blank": pass
    else: o.append(f'<rect x="{cx - 90}" y="{cy - 70}" width="180" height="140" rx="10" fill="#D9A857" {SW}/>' if thing == "crate" else
             f'<g><rect x="{cx - 120}" y="{cy - 60}" width="170" height="100" rx="8" fill="{BLUE}" {SW}/><rect x="{cx + 50}" y="{cy - 30}" width="70" height="70" rx="8" fill="#9FC1F5" {SW}/><circle cx="{cx - 80}" cy="{cy + 48}" r="18" fill="{INK}"/><circle cx="{cx + 80}" cy="{cy + 48}" r="18" fill="{INK}"/></g>')
    off = {"right": (1, 0), "left": (-1, 0), "up": (0, -1), "down": (0, 1)}; cnt = {}
    for d, n, txt, p in forces:
        k = cnt[d] = cnt.get(d, 0) + 1; dx, dy = off[d]; L = n * scale
        edge = 128 if thing == "lorry" else 100
        sx, sy = cx + dx * (edge if dx else 0) + (0 if dx else (k - 1) * 50 - 25 * (sum(1 for f in forces if f[0] == d) - 1)), cy + dy * (80 if dy else 0) + (0 if dy else (k - 1) * 70 - 35 * (sum(1 for f in forces if f[0] == d) - 1))
        ex, ey = sx + dx * L, sy + dy * L
        o.append(_arrow(sx, sy, ex, ey, RED if d in ("left", "up") else BLUE, 10, p, True, txt, (sx + ex) / 2 + (0 if dx else 90 * (1 if d == "down" else -1) * 0), (sy + ey) / 2 - 18 if dx else (ey + (30 if d == "down" else -14))))
    if res:
        d, n, txt = res; dx = off[d][0]; L = n * scale
        o.append(_arrow(cx - dx * L / 2, 330, cx + dx * L / 2, 330, GREEN, 12, "res", True, txt, cx, 300))
    return svg(1000, 360, "".join(o))


def tug():
    """a tug of war (1000 × 300): rope with a centre flag; parts team (both teams and the rope, moved together), aL, aR (pull arrows)"""
    people = lambda x0, flip: "".join(f'<g><circle cx="{x0 + i * 70}" cy="120" r="16" fill="{GREEN if flip else BLUE}" {SW}/><path d="M{x0 + i * 70} 136 L{x0 + i * 70 + (10 if flip else -10)} 190 M{x0 + i * 70 + (10 if flip else -10)} 190 L{x0 + i * 70 - 8} 240 M{x0 + i * 70 + (10 if flip else -10)} 190 L{x0 + i * 70 + 30} 240" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>' for i in range(3))
    o = [f'<line x1="0" y1="250" x2="1000" y2="250" stroke="{GREY}" stroke-width="4"/><line x1="500" y1="40" x2="500" y2="260" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/>',
         f'<g data-p="team"><line x1="100" y1="160" x2="900" y2="160" stroke="#B07A3B" stroke-width="10"/><path d="M500 160 L500 110 L530 122 L500 134" fill="{RED}" {SW}/>{people(110, False)}{people(750, True)}</g>',
         _arrow(260, 60, 80, 60, BLUE, 10, "aL", True), _arrow(740, 60, 920, 60, GREEN, 10, "aR", True)]
    return svg(1000, 300, "".join(o))


def cones():
    """two paper cones of the same mass dropped together (700 × 520): parts c1 (narrow), c2 (wide), d1, d2 (air resistance arrows)"""
    o = [f'<line x1="0" y1="500" x2="700" y2="500" stroke="{INK}" stroke-width="5"/>',
         f'<g data-p="c1"><path d="M180 40 L150 100 L210 100 Z" fill="#F5C26B" {SW}/>' + _arrow(180, 140, 180, 104, RED, 7, "d1", True) + '</g>',
         f'<g data-p="c2"><path d="M500 40 L420 100 L580 100 Z" fill="#9FC1F5" {SW}/>' + _arrow(500, 170, 500, 104, RED, 9, "d2", True) + '</g>',
         label(180, 30, "narrow", size=28), label(500, 30, "wide", size=28)]
    return svg(700, 520, "".join(o))


def drop(art, **k):
    """both cones fall 380 units: the narrow one in 1.4 s, the wide one in 2.6 s (it reaches a lower terminal speed)"""
    return [PA(art, "c1", [{"transform": "translateY(0)"}, {"transform": "translateY(390px)"}], 1.4, ease="cubic-bezier(.4,0,.8,.8)", **k),
            PA(art, "c2", [{"transform": "translateY(0)"}, {"transform": "translateY(390px)"}], 2.6, ease="cubic-bezier(.35,0,.6,.6)", **k)]


def beam(left=(), right=(), units="cm", length=60, unit_px=12, step=10):
    """a ruler or seesaw on a pivot (1000 × 340): left/right = [(label, distance)] masses sitting on it; the beam and its loads are part beam
    (turn it with tip); tick marks every 10 units"""
    cx, y = 500, 170; half = length / 2 * unit_px
    o = [f'<path d="M{cx} {y + 8} L{cx - 40} {y + 90} L{cx + 40} {y + 90} Z" fill="{GREY}" {SW}/>', f'<g data-p="beam" data-o="50% 50%">',
         f'<rect x="{cx - half}" y="{y - 210}" width="{2 * half}" height="420" fill="none"/>',   # makes the pivot the centre of the turning part
         f'<rect x="{cx - half}" y="{y - 8}" width="{2 * half}" height="16" rx="4" fill="#F6E3A1" {SW}/>']
    ticks = [round(i * step, 6) for i in range(int(length / 2 / step + 1e-9) + 1)]
    for d in ticks:
        for s in (-1, 1):
            o.append(f'<line x1="{cx + s * d * unit_px}" y1="{y - 8}" x2="{cx + s * d * unit_px}" y2="{y + 8}" stroke="{INK}" stroke-width="2"/>')
    for side, loads in ((-1, left), (1, right)):
        for i, (txt, d) in enumerate(loads):
            x = cx + side * d * unit_px
            bw = max(52, 15 * len(txt) + 14)
            o.append(f'<rect x="{x - bw / 2}" y="{y - 10 - 52 * (i + 1)}" width="{bw}" height="50" rx="6" fill="{RED if side < 0 else BLUE}" {SW}/>' + label(x, y - 28 - 52 * i, txt, size=24, fill="#fff"))
    o.append('</g>' + "".join(label(cx + s * d * unit_px, y + 120, f"{d:g} {units}", size=24) for d in ticks[1:] for s in (-1, 1)))
    return f'<svg viewBox="0 -40 1000 380" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


def tip(art, deg, dur=0.8, **k):
    """turn the beam: + = clockwise (right side down)"""
    return PA(art, "beam", [{"transform": "rotate(0deg)"}, {"transform": f"rotate({deg}deg)"}], dur, ease="cubic-bezier(.3,1.4,.5,1)", **k)


def door():
    """a door seen from above (1000 × 520): hinge on the left at y 300; part door turns about the hinge (keep the swing within −20°);
    p1 / p2 = push arrows near the hinge / at the handle"""
    o = [f'<rect x="60" y="280" width="40" height="40" fill="{GREY}"/><rect x="900" y="280" width="40" height="40" fill="{GREY}"/>',
         f'<g data-p="door" data-o="0% 50%"><rect x="100" y="292" width="800" height="16" fill="#C8925A" {SW}/><circle cx="860" cy="300" r="12" fill="{YEL}" {SW}/></g>',
         f'<circle cx="100" cy="300" r="10" fill="{INK}"/>' + label(100, 360, "hinge (pivot)", size=26) + label(920, 360, "handle", size=26),
         _arrow(220, 470, 220, 320, RED, 10, "p1", True, "push near the hinge", 260, 505), _arrow(820, 470, 820, 320, GREEN, 10, "p2", True, "push at the handle", 760, 505)]
    return svg(1000, 520, "".join(o))


def swing(art, deg, dur=1.5, **k):
    return PA(art, "door", [{"transform": "rotate(0deg)"}, {"transform": f"rotate({deg}deg)"}], dur, **k)


# ---------------------------------------------------------------- conservation and energy: atoms rearranging, a flask on a balance, an energy hill
def atoms_h2o():
    """2H₂ + O₂ → 2H₂O (1000 × 330): atoms are parts h1–h4, o1, o2 drawn as the reactants; rearrange() moves them into two water molecules"""
    H, Oc = "#FFFFFF", RED
    pos = {"h1": (120, 150), "h2": (170, 150), "h3": (120, 250), "h4": (170, 250), "o1": (330, 200), "o2": (392, 200)}
    o = [label(145, 70, "2H₂", size=32), label(360, 70, "O₂", size=32), label(500, 210, "→", size=60), label(800, 70, "2H₂O", size=32), label(260, 205, "+", size=44)]
    for k, (x, y) in pos.items():
        r = 26 if k[0] == "h" else 34
        o.append(f'<g data-p="{k}"><circle cx="{x}" cy="{y}" r="{r}" fill="{H if k[0] == "h" else Oc}" {SW}/>{label(x, y + 9, k[0].upper(), size=26, fill=INK if k[0] == "h" else "#fff")}</g>')
    o.append(label(250, 340, "4 H, 2 O", size=28, p="cL") + label(900, 340, "4 H, 2 O", size=28, p="cR"))
    return svg(1000, 360, "".join(o))


def rearrange(art, dur=2.0, **k):
    to = {"h1": (690, 125), "h2": (770, 125), "o1": (730, 165), "h3": (690, 225), "h4": (770, 225), "o2": (730, 265)}
    fr = {"h1": (120, 150), "h2": (170, 150), "h3": (120, 250), "h4": (170, 250), "o1": (330, 200), "o2": (392, 200)}
    return [PA(art, p, [{"transform": "translate(0px,0px)"}, {"transform": f"translate({to[p][0] - fr[p][0]}px,{to[p][1] - fr[p][1]}px)"}], dur, stag=0, **k) for p in to]


def flask_balance(sealed=True, readings=("100.0 g", "100.0 g")):
    """a conical flask on a top-pan balance (600 × 420); the display shows readings[0], part `r1` (hidden) shows readings[1] over it;
    bubbles rise on paths g0–g2; with sealed=False gas escapes on paths e0–e2 out of the top"""
    o = [f'<rect x="120" y="330" width="360" height="60" rx="10" fill="{GREY}" {SW}/><rect x="230" y="345" width="140" height="34" rx="6" fill="#0E2A1E"/>',
         f'<text x="300" y="371" font-size="26" text-anchor="middle" style="fill:#7CF29A">{readings[0]}</text>',
         f'<g data-p="r1" style="opacity:0"><rect x="230" y="345" width="140" height="34" rx="6" fill="#0E2A1E"/><text x="300" y="371" font-size="26" text-anchor="middle" style="fill:#7CF29A">{readings[1]}</text></g>',
         f'<path d="M270 120 L270 170 L200 320 L400 320 L330 170 L330 120" fill="#fff" {SW}/><path d="M228 260 L372 260 L394 316 L206 316 Z" fill="#CFE6FB"/>']
    o += [f'<path data-p="g{i}" d="M{260 + i * 40} 310 L{262 + i * 40} 265" fill="none"/>' for i in range(3)]
    if sealed: o.append(f'<rect x="262" y="104" width="76" height="22" rx="4" fill="{INK}"/>' + label(300, 90, "sealed", size=26))
    else: o += [f'<path data-p="e{i}" d="M{285 + i * 15} 250 L{280 + i * 15} 110 L{250 + i * 50} 20" fill="none"/>' for i in range(3)] + [label(300, 90, "open", size=26)]
    return svg(600, 400, "".join(o))


def fizzle(art, sealed=True, at=0.2, dur=6, **k):
    out = [FLOW(art, f"g{i}", n=2, color="#fff", lap=0.9, r=6, fade=True, rep=max(1, round(dur / 0.9)), at=at, **k) for i in range(3)]
    if not sealed: out += [FLOW(art, f"e{i}", n=2, color="#9BB7D4", lap=1.6, r=7, fade=True, rep=max(1, round(dur / 1.6)), at=at + 0.4, **k) for i in range(3)]
    return out + [SHOW(art, "r1", at=at + dur * 0.8, dur=0.4)]


def ehill():
    """an energy profile (900 × 420): reactants, a hump (activation energy), products lower down. Paths: run (a particle that makes it over), back (one that rolls back)"""
    o = [f'<path d="M60 40 L60 380 L860 380" fill="none" stroke="{INK}" stroke-width="5"/>', f'<text x="34" y="210" font-size="26" text-anchor="middle" transform="rotate(-90 34 210)">energy</text>',
         f'<path d="M80 260 L240 260 C330 260 340 90 430 90 C520 90 540 320 640 320 L840 320" fill="none" stroke="{BLUE}" stroke-width="7"/>',
         f'<path data-p="run" d="M100 248 L240 248 C330 248 340 78 430 78 C520 78 540 308 640 308 L820 308" fill="none"/>',
         f'<path data-p="back" d="M100 248 L240 248 C300 248 310 160 330 150 C310 160 300 248 240 248 L120 248" fill="none"/>',
         f'<g data-p="ea" style="opacity:0"><line x1="430" y1="260" x2="430" y2="96" stroke="{RED}" stroke-width="4" stroke-dasharray="10 8"/><line x1="240" y1="260" x2="440" y2="260" stroke="{RED}" stroke-width="3" stroke-dasharray="8 8"/>{label(650, 150, "activation energy", size=28, fill=RED)}</g>',
         label(150, 300, "reactants", size=26), label(740, 360, "products", size=26)]
    return svg(900, 420, "".join(o))



class Heat(Journey):
    """a heating (or cooling) curve: a beaker on a flame with a thermometer above the temperature–time graph.
    series: [dict(pts=[(time, temperature), …])]; drive() raises the thermometer while the line is drawn.
    tmin: the lowest temperature on the axis (it can be below zero)."""
    def __init__(self, pts, tmax, tmin, ttop, tstep, dstep, tlab="time (minutes)", dlab="temperature (°C)", k=0.5, color=RED):
        Journey.__init__(self, [dict(pts=[(t, v - tmin) for t, v in pts], color=color)], tmax, ttop - tmin, tstep, dstep, tlab, dlab, k=k)
        self.tmin, self.GH = tmin, 300   # shorter graph: the beaker and flame sit above it

    def svg(self, done=None, reads=(), marks=False, lines=True, road=True):
        out = Journey.svg(self, done, reads, marks, lines, road)
        # the axis labels show real temperatures: shift the numbers by tmin
        import re
        def fix(m):
            v = float(m.group(2)) + self.tmin
            return f'{m.group(1)}{v:g}</text>'
        return re.sub(r'(<text\s+x="136"[^>]*text-anchor="end"[^>]*>)(-?[\d.]+)</text>', fix, out)

    def scenery(self, o):
        lv = lambda v: 210 - v / self.dmax * 170   # thermometer level for a value on the shifted scale
        o.append(f'<path d="M80 60 L80 200 Q80 220 100 220 L240 220 Q260 220 260 200 L260 60" fill="#EAF4FD" {SW}/><rect x="82" y="170" width="176" height="48" fill="#CFE6FB"/><g data-p="ice"><rect x="100" y="168" width="44" height="44" rx="6" fill="#F4FBFF" stroke="#7FB6E0" stroke-width="3"/><rect x="152" y="172" width="44" height="44" rx="6" fill="#F4FBFF" stroke="#7FB6E0" stroke-width="3"/><rect x="204" y="166" width="44" height="44" rx="6" fill="#F4FBFF" stroke="#7FB6E0" stroke-width="3"/><rect x="126" y="124" width="44" height="44" rx="6" fill="#F4FBFF" stroke="#7FB6E0" stroke-width="3"/><rect x="180" y="128" width="44" height="44" rx="6" fill="#F4FBFF" stroke="#7FB6E0" stroke-width="3"/></g>')
        o.append(f'<path d="M150 260 C175 240 172 228 170 222 C182 236 190 244 186 262 Z" fill="#FF9A2E"/>')
        o.append(f'<defs><clipPath id="tube"><rect x="336" y="30" width="20" height="190" rx="10"/><circle cx="346" cy="225" r="18"/></clipPath></defs>'
                 f'<rect x="336" y="30" width="20" height="190" rx="10" fill="#fff" {SW}/><g clip-path="url(#tube)"><rect data-p="car0" x="336" y="{lv(self.S[0]["pts"][self.base[0]][1]):.0f}" width="20" height="400" fill="{RED}"/><circle cx="346" cy="225" r="18" fill="{RED}"/></g>'
                 f'<circle cx="346" cy="225" r="18" fill="none" {SW}/>')
        o.append(f'<circle cx="935" cy="95" r="50" fill="#fff" {SW}/><g data-p="hand" data-o="50% 100%"><line x1="935" y1="95" x2="935" y2="57" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g><circle cx="935" cy="95" r="6" fill="{INK}"/>')

    def vehicle(self, j, x, y, c): return ""

    def move(self, d, db):
        return f"translateY({-(d - db) / self.dmax * 170:.1f}px)"


# ---------------------------------------------------------------- atoms and molecules in a box (elements, compounds, mixtures)
ACOL = {"H": "#FFFFFF", "O": "#E5484D", "N": "#3E7BFA", "C": "#3A3F4A", "He": "#F5D76E", "Ar": "#B48CF2", "Ne": "#FF9A6A", "Fe": "#9AA3AF", "Cu": "#D9844A",
        "Na": "#C9D1DC", "Cl": "#5CC46A", "S": "#F2C94C", "P": "#F29D4C", "Mg": "#DDE3EA", "Zn": "#B8C4D0"}
MOL = {**{e: [(0, 0, e)] for e in ("Na", "Cl", "C", "O", "H", "N", "P")}, "He": [(0, 0, "He")], "Ar": [(0, 0, "Ar")], "Ne": [(0, 0, "Ne")], "Fe": [(0, 0, "Fe")], "Cu": [(0, 0, "Cu")], "Zn": [(0, 0, "Zn")], "S": [(0, 0, "S")], "Mg": [(0, 0, "Mg")],
       "O2": [(-15, 0, "O"), (15, 0, "O")], "N2": [(-15, 0, "N"), (15, 0, "N")], "H2": [(-10, 0, "H"), (10, 0, "H")], "Cl2": [(-15, 0, "Cl"), (15, 0, "Cl")],
       "P4": [(-14, -14, "P"), (14, -14, "P"), (-14, 14, "P"), (14, 14, "P")],
       "S8": [(round(24 * __import__("math").cos(a * 0.785)), round(24 * __import__("math").sin(a * 0.785)), "S") for a in range(8)],
       "H2O": [(0, -4, "O"), (-22, 14, "H"), (22, 14, "H")], "CO2": [(-30, 0, "O"), (0, 0, "C"), (30, 0, "O")], "CO": [(-15, 0, "C"), (15, 0, "O")],
       "NaCl": [(-16, 0, "Na"), (16, 0, "Cl")], "FeS": [(-16, 0, "Fe"), (16, 0, "S")], "MgO": [(-16, 0, "Mg"), (16, 0, "O")]}


def _atom(x, y, e, r=16):
    r = 11 if e == "H" else (9 if r < 16 else r)
    t = label(x, y + 6, e, size=15, fill="#fff" if e in ("C", "O", "N") else INK) if r >= 14 else ""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ACOL[e]}" stroke="{INK}" stroke-width="2.5"/>{t}'


def mbox(kinds, n=6, w=320, h=260, lattice=False, title=None, seed=3):
    """a box of particles: kinds is a list of MOL names, used in turn for n particles. lattice=True packs single atoms in rows (a solid).
    Each particle is part `m` (SHOW(art, "m", stag=…) brings them in one by one); title goes under the box."""
    import random
    rnd = random.Random(seed); o = [f'<rect x="6" y="6" width="{w - 12}" height="{h - 12}" rx="14" fill="#fff" {SW}/>']
    if lattice:
        cols, rows = (w - 40) // 36, (h - 40) // 36
        for i in range(rows):
            for j in range(cols):
                e = MOL[kinds[(i + j) % len(kinds)]][0][2]
                o.append(f'<g data-p="m">{_atom(38 + j * 36, 38 + i * 36, e)}</g>')
    else:
        cols = 3 if n > 4 else 2; rows = (n + cols - 1) // cols
        for i in range(n):
            cx = (i % cols + 0.5) * (w - 40) / cols + 20 + rnd.randint(-14, 14); cy = (i // cols + 0.5) * (h - 40) / rows + 20 + rnd.randint(-12, 12)
            small = kinds[i % len(kinds)] == "S8"
            o.append('<g data-p="m">' + "".join(_atom(cx + dx, cy + dy, e, 8 if small else 16) for dx, dy, e in MOL[kinds[i % len(kinds)]]) + "</g>")
    if title: o.append(label(w / 2, h + 34, title, size=26))
    return svg(w, h + (48 if title else 0), "".join(o))


# ---------------------------------------------------------------- the first four periods of the Periodic Table
PT = [["H"] + [""] * 16 + ["He"], ["Li", "Be"] + [""] * 10 + ["B", "C", "N", "O", "F", "Ne"], ["Na", "Mg"] + [""] * 10 + ["Al", "Si", "P", "S", "Cl", "Ar"],
      ["K", "Ca", "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn", "Ga", "Ge", "As", "Se", "Br", "Kr"]]
NONMETAL = {"H", "He", "B", "C", "N", "O", "F", "Ne", "Si", "P", "S", "Cl", "Ar", "As", "Se", "Br", "Kr"}


def ptable(gap=None):
    """periods 1–4 (1160 × 330). Hidden parts: mz (metals coloured), nz (non-metals coloured), stair (the metal / non-metal line),
    g1 / g18 (outline of a group), p3 (outline of period 3), c_<symbol> (a ring round one element). gap: a symbol drawn as '?' (part gapq; part gapv shows it)"""
    s, x0, y0 = 58, 70, 50; X = lambda j: x0 + j * s; Y = lambda i: y0 + i * s
    o = [label(X(j) + s / 2, y0 - 14, str(j + 1), size=20, fill=GREY) for j in range(18)] + [label(x0 - 26, Y(i) + s / 2 + 8, str(i + 1), size=20, fill=GREY) for i in range(4)]
    cells, mz, nz, rings = [], [], [], []
    for i, row in enumerate(PT):
        for j, e in enumerate(row):
            if not e: continue
            r = f'<rect x="{X(j) + 2}" y="{Y(i) + 2}" width="{s - 4}" height="{s - 4}" rx="6"'
            cells.append(f'{r} fill="#fff" stroke="{INK}" stroke-width="2"/>')
            (nz if e in NONMETAL else mz).append(f'{r} fill="{"#CFE6FB" if e in NONMETAL else "#F7D9A8"}" stroke="{INK}" stroke-width="2"/>')
            t = "?" if e == gap else e
            cells.append(label(X(j) + s / 2, Y(i) + s / 2 + 9, t, size=24))
            rings.append(f'<g data-p="c_{e}" style="opacity:0"><rect x="{X(j) - 2}" y="{Y(i) - 2}" width="{s + 4}" height="{s + 4}" rx="9" fill="none" stroke="{RED}" stroke-width="6"/></g>')
    o += [f'<g data-p="mz" style="opacity:0">{"".join(mz)}</g>', f'<g data-p="nz" style="opacity:0">{"".join(nz)}</g>']
    o.insert(len(o) - 2, "".join(cells[0::2]))
    o.append("".join(cells[1::2]))
    stair = f'M{X(12)} {Y(1) - 8} L{X(12)} {Y(2)} L{X(13)} {Y(2)} L{X(13)} {Y(3)} L{X(14)} {Y(3)} L{X(14)} {Y(4) + 8}'
    o.append(f'<path data-p="stair" style="opacity:0" d="{stair}" fill="none" stroke="{RED}" stroke-width="7" stroke-linejoin="round"/>')
    o.append(f'<g data-p="g1" style="opacity:0"><rect x="{X(0) - 3}" y="{Y(0) - 3}" width="{s + 6}" height="{4 * s + 6}" rx="10" fill="none" stroke="{GREEN}" stroke-width="6"/></g>')
    o.append(f'<g data-p="g18" style="opacity:0"><rect x="{X(17) - 3}" y="{Y(0) - 3}" width="{s + 6}" height="{4 * s + 6}" rx="10" fill="none" stroke="{GREEN}" stroke-width="6"/></g>')
    o.append(f'<g data-p="p3" style="opacity:0"><rect x="{X(0) - 3}" y="{Y(2) - 3}" width="{18 * s + 6}" height="{s + 6}" rx="10" fill="none" stroke="{BLUE}" stroke-width="6"/></g>')
    o += rings
    return svg(1160, 300, "".join(o))


def layers(alloy=False, metal="Cu", other="Zn"):
    """metal atoms in rows (420 × 300); the top two rows are part `top` (slide them with slide()). alloy=True puts bigger atoms of another
    element among them, so the rows are no longer smooth. A push arrow is part `push` (hidden)."""
    o = ['<rect x="4" y="4" width="412" height="292" rx="14" fill="#fff" stroke="#1B2433" stroke-width="4"/>']
    big = {(1, 2), (1, 6), (2, 4)} if alloy else set()
    rows = []
    for i in range(5):
        g = []
        for j in range(9):
            x, y = 50 + j * 40, 66 + i * 40
            g.append(_atom(x, y, other, 26) if (i, j) in big else f'<circle cx="{x}" cy="{y}" r="19" fill="{ACOL[metal]}" stroke="{INK}" stroke-width="2.5"/>')
        rows.append("".join(g))
    o.append(f'<g data-p="top">{rows[0]}{rows[1]}</g>' + "".join(rows[2:]))
    o.append(f'<g data-p="push" style="opacity:0"><path d="M-70 86 L-10 86" stroke="{RED}" stroke-width="10" stroke-linecap="round"/><path d="M-14 72 L6 86 L-14 100 Z" fill="{RED}"/></g>')
    return f'<svg viewBox="-80 0 500 300" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


def slide(art, alloy=False, **k):
    """push the top rows: in a pure metal they slide one atom along; in an alloy the bigger atoms jam them"""
    f = [{"transform": "translateX(0px)"}, {"transform": "translateX(4px)"}, {"transform": "translateX(9px)"}, {"transform": "translateX(6px)"}] if alloy else [{"transform": "translateX(0px)"}, {"transform": "translateX(40px)"}]
    return [SHOW(art, "push", **k), PA(art, "top", f, 1.6, fill="forwards", ease="ease-in-out", nopoint=True, **{**k, "at": k.get("at", 0) + 0.4} if "at" in k else k)]


# ---------------------------------------------------------------- pressure: soft ground, water jets, diffusion
def soft_ground(narrow="600 N", wide="600 N", nl="small area", wl="large area"):
    """two loads of the same weight on soft ground (900 × 330): a narrow one (part `n`) and a wide one (part `w`); sink them with sinkin()"""
    o = [f'<rect x="20" y="230" width="860" height="90" rx="10" fill="#C9A36A"/>',
         f'<g data-p="n"><rect x="215" y="100" width="40" height="130" rx="4" fill="{RED}" {SW}/>{label(235, 85, narrow, size=26)}</g>',
         f'<g data-p="w"><rect x="560" y="170" width="240" height="60" rx="6" fill="{BLUE}" {SW}/>{label(680, 155, wide, size=26)}</g>',
         f'<rect x="20" y="230" width="860" height="90" rx="10" fill="#C9A36A" opacity=".55"/>',   # the ground in front hides what has sunk
         label(235, 300, nl, size=24, fill="#fff"), label(680, 300, wl, size=24, fill="#fff")]
    return svg(900, 330, "".join(o))


def sinkin(art, p, depth, dur=1.5, **k):
    return PA(art, p, [{"transform": "translateY(0px)"}, {"transform": f"translateY({depth}px)"}], dur, fill="forwards", ease="ease-out", **k)


def jets():
    """a tall bottle of water with three holes (600 × 420); water spurts along paths j0 (top) … j2 (bottom), further from lower holes"""
    o = [f'<rect x="80" y="40" width="140" height="340" rx="18" fill="#DDEFFB" {SW}/><rect x="86" y="80" width="128" height="294" fill="#9ED3F2"/>']
    for i, (y, reach) in enumerate(((150, 120), (240, 230), (330, 360))):
        o.append(f'<circle cx="220" cy="{y}" r="7" fill="{INK}"/>')
        o.append(f'<path data-p="j{i}" d="M224 {y} Q{224 + reach * 0.55} {y - 6} {224 + reach} 400" fill="none"/>')
        o.append(f'<path data-p="s{i}" style="opacity:0" d="M224 {y} Q{224 + reach * 0.55} {y - 6} {224 + reach} 400" fill="none" stroke="#3E9BE0" stroke-width="7" stroke-linecap="round"/>')
    o.append(f'<line x1="20" y1="402" x2="600" y2="402" stroke="{INK}" stroke-width="4"/>')
    return svg(600, 420, "".join(o))


def spurt(art, **k):
    from maths_video.prim import FLOW
    return [SHOW(art, f"s{i}", **k) for i in range(3)] + [FLOW(art, f"j{i}", n=4, color="#3E9BE0", lap=1.2, r=6, rep="end", nopoint=True, **k) for i in range(3)]


def two_beakers(left="cold water", right="hot water", n=24):
    """two beakers with a drop of dye in the middle (900 × 360): dye dots dL0…, dR0… start at the centre; spread them with spread()"""
    o = [f'<path d="M40 40 L40 300 Q40 320 60 320 L380 320 Q400 320 400 300 L400 40" fill="#EAF4FD" {SW}/><path d="M500 40 L500 300 Q500 320 520 320 L840 320 Q860 320 860 300 L860 40" fill="#EAF4FD" {SW}/>']
    for side, cx in (("L", 220), ("R", 680)):
        for i in range(n):
            o.append(f'<circle data-p="d{side}{i}" cx="{cx + (i % 5 - 2) * 6}" cy="{180 + (i // 5 - 2) * 6}" r="8" fill="#B23A8E"/>')
    o += [label(220, 350, left, size=26), label(680, 350, right, size=26)]
    return svg(900, 360, "".join(o))


def spread(art, side, frac=1.0, dur=6.0, n=24, seed=4, **k):
    """dye dots move out at random; frac = how far they get (1 = the whole beaker)"""
    import random
    rnd = random.Random(seed); out = []
    for i in range(n):
        dx, dy = rnd.uniform(-150, 150) * frac, rnd.uniform(-120, 120) * frac
        out.append(PA(art, f"d{side}{i}", [{"transform": "translate(0px,0px)"}, {"transform": f"translate({dx:.0f}px,{dy:.0f}px)"}], dur, fill="forwards", ease="ease-out", nopoint=True, **k))
    return out


def ring_tube():
    """a long glass tube (1000 × 220): ammonia wool on the left, hydrogen chloride wool on the right; gas dots travel on paths gA (left, fast)
    and gH (right, slow); the white ring (part `ring`, hidden) forms 60 % of the way along, nearer the right"""
    o = [f'<rect x="60" y="70" width="880" height="70" rx="35" fill="#F3F8FD" {SW}/>',
         f'<rect x="70" y="80" width="60" height="50" rx="20" fill="#fff" stroke="{BLUE}" stroke-width="4"/><rect x="870" y="80" width="60" height="50" rx="20" fill="#fff" stroke="{GREEN}" stroke-width="4"/>',
         label(100, 50, "ammonia", size=26, fill=BLUE), label(900, 50, "hydrogen chloride", size=26, fill=GREEN),
         f'<path data-p="gA" d="M135 105 L640 105" fill="none"/><path data-p="gH" d="M865 105 L650 105" fill="none"/>',
         f'<g data-p="ring" style="opacity:0"><rect x="630" y="72" width="30" height="66" rx="8" fill="#fff" stroke="{INK}" stroke-width="3"/>{label(645, 190, "white ring", size=26)}</g>']
    return svg(1000, 220, "".join(o))


# ---------------------------------------------------------------- density: measuring cylinder, floating, layers; rust tubes
def cylinder(before=45, after=57, top=60, thing="stone"):
    """a measuring cylinder (500 × 420) holding `before` cm³ of water; drop() lowers the object (part `obj`) in and raises the water to `after`
    (part `rise`, hidden). Scale 0–top cm³ every 5."""
    y0, y1 = 380, 60; Y = lambda v: y0 - v / top * (y0 - y1)
    o = [f'<rect x="150" y="{y1 - 10}" width="140" height="{y0 - y1 + 20}" rx="10" fill="#F3F8FD" {SW}/>',
         f'<rect x="156" y="{Y(before):.0f}" width="128" height="{y0 - Y(before) + 4:.0f}" fill="#9ED3F2"/>',
         f'<g data-p="rise" style="opacity:0"><rect x="156" y="{Y(after):.0f}" width="128" height="{Y(before) - Y(after):.0f}" fill="#9ED3F2"/></g>']
    for v in range(0, top + 1, 5):
        w = 30 if v % 10 == 0 else 16
        o.append(f'<line x1="290" y1="{Y(v):.0f}" x2="{290 - w}" y2="{Y(v):.0f}" stroke="{INK}" stroke-width="2"/>' + (label(320, Y(v) + 8, str(v), size=20, anchor="start") if v % 10 == 0 else ""))
    o.append(label(370, 30, "cm³", size=22))
    o.append(f'<g data-p="obj"><path d="M195 -40 L245 -45 L258 -10 L230 8 L190 -5 Z" fill="#8A8F99" {SW}/></g>' if thing == "stone" else f'<g data-p="obj"><text x="220" y="0" font-size="50" text-anchor="middle">{thing}</text></g>')
    return f'<svg viewBox="0 -60 500 480" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


def drop_in(art, depth=360, **k):
    return [PA(art, "obj", [{"transform": "translateY(0px)"}, {"transform": f"translateY({depth}px)"}], 1.2, fill="forwards", ease="ease-in", **k), SHOW(art, "rise", **{**k, "at": k.get("at", 0) + 1.0} if "at" in k else k)]


def two_glasses(left="tap water", right="very salty water", obj="🥚"):
    """two glasses of water (900 × 380); the object in each is part oL / oR, drawn at the top, moved with PA (sink: down, float: stays near top)"""
    o = []
    for side, x in (("L", 120), ("R", 560)):
        o.append(f'<path d="M{x} 40 L{x + 20} 340 Q{x + 22} 356 {x + 40} 356 L{x + 200} 356 Q{x + 218} 356 {x + 220} 340 L{x + 240} 40" fill="#EAF4FD" {SW}/><rect x="{x + 14}" y="90" width="212" height="260" fill="#BFE3F7" opacity=".7"/>')
        o.append(f'<g data-p="o{side}"><text x="{x + 120}" y="112" font-size="64" text-anchor="middle">{obj}</text></g>')
    o += [label(240, 378, left, size=26), label(680, 378, right, size=26)]
    return svg(900, 390, "".join(o))


def layers_jar():
    """a jar (420 × 420) with honey, water and oil layers (parts l0 bottom … l2 top, hidden; SHOW them in turn) and things that settle (parts t0–t2, hidden)"""
    o = [f'<path d="M90 40 L90 380 Q90 400 110 400 L310 400 Q330 400 330 380 L330 40" fill="#FBFDFF" {SW}/>',
         f'<g data-p="l0" style="opacity:0"><rect x="94" y="300" width="232" height="96" fill="#E7A733"/>{label(380, 355, "honey 1.4", size=22, anchor="start")}</g>',
         f'<g data-p="l1" style="opacity:0"><rect x="94" y="200" width="232" height="100" fill="#9ED3F2"/>{label(380, 255, "water 1.0", size=22, anchor="start")}</g>',
         f'<g data-p="l2" style="opacity:0"><rect x="94" y="110" width="232" height="90" fill="#F5E28A"/>{label(380, 160, "oil 0.92", size=22, anchor="start")}</g>']
    return f'<svg viewBox="0 0 560 420" xmlns="http://www.w3.org/2000/svg">{"".join(o)}</svg>'


def rust_tubes():
    """three test tubes with an iron nail each (900 × 360): A air + water, B dry air (drying agent), C boiled water under oil.
    Rust on each nail is part r0, r1, r2 (hidden)."""
    o = []
    for i, (x, lab, water, oil, dry) in enumerate(((100, "A: air + water", True, False, False), (400, "B: air, no water", False, False, True), (700, "C: water, no air", True, True, False))):
        o.append(f'<path d="M{x} 30 L{x} 290 Q{x} 330 {x + 40} 330 Q{x + 80} 330 {x + 80} 290 L{x + 80} 30" fill="#F7FAFD" {SW}/>')
        if water: o.append(f'<path d="M{x + 4} {170 if not oil else 120} L{x + 76} {170 if not oil else 120} L{x + 76} 290 Q{x + 76} 326 {x + 40} 326 Q{x + 4} 326 {x + 4} 290 Z" fill="#BFE3F7"/>')
        if oil: o.append(f'<rect x="{x + 4}" y="96" width="72" height="24" fill="#F5E28A"/>')
        if dry: o.append("".join(f'<circle cx="{x + 18 + (j % 4) * 15}" cy="{300 + (j // 4) * 10}" r="6" fill="#fff" stroke="{INK}" stroke-width="1.5"/>' for j in range(8)))
        o.append(f'<rect x="{x + 36}" y="60" width="9" height="220" rx="3" fill="#7B828C"/><rect x="{x + 28}" y="56" width="25" height="10" rx="3" fill="#7B828C"/>')
        o.append(f'<g data-p="r{i}" style="opacity:0">' + "".join(f'<circle cx="{x + 40 + (j % 2) * 6 - 3}" cy="{110 + j * 22}" r="7" fill="#B5541B"/>' for j in range(8)) + '</g>')
        o.append(label(x + 40, 360, lab, size=22))
    return svg(900, 375, "".join(o))


# ---------------------------------------------------------------- light: mirror, glass block, prism, colours
import math as _m
LIGHT = "#F2B705"


def mirror(i=35, L=260):
    """a plane mirror (900 × 420) with its normal (dashed, part `nrm`), an incident ray (part `inc`) and the reflected ray (part `ref`),
    angle labels (parts `ai`, `ar`, hidden). Draw the rays with DRAW."""
    cx, cy = 450, 360; a = _m.radians(i)
    ix, iy = cx - L * _m.sin(a), cy - L * _m.cos(a); rx, ry = cx + L * _m.sin(a), cy - L * _m.cos(a)
    o = [f'<rect x="150" y="{cy}" width="600" height="14" fill="#BFD7EA" {SW}/>' + "".join(f'<line x1="{x}" y1="{cy + 14}" x2="{x - 14}" y2="{cy + 30}" stroke="{INK}" stroke-width="2"/>' for x in range(170, 750, 24)),
         f'<line data-p="nrm" x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 300}" stroke="{GREY}" stroke-width="4" stroke-dasharray="12 10"/>',
         f'<path data-p="inc" d="M{ix:.0f} {iy:.0f} L{cx} {cy}" stroke="{LIGHT}" stroke-width="8" fill="none" marker-end="url(#ah)"/>',
         f'<path data-p="ref" d="M{cx} {cy} L{rx:.0f} {ry:.0f}" stroke="{LIGHT}" stroke-width="8" fill="none" marker-end="url(#ah)"/>',
         f'<defs><marker id="ah" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{LIGHT}"/></marker></defs>',
         f'<g data-p="ai" style="opacity:0"><path d="M{cx} {cy - 90} A90 90 0 0 0 {cx - 90 * _m.sin(a):.0f} {cy - 90 * _m.cos(a):.0f}" fill="none" stroke="{RED}" stroke-width="4"/>{label(cx - 70, cy - 110, f"{i}°", size=26, fill=RED)}</g>',
         f'<g data-p="ar" style="opacity:0"><path d="M{cx} {cy - 90} A90 90 0 0 1 {cx + 90 * _m.sin(a):.0f} {cy - 90 * _m.cos(a):.0f}" fill="none" stroke="{BLUE}" stroke-width="4"/>{label(cx + 70, cy - 110, f"{i}°", size=26, fill=BLUE)}</g>',
         label(cx, cy - 310, "normal", size=24, fill=GREY)]
    return svg(900, 420, "".join(o))


def block(i=50, n=1.5):
    """a glass block (900 × 460) with a ray entering at angle i from the normal: parts in (air ray), mid (inside, bent towards the normal),
    out (leaving, parallel to in), n1 / n2 (normals). Draw rays with DRAW in turn."""
    top, bot, x0 = 150, 330, 450; a = _m.radians(i); b = _m.asin(_m.sin(a) / n)
    sx, sy = x0 - 160 * _m.tan(a) * 0.8, top - 160 * 0.8
    mx = x0 + (bot - top) * _m.tan(b); ex, ey = mx + 160 * _m.tan(a) * 0.8, bot + 160 * 0.8
    o = [f'<rect x="200" y="{top}" width="500" height="{bot - top}" fill="#DDEFFB" opacity=".8" {SW}/>' + label(650, top + 40, "glass", size=24),
         f'<line data-p="n1" x1="{x0}" y1="{top - 110}" x2="{x0}" y2="{top + 110}" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/>',
         f'<line data-p="n2" x1="{mx:.0f}" y1="{bot - 110}" x2="{mx:.0f}" y2="{bot + 110}" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/>',
         f'<path data-p="in" d="M{sx:.0f} {sy:.0f} L{x0} {top}" stroke="{LIGHT}" stroke-width="8" fill="none"/>',
         f'<path data-p="mid" d="M{x0} {top} L{mx:.0f} {bot}" stroke="{LIGHT}" stroke-width="8" fill="none"/>',
         f'<path data-p="out" d="M{mx:.0f} {bot} L{ex:.0f} {ey:.0f}" stroke="{LIGHT}" stroke-width="8" fill="none"/>',
         label(260, 110, "air", size=24), label(260, 440, "air", size=24)]
    return svg(900, 470, "".join(o))


SPEC = ["#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA"]


def prism():
    """a prism (900 × 420): white ray in (part `w`), the spectrum fan out (parts c0 red … c6 violet), labels (part `lab`, hidden)"""
    o = [f'<path d="M380 340 L520 340 L450 90 Z" fill="#E8F3FB" {SW}/>', f'<path data-p="w" d="M80 250 L430 210" stroke="#fff" stroke-width="10" fill="none" style="filter:drop-shadow(0 0 3px #888)"/>']
    for k, c in enumerate(SPEC):
        o.append(f'<path data-p="c{k}" d="M430 210 L492 {222 + k * 4} L860 {150 + k * 30}" stroke="{c}" stroke-width="9" fill="none"/>')
    o.append('<g data-p="lab" style="opacity:0">' + label(870, 158, "red", size=20, anchor="start") + label(870, 338, "violet", size=20, anchor="start") + '</g>')
    return svg(960, 420, "".join(o))


def rgb():
    """additive mixing (700 × 460) on black: circles r, g, b (parts, hidden) blend with mix-blend-mode screen"""
    o = ['<rect x="0" y="0" width="700" height="460" rx="20" fill="#111"/>',
         '<g style="isolation:isolate">'
         '<circle data-p="r" style="opacity:0;mix-blend-mode:screen" cx="280" cy="180" r="130" fill="#FF0000"/>'
         '<circle data-p="g" style="opacity:0;mix-blend-mode:screen" cx="420" cy="180" r="130" fill="#00FF00"/>'
         '<circle data-p="b" style="opacity:0;mix-blend-mode:screen" cx="350" cy="300" r="130" fill="#0000FF"/></g>']
    return svg(700, 460, "".join(o))


def lit(light="white"):
    """a white card, a red apple and a green leaf (900 × 300) as they look in white light; part `dim` (hidden) shows them under `light`
    (red or blue light only: what is not reflected looks black)"""
    look = {"white": ("#FFFFFF", "#E53935", "#43A047"), "red": ("#F05040", "#E53935", "#151515"), "blue": ("#3B6FE0", "#151515", "#151515")}
    def row(cols, p=None, hidden=False):
        card, apple, leaf = cols
        g = (f'<rect x="80" y="70" width="180" height="140" rx="10" fill="{card}" {SW}/>'
             f'<circle cx="450" cy="150" r="80" fill="{apple}" {SW}/><path d="M450 70 q10 -30 30 -36" stroke="{INK}" stroke-width="5" fill="none"/>'
             f'<path d="M640 200 Q700 40 820 70 Q790 200 640 200 Z" fill="{leaf}" {SW}/>')
        return f'<g data-p="{p}" style="opacity:0">{g}</g>' if hidden else g
    o = [f'<rect x="0" y="0" width="900" height="300" rx="16" fill="#FAFAF7"/>', row(look["white"])]
    if light != "white": o.append(f'<g data-p="dim" style="opacity:0"><rect x="0" y="0" width="900" height="300" rx="16" fill="#2A0A0A" opacity="{.75 if light == "red" else 0}"/><rect x="0" y="0" width="900" height="300" rx="16" fill="#0A0A2A" opacity="{.75 if light == "blue" else 0}"/>{row(look[light])}</g>')
    o += [label(170, 330, "white card", size=24), label(450, 330, "red apple", size=24), label(730, 330, "green leaf", size=24)]
    return svg(900, 345, "".join(o))


def cards():
    """a candle, three cards with holes in a line and an eye (1000 × 300). Light ray part `ray` (draw it); part `c1` is the middle card
    (move it with PA); part `stop` is the short ray that ends at the moved card (hidden)"""
    o = [f'<text x="90" y="190" font-size="80" text-anchor="middle">🕯️</text>', f'<text x="930" y="185" font-size="70" text-anchor="middle">👁️</text>',
         f'<path data-p="ray" d="M120 150 L880 150" stroke="{LIGHT}" stroke-width="6" fill="none"/>',
         f'<path data-p="stop" style="opacity:0" d="M120 150 L500 150" stroke="{LIGHT}" stroke-width="6" fill="none"/>']
    for k, x in enumerate((300, 500, 700)):
        o.append(f'<g data-p="c{k}"><rect x="{x - 12}" y="40" width="24" height="230" rx="4" fill="#C9D1DC" {SW}/><circle cx="{x}" cy="150" r="9" fill="#FFFDF5" stroke="{INK}" stroke-width="2"/></g>')
    return svg(1000, 300, "".join(o))
