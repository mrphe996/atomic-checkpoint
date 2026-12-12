# -*- coding: utf-8 -*-
"""Stage 9 Science drawing library (user, 11 Dec: "draw them and keep them in each stage's library").
Every drawing returns an SVG for ART(id, svg, x, y, w); its moving parts carry data-p names, listed in each docstring.
Shared helpers, colours and keyframes come from the Stage 8 library."""
from maths_video.lib_sc8 import *   # svg, label, colours, keyframes (GROW, GROWX, SPIN, TIP, GONE, TEMP, …), dtg(), arrow()

LIBRARY = {}

LEAF = "#5BAE5B"


# ================================================================ Unit 1: photosynthesis and transport in plants
def pondweed_lamp():
    """parts b1, b2 (bubble paths: FLOW), r1, r2 (rates)"""
    def beaker(x, lamp_x, d, part):
        weed = "".join(f'<path d="M{x} 330Q{x + s * 14} {300 - k * 30} {x + s * 6} {270 - k * 40}" stroke="{LEAF}" stroke-width="7" fill="none" stroke-linecap="round"/>'
                       for k, s in ((0, 1), (1, -1), (2, 1)))
        return (f'<path d="M{x - 70} 150H{x + 70}V330C{x + 70} 344 {x - 70} 344 {x - 70} 330Z" fill="#CFEAF6"/><path d="M{x - 70} 120V330C{x - 70} 344 {x + 70} 344 {x + 70} 330V120" fill="none" {SW}/>'
                + weed + f'<path data-p="{part}" d="M{x + 6} 200V156" fill="none" stroke="none"/>'
                f'<path d="M{lamp_x} 230L{lamp_x + 40 * d} 210V250Z" fill="{YEL}" {SW3}/><rect x="{lamp_x - 22 if d > 0 else lamp_x}" y="218" width="22" height="24" fill="{GREY}" {SW3}/>')
    out = (beaker(170, 60, 1, "b1") + beaker(400, 600, -1, "b2")
           + f'{label(150, 380, "lamp 10 cm away", size=19)}{label(470, 380, "lamp 50 cm away", size=19)}'
           f'<g data-p="r1">{label(170, 100, "40 bubbles/min", size=21, fill=GREEN)}</g><g data-p="r2">{label(400, 100, "6 bubbles/min", size=21, fill=GREY)}</g>')
    return svg(640, 400, out)


def bubbles_graph():
    """parts p1–p3 (points), ln (curve: DRAW)"""
    return dtg(50, 40, 10, 10, "distance of lamp (cm)", "bubbles per minute", [("ln", [(10, 40), (20, 26), (30, 15), (40, 9), (50, 6)], GREEN)])


def starch_leaf():
    """parts paper (black paper over half), brown (iodine on the leaf), bb (the uncovered half turning blue-black), lab"""
    half = 'M320 60C460 80 560 180 560 230C560 280 460 380 320 400Z'
    other = 'M320 60C180 80 80 180 80 230C80 280 180 380 320 400Z'
    out = (f'<path d="{other}" fill="{LEAF}" {SW}/><path d="{half}" fill="{LEAF}" {SW}/>'
           f'<g data-p="brown"><path d="{other}" fill="#C98A3A" opacity=".85"/><path d="{half}" fill="#C98A3A" opacity=".85"/></g>'
           f'<g data-p="bb"><path d="{other}" fill="#1E2A4A"/></g><path d="M320 60V400" {SW3}/>'
           f'<g data-p="paper"><path d="M330 50H580V410H330Z" fill="{INK}" opacity=".9"/>{label(455, 236, "black paper", size=20, fill="#fff")}</g>'
           f'<g data-p="lab">{label(190, 440, "uncovered: blue-black", size=19, fill="#1E2A4A")}{label(450, 440, "covered: stays brown", size=19, fill="#8A5A1A")}</g>')
    return svg(640, 460, out)


def celery():
    """parts red (dye climbing the stalk: GROW), veins (red veins in the leaves), cut (cross-section with a ring of red dots)"""
    out = (f'<path d="M80 300H300V420C300 434 80 434 80 420Z" fill="#E87C7C"/><path d="M80 240V420C80 434 300 434 300 420V240" fill="none" {SW}/>'
           f'<path d="M180 400V120" stroke="#B9E07A" stroke-width="30" stroke-linecap="round"/>'
           f'<g data-p="red" data-o="50% 100%"><path d="M180 400V130" stroke="#D84A4A" stroke-width="8"/><path d="M172 400V140M188 400V140" stroke="#D84A4A" stroke-width="4"/></g>'
           + "".join(f'<path d="M180 125Q{180 + d * 60} {70} {180 + d * 100} {60 + abs(d) * 10}" stroke="{LEAF}" stroke-width="26" fill="none" stroke-linecap="round"/>' for d in (-1, 0.2, 1)) +
           f'<g data-p="veins">' + "".join(f'<path d="M180 125Q{180 + d * 60} {70} {180 + d * 100} {60 + abs(d) * 10}" stroke="#D84A4A" stroke-width="4" fill="none"/>' for d in (-1, 0.2, 1)) + '</g>'
           f'<g data-p="cut"><circle cx="470" cy="250" r="110" fill="#D9F0A3" {SW}/>' + "".join(f'<circle cx="{470 + 80 * __import__("math").cos(a / 9 * 6.283):.0f}" cy="{250 + 80 * __import__("math").sin(a / 9 * 6.283):.0f}" r="10" fill="#D84A4A"/>' for a in range(9))
           + f'{label(470, 400, "cut across", size=20)}</g>')
    return svg(620, 440, out)


def turgid():
    """parts t (turgid cell), f (flaccid cell), lt, lf"""
    out = (f'<g data-p="t"><rect x="40" y="60" width="240" height="220" rx="14" fill="#E3F3D0" stroke="{LEAF}" stroke-width="10"/><rect x="60" y="80" width="200" height="180" rx="40" fill="#A9D8F2" {SW3}/></g>'
           f'<g data-p="lt">{label(160, 320, "turgid: firm", size=22, fill=BLUE)}</g>'
           f'<g data-p="f"><rect x="360" y="60" width="240" height="220" rx="14" fill="#E3F3D0" stroke="{LEAF}" stroke-width="10"/><path d="M420 150C430 110 540 120 540 160C560 210 500 250 450 230C410 220 400 190 420 150Z" fill="#A9D8F2" {SW3}/></g>'
           f'<g data-p="lf">{label(480, 320, "flaccid: the plant wilts", size=22, fill=RED)}</g>')
    return svg(640, 340, out)


def plant_water():
    """parts up (water dots rising in the xylem: FLOW), vap (water vapour leaving the leaves: FLOAT), roots"""
    out = (f'<path d="M0 300H640V440H0Z" fill="#C9A27A"/>'
           f'<g data-p="roots">' + "".join(f'<path d="M320 300Q{320 + d * 40} {360} {320 + d * 110} {420}" stroke="#E9D7B5" stroke-width="10" fill="none" stroke-linecap="round"/>' for d in (-1.4, -0.6, 0.6, 1.4)) + '</g>'
           f'<path d="M320 300V90" stroke="{LEAF}" stroke-width="22"/><path d="M320 300V90" stroke="#7FC4E8" stroke-width="6"/>'
           + "".join(f'<path d="M320 {y}Q{320 + d * 80} {y - 50} {320 + d * 150} {y - 30}Q{320 + d * 90} {y + 10} 320 {y}Z" fill="{LEAF}" {SW3}/>' for y, d in ((220, -1), (170, 1), (110, -1)))
           + f'<path data-p="up" d="M320 400V100" fill="none" stroke="none"/>'
           f'<g data-p="vap">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#BFE3FF" {SW3}/>' for x, y in ((150, 150), (180, 120), (480, 100), (510, 80), (160, 70))) + '</g>'
           f'{label(140, 288, "root hairs absorb water", size=19)}')
    return svg(640, 440, out)


LIBRARY.update({"pondweed_lamp": pondweed_lamp, "bubbles_graph": bubbles_graph, "starch_leaf": starch_leaf, "celery": celery, "turgid": turgid, "plant_water": plant_water})


# ================================================================ Unit 2: excretion
def mirror_breath():
    """parts breath (breath path: FLOW), mist (misty patch), drops"""
    out = (f'<rect x="330" y="60" width="240" height="320" rx="18" fill="#DDEFF8" {SW}/><path d="M360 90L400 70M360 140L460 80" stroke="#fff" stroke-width="10" stroke-linecap="round"/>'
           f'<path d="M60 230C60 170 110 140 150 150C190 160 200 200 196 230C200 260 190 290 150 300C110 310 60 290 60 230Z" fill="#F2C9A0" {SW}/><path d="M196 222H214" stroke="{INK}" stroke-width="5"/>'
           f'<path data-p="breath" d="M220 224H330" fill="none" stroke="none"/>'
           f'<g data-p="mist"><ellipse cx="450" cy="226" rx="90" ry="70" fill="#fff" opacity=".75"/></g>'
           f'<g data-p="drops">' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="#7EC8F2"/>' for x, y in ((410, 200), (440, 230), (470, 210), (490, 250), (430, 260), (460, 190))) + '</g>'
           f'{label(450, 410, "cold mirror", size=20)}')
    return svg(620, 430, out)


def urine_bar():
    """parts w, u, s (stacked bars: GROWX), lw, lu, ls"""
    out = (f'<g data-p="w" data-o="0% 50%"><rect x="40" y="80" width="532" height="70" fill="#F4E27A" {SW3}/></g>'
           f'<g data-p="u" data-o="0% 50%"><rect x="572" y="80" width="12" height="70" fill="{ORANGE}" {SW3}/></g>'
           f'<g data-p="s" data-o="0% 50%"><rect x="584" y="80" width="16" height="70" fill="{GREY}" {SW3}/></g>'
           f'<g data-p="lw">{label(300, 124, "water 95%", size=26)}</g>'
           f'<g data-p="lu">{label(578, 196, "urea 2%", size=20, fill=ORANGE, anchor="end")}</g><g data-p="ls">{label(600, 60, "salts and uric acid 3%", size=20, fill=GREY, anchor="end")}</g>')
    return svg(640, 220, out)


def water_loss():
    """parts b1–b3 (GROWX), v1–v3"""
    out = ""
    for i, (n, v, c) in enumerate((("urine", 1.5, "#F4E27A"), ("sweat", 0.5, "#7EC8F2"), ("breath", 0.45, "#D7DEEA")), 1):
        y = 40 + (i - 1) * 90; w = v * 280
        out += (f'{label(130, y + 38, n, size=23, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="150" y="{y}" width="{w:.0f}" height="56" rx="8" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(150 + w + 14, y + 38, ("1.5 L", "0.5 L", "almost 0.5 L")[i - 1], size=22, anchor="start")}</g>')
    return svg(680, 300, out)


def excretory():
    """parts k (kidneys), ur (urine paths down the ureters: FLOW), bl (bladder fill: GROW), out (urethra flow path), labels l1–l4"""
    out = (f'<path d="M320 20V140" stroke="{RED}" stroke-width="14"/><path d="M290 20V140" stroke="{BLUE}" stroke-width="14"/>'
           f'<g data-p="k"><path d="M200 90C150 90 140 170 190 190C220 200 235 170 225 150C220 135 235 115 225 100C220 92 210 90 200 90Z" fill="#B04A4A" {SW}/>'
           f'<path d="M420 90C470 90 480 170 430 190C400 200 385 170 395 150C400 135 385 115 395 100C400 92 410 90 420 90Z" fill="#B04A4A" {SW}/></g>'
           f'<path d="M226 150H290M394 150H320" stroke="{RED}" stroke-width="8"/>'
           f'<path d="M215 185C230 260 270 300 290 320M405 185C390 260 350 300 330 320" fill="none" stroke="#E9D27A" stroke-width="10"/>'
           f'<path data-p="ur" d="M215 185C230 260 270 300 290 320" fill="none" stroke="none"/><path data-p="ur2" d="M405 185C390 260 350 300 330 320" fill="none" stroke="none"/>'
           f'<path d="M260 320C260 300 360 300 360 320V360C360 400 260 400 260 360Z" fill="#fff" {SW}/>'
           f'<g data-p="bl" data-o="50% 100%"><path d="M263 340H357V360C357 396 263 396 263 360Z" fill="#F4E27A"/></g>'
           f'<path d="M310 395V440" stroke="#E9D27A" stroke-width="10"/><path data-p="out" d="M310 396V440" fill="none" stroke="none"/>'
           f'<g data-p="l1">{label(110, 140, "kidney", size=20)}</g><g data-p="l2">{label(170, 290, "ureter", size=20)}</g><g data-p="l3">{label(440, 370, "bladder", size=20)}</g><g data-p="l4">{label(400, 432, "urethra", size=20)}</g>')
    return svg(620, 450, out)


