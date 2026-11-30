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


# ---------- satellites ----------
def sat_orbit():
    """the Earth with a satellite going round (part `sat`, turning about the Earth); `pull`: gravity arrow towards the Earth;
    `go`: its forwards speed; `fly`: the straight path it would take with no gravity"""
    cx, cy, r = 240, 210, 150
    return svgv("0 0 480 420", f'''<rect x="0" y="0" width="480" height="420" rx="20" fill="#14213D"/>
      <circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#C9CFDA" stroke-width="1.5" stroke-dasharray="6 6"/>
      <text x="{cx}" y="{cy + 34}" font-size="96" text-anchor="middle">🌍</text>
      <g data-p="sat"><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="none"/><text x="{cx}" y="{cy - r + 16}" font-size="40" text-anchor="middle">🛰️</text></g>
      <g data-p="arrows">{farrow("pull", cx, cy - r + 26, 0, 70, RED, "gravity", 8)}{farrow("go", cx + 24, cy - r, 110, 0, YEL, "fast", 8)}</g>
      <g data-p="fly"><path d="M{cx + 20} {cy - r} L470 {cy - r}" stroke="#fff" stroke-width="3" stroke-dasharray="8 8"/></g>''')


def circle_sat(art_id, lap=6, **k):
    from maths_video.prim import PA
    return PA(art_id, "sat", [{"transform": "rotate(0deg)"}, {"transform": "rotate(360deg)"}], lap, rep="end", ease="linear", fill="none", nopoint=True, **k)


# ---------- friction: a block on a smooth and a rough surface ----------
def slopes():
    """two floors: shiny (top) and rough (bottom); a sock slides far on the shiny one, a trainer stops soon on the rough one"""
    bumps = "".join(f'<path d="M{x} 300 l8 -10 l8 10" fill="none" stroke="{INK}" stroke-width="3"/>' for x in range(20, 460, 16))
    return svgv("0 0 480 340", f'''<rect x="10" y="130" width="460" height="14" fill="#CFE6FB" {SW}/>{label(470, 170, "shiny floor", size=18, anchor="end")}
      <rect x="10" y="300" width="460" height="14" fill="#C8925A" {SW}/>{bumps}{label(470, 336, "rough mat", size=18, anchor="end")}
      <g data-p="sock"><text x="50" y="128" font-size="56">🧦</text></g><g data-p="shoe"><text x="50" y="292" font-size="56">👟</text></g>
      <g data-p="fr">{farrow("frA", 140, 270, -60, 0, BLUE, "friction", 8)}</g>''')


def slide(art_id, p, dist, dur, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "translateX(0)"}, {"transform": f"translateX({dist}px)"}], dur, fill="both", ease="ease-out", **k)


# ---------- tug of war ----------
def tug():
    """a rope with a knot (part `rope` moves) and two pulls; `L`/`R` are the team arrows (scale to change size)"""
    return svgv("0 0 480 260", f'''<path d="M0 200 H480" stroke="{INK}" stroke-width="3"/><path d="M240 150 V210" stroke="{RED}" stroke-width="4" stroke-dasharray="6 6"/>
      <g data-p="rope"><path d="M60 140 H420" stroke="#C8925A" stroke-width="12" stroke-linecap="round"/><circle cx="240" cy="140" r="12" fill="{RED}" {SW}/>
      <text x="40" y="190" font-size="64" text-anchor="middle">🧍</text><text x="440" y="190" font-size="64" text-anchor="middle">🧍</text></g>
      {farrow("L", 200, 70, -140, 0, BLUE, "pull", 10)}{farrow("R", 280, 70, 140, 0, GREEN, "pull", 10)}''')


# ---------- magnets ----------
def bar(x, y, p, flip=False, w=170):
    a, b = ("S", "N") if flip else ("N", "S")
    ca, cb = (BLUE, RED) if flip else (RED, BLUE)
    return (f'<g data-p="{p}"><rect x="{x}" y="{y}" width="{w // 2}" height="54" fill="{ca}" {SW}/><rect x="{x + w // 2}" y="{y}" width="{w // 2}" height="54" fill="{cb}" {SW}/>'
            f'{label(x + w // 4, y + 37, a, size=28, fill="#fff")}{label(x + 3 * w // 4, y + 37, b, size=28, fill="#fff")}</g>')


