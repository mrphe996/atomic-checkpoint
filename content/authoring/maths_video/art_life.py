# -*- coding: utf-8 -*-
"""Moving drawings about living things: food chains and webs, things passed along them, plants and animals (Science Stages 1–6).
Animals and plants are emoji drawn inside the SVG; arrows are parts that draw on, with energy dots flowing along them."""
import math
from maths_video.art_body import label, INK, RED, BLUE, YEL, GREEN, SW
from maths_video.art_matter import svgv, _mk


def node(x, y, emoji, name, p, size=76):
    return f'<g data-p="{p}" data-o="50% 50%"><text x="{x}" y="{y + size * 0.35}" font-size="{size}" text-anchor="middle">{emoji}</text>{label(x, y + size * 0.35 + 30, name, size=20)}</g>'


def link(p, a, b, pad=46, c=INK):
    """an arrow from point a to point b (stopping short of both), plus an invisible path pE<p> along it for energy dots"""
    (x1, y1), (x2, y2) = a, b; d = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / d, (y2 - y1) / d
    s, e = (x1 + ux * pad, y1 + uy * pad), (x2 - ux * pad, y2 - uy * pad)
    return (f'<defs>{_mk("al" + p, c)}</defs><path data-p="{p}" d="M{s[0]:.0f} {s[1]:.0f} L{e[0]:.0f} {e[1]:.0f}" stroke="{c}" stroke-width="5" stroke-linecap="round" marker-end="url(#al{p})"/>'
            f'<path data-p="pE{p}" d="M{s[0]:.0f} {s[1]:.0f} L{e[0]:.0f} {e[1]:.0f}" fill="none"/>')


def chain(items, w=480, y=150):
    """a food chain left to right: items = [(emoji, name), …]; nodes n0, n1…, arrows a0, a1…"""
    n = len(items); xs = [50 + i * (w - 100) / (n - 1) for i in range(n)]
    body = "".join(node(x, y, e, t, f"n{i}") for i, (x, (e, t)) in enumerate(zip(xs, items)))
    body += "".join(link(f"a{i}", (xs[i], y), (xs[i + 1], y), pad=40) for i in range(n - 1))
    return svgv(f"0 {y - 80} {w} 200", f'<g data-p="sun" data-o="50% 50%"></g>{body}')


def energy(art_id, n_links, lap=1.6, **k):
    """yellow energy dots run along every arrow of a chain or web"""
    from maths_video.prim import FLOW
    return [FLOW(art_id, f"pEa{i}", n=2, color=YEL, lap=lap, fade=True, rep="end", r=7, nopoint=True, **k) for i in range(n_links)]


def build_chain(art_id, n, words, **k):
    """nodes appear one by one as their names are said; each arrow draws on with its node"""
    from maths_video.prim import SHOW, DRAW
    acts = []
    for i, w in enumerate(words[:n]):
        acts.append(SHOW(art_id, f"n{i}", on=w, pt=True, **k))
        if i: acts.append(DRAW(art_id, f"a{i - 1}", 0.6, on=w, **k))
    return acts


WEB = {"grass": (90, 330, "🌱", "grass"), "seeds": (300, 330, "🌾", "seeds"), "hopper": (40, 190, "🦗", "grasshopper"), "rabbit": (190, 190, "🐇", "rabbit"),
       "mouse": (330, 190, "🐁", "mouse"), "fox": (200, 50, "🦊", "fox"), "owl": (400, 50, "🦉", "owl")}
WEB_LINKS = (("grass", "hopper"), ("grass", "rabbit"), ("seeds", "mouse"), ("rabbit", "fox"), ("mouse", "fox"), ("mouse", "owl"))


def food_web():
    """nodes w_<name>, arrows a0…a5 in WEB_LINKS order"""
    body = "".join(node(x, y, e, t, f"w_{k}", 72) for k, (x, y, e, t) in WEB.items())
    body += "".join(link(f"a{i}", WEB[a][:2], WEB[b][:2], pad=44) for i, (a, b) in enumerate(WEB_LINKS))
    return svgv("0 0 460 400", body)


def poison():
    """a lake food chain: water plants (a little poison each), small fish (more), big bird (most)"""
    dots = lambda x, y, n, p: f'<g data-p="{p}">' + "".join(f'<circle cx="{x - 30 + (i % 6) * 12}" cy="{y + (i // 6) * 12}" r="5" fill="{RED}" stroke="#fff" stroke-width="1.5"/>' for i in range(n)) + "</g>"
    return svgv("0 0 460 380", f'''<rect x="0" y="230" width="460" height="150" fill="#CFE6FB"/>
      {node(80, 290, "🌿", "water plants", "n0", 60)}{node(230, 290, "🐟", "small fish", "n1", 60)}{node(380, 110, "🦅", "big bird", "n2", 70)}
      {link("a0", (80, 290), (230, 290), 46)}{link("a1", (230, 290), (380, 110), 56)}
      {dots(80, 250, 1, "d0")}{dots(230, 240, 6, "d1")}{dots(380, 46, 18, "d2")}
      <g data-p="spray"><text x="60" y="60" font-size="54">🚜</text>{label(130, 120, "pesticide", size=19, fill=RED)}</g>
      <path data-p="pRain" d="M110 90 C120 150 100 200 90 240" fill="none"/>''')


def plastic():
    """a bottle breaks into tiny bits, which tiny sea animals eat; then fish, then people"""
    bits = "".join(f'<rect x="{90 + i * 13 % 70}" y="{200 + i * 7 % 40}" width="8" height="5" fill="#5FA8E8" stroke="{INK}" stroke-width="1"/>' for i in range(14))
    return svgv("0 0 480 360", f'''<rect x="0" y="120" width="480" height="240" fill="#CFE6FB"/>
      <g data-p="bottle" data-o="50% 50%"><text x="120" y="110" font-size="70" text-anchor="middle">🧴</text></g>
      <g data-p="bits">{bits}</g>
      {node(120, 300, "🦐", "tiny animals", "n0", 50)}{node(270, 230, "🐟", "fish", "n1", 60)}{node(410, 60, "🧑", "people", "n2", 60)}
      {link("a0", (120, 300), (270, 230), 44)}{link("a1", (270, 230), (410, 60), 50)}''')
