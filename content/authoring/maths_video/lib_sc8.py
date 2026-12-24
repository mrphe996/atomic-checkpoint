# -*- coding: utf-8 -*-
"""Science Stage 8 drawing library: moving drawings for the lesson videos, kept here so any Stage 8 video can reuse them
(user, 11 Dec: "draw them and keep them in each stage's library"). Every drawing returns an SVG for ART(id, svg, x, y, w);
the parts that move or appear later carry data-p (data-o = turning point), animated with PA / SHOW / DRAW / FLOW.
A data-p element never carries its own transform attribute: it is wrapped in a <g> instead.
tools/lib_preview.py renders every drawing in LIBRARY to web/library/anim/sc8/ for browsing."""
from maths_video.art_body import svg, label, INK, RED, BLUE, YEL, GREEN, SW
# web/art1.js gives every element in .art transform-box:fill-box: a transform attribute that rotates or scales needs style="transform-box:view-box"

ORANGE, BROWN, CREAM, PINK, GREY, PALE = "#F28C28", "#B9773C", "#F6DFA6", "#F7B2AC", "#8A94A6", "#EEF2F8"
SW3 = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- small foods (drawn around 0,0, about 60 px wide)
def bread(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-30 18V-8C-38-12-38-30-22-32C-12-42 12-42 22-32C38-30 38-12 30-8V18Z" fill="#E7B46A" {SW3}/>'
            f'<path d="M-22 18V-4C-28-8-28-22-16-24C-8-32 8-32 16-24C28-22 28-8 22-4V18Z" fill="#FBE3B2"/></g>')


def potato(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-34 2C-34-18-12-26 6-22C26-20 36-8 32 8C28 24 4 26-12 22C-26 20-34 14-34 2Z" fill="{BROWN}" {SW3}/>'
            f'<circle cx="-12" cy="-6" r="2.5" fill="{INK}"/><circle cx="10" cy="4" r="2.5" fill="{INK}"/><circle cx="18" cy="-10" r="2" fill="{INK}"/></g>')


def sugar(x, y, k=1):
    cube = lambda dx, dy: f'<path d="M{dx} {dy}l14-7 14 7v16l-14 7-14-7Z" fill="#fff" {SW3}/><path d="M{dx} {dy}l14 7 14-7M{dx + 14} {dy + 7}v16" fill="none" {SW3}/>'
    return f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})">{cube(-30, -2)}{cube(-2, -2)}{cube(-16, -22)}</g>'


def cheese(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-34 20V-6L26-26 34-4V20Z" fill="{YEL}" {SW3}/><path d="M-34-6L34-4" fill="none" {SW3}/>'
            f'<circle cx="-12" cy="8" r="5" fill="#E8B400"/><circle cx="14" cy="6" r="4" fill="#E8B400"/></g>')


def fish(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-30 0C-16-18 14-18 24 0C14 18-16 18-30 0Z" fill="#9DC3F2" {SW3}/>'
            f'<path d="M24 0L40-14V14Z" fill="#9DC3F2" {SW3}/><circle cx="-16" cy="-3" r="3" fill="{INK}"/></g>')


def egg(x, y, k=1):
    return f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="22" ry="28" fill="#FFF7E8" {SW3}/></g>'


def oil(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-10-34h20v10l10 10v44h-40v-44l10-10Z" fill="#F7D046" {SW3}/>'
            f'<path d="M-14 4h28" stroke="#E0A800" stroke-width="10"/></g>')


def orange_fruit(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><circle r="26" fill="{ORANGE}" {SW3}/><path d="M0-26C4-36 14-38 18-34C12-30 6-28 0-26Z" fill="{GREEN}" {SW3}/>'
            f'<circle cx="-8" cy="-8" r="3" fill="#FFB866"/></g>')


def carrot(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-8-24L8-24L2 30L-2 30Z" fill="{ORANGE}" {SW3}/>'
            f'<path d="M0-24C-10-38-4-44 0-34C4-44 10-38 0-24Z" fill="{GREEN}" {SW3}/><path d="M-5-10h5M-3 6h5" {SW3}/></g>')


def milk(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-18-20L-10-34H10L18-20V32H-18Z" fill="#fff" {SW3}/>'
            f'<rect x="-14" y="-4" width="28" height="18" rx="3" fill="{BLUE}"/><path d="M-18-20H18" {SW3}/></g>')


def broccoli(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-6 6L-4 30H4L6 6Z" fill="#7BC46B" {SW3}/>'
            f'<circle cx="-14" cy="-4" r="13" fill="{GREEN}" {SW3}/><circle cx="14" cy="-4" r="13" fill="{GREEN}" {SW3}/><circle cx="0" cy="-16" r="15" fill="{GREEN}" {SW3}/></g>')


def glass(x, y, k=1, p=None):
    fill = f'<g data-p="{p}" data-o="50% 100%"><path d="M-17 -10H17L14 30H-14Z" fill="#7EC8F2"/></g>' if p else '<path d="M-17 -10H17L14 30H-14Z" fill="#7EC8F2"/>'
    return f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})">{fill}<path d="M-20-30H20L15 32H-15Z" fill="none" {SW3}/></g>'


def rice(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-28-4C-26-22 26-22 28-4Z" fill="#fff" {SW3}/>'
            f'<path d="M-32-4H32C30 18 14 26 0 26C-14 26-30 18-32-4Z" fill="#E0483E" {SW3}/></g>')


def bean(x, y, k=1):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-30 6C-30-14 30-14 30 6C30 14-30 14-30 6Z" fill="#7BC46B" {SW3}/>'
            f'<circle cx="-14" cy="0" r="6" fill="#B7E39B"/><circle cx="0" cy="0" r="6" fill="#B7E39B"/><circle cx="14" cy="0" r="6" fill="#B7E39B"/></g>')


# ---------------------------------------------------------------- 1. building blocks: three blocks drop onto a tower
def blocks():
    """parts b1 b2 b3 (blocks, show them one by one with DROP), l1 l2 l3 (their labels)"""
    out = f'<ellipse cx="300" cy="372" rx="200" ry="16" fill="{PALE}"/>'
    rows = [(1, 296, "#F2B8A0", "strong bones"), (2, 216, "#F7D046", "muscles"), (3, 136, "#9DC3F2", "a busy brain")]
    for i, yy, col, text in rows:
        out += (f'<g data-p="b{i}"><rect x="200" y="{yy}" width="200" height="72" rx="14" fill="{col}" {SW}/>'
                f'<circle cx="245" cy="{yy + 20}" r="9" fill="#fff" opacity=".6"/><circle cx="300" cy="{yy + 20}" r="9" fill="#fff" opacity=".6"/><circle cx="355" cy="{yy + 20}" r="9" fill="#fff" opacity=".6"/></g>'
                f'<g data-p="l{i}">{label(430, yy + 46, text, anchor="start", size=26)}<path d="M405 {yy + 37}h18" {SW3}/></g>')
    return svg(640, 400, out)


DROP = [{"opacity": 0, "transform": "translateY(-160px)"}, {"opacity": 1, "transform": "translateY(8px)", "offset": 0.75}, {"opacity": 1, "transform": "none"}]


# ---------------------------------------------------------------- 2. the nutrient plate: five parts, then water and fibre beside it
def plate():
    """parts s1–s5 (carbohydrates, proteins, fats and oils, vitamins, minerals), w (water), f (fibre), tag (the 'we need both' tag)"""
    import math
    cx, cy, r = 250, 230, 180
    out = f'<circle cx="{cx}" cy="{cy}" r="{r + 18}" fill="#fff" {SW}/><circle cx="{cx}" cy="{cy}" r="{r + 4}" fill="{PALE}"/>'
    SPOT = [((300, 182), (318, 128)), ((352, 216), (372, 272)), ((250, 330), (250, 390)), ((148, 216), (128, 272)), ((188, 168), (178, 118))]   # (food, label): placed by hand so no word crosses a line
    names = [("carbohydrates", "#FBE3B2", bread), ("proteins", "#CFE2FA", fish), ("fats and oils", "#FFF1B8", oil), ("vitamins", "#FFD9B8", orange_fruit), ("minerals", "#E4ECF7", milk)]
    for i, (name, col, food) in enumerate(names):
        a0, a1 = math.radians(-90 + 72 * i), math.radians(-90 + 72 * (i + 1)); am = (a0 + a1) / 2
        p = lambda a, rr: (cx + rr * math.cos(a), cy + rr * math.sin(a))
        (x0, y0), (x1, y1) = p(a0, r), p(a1, r); fx, fy = p(am, r * 0.42); lx, ly = p(am, r * 0.76)
        out += (f'<g data-p="s{i + 1}"><path d="M{cx} {cy}L{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}Z" fill="{col}" {SW3}/>'
                f'{food(*SPOT[i][0], 0.85)}{label(*SPOT[i][1], name, size=18)}</g>')
    out += (f'<g data-p="w">{glass(520, 150, 1.25)}{label(520, 232, "water", size=22)}</g>'
            f'<g data-p="f">{broccoli(520, 300, 1.15)}{label(520, 364, "fibre", size=22)}</g>'
            f'<g data-p="tag"><rect x="450" y="384" width="140" height="36" rx="18" fill="{INK}"/>{label(520, 409, "we need both", size=18, fill="#fff")}</g>')
    return svg(600, 430, out)


# ---------------------------------------------------------------- 3. the iodine test: a dropper visits four foods
IOD_X = [80, 220, 360, 500]


def iodine():
    """parts dropper (move it with visit()), o1–o4 (the orange-brown drop on each food), k1 and k3 (bread and potato turn blue-black),
    q1–q4 (question marks), t1–t4 (result tags)"""
    foods = [bread, sugar, potato, cheese]; names = ["bread", "sugar", "potato", "cheese"]
    out = f'<rect x="10" y="230" width="580" height="22" rx="8" fill="#D7DEEA" {SW3}/>'
    for i, (x, f, n) in enumerate(zip(IOD_X, foods, names)):
        out += (f'<ellipse cx="{x}" cy="232" rx="58" ry="14" fill="#fff" {SW3}/>{f(x, 200, 1.1)}{label(x, 290, n, size=24)}'
                f'<g data-p="o{i + 1}"><ellipse cx="{x}" cy="196" rx="14" ry="9" fill="#C8741A" stroke="{INK}" stroke-width="2"/></g>'
                f'<g data-p="q{i + 1}">{label(x, 140, "?", size=40, fill=GREY)}</g>')
        if n in ("bread", "potato"):
            out += f'<g data-p="k{i + 1}"><ellipse cx="{x}" cy="196" rx="20" ry="12" fill="#1E2340" stroke="{INK}" stroke-width="2"/></g>'
        tag = ("starch", "#1E2340") if n in ("bread", "potato") else ("no starch", "#C8741A")
        out += f'<g data-p="t{i + 1}"><rect x="{x - 58}" y="312" width="116" height="36" rx="18" fill="{tag[1]}"/>{label(x, 337, tag[0], size=19, fill="#fff")}</g>'
    out += (f'<g data-p="dropper"><g transform="translate({IOD_X[0]} 6)"><path d="M-8 0h16v62l-8 16-8-16Z" fill="#FBE3D0" {SW3}/>'
            f'<rect x="-14" y="-26" width="28" height="30" rx="12" fill="{RED}" {SW3}/><path d="M-5 40h10v22l-5 10-5-10Z" fill="#C8741A"/></g></g>'
            '')
    return svg(600, 360, out)


def visit(dur=4.0):
    """keyframes: the dropper hops from food 1 to food 4, pausing above each"""
    kf, n = [], len(IOD_X)
    for i, x in enumerate(IOD_X):
        dx = x - IOD_X[0]
        kf += [{"transform": f"translate({dx}px,0)", "offset": round(i / n, 3)}, {"transform": f"translate({dx}px,40px)", "offset": round((i + 0.4) / n, 3)},
               {"transform": f"translate({dx}px,0)", "offset": round((i + 0.8) / n, 3)}]
    kf.append({"transform": f"translate({IOD_X[-1] - IOD_X[0]}px,0)", "offset": 1})
    return kf


# ---------------------------------------------------------------- 4. the body as a car: food is the fuel, the needle rises
def car():
    """parts w1 w2 (wheels, spin with SPIN), needle (data-o at its base), f1 f2 f3 (bread, rice, potato sliding into the tank), road"""
    out = (f'<g transform="translate(0 40)"><g data-p="road"><path d="M0 312H640" stroke="{GREY}" stroke-width="4" stroke-dasharray="26 18"/></g>'
           f'<path d="M60 270V220C60 200 80 190 100 186L170 176L220 126C230 116 244 112 260 112H380C398 112 410 118 420 130L462 178L520 190C540 194 552 208 552 226V270Z" fill="{RED}" {SW}/>'
           f'<path d="M236 136L200 178H316V136Z M336 136V178H436L406 140C400 136 394 136 388 136Z" fill="#CFE8F7" {SW3}/>'
           f'<rect x="524" y="214" width="26" height="14" rx="5" fill="{YEL}" {SW3}/>')
    for i, x in ((1, 160), (2, 450)):
        out += (f'<g data-p="w{i}"><circle cx="{x}" cy="272" r="38" fill="#3A3F4B" {SW}/><circle cx="{x}" cy="272" r="16" fill="#D7DEEA" {SW3}/>'
                f'<path d="M{x} 256V288M{x - 16} 272H{x + 16}" {SW3}/></g>')
    out += '</g>'   # fuel gauge above the car
    out += (f'<g transform="translate(320 92)"><path d="M-70 0A70 70 0 0 1 70 0" fill="#fff" {SW}/><path d="M-70 0A70 70 0 0 1-35-60.6" fill="none" stroke="{RED}" stroke-width="10"/>'
            f'<path d="M35-60.6A70 70 0 0 1 70 0" fill="none" stroke="{GREEN}" stroke-width="10"/>'
            f'{label(-82, 22, "E", size=22)}{label(82, 22, "F", size=22)}{label(0, 28, "energy", size=18, fill=GREY)}</g>'
            f'<g data-p="needle" data-o="50% 100%"><path d="M317 92L320 34L323 92Z" fill="{INK}"/></g><circle cx="320" cy="92" r="8" fill="{INK}"/>')
    # foods drop into the tank at the back of the car
    out += f'<g data-p="f1">{bread(92, 190, 0.7)}</g><g data-p="f2">{rice(92, 190, 0.7)}</g><g data-p="f3">{potato(92, 190, 0.7)}</g>'
    return svg(640, 370, out)


SPIN = [{"transform": "rotate(0deg)"}, {"transform": "rotate(360deg)"}]
NEEDLE = [{"transform": "rotate(-62deg)"}, {"transform": "rotate(55deg)"}]
FUEL = [{"opacity": 0, "transform": "translate(-60px,-60px)"}, {"opacity": 1, "transform": "translate(-20px,-20px)", "offset": 0.4}, {"opacity": 1, "transform": "none", "offset": 0.8}, {"opacity": 0, "transform": "translate(10px,40px) scale(.4)"}]


# ---------------------------------------------------------------- 5. energy in the blood after eating sugar or starch
def energy_curves():
    """parts sugar, starch (curves, DRAW them), ls, lt (their labels), fat (the 'extra → stored as fat' note)"""
    out = (f'<path d="M70 30V300H580" fill="none" {SW}/><path d="M62 42L70 26L78 42M568 292L584 300L568 308" fill="none" {SW3}/>'
           f'<text x="34" y="165" font-size="22" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 30 165)">energy in the blood</text>{label(576, 336, "time after eating", size=22, anchor="end")}'
           f'<path data-p="sugar" d="M72 296C110 296 120 70 160 70C200 70 210 280 260 290C300 296 400 298 576 298" fill="none" stroke="{RED}" stroke-width="7" stroke-linecap="round"/>'
           f'<path data-p="starch" d="M72 296C140 296 180 170 260 160C340 152 420 160 470 200C510 232 540 262 576 270" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
           f'<g data-p="ls"><rect x="168" y="46" width="212" height="42" rx="21" fill="{RED}"/>{label(274, 75, "sugar: fast, short", size=22, fill="#fff")}</g>'
           f'<g data-p="lt"><rect x="300" y="104" width="250" height="42" rx="21" fill="{BLUE}"/>{label(425, 133, "starch: slow, steady", size=22, fill="#fff")}</g>')
    return svg(620, 350, out)


# ---------------------------------------------------------------- 6. the gut: fibre pushes waste along
GUT = "M40 70C160 70 200 70 260 110C320 150 120 170 140 220C160 270 420 210 460 260C500 310 300 330 560 330"


def gut():
    """parts tube (DRAW it), path (FLOW food along it), fb (the fibre label)"""
    out = (f'<path d="{GUT}" fill="none" stroke="{INK}" stroke-width="54" stroke-linecap="round"/>'
           f'<path data-p="tube" d="{GUT}" fill="none" stroke="#F7C6B8" stroke-width="46" stroke-linecap="round"/>'
           f'<path data-p="path" d="{GUT}" fill="none" stroke="none"/>'
           f'{broccoli(40, 50, 0.9)}{label(100, 32, "fruit, vegetables, whole grains", size=21, anchor="start")}'
           f'<g data-p="fb"><rect x="366" y="124" width="234" height="72" rx="16" fill="#fff" {SW3}/>{label(483, 155, "fibre adds bulk:", size=21)}{label(483, 183, "waste keeps moving", size=21)}</g>')
    return svg(620, 380, out)


# ---------------------------------------------------------------- 7. proteins: bricks fill the gaps in a damaged wall of cells
def repair():
    """parts g1–g4 (new 'cells' that fill the gaps; SHOW one by one), tag"""
    out = ""
    gaps = {(1, 1), (2, 3), (0, 4), (3, 2)}
    k = 0
    for r in range(4):
        for c in range(6):
            x, y = 40 + c * 92 + (46 if r % 2 else 0), 40 + r * 62
            if x > 520: continue
            cell = f'<rect x="{x}" y="{y}" width="86" height="56" rx="14" fill="{PINK}" {SW3}/><circle cx="{x + 43}" cy="{y + 28}" r="9" fill="#C0605A"/>'
            if (r, c) in gaps:
                k += 1; out += f'<rect x="{x}" y="{y}" width="86" height="56" rx="14" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/><g data-p="g{k}">{cell.replace(PINK, "#FFD9A6")}</g>'
            else: out += cell
    out += f'<g data-p="tag"><rect x="130" y="306" width="340" height="44" rx="22" fill="{GREEN}"/>{label(300, 335, "new cells built from protein", size=22, fill="#fff")}</g>'
    return svg(620, 360, out)


# ---------------------------------------------------------------- 8. energy per gram: bars grow (data: 17, 17, 37, 8 kJ/g)
KJ = [("carbohydrate", 17, "#E7B46A"), ("protein", 17, "#9DC3F2"), ("fat", 37, "#F7D046"), ("fibre", 8, "#7BC46B")]


def kj_bars():
    """parts bar1–bar4 (data-o at the bottom: grow with GROW), v1–v4 (their values)"""
    base, top, out = 300, 60, ""
    k = (base - top) / 40
    out += f'<path d="M60 {base}H600" {SW}/>'
    for v in (10, 20, 30, 40):
        y = base - v * k; out += f'<path d="M60 {y:.0f}H600" stroke="#D7DEEA" stroke-width="2"/>{label(50, y + 7, v, size=18, anchor="end", fill=GREY)}'
    for i, (name, v, col) in enumerate(KJ):
        x = 100 + i * 130; h = v * k
        out += (f'<g data-p="bar{i + 1}" data-o="50% 100%"><rect x="{x}" y="{base - h:.0f}" width="90" height="{h:.0f}" rx="8" fill="{col}" {SW3}/></g>'
                f'{label(x + 45, base + 34, name, size=22)}<g data-p="v{i + 1}">{label(x + 45, base - h - 12, f"{v} kJ", size=28)}</g>')
    out += label(330, 28, "energy in one gram (kJ)", size=22, fill=GREY)
    return svg(640, 350, out)


GROW = [{"transform": "scaleY(0)"}, {"transform": "scaleY(1)"}]


# ---------------------------------------------------------------- 9. a hibernating bear lives on its fat store
def bear():
    """parts store (the fat bar inside the bear, data-o at its left: shrink with USE), z (sleep marks, float them), tag"""
    out = (f'<ellipse cx="300" cy="320" rx="240" ry="20" fill="{PALE}"/>'
           f'<path d="M110 300C90 220 150 150 260 150C380 150 470 190 480 260C486 300 470 310 440 310H140C120 310 112 306 110 300Z" fill="#8B5A3C" {SW}/>'
           f'<circle cx="470" cy="236" r="52" fill="#8B5A3C" {SW}/><circle cx="452" cy="190" r="16" fill="#8B5A3C" {SW3}/>'
           f'<ellipse cx="506" cy="252" rx="20" ry="15" fill="#C89A72" {SW3}/><circle cx="518" cy="246" r="5" fill="{INK}"/>'
           f'<path d="M470 228q8 6 16 0" fill="none" {SW3}/>'
           f'<rect x="170" y="210" width="220" height="40" rx="12" fill="#fff" {SW3}/>'
           f'<g data-p="store" data-o="0% 50%"><rect x="176" y="216" width="208" height="28" rx="8" fill="{YEL}"/></g>'
           f'{label(280, 200, "fat store", size=20, fill="#fff")}'
           f'<g data-p="z">{label(540, 160, "z", size=30)}{label(566, 128, "z", size=24)}{label(586, 102, "z", size=18)}</g>'
           f'<g data-p="tag"><rect x="60" y="34" width="300" height="42" rx="21" fill="{INK}"/>{label(210, 62, "all winter on stored fat", size=20, fill="#fff")}</g>')
    return svg(640, 350, out)


USE = [{"transform": "scaleX(1)"}, {"transform": "scaleX(.25)"}]
FLOAT = [{"opacity": 0, "transform": "translate(0,10px)"}, {"opacity": 1, "transform": "none", "offset": 0.3}, {"opacity": 0, "transform": "translate(10px,-20px)"}]


# ---------------------------------------------------------------- 10. vitamins A, C and D: one card each, its food and its job
def vitamins():
    """parts a, c, d (cards, SHOW them), sun, rays (sun rays, turn with SPIN), warn (the 'too much' tag)"""
    def card(p, x, letter, col, food, job, art):
        return (f'<g data-p="{p}"><rect x="{x}" y="40" width="180" height="270" rx="22" fill="#fff" {SW}/>'
                f'<circle cx="{x + 90}" cy="84" r="30" fill="{col}" {SW3}/>{label(x + 90, 96, letter, size=32)}'
                f'{art}{label(x + 90, 254, food, size=19, fill=GREY)}{label(x + 90, 286, job, size=21)}</g>')
    eye = (f'<g transform="translate(90 170)"><path d="M-46 0C-24-30 24-30 46 0C24 30-24 30-46 0Z" fill="#fff" {SW3}/>'
           f'<circle r="16" fill="{GREEN}" {SW3}/><circle r="6" fill="{INK}"/></g>')
    gums = (f'<g transform="translate(300 170)"><path d="M-48-12C-30-36 30-36 48-12Z" fill="{PINK}" {SW3}/>'
            + "".join(f'<rect x="{-42 + i * 17}" y="-14" width="15" height="24" rx="5" fill="#fff" {SW3}/>' for i in range(5)) + '</g>')
    bone = (f'<g transform="translate(510 170)"><path d="M-40-6H40" stroke="{INK}" stroke-width="22" stroke-linecap="round"/><path d="M-40-6H40" stroke="#FFF7E8" stroke-width="15" stroke-linecap="round"/>'
            f'<circle cx="-44" cy="-14" r="10" fill="#FFF7E8" {SW3}/><circle cx="-44" cy="2" r="10" fill="#FFF7E8" {SW3}/><circle cx="44" cy="-14" r="10" fill="#FFF7E8" {SW3}/><circle cx="44" cy="2" r="10" fill="#FFF7E8" {SW3}/></g>')
    sun = (f'<g data-p="sun"><g transform="translate(640 66)"><g data-p="rays">' + "".join(f'<path d="M0-34V-46" style="transform-box:view-box" transform="rotate({a})" stroke="#E8B400" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 45))
           + f'</g><circle r="24" fill="{YEL}" {SW3}/></g></g>')
    out = card("a", 0, "A", ORANGE, "carrots, spinach", "eyes and skin", eye)
    out += card("c", 210, "C", YEL, "oranges, papaya", "gums, healing", gums)
    out += card("d", 420, "D", "#9DC3F2", "sunlight, eggs", "bones and teeth", bone) + sun
    out += f'<g data-p="warn"><rect x="160" y="330" width="300" height="40" rx="20" fill="{RED}"/>{label(310, 357, "too much can harm too", size=19, fill="#fff")}</g>'
    return svg(700, 380, out)


# ---------------------------------------------------------------- 11. iron in red blood cells carries oxygen
VESSEL = "M30 140C150 60 250 220 360 140C460 70 540 140 610 120"


def blood():
    """parts lung (the oxygen source), path (FLOW shape='cell' along it), o2 (oxygen tags), tag"""
    out = (f'<path d="{VESSEL}" fill="none" stroke="{INK}" stroke-width="64" stroke-linecap="round"/>'
           f'<path d="{VESSEL}" fill="none" stroke="#F9D3CF" stroke-width="56" stroke-linecap="round"/>'
           f'<path data-p="path" d="{VESSEL}" fill="none" stroke="none"/>'
           f'<g data-p="o2"><circle cx="120" cy="230" r="22" fill="#CFE2FA" {SW3}/>{label(120, 238, "O₂", size=20)}'
           f'<circle cx="300" cy="230" r="22" fill="#CFE2FA" {SW3}/>{label(300, 238, "O₂", size=20)}<circle cx="480" cy="230" r="22" fill="#CFE2FA" {SW3}/>{label(480, 238, "O₂", size=20)}</g>'
           f'<g data-p="tag"><rect x="40" y="270" width="560" height="44" rx="22" fill="{RED}"/>{label(320, 299, "iron makes haemoglobin, which carries oxygen", size=21, fill="#fff")}</g>')
    return svg(640, 330, out)


# ---------------------------------------------------------------- 12. water: six to eight glasses a day, filling one by one
def glasses():
    """parts g1–g8 (water in each glass, data-o at the bottom: fill with GROW), extra (the 'more on hot days' tag), out (ways we lose water)"""
    out = ""
    for i in range(8):
        x = 60 + i * 72
        out += glass(x, 120, 1.2, f"g{i + 1}")
    out += (f'{label(320, 210, "about 1.5–2 litres a day", size=24)}'
            f'<g data-p="out"><rect x="40" y="240" width="560" height="46" rx="23" fill="{PALE}" {SW3}/>{label(320, 270, "we lose water: sweat · urine · breathing out", size=20)}</g>'
            f'<g data-p="extra"><rect x="190" y="302" width="260" height="40" rx="20" fill="{ORANGE}"/>{label(320, 329, "more when hot or active", size=19, fill="#fff")}</g>')
    return svg(640, 350, out)


# ---------------------------------------------------------------- 13. calcium builds bone (a simple leg bone getting stronger)
def calcium():
    """parts foods (milk, cheese, greens), bone (glows when built), tag"""
    out = (f'<g data-p="foods">{milk(80, 90, 1.1)}{cheese(80, 200, 1)}{broccoli(80, 300, 1)}</g>'
           f'<path d="M150 200H250" stroke="{GREY}" stroke-width="5" stroke-dasharray="10 8"/><path d="M244 190L260 200L244 210" fill="none" stroke="{GREY}" stroke-width="5"/>'
           f'<g data-p="bone"><path d="M300 200H520" stroke="{INK}" stroke-width="40" stroke-linecap="round"/><path d="M300 200H520" stroke="#FFF7E8" stroke-width="32" stroke-linecap="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#FFF7E8" {SW3}/>' for x in (292, 528) for y in (182, 218)) + '</g>'
           f'<g data-p="tag"><rect x="290" y="270" width="250" height="40" rx="20" fill="{BLUE}"/>{label(415, 297, "calcium: bones, teeth", size=19, fill="#fff")}</g>')
    return svg(620, 360, out)


