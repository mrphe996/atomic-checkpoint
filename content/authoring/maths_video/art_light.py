# -*- coding: utf-8 -*-
"""Moving drawings about light, shadows, the Earth, Sun, Moon and planets (Science Stages 1–6). Rules as in art_body.py.
Light rays are parts that DRAW on; light 'packets' can FLOW along the invisible path r<name>."""
import math
from maths_video.art_body import label, INK, RED, BLUE, YEL, GREEN, SW
from maths_video.art_matter import svgv, _mk, WATER, GREY
RAY = "#F2A900"


def ray(p, pts, c=RAY, w=5):
    """a light ray through the points pts, with an arrow head; the invisible path r<p> follows it"""
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return (f'<defs>{_mk("ar" + p, c)}</defs><path data-p="{p}" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" marker-end="url(#ar{p})"/>'
            f'<path data-p="r{p}" d="{d}" fill="none"/>')


def lamp_icon(x, y, p="lamp"):
    return f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="30" fill="{YEL}" {SW}/><path d="M{x - 10} {y + 30} h20 v14 h-20 z" fill="{GREY}" {SW}/></g>'


def eye(x, y, p="eye", flip=False):
    s = -1 if flip else 1
    return (f'<g data-p="{p}"><path d="M{x - 30 * s} {y} Q{x} {y - 26} {x + 30 * s} {y} Q{x} {y + 26} {x - 30 * s} {y} Z" fill="#fff" {SW}/>'
            f'<circle cx="{x + 4 * s}" cy="{y}" r="11" fill="#5B3A1E"/><circle cx="{x + 4 * s}" cy="{y}" r="5" fill="{INK}"/></g>')


def see_book():
    """light from a lamp hits a book and bounces into an eye"""
    return svgv("0 0 480 320", f'''{lamp_icon(70, 70)}<g data-p="book"><rect x="200" y="210" width="110" height="80" rx="6" fill="{RED}" {SW}/>{label(255, 258, "book", size=20, fill="#fff")}</g>
      {eye(420, 90, flip=True)}{ray("in", [(96, 92), (236, 206)])}{ray("out", [(270, 206), (392, 104)])}''')


def mirror(angle=40):
    """a flat mirror with a dashed normal; a ray comes in at `angle` from the normal and leaves at the same angle"""
    a = math.radians(angle); cx, cy, L = 240, 260, 210
    inp, outp = (cx - L * math.sin(a), cy - L * math.cos(a)), (cx + L * math.sin(a), cy - L * math.cos(a))
    arc = lambda s: f'M{cx} {cy - 70} A70 70 0 0 {1 if s > 0 else 0} {cx + s * 70 * math.sin(a):.0f} {cy - 70 * math.cos(a):.0f}'
    return svgv("0 20 480 290", f'''<rect x="40" y="260" width="400" height="16" fill="#BFD9F2" {SW}/><path d="M40 276 l14 14 M90 276 l14 14 M140 276 l14 14 M190 276 l14 14 M240 276 l14 14 M290 276 l14 14 M340 276 l14 14 M390 276 l14 14" stroke="{INK}" stroke-width="2"/>
      <path d="M{cx} {cy} V40" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 8"/>
      {ray("in", [inp, (cx, cy)])}{ray("out", [(cx, cy), outp])}
      <g data-p="aIn"><path d="{arc(-1)}" fill="none" stroke="{BLUE}" stroke-width="3"/>{label(cx - 50, cy - 90, f"{angle}°", size=20, fill=BLUE)}</g>
      <g data-p="aOut"><path d="{arc(1)}" fill="none" stroke="{GREEN}" stroke-width="3"/>{label(cx + 50, cy - 90, f"{angle}°", size=20, fill=GREEN)}</g>''')


def rough():
    """a rough surface scatters a beam in all directions"""
    rs = "".join(ray(f"s{i}", [(240, 250), (240 + 200 * math.cos(math.radians(a)), 250 - 200 * math.sin(math.radians(a)))], w=4) for i, a in enumerate((20, 55, 90, 125, 160)))
    return svgv("0 20 480 290", f'<path d="M40 260 l20 -10 l20 12 l20 -14 l20 10 l20 -8 l20 12 l20 -10 l20 8 l20 -12 l20 10 l20 -8 l20 12 l20 -10 l20 8 l20 -12 l20 10 l20 -8 l20 12 l20 -6 V290 H40 Z" fill="#C9B8A6" {SW}/>{ray("in", [(60, 60), (240, 250)])}{rs}')


