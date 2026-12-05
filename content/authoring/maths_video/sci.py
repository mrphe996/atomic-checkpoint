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

    rx = lambda self, d: self.RX0 + d / self.dmax * (self.RX1 - self.RX0)
    gx = lambda self, t: self.GX0 + t / self.tmax * self.GW
    gy = lambda self, d: self.GY0 - d / self.dmax * self.GH
    lane = lambda self, j: 112 if len(self.S) == 1 else 82 + j * 62

    def vehicle(self, j, x, y, c):
        who = self.S[j].get("who", self.who)
        if who not in ("walker", "car"):   # an emoji animal, turned to face the way it runs
            return f'<g data-p="car{j}"><text x="{-(x - 4)}" y="{y + 8}" font-size="60" text-anchor="end" transform="scale(-1,1)">{who}</text></g>'
        if who == "walker":   # a person walking: head, body, legs
            return (f'<g data-p="car{j}"><circle cx="{x - 22}" cy="{y - 58}" r="13" fill="{c}" {SW}/><path d="M{x - 22} {y - 44} L{x - 22} {y - 12} M{x - 22} {y - 12} L{x - 34} {y + 12} M{x - 22} {y - 12} L{x - 8} {y + 12} M{x - 38} {y - 34} L{x - 6} {y - 30}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>')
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
        rd = lambda d: f"translate({self.rx(d) - self.rx(db):.1f}px,0px)"
        ang = lambda t: f"rotate({(t - tb) / self.tmax * 360:.1f}deg)"
        out = [PA(art, f"car{j}", [{"transform": rd(d0)}, {"transform": rd(d1)}], dur, ease="linear", fill=fill, **k),
               PA(art, f"dot{j}", [{"transform": mv(t0, d0)}, {"transform": mv(t1, d1)}], dur, ease="linear", fill=fill, nopoint=True, **k),
               PA(art, f"seg{j}_{i}", [{"strokeDashoffset": 1}, {"strokeDashoffset": 0}], dur, ease="linear", nopoint=True, **k)]
        if j == 0: out.append(PA(art, "hand", [{"transform": ang(t0)}, {"transform": ang(t1)}], dur, ease="linear", fill=fill, nopoint=True, **k))
        return out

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