# ---------------------------------------------------------------- 14. the order the body uses its stores (carbohydrate → fat → protein)
def fuel_order():
    """parts c1 c2 c3 (the three stores, SHOW in turn), a1 a2 (arrows, DRAW), bal (the 'balance' tag)"""
    items = [("1", "carbohydrate", "#E7B46A", "glycogen (liver)"), ("2", "fat", "#F7D046", "the main store"), ("3", "protein", "#F7B2AC", "also gives energy")]
    out = ""
    for i, (n, name, col, sub) in enumerate(items):
        x = 20 + i * 210
        out += (f'<g data-p="c{i + 1}"><rect x="{x}" y="60" width="180" height="150" rx="20" fill="{col}" {SW}/>'
                f'<circle cx="{x + 34}" cy="92" r="20" fill="#fff" {SW3}/>{label(x + 34, 100, n, size=22)}'
                f'{label(x + 90, 150, name, size=24)}{label(x + 90, 242, sub, size=18, fill=GREY)}</g>')
        if i < 2: out += f'<path data-p="a{i + 1}" d="M{x + 184} 135H{x + 206}" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    out += f'<g data-p="bal"><rect x="110" y="270" width="420" height="44" rx="22" fill="{GREEN}"/>{label(320, 299, "so we need a balance of all nutrients", size=19, fill="#fff")}</g>'
    return svg(640, 330, out)


LIBRARY = {"blocks": blocks, "plate": plate, "iodine": iodine, "car": car, "energy_curves": energy_curves, "gut": gut, "repair": repair,
           "kj_bars": kj_bars, "bear": bear, "vitamins": vitamins, "blood": blood, "glasses": glasses, "calcium": calcium, "fuel_order": fuel_order}


# ---------------------------------------------------------------- people from the Camday character rig (web/library/fam/rig.js)
_RIG = {}


def person(x, y, k=1.0, skin=0, **q):
    """a Camday character (role, hair, hairc, face, act, top, extra) standing with its feet at x, y; drawn once by node and kept"""
    import json, os, re, subprocess
    q = dict(dict(role="girl", hair="long", hairc="black", face="happy", act="stand", top="blue", extra="none"), **q)
    key = json.dumps([q, skin], sort_keys=True)
    if key not in _RIG:
        rig = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "web", "library", "fam", "rig.js")
        out = subprocess.run(["node", "-e", f"global.window=global;require({json.dumps(os.path.abspath(rig))});process.stdout.write(CamRig.person({json.dumps(q)},0,0,1,{skin}))"],
                             capture_output=True, text=True, check=True).stdout
        _RIG[key] = re.sub(r"<animate[^>]*/>|<animateTransform[^>]*/>", "", out)   # still: the engine moves parts itself
    return f'<g transform="translate({x} {y - 62 * k:.1f}) scale({k})">{_RIG[key]}</g>'   # the rig's origin is at the hips: its feet are 62 units lower


# ---------------------------------------------------------------- 15. energy balance: energy in (food) against energy out (activity)
def balance():
    """parts beam (data-o at its middle: tip it with TIP), fat (the 'extra stored as fat' tag)"""
    out = (f'<path d="M300 300V150" stroke="{INK}" stroke-width="10" stroke-linecap="round"/><path d="M240 312H360" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
           f'<g data-p="beam" data-o="50% 10%"><path d="M80 150H520" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
           f'<path d="M100 150L60 230H180L140 150M500 150L460 230H580L540 150" fill="none" stroke="{GREY}" stroke-width="3"/>'
           f'<path d="M50 230H190C186 252 170 262 120 262C70 262 54 252 50 230Z" fill="{PALE}" {SW3}/><path d="M450 230H590C586 252 570 262 520 262C470 262 454 252 450 230Z" fill="{PALE}" {SW3}/>'
           f'{bread(92, 212, 0.6)}{rice(148, 214, 0.6)}{person(520, 230, 0.8, 1, role="girl", hair="ponytail", act="run", top="green")}'
           f'{label(120, 292, "energy in: food", size=21)}{label(520, 292, "energy out: activity", size=21)}</g>'
           f'<circle cx="300" cy="150" r="12" fill="{YEL}" {SW3}/>'
           f'<g data-p="fat"><rect x="140" y="40" width="320" height="44" rx="22" fill="{YEL}" {SW3}/>{label(300, 69, "extra energy is stored as fat", size=20)}</g>')
    return svg(640, 340, out)


TIP = lambda deg: [{"transform": "rotate(0deg)"}, {"transform": f"rotate({deg}deg)"}]


# ---------------------------------------------------------------- 16. different people, different needs
def needs():
    """parts p1 p2 p3 (child, older adult, athlete), n1 n2 n3 (their needs)"""
    who = [("p1", person(110, 262, 1.15, 0, role="boy", hair="spiky", act="jump", top="orange"), "growing child", "calcium, protein"),
           ("p2", person(320, 262, 1.15, 2, role="grandma", hair="bun", hairc="black", act="stand", top="purple", extra="glasses"), "older adult", "vitamin D, fibre"),
           ("p3", person(530, 262, 1.15, 1, role="man", hair="short", act="run", top="red"), "active person", "more energy")]
    out = ""
    for (p, fig, name, need), n in zip(who, (1, 2, 3)):
        x = 110 + (n - 1) * 210
        out += (f'<g data-p="{p}">{fig}{label(x, 300, name, size=21)}</g>'
                f'<g data-p="n{n}"><rect x="{x - 92}" y="314" width="184" height="40" rx="20" fill="{[ORANGE, "#8E6BD8", RED][n - 1]}"/>{label(x, 341, need, size=19, fill="#fff")}</g>')
    return svg(640, 366, out)


# ---------------------------------------------------------------- 17. the healthy eating plate: half fruit and vegetables, a quarter starch, a quarter protein
def eat_plate():
    """parts h (the fruit-and-vegetable half), q1 (starchy quarter), q2 (protein quarter), tips (water, healthier oils, stay active)"""
    cx, cy, r = 230, 205, 190
    out = (f'<circle cx="{cx}" cy="{cy}" r="{r + 14}" fill="#fff" {SW}/>'
           f'<g data-p="h"><path d="M{cx} {cy - r}A{r} {r} 0 0 0 {cx} {cy + r}Z" fill="#CDEBB8" {SW3}/>{carrot(170, 110, 1)}{orange_fruit(110, 200, 0.95)}{broccoli(180, 205, 0.95)}'
           f'{label(150, 295, "½ fruit", size=21)}{label(150, 322, "and veg", size=21)}</g>'
           f'<g data-p="q1"><path d="M{cx} {cy - r}A{r} {r} 0 0 1 {cx + r} {cy}H{cx}Z" fill="#FBE3B2" {SW3}/>{bread(305, 110, 0.85)}{label(315, 175, "¼ starchy", size=21)}</g>'
           f'<g data-p="q2"><path d="M{cx + r} {cy}A{r} {r} 0 0 1 {cx} {cy + r}V{cy}Z" fill="#CFE2FA" {SW3}/>{fish(290, 285, 0.8)}{egg(352, 285, 0.6)}{label(318, 242, "¼ protein", size=21)}</g>'
           f'<g data-p="tips">{glass(500, 100, 1.0)}{label(560, 108, "water", size=20, anchor="start")}{oil(500, 200, 0.8)}{label(560, 208, "healthier oils", size=20, anchor="start")}'
           f'{person(505, 380, 0.75, 0, role="girl", hair="long", act="run", top="blue")}{label(560, 330, "stay active", size=20, anchor="start")}</g>')
    return svg(720, 425, out)


# ---------------------------------------------------------------- 18. malnutrition: too little or too much
def malnutrition():
    """parts mark (slides along the scale: SLIDE), l (too little), m (just right), r (too much)"""
    out = (f'<rect x="40" y="150" width="560" height="44" rx="22" fill="#fff" {SW}/>'
           f'<rect x="44" y="154" width="180" height="36" rx="18" fill="#F7B2AC"/><rect x="230" y="154" width="180" height="36" fill="#CDEBB8"/><rect x="416" y="154" width="180" height="36" rx="18" fill="#F7B2AC"/>'
           f'<g data-p="l">{label(134, 240, "too little", size=22)}{label(134, 270, "kwashiorkor,", size=20, fill=GREY)}{label(134, 296, "weak and tired", size=20, fill=GREY)}</g>'
           f'<g data-p="m">{label(320, 240, "the right amounts", size=22, fill=GREEN)}</g>'
           f'<g data-p="r">{label(506, 240, "too much", size=22)}{label(506, 270, "obesity,", size=20, fill=GREY)}{label(506, 296, "heart disease", size=20, fill=GREY)}</g>'
           f'<g data-p="mark"><path d="M320 140L306 112H334Z" fill="{INK}"/></g>'
           f'{label(320, 70, "malnutrition: the wrong amounts", size=26)}')
    return svg(640, 320, out)


SLIDE = [{"transform": "translateX(0)"}, {"transform": "translateX(-186px)", "offset": 0.3}, {"transform": "translateX(-186px)", "offset": 0.45},
         {"transform": "translateX(186px)", "offset": 0.8}, {"transform": "translateX(186px)"}]


# ---------------------------------------------------------------- 19. a balanced lunch box, item by item; and a friend's lunch
def lunchbox():
    """parts i1–i5 (sandwich, egg, carrots, orange, water), t1–t5 (what each gives)"""
    out = f'<rect x="30" y="60" width="430" height="270" rx="26" fill="#9DC3F2" {SW}/><rect x="50" y="80" width="390" height="230" rx="18" fill="#fff" {SW3}/>'
    sand = f'<g style="transform-box:view-box" transform="translate(130 150) scale(1.3)"><path d="M-60 30L0-40L60 30Z" fill="#E7B46A" {SW3}/><path d="M-50 24L0-32L50 24Z" fill="#FBE3B2"/><path d="M-44 20H44" stroke="#7BC46B" stroke-width="6"/></g>'
    items = [(sand, "wholegrain bread: starch, fibre"), (egg(245, 150, 1.4) + f'<ellipse cx="245" cy="153" rx="13" ry="16" fill="{YEL}"/>', "egg: protein"),
             (carrot(335, 150, 1.4) + carrot(370, 150, 1.4), "carrots: vitamin A"), (orange_fruit(150, 250, 1.4), "orange: vitamin C, fibre"),
             (f'<g style="transform-box:view-box" transform="translate(310 250) scale(1.3)"><rect x="-16" y="-40" width="32" height="74" rx="10" fill="#BFE3F7" {SW3}/><rect x="-8" y="-52" width="16" height="14" rx="3" fill="{BLUE}" {SW3}/></g>', "water, not a sugary drink")]
    for i, (art, text) in enumerate(items, 1):
        out += f'<g data-p="i{i}">{art}</g><g data-p="t{i}"><rect x="476" y="{34 + i * 54}" width="300" height="44" rx="22" fill="{PALE}" {SW3}/>{label(626, 63 + i * 54, text, size=18)}</g>'
    return svg(790, 360, out)


def junk_lunch():
    """parts q (question marks), miss (the 'missing: protein, fruit and vegetables' tag)"""
    crisps = f'<g transform="translate(120 170)"><path d="M-50-70H50L40 70H-40Z" fill="{RED}" {SW}/><ellipse cx="0" cy="-4" rx="26" ry="18" fill="{YEL}" {SW3}/></g>'
    choc = f'<g transform="translate(300 180)"><rect x="-70" y="-40" width="140" height="80" rx="8" fill="#6B3E26" {SW}/><path d="M-70-40H10V40H-70Z" fill="#8E5BD8" {SW3}/></g>'
    can = f'<g transform="translate(480 170)"><rect x="-34" y="-70" width="68" height="140" rx="14" fill="{ORANGE}" {SW}/><path d="M-34-40H34M-34 40H34" {SW3}/></g>'
    return svg(600, 330, crisps + choc + can + f'<g data-p="q">{label(120, 70, "?", size=44, fill=GREY)}{label(300, 70, "?", size=44, fill=GREY)}{label(480, 70, "?", size=44, fill=GREY)}</g>')


# ---------------------------------------------------------------- 20. sleep: about 8 hours a night
def sleep():
    """parts moon, z (float them), clock hand (data-o at the centre: turn with SWEEP)"""
    out = (f'<g data-p="moon"><path d="M120 60A60 60 0 1 0 190 150A48 48 0 1 1 120 60Z" fill="{YEL}" {SW}/></g>'
           f'<rect x="230" y="200" width="330" height="70" rx="16" fill="#9DC3F2" {SW}/><rect x="230" y="170" width="90" height="40" rx="16" fill="#fff" {SW3}/>'
           f'<path d="M230 270V300M560 270V300" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>'
           f'<g data-p="z">{label(380, 150, "z", size=34)}{label(410, 115, "z", size=28)}{label(436, 86, "z", size=22)}</g>'
           f'<circle cx="520" cy="90" r="56" fill="#fff" {SW}/>{label(520, 168, "about 8 hours", size=22)}'
           f'<g data-p="hand" data-o="50% 100%"><path d="M520 90V48" stroke="{RED}" stroke-width="6" stroke-linecap="round"/></g><circle cx="520" cy="90" r="6" fill="{INK}"/>')
    return svg(620, 320, out)


SWEEP = [{"transform": "rotate(0deg)"}, {"transform": "rotate(240deg)"}]


# ---------------------------------------------------------------- 21. exercise: heart, muscles, flexibility
def exercise():
    """parts e1 e2 e3 (runner, weight lifter, stretch), l1 l2 l3 (what each does)"""
    lift = person(300, 238, 1.1, 1, role="man", hair="short", act="stand", top="green") + f'<g transform="translate(372 200)"><path d="M-22 0H22" stroke="{INK}" stroke-width="8" stroke-linecap="round"/><rect x="-32" y="-16" width="14" height="32" rx="4" fill="{INK}"/><rect x="18" y="-16" width="14" height="32" rx="4" fill="{INK}"/></g>'
    who = [(person(110, 238, 1.1, 0, role="girl", hair="ponytail", act="run", top="red"), "running, jumping", "a stronger heart"),
           (lift, "lifting weights", "stronger muscles"), (person(530, 238, 1.1, 2, role="woman", hair="bun", act="clap", top="purple"), "stretching, yoga", "flexible joints")]
    out = ""
    for n, (fig, name, gain) in enumerate(who, 1):
        x = 110 + (n - 1) * 210
        out += (f'<g data-p="e{n}">{fig}{label(x, 270, name, size=20)}</g>'
                f'<g data-p="l{n}"><rect x="{x - 92}" y="286" width="184" height="40" rx="20" fill="{[RED, GREEN, "#8E6BD8"][n - 1]}"/>{label(x, 313, gain, size=19, fill="#fff")}</g>')
    return svg(640, 340, out)


# ---------------------------------------------------------------- 22. resting heart rate before and after eight weeks of exercise (78 → 69 bpm)
def heart_rate():
    """parts b1 b2 (bars, data-o at the bottom: GROW), v1 v2 (values), d (the 'fell by ?' arrow)"""
    base, k = 300, 3.0   # 1 bpm = 3 px, axis from 0
    out = f'<path d="M60 {base}H560" {SW}/>'
    for v in (20, 40, 60, 80):
        y = base - v * k; out += f'<path d="M60 {y:.0f}H560" stroke="#D7DEEA" stroke-width="2"/>{label(50, y + 7, v, size=18, anchor="end", fill=GREY)}'
    for i, (name, v, col) in enumerate((("start", 78, "#F7B2AC"), ("after 8 weeks", 69, "#9DC3F2")), 1):
        x = 130 + (i - 1) * 220; h = v * k
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{base - h:.0f}" width="120" height="{h:.0f}" rx="10" fill="{col}" {SW3}/></g>'
                f'{label(x + 60, base + 32, name, size=21)}<g data-p="v{i}">{label(x + 60, base - h - 12, f"{v} bpm", size=26)}</g>')
    out += f'{label(310, 26, "resting heart rate (beats per minute)", size=20, fill=GREY)}'
    return svg(620, 340, out)


# ---------------------------------------------------------------- 23. harmful habits: smoking (nicotine, carbon monoxide, tar)
def smoking():
    """parts smoke (puffs: FLOAT them), s1 s2 s3 (the three substances), lungs"""
    out = (f'<rect x="40" y="230" width="260" height="34" rx="8" fill="#fff" {SW}/><rect x="40" y="230" width="70" height="34" rx="8" fill="{ORANGE}" {SW3}/>'
           f'<rect x="292" y="232" width="18" height="30" rx="5" fill="{RED}"/>'
           f'<g data-p="smoke"><circle cx="320" cy="200" r="16" fill="#C9CFDA"/><circle cx="340" cy="160" r="22" fill="#C9CFDA"/><circle cx="330" cy="110" r="28" fill="#D7DEEA"/></g>'
           f'<g data-p="lungs"><path d="M470 70V120M470 120L430 140M470 120L510 140" fill="none" {SW3}/>'
           f'<path d="M430 120C390 120 380 180 384 230C388 270 440 268 446 236L448 150Z" fill="#F7B2AC" {SW}/><path d="M510 120C550 120 560 180 556 230C552 270 500 268 494 236L492 150Z" fill="#F7B2AC" {SW}/>'
           f'<g data-p="tar"><circle cx="412" cy="200" r="10" fill="#4A3A2A"/><circle cx="526" cy="214" r="12" fill="#4A3A2A"/><circle cx="420" cy="236" r="8" fill="#4A3A2A"/></g></g>')
    tags = [("nicotine: addictive, raises heart rate", ORANGE), ("carbon monoxide: less oxygen in blood", RED), ("tar: coats the lungs, cancer risk", "#4A3A2A")]
    for i, (t, c) in enumerate(tags, 1):
        out += f'<g data-p="s{i}"><rect x="10" y="{262 + i * 54}" width="600" height="46" rx="23" fill="{c}"/>{label(310, 293 + i * 54, t, size=23, fill="#fff")}</g>'
    return svg(620, 480, out)


# ---------------------------------------------------------------- 24. food and the environment: cattle, forests and a plant-based burger
def cattle():
    """parts gas (CO₂ and methane clouds), t1–t4 (trees that go: CUT), burger"""
    cow = (f'<g transform="translate(170 210)"><rect x="-80" y="-50" width="150" height="80" rx="30" fill="#fff" {SW}/><circle cx="-30" cy="-20" r="14" fill="{INK}"/><circle cx="30" cy="0" r="12" fill="{INK}"/>'
           f'<path d="M-60 30V70M-30 30V70M30 30V70M55 30V70" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
           f'<rect x="60" y="-70" width="60" height="56" rx="20" fill="#fff" {SW}/><ellipse cx="104" cy="-28" rx="18" ry="12" fill="{PINK}" {SW3}/><path d="M70-72L62-88M110-72L118-88" {SW3}/></g>')
    out = cow + (f'<g data-p="gas"><rect x="210" y="40" width="96" height="40" rx="20" fill="#D7DEEA" {SW3}/>{label(258, 67, "CO₂", size=20)}'
                 f'<rect x="320" y="70" width="130" height="40" rx="20" fill="#D7DEEA" {SW3}/>{label(385, 97, "methane", size=20)}</g>')
    for i, x in enumerate((420, 470, 520, 570), 1):
        out += f'<g data-p="t{i}" data-o="50% 100%"><path d="M{x} 280V250" stroke="#8B5A3C" stroke-width="10"/><path d="M{x} 170L{x - 28} 254H{x + 28}Z" fill="{GREEN}" {SW3}/></g>'
    out += (f'<g data-p="burger"><g transform="translate(520 60)"><path d="M-50 0C-50-36 50-36 50 0Z" fill="#E7B46A" {SW3}/><rect x="-54" y="2" width="108" height="16" rx="8" fill="#7BC46B" {SW3}/>'
            f'<rect x="-52" y="18" width="104" height="18" rx="9" fill="#B3473A" {SW3}/><path d="M-50 38H50C50 54-50 54-50 38Z" fill="#E7B46A" {SW3}/></g>{label(520, 135, "plant-based burger", size=19)}</g>')
    return svg(620, 300, out)


CUT = [{"transform": "rotate(0deg)", "opacity": 1}, {"transform": "rotate(80deg)", "opacity": 0}]

LIBRARY.update({"balance": balance, "needs": needs, "eat_plate": eat_plate, "malnutrition": malnutrition, "lunchbox": lunchbox, "junk_lunch": junk_lunch,
                "sleep": sleep, "exercise": exercise, "heart_rate": heart_rate, "smoking": smoking, "cattle": cattle})


# ================================================================ Unit 2: body systems
BONE = "#FFF7E8"


def skeleton():
    """parts skull, ribs (protect organs: GLOW), brain, heart, spine, pelvis, arm, leg"""
    b = lambda d, w=16: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="{BONE}" stroke-width="{w}" stroke-linecap="round"/>'
    out = (f'<g data-p="skull"><ellipse cx="200" cy="60" rx="42" ry="46" fill="{BONE}" {SW}/><circle cx="185" cy="58" r="8" fill="{INK}"/><circle cx="215" cy="58" r="8" fill="{INK}"/>'
           f'<path d="M188 92h24" {SW3}/></g><g data-p="brain"><path d="M172 44C172 24 228 24 228 44" fill="#F6B8C0" {SW3}/></g>'
           f'<g data-p="spine">{b("M200 108V300", 12)}</g>'
           f'<g data-p="heart"><path d="M206 172C196 158 178 166 184 182L206 202L228 182C234 166 216 158 206 172Z" fill="{RED}" {SW3}/></g>'
           f'<g data-p="ribs">' + "".join(f'<path d="M200 {130 + i * 22}C150 {124 + i * 22} 140 {160 + i * 22} 160 {170 + i * 22}M200 {130 + i * 22}C250 {124 + i * 22} 260 {160 + i * 22} 240 {170 + i * 22}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>' for i in range(4)) + '</g>'
           f'<g data-p="pelvis"><path d="M150 300C150 280 250 280 250 300L232 336H168Z" fill="{BONE}" {SW}/></g>'
           f'<g data-p="arm">{b("M150 128L118 210L110 290")}{b("M250 128L282 210L290 290")}</g>'
           f'<g data-p="leg">{b("M172 336L164 420L166 490")}{b("M228 336L236 420L234 490")}</g>')
    tags = [("skull", "protects the brain", 60), ("ribs", "protect heart and lungs", 170), ("joints", "where bones meet", 290)]
    for i, (n, t, y) in enumerate(tags, 1):
        out += f'<g data-p="t{i}"><path d="M300 {y}H340" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 5"/>{label(350, y - 2, n, size=30, anchor="start")}{label(350, y + 28, t, size=23, anchor="start", fill=GREY)}</g>'
    return svg(640, 500, out)


def joints():
    """parts ball (turns: SWING_BALL), door (swings: SWING_DOOR), lower (the forearm of the elbow: BEND)"""
    out = (f'{label(160, 34, "ball and socket", size=24)}{label(160, 60, "shoulder, hip: many directions", size=19, fill=GREY)}'
           f'<path d="M80 160C80 100 130 90 160 110L160 210C130 230 80 220 80 160Z" fill="{BONE}" {SW}/>'
           f'<g data-p="ball" data-o="0% 50%"><circle cx="150" cy="160" r="34" fill="{BONE}" {SW}/><path d="M180 160H290" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M180 160H290" stroke="{BONE}" stroke-width="22" stroke-linecap="round"/></g>'
           f'{label(470, 34, "hinge", size=24)}{label(470, 60, "elbow, knee: one direction", size=19, fill=GREY)}'
           f'<rect x="380" y="90" width="16" height="190" fill="{GREY}" {SW3}/>'
           f'<g data-p="door" data-o="0% 50%"><rect x="396" y="96" width="140" height="178" rx="6" fill="#C98B2B" {SW}/><circle cx="516" cy="186" r="8" fill="{YEL}" {SW3}/></g>'
           f'<rect x="388" y="120" width="20" height="24" rx="4" fill="{INK}"/><rect x="388" y="226" width="20" height="24" rx="4" fill="{INK}"/>')
    return svg(640, 300, out)


SWING_BALL = [{"transform": "rotate(0deg)"}, {"transform": "rotate(-50deg)", "offset": 0.25}, {"transform": "rotate(40deg)", "offset": 0.6}, {"transform": "rotate(0deg)"}]
SWING_DOOR = [{"transform": "perspective(600px) rotateY(0deg)"}, {"transform": "perspective(600px) rotateY(-60deg)", "offset": 0.5}, {"transform": "perspective(600px) rotateY(0deg)"}]


def model_arm():
    """parts lower (the lower card, data-o at the elbow: BEND), band (the elastic, stretched or slack), push, pull (arrows)"""
    out = (f'<rect x="60" y="230" width="300" height="46" rx="10" fill="#9DC3F2" {SW}/>{label(160, 306, "upper arm (card)", size=19, fill=GREY)}'
           f'<g data-p="lower" data-o="5% 50%"><rect x="340" y="230" width="260" height="46" rx="10" fill="#FFD9A6" {SW}/></g>'
           f'<circle cx="352" cy="253" r="12" fill="{YEL}" {SW3}/>{label(352, 306, "paper fastener", size=19, fill=GREY)}'
           f'<g data-p="band"><path d="M100 226C200 180 300 180 420 226" fill="none" stroke="{RED}" stroke-width="10" stroke-linecap="round"/></g>{label(250, 170, "elastic = biceps", size=21, fill=RED)}'
           f'<g data-p="push"><path d="M60 150H140" stroke="{GREY}" stroke-width="8" stroke-linecap="round"/><path d="M130 136L150 150L130 164" fill="none" stroke="{GREY}" stroke-width="8"/>{label(100, 130, "push", size=21, fill=GREY)}</g>'
           f'<g data-p="pull"><path d="M160 150H60" stroke="{GREEN}" stroke-width="8" stroke-linecap="round"/><path d="M70 136L50 150L70 164" fill="none" stroke="{GREEN}" stroke-width="8"/>{label(110, 130, "pull", size=21, fill=GREEN)}</g>')
    return svg(640, 330, out)


BEND = [{"transform": "rotate(0deg)"}, {"transform": "rotate(-55deg)"}]


def muscle_pair():
    """parts fore (forearm, data-o at the elbow: BEND), bi (biceps: BULGE), tri (triceps), lb, lt (labels: contracts/relaxes)"""
    out = (f'<path d="M80 200H330" stroke="{INK}" stroke-width="30" stroke-linecap="round"/><path d="M80 200H330" stroke="{BONE}" stroke-width="22" stroke-linecap="round"/>'
           f'<g data-p="fore" data-o="0% 50%"><path d="M330 200H560" stroke="{INK}" stroke-width="28" stroke-linecap="round"/><path d="M330 200H560" stroke="{BONE}" stroke-width="20" stroke-linecap="round"/>'
           f'<circle cx="575" cy="200" r="22" fill="#F2C9A0" {SW}/></g>'
           f'<g data-p="bi" data-o="50% 100%"><path d="M110 186C150 120 290 120 330 186Z" fill="#E0483E" {SW}/></g>'
           f'<g data-p="tri"><path d="M110 214C150 270 300 270 345 214Z" fill="#F7B2AC" {SW}/></g>'
           f'<circle cx="330" cy="200" r="16" fill="{BONE}" {SW3}/>'
           f'{label(220, 104, "biceps", size=24, fill=RED)}{label(225, 296, "triceps", size=24)}'
           f'<g data-p="lb"><rect x="20" y="30" width="170" height="40" rx="20" fill="{RED}"/>{label(105, 57, "contracts", size=21, fill="#fff")}</g>'
           f'<g data-p="lt"><rect x="380" y="276" width="150" height="40" rx="20" fill="{GREY}"/>{label(455, 303, "relaxes", size=21, fill="#fff")}</g>')
    return svg(640, 330, out)


BULGE = [{"transform": "scale(1,1)"}, {"transform": "scale(.9,1.35)"}]


