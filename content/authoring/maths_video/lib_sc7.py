# -*- coding: utf-8 -*-
"""Stage 7 Science drawing library (user, 11 Dec: "draw them and keep them in each stage's library").
Every drawing returns an SVG for ART(id, svg, x, y, w); its moving parts carry data-p names, listed in each docstring.
Shared helpers, colours and keyframes come from the Stage 8 library."""
from maths_video.lib_sc8 import *   # svg, label, colours, keyframes, dtg(), arrow()
from maths_video.lib_sc9 import mantle, conv_beaker, DRIFT_L, DRIFT_R, FLICK

LIBRARY = {}


# ================================================================ Unit 13: Earth processes
def earth_layers():
    """parts crust, mantle, outer, inner (layer labels: SHOW)"""
    out = (f'<path d="M320 40A280 280 0 0 1 600 320H320Z" fill="#8B6B4A"/><path d="M320 52A268 268 0 0 1 588 320H320Z" fill="#F2A65A"/>'
           f'<path d="M320 160A160 160 0 0 1 480 320H320Z" fill="#F7D046"/><path d="M320 240A80 80 0 0 1 400 320H320Z" fill="#FFF3B0" {SW3}/>'
           f'<path d="M40 320H620" {SW}/>'
           f'<g data-p="crust">{label(200, 60, "crust", size=20)}<path d="M240 54L330 46" stroke="{INK}" stroke-width="2"/></g>'
           f'<g data-p="mantle">{label(170, 140, "mantle", size=20)}<path d="M220 134L380 110" stroke="{INK}" stroke-width="2"/></g>'
           f'<g data-p="outer">{label(160, 220, "outer core (liquid)", size=20)}<path d="M260 214L400 200" stroke="{INK}" stroke-width="2"/></g>'
           f'<g data-p="inner">{label(170, 290, "inner core (solid)", size=20)}<path d="M262 284L350 280" stroke="{INK}" stroke-width="2"/></g>')
    return svg(640, 340, out)


def layer_bars():
    """parts b1–b4 (GROWX), v1–v4 — approximate thickness (inner core: radius)"""
    out = ""
    for i, (n, v, c) in enumerate((("crust", 35, "#8B6B4A"), ("mantle", 2900, "#F2A65A"), ("outer core", 2200, "#F7D046"), ("inner core", 1220, "#FFE680")), 1):
        y = 30 + (i - 1) * 72; w = max(4, v * 0.12)
        out += (f'{label(150, y + 36, n, size=21, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="170" y="{y}" width="{w:.0f}" height="50" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(170 + w + 12, y + 34, f"about {v} km", size=19, anchor="start")}</g>')
    return svg(720, 320, out)


def clay_fold():
    """parts flat (four flat layers), fold (the same layers folded), hl, hr (pushing hands: PUSH_IN_L / PUSH_IN_R)"""
    cols = ["#E07A5F", "#81B29A", "#F2CC8F", "#3D5A80"]
    flat = "".join(f'<rect x="120" y="{250 - i * 30}" width="400" height="30" fill="{c}" {SW3}/>' for i, c in enumerate(cols))
    fold = "".join(f'<path d="M150 {265 - i * 30}C230 {265 - i * 30} 250 {155 - i * 30} 320 {155 - i * 30}C390 {155 - i * 30} 410 {265 - i * 30} 490 {265 - i * 30}" fill="none" stroke="{c}" stroke-width="28"/>' for i, c in enumerate(cols))
    hand = lambda x, d: f'<path d="M{x} 190h{36 * d}v70h{-36 * d}Z" fill="#F2C9A0" {SW3}/><path d="M{x + 36 * d} 225h{30 * d}" stroke="{RED}" stroke-width="7"/>'
    out = (f'<path d="M40 282H600" {SW}/><g data-p="flat">{flat}</g><g data-p="fold">{fold}</g>'
           f'<g data-p="hl">{hand(40, 1)}</g><g data-p="hr">{hand(600, -1)}</g>')
    return svg(640, 300, out)


PUSH_IN_L = [{"transform": "translateX(0)"}, {"transform": "translateX(40px)"}]
PUSH_IN_R = [{"transform": "translateX(0)"}, {"transform": "translateX(-40px)"}]


