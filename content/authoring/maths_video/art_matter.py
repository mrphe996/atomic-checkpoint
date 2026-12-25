# -*- coding: utf-8 -*-
"""Moving drawings about materials, heat, electricity and changes (Science Stages 3–6). Same rules as art_body.py:
parts carry data-p, and a data-p element never carries its own transform attribute."""
import math, random
from maths_video.art_body import svg, label, INK, RED, BLUE, SKIN, YEL, GREEN, SW
GREY, WATER, FLAME, METAL, WOOD = "#8A94A6", "#CFE6FB", "#FF9A2E", "#B8C2CF", "#C8925A"


def svgv(vb, body):
    """an SVG cropped to the viewBox vb ("x y w h"), so the drawing fills its box"""
    return f'<svg viewBox="{vb}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def _mk(i, c):
    return f'<marker id="{i}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>'


def arrow(p, d, c=INK, w=5):
    return f'<defs>{_mk("am" + p, c)}</defs><path data-p="{p}" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" marker-end="url(#am{p})"/>'


def flame(cx, cy, k=1, p="flame"):
    return (f'<g data-p="{p}" data-o="50% 100%"><path d="M{cx} {cy - 70 * k} C{cx + 34 * k} {cy - 30 * k} {cx + 30 * k} {cy} {cx} {cy} C{cx - 30 * k} {cy} {cx - 34 * k} {cy - 30 * k} {cx} {cy - 70 * k} Z" fill="{FLAME}" {SW}/>'
            f'<path d="M{cx} {cy - 36 * k} C{cx + 14 * k} {cy - 16 * k} {cx + 12 * k} {cy} {cx} {cy} C{cx - 12 * k} {cy} {cx - 14 * k} {cy - 16 * k} {cx} {cy - 36 * k} Z" fill="{YEL}"/></g>')


def flicker(art_id, p="flame", **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "scale(1,1)"}, {"transform": "scale(.92,1.12)"}], 0.35, rep="end", dir="alternate", fill="none", nopoint=True, **k)


# ---------- particles in a box: solid, liquid, gas ----------
def particles(state, w=300, h=260, col=BLUE, n=None, p="parts"):
    """a box of particles; state solid / liquid / gas. Each particle is a part `pt` (animate them together with stag)."""
    random.seed(7)
    if state == "solid":
        pos = [(40 + c * 44, 70 + r * 44) for r in range(4) for c in range(5)]
    elif state == "liquid":
        pos = [(36 + (c * 44 + (r % 2) * 20) % 230, 100 + r * 38 + random.randint(-6, 6)) for r in range(4) for c in range(5)]
    else:
        pos = [(random.randint(30, w - 30), random.randint(40, h - 30)) for _ in range(n or 9)]
    dots = "".join(f'<g data-p="pt"><circle cx="{x}" cy="{y}" r="17" fill="{col}" stroke="{INK}" stroke-width="3"/></g>' for x, y in pos)
    paths = "".join(f'<path data-p="gp{i}" d="M{x} {y} L{min(w - 25, max(25, x + random.randint(-120, 120)))} {min(h - 25, max(30, y + random.randint(-110, 110)))} L{min(w - 25, max(25, x + random.randint(-120, 120)))} {min(h - 25, max(30, y + random.randint(-110, 110)))} Z" fill="none"/>' for i, (x, y) in enumerate(pos)) if state == "gas" else ""
    return svg(w, h + 40, f'<rect x="6" y="6" width="{w - 12}" height="{h - 6}" rx="14" fill="#fff" {SW}/>{"" if state == "gas" else dots}{paths}{label(w / 2, h + 34, state, size=24)}')


def jiggle(art_id, state, **k):
    """solid: vibrate in place; liquid: slide about; gas: fly everywhere"""
    from maths_video.prim import PA, FLOW
    if state == "solid":
        return [PA(art_id, "pt", [{"transform": "translate(-3px,0)"}, {"transform": "translate(3px,2px)"}], 0.18, rep="end", dir="alternate", stag=0.03, fill="none", nopoint=True, **k)]
    if state == "liquid":
        return [PA(art_id, "pt", [{"transform": "translate(0,0)"}, {"transform": "translate(16px,-6px)"}, {"transform": "translate(-12px,4px)"}, {"transform": "translate(0,0)"}], 2.4, rep="end", stag=0.13, fill="none", nopoint=True, **k)]
    return [FLOW(art_id, f"gp{i}", n=1, color=BLUE, lap=1.4 + (i % 3) * 0.3, rep="end", r=16, nopoint=True, **k) for i in range(9)]