def airways():
    """parts trachea, bronchi, bronchioles (DRAW them), alveoli (SHOW), dia (the diaphragm), l1–l4 (labels)"""
    tree = ""
    for sx in (-1, 1):
        x0 = 320 + sx * 70
        for k, (dx, dy) in enumerate(((50, 40), (70, -10), (30, 90))):
            ex, ey = x0 + sx * dx, 220 + dy
            tree += f'<path d="M{x0} 220L{ex} {ey}" fill="none" stroke="#C0605A" stroke-width="6" stroke-linecap="round"/>'
    alv = "".join(f'<circle cx="{320 + sx * (70 + dx)}" cy="{220 + dy}" r="12" fill="#F9D3CF" {SW3}/>' for sx in (-1, 1) for dx, dy in ((50, 40), (70, -10), (30, 90)))
    out = (f'<path d="M180 120C110 130 100 300 140 360C190 380 260 340 280 300L290 160Z" fill="#FBE0E3" {SW}/>'
           f'<path d="M460 120C530 130 540 300 500 360C450 380 380 340 360 300L350 160Z" fill="#FBE0E3" {SW}/>'
           f'<path data-p="trachea" d="M320 30V150" stroke="#C0605A" stroke-width="16" stroke-linecap="round" fill="none"/>'
           f'<path data-p="bronchi" d="M320 150L250 220M320 150L390 220" stroke="#C0605A" stroke-width="11" stroke-linecap="round" fill="none"/>'
           f'<g data-p="bronchioles">{tree}</g><g data-p="alveoli">{alv}</g>'
           f'<g data-p="dia"><path d="M100 400C200 340 440 340 540 400" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/></g>')
    for i, (t, y) in enumerate((("trachea", 60), ("two bronchi", 170), ("bronchioles", 250), ("alveoli (air sacs)", 320)), 1):
        out += f'<g data-p="l{i}">{label(560, y, t, size=25, anchor="start")}</g>'
    out += f'<g data-p="l5">{label(320, 444, "diaphragm", size=25, fill=RED)}</g>'
    return svg(760, 460, out)


def chest():
    """parts cage (ribs: data-o centre, BREATHE scales it), dia (diaphragm: DIA moves it down), air (arrows in / out), lin, lout (labels)"""
    out = (f'<g data-p="cage" data-o="50% 50%"><path d="M180 90C120 110 110 260 150 330H490C530 260 520 110 460 90Z" fill="#EEF2F8" {SW}/>'
           + "".join(f'<path d="M180 {130 + i * 40}C240 {150 + i * 40} 400 {150 + i * 40} 460 {130 + i * 40}" fill="none" stroke="#C9A27E" stroke-width="10" stroke-linecap="round"/>' for i in range(5))
           + f'<path d="M260 140C200 150 200 300 230 320H300V150Z M380 140C440 150 440 300 410 320H340V150Z" fill="#F7B2AC" {SW3}/></g>'
           f'<g data-p="dia"><path d="M150 350C250 300 390 300 490 350" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round"/></g>'
           f'<path d="M320 20V140" stroke="#C0605A" stroke-width="14" stroke-linecap="round"/>'
           f'<g data-p="air"><path d="M360 20V80" stroke="{BLUE}" stroke-width="8" stroke-linecap="round"/><path d="M346 66L360 86L374 66" fill="none" stroke="{BLUE}" stroke-width="8"/></g>'
           f'{label(560, 130, "intercostal", size=20, anchor="start")}{label(560, 156, "muscles", size=20, anchor="start")}{label(560, 340, "diaphragm", size=20, anchor="start", fill=RED)}'
           f'<g data-p="lin"><rect x="0" y="380" width="335" height="46" rx="23" fill="{BLUE}"/>{label(167, 410, "in: chest bigger, pressure falls", size=20, fill="#fff")}</g>'
           f'<g data-p="lout"><rect x="345" y="380" width="350" height="46" rx="23" fill="{GREY}"/>{label(520, 410, "out: chest smaller, pressure rises", size=20, fill="#fff")}</g>')
    return svg(700, 440, out)


BREATHE = [{"transform": "scale(1)"}, {"transform": "scale(1.07)", "offset": 0.45}, {"transform": "scale(1.07)", "offset": 0.55}, {"transform": "scale(1)"}]
DIA = [{"transform": "translateY(0)"}, {"transform": "translateY(30px)", "offset": 0.45}, {"transform": "translateY(30px)", "offset": 0.55}, {"transform": "translateY(0)"}]


def limewater():
    """parts p1, p2 (bubble paths: FLOW), milky (the breathed-out tube turns milky: SHOW), cloud (the room-air tube a little cloudy)"""
    tube = lambda x: f'<path d="M{x - 40} 120V320C{x - 40} 350 {x + 40} 350 {x + 40} 320V120" fill="#CFEAF6" {SW}/>'
    out = (tube(170) + tube(460) + f'<g data-p="cloud"><path d="M132 200V320C132 344 208 344 208 320V200Z" fill="#fff" opacity=".3"/>{label(216, 270, "slightly", size=19, anchor="start", fill=GREY)}{label(216, 294, "cloudy", size=19, anchor="start", fill=GREY)}</g>'
           f'<g data-p="milky"><path d="M422 200V320C422 344 498 344 498 320V200Z" fill="#FAFAF7"/>{label(506, 280, "milky!", size=24, anchor="start")}</g>'
           f'<path d="M150 40V300M440 40V300" stroke="{GREY}" stroke-width="6"/>'
           f'<path data-p="p1" d="M150 300V200" fill="none" stroke="none"/><path data-p="p2" d="M440 300V200" fill="none" stroke="none"/>'
           f''
           f'{label(170, 380, "room air (pump)", size=21)}{label(460, 380, "breathed-out air", size=21)}{label(315, 30, "clear limewater", size=19, fill=GREY)}')
    return svg(640, 400, out)


def gas_bars():
    """parts o1 o2 c1 c2 (bars: GROW), v1–v4 (values)"""
    base, k = 300, 10   # 1 % = 10 px
    out = f'<path d="M50 {base}H610" {SW}/>{label(180, 34, "oxygen", size=26)}{label(470, 34, "carbon dioxide", size=26)}'
    data = [("o1", 80, 21, "in", "#9DC3F2", "21%"), ("o2", 190, 16, "out", "#5F8FD9", "16%"), ("c1", 370, 0.04, "in", "#C9CFDA", "0.04%"), ("c2", 480, 4, "out", "#8A94A6", "4%")]
    for i, (p, x, v, w, col, txt) in enumerate(data, 1):
        h = max(3, v * k)
        out += (f'<g data-p="{p}" data-o="50% 100%"><rect x="{x}" y="{base - h:.0f}" width="80" height="{h:.0f}" rx="8" fill="{col}" {SW3}/></g>'
                f'{label(x + 40, base + 32, w, size=22)}<g data-p="v{i}">{label(x + 40, base - h - 12, txt, size=26)}</g>')
    return svg(640, 340, out)


def exchange():
    """parts po, pc (paths: oxygen into the blood, carbon dioxide out; FLOW), lo, lc (labels)"""
    out = (f'<circle cx="190" cy="200" r="140" fill="#FBE0E3" {SW}/>{label(160, 120, "alveolus", size=24)}'
           f'<path d="M420 20C380 120 380 260 420 380" fill="none" stroke="{INK}" stroke-width="64" stroke-linecap="round"/>'
           f'<path d="M420 20C380 120 380 260 420 380" fill="none" stroke="#F7B2AC" stroke-width="56" stroke-linecap="round"/>{label(520, 200, "capillary", size=22)}'
           f'<path data-p="po" d="M220 140C300 130 340 140 400 150" fill="none" stroke="none"/><path data-p="pc" d="M400 240C340 250 300 250 220 240" fill="none" stroke="none"/>'
           f'<g data-p="lo">{label(230, 172, "oxygen", size=22, fill=RED)}</g><g data-p="lc">{label(200, 290, "carbon dioxide", size=22, fill=GREY)}</g>'
           f'{label(190, 400, "walls one cell thick", size=20, fill=GREY)}')
    return svg(640, 410, out)


def mito_cell():
    """parts m1 m2 m3 (mitochondria: GLOW), glu (glucose in), o2 (oxygen in)"""
    m = lambda x, y, r, p: f'<g data-p="{p}"><g style="transform-box:view-box" transform="translate({x} {y}) rotate({r})"><ellipse rx="44" ry="20" fill="#F7B2AC" {SW3}/><path d="M-30 0q8-12 16 0t16 0 16 0" fill="none" stroke="#C0605A" stroke-width="3"/></g></g>'
    out = (f'<ellipse cx="300" cy="200" rx="250" ry="160" fill="#EEF7E8" {SW}/><circle cx="300" cy="200" r="46" fill="#B7CDF7" {SW3}/>'
           + m(170, 130, 20, "m1") + m(420, 140, -25, "m2") + m(300, 310, 5, "m3")
           + f'<g data-p="glu"><rect x="10" y="40" width="140" height="40" rx="20" fill="{YEL}" {SW3}/>{label(80, 67, "glucose", size=20)}</g>'
           f'<g data-p="o2"><rect x="470" y="40" width="120" height="40" rx="20" fill="#CFE2FA" {SW3}/>{label(530, 67, "oxygen", size=20)}</g>'
           f'{label(300, 395, "mitochondria release energy", size=22)}')
    return svg(600, 410, out)


def blood_tube():
    """parts plasma, wbc, rbc (layers: SHOW from the bottom), lp, lw, lr (labels)"""
    out = (f'<path d="M180 40V340C180 380 280 380 280 340V40" fill="#fff" {SW}/>'
           f'<g data-p="rbc"><path d="M184 200V340C184 374 276 374 276 340V200Z" fill="#C8102E"/></g>'
           f'<g data-p="wbc"><rect x="184" y="192" width="92" height="8" fill="#F4F1E8"/></g>'
           f'<g data-p="plasma"><rect x="184" y="70" width="92" height="122" fill="#F6D776"/></g>'
           f'<path d="M180 40V340C180 380 280 380 280 340V40" fill="none" {SW}/>'
           f'<g data-p="lp"><path d="M290 130H330" stroke="{GREY}" stroke-width="3"/>{label(340, 124, "plasma: about 55%", size=22, anchor="start")}{label(340, 150, "a yellow liquid", size=18, anchor="start", fill=GREY)}</g>'
           f'<g data-p="lw"><path d="M290 196H330" stroke="{GREY}" stroke-width="3"/>{label(340, 202, "white cells + platelets: about 1%", size=20, anchor="start")}</g>'
           f'<g data-p="lr"><path d="M290 280H330" stroke="{GREY}" stroke-width="3"/>{label(340, 286, "red blood cells: the rest", size=22, anchor="start")}</g>')
    return svg(720, 390, out)


def blood_cells():
    """parts rbc (front and side view), wbc (the white cell, data-o centre: ENGULF), germ (a pathogen: fades), plt (platelets), clot (the scab)"""
    out = (f'<g data-p="rbc"><circle cx="110" cy="120" r="70" fill="#E0483E" {SW}/><circle cx="110" cy="120" r="30" fill="#F28B82"/>'
           f'<path d="M60 260C60 236 80 230 110 244C140 230 160 236 160 260C160 284 140 290 110 276C80 290 60 284 60 260Z" fill="#E0483E" {SW3}/>'
           f'{label(110, 320, "red cell: no nucleus,", size=19)}{label(110, 344, "biconcave disc", size=19)}</g>'
           f'<g data-p="germ"><g transform="translate(380 120)"><ellipse rx="26" ry="14" fill="{GREEN}" {SW3}/><path d="M26 0l14-6M-26 0l-14 6" {SW3}/></g></g>'
           f'<g data-p="wbc" data-o="50% 50%"><path d="M300 120C300 60 360 50 380 70C410 50 460 70 450 120C460 170 410 190 380 170C350 190 300 180 300 120Z" fill="#EDE7F6" fill-opacity=".85" {SW}/>'
           f'<circle cx="345" cy="105" r="18" fill="#8E6BD8"/></g>{label(380, 250, "white cell:", size=19)}{label(380, 274, "phagocytosis", size=19)}'
           f'<g data-p="plt">' + "".join(f'<ellipse cx="{560 + dx}" cy="{110 + dy}" rx="10" ry="6" fill="#B07AD8" {SW3}/>' for dx, dy in ((0, 0), (24, 18), (-18, 26), (10, 44))) + '</g>'
           f'<g data-p="clot"><path d="M520 180H620" stroke="#8B3A2A" stroke-width="16" stroke-linecap="round"/></g>{label(590, 250, "platelets:", size=19)}{label(590, 274, "clots", size=19)}')
    return svg(680, 360, out)


ENGULF = [{"transform": "scale(1)"}, {"transform": "scale(1.25) translateX(20px)", "offset": 0.6}, {"transform": "scale(1.15) translateX(30px)"}]


def blood_groups():
    """parts d1–d4 (A, B, AB, O drops), arrows (from O negative to every group: DRAW), tag"""
    drop = lambda x, t, col: f'<g transform="translate({x} 150)"><path d="M0-70C30-30 50 0 50 24C50 52 28 70 0 70C-28 70-50 52-50 24C-50 0-30-30 0-70Z" fill="{col}" {SW}/>{label(0, 40, t, size=30, fill="#fff")}</g>'
    out = ""
    for i, (x, t) in enumerate(((80, "A"), (230, "B"), (380, "AB"), (530, "O−")), 1):
        out += f'<g data-p="d{i}">{drop(x, t, "#C8102E" if t != "O−" else "#8B0A1E")}</g>'
    out += (f'<path data-p="arrows" d="M500 250C420 320 160 320 80 250M500 250C440 300 290 300 230 250M500 250C470 280 410 280 380 250" fill="none" stroke="{INK}" stroke-width="4" stroke-dasharray="10 7"/>'
            f'<g data-p="tag"><rect x="100" y="300" width="440" height="44" rx="22" fill="#8B0A1E"/>{label(320, 329, "O negative: universal donor of red cells", size=21, fill="#fff")}</g>')
    return svg(640, 360, out)


LIBRARY.update({"skeleton": skeleton, "joints": joints, "model_arm": model_arm, "muscle_pair": muscle_pair, "airways": airways, "chest": chest, "limewater": limewater,
                "gas_bars": gas_bars, "exchange": exchange, "mito_cell": mito_cell, "blood_tube": blood_tube, "blood_cells": blood_cells, "blood_groups": blood_groups})


# ================================================================ Unit 3: ecosystems
def tree(x, y, k=1.0, col=GREEN):
    return f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><path d="M-6 0V-40H6V0Z" fill="#8B5A3C" {SW3}/><circle cx="0" cy="-62" r="34" fill="{col}" {SW3}/></g>'


def elephant(x, y, k=1.0):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="-30" rx="34" ry="24" fill="#B8BEC9" {SW3}/><circle cx="34" cy="-40" r="16" fill="#B8BEC9" {SW3}/>'
            f'<path d="M46-34C56-20 52-4 46 0" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><path d="M-20-8V0M10-8V0" stroke="{INK}" stroke-width="8" stroke-linecap="round"/></g>')


def zebra(x, y, k=1.0):
    return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="-30" rx="30" ry="16" fill="#fff" {SW3}/><path d="M-14-44V-16M-2-46V-14M10-44V-16" stroke="{INK}" stroke-width="4"/>'
            f'<path d="M24-38L40-58L48-52L34-30Z" fill="#fff" {SW3}/><path d="M38-62L46-52" stroke="{INK}" stroke-width="5"/><ellipse cx="50" cy="-58" rx="13" ry="8" fill="#fff" {SW3} style="transform-box:view-box" transform="rotate(35 50 -58)"/><circle cx="49" cy="-61" r="2" fill="{INK}"/><path d="M40-66L44-74L46-64" fill="#fff" {SW3}/><path d="M-18-16V0M18-16V0" stroke="{INK}" stroke-width="5" stroke-linecap="round"/></g>')


def levels():
    """parts pop, com, eco (population → community → ecosystem, nested: SHOW in turn), sun, rain"""
    out = (f'<g data-p="eco"><rect x="20" y="20" width="600" height="360" rx="30" fill="#EAF4FB" {SW}/>{label(320, 362, "ecosystem: community + light, water, temperature", size=21)}</g>'
           f'<g data-p="sun"><circle cx="570" cy="70" r="26" fill="{YEL}" {SW3}/></g><g data-p="rain"><path d="M60 60l-8 16M80 60l-8 16M100 60l-8 16" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/></g>'
           f'<g data-p="com"><rect x="60" y="90" width="520" height="230" rx="26" fill="#F2F8E8" {SW3}/>{tree(120, 300, 0.9)}{tree(530, 300, 0.8)}{zebra(422, 300, 1.1)}'
           f'{label(320, 116, "community: all the populations", size=21)}</g>'
           f'<g data-p="pop"><rect x="170" y="150" width="210" height="150" rx="22" fill="#FFF7E0" {SW3}/>{elephant(220, 280, 0.75)}{elephant(305, 280, 0.75)}{label(275, 176, "population", size=21)}</g>')
    return svg(640, 400, out)


def habitats():
    """parts f, g, d, w, s (forest, grassland, desert, freshwater, ocean panels: SHOW)"""
    kinds = [("f", "forest", "#CDEBB8", tree(0, 40, 0.8) + tree(36, 46, 0.6)), ("g", "grassland", "#EAF2C2", f'<path d="M-40 40q10-30 20 0q10-30 20 0q10-30 20 0q10-30 20 0" fill="none" stroke="{GREEN}" stroke-width="4"/><circle cx="34" cy="-30" r="14" fill="{YEL}" {SW3}/>'),
             ("d", "desert", "#F8E2B0", f'<path d="M-40 40Q0 0 40 40Z" fill="#E8C27A" {SW3}/><path d="M0 30V-20M0 0H-14V-12M0 -6H12V-18" fill="none" stroke="{GREEN}" stroke-width="7" stroke-linecap="round"/>'),
             ("w", "freshwater", "#D6ECF7", f'<ellipse cx="0" cy="20" rx="44" ry="16" fill="#7EC8F2" {SW3}/><path d="M-30 10q6-14 12 0" fill="none" stroke="{GREEN}" stroke-width="4"/>'),
             ("s", "ocean, coral reef", "#BFE0F4", f'<path d="M-46 0q12-8 24 0t24 0 24 0 24 0" fill="none" stroke="{BLUE}" stroke-width="4"/>{fish(0, 24, 0.7)}')]
    out = ""
    for i, (p, n, col, art) in enumerate(kinds):
        x = 20 + i * 124
        out += f'<g data-p="{p}"><rect x="{x}" y="60" width="114" height="170" rx="16" fill="{col}" {SW3}/><g transform="translate({x + 57} 140)">{art}</g>{label(x + 57, 262, n.split(",")[0], size=19)}</g>'
    return svg(640, 290, out)


def choice_chamber():
    """parts w1–w12 (woodlice: the moving ones go with CRAWL), dark (the damp dark half)"""
    import random
    out = (f'<rect x="40" y="60" width="560" height="260" rx="20" fill="#FFF7E0" {SW}/><g data-p="dark"><rect x="320" y="62" width="278" height="256" rx="18" fill="#5A4E46"/></g>'
           f'<path d="M320 60V320" stroke="{INK}" stroke-width="4" stroke-dasharray="10 8"/>{label(180, 44, "dry, light", size=22)}{label(460, 44, "damp, dark", size=22)}')
    rnd = random.Random(4)
    for i in range(12):
        x, y = 290 + rnd.randint(-30, 30), 120 + i * 15
        out += f'<g data-p="w{i + 1}"><ellipse cx="{x}" cy="{y}" rx="13" ry="8" fill="#9AA3B2" stroke="{INK}" stroke-width="2"/></g>'
    return svg(640, 340, out)


def crawl(i, dark=True):
    """keyframes for woodlouse i: wander, then end on the dark (or light) side"""
    import random
    r = random.Random(i); dx = r.randint(90, 230) * (1 if dark else -1); dy = r.randint(-40, 40)
    return [{"transform": "translate(0,0)"}, {"transform": f"translate({dx // 3}px,{-dy}px)", "offset": 0.35}, {"transform": f"translate({dx}px,{dy}px)"}]


def daisy_bars():
    """parts b1 b2 b3 (bars: GROW), v1 v2 v3"""
    base, k = 300, 15
    out = f'<path d="M60 {base}H600" {SW}/>{label(330, 30, "daisies per quadrat", size=22, fill=GREY)}'
    for i, (n, v, col) in enumerate((("full sun", 14, YEL), ("part shade", 8, "#C9D86B"), ("under trees", 2, GREEN)), 1):
        x = 110 + (i - 1) * 170; h = v * k
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{base - h}" width="110" height="{h}" rx="10" fill="{col}" {SW3}/></g>'
                f'{label(x + 55, base + 34, n, size=22)}<g data-p="v{i}">{label(x + 55, base - h - 12, v, size=30)}</g>')
    return svg(640, 350, out)


def adaptations():
    """parts mk (monkey), dl (dolphin), m1–m3, d1–d4 (labels)"""
    monkey = (f'<g transform="translate(150 190)"><path d="M0-20C60-20 70 60 40 90" fill="none" stroke="#8B5A3C" stroke-width="10" stroke-linecap="round"/>'
              f'<ellipse cx="0" cy="0" rx="34" ry="44" fill="#A86B42" {SW}/><circle cx="0" cy="-62" r="28" fill="#A86B42" {SW}/><ellipse cx="0" cy="-56" rx="16" ry="14" fill="#E8C29A"/>'
              f'<path d="M-30-14L-80-90M30-14L60-90" stroke="#A86B42" stroke-width="14" stroke-linecap="round"/><path d="M-90-96H60" stroke="#8B5A3C" stroke-width="10" stroke-linecap="round"/></g>')
    dolphin = (f'<g transform="translate(470 190)"><path d="M-120 10C-80-40 40-50 100-10C120 0 130 10 140 14C110 20 60 40-60 40C-90 40-110 30-120 10Z" fill="#7FA6C9" {SW}/>'
               f'<path d="M-120 10L-160-20L-150 20L-160 50Z" fill="#7FA6C9" {SW3}/><path d="M0-40L20-74L40-36" fill="#7FA6C9" {SW3}/><circle cx="90" cy="-8" r="5" fill="{INK}"/><circle cx="40" cy="-38" r="5" fill="#fff" {SW3}/></g>')
    out = f'<g data-p="mk">{monkey}{label(150, 330, "forest monkey", size=24)}</g><g data-p="dl">{dolphin}{label(470, 330, "dolphin", size=24)}</g>'
    return svg(640, 350, out)


def seed_vault():
    """parts jars (SHOW), therm (the −20 °C tag), dark (lights go out)"""
    out = (f'<path d="M40 330V120L320 30L600 120V330Z" fill="#EEF2F8" {SW}/><rect x="270" y="230" width="100" height="100" rx="8" fill="#5A6478" {SW3}/>'
           f'<g data-p="jars">' + "".join(f'<g transform="translate({90 + c * 70} {150 + r * 70})"><rect x="-22" y="-26" width="44" height="52" rx="8" fill="#fff" {SW3}/><circle cx="-6" cy="6" r="4" fill="#B9773C"/><circle cx="6" cy="10" r="4" fill="#B9773C"/><rect x="-16" y="-16" width="32" height="8" fill="{YEL}"/></g>' for r in range(2) for c in range(3) if not (c == 2 and r == 1)) + '</g>'
           f'<g data-p="dark"><path d="M42 330V122L320 32L598 122V330Z" fill="#1B2433" opacity=".35"/></g>'
           f'<g data-p="therm"><rect x="410" y="150" width="170" height="54" rx="27" fill="{BLUE}"/>{label(495, 186, "about −20 °C", size=24, fill="#fff")}</g>'
           f'{label(495, 240, "dark, dry, cold", size=21)}')
    return svg(640, 350, out)


def banyan():
    """parts t (tree), b (bats), o (owl and hawk), x (the cross on the tree), a1 a2 (arrows); fade b and o with FADE"""
    out = (f'<g data-p="tr"><path d="M99 290V218H121V290Z" fill="#8B5A3C" {SW}/><circle cx="110" cy="178" r="61" fill="{GREEN}" {SW}/></g>{label(170, 300, "banyan tree", size=22, anchor="start")}'
           f'<g data-p="b"><g transform="translate(320 170)"><path d="M-40 0C-30-20-10-14 0-4C10-14 30-20 40 0C24-2 10 8 0 10C-10 8-24-2-40 0Z" fill="#4A3A5C" {SW3}/></g>{label(320, 230, "bats", size=22)}</g>'
           f'<g data-p="o"><g transform="translate(520 160)"><ellipse rx="30" ry="40" fill="#A86B42" {SW3}/><circle cx="-10" cy="-14" r="8" fill="#fff" {SW3}/><circle cx="10" cy="-14" r="8" fill="#fff" {SW3}/><path d="M-4 0l4 8 4-8" fill="{ORANGE}"/></g>{label(520, 230, "owls, hawks", size=22)}</g>'
           f'<path data-p="a1" d="M180 170H270" stroke="{INK}" stroke-width="5" fill="none"/><path data-p="a2" d="M370 170H470" stroke="{INK}" stroke-width="5" fill="none"/>'
           f'<g data-p="x"><path d="M50 140L170 280M170 140L50 280" stroke="{RED}" stroke-width="12" stroke-linecap="round"/></g>')
    return svg(640, 370, out)


FADE = [{"opacity": 1}, {"opacity": 0.2}]


def fragments():
    """parts road (DRAW), r2 (the second road), split (the gap), ani (animals stuck)"""
    out = (f'<rect x="30" y="40" width="580" height="280" rx="24" fill="#CDEBB8" {SW}/>' + "".join(tree(x, y, 0.6) for x, y in ((90, 120), (200, 150), (420, 130), (540, 160), (130, 280), (480, 290), (300, 250)))
           + f'<path data-p="road" d="M320 40V320" stroke="#5A6478" stroke-width="36" fill="none"/><path data-p="r2" d="M30 200H610" stroke="#5A6478" stroke-width="30" fill="none"/>'
           f'<path d="M320 40V320M30 200H610" stroke="#fff" stroke-width="3" stroke-dasharray="14 12" opacity=".8"/>')
    return svg(640, 340, out)


def two_jars():
    """parts green (the fertiliser jar turns green: SHOW), drops (fertiliser drops: FALL), sun"""
    jar = lambda x: f'<path d="M{x - 80} 100V300C{x - 80} 330 {x + 80} 330 {x + 80} 300V100" fill="#DCEFF6" {SW}/>'
    out = (jar(160) + jar(460) + f'<g data-p="green"><path d="M383 160V300C383 326 537 326 537 300V160Z" fill="#5FB84A" opacity=".9"/>' + "".join(f'<circle cx="{410 + i * 22}" cy="{176 + (i % 3) * 30}" r="9" fill="#3E8F33"/>' for i in range(6)) + '</g>'
           f'<path d="M80 160H240M380 160H540" stroke="{BLUE}" stroke-width="3" opacity=".6"/>'
           f'<g data-p="drops"><path d="M460 30C470 46 474 56 460 64C446 56 450 46 460 30Z" fill="{ORANGE}" {SW3}/></g>'
           f'<g data-p="sun"><circle cx="310" cy="50" r="28" fill="{YEL}" {SW3}/></g>'
           f'{label(160, 350, "pond water", size=22)}{label(460, 350, "+ fertiliser", size=22)}')
    return svg(640, 370, out)


FALL = [{"opacity": 0, "transform": "translateY(-30px)"}, {"opacity": 1, "transform": "translateY(0)", "offset": 0.3}, {"opacity": 1, "transform": "translateY(110px)", "offset": 0.9}, {"opacity": 0, "transform": "translateY(120px)"}]


def mercury():
    """parts c1–c4 (food chain steps: SHOW), m1–m4 (mercury dots, more each step: GROW)"""
    out = ""
    bird = lambda x, y: f'<g transform="translate({x} {y})"><ellipse rx="26" ry="16" fill="#fff" {SW3}/><circle cx="24" cy="-14" r="11" fill="#fff" {SW3}/><path d="M34-14l14 4-14 4Z" fill="{ORANGE}"/><path d="M-10-6l-24-18 30 8Z" fill="#D7DEEA" {SW3}/></g>'
    pics = [f'<circle cx="0" cy="0" r="7" fill="{GREEN}"/><circle cx="18" cy="8" r="5" fill="{GREEN}"/><circle cx="-16" cy="10" r="6" fill="{GREEN}"/>', fish(0, 0, 0.6), fish(0, 0, 1.0), bird(0, 0)]
    names = [("plankton", 1), ("small fish", 3), ("large fish", 7), ("fish-eating bird", 14)]
    for i, (n, dots) in enumerate(names, 1):
        x = 20 + (i - 1) * 155
        out += (f'<g data-p="c{i}"><rect x="{x}" y="70" width="140" height="190" rx="18" fill="#fff" {SW3}/><g transform="translate({x + 70} 112)">{pics[i - 1]}</g>{label(x + 70, 290, n, size=20)}'
                f'<g data-p="m{i}" data-o="50% 100%">' + "".join(f'<circle cx="{x + 24 + (d % 5) * 23}" cy="{240 - (d // 5) * 23}" r="9" fill="#8A94A6" stroke="{INK}" stroke-width="2"/>' for d in range(dots)) + '</g></g>')
        if i < 4: out += f'<path d="M{x + 144} 160H{x + 151}" stroke="{INK}" stroke-width="5"/>'
    out += label(320, 40, "mercury builds up along the food chain", size=22)
    return svg(640, 310, out)


