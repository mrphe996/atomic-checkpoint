# -*- coding: utf-8 -*-
"""Moving drawings about the Earth, Sun, seasons and animal adaptations (Science Stage 5 Unit 6). Rules as in art_body.py."""
from maths_video.art_body import label, INK, RED, BLUE, SKIN, YEL, GREEN, SW
from maths_video.art_matter import svgv

SKY = "#14213D"


def earth_disc(cx, cy, r, p="globe"):
    """a globe seen from the pole: land patches (part p spins), a dark night half on the side away from the Sun (Sun on the left)"""
    return (f'<g data-p="{p}" data-o="50% 50%"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#3A7BD5" stroke="#fff" stroke-width="2"/>'
            f'<path d="M{cx - r * .5} {cy - r * .6} q{r * .4} {-r * .2} {r * .6} {r * .2} t{r * .2} {r * .5} q{-r * .3} {r * .2} {-r * .7} {-r * .1} z" fill="#6FBF73"/>'
            f'<path d="M{cx + r * .1} {cy + r * .3} q{r * .4} 0 {r * .5} {r * .3} q{-r * .2} {r * .3} {-r * .6} {r * .1} z" fill="#6FBF73"/>'
            f'<text x="{cx + r * .3}" y="{cy - r * .35}" font-size="{r * .5:.0f}" text-anchor="middle">🏠</text></g>'
            f'<path d="M{cx} {cy - r} A{r} {r} 0 0 1 {cx} {cy + r} Z" fill="#000" opacity=".45"/>')


def sun_orbit():
    """the Sun, the Earth's orbit, and the Earth (part `earth`, turning about the Sun); inside it `globe` spins"""
    cx, cy, r = 240, 220, 160
    return svgv("0 0 480 440", f'''<rect x="0" y="0" width="480" height="440" rx="20" fill="{SKY}"/>
      <ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r}" fill="none" stroke="#C9CFDA" stroke-width="1.5" stroke-dasharray="6 6"/>
      <circle cx="{cx}" cy="{cy}" r="44" fill="{YEL}" stroke="#FFB000" stroke-width="5"/>
      <g data-p="earth"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="none"/><circle cx="{cx + r}" cy="{cy}" r="24" fill="#3A7BD5" stroke="#fff" stroke-width="2"/>
        <path d="M{cx + r - 6} {cy - 14} q10 -4 14 4 q-6 8 -14 -4 z" fill="#6FBF73"/></g>''')


def go_round(art_id, lap=8, **k):
    from maths_video.prim import PA
    return PA(art_id, "earth", [{"transform": "rotate(0deg)"}, {"transform": "rotate(-360deg)"}], lap, rep="end", ease="linear", fill="none", nopoint=True, **k)


def day_night():
    """the Sun on the left shining on a big Earth; the globe spins so the house moves from day into night"""
    rays = "".join(f'<path d="M110 {y} H230" stroke="{YEL}" stroke-width="4" stroke-dasharray="10 8"/>' for y in (120, 180, 240, 300))
    return svgv("0 0 480 420", f'''<rect x="0" y="0" width="480" height="420" rx="20" fill="{SKY}"/><circle cx="40" cy="210" r="70" fill="{YEL}" stroke="#FFB000" stroke-width="5"/>
      {rays}{earth_disc(330, 210, 120)}{label(260, 400, "day", size=22, fill=YEL)}{label(420, 400, "night", size=22, fill="#C9CFDA")}''')


def spin(art_id, lap=4, rep="end", **k):
    from maths_video.prim import PA
    return PA(art_id, "globe", [{"transform": "rotate(0deg)"}, {"transform": "rotate(360deg)"}], lap, rep=rep, ease="linear", fill="none", nopoint=True, **k)