# ---------- heating water: a pan on a flame, bubbles and steam ----------
def pan(thermo=True):
    bub = "".join(f'<path data-p="pB{i}" d="M{x} 236 L{x + (i % 2) * 8 - 4} 150" fill="none"/>' for i, x in enumerate((120, 160, 200, 240, 280)))
    steam = "".join(f'<path data-p="pS{i}" d="M{x} 120 C{x - 20} 90 {x + 20} 60 {x} 20" fill="none"/>' for i, x in enumerate((140, 200, 260)))
    th = (f'<g data-p="thermo"><rect x="318" y="20" width="26" height="210" rx="13" fill="#fff" {SW}/><circle cx="331" cy="236" r="20" fill="{RED}" {SW}/>'
          f'<g data-p="mercury" data-o="50% 100%"><rect x="324" y="40" width="14" height="196" fill="{RED}"/></g></g>') if thermo else ""
    return svg(420, 360, f'''
      <path d="M70 140 L350 140 L330 250 Q330 262 316 262 L104 262 Q90 262 90 250 Z" fill="{METAL}" {SW}/>
      <rect x="92" y="150" width="236" height="104" fill="{WATER}"/>
      <g data-p="water" data-o="50% 100%"><rect x="92" y="150" width="236" height="104" fill="{WATER}"/></g>
      <path d="M350 148 L410 140" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>
      {bub}{steam}{th}
      <rect x="110" y="300" width="200" height="16" rx="6" fill="{GREY}" {SW}/>
      {flame(160, 296, .8, "flame")}{flame(210, 296, .9, "flame")}{flame(260, 296, .8, "flame")}''')


def boil(art_id, strong=True, **k):
    from maths_video.prim import FLOW
    acts = [flicker(art_id, **k)]
    acts += [FLOW(art_id, f"pB{i}", n=3 if strong else 1, color="#fff", lap=1.1 if strong else 2.4, fade=True, rep="end", r=9 if strong else 6, nopoint=True, **k) for i in range(5)]
    acts += [FLOW(art_id, f"pS{i}", n=2, color="#E8EEF6", lap=2.2, fade=True, rep="end", r=12, nopoint=True, **k) for i in range(3)] if strong else []
    return acts


def heat_to(art_id, frac, dur=2.0, **k):
    """the thermometer's red line rises to frac (0–1) of its height"""
    from maths_video.prim import PA
    return PA(art_id, "mercury", [{"transform": "scaleY(.15)"}, {"transform": f"scaleY({frac})"}], dur, fill="both", **k)


def melt_scale():
    """a tall thermometer with the melting points of ice, chocolate, wax and iron marked"""
    marks = ((0, 290, "ice 0 °C", "🧊"), (1, 222, "chocolate 34 °C", "🍫"), (2, 160, "wax 60 °C", "🕯️"), (3, 70, "water boils 100 °C", "♨️"))
    m = "".join(f'<g data-p="m{i}"><path d="M120 {y} H160" stroke="{INK}" stroke-width="4"/>{label(170, y + 8, t, size=22, anchor="start")}<text x="60" y="{y + 12}" font-size="32" text-anchor="middle">{e}</text></g>' for i, y, t, e in marks)
    return svgv("20 14 420 362", f'''<rect x="88" y="30" width="32" height="290" rx="16" fill="#fff" {SW}/><circle cx="104" cy="330" r="26" fill="{RED}" {SW}/>
      <g data-p="mercury" data-o="50% 100%"><rect x="96" y="50" width="16" height="282" fill="{RED}"/></g>{m}''')