LIBRARY.update({"levels": levels, "habitats": habitats, "choice_chamber": choice_chamber, "daisy_bars": daisy_bars, "adaptations": adaptations, "seed_vault": seed_vault,
                "banyan": banyan, "fragments": fragments, "two_jars": two_jars, "mercury": mercury})


# ================================================================ Unit 4: atoms
PROT, NEUT, ELEC = "#E0483E", "#B8BEC9", "#2F6FEB"


def nucleus(cx, cy, p, n, r=9):
    """protons and neutrons packed in a small cluster"""
    import math
    out, items = "", ["p"] * p + ["n"] * n
    for i, kind in enumerate(items):
        a, rr = i * 2.4, r * 0.9 * math.sqrt(i)
        x, y = cx + rr * math.cos(a), cy + rr * math.sin(a)
        out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{PROT if kind == "p" else NEUT}" stroke="{INK}" stroke-width="2"/>'
        if kind == "p": out += f'<path d="M{x - 4:.1f} {y:.1f}h8M{x:.1f} {y - 4:.1f}v8" stroke="#fff" stroke-width="2"/>'
    return out


def atom(p, n, shells, name="", cx=200, cy=200, R0=70, dR=55, nr=9):
    """an atom: nucleus, shells (s1, s2, s3: turn with SPIN) with their electrons; parts nuc, s1…, lab"""
    import math
    out = ""
    for k, ne in enumerate(shells, 1):
        R = R0 + (k - 1) * dR
        out += f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>'
        out += f'<g data-p="s{k}" data-o="50% 50%"><circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="none"/>' + "".join(
            f'<circle cx="{cx + R * math.cos(2 * math.pi * j / ne - math.pi / 2):.1f}" cy="{cy + R * math.sin(2 * math.pi * j / ne - math.pi / 2):.1f}" r="10" fill="{ELEC}" stroke="{INK}" stroke-width="2"/>'
            f'<path d="M{cx + R * math.cos(2 * math.pi * j / ne - math.pi / 2) - 4:.1f} {cy + R * math.sin(2 * math.pi * j / ne - math.pi / 2):.1f}h8" stroke="#fff" stroke-width="2"/>'
            for j in range(ne)) + '</g>'
    out += f'<g data-p="nuc">{nucleus(cx, cy, p, n, r=nr)}</g>'
    if name: out += f'<g data-p="lab">{label(cx, cy + R0 + (len(shells) - 1) * dR + 40, name, size=24)}</g>'
    return out


def helium():
    """parts nuc, s1 (SPIN), lp, ln, le (labels for proton, neutron, electron)"""
    out = atom(2, 2, [2], cx=200, cy=190, R0=150, nr=18)
    out += (f'<g data-p="lp"><circle cx="440" cy="80" r="12" fill="{PROT}" {SW3}/>{label(466, 88, "proton: positive (+)", size=24, anchor="start")}</g>'
            f'<g data-p="ln"><circle cx="440" cy="150" r="12" fill="{NEUT}" {SW3}/>{label(466, 158, "neutron: no charge", size=22, anchor="start")}</g>'
            f'<g data-p="le"><circle cx="440" cy="220" r="12" fill="{ELEC}" {SW3}/>{label(466, 228, "electron: negative (−)", size=22, anchor="start")}</g>'
            f'{label(200, 372, "helium: mostly empty space", size=22)}')
    return svg(720, 380, out)


SPIN_SLOW = [{"transform": "rotate(0deg)"}, {"transform": "rotate(360deg)"}]


def bricks():
    """parts h, he (one-stud and two-stud blocks), city (a small build of many blocks)"""
    blk = lambda x, y, n, col: f'<g transform="translate({x} {y})"><rect x="0" y="0" width="{n * 40}" height="40" rx="5" fill="{col}" {SW3}/>' + "".join(f'<rect x="{8 + 40 * i}" y="-10" width="24" height="12" rx="3" fill="{col}" {SW3}/>' for i in range(n)) + '</g>'
    out = (f'<g data-p="h">{blk(60, 120, 1, "#9DC3F2")}{label(80, 200, "hydrogen", size=22)}</g><g data-p="he">{blk(170, 120, 2, YEL)}{label(210, 200, "helium", size=22)}</g>'
           f'<g data-p="city">' + blk(330, 240, 2, YEL) + blk(410, 240, 1, "#9DC3F2") + blk(450, 240, 3, "#F7B2AC") + blk(350, 190, 3, "#7BC46B") + blk(470, 190, 2, YEL) + blk(380, 140, 2, "#F7B2AC") + blk(460, 140, 1, "#9DC3F2") + blk(400, 90, 2, "#7BC46B")
           + f'{label(470, 320, "a few kinds build everything", size=22)}</g>')
    return svg(640, 340, out)


def balloon_water():
    """parts bal (balloon: comes close with NEAR), straight, bent (the water stream), minus"""
    out = (f'<rect x="60" y="20" width="80" height="40" rx="8" fill="{GREY}" {SW3}/><rect x="88" y="56" width="24" height="20" fill="{GREY}" {SW3}/>'
           f'<g data-p="straight"><path d="M100 80V330" stroke="#7EC8F2" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
           f'<g data-p="bent"><path d="M100 80C100 180 120 230 190 330" stroke="#7EC8F2" stroke-width="10" stroke-linecap="round" fill="none"/></g>'
           f'<g data-p="bal"><g transform="translate(430 190)"><ellipse rx="70" ry="88" fill="{RED}" {SW}/><path d="M0 88l-10 18h20Z" fill="{RED}" {SW3}/><path d="M0 106C10 140-10 160 0 190" fill="none" {SW3}/>'
           f'<g data-p="minus">' + "".join(f'<path d="M{dx - 9} {dy}h18" stroke="#fff" stroke-width="5" stroke-linecap="round"/>' for dx, dy in ((-30, -30), (10, -40), (-20, 10), (25, 0), (-5, 40), (30, 40))) + '</g></g></g>'
           f'{label(40, 362, "thin stream of water", size=21, anchor="start")}')
    return svg(620, 380, out)


NEAR = [{"transform": "translateX(0)"}, {"transform": "translateX(-120px)"}]


def charges():
    """parts r1 r2 (like charges: REPEL apart), a1 a2 (opposite: ATTRACT together)"""
    ball = lambda x, y, s, col, p: f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="34" fill="{col}" {SW}/>{label(x, y + 12, s, size=34, fill="#fff")}</g>'
    out = (label(170, 40, "like charges repel", size=24) + ball(120, 120, "−", ELEC, "r1") + ball(220, 120, "−", ELEC, "r2")
           + label(470, 40, "opposite charges attract", size=24) + ball(390, 120, "+", PROT, "a1") + ball(550, 120, "−", ELEC, "a2"))
    return svg(640, 190, out)


APART_L, APART_R = [{"transform": "translateX(0)"}, {"transform": "translateX(-60px)"}], [{"transform": "translateX(0)"}, {"transform": "translateX(60px)"}]
TOG_L, TOG_R = [{"transform": "translateX(0)"}, {"transform": "translateX(38px)"}], [{"transform": "translateX(0)"}, {"transform": "translateX(-38px)"}]


def sodium():
    """parts nuc, s1 s2 s3 (shells), out1 (the single outer electron, leaves with LEAVE), lab"""
    return svg(640, 420, atom(11, 12, [2, 8, 1], cx=230, cy=210, R0=60, dR=60) + f'{label(520, 120, "sodium: 11 protons", size=24)}{label(520, 160, "2, 8, 1", size=30, fill=ELEC)}')


def carbon():
    """parts nuc, s1 s2"""
    return svg(640, 380, atom(6, 6, [2, 4], cx=230, cy=190, R0=70, dR=70) + f'{label(520, 120, "carbon: 6 protons", size=24)}{label(520, 160, "2, 4", size=30, fill=ELEC)}{label(520, 200, "needs 4 more", size=22, fill=GREY)}')


def hydrogen_pair():
    """parts a, b (two hydrogen atoms: JOIN them), share (the shared pair), lab"""
    import math
    one = lambda cx, p: (f'<g data-p="{p}"><circle cx="{cx}" cy="170" r="80" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>'
                         f'<circle cx="{cx}" cy="170" r="12" fill="{PROT}" {SW3}/><circle cx="{cx + (60 if p == "a" else -60)}" cy="170" r="10" fill="{ELEC}" stroke="{INK}" stroke-width="2"/></g>')
    return svg(640, 330, one(170, "a") + one(470, "b") + f'<g data-p="lab">{label(320, 300, "H₂: both shells full", size=24)}</g>')


JOIN_A, JOIN_B = [{"transform": "translateX(0)"}, {"transform": "translateX(105px)"}], [{"transform": "translateX(0)"}, {"transform": "translateX(-105px)"}]


def isotopes():
    """parts c12, c14"""
    return svg(640, 300, f'<g data-p="c12">{nucleus(170, 140, 6, 6, r=14)}{label(170, 250, "carbon-12: 6 neutrons", size=22)}</g>'
                         f'<g data-p="c14">{nucleus(470, 140, 6, 8, r=14)}{label(470, 250, "carbon-14: 8 neutrons", size=22)}</g>')


def models():
    """parts m1–m5 (Dalton 1803, Thomson 1904, Rutherford 1911, Bohr 1913, Schrödinger 1926)"""
    import math, random
    rnd = random.Random(2)
    pics = [f'<circle r="40" fill="#9AA3B2" {SW}/>',
            f'<circle r="40" fill="#F7B2AC" {SW}/>' + "".join(f'<circle cx="{rnd.randint(-26, 26)}" cy="{rnd.randint(-26, 26)}" r="7" fill="{ELEC}" stroke="{INK}" stroke-width="2"/>' for _ in range(7)),
            f'<ellipse rx="44" ry="18" fill="none" stroke="{GREY}" stroke-width="3"/><ellipse rx="18" ry="44" fill="none" stroke="{GREY}" stroke-width="3"/><circle r="7" fill="{PROT}"/><circle cx="44" r="6" fill="{ELEC}"/><circle cy="-44" r="6" fill="{ELEC}"/>',
            f'<circle r="24" fill="none" stroke="{GREY}" stroke-width="3"/><circle r="44" fill="none" stroke="{GREY}" stroke-width="3"/><circle r="7" fill="{PROT}"/><circle cx="24" r="6" fill="{ELEC}"/><circle cx="-44" r="6" fill="{ELEC}"/>',
            f'<circle r="44" fill="{ELEC}" opacity=".18"/><circle r="28" fill="{ELEC}" opacity=".22"/><circle r="7" fill="{PROT}"/>']
    names = [("Dalton", "1803", "solid ball"), ("Thomson", "1904", "plum pudding"), ("Rutherford", "1911", "nucleus"), ("Bohr", "1913", "shells"), ("Schrödinger", "1926", "electron cloud")]
    out = f'<path d="M30 230H700" stroke="{INK}" stroke-width="4"/>'
    for i, ((n, y, idea), pic) in enumerate(zip(names, pics), 1):
        x = 75 + (i - 1) * 145
        out += (f'<g data-p="m{i}"><g transform="translate({x} 120)">{pic}</g><circle cx="{x}" cy="230" r="9" fill="{YEL}" {SW3}/>'
                f'{label(x, 268, y, size=22)}{label(x, 296, n, size=21)}{label(x, 322, idea, size=18, fill=GREY)}</g>')
    return svg(730, 340, out)


def gold_foil():
    """parts beam (the alpha beam path), p1 (straight through), p2 p3 (deflected), p4 (bounced back), hits"""
    out = (f'<rect x="30" y="170" width="70" height="60" rx="8" fill="#5A6478" {SW3}/>{label(10, 262, "alpha source", size=19, anchor="start")}'
           f'<circle cx="360" cy="200" r="170" fill="none" stroke="{GREEN}" stroke-width="10" opacity=".5"/>{label(360, 395, "screen", size=19, fill=GREEN)}'
           f'<rect x="352" y="120" width="16" height="160" fill="{YEL}" {SW3}/>{label(360, 108, "gold foil", size=19)}'
           f'<path data-p="p1" d="M90 200H530" fill="none" stroke="none"/><path data-p="p2" d="M90 200H360L500 110" fill="none" stroke="none"/>'
           f'<path data-p="p3" d="M90 200H360L470 330" fill="none" stroke="none"/><path data-p="p4" d="M90 210H352L200 140" fill="none" stroke="none"/>')
    return svg(640, 410, out)


LIBRARY.update({"helium": helium, "bricks": bricks, "balloon_water": balloon_water, "charges": charges, "sodium": sodium, "carbon": carbon,
                "hydrogen_pair": hydrogen_pair, "isotopes": isotopes, "models": models, "gold_foil": gold_foil})


# ================================================================ Unit 5: mixtures and solubility
def matter_tree():
    """parts n0 (matter), n1 (pure substances), n2 (mixtures), n3 n4 (element, compound), n5 n6 (homogeneous, heterogeneous), lines l1–l6 (DRAW)"""
    box = lambda p, x, y, w, t, col: f'<g data-p="{p}"><rect x="{x - w / 2}" y="{y - 24}" width="{w}" height="48" rx="24" fill="{col}" {SW3}/>{label(x, y + 8, t, size=22)}</g>'
    lines = [("l1", 380, 64, 170, 126), ("l2", 380, 64, 580, 126), ("l3", 170, 174, 85, 246), ("l4", 170, 174, 255, 246), ("l5", 580, 174, 485, 246), ("l6", 580, 174, 680, 246)]
    out = "".join(f'<path data-p="{p}" d="M{a} {b}L{c} {d}" stroke="{GREY}" stroke-width="4" fill="none"/>' for p, a, b, c, d in lines)
    out += (box("n0", 380, 40, 150, "matter", "#fff") + box("n1", 170, 150, 230, "pure substances", "#CFE2FA") + box("n2", 580, 150, 160, "mixtures", "#FFE2B8")
            + box("n3", 85, 270, 160, "elements", "#E4ECF7") + box("n4", 255, 270, 170, "compounds", "#E4ECF7")
            + box("n5", 485, 270, 180, "homogeneous", "#FFF1DD") + box("n6", 680, 270, 180, "heterogeneous", "#FFF1DD"))
    return svg(780, 300, out)


def two_beakers_mix():
    """parts hetero (oil on water, layers you can see), homo (salt water, one even liquid), lh, lo (labels)"""
    beaker = lambda x: f'<path d="M{x - 90} 60V300C{x - 90} 320 {x + 90} 320 {x + 90} 300V60" fill="none" {SW}/>'
    out = (f'<g data-p="hetero"><path d="M72 170H248V300C248 316 72 316 72 300Z" fill="#9DD3F0"/><rect x="72" y="130" width="176" height="40" fill="#F7D046"/>'
           + "".join(f'<circle cx="{90 + i * 30}" cy="{220 + (i % 2) * 40}" r="7" fill="#8B5A3C"/>' for i in range(5)) + f'{beaker(160)}{label(160, 350, "heterogeneous", size=24)}{label(160, 378, "oil, soil and water", size=19, fill=GREY)}</g>'
           f'<g data-p="homo"><path d="M392 120H568V300C568 316 392 316 392 300Z" fill="#B9E0F2"/>{beaker(480)}{label(480, 350, "homogeneous", size=24)}{label(480, 378, "salt water, air, steel", size=19, fill=GREY)}</g>')
    return svg(640, 400, out)


def dissolve():
    """parts cube (the sugar cube: MELT), dots (solute particles spread in the water: SHOW), ls, lv (solute, solvent labels)"""
    import random
    r = random.Random(7)
    out = (f'<path d="M180 120H460V330C460 350 180 350 180 330Z" fill="#CFEAF6"/><path d="M180 60V330C180 350 460 350 460 330V60" fill="none" {SW}/>'
           f'<g data-p="cube" data-o="50% 100%"><rect x="290" y="270" width="60" height="56" rx="6" fill="#fff" {SW3}/></g>'
           f'<g data-p="dots">' + "".join(f'<circle cx="{r.randint(196, 444)}" cy="{r.randint(140, 320)}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>' for _ in range(26)) + '</g>'
           f'<g data-p="ls"><path d="M470 190H520" stroke="{GREY}" stroke-width="3"/>{label(530, 198, "solute: sugar", size=22, anchor="start")}</g>'
           f'<g data-p="lv"><path d="M470 280H520" stroke="{GREY}" stroke-width="3"/>{label(530, 288, "solvent: water", size=22, anchor="start")}</g>')
    return svg(760, 370, out)


MELT = [{"transform": "scale(1)", "opacity": 1}, {"transform": "scale(.2)", "opacity": 0}]


def purity_bar():
    """parts cu (the copper part of the bar: GROW from the left), v (the answer)"""
    out = (f'{label(320, 40, "bronze coin: 75 g", size=26)}<rect x="40" y="80" width="560" height="70" rx="14" fill="#E8D8B0" {SW}/>'
           f'<g data-p="cu" data-o="0% 50%"><rect x="40" y="80" width="{560 * 62 / 75:.0f}" height="70" rx="14" fill="#C8763A" {SW3}/>{label(40 + 560 * 62 / 75 / 2, 124, "copper 62 g", size=24, fill="#fff")}</g>'
           f'<g data-p="v"><rect x="120" y="190" width="400" height="56" rx="28" fill="{INK}"/>{label(320, 227, "62 ÷ 75 × 100 ≈ 82.7%", size=26, fill="#fff")}</g>')
    return svg(640, 270, out)


GROWX = [{"transform": "scaleX(0)"}, {"transform": "scaleX(1)"}]


def carats():
    """parts c24, c18 (bars: GROWX), v24, v18"""
    out = f'{label(320, 36, "percentage of gold", size=24, fill=GREY)}'
    for i, (k, pct) in enumerate(((24, 99.9), (18, 75))):
        y = 80 + i * 110
        out += (f'{label(140, y + 42, f"{k} carat", size=24, anchor="end")}<rect x="155" y="{y}" width="460" height="64" rx="12" fill="#fff" {SW3}/>'
                f'<g data-p="c{k}" data-o="0% 50%"><rect x="155" y="{y}" width="{460 * pct / 100:.0f}" height="64" rx="12" fill="#F2C230" {SW3}/></g>'
                f'<g data-p="v{k}">{label(155 + 460 * pct / 100 - 14, y + 42, f"{pct}%", size=26, anchor="end")}</g>')
    return svg(640, 300, out)


def separations():
    """parts m1–m5 (handpicking, sieving, filtration, evaporation, distillation: SHOW), drip (filtrate path: FLOW), steam (FLOAT)"""
    panel = lambda i, x, name, art: f'<g data-p="m{i}"><rect x="{x}" y="40" width="148" height="230" rx="16" fill="#fff" {SW3}/>{art}{label(x + 74, 302, name, size=21)}</g>'
    hand = f'<path d="M30 220h88" {SW3}/>' + "".join(f'<circle cx="{40 + i * 18}" cy="212" r="{6 if i % 2 else 10}" fill="#B9773C"/>' for i in range(5)) + f'<path d="M70 100l14 90M86 100l-6 90" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>'
    sieve = f'<path d="M20 130H128L110 170H38Z" fill="none" {SW3}/><path d="M38 150H110" stroke="{GREY}" stroke-dasharray="4 4" stroke-width="3"/>' + "".join(f'<circle cx="{50 + i * 14}" cy="{200 + (i % 3) * 10}" r="4" fill="#B9773C"/>' for i in range(5)) + f'<circle cx="60" cy="122" r="9" fill="#8B5A3C"/><circle cx="92" cy="122" r="9" fill="#8B5A3C"/>'
    filt = (f'<path d="M24 80H124L80 150V180H68V150Z" fill="#fff" {SW3}/><path d="M34 86H114L74 140Z" fill="#B9773C" opacity=".6"/><path data-p="drip" d="M74 184V236" fill="none" stroke="none"/>'
            f'<path d="M44 200V250H104V200" fill="#CFEAF6" {SW3}/>')
    evap = f'<path d="M24 190C24 230 124 230 124 190Z" fill="#CFEAF6" {SW3}/><path d="M40 248h68M60 230v18M88 230v18" {SW3}/><path d="M64 262q10-14 20 0" fill="{ORANGE}"/><g data-p="steam"><path d="M54 170q-8-14 0-28q8-14 0-28M90 170q-8-14 0-28q8-14 0-28" fill="none" stroke="{GREY}" stroke-width="4"/></g>'
    dist = f'<circle cx="34" cy="190" r="22" fill="#CFEAF6" {SW3}/><path d="M34 168V130L124 150" fill="none" {SW3}/><path d="M60 132L124 146" stroke="#9DC3F2" stroke-width="12"/><path d="M104 196V236H136V196" fill="#E8F6FB" {SW3}/><path d="M28 230q6-12 12 0" fill="{ORANGE}"/>'
    out = "".join(panel(i, 10 + (i - 1) * 158, n, f'<g transform="translate({10 + (i - 1) * 158} 0)">{a}</g>') for i, (n, a) in enumerate((("handpicking", hand), ("sieving", sieve), ("filtration", filt), ("evaporation", evap), ("distillation", dist)), 1))
    return svg(800, 320, out)


def chromatography():
    """parts water (soaks up: GROW from the bottom), ink (the black spot), y, r, b (dyes: RISE_Y/R/B), lab"""
    out = (f'<rect x="180" y="20" width="200" height="330" rx="6" fill="#fff" {SW}/><path d="M180 290H380" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>'
           f'<path d="M140 320H420V360H140Z" fill="#9DD3F0" {SW3}/>'
           f'<g data-p="water" data-o="50% 100%"><rect x="182" y="60" width="196" height="268" fill="#CFEAF6" opacity=".8"/></g>'
           f'<g data-p="ink"><circle cx="280" cy="290" r="14" fill="#1B2433"/></g>'
           f'<g data-p="b"><circle cx="280" cy="290" r="13" fill="{BLUE}"/></g><g data-p="r"><circle cx="280" cy="290" r="13" fill="{RED}"/></g><g data-p="y"><circle cx="280" cy="290" r="13" fill="#F2C230"/></g>'
           f'{label(400, 296, "pencil line", size=19, anchor="start", fill=GREY)}{label(430, 346, "water", size=19, anchor="start", fill=BLUE)}'
           f'<g data-p="lab">{label(400, 90, "yellow", size=21, anchor="start")}{label(400, 150, "red", size=21, anchor="start")}{label(400, 210, "blue", size=21, anchor="start")}</g>')
    return svg(560, 380, out)


RISE = lambda dy: [{"transform": "translateY(0)"}, {"transform": f"translateY(-{dy}px)"}]


def concentration():
    """parts low, high (beakers with few and many particles)"""
    import random
    r = random.Random(3)
    beak = lambda x, n, p, t: (f'<g data-p="{p}"><path d="M{x - 100} 100H{x + 100}V300C{x + 100} 316 {x - 100} 316 {x - 100} 300Z" fill="#FFF3C4"/><path d="M{x - 100} 60V300C{x - 100} 316 {x + 100} 316 {x + 100} 300V60" fill="none" {SW}/>'
                               + "".join(f'<circle cx="{r.randint(x - 86, x + 86)}" cy="{r.randint(116, 296)}" r="7" fill="{ORANGE}" stroke="{INK}" stroke-width="2"/>' for _ in range(n)) + f'{label(x, 350, t, size=24)}</g>')
    return svg(640, 370, beak(160, 6, "low", "lower concentration") + beak(480, 30, "high", "higher concentration"))


def saturated():
    """parts pile (undissolved sugar at the bottom: SHOW), cubes (1 cube at 10 °C, 3 at 40 °C)"""
    out = (f'<path d="M100 100H380V300C380 316 100 316 100 300Z" fill="#CFEAF6"/><path d="M100 60V300C100 316 380 316 380 300V60" fill="none" {SW}/>'
           + "".join(f'<circle cx="{120 + (i * 37) % 240}" cy="{130 + (i * 53) % 160}" r="6" fill="#fff" stroke="{INK}" stroke-width="2"/>' for i in range(20))
           + f'<g data-p="pile"><path d="M150 304C180 270 300 270 330 304Z" fill="#fff" {SW3}/>{label(240, 350, "no more will dissolve: saturated", size=21)}</g>')
    return svg(480, 370, out)


def kno3_curve():
    """parts curve (DRAW), p20, p60 (the two data points), drop (the 78 g that crystallises: SHOW)"""
    X = lambda t: 80 + t * 7.5   # 0–70 °C
    Y = lambda m: 320 - m * 2.2   # 0–120 g
    out = (f'<path d="M80 30V320H620" fill="none" {SW}/>' + "".join(f'<path d="M{X(t)} 320v8" {SW3}/>{label(X(t), 350, t, size=18)}' for t in (0, 20, 40, 60))
           + "".join(f'<path d="M72 {Y(m)}h8" {SW3}/>{label(66, Y(m) + 6, m, size=18, anchor="end")}' for m in (0, 40, 80, 120))
           + f'{label(350, 380, "temperature (°C)", size=20)}<text x="22" y="175" font-size="20" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 22 175)">mass dissolved in 100 g water (g)</text>'
           f'<path data-p="curve" d="M{X(0)} {Y(13)}C{X(20)} {Y(26)} {X(40)} {Y(50)} {X(60)} {Y(110)}" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
           f'<g data-p="p20"><circle cx="{X(20)}" cy="{Y(32)}" r="9" fill="{BLUE}" {SW3}/>{label(X(20) + 16, Y(32) + 34, "20 °C: 32 g", size=21, anchor="start")}</g>'
           f'<g data-p="p60"><circle cx="{X(60)}" cy="{Y(110)}" r="9" fill="{BLUE}" {SW3}/>{label(X(60) - 14, Y(110) - 14, "60 °C: 110 g", size=21, anchor="end")}</g>')
    return svg(640, 400, out)


LIBRARY.update({"matter_tree": matter_tree, "two_beakers_mix": two_beakers_mix, "dissolve": dissolve, "purity_bar": purity_bar, "carats": carats, "separations": separations,
                "chromatography": chromatography, "concentration": concentration, "saturated": saturated, "kno3_curve": kno3_curve})


# ================================================================ Unit 6: chemical reactivity
METAL = {"K": "#B8BEC9", "Na": "#C9CFDA", "Ca": "#E4E4E4", "Mg": "#D7DEEA", "Zn": "#A9B4C2", "Fe": "#7F8794", "Cu": "#C8763A", "Ag": "#DADFE6", "Au": "#F2C230"}


def burner(x, y):
    return (f'<g transform="translate({x} {y})"><rect x="-18" y="0" width="36" height="70" rx="4" fill="#5A6478" {SW3}/><rect x="-40" y="70" width="80" height="14" rx="4" fill="#5A6478" {SW3}/>'
            f'<path d="M0-70C18-40 16-10 0 0C-16-10-18-40 0-70Z" fill="#7EB6F2" opacity=".85"/><path d="M0-40C8-24 8-8 0 0C-8-8-8-24 0-40Z" fill="#2F6FEB" opacity=".7"/></g>')


def flame_test():
    """parts g (the dazzling white glow on magnesium), cu (copper's black surface), t1 t2 t3 (result tags)"""
    out = ""
    for i, (sym, name) in enumerate((("Mg", "magnesium"), ("Cu", "copper"), ("Au", "gold"))):
        x = 110 + i * 210
        out += (burner(x, 220) + f'<rect x="{x - 6}" y="60" width="12" height="110" rx="3" fill="{METAL[sym]}" {SW3}/>'
                f'<path d="M{x} 60V30" stroke="{GREY}" stroke-width="8" stroke-linecap="round"/>{label(x, 336, name, size=22)}')
    out += (f'<g data-p="g"><circle cx="110" cy="160" r="46" fill="#fff" opacity=".95"/><circle cx="110" cy="160" r="30" fill="#FFFBE0"/></g>'
            f'<g data-p="cu"><rect x="314" y="120" width="12" height="50" rx="3" fill="#1B2433"/></g>'
            f'<g data-p="t1"><rect x="40" y="358" width="140" height="36" rx="18" fill="{INK}"/>{label(110, 383, "burns white", size=18, fill="#fff")}</g>'
            f'<g data-p="t2"><rect x="250" y="358" width="140" height="36" rx="18" fill="#6B3E26"/>{label(320, 383, "turns black", size=18, fill="#fff")}</g>'
            f'<g data-p="t3"><rect x="460" y="358" width="140" height="36" rx="18" fill="#B08B00"/>{label(530, 383, "no change", size=18, fill="#fff")}</g>')
    return svg(640, 410, out)


