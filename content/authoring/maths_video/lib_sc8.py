# -*- coding: utf-8 -*-
"""Science Stage 8 drawing library: moving drawings for the lesson videos, kept here so any Stage 8 video can reuse them
(user, 11 Dec: "draw them and keep them in each stage's library"). Every drawing returns an SVG for ART(id, svg, x, y, w);
the parts that move or appear later carry data-p (data-o = turning point), animated with PA / SHOW / DRAW / FLOW.
A data-p element never carries its own transform attribute: it is wrapped in a <g> instead.
tools/lib_preview.py renders every drawing in LIBRARY to web/library/anim/sc8/ for browsing."""
from maths_video.art_body import svg, label, INK, RED, BLUE, YEL, GREEN, SW

ORANGE, BROWN, CREAM, PINK, GREY, PALE = "#F28C28", "#B9773C", "#F6DFA6", "#F7B2AC", "#8A94A6", "#EEF2F8"
SW3 = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


# ---------------------------------------------------------------- small foods (drawn around 0,0, about 60 px wide)
def bread(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-30 18V-8C-38-12-38-30-22-32C-12-42 12-42 22-32C38-30 38-12 30-8V18Z" fill="#E7B46A" {SW3}/>'
            f'<path d="M-22 18V-4C-28-8-28-22-16-24C-8-32 8-32 16-24C28-22 28-8 22-4V18Z" fill="#FBE3B2"/></g>')


def potato(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-34 2C-34-18-12-26 6-22C26-20 36-8 32 8C28 24 4 26-12 22C-26 20-34 14-34 2Z" fill="{BROWN}" {SW3}/>'
            f'<circle cx="-12" cy="-6" r="2.5" fill="{INK}"/><circle cx="10" cy="4" r="2.5" fill="{INK}"/><circle cx="18" cy="-10" r="2" fill="{INK}"/></g>')


def sugar(x, y, k=1):
    cube = lambda dx, dy: f'<path d="M{dx} {dy}l14-7 14 7v16l-14 7-14-7Z" fill="#fff" {SW3}/><path d="M{dx} {dy}l14 7 14-7M{dx + 14} {dy + 7}v16" fill="none" {SW3}/>'
    return f'<g transform="translate({x} {y}) scale({k})">{cube(-30, -2)}{cube(-2, -2)}{cube(-16, -22)}</g>'


def cheese(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-34 20V-6L26-26 34-4V20Z" fill="{YEL}" {SW3}/><path d="M-34-6L34-4" fill="none" {SW3}/>'
            f'<circle cx="-12" cy="8" r="5" fill="#E8B400"/><circle cx="14" cy="6" r="4" fill="#E8B400"/></g>')


def fish(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-30 0C-16-18 14-18 24 0C14 18-16 18-30 0Z" fill="#9DC3F2" {SW3}/>'
            f'<path d="M24 0L40-14V14Z" fill="#9DC3F2" {SW3}/><circle cx="-16" cy="-3" r="3" fill="{INK}"/></g>')


def egg(x, y, k=1):
    return f'<g transform="translate({x} {y}) scale({k})"><ellipse cx="0" cy="0" rx="22" ry="28" fill="#FFF7E8" {SW3}/></g>'


def oil(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-10-34h20v10l10 10v44h-40v-44l10-10Z" fill="#F7D046" {SW3}/>'
            f'<path d="M-14 4h28" stroke="#E0A800" stroke-width="10"/></g>')


def orange_fruit(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><circle r="26" fill="{ORANGE}" {SW3}/><path d="M0-26C4-36 14-38 18-34C12-30 6-28 0-26Z" fill="{GREEN}" {SW3}/>'
            f'<circle cx="-8" cy="-8" r="3" fill="#FFB866"/></g>')


def carrot(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-8-24L8-24L2 30L-2 30Z" fill="{ORANGE}" {SW3}/>'
            f'<path d="M0-24C-10-38-4-44 0-34C4-44 10-38 0-24Z" fill="{GREEN}" {SW3}/><path d="M-5-10h5M-3 6h5" {SW3}/></g>')


def milk(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-18-20L-10-34H10L18-20V32H-18Z" fill="#fff" {SW3}/>'
            f'<rect x="-14" y="-4" width="28" height="18" rx="3" fill="{BLUE}"/><path d="M-18-20H18" {SW3}/></g>')


def broccoli(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-6 6L-4 30H4L6 6Z" fill="#7BC46B" {SW3}/>'
            f'<circle cx="-14" cy="-4" r="13" fill="{GREEN}" {SW3}/><circle cx="14" cy="-4" r="13" fill="{GREEN}" {SW3}/><circle cx="0" cy="-16" r="15" fill="{GREEN}" {SW3}/></g>')


def glass(x, y, k=1, p=None):
    fill = f'<g data-p="{p}" data-o="50% 100%"><path d="M-17 -10H17L14 30H-14Z" fill="#7EC8F2"/></g>' if p else '<path d="M-17 -10H17L14 30H-14Z" fill="#7EC8F2"/>'
    return f'<g transform="translate({x} {y}) scale({k})">{fill}<path d="M-20-30H20L15 32H-15Z" fill="none" {SW3}/></g>'


def rice(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-28-4C-26-22 26-22 28-4Z" fill="#fff" {SW3}/>'
            f'<path d="M-32-4H32C30 18 14 26 0 26C-14 26-30 18-32-4Z" fill="#E0483E" {SW3}/></g>')


def bean(x, y, k=1):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M-30 6C-30-14 30-14 30 6C30 14-30 14-30 6Z" fill="#7BC46B" {SW3}/>'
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
    """parts s1–s5 (carbohydrates, proteins, fats and oils, vitamins, minerals), w (water), f (fibre), tag (the 'not nutrients' tag)"""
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
            f'<g data-p="tag"><rect x="450" y="384" width="140" height="36" rx="18" fill="{INK}"/>{label(520, 409, "not nutrients", size=18, fill="#fff")}</g>')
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
    out += (f'<g data-p="dropper"><g transform="translate({IOD_X[0]} 40)"><path d="M-8 0h16v62l-8 16-8-16Z" fill="#FBE3D0" {SW3}/>'
            f'<rect x="-14" y="-26" width="28" height="30" rx="12" fill="{RED}" {SW3}/><path d="M-5 40h10v22l-5 10-5-10Z" fill="#C8741A"/></g></g>'
            f'{label(300, 30, "iodine solution", size=20, fill=GREY)}')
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
           f'<text x="34" y="165" font-size="22" text-anchor="middle" transform="rotate(-90 30 165)">energy in the blood</text>{label(576, 336, "time after eating", size=22, anchor="end")}'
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
    sun = (f'<g data-p="sun"><g transform="translate(640 66)"><g data-p="rays">' + "".join(f'<path d="M0-34V-46" transform="rotate({a})" stroke="#E8B400" stroke-width="6" stroke-linecap="round"/>' for a in range(0, 360, 45))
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
    items = [("1", "carbohydrate", "#E7B46A", "glycogen (liver)"), ("2", "fat", "#F7D046", "the main store"), ("3", "protein", "#F7B2AC", "last: muscle")]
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
