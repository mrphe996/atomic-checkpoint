# -*- coding: utf-8 -*-
"""Moving drawings about rocks, soil, the Earth and volcanoes (Science Stages 3–6). Rules as in art_body.py."""
import random
from maths_video.art_body import svg, label, INK, RED, BLUE, SKIN, YEL, GREEN, SW
from maths_video.art_matter import svgv, arrow, flame, flicker, WATER, GREY
LAVA, MAGMA, CRUST, MANTLE, ROCK = "#FF6A2B", "#F2542D", "#B98B5E", "#E9843B", "#9A8F84"


def earth_inside():
    """half of the Earth cut open: crust, mantle, outer core, inner core"""
    ring = lambda r, c, p: f'<g data-p="{p}"><path d="M{230 - r} 300 A{r} {r} 0 0 1 {230 + r} 300 Z" fill="{c}" {SW}/></g>'
    return svgv("0 40 460 280", ring(210, CRUST, "crust") + ring(195, MANTLE, "mantle") + ring(110, "#F6B23C", "outer") + ring(55, "#FFE07A", "inner") +
                f'<g data-p="lCrust">{label(60, 120, "crust", size=21)}</g><g data-p="lMantle">{label(120, 230, "mantle", size=21)}</g>'
                f'<g data-p="lCore">{label(230, 290, "core", size=21)}</g><path d="M10 300 H450" stroke="{INK}" stroke-width="4"/>')


def volcano():
    """a volcano cut open: magma below, rising up the vent; lava flows down the sides and cools dark"""
    return svgv("0 0 460 360", f'''<rect x="0" y="250" width="460" height="110" fill="{CRUST}"/>
      <ellipse cx="230" cy="320" rx="150" ry="40" fill="{MAGMA}" {SW}/>
      <path d="M40 250 L190 70 L270 70 L420 250 Z" fill="#8B6B4E" {SW}/>
      <path d="M214 300 L214 74 L246 74 L246 300" fill="{MAGMA}" stroke="{INK}" stroke-width="3"/>
      <path data-p="pUp" d="M230 320 L230 74" fill="none"/>
      <g data-p="lavaL"><path d="M200 72 C170 110 150 170 110 240 L130 246 C160 190 190 120 214 80 Z" fill="{LAVA}"/></g>
      <g data-p="lavaR"><path d="M260 72 C290 110 310 170 350 240 L330 246 C300 190 270 120 246 80 Z" fill="{LAVA}"/></g>
      <g data-p="cool"><path d="M200 72 C170 110 150 170 110 240 L130 246 C160 190 190 120 214 80 Z M260 72 C290 110 310 170 350 240 L330 246 C300 190 270 120 246 80 Z" fill="#3A302B"/></g>
      <path data-p="pSmoke" d="M230 66 C210 40 250 20 230 -10" fill="none"/>
      <g data-p="lMagma">{label(230, 330, "magma", size=22, fill="#fff")}</g><g data-p="lLava">{label(400, 200, "lava", size=22, fill=RED)}</g>''')


def erupt(art_id, **k):
    from maths_video.prim import FLOW, PA
    return [FLOW(art_id, "pUp", n=6, color="#FFB347", lap=1.6, fade=True, rep="end", r=10, nopoint=True, **k),
            PA(art_id, ["lavaL", "lavaR"], [{"transform": "scaleY(0)"}, {"transform": "scaleY(1)"}], 2.5, fill="both", **k),
            FLOW(art_id, "pSmoke", n=3, color="#9AA0A8", lap=2.4, fade=True, rep="end", r=14, nopoint=True, **k)]


def two_rocks():
    """basalt (tiny crystals, cooled fast) and granite (big crystals, cooled slowly)"""
    random.seed(5)
    tiny = "".join(f'<circle cx="{random.randint(40, 180)}" cy="{random.randint(80, 200)}" r="3" fill="{random.choice(["#222", "#666", "#999"])}"/>' for _ in range(160))
    big = "".join(f'<path d="M{x} {y} l{random.randint(18, 30)} {random.randint(-8, 8)} l{random.randint(-6, 6)} {random.randint(18, 30)} l{-random.randint(18, 30)} {random.randint(-6, 6)} Z" fill="{random.choice(["#F4C7C3", "#F7F2EA", "#2E2E2E", "#C9B8A6"])}" stroke="{INK}" stroke-width="1.5"/>' for x in range(260, 410, 30) for y in range(80, 200, 30))
    return svgv("0 40 460 230", f'''<g data-p="basalt"><path d="M30 90 C40 60 170 60 190 90 L196 196 C170 214 60 214 26 196 Z" fill="#45474D" {SW}/>{tiny}</g>
      <g data-p="granite"><path d="M250 90 C260 60 400 60 420 90 L426 196 C400 214 280 214 246 196 Z" fill="#D7CFC6" {SW}/>{big}</g>
      <g data-p="lB">{label(110, 250, "basalt: tiny crystals", size=19)}</g><g data-p="lG">{label(336, 250, "granite: big crystals", size=19)}</g>''')