SERIES = [("K", "potassium"), ("Na", "sodium"), ("Ca", "calcium"), ("Mg", "magnesium"), ("Zn", "zinc"), ("Fe", "iron"), ("Cu", "copper"), ("Ag", "silver"), ("Au", "gold")]


def series():
    """parts r1–r9 (each metal: SHOW top down), arrow, lt, lb (most / least reactive)"""
    out = f'<g data-p="arrow"><path d="M60 40V430" stroke="{RED}" stroke-width="10" stroke-linecap="round"/><path d="M42 410L60 440L78 410" fill="{RED}"/></g>'
    for i, (sym, name) in enumerate(SERIES, 1):
        y = 46 + (i - 1) * 46; w = 520 - (i - 1) * 40
        out += (f'<g data-p="r{i}"><rect x="100" y="{y}" width="{w}" height="38" rx="10" fill="{METAL[sym]}" {SW3}/>'
                f'{label(120, y + 27, sym, size=22, anchor="start")}{label(170, y + 27, name, size=21, anchor="start")}</g>')
    out += f'<g data-p="lt">{label(100, 30, "most reactive", size=20, anchor="start", fill=RED)}</g><g data-p="lb">{label(640, 440, "least reactive", size=20, anchor="end", fill=GREY)}</g>'
    return svg(660, 460, out)


def extraction():
    """parts f (blast furnace), co2 (its carbon dioxide: FLOAT), e (electrolysis cell), bub (oxygen bubbles: FLOW on path po)"""
    out = (f'<g data-p="f"><path d="M80 320L110 90H210L240 320Z" fill="#8B5A3C" {SW}/><path d="M120 280h80" stroke="{ORANGE}" stroke-width="16"/>{label(160, 350, "blast furnace", size=22)}</g>'
           f'<g data-p="co2"><rect x="110" y="30" width="110" height="40" rx="20" fill="#D7DEEA" {SW3}/>{label(165, 57, "CO₂", size=22)}</g>'
           f'<g data-p="e"><rect x="380" y="140" width="200" height="170" rx="10" fill="#FBE3B2" {SW}/><path d="M430 100V260M530 100V260" stroke="{INK}" stroke-width="12"/>'
           f'<path d="M430 100V60H530V100" fill="none" {SW3}/><rect x="460" y="44" width="40" height="30" rx="6" fill="{YEL}" {SW3}/><path data-p="po" d="M530 250V150" fill="none" stroke="none"/>'
           f'{label(480, 350, "electrolysis", size=22)}</g>')
    return svg(640, 370, out)


def water_metals():
    """parts kpath (potassium skates: K_SKATE), k (the potassium lump), cab (calcium's bubbles path), milky (calcium hydroxide), mgb (a few bubbles on magnesium)"""
    beak = lambda x: f'<path d="M{x - 90} 120H{x + 90}V320C{x + 90} 336 {x - 90} 336 {x - 90} 320Z" fill="#CFEAF6"/><path d="M{x - 90} 80V320C{x - 90} 336 {x + 90} 336 {x + 90} 320V80" fill="none" {SW}/>'
    out = (beak(110) + f'<g data-p="k"><ellipse cx="60" cy="118" rx="16" ry="9" fill="{METAL["K"]}" {SW3}/><path d="M60 100q8-14 0-24" stroke="{ORANGE}" stroke-width="5" fill="none"/></g>{label(110, 370, "potassium", size=22)}'
           + beak(320) + f'<g data-p="milky"><path d="M232 200H408V320C408 334 232 334 232 320Z" fill="#fff" opacity=".7"/></g><rect x="306" y="290" width="28" height="22" rx="4" fill="{METAL["Ca"]}" {SW3}/>'
           f'<path data-p="cab" d="M320 290V124" fill="none" stroke="none"/>{label(320, 370, "calcium", size=22)}'
           + beak(530) + f'<rect x="490" y="296" width="80" height="12" rx="4" fill="{METAL["Mg"]}" {SW3}/><path data-p="mgb" d="M530 296V124" fill="none" stroke="none"/>{label(530, 370, "magnesium", size=22)}')
    return svg(640, 390, out)


K_SKATE = [{"transform": "translate(0,0)"}, {"transform": "translate(60px,2px)", "offset": 0.25}, {"transform": "translate(20px,-2px)", "offset": 0.5}, {"transform": "translate(90px,1px)", "offset": 0.75}, {"transform": "translate(0,0)"}]


def h2_graph():
    """parts ca (calcium's curve: DRAW), mg (magnesium's line), lca, lmg (labels)"""
    X = lambda t: 90 + t * 100   # minutes 0–5
    Y = lambda v: 320 - v * 3    # cm³ 0–90
    out = (f'<path d="M90 30V320H620" fill="none" {SW}/>' + "".join(f'<path d="M{X(t)} 320v8" {SW3}/>{label(X(t), 350, t, size=18)}' for t in range(6))
           + "".join(f'<path d="M82 {Y(v)}h8" {SW3}/>{label(76, Y(v) + 6, v, size=18, anchor="end")}' for v in (0, 20, 40, 60, 80))
           + f'{label(355, 384, "time (minutes)", size=20)}<text x="24" y="175" font-size="20" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 24 175)">hydrogen (cm³)</text>'
           f'<path data-p="ca" d="M{X(0)} {Y(0)}C{X(0.6)} {Y(60)} {X(1.5)} {Y(80)} {X(5)} {Y(80)}" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round"/>'
           f'<path data-p="mg" d="M{X(0)} {Y(0)}L{X(5)} {Y(0.8)}" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linecap="round"/>'
           f'<g data-p="lca">{label(X(3.2), Y(80) - 16, "calcium: levels off at about 80 cm³", size=20)}</g><g data-p="lmg">{label(X(3.2), Y(0) - 18, "magnesium: less than 1 cm³", size=20, fill=BLUE)}</g>')
    return svg(640, 400, out)


def acid_tubes():
    """parts b1 b2 (bubble paths for magnesium and zinc: FLOW), l1 l2 l3"""
    tube = lambda x: f'<path d="M{x - 40} 80V300C{x - 40} 340 {x + 40} 340 {x + 40} 300V80" fill="none" {SW}/><path d="M{x - 38} 150V300C{x - 38} 336 {x + 38} 336 {x + 38} 300V150Z" fill="#E6F2D9"/>'
    out = ""
    for i, (x, sym, name, fizz) in enumerate(((140, "Mg", "magnesium", "vigorous fizzing"), (320, "Zn", "zinc", "slow fizzing"), (500, "Cu", "copper", "no reaction")), 1):
        out += tube(x) + f'<rect x="{x - 20}" y="296" width="40" height="16" rx="4" fill="{METAL[sym]}" {SW3}/><path data-p="b{i}" d="M{x} 294V156" fill="none" stroke="none"/>{label(x, 370, name, size=22)}<g data-p="l{i}">{label(x, 400, fizz, size=18, fill=GREY)}</g>'
    return svg(640, 420, out)


def temp_bars():
    """parts b1–b4 (GROW), v1–v4"""
    base, k = 300, 13
    out = f'<path d="M60 {base}H610" {SW}/>{label(335, 34, "temperature rise (°C)", size=22, fill=GREY)}'
    for i, (sym, name, v) in enumerate((("Mg", "magnesium", 18), ("Zn", "zinc", 6), ("Fe", "iron", 3), ("Cu", "copper", 0)), 1):
        x = 90 + (i - 1) * 130; h = max(2, v * k)
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{base - h}" width="90" height="{h}" rx="8" fill="{METAL[sym]}" {SW3}/></g>'
                f'{label(x + 45, base + 32, name, size=21)}<g data-p="v{i}">{label(x + 45, base - h - 12, v, size=28)}</g>')
    return svg(640, 350, out)


def displacement():
    """parts blue (the blue copper sulfate: FADE_BLUE), coat (brown copper on the zinc: SHOW), l1, l2 (results)"""
    beak = lambda x: f'<path d="M{x - 100} 80V310C{x - 100} 326 {x + 100} 326 {x + 100} 310V80" fill="none" {SW}/>'
    out = (f'<path d="M62 130H258V310C258 324 62 324 62 310Z" fill="#E8F2F8"/><g data-p="blue"><path d="M62 130H258V310C258 324 62 324 62 310Z" fill="#3A8FD9" opacity=".8"/></g>'
           f'<rect x="148" y="50" width="24" height="230" rx="4" fill="{METAL["Zn"]}" {SW3}/><g data-p="coat"><rect x="146" y="140" width="28" height="140" rx="4" fill="#B5652E" stroke="{INK}" stroke-width="2"/></g>'
           + beak(160) + f'{label(160, 360, "zinc in copper sulfate", size=20)}'
           f'<path d="M382 130H578V310C578 324 382 324 382 310Z" fill="#F4F7FA"/><rect x="468" y="50" width="24" height="230" rx="4" fill="{METAL["Cu"]}" {SW3}/>'
           + beak(480) + f'{label(480, 360, "copper in zinc sulfate", size=20)}'
           f'<g data-p="l1"><rect x="80" y="380" width="160" height="36" rx="18" fill="{GREEN}"/>{label(160, 405, "reaction!", size=19, fill="#fff")}</g>'
           f'<g data-p="l2"><rect x="380" y="380" width="200" height="36" rx="18" fill="{GREY}"/>{label(480, 405, "nothing happens", size=19, fill="#fff")}</g>')
    return svg(640, 430, out)


FADE_BLUE = [{"opacity": 1}, {"opacity": 0.12}]

LIBRARY.update({"flame_test": flame_test, "series": series, "extraction": extraction, "water_metals": water_metals, "h2_graph": h2_graph, "acid_tubes": acid_tubes,
                "temp_bars": temp_bars, "displacement": displacement})


# ================================================================ Unit 7: exothermic and endothermic changes
def TEMP(a, b):
    """keyframes for thermo_beaker's column: from a °C to b °C (scale 0–40 °C)"""
    return [{"transform": f"scaleY({a / 40:.3f})"}, {"transform": f"scaleY({b / 40:.3f})"}]


def thermo_beaker(liquid="#CFEAF6"):
    """parts col (thermometer column: PA with TEMP(a, b)), out (heat arrows leaving), in (heat arrows coming in), fizz (bubble path)"""
    wave = lambda x, y, d: f'<path d="M{x} {y}q{8 * d} -10 {16 * d} 0t{16 * d} 0t{16 * d} 0" fill="none" stroke-width="6" stroke-linecap="round"/>'
    head = lambda x, y, d: f'<path d="M{x + 48 * d} {y - 10}l{14 * d} 10l{-14 * d} 10" fill="none" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    tail = lambda x, y, d: f'<path d="M{x} {y - 10}l{-14 * d} 10l{14 * d} 10" fill="none" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
    out = (f'<path d="M170 150H430V350C430 366 170 366 170 350Z" fill="{liquid}"/><path d="M170 90V350C170 366 430 366 430 350V90" fill="none" {SW}/>'
           f'<path data-p="fizz" d="M260 340V160" fill="none" stroke="none"/>'
           f'<rect x="318" y="40" width="34" height="290" rx="17" fill="#fff" {SW3}/><circle cx="335" cy="330" r="26" fill="{RED}" {SW3}/>'
           f'<g data-p="col" data-o="50% 100%"><rect x="326" y="70" width="18" height="260" fill="{RED}"/></g>'
           + "".join(f'<path d="M352 {330 - t * 6.5}h14" {SW3}/>' for t in (0, 10, 20, 30, 40))
           + "".join(label(372, 336 - t * 6.5, t, size=16, anchor="start") for t in (0, 20, 40)) +
           f'<g data-p="out" stroke="{ORANGE}">' + "".join(wave(x, y, d) + head(x, y, d) for x, y, d in ((450, 200, 1), (450, 290, 1), (150, 200, -1), (150, 290, -1))) + '</g>'
           f'<g data-p="in" stroke="{BLUE}">' + "".join(wave(x, y, d) + tail(x, y, d) for x, y, d in ((520, 200, -1), (520, 290, -1), (80, 200, 1), (80, 290, 1))) + '</g>')
    return svg(600, 380, out)


def energy_profile(kind="exo"):
    """parts r (reactants), p (products), arr (energy change arrow), lab"""
    ry, py = (110, 250) if kind == "exo" else (250, 110)
    col = ORANGE if kind == "exo" else BLUE
    word = "energy released" if kind == "exo" else "energy taken in"
    tip = f'<path d="M290 {py - 16 if kind == "exo" else py + 16}l-14 {-16 if kind == "exo" else 16}h28Z" fill="{col}"/>' if False else ""
    out = (f'<path d="M50 30V330H540" fill="none" {SW}/><text x="26" y="180" font-size="20" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 26 180)">energy</text>'
           f'<g data-p="r"><path d="M80 {ry}H220" stroke="{INK}" stroke-width="8"/>{label(150, ry - 16, "reactants", size=21)}</g>'
           f'<g data-p="p"><path d="M360 {py}H500" stroke="{INK}" stroke-width="8"/>{label(430, py - 16, "products", size=21)}</g>'
           f'<g data-p="arr"><path d="M290 {ry}V{py - 22 if kind == "exo" else py + 22}" stroke="{col}" stroke-width="8"/>'
           f'<path d="M274 {py - 26 if kind == "exo" else py + 26}L290 {py}L306 {py - 26 if kind == "exo" else py + 26}Z" fill="{col}"/></g>'
           f'<g data-p="lab">{label(300, 370, word, size=22, fill=col)}</g>')
    return svg(560, 390, out)


def temp_chart():
    """parts b1–b4 (bars from the 20 °C start line: GROW), v1–v4"""
    Y = lambda t: 330 - t * 7   # 0–40 °C
    out = (f'<path d="M80 {Y(0)}V{Y(42)}" {SW}/><path d="M80 {Y(20)}H630" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/>'
           f'{label(640, Y(20) + 7, "start", size=18, anchor="start", fill=GREY)}'
           + "".join(f'<path d="M72 {Y(t)}h8" {SW3}/>{label(66, Y(t) + 6, t, size=17, anchor="end")}' for t in (0, 10, 20, 30, 40)))
    for i, (name, t) in enumerate((("calcium chloride", 38), ("neutralisation", 27), ("melting ice", 8), ("ammonium chloride", 12)), 1):
        x = 110 + (i - 1) * 128; top, bot = sorted((Y(20), Y(t))); col = ORANGE if t > 20 else BLUE
        o = "50% 100%" if t > 20 else "50% 0%"
        out += (f'<g data-p="b{i}" data-o="{o}"><rect x="{x}" y="{top}" width="88" height="{bot - top}" rx="6" fill="{col}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(x + 44, top - 10 if t > 20 else bot + 28, f"{t} °C", size=21)}</g>'
                f'{label(x + 44, Y(0) + 26 + (i % 2) * 22, name, size=17)}')
    return svg(700, 400, out)


LIBRARY.update({"thermo_beaker": thermo_beaker, "energy_profile": energy_profile, "temp_chart": temp_chart})


# ================================================================ Unit 8: forces and motion
def speeds():
    """parts s1–s5 (each bar: GROWX); the plane's bar is broken because it is far longer"""
    out = ""
    for i, (name, v, w) in enumerate((("walk", "1 m/s", 14), ("run", "3 m/s", 42), ("car", "15 m/s", 150), ("train", "30 m/s", 300), ("plane", "250 m/s", 440)), 1):
        y = 30 + (i - 1) * 64
        brk = f'<path d="M{150 + 300} {y - 4}l14 46M{150 + 316} {y - 4}l14 46" stroke="#FFFDF6" stroke-width="8"/>' if i == 5 else ""
        out += (f'{label(130, y + 30, name, size=22, anchor="end")}<g data-p="s{i}" data-o="0% 50%"><rect x="150" y="{y}" width="{w}" height="40" rx="8" fill="{[GREEN, GREEN, ORANGE, BLUE, RED][i - 1]}" {SW3}/>{brk}</g>'
                f'{label(150 + w + 14, y + 29, v, size=21, anchor="start")}')
    return svg(720, 350, out)


def speed_triangle():
    """parts cd, cs, ct (a hand covering d, s or t)"""
    out = (f'<path d="M200 30L360 300H40Z" fill="#FFF3D6" {SW}/><path d="M80 190H320M200 190V242M200 284V300" {SW}/>'
           f'{label(200, 160, "d", size=56)}{label(120, 270, "s", size=56)}{label(280, 270, "t", size=56)}{label(200, 272, "×", size=40, fill=GREY)}')
    cover = lambda p, x, y: f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="44" fill="{YEL}" opacity=".92" {SW3}/></g>'
    return svg(400, 320, out + cover("cd", 200, 142) + cover("cs", 120, 252) + cover("ct", 280, 252))


def track():
    """parts m1–m4 (distance covered in seconds 1–4: SHOW), d1–d4 (their labels), runner"""
    X = lambda d: 40 + d * 22   # metres 0–26
    out = f'<path d="M30 150H640" stroke="{GREY}" stroke-width="6"/><path d="M40 120V180" {SW}/>'
    pos = [0, 5, 11, 18, 26]
    for i in range(1, 5):
        a, b = X(pos[i - 1]), X(pos[i])
        out += (f'<g data-p="m{i}"><path d="M{a} 150H{b}" stroke="{[GREEN, BLUE, ORANGE, RED][i - 1]}" stroke-width="16" stroke-linecap="round"/><path d="M{b} 128V172" {SW3}/>'
                f'{label((a + b) / 2, 112, f"{pos[i] - pos[i - 1]} m", size=21)}{label(b, 205, f"{i} s", size=19, fill=GREY)}</g>')
    return svg(680, 230, out)


def dtg(xmax, ymax, xstep, ystep, xl, yl, lines, w=640, h=400, marks=()):
    """distance–time graph; lines = [(part, [(t, d), …], colour)]; marks = [(part, t, d, text)] — DRAW each line"""
    x0, y0, x1, y1 = 90, h - 70, w - 30, 30
    X = lambda t: x0 + t / xmax * (x1 - x0); Y = lambda d: y0 - d / ymax * (y0 - y1)
    out = f'<path d="M{x0} {y1}V{y0}H{x1}" fill="none" {SW}/>'
    t = 0
    while t <= xmax + 1e-9:
        out += f'<path d="M{X(t)} {y0}v8" {SW3}/>{label(X(t), y0 + 30, f"{t:g}", size=17)}'; t += xstep
    d = 0
    while d <= ymax + 1e-9:
        out += f'<path d="M{x0 - 8} {Y(d)}h8" {SW3}/>{label(x0 - 12, Y(d) + 6, f"{d:g}", size=17, anchor="end")}'; d += ystep
    out += f'{label((x0 + x1) / 2, h - 8, xl, size=19)}<text x="22" y="{(y0 + y1) / 2}" font-size="19" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 22 {(y0 + y1) / 2})">{yl}</text>'
    for p, pts, c in lines:
        out += f'<path data-p="{p}" d="M' + " L".join(f"{X(a):.1f} {Y(b):.1f}" for a, b in pts) + f'" fill="none" stroke="{c}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>'
    for p, a, b, txt in marks:
        out += f'<g data-p="{p}"><circle cx="{X(a):.1f}" cy="{Y(b):.1f}" r="8" fill="#fff" {SW3}/>{label(X(a) - 6, Y(b) - 16, txt, size=21, anchor="end")}</g>'
    return svg(w, h, out)


def lee_run():
    return dtg(3, 16, 0.5, 4, "time (hours)", "distance (km)", [("l1", [(0, 0), (1, 8)], BLUE), ("l2", [(1, 8), (1.5, 8)], BLUE), ("l3", [(1.5, 8), (3, 16)], BLUE)],
               marks=[("A", 0, 0, ""), ("B", 1, 8, "B"), ("C", 1.5, 8, "C"), ("D", 3, 16, "D")])


def chase():
    return dtg(160, 800, 20, 200, "time (s)", "distance (m)", [("ch", [(0, 0), (20, 400), (160, 400)], ORANGE), ("mn", [(0, 0), (160, 800)], BLUE)])


def cyclist():
    return dtg(100, 400, 20, 100, "time (s)", "distance (m)", [("c1", [(0, 0), (40, 200)], GREEN), ("c2", [(40, 200), (60, 200)], GREEN), ("c3", [(60, 200), (100, 300)], GREEN)])


def arrow(x, y, n, col, txt, size=21, up=False):
    """a force arrow from (x, y), n px long (negative = left / up when up=True), labelled"""
    if up:
        return (f'<path d="M{x} {y}V{y + n + (12 if n < 0 else -12)}" stroke="{col}" stroke-width="9"/><path d="M{x - 13} {y + n + (18 if n < 0 else -18)}L{x} {y + n}L{x + 13} {y + n + (18 if n < 0 else -18)}Z" fill="{col}"/>'
                f'{label(x + 18, y + n / 2 + 7, txt, size=size, anchor="start")}')
    s = 1 if n > 0 else -1
    return (f'<path d="M{x} {y}H{x + n - 12 * s}" stroke="{col}" stroke-width="9"/><path d="M{x + n - 20 * s} {y - 14}L{x + n} {y}L{x + n - 20 * s} {y + 14}Z" fill="{col}"/>'
            f'{label(x + n / 2, y - 18, txt, size=size)}')


def tug():
    """parts al, ar (5 N arrows), res (resultant 0 N tag)"""
    out = (f'<path d="M120 170H520" stroke="#B5833C" stroke-width="10" stroke-linecap="round"/><rect x="312" y="150" width="16" height="40" fill="{RED}"/>'
           f'{person(90, 230, 0.75) if False else ""}<circle cx="100" cy="170" r="26" fill="{BLUE}" {SW3}/><circle cx="540" cy="170" r="26" fill="{ORANGE}" {SW3}/>'
           f'<g data-p="al">{arrow(250, 100, -170, BLUE, "5 N")}</g><g data-p="ar">{arrow(390, 100, 170, ORANGE, "5 N")}</g>'
           f'<g data-p="res"><rect x="210" y="230" width="220" height="44" rx="22" fill="{INK}"/>{label(320, 260, "resultant 0 N", size=21, fill="#fff")}</g>')
    return svg(640, 290, out)


def cones():
    """parts c1 (narrow cone), c2 (wide cone) — PA with DROP_FAST / DROP_SLOW; a1, a2 air-resistance arrows"""
    out = (f'<path d="M40 420H600" {SW}/>'
           f'<g data-p="c1"><path d="M150 40L190 110H110Z" fill="{BLUE}" {SW3}/><g data-p="a1">{arrow(150, 170, -40, RED, "", up=True)}</g></g>'
           f'<g data-p="c2"><path d="M430 40L520 110H340Z" fill="{ORANGE}" {SW3}/><g data-p="a2">{arrow(430, 190, -75, RED, "", up=True)}</g></g>'
           f'{label(150, 450, "narrow", size=21)}{label(430, 450, "wide", size=21)}')
    return svg(640, 470, out)


DROP_FAST = [{"transform": "translateY(0)"}, {"transform": "translateY(310px)", "easing": "ease-in"}]
DROP_SLOW = [{"transform": "translateY(0)"}, {"transform": "translateY(310px)"}]


def box_forces():
    """parts r1 (100 N), r2 (50 N), l1 (180 N), res (resultant 30 N left)"""
    out = (f'<path d="M40 300H600" {SW}/><rect x="250" y="170" width="140" height="130" rx="8" fill="#D9A066" {SW}/>'
           f'<g data-p="r1">{arrow(390, 200, 150, BLUE, "100 N")}</g><g data-p="r2">{arrow(390, 270, 90, BLUE, "50 N")}</g>'
           f'<g data-p="l1">{arrow(250, 235, -200, ORANGE, "180 N")}</g>'
           f'<g data-p="res">{arrow(330, 90, -100, RED, "resultant 30 N left", size=22)}</g>')
    return svg(640, 330, out)


def door():
    """top view: parts far (push near the edge), near (push near the hinge), leaf (the door: SWING_OPEN)"""
    out = (f'<path d="M60 100H130M570 100H640" stroke="{INK}" stroke-width="14"/><circle cx="140" cy="100" r="12" fill="{INK}"/>{label(140, 60, "hinge", size=20)}'
           f'<g data-p="leaf" data-o="0% 50%"><rect x="140" y="92" width="420" height="16" rx="4" fill="#B5833C" {SW3}/></g>'
           f'<g data-p="far">{arrow(520, 260, -130, GREEN, "easy", up=True)}</g><g data-p="near">{arrow(200, 260, -130, RED, "hard", up=True)}</g>')
    return svg(680, 290, out)


GONE = [{"opacity": 1}, {"opacity": 0}]
SWING_OPEN = [{"transform": "rotate(0deg)"}, {"transform": "rotate(28deg)"}]


def coins_ruler():
    """parts tilt (ruler tipping left, coin at 10 cm: TIP), flat (balanced, coin at 20 cm), lt, lf (labels)"""
    coin = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="20" ry="8" fill="{YEL}" {SW3}/>'
    beam = lambda right: (f'<rect x="60" y="150" width="520" height="16" rx="4" fill="#E9D3A6" {SW3}/>'
                          + "".join(f'<path d="M{320 + k * 12} 150v8" stroke="{INK}" stroke-width="2"/>' for k in range(-21, 22, 5))
                          + coin(200, 142) + coin(200, 126) + coin(320 + right * 12, 142))
    out = (f'<path d="M320 166L292 230H348Z" fill="{GREY}" {SW3}/>'
           f'<g data-p="tilt" data-o="260px 40px">{beam(10)}</g><g data-p="flat">{beam(20)}</g>'
           f'<g data-p="lt">{label(320, 280, "coin at 10 cm: tips left", size=21, fill=RED)}</g><g data-p="lf">{label(320, 280, "coin at 20 cm: balances", size=21, fill=GREEN)}</g>'
           f'{label(200, 100, "2 coins at 10 cm", size=19)}')
    return svg(640, 300, out)


LIBRARY.update({"speeds": speeds, "speed_triangle": speed_triangle, "track": track, "lee_run": lee_run, "chase": chase, "cyclist": cyclist, "tug": tug, "cones": cones,
                "box_forces": box_forces, "door": door, "coins_ruler": coins_ruler})


# ================================================================ Unit 11: magnetism
def bar(x, y, w=180, h=48, flip=False):
    """a bar magnet, N red / S blue (absolute coordinates)"""
    a, b = (("S", BLUE), ("N", RED)) if flip else (("N", RED), ("S", BLUE))
    return (f'<rect x="{x}" y="{y}" width="{w / 2}" height="{h}" fill="{a[1]}" {SW3}/><rect x="{x + w / 2}" y="{y}" width="{w / 2}" height="{h}" fill="{b[1]}" {SW3}/>'
            f'{label(x + w / 4, y + h / 2 + 10, a[0], size=28, fill="#fff")}{label(x + 3 * w / 4, y + h / 2 + 10, b[0], size=28, fill="#fff")}')


def poles():
    """parts al, ar (attracting pair: NEAR_L / NEAR_R), rl, rr (repelling pair: APART_L / APART_R), la, lr (labels)"""
    out = (f'<g data-p="al">{bar(60, 60)}</g><g data-p="ar">{bar(330, 60)}</g><g data-p="la">{label(300, 150, "unlike poles attract", size=22, fill=GREEN)}</g>'
           f'<g data-p="rl">{bar(60, 210)}</g><g data-p="rr">{bar(330, 210, flip=True)}</g><g data-p="lr">{label(300, 300, "like poles repel", size=22, fill=RED)}</g>')
    return svg(600, 320, out)


PULL_L = [{"transform": "translateX(0)"}, {"transform": "translateX(44px)"}]
PULL_R = [{"transform": "translateX(0)"}, {"transform": "translateX(-44px)"}]
PUSH_L = [{"transform": "translateX(0)"}, {"transform": "translateX(-40px)"}]
PUSH_R = [{"transform": "translateX(0)"}, {"transform": "translateX(40px)"}]