def two_magnets(like=False):
    """two bar magnets facing each other: opposite poles (N…S) or like poles (N…N)"""
    return svgv("0 0 480 160", bar(20, 50, "mA", flip=True) + bar(290, 50, "mB", flip=not like) + f'<g data-p="sp">{label(240, 30, "", size=20)}</g>')


def snap(art_id, **k):
    from maths_video.prim import PA
    return [PA(art_id, "mA", [{"transform": "translateX(0)"}, {"transform": "translateX(50px)"}], 0.7, fill="both", ease="ease-in", **k),
            PA(art_id, "mB", [{"transform": "translateX(0)"}, {"transform": "translateX(-50px)"}], 0.7, fill="both", ease="ease-in", nopoint=True, **k)]


def push_apart(art_id, **k):
    from maths_video.prim import PA
    return [PA(art_id, "mA", [{"transform": "translateX(40px)"}, {"transform": "translateX(-10px)"}], 0.6, fill="both", ease="ease-out", **k),
            PA(art_id, "mB", [{"transform": "translateX(-40px)"}, {"transform": "translateX(10px)"}], 0.6, fill="both", ease="ease-out", nopoint=True, **k)]


def field():
    """a bar magnet with field lines from pole to pole (parts fl0…fl5 to draw on); paper clips hang from the ends (`clips`)"""
    lines = "".join(f'<path data-p="fl{i}" d="M150 {200 - s * 6} C150 {200 - s * 30} 330 {200 - s * 30} 330 {200 - s * 6}" fill="none" stroke="#8A94A6" stroke-width="2.5"/>' for i, s in enumerate((1, 2.2, 3.6, -1, -2.2, -3.6)))
    clips = "".join(f'<path d="M{x} {232 + j * 26} h10 v20 h-10 z" fill="none" stroke="#7D8DA5" stroke-width="4"/>' for x in (112, 360) for j in range(4))
    return svgv("40 40 400 320", f'{lines}{bar(150, 173, "mag", w=180)}<g data-p="clips">{clips}</g><g data-p="mid"><path d="M236 232 h10 v20 h-10 z" fill="none" stroke="#7D8DA5" stroke-width="4"/></g>')


def tray():
    """objects on a tray; the magnetic ones (clip, key) jump to the magnet"""
    items = (("clip", "📎", 80), ("key", "🔑", 170), ("coin", "🪙", 260), ("pencil", "✏️", 340), ("spoon", "🥄", 420))
    it = "".join(f'<g data-p="{p}"><text x="{x}" y="290" font-size="52" text-anchor="middle">{e}</text></g>' for p, e, x in items)
    return svgv("0 0 480 330", f'<rect x="20" y="300" width="440" height="16" rx="6" fill="#C8925A" {SW}/><g data-p="mg"><text x="240" y="90" font-size="76" text-anchor="middle">🧲</text></g>{it}')


def pick(art_id, p, x, **k):
    """item p (at x) jumps up to the magnet"""
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "translate(0,0)"}, {"transform": f"translate({240 - x}px,-190px)"}], 0.6, fill="both", ease="ease-in", **k)


