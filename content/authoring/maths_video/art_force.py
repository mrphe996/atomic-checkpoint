# -*- coding: utf-8 -*-
"""Moving drawings about forces, floating, magnets and circuits (Science Stages 1–6). Rules as in art_body.py.
Force arrows are parts that grow from their tail (data-o at the tail) so a longer arrow = a bigger force."""
from maths_video.art_body import label, INK, RED, BLUE, SKIN, YEL, GREEN, SW
from maths_video.art_matter import svgv, _mk, WATER, GREY, METAL


def farrow(p, x, y, dx, dy, c=RED, name="", w=8, side=1):
    """a force arrow from (x, y) by (dx, dy), named; the part p grows from its tail"""
    o = "0% 50%" if dx > 0 else "100% 50%" if dx < 0 else "50% 0%" if dy > 0 else "50% 100%"
    lx, ly = x + dx / 2 + (side * 16 if dy else 0), y + dy / 2 + (0 if dy else -14)
    return (f'<defs>{_mk("af" + p, c)}</defs><g data-p="{p}" data-o="{o}"><path d="M{x} {y} L{x + dx} {y + dy}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#af{p})"/>'
            f'{label(lx, ly, name, size=18, fill=c, anchor="start" if dy and side > 0 else "end" if dy else "middle")}</g>')


def forcemeter():
    """a forcemeter: a spring in a tube, a hook and a bag; the spring stretches as the bag is hung (part `spring`, `bag`)"""
    ticks = "".join(f'<path d="M206 {60 + i * 24} h14" stroke="{INK}" stroke-width="2"/>{label(232, 66 + i * 24, str(i * 2), size=15, anchor="start")}' for i in range(11))
    coils = "".join(f'<path d="M{170 if i % 2 else 194} {40 + i * 10} L{194 if i % 2 else 170} {50 + i * 10}" stroke="{GREY}" stroke-width="4"/>' for i in range(10))
    return svgv("100 0 220 400", f'''<rect x="160" y="20" width="44" height="300" rx="8" fill="#fff" fill-opacity=".85" {SW}/>{ticks}<rect x="172" y="0" width="20" height="24" rx="6" fill="{GREY}" {SW}/>
      <g data-p="spring" data-o="50% 0%">{coils}<path d="M182 140 L182 170" stroke="{INK}" stroke-width="4"/><rect x="170" y="140" width="24" height="8" fill="{RED}"/></g>
      <g data-p="bag"><path d="M182 330 l0 16 M170 346 h24 l14 50 h-52 z" fill="#E9D7A8" {SW}/>{label(182, 384, "1 kg", size=17)}</g>''')


def hang(art_id, stretch=1.6, **k):
    """the bag drops on to the hook and the spring stretches"""
    from maths_video.prim import PA
    return [PA(art_id, "bag", [{"transform": "translateY(-60px)", "opacity": 0}, {"transform": "translateY(0)", "opacity": 1}], 0.8, fill="both", nopoint=True, **k),
            PA(art_id, "spring", [{"transform": "scaleY(1)"}, {"transform": f"scaleY({stretch})"}], 1.0, fill="both", **k)]


def moon_earth():
    """the same astronaut on Earth and on the Moon: same mass, the gravity arrow (weight) is six times shorter on the Moon"""
    return svgv("0 0 480 360", f'''<rect x="0" y="280" width="230" height="80" fill="#7FB86A"/><rect x="250" y="280" width="230" height="80" fill="#C9C9CF"/>
      <g data-p="pE"><text x="115" y="260" font-size="110" text-anchor="middle">🧑‍🚀</text></g><g data-p="pM" data-o="50% 100%"><text x="365" y="260" font-size="110" text-anchor="middle">🧑‍🚀</text></g>
      {farrow("wE", 115, 190, 0, 150, RED, "weight", 10)}{farrow("wM", 365, 190, 0, 25, RED, "weight", 10)}
      {label(115, 30, "Earth", size=24)}{label(365, 30, "Moon", size=24)}<g data-p="mass">{label(240, 70, "mass: the same", size=20, fill=BLUE)}</g>''')