def volcano():
    """parts magma (rising path: FLOW), lava (lava flows: SHOW), ash (ash cloud: FLOAT), chamber"""
    out = (f'<path d="M20 360H620V400H20Z" fill="#8B6B4A"/><path d="M120 360L270 120H370L520 360Z" fill="#9C7B5C" {SW}/>'
           f'<g data-p="chamber"><ellipse cx="320" cy="390" rx="110" ry="30" fill="{RED}"/>{label(320, 397, "magma chamber", size=17, fill="#fff")}</g>'
           f'<path d="M310 362V120H330V362Z" fill="{ORANGE}"/><path data-p="magma" d="M320 370V120" fill="none" stroke="none"/>'
           f'<g data-p="lava"><path d="M270 122C250 170 230 220 200 260L215 266C245 228 262 180 290 130Z" fill="{ORANGE}"/><path d="M370 122C390 170 410 220 440 260L425 266C395 228 378 180 350 130Z" fill="{ORANGE}"/></g>'
           f'<g data-p="ash">' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#9AA3AF" opacity=".8"/>' for x, y, r in ((320, 80, 40), (280, 60, 30), (360, 55, 34), (330, 30, 28))) + '</g>')
    return svg(640, 420, out)


def water_cycle():
    """parts ev (evaporation arrows), cl (cloud), pr (rain), ro (run-off path: FLOW)"""
    out = (f'<path d="M0 300H260Q300 270 640 270V400H0Z" fill="#7FB069"/><path d="M0 310H250V400H0Z" fill="#3A8FD9"/><circle cx="560" cy="60" r="36" fill="{YEL}" {SW3}/>'
           f'<g data-p="ev">' + "".join(f'<path d="M{x} 290V170" stroke="{RED}" stroke-width="5" stroke-dasharray="10 8"/><path d="M{x - 10} 180L{x} 160L{x + 10} 180Z" fill="{RED}"/>' for x in (80, 150)) + f'{label(115, 150, "evaporation", size=17, fill=RED)}</g>'
           f'<g data-p="cl"><path d="M260 110C260 70 320 60 340 85C360 55 420 70 415 100C445 105 440 140 410 140H275C245 140 240 115 260 110Z" fill="#fff" {SW3}/>{label(345, 50, "condensation", size=17, fill=BLUE)}</g>'
           f'<g data-p="pr">' + "".join(f'<path d="M{x} 155l-8 22" stroke="{BLUE}" stroke-width="4" stroke-linecap="round"/>' for x in range(290, 410, 18)) + f'{label(470, 200, "precipitation", size=17, fill=BLUE)}</g>'
           f'<path d="M400 268Q330 290 250 306" fill="none" stroke="{BLUE}" stroke-width="5" stroke-dasharray="10 8"/><path data-p="ro" d="M400 268Q330 290 250 306" fill="none" stroke="none"/>{label(480, 330, "run-off", size=17, fill=BLUE)}')
    return svg(640, 400, out)


def solar_still():
    """parts drops (drops under the film), drip (path into the cup: FLOW), cup water"""
    out = (f'<path d="M80 160H560V300C560 340 80 340 80 300Z" fill="#E8F4FA"/><path d="M80 200H560V300C560 336 80 336 80 300Z" fill="#CFE6F2"/>'
           f'<path d="M80 140V300C80 340 560 340 560 300V140" fill="none" {SW}/><path d="M80 140Q320 210 560 140" fill="none" stroke="#9FB4CC" stroke-width="4"/>'
           f'<rect x="300" y="160" width="40" height="30" rx="6" fill="#DDF3FF" {SW3}/>'
           f'<rect x="280" y="230" width="80" height="70" rx="6" fill="#fff" {SW3}/><g data-p="cupw" data-o="50% 100%"><rect x="284" y="270" width="72" height="26" fill="#7EC8F2"/></g>'
           f'<g data-p="drops">' + "".join(f'<circle cx="{x}" cy="{148 + abs(x - 320) * -0.25 + 52:.0f}" r="5" fill="#7EC8F2"/>' for x in (160, 200, 240, 400, 440, 480)) + '</g>'
           f'<path data-p="drip" d="M320 196V266" fill="none" stroke="none"/>{label(320, 370, "warm salty water", size=18)}')
    return svg(640, 380, out)


LIBRARY.update({"earth_layers": earth_layers, "layer_bars": layer_bars, "clay_fold": clay_fold, "volcano": volcano, "water_cycle": water_cycle, "solar_still": solar_still})


# ================================================================ Unit 14: Earth and beyond
from maths_video.lib_sc9 import nebula, SHRINK


def orbit_days():
    """parts b1–b5 (GROWX), v1–v5 — Earth days for one orbit"""
    out = ""
    for i, (n, v, c) in enumerate((("Mercury", 88, "#A8A29E"), ("Venus", 225, "#E9C46A"), ("Earth", 365, "#3A8FD9"), ("Mars", 687, "#D9603A"), ("Jupiter", 4331, "#D9A066")), 1):
        y = 20 + (i - 1) * 60; w = max(6, v * 0.09)
        out += (f'{label(130, y + 30, n, size=20, anchor="end")}<g data-p="b{i}" data-o="0% 50%"><rect x="150" y="{y}" width="{w:.0f}" height="40" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i}">{label(150 + w + 10, y + 28, f"{v} days", size=19, anchor="start")}</g>')
    return svg(720, 320, out)


def seasons():
    """parts e1 e2 (Earth on each side of the Sun: SHOW), l1 l2"""
    def earth(x, lab, tilt_left):
        dx = -22 if tilt_left else 22
        return (f'<circle cx="{x}" cy="190" r="56" fill="#3A8FD9" {SW3}/><path d="M{x - dx * 0.8} 120L{x + dx * 0.8} 260" stroke="{INK}" stroke-width="4" stroke-dasharray="8 6"/>'
                f'{label(x, 290, lab, size=18)}')
    out = (f'<ellipse cx="320" cy="190" rx="250" ry="60" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/><circle cx="320" cy="190" r="44" fill="{YEL}" {SW3}/>'
           f'<g data-p="e1">{earth(90, "summer in the north", False)}</g><g data-p="e2">{earth(550, "winter in the north", False)}</g>')
    return svg(640, 310, out)


def tides():
    """parts water (ocean bulges), moon, l1"""
    out = (f'<g data-p="water"><ellipse cx="260" cy="190" rx="170" ry="120" fill="#7EC8F2" opacity=".75"/></g><circle cx="260" cy="190" r="100" fill="#7FB069" {SW3}/>'
           f'<g data-p="moon"><circle cx="560" cy="190" r="34" fill="#D7DEEA" {SW3}/>{label(560, 250, "Moon", size=19)}</g>'
           f'<g data-p="l1">{label(260, 350, "two bulges: two high tides a day", size=19, fill=BLUE)}</g>')
    return svg(640, 370, out)


def tide_graph():
    """parts ln (sea height through one day: DRAW)"""
    import math
    pts = [(t, 3.0 + 2.0 * math.cos((t - 6.2) / 12.4 * 2 * math.pi)) for t in [i * 0.5 for i in range(0, 49)]]
    return dtg(24, 6, 4, 1, "time of day (hours)", "sea height (m)", [("ln", pts, BLUE)])


def eclipse():
    """parts moon (moon ball moving into line: SLIDE_IN), um (umbra), pen (penumbra)"""
    out = (f'<rect width="640" height="340" rx="16" fill="#1B2433"/><path d="M40 140H90V200H40Z" fill="{GREY}"/><path d="M90 130L140 110V230L90 210Z" fill="{YEL}"/>'
           f'<path d="M140 110L520 60V320L140 230Z" fill="{YEL}" opacity=".12"/>'
           f'<circle cx="520" cy="170" r="80" fill="#3A8FD9"/>'
           f'<g data-p="pen"><ellipse cx="452" cy="170" rx="18" ry="50" fill="#0F1624" opacity=".45"/></g><g data-p="um"><ellipse cx="447" cy="170" rx="10" ry="20" fill="#0F1624"/></g>'
           f'<g data-p="moon"><circle cx="300" cy="300" r="24" fill="#D7DEEA"/></g>'
           f'{label(520, 290, "Earth", size=18, fill="#fff")}{label(70, 270, "Sun (torch)", size=18, fill="#fff")}')
    return svg(640, 340, out)


SLIDE_IN = [{"transform": "translate(0,0)"}, {"transform": "translate(0,-130px)"}]

LIBRARY.update({"orbit_days": orbit_days, "seasons": seasons, "tides": tides, "tide_graph": tide_graph, "eclipse": eclipse})