# ---------- conduction: a metal rod in a flame; heat creeps along ----------
def rod(handle=False):
    parts = "".join(f'<g data-p="rp"><circle cx="{x}" cy="{y}" r="9" fill="#6B7A90"/></g>' for x in range(70, 400, 32) for y in (148, 172))
    h = f'<g data-p="handle"><rect x="300" y="140" width="140" height="40" rx="18" fill="{BLUE}" {SW}/>{label(370, 216, "plastic handle", size=19)}</g>' if handle else ""
    return svgv("20 96 440 186", f'''<rect x="40" y="136" width="{270 if handle else 380}" height="48" rx="10" fill="{METAL}" {SW}/>
      <g data-p="hot" data-o="0% 50%"><rect x="40" y="136" width="{270 if handle else 380}" height="48" rx="10" fill="{RED}" opacity=".75"/></g>
      {parts}{h}{flame(70, 260, 1.1, "flame")}{label(60, 120, "hot end", size=19, fill=RED)}
      {"" if handle else label(400, 120, "cold end", size=19, fill=BLUE)}''')


def conduct(art_id, dur=4, **k):
    from maths_video.prim import PA
    return [flicker(art_id, **k), PA(art_id, "hot", [{"transform": "scaleX(.05)"}, {"transform": "scaleX(1)"}], dur, fill="both", ease="linear", **k),
            PA(art_id, "rp", [{"transform": "translate(-2px,-2px)"}, {"transform": "translate(2px,2px)"}], 0.15, rep="end", dir="alternate", stag=0.08, fill="none", nopoint=True, **k)]


# ---------- testing materials in a circuit ----------
P_WIRE = "M70 250 L70 70 L230 70 M290 70 L430 70 L430 250 L330 250 M170 250 L70 250"


def tester():
    """battery, bulb and a gap (x 230–290 at the top) where each test material goes; current flows along pWire when it conducts"""
    return svgv("40 16 440 284", f'''
      <path d="{P_WIRE}" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <g><rect x="170" y="226" width="160" height="50" rx="8" fill="#3D4A66" {SW}/><rect x="330" y="240" width="14" height="22" fill="{GREY}" {SW}/>{label(250, 260, "battery", size=19, fill="#fff")}</g>
      <g data-p="glow" data-o="50% 50%"><circle cx="430" cy="150" r="54" fill="{YEL}" opacity=".55"/></g>
      <circle cx="430" cy="150" r="30" fill="#FFF8DC" {SW}/><path d="M418 150 q6 -12 12 0 t12 0" fill="none" stroke="{INK}" stroke-width="3"/>
      <g data-p="clip"><rect x="216" y="60" width="88" height="20" rx="10" fill="none" stroke="#7D8DA5" stroke-width="7"/>{label(260, 40, "paper clip", size=19)}</g>
      <g data-p="stick"><rect x="214" y="58" width="92" height="24" rx="10" fill="{WOOD}" {SW}/>{label(260, 40, "lolly stick", size=19)}</g>
      <g data-p="ruler"><rect x="212" y="58" width="96" height="24" rx="3" fill="#7BC6E8" {SW}/>{label(260, 40, "plastic ruler", size=19)}</g>
      <g data-p="copper"><path d="M222 70 H298" stroke="#C8742E" stroke-width="10" stroke-linecap="round"/>{label(260, 40, "copper wire", size=19)}</g>
      <g data-p="band"><ellipse cx="260" cy="70" rx="38" ry="12" fill="none" stroke="#E0483E" stroke-width="7"/>{label(260, 40, "rubber band", size=19)}</g>
      <g data-p="dots"><path data-p="pWire" d="M70 250 L70 70 L430 70 L430 250 L70 250" fill="none"/></g>''')


def test_with(art_id, item, conducts, **k):
    """show one material in the gap; the lamp lights and current flows only if it conducts"""
    from maths_video.prim import PA, FLOW, SHOW
    acts = [SHOW(art_id, item, pt=True, **k)]
    if conducts:
        acts += [PA(art_id, "glow", [{"opacity": 0, "transform": "scale(.6)"}, {"opacity": 1, "transform": "scale(1)"}], 0.6, fill="forwards", nopoint=True, **k),
                 FLOW(art_id, "pWire", n=10, color=YEL, lap=3, rep="end", r=7, nopoint=True, **k)]
    else: acts.append(PA(art_id, "dots", [{"opacity": 1}, {"opacity": 0}], 0.3, fill="forwards", nopoint=True, **k))   # the current of the conductor before it stops
    return acts