def book():
    """a book on a table: gravity down, the table's push up; equal arrows = balanced"""
    return svgv("0 0 460 320", f'''<rect x="40" y="200" width="380" height="24" fill="#B98B5E" {SW}/><path d="M80 224 V310 M380 224 V310" stroke="{INK}" stroke-width="10"/>
      <rect x="170" y="150" width="120" height="50" rx="6" fill="{BLUE}" {SW}/>
      {farrow("down", 230, 175, 0, 110, RED, "gravity", 9)}{farrow("up", 230, 175, 0, -120, GREEN, "table pushes up", 9, -1)}''')


def skydiver():
    """a skydiver: gravity down, air resistance up; the parachute opens (part `chute`), the person drifts"""
    return svgv("0 0 400 420", f'''<g data-p="diver"><g data-p="chute" data-o="50% 100%"><path d="M90 130 C90 30 310 30 310 130 Z" fill="#FF8A3D" {SW}/><path d="M90 130 L190 230 M310 130 L210 230 M200 130 L200 230" stroke="{INK}" stroke-width="2"/></g>
      <text x="200" y="290" font-size="80" text-anchor="middle">🪂</text></g>
      {farrow("grav", 200, 300, 0, 110, RED, "gravity", 10)}{farrow("air", 200, 200, 0, -40, BLUE, "air resistance", 10)}''')


def trolley():
    """a push arrow on a trolley; it rolls further and faster when the push is bigger"""
    return svgv("0 0 480 260", f'''<path d="M0 230 H480" stroke="{INK}" stroke-width="4"/>
      <g data-p="cart"><text x="160" y="220" font-size="120" text-anchor="middle">🛒</text>{farrow("push", 20, 150, 70, 0, RED, "push", 10)}</g>''')


def tank():
    """a tank of water: things float (bob) or sink; water level part `level` rises as more water is displaced"""
    return svgv("0 0 460 380", f'''<g data-p="level" data-o="50% 100%"><rect x="54" y="150" width="352" height="196" fill="{WATER}"/></g>
      <path d="M50 60 L50 340 Q50 352 62 352 L398 352 Q410 352 410 340 L410 60" fill="none" {SW}/>
      <g data-p="cork" data-o="50% 50%"><ellipse cx="160" cy="150" rx="34" ry="18" fill="#C8925A" {SW}/></g>
      <g data-p="coin"><ellipse cx="300" cy="120" rx="22" ry="8" fill="{YEL}" {SW}/></g>
      <g data-p="ball"><circle cx="300" cy="110" r="30" fill="#C27B5A" {SW}/></g>
      <g data-p="boat" data-o="50% 50%"><path d="M230 140 L370 140 L350 176 L250 176 Z" fill="#C27B5A" {SW}/></g>
      {farrow("upF", 160, 190, 0, -60, GREEN, "upthrust", 8)}{farrow("wF", 160, 140, 0, 60, RED, "weight", 8, -1)}''')


def bob(art_id, p, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "translateY(-4px) rotate(-3deg)"}, {"transform": "translateY(4px) rotate(3deg)"}], 1.2, rep="end", dir="alternate", fill="none", **k)


def sink(art_id, p, depth=190, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "translateY(0)"}, {"transform": f"translateY({depth}px)"}], 2.2, fill="both", ease="ease-in", **k)


# ---------- circuits with symbols ----------
def cell(x, y):
    return f'<path d="M{x - 6} {y - 26} V{y + 26} M{x + 6} {y - 14} V{y + 14}" stroke="{INK}" stroke-width="6"/><rect x="{x - 4}" y="{y - 30}" width="8" height="60" fill="#FFFDF6" opacity="0"/>'