def periscope():
    """light from over a wall reflects off two mirrors and into the eye at the bottom"""
    return svgv("0 0 420 420", f'''<rect x="250" y="120" width="60" height="300" fill="#B98B5E" {SW}/>{label(280, 300, "wall", size=18, fill="#fff")}
      <path d="M120 40 L190 40 L190 360 L120 360 Z" fill="#E9D7A8" {SW}/>
      <g data-p="m1"><path d="M122 50 L188 116" stroke="#5FA8E8" stroke-width="8"/></g><g data-p="m2"><path d="M122 290 L188 356" stroke="#5FA8E8" stroke-width="8"/></g>
      <text x="380" y="90" font-size="56" text-anchor="middle">🦜</text>
      {ray("r1", [(350, 82), (155, 82)])}{ray("r2", [(155, 82), (155, 322)])}{ray("r3", [(155, 322), (60, 322)])}{eye(40, 322, flip=False)}''')


def straw():
    """a straw in water looks broken at the surface; a ray from the straw bends as it leaves the water"""
    return svgv("0 0 420 420", f'''<rect x="80" y="160" width="220" height="230" fill="{WATER}"/>
      <path d="M80 60 L80 380 Q80 396 96 396 L284 396 Q300 396 300 380 L300 60" fill="none" {SW}/>
      <path d="M260 40 L190 160" stroke="#E0483E" stroke-width="14" stroke-linecap="round"/>
      <g data-p="bent"><path d="M190 160 L160 340" stroke="#E0483E" stroke-width="14" stroke-linecap="round" opacity=".85"/></g>
      <g data-p="real"><path d="M190 160 L120 280" stroke="#E0483E" stroke-width="14" stroke-linecap="round" stroke-dasharray="6 10" opacity=".5"/></g>
      {ray("ref", [(130, 330), (170, 160), (330, 70)], RAY, 5)}{eye(370, 60, flip=True)}{label(190, 150, "water surface", size=17)}''')


RAINBOW = ("#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA")


def prism():
    beams = "".join(ray(f"c{i}", [(250, 190), (440, 150 + i * 22)], c, 5) for i, c in enumerate(RAINBOW))
    return svgv("0 0 480 320", f'''<path d="M180 60 L290 260 L70 260 Z" fill="#E8F4FF" fill-opacity=".85" {SW}/>{ray("white", [(10, 220), (145, 190)], "#9AA0A8", 7)}
      <path data-p="inside" d="M145 190 L250 190" stroke="#fff" stroke-width="7"/>{beams}''')


def rainbow():
    arcs = "".join(f'<path data-p="arc{i}" d="M{60 + i * 12} 300 A{180 - i * 12} {180 - i * 12} 0 0 1 {420 - i * 12} 300" fill="none" stroke="{c}" stroke-width="12"/>' for i, c in enumerate(RAINBOW))
    drops = "".join(f'<path d="M{x} {y} q6 12 0 16 q-6 -4 0 -16 Z" fill="#7FB8F0"/>' for x, y in ((120, 160), (180, 120), (260, 110), (330, 140), (210, 200), (300, 210)))
    return svgv("0 0 480 320", f'<g data-p="sun" data-o="50% 50%"><circle cx="430" cy="50" r="34" fill="{YEL}" {SW}/></g><g data-p="drops">{drops}</g>{arcs}')


# ---------- the Solar System ----------
PLANETS = (("Mercury", 30, 6, "#9E9E9E"), ("Venus", 52, 9, "#E6B35C"), ("Earth", 76, 10, "#3A7BD5"), ("Mars", 100, 8, "#D2553A"),
           ("Jupiter", 138, 20, "#D9A066"), ("Saturn", 178, 17, "#E8CF8A"), ("Uranus", 210, 13, "#7FD3E0"), ("Neptune", 236, 12, "#3F51B5"))


def solar(names=True):
    """the Sun in the middle, eight planets on their orbits; each planet's part pl<i> turns round the Sun (it holds an invisible
    copy of its orbit so that its turning point is the Sun)"""
    cx, cy = 250, 250
    orbits = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#C9CFDA" stroke-width="1.5"/>' for _, r, _, _ in PLANETS)
    pl = "".join(f'<g data-p="pl{i}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="none"/><circle cx="{cx + r}" cy="{cy}" r="{s}" fill="{c}" stroke="{INK}" stroke-width="2"/>'
                 + (f'<ellipse cx="{cx + r}" cy="{cy}" rx="{s * 1.8}" ry="{s * .5}" fill="none" stroke="{INK}" stroke-width="2"/>' if n == "Saturn" else "") +
                 (f'<g data-p="n{i}">{label(cx + r, cy - s - 8, n, size=13)}</g>' if names else "") + '</g>' for i, (n, r, s, c) in enumerate(PLANETS))
    return svgv("0 0 500 500", f'<rect x="0" y="0" width="500" height="500" rx="20" fill="#14213D"/>{orbits}<circle cx="{cx}" cy="{cy}" r="20" fill="{YEL}" stroke="#FFB000" stroke-width="4"/>{pl}')