def kidney_filter():
    """parts inb (blood in: FLOW), outb (clean blood out: FLOW), uri (urine out: FLOW), l1–l3"""
    out = (f'<path d="M470 80C360 80 340 330 470 360C560 380 570 290 540 250C525 230 540 200 540 180C560 120 540 80 470 80Z" fill="#C85A5A" {SW}/>'
           f'<path d="M30 170H540" stroke="{RED}" stroke-width="14"/><path d="M540 220H30" stroke="{BLUE}" stroke-width="14"/><path d="M540 280C600 300 630 340 640 400" fill="none" stroke="#E9D27A" stroke-width="12"/>'
           f'<path data-p="inb" d="M30 170H530" fill="none" stroke="none"/><path data-p="outb" d="M530 220H30" fill="none" stroke="none"/><path data-p="uri" d="M540 280C600 300 630 340 640 400" fill="none" stroke="none"/>'
           f'<g data-p="l1">{label(40, 150, "renal artery: blood in", size=19, anchor="start", fill=RED)}</g><g data-p="l2">{label(40, 256, "renal vein: clean blood out", size=19, anchor="start", fill=BLUE)}</g>'
           f'<g data-p="l3">{label(630, 430, "urine: urea, water, salts", size=19, anchor="end")}</g>')
    return svg(680, 450, out)


LIBRARY.update({"mirror_breath": mirror_breath, "urine_bar": urine_bar, "water_loss": water_loss, "excretory": excretory, "kidney_filter": kidney_filter})


# ================================================================ Unit 3: variation and inheritance
def dna_zoom():
    """parts cell, chrom (chromosome), helix (DNA double helix), z1 z2 (zoom lines)"""
    import math
    hx = "".join(f'<path d="M{430 + i * 16} {200 + 50 * math.sin(i / 2):.0f}L{430 + i * 16} {200 - 50 * math.sin(i / 2):.0f}" stroke="{GREY}" stroke-width="4"/>' for i in range(1, 12))
    s1 = "M430 200" + "".join(f" L{430 + i * 4} {200 + 50 * math.sin(i / 8):.0f}" for i in range(1, 50))
    s2 = "M430 200" + "".join(f" L{430 + i * 4} {200 - 50 * math.sin(i / 8):.0f}" for i in range(1, 50))
    out = (f'<g data-p="cell"><circle cx="100" cy="200" r="80" fill="#FBE3D6" {SW}/><circle cx="100" cy="200" r="34" fill="#C9B7F2" {SW3}/>'
           f'{label(100, 310, "nucleus", size=19)}</g>'
           f'<g data-p="z1"><path d="M134 190L230 130M134 214L230 270" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/></g>'
           f'<g data-p="chrom"><path d="M260 130Q290 200 260 270" stroke="{BLUE}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="M320 130Q290 200 320 270" stroke="{BLUE}" stroke-width="26" fill="none" stroke-linecap="round"/>'
           f'<circle cx="290" cy="200" r="12" fill="{INK}"/>{label(290, 310, "chromosome", size=19)}</g>'
           f'<g data-p="z2"><path d="M330 180L420 150M330 220L420 250" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/></g>'
           f'<g data-p="helix">{hx}<path d="{s1}" stroke="{RED}" stroke-width="7" fill="none"/><path d="{s2}" stroke="{BLUE}" stroke-width="7" fill="none"/>{label(530, 310, "DNA: a double helix", size=19)}</g>')
    return svg(640, 330, out)


def coin_bars():
    """parts g20 b20 (after 20 tosses: GROW), g100 b100 (after 100), v1–v4"""
    out = f'<path d="M40 300H620" {SW}/>' + label(170, 340, "after 20 tosses", size=20) + label(470, 340, "after 100 tosses", size=20)
    for p, x, v, c, n in (("g20", 110, 11, PINK, "11 girls"), ("b20", 190, 9, "#A9C8F2", "9 boys"), ("g100", 410, 48, PINK, "48 girls"), ("b100", 490, 52, "#A9C8F2", "52 boys")):
        h = v * (4.6 if v < 20 else 4.6); h = v * 4.6
        out += (f'<g data-p="{p}" data-o="50% 100%"><rect x="{x}" y="{300 - h:.0f}" width="70" height="{h:.0f}" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{p}">{label(x + 35, 300 - h - 10, n, size=18)}</g>')
    return svg(640, 360, out)


def sex_cells():
    """parts egg, s1 (X sperm: SWIM), s2 (Y sperm: SWIM), xx, xy (results)"""
    sperm = lambda y, t: (f'<ellipse cx="80" cy="{y}" rx="22" ry="14" fill="#fff" {SW3}/><path d="M58 {y}C40 {y - 12} 30 {y + 12} 10 {y}" stroke="{INK}" stroke-width="3" fill="none"/>'
                          f'{label(80, y + 7, t, size=18)}')
    out = (f'<g data-p="egg"><circle cx="330" cy="170" r="90" fill="#FBE3D6" {SW}/>{label(330, 180, "egg: X", size=24)}</g>'
           f'<g data-p="s1">{sperm(110, "X")}</g><g data-p="s2">{sperm(230, "Y")}</g>'
           f'<g data-p="xx"><rect x="460" y="80" width="150" height="50" rx="25" fill="{PINK}" {SW3}/>{label(535, 113, "XX: girl", size=21)}</g>'
           f'<g data-p="xy"><rect x="460" y="210" width="150" height="50" rx="25" fill="#A9C8F2" {SW3}/>{label(535, 243, "XY: boy", size=21)}</g>')
    return svg(640, 330, out)


SWIM = [{"transform": "translateX(0)"}, {"transform": "translateX(126px)"}]


def height_hist():
    """parts b1–b6 (GROW)"""
    data = [("140–144", 2), ("145–149", 4), ("150–154", 9), ("155–159", 8), ("160–164", 5), ("165–169", 2)]
    out = f'<path d="M70 30V320H620" fill="none" {SW}/>' + "".join(f'<path d="M62 {320 - n * 28}h8" {SW3}/>{label(56, 326 - n * 28, n, size=17, anchor="end")}' for n in (0, 2, 4, 6, 8, 10))
    for i, (r, n) in enumerate(data, 1):
        x = 80 + (i - 1) * 90
        out += f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{320 - n * 28}" width="88" height="{n * 28}" fill="{BLUE if 3 <= i <= 4 else "#A9C8F2"}" {SW3}/></g>{label(x + 44, 346, r, size=16)}'
    return svg(640, 400, out + label(345, 386, "height (cm)", size=19) + f'<text x="20" y="175" font-size="18" text-anchor="middle" style="transform-box:view-box" transform="rotate(-90 20 175)">students</text>')


def worms():
    """parts r1–r10 (red worms, eaten: GONE), g1–g10 (green worms)"""
    import random
    rnd = random.Random(7)
    out = f'<rect x="20" y="20" width="600" height="340" rx="16" fill="#6FB55F"/>' + "".join(f'<path d="M{rnd.randint(30, 610)} {rnd.randint(30, 350)}l4-14" stroke="#4E9A44" stroke-width="3"/>' for _ in range(140))
    for c, col in (("r", "#E0483E"), ("g", "#5FAE4F")):
        for i in range(1, 11):
            x, y = rnd.randint(60, 580), rnd.randint(50, 330)
            out += f'<path data-p="{c}{i}" d="M{x} {y}q10-10 20 0t20 0" stroke="{col}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return svg(640, 380, out)


def mice_gens():
    """parts p1, p2, p3 (three generations: SHOW), owl"""
    mouse = lambda x, y, c: f'<ellipse cx="{x}" cy="{y}" rx="22" ry="14" fill="{c}" {SW3}/><circle cx="{x + 18}" cy="{y - 10}" r="6" fill="{c}" {SW3}/>'
    out = ""
    mixes = [(0.5, "generation 1"), (0.25, "later"), (0.05, "many generations later")]
    for i, (light, t) in enumerate(mixes, 1):
        y = 70 + (i - 1) * 110
        g = "".join(mouse(150 + k * 56, y + 10, "#C9CFDA" if k < round(light * 8) else "#4A4F5C") for k in range(8))
        out += f'<g data-p="p{i}">{label(128, y - 22, t, size=18, anchor="start", fill=GREY)}{g}</g>'
    return svg(640, 360, out)


def rabbits():
    """parts ln (logistic curve: DRAW), cap (carrying capacity line)"""
    import math
    pts = [(t, 470 / (1 + 22.5 * math.exp(-1.3 * t))) for t in [i * 0.25 for i in range(0, 33)]]
    return dtg(8, 500, 1, 100, "time (years)", "number of rabbits", [("ln", pts, ORANGE), ("cap", [(0, 465), (8, 465)], GREY)])


LIBRARY.update({"dna_zoom": dna_zoom, "coin_bars": coin_bars, "sex_cells": sex_cells, "height_hist": height_hist, "worms": worms, "mice_gens": mice_gens, "rabbits": rabbits})


# ================================================================ Unit 4: atoms and the Periodic Table
def group1():
    """parts e1–e5 (Li, Na, K, Rb, Cs tiles: SHOW), arrow (reactivity increases)"""
    out = ""
    for i, (sym, name, z) in enumerate((("Li", "lithium", 3), ("Na", "sodium", 11), ("K", "potassium", 19), ("Rb", "rubidium", 37), ("Cs", "caesium", 55)), 1):
        y = 20 + (i - 1) * 76
        out += (f'<g data-p="e{i}"><rect x="40" y="{y}" width="230" height="66" rx="10" fill="#FBD9B5" {SW3}/>{label(56, y + 24, z, size=16, anchor="start", fill=GREY)}'
                f'{label(100, y + 48, sym, size=30)}{label(140, y + 42, name, size=18, anchor="start")}</g>')
    out += f'<g data-p="arrow"><path d="M310 30V380" stroke="{RED}" stroke-width="9"/><path d="M294 360L310 394L326 360Z" fill="{RED}"/>{label(332, 214, "more reactive", size=20, anchor="start", fill=RED)}</g>'
    return svg(480, 410, out)


def alkali_water():
    """parts f1 (lithium fizz path: FLOW), na (sodium ball: SKATE), flame (potassium's lilac flame: FLICK), l1–l3"""
    def trough(x):
        return f'<path d="M{x - 90} 200H{x + 90}V260C{x + 90} 272 {x - 90} 272 {x - 90} 260Z" fill="#CFEAF6"/><path d="M{x - 90} 170V260C{x - 90} 272 {x + 90} 272 {x + 90} 260V170" fill="none" {SW}/>'
    out = (trough(110) + f'<rect x="96" y="190" width="28" height="14" rx="4" fill="#C9CFDA" {SW3}/><path data-p="f1" d="M110 190V150" fill="none" stroke="none"/>'
           + trough(320) + f'<g data-p="na"><circle cx="290" cy="196" r="10" fill="#E6E9EF" {SW3}/></g>'
           + trough(530) + f'<g data-p="flame" data-o="50% 100%"><path d="M530 196C500 170 515 130 530 110C545 130 560 170 530 196Z" fill="#B68CF2" {SW3}/></g><circle cx="530" cy="198" r="9" fill="#C9CFDA" {SW3}/>'
           + "".join(f'{label(x, 302, n, size=19)}' for x, n in ((110, "lithium"), (320, "sodium"), (530, "potassium")))
           + f'<g data-p="l1">{label(110, 328, "gentle fizz", size=18, fill=GREY)}</g><g data-p="l2">{label(320, 328, "whizzes, melts", size=18, fill=GREY)}</g><g data-p="l3">{label(530, 328, "lilac flame", size=18, fill=GREY)}</g>')
    return svg(640, 340, out)


def melt_points():
    """parts b1–b5 (GROW), v1–v5"""
    out = f'<path d="M40 320H620" {SW}/>'
    for i, (sym, v) in enumerate((("Li", 181), ("Na", 98), ("K", 64), ("Rb", 39), ("Cs", 28.5)), 1):
        x = 70 + (i - 1) * 110; h = v * 1.4
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{320 - h:.0f}" width="80" height="{h:.0f}" rx="6" fill="{ORANGE if i == 1 else "#F6B97A"}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(x + 40, 320 - h - 10, f"{v:g} °C", size=19)}</g>{label(x + 40, 350, sym, size=24)}')
    return svg(640, 370, out)


LIBRARY.update({"group1": group1, "alkali_water": alkali_water, "melt_points": melt_points})


