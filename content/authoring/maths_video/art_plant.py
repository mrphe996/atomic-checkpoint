# -*- coding: utf-8 -*-
"""Moving drawings about plants: flowers, pollination, fruits, seeds, dispersal, germination, life cycles (Science Stages 1–5)."""
import math
from maths_video.art_body import label, INK, RED, BLUE, YEL, GREEN, SW
from maths_video.art_matter import svgv, _mk, arrow, WATER
LEAF, STEM, PETAL, POLLEN = "#5BBF63", "#3E9E4A", "#F48FB1", "#FFC928"


def flower(cut=True):
    """a flower cut in half: sepals, petals, stamens (with pollen), carpel (stigma, style, ovary with ovules)"""
    return svgv("40 20 400 380", f'''<path d="M240 390 L240 300" stroke="{STEM}" stroke-width="12"/>
      <g data-p="sepals"><path d="M240 300 C200 300 180 280 176 262 C210 270 228 282 240 296 Z M240 300 C280 300 300 280 304 262 C270 270 252 282 240 296 Z" fill="{LEAF}" {SW}/></g>
      <g data-p="petals" data-o="50% 100%"><path d="M236 290 C150 290 100 200 120 120 C160 160 200 220 236 270 Z" fill="{PETAL}" {SW}/><path d="M244 290 C330 290 380 200 360 120 C320 160 280 220 244 270 Z" fill="{PETAL}" {SW}/></g>
      <g data-p="stamens"><path d="M210 284 C200 230 186 190 176 160 M270 284 C280 230 294 190 304 160" fill="none" stroke="#C9A227" stroke-width="5"/>
         <ellipse cx="174" cy="152" rx="14" ry="9" fill="{POLLEN}" {SW}/><ellipse cx="306" cy="152" rx="14" ry="9" fill="{POLLEN}" {SW}/></g>
      <g data-p="carpel"><g data-p="ovary" data-o="50% 60%"><ellipse cx="240" cy="262" rx="30" ry="26" fill="#9CCC65" {SW}/><g data-p="ovules"><circle cx="230" cy="262" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="250" cy="262" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/></g></g>
         <path d="M240 236 L240 150" stroke="#9CCC65" stroke-width="10"/><g data-p="stigma"><ellipse cx="240" cy="144" rx="18" ry="10" fill="#7CB342" {SW}/></g></g>
      <g data-p="lPetal">{label(110, 100, "petal", size=19)}</g><g data-p="lSepal">{label(150, 330, "sepal", size=19)}</g><g data-p="lStamen">{label(360, 150, "stamen", size=19, anchor="start")}</g>
      <g data-p="lStigma">{label(240, 120, "stigma", size=19)}</g><g data-p="lOvary">{label(300, 300, "ovary", size=19, anchor="start")}</g><g data-p="lCarpel">{label(270, 200, "carpel", size=19, anchor="start")}</g>
      <path data-p="pPol" d="M306 152 C340 100 300 60 240 140" fill="none"/>''')


def pollinate():
    """a bee flies from flower A to flower B carrying pollen; a few grains land on B's stigma"""
    def f(x, p):
        return (f'<g data-p="{p}"><path d="M{x} 330 L{x} 230" stroke="{STEM}" stroke-width="8"/>' +
                "".join(f'<ellipse cx="{x + 34 * math.cos(a)}" cy="{200 + 34 * math.sin(a)}" rx="26" ry="16" fill="{PETAL}" stroke="{INK}" stroke-width="2.5" transform="rotate({math.degrees(a):.0f} {x + 34 * math.cos(a):.0f} {200 + 34 * math.sin(a):.0f})"/>' for a in [i * math.pi / 3 for i in range(6)]) +
                f'<circle cx="{x}" cy="200" r="20" fill="{POLLEN}" {SW}/></g>')
    return svgv("0 60 480 300", f'''{f(100, "fA")}{f(380, "fB")}
      <path data-p="pBee" d="M100 180 C160 80 300 80 380 180" fill="none"/><path data-p="pDust" d="M100 190 C160 90 300 90 380 190" fill="none"/>
      <g data-p="bee"><text x="0" y="0" font-size="56" text-anchor="middle" dy="18">🐝</text></g>''')


def bee_fly(art_id, dur=3, **k):
    """the bee follows pBee from A to B (key frames along the curve); pollen dots follow it"""
    from maths_video.prim import PA, FLOW
    pts = [(100 + 280 * t, 180 - 4 * 100 * t * (1 - t) * 0.94 * 1.06) for t in [i / 10 for i in range(11)]]
    kf = [{"transform": f"translate({x:.0f}px,{y:.0f}px)"} for x, y in pts]
    return [PA(art_id, "bee", kf, dur, fill="both", ease="ease-in-out", **k),
            FLOW(art_id, "pDust", n=3, color=POLLEN, lap=dur, fade=True, rep=1, r=6, nopoint=True, **k)]