def orbit(art_id, speed=1.0, **k):
    """planets go round: inner planets faster"""
    from maths_video.prim import PA
    return [PA(art_id, f"pl{i}", [{"transform": f"rotate({-40 * i}deg)"}, {"transform": f"rotate({-40 * i - 360}deg)"}], (3 + i * 2.2) / speed, rep="end", ease="linear", fill="none", nopoint=True, **k) for i in range(8)]


def moon_phases():
    """the Moon going round the Earth (part `moon`), and a strip of what we see each week (parts ph0…ph7)"""
    ph = "🌑🌒🌓🌔🌕🌖🌗🌘"
    strip = "".join(f'<g data-p="ph{i}"><text x="{40 + i * 58}" y="440" font-size="44" text-anchor="middle">{c}</text></g>' for i, c in enumerate(ph))
    return svgv("0 0 480 470", f'''<rect x="0" y="0" width="480" height="380" rx="20" fill="#14213D"/>{label(30, 200, "☀️ light", size=22, anchor="start", fill=YEL)}
      <circle cx="270" cy="190" r="120" fill="none" stroke="#C9CFDA" stroke-width="1.5" stroke-dasharray="6 6"/><circle cx="270" cy="190" r="34" fill="#3A7BD5" stroke="#fff" stroke-width="2"/>
      <g data-p="moon"><circle cx="270" cy="190" r="120" fill="none" stroke="none"/><circle cx="390" cy="190" r="16" fill="#E8E4D0" stroke="#fff" stroke-width="2"/></g>{strip}''')


# ---------- light sources, straight rays and blocking (Stage 4 Unit 5) ----------
def sources():
    """things that give out light (top row: Sun, lamp, candle, torch; parts s0…s3 with glows g0…g3) and things that only reflect
    (bottom row: Moon, mirror, spoon; parts m0…m2). Row labels lS, lM."""
    top = (("☀️", 70), ("💡", 180), ("🕯️", 290), ("🔦", 400))
    bot = (("🌙", 120), ("🪞", 240), ("🥄", 360))
    t = "".join(f'<g data-p="g{i}" data-o="50% 50%"><circle cx="{x}" cy="95" r="46" fill="{YEL}" opacity=".45"/></g><g data-p="s{i}"><text x="{x}" y="118" font-size="62" text-anchor="middle">{e}</text></g>' for i, (e, x) in enumerate(top))
    b = "".join(f'<g data-p="m{i}"><text x="{x}" y="268" font-size="62" text-anchor="middle">{e}</text></g>' for i, (e, x) in enumerate(bot))
    return svgv("0 20 480 300", f'''{t}{b}<g data-p="lS">{label(240, 172, "light sources: make light", size=20)}</g><g data-p="lM">{label(240, 312, "only reflect light", size=20)}</g>''')


def glow_on(art_id, idx, **k):
    from maths_video.prim import PA
    return PA(art_id, [f"g{i}" for i in idx], [{"opacity": .2, "transform": "scale(.8)"}, {"opacity": 1, "transform": "scale(1.15)"}], 0.7, rep="end", dir="alternate", fill="none", nopoint=True, **k)


def cards():
    """a torch on the left, three cards with holes, an eye on the right; the middle card (`c1`) can slide; ray `b` passes all holes"""
    card = lambda x, p: f'<g data-p="{p}"><rect x="{x}" y="60" width="16" height="200" fill="#E9D7A8" {SW}/><rect x="{x - 2}" y="150" width="20" height="20" fill="#FFFDF6"/></g>'
    return svgv("0 0 480 320", f'''<text x="40" y="180" font-size="60" text-anchor="middle">🔦</text>
      {ray("b", [(80, 160), (380, 160)])}{card(150, "c0")}{card(230, "c1")}{card(310, "c2")}{eye(420, 160, flip=True)}
      <g data-p="stop">{ray("b2", [(80, 160), (226, 160)])}</g>''')