# ================================================================ Unit 5: chemical bonding
def neon_sodium_chlorine():
    """parts ne, na, cl (three atoms: SHOW), l1–l3"""
    out = (f'<g data-p="ne">{atom(10, 10, [2, 8], "", cx=110, cy=170, R0=30, dR=26, nr=5)}</g><g data-p="l1">{label(110, 320, "neon 2, 8: full", size=19, fill=GREEN)}</g>'
           f'<g data-p="na">{atom(11, 12, [2, 8, 1], "", cx=320, cy=170, R0=30, dR=26, nr=5)}</g><g data-p="l2">{label(320, 320, "sodium 2, 8, 1", size=19, fill=RED)}</g>'
           f'<g data-p="cl">{atom(17, 18, [2, 8, 7], "", cx=530, cy=170, R0=30, dR=26, nr=5)}</g><g data-p="l3">{label(530, 320, "chlorine 2, 8, 7", size=19, fill=RED)}</g>')
    return svg(640, 340, out)


def dot_cross(kind="water"):
    """parts o (central atom), h1 h2 (outer atoms), pairs (shared pairs), lab — water (H₂O) or methane (CH₄)"""
    out = ""
    if kind == "water":
        out += f'<g data-p="o"><circle cx="320" cy="180" r="95" fill="#FDE2E2" {SW}/>{label(320, 190, "O", size=34)}</g>'
        for p, x in (("h1", 160), ("h2", 480)):
            out += f'<g data-p="{p}"><circle cx="{x}" cy="180" r="70" fill="#E2ECFD" {SW}/>{label(x, 190, "H", size=32)}</g>'
        out += (f'<g data-p="pairs">' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>' for x, y in ((232, 166), (408, 166), (300, 100), (340, 100), (300, 260), (340, 260)))
                + "".join(f'<path d="M{x - 7} {y - 7}l14 14M{x + 7} {y - 7}l-14 14" stroke="{RED}" stroke-width="4"/>' for x, y in ((232, 196), (408, 196))) + '</g>'
                f'<g data-p="lab">{label(320, 320, "water: two shared pairs", size=21)}</g>')
    return svg(640, 340, out)


def ion_transfer():
    """parts e (the electron moving from sodium to chlorine: HOP), na_p (Na⁺ tag), cl_m (Cl⁻ tag)"""
    out = (f'<circle cx="160" cy="170" r="90" fill="#FFF3D6" {SW}/>{label(160, 180, "Na", size=34)}<circle cx="480" cy="170" r="100" fill="#E3F3D0" {SW}/>{label(480, 180, "Cl", size=34)}'
           f'<g data-p="e"><circle cx="250" cy="170" r="11" fill="{BLUE}" {SW3}/></g>'
           f'<g data-p="na_p"><rect x="110" y="280" width="100" height="44" rx="22" fill="{RED}"/>{label(160, 310, "Na⁺", size=24, fill="#fff")}</g>'
           f'<g data-p="cl_m"><rect x="430" y="290" width="100" height="44" rx="22" fill="{BLUE}"/>{label(480, 320, "Cl⁻", size=24, fill="#fff")}</g>')
    return svg(640, 350, out)


HOP = [{"transform": "translate(0,0)"}, {"transform": "translate(70px,-60px)", "offset": 0.5}, {"transform": "translate(140px,0)"}]


def conduct():
    """parts glow (the bulb lights over the salt solution), l1–l3"""
    def beaker(x, fill, solid):
        return ((f'<path d="M{x - 70} 170H{x + 70}V300C{x + 70} 314 {x - 70} 314 {x - 70} 300Z" fill="{fill}"/>' if not solid else
                 "".join(f'<rect x="{x - 60 + c * 24}" y="{276 - r * 22}" width="20" height="20" fill="#fff" {SW3}/>' for c in range(5) for r in range(2)))
                + f'<path d="M{x - 70} 140V300C{x - 70} 314 {x + 70} 314 {x + 70} 300V140" fill="none" {SW}/>'
                f'<path d="M{x - 24} 120V280M{x + 24} 120V280" stroke="{GREY}" stroke-width="8"/>')
    out = (beaker(110, "", True) + beaker(320, "#CFEAF6", False) + beaker(530, "#F5EED8", False)
           + f'<circle cx="320" cy="60" r="26" fill="#fff" {SW3}/><g data-p="glow"><circle cx="320" cy="60" r="40" fill="{YEL}" opacity=".6"/><circle cx="320" cy="60" r="22" fill="{YEL}"/></g>'
           + f'<path d="M296 120V90H306M344 120V90H334" fill="none" {SW3}/>'
           f'<g data-p="l1">{label(110, 350, "solid salt", size=19)}</g><g data-p="l2">{label(320, 350, "salt solution", size=19)}</g><g data-p="l3">{label(530, 350, "sugar solution", size=19)}</g>')
    return svg(640, 370, out)


def lattices():
    """parts d (diamond: each carbon to four), g (graphite: sliding layers), slide (top layer: SLIDE_X)"""
    import math
    d = ""
    for r in range(3):
        for c in range(4):
            x, y = 60 + c * 60 + (r % 2) * 30, 80 + r * 60
            d += f'<circle cx="{x}" cy="{y}" r="10" fill="{INK}"/>'
            for dx, dy in ((60, 0), (30, 60), (-30, 60)):
                if 40 <= x + dx <= 300 and y + dy <= 200: d += f'<path d="M{x} {y}L{x + dx} {y + dy}" stroke="{INK}" stroke-width="4"/>'
    layer = lambda y: "".join(f'<path d="M{380 + c * 40} {y}l20 -12l20 12" fill="none" stroke="{INK}" stroke-width="4"/><circle cx="{380 + c * 40}" cy="{y}" r="6" fill="{INK}"/>' for c in range(6))
    out = (f'<g data-p="d">{d}{label(180, 260, "diamond: very hard", size=20)}</g>'
           f'<g data-p="g">{layer(150)}{layer(210)}{label(500, 260, "graphite: soft, conducts", size=20)}</g><g data-p="slide">{layer(90)}</g>')
    return svg(640, 280, out)


SLIDE_X = [{"transform": "translateX(0)"}, {"transform": "translateX(30px)"}, {"transform": "translateX(0)"}]


def melt4():
    """parts b1–b4 (GROW), v1–v4"""
    out = f'<path d="M40 320H620" {SW}/>'
    for i, (n, v) in enumerate((("sulfur", 115), ("sodium chloride", 801), ("silicon dioxide", 1713), ("magnesium oxide", 2852)), 1):
        x = 70 + (i - 1) * 140; h = v * 0.095
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{320 - h:.0f}" width="96" height="{h:.0f}" rx="6" fill="{YEL if i == 1 else ORANGE}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(x + 48, 320 - h - 10, f"{v} °C", size=19)}</g>{label(x + 48, 348, n, size=16)}')
    return svg(640, 370, out)


LIBRARY.update({"neon_sodium_chlorine": neon_sodium_chlorine, "dot_cross": dot_cross, "ion_transfer": ion_transfer, "conduct": conduct, "lattices": lattices, "melt4": melt4})


# ================================================================ Unit 6: displacement reactions
def water_eq():
    """parts lhs (2 H₂ + O₂), arr, rhs (2 H₂O)"""
    H = lambda x, y: f'<circle cx="{x}" cy="{y}" r="20" fill="#E2ECFD" {SW3}/>{label(x, y + 7, "H", size=18)}'
    O = lambda x, y: f'<circle cx="{x}" cy="{y}" r="28" fill="{RED}" {SW3}/>{label(x, y + 8, "O", size=20, fill="#fff")}'
    lhs = H(50, 110) + H(86, 110) + H(50, 200) + H(86, 200) + label(140, 162, "+", size=34) + O(190, 155) + O(238, 155)
    rhs = "".join(O(x, y) + H(x - 34, y + 26) + H(x + 34, y + 26) for x, y in ((470, 100), (470, 210)))
    out = (f'<g data-p="lhs">{lhs}</g><g data-p="arr"><path d="M290 155H370" stroke="{INK}" stroke-width="8"/><path d="M364 141L390 155L364 169Z" fill="{INK}"/></g><g data-p="rhs">{rhs}</g>'
           f'{label(140, 290, "reactants", size=20)}{label(470, 290, "products", size=20)}')
    return svg(600, 310, out)


def crucible():
    """parts glow (white glow), powder (white magnesium oxide), m1 (25.24 g), m2 (25.40 g)"""
    out = (f'<path d="M200 280H440" {SW}/><path d="M250 110H390L370 230H270Z" fill="#E6E9EF" {SW}/><path d="M240 104H400" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>'
           f'<path d="M290 200q20-20 40 0t40 0" stroke="#C9CFDA" stroke-width="10" fill="none"/>'
           f'<g data-p="glow"><ellipse cx="320" cy="190" rx="70" ry="40" fill="#fff"/><ellipse cx="320" cy="190" rx="40" ry="22" fill="#FFFBE0"/></g>'
           f'<g data-p="powder"><path d="M278 220Q320 190 362 220Z" fill="#fff" {SW3}/></g>'
           f'<path d="M290 230L270 300M350 230L370 300" stroke="{GREY}" stroke-width="6"/><path d="M300 330C300 300 320 290 320 260C320 290 340 300 340 330Z" fill="{BLUE}" opacity=".6"/>'
           f'<g data-p="m1"><rect x="40" y="40" width="150" height="54" rx="10" fill="{INK}"/>{label(115, 76, "25.24 g", size=24, fill="#fff")}</g>'
           f'<g data-p="m2"><rect x="450" y="40" width="150" height="54" rx="10" fill="{GREEN}"/>{label(525, 76, "25.40 g", size=24, fill="#fff")}</g>')
    return svg(640, 350, out)


def nail_copper():
    """parts blue (copper sulfate colour: FADE_BLUE), green (iron sulfate colour), coat (brown copper), lab"""
    out = (f'<path d="M222 130H418V330C418 344 222 344 222 330Z" fill="#E7F4E4"/><g data-p="green"><path d="M222 130H418V330C418 344 222 344 222 330Z" fill="#9BD39B" opacity=".7"/></g>'
           f'<g data-p="blue"><path d="M222 130H418V330C418 344 222 344 222 330Z" fill="#3A8FD9" opacity=".85"/></g>'
           f'<path d="M320 40V100" stroke="{INK}" stroke-width="3"/><path d="M308 100H332V290L320 310L308 290Z" fill="#8F99A8" {SW3}/>'
           f'<g data-p="coat"><path d="M306 150H334V290L320 312L306 290Z" fill="#B5652E" stroke="{INK}" stroke-width="2"/></g>'
           f'<path d="M222 90V330C222 344 418 344 418 330V90" fill="none" {SW}/>'
           f'<g data-p="lab">{label(320, 380, "iron + copper sulfate gives iron sulfate + copper", size=18)}</g>')
    return svg(640, 400, out)


def copper_silver():
    """parts blue (solution turning blue: SHOW slowly), xtal (silver crystals), lab"""
    out = (f'<path d="M222 130H418V330C418 344 222 344 222 330Z" fill="#F4F7FA"/><g data-p="blue"><path d="M222 130H418V330C418 344 222 344 222 330Z" fill="#7EB6F2" opacity=".75"/></g>'
           f'<path d="M320 60V300" stroke="{METAL["Cu"]}" stroke-width="12" stroke-linecap="round"/>'
           f'<g data-p="xtal">' + "".join(f'<path d="M{320 + s * 6} {y}l{s * 22} {-10}l{s * 6} 14z" fill="#E6E9EF" stroke="{GREY}" stroke-width="2"/>' for y in range(150, 300, 22) for s in (-1, 1)) + '</g>'
           f'<path d="M222 90V330C222 344 418 344 418 330V90" fill="none" {SW}/>'
           f'<g data-p="lab">{label(320, 380, "copper + silver nitrate gives copper nitrate + silver", size=18)}</g>')
    return svg(640, 400, out)