def lamp(x, y, p):
    return (f'<g data-p="{p}g" data-o="50% 50%"><circle cx="{x}" cy="{y}" r="34" fill="{YEL}" opacity=".55"/></g>'
            f'<g data-p="{p}"><circle cx="{x}" cy="{y}" r="20" fill="#fff" {SW}/><path d="M{x - 14} {y - 14} L{x + 14} {y + 14} M{x + 14} {y - 14} L{x - 14} {y + 14}" stroke="{INK}" stroke-width="4"/></g>')


def series():
    """one loop: cell at the bottom, two lamps on top; current path pS"""
    return svgv("0 0 460 320", f'''<path d="M70 260 L70 60 L390 60 L390 260 L250 260 M210 260 L70 260" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <rect x="140" y="48" width="40" height="24" fill="#FFFDF6"/><rect x="280" y="48" width="40" height="24" fill="#FFFDF6"/>
      {lamp(160, 60, "L1")}{lamp(300, 60, "L2")}<rect x="214" y="240" width="32" height="40" fill="#FFFDF6"/>{cell(230, 260)}
      <path data-p="pS" d="M230 260 L70 260 L70 60 L390 60 L390 260 L230 260" fill="none"/>{label(230, 310, "series: one loop", size=20)}''')


def parallel():
    """two branches, each with its own lamp; current paths pP1, pP2"""
    return svgv("0 0 460 340", f'''<path d="M70 290 L70 50 L390 50 L390 290 L250 290 M210 290 L70 290 M70 160 L390 160" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <rect x="210" y="38" width="40" height="24" fill="#FFFDF6"/><rect x="210" y="148" width="40" height="24" fill="#FFFDF6"/>
      {lamp(230, 50, "L1")}{lamp(230, 160, "L2")}<rect x="214" y="270" width="32" height="40" fill="#FFFDF6"/>{cell(230, 290)}
      <path data-p="pP1" d="M230 290 L70 290 L70 50 L390 50 L390 290 L230 290" fill="none"/><path data-p="pP2" d="M230 290 L70 290 L70 160 L390 160 L390 290 L230 290" fill="none"/>
      {label(230, 334, "parallel: separate branches", size=20)}''')


def symbols():
    return svgv("0 0 460 300", f'''<g data-p="s1">{cell(80, 70)}<path d="M30 70 H70 M90 70 H130" stroke="{INK}" stroke-width="5"/>{label(80, 130, "cell", size=20)}</g>
      <g data-p="s2"><path d="M180 70 H220 M260 70 H300" stroke="{INK}" stroke-width="5"/>{lamp(240, 70, "x")}{label(240, 130, "lamp", size=20)}</g>
      <g data-p="s3"><path d="M330 70 H370 L410 46 M410 70 H440" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><circle cx="370" cy="70" r="5" fill="{INK}"/><circle cx="410" cy="70" r="5" fill="{INK}"/>{label(385, 130, "switch", size=20)}</g>
      <g data-p="s4"><path d="M160 220 H300" stroke="{INK}" stroke-width="5"/>{label(230, 270, "wire", size=20)}</g>''')


def light_up(art_id, lamps, paths, n=8, lap=3, rep="end", **k):
    from maths_video.prim import PA, FLOW
    return [PA(art_id, f"{l}g", [{"opacity": 0, "transform": "scale(.5)"}, {"opacity": 1, "transform": "scale(1)"}], 0.5, fill="both", nopoint=True, **k) for l in lamps] + \
           [FLOW(art_id, p, n=n, color=YEL, lap=lap, rep=rep, r=6, nopoint=True, **k) for p in paths]


def dim(art_id, lamps, **k):
    from maths_video.prim import PA
    return [PA(art_id, f"{l}g", [{"opacity": 1}, {"opacity": .35}], 0.6, fill="forwards", nopoint=True, **k) for l in lamps]


def lights_out(art_id, lamps, **k):
    from maths_video.prim import PA
    return [PA(art_id, f"{l}g", [{"opacity": 1}, {"opacity": 0}], 0.3, fill="forwards", nopoint=True, **k) for l in lamps]
