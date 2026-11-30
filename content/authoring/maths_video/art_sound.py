# -*- coding: utf-8 -*-
"""Moving drawings about sound: vibrations, travelling sound, volume, pitch, insulation, instruments (Science Stages 1–5)."""
import math
from maths_video.art_body import label, INK, RED, BLUE, YEL, GREEN, SW
from maths_video.art_matter import svgv, GREY, WATER, WOOD


def rings(x, y, n=3, p="ring", c=BLUE):
    """sound rings around (x, y): parts ring0, ring1… that spread out and fade"""
    return "".join(f'<g data-p="{p}{i}" data-o="50% 50%"><circle cx="{x}" cy="{y}" r="30" fill="none" stroke="{c}" stroke-width="5"/></g>' for i in range(n))


def spread(art_id, p="ring", n=3, lap=1.2, size=4, **k):
    from maths_video.prim import PA
    kf = [{"transform": "scale(.6)", "opacity": 1}, {"transform": f"scale({size})", "opacity": 0}]
    return [PA(art_id, f"{p}{i}", kf, lap, rep="end", ist=i / n, ease="ease-out", fill="none", nopoint=True, **k) for i in range(n)]


def drum():
    rice = "".join(f'<g data-p="rice"><ellipse cx="{x}" cy="118" rx="7" ry="4" fill="#fff" stroke="{INK}" stroke-width="1.5"/></g>' for x in range(150, 330, 22))
    return svgv("0 0 480 320", f'''<path d="M120 130 L120 250 Q240 300 360 250 L360 130" fill="#E0483E" {SW}/><path d="M120 160 L360 220 M120 220 L360 160" stroke="{YEL}" stroke-width="5"/>
      <g data-p="skin" data-o="50% 50%"><ellipse cx="240" cy="130" rx="120" ry="28" fill="#F6E7C8" {SW}/></g>{rice}
      {rings(240, 110, 3, "ring")}<text x="440" y="140" font-size="60" text-anchor="middle">👂</text>''')


def boom(art_id, **k):
    """the skin vibrates, the rice jumps, rings spread"""
    from maths_video.prim import PA
    return [PA(art_id, "skin", [{"transform": "scaleY(1)"}, {"transform": "scaleY(.6)"}], 0.08, rep="end", dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, "rice", [{"transform": "translateY(0)"}, {"transform": "translateY(-34px)"}], 0.25, rep="end", dir="alternate", stag=0.05, ease="ease-out", fill="none", nopoint=True, **k)] + spread(art_id, **k)


def table_ear():
    return svgv("0 0 480 260", f'''<rect x="20" y="150" width="440" height="30" fill="{WOOD}" {SW}/><path d="M60 180 V250 M420 180 V250" stroke="{INK}" stroke-width="10"/>
      <text x="70" y="150" font-size="60" text-anchor="middle">👂</text><text x="420" y="140" font-size="56" text-anchor="middle">✊</text>
      <path data-p="pTab" d="M410 165 L80 165" fill="none"/>{label(240, 220, "vibrations travel through the wood", size=19)}''')


def through(art_id, path="pTab", color=BLUE, **k):
    from maths_video.prim import FLOW
    return FLOW(art_id, path, n=5, color=color, lap=1.2, fade=True, rep="end", r=8, nopoint=True, **k)


def wave(kind="loud"):
    """a sound wave picture: loud = tall waves, quiet = short; high = many waves, low = few"""
    amp = {"loud": 70, "quiet": 18, "high": 45, "low": 45}[kind]; n = {"loud": 3, "quiet": 3, "high": 9, "low": 2}[kind]
    pts = " L".join(f"{30 + i * 2} {110 - amp * math.sin(i * 2 / 420 * n * 2 * math.pi):.1f}" for i in range(211))
    return svgv("0 0 480 240", f'<path d="M30 110 H450" stroke="#C9CFDA" stroke-width="2"/><path data-p="w" d="M{pts}" fill="none" stroke="{RED if kind in ("loud", "high") else BLUE}" stroke-width="6" stroke-linecap="round"/>'
                f'{label(240, 228, {"loud": "loud: big vibrations", "quiet": "quiet: small vibrations", "high": "high pitch: fast vibrations", "low": "low pitch: slow vibrations"}[kind], size=20)}')


def ruler():
    """a ruler held on a table edge; the overhang wobbles (part `over`)"""
    return svgv("0 0 480 300", f'''<rect x="20" y="160" width="230" height="140" fill="{WOOD}" {SW}/>
      <g data-p="over" data-o="0% 50%"><rect x="120" y="146" width="330" height="14" fill="{YEL}" {SW}/></g><rect x="110" y="132" width="40" height="30" rx="6" fill="{SKIN_}" {SW}/>''')


