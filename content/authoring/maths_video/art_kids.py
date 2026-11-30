# -*- coding: utf-8 -*-
"""Moving drawings for Science Stages 1–2: a sorting board, a child's body, and shape changes. Rules as in art_body.py."""
from maths_video.art_body import label, INK, SKIN, YEL, SW
from maths_video.art_matter import svgv

BIN_COL = ("#DFF3E4", "#FFE3D6", "#DCEBFF", "#F6E7FF")


def _bins(bins):
    k = len(bins)
    w = (480 - 16 * (k + 1)) / k
    return [(16 + i * (w + 16), w) for i in range(k)]


def _items_x(n):
    return [480 * (i + 0.5) / n for i in range(n)]


def sort_board(items, bins):
    """things to sort along the top (parts i0, i1…) and labelled boxes at the bottom (parts b0, b1…); sort_go moves each thing into its box"""
    boxes = "".join(f'<g data-p="b{i}"><rect x="{x:.0f}" y="170" width="{w:.0f}" height="150" rx="18" fill="{BIN_COL[i % 4]}" {SW}/>{label(x + w / 2, 306, n, size=20 if len(n) < 12 else 16)}</g>'
                    for i, ((x, w), n) in enumerate(zip(_bins(bins), bins)))
    its = "".join(f'<g data-p="i{i}" data-o="50% 50%"><text x="{x:.0f}" y="100" font-size="54" text-anchor="middle">{e}</text></g>' for i, (x, (e, _)) in enumerate(zip(_items_x(len(items)), items)))
    return svgv("0 0 480 330", boxes + its)