def to_fruit(art_id, **k):
    """petals fall, the ovary swells into a fruit with seeds"""
    from maths_video.prim import PA
    return [PA(art_id, ["petals", "stamens", "lPetal", "lStamen"], [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(120px)", "opacity": 0}], 1.4, fill="forwards", nopoint=True, **k),
            PA(art_id, "ovary", [{"transform": "scale(1)"}, {"transform": "scale(2.4)"}], 2.0, fill="forwards", **k)]


def plant_groups():
    return svgv("0 0 480 260", f'''<g data-p="g1"><text x="80" y="140" font-size="90" text-anchor="middle">🌸</text><text x="190" y="140" font-size="90" text-anchor="middle">🌻</text>{label(135, 200, "flowering", size=22)}</g>
      <g data-p="g2"><text x="300" y="140" font-size="90" text-anchor="middle">🌿</text><text x="410" y="140" font-size="90" text-anchor="middle">🌲</text>{label(355, 200, "non-flowering", size=22)}</g>''')


def crowded():
    """seeds all fall under the parent tree, or are spread far away"""
    under = "".join(f'<circle cx="{200 + (i * 37) % 80 - 40}" cy="{286 + (i % 3) * 6}" r="7" fill="#8D6E63" stroke="{INK}" stroke-width="1.5"/>' for i in range(12))
    sprouts = "".join(f'<g data-p="sp{i}" data-o="50% 100%"><path d="M{x} 300 L{x} 270" stroke="{STEM}" stroke-width="5"/><ellipse cx="{x + 8}" cy="268" rx="9" ry="5" fill="{LEAF}"/></g>' for i, x in enumerate((40, 330, 420)))
    return svgv("0 40 480 280", f'''<rect x="0" y="300" width="480" height="20" fill="#8D6E63"/><path d="M200 300 L200 180" stroke="#6D4C41" stroke-width="22"/>
      <g data-p="crown"><circle cx="200" cy="140" r="90" fill="{LEAF}" {SW}/></g><g data-p="under">{under}</g>{sprouts}
      <path data-p="pS0" d="M200 150 C120 100 60 180 40 296" fill="none"/><path data-p="pS1" d="M200 150 C280 100 320 200 330 296" fill="none"/><path data-p="pS2" d="M200 150 C320 60 420 160 420 296" fill="none"/>''')


def dandelion():
    seeds = "".join(f'<path data-p="pW{i}" d="M120 {130 + i * 6} C200 {60 + i * 20} 320 {40 + i * 25} 480 {20 + i * 30}" fill="none"/>' for i in range(6))
    return svgv("0 0 480 330", f'''<path d="M120 320 L120 140" stroke="{STEM}" stroke-width="8"/><circle cx="120" cy="130" r="54" fill="#fff" stroke="#BDBDBD" stroke-width="3" stroke-dasharray="3 5"/>
      <circle cx="120" cy="130" r="8" fill="#8D6E63"/>{seeds}<g data-p="wind">{label(300, 300, "wind →", size=22, fill=BLUE)}</g>''')


def seed_ways():
    return svgv("0 0 480 300", f'''<g data-p="w1"><text x="70" y="110" font-size="70" text-anchor="middle">🌬️</text>{label(70, 150, "wind", size=19)}</g>
      <g data-p="w2"><text x="190" y="110" font-size="70" text-anchor="middle">🐦</text>{label(190, 150, "animals", size=19)}</g>
      <g data-p="w3"><text x="310" y="110" font-size="70" text-anchor="middle">💥</text>{label(310, 150, "exploding pods", size=19)}</g>
      <g data-p="w4"><text x="420" y="110" font-size="70" text-anchor="middle">🥥</text>{label(420, 150, "water", size=19)}</g>
      <g data-p="burr"><text x="190" y="260" font-size="80" text-anchor="middle">🐕</text><circle cx="215" cy="230" r="10" fill="#8D6E63" stroke="{INK}" stroke-width="2" stroke-dasharray="2 2"/>{label(330, 250, "burrs hook on fur", size=19)}</g>''')


def sycamore():
    return svgv("0 0 480 340", f'''<path d="M60 340 L60 120" stroke="#6D4C41" stroke-width="18"/><circle cx="60" cy="90" r="70" fill="{LEAF}" {SW}/>
      <g data-p="fall"><g data-p="spin" data-o="50% 50%"><path d="M0 0 C-10 -40 -40 -60 -60 -50 C-40 -30 -16 -10 0 0 Z" fill="#C8A165" {SW}/><circle cx="0" cy="0" r="7" fill="#8D6E63" {SW}/></g></g>''')


def helicopter(art_id, **k):
    from maths_video.prim import PA
    kf = [{"transform": f"translate({80 + 360 * t:.0f}px,{110 + 210 * t:.0f}px)"} for t in [i / 8 for i in range(9)]]
    return [PA(art_id, "fall", kf, 4, fill="both", ease="linear", **k), PA(art_id, "spin", [{"transform": "rotate(0)"}, {"transform": "rotate(360deg)"}], 0.4, rep=10, ease="linear", fill="none", nopoint=True, **k)]


def bean():
    """inside a seed: coat, baby plant, food store"""
    return svgv("0 0 400 300", f'''<ellipse cx="200" cy="150" rx="150" ry="100" fill="#E9D7A8" {SW}/><g data-p="store"><ellipse cx="200" cy="155" rx="125" ry="80" fill="#F6E7B8"/></g>
      <g data-p="baby"><path d="M120 150 C120 110 150 100 160 120 C170 140 150 170 120 150 Z" fill="{LEAF}" {SW}/></g>
      <g data-p="lCoat">{label(200, 40, "seed coat", size=20)}</g><g data-p="lBaby">{label(110, 200, "baby plant", size=20)}</g><g data-p="lStore">{label(270, 160, "food store", size=20)}</g>''')


def sprout():
    """a seed in soil: a root grows down, a shoot grows up, leaves open"""
    return svgv("0 0 400 360", f'''<rect x="0" y="0" width="400" height="160" fill="#E8F4FF"/><rect x="0" y="160" width="400" height="200" fill="#8D6E63"/>
      <ellipse cx="200" cy="200" rx="34" ry="22" fill="#E9D7A8" {SW}/>
      <path data-p="root" d="M200 220 C196 260 210 290 196 340 M198 260 L170 290 M202 280 L230 310" fill="none" stroke="#F2E2C4" stroke-width="6" stroke-linecap="round"/>
      <path data-p="shoot" d="M200 180 C204 140 196 110 200 70" fill="none" stroke="{STEM}" stroke-width="8" stroke-linecap="round"/>
      <g data-p="leaves" data-o="50% 100%"><path d="M200 74 C170 40 140 50 140 70 C160 80 186 80 200 74 Z M200 74 C230 40 260 50 260 70 C240 80 214 80 200 74 Z" fill="{LEAF}" {SW}/></g>
      <g data-p="lRoot">{label(250, 300, "root", size=20, fill="#fff", anchor="start")}</g><g data-p="lShoot">{label(230, 120, "shoot", size=20, anchor="start")}</g>''')


def germinate(art_id, **k):
    from maths_video.prim import DRAW, SHOW
    t = k.pop("at", 0.3)
    return [DRAW(art_id, "root", 2.0, at=t, **k), DRAW(art_id, "shoot", 2.0, at=t + 1.2, **k), SHOW(art_id, "leaves", at=t + 3.0, **k)]


def jars():
    def j(x, name, wet, cold, p, sprout_=False):
        return (f'<rect x="{x - 50}" y="80" width="100" height="160" rx="14" fill="{"#D6ECFF" if cold else "#fff"}" {SW}/>'
                + (f'<rect x="{x - 46}" y="200" width="92" height="36" fill="{WATER}"/>' if wet else "") +
                f'<ellipse cx="{x}" cy="190" rx="16" ry="10" fill="#E9D7A8" {SW}/>' +
                (f'<g data-p="{p}"><path d="M{x} 182 C{x + 4} 160 {x - 4} 140 {x} 120" stroke="{STEM}" stroke-width="6" fill="none"/><path d="M{x} 124 c-16 -14 -26 -6 -26 2 c10 6 20 4 26 -2 z" fill="{LEAF}"/></g>' if sprout_ else "") +
                label(x, 274, name, size=18))
    return svgv("0 40 480 260", j(80, "dry", False, False, "") + j(240, "wet, fridge ❄️", True, True, "") + j(400, "wet, warm ☀️", True, False, "grow", True))


def plant_cycle():
    steps = ("seed", "germination", "plant grows", "flowering", "pollination", "fertilisation", "fruit + seeds", "dispersal")
    R, cx, cy = 150, 240, 200
    pos = [(cx + R * math.sin(i * math.pi / 4), cy - R * math.cos(i * math.pi / 4)) for i in range(8)]
    lab = "".join(f'<g data-p="st{i}"><circle cx="{x:.0f}" cy="{y:.0f}" r="8" fill="{GREEN}"/>{label(x, y - 14 if y < cy else y + 30, s, size=17)}</g>' for i, ((x, y), s) in enumerate(zip(pos, steps)))
    return svgv("0 0 480 400", f'<circle data-p="ring" cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#C9CFDA" stroke-width="4"/>{lab}'
                f'<path data-p="pCyc" d="M{cx} {cy - R} A{R} {R} 0 1 1 {cx - 0.1} {cy - R}" fill="none"/>')


# ---------- a whole plant: roots, stem, leaves, flower (Stage 3 Unit 1) ----------
def plant(col="#4CAF50", pale=False, x0=0):
    """parts roots, stem, leafL, leafR, flower; labels lRoot, lStem, lLeaf, lFlower; pW: water rising from the roots to the leaves"""
    g = "#C9D27A" if pale else col
    return (f'<rect x="{x0}" y="300" width="300" height="100" fill="#A9784F"/>'
            f'<g data-p="roots">' + "".join(f'<path d="M{x0 + 150} 300 q{dx} 30 {dx * 2} 70" fill="none" stroke="#D9B48A" stroke-width="5" stroke-linecap="round"/>' for dx in (-30, -12, 0, 12, 30)) + '</g>'
            f'<g data-p="stemg" data-o="50% 100%"><path data-p="stem" d="M{x0 + 150} 300 C{x0 + 146} 240 {x0 + 154} 180 {x0 + 150} 120" fill="none" stroke="{g}" stroke-width="10" stroke-linecap="round"/>'
            f'<g data-p="leafL" data-o="100% 50%"><path d="M{x0 + 150} 220 C{x0 + 110} 190 {x0 + 70} 200 {x0 + 60} 230 C{x0 + 90} 245 {x0 + 125} 240 {x0 + 150} 222 Z" fill="{g}" {SW}/></g>'
            f'<g data-p="leafR" data-o="0% 50%"><path d="M{x0 + 150} 190 C{x0 + 190} 160 {x0 + 230} 170 {x0 + 240} 200 C{x0 + 210} 215 {x0 + 175} 210 {x0 + 150} 192 Z" fill="{g}" {SW}/></g>'
            + ("" if pale else f'<g data-p="flower" data-o="50% 50%">' + "".join(f'<ellipse cx="{x0 + 150 + 22 * c}" cy="{110 + 22 * s}" rx="16" ry="11" fill="#FF8FB1" stroke="{INK}" stroke-width="2.5" transform="rotate({a} {x0 + 150 + 22 * c} {110 + 22 * s})"/>'
                                                for a, c, s in ((0, 1, 0), (72, .31, .95), (144, -.81, .59), (216, -.81, -.59), (288, .31, -.95))) + f'<circle cx="{x0 + 150}" cy="110" r="13" fill="{YEL}" {SW}/></g>')
            + '</g>')


def plant_parts():
    lab = lambda p, y, x2, t: f'<g data-p="{p}"><path d="M{x2} {y} H330" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/>{label(338, y + 7, t, size=22, anchor="start")}</g>'
    return svgv("0 40 460 360", plant() + f'<path data-p="pW" d="M150 360 L150 300 C146 240 150 220 150 210 L100 220" fill="none"/>'
                + lab("lRoot", 340, 190, "roots") + lab("lStem", 260, 160, "stem") + lab("lLeaf", 190, 240, "leaves") + lab("lFlower", 110, 180, "flower"))


def drink(art_id, **k):
    from maths_video.prim import FLOW
    return FLOW(art_id, "pW", n=5, color="#4FA3E8", lap=2.2, fade=True, rep="end", r=7, nopoint=True, **k)


def wilt(art_id, back=False, **k):
    """the leaves and stem droop (or perk up again with back=True)"""
    from maths_video.prim import PA
    a, b = ({"transform": "rotate(0deg)"}, {"transform": "rotate(-40deg)"}), ({"transform": "rotate(0deg)"}, {"transform": "rotate(40deg)"})
    s = ({"transform": "rotate(0deg)"}, {"transform": "rotate(18deg)"})
    f = (lambda kf: list(reversed(kf))) if back else list
    return [PA(art_id, "leafL", f(a), 1.5, fill="both", nopoint=True, **k), PA(art_id, "leafR", f(b), 1.5, fill="both", nopoint=True, **k),
            PA(art_id, "stemg", f(s), 1.5, fill="both", **k)]


def two_pots():
    """two bean plants: by a sunny window (left, `okP`) and in a dark cupboard (right, `paleP`)"""
    return svgv("0 40 640 360", f'''<rect x="0" y="40" width="300" height="360" fill="#FFF7D6"/><text x="40" y="100" font-size="50">☀️</text>
      <rect x="340" y="40" width="300" height="360" fill="#3B4252"/>{label(490, 90, "dark cupboard", size=22, fill="#fff")}
      <g data-p="okP" data-o="50% 100%">{plant()}</g><g data-p="paleP" data-o="50% 100%">{plant(pale=True, x0=340)}</g>''')


def grow(art_id, p, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "scale(.2)"}, {"transform": "scale(1)"}], 2.5, fill="both", **k)