# ---------- dissolving ----------
def beaker(label_text="water", w=320, col=WATER, salt=True):
    sx = [(150 + (i % 4) * 22, 268 - (i // 4) * 20) for i in range(8)]
    grains = "".join(f'<g data-p="grain"><rect x="{x - 9}" y="{y - 9}" width="18" height="18" rx="3" fill="#fff" stroke="{INK}" stroke-width="2.5"/></g>' for x, y in sx) if salt else ""
    random.seed(3)
    spread = "".join(f'<path data-p="pD{i}" d="M{x} {y} L{random.randint(80, 250)} {random.randint(130, 270)}" fill="none"/>' for i, (x, y) in enumerate(sx)) if salt else ""
    return svg(w, 340, f'''<g data-p="liquid" data-o="50% 100%"><path d="M62 110 L62 280 Q62 296 78 296 L242 296 Q258 296 258 280 L258 110 Z" fill="{col}"/></g>
      {grains}{spread}<path d="M50 40 L60 50 L60 282 Q60 300 80 300 L240 300 Q260 300 260 282 L260 50 L270 40" fill="none" {SW}/>
      <g data-p="spoon" data-o="50% 0%"><path d="M200 10 L170 240" stroke="{GREY}" stroke-width="9" stroke-linecap="round"/><ellipse cx="168" cy="250" rx="14" ry="9" fill="{GREY}"/></g>
      {label(160, 334, label_text, size=22)}''')


def dissolve(art_id, dur=3, **k):
    """the salt grains break up and spread out between the water particles; the spoon stirs"""
    from maths_video.prim import PA, FLOW
    return [PA(art_id, "spoon", [{"transform": "rotate(-12deg)"}, {"transform": "rotate(12deg)"}], 0.5, rep=int(dur / 0.5) + 2, dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, "grain", [{"opacity": 1, "transform": "scale(1)"}, {"opacity": 0, "transform": "scale(.3)"}], dur, stag=dur / 12, fill="forwards", nopoint=True, **k)] + \
           [FLOW(art_id, f"pD{i}", n=3, color="#fff", lap=dur * 1.4, fade=True, rep="end", r=5, nopoint=True, **k) for i in range(8)]


def dish():
    """salty water in a dish under the Sun: the water goes, the crystals stay"""
    xt = "".join(f'<g data-p="xtal"><rect x="{x}" y="{214 - (x % 3) * 4}" width="14" height="14" fill="#fff" stroke="{INK}" stroke-width="2" transform="rotate(0)"/></g>' for x in range(110, 330, 26))
    ev = "".join(f'<path data-p="pE{i}" d="M{x} 200 C{x - 16} 160 {x + 16} 120 {x} 70" fill="none"/>' for i, x in enumerate((150, 220, 290)))
    return svg(440, 300, f'''<g data-p="sun" data-o="50% 50%"><circle cx="380" cy="60" r="34" fill="{YEL}" {SW}/></g>
      <g data-p="liquid" data-o="50% 100%"><path d="M96 200 L344 200 L330 232 L110 232 Z" fill="{WATER}"/></g>{xt}{ev}
      <path d="M80 196 L360 196 L336 240 Q332 248 322 248 L118 248 Q108 248 104 240 Z" fill="none" {SW}/>''')


def evaporate(art_id, dur=4, **k):
    from maths_video.prim import PA, FLOW, SHOW
    return [PA(art_id, "liquid", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.02)"}], dur, fill="forwards", nopoint=True, **k),
            SHOW(art_id, "xtal", stag=dur / 10, dur=0.4, nopoint=True, **k), PA(art_id, "sun", [{"transform": "rotate(0)"}, {"transform": "rotate(30deg) scale(1.1)"}], 1, rep="end", dir="alternate", fill="none", nopoint=True, **k)] + \
           [FLOW(art_id, f"pE{i}", n=2, color="#9ED3F2", lap=2, fade=True, rep=max(1, int(dur / 2)), r=6, nopoint=True, **k) for i in range(3)]


# ---------- chemical reactions ----------
def fizz_bottle():
    bub = "".join(f'<path data-p="pF{i}" d="M{x} 300 L{x + 6} 170" fill="none"/>' for i, x in enumerate((150, 175, 200, 225, 250)))
    return svg(400, 360, f'''<g data-p="balloon" data-o="50% 100%"><ellipse cx="200" cy="70" rx="50" ry="56" fill="#F47C7C" {SW}/></g>
      <path d="M160 130 L160 150 C110 170 110 190 110 210 L110 320 Q110 336 126 336 L274 336 Q290 336 290 320 L290 210 C290 190 290 170 240 150 L240 130 Z" fill="#E8F4FF" fill-opacity=".8" {SW}/>
      <g data-p="vinegar" data-o="50% 100%"><rect x="114" y="250" width="172" height="82" fill="#F6E9B8"/></g>{bub}
      {label(200, 296, "vinegar", size=20)}<g data-p="soda">{label(200, 230, "+ baking soda", size=20)}</g>''')


def fizz(art_id, **k):
    from maths_video.prim import PA, FLOW
    return [FLOW(art_id, f"pF{i}", n=4, color="#fff", lap=1.0, fade=True, rep="end", r=8, nopoint=True, **k) for i in range(5)] + \
           [PA(art_id, "balloon", [{"transform": "scale(.2)"}, {"transform": "scale(1)"}], 4, fill="both", **k)]


def toast():
    return svg(320, 300, f'''<path d="M60 120 C40 60 120 40 160 70 C200 40 280 60 260 120 L250 260 L70 260 Z" fill="#E9B872" {SW}/>
      <g data-p="burn"><path d="M60 120 C40 60 120 40 160 70 C200 40 280 60 260 120 L250 260 L70 260 Z" fill="#2B2018" {SW}/></g>
      <path data-p="pSm0" d="M120 60 C100 20 140 -10 120 -40" fill="none"/><path data-p="pSm1" d="M200 60 C220 20 180 -10 200 -40" fill="none"/>''')


def bike():
    return svg(460, 300, f'''<circle cx="110" cy="200" r="70" fill="none" {SW}/><circle cx="350" cy="200" r="70" fill="none" {SW}/>
      <path d="M110 200 L200 120 L330 120 L350 200 M200 120 L240 200 L110 200 M240 200 L330 120 M200 120 L190 90 M330 120 L320 80 L350 80" fill="none" stroke="{METAL}" stroke-width="12" stroke-linecap="round"/>
      <g data-p="rust"><path d="M110 200 L200 120 L330 120 L350 200 M200 120 L240 200 L110 200 M240 200 L330 120" fill="none" stroke="#B5561F" stroke-width="12" stroke-linecap="round" stroke-dasharray="14 10"/></g>
      <path data-p="pRain0" d="M80 -10 L60 120" fill="none"/><path data-p="pRain1" d="M240 -10 L220 110" fill="none"/><path data-p="pRain2" d="M400 -10 L380 120" fill="none"/>''')


def candle():
    return svg(240, 320, f'''<rect x="90" y="140" width="60" height="160" rx="8" fill="#F6F1E6" {SW}/><path d="M120 140 L120 120" stroke="{INK}" stroke-width="4"/>
      {flame(120, 122, .9, "flame")}<path data-p="pSm0" d="M120 50 C100 20 140 -10 120 -40" fill="none"/>''')


def swap():
    """reactant particles part and join up again in new pairs: new substances"""
    return svg(460, 260, f'''
      <g data-p="a1"><circle cx="60" cy="130" r="26" fill="{RED}" {SW}/></g><g data-p="b1"><circle cx="110" cy="130" r="26" fill="{BLUE}" {SW}/></g>
      <g data-p="a2"><circle cx="190" cy="130" r="26" fill="{YEL}" {SW}/></g><g data-p="b2"><circle cx="240" cy="130" r="26" fill="{GREEN}" {SW}/></g>
      {arrow("ar", "M275 130 L320 130")}{label(150, 210, "reactants", size=22)}<g data-p="lp">{label(390, 210, "products", size=22)}</g>''')


def react_swap(art_id, **k):
    """red joins yellow and blue joins green, on the right of the arrow"""
    from maths_video.prim import PA
    mv = lambda p, dx, dy: PA(art_id, p, [{"transform": "translate(0,0)"}, {"transform": f"translate({dx}px,{dy}px)"}], 1.6, fill="forwards", nopoint=True, **k)
    return [mv("a1", 300, -40), mv("a2", 200, -40), mv("b1", 250, 40), mv("b2", 150, 40)]


def cable():
    """an electric wire cut open: a copper core inside a plastic coat; electricity flows only in the copper"""
    return svgv("0 0 460 220", f'''<rect x="20" y="60" width="400" height="100" rx="50" fill="#F2C94C" {SW}/>
      <g data-p="coat"><rect x="20" y="60" width="400" height="100" rx="50" fill="#F2C94C" stroke="none"/></g>
      <rect x="40" y="92" width="400" height="36" rx="18" fill="#C8742E" {SW}/><path data-p="pCore" d="M50 110 L430 110" fill="none"/>
      <g data-p="lCore">{label(240, 52, "copper core: a conductor", size=20)}</g><g data-p="lCoat">{label(220, 196, "plastic coat: an insulator", size=20)}</g>''')


def sand_beaker():
    """sand stirred into water sinks to the bottom: it does not dissolve"""
    falls = "".join(f'<path data-p="pSand{i}" d="M{x} 120 L{x + (i % 3 - 1) * 10} 282" fill="none"/>' for i, x in enumerate(range(90, 240, 20)))
    pile = "".join(f'<circle cx="{x}" cy="{286 - (x * 7 % 5)}" r="7" fill="#D9A55B" stroke="{INK}" stroke-width="1.5"/>' for x in range(74, 250, 11))
    return svg(320, 340, f'''<path d="M62 110 L62 280 Q62 296 78 296 L242 296 Q258 296 258 280 L258 110 Z" fill="{WATER}"/>{falls}
      <g data-p="pile">{pile}</g><path d="M50 40 L60 50 L60 282 Q60 300 80 300 L240 300 Q260 300 260 282 L260 50 L270 40" fill="none" {SW}/>{label(160, 334, "sand + water", size=22)}''')


def sink_sand(art_id, **k):
    from maths_video.prim import FLOW, SHOW
    return [FLOW(art_id, f"pSand{i}", n=2, color="#D9A55B", lap=2.2, fade=True, rep=2, r=7, ease="ease-in", nopoint=True, **k) for i in range(8)] + [SHOW(art_id, "pile", dur=3, **k)]


# ---------- condensation and the water cycle ----------
def cold_glass():
    """a cold glass; water vapour (dots along pV*) drifts in and drops (`drop`) appear on the outside"""
    drops = "".join(f'<g data-p="drop"><path d="M{x} {y} q-7 12 0 16 q7 -4 0 -16 Z" fill="#9ED3F2" stroke="{INK}" stroke-width="1.5"/></g>' for x, y in ((122, 120), (150, 170), (128, 220), (262, 110), (240, 160), (270, 230), (200, 250), (176, 130)))
    vap = "".join(f'<path data-p="pV{i}" d="M{x0} {y0} L{x1} {y1}" fill="none"/>' for i, (x0, y0, x1, y1) in enumerate(((10, 80, 116, 140), (10, 220, 120, 210), (390, 90, 270, 130), (390, 230, 270, 220))))
    return svg(400, 320, f'''<path d="M110 60 L290 60 L270 290 Q268 300 256 300 L144 300 Q132 300 130 290 Z" fill="#E8F4FF" {SW}/>
      <rect x="140" y="110" width="120" height="180" fill="#BFE3F7"/><rect x="160" y="80" width="40" height="40" rx="6" fill="#fff" stroke="{INK}" stroke-width="2.5"/>
      {vap}{drops}''')


def condense(art_id, **k):
    from maths_video.prim import FLOW, SHOW
    return [FLOW(art_id, f"pV{i}", n=3, color="#C9D6E3", lap=2, fade=True, rep=2, r=7, nopoint=True, **k) for i in range(4)] + [SHOW(art_id, "drop", stag=0.35, dur=0.4, **k)]


def water_cycle():
    """sun, sea, vapour rising (pUp*), a cloud forming (`cloud`) and rain falling (pRain*)"""
    up = "".join(f'<path data-p="pUp{i}" d="M{x} 300 C{x - 20} 240 {x + 20} 180 {x + 60} 110" fill="none"/>' for i, x in enumerate((80, 140, 200)))
    rain = "".join(f'<path data-p="pRain{i}" d="M{x} 130 L{x - 14} 300" fill="none"/>' for i, x in enumerate((330, 370, 410)))
    return svg(480, 360, f'''<g data-p="sun" data-o="50% 50%"><circle cx="60" cy="60" r="36" fill="{YEL}" {SW}/></g>
      <path d="M0 300 Q60 290 120 300 T240 300 L240 360 L0 360 Z" fill="{WATER}" {SW}/>{label(110, 345, "sea", size=20)}
      <path d="M240 360 L300 280 L480 280 L480 360 Z" fill="#9BCB7A" {SW}/>
      <g data-p="cloud" data-o="50% 50%"><path d="M270 120 a30 30 0 0 1 40 -40 a40 40 0 0 1 72 0 a30 30 0 0 1 30 40 Z" fill="#fff" {SW}/></g>{up}{rain}''')


def cycle(art_id, **k):
    from maths_video.prim import PA, FLOW, SHOW
    return [PA(art_id, "sun", [{"transform": "scale(1)"}, {"transform": "scale(1.12)"}], 1, rep="end", dir="alternate", fill="none", nopoint=True, **k)] + \
           [FLOW(art_id, f"pUp{i}", n=2, color="#9ED3F2", lap=2.4, fade=True, rep="end", r=7, nopoint=True, **k) for i in range(3)] + \
           [SHOW(art_id, "cloud", dur=1.5, **k)]


def rain(art_id, **k):
    from maths_video.prim import FLOW
    return [FLOW(art_id, f"pRain{i}", n=3, color=BLUE, lap=1, rep="end", r=5, shape="sq", nopoint=True, **k) for i in range(3)]


# ---------- liquids take the shape of their container ----------
def containers():
    """a tall glass (liquid `lqG`) and a wide bowl (liquid `lqB`) filling up, and a brick (`brick`) that keeps its shape"""
    return svg(480, 300, f'''
      <g data-p="lqG" data-o="50% 100%"><path d="M64 120 L176 120 L166 268 L74 268 Z" fill="#FFB547"/></g>
      <path d="M56 40 L184 40 L168 276 L72 276 Z" fill="none" {SW}/>
      <g data-p="lqB" data-o="50% 100%"><path d="M214 220 L446 220 C440 262 400 276 330 276 C260 276 220 262 214 220 Z" fill="#FFB547"/></g>
      <path d="M200 190 L460 190 C456 262 410 286 330 286 C250 286 204 262 200 190 Z" fill="none" {SW}/>
      <g data-p="brick"><rect x="290" y="80" width="90" height="50" rx="4" fill="#C8573E" {SW}/></g>''')


def fill(art_id, p, dur=1.5, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "scaleY(0)"}, {"transform": "scaleY(1)"}], dur, fill="both", **k)


# ---------- separating mixtures: sieve, filter, magnet (Stage 3 Unit 2) ----------
def sieve():
    """a sieve over a bowl: small bits fall through (pF0…pF5), big pebbles (`big`) stay; the sieve (`sv`) shakes"""
    big = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="#9A8F84" {SW}/>' for x, y in ((180, 104), (230, 96), (280, 106), (210, 120), (255, 122)))
    holes = "".join(f'<circle cx="{x}" cy="136" r="3" fill="{INK}"/>' for x in range(150, 330, 18))
    falls = "".join(f'<path data-p="pF{i}" d="M{x} 140 L{x + (i % 2) * 6 - 3} 280" fill="none"/>' for i, x in enumerate(range(170, 320, 26)))
    return svgv("0 40 480 300", f'''<path d="M120 270 Q120 320 240 320 Q360 320 360 270 Z" fill="#E9D7A8" {SW}/>
      <g data-p="pile"><path d="M170 296 Q240 270 310 296 Z" fill="#E6C98A"/></g>{falls}
      <g data-p="sv"><path d="M130 130 L350 130 Q330 170 240 170 Q150 170 130 130 Z" fill="#C9D2DE" fill-opacity=".6" {SW}/>{holes}<g data-p="big">{big}</g>
        <path d="M350 130 L440 110" stroke="{INK}" stroke-width="10" stroke-linecap="round"/></g>''')


def shake(art_id, **k):
    from maths_video.prim import PA, FLOW, SHOW
    return [PA(art_id, "sv", [{"transform": "translateX(-8px)"}, {"transform": "translateX(8px)"}], 0.2, rep=14, dir="alternate", fill="none", nopoint=True, **k)] + \
           [FLOW(art_id, f"pF{i}", n=3, color="#E6C98A", lap=1.2, fade=True, rep=3, r=5, nopoint=True, **k) for i in range(6)] + [SHOW(art_id, "pile", dur=2.5, **k)]


def funnel():
    """a funnel with filter paper over a jar: muddy water (`mud`) stays in the paper, clean drops fall (pDrip) and the jar fills (`clean`)"""
    return svgv("0 0 480 360", f'''<path d="M170 210 L170 330 Q170 344 184 344 L296 344 Q310 344 310 330 L310 210" fill="none" {SW}/>
      <g data-p="clean" data-o="50% 100%"><rect x="173" y="270" width="134" height="71" fill="#CFE6FB"/></g>
      <path d="M140 40 L340 40 L254 170 L254 220 L226 220 L226 170 Z" fill="#fff" fill-opacity=".7" {SW}/>
      <path d="M156 50 L324 50 L246 168 L234 168 Z" fill="#F6F1E6" stroke="#B9AFA0" stroke-width="3"/>
      <g data-p="mud" data-o="50% 100%"><path d="M180 70 L300 70 L246 150 L234 150 Z" fill="#8B6B4E"/></g>
      <path data-p="pDrip" d="M240 222 L240 300" fill="none"/>
      <g data-p="lP">{label(380, 100, "filter paper", size=19, anchor="start")}</g>''')


def drip(art_id, **k):
    from maths_video.prim import PA, FLOW
    return [FLOW(art_id, "pDrip", n=2, color="#7FB8F0", lap=0.9, fade=True, rep="end", r=7, shape="sq", nopoint=True, **k),
            PA(art_id, "clean", [{"transform": "scaleY(0)"}, {"transform": "scaleY(1)"}], 4, fill="both", **k)]


def magnet_sand():
    """sand with grey iron bits (`iron`); a magnet (`mg`) swoops over and the iron jumps up to it"""
    import random
    random.seed(9)
    sand = "".join(f'<circle cx="{random.randint(90, 390)}" cy="{random.randint(250, 300)}" r="5" fill="#E6C98A"/>' for _ in range(90))
    iron = "".join(f'<rect x="{x}" y="{y - 4}" width="18" height="9" rx="2" fill="#2E3238"/>' for x, y in ((120, 270), (170, 285), (230, 262), (290, 280), (340, 266), (200, 292), (260, 290), (320, 296)))
    return svgv("0 0 480 330", f'''<path d="M60 310 Q240 220 420 310 Z" fill="#F2DDA4" {SW}/>{sand}<g data-p="iron">{iron}</g>
      <g data-p="mg"><text x="240" y="110" font-size="90" text-anchor="middle">🧲</text></g>''')


def lift_iron(art_id, **k):
    from maths_video.prim import PA
    return [PA(art_id, "iron", [{"transform": "translateY(0)"}, {"transform": "translateY(-135px) scaleX(.35)"}], 0.9, fill="both", ease="ease-in", **k)]
