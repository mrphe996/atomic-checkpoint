# -*- coding: utf-8 -*-
"""Moving drawings about energy: its kinds, transfers and changes (Science Stage 4 Unit 2). Rules as in art_body.py."""
from maths_video.art_body import label, INK, RED, BLUE, YEL, GREEN, SW
from maths_video.art_matter import svgv, _mk, flame


def kinds():
    """four boxes: light (lamp with rays `rays`), heat (flame with rising wavy lines pW*), sound (speaker with arcs `arcs`),
    movement (ball `ball` rolling). Boxes kL, kH, kS, kM; labels inside them."""
    rays = "".join(f'<path d="M{120 + 40 * c:.0f} {90 + 40 * s:.0f} L{120 + 62 * c:.0f} {90 + 62 * s:.0f}" stroke="{YEL}" stroke-width="6" stroke-linecap="round"/>'
                   for c, s in ((1, 0), (.7, -.7), (0, -1), (-.7, -.7), (-1, 0), (.7, .7), (-.7, .7)))
    waves = "".join(f'<path data-p="pW{i}" d="M{330 + i * 24} 120 q-10 -15 0 -30 q10 -15 0 -30" fill="none"/>' for i in range(3))
    arcs = "".join(f'<path d="M{150 + i * 22} {270 - 14 - i * 12} q{14 + i * 6} {14 + i * 12} 0 {28 + i * 24}" fill="none" stroke="{BLUE}" stroke-width="5" stroke-linecap="round"/>' for i in range(3))
    return svgv("0 0 480 400", f'''
      <g data-p="kL"><rect x="10" y="10" width="220" height="180" rx="18" fill="#FFF7D6" {SW}/><g data-p="rays" data-o="50% 50%">{rays}</g>
        <circle cx="120" cy="90" r="30" fill="{YEL}" {SW}/>{label(120, 176, "light: we see", size=20)}</g>
      <g data-p="kH"><rect x="250" y="10" width="220" height="180" rx="18" fill="#FFE6D9" {SW}/>{flame(360, 150, 1, "fl")}{waves}{label(360, 176, "heat: we feel warm", size=20)}</g>
      <g data-p="kS"><rect x="10" y="210" width="220" height="180" rx="18" fill="#E2EEFF" {SW}/>
        <path d="M70 250 h30 l34 -24 v88 l-34 -24 h-30 z" fill="#3D4A66" {SW}/><g data-p="arcs" data-o="0% 50%">{arcs}</g>{label(120, 376, "sound: we hear", size=20)}</g>
      <g data-p="kM"><rect x="250" y="210" width="220" height="180" rx="18" fill="#E5F5E5" {SW}/><path d="M270 330 H450" stroke="{INK}" stroke-width="4"/>
        <g data-p="ball" data-o="50% 50%"><circle cx="300" cy="306" r="24" fill="{RED}" {SW}/><path d="M282 306 H318 M300 288 V324" stroke="#fff" stroke-width="3"/></g>{label(360, 376, "movement: it goes", size=20)}</g>''')


def kinds_go(art_id, which=("kL", "kH", "kS", "kM"), **k):
    """each kind shows itself: rays pulse, heat rises, arcs throb, ball rolls"""
    from maths_video.prim import PA, FLOW
    from maths_video.art_matter import flicker
    a = []
    if "kL" in which: a.append(PA(art_id, "rays", [{"transform": "scale(.9)", "opacity": .6}, {"transform": "scale(1.1)", "opacity": 1}], 0.6, rep="end", dir="alternate", fill="none", nopoint=True, **k))
    if "kH" in which: a += [flicker(art_id, "fl", **k)] + [FLOW(art_id, f"pW{i}", n=1, color="#FF8A3D", lap=1.4, fade=True, rep="end", r=6, nopoint=True, **k) for i in range(3)]
    if "kS" in which: a.append(PA(art_id, "arcs", [{"transform": "scale(.8)", "opacity": .4}, {"transform": "scale(1.15)", "opacity": 1}], 0.4, rep="end", dir="alternate", fill="none", nopoint=True, **k))
    if "kM" in which: a.append(PA(art_id, "ball", [{"transform": "translateX(0) rotate(0)"}, {"transform": "translateX(120px) rotate(360deg)"}], 1.6, rep="end", dir="alternate", fill="none", nopoint=True, **k))
    return a


def path3(e1, e2, e3, l1="", l2="", l3=""):
    """three things in a row with arrows: energy dots run along pE0 then pE1 (nodes n0, n1, n2; arrows a0, a1)"""
    xs = (70, 240, 410)
    nodes = "".join(f'<g data-p="n{i}" data-o="50% 50%"><text x="{x}" y="150" font-size="84" text-anchor="middle">{e}</text>{label(x, 200, l, size=20)}</g>' for i, (x, e, l) in enumerate(zip(xs, (e1, e2, e3), (l1, l2, l3))))
    arr = "".join(f'<defs>{_mk(f"at{i}", INK)}</defs><path data-p="a{i}" d="M{xs[i] + 52} 120 L{xs[i + 1] - 52} 120" stroke="{INK}" stroke-width="5" stroke-linecap="round" marker-end="url(#at{i})"/>'
                  f'<path data-p="pE{i}" d="M{xs[i] + 52} 120 L{xs[i + 1] - 52} 120" fill="none"/>' for i in range(2))
    return svgv("0 40 480 180", nodes + arr)


def flow3(art_id, links=(0, 1), lap=1.2, **k):
    from maths_video.prim import FLOW
    return [FLOW(art_id, f"pE{i}", n=3, color=YEL, lap=lap, fade=True, rep="end", r=8, nopoint=True, **k) for i in links]