SKIN_ = "#F2C9A0"


def twang(art_id, fast=False, **k):
    from maths_video.prim import PA
    return PA(art_id, "over", [{"transform": "rotate(-9deg)"}, {"transform": "rotate(9deg)"}], 0.05 if fast else 0.22, rep="end", dir="alternate", fill="none", **k)


def short_ruler(art_id, **k):
    from maths_video.prim import PA
    return PA(art_id, "over", [{"transform": "scaleX(1)"}, {"transform": "scaleX(.45)"}], 0.6, fill="forwards", nopoint=True, **k)


def clock_away():
    """a ringing clock and a child walking away; the rings shrink with distance; a towel can cover the clock"""
    return svgv("0 0 480 280", f'''<g data-p="clock"><text x="80" y="170" font-size="80" text-anchor="middle">⏰</text></g>{rings(80, 140, 3, "ring")}
      <g data-p="towel"><path d="M30 90 Q80 50 130 90 L140 200 Q80 220 20 200 Z" fill="#9EC1F2" {SW}/>{label(80, 240, "towel", size=19)}</g>
      <g data-p="kid"><text x="200" y="190" font-size="80" text-anchor="middle">🚶</text></g><path d="M20 210 H460" stroke="{INK}" stroke-width="3"/>''')


def guitar():
    """a guitar neck: a string (part `str`) vibrates; a finger can press it shorter; a peg turns tighter"""
    return svgv("0 0 480 260", f'''<rect x="20" y="100" width="440" height="60" rx="8" fill="#C8925A" {SW}/>
      {"".join(f'<path d="M{x} 100 V160" stroke="#E8D3AE" stroke-width="4"/>' for x in range(80, 460, 60))}
      <g data-p="str" data-o="50% 50%"><path d="M30 130 H450" stroke="{GREY}" stroke-width="5"/></g>
      <g data-p="finger"><text x="200" y="110" font-size="56" text-anchor="middle">👇</text></g>
      <g data-p="peg" data-o="50% 50%"><circle cx="460" cy="70" r="20" fill="{GREY}" {SW}/><path d="M450 70 H470" stroke="{INK}" stroke-width="4"/></g>
      {"".join(f'<g data-p="note{i}"><text x="{300 + i * 40}" y="{80 - i * 10}" font-size="34" fill="{BLUE}">♪</text></g>' for i in range(3))}''')


def strum(art_id, fast=False, **k):
    from maths_video.prim import PA
    return [PA(art_id, "str", [{"transform": "scaleY(1)"}, {"transform": "scaleY(5)"}], 0.04 if fast else 0.12, rep="end", dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, [f"note{i}" for i in range(3)], [{"transform": "translateY(10px)", "opacity": 0}, {"transform": "translateY(-20px)", "opacity": 1}, {"transform": "translateY(-40px)", "opacity": 0}], 1.5, rep="end", stag=0.4, fill="none", nopoint=True, **k)]


def bottles():
    def b(x, lvl, p):
        return (f'<path d="M{x - 30} 110 L{x - 30} 290 Q{x - 30} 300 {x - 20} 300 L{x + 20} 300 Q{x + 30} 300 {x + 30} 290 L{x + 30} 110 L{x + 12} 80 L{x + 12} 40 L{x - 12} 40 L{x - 12} 80 Z" fill="#E8F4FF" fill-opacity=".7" {SW}/>'
                f'<rect x="{x - 27}" y="{300 - lvl}" width="54" height="{lvl - 2}" fill="#5FA8E8" opacity=".8"/><g data-p="{p}" data-o="50% 50%"><text x="{x}" y="30" font-size="30" text-anchor="middle" fill="{RED}">♪</text></g>')
    return svgv("0 0 480 320", "".join(b(70 + i * 110, 40 + i * 50, f"n{i}") for i in range(4)) + label(240, 316, "more water → less air → higher note", size=18))


def xylophone():
    bars = "".join(f'<g data-p="bar{i}"><rect x="{40 + i * 52}" y="{60 + i * 18}" width="40" height="{240 - i * 36}" rx="8" fill="{c}" {SW}/></g>'
                   for i, c in enumerate(("#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA", "#E91E63")))
    return svgv("0 0 480 330", bars + f'<g data-p="lx">{label(150, 326, "long bar: low note", size=18)}{label(400, 326, "short: high", size=18)}</g>')