def cliff(fossil=True):
    cols = ("#C9A27A", "#E2C79A", "#B88C66", "#D8B98A", "#A97F5B", "#E8D3AE")
    lay = "".join(f'<g data-p="L{i}"><rect x="20" y="{300 - (i + 1) * 44}" width="420" height="44" fill="{c}" stroke="{INK}" stroke-width="2"/></g>' for i, c in enumerate(cols))
    sh = (f'<g data-p="fossil" data-o="50% 50%"><path d="M210 214 C210 190 250 190 252 214 C254 232 212 236 210 214 Z" fill="#F4EBDD" {SW}/>'
          f'<path d="M214 214 L248 214 M218 204 L244 224 M220 224 L244 204" stroke="{INK}" stroke-width="2"/></g>') if fossil else ""
    return svgv("0 20 460 300", f'<rect x="20" y="36" width="420" height="264" fill="#fff"/>{lay}{sh}<path d="M20 300 H440" stroke="{INK}" stroke-width="4"/>')


def build_layers(art_id, gap=0.7, **k):
    """the cliff's layers settle one on top of another, oldest at the bottom"""
    from maths_video.prim import SHOW
    return [SHOW(art_id, [f"L{i}" for i in range(6)], stag=gap, nopoint=True, **k)]


def rock_story():
    """weathering, erosion, sedimentation in one picture: a rock cracks, a river carries the bits, they settle in the sea"""
    return svgv("0 0 480 340", f'''<path d="M0 340 L0 150 L70 90 L150 140 L150 340 Z" fill="{ROCK}" {SW}/>
      <path data-p="crack" d="M70 92 L80 130 L66 160 L84 200" fill="none" stroke="{INK}" stroke-width="5"/>
      <g data-p="ice">{label(110, 76, "rain, ice, roots", size=18)}</g>
      <path d="M150 250 C230 230 280 280 340 270 L480 270 L480 340 L150 340 Z" fill="{WATER}" {SW}/>
      <path data-p="pRiver" d="M140 240 C220 230 280 270 360 262 L470 280" fill="none"/>
      <rect x="340" y="296" width="140" height="44" fill="#E2C79A"/>
      <g data-p="sed1"><rect x="340" y="314" width="140" height="26" fill="#C9A27A" stroke="{INK}" stroke-width="2"/></g>
      <g data-p="sed2"><rect x="340" y="296" width="140" height="18" fill="#B88C66" stroke="{INK}" stroke-width="2"/></g>
      <g data-p="t1">{label(70, 236, "weathering", size=19, fill=RED)}</g><g data-p="t2">{label(250, 228, "erosion", size=19, fill=BLUE)}</g><g data-p="t3">{label(410, 250, "sedimentation", size=19, fill=GREEN)}</g>''')


def jar():
    falls = "".join(f'<path data-p="pJ{i}" d="M{x} 70 L{x + (i % 3 - 1) * 8} {y}" fill="none"/>' for i, (x, y) in enumerate([(120, 300), (160, 300), (200, 300), (110, 270), (150, 270), (190, 270), (130, 240), (170, 240)]))
    return svgv("40 10 240 340", f'''<rect x="70" y="40" width="180" height="290" rx="20" fill="{WATER}" fill-opacity=".7" {SW}/>
      <g data-p="gravel"><path d="M74 286 H246 V310 Q246 326 230 326 H90 Q74 326 74 310 Z" fill="#8C8078"/>{"".join(f'<circle cx="{x}" cy="306" r="10" fill="#6F655E"/>' for x in range(90, 240, 22))}</g>
      <g data-p="sand"><rect x="74" y="256" width="172" height="30" fill="#E2C79A"/></g>
      <g data-p="mud"><rect x="74" y="232" width="172" height="24" fill="#8B6B4E"/></g>{falls}
      <rect x="64" y="22" width="192" height="26" rx="6" fill="{GREY}" {SW}/>''')


