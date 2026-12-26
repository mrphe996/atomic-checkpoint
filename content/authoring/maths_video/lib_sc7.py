# -*- coding: utf-8 -*-
"""Stage 7 Science drawing library (user, 11 Dec: "draw them and keep them in each stage's library").
Every drawing returns an SVG for ART(id, svg, x, y, w); its moving parts carry data-p names, listed in each docstring.
Shared helpers, colours and keyframes come from the Stage 8 library."""
from maths_video.lib_sc8 import *   # svg, label, colours, keyframes, dtg(), arrow()
from maths_video.lib_sc9 import *   # Stage 9 drawings and keyframes (DRIFT_L, FLICK, DROP_SHORT, SLIDE_X, turgid…)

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


# ================================================================ Unit 1: Introducing science
def _tile(x, y, part, body, name, w=150):
    return f'<g data-p="{part}"><rect x="{x}" y="{y}" width="{w}" height="150" rx="16" fill="#fff" {SW3}/>{body}{label(x + w / 2, y + 182, name, size=20)}</g>'


def phenomena():
    """parts f1 (lamp and switch), f2 (ship), f3 (bread), f4 (chick), f5 (night) — five things science explains"""
    lamp = f'<circle cx="75" cy="60" r="26" fill="{YEL}" {SW3}/><path d="M64 86h22v14H64Z" fill="{GREY}" {SW3}/><path d="M75 100V124H35" fill="none" {SW3}/><rect x="20" y="114" width="22" height="20" rx="4" fill="#fff" {SW3}/>'
    ship = f'<path d="M20 90H130L114 120H36Z" fill="{RED}" {SW3}/><rect x="48" y="62" width="50" height="28" fill="#fff" {SW3}/><path d="M10 124C40 116 110 132 140 124" fill="none" stroke="{BLUE}" stroke-width="5"/>'
    chick = f'<path d="M40 128C30 92 50 70 75 70C100 70 120 92 110 128Z" fill="#FFF7E8" {SW3}/><path d="M40 98L55 90L65 102L78 88L90 102L102 90L110 98" fill="none" {SW3}/><circle cx="75" cy="58" r="20" fill="{YEL}" {SW3}/><circle cx="82" cy="54" r="3" fill="{INK}"/><path d="M94 58L104 62L94 66Z" fill="{ORANGE}" {SW3}/>'
    night = f'<rect x="12" y="14" width="126" height="122" rx="10" fill="#26344F"/><path d="M92 40A30 30 0 1 0 104 92A24 24 0 1 1 92 40Z" fill="#FFF3B0"/><circle cx="40" cy="40" r="3" fill="#fff"/><circle cx="60" cy="100" r="2.5" fill="#fff"/><circle cx="34" cy="80" r="2" fill="#fff"/>'
    out = "".join(_tile(10 + i * 166, 20, f"f{i + 1}", f'<g transform="translate({10 + i * 166} 20)">{b}</g>', n)
                  for i, (b, n) in enumerate(((lamp, "a lamp glows"), (ship, "a ship floats"), (bread(75, 75, 1.6), "dough rises"), (chick, "a chick hatches"), (night, "night falls"))))
    return svg(840, 220, out)


def sci_areas():
    """parts a1 physics, a2 chemistry, a3 biology, a4 astronomy, a5 meteorology"""
    phys = f'<path d="M30 110L75 30L120 110Z" fill="none" stroke="{BLUE}" stroke-width="6"/><path d="M75 30V110" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/><circle cx="75" cy="30" r="10" fill="{RED}" {SW3}/>'
    chem = f'<path d="M60 20h30M66 20V60L36 120H114L84 60V20" fill="#F4FAFD" {SW3}/><path d="M46 100H104L114 120H36Z" fill="{GREEN}" opacity=".7"/><circle cx="66" cy="96" r="5" fill="#fff"/><circle cx="84" cy="84" r="4" fill="#fff"/>'
    bio = f'<path d="M75 130V60" stroke="{BROWN}" stroke-width="6"/><path d="M75 80C40 80 30 50 40 30C70 30 80 55 75 80Z" fill="{GREEN}" {SW3}/><path d="M75 70C110 70 118 44 110 26C84 26 72 48 75 70Z" fill="#7BC67E" {SW3}/>'
    astro = f'<circle cx="75" cy="75" r="34" fill="{ORANGE}" {SW3}/><ellipse cx="75" cy="75" rx="62" ry="14" fill="none" stroke="{INK}" stroke-width="4" style="transform-box:view-box" transform="rotate(-18 75 75)"/>'
    met = f'<circle cx="100" cy="46" r="22" fill="{YEL}" {SW3}/><path d="M30 104C14 104 14 78 34 76C36 58 62 54 72 68C88 60 106 72 100 88C116 90 114 104 100 104Z" fill="#fff" {SW3}/><path d="M50 116l-6 14M74 116l-6 14M98 116l-6 14" stroke="{BLUE}" stroke-width="4"/>'
    out = "".join(_tile(10 + i * 166, 20, f"a{i + 1}", f'<g transform="translate({10 + i * 166} 20)">{b}</g>', n)
                  for i, (b, n) in enumerate(((phys, "physics"), (chem, "chemistry"), (bio, "biology"), (astro, "astronomy"), (met, "meteorology"))))
    return svg(840, 220, out)