# ================================================================ Unit 7: salts
def evaporate_dish():
    """parts steam (FLOAT), xtal (white crystals: SHOW), liquid (the solution: GONE as it evaporates)"""
    out = (f'<path d="M180 160Q320 260 460 160" fill="#fff" {SW}/><g data-p="liquid"><path d="M200 172Q320 240 440 172Z" fill="#CFEAF6"/></g>'
           f'<g data-p="xtal">' + "".join(f'<rect x="{x}" y="{y}" width="12" height="12" fill="#fff" {SW3} transform="rotate(20 {x + 6} {y + 6})" style="transform-box:view-box"/>' for x, y in ((270, 190), (300, 200), (330, 198), (360, 188), (316, 182))) + '</g>'
           f'<path d="M220 300H420M260 220L240 300M380 220L400 300" stroke="{GREY}" stroke-width="6"/><path d="M300 330C300 300 320 290 320 262C320 290 340 300 340 330Z" fill="{BLUE}" opacity=".6"/>'
           f'<g data-p="steam">' + "".join(f'<path d="M{x} 140q-10-20 0-40t0-40" stroke="#BFD0E0" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (280, 320, 360)) + '</g>')
    return svg(640, 340, out)


def gas_tests():
    """parts b1 b2 (bubble paths: FLOW), pop (squeaky pop flash), milky (limewater turns milky), l1 l2"""
    tube = lambda x: f'<path d="M{x - 35} 120V300C{x - 35} 334 {x + 35} 334 {x + 35} 300V120" fill="none" {SW}/><path d="M{x - 33} 200V300C{x - 33} 330 {x + 33} 330 {x + 33} 300V200Z" fill="#E6F2D9"/>'
    out = (tube(150) + f'<path data-p="b1" d="M150 300V206" fill="none" stroke="none"/><path d="M200 60L160 110" stroke="#B5833C" stroke-width="8" stroke-linecap="round"/>'
           f'<g data-p="pop"><path d="M150 70L160 92L184 88L166 104L178 126L154 112L134 126L142 104L124 88L148 92Z" fill="{YEL}" {SW3}/>{label(150, 50, "squeaky pop", size=19)}</g>'
           + tube(400) + f'<path data-p="b2" d="M400 300V206" fill="none" stroke="none"/><path d="M400 120V70H520V210" fill="none" stroke="{GREY}" stroke-width="8"/>'
           f'<path d="M480 200H560V320C560 334 480 334 480 320Z" fill="#E8F4FA"/><g data-p="milky"><path d="M480 200H560V320C560 334 480 334 480 320Z" fill="#fff"/></g><path d="M480 170V320C480 334 560 334 560 320V170" fill="none" {SW}/>'
           f'<g data-p="l1">{label(150, 370, "magnesium: hydrogen", size=19)}</g><g data-p="l2">{label(470, 370, "marble chips: carbon dioxide", size=19)}</g>')
    return svg(640, 390, out)


def salt_steps():
    """parts s1–s4 (warm acid + excess carbonate, filter, evaporate, crystals: SHOW)"""
    def panel(i, x, title, body):
        return f'<g data-p="s{i}"><rect x="{x}" y="20" width="140" height="250" rx="14" fill="#fff" {SW3}/>{label(x + 70, 300, title, size=17)}{body}</g>'
    beaker = lambda x, fill: f'<path d="M{x + 30} 110H{x + 110}V220C{x + 110} 230 {x + 30} 230 {x + 30} 220Z" fill="{fill}"/><path d="M{x + 30} 90V220C{x + 30} 230 {x + 110} 230 {x + 110} 220V90" fill="none" {SW3}/>'
    out = (panel(1, 10, "add excess", beaker(10, "#BFE0F2") + "".join(f'<circle cx="{40 + k * 14}" cy="214" r="6" fill="#4FA36A"/>' for k in range(5)))
           + panel(2, 170, "filter", f'<path d="M200 60H280L240 130Z" fill="#fff" {SW3}/>' + beaker(170, "#3A8FD9"))
           + panel(3, 330, "evaporate", f'<path d="M360 150Q400 200 440 150" fill="#3A8FD9" {SW3}/><path d="M370 240H430M380 160L372 240M420 160L428 240" stroke="{GREY}" stroke-width="5"/>')
           + panel(4, 490, "crystals", "".join(f'<path d="M{x} {y}l14-10l14 10l-14 10z" fill="#2F6FEB" {SW3}/>' for x, y in ((510, 150), (540, 175), (570, 140), (525, 200), (560, 205)))))
    return svg(640, 320, out)


LIBRARY.update({"water_eq": water_eq, "crucible": crucible, "nail_copper": nail_copper, "copper_silver": copper_silver, "evaporate_dish": evaporate_dish, "gas_tests": gas_tests, "salt_steps": salt_steps})


# ================================================================ Unit 10: thermal energy
def bath_cup():
    """parts pb (bath particles: JIGGLE), pc (cup particles: JIGGLE)"""
    import random
    rnd = random.Random(3)
    dots = lambda x0, y0, w, h, n: "".join(f'<circle cx="{rnd.randint(x0, x0 + w)}" cy="{rnd.randint(y0, y0 + h)}" r="5" fill="{RED}"/>' for _ in range(n))
    out = (f'<path d="M40 140H400V300C400 330 40 330 40 300Z" fill="#CFEAF6" {SW}/><g data-p="pb">{dots(60, 160, 320, 140, 120)}</g>{label(220, 360, "bath: far more particles", size=19)}'
           f'<path d="M470 210H580V300C580 320 470 320 470 300Z" fill="#CFEAF6" {SW}/><path d="M580 230C610 230 610 280 580 280" fill="none" {SW3}/><g data-p="pc">{dots(480, 220, 90, 80, 14)}</g>{label(525, 360, "cup", size=19)}'
           f'{label(320, 60, "both at 20 °C", size=24, fill=BLUE)}')
    return svg(640, 380, out)


JIGGLE = [{"transform": "translate(0,0)"}, {"transform": "translate(2px,-2px)"}, {"transform": "translate(-2px,1px)"}, {"transform": "translate(0,0)"}]


def pendulum():
    """parts bob (string and ball: SWING_BALL, origin at the pivot), lk (kinetic at the bottom), lp (potential at the ends)"""
    out = (f'<path d="M180 30H460" stroke="{INK}" stroke-width="8"/>'
           f'<g data-p="bob" data-o="50% 0%"><path d="M320 34V260" stroke="{INK}" stroke-width="4"/><circle cx="320" cy="280" r="28" fill="{ORANGE}" {SW3}/></g>'
           f'<path d="M180 210Q320 330 460 210" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>'
           f'<g data-p="lp">{label(110, 270, "most potential", size=18, fill=BLUE)}{label(530, 270, "most potential", size=18, fill=BLUE)}</g>'
           f'<g data-p="lk">{label(320, 350, "most kinetic", size=18, fill=RED)}</g>')
    return svg(640, 370, out)


def lamp_flow():
    """parts old, led (the two energy diagrams: SHOW)"""
    def flow(y, light, heat, name):
        lw, hw = light * 1.4, heat * 1.4
        return (f'{label(120, y + 76, name, size=20, anchor="end")}<rect x="130" y="{y}" width="120" height="140" fill="#FCE9A6" {SW3}/>{label(190, y + 76, "100 J", size=22)}'
                f'<path d="M250 {y}H420V{y + lw}H250Z" fill="{YEL}" {SW3}/>{label(430, y + lw / 2 + 7, f"{light} J light", size=19, anchor="start")}'
                f'<path d="M250 {y + lw}H330Q380 {y + lw} 380 {y + lw + hw / 2 + 40}V{y + 140 + 40}H{380 - hw}V{y + lw + hw / 2 + 40}Q{380 - hw} {y + lw + hw} 300 {y + lw + hw}H250Z" fill="#F5A3A3" {SW3}/>'
                f'{label(390, y + 182, f"{heat} J heat", size=19, anchor="start", fill=RED)}')
    return svg(640, 440, f'<g data-p="old">{flow(10, 10, 90, "old lamp")}</g><g data-p="led">{flow(230, 75, 25, "LED")}</g>')


def tea_curve():
    """parts ln (cooling curve: DRAW), room (22 °C line)"""
    import math
    pts = [(t, 22 + 58 * math.exp(-t / 13)) for t in range(0, 61, 2)]
    return dtg(60, 80, 10, 20, "time (minutes)", "temperature (°C)", [("ln", pts, RED), ("room", [(0, 22), (60, 22)], BLUE)])


def rods():
    """parts p1 p2 p3 (pins dropping: PIN_DROP), heat (flame glow)"""
    out = ("".join(f'<path d="M100 {y + 70}C100 {y + 50} 110 {y + 45} 110 {y + 28}C118 {y + 42} 122 {y + 34} 124 {y + 26}C132 {y + 42} 144 {y + 44} 144 {y + 70}Z" fill="{ORANGE}" {SW3}/>' for y in (80, 170, 260))
           + "".join(f'<rect x="100" y="{y}" width="440" height="22" rx="6" fill="{c}" {SW3}/>{label(330, y + 17, n, size=16, fill=tc)}<g data-p="p{i}"><path d="M560 {y + 11}V{y + 70}" stroke="{INK}" stroke-width="4"/><ellipse cx="548" cy="{y + 11}" rx="10" ry="8" fill="#F6E7B0" {SW3}/></g>'
                     for i, (y, c, n, tc) in enumerate(((80, METAL["Cu"], "copper", "#fff"), (170, "#8F99A8", "steel", "#fff"), (260, "#DDEFF8", "glass", INK)), 1)))
    return svg(640, 370, out)


PIN_DROP = [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(60px)", "opacity": 0}]


def convection():
    """parts loop (current path: FLOW), hot (heater glow)"""
    out = (f'<rect x="40" y="40" width="560" height="320" rx="10" fill="#F7F9FC" {SW}/><rect x="70" y="270" width="80" height="80" rx="8" fill="#C9CFDA" {SW3}/>'
           f'<g data-p="hot"><rect x="70" y="270" width="80" height="80" rx="8" fill="{ORANGE}" opacity=".6"/></g>'
           f'<path d="M110 260V80H540V320H170" fill="none" stroke="#F2B8B8" stroke-width="6" stroke-dasharray="12 10"/><path data-p="loop" d="M110 260V80H540V320H170" fill="none" stroke="none"/>'
           f'{label(170, 120, "warm air rises", size=19, anchor="start", fill=RED)}{label(520, 300, "cool air sinks", size=19, anchor="end", fill=BLUE)}')
    return svg(640, 380, out)


def evaporation():
    """parts esc (fast particles escaping: FLOAT), lab"""
    import random
    rnd = random.Random(5)
    out = (f'<path d="M80 160H560V340C560 356 80 356 80 340Z" fill="#CFEAF6"/><path d="M80 110V340C80 356 560 356 560 340V110" fill="none" {SW}/>'
           + "".join(f'<circle cx="{rnd.randint(100, 540)}" cy="{rnd.randint(180, 336)}" r="7" fill="{BLUE}"/>' for _ in range(40))
           + f'<g data-p="esc">' + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{RED}"/>' for x, y in ((180, 120), (320, 90), (450, 130))) + '</g>'
           f'<g data-p="lab">{label(320, 50, "the fastest particles escape", size=20, fill=RED)}</g>')
    return svg(640, 370, out)


LIBRARY.update({"bath_cup": bath_cup, "pendulum": pendulum, "lamp_flow": lamp_flow, "tea_curve": tea_curve, "rods": rods, "convection": convection, "evaporation": evaporation})


# ================================================================ Unit 11: sound
def speaker_wave():
    """parts cone (VIBRATE), bands (compressions moving out: BANDS), lc, lr (labels)"""
    import math
    out = (f'<path d="M40 140H90V260H40Z" fill="{GREY}" {SW3}/><g data-p="cone" data-o="0% 50%"><path d="M90 140L150 90V310L90 260Z" fill="#C9CFDA" {SW3}/></g>'
           f'<g data-p="bands">' + "".join(f'<circle cx="{170 + i * 9 + 30 * (1 + math.sin(i / 2)) // 1}" cy="{110 + (j * 37) % 190}" r="5" fill="{BLUE}"/>' for i in range(46) for j in range(5)) + '</g>'
           f'<g data-p="lc">{label(240, 350, "compression", size=19, fill=BLUE)}</g><g data-p="lr">{label(450, 350, "rarefaction", size=19, fill=GREY)}</g>')
    return svg(640, 370, out)


VIBRATE = [{"transform": "translateX(0)"}, {"transform": "translateX(8px)"}, {"transform": "translateX(0)"}]
BANDS = [{"transform": "translateX(0)"}, {"transform": "translateX(26px)"}]


def bell_jar():
    """parts rings (sound rings: FADE out as air goes), air (air particles: GONE), arrow (air pumped out)"""
    import random
    rnd = random.Random(9)
    out = (f'<path d="M140 340H500" {SW}/><path d="M170 340V140C170 60 470 60 470 140V340" fill="#F4FAFD" {SW}/>'
           f'<g data-p="air">' + "".join(f'<circle cx="{rnd.randint(190, 450)}" cy="{rnd.randint(110, 330)}" r="4" fill="#9FB4CC"/>' for _ in range(45)) + '</g>'
           f'<path d="M290 220C290 180 350 180 350 220V260H290Z" fill="{YEL}" {SW3}/><circle cx="320" cy="270" r="8" fill="{INK}"/><path d="M320 180V130" stroke="{INK}" stroke-width="4"/>'
           f'<g data-p="rings">' + "".join(f'<path d="M{320 + r} 220a{r} {r} 0 0 1 0 {r * 0.01 + 1}" fill="none"/><circle cx="320" cy="225" r="{r}" fill="none" stroke="{ORANGE}" stroke-width="4" stroke-dasharray="10 12"/>' for r in (60, 90, 120)) + '</g>'
           f'<path d="M470 300H580" stroke="{GREY}" stroke-width="12"/><g data-p="arrow"><path d="M520 270H600" stroke="{RED}" stroke-width="6"/><path d="M594 260L612 270L594 280Z" fill="{RED}"/>{label(560, 250, "air out", size=18, fill=RED)}</g>')
    return svg(640, 360, out)


def sound_speed():
    """parts b1–b3 (GROWX), v1–v3"""
    out = ""
    for i, (n, v, c) in enumerate((("air", 343, "#D7DEEA"), ("water", 1480, "#7EC8F2"), ("steel", 5960, "#8F99A8")), 1):
        y = 40 + (i - 1) * 90; w = v * 0.06
        out += (f'{label(110, y + 38, n, size=23, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="130" y="{y}" width="{w:.0f}" height="56" rx="8" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(130 + w + 12, y + 38, ("343 m/s", "1480 m/s", "nearly 6000 m/s")[i - 1], size=21, anchor="start")}</g>')
    return svg(720, 300, out)


def waveform():
    """parts wave (DRAW), crest, trough, amp, wl (labels and markers)"""
    import math
    pts = " L".join(f"{60 + x} {200 - 90 * math.sin(x / 260 * 2 * math.pi):.1f}" for x in range(0, 521, 4))
    out = (f'<path d="M50 200H600" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/><path data-p="wave" d="M{pts}" fill="none" stroke="{BLUE}" stroke-width="6"/>'
           f'<g data-p="crest"><circle cx="125" cy="110" r="9" fill="{RED}"/>{label(125, 92, "crest", size=19, fill=RED)}</g>'
           f'<g data-p="trough"><circle cx="255" cy="290" r="9" fill="{GREEN}"/>{label(255, 326, "trough", size=19, fill=GREEN)}</g>'
           f'<g data-p="amp"><path d="M385 200V110" stroke="{ORANGE}" stroke-width="5"/>{label(385, 94, "amplitude", size=19, fill=ORANGE)}</g>'
           f'<g data-p="wl"><path d="M125 60H385" stroke="{INK}" stroke-width="4"/><path d="M125 50V70M385 50V70" stroke="{INK}" stroke-width="4"/>{label(255, 44, "wavelength", size=19)}</g>')
    return svg(640, 380, out)


def db_bars():
    """parts b1–b6 (GROW), v1–v6, line (danger level)"""
    data = [("whisper", 30), ("talking", 60), ("lawnmower", 90), ("concert", 105), ("siren", 120), ("jet", 140)]
    out = f'<path d="M40 330H620" {SW}/>'
    for i, (n, v) in enumerate(data, 1):
        x = 60 + (i - 1) * 95; h = v * 2
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{330 - h}" width="70" height="{h}" rx="6" fill="{RED if v >= 85 else GREEN}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(x + 35, 330 - h - 10, f"{v} dB", size=17)}</g>{label(x + 35, 356, n, size=16)}')
    out += f'<g data-p="line"><path d="M40 160H620" stroke="{RED}" stroke-width="3" stroke-dasharray="10 8"/>{label(44, 152, "risk with long listening", size=16, anchor="start", fill=RED)}</g>'
    return svg(640, 370, out)


def interference():
    """parts a1 a2 sum (in phase), b1 b2 flat (out of phase)"""
    import math
    def w(y, amp, ph, x0=40, x1=290):
        return "M" + " L".join(f"{x} {y - amp * math.sin((x - x0) / 80 * 2 * math.pi + ph):.1f}" for x in range(x0, x1 + 1, 4))
    out = (f'{label(165, 30, "in phase", size=20, fill=GREEN)}{label(475, 30, "out of phase", size=20, fill=RED)}'
           f'<path data-p="a1" d="{w(80, 30, 0)}" fill="none" stroke="{BLUE}" stroke-width="5"/><path data-p="a2" d="{w(170, 30, 0)}" fill="none" stroke="{BLUE}" stroke-width="5"/>'
           f'<path data-p="sum" d="{w(280, 60, 0)}" fill="none" stroke="{GREEN}" stroke-width="7"/>'
           f'<path data-p="b1" d="{w(80, 30, 0, 350, 600)}" fill="none" stroke="{BLUE}" stroke-width="5"/><path data-p="b2" d="{w(170, 30, math.pi, 350, 600)}" fill="none" stroke="{ORANGE}" stroke-width="5"/>'
           f'<path data-p="flat" d="M350 280H600" stroke="{RED}" stroke-width="7"/>')
    return svg(640, 360, out)


LIBRARY.update({"speaker_wave": speaker_wave, "bell_jar": bell_jar, "sound_speed": sound_speed, "waveform": waveform, "db_bars": db_bars, "interference": interference})


# ================================================================ Unit 12: electrical circuits
def lamp(x, y, part):
    return (f'<g data-p="{part}"><circle cx="{x}" cy="{y}" r="34" fill="{YEL}" opacity=".55"/></g>'
            f'<circle cx="{x}" cy="{y}" r="20" fill="#fff" {SW3}/><path d="M{x - 14} {y - 14}L{x + 14} {y + 14}M{x + 14} {y - 14}L{x - 14} {y + 14}" stroke="{INK}" stroke-width="3"/>')


def cell_sym(x, y):
    return f'<rect x="{x - 12}" y="{y - 30}" width="24" height="60" fill="#FFFDF6"/><path d="M{x - 8} {y - 30}V{y + 30}" stroke="{INK}" stroke-width="5"/><path d="M{x + 8} {y - 16}V{y + 16}" stroke="{INK}" stroke-width="9"/>'


def series_circuit():
    """parts g1 g2 g3 (lamp glows), l3 (third lamp: SHOW), cur (current path: FLOW)"""
    out = (f'<path d="M80 80H560V300H80Z" fill="none" stroke="{INK}" stroke-width="5"/><path data-p="cur" d="M80 300V80H560V300H80" fill="none" stroke="none"/>'
           + cell_sym(80, 190) + lamp(220, 80, "g1") + lamp(420, 80, "g2")
           + f'<g data-p="l3"><rect x="300" y="270" width="40" height="60" fill="#FFFDF6"/>{lamp(320, 300, "g3")}</g>')
    return svg(640, 360, out)


def parallel_circuit():
    """parts g1 g2 (lamp glows), gap (lamp 2 removed: SHOW), cur1 cur2 (current paths: FLOW)"""
    out = (f'<path d="M80 60H560V320H80Z" fill="none" stroke="{INK}" stroke-width="5"/><path d="M200 60V190H440V60" fill="none" stroke="{INK}" stroke-width="5"/>'
           + cell_sym(80, 190) + lamp(320, 190, "g1") + lamp(320, 320, "g2")
           + f'<g data-p="gap"><rect x="282" y="290" width="76" height="60" fill="#FFFDF6"/><path d="M290 320h12M338 320h12" stroke="{INK}" stroke-width="5"/>{label(320, 370, "lamp removed", size=17, fill=RED)}</g>'
           f'<path data-p="cur1" d="M80 190V60H200V190H440V60H560V320H80V190" fill="none" stroke="none"/>')
    return svg(640, 380, out)


def ohm_graph():
    """parts ln (straight line through the origin: DRAW)"""
    return dtg(6, 0.4, 1, 0.1, "voltage (V)", "current (A)", [("ln", [(0, 0), (1.5, 0.1), (3, 0.2), (6, 0.4)], BLUE)],
               marks=[("p1", 1.5, 0.1, "1.5 V, 0.1 A"), ("p2", 3, 0.2, "3 V, 0.2 A"), ("p3", 6, 0.4, "6 V, 0.4 A")])


LIBRARY.update({"series_circuit": series_circuit, "parallel_circuit": parallel_circuit, "ohm_graph": ohm_graph})


# ================================================================ Unit 13: Earth and climate change
def conv_beaker():
    """parts loop (purple current path: FLOW), flame"""
    out = (f'<path d="M120 80H520V320C520 340 120 340 120 320Z" fill="#DDEFF8"/><path d="M120 50V320C120 340 520 340 520 320V50" fill="none" {SW}/>'
           f'<path d="M180 300C180 200 180 120 200 110H440C470 110 470 300 440 300H200" fill="none" stroke="#C9A9E8" stroke-width="5" stroke-dasharray="10 10"/>'
           f'<path data-p="loop" d="M180 300C180 200 180 120 200 110H440C470 110 470 300 440 300H200" fill="none" stroke="none"/><rect x="170" y="298" width="20" height="16" fill="#6B2FA8"/>'
           f'<g data-p="flame" data-o="50% 100%"><path d="M160 400C160 370 175 365 180 340C185 365 200 370 200 400Z" fill="{ORANGE}" {SW3}/></g>')
    return svg(640, 410, out)


def mantle():
    """parts c1 c2 (convection loops: FLOW), pl, pr (plates: DRIFT_L / DRIFT_R)"""
    out = (f'<rect x="20" y="140" width="600" height="230" fill="#F2A65A"/>{label(320, 360, "mantle", size=20, fill="#fff")}'
           f'<g data-p="pl"><rect x="20" y="100" width="290" height="40" fill="#8B6B4A" {SW3}/></g><g data-p="pr"><rect x="330" y="100" width="290" height="40" fill="#8B6B4A" {SW3}/></g>'
           f'<path d="M320 330V170H120V330Z" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/><path d="M320 330V170H520V330Z" fill="none" stroke="#fff" stroke-width="4" stroke-dasharray="10 8"/>'
           f'<path data-p="c1" d="M320 330V170H120V330H320" fill="none" stroke="none"/><path data-p="c2" d="M320 330V170H520V330H320" fill="none" stroke="none"/>{label(320, 80, "plates drift apart", size=19)}')
    return svg(640, 380, out)


DRIFT_L = [{"transform": "translateX(0)"}, {"transform": "translateX(-14px)"}]
DRIFT_R = [{"transform": "translateX(0)"}, {"transform": "translateX(14px)"}]


def stripes():
    """parts s1–s4 (matching stripe pairs: SHOW), magma"""
    out = f'<rect x="20" y="60" width="600" height="240" fill="#E9E1D3"/>'
    cols = [BLUE, "#E6E9EF", BLUE, "#E6E9EF"]
    for i in range(4):
        w = 50
        out += (f'<g data-p="s{i + 1}"><rect x="{280 - (i + 1) * w}" y="60" width="{w}" height="240" fill="{cols[i]}" opacity=".85"/>'
                f'<rect x="{360 + i * w}" y="60" width="{w}" height="240" fill="{cols[i]}" opacity=".85"/></g>')
    out += f'<g data-p="magma"><rect x="280" y="60" width="80" height="240" fill="{RED}" opacity=".8"/>{label(320, 340, "ridge: magma rises", size=19, fill=RED)}</g>'
    return svg(640, 360, out)


def carbon_cycle():
    """parts a1–a5 (arrows: photosynthesis, feeding, respiration, decomposition, combustion), boxes"""
    box = lambda x, y, t, c: f'<rect x="{x - 80}" y="{y - 28}" width="160" height="56" rx="14" fill="{c}" {SW3}/>{label(x, y + 7, t, size=18)}'
    arr = lambda p, d, t, tx, ty, c: f'<g data-p="{p}"><path d="{d}" fill="none" stroke="{c}" stroke-width="6"/>{label(tx, ty, t, size=16, fill=c)}</g>'
    out = (box(320, 50, "CO₂ in the air", "#DDEFF8") + box(120, 220, "plants", "#CDEBC5") + box(520, 220, "animals", "#FBE3B2") + box(320, 370, "fossil fuels", "#D7DEEA")
           + arr("a1", "M250 70L140 190", "photosynthesis", 100, 112, GREEN) + arr("a2", "M200 220H440", "feeding", 320, 210, ORANGE)
           + arr("a3", "M500 190L390 72", "respiration", 520, 120, RED) + arr("a4", "M140 250L280 340", "decay → fossil fuels", 110, 352, GREY).replace("→", "to")
           + arr("a5", "M385 342V78", "combustion", 395, 290, INK).replace('text-anchor="middle"', 'text-anchor="start"', 1))
    return svg(640, 410, out)


def anomaly():
    """parts b1–b8 (bars below/above the 1951–1980 average: GROW), v8"""
    data = [("1880", -0.17), ("1900", -0.08), ("1920", -0.27), ("1940", 0.12), ("1960", -0.03), ("1980", 0.26), ("2000", 0.39), ("2024", 1.28)]
    base = 230
    out = f'<path d="M40 {base}H620" {SW}/>{label(44, base - 8, "1951–1980 average", size=15, anchor="start", fill=GREY)}'
    for i, (y, v) in enumerate(data, 1):
        x = 70 + (i - 1) * 68; h = abs(v) * 150
        top = base - h if v > 0 else base
        out += (f'<g data-p="b{i}" data-o="50% {"100%" if v > 0 else "0%"}"><rect x="{x}" y="{top:.0f}" width="46" height="{h:.0f}" fill="{RED if v > 0 else BLUE}" {SW3}/></g>'
                f'{label(x + 23, base + 70 if v > 0 else base + h + 26, y, size=16)}')
    out += f'<g data-p="v8">{label(569, base - 1.28 * 150 - 10, "+1.28 °C", size=18, fill=RED)}</g>'
    return svg(640, 330, out)


LIBRARY.update({"conv_beaker": conv_beaker, "mantle": mantle, "stripes": stripes, "carbon_cycle": carbon_cycle, "anomaly": anomaly})


# ================================================================ Unit 14: astronomy
def crater_drop():
    """parts m1 (marble from 20 cm: DROP_SHORT), m2 (from 80 cm: DROP_LONG), c1 (small crater), c2 (wide crater with rays)"""
    out = (f'<rect x="30" y="300" width="580" height="60" fill="#F3E3C3" {SW3}/><rect x="30" y="300" width="580" height="14" fill="#7A4A2A"/>'
           f'<g data-p="c1"><ellipse cx="170" cy="306" rx="30" ry="8" fill="#F3E3C3" {SW3}/></g>'
           f'<g data-p="c2">' + "".join(f'<path d="M470 306L{470 + 120 * c:.0f} {306 + 8 * s:.0f}" stroke="#FFF7E8" stroke-width="8"/>' for c, s in ((1, -0.2), (-1, -0.2), (0.7, 0.6), (-0.7, 0.6))) + f'<ellipse cx="470" cy="306" rx="60" ry="12" fill="#F3E3C3" {SW3}/></g>'
           f'<g data-p="m1"><circle cx="170" cy="230" r="12" fill="#6FA8DC" {SW3}/></g><g data-p="m2"><circle cx="470" cy="40" r="12" fill="#6FA8DC" {SW3}/></g>'
           f'{label(100, 240, "20 cm", size=18, fill=GREY)}{label(400, 50, "80 cm", size=18, fill=GREY)}')
    return svg(640, 370, out)


DROP_SHORT = [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(70px)", "opacity": 1, "offset": 0.95}, {"transform": "translateY(70px)", "opacity": 0}]
DROP_LONG = [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(260px)", "opacity": 1, "offset": 0.95}, {"transform": "translateY(260px)", "opacity": 0}]


def theia():
    """parts t (Theia: HIT), flash, ring (debris), moon"""
    out = (f'<rect width="640" height="380" rx="16" fill="#1B2433"/><circle cx="260" cy="190" r="90" fill="#C97B4A"/>'
           f'<g data-p="t"><circle cx="560" cy="80" r="48" fill="#A8A29E"/></g>'
           f'<g data-p="flash"><circle cx="330" cy="140" r="60" fill="{YEL}" opacity=".8"/></g>'
           f'<g data-p="ring"><ellipse cx="260" cy="190" rx="200" ry="50" fill="none" stroke="#C9B49A" stroke-width="10" stroke-dasharray="6 10"/></g>'
           f'<g data-p="moon"><circle cx="500" cy="230" r="30" fill="#D7DEEA"/>{label(500, 290, "Moon", size=19, fill="#fff")}</g>')
    return svg(640, 380, out)


HIT = [{"transform": "translate(0,0)"}, {"transform": "translate(-200px,40px)"}]


def density_bars():
    """parts b1 b2 (GROW), v1 v2"""
    out = f'<path d="M60 320H580" {SW}/>'
    for i, (n, v, c) in enumerate((("Earth", 5.51, "#3A8FD9"), ("Moon", 3.34, "#C9CFDA")), 1):
        x = 150 + (i - 1) * 220; h = v * 46
        out += (f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{320 - h:.0f}" width="120" height="{h:.0f}" rx="8" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(x + 60, 320 - h - 12, f"{v} g/cm³", size=21)}</g>{label(x + 60, 350, n, size=22)}')
    return svg(640, 370, out)


def nebula():
    """parts clump (gas gathering: SHRINK), star (new star glow: SHOW)"""
    import random
    rnd = random.Random(4)
    out = (f'<rect width="640" height="380" rx="16" fill="#1B2433"/>'
           + "".join(f'<circle cx="{rnd.randint(40, 600)}" cy="{rnd.randint(30, 350)}" r="{rnd.randint(30, 80)}" fill="{rnd.choice(["#7B4FC4", "#C44F9B", "#4F7BC4"])}" opacity=".18"/>' for _ in range(16))
           + f'<g data-p="clump">' + "".join(f'<circle cx="{320 + rnd.randint(-90, 90)}" cy="{190 + rnd.randint(-70, 70)}" r="6" fill="#E8D8FF"/>' for _ in range(40)) + '</g>'
           f'<g data-p="star"><circle cx="320" cy="190" r="46" fill="{YEL}" opacity=".35"/><circle cx="320" cy="190" r="22" fill="#FFF6C9"/></g>')
    return svg(640, 380, out)


SHRINK = [{"transform": "scale(1)", "opacity": 1}, {"transform": "scale(.15)", "opacity": 0.2}]

LIBRARY.update({"crater_drop": crater_drop, "theia": theia, "density_bars": density_bars, "nebula": nebula})


# ================================================================ Unit 8: rate of reaction
def gas_syringe():
    """parts pl (plunger and gas: SLIDE out with PULL_OUT), fizz (bubbles in the flask)"""
    out = (f'<path d="M80 120V160L40 300H240L200 160V120" fill="#EEF7FF" {SW3}/><path d="M50 270L230 270L240 300H40Z" fill="#DFF3FF"/>'
           + "".join(f'<ellipse cx="{80 + k * 30}" cy="288" rx="12" ry="8" fill="#E8E2D6" {SW3}/>' for k in range(5))
           + f'<g data-p="fizz">' + "".join(f'<circle cx="{90 + k * 22}" cy="{250 - (k % 3) * 20}" r="5" fill="#fff" {SW3}/>' for k in range(6)) + '</g>'
           + f'<rect x="72" y="100" width="136" height="22" rx="4" fill="{BROWN}" {SW3}/><path d="M140 100V60H300" fill="none" stroke="{INK}" stroke-width="6"/>'
           + f'<rect x="300" y="40" width="300" height="40" fill="#F4FAFD" {SW3}/>' + "".join(f'<path d="M{320 + k * 26} 40v10" stroke="{INK}" stroke-width="2"/>' for k in range(11))
           + f'<g data-p="pl"><rect x="302" y="44" width="30" height="32" fill="#E9F2D8"/><rect x="332" y="42" width="8" height="36" fill="{GREY}"/><path d="M340 60H420" stroke="{GREY}" stroke-width="6"/></g>'
           + f'{label(450, 120, "gas syringe", size=18)}{label(140, 330, "marble chips in acid", size=18)}')
    return svg(640, 350, out)


PULL_OUT = [{"transform": "translateX(0)"}, {"transform": "translateX(150px)"}]


def vol_curve():
    """parts ln (gas volume curve: DRAW), p30 (24 cm³ at 30 s), top (flat at 58 cm³)"""
    pts = [(0, 0), (30, 24), (60, 40), (90, 50), (120, 56), (150, 58), (180, 58)]
    return dtg(180, 60, 30, 10, "time (s)", "volume of gas (cm³)", [("ln", pts, BLUE)], marks=[("p30", 30, 24, "24"), ("top", 150, 58, "58")])


def collide2():
    """parts ok (right way round, enough energy: new product), no (bounce apart), lo, ln (labels)"""
    A = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="26" fill="{c}" {SW3}/>'
    ok = (A(90, 110, RED) + A(170, 110, BLUE) + f'<path d="M210 110H250" stroke="{INK}" stroke-width="4"/><path d="M246 100L262 110L246 120Z" fill="{INK}"/>'
          + A(300, 110, RED) + A(336, 110, BLUE))
    no = (A(420, 110, RED) + A(520, 110, BLUE) + f'<path d="M440 70L400 50M500 70L540 50" stroke="{GREY}" stroke-width="4"/>')
    return svg(640, 240, f'<g data-p="ok">{ok}<g data-p="lo">{label(210, 190, "effective: they react", size=18, fill=GREEN)}</g></g>'
                         f'<g data-p="no">{no}<g data-p="ln">{label(470, 190, "too gentle: they bounce", size=18, fill=RED)}</g></g>')


def tablets2():
    """parts f1 (a few bubbles: whole tablet), f2 (many bubbles: powder), t1 (62 s), t2 (24 s)"""
    glass = lambda x: f'<path d="M{x} 80L{x + 20} 300H{x + 180}L{x + 200} 80" fill="#EEF7FF" {SW3}/>'
    out = (glass(40) + glass(380) + f'<rect x="110" y="270" width="60" height="22" rx="10" fill="#FFF2B3" {SW3}/>'
           + "".join(f'<circle cx="{420 + k * 13}" cy="{292 - (k % 2) * 5}" r="5" fill="#FFF2B3" {SW3}/>' for k in range(10))
           + f'<g data-p="f1">' + "".join(f'<circle cx="{120 + k * 14}" cy="{240 - k * 30}" r="6" fill="#fff" {SW3}/>' for k in range(4)) + '</g>'
           + f'<g data-p="f2">' + "".join(f'<circle cx="{410 + (k * 37) % 140}" cy="{260 - (k * 23) % 170}" r="6" fill="#fff" {SW3}/>' for k in range(16)) + '</g>'
           + f'{label(140, 340, "whole", size=19)}{label(480, 340, "powder", size=19)}<g data-p="t1">{label(140, 60, "62 s", size=22, fill=BLUE)}</g><g data-p="t2">{label(480, 60, "24 s", size=22, fill=RED)}</g>')
    return svg(640, 360, out)


def ab_curves():
    """parts a (line A: steep, levels off sooner: DRAW), b (line B: DRAW), la, lb"""
    import math
    A = [(t, 60 * (1 - math.exp(-t / 15))) for t in range(0, 121, 5)]
    Bc = [(t, 60 * (1 - math.exp(-t / 40))) for t in range(0, 121, 5)]
    g = dtg(120, 60, 20, 10, "time (s)", "volume of gas (cm³)", [("a", A, RED), ("b", Bc, BLUE)])
    return g.replace("</svg>", f'<g data-p="la">{label(180, 62, "A", size=24, fill=RED)}</g><g data-p="lb">{label(340, 200, "B", size=24, fill=BLUE)}</g></svg>')


def temp_times():
    """parts b1–b4 (fizzing time at 10, 20, 40, 60 °C: GROWX), v1–v4"""
    out = ""
    for i, (t, s) in enumerate(((10, 95), (20, 62), (40, 32), (60, 18))):
        y = 30 + i * 76; w = s * 4.6
        out += (f'{label(110, y + 36, f"{t} °C", size=20, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="125" y="{y + 8}" width="{w}" height="42" rx="6" fill="{ORANGE}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(137 + w, y + 37, f"{s} s", size=19, anchor="start")}</g>')
    return svg(680, 340, out)


# ================================================================ Unit 9: density
def cyl_key():
    """parts key (lowered in: LOWER), w1 (water at 50), w2 (water risen to 60), v1, v2, ans"""
    out = (f'<path d="M200 40V330H320V40" fill="none" {SW}/>' + "".join(f'<path d="M200 {330 - k * 26}h14" stroke="{INK}" stroke-width="2"/>{label(192, 336 - k * 26, k * 10 if k % 2 == 0 else "", size=14, anchor="end")}' for k in range(1, 11))
           + f'<g data-p="w1"><rect x="202" y="200" width="116" height="128" fill="#9DC3F2" opacity=".7"/></g><g data-p="w2"><rect x="202" y="174" width="116" height="154" fill="#9DC3F2" opacity=".7"/></g>'
           + f'<g data-p="key"><path d="M260 20V240" stroke="{GREY}" stroke-width="2"/><circle cx="260" cy="252" r="14" fill="none" stroke="{ORANGE}" stroke-width="6"/><path d="M260 266V300M260 286h12M260 296h12" stroke="{ORANGE}" stroke-width="6"/></g>'
           + f'<g data-p="v1">{label(340, 206, "50 cm³", size=20, fill=BLUE, anchor="start")}</g><g data-p="v2">{label(340, 180, "60 cm³", size=20, fill=RED, anchor="start")}</g>'
           + f'<g data-p="ans">{label(340, 260, "60 − 50 = 10 cm³", size=20, fill=GREEN, anchor="start")}</g>')
    return svg(620, 350, out)


def stones_feathers():
    """parts s (box of stones: heavy), f (box of feathers: light)"""
    box = lambda x: f'<rect x="{x}" y="120" width="200" height="140" fill="#F3E3C3" {SW3}/>'
    stones = box(60) + "".join(f'<ellipse cx="{90 + (k % 5) * 36}" cy="{150 + (k // 5) * 32}" rx="16" ry="12" fill="#9A9A9A" {SW3}/>' for k in range(15))
    feathers = box(380) + "".join(f'<path d="M{410 + (k % 4) * 44} {170 + (k // 4) * 40}q20 -24 36 -6" fill="none" stroke="{GREY}" stroke-width="4"/>' for k in range(8))
    return svg(640, 320, f'<g data-p="s">{stones}{label(160, 300, "stones: heavy", size=19)}</g><g data-p="f">{feathers}{label(480, 300, "feathers: light", size=19)}</g>')


def al_graph():
    """parts ln (straight line through zero: DRAW), p10 (10 cm³, 27 g), p20 (20 cm³, 54 g)"""
    return dtg(50, 140, 10, 20, "volume (cm³)", "mass (g)", [("ln", [(0, 0), (50, 135)], BLUE)], marks=[("p10", 10, 27, "27 g"), ("p20", 20, 54, "54 g")])


def dens_table():
    """parts b1–b6 (cork, ice, water, aluminium, iron, lead: GROWX), v1–v6, wl (water line)"""
    out = ""
    for i, (n, d, c) in enumerate((("cork", 0.24, "#C8A26B"), ("ice", 0.92, "#CFEAF6"), ("water", 1.0, "#4A90E2"), ("aluminium", 2.7, "#C9CFD8"), ("iron", 7.9, "#8F99A8"), ("lead", 11.3, "#5C6670"))):
        y = 20 + i * 52; w = d * 38
        out += (f'{label(150, y + 30, n, size=19, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 8}" width="{w}" height="32" rx="5" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(max(175 + w, 216), y + 32, f"{d:g}", size=18, anchor="start")}</g>')
    out += f'<g data-p="wl"><path d="M{165 + 38} 10V330" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 6"/>{label(215, 345, "water: 1 g/cm³", size=16, fill=BLUE, anchor="start")}</g>'
    return svg(640, 360, out)


def egg_beakers():
    """parts e1 (egg in tap water: SINK_EGG), e2 (egg in salty water: rises with RISE_EGG), ls (label)"""
    bk = lambda x, fill: f'<path d="M{x} 60V320H{x + 220}V60" fill="none" {SW3}/><rect x="{x + 2}" y="100" width="216" height="218" fill="{fill}" opacity=".7"/>'
    egg = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="34" fill="#F6E7C8" {SW3}/>'
    out = (bk(40, "#CFEAF6") + bk(380, "#B7DDF0") + f'<g data-p="e1">{egg(150, 90)}</g><g data-p="e2">{egg(490, 240)}</g>'
           + label(150, 350, "tap water", size=19) + f'<g data-p="ls">{label(490, 350, "very salty water", size=19)}</g>')
    return svg(640, 370, out)


SINK_EGG = [{"transform": "translateY(0)"}, {"transform": "translateY(190px)"}]
RISE_EGG = [{"transform": "translateY(0)"}, {"transform": "translateY(-112px)"}]


def layers_jar():
    """parts h (honey), w (water), o (oil), m (marble), i (ice), c (cork), with labels"""
    out = (f'<path d="M180 40V330H460V40" fill="none" {SW}/>'
           f'<g data-p="h"><rect x="182" y="250" width="276" height="78" fill="#E0A526"/>{label(480, 296, "honey 1.4", size=17, anchor="start")}</g>'
           f'<g data-p="w"><rect x="182" y="170" width="276" height="80" fill="#9DC3F2"/>{label(480, 216, "water 1.0", size=17, anchor="start")}</g>'
           f'<g data-p="o"><rect x="182" y="100" width="276" height="70" fill="#F3E07A"/>{label(480, 140, "oil 0.92", size=17, anchor="start")}</g>'
           f'<g data-p="m"><circle cx="240" cy="312" r="14" fill="#5BA7D9" {SW3}/>{label(100, 318, "marble", size=17)}</g>'
           f'<g data-p="i"><rect x="300" y="152" width="34" height="30" rx="4" fill="#EAF6FB" {SW3}/>{label(100, 176, "ice", size=17)}</g>'
           f'<g data-p="c"><rect x="380" y="82" width="40" height="22" rx="6" fill="#C8A26B" {SW3}/>{label(100, 96, "cork", size=17)}</g>')
    return svg(640, 350, out)


LIBRARY.update({"gas_syringe": gas_syringe, "vol_curve": vol_curve, "collide2": collide2, "tablets2": tablets2, "ab_curves": ab_curves, "temp_times": temp_times,
                "cyl_key": cyl_key, "stones_feathers": stones_feathers, "al_graph": al_graph, "dens_table": dens_table, "egg_beakers": egg_beakers, "layers_jar": layers_jar})


# the library drawings' lessons, for question pictures (tools/video_figs.py)
QFIG.update({"pondweed_lamp": ("9:1.1",), "bubbles_graph": ("9:1.1",), "starch_leaf": ("9:1.1",), "celery": ("9:1.2",), "turgid": ("9:1.2",), "plant_water": ("9:1.2",), "mirror_breath": ("9:2.1",), "urine_bar": ("9:2.1",), "water_loss": ("9:2.1",), "excretory": ("9:2.1",), "kidney_filter": ("9:2.1",), "dna_zoom": ("9:3.1",), "coin_bars": ("9:3.2",), "sex_cells": ("9:3.2",), "height_hist": ("9:3.3",), "worms": ("9:3.4",), "mice_gens": ("9:3.4",), "rabbits": ("9:3.5",), "group1": ("9:4.1",), "alkali_water": ("9:4.1",), "melt_points": ("9:4.2",), "neon_sodium_chlorine": ("9:5.1",), "dot_cross": ("9:5.2",), "ion_transfer": ("9:5.3",), "conduct": ("9:5.4",), "lattices": ("9:5.4",), "melt4": ("9:5.4",), "water_eq": ("9:6.1",), "crucible": ("9:6.1",), "nail_copper": ("9:6.2",), "copper_silver": ("9:6.2",), "evaporate_dish": ("9:7.2",), "gas_tests": ("9:7.2",), "salt_steps": ("9:7.2",), "gas_syringe": ("9:8.2",), "vol_curve": ("9:8.2",), "collide2": ("9:8.3",), "tablets2": ("9:8.3",), "ab_curves": ("9:8.3",), "temp_times": ("9:8.3",), "cyl_key": ("9:9.1",), "stones_feathers": ("9:9.1",), "al_graph": ("9:9.1",), "dens_table": ("9:9.1",), "layers_jar": ("9:9.2",), "egg_beakers": ("9:9.3",), "bath_cup": ("9:10.1",), "pendulum": ("9:10.2",), "lamp_flow": ("9:10.2",), "tea_curve": ("9:10.3",), "rods": ("9:10.4",), "convection": ("9:10.4",), "evaporation": ("9:10.5",), "speaker_wave": ("9:11.1",), "bell_jar": ("9:11.1",), "sound_speed": ("9:11.2",), "waveform": ("9:11.2",), "db_bars": ("9:11.2",), "interference": ("9:11.4",), "series_circuit": ("9:12.2",), "parallel_circuit": ("9:12.3",), "ohm_graph": ("9:12.5",), "conv_beaker": ("9:13.1",), "mantle": ("9:13.1",), "stripes": ("9:13.2",), "carbon_cycle": ("9:13.3",), "anomaly": ("9:13.4",), "crater_drop": ("9:14.1",), "theia": ("9:14.2",), "density_bars": ("9:14.2",), "nebula": ("9:14.3",)})


# ================================================================ question pictures (12 Dec 2026): more drawings for the lessons with the fewest
from maths_video.lib_sc8 import _beaker, _dots


@qfig("9:1.1")
def leaf_factory():
    """photosynthesis in a leaf: carbon dioxide (from the air) + water (from the roots) → glucose + oxygen, using light energy from the Sun absorbed by chlorophyll in chloroplasts"""
    out = (f'<circle cx="80" cy="60" r="34" fill="{YEL}" {SW3}/>' + "".join(f'<path d="M{110 + k * 14} {84 + k * 10}L{200 + k * 14} {150 + k * 10}" stroke="{YEL}" stroke-width="5"/>' for k in range(3))
           + f'<path d="M200 180C260 90 420 90 480 180C420 270 260 270 200 180Z" fill="#7CC37A" {SW}/><path d="M200 180H480" stroke="#3E8E3C" stroke-width="4"/>'
           + arrow(90, 190, 100, GREY, "") + label(90, 228, "carbon dioxide", size=17)
           + arrow(330, 320, -64, BLUE, "", up=True) + label(330, 340, "water from the roots", size=17)
           + arrow(490, 150, 90, RED, "") + label(560, 136, "oxygen", size=17)
           + arrow(490, 210, 90, ORANGE, "") + label(560, 250, "glucose", size=17)
           + label(80, 116, "light", size=17))
    return svg(640, 350, out)


@qfig("9:1.1")
def limewater_leaf_test():
    """testing a leaf for starch with iodine: a leaf kept in the light turns blue-black, a leaf kept in the dark stays orange-brown (no photosynthesis without light)"""
    leaf = lambda x, c: f'<path d="M{x} 160C{x + 40} 70 {x + 180} 70 {x + 220} 160C{x + 180} 250 {x + 40} 250 {x} 160Z" fill="{c}" {SW}/><path d="M{x} 160H{x + 220}" {SW3}/>'
    return svg(640, 300, leaf(40, "#2A2F4A") + leaf(380, "#D98C3A") + label(150, 280, "kept in the light", size=19) + label(490, 280, "kept in the dark", size=19))


@qfig("9:9.1", "9:9.2")
def density_cubes():
    """density = mass ÷ volume: three cubes of the same size (same volume, 1 cm³) have different masses — cork, wood and iron; denser materials have particles packed more closely"""
    out = ""
    for i, (n, m, c) in enumerate((("cork", "0.2 g", "#E9C88E"), ("wood", "0.7 g", BROWN), ("iron", "7.9 g", GREY))):
        x = 70 + i * 190
        out += (f'<path d="M{x} 120h110v110h-110z" fill="{c}" {SW3}/><path d="M{x} 120l30 -30h110l-30 30M{x + 110} 230l30 -30v-110" fill="{c}" {SW3}/>'
                f'{label(x + 70, 270, n, size=20)}{label(x + 70, 300, m, size=18, fill=GREY)}')
    return svg(640, 320, out + label(320, 50, "each cube: 1 cm³", size=18, fill=GREY))


@qfig("9:9.3")
def float_sink():
    """floating and sinking: an object floats when it is less dense than water (cork, wood, ice, a ship full of air) and sinks when it is more dense (stone, metal coin); upthrust and weight"""
    out = (f'<rect x="20" y="130" width="600" height="170" fill="#CFE3FF"/><path d="M20 130H620" stroke="{BLUE}" stroke-width="4"/>'
           f'<rect x="70" y="110" width="70" height="40" rx="6" fill="#E9C88E" {SW3}/>{label(105, 100, "cork", size=17)}'
           f'<path d="M200 118H320L300 150H220Z" fill="{RED}" {SW3}/><path d="M240 118V80H270" fill="none" {SW3}/>{label(260, 70, "steel ship", size=17)}'
           f'<path d="M380 100L420 100L430 148L370 148Z" fill="#EAF6FB" {SW3}/>{label(400, 90, "ice", size=17)}'
           f'<ellipse cx="510" cy="282" rx="34" ry="16" fill="{GREY}" {SW3}/>{label(510, 254, "stone", size=17)}')
    return svg(640, 310, out)


@qfig("9:9.3")
def upthrust_arrows():
    """forces on a floating object: weight pulls down and upthrust from the water pushes up; when they are balanced the object floats"""
    out = (f'<rect x="20" y="150" width="600" height="150" fill="#CFE3FF"/><path d="M20 150H620" stroke="{BLUE}" stroke-width="4"/>'
           f'<rect x="250" y="110" width="140" height="80" rx="8" fill="{BROWN}" {SW3}/>'
           + arrow(320, 190, 90, RED, "", up=True) + label(340, 270, "weight", size=19, anchor="start")
           + arrow(320, 110, -80, BLUE, "", up=True) + label(340, 50, "upthrust", size=19, anchor="start"))
    return svg(640, 310, out)


@qfig("9:8.3")
def rate_factors():
    """factors that change the rate of a reaction: higher temperature, higher concentration, larger surface area (powder) and a catalyst all make particles collide more often or more successfully"""
    out = ""
    for i, (name, draw) in enumerate((("temperature", f'<rect x="-8" y="-50" width="16" height="80" rx="8" fill="#fff" {SW3}/><rect x="-4" y="-20" width="8" height="46" fill="{RED}"/><circle cy="32" r="12" fill="{RED}" {SW3}/>'),
                                      ("concentration", _dots(-40, -40, 80, 80, 22, r=5, c=BLUE, seed=7)),
                                      ("surface area", "".join(f'<rect x="{-36 + (k % 4) * 18}" y="{-30 + (k // 4) * 18}" width="14" height="14" rx="3" fill="{YEL}" {SW3}/>' for k in range(16))),
                                      ("catalyst", f'<path d="M-40 30Q0 -70 40 30" fill="none" stroke="{GREY}" stroke-width="5"/><path d="M-40 30Q0 -20 40 30" fill="none" stroke="{GREEN}" stroke-width="5"/>'))):
        x = 85 + i * 157
        out += f'<rect x="{x - 70}" y="40" width="140" height="170" rx="14" fill="#fff" {SW3}/><g transform="translate({x} 120)">{draw}</g>{label(x, 245, name, size=17)}'
    return svg(640, 270, out)


@qfig("9:10.4")
def three_transfers():
    """thermal energy transfer by conduction (through a metal spoon, particles vibrate and pass energy on), convection (warm water rises in a current) and radiation (infrared waves from the Sun or a fire, no particles needed)"""
    out = (f'<rect x="30" y="140" width="160" height="16" rx="8" fill="{GREY}" {SW3}/><path d="M40 190q10 -20 20 0t20 0" fill="none" stroke="{RED}" stroke-width="5"/>'
           + "".join(f'<circle cx="{50 + k * 30}" cy="120" r="7" fill="{RED if k < 2 else ORANGE if k < 4 else YEL}"/>' for k in range(5))
           + label(110, 250, "conduction", size=18)
           + _beaker(240, 80, 160, 150) + f'<path d="M320 210C280 170 280 120 320 110C360 120 360 170 320 210" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 6"/>'
           + f'<path d="M300 250q10 -18 20 0t20 0" fill="none" stroke="{RED}" stroke-width="5"/>{label(320, 280, "convection", size=18)}'
           + f'<circle cx="500" cy="120" r="34" fill="{YEL}" {SW3}/>' + "".join(f'<path d="M{540} {100 + k * 20}q10 -8 20 0t20 0t20 0" fill="none" stroke="{ORANGE}" stroke-width="4"/>' for k in range(3))
           + label(540, 250, "radiation", size=18))
    return svg(640, 300, out)


@qfig("9:5.2")
def covalent_molecules():
    """covalent bonds: non-metal atoms share pairs of electrons in molecules such as hydrogen (H₂), water (H₂O), methane (CH₄) and ammonia (NH₃); each line is one shared pair"""
    atom = lambda x, y, s, c, r=24: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SW3}/>{label(x, y + 8, s, size=20)}'
    bond = lambda x1, y1, x2, y2: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="6"/>'
    out = (bond(60, 140, 120, 140) + atom(60, 140, "H", "#E6F0FF", 20) + atom(120, 140, "H", "#E6F0FF", 20) + label(90, 220, "H₂", size=19)
           + bond(250, 150, 200, 110) + bond(250, 150, 300, 110) + atom(250, 150, "O", "#FDE2E2") + atom(200, 110, "H", "#E6F0FF", 20) + atom(300, 110, "H", "#E6F0FF", 20) + label(250, 220, "H₂O", size=19)
           + "".join(bond(430, 140, 430 + dx, 140 + dy) for dx, dy in ((0, -56), (0, 56), (-56, 0), (56, 0))) + atom(430, 140, "C", "#D9D9D9")
           + "".join(atom(430 + dx, 140 + dy, "H", "#E6F0FF", 18) for dx, dy in ((0, -56), (0, 56), (-56, 0), (56, 0))) + label(530, 146, "CH₄", size=19, anchor="start")
           + label(320, 40, "each line: one shared pair of electrons", size=17, fill=GREY))
    return svg(640, 250, out)


@qfig("9:11.1")
def vibrating_sources():
    """sound is produced by vibrations: a plucked guitar string, a struck drum skin and a loudspeaker cone vibrate and make the air particles vibrate"""
    out = (f'<path d="M40 120H240" {SW3}/><path d="M40 120Q140 70 240 120Q140 170 40 120" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="6 5"/>{label(140, 220, "guitar string", size=18)}'
           f'<ellipse cx="340" cy="110" rx="60" ry="16" fill="#F6DFA6" {SW3}/><path d="M280 110V170Q340 196 400 170V110" fill="{RED}" {SW3}/>'
           f'<path d="M300 90q8 -12 16 0M360 90q8 -12 16 0" fill="none" stroke="{GREY}" stroke-width="3"/>{label(340, 220, "drum", size=18)}'
           f'<path d="M470 90V150L520 180V60Z" fill="{GREY}" {SW3}/>' + "".join(f'<path d="M{535 + k * 18} 90q12 30 0 60" fill="none" stroke="{GREY}" stroke-width="3"/>' for k in range(3))
           + label(530, 220, "loudspeaker", size=18))
    return svg(640, 240, out)


@qfig("9:11.2")
def pitch_loudness():
    """waveforms on an oscilloscope: a louder sound has a bigger amplitude (taller waves); a higher-pitched sound has a higher frequency (more waves in the same time)"""
    import math
    def wave(x, y, amp, n, c):
        pts = " ".join(f"{x + t * 2.6:.0f},{y - amp * math.sin(t / 100 * n * 2 * math.pi):.0f}" for t in range(101))
        return f'<rect x="{x - 10}" y="{y - 70}" width="280" height="140" rx="10" fill="#0E2A1F"/><polyline points="{pts}" fill="none" stroke="#5DF29B" stroke-width="3"/>'
    out = wave(30, 90, 25, 3, GREEN) + wave(350, 90, 55, 3, GREEN) + wave(30, 260, 40, 2, GREEN) + wave(350, 260, 40, 6, GREEN)
    out += label(160, 180, "quiet", size=17) + label(480, 180, "loud", size=17) + label(160, 350, "low pitch", size=17) + label(480, 350, "high pitch", size=17)
    return svg(640, 370, out)


@qfig("9:10.2")
def energy_in_out():
    """conservation of energy: energy is never made or destroyed; energy in = useful energy out + wasted energy (usually heat to the surroundings); efficiency = useful ÷ total"""
    out = (f'<rect x="40" y="110" width="160" height="80" rx="10" fill="{YEL}" {SW3}/>{label(120, 158, "energy in", size=19)}'
           f'<path d="M200 130H430" stroke="{GREEN}" stroke-width="40"/><path d="M200 170Q300 170 300 260" fill="none" stroke="#F4A3A3" stroke-width="40"/>'
           f'{label(520, 136, "useful energy", size=18)}{label(380, 290, "wasted energy (heat)", size=18)}')
    return svg(640, 310, out)


@qfig("9:3.1")
def dna_levels():
    """from cell to gene: the nucleus of a cell holds chromosomes; each chromosome is a long coiled molecule of DNA; a gene is a short section of DNA that codes for one characteristic"""
    import math
    helix = "".join(f'<circle cx="{470 + 26 * math.sin(t / 3):.0f}" cy="{60 + t * 9}" r="4" fill="{BLUE}"/><circle cx="{470 - 26 * math.sin(t / 3):.0f}" cy="{60 + t * 9}" r="4" fill="{RED}"/>' for t in range(24))
    out = (f'<circle cx="100" cy="160" r="80" fill="#FDE9D9" {SW3}/><circle cx="100" cy="160" r="34" fill="#C9B7EC" {SW3}/>{label(100, 270, "cell", size=18)}'
           f'<path d="M210 110L250 210M250 110L210 210" stroke="{ORANGE}" stroke-width="16" stroke-linecap="round"/>{label(230, 270, "chromosome", size=18)}'
           f'<path d="M300 160H400" stroke="{GREY}" stroke-width="3" stroke-dasharray="6 6"/>{helix}<rect x="436" y="140" width="68" height="50" fill="none" stroke="{GREEN}" stroke-width="4"/>'
           f'{label(470, 300, "DNA", size=18)}{label(580, 170, "gene", size=18, fill=GREEN)}')
    return svg(640, 320, out)


@qfig("9:8.1")
def reaction_signs():
    """signs of a chemical reaction: bubbles of gas (fizzing), a colour change, a temperature change, a precipitate (solid) forming; new substances (products) are made from the reactants"""
    out = ""
    for i, (name, inner) in enumerate((("fizzing", "".join(f'<circle cx="{-20 + (k * 17) % 50}" cy="{30 - k * 10}" r="5" fill="#fff" {SW3}/>' for k in range(6))),
                                       ("colour change", f'<rect x="-34" y="-10" width="68" height="60" fill="{BLUE}" opacity=".8"/>'),
                                       ("gets hot", f'<path d="M-10 -30q10 -14 0 -28M10 -30q10 -14 0 -28" fill="none" stroke="{RED}" stroke-width="4"/>'),
                                       ("solid forms", _dots(-30, 30, 60, 20, 14, r=4, c="#FFFFFF", seed=2)))):
        x = 85 + i * 157
        out += _beaker(x - 40, 90, 80, 120, fill="#E8F2FF" if i != 3 else "#FFF2C2", level=0.6) + f'<g transform="translate({x} 160)">{inner}</g>{label(x, 250, name, size=17)}'
    return svg(640, 270, out)


@qfig("9:12.5")
def wire_resistance():
    """resistance of a wire: a longer wire or a thinner wire has more resistance, so less current flows; resistance is measured in ohms (Ω)"""
    out = (f'<path d="M60 80H300" stroke="{ORANGE}" stroke-width="16" stroke-linecap="round"/>{label(180, 120, "short, thick wire", size=18)}'
           f'<path d="M60 190H580" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/>{label(320, 230, "long, thin wire", size=18)}'
           f'<path d="M360 60l20 20l-20 20" fill="none" stroke="{GREEN}" stroke-width="6"/><path d="M380 60l20 20l-20 20" fill="none" stroke="{GREEN}" stroke-width="6"/>{label(470, 88, "more current", size=17, fill=GREEN)}')
    return svg(640, 250, out)


@qfig("9:3.3")
def variation_types():
    """variation: continuous variation such as height has many values (a smooth histogram); discontinuous variation such as blood group or eye colour has only a few groups (a bar chart with gaps)"""
    hs = (3, 7, 13, 18, 13, 7, 3)
    out = "".join(f'<rect x="{40 + i * 36}" y="{230 - h * 9}" width="36" height="{h * 9}" fill="{BLUE}" {SW3}/>' for i, h in enumerate(hs))
    out += "".join(f'<rect x="{380 + i * 60}" y="{230 - h * 9}" width="40" height="{h * 9}" fill="{ORANGE}" {SW3}/>{label(400 + i * 60, 256, g, size=17)}' for i, (g, h) in enumerate((("A", 12), ("B", 6), ("AB", 3), ("O", 16))))
    return svg(640, 300, out + f'<path d="M30 230H300M370 230H620" {SW3}/>' + label(165, 290, "height", size=18) + label(495, 290, "blood group", size=18))


@qfig("9:10.5")
def sweat_cooling():
    """cooling by evaporation: sweat on the skin evaporates; the most energetic water particles escape, so the skin (and the remaining liquid) cools down"""
    out = (f'<path d="M40 250Q320 190 600 250V300H40Z" fill="#F2C9A0" {SW3}/>{label(320, 288, "skin", size=18)}'
           + "".join(f'<path d="M{110 + k * 90} 225q-7 12 0 16q7 -4 0 -16z" fill="{BLUE}"/>' for k in range(5))
           + "".join(f'<circle cx="{120 + k * 90}" cy="{150 - (k % 2) * 30}" r="7" fill="{BLUE}"/><path d="M{120 + k * 90} {140 - (k % 2) * 30}V{100 - (k % 2) * 30}" stroke="{BLUE}" stroke-width="3"/><path d="M{114 + k * 90} {108 - (k % 2) * 30}l6 -10l6 10" fill="none" stroke="{BLUE}" stroke-width="3"/>' for k in range(5))
           + label(320, 40, "fast particles escape: water evaporates", size=18) + label(560, 210, "sweat", size=17))
    return svg(640, 310, out)


LIBRARY.update({n: f for n, f in list(globals().items()) if n in QFIG and n not in LIBRARY and callable(f) and f.__module__ == __name__})
