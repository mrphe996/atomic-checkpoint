# -*- coding: utf-8 -*-
"""Moving drawings about the skeleton, muscles and backbones (Science Stage 4 Unit 1). Rules as in art_body.py."""
from maths_video.art_body import svg, label, INK, RED, BLUE, SKIN, YEL, GREEN, SW

BONE = "#F6F1E6"
BATTR = f'fill="{BONE}" stroke="{INK}" stroke-width="3" stroke-linejoin="round"'


def bone(x1, y1, x2, y2, w=14):
    return (f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{INK}" stroke-width="{w + 6}" stroke-linecap="round"/>'
            f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{BONE}" stroke-width="{w}" stroke-linecap="round"/>')


def skeleton():
    """a friendly front-view skeleton; parts skull, ribs, spine, arms, legs and labels lSk, lRb, lSp (to SHOW)"""
    ribs = "".join(f'<path d="M200 {150 + i * 18} C160 {150 + i * 18} 160 {170 + i * 18} 200 {172 + i * 18} M240 {150 + i * 18} C280 {150 + i * 18} 280 {170 + i * 18} 240 {172 + i * 18}" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>'
                   f'<path d="M200 {150 + i * 18} C160 {150 + i * 18} 160 {170 + i * 18} 200 {172 + i * 18} M240 {150 + i * 18} C280 {150 + i * 18} 280 {170 + i * 18} 240 {172 + i * 18}" fill="none" stroke="{BONE}" stroke-width="4" stroke-linecap="round"/>' for i in range(5))
    vert = "".join(f'<rect x="210" y="{128 + i * 17}" width="20" height="13" rx="4" {BATTR}/>' for i in range(10))
    return svg(460, 520, f'''
      <g data-p="legs">{bone(205, 310, 190, 410, 16)}{bone(190, 410, 185, 500, 13)}{bone(235, 310, 250, 410, 16)}{bone(250, 410, 255, 500, 13)}
        <path d="M180 300 C180 285 260 285 260 300 L250 320 L190 320 Z" {BATTR}/></g>
      <g data-p="arms">{bone(170, 135, 145, 225, 13)}{bone(145, 225, 135, 300, 11)}{bone(270, 135, 295, 225, 13)}{bone(295, 225, 305, 300, 11)}</g>
      <g data-p="spine">{vert}</g><g data-p="ribs">{ribs}</g>
      <g data-p="skull" data-o="50% 50%"><path d="M220 20 C170 20 165 70 180 95 L190 115 L250 115 L260 95 C275 70 270 20 220 20 Z" {BATTR}/>
        <ellipse cx="203" cy="70" rx="12" ry="14" fill="{INK}"/><ellipse cx="237" cy="70" rx="12" ry="14" fill="{INK}"/><path d="M215 92 l5 -8 l5 8 z" fill="{INK}"/>
        <path d="M200 108 v-8 M210 108 v-8 M220 108 v-8 M230 108 v-8 M240 108 v-8" stroke="{INK}" stroke-width="2"/></g>
      <g data-p="lSk"><path d="M272 60 H330" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/>{label(336, 68, "skull", size=22, anchor="start")}</g>
      <g data-p="lRb"><path d="M272 180 H330" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/>{label(336, 188, "ribs", size=22, anchor="start")}</g>
      <g data-p="lSp"><path d="M210 260 H120" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/>{label(112, 268, "spine", size=22, anchor="end")}</g>''')


def flop(art_id, **k):
    """the bones fall into a heap: no skeleton, no support"""
    from maths_video.prim import PA
    return PA(art_id, ["skull", "ribs", "spine", "arms"], [{"transform": "translateY(0) rotate(0)"}, {"transform": "translateY(300px) rotate(40deg)"}], 1.2, fill="both", ease="ease-in", stag=0.15, nopoint=True, **k)


def arm():
    """an upper arm bone with a forearm (`fore`) that bends at the elbow; the biceps (`bi`) on top bulges, the triceps (`tri`) below;
    labels lJ (joint), lBi, lTri"""
    return svg(480, 340, f'''
      {bone(60, 150, 260, 150, 18)}
      <g data-p="fore" data-o="4% 50%">{bone(260, 150, 440, 150, 15)}<text x="455" y="165" font-size="44">✊</text></g>
      <g data-p="bi" data-o="50% 100%"><path d="M80 138 C120 92 220 92 262 140 C210 128 130 128 80 138 Z" fill="#E8837B" {SW}/></g>
      <g data-p="tri"><path d="M80 162 C130 196 210 196 262 160 C210 172 130 172 80 162 Z" fill="#F2B0A8" {SW}/></g>
      <circle cx="260" cy="150" r="14" fill="{YEL}" {SW}/>
      <g data-p="lJ">{label(260, 220, "joint: elbow", size=20)}</g><g data-p="lBi">{label(170, 70, "contracts: shorter, fatter", size=19)}</g><g data-p="lTri">{label(170, 250, "relaxes", size=19)}</g>''')


def bend(art_id, **k):
    from maths_video.prim import PA
    return [PA(art_id, "fore", [{"transform": "rotate(0deg)"}, {"transform": "rotate(-70deg)"}], 1.2, fill="both", **k),
            PA(art_id, "bi", [{"transform": "scale(1,1)"}, {"transform": "scale(.85,1.7)"}], 1.2, fill="both", nopoint=True, **k)]


def backbones():
    """animals in two rows: with a backbone (fish, frog, bird, dog; a backbone line `bb` over each) and without (worm, snail, crab, spider)"""
    top = (("🐟", 70), ("🐸", 180), ("🐦", 290), ("🐕", 400))
    bot = (("🪱", 70), ("🐌", 180), ("🦀", 290), ("🕷️", 400))
    t = "".join(f'<text x="{x}" y="120" font-size="64" text-anchor="middle">{e}</text>' for e, x in top)
    bb = "".join(f'<path data-p="bb" d="M{x - 30} 98 H{x + 30}" stroke="{RED}" stroke-width="6" stroke-linecap="round" stroke-dasharray="6 5"/>' for e, x in top)
    b = "".join(f'<g data-p="i{i}"><text x="{x}" y="290" font-size="64" text-anchor="middle">{e}</text></g>' for i, (e, x) in enumerate(bot))
    return svg(480, 340, f'''<rect x="10" y="20" width="460" height="140" rx="16" fill="#EAF6EA" {SW}/><rect x="10" y="190" width="460" height="140" rx="16" fill="#FDF0E6" {SW}/>
      <g data-p="vert">{t}</g>{bb}{b}
      <g data-p="lV">{label(240, 152, "backbone: vertebrates", size=20)}</g><g data-p="lI">{label(240, 322, "no backbone: invertebrates", size=20)}</g>''')