def seasons():
    """the Sun in the middle; the tilted Earth on the left (north leans in: northern summer) and on the right (north leans away).
    Parts eL, eR (each Earth), tL, tR (their labels)."""
    def tilted(cx, p, lab):
        return (f'<g data-p="{p}"><g transform="rotate(-23 {cx} 200)"><circle cx="{cx}" cy="200" r="46" fill="#3A7BD5" stroke="#fff" stroke-width="2"/>'
                f'<path d="M{cx} 130 V270" stroke="#fff" stroke-width="3" stroke-dasharray="6 5"/><path d="M{cx - 46} 200 H{cx + 46}" stroke="#C9CFDA" stroke-width="1.5"/>'
                f'<text x="{cx}" y="150" font-size="16" text-anchor="middle" fill="#fff">N</text><text x="{cx}" y="262" font-size="16" text-anchor="middle" fill="#fff">S</text></g></g>'
                f'<g data-p="t{p[1]}">{lab}</g>')
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="{SKY}"/><ellipse cx="240" cy="200" rx="130" ry="40" fill="none" stroke="#C9CFDA" stroke-width="1.5" stroke-dasharray="6 6"/>
      <circle cx="240" cy="200" r="38" fill="{YEL}" stroke="#FFB000" stroke-width="5"/>
      {tilted(110, "eL", label(110, 312, "north leans away", size=16, fill="#fff"))}{tilted(370, "eR", label(370, 312, "north leans in", size=16, fill="#fff"))}''')


def shadow():
    """a child with the Sun high (short shadow, parts sH, shH) or low (long shadow, parts sL, shL)"""
    return svgv("0 0 480 330", f'''<path d="M0 270 H480" stroke="{INK}" stroke-width="4"/>
      <g data-p="sH"><circle cx="240" cy="40" r="30" fill="{YEL}" stroke="#FFB000" stroke-width="4"/></g><g data-p="sL"><circle cx="30" cy="200" r="30" fill="{YEL}" stroke="#FFB000" stroke-width="4"/></g>
      <text x="120" y="268" font-size="90" text-anchor="middle">🧍</text>
      <g data-p="shH" data-o="0% 50%"><ellipse cx="150" cy="276" rx="40" ry="8" fill="#555" opacity=".5"/></g>
      <g data-p="shL" data-o="0% 50%"><ellipse cx="290" cy="276" rx="170" ry="8" fill="#555" opacity=".5"/></g>
      <g data-p="lH">{label(150, 310, "June: short", size=18)}</g><g data-p="lL">{label(330, 310, "December: long", size=18)}</g>''')


def eyes():
    """a lion (eyes at the front, narrow view `vL`) and a zebra (eyes on the sides, wide view `vZ`)"""
    return svgv("0 0 480 300", f'''<g data-p="vL"><path d="M120 150 L20 40 A150 150 0 0 0 20 260 Z" fill="{RED}" opacity=".22"/></g>
      <text x="150" y="180" font-size="80" text-anchor="middle">🦁</text>{label(150, 280, "eyes at the front", size=17)}
      <g data-p="vZ"><path d="M360 150 L459 186 A105 105 0 1 1 459 114 Z" fill="{GREEN}" opacity=".22"/></g>
      <text x="360" y="180" font-size="80" text-anchor="middle">🦓</text>{label(360, 280, "eyes on the sides", size=17)}''')


def grass():
    """long grass with a tiger hiding in it (part `tiger`); stripes match the grass"""
    blades = "".join(f'<path d="M{x} 300 q{(x % 3 - 1) * 10} -100 {(x % 5 - 2) * 8} -{150 + x % 40}" stroke="#C9A43A" stroke-width="7" fill="none" stroke-linecap="round"/>' for x in range(10, 480, 14))
    return svgv("0 0 480 320", f'<rect x="0" y="0" width="480" height="320" rx="20" fill="#F5E6B8"/><g data-p="tiger"><text x="240" y="270" font-size="110" text-anchor="middle">🐅</text></g><g data-p="blades">{blades}</g>')


def fox_ears():
    """a fox whose big ears lose heat (dots leave along pH0…pH3)"""
    heat = "".join(f'<path data-p="pH{i}" d="M{x} {y} L{x + dx} {y - 70}" fill="none"/>' for i, (x, y, dx) in enumerate(((190, 90, -60), (205, 80, -20), (275, 80, 20), (290, 90, 60))))
    return svgv("0 0 480 320", f'<text x="240" y="250" font-size="190" text-anchor="middle">🦊</text>{heat}')


def lose_heat(art_id, **k):
    from maths_video.prim import FLOW
    return [FLOW(art_id, f"pH{i}", n=2, color="#FF8A3D", lap=1.6, fade=True, rep="end", r=7, nopoint=True, **k) for i in range(4)]


# ---------- Sun, Earth and Moon sizes; the Moon's craters (Stage 3 Unit 6) ----------
def three_spheres():
    """the Sun (part sun, huge, partly off the left), the Earth (earth) and the Moon (moon); labels lSun, lEarth, lMoon"""
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="{SKY}"/><clipPath id="tsClip"><rect width="480" height="330" rx="20"/></clipPath>
      <g data-p="sun" data-o="50% 50%" clip-path="url(#tsClip)"><circle cx="40" cy="165" r="180" fill="{YEL}" stroke="#FFB000" stroke-width="5"/></g>
      <g data-p="earth" data-o="50% 50%"><circle cx="320" cy="165" r="48" fill="#3A7BD5" stroke="#fff" stroke-width="2"/><path d="M300 140 q20 -10 30 6 q-6 18 -30 -6 z M318 180 q24 -4 26 14 q-20 8 -26 -14 z" fill="#6FBF73"/></g>
      <g data-p="moon" data-o="50% 50%"><circle cx="430" cy="165" r="14" fill="#D9D5C7" stroke="#fff" stroke-width="2"/></g>
      <g data-p="lSun">{label(90, 310, "Sun", size=20, fill=INK)}</g><g data-p="lEarth">{label(320, 245, "Earth", size=20, fill="#fff")}</g><g data-p="lMoon">{label(430, 210, "Moon", size=18, fill="#fff")}</g>''')


def moon_close():
    """a big grey Moon with craters (part cr, to SHOW) and footprints (fp)"""
    cr = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#B9B4A5" stroke="#8F8A7C" stroke-width="3"/>' for x, y, r in ((190, 120, 30), (290, 150, 18), (220, 230, 22), (300, 240, 34), (160, 190, 12)))
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="{SKY}"/><circle cx="240" cy="170" r="140" fill="#D9D5C7" stroke="#fff" stroke-width="3"/>
      <g data-p="cr">{cr}</g><g data-p="fp"><text x="360" y="300" font-size="34">👣</text></g>''')