def sort_go(art_id, items, bins, words=None, **k):
    """each thing hops into its box (on its word, if words are given; a None word skips that thing); up to 3 side by side per box"""
    from maths_video.prim import PA
    xs, bx, used, acts = _items_x(len(items)), _bins(bins), {}, []
    for i, (x, (_, b)) in enumerate(zip(xs, items)):
        n = used.get(b, 0); used[b] = n + 1
        bxx, w = bx[b]
        tx, ty = bxx + w * (n % 3 + 1) / 4, 250 - 60 * (n // 3)
        kf = [{"transform": "translate(0,0) scale(1)"}, {"transform": f"translate({(tx - x) * .5:.0f}px,-40px) scale(.9)", "offset": .5},
              {"transform": f"translate({tx - x:.0f}px,{ty - 80:.0f}px) scale(.75)"}]
        kw = dict(k)
        if words and words[i] is None:
            continue
        if words:
            kw["on"] = words[i]
        else:
            kw["at"] = kw.get("at", 0.2) + 0.9 * i
        acts.append(PA(art_id, f"i{i}", kf, 0.9, fill="both", pt=bool(words), **kw))
    return acts


def body():
    """a smiling child; parts head, arm, hand, leg, foot (to GLOW) with labels lHead, lArm, lHand, lLeg, lFoot (to SHOW)"""
    lab = lambda p, x, y, t, a="start": f'<g data-p="{p}">{label(x, y, t, size=22, anchor=a)}</g>'
    return svgv("0 0 480 420", f'''
      <g data-p="leg"><rect x="200" y="250" width="30" height="120" rx="14" fill="#3A5BA0" {SW}/><rect x="250" y="250" width="30" height="120" rx="14" fill="#3A5BA0" {SW}/></g>
      <g data-p="foot"><ellipse cx="205" cy="378" rx="30" ry="14" fill="{INK}"/><ellipse cx="275" cy="378" rx="30" ry="14" fill="{INK}"/></g>
      <rect x="180" y="130" width="120" height="140" rx="30" fill="#F2A541" {SW}/>
      <g data-p="arm"><rect x="130" y="140" width="40" height="110" rx="18" fill="#F2A541" {SW} transform="rotate(12 150 140)"/><rect x="310" y="140" width="40" height="110" rx="18" fill="#F2A541" {SW} transform="rotate(-12 330 140)"/></g>
      <g data-p="hand"><circle cx="128" cy="262" r="20" fill="{SKIN}" {SW}/><circle cx="352" cy="262" r="20" fill="{SKIN}" {SW}/></g>
      <g data-p="head"><circle cx="240" cy="78" r="58" fill="{SKIN}" {SW}/><path d="M184 66 Q240 0 296 66 Q270 36 240 40 Q210 36 184 66 Z" fill="#5B3A1E"/>
        <circle cx="220" cy="80" r="6" fill="{INK}"/><circle cx="260" cy="80" r="6" fill="{INK}"/><path d="M222 102 Q240 118 258 102" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/></g>
      {lab("lHead", 306, 52, "head")}{lab("lArm", 360, 190, "arm")}{lab("lHand", 384, 270, "hand")}{lab("lLeg", 296, 330, "leg")}{lab("lFoot", 116, 392, "foot", "middle")}''')


def shape_changes():
    """four boxes: clay to squash (sq), a spring to stretch (st), a straw to bend (bd), a cloth to twist (tw); labels lSq, lSt, lBd, lTw"""
    box = lambda x, y, p, inner, lp, t: (f'<rect x="{x}" y="{y}" width="224" height="150" rx="16" fill="#FFF7E6" {SW}/>{inner}'
                                         f'<g data-p="{lp}">{label(x + 112, y + 140, t, size=21)}</g>')
    coil = "".join(f'<path d="M{276 + i * 18} 70 q9 -26 18 0 q-9 26 -18 0" fill="none" stroke="#7A7F8C" stroke-width="5"/>' for i, _ in enumerate(range(8)))
    return svgv("0 0 480 330", box(10, 10, "sq", '<g data-p="sq" data-o="50% 100%"><circle cx="122" cy="80" r="46" fill="#E06C75" stroke="#B5444F" stroke-width="4"/></g>', "lSq", "squash")
                + box(246, 10, "st", f'<g data-p="st" data-o="0% 50%">{coil}</g>', "lSt", "stretch")
                + box(10, 170, "bd", '<rect x="56" y="238" width="132" height="14" rx="7" fill="#4EA8DE"/><g data-p="bd" data-o="0% 50%"><rect x="120" y="238" width="68" height="14" rx="7" fill="#4EA8DE"/></g>', "lBd", "bend")
                + box(246, 170, "tw", '<g data-p="tw" data-o="50% 50%"><rect x="290" y="224" width="136" height="40" rx="8" fill="#F2C14E" stroke="#C99A20" stroke-width="3"/><path d="M300 230 L416 258 M300 258 L416 230" stroke="#C99A20" stroke-width="3" opacity=".6"/></g>', "lTw", "twist"))


SQUASH = [{"transform": "scale(1,1)"}, {"transform": "scale(1.5,.5)"}]
STRETCH = [{"transform": "scaleX(1)"}, {"transform": "scaleX(1.25)"}]
BEND = [{"transform": "rotate(0deg)"}, {"transform": "rotate(-50deg)"}]
TWIST = [{"transform": "rotate(0deg) scaleY(1)"}, {"transform": "rotate(8deg) scaleY(.45)"}]


def change(art_id, which, **k):
    """squash / stretch / bend / twist the thing in its box; it stays changed"""
    from maths_video.prim import PA
    kf = dict(sq=SQUASH, st=STRETCH, bd=BEND, tw=TWIST)[which]
    return PA(art_id, which, kf, 1.0, fill="both", **k)


def pond():
    """a pond: water (wat), flies to eat (fly), lily leaves to hide under (leaf) and a frog (frog) on the bank at the left; labels lW, lF, lS"""
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="#DFF3E4"/>
      <g data-p="wat"><ellipse cx="290" cy="220" rx="180" ry="90" fill="#7EC8E3" stroke="#3A8FB7" stroke-width="4"/></g>
      <g data-p="leaf"><ellipse cx="230" cy="210" rx="44" ry="18" fill="#4CAF50" stroke="#2E7D32" stroke-width="3"/><ellipse cx="350" cy="250" rx="40" ry="16" fill="#4CAF50" stroke="#2E7D32" stroke-width="3"/></g>
      <g data-p="fly" data-o="50% 50%"><text x="300" y="80" font-size="34">🪰</text><text x="380" y="120" font-size="28">🦟</text></g>
      <g data-p="frog" data-o="50% 50%"><text x="60" y="300" font-size="60" text-anchor="middle">🐸</text></g>
      <g data-p="lW">{label(400, 300, "water", size=20)}</g><g data-p="lF">{label(330, 40, "food", size=20)}</g><g data-p="lS">{label(230, 180, "shelter", size=20)}</g>''')


HOP = [{"transform": "translate(0,0)"}, {"transform": "translate(90px,-90px)", "offset": .5}, {"transform": "translate(170px,-95px)"}]


def growth(items, names=None, row=False):
    """things in a row, each one bigger (parts g0, g1…) with arrows between (k0, k1…); names under them (n0, n1…).
    row=True: a plain row, same size, no arrows (grow_on then only shows them)"""
    n = len(items)
    xs = [480 * (i + 0.5) / n for i in range(n)]
    out = ""
    for i, (x, e) in enumerate(zip(xs, items)):
        sz = 80 * min(1, 3.2 / n) if row else (60 + 34 * i / max(n - 1, 1)) * min(1, 3 / n)
        out += f'<g data-p="g{i}" data-o="50% 100%"><text x="{x:.0f}" y="200" font-size="{sz:.0f}" text-anchor="middle">{e}</text></g>'
        if names:
            out += f'<g data-p="n{i}">{label(x, 250, names[i], size=22)}</g>'
        if i and not row:
            x0 = xs[i - 1] + 26
            x1 = x - 34
            out += f'<path data-p="k{i - 1}" d="M{x0:.0f} 165 L{x1:.0f} 165 M{x1 - 10:.0f} 157 L{x1:.0f} 165 L{x1 - 10:.0f} 173" stroke="{INK}" stroke-width="4" stroke-linecap="round" fill="none"/>'
    return svgv("0 50 480 220", out)


def grow_on(art_id, n, words, row=False, **k):
    """each stage appears on its word; its arrow draws on first"""
    from maths_video.prim import SHOW, DRAW, HIDE
    acts = [HIDE(art_id, [f"g{i}" for i in range(n)] + [f"n{i}" for i in range(n)] + ([] if row else [f"k{i}" for i in range(n - 1)]))]
    for i, w in enumerate(words):
        if i and not row:
            acts.append(DRAW(art_id, f"k{i - 1}", 0.5, on=w, **k))
        acts.append(SHOW(art_id, [f"g{i}", f"n{i}"], on=w, pt=True, **k))
    return acts


def rain_test():
    """rain (drops d0…d5, falling) on a paper hat (left; `wet` patch to SHOW, `rip` tear) and a plastic hat (right; drops roll off)"""
    drops = "".join(f'<g data-p="d{i}"><path d="M{x} 30 q-8 14 0 22 q8 -8 0 -22 z" fill="#4EA8DE"/></g>' for i, x in enumerate((70, 130, 190, 290, 350, 410)))
    return svgv("0 0 480 330", f'''<text x="240" y="40" font-size="40" text-anchor="middle">🌧️</text>{drops}
      <path d="M40 250 L120 120 L200 250 Z" fill="#F4F1EA" stroke="{INK}" stroke-width="4"/><g data-p="wet"><path d="M70 250 L120 170 L170 250 Z" fill="#B9C2CC" opacity=".8"/></g>
      <g data-p="rip"><path d="M110 250 L122 220 L108 200 L124 180" stroke="{INK}" stroke-width="4" fill="none"/></g>
      <path d="M280 250 L360 120 L440 250 Z" fill="#4CC38A" stroke="{INK}" stroke-width="4"/>
      {label(120, 290, "paper", size=22)}{label(360, 290, "plastic", size=22)}''')


def rain_on(art_id, **k):
    from maths_video.prim import PA
    return PA(art_id, [f"d{i}" for i in range(6)], [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(130px)", "opacity": 1, "offset": .8}, {"transform": "translate(0,150px)", "opacity": 0}],
              0.9, rep="end", stag=0.15, fill="none", nopoint=True, **k)


def tear_test():
    """tissue, paper and fabric strips pulled from both ends; halves tL/tR (tissue), pL/pR (paper) come apart, the fabric (fab) only stretches"""
    strip = lambda y, pl, pr, col, name: (f'<g data-p="{pl}"><rect x="90" y="{y}" width="150" height="46" fill="{col}" stroke="{INK}" stroke-width="3"/></g>'
                                          f'<g data-p="{pr}"><rect x="240" y="{y}" width="150" height="46" fill="{col}" stroke="{INK}" stroke-width="3"/></g>{label(40, y + 32, name, size=20)}')
    return svgv("-20 0 500 300", strip(30, "tL", "tR", "#FFFFFF", "tissue") + strip(120, "pL", "pR", "#F4F1EA", "paper")
                + f'<g data-p="fab" data-o="50% 50%"><rect x="90" y="210" width="300" height="46" fill="#7E9BD6" stroke="{INK}" stroke-width="3"/></g>{label(40, 242, "fabric", size=20)}')


def tear(art_id, left, right, **k):
    """the two halves pull apart"""
    from maths_video.prim import PA
    return [PA(art_id, left, [{"transform": "translateX(0)"}, {"transform": "translateX(-26px) rotate(-6deg)"}], 0.5, fill="both", **k),
            PA(art_id, right, [{"transform": "translateX(0)"}, {"transform": "translateX(26px) rotate(6deg)"}], 0.5, fill="both", nopoint=True, **k)]


def room():
    """a room with a lamp and toys; `dark` (a night overlay) to SHOW when the lights go out, `beam` (a torch beam) to SHOW after"""
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="#FFF3D6"/><rect x="0" y="250" width="480" height="80" fill="#E0C9A6"/>
      <text x="80" y="120" font-size="70" text-anchor="middle">💡</text><text x="250" y="280" font-size="60" text-anchor="middle">🧸</text><text x="380" y="285" font-size="54" text-anchor="middle">🚗</text>
      <g data-p="dark"><rect x="0" y="0" width="480" height="330" rx="20" fill="#141B2D" opacity=".93"/></g>
      <g data-p="beam"><path d="M60 300 L230 220 L420 250 L420 310 L230 310 Z" fill="{YEL}" opacity=".45"/><text x="50" y="320" font-size="44" text-anchor="middle">🔦</text></g>''')