def magnet_pick():
    """parts mag (the magnet coming down: LOWER), nail, clip (jump up: JUMP), names"""
    out = (f'<path d="M30 330H610" {SW}/>'
           f'<g data-p="mag"><path d="M200 20H440V70H390V50H250V70H200Z" fill="{RED}" {SW3}/></g>'
           f'<g data-p="nail"><path d="M70 300H150l12 8-12 8H70Z" fill="#8F99A8" {SW3}/></g>'
           f'<g data-p="clip"><path d="M190 300h60a10 10 0 0 1 0 20h-50a8 8 0 0 1 0-14h40" fill="none" stroke="#8F99A8" stroke-width="6"/></g>'
           f'<circle cx="320" cy="316" r="16" fill="{METAL["Cu"]}" {SW3}/><rect x="392" y="270" width="36" height="60" rx="8" fill="#C9CFDA" {SW3}/>'
           f'<path d="M480 318h70" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/><ellipse cx="560" cy="318" rx="14" ry="9" fill="{BLUE}"/>'
           + "".join(label(x, 360 + 24 * (i % 2), t, size=17) for i, (x, t) in enumerate(((110, "iron nail"), (220, "steel clip"), (320, "copper coin"), (410, "aluminium can"), (530, "plastic spoon")))))
    return svg(640, 400, out)


LOWER = [{"transform": "translateY(-10px)"}, {"transform": "translateY(80px)"}]
JUMP = lambda dx, dy: [{"transform": "translate(0,0)"}, {"transform": f"translate({dx}px,{dy}px)"}]


def field():
    """parts f1–f4 (field lines above and below: DRAW), dots (filings near the poles)"""
    out = ""
    for i, h in enumerate((60, 120, 180), 1):
        out += (f'<path data-p="f{i}" d="M220 190C{220 - h * 1.0} {190 - h} {420 + h * 1.0} {190 - h} 420 190" fill="none" stroke="{GREY}" stroke-width="4"/>'
                f'<path data-p="g{i}" d="M220 210C{220 - h * 1.0} {210 + h} {420 + h * 1.0} {210 + h} 420 210" fill="none" stroke="{GREY}" stroke-width="4"/>')
    out += bar(220, 176, 200, 48)
    out += (f'<g data-p="dots">' + "".join(f'<path d="M{x} {y}l8 3" stroke="{INK}" stroke-width="3"/>' for x, y in
                                           ((200, 170), (196, 230), (186, 150), (182, 250), (440, 170), (444, 230), (454, 150), (458, 250), (170, 200), (470, 200), (178, 186), (462, 214))) + '</g>'
            f'<g data-p="lab">{label(320, 390, "strongest at the poles", size=21, fill=RED)}</g>')
    return svg(640, 410, out)


def electromagnet():
    """parts sw (switch lever: TIP), cur (current dots path), glow (core magnetised), clips (JUMP up to the nail), drop (clips fall)"""
    out = (f'<path data-p="cur" d="M120 300H80V60H560V300H520" fill="none" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="270" y="40" width="40" height="40" fill="#fff" stroke="none"/><circle cx="270" cy="60" r="7" fill="{INK}"/><circle cx="320" cy="60" r="7" fill="{INK}"/>'
           f'<g data-p="sw" data-o="0% 100%"><path d="M270 60L318 34" stroke="{INK}" stroke-width="6" stroke-linecap="round"/></g>'
           f'<rect x="500" y="40" width="16" height="40" fill="{INK}"/><rect x="524" y="48" width="10" height="24" fill="{INK}"/>'
           f'<g data-p="glow"><rect x="110" y="282" width="420" height="36" rx="10" fill="{YEL}" opacity=".55"/></g>'
           f'<path d="M120 290H500l18 10-18 10H120Z" fill="#8F99A8" {SW3}/>'
           + "".join(f'<ellipse cx="{x}" cy="300" rx="7" ry="22" fill="none" stroke="{ORANGE}" stroke-width="5"/>' for x in range(150, 480, 22)) +
           f'<g data-p="clips">' + "".join(f'<path d="M{x} 400h40a8 8 0 0 1 0 16h-34a6 6 0 0 1 0-11h28" fill="none" stroke="#8F99A8" stroke-width="5"/>' for x in (220, 290, 360)) + '</g>'
           f'<path d="M80 440H560" {SW}/>')
    return svg(640, 460, out)


def clips_graph():
    """parts p1–p3 (points), ln (trend line: DRAW), p6 (prediction at 60 turns)"""
    X = lambda t: 90 + t * 8; Y = lambda c: 330 - c * 15
    out = (f'<path d="M90 20V330H600" fill="none" {SW}/>' + "".join(f'<path d="M{X(t)} 330v8" {SW3}/>{label(X(t), 360, t, size=17)}' for t in range(0, 61, 10))
           + "".join(f'<path d="M82 {Y(c)}h8" {SW3}/>{label(76, Y(c) + 6, c, size=17, anchor="end")}' for c in range(0, 21, 4))
           + f'{label(345, 392, "number of turns", size=19)}<text x="26" y="175" font-size="19" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 26 175)">paper clips</text>'
           f'<path data-p="ln" d="M{X(0)} {Y(0)}L{X(60)} {Y(18)}" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 8"/>'
           + "".join(f'<circle data-p="p{i}" cx="{X(t)}" cy="{Y(c)}" r="10" fill="{BLUE}" {SW3}/>' for i, (t, c) in enumerate(((10, 3), (20, 6), (30, 9)), 1))
           + f'<g data-p="p6"><circle cx="{X(60)}" cy="{Y(18)}" r="12" fill="{YEL}" {SW3}/>{label(X(60) - 18, Y(18) + 6, "60 turns: ?", size=19, anchor="end")}</g>')
    return svg(640, 400, out)


LIBRARY.update({"poles": poles, "magnet_pick": magnet_pick, "field": field, "electromagnet": electromagnet, "clips_graph": clips_graph})


# ================================================================ Unit 12: energy resources
def power_station():
    """parts fire (flames: FLICK), steam (steam path: FLOW), turb (turbine: SPIN), gen (generator glow), bolt (electricity out), labels"""
    out = (f'<rect x="30" y="170" width="140" height="150" rx="10" fill="#D7DEEA" {SW}/>{label(100, 350, "boiler", size=20)}'
           f'<g data-p="fire" data-o="50% 100%"><path d="M60 320C60 280 80 290 80 260C95 285 100 270 104 250C118 280 140 280 140 320Z" fill="{ORANGE}" {SW3}/></g>'
           f'<rect x="60" y="190" width="80" height="50" rx="6" fill="{BLUE}" opacity=".5"/>'
           f'<path d="M170 210H250" stroke="{GREY}" stroke-width="18"/><path data-p="steam" d="M150 210H262" fill="none" stroke="none"/>'
           f'<circle cx="300" cy="210" r="52" fill="#fff" {SW}/><g data-p="turb" data-o="50% 50%">' + "".join(f'<path d="M300 210L{300 + 46 * c} {210 + 46 * s}" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>' for c, s in ((1, 0), (0, 1), (-1, 0), (0, -1), (.7, .7), (-.7, -.7), (.7, -.7), (-.7, .7))) + '</g>'
           f'{label(300, 300, "turbine", size=20)}<path d="M352 210H400" stroke="{INK}" stroke-width="10"/>'
           f'<rect x="400" y="160" width="110" height="100" rx="12" fill="{YEL}" {SW}/><g data-p="gen"><rect x="400" y="160" width="110" height="100" rx="12" fill="#fff" opacity=".6"/></g>{label(455, 300, "generator", size=20)}'
           f'<g data-p="bolt"><path d="M540 170L520 216H548L528 262L586 200H556L576 170Z" fill="{YEL}" {SW3}/></g>')
    return svg(620, 370, out)


FLICK = [{"transform": "scaleY(1)"}, {"transform": "scaleY(1.18)"}, {"transform": "scaleY(.92)"}, {"transform": "scaleY(1)"}]


def co2_bars():
    """parts b1–b5 (GROWX), v1–v5 — grams of CO₂ per kWh over a power station's life"""
    out = ""
    for i, (name, v, c) in enumerate((("coal", 820, INK), ("natural gas", 490, GREY), ("solar", 48, YEL), ("nuclear", 12, GREEN), ("wind", 11, BLUE)), 1):
        y = 30 + (i - 1) * 66; w = max(4, v * 0.5)
        out += (f'{label(170, y + 30, name, size=21, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="190" y="{y}" width="{w}" height="42" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(190 + w + 12, y + 30, f"{v} g", size=21, anchor="start")}</g>')
    return svg(680, 360, out + label(420, 355, "grams of CO₂ per kWh", size=19, fill=GREY))


def fission():
    """parts n (incoming neutron: SHOOT), nuc (big nucleus: FADE), h1 h2 (two halves: APART), o1 o2 o3 (new neutrons: OUTx), boom"""
    ball = lambda x, y, r, c: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SW3}/>'
    out = (f'<g data-p="n">{ball(40, 200, 14, GREY)}</g><g data-p="nuc">{ball(300, 200, 70, ORANGE)}{label(300, 210, "uranium", size=20, fill="#fff")}</g>'
           f'<g data-p="boom"><path d="M300 110L318 170L380 150L334 194L392 226L326 228L338 290L300 240L262 290L274 228L208 226L266 194L220 150L282 170Z" fill="{YEL}" opacity=".9"/></g>'
           f'<g data-p="h1">{ball(250, 200, 48, RED)}</g><g data-p="h2">{ball(350, 200, 48, RED)}</g>'
           + "".join(f'<g data-p="o{i}">{ball(300, 200, 12, GREY)}</g>' for i in (1, 2, 3)))
    return svg(600, 400, out)


SHOOT = [{"transform": "translateX(0)"}, {"transform": "translateX(200px)"}]
SPLIT_L = [{"transform": "translate(0,0)"}, {"transform": "translate(-150px,60px)"}]
SPLIT_R = [{"transform": "translate(0,0)"}, {"transform": "translate(150px,-60px)"}]
OUT1 = [{"transform": "translate(0,0)"}, {"transform": "translate(240px,-150px)"}]
OUT2 = [{"transform": "translate(0,0)"}, {"transform": "translate(260px,40px)"}]
OUT3 = [{"transform": "translate(0,0)"}, {"transform": "translate(220px,150px)"}]


def cans_sun():
    """parts cb (black can's column: TEMP), cs (silver can's column), vb, vs (end readings), rays (SHOW)"""
    def can(x, fill, part):
        return (f'<rect x="{x}" y="170" width="150" height="190" rx="14" fill="{fill}" {SW}/>'
                f'<rect x="{x + 62}" y="70" width="26" height="250" rx="13" fill="#fff" {SW3}/><circle cx="{x + 75}" cy="320" r="20" fill="{RED}" {SW3}/>'
                f'<g data-p="{part}" data-o="50% 100%"><rect x="{x + 68}" y="80" width="14" height="240" fill="{RED}"/></g>')
    out = (f'<g data-p="rays"><circle cx="560" cy="50" r="34" fill="{YEL}" {SW3}/>'
           + "".join(f'<path d="M{560 + 44 * c:.0f} {50 + 44 * s:.0f}L{560 + 62 * c:.0f} {50 + 62 * s:.0f}" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>' for c, s in ((1, 0), (-1, 0), (0, 1), (.7, .7), (-.7, .7), (-.7, -.7), (.7, -.7))) + '</g>'
           + can(60, INK, "cb") + can(330, "#D9DEE6", "cs")
           + f'{label(135, 395, "matt black", size=21)}{label(405, 395, "shiny silver", size=21)}'
           f'<g data-p="vb">{label(135, 52, "38 °C", size=24, fill=RED)}</g><g data-p="vs">{label(405, 52, "26 °C", size=24, fill=BLUE)}</g>')
    return svg(620, 410, out)


def wind_turbine():
    """parts blades (SPIN)"""
    out = (f'<path d="M190 140L180 400H200Z" fill="#E6E9EF" {SW3}/><path d="M120 400H260" {SW}/>'
           f'<g data-p="blades" data-o="104px 120px">' + "".join(f'<path d="M190 140L{190 + 120 * c} {140 + 120 * s}" stroke="#C9CFDA" stroke-width="16" stroke-linecap="round"/><path d="M190 140L{190 + 120 * c} {140 + 120 * s}" stroke="{INK}" stroke-width="3"/>'
                                                                   for c, s in ((0, -1), (0.866, 0.5), (-0.866, 0.5))) + '</g>'
           f'<circle cx="190" cy="140" r="14" fill="{INK}"/>')
    return svg(380, 420, out)


LIBRARY.update({"power_station": power_station, "co2_bars": co2_bars, "fission": fission, "cans_sun": cans_sun, "wind_turbine": wind_turbine})


# ================================================================ Unit 13: weather and climate
def climate_graph():
    """parts ln (monthly average line: DRAW), pts, jan (4 °C mark), jul (19 °C mark)"""
    T = [4, 5, 7, 10, 13, 16, 19, 19, 16, 12, 8, 5]
    X = lambda m: 90 + m * 44; Y = lambda t: 320 - t * 12
    out = (f'<path d="M80 30V320H620" fill="none" {SW}/>' + "".join(f'{label(X(m), 346, "JFMAMJJASOND"[m], size=18)}' for m in range(12))
           + "".join(f'<path d="M72 {Y(t)}h8" {SW3}/>{label(66, Y(t) + 6, t, size=17, anchor="end")}' for t in (0, 5, 10, 15, 20))
           + f'<text x="24" y="175" font-size="19" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 24 175)">average temperature (°C)</text>'
           f'<path data-p="ln" d="M' + " L".join(f"{X(m)} {Y(t)}" for m, t in enumerate(T)) + f'" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
           f'<g data-p="pts">' + "".join(f'<circle cx="{X(m)}" cy="{Y(t)}" r="7" fill="#fff" {SW3}/>' for m, t in enumerate(T)) + '</g>'
           f'<g data-p="jan">{label(X(0) + 14, Y(4) + 30, "4 °C", size=21, anchor="start", fill=BLUE)}</g><g data-p="jul">{label(X(7), Y(19) - 20, "19 °C", size=21, fill=RED)}</g>')
    return svg(640, 370, out)


def torches():
    """parts b1 b2 (light beams + patches: SHOW), l1 l2"""
    grid = "".join(f'<path d="M{x} 300V380" stroke="#D5DBE5" stroke-width="2"/>' for x in range(40, 621, 20)) + "".join(f'<path d="M40 {y}H620" stroke="#D5DBE5" stroke-width="2"/>' for y in range(300, 381, 20))
    out = (f'<rect x="40" y="300" width="580" height="80" fill="#fff"/>{grid}'
           f'<rect x="150" y="40" width="40" height="90" rx="8" fill="{GREY}" {SW3}/>'
           f'<path d="M403 63L435 38L490 109L459 134Z" fill="{GREY}" {SW3}/>'
           f'<g data-p="b1"><path d="M152 130L130 340H210L188 130Z" fill="{YEL}" opacity=".45"/><ellipse cx="170" cy="340" rx="42" ry="16" fill="{YEL}"/></g>'
           f'<g data-p="b2"><path d="M490 122L380 340H600L520 104Z" fill="{YEL}" opacity=".22"/><ellipse cx="490" cy="340" rx="112" ry="22" fill="{YEL}" opacity=".5"/></g>'
           f'<g data-p="l1">{label(170, 410, "small, bright", size=21)}</g><g data-p="l2">{label(490, 410, "large, dim", size=21)}</g>')
    return svg(660, 430, out)


def sun_rays():
    """parts r1 (equator rays), r2 (polar rays), p1 p2 (patches)"""
    out = (f'<circle cx="330" cy="220" r="170" fill="#7EC8F2" {SW}/><path d="M160 220H500" stroke="{INK}" stroke-width="3" stroke-dasharray="10 8"/>{label(520, 228, "equator", size=19, anchor="start")}'
           f'<g data-p="r1">' + "".join(f'<path d="M20 {y}H{330 - (170 ** 2 - (y - 220) ** 2) ** .5:.0f}" stroke="{ORANGE}" stroke-width="6"/>' for y in (200, 220, 240)) + '</g>'
           f'<g data-p="p1"><path d="M161 196Q158 220 161 244" stroke="{RED}" stroke-width="14" fill="none"/></g>'
           f'<g data-p="r2">' + "".join(f'<path d="M20 {y}H{330 - (170 ** 2 - (y - 220) ** 2) ** .5:.0f}" stroke="{ORANGE}" stroke-width="6"/>' for y in (70, 90, 110)) + '</g>'
           f'<g data-p="p2"><path d="M248 71Q212 88 196 113" stroke="{BLUE}" stroke-width="14" fill="none"/></g>')
    return svg(640, 410, out)


def co2_curve():
    """parts ln (DRAW), d60, d90, d20 (readings)"""
    X = lambda y: 90 + (y - 1958) * 8; Y = lambda c: 330 - (c - 300) * 2.4
    pts = [(1958, 315), (1960, 317), (1970, 325), (1980, 339), (1990, 354), (2000, 369), (2010, 389), (2020, 414), (2024, 422)]
    out = (f'<path d="M90 30V330H620" fill="none" {SW}/>' + "".join(f'<path d="M{X(y)} 330v8" {SW3}/>{label(X(y), 358, y, size=17)}' for y in (1960, 1980, 2000, 2020))
           + "".join(f'<path d="M82 {Y(c)}h8" {SW3}/>{label(76, Y(c) + 6, c, size=17, anchor="end")}' for c in (300, 340, 380, 420))
           + f'<text x="24" y="180" font-size="19" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 24 180)">CO₂ (ppm)</text>'
           f'<path data-p="ln" d="M' + " L".join(f"{X(a)} {Y(b):.0f}" for a, b in pts) + f'" fill="none" stroke="{RED}" stroke-width="6" stroke-linejoin="round"/>'
           + "".join(f'<g data-p="{p}"><circle cx="{X(a)}" cy="{Y(b):.0f}" r="9" fill="#fff" {SW3}/>{label(X(a) + (16 if a < 2020 else -16), Y(b) + (30 if a == 1990 else -14), b, size=20, anchor="start" if a < 2020 else "end")}</g>'
                     for p, a, b in (("d60", 1960, 317), ("d90", 1990, 354), ("d20", 2020, 414))))
    return svg(640, 380, out)


def jars_lamp():
    """parts co (open jar's column: TEMP), cl (lidded jar's column), vo, vl, glow (lamp light)"""
    def jar(x, part, lid):
        return ((f'<rect x="{x - 6}" y="150" width="172" height="16" rx="4" fill="#CFEAF6" {SW3}/>' if lid else "")
                + f'<path d="M{x} 166V360C{x} 376 {x + 160} 376 {x + 160} 360V166" fill="#F4FAFD" {SW}/>'
                f'<rect x="{x + 68}" y="196" width="24" height="150" rx="12" fill="#fff" {SW3}/><circle cx="{x + 80}" cy="346" r="16" fill="{RED}" {SW3}/>'
                f'<g data-p="{part}" data-o="50% 100%"><rect x="{x + 74}" y="206" width="12" height="140" fill="{RED}"/></g>')
    out = (f'<path d="M300 10V40" stroke="{INK}" stroke-width="6"/><path d="M250 40H350L330 80H270Z" fill="{GREY}" {SW3}/>'
           f'<g data-p="glow"><path d="M270 80L60 150H540L330 80Z" fill="{YEL}" opacity=".35"/></g>'
           + jar(70, "co", False) + jar(370, "cl", True)
           + f'{label(150, 400, "open", size=21)}{label(450, 400, "clear lid", size=21)}'
           f'<g data-p="vo">{label(150, 438, "26 °C", size=23, fill=BLUE)}</g><g data-p="vl">{label(450, 438, "33 °C", size=23, fill=RED)}</g>')
    return svg(600, 450, out)


def greenhouse():
    """parts sun (rays in: SHOW), out (heat out), trap (heat bounced back), air (atmosphere layer)"""
    out = (f'<path d="M0 340Q320 300 640 340V420H0Z" fill="#7FB069" {SW3}/>'
           f'<g data-p="air"><path d="M0 120Q320 60 640 120" fill="none" stroke="#7EC8F2" stroke-width="22" opacity=".7"/>{label(500, 70, "greenhouse gases", size=19, fill=BLUE)}</g>'
           f'<circle cx="70" cy="50" r="36" fill="{YEL}" {SW3}/>'
           f'<g data-p="sun"><path d="M100 80L250 320" stroke="{YEL}" stroke-width="10"/><path d="M236 296L256 330L226 316Z" fill="{YEL}"/></g>'
           f'<g data-p="out"><path d="M330 320L430 40" stroke="{RED}" stroke-width="8" stroke-dasharray="14 10"/><path d="M416 56L434 26L440 62Z" fill="{RED}"/></g>'
           f'<g data-p="trap"><path d="M300 320L370 110L440 320" fill="none" stroke="{RED}" stroke-width="8"/><path d="M426 300L444 332L452 296Z" fill="{RED}"/></g>')
    return svg(640, 420, out)


# ================================================================ Unit 14: planetary systems
def galaxy():
    """parts spin (the spiral: SPIN_SLOW), sun (our Sun marker)"""
    arm = lambda a: (f'<path d="M320 210' + "".join(f' L{320 + r * __import__("math").cos(a + r / 45):.0f} {210 + 0.55 * r * __import__("math").sin(a + r / 45):.0f}' for r in range(10, 200, 8))
                     + f'" fill="none" stroke="#C9B7F2" stroke-width="{18}" stroke-linecap="round" opacity=".85"/>')
    out = (f'<rect width="640" height="420" rx="16" fill="#1B2433"/><g data-p="spin">{arm(0)}{arm(3.1416)}<ellipse cx="320" cy="210" rx="44" ry="26" fill="#FFF3C4"/></g>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="2" fill="#fff"/>' for x, y in ((40, 40), (600, 60), (80, 380), (560, 370), (300, 30), (500, 200), (120, 220)))
           + f'<g data-p="sun"><circle cx="430" cy="250" r="20" fill="none" stroke="{YEL}" stroke-width="4"/><circle cx="430" cy="250" r="8" fill="{YEL}"/></g>')
    return svg(640, 420, out)


def galaxy_shapes():
    """parts g1–g4 (SHOW) with names"""
    import math
    sp = f'<path d="M110 110' + "".join(f' L{110 + r * math.cos(r / 14):.0f} {110 + 0.6 * r * math.sin(r / 14):.0f}' for r in range(4, 80, 4)) + f'" fill="none" stroke="#C9B7F2" stroke-width="8"/>'
    sp2 = sp.replace("cos(", "cos(").replace(f'M110 110', 'M110 110')
    shapes = [("spiral", sp + f'<path d="M110 110' + "".join(f' L{110 - r * math.cos(r / 14):.0f} {110 - 0.6 * r * math.sin(r / 14):.0f}' for r in range(4, 80, 4)) + f'" fill="none" stroke="#C9B7F2" stroke-width="8"/><circle cx="110" cy="110" r="14" fill="#FFF3C4"/>'),
              ("elliptical", f'<ellipse cx="110" cy="110" rx="80" ry="50" fill="#F2D9B7"/><ellipse cx="110" cy="110" rx="40" ry="24" fill="#FFF3C4"/>'),
              ("lenticular", f'<ellipse cx="110" cy="110" rx="86" ry="18" fill="#C9D7F2"/><ellipse cx="110" cy="110" rx="30" ry="26" fill="#FFF3C4"/>'),
              ("irregular", f'<path d="M50 120C40 70 100 60 120 80C150 50 190 100 160 130C150 170 80 170 70 150Z" fill="#B7F2D0"/>')]
    out = ""
    for i, (name, g) in enumerate(shapes, 1):
        x = (i - 1) % 2 * 300; y = (i - 1) // 2 * 230
        out += f'<g data-p="g{i}"><g transform="translate({x} {y})"><rect x="10" y="10" width="200" height="200" rx="14" fill="#1B2433"/>{g}</g>{label(x + 110, y + 228 if False else y + 205, name, size=20, fill="#fff")}</g>'
    return svg(520, 440, out)


def balloon():
    """parts small (the balloon before), big (blown up: SHOW), arrows"""
    dots = [(-0.5, -0.4), (0.3, -0.55), (0.55, 0.05), (0.1, 0.45), (-0.45, 0.3), (-0.05, -0.05)]
    def ball(cx, cy, r, part):
        return (f'<g data-p="{part}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 1.12}" fill="{PINK}" {SW}/><path d="M{cx - 8} {cy + r * 1.12}L{cx} {cy + r * 1.12 + 14}L{cx + 8} {cy + r * 1.12}Z" fill="{PINK}" {SW3}/>'
                + "".join(f'<circle cx="{cx + dx * r:.0f}" cy="{cy + dy * r:.0f}" r="7" fill="{INK}"/>' for dx, dy in dots) + '</g>')
    return svg(640, 420, ball(140, 190, 70, "small") + f'<path d="M240 190H320" stroke="{GREY}" stroke-width="8"/><path d="M314 176L340 190L314 204Z" fill="{GREY}"/>' + ball(470, 190, 150, "big"))


def solar_system():
    """parts orbit (the planets: SPIN_SLOW)"""
    P = [("Mercury", 50, 6, "#A8A29E"), ("Venus", 75, 9, "#E9C46A"), ("Earth", 100, 10, "#3A8FD9"), ("Mars", 125, 8, "#D9603A"), ("Jupiter", 175, 20, "#D9A066"), ("Saturn", 220, 17, "#E9D3A6"), ("Uranus", 260, 13, "#8ED1DC"), ("Neptune", 295, 13, "#3A5FD9")]
    out = f'<rect width="640" height="420" rx="16" fill="#1B2433"/>' + "".join(f'<ellipse cx="320" cy="210" rx="{r}" ry="{r * 0.6}" fill="none" stroke="#3E4A60" stroke-width="2"/>' for _, r, _, _ in P)
    out += f'<circle cx="320" cy="210" r="26" fill="{YEL}"/>'
    for i, (n, r, s, c) in enumerate(P):
        import math
        a = 0.6 + i * 0.75; x = 320 + r * math.cos(a); y = 210 + 0.6 * r * math.sin(a)
        out += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s}" fill="{c}"/>'
    return svg(640, 420, out)


def orbit_bars():
    """parts b1–b5 (GROWX), v1–v5 — years for one orbit"""
    out = ""
    for i, (n, v) in enumerate((("Mercury", 0.24), ("Earth", 1), ("Mars", 1.9), ("Jupiter", 12), ("Saturn", 29.5)), 1):
        y = 30 + (i - 1) * 64; w = max(6, v * 12)
        out += (f'{label(140, y + 30, n, size=21, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="160" y="{y}" width="{w}" height="40" rx="6" fill="{["#A8A29E", "#3A8FD9", "#D9603A", "#D9A066", "#E9D3A6"][i - 1]}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(160 + w + 12, y + 29, f"{v:g} years" if v != 1 else "1 year", size=20, anchor="start")}</g>')
    return svg(680, 370, out + label(400, 364, "time for one orbit (Earth years)", size=18, fill=GREY))


def comet():
    """parts c1 c2 c3 (the comet at three points of its orbit, tail always away from the Sun)"""
    import math
    out = f'<rect width="640" height="400" rx="16" fill="#1B2433"/><ellipse cx="330" cy="200" rx="280" ry="110" fill="none" stroke="#3E4A60" stroke-width="3" stroke-dasharray="10 8"/><circle cx="190" cy="200" r="34" fill="{YEL}"/>'
    for i, a in enumerate((2.3, 3.14, 4.0), 1):
        x = 330 + 280 * math.cos(a) + (0 if i != 2 else 0); y = 200 + 110 * math.sin(a)
        dx, dy = x - 190, y - 200; d = math.hypot(dx, dy) or 1; ux, uy = dx / d, dy / d
        L = 40 if i == 2 else 70
        out += (f'<g data-p="c{i}"><path d="M{x:.0f} {y:.0f}L{x + ux * L - uy * 18:.0f} {y + uy * L + ux * 18:.0f}L{x + ux * L + uy * 18:.0f} {y + uy * L - ux * 18:.0f}Z" fill="#BFE3FF" opacity=".7"/>'
                f'<circle cx="{x:.0f}" cy="{y:.0f}" r="9" fill="#fff"/></g>')
    return svg(640, 400, out)


