# -*- coding: utf-8 -*-
"""Moving drawings about digestion, teeth and diet (Science Stage 5 Unit 4). Same rules as art_body.py."""
from maths_video.art_body import svg, label, INK, RED, BLUE, SKIN, YEL, GREEN, SW

GUT = "M150 40 L150 120 L150 190 C110 200 110 260 160 270 C220 280 250 250 240 210 C235 190 200 190 190 205"  # mouth → oesophagus → stomach
SMALL = "M190 290 C120 300 120 330 180 335 C250 340 250 360 180 365 C110 370 110 395 180 400 C250 405 250 425 180 430"


def gut():
    """head outline, oesophagus, stomach, coiled small intestine, large intestine frame; labels l0–l5 (SHOW them),
    pFood: the food's journey; pN*: nutrients leaving the small intestine into a blood vessel"""
    names = (("mouth", 40), ("oesophagus", 120), ("stomach", 230), ("small intestine", 360), ("large intestine", 300), ("waste out", 470))
    labs = "".join(f'<g data-p="l{i}">{label(300, y + 8, t, size=20, anchor="start")}<path d="M296 {y} L{x} {y}" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/></g>'
                   for i, ((t, y), x) in enumerate(zip(names, (180, 156, 236, 236, 266, 166))))
    nut = "".join(f'<path data-p="pN{i}" d="M{x} {y} L{x + 6} {y - 4} L286 {y - 10}" fill="none"/>' for i, (x, y) in enumerate(((236, 345), (236, 375), (236, 410))))
    return svg(480, 500, f'''
      <circle cx="150" cy="40" r="34" fill="{SKIN}" {SW}/><path d="M136 52 Q150 62 164 52" fill="none" stroke="{INK}" stroke-width="3"/>
      <path d="M150 74 L150 190" stroke="#F2B8A0" stroke-width="16" stroke-linecap="round"/><path d="M150 74 L150 190" stroke="{INK}" stroke-width="2" fill="none"/>
      <g data-p="stomach" data-o="50% 50%"><path d="M150 186 C100 196 100 266 160 276 C226 286 256 250 244 206 C236 180 196 184 186 202 C176 214 160 196 150 186 Z" fill="#F7A9A0" {SW}/></g>
      <path d="M150 280 L150 450 L270 450 L270 280 Z" fill="none" stroke="#C98B6B" stroke-width="16" stroke-linejoin="round"/>
      <path d="{SMALL}" fill="none" stroke="#F4C7A1" stroke-width="16" stroke-linecap="round"/><path d="{SMALL}" fill="none" stroke="{INK}" stroke-width="2"/>
      <path d="M286 300 L286 440" stroke="{RED}" stroke-width="10" stroke-linecap="round"/>
      <path data-p="pFood" d="{GUT} L190 290 C120 300 120 330 180 335 C250 340 250 360 180 365 C110 370 110 395 180 400 C250 405 250 425 180 430 L150 450 L150 490" fill="none"/>
      {nut}{labs}''')


def journey(art_id, lap=9, **k):
    from maths_video.prim import FLOW
    return FLOW(art_id, "pFood", n=1, color="#C8742E", lap=lap, fade=True, r=11, rep=1, nopoint=True, **k)


def absorb(art_id, **k):
    from maths_video.prim import FLOW
    return [FLOW(art_id, f"pN{i}", n=2, color=YEL, lap=1.6, fade=True, rep="end", r=7, nopoint=True, **k) for i in range(3)]


def teeth():
    """a lower jaw seen from above: incisors (inc), canines (can), molars (mol), each with its label (lI, lC, lM)"""
    inc = "".join(f'<rect x="{x}" y="70" width="26" height="34" rx="6" fill="#fff" {SW}/>' for x in (178, 208, 238, 268))
    can = "".join(f'<path d="M{x} 112 L{x + 14} 78 L{x + 28} 112 Z" fill="#fff" {SW}/>' for x in (140, 302))
    mol = "".join(f'<rect x="{x}" y="{y}" width="40" height="36" rx="10" fill="#fff" {SW}/><path d="M{x + 10} {y + 18} h20" stroke="{INK}" stroke-width="2"/>' for x, y in ((92, 130), (84, 176), (80, 222), (342, 130), (350, 176), (354, 222)))
    return svg(480, 330, f'''<path d="M60 280 C40 120 120 50 240 50 C360 50 440 120 420 280" fill="#F7B8B0" {SW}/>
      <g data-p="inc" data-o="50% 50%">{inc}</g><g data-p="can" data-o="50% 50%">{can}</g><g data-p="mol" data-o="50% 50%">{mol}</g>
      <g data-p="lI">{label(240, 30, "incisors: cut", size=20)}</g><g data-p="lC">{label(240, 150, "canines: grip and tear", size=20)}</g>
      <g data-p="lM">{label(240, 310, "molars: grind", size=20)}</g>''')


def plate():
    """a plate in food-group slices, each a part: veg (⅓), carbs (⅓), protein, dairy, fat (small)"""
    import math
    cx, cy, r = 220, 200, 160
    def wedge(a0, a1, col, p, emo, lab):
        x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
        x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
        am = math.radians((a0 + a1) / 2)
        ex, ey = cx + r * .58 * math.cos(am), cy + r * .58 * math.sin(am)
        big = 1 if a1 - a0 > 180 else 0
        return (f'<g data-p="{p}" data-o="50% 50%"><path d="M{cx} {cy} L{x0:.0f} {y0:.0f} A{r} {r} 0 {big} 1 {x1:.0f} {y1:.0f} Z" fill="{col}" {SW}/>'
                f'<text x="{ex:.0f}" y="{ey:.0f}" font-size="40" text-anchor="middle">{emo}</text>{label(ex, ey + 32, lab, size=17)}</g>')
    return svg(440, 400, f'<circle cx="{cx}" cy="{cy}" r="{r + 18}" fill="#fff" {SW}/>' +
               wedge(-90, 30, "#BFE3A8", "veg", "🥦", "fruit, veg") + wedge(30, 150, "#F6DFA6", "carb", "🍚", "carbohydrates") +
               wedge(150, 205, "#F5B7A8", "prot", "🍗", "protein") + wedge(205, 250, "#CFE3F7", "dairy", "🧀", "dairy") + wedge(250, 270, "#F7D2E0", "fat", "", ""))


def build_plate(art_id, **k):
    from maths_video.prim import SHOW
    return [SHOW(art_id, p, **k) for p in ("veg", "carb")]