def settle(art_id, **k):
    from maths_video.prim import SHOW, FLOW
    t = k.pop("at", 0.3)
    return [FLOW(art_id, f"pJ{i}", n=2, color=["#6F655E", "#D9A55B", "#7A5A3E"][i // 3], lap=1.6, fade=True, rep=2, r=[9, 5, 3][i // 3], ease="ease-in", nopoint=True, at=t + (i // 3) * 1.6, **k) for i in range(8)] + \
           [SHOW(art_id, "gravel", at=t + 1.4, **k), SHOW(art_id, "sand", at=t + 3.0, **k), SHOW(art_id, "mud", at=t + 4.6, **k)]


def squeeze(meta=True):
    """rock squeezed from both sides and heated from below: its crystals line up (metamorphic)"""
    random.seed(9)
    xs = "".join(f'<rect data-p="xt" x="{x}" y="{y}" width="28" height="10" rx="3" fill="{random.choice(["#F7F2EA", "#2E2E2E", "#C9B8A6"])}" stroke="{INK}" stroke-width="1.5" style="rotate:{random.randint(-80, 80)}deg"/>' for x in range(130, 330, 40) for y in range(110, 230, 30))
    return svgv("0 20 460 320", f'''<rect x="110" y="90" width="240" height="160" rx="12" fill="#B9B2AA" {SW}/>{xs}
      {arrow("pl", "M20 170 L100 170", RED, 8)}{arrow("pr", "M440 170 L360 170", RED, 8)}{arrow("pt", "M230 30 L230 80", RED, 8)}
      {flame(170, 330, .7, "flame")}{flame(230, 330, .8, "flame")}{flame(290, 330, .7, "flame")}
      <g data-p="lP">{label(60, 150, "pressure", size=19, fill=RED)}</g><g data-p="lH">{label(370, 300, "heat", size=19, fill=RED)}</g>''')


def metamorph(art_id, **k):
    """squeezed and heated, the crystals turn to lie flat in rows"""
    from maths_video.prim import PA, DRAW
    return [DRAW(art_id, ["pl", "pr", "pt"], 0.8, **k), flicker(art_id, **k),
            PA(art_id, "xt", [{"rotate": "0deg", "transform": "scale(1.1,.8)"}], 1.6, fill="forwards", stag=0.06, nopoint=True, **k)]


def rock_cycle():
    box = lambda x, y, t, c, p: f'<g data-p="{p}"><rect x="{x - 80}" y="{y - 30}" width="160" height="60" rx="14" fill="{c}" {SW}/>{label(x, y + 8, t, size=21)}</g>'
    return svgv("0 0 480 380", box(240, 40, "igneous", "#F6B23C", "bIg") + box(400, 250, "sedimentary", "#E2C79A", "bSed") + box(80, 250, "metamorphic", "#B9B2AA", "bMet") +
                f'<g data-p="bMag"><ellipse cx="240" cy="340" rx="80" ry="28" fill="{MAGMA}" {SW}/>{label(240, 348, "magma", size=21, fill="#fff")}</g>' +
                arrow("c1", "M320 50 C390 80 420 150 410 210", INK) + f'<g data-p="t1">{label(430, 130, "weathering", size=16, anchor="start")}</g>' +
                arrow("c2", "M318 262 L162 262", INK) + f'<g data-p="t2">{label(240, 250, "heat + pressure", size=16)}</g>' +
                arrow("c3", "M90 284 C110 330 140 340 158 340", RED) + f'<g data-p="t3">{label(70, 336, "melts", size=16, fill=RED)}</g>' +
                arrow("c4", "M290 320 C320 230 300 120 260 76", RED) + f'<g data-p="t4">{label(300, 190, "cools", size=16, fill=RED, anchor="start")}</g>' +
                '<path data-p="pCyc" d="M240 70 C390 80 420 150 400 220 L80 260 C110 330 150 340 240 340 C320 230 300 120 240 70" fill="none"/>')


def soil_layers():
    return svgv("0 0 460 340", f'''<rect x="20" y="40" width="420" height="90" fill="#5B3A1E" {SW}/>
      <rect x="20" y="130" width="420" height="100" fill="#9A6B43" {SW}/><rect x="20" y="230" width="420" height="100" fill="{ROCK}" {SW}/>
      {"".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#2E1A0C"/>' for x, y in ((60, 70), (140, 100), (250, 60), (330, 110), (400, 80)))}
      <path d="M120 40 C110 80 130 120 116 170 M120 40 C140 90 150 120 170 150 M340 40 C330 90 350 130 336 190" fill="none" stroke="#F2E2C4" stroke-width="5" stroke-linecap="round"/>
      <path d="M120 40 C110 20 140 0 150 10 M340 40 C330 10 360 0 372 10" fill="none" stroke="{GREEN}" stroke-width="8" stroke-linecap="round"/>
      <g data-p="worm" data-o="50% 50%"><path d="M220 104 q14 -14 28 0 t28 0" fill="none" stroke="#E58F7E" stroke-width="10" stroke-linecap="round"/></g>
      <g data-p="l1">{label(450, 94, "topsoil + humus", size=18, anchor="end", fill="#fff")}</g><g data-p="l2">{label(450, 186, "subsoil", size=18, anchor="end", fill="#fff")}</g><g data-p="l3">{label(450, 286, "rock", size=18, anchor="end")}</g>''')


def drain_test():
    """three funnels of soil over measuring cylinders: water drips through and the cylinders fill"""
    def one(x, soil, col, p):
        return (f'<path d="M{x - 50} 40 L{x + 50} 40 L{x + 10} 110 L{x + 10} 130 L{x - 10} 130 L{x - 10} 110 Z" fill="{col}" {SW}/>'
                f'<path data-p="pd{p}" d="M{x} 132 L{x} 300" fill="none"/>'
                f'<rect x="{x - 30}" y="170" width="60" height="140" rx="6" fill="#fff" {SW}/>'
                f'<g data-p="w{p}" data-o="50% 100%"><rect x="{x - 26}" y="174" width="52" height="132" fill="{WATER}"/></g>{label(x, 342, soil, size=20)}')
    return svgv("0 20 480 340", one(90, "sand", "#E2C79A", "S") + one(240, "loam", "#7A5A3E", "L") + one(390, "clay", "#B86E4B", "C"))


def drain(art_id, **k):
    from maths_video.prim import PA, FLOW
    acts = []
    for p, f in (("S", .8), ("L", .5), ("C", .2)):
        acts += [FLOW(art_id, f"pd{p}", n=3 if f > .3 else 1, color="#5FA8E8", lap=0.9, fade=True, rep=5, r=6, nopoint=True, **k),
                 PA(art_id, f"w{p}", [{"transform": "scaleY(0)"}, {"transform": f"scaleY({f})"}], 5, fill="both", nopoint=True, **k)]
    return acts


def plates():
    """two plates of crust side by side (plateL, plateR) with a house on top (`town`); they stick, then slip"""
    return svgv("0 0 480 320", f'''<rect x="0" y="230" width="480" height="90" fill="{MANTLE}"/>{label(240, 300, "mantle", size=20)}
      <g data-p="plateL"><path d="M10 160 L236 160 L224 230 L10 230 Z" fill="{CRUST}" {SW}/></g>
      <g data-p="plateR"><path d="M244 160 L470 160 L470 230 L232 230 Z" fill="#C99A6C" {SW}/></g>
      <g data-p="town" data-o="50% 100%"><text x="150" y="158" font-size="70" text-anchor="middle">🏠</text><text x="340" y="158" font-size="70" text-anchor="middle">🏫</text></g>
      <g data-p="lP">{label(120, 205, "plate", size=20)}{label(360, 205, "plate", size=20)}</g>''')


def quake(art_id, **k):
    """the plates stick, then jolt; the buildings shake"""
    from maths_video.prim import PA
    return [PA(art_id, "plateR", [{"transform": "translateX(0)"}, {"transform": "translateX(0)", "offset": .7}, {"transform": "translateX(-14px)"}], 2, fill="both", **k),
            PA(art_id, "town", [{"transform": "rotate(0)"}, {"transform": "rotate(0)", "offset": .7}, {"transform": "rotate(-4deg)", "offset": .8}, {"transform": "rotate(4deg)", "offset": .9}, {"transform": "rotate(0)"}], 2, rep=2, fill="none", nopoint=True, **k)]


def habitats():
    """three panels: desert (camel), Arctic (polar bear), rainforest (monkey); parts hD, hA, hR, each animal aD, aA, aR"""
    return svgv("0 0 480 260", f'''
      <g data-p="hD"><rect x="5" y="10" width="150" height="240" rx="16" fill="#F7DFA5" {SW}/><text x="80" y="70" font-size="44" text-anchor="middle">☀️</text>{label(80, 235, "desert", size=19)}</g>
      <g data-p="hA"><rect x="165" y="10" width="150" height="240" rx="16" fill="#E2F1FB" {SW}/><text x="240" y="70" font-size="44" text-anchor="middle">❄️</text>{label(240, 235, "Arctic", size=19)}</g>
      <g data-p="hR"><rect x="325" y="10" width="150" height="240" rx="16" fill="#CFEBC5" {SW}/><text x="400" y="70" font-size="44" text-anchor="middle">🌴</text>{label(400, 235, "rainforest", size=19)}</g>
      <g data-p="aD"><text x="80" y="180" font-size="70" text-anchor="middle">🐫</text></g><g data-p="aA"><text x="240" y="180" font-size="70" text-anchor="middle">🐻‍❄️</text></g>
      <g data-p="aR"><text x="400" y="180" font-size="70" text-anchor="middle">🐒</text></g>''')