def soil_zoom():
    """soil under a magnifying glass: rock grains (gr), leaf bits (lf), a tiny worm (wm) to SHOW; labels lGr, lLf"""
    import random
    r = random.Random(7)
    grains = "".join(f'<circle cx="{r.randint(150, 330)}" cy="{r.randint(80, 250)}" r="{r.randint(5, 11)}" fill="{r.choice(["#A89A8A", "#8C7B6A", "#C9B9A6"])}" stroke="#5C4A3A" stroke-width="2"/>' for _ in range(26))
    leaves = "".join(f'<path d="M{x} {y} q14 -12 28 0 q-14 12 -28 0 z" fill="#B5762E" stroke="#7A4B17" stroke-width="2"/>' for x, y in ((170, 120), (270, 210), (230, 100), (180, 220)))
    return svgv("0 0 480 330", f'''<circle cx="240" cy="165" r="135" fill="#6B4A2E" stroke="{INK}" stroke-width="10"/><path d="M335 262 L420 320" stroke="{INK}" stroke-width="22" stroke-linecap="round"/>
      <g data-p="gr">{grains}</g><g data-p="lf">{leaves}</g>
      <g data-p="wm" data-o="50% 50%"><path d="M200 170 q12 -12 24 0 t24 0 t24 0" fill="none" stroke="#E58F7E" stroke-width="9" stroke-linecap="round"/></g>
      <g data-p="lGr">{label(40, 60, "rock bits", size=20, anchor="start")}</g><g data-p="lLf">{label(380, 60, "leaf bits", size=20)}</g>''')