def wall():
    """a torch shines at a wall; a child hides behind it in the dark (light cannot go round)"""
    return svgv("0 0 480 320", f'''<rect x="0" y="0" width="480" height="320" rx="16" fill="#1E2A44"/>
      <path d="M60 140 L250 70 L250 250 Z" fill="{YEL}" opacity=".25"/><text x="50" y="165" font-size="56" text-anchor="middle">🔦</text>
      {ray("hit", [(80, 150), (246, 150)])}<rect x="250" y="40" width="40" height="250" fill="#B98B5E" {SW}/>
      <g data-p="kid"><text x="380" y="220" font-size="80" text-anchor="middle">🧒</text></g>
      <g data-p="bend"><path d="M250 150 C300 150 300 120 360 160" fill="none" stroke="{RED}" stroke-width="5" stroke-dasharray="8 8"/></g>''')


def stick():
    """a stick in the sun; parts sunM/shM (morning: low sun on the left, long shadow right), sunN/shN (midday: high sun, short shadow),
    sunE/shE (evening: low sun on the right, long shadow left)"""
    sh = lambda p, x1, x2: f'<g data-p="{p}"><path d="M240 270 L{x2} 270" stroke="#555" stroke-width="14" stroke-linecap="round" opacity=".5"/></g>'
    sun = lambda p, x, y: f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="28" fill="{YEL}" stroke="#FFB000" stroke-width="4"/></g>'
    return svgv("0 0 480 320", f'''<path d="M0 278 H480" stroke="{INK}" stroke-width="4"/><rect x="232" y="120" width="16" height="152" rx="4" fill="#B98B5E" {SW}/>
      {sun("sunM", 40, 210)}{sh("shM", 240, 450)}{sun("sunN", 240, 50)}{sh("shN", 240, 275)}{sun("sunE", 440, 210)}{sh("shE", 240, 30)}''')


# ---------- shadow size and how much light gets through (Stage 3 Unit 3) ----------
def puppet():
    """a torch (left), a teddy (`toy`, slides left/right) and a wall (right) with its shadow (`sh`, grows and shrinks); light edges e0/e1"""
    return svgv("0 0 480 320", f'''<rect x="430" y="20" width="30" height="280" fill="#E9E2D3" {SW}/>
      <text x="40" y="180" font-size="60" text-anchor="middle">🔦</text>
      <path d="M78 160 L430 60 L430 260 Z" fill="{YEL}" opacity=".18"/>
      <g data-p="sh" data-o="50% 50%"><ellipse cx="430" cy="160" rx="10" ry="55" fill="#3B4252"/></g>
      <g data-p="toy"><text x="250" y="186" font-size="64" text-anchor="middle">🧸</text></g>''')


def toy_to(art_id, dx, scale, dur=1.2, **k):
    """slide the toy by dx and stretch its shadow to `scale`"""
    from maths_video.prim import PA
    return [PA(art_id, "toy", [{"transform": "translateX(0)"}, {"transform": f"translateX({dx}px)"}], dur, fill="both", **k),
            PA(art_id, "sh", [{"transform": "scale(1)"}, {"transform": f"scale(1,{scale})"}], dur, fill="both", nopoint=True, **k)]


def through():
    """three torches shine at glass (transparent: beam goes on, bT), tissue (translucent: faint beam, bL) and wood (opaque: no beam);
    panels pT, pL, pO with labels lT, lL, lO"""
    row = lambda y, p, fill_, beam, lab: (f'<text x="30" y="{y + 18}" font-size="40" text-anchor="middle">🔦</text><path d="M58 {y} L200 {y}" stroke="{YEL}" stroke-width="16" stroke-linecap="round" opacity=".85"/>'
                                          f'<g data-p="p{p}"><rect x="200" y="{y - 40}" width="26" height="80" fill="{fill_}" {SW}/></g>{beam}<g data-p="l{p}">{label(250, y + 64, lab, size=19, anchor="start")}</g>')
    return svgv("0 0 480 330", row(55, "T", "#DDEFFB", f'<g data-p="bT"><path d="M226 55 L460 55" stroke="{YEL}" stroke-width="16" stroke-linecap="round" opacity=".85"/></g>', "glass: transparent")
                + row(160, "L", "#F7F2EA", f'<g data-p="bL"><path d="M226 160 L460 160" stroke="{YEL}" stroke-width="16" stroke-linecap="round" opacity=".3"/></g>', "tissue: translucent")
                + row(265, "O", "#B98B5E", "", "wood: opaque"))