LIBRARY.update({"climate_graph": climate_graph, "torches": torches, "sun_rays": sun_rays, "co2_curve": co2_curve, "jars_lamp": jars_lamp, "greenhouse": greenhouse,
                "galaxy": galaxy, "galaxy_shapes": galaxy_shapes, "balloon": balloon, "solar_system": solar_system, "orbit_bars": orbit_bars, "comet": comet})


# ================================================================ Unit 9: pressure and diffusion
def _dots(x0, y0, w, h, n, r=7, c=BLUE, seed=1):
    import random
    g = random.Random(seed)
    return "".join(f'<circle cx="{x0 + g.uniform(r, w - r):.0f}" cy="{y0 + g.uniform(r, h - r):.0f}" r="{r}" fill="{c}"/>' for _ in range(n))


def pfa_triangle():
    """parts cf, cp, ca (a disc covering F, p or A)"""
    out = (f'<path d="M200 30L360 300H40Z" fill="#E6F0FF" {SW}/><path d="M80 190H320M200 190V242M200 284V300" {SW}/>'
           f'{label(200, 160, "F", size=56)}{label(120, 270, "p", size=56)}{label(280, 270, "A", size=56)}{label(200, 272, "×", size=40, fill=GREY)}')
    cover = lambda p, x, y: f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="44" fill="{YEL}" opacity=".92" {SW3}/></g>'
    return svg(400, 320, out + cover("cf", 200, 142) + cover("cp", 120, 252) + cover("ca", 280, 252))


def pushpin():
    """parts th (thumb force arrow), lh (label: large area, low pressure), lp (label: small area, high pressure)"""
    out = (f'<rect x="20" y="240" width="600" height="60" fill="#E7B46A" {SW3}/>'
           f'<rect x="220" y="90" width="200" height="22" rx="8" fill="{RED}" {SW3}/><path d="M300 112H340L326 160H314Z" fill="{RED}" {SW3}/>'
           f'<path d="M320 160V238" stroke="{GREY}" stroke-width="6"/><path d="M314 238L320 252L326 238Z" fill="{GREY}"/>'
           f'<g data-p="th"><path d="M320 20V80" stroke="{BLUE}" stroke-width="8"/><path d="M306 66L320 88L334 66Z" fill="{BLUE}"/></g>'
           f'<g data-p="lh">{label(440, 108, "large area: low pressure", size=19, fill=BLUE, anchor="start")}</g>'
           f'<g data-p="lp">{label(340, 230, "tiny point: high pressure", size=19, fill=RED, anchor="start")}</g>')
    return svg(760, 310, out)


def press_tiles():
    """parts k1 (knife: thin edge, high pressure), k2 (skis: large area, low pressure)"""
    knife = (f'<path d="M40 110H200L240 90V130H40Z" fill="#C9CFD8" {SW3}/><rect x="200" y="96" width="70" height="28" rx="6" fill="{BROWN}" {SW3}/>'
             f'<path d="M40 130H240" stroke="{RED}" stroke-width="5"/>{label(150, 180, "thin edge: high pressure", size=19, fill=RED)}')
    ski = (f'<circle cx="150" cy="40" r="14" fill="#F2C9A0" {SW3}/><path d="M150 54V96M150 66L120 84M150 66L180 84M150 96L130 128M150 96L170 128" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M30 134H280Q290 134 290 124" fill="none" stroke="{BLUE}" stroke-width="8"/>{label(150, 180, "large area: low pressure", size=19, fill=BLUE)}')
    return svg(640, 200, f'<g data-p="k1">{knife}</g><g data-p="k2"><g transform="translate(320 0)">{ski}</g></g>')


def brick_clay():
    """parts b1 (brick lying flat), b2 (brick on its end): SINK with SINK_S / SINK_D; d1, d2 (dents)"""
    out = (f'<rect x="20" y="230" width="600" height="110" fill="#B9D7A6" {SW3}/>{label(320, 320, "soft modelling clay", size=18)}'
           f'<g data-p="b1"><rect x="60" y="180" width="200" height="50" fill="#C8553D" {SW3}/></g>'
           f'<g data-p="b2"><rect x="420" y="80" width="60" height="150" fill="#C8553D" {SW3}/></g>')
    return svg(640, 350, out)


SINK_S = [{"transform": "translateY(0)"}, {"transform": "translateY(6px)"}]
SINK_D = [{"transform": "translateY(0)"}, {"transform": "translateY(44px)"}]


def bottle_jets():
    """parts j1 j2 j3 (water jets from the top, middle and bottom holes: SHOW)"""
    out = f'<rect x="80" y="40" width="140" height="300" rx="20" fill="#DFF3FF" {SW3}/><rect x="80" y="70" width="140" height="270" fill="#9DC3F2" opacity=".7"/>'
    for i, (y, L) in enumerate(((140, 90), (210, 170), (280, 260)), 1):
        out += (f'<circle cx="220" cy="{y}" r="6" fill="{INK}"/><g data-p="j{i}"><path d="M222 {y}Q{222 + L * 0.6} {y} {222 + L} 345" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/></g>')
    out += f'<path d="M20 345H620" stroke="{BROWN}" stroke-width="6"/>'
    return svg(640, 360, out)


def depth_graph():
    """parts ln (straight line through zero: DRAW), p10 (100 kN/m² at 10 m)"""
    return dtg(30, 300, 5, 50, "depth (m)", "extra pressure (kN/m²)", [("ln", [(0, 0), (30, 300)], BLUE)], marks=[("p10", 10, 100, "100")])


def gas_boxes():
    """parts g1 (a box of gas), g2 (more particles), g3 (heated: faster), g4 (squeezed: smaller box), each with its label"""
    def box(x, w, n, hot, name, p, seed):
        arr = "".join(f'<path d="M{x + 30 + k * 34} {150 + (k % 3) * 30}l{18 if hot else 9} -{12 if hot else 6}" stroke="{RED if hot else GREY}" stroke-width="3"/>' for k in range(int(w / 40)))
        return (f'<g data-p="{p}"><rect x="{x}" y="60" width="{w}" height="200" fill="#fff" {SW3}/>{_dots(x, 60, w, 200, n, seed=seed)}'
                + (arr if hot else "") + f'{label(x + w / 2, 300, name, size=18)}</g>')
    return svg(860, 320, box(20, 180, 8, False, "a gas", "g1", 1) + box(230, 180, 16, False, "more particles", "g2", 2)
               + box(440, 180, 8, True, "heated", "g3", 3) + box(670, 110, 8, False, "squeezed", "g4", 4))


def mountain_air():
    """parts lt (low pressure at the top), lb (high pressure at sea level)"""
    import random
    g = random.Random(7)
    pts = "".join(f'<circle cx="{g.uniform(20, 620):.0f}" cy="{y:.0f}" r="5" fill="{BLUE}" opacity=".7"/>' for y in [g.triangular(20, 300, 300) for _ in range(90)])
    out = pts + f'<path d="M80 330L330 70L560 330Z" fill="#A7A29A" {SW3}/><path d="M290 112L330 70L372 114L350 104L330 120L310 104Z" fill="#fff"/><path d="M20 330H620" {SW3}/>'
    out += f'<g data-p="lt">{label(380, 36, "high up: low pressure", size=19, fill=BLUE, anchor="start")}</g><g data-p="lb">{label(20, 360, "sea level: high pressure", size=19, fill=RED, anchor="start")}</g>'
    return svg(640, 370, out)


def states3():
    """parts s1 (solid), s2 (liquid), s3 (gas), each with its label"""
    solid = "".join(f'<circle cx="{50 + c * 26}" cy="{110 + r * 26}" r="11" fill="{BLUE}" {SW3}/>' for r in range(5) for c in range(5))
    liquid = "".join(f'<circle cx="{40 + c * 27 + (r % 2) * 8}" cy="{140 + r * 25}" r="11" fill="{BLUE}" {SW3}/>' for r in range(4) for c in range(5))
    gas = _dots(20, 70, 160, 200, 7, r=11, seed=5)
    out = ""
    for i, (b, n) in enumerate(((solid, "solid"), (liquid, "liquid"), (gas, "gas"))):
        out += f'<g data-p="s{i + 1}"><g transform="translate({i * 220} 0)"><rect x="20" y="70" width="160" height="200" fill="#fff" {SW3}/>{b}{label(100, 305, n, size=20)}</g></g>'
    return svg(660, 320, out)


def diffuse_beakers():
    """parts c0, h0 (the first drop in cold / hot water), c1, h1 (after a minute), c5, h5 (after five minutes: SHOW)"""
    def bk(x, name):
        return f'<path d="M{x} 60V300H{x + 220}V60" fill="#EEF7FF" {SW3}/>{label(x + 110, 340, name, size=19)}'
    blob = lambda p, x, r, o: f'<g data-p="{p}"><circle cx="{x}" cy="190" r="{r}" fill="#7B3FA0" opacity="{o}"/></g>'
    out = (bk(40, "cold water") + bk(380, "hot water") + blob("c0", 150, 12, 0.9) + blob("h0", 490, 12, 0.9) + blob("c1", 150, 38, 0.5) + blob("h1", 490, 60, 0.4)
           + blob("c5", 150, 60, 0.45) + f'<g data-p="h5"><rect x="382" y="62" width="216" height="236" fill="#7B3FA0" opacity=".3"/></g>')
    return svg(640, 360, out)


def perfume_room():
    """parts p0 (perfume close to the bottle), p1 (spread through the room: SHOW)"""
    out = (f'<rect x="20" y="20" width="600" height="320" fill="#FFFDF6" {SW3}/><rect x="40" y="260" width="34" height="60" rx="6" fill="#F2A6C8" {SW3}/><rect x="48" y="246" width="18" height="16" fill="{GREY}"/>'
           f'<g data-p="p0">{_dots(70, 190, 130, 110, 22, r=6, c="#C2185B", seed=9)}</g><g data-p="p1">{_dots(40, 40, 560, 280, 22, r=6, c="#C2185B", seed=10)}</g>')
    return svg(640, 360, out)


LIBRARY.update({"pfa_triangle": pfa_triangle, "pushpin": pushpin, "press_tiles": press_tiles, "brick_clay": brick_clay, "bottle_jets": bottle_jets, "depth_graph": depth_graph,
                "gas_boxes": gas_boxes, "mountain_air": mountain_air, "states3": states3, "diffuse_beakers": diffuse_beakers, "perfume_room": perfume_room})


# ================================================================ Unit 10: light
def _candle(x, y):
    return (f'<rect x="{x - 12}" y="{y}" width="24" height="70" fill="#F7F1E3" {SW3}/><path d="M{x} {y - 6}V{y}" stroke="{INK}" stroke-width="3"/>'
            f'<path d="M{x} {y - 38}C{x + 12} {y - 22} {x + 10} {y - 8} {x} {y - 6}C{x - 10} {y - 8} {x - 12} {y - 22} {x} {y - 38}Z" fill="{ORANGE}" {SW3}/>')


def _eye(x, y):
    return (f'<path d="M{x - 34} {y}Q{x} {y - 26} {x + 34} {y}Q{x} {y + 26} {x - 34} {y}Z" fill="#fff" {SW3}/><circle cx="{x}" cy="{y}" r="11" fill="#5B8DEF" {SW3}/><circle cx="{x}" cy="{y}" r="4" fill="{INK}"/>')


def em_spectrum():
    """parts vis (the visible band, red to violet), lv (label)"""
    names = ("radio", "microwave", "infrared", "", "ultraviolet", "X-ray", "gamma")
    out = "".join(f'<rect x="{20 + i * 88}" y="80" width="88" height="70" fill="{c}" {SW3}/>{label(64 + i * 88, 190, n, size=16)}'
                  for i, (n, c) in enumerate(zip(names, ("#C9D6EA", "#B9C9E6", "#E9B9B0", "#fff", "#D7C6F0", "#C8C8D8", "#BDBDCB"))))
    out += "<g data-p=\"vis\">" + "".join(f'<rect x="{284 + k * 12.6:.1f}" y="80" width="12.6" height="70" fill="{c}"/>' for k, c in enumerate(("#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA"))) + "</g>"
    out += f'<g data-p="lv">{label(328, 60, "visible light", size=18)}</g>{label(20, 240, "low frequency", size=16, anchor="start", fill=GREY)}{label(636, 240, "high frequency", size=16, anchor="end", fill=GREY)}'
    return svg(660, 260, out)


def beams3():
    """parts b1 (parallel), b2 (diverging), b3 (converging to a focus), each with its label"""
    rays = lambda pts: "".join(f'<path d="M{a} {b}L{c} {d}" stroke="{YEL}" stroke-width="5" stroke-linecap="round"/>' for a, b, c, d in pts)
    b1 = rays([(30, 60 + k * 30, 180, 60 + k * 30) for k in range(4)]) + label(105, 210, "parallel", size=18)
    b2 = rays([(250, 105, 400, 40 + k * 44) for k in range(4)]) + f'<circle cx="250" cy="105" r="10" fill="{ORANGE}"/>' + label(325, 210, "diverging", size=18)
    b3 = rays([(470, 50 + k * 36, 600, 105) for k in range(4)]) + f'<circle cx="600" cy="105" r="7" fill="{RED}"/>{label(600, 140, "focus", size=15, fill=RED)}' + label(545, 210, "converging", size=18)
    return svg(640, 230, f'<g data-p="b1">{b1}</g><g data-p="b2">{b2}</g><g data-p="b3">{b3}</g>')


def cards_line():
    """parts ray (the straight ray through three holes: DRAW), c1 (middle card: MOVE_UP), stop (short ray ending at the moved card)"""
    card = lambda x, p=None: (f'<g data-p="{p}">' if p else "<g>") + f'<rect x="{x}" y="60" width="14" height="180" fill="#E7D9B8" {SW3}/><rect x="{x}" y="142" width="14" height="16" fill="#FFFDF6"/></g>'
    out = (_candle(60, 140) + card(220) + card(360, "c1") + card(500) + _eye(640, 150)
           + f'<path data-p="ray" d="M72 150H600" stroke="{YEL}" stroke-width="5" fill="none"/><path data-p="stop" d="M72 150H358" stroke="{YEL}" stroke-width="5" fill="none"/>')
    return svg(700, 280, out)


MOVE_UP = [{"transform": "translateY(0)"}, {"transform": "translateY(-60px)"}]


def materials3():
    """parts m1 (transparent: beam goes on), m2 (translucent: faint beam), m3 (opaque: no beam), with labels"""
    def one(x, fill, o, name, p):
        beam = f'<path d="M{x + 100} 120H{x + 190}" stroke="{YEL}" stroke-width="10" opacity="{o}"/>' if o else ""
        return (f'<g data-p="{p}"><path d="M{x} 120H{x + 78}" stroke="{YEL}" stroke-width="10"/><rect x="{x + 78}" y="60" width="22" height="120" fill="{fill}" {SW3}/>{beam}'
                f'{label(x + 90, 220, name, size=18)}</g>')
    return svg(660, 240, one(10, "#DFF3FF", 1, "transparent", "m1") + one(230, "#EDEDED", 0.35, "translucent", "m2") + one(450, BROWN, 0, "opaque", "m3"))


def specular_diffuse():
    """parts sp (smooth mirror: rays leave together), df (rough surface: rays scatter)"""
    sp = (f'<path d="M30 220H290" stroke="#9AA7B8" stroke-width="10"/>' + "".join(f'<path d="M{50 + k * 30} 90L{110 + k * 30} 214L{170 + k * 30} 90" fill="none" stroke="{YEL}" stroke-width="4"/>' for k in range(3))
          + label(160, 260, "smooth: specular", size=18))
    df = (f'<path d="M350 220l20 -10l20 12l20 -14l20 10l20 -8l20 12l20 -10l20 8l20 -10l20 12l20 -6" fill="none" stroke="{BROWN}" stroke-width="6"/>'
          + "".join(f'<path d="M{370 + k * 50} 90L{410 + k * 50} 214L{a} {b}" fill="none" stroke="{YEL}" stroke-width="4"/>' for k, (a, b) in enumerate(((360, 120), (520, 80), (590, 150))))
          + label(480, 260, "rough: diffuse", size=18))
    return svg(640, 280, f'<g data-p="sp">{sp}</g><g data-p="df">{df}</g>')


def mirror_image():
    """parts img (the virtual image behind the mirror, dashed), d1, d2 (equal distances), lab"""
    fig = lambda x, dash, f=1: (f'<g {"stroke-dasharray=\"6 5\"" if dash else ""}><circle cx="{x}" cy="90" r="18" fill="{"none" if dash else "#F2C9A0"}" stroke="{GREY if dash else INK}" stroke-width="3"/>'
                           f'<path d="M{x} 108V180M{x} 128L{x - 26 * f} 156M{x} 128L{x + 26 * f} 112M{x} 180L{x - 18} 230M{x} 180L{x + 18} 230" fill="none" stroke="{GREY if dash else INK}" stroke-width="5" stroke-linecap="round"/></g>')
    out = (f'<rect x="316" y="30" width="12" height="220" fill="#9DC3F2" {SW3}/>' + fig(160, False)
           + f'<g data-p="img">{fig(484, True, -1)}</g>'
           + f'<g data-p="d1"><path d="M160 262H316" stroke="{BLUE}" stroke-width="3"/>{label(238, 288, "2 m", size=18, fill=BLUE)}</g>'
           + f'<g data-p="d2"><path d="M328 262H484" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5"/>{label(406, 288, "2 m", size=18, fill=BLUE)}</g>'
           + f'<g data-p="lab">{label(560, 70, "virtual image", size=18, fill=GREY, anchor="start")}</g>')
    return svg(720, 300, out)


def reflect_data():
    """parts pts (the three results), ln (angle of reflection = angle of incidence: DRAW)"""
    return dtg(40, 40, 10, 10, "angle of incidence (°)", "angle of reflection (°)", [("ln", [(0, 0), (40, 40)], GREY)],
               marks=[("pts", 10, 10, ""), ("p2", 20, 21, ""), ("p3", 30, 29, "")])


def cup_coin():
    """parts water (SHOW), r1 (straight ray blocked by the rim), r2 (ray bending at the surface into the eye), seen (where the coin seems to be)"""
    out = (f'<path d="M120 80L150 300H390L420 80" fill="none" {SW}/>'
           f'<g data-p="water"><path d="M124 110L150 298H390L416 110Z" fill="#9DC3F2" opacity=".6"/></g>'
           f'<ellipse cx="210" cy="292" rx="26" ry="7" fill="{YEL}" {SW3}/>' + _eye(560, 40)
           + f'<path data-p="r1" d="M220 288L420 80" stroke="{YEL}" stroke-width="4" stroke-dasharray="8 6" fill="none"/>'
           + f'<path data-p="r2" d="M214 288L300 110L527 46" stroke="{YEL}" stroke-width="5" fill="none"/>'
           + f'<g data-p="seen"><ellipse cx="250" cy="230" rx="26" ry="7" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="5 4"/></g>')
    return svg(640, 320, out)


def raindrop():
    """parts r_in (sunlight refracted in), r_back (reflected off the back), r_out (refracted out as colours)"""
    out = (f'<circle cx="320" cy="170" r="130" fill="#DFF3FF" {SW3}/>'
           f'<path data-p="r_in" d="M20 90L240 60L400 270" stroke="{YEL}" stroke-width="6" fill="none"/>'
           f'<path data-p="r_back" d="M400 270L250 250" stroke="{YEL}" stroke-width="5" fill="none"/>'
           + "<g data-p=\"r_out\">" + "".join(f'<path d="M250 250L{40 + k * 6} {330 + k * 10}" stroke="{c}" stroke-width="4"/>' for k, c in enumerate(("#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#8E24AA"))) + "</g>")
    return svg(640, 420, out)


LIBRARY.update({"em_spectrum": em_spectrum, "beams3": beams3, "cards_line": cards_line, "materials3": materials3, "specular_diffuse": specular_diffuse,
                "mirror_image": mirror_image, "reflect_data": reflect_data, "cup_coin": cup_coin, "raindrop": raindrop})


# ================================================================ question pictures (12 Dec 2026): drawings for lessons whose video had too few
# QFIG[name] = lessons ("stage:section") a drawing belongs to; tools/video_figs.py offers it to that lesson's questions and reading.
QFIG = {}


def qfig(*secs):
    def deco(f):
        QFIG[f.__name__] = secs; return f
    return deco


def _beaker(x, y, w=150, h=170, fill="#CFE3FF", level=0.7):
    top = y + h * (1 - level)
    return (f'<rect x="{x + 3}" y="{top:.0f}" width="{w - 6}" height="{y + h - top - 3:.0f}" fill="{fill}"/>'
            f'<path d="M{x} {y}V{y + h}H{x + w}V{y}" fill="none" {SW3}/>')


@qfig("8:5.3")
def solution_strength():
    """solutions: dilute, concentrated and saturated solution of a solute dissolved in a solvent (water); undissolved solid at the bottom when saturated; solubility"""
    out = ""
    for i, (n, name, extra) in enumerate(((6, "dilute", ""), (26, "concentrated", ""), (40, "saturated", "solid left at the bottom"))):
        x = 30 + i * 205
        out += _beaker(x, 60, 160, 180) + _dots(x + 8, 110, 144, 120, n, r=6, c=ORANGE, seed=i + 3) + label(x + 80, 280, name, size=20)
        if extra: out += f'<path d="M{x + 30} 236q50 -26 100 0z" fill="{ORANGE}" {SW3}/>' + label(x + 80, 306, extra, size=15, fill=GREY)
    return svg(640, 320, out + label(320, 36, "same volume of water · more solute particles →", size=17, fill=GREY))


@qfig("8:6.3")
def metal_acid_tube():
    """metal + acid → salt + hydrogen: magnesium ribbon fizzing in dilute hydrochloric acid in a test tube; bubbles of hydrogen gas; lit splint squeaky pop test"""
    bub = "".join(f'<circle cx="{205 + (k * 13) % 40}" cy="{250 - k * 14}" r="{4 + k % 3}" fill="#fff" {SW3}/>' for k in range(10))
    out = (f'<path d="M180 40V270a40 40 0 0 0 80 0V40" fill="none" {SW}/><path d="M183 140V270a37 37 0 0 0 74 0V140Z" fill="#DDF1E4"/>'
           f'<rect x="200" y="262" width="40" height="12" rx="3" fill="{GREY}" {SW3}/>{bub}'
           f'<path d="M330 20L270 50" stroke="{BROWN}" stroke-width="8" stroke-linecap="round"/><path d="M268 42q-14 4 -6 18q10 -2 6 -18z" fill="{ORANGE}"/>'
           f'{label(360, 30, "lit splint: pop!", size=18, anchor="start")}'
           f'{label(300, 160, "bubbles of hydrogen", size=18, anchor="start")}<path d="M296 154L240 180" stroke="{INK}" stroke-width="2"/>'
           f'{label(300, 280, "magnesium ribbon", size=18, anchor="start")}<path d="M296 274L244 270" stroke="{INK}" stroke-width="2"/>'
           f'{label(70, 200, "dilute acid", size=18)}<path d="M110 196L184 210" stroke="{INK}" stroke-width="2"/>')
    return svg(640, 330, out)


@qfig("8:6.3", "8:6.2")
def reactivity_ladder():
    """reactivity series of metals: potassium, sodium, calcium, magnesium, zinc, iron, copper, silver, gold from most reactive to least reactive (unreactive, inert)"""
    ms = (("K", "potassium", RED), ("Na", "sodium", RED), ("Ca", "calcium", ORANGE), ("Mg", "magnesium", ORANGE), ("Zn", "zinc", YEL),
          ("Fe", "iron", YEL), ("Cu", "copper", GREEN), ("Ag", "silver", BLUE), ("Au", "gold", BLUE))
    out = f'<path d="M560 40V300" stroke="{GREY}" stroke-width="8"/><path d="M542 290L560 316L578 290Z" fill="{GREY}"/>'
    for i, (s, n, c) in enumerate(ms):
        y = 22 + i * 32
        out += f'<rect x="200" y="{y}" width="56" height="28" rx="6" fill="{c}" {SW3}/>{label(228, y + 21, s, size=18)}{label(276, y + 21, n, size=18, anchor="start")}'
    return svg(640, 330, out + label(530, 30, "more reactive", size=16, anchor="end", fill=GREY) + label(530, 316, "less reactive", size=16, anchor="end", fill=GREY))


@qfig("8:7.1", "8:7.2")
def temp_change_cups():
    """exothermic and endothermic reactions: thermometer in a cup; temperature rises (hand warmer, combustion, neutralisation) or falls (cold pack, sherbet, citric acid and sodium hydrogencarbonate)"""
    def cup(x, t0, t1, c, name):
        h = 150 * t1 / 40
        return (_beaker(x, 120, 170, 160, fill="#EAF6FB", level=0.75) + f'<rect x="{x + 75}" y="40" width="20" height="200" rx="10" fill="#fff" {SW3}/>'
                f'<rect x="{x + 79}" y="{236 - h:.0f}" width="12" height="{h:.0f}" fill="{c}"/><circle cx="{x + 85}" cy="240" r="16" fill="{c}" {SW3}/>'
                f'{label(x + 85, 26, f"{t0} °C → {t1} °C", size=18)}{label(x + 85, 312, name, size=19)}')
    return svg(640, 330, cup(60, 20, 34, RED, "hand warmer") + cup(380, 20, 8, BLUE, "cold pack"))


@qfig("8:8.1")
def timing_gates():
    """measuring speed with light gates (timing gates) and a timer: a trolley on a ramp passes two gates a measured distance apart; speed = distance ÷ time; metres per second (m/s)"""
    gate = lambda x: f'<path d="M{x} 120V250M{x + 40} 120V250" {SW3}/><path d="M{x} 130H{x + 40}" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>'
    out = (f'<path d="M40 250H600" {SW}/>{gate(160)}{gate(440)}'
           f'<g><rect x="60" y="200" width="90" height="40" rx="8" fill="{BLUE}" {SW3}/><circle cx="80" cy="244" r="9" fill="{INK}"/><circle cx="130" cy="244" r="9" fill="{INK}"/></g>'
           f'<rect x="250" y="40" width="140" height="60" rx="8" fill="{INK}"/>{label(320, 80, "0.80 s", size=24, fill=GREEN)}'
           f'<path d="M180 120Q240 90 250 70M460 120Q400 90 390 70" fill="none" stroke="{GREY}" stroke-width="3"/>'
           f'<path d="M180 290H460" {SW3}/><path d="M180 280V300M460 280V300" {SW3}/>{label(320, 318, "distance between the gates: 0.40 m", size=17)}'
           f'{label(320, 28, "timer", size=17, fill=GREY)}')
    return svg(640, 330, out)


@qfig("8:8.2")
def dt_shapes():
    """distance–time graph line shapes: flat line (stationary, not moving), straight sloping line (steady speed), steeper line (faster), curve (speeding up); gradient = speed"""
    out = ""
    for i, (path, c) in enumerate((("M0 100H130", GREY), ("M0 100L130 30", BLUE), ("M0 100L70 0", RED), ("M0 100Q100 96 130 6", GREEN))):
        x = 10 + i * 152
        out += (f'<g transform="translate({x + 20} 40)"><path d="M0 0V130H140" fill="none" {SW3}/><path d="{path.replace("100", "120").replace("M0 120H130", "M0 80H130")}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round"/></g>'
                f'{label(x + 90, 200, "ABCD"[i], size=24)}')
    return svg(640, 260, out + label(320, 240, "distance (up) against time (along)", size=17, fill=GREY))


@qfig("8:8.3")
def crate_forces():
    """resultant force on a crate or trolley: forces in newtons (N) shown as arrows with size and direction; balanced and unbalanced forces; pushes to the left and right add up"""
    out = (f'<rect x="250" y="120" width="140" height="110" rx="6" fill="{BROWN}" {SW3}/><path d="M250 120L390 230M390 120L250 230" stroke="#8A5A2B" stroke-width="5"/>'
           f'<path d="M40 232H600" {SW}/>'
           + arrow(250, 150, -150, BLUE, "") + label(150, 134, "60 N", size=20) + arrow(250, 200, -90, BLUE, "") + label(190, 188, "35 N", size=20)
           + arrow(390, 175, 200, RED, "") + label(500, 158, "120 N", size=20))
    return svg(640, 260, out)