def season_tree():
    """one tree through the year: flowers (fl), green leaves (lv), orange leaves (au, falling with fall()), snow (sn); season name labels nSp, nSu, nAu, nWi"""
    return svgv("0 0 480 330", f'''<rect x="0" y="280" width="480" height="50" fill="#9BC98A"/>
      <path d="M232 280 L236 170 M236 200 L190 140 M236 190 L290 130 M236 170 L236 110" stroke="#6B4423" stroke-width="16" stroke-linecap="round" fill="none"/>
      <g data-p="lv"><circle cx="236" cy="130" r="80" fill="#5DAE5B" opacity=".9"/></g>
      <g data-p="fl">{"".join(f'<circle cx="{x}" cy="{y}" r="9" fill="#F7A8C4" stroke="#fff" stroke-width="2"/>' for x, y in ((190, 120), (230, 80), (280, 110), (210, 160), (260, 150), (300, 160)))}</g>
      <g data-p="au">{"".join(f'<path d="M{x} {y} q8 -10 16 0 q-8 10 -16 0 z" fill="#E07A2E"/>' for x, y in ((180, 130), (220, 90), (270, 100), (300, 140), (200, 170), (250, 160)))}</g>
      <g data-p="sn"><rect x="0" y="272" width="480" height="58" fill="#F4F8FC"/>{"".join(f'<circle cx="{x}" cy="{y}" r="4" fill="#fff" stroke="#C9D6E3"/>' for x, y in ((60, 60), (120, 150), (360, 80), (420, 190), (330, 230), (90, 240)))}</g>
      {"".join(f'<g data-p="{p}">{label(240, 318, t, size=24)}</g>' for p, t in (("nSp", "spring"), ("nSu", "summer"), ("nAu", "autumn"), ("nWi", "winter")))}''')