def hazards():
    """parts h1 acutely toxic, h2 moderate hazard, h3 flammable, h4 corrosive, h5 environment, h6 health hazard"""
    sym = [f'<circle cx="0" cy="-8" r="16" fill="{INK}"/><path d="M-22 16L22 30M22 16L-22 30" stroke="{INK}" stroke-width="6"/>',
           f'<path d="M0-26V8" stroke="{INK}" stroke-width="9"/><circle cx="0" cy="22" r="5" fill="{INK}"/>',
           f'<path d="M0-30C16-10 18 8 0 26C-18 8-10-6-4-14C-4-2 4 0 0-30Z" fill="{INK}"/><path d="M-22 30H22" stroke="{INK}" stroke-width="5"/>',
           f'<path d="M-26-30L-12-24M4-30L18-24" stroke="{INK}" stroke-width="6"/><path d="M-14-14v8M16-14v8" stroke="{INK}" stroke-width="5" stroke-dasharray="4 4"/><path d="M-30 8H-2V22H-30ZM4 8C10 2 28 2 30 10V22H4Z" fill="{INK}"/>',
           f'<path d="M-14 26V-6M-14-6C-30-6-30-26-14-26C2-26 2-6-14-6" fill="{INK}" stroke="{INK}" stroke-width="3"/><path d="M4 14C14 2 28 6 30 14C28 22 14 26 4 14ZM4 14L-4 6V22Z" fill="{INK}"/>',
           f'<circle cx="0" cy="-16" r="9" fill="{INK}"/><path d="M-16 28V2C-16-6 16-6 16 2V28Z" fill="{INK}"/><path d="M-6 6L0 14L6 6L0 -2Z" fill="#fff"/>']
    names = ["acutely toxic", "moderate hazard", "flammable", "corrosive", "environment", "health hazard"]
    out = ""
    for i, (s, n) in enumerate(zip(sym, names)):
        x, y = 90 + (i % 3) * 220, 90 + (i // 3) * 190
        out += (f'<g data-p="h{i + 1}"><g transform="translate({x} {y})"><path d="M0-62L62 0L0 62L-62 0Z" fill="#fff" stroke="{RED}" stroke-width="8" stroke-linejoin="round"/>{s}</g>'
                f'{label(x, y + 90, n, size=20)}</g>')
    return svg(660, 390, out)


def apparatus():
    """parts p1 test tube, p2 measuring cylinder, p3 beaker, p4 conical flask, p5 Bunsen burner"""
    tube = f'<path d="M60 20V120C60 136 90 136 90 120V20" fill="#F4FAFD" {SW3}/><path d="M60 90H90V120C90 132 60 132 60 120Z" fill="{BLUE}" opacity=".6"/>'
    cyl = f'<path d="M58 14V136H92V14" fill="#F4FAFD" {SW3}/><path d="M58 70H92V136H58Z" fill="{BLUE}" opacity=".6"/>' + "".join(f'<path d="M58 {y}h12" {SW3}/>' for y in range(30, 136, 16)) + f'<path d="M46 136H104" stroke="{INK}" stroke-width="6"/>'
    beak = f'<path d="M34 30V128H116V30" fill="#F4FAFD" {SW3}/><path d="M34 80H116V128H34Z" fill="{BLUE}" opacity=".6"/><path d="M28 30L36 26" {SW3}/>'
    flask = f'<path d="M64 20V60L30 126H120L86 60V20Z" fill="#F4FAFD" {SW3}/><path d="M44 98H106L120 126H30Z" fill="{BLUE}" opacity=".6"/>'
    out = "".join(_tile(10 + i * 166, 20, f"p{i + 1}", f'<g transform="translate({10 + i * 166} 20)">{b}</g>', n)
                  for i, (b, n) in enumerate(((tube, "test tube"), (cyl, "measuring cylinder"), (beak, "beaker"), (flask, "conical flask"))))
    out += _tile(674, 20, "p5", f'<g style="transform-box:view-box" transform="translate(749 106) scale(.75)">{burner(0, 0)}</g>', "Bunsen burner")
    return svg(840, 220, out)


def _who(x, y, k, **q):
    return person(x, y, k, **q).replace("<g transform=", '<g style="transform-box:view-box" transform=', 1)


def lab_risks():
    """parts r1 Mai (loose hair near a flame), r2 Kim (juice at the bench), r3 Bao (test tube aimed at a friend), r4 Lan (bottle with no label); fix1–fix4 (green ticks)"""
    out = ""
    for i, name in enumerate(("Mai", "Kim", "Bao", "Lan")):
        x = 20 + i * 160
        out += f'<rect x="{x}" y="20" width="148" height="230" rx="16" fill="#fff" {SW3}/>{label(x + 74, 280, name, size=21)}<path d="M{x + 8} 236H{x + 140}" stroke="{BROWN}" stroke-width="6"/>'
    out += (f'<g data-p="r1">{_who(70, 232, 1.05)}'
            f'<g style="transform-box:view-box" transform="translate(118 190) scale(.55)">{burner(0, 0)}</g></g>'
            f'<g data-p="r2">{_who(220, 232, 1.05, role="boy", hair="short", top="green")}<path d="M244 150h24v36h-24Z" fill="{ORANGE}" {SW3}/><path d="M258 150l8-20" {SW3}/></g>'
            f'<g data-p="r3">{_who(372, 232, 1.0, role="boy", hair="short", top="red")}<path d="M396 160L446 140V152L400 172Z" fill="#F4FAFD" {SW3}/><path d="M448 140l10-8M450 150l14-2" stroke="{RED}" stroke-width="4"/>'
            f'{_who(452, 232, 0.7, top="green")}</g>'
            f'<g data-p="r4">{_who(530, 232, 1.05, hair="bun", top="purple")}<path d="M576 172h30v56h-30Z" fill="#F4FAFD" {SW3}/>{label(591, 208, "?", size=28, fill=RED)}</g>')
    for i in range(4):
        x = 20 + i * 160
        out += f'<g data-p="fix{i + 1}"><circle cx="{x + 126}" cy="44" r="18" fill="{GREEN}" {SW3}/><path d="M{x + 117} 44l7 7 12-14" fill="none" stroke="#fff" stroke-width="5"/></g>'
    return svg(660, 300, out)


LIBRARY.update({"phenomena": phenomena, "sci_areas": sci_areas, "hazards": hazards, "apparatus": apparatus, "lab_risks": lab_risks})


# ================================================================ Unit 2: Measurements
def _ruler(x, y, w, cm, step, nums=True):
    t = "".join(f'<path d="M{x + i * step} {y}v{18 if i % 5 == 0 else 10}" stroke="{INK}" stroke-width="2"/>' + (label(x + i * step, y + 38, i // 5 if cm else i, size=16) if i % 5 == 0 and nums else "") for i in range(int(w / step) + 1))
    return f'<rect x="{x - 10}" y="{y}" width="{w + 20}" height="50" rx="4" fill="#FCE9B6" {SW3}/>{t}'


def cubit():
    """parts arm (elbow to fingertip), cb (the cubit arrow), a2 (a shorter arm: not standard)"""
    arm = lambda y, L, col: (f'<path d="M80 {y}H{80 + L}" stroke="#F2C9A0" stroke-width="34" stroke-linecap="round"/><path d="M80 {y - 17}H{80 + L}M80 {y + 17}H{80 + L}" {SW3}/>'
                             f'<circle cx="80" cy="{y}" r="20" fill="#F2C9A0" {SW3}/>')
    out = (f'<g data-p="arm">{arm(90, 420, "")}{label(60, 60, "elbow", size=18, anchor="start")}{label(500, 60, "fingertip", size=18, anchor="end")}</g>'
           f'<g data-p="cb"><path d="M80 140H500" stroke="{RED}" stroke-width="5"/><path d="M80 130v20M500 130v20" stroke="{RED}" stroke-width="5"/>{label(290, 176, "1 cubit", size=22, fill=RED)}</g>'
           f'<g data-p="a2">{arm(250, 340, "")}<path d="M80 300H420" stroke="{BLUE}" stroke-width="5"/><path d="M80 290v20M420 290v20" stroke="{BLUE}" stroke-width="5"/>{label(250, 336, "another person\'s cubit", size=20, fill=BLUE)}</g>')
    return svg(580, 350, out)


def parallax():
    """parts eA, eB, eC (eyes at three positions), lA, lB, lC (sight lines), rA, rB, rC (the readings)"""
    eye = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="26" ry="15" fill="#fff" {SW3}/><circle cx="{x}" cy="{y}" r="8" fill="{INK}"/>'
    out = (_ruler(120, 300, 400, True, 16, nums=False) + f'<rect x="110" y="250" width="300" height="40" rx="8" fill="{BLUE}" {SW3}/><path d="M410 236V300" stroke="{RED}" stroke-width="3" stroke-dasharray="6 5"/>')
    for p, x, r, c in (("A", 250, "19.8 cm", GREY), ("B", 410, "20.0 cm", GREEN), ("C", 570, "20.2 cm", GREY)):
        out += (f'<g data-p="e{p}">{eye(x, 60)}{label(x, 30, p, size=22)}</g><g data-p="l{p}"><path d="M{x} 76L{410 + (410 - x) * 0.25:.0f} 300" stroke="{c}" stroke-width="3" stroke-dasharray="8 6"/></g>'
                f'<g data-p="r{p}">{label({"A": 150, "B": 320, "C": 490}[p], 390, f"{p}: {r}", size=21, fill=c)}</g>')
    return svg(640, 410, out)


def paper_stack():
    """parts one (a single sheet), stack (100 sheets), ru (the ruler), mm (8 mm label), each (÷ 100 label)"""
    stack = "".join(f'<path d="M180 {300 - i * 2.6:.1f}H460" stroke="{GREY if i % 2 else INK}" stroke-width="1.6"/>' for i in range(40))
    out = (f'<g data-p="one"><path d="M180 120H460" stroke="{INK}" stroke-width="2"/>{label(320, 100, "one sheet: too thin to measure", size=20)}</g>'
           f'<g data-p="stack"><rect x="176" y="194" width="288" height="110" fill="#fff" {SW3}/>{stack}{label(320, 340, "100 sheets", size=21)}</g>'
           f'<g data-p="ru"><rect x="480" y="180" width="44" height="140" rx="4" fill="#FCE9B6" {SW3}/>' + "".join(f'<path d="M480 {320 - i * 14}h{14 if i % 5 else 24}" stroke="{INK}" stroke-width="2"/>' for i in range(11)) + '</g>'
           f'<g data-p="mm"><path d="M540 194V304" stroke="{RED}" stroke-width="4"/>{label(560, 256, "8 mm", size=22, fill=RED, anchor="start")}</g>'
           f'<g data-p="each">{label(320, 390, "8 mm ÷ 100 = 0.08 mm", size=24, fill=GREEN)}</g>')
    return svg(660, 410, out)


def darts():
    """parts d1–d4 (four boards: accurate and precise · precise only · accurate on average · neither)"""
    sets = [[(0, 0), (6, -4), (-5, 5), (3, 6)], [(48, -40), (54, -44), (44, -36), (52, -34)], [(-40, 30), (38, -32), (30, 40), (-34, -36)], [(50, 30), (-20, 52), (60, -10), (10, 64)]]
    names = ["accurate and precise", "precise, not accurate", "spread out", "neither"]
    out = ""
    for i, (pts, n) in enumerate(zip(sets, names)):
        cx = 100 + i * 190
        out += (f'<g data-p="d{i + 1}">' + "".join(f'<circle cx="{cx}" cy="110" r="{r}" fill="{c}" {SW3}/>' for r, c in ((80, "#fff"), (56, "#CFE6FF"), (32, "#fff"), (10, RED)))
                + "".join(f'<circle cx="{cx + x}" cy="{110 + y}" r="7" fill="{INK}"/>' for x, y in pts) + label(cx, 222, n, size=17) + "</g>")
    return svg(760, 240, out)


def tile_grid():
    """parts g (10 × 10 grid of 1 cm² tiles), rect (a 12 × 7 tile), bh (base and height labels)"""
    g = "".join(f'<rect x="{40 + c * 24}" y="{40 + r * 24}" width="24" height="24" fill="{"#CFE6FF" if (r + c) % 2 else "#fff"}" stroke="{INK}" stroke-width="1.5"/>' for r in range(10) for c in range(10))
    out = (f'<g data-p="g">{g}{label(160, 300, "100 tiles = 100 cm²", size=20)}</g>'
           f'<g data-p="rect"><rect x="340" y="100" width="288" height="168" fill="#FFE8A3" {SW3}/>' + "".join(f'<path d="M{340 + i * 24} 100V268" stroke="{INK}" stroke-width="1"/>' for i in range(1, 12)) + "".join(f'<path d="M340 {100 + j * 24}H628" stroke="{INK}" stroke-width="1"/>' for j in range(1, 7)) + "</g>"
           f'<g data-p="bh">{label(484, 300, "base 12 cm", size=20)}{label(644, 190, "7 cm", size=20, anchor="start")}{label(484, 80, "12 × 7 = 84 cm²", size=22, fill=GREEN)}</g>')
    return svg(720, 320, out)


def leaf_grid():
    """parts full (whole squares, green), half (more than half covered, yellow), small (less than half: ignored, grey)"""
    import math
    def inside(x, y):   # a leaf: two arcs between (2,6) and (12,1)
        u, v = (x - 7) / 5.6, (y - 3.5) / 2.9
        return u * u + v * v < 1
    full = half = small = ""
    for r in range(8):
        for c in range(14):
            pts = [(c + a / 4, r + b / 4) for a in range(1, 4) for b in range(1, 4)]
            f = sum(inside(x, y) for x, y in pts) / 9
            sq = f'<rect x="{30 + c * 40}" y="{30 + r * 40}" width="40" height="40" fill="{{}}" opacity=".85"/>'
            if f == 1: full += sq.format("#8FD18F")
            elif f > 0.5: half += sq.format(YEL)
            elif f > 0: small += sq.format("#DADDE3")
    grid = "".join(f'<path d="M{30 + c * 40} 30V350" stroke="{GREY}" stroke-width="1"/>' for c in range(15)) + "".join(f'<path d="M30 {30 + r * 40}H590" stroke="{GREY}" stroke-width="1"/>' for r in range(9))
    leaf = f'<ellipse cx="310" cy="170" rx="224" ry="116" fill="none" stroke="{GREEN}" stroke-width="5"/><path d="M90 170H530" stroke="{GREEN}" stroke-width="3"/>'
    return svg(620, 380, f'<g data-p="full">{full}</g><g data-p="half">{half}</g><g data-p="small">{small}</g>{grid}{leaf}')


def meniscus():
    """parts eHi, eLo (eyes too high and too low), eOk (eye level), m (the meniscus label and arrow)"""
    eye = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="24" ry="14" fill="#fff" {SW3}/><circle cx="{x}" cy="{y}" r="7" fill="{INK}"/>'
    out = (f'<path d="M240 40V360H360V40" fill="#F4FAFD" {SW}/><path d="M240 196C250 214 350 214 360 196V360H240Z" fill="#9DC3F2"/><path d="M240 196C250 214 350 214 360 196" fill="none" stroke="{BLUE}" stroke-width="4"/>'
           + "".join(f'<path d="M240 {60 + i * 20}h{20 if i % 5 else 34}" stroke="{INK}" stroke-width="2"/>' for i in range(15))
           + f'<g data-p="eHi">{eye(100, 120)}<path d="M124 124L300 208" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/></g>'
           f'<g data-p="eLo">{eye(100, 300)}<path d="M124 296L300 208" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/></g>'
           f'<g data-p="eOk">{eye(100, 208)}<path d="M124 208H300" stroke="{GREEN}" stroke-width="4" stroke-dasharray="8 6"/></g>'
           f'<g data-p="m"><path d="M370 210H430" stroke="{RED}" stroke-width="4"/>{label(440, 204, "bottom of", size=19, anchor="start", fill=RED)}{label(440, 228, "the meniscus", size=19, anchor="start", fill=RED)}</g>')
    return svg(600, 380, out)


def displacement():
    """parts st (stone on a string: LOWER), w1 (water at 38), w2 (water risen to 49), v1, v2 (readings), ans (49 − 38 = 11 cm³)"""
    out = (f'<path d="M220 40V380H340V40" fill="#F4FAFD" {SW}/>' + "".join(f'<path d="M220 {80 + i * 20}h{18 if i % 5 else 32}" stroke="{INK}" stroke-width="2"/>' for i in range(15))
           + f'<g data-p="w1"><rect x="222" y="240" width="116" height="138" fill="#9DC3F2" opacity=".85"/></g>'
           f'<g data-p="w2" data-o="50% 100%"><rect x="222" y="196" width="116" height="182" fill="#9DC3F2" opacity=".85"/></g>'
           f'<g data-p="st"><path d="M280 10V250" stroke="{INK}" stroke-width="2"/><path d="M256 250C254 232 270 222 284 226C300 228 308 244 302 260C296 274 262 276 256 250Z" fill="{GREY}" {SW3}/></g>'
           f'<g data-p="v1">{label(370, 246, "38 cm³", size=21, anchor="start")}</g><g data-p="v2">{label(370, 202, "49 cm³", size=21, anchor="start", fill=BLUE)}</g>'
           f'<g data-p="ans">{label(280, 420, "49 − 38 = 11 cm³", size=24, fill=GREEN)}</g>')
    return svg(560, 440, out)


def tare():
    """parts bk (empty beaker), r0 (0 g), r80 (80 g with the beaker... shown as the beaker reading), btn (tare pressed), salt (powder), r25 (25 g)"""
    out = (f'<rect x="120" y="270" width="360" height="70" rx="12" fill="#5A6478" {SW3}/><rect x="170" y="250" width="260" height="20" rx="6" fill="{GREY}" {SW3}/>'
           f'<rect x="200" y="285" width="150" height="40" rx="6" fill="#DFF5E1" {SW3}/><g data-p="btn"><rect x="380" y="290" width="70" height="30" rx="8" fill="{YEL}" {SW3}/>{label(415, 312, "TARE", size=15)}</g>'
           f'<g data-p="bk"><path d="M230 120V248H370V120" fill="#F4FAFD" {SW3}/></g><g data-p="salt"><path d="M232 210C260 196 340 196 368 210V246H232Z" fill="#fff" stroke="{GREY}" stroke-width="2"/></g>'
           f'<g data-p="rbk">{label(275, 314, "52 g", size=22)}</g><g data-p="r0">{label(275, 314, "0 g", size=22)}</g><g data-p="r0b">{label(275, 314, "0 g", size=22)}</g><g data-p="r25">{label(275, 314, "25 g", size=22, fill=GREEN)}</g>')
    return svg(600, 360, out)


def ice_balance():
    """parts ice (cubes: MELT), water (meltwater: GROW), r (150 g reading, unchanged), clock"""
    cube = lambda x, y: f'<rect x="{x}" y="{y}" width="44" height="44" rx="8" fill="#DFF3FF" {SW3}/>'
    out = (f'<rect x="120" y="270" width="360" height="70" rx="12" fill="#5A6478" {SW3}/><rect x="170" y="250" width="260" height="20" rx="6" fill="{GREY}" {SW3}/>'
           f'<rect x="230" y="285" width="140" height="40" rx="6" fill="#DFF5E1" {SW3}/><g data-p="r">{label(300, 314, "150 g", size=22)}</g>'
           f'<path d="M190 200V248H410V200" fill="#F4FAFD" {SW3}/><g data-p="water" data-o="50% 100%"><rect x="193" y="220" width="214" height="26" fill="#9DC3F2"/></g>'
           f'<g data-p="ice">{cube(210, 202)}{cube(262, 196)}{cube(314, 204)}{cube(350, 190)}</g>'
           f'<g data-p="clock"><circle cx="530" cy="90" r="44" fill="#fff" {SW3}/><path d="M530 90V58M530 90L552 104" stroke="{INK}" stroke-width="4"/>{label(530, 160, "30 minutes", size=18)}</g>')
    return svg(600, 360, out)


def ruler_drop():
    """parts ru (the ruler: DROP_SHORT), hand, trials (bar chart of five trials), out3 (outlier ring)"""
    out = (f'<g data-p="ru"><rect x="120" y="20" width="44" height="300" rx="4" fill="#FCE9B6" {SW3}/>' + "".join(f'<path d="M120 {30 + i * 14}h{12 if i % 5 else 22}" stroke="{INK}" stroke-width="2"/>' for i in range(21)) + "</g>"
           f'<g data-p="hand"><path d="M96 330C90 300 110 290 120 300H170C186 296 196 312 186 330Z" fill="#F2C9A0" {SW3}/></g>')
    for i, v in enumerate((18, 16, 31, 17, 18)):
        x = 280 + i * 64; h = v * 8
        out += f'<g data-p="t{i + 1}" data-o="50% 100%"><rect x="{x}" y="{320 - h}" width="44" height="{h}" rx="4" fill="{RED if i == 2 else BLUE}" {SW3}/></g>{label(x + 22, 346, f"T{i + 1}", size=16)}<g data-p="v{i + 1}">{label(x + 22, 310 - h, v, size=18)}</g>'
    out += f'<g data-p="out3"><circle cx="430" cy="164" r="50" fill="none" stroke="{RED}" stroke-width="4" stroke-dasharray="8 6"/></g>{label(440, 380, "distance fallen (cm)", size=18)}'
    return svg(620, 400, out)


LIBRARY.update({"cubit": cubit, "parallax": parallax, "paper_stack": paper_stack, "darts": darts, "tile_grid": tile_grid, "leaf_grid": leaf_grid,
                "meniscus": meniscus, "displacement": displacement, "tare": tare, "ice_balance": ice_balance, "ruler_drop": ruler_drop})


# ================================================================ Unit 3: Cells
def size_bars():
    """parts s1–s6 (pin point, grain of salt, hair, cheek cell, red blood cell, bacterium: GROWX), v1–v6 (sizes), eye (the microscope note)"""
    import math
    out = ""
    for i, (n, v, c) in enumerate((("pin point", 1.5, GREY), ("grain of salt", 0.3, "#E6E9EF"), ("human hair", 0.1, BROWN), ("cheek cell", 0.06, PINK), ("red blood cell", 0.008, RED), ("bacterium", 0.002, GREEN))):
        y = 20 + i * 54; w = 40 + math.log10(v / 0.001) * 110
        out += (f'{label(190, y + 30, n, size=19, anchor="end")}<g data-p="s{i + 1}" data-o="0% 50%"><rect x="205" y="{y + 6}" width="{w:.1f}" height="34" rx="4" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(217 + w, y + 30, f"{v} mm", size=18, anchor="start")}</g>')
    out += f'<g data-p="eye"><path d="M30 177H740" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/>{label(740, 360, "below the line: you need a microscope", size=17, fill=BLUE, anchor="end")}</g>'
    return svg(760, 370, out)


def microscope():
    """parts l1–l7 (labels: eyepiece, objective, stage and clips, focus wheels, light, arm, base), glow (light beam)"""
    out = (f'<path d="M210 360H390V336H210Z" fill="{GREY}" {SW3}/><path d="M330 336C370 300 380 200 330 120" fill="none" stroke="{GREY}" stroke-width="26" stroke-linecap="round"/>'
           f'<rect x="200" y="20" width="44" height="40" rx="6" fill="#5A6478" {SW3}/><path d="M206 60L190 170H262L246 60Z" fill="#E6E9EF" {SW3}/>'
           f'<rect x="200" y="170" width="44" height="30" rx="4" fill="#5A6478" {SW3}/><rect x="150" y="214" width="190" height="14" rx="4" fill="#5A6478" {SW3}/>'
           f'<circle cx="330" cy="250" r="16" fill="#fff" {SW3}/><circle cx="330" cy="290" r="11" fill="#fff" {SW3}/><circle cx="222" cy="300" r="16" fill="{YEL}" {SW3}/>'
           f'<g data-p="glow"><path d="M214 290L208 228H236L230 290Z" fill="{YEL}" opacity=".5"/></g>')
    lab = [("eyepiece", 222, 40, 40), ("objective lens", 222, 186, 120), ("stage and clips", 245, 221, 200), ("focus wheels", 340, 270, 270), ("light source", 222, 300, 330), ("arm", 352, 160, 160), ("base", 300, 348, 370)]
    for i, (n, px, py, ly) in enumerate(lab):
        right = i in (3, 5, 6)
        lx = 470 if right else 20
        out += f'<g data-p="l{i + 1}"><path d="M{px} {py}L{lx - 10 if right else lx + 120} {ly}" stroke="{INK}" stroke-width="2"/>{label(lx, ly + 6, n, size=18, anchor="start")}</g>'
    return svg(640, 380, out)


def _cell(kind, x=0, y=0):
    """a plant or animal cell drawn around 0,0 (about 300 × 220); data-p on each part for SHOW"""
    if kind == "plant":
        return (f'<g data-p="wall"><rect x="-160" y="-110" width="320" height="220" rx="18" fill="none" stroke="{GREEN}" stroke-width="12"/></g>'
                f'<g data-p="mem"><rect x="-150" y="-100" width="300" height="200" rx="14" fill="#F3FAE8" stroke="{INK}" stroke-width="3"/></g>'
                f'<g data-p="vac"><rect x="-70" y="-70" width="190" height="140" rx="40" fill="#CFE6FF" {SW3}/></g>'
                f'<g data-p="nuc"><circle cx="-110" cy="-50" r="26" fill="#B79CE8" {SW3}/></g>'
                f'<g data-p="chl">' + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="16" ry="9" fill="{GREEN}" {SW3}/>' for cx, cy in ((-120, 20), (-110, 70), (-40, 86), (60, 86), (134, -80), (-30, -86), (60, -86))) + "</g>"
                f'<g data-p="mit"><ellipse cx="134" cy="40" rx="12" ry="7" fill="{PINK}" {SW3}/><ellipse cx="-126" cy="-90" rx="12" ry="7" fill="{PINK}" {SW3}/></g>')
    return (f'<g data-p="mem"><path d="M-150 0C-150-80-60-110 10-104C90-98 156-60 150 10C144 80 70 110-10 104C-90 98-150 70-150 0Z" fill="#FCEDEB" stroke="{INK}" stroke-width="3"/></g>'
            f'<g data-p="nuc"><circle cx="-10" cy="-6" r="32" fill="#B79CE8" {SW3}/></g>'
            f'<g data-p="mit">' + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="14" ry="8" fill="{PINK}" {SW3}/>' for cx, cy in ((80, -40), (-90, 50), (70, 60), (-80, -50), (20, 80))) + "</g>")


def plant_cell():
    """parts nuc, mem, mit, wall, chl, vac (cell parts) + labels Lnuc, Lcyt, Lmem, Lmit, Lwall, Lchl, Lvac"""
    cx, cy = 330, 200
    labs = [("nuc", "nucleus", -110, -50, "L", 150), ("mit", "mitochondria", -126, -90, "L", 70), ("chl", "chloroplasts", -120, 20, "L", 230), ("mem", "cell membrane", -150, 60, "L", 310),
            ("wall", "cell wall", 160, -100, "R", 70), ("vac", "sap vacuole", 80, 0, "R", 200), ("cyt", "cytoplasm", 138, 0, "R", 300)]
    out = f'<g transform="translate({cx} {cy})">{_cell("plant")}</g>'
    for p, n, px, py, side, ly in labs:
        x0 = 150 if side == "L" else 510
        out += (f'<g data-p="L{p}"><path d="M{cx + px} {cy + py}L{x0} {ly}" stroke="{INK}" stroke-width="2"/><circle cx="{cx + px}" cy="{cy + py}" r="4" fill="{INK}"/>'
                f'{label(x0 - 6 if side == "L" else x0 + 6, ly + 6, n, size=19, anchor="end" if side == "L" else "start")}</g>')
    return svg(680, 400, out)


def animal_cell():
    """parts nuc, mem, mit (+ labels Lnuc, Lcyt, Lmem, Lmit)"""
    labs = [("nuc", "nucleus", -10, -6, 60), ("cyt", "cytoplasm", 40, 30, 130), ("mem", "cell membrane", 140, 40, 200), ("mit", "mitochondria", 70, 60, 270)]
    out = f'<g transform="translate(200 190)">{_cell("animal")}</g>'
    for p, n, px, py, ly in labs:
        out += f'<g data-p="L{p}"><path d="M{200 + px} {190 + py}L420 {ly}" stroke="{INK}" stroke-width="2"/><circle cx="{200 + px}" cy="{190 + py}" r="4" fill="{INK}"/>{label(428, ly + 6, n, size=19, anchor="start")}</g>'
    return svg(600, 340, out)


def stain():
    """parts pale (cheek cells almost colourless), drop (a blue drop: DROP), blue (stained cells), lens (the microscope view circle)"""
    def cells(fill, nf, op):
        return "".join(f'<path d="M{x - 60} {y}C{x - 60} {y - 40} {x + 50} {y - 50} {x + 60} {y - 4}C{x + 66} {y + 40} {x - 40} {y + 50} {x - 60} {y}Z" fill="{fill}" stroke="{INK}" stroke-width="2" opacity="{op}"/>'
                       f'<circle cx="{x}" cy="{y}" r="12" fill="{nf}" opacity="{op}"/>' for x, y in ((220, 150), (360, 130), (300, 250), (180, 280), (420, 260)))
    out = (f'<circle cx="300" cy="200" r="190" fill="#FFFDF2" stroke="{INK}" stroke-width="8"/>'
           f'<g data-p="pale">{cells("#FAFAFA", "#E8E8E8", ".9")}</g><g data-p="blue">{cells("#CFE3FF", "#1F3FAF", "1")}</g>'
           f'<g data-p="drop"><path d="M300 -10C312 14 318 26 300 36C282 26 288 14 300-10Z" fill="{BLUE}" {SW3}/></g>')
    return svg(600, 400, out)


def leaf_onion():
    """parts leaf (a leaf cell packed with chloroplasts), onion (an onion bulb cell with none), l1, l2"""
    out = (f'<g data-p="leaf"><g transform="translate(160 170) scale(.8)" style="transform-box:view-box">{_cell("plant")}</g>{label(160, 300, "leaf cell", size=21)}</g>'
           f'<g data-p="onion"><g transform="translate(450 170) scale(.8)" style="transform-box:view-box">{_cell("plant").replace(chr(60) + "g data-p=" + chr(34) + "chl" + chr(34), chr(60) + "g data-p=" + chr(34) + "chl" + chr(34) + " opacity=" + chr(34) + "0" + chr(34))}</g>{label(450, 300, "onion bulb cell", size=21)}</g>'
           f'<g data-p="l2">{label(450, 336, "no light underground:", size=18, fill=RED)}{label(450, 358, "no chloroplasts", size=18, fill=RED)}</g>')
    return svg(620, 370, out)


def root_hair():
    """parts cell (the root hair cell), w1–w4 (water path: wall, membrane, cytoplasm, vacuole), soil"""
    out = (f'<g data-p="soil"><rect x="0" y="0" width="650" height="300" fill="#E9D3B2"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#C9A67A"/>' for x, y, r in ((40, 40, 14), (120, 230, 18), (500, 60, 12), (590, 220, 16), (420, 260, 10))) + "</g>"
           f'<g data-p="cell"><path d="M30 190H250C300 190 330 160 380 150H600V176H392C340 186 310 230 250 230H30Z" fill="#F3FAE8" stroke="{GREEN}" stroke-width="7"/>'
           f'<rect x="60" y="198" width="160" height="22" rx="10" fill="#CFE6FF" {SW3}/><circle cx="240" cy="210" r="11" fill="#B79CE8" {SW3}/></g>')
    for i, (x, y, n) in enumerate(((624, 163, "cell wall"), (572, 163, "membrane"), (470, 163, "cytoplasm"), (140, 209, "vacuole"))):
        out += (f'<g data-p="w{i + 1}"><circle cx="{x}" cy="{y}" r="13" fill="{BLUE}" stroke="#fff" stroke-width="2"/>{label(x, y + 6, i + 1, size=15, fill="#fff")}'
                f'{label(40 + i * 150, 286, f"{i + 1} {n}", size=19, anchor="start")}</g>')
    return svg(650, 300, out)


def palisade():
    """parts cells (tall palisade cells packed with chloroplasts), light (light rays from above: DROP)"""
    out = "".join(f'<rect x="{60 + i * 90}" y="120" width="80" height="220" rx="18" fill="#F3FAE8" stroke="{GREEN}" stroke-width="5"/>'
                  + "".join(f'<ellipse cx="{80 + i * 90 + (j % 2) * 40}" cy="{140 + j * 24}" rx="12" ry="8" fill="{GREEN}" stroke="{INK}" stroke-width="2"/>' for j in range(8)) for i in range(6))
    out = f'<g data-p="cells">{out}</g><g data-p="light">' + "".join(f'<path d="M{100 + i * 90} 10V100" stroke="{YEL}" stroke-width="8"/><path d="M{88 + i * 90} 90L{100 + i * 90} 110L{112 + i * 90} 90" fill="{YEL}"/>' for i in range(6)) + "</g>"
    return svg(640, 360, out)


def cilia():
    """parts hair (beating cilia: SWING), mucus (a sticky layer: SLIDE_X when cilia beat), dust (trapped dust and bacteria), still (the label for stopped cilia)"""
    out = "".join(f'<rect x="{20 + i * 150}" y="200" width="140" height="120" rx="10" fill="#FCEDEB" {SW3}/><circle cx="{90 + i * 150}" cy="270" r="18" fill="#B79CE8" {SW3}/>' for i in range(4))
    out += f'<g data-p="hair">' + "".join(f'<path d="M{26 + k * 12} 200Q{20 + k * 12} 170 {30 + k * 12} 150" fill="none" stroke="{INK}" stroke-width="3"/>' for k in range(48)) + "</g>"
    out += (f'<g data-p="mucus"><path d="M20 140C100 120 200 150 300 132C400 116 520 146 610 130V112C520 126 400 98 300 116C200 132 100 104 20 122Z" fill="#CDE7B0" {SW3}/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{BROWN}"/>' for x, y in ((80, 124), (220, 130), (380, 118), (520, 128))) + "</g>")
    return svg(640, 340, out)


def neurone():
    """parts body, axon (DRAW), pulse (an impulse running along: FLOW)"""
    out = (f'<g data-p="body"><circle cx="150" cy="170" r="46" fill="#FCE6A6" {SW3}/><circle cx="150" cy="170" r="16" fill="#B79CE8" {SW3}/>'
           + "".join(f'<path d="M150 170L{150 + 80 * dx} {170 + 80 * dy}M{150 + 64 * dx} {170 + 64 * dy}l{14 * dy} {-14 * dx}" stroke="{INK}" stroke-width="4" fill="none"/>' for dx, dy in ((-0.8, -0.6), (-0.9, 0.4), (-0.2, -1), (0.1, 1))) + "</g>"
           f'<path data-p="axon" d="M196 170H560" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/><path data-p="flow" d="M196 170H560" stroke="none" fill="none"/>'
           f'<g data-p="ends">' + "".join(f'<path d="M560 170L{560 + 40 * dx} {170 + 40 * dy}" stroke="{INK}" stroke-width="5"/>' for dx, dy in ((1, -0.6), (1, 0), (1, 0.6))) + "</g>"
           f'{label(150, 280, "branched endings receive", size=18)}{label(400, 220, "a long fibre carries impulses", size=18)}')
    return svg(640, 300, out)


def leaf_section():
    """parts e1 (upper epidermis), pal (palisade), sp (spongy layer), e2 (lower epidermis with a pore), l1–l4 (labels), sun (light from above)"""
    pal = "".join(f'<rect x="{24 + i * 46}" y="96" width="40" height="110" rx="12" fill="#E3F4D6" stroke="{GREEN}" stroke-width="3"/>' + "".join(f'<circle cx="{44 + i * 46}" cy="{112 + j * 18}" r="6" fill="{GREEN}"/>' for j in range(6)) for i in range(9))
    sp = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="#E3F4D6" stroke="{GREEN}" stroke-width="3"/>' for x, y in ((50, 236), (110, 252), (176, 232), (240, 258), (300, 236), (360, 256), (418, 232)))
    out = (f'<g data-p="e1"><rect x="20" y="64" width="420" height="28" fill="#F4FAFD" {SW3}/></g><g data-p="pal">{pal}</g><g data-p="sp">{sp}</g>'
           f'<g data-p="e2"><rect x="20" y="284" width="420" height="28" fill="#F4FAFD" {SW3}/><path d="M220 284v28M236 284v28" stroke="{INK}" stroke-width="3"/></g>'
           f'<g data-p="sun">' + "".join(f'<path d="M{80 + i * 90} 0V54" stroke="{YEL}" stroke-width="7"/>' for i in range(4)) + "</g>")
    for i, (n, y) in enumerate((("upper epidermis", 80), ("palisade layer", 150), ("spongy layer", 244), ("lower epidermis: pores", 300))):
        out += f'<g data-p="l{i + 1}"><path d="M440 {y}H466" stroke="{INK}" stroke-width="2"/>{label(472, y + 6, n, size=18, anchor="start")}</g>'
    return svg(700, 330, out)




def org_levels():
    """parts k1–k5 (cell, tissue, organ, organ system, organism), a1–a4 (arrows)"""
    cell = f'<circle cx="60" cy="70" r="40" fill="#F7C6C0" {SW3}/><circle cx="60" cy="70" r="12" fill="#B79CE8" {SW3}/>'
    tissue = "".join(f'<rect x="{18 + c * 28}" y="{34 + r * 24}" width="26" height="22" rx="6" fill="#F7C6C0" stroke="{INK}" stroke-width="2"/>' for r in range(3) for c in range(3))
    heart = f'<path d="M60 110C20 84 14 50 34 40C48 32 58 42 60 52C62 42 72 32 86 40C106 50 100 84 60 110Z" fill="{RED}" {SW3}/>'
    system = heart.replace('fill="#E5484D"', 'fill="#E5484D"') + f'<path d="M60 52V20M40 46C20 30 10 70 22 100M80 46C100 30 110 70 98 100" fill="none" stroke="{BLUE}" stroke-width="5"/>'
    body = f'<circle cx="60" cy="26" r="16" fill="#F2C9A0" {SW3}/><path d="M60 42V96M60 56L34 80M60 56L86 80M60 96L40 128M60 96L80 128" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
    out = ""
    for i, (b, n) in enumerate(((cell, "cell"), (tissue, "tissue"), (heart, "organ"), (system, "organ system"), (body, "organism"))):
        x = 10 + i * 150
        out += f'<g data-p="k{i + 1}"><g transform="translate({x} 20)">{b}</g>{label(x + 60, 180, n, size=19)}</g>'
        if i: out += f'<g data-p="a{i}"><path d="M{x - 26} 90h20" stroke="{INK}" stroke-width="4"/><path d="M{x - 8} 82l10 8-10 8" fill="{INK}"/></g>'
    return svg(760, 200, out)


LIBRARY.update({"size_bars": size_bars, "microscope": microscope, "plant_cell": plant_cell, "animal_cell": animal_cell, "stain": stain, "leaf_onion": leaf_onion,
                "root_hair": root_hair, "palisade": palisade, "cilia": cilia, "neurone": neurone, "leaf_section": leaf_section, "org_levels": org_levels})


# ================================================================ Unit 4: Classifying living things
def mrs_gren():
    """parts g1–g7 (Movement, Respiration, Sensitivity, Growth, Reproduction, Excretion, Nutrition)"""
    cols = [BLUE, RED, ORANGE, GREEN, PINK, GREY, YEL]
    out = ""
    for i, (L, w) in enumerate(zip("MRSGREN", ("movement", "respiration", "sensitivity", "growth", "reproduction", "excretion", "nutrition"))):
        x = 10 + i * 116
        out += f'<g data-p="g{i + 1}"><rect x="{x}" y="10" width="104" height="104" rx="16" fill="{cols[i]}" {SW3}/>{label(x + 52, 86, L, size=64, fill="#fff")}{label(x + 52, 146, w, size=16)}</g>'
    return svg(820, 160, out)


def yeast_balloons():
    """parts bA (balloon A: inflates, data-o at its neck), bB (balloon B), fizz (bubbles in A), lA, lB (labels), th (35 °C)"""
    def bottle(x, part, sugar):
        return (f'<path d="M{x - 20} 150V120H{x + 20}V150C{x + 70} 160 {x + 70} 190 {x + 70} 210V360H{x - 70}V210C{x - 70} 190 {x - 70} 160 {x - 20} 150Z" fill="#F4FAFD" {SW3}/>'
                f'<rect x="{x - 66}" y="250" width="132" height="106" fill="#F1E3B8"/>'
                f'<g data-p="{part}" data-o="50% 100%"><ellipse cx="{x}" cy="80" rx="{30}" ry="{40}" fill="{RED if part == "bA" else BLUE}" {SW3}/></g>')
    out = (bottle(150, "bA", True) + bottle(430, "bB", False)
           + f'<g data-p="fizz">' + "".join(f'<circle cx="{150 + dx}" cy="{270 + dy}" r="6" fill="#fff" {SW3}/>' for dx, dy in ((-30, 40), (10, 20), (30, 60), (-10, 70), (40, 20), (-40, 10))) + "</g>"
           + f'<g data-p="lA">{label(150, 396, "A: yeast + water + sugar", size=19)}</g><g data-p="lB">{label(430, 396, "B: yeast + water", size=19)}</g>'
           f'<g data-p="th">{label(290, 40, "35 °C for 1 hour", size=20, fill=ORANGE)}</g>')
    return svg(580, 410, out)


BLOW = [{"transform": "scale(.5)"}, {"transform": "scale(1.7)"}]


def virus():
    """parts v (a virus particle: DNA in a protein coat), host (a host cell), inj (the virus on the cell), copies (new viruses), burst (cell bursting), lab1, lab2"""
    def vp(x, y, k=1):
        return (f'<g style="transform-box:view-box" transform="translate({x} {y}) scale({k})"><polygon points="0,-30 26,-15 26,15 0,30 -26,15 -26,-15" fill="#F7B2AC" {SW3}/>'
                f'<path d="M-12-6C-4-16 4 4 12-8" fill="none" stroke="{BLUE}" stroke-width="4"/>' + "".join(f'<path d="M{26 * dx:.0f} {26 * dy:.0f}l{10 * dx:.0f} {10 * dy:.0f}" stroke="{INK}" stroke-width="3"/>' for dx, dy in ((0, -1.15), (1, -.58), (1, .58), (0, 1.15), (-1, .58), (-1, -.58))) + "</g>")
    out = (f'<g data-p="v">{vp(110, 120, 1.6)}{label(110, 220, "genetic material", size=17)}{label(110, 242, "in a protein coat", size=17)}</g>'
           f'<g data-p="host"><ellipse cx="430" cy="170" rx="160" ry="120" fill="#FCEDEB" {SW3}/><circle cx="430" cy="170" r="30" fill="#B79CE8" {SW3}/>{label(430, 320, "host cell", size=19)}</g>'
           f'<g data-p="inj">{vp(300, 90, 0.8)}<path d="M314 100C340 120 360 150 390 160" fill="none" stroke="{BLUE}" stroke-width="4" stroke-dasharray="6 6"/></g>'
           f'<g data-p="copies">' + "".join(vp(x, y, 0.55) for x, y in ((360, 210), (400, 240), (470, 230), (500, 130), (360, 130), (520, 190))) + "</g>"
           f'<g data-p="burst">' + "".join(vp(x, y, 0.55) for x, y in ((620, 80), (640, 200), (600, 300))) + f'<path d="M580 150l20-10M586 200l26 4M570 250l22 16" stroke="{RED}" stroke-width="5"/></g>')
    return svg(680, 340, out)


def species_bars():
    """parts b1–b3 (insects, plants, mammals: GROWX), v1–v3"""
    out = ""
    for i, (n, v, c) in enumerate((("insects", 1000, ORANGE), ("plants", 390, GREEN), ("mammals", 6.5, BROWN))):
        y = 30 + i * 90; w = max(4, v * 0.4)
        out += (f'{label(150, y + 40, n, size=21, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 10}" width="{w}" height="50" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(165 + w + 12, y + 44, f"{v:g} thousand", size=19, anchor="start")}</g>')
    return svg(760, 300, out)


def barcode():
    """parts b1, b2 (two DNA barcodes: DRAW), same (bands that match)"""
    import random
    rnd = random.Random(7)
    a = [rnd.random() < 0.55 for _ in range(40)]; b = [x if rnd.random() < 0.8 else not x for x in a]
    bars = lambda y, row, part: f'<g data-p="{part}">' + "".join(f'<rect x="{40 + i * 13}" y="{y}" width="9" height="70" fill="{INK}"/>' for i, on in enumerate(row) if on) + "</g>"
    return svg(600, 230, bars(10, a, "b1") + bars(100, b, "b2") + label(300, 214, "similar barcodes: closely related", size=18, p="same"))


def key_tree(nodes, w=760, h=400, dx=0):
    """a branching key: nodes = [(part, x, y, text, parent_part or None, edge_label)]; boxes carry data-p part, edges e_<part>"""
    out = ""
    nodes = [(p, x + dx, y, t, par, el) for p, x, y, t, par, el in nodes]
    pos = {p: (x, y) for p, x, y, *_ in nodes}
    for p, x, y, t, par, el in nodes:
        if par:
            px, py = pos[par]
            import math
            mx, my, dx_, dy_ = (px + x) / 2, (py + y) / 2, x - px, y - py - 52; L = math.hypot(dx_, dy_) or 1
            nx, ny = (dy_ / L, -dx_ / L) if x > px else (-dy_ / L, dx_ / L)   # the normal pointing up and away from the line
            out += f'<g data-p="e_{p}"><path d="M{px} {py + 26}L{x} {y - 26}" stroke="{INK}" stroke-width="3"/>{label(mx + nx * 22, my + ny * 22 + 6, el, size=16, fill=GREEN if el == "yes" else RED)}</g>'
    for p, x, y, t, par, el in nodes:
        leaf = not any(q[4] == p for q in nodes)
        bw = max(110, len(t) * 11 + 24)
        out += f'<g data-p="{p}"><rect x="{x - bw / 2}" y="{y - 24}" width="{bw}" height="48" rx="{24 if leaf else 8}" fill="{"#E3F4D6" if leaf else "#fff"}" {SW3}/>{label(x, y + 7, t, size=17)}</g>'
    return svg(w, h, out)


def insect_key():
    return key_tree([("n0", 380, 40, "Wings?", None, ""), ("n1", 200, 140, "Wing cover?", "n0", "yes"), ("n2", 580, 140, "Long antennae?", "n0", "no"),
                     ("n3", 90, 250, "Rounded body?", "n1", "yes"), ("moth", 300, 250, "moth", "n1", "no"), ("silver", 480, 250, "silverfish", "n2", "yes"), ("flea", 680, 250, "flea", "n2", "no"),
                     ("lady", 50, 360, "ladybird", "n3", "yes"), ("roach", 200, 360, "cockroach", "n3", "no")], 800, 400, dx=30)


def animal_key():
    return key_tree([("n0", 380, 40, "Backbone?", None, ""), ("bee", 600, 140, "bee", "n0", "no"), ("n1", 240, 140, "Feathers?", "n0", "yes"),
                     ("eagle", 420, 250, "eagle", "n1", "yes"), ("n2", 140, 250, "Gills and fins?", "n1", "no"), ("shark", 60, 360, "shark", "n2", "yes"), ("frog", 260, 360, "frog", "n2", "no")], 760, 400, dx=20)


def plant_groups():
    return key_tree([("n0", 380, 40, "plants", None, ""), ("ns", 180, 140, "no seeds", "n0", ""), ("s", 580, 140, "seeds", "n0", ""),
                     ("moss", 80, 250, "mosses", "ns", ""), ("fern", 260, 250, "ferns: spores", "ns", ""), ("flw", 470, 250, "flowering: fruits", "s", ""), ("con", 690, 250, "conifers: cones", "s", "")], 800, 290, dx=10)


def animal_groups():
    return key_tree([("n0", 380, 40, "animals", None, ""), ("inv", 180, 140, "invertebrates", "n0", ""), ("ver", 580, 140, "vertebrates", "n0", ""),
                     ("art", 90, 250, "arthropods", "inv", ""), ("mol", 270, 250, "molluscs", "inv", ""), ("v5", 580, 250, "5 groups", "ver", "")], 760, 290)


LIBRARY.update({"mrs_gren": mrs_gren, "yeast_balloons": yeast_balloons, "virus": virus, "species_bars": species_bars, "barcode": barcode,
                "insect_key": insect_key, "animal_key": animal_key, "plant_groups": plant_groups, "animal_groups": animal_groups})


# ================================================================ Unit 5: Food chains and food webs
def chain(names, cols=None, w=1000, h=150, parts=None):
    """a food chain of boxes joined by 'is eaten by' arrows; parts c1… (boxes) and a1… (arrows)"""
    n = len(names); bw = min(200, (w - 60 * (n - 1)) / n); out = ""
    cols = cols or [GREEN, "#9DC3F2", ORANGE, RED, GREY, PINK][:n]
    for i, t in enumerate(names):
        x = i * (bw + 60)
        out += f'<g data-p="c{i + 1}"><rect x="{x}" y="40" width="{bw}" height="70" rx="14" fill="{cols[i]}" {SW3}/>{label(x + bw / 2, 84, t, size=20, fill="#fff" if cols[i] in (RED, BLUE, GREEN, GREY) else INK)}</g>'
        if i: out += f'<g data-p="a{i}"><path d="M{x - 52} 75H{x - 12}" stroke="{INK}" stroke-width="5"/><path d="M{x - 16} 64L{x - 2} 75L{x - 16} 86Z" fill="{INK}"/></g>'
    return svg(w, h, out)


def bread_mould():
    """parts mA, mB, mC (mould: A lots, B a little, C none), tA, tB, tC (conditions), d5 (5 days)"""
    def slice_(x, part, spots):
        return (f'<path d="M{x - 80} 300V190C{x - 100} 180 {x - 100} 130 {x - 60} 124C{x - 40} 96 {x + 40} 96 {x + 60} 124C{x + 100} 130 {x + 100} 180 {x + 80} 190V300Z" fill="#E7B46A" {SW3}/>'
                f'<path d="M{x - 66} 290V196C{x - 84} 188 {x - 84} 144 {x - 50} 138C{x - 34} 114 {x + 34} 114 {x + 50} 138C{x + 84} 144 {x + 84} 188 {x + 66} 196V290Z" fill="#FBE3B2"/>'
                f'<g data-p="{part}">' + "".join(f'<circle cx="{x + dx}" cy="{dy}" r="{r}" fill="#6E8B3D" opacity=".85"/>' for dx, dy, r in spots) + "</g>")
    lots = [(-30, 160, 22), (20, 200, 26), (-20, 250, 20), (40, 150, 16), (-50, 210, 14), (30, 260, 18), (0, 140, 12)]
    few = [(10, 220, 10), (-30, 170, 7)]
    out = (slice_(120, "mA", lots) + slice_(360, "mB", few) + slice_(600, "mC", []) +
           f'<g data-p="tA">{label(120, 340, "A: damp, warm", size=19)}</g><g data-p="tB">{label(360, 340, "B: damp, fridge", size=19)}</g><g data-p="tC">{label(600, 340, "C: dry, warm", size=19)}</g>'
           f'<g data-p="d5">{label(360, 50, "sealed bags · 5 days", size=20, fill=ORANGE)}</g>')
    return svg(720, 360, out)


def decomp_cycle():
    """parts p1 (living plant), p2 (dead leaves fall), p3 (microorganisms feed: decomposition), p4 (mineral salts back to the roots), arrows r1–r4"""
    out = (f'<g data-p="p1"><path d="M120 300V170" stroke="{BROWN}" stroke-width="10"/><circle cx="120" cy="140" r="70" fill="{GREEN}" {SW3}/>{label(120, 40, "living plant", size=19)}</g>'
           f'<g data-p="p2">' + "".join(f'<path d="M{x} {y}c10-14 30-14 34 0c-4 14-24 14-34 0Z" fill="{BROWN}" {SW3}/>' for x, y in ((330, 290), (380, 300), (420, 284))) + f'{label(390, 250, "dead leaves", size=19)}</g>'
           f'<g data-p="p3">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{PINK}" {SW3}/>' for x, y in ((350, 326), (400, 330), (440, 318), (370, 340))) + f'{label(560, 340, "decomposers feed", size=19)}</g>'
           f'<path d="M0 312H700" stroke="{BROWN}" stroke-width="4"/>'
           f'<g data-p="p4">' + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{BLUE}"/>' for x, y in ((260, 350), (220, 344), (180, 352), (150, 340))) + f'<path d="M120 300L100 350M120 300L140 352M120 300L120 360" stroke="{BROWN}" stroke-width="4"/>{label(250, 386, "mineral salts → roots", size=19, fill=BLUE)}</g>')
    return svg(700, 400, out)


def leaf_mass():
    """parts b0, b1, b3, b9 (bars: 100%, 80%, 55%, 30% of the mass left: GROW), v0…v9"""
    out = f'<path d="M80 20V320H640" fill="none" {SW}/>{label(640, 24, "mass of leaves left", size=18, anchor="end")}'
    for i, (m, v) in enumerate(((0, 100), (1, 80), (3, 55), (9, 30))):
        x = 120 + i * 130; h = v * 2.8
        out += (f'<g data-p="b{m}" data-o="50% 100%"><rect x="{x}" y="{320 - h}" width="80" height="{h}" rx="6" fill="{BROWN if v == 100 else "#C9A67A"}" {SW3}/></g>'
                f'{label(x + 40, 350, f"{m} month{'' if m == 1 else 's'}", size=17)}<g data-p="v{m}">{label(x + 40, 308 - h, f"{v}%", size=19)}</g>')
    return svg(660, 370, out)


def leaf_io():
    """parts sun (light), co2, h2o (in), o2 (out), glu (glucose made), chl (chloroplast label)"""
    leaf = f'<path d="M180 220C200 100 360 60 480 100C450 220 320 290 180 220Z" fill="{GREEN}" {SW3}/><path d="M180 220C280 180 380 140 480 100" fill="none" stroke="#fff" stroke-width="4"/>'
    arrow_ = lambda x1, y1, x2, y2, c: f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="6"/><circle cx="{x2}" cy="{y2}" r="7" fill="{c}"/>'
    out = (leaf + f'<g data-p="sun"><circle cx="80" cy="60" r="40" fill="{YEL}" {SW3}/>{arrow_(120, 80, 230, 140, YEL)}{label(80, 130, "light", size=19)}</g>'
           f'<g data-p="co2">{arrow_(560, 40, 460, 110, GREY)}{label(600, 34, "carbon dioxide", size=19)}</g>'
           f'<g data-p="h2o">{arrow_(140, 330, 220, 230, BLUE)}{label(130, 356, "water", size=19)}</g>'
           f'<g data-p="o2">{arrow_(400, 200, 520, 300, "#7EC8F2")}{label(560, 326, "oxygen", size=19)}</g>'
           f'<g data-p="glu">{label(320, 218, "glucose", size=22, fill="#fff")}</g>')
    return svg(700, 370, out)


def food_web():
    """parts grass, gh (grasshoppers), rab (rabbits), mou (mice), frog, eagle; arrows e1–e7; gone (a cross over the frogs); up (grasshoppers ↑)"""
    pos = {"grass": (360, 340), "gh": (140, 230), "rab": (360, 220), "mou": (580, 230), "frog": (140, 110), "eagle": (360, 40)}
    names = {"grass": "grass", "gh": "grasshoppers", "rab": "rabbits", "mou": "mice", "frog": "frogs", "eagle": "eagles"}
    cols = {"grass": GREEN, "gh": "#9DC3F2", "rab": "#E6E9EF", "mou": "#E6E9EF", "frog": "#8FD18F", "eagle": ORANGE}
    edges = [("grass", "gh"), ("grass", "rab"), ("grass", "mou"), ("gh", "frog"), ("frog", "eagle"), ("rab", "eagle"), ("mou", "eagle")]
    out = ""
    for i, (a, b) in enumerate(edges, 1):
        (x1, y1), (x2, y2) = pos[a], pos[b]
        import math
        L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
        sx, sy, ex, ey = x1 + ux * 34, y1 + uy * 34, x2 - ux * 40, y2 - uy * 40
        out += f'<g data-p="e{i}"><path d="M{sx:.0f} {sy:.0f}L{ex:.0f} {ey:.0f}" stroke="{INK}" stroke-width="4"/><circle cx="{ex:.0f}" cy="{ey:.0f}" r="7" fill="{INK}"/></g>'
    for k, (x, y) in pos.items():
        out += f'<g data-p="{k}"><rect x="{x - 90}" y="{y - 28}" width="180" height="56" rx="14" fill="{cols[k]}" {SW3}/>{label(x, y + 7, names[k], size=19, fill="#fff" if k == "grass" else INK)}</g>'
    out += f'<g data-p="gone"><rect x="40" y="72" width="200" height="76" rx="18" fill="none" stroke="{RED}" stroke-width="6" stroke-dasharray="12 8"/>{label(296, 140, "frogs die", size=17, fill=RED)}</g><g data-p="up">{label(120, 336, "more grasshoppers ↑", size=19, fill=RED)}</g>'
    return svg(720, 380, out)


LIBRARY.update({"bread_mould": bread_mould, "decomp_cycle": decomp_cycle, "leaf_mass": leaf_mass, "leaf_io": leaf_io, "food_web": food_web,
                "ocean_chain": lambda: chain(["producers", "small fish", "bigger fish", "seals", "sharks"])})


# ================================================================ Unit 8: Acids and alkalis
PH = ["#D7263D", "#E8453C", "#F26B38", "#F7931E", "#F9C80E", "#E6D84A", "#B5D33D", "#5DB761", "#2E9E77", "#2A8C9E", "#2D6FB7", "#3A55A4", "#5A3E9B", "#6B2E8F", "#4B1F6F"]


def litmus():
    """parts blue (blue strip), red (red strip), bAcid (blue strip turns red in acid), rAlk (red strip turns blue in alkali), la, lb"""
    strip = lambda x, c, p: f'<g data-p="{p}"><rect x="{x}" y="40" width="44" height="180" rx="6" fill="{c}" {SW3}/></g>'
    out = (f'{label(160, 30, "in acid", size=20)}{label(480, 30, "in alkali", size=20)}'
           + strip(110, "#4A7BD0", "blue") + f'<g data-p="bAcid"><rect x="110" y="130" width="44" height="90" rx="6" fill="#D7263D" {SW3}/></g>' + strip(170, "#D7263D", "red")
           + strip(430, "#4A7BD0", "blue2") + strip(490, "#D7263D", "red2") + f'<g data-p="rAlk"><rect x="490" y="130" width="44" height="90" rx="6" fill="#4A7BD0" {SW3}/></g>'
           + f'<g data-p="la">{label(160, 260, "blue → red", size=19, fill=RED)}</g><g data-p="lb">{label(480, 260, "red → blue", size=19, fill=BLUE)}</g>')
    return svg(640, 280, out)


def ph_scale():
    """parts s (the 0–14 strip), n (neutral marker), acid, alk (side labels), m1–m6 (markers: battery acid 0, lemon 2, water 7, baking soda 9, soap 10, drain cleaner 14)"""
    out = "".join(f'<rect x="{40 + i * 44}" y="120" width="44" height="60" fill="{PH[i]}"/>{label(62 + i * 44, 210, i, size=18)}' for i in range(15))
    out = f'<g data-p="s">{out}<rect x="40" y="120" width="660" height="60" fill="none" {SW3}/></g>'
    out += f'<g data-p="n"><path d="M370 100V180" stroke="{INK}" stroke-width="4"/>{label(370, 92, "neutral", size=18)}</g>'
    out += f'<g data-p="acid">{label(150, 300, "← stronger acid", size=19, fill=RED)}</g><g data-p="alk">{label(590, 300, "stronger alkali →", size=19, fill=BLUE)}</g>'
    for i, (v, t, up) in enumerate(((0, "battery acid", 1), (2, "lemon", 0), (7, "water", 0), (9, "baking soda", 1), (10, "soap", 0), (14, "drain cleaner", 1)), 1):
        x = 62 + v * 44; y = 60 if up else 260
        out += f'<g data-p="m{i}"><path d="M{x} {110 if up else 230}V{y + (8 if up else -20)}" stroke="{INK}" stroke-width="2"/>{label(x, y, t, size=16)}</g>'
    return svg(740, 320, out)


def cabbage_cups():
    """parts j1–j3 (cabbage juice added: purple), c1 red (lemon), c2 purple (water), c3 green (baking soda), l1–l3"""
    out = ""
    for i, (n, col) in enumerate((("lemon juice", "#D7263D"), ("pure water", "#7B4AA8"), ("baking soda", "#3BA55C"))):
        x = 60 + i * 200
        out += (f'<path d="M{x} 80L{x + 20} 260H{x + 120}L{x + 140} 80" fill="#F4FAFD" {SW3}/><g data-p="w{i + 1}"><path d="M{x + 10} 160L{x + 20} 258H{x + 120}L{x + 130} 160Z" fill="#F4F0E6"/></g>'
                f'<g data-p="j{i + 1}"><path d="M{x + 10} 160L{x + 20} 258H{x + 120}L{x + 130} 160Z" fill="#7B4AA8"/></g><g data-p="c{i + 1}"><path d="M{x + 10} 160L{x + 20} 258H{x + 120}L{x + 130} 160Z" fill="{col}"/></g>'
                f'{label(x + 70, 296, n, size=18)}')
    return svg(640, 310, out)


def ph_bars():
    """parts b1–b7 (pH of lemon 2, vinegar 3, milk 6.5, water 7, baking soda 9, soap 10, ammonia 11: GROW), seven (the pH 7 line)"""
    out = f'<path d="M70 20V320H700" fill="none" {SW}/>' + "".join(f'<path d="M62 {320 - v * 20}h8" {SW3}/>{label(54, 326 - v * 20, v, size=15, anchor="end")}' for v in (0, 7, 14))
    for i, (n, v) in enumerate((("lemon", 2), ("vinegar", 3), ("milk", 6.5), ("water", 7), ("baking soda", 9), ("soap", 10), ("ammonia", 11)), 1):
        x = 90 + (i - 1) * 86; h = v * 20
        out += f'<g data-p="b{i}" data-o="50% 100%"><rect x="{x}" y="{320 - h}" width="56" height="{h}" rx="4" fill="{PH[min(14, round(v))]}" {SW3}/></g>{label(x + 28, 346, n, size=15)}{label(x + 28, 304 - h if v != 7 else 158, v, size=16)}'
    out += f'<g data-p="seven"><path d="M70 180H700" stroke="{INK}" stroke-width="2" stroke-dasharray="8 6"/>{label(80, 172, "neutral (7)", size=15, anchor="start")}</g>'
    return svg(720, 360, out)


def ph_curve():
    """parts ln (the curve: DRAW), jump (the steep part near 20 cm³), at20 (the 20 cm³ reading)"""
    X = lambda v: 90 + v * 14; Y = lambda p: 320 - p * 21
    pts = [(0, 1), (5, 1.3), (10, 1.7), (15, 2.4), (18, 3.2), (19.5, 4.5), (20, 7), (20.5, 9.8), (22, 11.2), (25, 12), (30, 12.5), (35, 12.7)]
    out = (f'<path d="M90 20V320H600" fill="none" {SW}/>' + "".join(f'<path d="M{X(v)} 320v8" {SW3}/>{label(X(v), 348, v, size=16)}' for v in (0, 10, 20, 30))
           + "".join(f'<path d="M82 {Y(p)}h8" {SW3}/>{label(74, Y(p) + 6, p, size=16, anchor="end")}' for p in (0, 7, 14))
           + f'{label(345, 372, "alkali added (cm³)", size=17)}{label(60, 14, "pH", size=17)}'
           + f'<path data-p="ln" d="M' + " L".join(f"{X(v):.0f} {Y(p):.0f}" for v, p in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="6" stroke-linejoin="round"/>'
           + f'<g data-p="at20"><path d="M{X(20)} {Y(7)}V320M90 {Y(7)}H{X(20)}" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/><circle cx="{X(20)}" cy="{Y(7)}" r="9" fill="#fff" {SW3}/></g>')
    return svg(620, 380, out)


LIBRARY.update({"litmus": litmus, "ph_scale": ph_scale, "cabbage_cups": cabbage_cups, "ph_bars": ph_bars, "ph_curve": ph_curve})


# ================================================================ Unit 9: Chemical reactions
def _atom(x, y, s, c, r=30):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SW3}/>{label(x, y + 8, s, size=22, fill="#fff" if c in (INK, RED, "#3A3F4B") else INK)}'


def c_o2():
    """parts c (carbon atom), o2 (oxygen molecule), heat (flame), split (separate O atoms), co2 (carbon dioxide molecule), arr"""
    out = (f'<g data-p="c">{_atom(90, 120, "C", "#3A3F4B")}</g>'
           f'<g data-p="o2">{_atom(220, 120, "O", RED)}{_atom(270, 120, "O", RED)}</g>'
           f'<g data-p="heat"><path d="M245 230C262 200 258 180 245 160C232 180 228 200 245 230Z" fill="{ORANGE}" {SW3}/>{label(245, 262, "energy", size=17)}</g>'
           f'<g data-p="split">{_atom(200, 60, "O", RED)}{_atom(300, 60, "O", RED)}</g>'
           f'<g data-p="arr"><path d="M340 120H400" stroke="{INK}" stroke-width="5"/><path d="M396 108L414 120L396 132Z" fill="{INK}"/></g>'
           f'<g data-p="co2">{_atom(470, 120, "O", RED)}{_atom(530, 120, "C", "#3A3F4B")}{_atom(590, 120, "O", RED)}{label(530, 190, "carbon dioxide", size=18)}</g>')
    return svg(660, 280, out)


def sealed_flask():
    """parts bal (balloon of baking soda, flat), up (balloon filled with gas), drop (powder falling), fizz, r (152.4 g)"""
    out = (f'<rect x="100" y="300" width="360" height="60" rx="12" fill="#5A6478" {SW3}/><rect x="210" y="314" width="140" height="34" rx="6" fill="#DFF5E1" {SW3}/>'
           f'<g data-p="r">{label(280, 338, "152.4 g", size=20)}</g>'
           f'<path d="M250 110V160L190 296H370L310 160V110Z" fill="#F4FAFD" {SW3}/><path d="M206 260H354L370 296H190Z" fill="#E8D9A8"/>'
           f'<g data-p="bal"><path d="M250 110C230 80 240 40 280 40C320 40 330 80 310 110Z" fill="{YEL}" {SW3}/></g>'
           f'<g data-p="up" data-o="50% 100%"><path d="M250 110C176 70 196 6 280 6C364 6 384 70 310 110Z" fill="{YEL}" {SW3}/></g>'
           f'<g data-p="drop">' + "".join(f'<circle cx="{270 + dx}" cy="{130 + dy}" r="5" fill="#fff" {SW3}/>' for dx, dy in ((0, 0), (14, 20), (-6, 40), (10, 60))) + "</g>"
           f'<g data-p="fizz">' + "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" {SW3}/>' for x, y in ((240, 240), (280, 220), (310, 250), (260, 200), (300, 190))) + "</g>")
    return svg(560, 380, out)


def water_atoms():
    """parts h1, h2 (two hydrogen molecules), o (oxygen molecule), arr, w1, w2 (two water molecules), n1, n2 (atom counts)"""
    out = (f'<g data-p="h1">{_atom(60, 80, "H", "#fff", 24)}{_atom(100, 80, "H", "#fff", 24)}</g><g data-p="h2">{_atom(60, 180, "H", "#fff", 24)}{_atom(100, 180, "H", "#fff", 24)}</g>'
           f'<g data-p="o">{_atom(200, 130, "O", RED)}{_atom(256, 130, "O", RED)}</g>'
           f'<g data-p="arr"><path d="M310 130H370" stroke="{INK}" stroke-width="5"/><path d="M366 118L384 130L366 142Z" fill="{INK}"/></g>'
           f'<g data-p="w1">{_atom(470, 80, "O", RED)}{_atom(426, 112, "H", "#fff", 22)}{_atom(514, 112, "H", "#fff", 22)}</g>'
           f'<g data-p="w2">{_atom(470, 190, "O", RED)}{_atom(426, 222, "H", "#fff", 22)}{_atom(514, 222, "H", "#fff", 22)}</g>'
           f'<g data-p="n1">{label(160, 270, "4 H · 2 O", size=20, fill=BLUE)}</g><g data-p="n2">{label(470, 280, "4 H · 2 O", size=20, fill=GREEN)}</g>')
    return svg(600, 300, out)


def mass_curve():
    """parts ln (falling mass curve: DRAW), lost (1.3 g lost), gas (escaping gas)"""
    X = lambda t: 90 + t * 100; Y = lambda m: 60 + (m - 150) * 160
    pts = [(0, 150), (0.5, 150.5), (1, 150.8), (2, 151.1), (3, 151.25), (4, 151.3), (5, 151.3)]
    out = (f'<path d="M90 30V300H620" fill="none" {SW}/>' + "".join(f'<path d="M{X(t)} 300v8" {SW3}/>{label(X(t), 328, t, size=16)}' for t in range(6))
           + f'{label(355, 356, "time (minutes)", size=17)}{label(90, 22, "mass (g)", size=17)}{label(80, 66, "100.0", size=15, anchor="end")}{label(80, 274, "98.7", size=15, anchor="end")}'
           + f'<path data-p="ln" d="M' + " L".join(f"{X(t):.0f} {Y(m):.0f}" for t, m in pts) + f'" fill="none" stroke="{RED}" stroke-width="6"/>'
           + f'<g data-p="lost"><path d="M560 60V270" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/>{label(570, 170, "−1.3 g", size=20, fill=BLUE, anchor="start")}</g>')
    return svg(660, 370, out)


def rust_bars():
    """parts b1–b4 (bare 30 mg, oiled, painted, galvanised: GROW)"""
    out = f'<path d="M80 20V300H640" fill="none" {SW}/>{label(80, 14, "rust formed (mg)", size=17, anchor="start")}'
    for i, (n, v) in enumerate((("bare", 30), ("oiled", 12), ("painted", 6), ("galvanised", 1))):
        x = 110 + i * 130; h = v * 8.5
        out += f'<g data-p="b{i + 1}" data-o="50% 100%"><rect x="{x}" y="{300 - h}" width="80" height="{max(h, 3)}" rx="4" fill="#B5562B" {SW3}/></g>{label(x + 40, 326, n, size=17)}<g data-p="v{i + 1}">{label(x + 40, 290 - h, v, size=17)}</g>'
    return svg(660, 340, out)


def heat_carbonate():
    """parts green (green powder), black (black copper oxide), b (bubbles to limewater: FLOW path), milky, flame"""
    out = (f'<path d="M80 80L330 140" stroke="{INK}" stroke-width="3"/><path d="M60 70L320 140L310 170L50 100Z" fill="#F4FAFD" {SW3}/>'
           f'<g data-p="green"><path d="M240 130L312 148L306 166L234 148Z" fill="#3BA55C"/></g><g data-p="black"><path d="M240 130L312 148L306 166L234 148Z" fill="#2B2B2B"/></g>'
           f'<path data-p="b" d="M70 84C40 60 420 20 470 200" fill="none" stroke="{GREY}" stroke-width="6"/>'
           f'<path d="M430 160V330C430 350 510 350 510 330V160" fill="#F4FAFD" {SW3}/><rect x="432" y="230" width="76" height="110" fill="#DFF3FF"/>'
           f'<g data-p="milky"><rect x="432" y="230" width="76" height="110" fill="#F2F2F2"/></g>'
           f'<g data-p="flame" style="transform-box:view-box" transform="translate(270 270) scale(.7)">{burner(0, 0)}</g>{label(470, 370, "limewater", size=18)}')
    return svg(560, 390, out)


def splint():
    """parts glow (glowing tip), fire (relit flame), tube"""
    out = (f'<path d="M80 60V300C80 330 180 330 180 300V60" fill="#F4FAFD" {SW3}/>{label(130, 360, "oxygen", size=20)}'
           f'<path d="M220 20L140 160" stroke="#C99A5B" stroke-width="10" stroke-linecap="round"/>'
           f'<g data-p="glow"><circle cx="140" cy="160" r="10" fill="{ORANGE}"/></g>'
           f'<g data-p="fire"><path d="M140 170C160 140 156 110 140 90C124 110 120 140 140 170Z" fill="{YEL}" {SW3}/></g>')
    return svg(300, 380, out)


LIBRARY.update({"c_o2": c_o2, "sealed_flask": sealed_flask, "water_atoms": water_atoms, "mass_curve": mass_curve, "rust_bars": rust_bars, "heat_carbonate": heat_carbonate, "splint": splint})


# ================================================================ Unit 10: Forces
def _meter(x, y, val, part):
    return (f'<g data-p="{part}"><rect x="{x}" y="{y - 16}" width="110" height="32" rx="8" fill="#fff" {SW3}/>' + "".join(f'<path d="M{x + 10 + i * 10} {y - 16}v8" stroke="{INK}" stroke-width="2"/>' for i in range(10))
            + f'<path d="M{x + 110} {y}H{x + 150}" stroke="{INK}" stroke-width="3"/>{label(x + 55, y - 26, f"{val} N", size=20, fill=RED)}</g>')


def friction_block():
    """parts s1–s3 (glass, wood, sandpaper rows), m1–m3 (force meter readings)"""
    out = ""
    for i, (n, fill, v) in enumerate((("glass", "#DFF3FF", "1.0"), ("wood", "#E7B46A", "2.5"), ("sandpaper", "#C9A67A", "6.0"))):
        y = 30 + i * 120
        rough = "".join(f'<circle cx="{40 + k * 9}" cy="{y + 86}" r="2" fill="{INK}"/>' for k in range(60)) if i == 2 else ""
        out += (f'<g data-p="s{i + 1}"><rect x="30" y="{y + 80}" width="560" height="16" fill="{fill}" {SW3}/>{rough}<rect x="240" y="{y + 36}" width="90" height="44" rx="6" fill="{BROWN}" {SW3}/>'
                f'{label(30, y + 30, n, size=19, anchor="start")}</g>' + _meter(380, y + 58, v, f"m{i + 1}").replace(f'<path d="M{380 + 110} {y + 58}H{380 + 150}"', f'<path d="M330 {y + 58}H380"'))
    return svg(620, 400, out)


def force_pairs():
    """parts t, d, l, g: four force arrows on a box (thrust right, drag left, lift up, gravity down)"""
    ar = lambda p, x1, y1, x2, y2, c, t, tx, ty, a="middle": (f'<g data-p="{p}"><path d="M{x1} {y1}L{x2} {y2}" stroke="{c}" stroke-width="8"/>'
                                                            f'<path d="M{x2} {y2}l{-14 if x2 > x1 else 14 if x2 < x1 else -12} {-12 if x2 != x1 else (-14 if y2 > y1 else 14)}" stroke="{c}" stroke-width="8"/>'
                                                            f'<path d="M{x2} {y2}l{-14 if x2 > x1 else 14 if x2 < x1 else 12} {12 if x2 != x1 else (-14 if y2 > y1 else 14)}" stroke="{c}" stroke-width="8"/>{label(tx, ty, t, size=20, fill=c, anchor=a)}</g>')
    out = (f'<path d="M190 170H390L370 220H210Z" fill="{ORANGE}" {SW3}/><path d="M290 170V40" stroke="{INK}" stroke-width="5"/><path d="M294 50L360 160H294Z" fill="#9DC3F2" {SW3}/>'
           + ar("t", 400, 150, 540, 150, GREEN, "thrust", 540, 130, "end") + ar("d", 180, 150, 40, 150, RED, "drag", 40, 130, "start")
           + ar("l", 230, 340, 230, 232, BLUE, "lift", 216, 320, "end") + ar("g", 330, 220, 330, 340, GREY, "gravity", 344, 330, "start"))
    return svg(580, 360, out)


def spring_meter():
    """parts sp (the spring: stretch), apple, ptr (pointer), r (1 N)"""
    out = (f'<rect x="120" y="20" width="80" height="260" rx="10" fill="#fff" {SW3}/>' + "".join(f'<path d="M120 {50 + i * 20}h16" stroke="{INK}" stroke-width="2"/>{label(110, 56 + i * 20, i // 5 if i % 5 == 0 else "", size=16, anchor="end")}' for i in range(12))
           + f'<g data-p="sp" data-o="50% 0%"><path d="M160 30' + "".join(f'L{150 if k % 2 else 170} {40 + k * 10}' for k in range(1, 12)) + f'L160 150" fill="none" stroke="{GREY}" stroke-width="4"/></g>'
           f'<g data-p="ptr"><path d="M136 150H184" stroke="{RED}" stroke-width="5"/></g><path d="M160 150V300" stroke="{INK}" stroke-width="3"/>'
           f'<g data-p="apple"><circle cx="160" cy="330" r="30" fill="{RED}" {SW3}/><path d="M160 300v-14" stroke="{BROWN}" stroke-width="5"/></g>'
           f'<g data-p="r">{label(240, 156, "≈ 1 N", size=22, fill=RED, anchor="start")}</g>')
    return svg(360, 380, out)


def moon_orbit():
    """parts moon (on its orbit: SPIN around the Earth), path, side (sideways speed arrow), pull (gravity arrow)"""
    out = (f'<circle cx="300" cy="200" r="70" fill="#4A90E2" {SW3}/><path d="M260 170C280 150 320 160 330 190C320 220 280 230 270 210Z" fill="#3BA55C"/>'
           f'<circle data-p="path" cx="300" cy="200" r="170" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="10 8"/>'
           f'<g data-p="moon" style="transform-box:view-box;transform-origin:300px 200px"><circle cx="470" cy="200" r="26" fill="#D9D9D9" {SW3}/></g>'
           f'<g data-p="side"><path d="M470 170V90" stroke="{GREEN}" stroke-width="6"/><path d="M458 104L470 84L482 104Z" fill="{GREEN}"/>{label(500, 110, "sideways", size=17, fill=GREEN, anchor="start")}</g>'
           f'<g data-p="pull"><path d="M440 200H390" stroke="{RED}" stroke-width="6"/><path d="M404 188L384 200L404 212Z" fill="{RED}"/>{label(420, 240, "gravity", size=17, fill=RED)}</g>')
    return svg(620, 400, out)


ORBIT = [{"transform": "rotate(0deg)"}, {"transform": "rotate(-360deg)"}]


def weight_bars():
    """parts b1–b4 (Moon 16 N, Mars 37 N, Earth 98 N, Jupiter 231 N: GROWX), v1–v4, mass (10 kg everywhere)"""
    out = ""
    for i, (n, v, c) in enumerate((("Moon", 16, "#D9D9D9"), ("Mars", 37, "#D9734E"), ("Earth", 98, "#4A90E2"), ("Jupiter", 231, "#E0B77A"))):
        y = 30 + i * 74; w = v * 2.0
        out += (f'{label(120, y + 36, n, size=21, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="135" y="{y + 8}" width="{w}" height="44" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(147 + w, y + 38, f"{v} N", size=19, anchor="start")}</g>')
    out += f'<g data-p="mass">{label(330, 330, "mass: 10 kg on every world", size=20, fill=GREEN)}</g>'
    return svg(680, 350, out)


def skydiver():
    """parts chute (parachute: SHOW), g (gravity arrow), air (air resistance arrow: small), air2 (big)"""
    out = (f'<g data-p="chute"><path d="M120 120C120 40 360 40 360 120Z" fill="{RED}" {SW3}/><path d="M120 120L240 240M360 120L240 240M200 120L240 240M280 120L240 240" stroke="{INK}" stroke-width="2"/></g>'
           f'<circle cx="240" cy="250" r="14" fill="#F2C9A0" {SW3}/><path d="M240 264V310M240 280L210 300M240 280L270 300M240 310L220 350M240 310L260 350" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
           f'<g data-p="g"><path d="M300 260V360" stroke="{GREY}" stroke-width="7"/><path d="M288 346L300 366L312 346Z" fill="{GREY}"/>{label(316, 330, "gravity", size=17, fill=GREY, anchor="start")}</g>'
           f'<g data-p="air"><path d="M180 330V290" stroke="{BLUE}" stroke-width="7"/><path d="M168 300L180 280L192 300Z" fill="{BLUE}"/>{label(166, 300, "air", size=17, fill=BLUE, anchor="end")}</g>'
           f'<g data-p="air2"><path d="M180 360V250" stroke="{BLUE}" stroke-width="7"/><path d="M168 262L180 242L192 262Z" fill="{BLUE}"/>{label(166, 270, "air resistance", size=17, fill=BLUE, anchor="end")}</g>')
    return svg(440, 380, out)


def paper_drop():
    """parts flat (flat sheet: DROP_SLOW), ball (crumpled ball: DROP_FAST), floor"""
    out = (f'<g data-p="flat"><path d="M80 30H260L250 44H90Z" fill="#fff" {SW3}/></g>'
           f'<g data-p="ball"><path d="M420 20C440 10 470 18 468 40C472 62 440 68 424 58C404 52 404 28 420 20Z" fill="#fff" {SW3}/><path d="M424 30l20 10M434 54l18-14" stroke="{GREY}" stroke-width="2"/></g>'
           f'<path d="M20 380H600" stroke="{BROWN}" stroke-width="6"/>{label(170, 410, "flat sheet", size=19)}{label(440, 410, "crumpled ball", size=19)}')
    return svg(620, 420, out)


LIBRARY.update({"friction_block": friction_block, "force_pairs": force_pairs, "spring_meter": spring_meter, "moon_orbit": moon_orbit, "weight_bars": weight_bars, "skydiver": skydiver, "paper_drop": paper_drop})


# ---------------------------------------------------------------- Unit 11: energy
def stores():
    """parts e1–e6: kinetic (truck), gravitational (book on a shelf), chemical (battery), elastic (trampoline), nuclear (nucleus), thermal (geyser)"""
    truck = (f'<rect x="20" y="60" width="78" height="48" fill="{BLUE}" {SW3}/><path d="M98 76H120L134 94V108H98Z" fill="{YEL}" {SW3}/>'
             f'<circle cx="44" cy="114" r="12" fill="{INK}"/><circle cx="114" cy="114" r="12" fill="{INK}"/><path d="M4 70H14M0 86H12M4 102H14" stroke="{GREY}" stroke-width="4"/>')
    book = (f'<path d="M20 50H130" stroke="{BROWN}" stroke-width="8"/><rect x="56" y="22" width="40" height="26" fill="{RED}" {SW3}/>'
            f'<path d="M76 62V126" stroke="{GREY}" stroke-width="4" stroke-dasharray="6 5"/><path d="M20 134H130" stroke="{INK}" stroke-width="4"/>')
    batt = (f'<rect x="30" y="50" width="84" height="46" rx="6" fill="{GREEN}" {SW3}/><rect x="114" y="62" width="10" height="22" fill="{GREY}" {SW3}/>'
            f'{label(72, 81, "+ –", size=20, fill="#fff")}')
    tramp = (f'<path d="M20 100Q75 128 130 100" fill="none" stroke="{INK}" stroke-width="6"/><path d="M28 104V134M122 104V134" stroke="{INK}" stroke-width="5"/>'
             f'<circle cx="75" cy="46" r="12" fill="#F2C9A0" {SW3}/><path d="M75 58V86M75 66L58 56M75 66L92 56M75 86L64 108M75 86L86 108" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>')
    nuc = "".join(f'<circle cx="{75 + dx}" cy="{75 + dy}" r="13" fill="{c}" {SW3}/>' for dx, dy, c in ((-12, -10, RED), (12, -10, GREY), (0, 8, RED), (-14, 14, GREY), (14, 14, RED), (0, -22, GREY)))
    nuc += f'<ellipse cx="75" cy="75" rx="62" ry="22" fill="none" stroke="{BLUE}" stroke-width="3"/>'
    geyser = (f'<path d="M30 130Q75 110 120 130Z" fill="{BROWN}" {SW3}/><path d="M66 122C60 90 70 60 62 30M84 122C90 90 80 60 88 30" fill="none" stroke="#9DC3F2" stroke-width="10" stroke-linecap="round"/>'
              f'<path d="M50 34C56 16 70 14 76 24C84 10 100 16 100 32" fill="none" stroke="{GREY}" stroke-width="4"/>')
    names = (("kinetic", truck), ("gravitational", book), ("chemical", batt), ("elastic", tramp), ("nuclear", nuc), ("thermal", geyser))
    out = "".join(_tile(10 + (i % 3) * 200, 10 + (i // 3) * 210, f"e{i + 1}", f'<g transform="translate({35 + (i % 3) * 200} {10 + (i // 3) * 210})">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate(names))
    return svg(620, 420, out)


def food_kj():
    """parts b1–b3 (apple 327, rice 536, chocolate bar 1000 kJ: GROWX), v1–v3"""
    out = ""
    for i, (n, v, c) in enumerate((("large apple", 327, RED), ("bowl of rice", 536, "#F3E9D2"), ("chocolate bar", 1000, BROWN))):
        y = 30 + i * 90; w = v * 0.36
        out += (f'{label(170, y + 38, n, size=20, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="185" y="{y + 10}" width="{w}" height="44" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(197 + w, y + 40, f"{v} kJ", size=20, anchor="start")}</g>')
    return svg(680, 300, out)


def bounce_graph():
    """parts ln (bounce = 70% of drop: DRAW), p (prediction at 250 cm)"""
    pts = [(x, 0.7 * x) for x in (0, 50, 100, 150, 200)]
    return dtg(250, 200, 50, 50, "drop height (cm)", "bounce height (cm)", [("ln", pts, BLUE), ("ex", [(200, 140), (250, 175)], GREY)],
               marks=[("p", 250, 175, "175?")])


def ball_bounce():
    """parts ball (BOUNCE: falls 1 m, rises to 70 cm), top (1 m line), back (70 cm line), sh (heat and sound at the floor)"""
    out = (f'<path d="M40 360H460" stroke="{BROWN}" stroke-width="8"/>'
           f'<g data-p="top"><path d="M140 40H360" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 6"/>{label(370, 46, "1 m", size=20, anchor="start")}</g>'
           f'<g data-p="back"><path d="M140 136H360" stroke="{RED}" stroke-width="3" stroke-dasharray="8 6"/>{label(370, 142, "70 cm", size=20, fill=RED, anchor="start")}</g>'
           f'<g data-p="sh">{label(96, 340, "heat", size=17, fill=RED, anchor="end")}{label(404, 340, "sound", size=17, fill=ORANGE, anchor="start")}'
           f'<path d="M110 330l60 14M390 330l-60 14" stroke="{GREY}" stroke-width="3"/></g>'
           f'<g data-p="ball"><circle cx="250" cy="40" r="22" fill="{ORANGE}" {SW3}/></g>')
    return svg(500, 380, out)


BOUNCE = [{"transform": "translateY(0)", "easing": "ease-in", "offset": 0}, {"transform": "translateY(298px)", "easing": "ease-out", "offset": 0.45},
          {"transform": "translateY(96px)", "easing": "ease-in", "offset": 0.8}, {"transform": "translateY(96px)", "offset": 1}]


def _blade(cx, cy, a, r, w, c):
    """a blade as a computed triangle (no transform: renderers set fill-box)"""
    import math
    P = lambda d, rr: (cx + rr * math.sin(math.radians(a + d)), cy - rr * math.cos(math.radians(a + d)))
    (x1, y1), (x2, y2), (x3, y3) = P(-w, r * 0.35), P(0, r), P(w, r * 0.35)
    return f'<path d="M{cx} {cy}L{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}L{x3:.1f} {y3:.1f}Z" fill="{c}" {SW3}/>'


def transfers():
    """parts t1–t4: mechanical (lifting a box), electrical (fan), heating (pan on a flame), waves (Sun to a leaf)"""
    lift = (f'<rect x="50" y="20" width="50" height="40" fill="{BROWN}" {SW3}/><path d="M75 120V70" stroke="{GREEN}" stroke-width="6"/><path d="M63 82L75 64L87 82Z" fill="{GREEN}"/>'
            f'<path d="M20 134H130" stroke="{INK}" stroke-width="4"/>')
    fan = (f'<circle cx="75" cy="60" r="10" fill="{INK}"/>' + "".join(_blade(75, 60, a, 46, 12, "#9DC3F2") for a in (0, 120, 240))
           + f'<path d="M75 70V126M50 130H100" stroke="{INK}" stroke-width="5"/>')
    pan = (f'<path d="M30 70H120V96Q120 106 110 106H40Q30 106 30 96Z" fill="{GREY}" {SW3}/><path d="M120 76H146" stroke="{INK}" stroke-width="6"/>'
           f'<path d="M50 136C48 120 60 116 60 108C68 120 74 112 76 104C84 118 98 120 96 136Z" fill="{ORANGE}" {SW3}/><path d="M50 60C46 48 56 42 52 30M76 60C72 48 82 42 78 30" fill="none" stroke="{GREY}" stroke-width="3"/>')
    sun = (f'<circle cx="36" cy="36" r="22" fill="{YEL}" {SW3}/><path d="M56 56L96 92M48 64L84 104" stroke="{YEL}" stroke-width="4" stroke-dasharray="8 6"/>'
           f'<path d="M92 126C86 100 110 86 136 92C134 118 116 130 92 126Z" fill="{GREEN}" {SW3}/>')
    out = "".join(_tile(10 + i * 210, 10, f"t{i + 1}", f'<g transform="translate({40 + i * 210} 10)">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate((("mechanical", lift), ("electrical", fan), ("heating", pan), ("waves", sun))))
    return svg(850, 210, out)


def rocket_flow():
    """parts s1 (chemical: fuel), a1, s2 (kinetic), a2, s3 (gravitational), w (wasted: heat, light, sound)"""
    box = lambda x, y, t, c, p: f'<g data-p="{p}"><rect x="{x}" y="{y}" width="200" height="70" rx="12" fill="{c}" {SW3}/>{label(x + 100, y + 44, t, size=20)}</g>'
    arr = lambda p, x1, y1, x2, y2: f'<g data-p="{p}"><path d="M{x1} {y1}L{x2} {y2}" stroke="{INK}" stroke-width="5"/><path d="M{x2 + 4} {y2}l-16 -10v20Z" fill="{INK}"/></g>'
    out = (box(10, 40, "chemical (fuel)", "#FCE9A6", "s1") + arr("a1", 214, 75, 276, 75) + box(280, 40, "kinetic", "#CFE3FF", "s2")
           + arr("a2", 484, 75, 546, 75) + box(550, 40, "gravitational", "#D6F0DC", "s3")
           + f'<g data-p="w"><path d="M110 112V190H330" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="10 7"/>{label(340, 197, "heat, light, sound to the surroundings", size=19, fill=RED, anchor="start")}</g>')
    return svg(770, 230, out)


def lamp_eff(vals=(15, 80, 90), legend=("light", "heat")):
    """parts l1–l3 (tungsten, fluorescent, LED: light vs heat stacked bars: GROWX), v1–v3"""
    out = ""
    for i, (n, p) in enumerate(zip(("tungsten", "fluorescent", "LED"), vals)):
        y = 40 + i * 90
        out += (f'{label(150, y + 36, n, size=20, anchor="end")}<g data-p="l{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 8}" width="{p * 4.4}" height="44" fill="{YEL}" {SW3}/>'
                f'<rect x="{165 + p * 4.4}" y="{y + 8}" width="{(100 - p) * 4.4}" height="44" fill="#F5A3A3" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(175 if p > 9 else 169, y + 38, f"{p}%", size=19 if p > 9 else 17, anchor="start")}</g>')
    x = 165
    for t, fill in zip(legend, (YEL, "#F5A3A3")): out += f'{label(x, 22, t, size=18, anchor="start")}<rect x="{x + 10 * len(t) + 10}" y="8" width="18" height="18" fill="{fill}" {SW3}/>'; x += 10 * len(t) + 55
    return svg(640, 320, out)


def lamp_watts():
    """parts b1–b4 (tungsten 60 W, halogen 42 W, CFL 14 W, LED 9 W: GROWX), v1–v4, same (same light from each)"""
    out = ""
    for i, (n, v) in enumerate((("tungsten", 60), ("halogen", 42), ("fluorescent", 14), ("LED", 9))):
        y = 20 + i * 72; w = v * 6.5
        out += (f'{label(150, y + 34, n, size=20, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 8}" width="{w}" height="40" rx="6" fill="{ORANGE if i == 0 else GREEN if i == 3 else GREY}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(177 + w, y + 36, f"{v} W", size=19, anchor="start")}</g>')
    out += f'<g data-p="same">{label(320, 330, "each gives about the same light", size=19, fill=BLUE)}</g>'
    return svg(640, 350, out)


def echo_bat():
    """parts call (outgoing arcs: SHOW), back (returning arcs), moth"""
    bat = f'<path d="M60 200L20 170L40 200L10 210L60 214L80 230L100 214L150 210L120 200L140 170L100 200Q80 186 60 200Z" fill="{INK}"/>'
    out = (bat + f'<g data-p="moth"><ellipse cx="520" cy="206" rx="22" ry="12" fill="{BROWN}" {SW3}/><path d="M504 196L486 170L520 192M536 196L556 170L522 192" fill="#E7B46A" {SW3}/></g>'
           f'<g data-p="call">' + "".join(f'<path d="M{170 + k * 60} {170}Q{190 + k * 60} 206 {170 + k * 60} 242" fill="none" stroke="{ORANGE}" stroke-width="4"/>' for k in range(5)) + '</g>'
           f'<g data-p="back">' + "".join(f'<path d="M{470 - k * 60} {150}Q{450 - k * 60} 206 {470 - k * 60} 262" fill="none" stroke="{BLUE}" stroke-width="3" stroke-dasharray="8 6"/>' for k in range(4)) + '</g>'
           f'{label(80, 270, "bat", size=19)}{label(520, 250, "moth", size=19)}')
    return svg(600, 300, out)


def hearing_bars():
    """parts b1 (humans 20 kHz), b2 (bats 90 kHz: GROWX), v1, v2"""
    out = ""
    for i, (n, v, c) in enumerate((("humans", 20, BLUE), ("bats", 90, INK))):
        y = 30 + i * 90; w = v * 5
        out += (f'{label(120, y + 38, n, size=21, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="135" y="{y + 10}" width="{w}" height="44" rx="6" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(147 + w, y + 40, f"up to {v} kHz", size=19, anchor="start")}</g>')
    return svg(720, 220, out)


def renewables():
    """parts r1–r4: solar panel (light), wind turbine (kinetic), dam (gravitational), tidal (moving sea water)"""
    solar = (f'<circle cx="122" cy="26" r="16" fill="{YEL}" {SW3}/><path d="M20 110L50 50H120L90 110Z" fill="#2D6FB7" {SW3}/>'
             f'<path d="M37 80H107M60 50L44 110M85 50L67 110" stroke="#9DC3F2" stroke-width="2"/><path d="M70 110V136" stroke="{INK}" stroke-width="5"/>')
    wind = (f'<path d="M75 60V136" stroke="{INK}" stroke-width="6"/><circle cx="75" cy="60" r="7" fill="{INK}"/>'
            + "".join(_blade(75, 60, a, 50, 9, "#fff") for a in (0, 120, 240)))
    dam = (f'<path d="M10 50H70V136H10Z" fill="#9DC3F2"/><path d="M70 30L96 30L110 136H70Z" fill="{GREY}" {SW3}/>'
           f'<path d="M110 120H140" stroke="#9DC3F2" stroke-width="10"/><path d="M76 110H120" stroke="{INK}" stroke-width="3"/>')
    tide = (f'<path d="M10 90C30 78 50 102 70 90C90 78 110 102 130 90V136H10Z" fill="#9DC3F2" {SW3}/><rect x="60" y="100" width="30" height="30" fill="{GREY}" {SW3}/>'
            f'<circle cx="75" cy="115" r="8" fill="{INK}"/><circle cx="118" cy="30" r="14" fill="#D9D9D9" {SW3}/>')
    out = "".join(_tile(10 + i * 210, 10, f"r{i + 1}", f'<g transform="translate({35 + i * 210} 10)">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate((("solar", solar), ("wind", wind), ("hydropower", dam), ("tidal", tide))))
    return svg(850, 210, out)


LIBRARY.update({"stores": stores, "food_kj": food_kj, "bounce_graph": bounce_graph, "ball_bounce": ball_bounce, "transfers": transfers, "rocket_flow": rocket_flow,
                "lamp_eff": lamp_eff, "lamp_watts": lamp_watts, "echo_bat": echo_bat, "hearing_bars": hearing_bars, "renewables": renewables})


# ---------------------------------------------------------------- Unit 12: electricity
def _amm(x, y, part, val=None, side=False):
    return (f'<g data-p="{part}"><circle cx="{x}" cy="{y}" r="22" fill="#fff" {SW3}/>{label(x, y + 8, "A", size=22)}'
            + ((f'{label(x - 32, y + 7, val, size=18, fill=RED, anchor="end")}' if side else f'{label(x, y - 32, val, size=18, fill=RED)}') if val else "") + '</g>')


def _bulb(x, y, part):
    """a picture lamp (not a symbol): glass, filament, glow part"""
    return (f'<g data-p="{part}"><circle cx="{x}" cy="{y}" r="44" fill="{YEL}" opacity=".5"/></g>'
            f'<circle cx="{x}" cy="{y}" r="26" fill="#FFFDF0" {SW3}/><path d="M{x - 10} {y + 6}l5 -10l5 10l5 -10l5 10" fill="none" stroke="{ORANGE}" stroke-width="3"/>'
            f'<rect x="{x - 12}" y="{y + 24}" width="24" height="16" fill="{GREY}" {SW3}/>')


def free_electrons():
    """parts e (the free electrons: ESLIDE to the right), ions"""
    ions = "".join(f'<circle cx="{60 + c * 80}" cy="{50 + r * 70}" r="22" fill="#C9CFD8" {SW3}/>{label(60 + c * 80, 58 + r * 70, "+", size=22)}' for r in range(4) for c in range(7))
    e = "".join(f'<circle cx="{100 + ((k * 3) % 6) * 80 + (r % 2) * 20}" cy="{85 + r * 70}" r="8" fill="{BLUE}"/>' for r in range(3) for k in range(6))
    return svg(600, 310, f'<rect x="10" y="10" width="580" height="290" rx="14" fill="#F1F3F6" {SW3}/><g data-p="ions">{ions}</g><g data-p="e">{e}</g>')


ESLIDE = [{"transform": "translateX(-20px)"}, {"transform": "translateX(20px)"}]


def gap_test():
    """parts glow (lamp lit), dim (lamp dimly lit), m1–m4 (coin, ruler, graphite, eraser: one at a time in the gap)"""
    out = (f'<path d="M60 60H520V230H340M240 230H60Z" fill="none" stroke="{INK}" stroke-width="5"/>'
           f'<rect x="56" y="120" width="10" height="60" fill="{INK}"/><rect x="72" y="105" width="8" height="90" fill="{INK}"/>'
           f'<circle cx="240" cy="230" r="8" fill="{INK}"/><circle cx="340" cy="230" r="8" fill="{INK}"/>'
           + _bulb(380, 60, "glow").replace(f'opacity=".5"', 'opacity=".5"') + f'<g data-p="dim"><circle cx="380" cy="60" r="34" fill="{YEL}" opacity=".22"/></g>'
           f'<g data-p="m1"><circle cx="290" cy="230" r="34" fill="#B8BEC8" {SW3}/>{label(290, 300, "steel coin", size=19)}</g>'
           f'<g data-p="m2"><rect x="236" y="216" width="108" height="28" rx="4" fill="#7FC8F8" {SW3}/>{label(290, 300, "plastic ruler", size=19)}</g>'
           f'<g data-p="m3"><rect x="236" y="220" width="108" height="20" rx="4" fill="#3A3F47" {SW3}/>{label(290, 300, "graphite", size=19)}</g>'
           f'<g data-p="m4"><rect x="250" y="210" width="80" height="40" rx="8" fill="#F5A3A3" {SW3}/>{label(290, 300, "rubber eraser", size=19)}</g>')
    return svg(580, 320, out)


def results4():
    """parts r1–r4: coin lights, graphite dim, ruler off, eraser off (a table row each: SHOW)"""
    out = ""
    for i, (n, r, c) in enumerate((("steel coin", "lights", GREEN), ("graphite", "dim", ORANGE), ("plastic ruler", "off", RED), ("rubber eraser", "off", RED))):
        y = 20 + i * 64
        out += f'<g data-p="r{i + 1}"><rect x="10" y="{y}" width="420" height="52" rx="10" fill="#fff" {SW3}/>{label(30, y + 34, n, size=20, anchor="start")}{label(410, y + 34, r, size=20, fill=c, anchor="end")}</g>'
    return svg(440, 280, out)


def safety4():
    """parts s1–s4: copper wire inside, plastic coat, rubber gloves, glass insulator on a pylon"""
    wire = f'<path d="M10 80H140" stroke="{METAL["Cu"]}" stroke-width="14" stroke-linecap="round"/><path d="M10 80H60" stroke="{RED}" stroke-width="30"/>'
    plug = (f'<rect x="40" y="40" width="70" height="60" rx="10" fill="#fff" {SW3}/><path d="M58 100V126M92 100V126" stroke="{GREY}" stroke-width="8"/>'
            f'<path d="M75 40V10" stroke="{INK}" stroke-width="12"/>')
    glove = f'<path d="M45 130V70L40 34Q46 26 52 34L56 62L58 24Q64 16 70 24L72 60L76 22Q82 14 88 22L88 62L94 34Q100 26 106 34L104 90Q100 130 80 130Z" fill="{YEL}" {SW3}/>'
    pylon = (f'<path d="M50 130L75 20L100 130M58 96H92M64 64H86" fill="none" stroke="{GREY}" stroke-width="5"/>'
             + "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="5" fill="#9DC3F2" {SW3}/>' for x, y in ((30, 46), (30, 56), (30, 66), (120, 46), (120, 56), (120, 66)))
             + f'<path d="M30 40H120" stroke="{GREY}" stroke-width="4"/>')
    out = "".join(_tile(10 + i * 210, 10, f"s{i + 1}", f'<g transform="translate({35 + i * 210} 10)">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate((("copper wire", wire), ("plastic plug", plug), ("rubber gloves", glove), ("glass insulators", pylon))))
    return svg(850, 210, out)


def open_closed():
    """parts gc (closed circuit glow), sw (open switch lever), lab1 lab2"""
    def loop(x0, closed):
        sw = (f'<path d="M{x0 + 140} 230L{x0 + 200} 230" stroke="{INK}" stroke-width="5"/>' if closed else f'<path data-p="sw" d="M{x0 + 140} 230L{x0 + 194} 196" stroke="{INK}" stroke-width="5"/>')
        return (f'<path d="M{x0 + 30} 60H{x0 + 330}V230H{x0 + 200}M{x0 + 140} 230H{x0 + 30}Z" fill="none" stroke="{INK}" stroke-width="5"/>'
                f'<circle cx="{x0 + 140}" cy="230" r="6" fill="{INK}"/><circle cx="{x0 + 200}" cy="230" r="6" fill="{INK}"/>{sw}'
                + cell_sym(x0 + 30, 145) + (lamp(x0 + 180, 60, "gc") if closed else lamp(x0 + 180, 60, "go").replace('opacity=".55"', 'opacity="0"')))
    out = loop(0, True) + loop(380, False) + f'<g data-p="lab1">{label(180, 290, "closed: lamp on", size=20, fill=GREEN)}</g><g data-p="lab2">{label(560, 290, "open: lamp off", size=20, fill=RED)}</g>'
    return svg(740, 310, out)


def switch4():
    """parts w1–w4: torch (slide), doorbell (push), fridge (door), traffic lights (timer)"""
    torch = f'<path d="M20 60H100L130 44V116L100 100H20Z" fill="{GREY}" {SW3}/><rect x="44" y="52" width="26" height="10" rx="4" fill="{ORANGE}" {SW3}/>'
    bell = f'<rect x="45" y="30" width="60" height="90" rx="12" fill="#fff" {SW3}/><circle cx="75" cy="75" r="18" fill="{YEL}" {SW3}/>'
    fridge = (f'<rect x="35" y="14" width="80" height="120" rx="8" fill="#F1F3F6" {SW3}/><path d="M35 58H115M45 30V46M45 70V100" stroke="{INK}" stroke-width="4"/>'
              f'<circle cx="104" cy="66" r="5" fill="{YEL}" {SW3}/>')
    traffic = f'<rect x="52" y="10" width="46" height="120" rx="10" fill="{INK}"/>' + "".join(f'<circle cx="75" cy="{32 + k * 38}" r="13" fill="{c}"/>' for k, c in enumerate((RED, YEL, GREEN)))
    out = "".join(_tile(10 + i * 210, 10, f"w{i + 1}", f'<g transform="translate({35 + i * 210} 10)">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate((("torch", torch), ("doorbell", bell), ("fridge door", fridge), ("traffic lights", traffic))))
    return svg(850, 210, out)


def symbols8():
    """parts y1–y8: cell, battery, lamp, open switch, closed switch, ammeter, buzzer, wire; tpos (+ and – on the cell)"""
    W = lambda a, b: f'<path d="M{a} 70H{b}" stroke="{INK}" stroke-width="4"/>'
    cell = W(10, 66) + W(84, 140) + f'<path d="M68 40V100" stroke="{INK}" stroke-width="4"/><path d="M82 54V86" stroke="{INK}" stroke-width="9"/>'
    batt = W(10, 46) + W(104, 140) + f'<path d="M48 40V100M76 40V100" stroke="{INK}" stroke-width="4"/><path d="M62 54V86M90 54V86" stroke="{INK}" stroke-width="9"/><path d="M92 70H102" stroke="{INK}" stroke-width="3" stroke-dasharray="3 3"/>'
    lmp = W(10, 50) + W(100, 140) + f'<circle cx="75" cy="70" r="24" fill="#fff" {SW3}/><path d="M58 53L92 87M92 53L58 87" stroke="{INK}" stroke-width="3"/>'
    sw_o = W(10, 50) + W(100, 140) + f'<circle cx="50" cy="70" r="5" fill="{INK}"/><circle cx="100" cy="70" r="5" fill="{INK}"/><path d="M50 70L94 42" stroke="{INK}" stroke-width="4"/>'
    sw_c = W(10, 140) + f'<circle cx="50" cy="70" r="5" fill="{INK}"/><circle cx="100" cy="70" r="5" fill="{INK}"/>'
    amm = W(10, 50) + W(100, 140) + f'<circle cx="75" cy="70" r="24" fill="#fff" {SW3}/>{label(75, 78, "A", size=22)}'
    buzz = W(10, 50) + W(100, 140) + f'<path d="M50 70V40H100V70" fill="none" stroke="{INK}" stroke-width="4"/><path d="M50 40A25 25 0 0 1 100 40Z" fill="{INK}"/>'
    wire = W(10, 140)
    tiles = (("cell", cell), ("battery", batt), ("lamp", lmp), ("open switch", sw_o), ("closed switch", sw_c), ("ammeter", amm), ("buzzer", buzz), ("wire", wire))
    out = "".join(_tile(10 + (i % 4) * 210, 10 + (i // 4) * 210, f"y{i + 1}", f'<g transform="translate({35 + (i % 4) * 210} {10 + (i // 4) * 210})">{b}</g>', n, w=200)
                  for i, (n, b) in enumerate(tiles))
    out += f'<g data-p="tpos">{label(96, 48, "+", size=24, fill=RED)}{label(127, 48, "–", size=24, fill=BLUE)}</g>'
    return svg(850, 420, out)


def doorbell():
    """parts sw (closed switch: SHOW), q (a question mark where the switch goes)"""
    out = (f'<path d="M80 60H560V300H380M260 300H80Z" fill="none" stroke="{INK}" stroke-width="5"/>' + cell_sym(80, 180)
           + f'<rect x="290" y="40" width="60" height="40" fill="#FFFDF6"/><path d="M290 60V30H350V60" fill="none" stroke="{INK}" stroke-width="5"/><path d="M290 30A30 30 0 0 1 350 30Z" fill="{INK}"/>{label(320, 110, "buzzer", size=18)}'
           f'<circle cx="260" cy="300" r="6" fill="{INK}"/><circle cx="380" cy="300" r="6" fill="{INK}"/>'
           f'<g data-p="q">{label(320, 290, "?", size=40, fill=RED)}</g><g data-p="sw"><path d="M260 300H380" stroke="{INK}" stroke-width="5"/>{label(320, 340, "closed switch", size=18, fill=GREEN)}</g>')
    return svg(640, 360, out)


def ammeters3():
    """parts a1–a3 (three ammeters, each with its 0.30 A reading: SHOW), cur (current path: FLOW)"""
    # the wire stops at each ammeter, so no line runs under its letter
    out = (f'<path d="M148 80H80V300H560V212M560 168V80H372M328 80H192" fill="none" stroke="{INK}" stroke-width="5"/><path data-p="cur" d="M80 300V80H560V300H80" fill="none" stroke="none"/>'
           + cell_sym(80, 190) + lamp(260, 80, "g1") + lamp(440, 80, "g2")
           + "".join(_amm(x, y, p, "0.30 A", p == "a3") for p, x, y in (("a1", 170, 80), ("a2", 350, 80), ("a3", 560, 190))))
    return svg(640, 340, out)


def current_dir():
    """parts conv (conventional current arrows + to –), elec (electron arrows – to +)"""
    arr = lambda x, y, d, c: f'<path d="M{x} {y}h{36 * d}" stroke="{c}" stroke-width="5"/><path d="M{x + 40 * d} {y}l{-14 * d} -10v20Z" fill="{c}"/>'
    out = (f'<path d="M80 80H560V300H80Z" fill="none" stroke="{INK}" stroke-width="5"/>' + cell_sym(80, 190) + lamp(320, 80, "g")
           + f'{label(58, 160, "+", size=24, fill=RED, anchor="end")}{label(108, 160, "–", size=24, fill=BLUE, anchor="start")}'
           f'<g data-p="conv">{arr(150, 50, 1, RED)}{arr(420, 50, 1, RED)}{label(320, 30, "conventional current: + to –", size=18, fill=RED)}</g>'
           f'<g data-p="elec">{arr(200, 330, 1, BLUE)}{arr(450, 330, 1, BLUE)}{label(320, 368, "electrons: – to +", size=18, fill=BLUE)}</g>')
    return svg(640, 390, out)


def lamps_current():
    """parts b1–b3 (1, 2, 3 lamps: 0.40, 0.21, 0.14 A: GROWX), v1–v3"""
    out = ""
    for i, v in enumerate((0.40, 0.21, 0.14)):
        y = 30 + i * 84; w = v * 1000
        out += (f'{label(150, y + 36, f"{i + 1} lamp" + ("s" if i else ""), size=20, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 8}" width="{w}" height="44" rx="6" fill="{BLUE}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(177 + w, y + 38, f"{v:.2f} A", size=19, anchor="start")}</g>')
    return svg(660, 290, out)


# ---------------------------------------------------------------- 13.3: the air
def air_bar():
    """parts n (nitrogen 78%), o (oxygen 21%), x (other 1%): one bar split into parts, ln, lo, lx (labels)"""
    out = (f'<g data-p="n"><rect x="20" y="60" width="{78 * 7}" height="70" fill="{BLUE}" {SW3}/></g>'
           f'<g data-p="o"><rect x="{20 + 78 * 7}" y="60" width="{21 * 7}" height="70" fill="{GREEN}" {SW3}/></g>'
           f'<g data-p="x"><rect x="{20 + 99 * 7}" y="60" width="7" height="70" fill="{ORANGE}" {SW3}/></g>'
           f'<g data-p="ln">{label(20 + 39 * 7, 104, "nitrogen 78%", size=22, fill="#fff")}</g>'
           f'<g data-p="lo">{label(20 + 88.5 * 7, 104, "oxygen 21%", size=18, fill="#fff")}</g>'
           f'<g data-p="lx"><path d="M{23 + 99 * 7} 134V170" stroke="{ORANGE}" stroke-width="3"/>{label(23 + 99 * 7, 196, "1% carbon dioxide and other gases", size=18, fill=ORANGE, anchor="end")}</g>')
    return svg(740, 210, out)


LIBRARY.update({"free_electrons": free_electrons, "gap_test": gap_test, "results4": results4, "safety4": safety4, "open_closed": open_closed, "switch4": switch4,
                "symbols8": symbols8, "doorbell": doorbell, "ammeters3": ammeters3, "current_dir": current_dir, "lamps_current": lamps_current, "air_bar": air_bar})


# ---------------------------------------------------------------- Units 6–7: materials, their structure and properties
def syringes3():
    """parts pa (air plunger: PUSH_IN), la, lw, ls (labels)"""
    def syr(y, fill, name, p, inner):
        return (f'<rect x="120" y="{y}" width="320" height="50" fill="#F4FAFD" {SW3}/>{inner}<rect x="100" y="{y + 18}" width="20" height="14" fill="{INK}"/>'
                + (f'<g data-p="{p}">' if p else "<g>") + f'<rect x="436" y="{y + 4}" width="12" height="42" fill="{GREY}"/><path d="M448 {y + 25}H560" stroke="{GREY}" stroke-width="8"/></g>'
                + label(590, y + 32, name, size=19, anchor="start"))
    air = "".join(f'<circle cx="{150 + k * 40}" cy="{58 + (k % 2) * 16}" r="6" fill="{BLUE}"/>' for k in range(7))
    water = f'<rect x="122" y="122" width="316" height="46" fill="#9DC3F2"/>'
    sand = "".join(f'<circle cx="{130 + k * 10}" cy="{205 + (k % 4) * 10}" r="5" fill="#D8B26E"/>' for k in range(31))
    return svg(720, 270, syr(40, "", "air", "pa", air) + syr(120, "", "water", None, water) + syr(200, "", "packed sand", None, sand))


PUSH_IN = [{"transform": "translateX(0)"}, {"transform": "translateX(-200px)"}]


def state_cycle():
    """parts a1 (melting), a2 (freezing), a3 (evaporating/boiling), a4 (condensing)"""
    box = lambda x, name, c: f'<rect x="{x}" y="120" width="160" height="80" rx="14" fill="{c}" {SW3}/>{label(x + 80, 168, name, size=21)}'
    arc = lambda p, d, t, tx, ty: f'<g data-p="{p}"><path d="{d}" fill="none" stroke="{INK}" stroke-width="4"/>{label(tx, ty, t, size=17)}</g>'
    out = (box(20, "solid", "#CFE3FF") + box(280, "liquid", "#9DC3F2") + box(540, "gas", "#EAF6FB")
           + arc("a1", "M180 140Q230 90 280 140", "melting", 230, 90) + arc("a2", "M280 180Q230 230 180 180", "freezing", 230, 248)
           + arc("a3", "M440 140Q490 90 540 140", "evaporating", 490, 90) + arc("a4", "M540 180Q490 230 440 180", "condensing", 490, 248))
    return svg(720, 270, out)


def cold_can():
    """parts drops (water droplets: SHOW), vap (water vapour in the air)"""
    out = (f'<rect x="250" y="60" width="140" height="230" rx="18" fill="#C9CFD8" {SW3}/><rect x="250" y="120" width="140" height="80" fill="{RED}"/>'
           f'<path d="M150 290H500" {SW3}/><g data-p="vap">' + "".join(f'<circle cx="{60 + (k * 53) % 520}" cy="{40 + (k * 37) % 220}" r="4" fill="{BLUE}" opacity=".5"/>' for k in range(16)) + '</g>'
           f'<g data-p="drops">' + "".join(f'<path d="M{262 + (k % 6) * 22} {80 + (k // 6) * 40}q-5 8 0 12q5 -4 0 -12z" fill="#5BA7D9"/>' for k in range(30)) + '</g>')
    return svg(640, 310, out)


def ice_curve():
    """parts ln (heating curve with flat parts at 0 °C and 100 °C: DRAW), m0, m100 (labels)"""
    pts = [(0, 0), (6, 0), (14, 100), (20, 100)]
    g = dtg(20, 120, 2, 20, "time (minutes)", "temperature (°C)", [("ln", pts, RED)])
    return g.replace("</svg>", f'<g data-p="m0">{label(190, 312, "melting: 0 °C", size=17, fill=BLUE)}</g><g data-p="m100">{label(520, 66, "boiling: 100 °C", size=17, fill=RED)}</g></svg>')


def element_cards():
    """parts t1–t4 (Cu, Al, O, He cards)"""
    card = lambda x, sym, name, c, p: f'<g data-p="{p}"><rect x="{x}" y="40" width="140" height="160" rx="12" fill="{c}" {SW3}/>{label(x + 70, 130, sym, size=56)}{label(x + 70, 180, name, size=17)}</g>'
    return svg(640, 230, card(10, "Cu", "copper", "#F2C9A0", "t1") + card(170, "Al", "aluminium", "#DDE3EA", "t2") + card(330, "O", "oxygen", "#CFEAF6", "t3") + card(490, "He", "helium", "#FFF2B3", "t4"))


def molecules4():
    """parts m1 (N₂), m2 (O₂), m3 (P₄), m4 (S₈)"""
    A = lambda x, y, c, t: f'<circle cx="{x}" cy="{y}" r="20" fill="{c}" {SW3}/>{label(x, y + 6, t, size=14, fill="#fff")}'
    m1 = A(60, 100, BLUE, "N") + A(96, 100, BLUE, "N") + label(78, 170, "N₂", size=20)
    m2 = A(200, 100, RED, "O") + A(236, 100, RED, "O") + label(218, 170, "O₂", size=20)
    m3 = A(340, 80, ORANGE, "P") + A(376, 80, ORANGE, "P") + A(340, 116, ORANGE, "P") + A(376, 116, ORANGE, "P") + label(358, 170, "P₄", size=20)
    import math
    m4 = "".join(A(530 + 44 * math.cos(k * math.pi / 4), 98 + 44 * math.sin(k * math.pi / 4), "#C9A800", "S") for k in range(8)) + label(530, 180, "S₈", size=20)
    return svg(640, 200, f'<g data-p="m1">{m1}</g><g data-p="m2">{m2}</g><g data-p="m3">{m3}</g><g data-p="m4">{m4}</g>')


def mp_bars():
    """parts b1–b6 (tungsten 3422, iron 1538, copper 1085, aluminium 660, sulfur 115, phosphorus 44 °C: GROWX), v1–v6"""
    out = ""
    for i, (n, v, c) in enumerate((("tungsten", 3422, GREY), ("iron", 1538, GREY), ("copper", 1085, GREY), ("aluminium", 660, GREY), ("sulfur", 115, YEL), ("phosphorus", 44, YEL))):
        y = 20 + i * 50; w = max(v * 0.12, 4)
        out += (f'{label(150, y + 30, n, size=19, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 10}" width="{w}" height="30" rx="5" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(177 + w, y + 32, f"{v} °C", size=17, anchor="start")}</g>')
    return svg(720, 330, out)


def ptable():
    """parts lm (metals on the left), ln (non-metals on the right), ca (calcium: group 2, period 4), gp (period and group arrows)"""
    rows = [(0, 17), (0, 1, 12, 13, 14, 15, 16, 17), (0, 1, 12, 13, 14, 15, 16, 17)] + [tuple(range(18))] * 3
    nonmetal = {(0, 0), (0, 17), (1, 13), (1, 14), (1, 15), (1, 16), (1, 17), (2, 14), (2, 15), (2, 16), (2, 17), (3, 16), (3, 17), (4, 17), (5, 17)}
    out = ""
    for r, cols in enumerate(rows):
        for c in cols:
            nm = (r, c) in nonmetal
            out += f'<rect x="{20 + c * 33}" y="{30 + r * 36}" width="31" height="34" fill="{"#FFE58A" if nm else "#B9CFF0"}" stroke="#fff" stroke-width="1"/>'
    out += (f'<g data-p="ca"><rect x="53" y="138" width="31" height="34" fill="{RED}" {SW3}/>{label(68, 161, "Ca", size=14, fill="#fff")}</g>'
            f'<g data-p="lm">{label(120, 280, "metals: left", size=19, fill=BLUE)}</g><g data-p="ln">{label(520, 280, "non-metals: right", size=19, fill=ORANGE)}</g>'
            f'<g data-p="gp"><path d="M20 22H600" stroke="{GREY}" stroke-width="3"/>{label(310, 16, "period: a row", size=15, fill=GREY)}</g>')
    return svg(640, 300, out)


def fe_s():
    """parts mix (grey and yellow powder), mag (magnet pulls iron), black (black iron sulfide after heating: SHOW)"""
    mix = "".join(f'<circle cx="{160 + (k * 29) % 220}" cy="{230 - (k * 17) % 60}" r="5" fill="{"#7A7A7A" if k % 2 else "#F2D21B"}"/>' for k in range(40))
    out = (f'<path d="M140 120V260C140 300 400 300 400 260V120" fill="#F4FAFD" {SW3}/><g data-p="mix">{mix}</g>'
           f'<g data-p="black"><path d="M146 200H394V260C394 292 146 292 146 260Z" fill="#2B2B2B"/></g>'
           f'<g data-p="mag"><path d="M480 60V150A50 50 0 0 0 580 150V60" fill="none" stroke="{RED}" stroke-width="22"/><path d="M480 60V90M580 60V90" stroke="#C9CFD8" stroke-width="22"/></g>')
    return svg(640, 310, out)


def kinds3():
    """parts k1 (element: one kind of atom), k2 (compound: different atoms joined), k3 (mixture: different particles, not joined)"""
    A = lambda x, y, c: f'<circle cx="{x}" cy="{y}" r="13" fill="{c}" {SW3}/>'
    el = "".join(A(50 + (k % 4) * 34, 90 + (k // 4) * 34, BLUE) for k in range(8))
    co = "".join(A(250 + (k % 2) * 80, 80 + (k // 2) * 50, RED) + A(272 + (k % 2) * 80, 80 + (k // 2) * 50, BLUE) for k in range(4))
    mx = "".join(A(450 + (k * 37) % 150, 80 + (k * 23) % 90, (RED, BLUE, GREEN)[k % 3]) for k in range(9))
    box = lambda x: f'<rect x="{x}" y="50" width="180" height="150" rx="10" fill="#fff" {SW3}/>'
    return svg(660, 250, f'<g data-p="k1">{box(20)}{el}{label(110, 232, "element", size=19)}</g><g data-p="k2">{box(230)}{co}{label(320, 232, "compound", size=19)}</g>'
                         f'<g data-p="k3">{box(440)}{mx}{label(530, 232, "mixture", size=19)}</g>')


def alloy_rows():
    """parts pure (same-sized atoms in rows), slide (top row slides: SLIDE_X), alloy (bigger atoms block the rows)"""
    A = lambda x, y, r, c: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SW3}/>'
    pure = "".join(A(40 + c * 34, 120 + r * 34, 16, "#C9CFD8") for r in (1, 2) for c in range(8))
    top = "".join(A(40 + c * 34, 120, 16, "#C9CFD8") for c in range(8))
    alloy = "".join(A(370 + c * 34, 120 + r * 34, 22 if (r, c) in ((0, 2), (1, 5), (2, 3)) else 16, ORANGE if (r, c) in ((0, 2), (1, 5), (2, 3)) else "#C9CFD8") for r in range(3) for c in range(8))
    return svg(660, 240, f'<g data-p="pure">{pure}<g data-p="slide">{top}</g>{label(160, 228, "pure metal", size=19)}</g><g data-p="alloy">{alloy}{label(490, 228, "alloy", size=19)}</g>')


def spoons3():
    """parts b1 (butter on steel: falls with DROP_BEAD), b2, b3 (butter on wood and plastic)"""
    out = (f'<rect x="60" y="200" width="520" height="110" rx="12" fill="#CFEAF6" {SW3}/>{label(320, 290, "hot water", size=18)}'
           f'<path d="M140 40V250" stroke="#8F99A8" stroke-width="12"/><path d="M320 40V250" stroke="{BROWN}" stroke-width="14"/><path d="M500 40V250" stroke="#E86A92" stroke-width="12"/>'
           + "".join(f'<g data-p="b{i}"><circle cx="{x}" cy="70" r="11" fill="#FFE58A" {SW3}/></g>' for i, x in ((1, 140), (2, 320), (3, 500)))
           + label(140, 350, "steel", size=18) + label(320, 350, "wood", size=18) + label(500, 350, "plastic", size=18))
    return svg(640, 370, out)


DROP_BEAD = [{"transform": "translateY(0)"}, {"transform": "translateY(130px)", "opacity": 0}]


def mohs():
    """parts m1–m4 (fingernail 2.5, glass 5.5, steel nail 6.5, drill bit 8.5)"""
    out = f'<rect x="40" y="90" width="560" height="30" rx="8" fill="#EEE" {SW3}/>' + "".join(f'<path d="M{40 + k * 56} 120v12" {SW3}/>{label(40 + k * 56, 156, k, size=16)}' for k in range(1, 11))
    out += label(96, 70, "talc", size=15, fill=GREY) + label(600, 70, "diamond", size=15, fill=GREY)
    for i, (n, v) in enumerate((("fingernail", 2.5), ("glass", 5.5), ("steel nail", 6.5), ("drill bit", 8.5)), 1):
        x = 40 + v * 56
        out += f'<g data-p="m{i}"><path d="M{x} 125V{190 + (i % 2) * 30}" stroke="{RED}" stroke-width="3"/>{label(x, 210 + (i % 2) * 30, f"{n} {v}", size=16, fill=RED)}</g>'
    return svg(660, 260, out)


def dens6():
    """parts b1–b6 (wood, ice, water, aluminium, iron, gold: GROWX), v1–v6, wl (water line)"""
    out = ""
    for i, (n, d, c) in enumerate((("wood", 0.9, "#C8A26B"), ("ice", 0.92, "#CFEAF6"), ("water", 1.0, "#4A90E2"), ("aluminium", 2.7, "#C9CFD8"), ("iron", 7.9, "#8F99A8"), ("gold", 19.3, "#E0B000"))):
        y = 20 + i * 50; w = d * 22
        out += (f'{label(150, y + 30, n, size=19, anchor="end")}<g data-p="b{i + 1}" data-o="0% 50%"><rect x="165" y="{y + 10}" width="{w}" height="30" rx="5" fill="{c}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(max(177 + w, 200), y + 32, f"{d:g}", size=17, anchor="start")}</g>')
    out += f'<g data-p="wl"><path d="M187 10V320" stroke="{BLUE}" stroke-width="3" stroke-dasharray="7 6"/></g>'
    return svg(660, 330, out)


def nails3():
    """parts rust (rust on nail A: SHOW), la, lb, lc (labels)"""
    def tube(x, water, oil, dry, name, p):
        o = f'<path d="M{x} 40V260C{x} 290 {x + 80} 290 {x + 80} 260V40" fill="#F4FAFD" {SW3}/>'
        if water: o += f'<path d="M{x + 2} 170V260C{x + 2} 286 {x + 78} 286 {x + 78} 260V170Z" fill="#9DC3F2"/>'
        if oil: o += f'<rect x="{x + 2}" y="150" width="76" height="20" fill="#F3E07A"/>'
        if dry: o += "".join(f'<circle cx="{x + 14 + k * 13}" cy="268" r="6" fill="#fff" {SW3}/>' for k in range(5))
        o += f'<path d="M{x + 40} 60V240" stroke="#8F99A8" stroke-width="7"/>'
        return o + f'<g data-p="{p}">{label(x + 40, 320, name, size=18)}</g>'
    out = tube(60, True, False, False, "A: air + water", "la") + tube(280, False, False, True, "B: dry air", "lb") + tube(500, True, True, False, "C: no air", "lc")
    out += f'<g data-p="rust"><path d="M100 120V240" stroke="#B5502A" stroke-width="9" stroke-dasharray="6 4"/></g>'
    return svg(660, 340, out)


def alloy_strength():
    """parts p1 a1 (aluminium, its alloy ×5), p2 a2 (copper, bronze), p3 a3 (iron, steel ×2): GROWX"""
    out = ""
    for i, (pn, pw, an, aw) in enumerate((("pure aluminium", 60, "aluminium alloy", 300), ("pure copper", 140, "bronze", 260), ("pure iron", 150, "steel", 300))):
        y = 20 + i * 100
        out += (f'{label(170, y + 28, pn, size=17, anchor="end")}<g data-p="p{i + 1}" data-o="0% 50%"><rect x="185" y="{y + 10}" width="{pw}" height="28" rx="5" fill="#C9CFD8" {SW3}/></g>'
                f'{label(170, y + 66, an, size=17, anchor="end")}<g data-p="a{i + 1}" data-o="0% 50%"><rect x="185" y="{y + 48}" width="{aw}" height="28" rx="5" fill="{ORANGE}" {SW3}/></g>')
    return svg(660, 320, out + label(185, 312, "approximate strength", size=15, fill=GREY, anchor="start"))


LIBRARY.update({"syringes3": syringes3, "state_cycle": state_cycle, "cold_can": cold_can, "ice_curve": ice_curve, "element_cards": element_cards, "molecules4": molecules4,
                "mp_bars": mp_bars, "ptable": ptable, "fe_s": fe_s, "kinds3": kinds3, "alloy_rows": alloy_rows, "spoons3": spoons3, "mohs": mohs, "dens6": dens6,
                "nails3": nails3, "alloy_strength": alloy_strength})


# ---------------------------------------------------------------- 1.2: how do we do science?
def enquiry_cycle():
    """parts s1–s6 (observation, question, hypothesis, prediction, investigation, conclusion) round a cycle, ar (cycle arrows)"""
    import math
    names = ("observation", "question", "hypothesis", "prediction", "investigation", "conclusion")
    # arrows sit in the gaps between boxes, so no line crosses a word
    out = '<g data-p="ar">' + "".join(
        f'<path transform="translate({330 + 150 * math.cos(b):.0f} {200 + 150 * math.sin(b):.0f}) rotate({math.degrees(b) + 90:.0f})" d="M-14 -9L4 0L-14 9" fill="none" stroke="{GREY}" stroke-width="4"/>'
        for b in (-math.pi / 2 + (i + 0.5) * math.pi / 3 for i in range(6))) + '</g>'
    for i, n in enumerate(names):
        a = -math.pi / 2 + i * math.pi / 3
        x, y = 330 + 150 * math.cos(a), 200 + 150 * math.sin(a)
        out += f'<g data-p="s{i + 1}"><rect x="{x - 85:.0f}" y="{y - 24:.0f}" width="170" height="48" rx="12" fill="{("#CFE3FF", "#FFE8B3", "#D6F0DC", "#F6D2E0", "#E6E0F6", "#FFD8C2")[i]}" {SW3}/>{label(x, y + 7, n, size=18)}</g>'
    return svg(660, 400, out)


def salt_ice():
    """parts salt (salt on B: SHOW), iceB (ice in B: GONE), waterB (water in B: SHOW), la, lb"""
    bk = lambda x: f'<path d="M{x} 80V300H{x + 200}V80" fill="none" {SW3}/>'
    cubes = lambda x, y0: "".join(f'<rect x="{x + 20 + (k % 4) * 42}" y="{y0 - (k // 4) * 36}" width="34" height="30" rx="5" fill="#EAF6FB" {SW3}/>' for k in range(12))
    out = (bk(60) + bk(380) + f'<rect x="62" y="270" width="196" height="28" fill="#9DC3F2"/>' + cubes(60, 236)
           + f'<g data-p="iceB">{cubes(380, 236)}</g><g data-p="waterB"><rect x="382" y="180" width="196" height="118" fill="#9DC3F2"/><rect x="420" y="160" width="34" height="26" rx="5" fill="#EAF6FB" {SW3}/></g>'
           + f'<g data-p="salt">' + "".join(f'<circle cx="{400 + k * 12}" cy="{150 + (k % 3) * 6}" r="3" fill="#fff" stroke="{GREY}" stroke-width="1.5"/>' for k in range(14)) + '</g>'
           + f'<g data-p="la">{label(160, 340, "A: plain ice", size=19)}</g><g data-p="lb">{label(480, 340, "B: salted ice", size=19)}</g>')
    return svg(640, 360, out)


def targets():
    """parts t1 (accurate and precise), t2 (precise but not accurate)"""
    def tg(x, pts, name, p):
        rings = "".join(f'<circle cx="{x}" cy="150" r="{r}" fill="{c}" {SW3}/>' for r, c in ((110, "#fff"), (75, "#F6D2E0"), (40, "#fff"), (12, RED)))
        return f'<g data-p="{p}">{rings}' + "".join(f'<circle cx="{x + a}" cy="{150 + b}" r="7" fill="{BLUE}" stroke="#fff" stroke-width="2"/>' for a, b in pts) + f'{label(x, 300, name, size=18)}</g>'
    return svg(660, 320, tg(170, ((-6, 4), (5, -5), (2, 7), (-3, -8)), "accurate and precise", "t1") + tg(490, ((52, -52), (60, -46), (56, -60), (64, -54)), "precise, not accurate", "t2"))


def huan_bars():
    """parts b1–b6 (race times 21, 19, 18, 17, 16, 15 s: GROW), v1–v6, ln (trend line: DRAW)"""
    out = f'<path d="M60 30V300H620" fill="none" {SW3}/>{label(340, 340, "race (example data)", size=16, fill=GREY)}'
    pts = []
    for i, t in enumerate((21, 19, 18, 17, 16, 15)):
        x = 100 + i * 90; h = t * 11
        out += (f'<g data-p="b{i + 1}" data-o="50% 100%"><rect x="{x - 25}" y="{300 - h}" width="50" height="{h}" fill="{ORANGE}" {SW3}/></g>'
                f'<g data-p="v{i + 1}">{label(x, 290 - h, f"{t} s", size=17)}</g>{label(x, 322, i + 1, size=16)}')
        pts.append((x, 300 - h - 34))
    out += f'<path data-p="ln" d="M' + " L".join(f"{a} {b}" for a, b in pts) + f'" fill="none" stroke="{BLUE}" stroke-width="4"/>'
    return svg(660, 350, out)


LIBRARY.update({"enquiry_cycle": enquiry_cycle, "salt_ice": salt_ice, "targets": targets, "huan_bars": huan_bars})


# the library drawings' lessons, for question pictures (tools/video_figs.py)
QFIG.update({"earth_layers": ("7:13.1",), "layer_bars": ("7:13.1",), "clay_fold": ("7:13.2",), "volcano": ("7:13.2",), "water_cycle": ("7:13.4",), "solar_still": ("7:13.4",), "orbit_days": ("7:14.1",), "seasons": ("7:14.1",), "tides": ("7:14.2",), "tide_graph": ("7:14.2",), "eclipse": ("7:14.3",), "phenomena": ("7:1.1",), "sci_areas": ("7:1.1",), "enquiry_cycle": ("7:1.2",), "salt_ice": ("7:1.2",), "targets": ("7:1.2",), "huan_bars": ("7:1.2",), "hazards": ("7:1.3",), "apparatus": ("7:1.3",), "lab_risks": ("7:1.3",), "cubit": ("7:2.2",), "parallax": ("7:2.2",), "paper_stack": ("7:2.2",), "darts": ("7:2.2",), "tile_grid": ("7:2.3",), "leaf_grid": ("7:2.3",), "meniscus": ("7:2.4",), "displacement": ("7:2.4",), "tare": ("7:2.5",), "ice_balance": ("7:2.5",), "ruler_drop": ("7:2.6",), "size_bars": ("7:3.1",), "microscope": ("7:3.1",), "plant_cell": ("7:3.2",), "animal_cell": ("7:3.2",), "stain": ("7:3.2",), "leaf_onion": ("7:3.2",), "root_hair": ("7:3.3",), "palisade": ("7:3.3",), "cilia": ("7:3.3",), "neurone": ("7:3.3",), "leaf_section": ("7:3.3",), "org_levels": ("7:3.4",), "mrs_gren": ("7:4.1",), "yeast_balloons": ("7:4.1",), "virus": ("7:4.2",), "species_bars": ("7:4.3",), "barcode": ("7:4.3",), "plant_groups": ("7:4.4",), "animal_groups": ("7:4.4",), "insect_key": ("7:4.5",), "animal_key": ("7:4.5",), "bread_mould": ("7:5.1",), "decomp_cycle": ("7:5.1",), "leaf_mass": ("7:5.1",), "leaf_io": ("7:5.2",), "food_web": ("7:5.2",), "syringes3": ("7:6.1",), "state_cycle": ("7:6.2",), "cold_can": ("7:6.2",), "ice_curve": ("7:6.2",), "element_cards": ("7:6.3",), "molecules4": ("7:6.3",), "mp_bars": ("7:6.4",), "ptable": ("7:6.4",), "fe_s": ("7:6.5",), "kinds3": ("7:6.6",), "spoons3": ("7:7.1",), "mohs": ("7:7.1",), "dens6": ("7:7.1",), "nails3": ("7:7.2",), "alloy_rows": ("7:7.4",), "alloy_strength": ("7:7.4",), "litmus": ("7:8.1",), "ph_scale": ("7:8.3",), "cabbage_cups": ("7:8.3",), "ph_bars": ("7:8.3",), "ph_curve": ("7:8.4",), "c_o2": ("7:9.2",), "sealed_flask": ("7:9.2",), "water_atoms": ("7:9.2",), "mass_curve": ("7:9.2",), "rust_bars": ("7:9.3",), "heat_carbonate": ("7:9.4",), "splint": ("7:9.4",), "friction_block": ("7:10.1",), "force_pairs": ("7:10.1",), "spring_meter": ("7:10.1",), "moon_orbit": ("7:10.2",), "weight_bars": ("7:10.3",), "skydiver": ("7:10.4",), "paper_drop": ("7:10.4",), "stores": ("7:11.1",), "food_kj": ("7:11.1",), "bounce_graph": ("7:11.2",), "ball_bounce": ("7:11.2",), "transfers": ("7:11.2",), "rocket_flow": ("7:11.2",), "lamp_eff": ("7:11.3",), "lamp_watts": ("7:11.3",), "renewables": ("7:11.3",), "echo_bat": ("7:11.4",), "hearing_bars": ("7:11.4",), "free_electrons": ("7:12.1",), "gap_test": ("7:12.1",), "results4": ("7:12.1",), "safety4": ("7:12.1",), "open_closed": ("7:12.2",), "switch4": ("7:12.2",), "symbols8": ("7:12.2",), "doorbell": ("7:12.2",), "ammeters3": ("7:12.3",), "current_dir": ("7:12.3",), "lamps_current": ("7:12.4",), "air_bar": ("7:13.3",)})


# ================================================================ question pictures (12 Dec 2026): more drawings for the lessons with the fewest
from maths_video.lib_sc8 import _beaker, _dots


@qfig("7:7.3")
def metal_nonmetal():
    """properties of metals and non-metals: metals are shiny, conduct heat and electricity, can be bent or hammered (malleable) and ring when struck (sonorous); non-metals such as sulfur and carbon are dull, brittle and do not conduct (insulators)"""
    out = (f'<rect x="40" y="70" width="240" height="60" rx="8" fill="#C9D3E0" {SW3}/><path d="M60 84L120 116M130 84L170 108" stroke="#fff" stroke-width="6"/>'
           f'<path d="M60 190Q160 140 260 190" fill="none" stroke="#B87333" stroke-width="14" stroke-linecap="round"/>{label(160, 240, "iron bar · copper wire", size=18)}'
           f'<path d="M380 70L430 60L470 90L460 130L400 128Z" fill="{YEL}" {SW3}/><path d="M490 90L540 70L590 100L560 140L500 130Z" fill="#333" {SW3}/>'
           f'<path d="M400 180L440 170L470 196L430 214Z" fill="{YEL}" {SW3}/><path d="M480 200L500 186L520 204L500 220Z" fill="{YEL}" {SW3}/><path d="M530 190L548 182L560 200Z" fill="{YEL}" {SW3}/>'
           f'{label(490, 260, "sulfur · carbon", size=18)}<path d="M320 40V290" stroke="{GREY}" stroke-width="2" stroke-dasharray="6 6"/>')
    return svg(640, 290, out)


@qfig("7:7.3", "7:12.1")
def conduct_test():
    """testing whether a material conducts electricity: a circuit with a cell, a lamp and a gap; a metal in the gap lights the lamp, a non-metal does not"""
    out = (f'<path d="M100 80H300M312 80H540V160M540 160V240H342M298 240H100V160" fill="none" {SW}/><path d="M300 56V104M312 66V94" {SW}/>'
           f'<circle cx="320" cy="240" r="22" fill="#FFF7C2" {SW3}/><path d="M305 225L335 255M335 225L305 255" {SW3}/>'
           f'<path d="M100 80V148M540 80V148" {SW}/><rect x="80" y="148" width="480" height="24" rx="6" fill="#C9D3E0" {SW3}/>'
           f'{label(320, 200, "material being tested", size=17)}{label(320, 292, "lamp", size=17)}{label(360, 70, "cell", size=17, anchor="start")}')
    return svg(640, 310, out)


@qfig("7:6.5")
def compound_models():
    """compounds: atoms of different elements joined together, e.g. water (H₂O), carbon dioxide (CO₂) and sodium chloride (NaCl); a compound has different properties from its elements"""
    atom = lambda x, y, s, c, r=26: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" {SW3}/>{label(x, y + 8, s, size=19)}'
    out = (atom(70, 120, "H", "#E6F0FF", 18) + atom(150, 120, "H", "#E6F0FF", 18) + atom(110, 150, "O", "#F7B2AC") + label(110, 230, "water", size=18)
           + atom(260, 140, "O", "#F7B2AC") + atom(310, 140, "C", "#BFC5CF") + atom(360, 140, "O", "#F7B2AC") + label(310, 230, "carbon dioxide", size=18)
           + "".join(atom(460 + (k % 3) * 46, 100 + (k // 3) * 46, "Na" if (k % 3 + k // 3) % 2 == 0 else "Cl", "#C9B7EC" if (k % 3 + k // 3) % 2 == 0 else "#B8E0B0", 20) for k in range(6))
           + label(506, 230, "sodium chloride", size=18))
    return svg(640, 250, out)


@qfig("7:4.3")
def five_kingdoms():
    """classification: living things are sorted into five kingdoms — animals, plants, fungi, protoctists (single-celled) and prokaryotes (bacteria) — using shared features"""
    items = (("animals", f'<ellipse cx="-6" cy="6" rx="28" ry="16" fill="{ORANGE}" {SW3}/><circle cx="24" cy="-10" r="11" fill="{ORANGE}" {SW3}/>'),
             ("plants", f'<path d="M0 30V-10" stroke="#3E8E3C" stroke-width="6"/><ellipse cx="-14" cy="-10" rx="16" ry="8" fill="#7CC37A" {SW3}/><ellipse cx="14" cy="-20" rx="16" ry="8" fill="#7CC37A" {SW3}/>'),
             ("fungi", f'<path d="M-28 0Q0 -40 28 0Z" fill="{RED}" {SW3}/><rect x="-8" y="0" width="16" height="28" fill="#F6E6C8" {SW3}/>'),
             ("protoctists", f'<path d="M-30 0C-30 -24 30 -30 30 0C30 24 -30 24 -30 0Z" fill="#D6F0DC" {SW3}/><circle cx="4" cy="0" r="8" fill="#8E6CC9"/>'),
             ("bacteria", f'<rect x="-30" y="-12" width="54" height="24" rx="12" fill="#BFD7F7" {SW3}/><path d="M24 0q8 -8 16 0" fill="none" {SW3}/>'))
    out = ""
    for i, (n, g) in enumerate(items):
        x = 70 + i * 125
        out += f'<rect x="{x - 56}" y="40" width="112" height="120" rx="12" fill="#fff" {SW3}/><g transform="translate({x} 95)">{g}</g>{label(x, 190, n, size=17)}'
    return svg(640, 210, out)


@qfig("7:14.4")
def geo_helio():
    """models of the Solar System: the old geocentric model (Ptolemy) put the Earth at the centre; the heliocentric model (Copernicus, supported by Galileo's telescope) puts the Sun at the centre"""
    def model(cx, centre, c):
        o = "".join(f'<circle cx="{cx}" cy="150" r="{r}" fill="none" stroke="{GREY}" stroke-width="2" stroke-dasharray="5 5"/>' for r in (50, 85, 120))
        return o + f'<circle cx="{cx}" cy="150" r="22" fill="{c}" {SW3}/>{label(cx, 300, centre + " at the centre", size=18)}'
    out = model(160, "Earth", BLUE) + model(480, "Sun", YEL)
    out += f'<circle cx="160" cy="65" r="12" fill="{YEL}" {SW3}/><circle cx="565" cy="150" r="10" fill="{BLUE}" {SW3}/>'
    return svg(640, 320, out)


@qfig("7:2.5", "7:10.3")
def balance_mass():
    """measuring mass with an electronic balance (scale) in grams (g) or kilograms (kg); 1 kg = 1000 g; mass is the amount of matter and does not change from place to place"""
    out = (f'<rect x="170" y="190" width="300" height="80" rx="12" fill="#D9DEE6" {SW3}/><rect x="250" y="210" width="140" height="40" rx="6" fill="{INK}"/>{label(320, 240, "250 g", size=24, fill=GREEN)}'
           f'<rect x="190" y="176" width="260" height="14" rx="4" fill="{GREY}" {SW3}/><path d="M270 176C270 110 370 110 370 176Z" fill="{RED}" {SW3}/>{label(320, 100, "an apple", size=18)}')
    return svg(640, 290, out)


@qfig("7:7.2", "7:9.1")
def chem_properties():
    """chemical properties describe how a substance reacts: magnesium burns with a bright white flame, iron rusts in air and water, wood burns (flammable), metals react with acids"""
    out = (f'<path d="M60 200L170 172" stroke="{GREY}" stroke-width="10"/><circle cx="185" cy="168" r="24" fill="#fff" stroke="{YEL}" stroke-width="8"/>{label(120, 250, "magnesium burns", size=17)}'
           f'<rect x="250" y="160" width="140" height="22" rx="6" fill="#9C5B2E" {SW3}/>' + "".join(f'<circle cx="{262 + k * 18}" cy="{164 + (k % 2) * 12}" r="5" fill="#C1622E"/>' for k in range(7))
           + label(320, 250, "iron rusts", size=17)
           + f'<path d="M470 200H560L540 176H490Z" fill="{BROWN}" {SW3}/><path d="M515 176q-26 -40 0 -80q26 40 0 80" fill="{ORANGE}" {SW3}/>{label(515, 250, "wood burns", size=17)}')
    return svg(640, 270, out)


@qfig("7:6.6")
def mixtures3():
    """mixtures: substances mixed but not joined, which can be separated — sand and water, salt dissolved in water (a solution), air (nitrogen, oxygen and other gases)"""
    out = (_beaker(40, 70, 150, 170) + _dots(46, 200, 138, 36, 40, r=4, c="#C8A464", seed=1) + label(115, 280, "sand and water", size=17)
           + _beaker(245, 70, 150, 170) + _dots(251, 130, 138, 104, 22, r=4, c="#FFFFFF", seed=2) + label(320, 280, "salt water", size=17)
           + f'<rect x="450" y="70" width="150" height="170" rx="12" fill="#F4F8FF" {SW3}/>' + _dots(456, 76, 138, 158, 16, r=7, c=BLUE, seed=3) + _dots(456, 76, 138, 158, 5, r=7, c=RED, seed=4)
           + label(525, 280, "air", size=17))
    return svg(640, 300, out)


@qfig("7:2.1")
def instruments_units():
    """physical quantities and their units: length with a ruler (metres, m), mass with a balance (kilograms, kg), time with a stopwatch (seconds, s), temperature with a thermometer (°C)"""
    out = (f'<rect x="30" y="110" width="150" height="34" fill="#F6DFA6" {SW3}/>' + "".join(f'<path d="M{40 + k * 14} 110v{14 if k % 5 else 22}" {SW3}/>' for k in range(10)) + label(105, 200, "ruler", size=17)
           + f'<rect x="210" y="120" width="110" height="40" rx="8" fill="#D9DEE6" {SW3}/><rect x="222" y="108" width="86" height="12" fill="{GREY}"/>{label(265, 200, "balance", size=17)}'
           + f'<circle cx="400" cy="130" r="36" fill="#fff" {SW3}/><path d="M400 130V106" {SW3}/><rect x="392" y="84" width="16" height="10" fill="{INK}"/>{label(400, 200, "stopwatch", size=17)}'
           + f'<rect x="522" y="70" width="16" height="96" rx="8" fill="#fff" {SW3}/><rect x="526" y="110" width="8" height="52" fill="{RED}"/><circle cx="530" cy="168" r="12" fill="{RED}" {SW3}/>{label(530, 206, "thermometer", size=17)}')
    return svg(640, 220, out)


@qfig("7:3.4", "7:3.1")
def cell_to_organism():
    """levels of organisation: cells → tissue (a group of similar cells) → organ (e.g. heart, leaf) → organ system → organism"""
    out = (f'<circle cx="60" cy="120" r="30" fill="#FDE9D9" {SW3}/><circle cx="60" cy="120" r="10" fill="#C9B7EC"/>'
           + "".join(f'<rect x="{150 + (k % 3) * 26}" y="{94 + (k // 3) * 26}" width="24" height="24" fill="#FDE9D9" stroke="{INK}" stroke-width="2"/>' for k in range(6))
           + f'<path d="M330 150C290 120 300 80 330 100C360 80 370 120 330 150Z" fill="{RED}" {SW3}/>'
           + f'<path d="M450 80V160M430 100H470" stroke="{RED}" stroke-width="6"/><path d="M450 90C420 110 420 150 450 160C480 150 480 110 450 90" fill="none" stroke="{RED}" stroke-width="3"/>'
           + f'<circle cx="570" cy="80" r="14" fill="#F2C9A0" {SW3}/><path d="M570 94V140M570 140L555 175M570 140L585 175M550 110H590" {SW3}/>'
           + "".join(f'<path d="M{x} 120H{x + 22}" stroke="{GREY}" stroke-width="3"/><path d="M{x + 16} 113L{x + 24} 120L{x + 16} 127" fill="none" stroke="{GREY}" stroke-width="3"/>' for x in (98, 238, 370, 490))
           + label(60, 200, "cell", size=16) + label(189, 200, "tissue", size=16) + label(330, 200, "organ", size=16) + label(450, 200, "system", size=16) + label(570, 200, "organism", size=16))
    return svg(640, 220, out)


@qfig("7:14.3")
def eclipse_two():
    """eclipses: a solar eclipse happens when the Moon passes between the Sun and the Earth (Moon's shadow on Earth); a lunar eclipse happens when the Earth is between the Sun and the Moon (Earth's shadow on the Moon); umbra and penumbra"""
    out = (f'<circle cx="60" cy="80" r="40" fill="{YEL}" {SW3}/><path d="M220 70L366 64V96L220 90Z" fill="#333" opacity=".35"/><circle cx="220" cy="80" r="10" fill="#C9CFD8" {SW3}/><circle cx="380" cy="80" r="28" fill="{BLUE}" {SW3}/>'
           f'{label(220, 140, "solar eclipse", size=18)}'
           f'<circle cx="60" cy="230" r="40" fill="{YEL}" {SW3}/><path d="M220 202L430 220V240L220 258Z" fill="#333" opacity=".35"/><circle cx="220" cy="230" r="28" fill="{BLUE}" {SW3}/><circle cx="420" cy="230" r="10" fill="#9C5B2E" {SW3}/>'
           f'{label(220, 290, "lunar eclipse", size=18)}')
    return svg(640, 310, out)


LIBRARY.update({n: f for n, f in list(globals().items()) if n in QFIG and n not in LIBRARY and callable(f) and f.__module__ == __name__})