@qfig("8:8.3")
def skydiver_forces():
    """balanced and unbalanced forces on a falling skydiver and a parachute: weight (gravity) pulling down, air resistance (drag) pushing up; terminal velocity; resultant force"""
    def diver(x, up, name):
        return (f'<g transform="translate({x} 150)"><circle cx="0" cy="-34" r="14" fill="#F2C9A0" {SW3}/><path d="M-30 -10H30M0 -20V24M0 24L-20 54M0 24L20 54" {SW}/></g>'
                + arrow(x, 210, 80, RED, "", up=True) + label(x + 16, 290, "weight", size=17, anchor="start")
                + arrow(x, 106, -up, BLUE, "", up=True) + label(x + 16, 92 - up / 2, "air resistance", size=17, anchor="start") + label(x, 316, name, size=18, fill=GREY))
    return svg(640, 330, diver(170, 30, "just after jumping") + diver(470, 80, "falling at a steady speed"))


@qfig("8:8.4")
def levers_three():
    """levers and the pivot (fulcrum): seesaw, wheelbarrow and scissors turn about a pivot; effort force and load; moment = force × distance from the pivot"""
    tri = lambda x, y: f'<path d="M{x - 16} {y + 28}L{x} {y}L{x + 16} {y + 28}Z" fill="{YEL}" {SW3}/>'
    out = (f'<path d="M20 120L190 90" stroke="{BROWN}" stroke-width="12" stroke-linecap="round"/>{tri(105, 106)}'
           f'<circle cx="40" cy="96" r="12" fill="{BLUE}"/><circle cx="170" cy="70" r="12" fill="{RED}"/>{label(105, 170, "seesaw", size=19)}'
           f'<path d="M260 80H360L340 118H280Z" fill="{GREEN}" {SW3}/><path d="M280 100L220 124M300 118L290 140" {SW}/><circle cx="350" cy="130" r="16" fill="#fff" {SW3}/>{label(300, 170, "wheelbarrow", size=19)}'
           f'<path d="M440 70L600 120M440 120L600 70" stroke="{GREY}" stroke-width="8" stroke-linecap="round"/><circle cx="520" cy="95" r="7" fill="{YEL}" {SW3}/>'
           f'<circle cx="430" cy="66" r="14" fill="none" stroke="{RED}" stroke-width="6"/><circle cx="430" cy="124" r="14" fill="none" stroke="{RED}" stroke-width="6"/>{label(520, 170, "scissors", size=19)}')
    return svg(640, 190, out)


@qfig("8:8.4")
def spanner_moment():
    """moment (turning effect) of a force: a spanner turning a nut; a longer handle (bigger distance from the pivot) gives a bigger moment for the same force; newton metres (N m)"""
    out = (f'<polygon points="110,140 130,105 170,105 190,140 170,175 130,175" fill="{GREY}" {SW3}/><circle cx="150" cy="140" r="8" fill="{YEL}" {SW3}/>'
           f'<path d="M150 140L560 140" stroke="{BLUE}" stroke-width="30" stroke-linecap="round"/>'
           + arrow(540, 60, 66, RED, "", up=True) + label(520, 80, "force 20 N", size=19, anchor="end")
           + f'<path d="M150 200H540" {SW3}/><path d="M150 190V210M540 190V210" {SW3}/>{label(345, 230, "distance from the pivot: 0.3 m", size=18)}')
    return svg(640, 250, out)


@qfig("8:9.1")
def wide_narrow():
    """pressure = force ÷ area: the same weight on a wide area (snowshoe, tractor tyre, wide straps) gives low pressure; on a small area (high heel, sharp knife edge, pin point) gives high pressure; sinking into snow or mud"""
    out = (f'<path d="M20 230H620" stroke="#B9D8F2" stroke-width="40"/>'
           f'<rect x="60" y="200" width="220" height="22" rx="10" fill="{BROWN}" {SW3}/><path d="M150 200V120M210 200V120" {SW}/>{label(170, 280, "wide snowshoe", size=19)}'
           f'<path d="M430 245V140M490 245V140" {SW}/><path d="M424 250H496" stroke="{INK}" stroke-width="10"/>'
           f'<path d="M410 214q50 30 100 0" fill="none" stroke="#7FAFD9" stroke-width="4"/>{label(460, 280, "narrow boot", size=19)}'
           f'{label(170, 100, "same weight", size=17, fill=GREY)}{label(460, 100, "same weight", size=17, fill=GREY)}')
    return svg(640, 300, out)


@qfig("8:9.3")
def gas_box_walls():
    """gas pressure in a sealed container: gas particles move fast in all directions and collide with (hit) the walls; heating makes them faster, squeezing into a smaller volume makes more collisions"""
    pts = ((80, 80), (160, 140), (230, 70), (120, 200), (260, 190), (300, 110))
    out = f'<rect x="40" y="40" width="300" height="210" rx="10" fill="#F4F8FF" {SW}/>'
    for (x, y), (dx, dy) in zip(pts, ((-30, -20), (30, 20), (40, -20), (-30, 25), (25, 30), (35, -10))):
        out += f'<circle cx="{x}" cy="{y}" r="11" fill="{BLUE}"/><path d="M{x} {y}l{dx} {dy}" stroke="{BLUE}" stroke-width="3"/>'
    out += (f'<path d="M332 96l14 -8M332 104l18 0M332 112l14 8" stroke="{RED}" stroke-width="4"/>{label(400, 110, "particle hits the wall", size=18, anchor="start")}'
            f'{label(190, 285, "sealed box of gas", size=19)}')
    return svg(640, 300, out)


@qfig("8:9.3", "8:13.1")
def high_low_wind():
    """atmospheric pressure and wind: air moves from high pressure to low pressure; air is denser near the ground (sea level) than high up"""
    out = (f'<circle cx="150" cy="150" r="80" fill="#FBE3E1" {SW3}/>{label(150, 166, "H", size=54, fill=RED)}'
           f'<circle cx="490" cy="150" r="80" fill="#E1ECFB" {SW3}/>{label(490, 166, "L", size=54, fill=BLUE)}'
           + "".join(f'<path d="M250 {120 + k * 30}H380" stroke="{GREY}" stroke-width="6"/><path d="M372 {110 + k * 30}L392 {120 + k * 30}L372 {130 + k * 30}Z" fill="{GREY}"/>' for k in range(3))
           + label(320, 100, "wind", size=20) + label(150, 262, "high pressure", size=18) + label(490, 262, "low pressure", size=18))
    return svg(640, 280, out)


@qfig("8:9.5")
def tea_diffusion():
    """diffusion is faster when hot: a tea bag (or a drop of dye) spreading in a cup of hot water and a cup of cold water; particles move from high concentration to low concentration"""
    def cup(x, n, spread, name, c):
        return (_beaker(x, 80, 200, 190, fill=c, level=0.8) + f'<rect x="{x + 80}" y="210" width="40" height="40" rx="4" fill="{BROWN}" {SW3}/><path d="M{x + 100} 210V40" stroke="{GREY}" stroke-width="2"/>'
                + _dots(x + 100 - spread, 250 - spread, 2 * spread, spread, n, r=5, c="#8A5A2B", seed=x) + label(x + 100, 300, name, size=19))
    return svg(640, 320, cup(40, 30, 90, "hot water", "#FBE3E1") + cup(380, 12, 30, "cold water", "#E1ECFB"))


@qfig("8:9.5", "8:2.2")
def alveolus_gases():
    """gas exchange by diffusion in the lungs: oxygen diffuses from an air sac (alveolus) into the blood in a capillary; carbon dioxide diffuses from the blood into the air sac"""
    out = (f'<circle cx="220" cy="160" r="110" fill="#FDE2E2" {SW}/>{label(220, 110, "air sac", size=19)}'
           f'<path d="M340 40Q300 160 340 290" fill="none" stroke="{RED}" stroke-width="34" stroke-linecap="round"/>{label(480, 50, "capillary (blood)", size=18)}'
           + arrow(240, 150, 86, BLUE, "") + arrow(326, 200, -86, GREY, "")
           + arrow(380, 250, 50, BLUE, "") + label(442, 257, "oxygen", size=17, anchor="start")
           + arrow(380, 290, 50, GREY, "") + label(442, 297, "carbon dioxide", size=17, anchor="start"))
    return svg(640, 310, out)


@qfig("8:10.1")
def transparency3():
    """light passes through transparent materials (clear glass), some light through translucent materials (frosted glass, tissue paper) and none through opaque materials (wood) which make a shadow; light travels in straight lines"""
    out = f'{_candle(50, 170)}'
    for i, (name, c, op) in enumerate((("clear glass", "#E6F4FF", 1), ("frosted glass", "#DDE3EA", 0.5), ("wood", BROWN, 0))):
        y = 40 + i * 100
        out += (f'<path d="M80 150L200 {y + 40}" stroke="{YEL}" stroke-width="10" opacity=".9"/><rect x="200" y="{y}" width="26" height="80" rx="4" fill="{c}" {SW3}/>'
                + (f'<path d="M226 {y + 40}H430" stroke="{YEL}" stroke-width="10" opacity="{op}"/>' if op else f'<rect x="226" y="{y + 10}" width="204" height="60" fill="#5B6577" opacity=".25"/>')
                + label(446, y + 46, name, size=17, anchor="start"))
    return svg(640, 340, out)


@qfig("8:10.3")
def straw_glass():
    """refraction: a straw (pencil) in a glass of water looks bent at the surface because light changes speed and direction going from water into air"""
    out = (_beaker(220, 60, 200, 240, fill="#CFE3FF", level=0.6)
           + f'<path d="M180 30L300 156" stroke="{RED}" stroke-width="14" stroke-linecap="round"/><path d="M300 156L370 280" stroke="{RED}" stroke-width="14" stroke-linecap="round" opacity=".8"/>'
           + label(520, 140, "water surface", size=17) + f'<path d="M450 136L420 156" stroke="{INK}" stroke-width="2"/>'
           + label(520, 260, "straw looks bent", size=17))
    return svg(640, 320, out)


@qfig("8:10.5")
def filters_light():
    """coloured light: white light through a red filter comes out red (the filter absorbs the other colours); a blue object looks black in red light; primary colours of light red, green and blue"""
    out = (f'<path d="M40 150H240" stroke="#fff" stroke-width="26"/><path d="M40 150H240" stroke="{INK}" stroke-width="2" stroke-dasharray="4 4"/>{label(140, 120, "white light", size=18)}'
           f'<rect x="240" y="80" width="26" height="140" rx="4" fill="{RED}" opacity=".85" {SW3}/>{label(253, 250, "red filter", size=18)}'
           f'<path d="M266 150H520" stroke="{RED}" stroke-width="20"/><circle cx="560" cy="150" r="40" fill="#C0504D" {SW3}/>{label(560, 220, "red ball", size=18)}')
    return svg(640, 270, out)


@qfig("8:11.1")
def compass_ring():
    """magnetic field of a bar magnet shown with plotting compasses: compass needles point along the field lines, from the north pole (N) to the south pole (S)"""
    import math
    out = f'<rect x="220" y="145" width="100" height="50" fill="{RED}" {SW3}/><rect x="320" y="145" width="100" height="50" fill="{BLUE}" {SW3}/>{label(270, 179, "N", size=26, fill="#fff")}{label(370, 179, "S", size=26, fill="#fff")}'
    for k in range(12):
        a = (k + 0.5) / 12 * 2 * math.pi; x, y = 320 + 230 * math.cos(a), 170 + 130 * math.sin(a)
        bx = by = 0
        for px, q in ((250, 1), (390, -1)):   # field of the N pole (pushes out) and the S pole (pulls in)
            dx, dy = x - px, y - 170; r3 = (dx * dx + dy * dy) ** 1.5; bx += q * dx / r3; by += q * dy / r3
        ang = math.degrees(math.atan2(by, bx))
        out += f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f})"><circle r="20" fill="#fff" {SW3}/><path d="M0 -4L14 0L0 4Z" fill="{RED}"/><path d="M0 -4L-14 0L0 4Z" fill="{GREY}"/></g>'
    return svg(640, 340, out)


@qfig("8:11.2", "8:11.3")
def coil_nail():
    """electromagnet: a coil of insulated wire wrapped around an iron nail (core) connected to a cell picks up paperclips; more turns or more current makes it stronger; switch off and it loses its magnetism"""
    coil = "".join(f'<ellipse cx="{200 + k * 22}" cy="140" rx="10" ry="34" fill="none" stroke="{ORANGE}" stroke-width="5"/>' for k in range(10))
    out = (f'<rect x="170" y="128" width="280" height="24" rx="4" fill="{GREY}" {SW3}/>{coil}'
           f'<path d="M200 106V60H280M400 106V60H340" fill="none" {SW3}/><path d="M280 44V76M290 52V68M330 44V76M340 52V68" {SW3}/>'
           + "".join(f'<path d="M{460 + k * 6} {160 + k * 22}h22a6 6 0 0 1 0 12h-18" fill="none" stroke="{GREY}" stroke-width="3"/>' for k in range(4))
           + label(310, 30, "cells", size=17) + label(300, 220, "iron nail inside a coil of wire", size=18) + label(530, 270, "paperclips", size=17))
    return svg(640, 290, out)


@qfig("8:12.1", "8:12.2", "8:12.3")
def resource_cards():
    """energy resources: fossil fuels coal, oil and natural gas (non-renewable, will run out) and wind, solar, hydroelectric (renewable, will not run out); fuels for power stations"""
    items = (("coal", '<path d="M-30 20L-20 -14L10 -24L32 0L24 22Z" fill="#333"/>'), ("oil", f'<path d="M-14 -30H14V30H-14Z" fill="#5B4636"/><path d="M-14 -16H14" stroke="{YEL}" stroke-width="5"/>'),
             ("gas", f'<path d="M0 -30C24 0 18 28 0 28C-18 28 -24 0 0 -30Z" fill="{BLUE}"/>'), ("wind", f'<path d="M0 -10V34M0 -10L-24 -32M0 -10L28 -20M0 -10L-4 18" {SW3}/>'),
             ("solar", f'<path d="M-30 20L-18 -20H30L18 20Z" fill="#2F4D8A" {SW3}/>'), ("water", f'<path d="M-30 0q15 -12 30 0t30 0M-30 16q15 -12 30 0t30 0" fill="none" stroke="{BLUE}" stroke-width="5"/>'))
    out = ""
    for i, (n, g) in enumerate(items):
        x = 60 + i * 102
        out += f'<rect x="{x - 46}" y="40" width="92" height="110" rx="10" fill="#fff" {SW3}/><g transform="translate({x} 86)">{g}</g>{label(x, 140, n, size=17)}'
    return svg(640, 180, out)


@qfig("8:13.2")
def greenhouse_sources():
    """greenhouse gases (carbon dioxide, methane) from human activities: burning fossil fuels in cars and factories, cutting down forests (deforestation), farming cattle; global warming and climate change"""
    out = (f'<rect x="40" y="170" width="90" height="70" fill="{GREY}" {SW3}/><rect x="96" y="100" width="22" height="70" fill="{GREY}" {SW3}/>'
           f'<circle cx="114" cy="80" r="16" fill="#9AA3B2"/><circle cx="132" cy="56" r="20" fill="#B6BDC9"/>{label(90, 270, "factory", size=17)}'
           f'<rect x="200" y="200" width="120" height="36" rx="12" fill="{RED}" {SW3}/><circle cx="226" cy="240" r="12" fill="{INK}"/><circle cx="296" cy="240" r="12" fill="{INK}"/>'
           f'<circle cx="190" cy="226" r="10" fill="#B6BDC9"/>{label(260, 270, "car", size=17)}'
           f'<rect x="372" y="212" width="26" height="28" fill="{BROWN}" {SW3}/><ellipse cx="385" cy="212" rx="13" ry="5" fill="#E8C99A" {SW3}/><rect x="410" y="222" width="80" height="18" rx="9" fill="{BROWN}" {SW3}/>{label(430, 270, "cut trees", size=17)}'
           f'<ellipse cx="540" cy="210" rx="50" ry="28" fill="#fff" {SW3}/><circle cx="580" cy="196" r="16" fill="#fff" {SW3}/><path d="M510 236V254M570 236V254" {SW3}/>{label(540, 270, "cattle", size=17)}'
           f'{label(320, 40, "these add greenhouse gases to the air", size=18, fill=GREY)}')
    return svg(640, 290, out)


@qfig("8:14.1")
def galaxy_shapes():
    """galaxies: spiral, elliptical and irregular galaxies are huge groups of billions of stars held together by gravity; the Milky Way is a spiral galaxy"""
    import math
    sp = "".join(f'<circle cx="{120 + r * math.cos(a + r / 18):.0f}" cy="{150 + 0.6 * r * math.sin(a + r / 18):.0f}" r="2.5" fill="#fff"/>' for a in (0, math.pi) for r in range(8, 100, 4))
    import random
    g = random.Random(4)
    el = "".join(f'<circle cx="{320 + 70 * r * math.cos(a):.0f}" cy="{150 + 42 * r * math.sin(a):.0f}" r="2.5" fill="#fff"/>' for r, a in ((g.random() ** 0.7, g.uniform(0, 6.3)) for _ in range(110)))
    ir = "".join(f'<circle cx="{cx + g.gauss(0, 18):.0f}" cy="{cy + g.gauss(0, 14):.0f}" r="2.5" fill="#fff"/>' for cx, cy in ((490, 120), (545, 170), (505, 190)) for _ in range(16))
    out = (f'<rect x="0" y="40" width="640" height="220" rx="16" fill="#1B2433"/>{sp}{el}{ir}'
           + label(120, 290, "spiral", size=19) + label(320, 290, "elliptical", size=19) + label(530, 290, "irregular", size=19))
    return svg(640, 300, out)


@qfig("8:14.2")
def star_planets():
    """planetary system: planets (and dwarf planets, asteroids, comets) orbit a star because of gravity; exoplanets orbit other stars; inner rocky planets and outer gas giants"""
    out = f'<circle cx="80" cy="150" r="56" fill="{YEL}" {SW3}/>{label(80, 236, "star", size=18)}'
    for i, (r, c, d) in enumerate(((10, GREY, 170), (14, ORANGE, 240), (15, BLUE, 310), (12, RED, 380), (34, "#E3B27A", 480), (28, "#E8D49A", 590))):
        out += f'<path d="M80 {150 - d + 80}A{d - 80} {d - 80} 0 0 1 80 {150 + d - 80}" fill="none" stroke="{GREY}" stroke-width="1.5" stroke-dasharray="4 6"/>' if False else ""
        out += f'<circle cx="{d}" cy="150" r="{r}" fill="{c}" {SW3}/>'
    return svg(640, 260, out + label(275, 210, "rocky planets", size=17, fill=GREY) + label(535, 210, "gas giants", size=17, fill=GREY))


LIBRARY.update({n: f for n, f in list(globals().items()) if n in QFIG})


# the library drawings' lessons, for question pictures (tools/video_figs.py)
QFIG.update({"plate": ("8:1.1",), "iodine": ("8:1.1",), "car": ("8:1.1",), "energy_curves": ("8:1.1",), "gut": ("8:1.1",), "repair": ("8:1.1",), "kj_bars": ("8:1.1",), "bear": ("8:1.1",), "vitamins": ("8:1.1",), "glasses": ("8:1.1",), "calcium": ("8:1.1",), "fuel_order": ("8:1.1",), "balance": ("8:1.2",), "needs": ("8:1.2",), "eat_plate": ("8:1.2",), "malnutrition": ("8:1.2",), "lunchbox": ("8:1.2",), "junk_lunch": ("8:1.2",), "sleep": ("8:1.3",), "exercise": ("8:1.3",), "heart_rate": ("8:1.3",), "smoking": ("8:1.3",), "skeleton": ("8:2.1",), "joints": ("8:2.1",), "model_arm": ("8:2.1",), "muscle_pair": ("8:2.1",), "airways": ("8:2.2",), "chest": ("8:2.2",), "limewater": ("8:2.2",), "gas_bars": ("8:2.2",), "exchange": ("8:2.2",), "mito_cell": ("8:2.2",), "blood": ("8:2.3",), "blood_tube": ("8:2.3",), "blood_cells": ("8:2.3",), "blood_groups": ("8:2.3",), "levels": ("8:3.1",), "habitats": ("8:3.1",), "choice_chamber": ("8:3.1",), "daisy_bars": ("8:3.1",), "adaptations": ("8:3.1",), "seed_vault": ("8:3.2",), "banyan": ("8:3.2",), "fragments": ("8:3.2",), "two_jars": ("8:3.2",), "mercury": ("8:3.2",), "helium": ("8:4.1",), "bricks": ("8:4.1",), "balloon_water": ("8:4.1",), "charges": ("8:4.1",), "sodium": ("8:4.1",), "carbon": ("8:4.1",), "hydrogen_pair": ("8:4.1",), "isotopes": ("8:4.1",), "blocks": ("8:4.1",), "models": ("8:4.2",), "gold_foil": ("8:4.2",), "matter_tree": ("8:5.1",), "two_beakers_mix": ("8:5.1",), "purity_bar": ("8:5.1",), "carats": ("8:5.1",), "separations": ("8:5.2",), "chromatography": ("8:5.2",), "dissolve": ("8:5.3",), "concentration": ("8:5.3",), "saturated": ("8:5.3",), "kno3_curve": ("8:5.3",), "flame_test": ("8:6.1",), "extraction": ("8:6.1",), "water_metals": ("8:6.2",), "h2_graph": ("8:6.2",), "acid_tubes": ("8:6.3",), "temp_bars": ("8:6.3",), "series": ("8:6.4",), "displacement": ("8:6.4",), "thermo_beaker": ("8:7.1",), "energy_profile": ("8:7.1",), "temp_chart": ("8:7.1",), "speeds": ("8:8.1",), "speed_triangle": ("8:8.1",), "track": ("8:8.1",), "lee_run": ("8:8.1",), "chase": ("8:8.1",), "cyclist": ("8:8.1",), "tug": ("8:8.3",), "cones": ("8:8.3",), "box_forces": ("8:8.3",), "door": ("8:8.4",), "coins_ruler": ("8:8.4",), "pfa_triangle": ("8:9.1",), "pushpin": ("8:9.1",), "press_tiles": ("8:9.1",), "brick_clay": ("8:9.1",), "bottle_jets": ("8:9.2",), "depth_graph": ("8:9.2",), "gas_boxes": ("8:9.3",), "mountain_air": ("8:9.3",), "states3": ("8:9.4",), "diffuse_beakers": ("8:9.5",), "perfume_room": ("8:9.5",), "em_spectrum": ("8:10.1",), "beams3": ("8:10.1",), "cards_line": ("8:10.1",), "materials3": ("8:10.1",), "specular_diffuse": ("8:10.2",), "mirror_image": ("8:10.2",), "reflect_data": ("8:10.2",), "cup_coin": ("8:10.3",), "raindrop": ("8:10.4",), "poles": ("8:11.1",), "magnet_pick": ("8:11.1",), "field": ("8:11.1",), "electromagnet": ("8:11.2",), "clips_graph": ("8:11.2",), "power_station": ("8:12.2",), "co2_bars": ("8:12.2",), "fission": ("8:12.2",), "cans_sun": ("8:12.3",), "wind_turbine": ("8:12.3",), "climate_graph": ("8:13.1",), "torches": ("8:13.1",), "sun_rays": ("8:13.1",), "co2_curve": ("8:13.2",), "jars_lamp": ("8:13.2",), "greenhouse": ("8:13.2",), "cattle": ("8:13.2",), "galaxy": ("8:14.1",), "balloon": ("8:14.1",), "solar_system": ("8:14.2",), "orbit_bars": ("8:14.2",), "comet": ("8:14.2",)})


# ---------------------------------------------------------------- question pictures, second batch (12 Dec 2026)
@qfig("8:9.4")
def heat_expand():
    """the particle model: when a solid, liquid or gas is heated its particles move faster and spread out, so it expands (a bigger volume); cooling makes it contract; particles do not get bigger"""
    out = ("".join(f'<circle cx="{90 + (k % 5) * 26}" cy="{110 + (k // 5) * 26}" r="11" fill="{BLUE}"/>' for k in range(20))
           + f'<rect x="70" y="90" width="140" height="120" fill="none" {SW3}/>{label(140, 250, "cold", size=18)}'
           + "".join(f'<circle cx="{410 + (k % 5) * 38}" cy="{94 + (k // 5) * 38}" r="11" fill="{RED}"/>' for k in range(20))
           + f'<rect x="388" y="72" width="204" height="166" fill="none" {SW3}/>{label(490, 270, "hot: particles spread out", size=18)}'
           + arrow(240, 150, 120, ORANGE, "") + label(300, 130, "heat", size=18))
    return svg(640, 290, out)


@qfig("8:10.2")
def mirror_normal():
    """law of reflection: a ray of light hits a plane mirror; the normal is drawn at 90° to the mirror; the angle of incidence equals the angle of reflection"""
    out = (f'<path d="M60 240H580" stroke="{GREY}" stroke-width="10"/>' + "".join(f'<path d="M{70 + k * 30} 246l-14 18" stroke="{GREY}" stroke-width="3"/>' for k in range(17))
           + f'<path d="M320 240V50" stroke="{INK}" stroke-width="3" stroke-dasharray="8 6"/>{label(320, 40, "normal", size=17)}'
           + f'<path d="M140 80L320 240L500 80" fill="none" stroke="{RED}" stroke-width="5"/>'
           + f'<path d="M290 214A40 40 0 0 1 320 200" fill="none" stroke="{BLUE}" stroke-width="3"/><path d="M320 200A40 40 0 0 1 350 214" fill="none" stroke="{GREEN}" stroke-width="3"/>'
           + label(120, 70, "incoming ray", size=17) + label(520, 70, "reflected ray", size=17) + label(320, 290, "plane mirror", size=17))
    return svg(640, 300, out)


@qfig("8:10.3")
def block_refraction():
    """refraction in a glass block: light slows down and bends towards the normal going into glass, and bends away from the normal coming out into air"""
    out = (f'<rect x="200" y="90" width="240" height="140" fill="#DDEFFA" opacity=".9" {SW3}/>'
           f'<path d="M100 20L250 90L340 230L490 300" fill="none" stroke="{RED}" stroke-width="5"/>'
           f'<path d="M250 40V140M340 180V280" stroke="{INK}" stroke-width="2" stroke-dasharray="6 6"/>{label(540, 166, "glass block", size=18)}{label(80, 50, "air", size=17)}')
    return svg(640, 310, out)


@qfig("8:6.2")
def sodium_water():
    """metals and water: sodium and potassium react quickly with cold water, fizzing and moving about on the surface, making hydrogen gas and an alkaline metal hydroxide solution"""
    out = (f'<path d="M60 120V260H580V120" fill="none" {SW}/><rect x="63" y="150" width="514" height="107" fill="#CFE3FF"/>'
           f'<rect x="290" y="138" width="40" height="22" rx="8" fill="#C9CFD8" {SW3}/>' + "".join(f'<circle cx="{270 + k * 14}" cy="{126 - (k % 3) * 10}" r="5" fill="#fff" {SW3}/>' for k in range(6))
           + f'<path d="M330 150q30 -4 60 6" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="5 5"/>{label(310, 300, "a small piece of sodium on water", size=18)}{label(450, 100, "fizzing", size=17)}')
    return svg(640, 320, out)


@qfig("8:13.2")
def ice_age_cycle():
    """Earth's climate changes naturally in cycles: ice ages (glacial periods, cold, more ice) and warmer interglacial periods; now human activity is warming the climate quickly"""
    import math
    pts = " ".join(f"{60 + t * 5},{170 - 60 * math.sin(t / 10) - 20 * math.sin(t / 3.7):.0f}" for t in range(100))
    lx, ly = pts.split()[-1].split(',')
    out = (f'<path d="M60 40V260H580" fill="none" {SW3}/><polyline points="{pts}" fill="none" stroke="{BLUE}" stroke-width="4"/>'
           f'<path d="M{lx} {ly}L575 50" stroke="{RED}" stroke-width="5"/>{label(320, 296, "time (thousands of years ago → now)", size=17)}'
           f'{label(170, 60, "warm", size=17, fill=RED)}{label(330, 250, "ice age", size=17, fill=BLUE)}')
    return svg(640, 310, out)


LIBRARY.update({n: f for n, f in list(globals().items()) if n in QFIG and n not in LIBRARY and callable(f)})