def fall(art_id, **k):
    from maths_video.prim import PA
    return PA(art_id, "au", [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(150px) rotate(20deg)", "opacity": 0}], 2.2, fill="both", nopoint=True, **k)


def gauge():
    """a rain gauge: a clear tube with marks; water (wtr) rises with rise(); drops (d0…d2) fall in"""
    marks = "".join(f'<path d="M200 {y} H222" stroke="{INK}" stroke-width="3"/>' for y in range(110, 300, 30))
    drops = "".join(f'<g data-p="d{i}"><path d="M{x} 20 q-7 12 0 19 q7 -7 0 -19 z" fill="#4EA8DE"/></g>' for i, x in enumerate((220, 240, 260)))
    return svgv("0 0 480 330", f'''{drops}<path d="M180 60 L300 60 L262 100 L218 100 Z" fill="#DCEBFF" stroke="{INK}" stroke-width="4"/>
      <rect x="200" y="100" width="80" height="210" rx="8" fill="#F5FAFF" stroke="{INK}" stroke-width="4"/>
      <g data-p="wtr" data-o="50% 100%"><rect x="204" y="200" width="72" height="106" fill="#7EC8E3"/></g>{marks}''')


def rise(art_id, frac, **k):
    from maths_video.prim import PA
    return PA(art_id, "wtr", [{"transform": "scaleY(0.2)"}, {"transform": f"scaleY({frac})"}], 1.2, fill="both", **k)


def drip(art_id, **k):
    from maths_video.prim import PA
    return PA(art_id, ["d0", "d1", "d2"], [{"transform": "translateY(0)", "opacity": 1}, {"transform": "translateY(80px)", "opacity": 0}], 0.7, rep=4, stag=0.2, fill="none", nopoint=True, **k)


def race():
    """two lanes: car A (cA, top) and car B (cB, bottom) at the start line; push arrows pA (small) and pB (big) to SHOW; a finish flag"""
    lane = lambda y: f'<rect x="10" y="{y}" width="460" height="90" rx="10" fill="#E6E9EF" stroke="{INK}" stroke-width="3"/><path d="M40 {y + 45} H450" stroke="#fff" stroke-width="4" stroke-dasharray="18 14"/>'
    arr = lambda p, y, w: f'<g data-p="{p}" data-o="100% 50%"><path d="M{60 - w} {y} H52 M42 {y - 10} L54 {y} L42 {y + 10}" stroke="{INK}" stroke-width="{3 + w / 12:.0f}" fill="none" stroke-linecap="round"/></g>'
    return svgv("0 0 480 330", f'''{lane(40)}{lane(190)}<path d="M450 30 V290" stroke="{INK}" stroke-width="3"/><text x="462" y="28" font-size="34" text-anchor="middle">🏁</text>
      <g data-p="cA"><text x="70" y="104" font-size="54">🚗</text></g><g data-p="cB"><text x="70" y="254" font-size="54">🚙</text></g>{arr("pA", 85, 24)}{arr("pB", 235, 50)}
      {label(30, 30, "gentle", size=18, anchor="start")}{label(30, 182, "big", size=18, anchor="start")}''')


def drive(art_id, p, dx, dur=1.2, **k):
    from maths_video.prim import PA
    return PA(art_id, p, [{"transform": "translateX(0)"}, {"transform": f"translateX({dx}px)"}], dur, fill="both", ease="ease-out", **k)


def kick_turn():
    """a ball (ball) rolls right, a side push (side, an arrow from below) turns it up and away; a dashed old path (old)"""
    return svgv("0 0 480 330", f'''<rect x="0" y="0" width="480" height="330" rx="20" fill="#CFEBC5"/>
      <g data-p="old"><path d="M60 250 H440" stroke="#7DA06F" stroke-width="4" stroke-dasharray="10 10"/></g>
      <g data-p="side"><path d="M250 320 V275 M240 287 L250 275 L260 287" stroke="{INK}" stroke-width="7" fill="none" stroke-linecap="round"/></g>
      <g data-p="ball" data-o="50% 50%"><text x="60" y="270" font-size="48" text-anchor="middle">⚽</text></g>''')


ROLL_TURN = [{"transform": "translate(0,0) rotate(0deg)"}, {"transform": "translate(190px,0) rotate(360deg)", "offset": .5}, {"transform": "translate(330px,-190px) rotate(720deg)"}]


def noisy(items, names=None):
    """things in a row (parts e0, e1…), each with sound rings (r0_0…, spread with art_sound.spread(art, p="r0_")); names n0, n1…"""
    from maths_video.art_sound import rings
    n = len(items)
    xs = [480 * (i + 0.5) / n for i in range(n)]
    out = "".join(rings(x, 150, 3, f"r{i}_") + f'<g data-p="e{i}" data-o="50% 50%"><text x="{x:.0f}" y="172" font-size="{min(76, 300 // n)}" text-anchor="middle">{e}</text></g>'
                  + (f'<g data-p="n{i}">{label(x, 250, names[i], size=21)}</g>' if names else "") for i, (x, e) in enumerate(zip(xs, items)))
    return svgv("0 40 480 230", out)


if __name__ == "__main__":   # self-check: every item lands inside its box
    its, bins = [("🐶", 0), ("🪨", 1), ("🌳", 0), ("🧸", 1), ("🐦", 0)], ["alive", "not alive"]
    for a, (x, (_, b)) in zip(sort_go("s", its, bins), zip(_items_x(5), its)):
        tx = x + float(a["kf"][-1]["transform"].split("(")[1].split("px")[0])
        bx, w = _bins(bins)[b]
        assert bx < tx < bx + w, (a, tx)
    print("ok")