# ---------- one loop with a switch, an optional second cell, or wires dipped in water (Stage 4 Unit 6) ----------
def switch_loop(second=False, water=False):
    """a battery (bottom), a lamp (right) and a switch (top) in one loop. Parts: lever (the switch arm, turns at its hinge), L1/L1g (lamp, glow),
    cell2 (a second cell), big (an extra, brighter glow), pLoop (current path). water=True puts a beaker of water in the top gap instead of a switch."""
    top = (f'<path d="M70 70 L200 70 M290 70 L410 70" stroke="{INK}" stroke-width="5"/><path d="M200 70 L200 180 M290 70 L290 180" stroke="{INK}" stroke-width="5"/>'
           f'<path d="M180 120 L180 220 Q180 232 192 232 L298 232 Q310 232 310 220 L310 120" fill="none" {SW}/><rect x="183" y="150" width="124" height="79" fill="#CFE6FB"/>'
           f'{label(245, 262, "salty water", size=19)}') if water else \
          (f'<path d="M70 70 L200 70 M270 70 L410 70" stroke="{INK}" stroke-width="5"/><circle cx="200" cy="70" r="7" fill="{INK}"/><circle cx="270" cy="70" r="7" fill="{INK}"/>'
           f'<g data-p="lever" data-o="0% 50%"><path d="M200 70 L272 70" stroke="{RED}" stroke-width="7" stroke-linecap="round"/></g>')
    c2 = f'<g data-p="cell2">{cell(300, 270)}<path d="M246 270 H294" stroke="{INK}" stroke-width="5"/></g>' if second else ""
    return svgv("0 0 480 330", f'''{top}<path d="M410 70 L410 270 L{320 if second else 250} 270 M210 270 L70 270 L70 70" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      {c2}<rect x="214" y="246" width="32" height="48" fill="#FFFDF6"/>{cell(230, 270)}{label(230, 318, "battery", size=19)}
      <rect x="398" y="150" width="24" height="40" fill="#FFFDF6"/>{lamp(410, 170, "L1")}
      <g data-p="big" data-o="50% 50%"><circle cx="410" cy="170" r="58" fill="{YEL}" opacity=".45"/></g>
      <path data-p="pLoop" d="M230 270 L70 270 L70 70 L410 70 L410 270 L230 270" fill="none"/>''')


def close(art_id, **k):
    """the switch arm drops down into the open position… or closes the gap (from open)"""
    from maths_video.prim import PA
    return PA(art_id, "lever", [{"transform": "rotate(-35deg)"}, {"transform": "rotate(0deg)"}], 0.4, fill="both", **k)


def open_(art_id, **k):
    from maths_video.prim import PA
    return PA(art_id, "lever", [{"transform": "rotate(0deg)"}, {"transform": "rotate(-35deg)"}], 0.4, fill="both", **k)


# ---------- pushes, pulls and falling (Stage 3 Unit 5) ----------
def box_forces():
    """a box on the floor with a push arrow from the left (`push`) and a pull rope to the right (`pull`); the box (`bx`) slides"""
    return svgv("0 0 480 300", f'''<path d="M0 250 H480" stroke="{INK}" stroke-width="4"/>
      <g data-p="bx"><rect x="190" y="150" width="100" height="100" rx="6" fill="#C8925A" {SW}/><path d="M190 190 H290" stroke="#8B6B4E" stroke-width="4"/>
        {farrow("push", 80, 200, 100, 0, RED, "push", 10)}<g data-p="rope"><path d="M290 200 L380 200" stroke="#8B6B4E" stroke-width="6"/></g>{farrow("pull", 380, 200, 80, 0, BLUE, "pull", 10)}</g>''')


def slide_box(art_id, dx, **k):
    from maths_video.prim import PA
    return PA(art_id, "bx", [{"transform": "translateX(0)"}, {"transform": f"translateX({dx}px)"}], 1.2, fill="both", ease="ease-out", **k)


def throw_up(named=True):
    """a ball thrown up and falling back (path pBall); a gravity arrow (`g`) points down to the ground"""
    return svgv("0 0 480 330", f'''<path d="M0 300 H480" stroke="{INK}" stroke-width="4"/><rect x="0" y="300" width="480" height="30" fill="#9BCB7A"/>
      <text x="120" y="296" font-size="80" text-anchor="middle">🧒</text>
      <path data-p="pBall" d="M150 220 C200 -40 320 -40 360 280" fill="none"/>
      {farrow("g", 420, 80, 0, 140, RED, "gravity" if named else "", 9, -1)}''')


def ball_fly(art_id, **k):
    from maths_video.prim import FLOW
    return FLOW(art_id, "pBall", n=1, color=RED, lap=2.2, fade=True, r=16, rep=1, ease="ease-in-out", nopoint=True, **k)
