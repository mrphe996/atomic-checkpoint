"""Pictures of published films that were not right (review of 27 Dec 2026): only the drawing changes; voice, words, seconds stay. Same form as content/authoring/film_swaps.py.
  FILM_SWAPS=content/authoring/film_pics/s26/film_swaps.py python3 tools/film_patch.py <published film> <name> <new film>"""
import importlib.util as _u, os as _os, re as _re
_s = _u.spec_from_file_location("swaps0", _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "film_swaps.py")); _m = _u.module_from_spec(_s); _s.loader.exec_module(_m); globals().update({k: v for k, v in vars(_m).items() if not k.startswith("_") and k != "FILMS"})
FILMS = {}


def redo(v, *pairs, scenes=None):
    """in every drawing of the film (or of these scenes) that holds `old`: old → new; each pair has to be found at least once"""
    n = [0] * len(pairs)
    for i, z in enumerate(v):
        if scenes is not None and i not in scenes: continue
        for s in z.get("steps", []):
            for a in s.get("do", []) if isinstance(s, dict) else []:
                for f in ("svg", "html"):
                    for k, (old, new) in enumerate(pairs):
                        if old in a.get(f, ""): n[k] += a[f].count(old); a[f] = a[f].replace(old, new)
    assert all(n), ("not in the film's drawings", [p[0][:70] for p, x in zip(pairs, n) if not x])


def PIC(tag, course, sec, code, pic, **more): return dict(film=(tag, course, int(sec.split(".")[0]), sec), code=code, say=[], mute=[], caps=[], pic=pic, **more)


def acts(v, **q): return [a for z in v for s in z["steps"] for a in s.get("do", []) if all(a.get(k) == x for k, x in q.items())]


def step(v, a): return next(s["do"] for z in v for s in z["steps"] if any(x is a for x in s.get("do", [])))


INK, RED, BLUE, YEL, GREY, PAPER = "#1B2433", "#E0483E", "#2F6FEB", "#FFD84D", "#8A94A6", "#FFFDF6"
SW = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
TXT = lambda t, x, y, size, anchor="middle": f'<text  x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{INK}">{t}</text>'   # as the films' own labels
GO = lambda t: {"transform": t}


# ---------------------------------------------------------------- forcemeter (Science 3 and 6, lesson 5.1): it showed 7 with nothing on it and 12 or 14 with 1 kg, and its rod ended in the air
def forcemeter():
    """nothing on it: 0; the bag of 1 kg: 10 N. The spring is fixed at the top, the pointer and the rod with its hook go down together, the bag hangs on the hook"""
    ticks = "".join(f'<path d="M206 {100 + i * 20} h14" stroke="{INK}" stroke-width="2"/>{TXT(i * 2, 232, 106 + i * 20, 15, "start")}' for i in range(11))
    coils = "M182 24" + "".join(f"L{170 if i % 2 else 194} {27.6 + 7.2 * i:.1f}" for i in range(10)) + "L182 96"
    return (f'<svg viewBox="100 0 220 400" xmlns="http://www.w3.org/2000/svg"><rect x="160" y="20" width="44" height="300" rx="8" fill="#fff" fill-opacity=".85" {SW}/>{ticks}'
            f'<g data-p="spring" data-o="50% 0%"><path d="{coils}" fill="none" stroke="{GREY}" stroke-width="4" stroke-linejoin="round" vector-effect="non-scaling-stroke"/></g><rect x="172" y="0" width="20" height="24" rx="6" fill="{GREY}" {SW}/>'
            f'<g data-p="ptr"><path d="M182 104V330a5 5 0 1 1 -5 5" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><rect x="170" y="96" width="24" height="8" fill="{RED}"/></g>'
            f'<g data-p="bag"><path d="M182 340V346M170 346h24l14 50h-52z" fill="#E9D7A8" {SW}/>{TXT("1 kg", 182, 384, 17)}</g></svg>')


def weigh(v):   # the bag is hung on the hook, then everything goes down by 10 N = 100 units
    for a in acts(v, a="art", id="fm"): a["svg"] = forcemeter()
    for a in acts(v, a="pa", art="fm", p="spring"):
        bag = next(b for b in step(v, a) if b.get("p") == "bag" and len(b["kf"]) == 2 and b["kf"][0] != b["kf"][1]); down = lambda x, y, **k: [dict(x, **k), dict(x, offset=.3, **({"opacity": 1} if k else {})), dict(y, **({"opacity": 1} if k else {}))]
        bag.update(kf=down(GO("translateY(0px)"), GO("translateY(100px)"), opacity=0), dur=1.2); a.update(kf=down(GO("scaleY(1)"), GO("scaleY(2.389)")), dur=1.2); step(v, a).append(dict(a, p="ptr", kf=down(GO("translateY(0px)"), GO("translateY(100px)")), nopoint=True))


def place(v, id, **k): [a.update(k) for a in acts(v, id=id) if a["a"] in ("art", "text", "big", "emoji")]


CART = '<text x="160" y="220" font-size="120" text-anchor="middle">🛒</text>'
TROLLEY = [(CART, f'<g transform="translate(320 0) scale(-1 1)">{CART}</g>'), ('x="55.0" y="136.0"', 'x="44" y="134"')]   # "moving a shopping trolley forwards": it was pushed at its front, not at its handle
FILMS["sc3-5.1"] = PIC("sc3", 3, "5.1", "17711a8c", lambda v: (weigh(v), place(v, "fm", y=100), redo(v, *TROLLEY)))   # y: room for the bag above the subtitle


# ---------------------------------------------------------------- magnets (Science 3 and 5)
CLIPS = [('<path d="M112 ', '<path d="M156 '), ('<path d="M360 ', '<path d="M314 '), ('h-10 z" fill="none"', 'h-10 z" fill="#fff"')]   # the chains hang under the ends of the magnet, before the field lines, as in the still
ART = lambda id, svg, x, y, w, **k: dict(a="art", id=id, svg=svg, x=x, y=y, w=w, **k)
FRIDGE = (f'<svg viewBox="0 0 200 300" xmlns="http://www.w3.org/2000/svg"><path d="M34 284v10M166 284v10" stroke="{INK}" stroke-width="12"/><rect x="10" y="6" width="180" height="280" rx="16" fill="#E8EEF5" {SW}/><path d="M10 92H190" {SW}/>'
          f'<path d="M30 40V72M30 114V170" stroke="{GREY}" stroke-width="9" stroke-linecap="round"/></svg>')


def fridge(v):   # "Maya's magnet attracts the fridge door": the magnet stuck to an ice cube
    redo(v, *CLIPS)
    for i in (0, 10):
        ice = next(a for a in acts(v[i:i + 1], a="emoji") if a["html"] == "🧊"); do = step(v, ice); mag = next(a for a in do if a.get("html") == "🧲"); mag.update(x=690, y=228); when = {k: ice[k] for k in ("on", "at") if k in ice}; do[do.index(ice)] = ART("fr", FRIDGE, 622, 146, 190, **when)
        if i: do.insert(do.index(mag), dict(mag, html="🖼️", size=70))
        next(a for a in do if a.get("html") == "🖼️").update(x=678, y=262)


FILMS["sc3-5.4"] = PIC("sc3", 3, "5.4", "17711a8c", fridge)

NAIL = ('<g data-p="clip"><text x="80" y="290" font-size="52" text-anchor="middle">📎</text></g>', '<g data-p="clip"><g transform="translate(80 272) rotate(42) scale(1.2) translate(-80 -272)"><rect x="76" y="250" width="8" height="38" fill="#90A4AE"/><rect x="76" y="250" width="3.5" height="38" fill="#CFD8DC"/><path d="M76 288H84L80 300Z" fill="#78909C"/><rect x="67" y="244" width="26" height="8" rx="3" fill="#78909C"/><rect x="67" y="244" width="26" height="3.5" rx="1.7" fill="#B0BEC5"/></g></g>')


CAN = ('<svg viewBox="0 0 100 160" xmlns="http://www.w3.org/2000/svg"><path d="M20 24L30 10H70L80 24Z" fill="#AEB9C6"/><rect x="28" y="5" width="44" height="7" rx="3" fill="#DCE3EA"/><path d="M12 32Q12 24 20 24H80Q88 24 88 32V134Q88 142 80 148H20Q12 142 12 134Z" fill="#C9D3DE"/>'
       '<path d="M12 54H88V112H12Z" fill="#2F6FEB"/><path d="M12 92Q31 74 50 88T88 80V112H12Z" fill="#7EC8F2"/><path d="M20 26H30V146H22Q14 141 14 134V32Z" fill="#fff" opacity=".45"/><path d="M78 26H80Q88 26 88 34V134Q88 141 80 146H78Z" fill="#8A97A6" opacity=".45"/></svg>')
RING = '<svg viewBox="0 0 120 120" xmlns="http://www.w3.org/2000/svg"><circle cx="60" cy="60" r="42" fill="none" stroke="#C98A00" stroke-width="20"/><circle cx="60" cy="60" r="43" fill="none" stroke="#FFC928" stroke-width="13"/><path d="M27 40A39 39 0 0 1 52 22" fill="none" stroke="#FFF1B0" stroke-width="5" stroke-linecap="round"/></svg>'


def cans(v):   # "a shiny drink can … made of aluminium" was the plastic cup of the scene before (Stage 3) or a tin of food (Stage 5)
    a = next(a for z in v for s in z["steps"] if "drink can" in s["say"] for a in s["do"] if a["a"] == "emoji" and a["html"] in "🥤🥫" and "steel" not in a.get("on", "")); do = step(v, a); w = a["size"] * .72; do[do.index(a)] = ART("dk", CAN, a["x"] + a["size"] * .22, a["y"], w, **{k: a[k] for k in ("on", "at") if k in a})


def spoon(v):   # "Try a steel spoon. It sticks!": the key went up and the spoon lay on the tray; "The steel nail!": a paper clip went up
    stick = [GO("translate(0,0)"), GO("translate(-125px,-178px)")]; key = acts(v, a="pa", art="ty", p="key"); key[0].update(p="spoon", kf=stick)   # it hangs at the poles, as in the still
    for a in key[1:]: step(v, a).append(dict(a, p="spoon", kf=stick))   # "iron and steel", "steel things": the steel spoon too
    cans(v); ring = next(a for a in acts(v, a="emoji") if a["html"] == "💍"); do = step(v, ring); do[do.index(ring)] = ART("ring", RING, 645, 205, 120)   # "a gold ring" was a silver one with a diamond
    redo(v, NAIL, scenes=[3]); acts(v[3:4], a="pa", art="ty", p="clip")[0]["kf"] = [GO("translate(0,0)"), GO("translate(224px,-260px)")]


FILMS["sc3-5.5"] = PIC("sc3", 3, "5.5", "17711a8c", spoon)


def south(v):   # "Two south poles push apart!": two north poles met
    redo(v, *CLIPS); a = acts(v[7:8], a="art", id="ml")[0]
    for x, y in ((">N<", ">S<"), (RED, BLUE)): a["svg"] = a["svg"].replace(x, "\0").replace(y, x).replace("\0", y)


FILMS["sc5-5.6"] = PIC("sc5", 5, "5.6", "6a68486d", south)


# ---------------------------------------------------------------- circuits (Science 4 and 6)
def wires(y, patch, right=250): return [(f"L{right} {y} M210 {y}", f"L{right - 11} {y} M221 {y}"), (f'x="214" y="{patch}" width="32"', f'x="224" y="{patch}" width="12"')]   # the wires stopped 11 short of the lines of the cell


LOOP, SER, PAR = wires(270, 246), wires(260, 240), wires(290, 270)
FADE = lambda a, b: [{"opacity": a}, {"opacity": b}]
PA = lambda art, p, kf, dur=.5, **k: dict(a="pa", art=art, p=p, kf=kf, dur=dur, **dict(dict(fill="forwards", nopoint=True), **k))


def hide(v, i, art, *p):   # parts that stay hidden from the start of scene i until something shows them
    a = next(a for a in acts(v[i:i + 1], a="pa", art=art) if a["kf"] == FADE(0, 0)); a["p"] = [*a["p"], *p]


def on(v, i, art, old, new):   # light and current come in as soon as the loop is closed
    L = [a for a in acts(v[i:i + 1], art=art) if a.get("on") == old and (a["a"] == "flow" or a.get("p") == "L1g")]; assert L; [a.update(on=new) for a in L]


def dots(v, i, path):   # the current lies in a group of its own, so that it can stop
    redo(v, (path, ""), ("</svg>", f'<g data-p="dots">{path}</g></svg>'), scenes=[i])


def conductors(v):   # 4 6.1: the bulb shone with the switch open and before anything lay in the gap; the current ran on through the rubber band
    redo(v, *LOOP); hide(v, 0, "sl", "L1g"); [hide(v, i, "ts", "glow") for i in (4, 5, 7)]; dots(v, 5, '<path data-p="pWire" d="M70 250 L70 70 L430 70 L430 250 L70 250" fill="none"/>')
    next(a for a in acts(v[5:6], art="ts") if a.get("p") == ["clip", "glow"])["p"] = ["clip", "glow", "dots"]; on(v, 3, "sl", "flows round", "loop"); on(v, 8, "sl", "must be complete", "be complete"); on(v, 10, "sl", "Light", "it up")


FILMS["sc4-6.1"] = PIC("sc4", 4, "6.1", "f7cb9817", conductors)

DIP = '<path d="M200 70 L200 180 M290 70 L290 180" stroke="#1B2433" stroke-width="5"/>'; WATER = '<rect x="183" y="150" width="124" height="79" fill="#CFE6FB"/>'


def water(v):   # 4 6.2: the battery covered the words "salty water", the wires ended at the top of the water and the current jumped through the air above it
    redo(v, *LOOP); redo(v, (DIP, ""), (WATER, WATER + DIP), ('x="245" y="262"', 'x="245" y="215"'), ("L70 70 L410 70 L410 270 L230 270", "L70 70 L200 70 L200 180 L290 180 L290 70 L410 70 L410 270 L230 270"), scenes=[2, 7]); on(v, 4, "sl", "touch the switch", "the switch")


FILMS["sc4-6.2"] = PIC("sc4", 4, "6.2", "f7cb9817", water)


def switches(v):   # 4 6.4: "Closed: on" with the switch open and the bulb on; the bulb went on shining after "opens a gap"; a later move of the switch held the earlier ones back
    redo(v, *LOOP)
    for i in (3, 4, 9):
        hide(v, i, "sl", "L1g"); [a.update(fill="forwards") for a in acts(v[i:i + 1], a="pa", art="sl", p="lever")[1:]]
        for a in acts(v[i:i + 1], a="pa", art="sl", p="L1g"):
            if a["kf"][0]["opacity"] == 0: a.update(kf=[{"opacity": 0}, {"opacity": 0, "offset": .5}, {"opacity": 1}], dur=.8, **({"on": "closes"} if a["on"] == "ding dong" else {}))   # it lights up when the lever is down
    flick = acts(v[2:3], a="pa", art="sl", p="L1g")[0]; step(v, flick).remove(flick)   # it went out for a moment although the switch was closed
    gap = acts(v[7:8], a="pa", art="sl", p="lever")[0]; step(v, gap).append(PA("sl", "L1g", FADE(1, 0), .3, on="opens a gap"))


FILMS["sc4-6.4"] = PIC("sc4", 4, "6.4", "f7cb9817", switches)

SWITCH = [("M30 70 H70 M90 70 H130", "M30 70 H74 M86 70 H130"), ('M410 70 H440" stroke', 'M410 70 H440" fill="none" stroke')]   # the switch was filled black
LAMP = lambda x, y, p: (f'<g data-p="{p}g" data-o="50% 50%"><circle cx="{x}" cy="{y}" r="34" fill="{YEL}" opacity=".55"/></g><g data-p="{p}"><circle cx="{x}" cy="{y}" r="20" fill="#fff" {SW}/><path d="M{x - 14} {y - 14} L{x + 14} {y + 14} M{x + 14} {y - 14} L{x - 14} {y + 14}" stroke="{INK}" stroke-width="4"/></g>')
BUZZ = lambda x, y: f'<path d="M{x - 24} {y}H{x - 15}V{y - 15}M{x + 24} {y}H{x + 15}V{y - 15}" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/><path d="M{x - 20} {y - 15}a20 20 0 0 1 40 0z" fill="#fff" {SW}/>'   # the site's own symbol (web/figures2.js)
GAP = lambda x, w=40: f'<rect x="{x - w / 2:g}" y="48" width="{w}" height="24" fill="{PAPER}"/>'


def one_loop(parts, paths="", top="L70 60 L390 60"):
    return (f'<svg viewBox="0 0 460 320" xmlns="http://www.w3.org/2000/svg"><path d="M70 260 L70 60 L390 60 L390 260 L239 260 M221 260 L70 260" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>{parts}<path d="M224 234 V286 M236 246 V274" stroke="{INK}" stroke-width="6"/>'
            f'{paths or f"""<path data-p="pS" d="M230 260 L70 260 {top} L390 260 L230 260" fill="none"/>"""}{TXT("series: one loop", 230, 310, 20)}</svg>')


def components(v):
    """4 6.5: wires and switch as above; the bulb shone although the wire had a gap where the second battery was to come; "a buzzer and one bulb" were two bulbs, "three bulbs" were two"""
    redo(v, *SWITCH, *SER, *wires(270, 246, 320), ("M246 270 H294", "M239 270 H294"), ('<g data-p="cell2">', f'<g data-p="w2"><path d="M239 270 H309" stroke="{INK}" stroke-width="5"/></g><g data-p="cell2">'))
    for i in (7, 10): c = acts(v[i:i + 1], a="pa", art="b2", p="cell2")[0]; step(v, c).append(PA("b2", "w2", FADE(1, 0), **{k: c[k] for k in ("on", "at") if k in c}))
    # the buzzer, when it is named
    sw = acts(v[3:4], a="pa", art="ser", p="s3")[0]; hide(v, 3, "ser", "s5"); step(v, sw).append(dict(sw, p="s5", on="a buzzer")); redo(v, ('<g data-p="s3">', f'<g data-p="s5"><path d="M30 220H60M100 220H130" stroke="{INK}" stroke-width="5"/>{BUZZ(80, 220)}{TXT("buzzer", 80, 270, 20)}</g><g data-p="s3">'), scenes=[3])
    # a buzzer and one bulb, then a second buzzer
    z = v[5:6]; track = lambda p, *xs: f'<g data-p="{p}"><path data-p="p{p}" d="M230 260 L70 260 L70 60 ' + " ".join(f"L{x - 15} 60 L{x - 15} 45 L{x + 15} 45 L{x + 15} 60" for x in xs) + ' L390 60 L390 260 L230 260" fill="none"/></g>'
    art = acts(z, a="art")[0]; do = step(v, art); art["svg"] = one_loop(GAP(130) + LAMP(130, 60, "L1") + GAP(230, 30) + BUZZ(230, 60) + TXT("buzzer", 230, 94, 18) + f'<g data-p="b2">{GAP(330, 30)}{BUZZ(330, 60)}{TXT("buzzer", 330, 94, 18)}</g>', track("A", 230) + track("B", 230, 330))
    do.remove(next(a for a in do if a.get("p") == "L2g")); flow = next(a for a in do if a["a"] == "flow"); flow.update(path="pA", on="buzzes"); next(a for a in do if a.get("p") == "L1g")["on"] = "buzzes"; next(a for a in do if a.get("html") == "🔊")["on"] = "buzzes"
    do.insert(1, PA("ser", ["b2", "B"], FADE(0, 0), .05, fill="both", at=0)); do += [dict(flow, path="pB"), PA("ser", ["b2", "B"], FADE(0, 1), on="second buzzer"), PA("ser", "A", FADE(1, 0), on="second buzzer"), PA("ser", "L1g", FADE(1, .35), .6, on="second buzzer")]
    # three bulbs
    acts(v[6:7], a="art")[0]["svg"] = one_loop("".join(GAP(x) + LAMP(x, 60, p) for x, p in ((130, "L1"), (230, "L2"), (330, "L3"))))
    for a in acts(v[6:7], a="pa", art="ser", p="L2g"): step(v, a).append(dict(a, p="L3g"))


FILMS["sc4-6.5"] = PIC("sc4", 4, "6.5", "f7cb9817", components)

OUT_OF_LINE = [GO("translate(0px,0px) rotate(0deg)"), GO("translate(0px,-30px) rotate(25deg)")]   # the broken lamp comes out of its place, the wire has a gap there


def lights(v):
    """6 5.4: wires and switch as above; when a lamp breaks, the loop has a gap there and the current stops with the light (a second drawing lay over the first); "the old lights were wired in series" showed the parallel circuit"""
    redo(v, *SWITCH, *SER, *PAR); breaks = v[3]["steps"][1]["do"]; breaks[:] = [a for a in breaks if a["a"] != "fadeout" and "ser2" not in (a.get("id"), a.get("art"))]; acts(v[3:4], art="ser", p="L2")[0]["kf"] = OUT_OF_LINE
    for i in (0, 3, 5): dots(v, i, '<path data-p="pS" d="M230 260 L70 260 L70 60 L390 60 L390 260 L230 260" fill="none"/>')
    stop = lambda **k: PA("ser", "dots", FADE(1, 0), .3, **k); breaks.append(stop(on="breaks")); v[0]["steps"][0]["do"] += [stop(on="breaks"), PA("ser", "L2", OUT_OF_LINE, .4, on="breaks")]; v[5]["steps"][1]["do"] += [stop(at=.2), PA("ser", "L2", OUT_OF_LINE, .4, at=.2)]; acts(v[6:7], art="par", p="L2")[0]["kf"] = OUT_OF_LINE
    old = [dict(a) for a in v[7]["steps"][1]["do"] if a.get("id") == "ser" or a.get("art") == "ser"][:4]; assert [a["a"] for a in old] == ["art", "pa", "pa", "flow"]; new = v[9]["steps"][0]["do"]
    for a in new: a.pop("on", None); a["at"] = 3.4 if a["a"] == "art" else 3.6
    v[9]["steps"][0]["do"] = old + [dict(a="fadeout", id="ser", at=3.1)] + new


FILMS["sc6-5.4"] = PIC("sc6", 6, "5.4", "f7cb9817", lights)


# ---------------------------------------------------------------- Science 6
FILMS["sc6-5.1"] = PIC("sc6", 6, "5.1", "f7cb9817", weigh)   # the forcemeter as in Stage 3; the scenes with the astronaut stay: the emoji font of this machine draws her otherwise than the film
HEADS = [("M75 289 L55 231", "M75 289 L66 263"), ("M116 294 L164 226", "M116 294 L143 256"), ("M309 287 L321 233", "M309 287 L314 264"), ("M193 146 L197 94", "M193 146 L195 122"), ("M350 151 L380 89", "M350 151 L367 116")]   # the arrowheads stood on the names


def web(v, *more):   # one small dot of energy at a time: two big ones would hide the arrows, which are shorter now
    redo(v, *HEADS, *more); [a.update(n=1, r=5) for a in acts(v, a="flow", art="web")]


FILMS["sc6-4.1"] = PIC("sc6", 6, "4.1", "f7cb9817", web)
FILMS["sc6-4.2"] = PIC("sc6", 6, "4.2", "f7cb9817", lambda v: web(v, ("M266 247 L344 153", "M266 247 L328 172"), ("M302 191 L378 99", "M302 191 L362 118")))


# ---------------------------------------------------------------- the same faults in films that were not in the table
BOOK = [('x="246.0" y="230.0"', 'x="246" y="250"'), ("M230 175 L230 55", "M230 175 L230 65")]   # "gravity" lay on the edge of the table; "They are balanced!" with one arrow longer than the other


def gauge(v): weigh(v); place(v, "fm", y=100); [a.update(at=1.0) for a in acts(v, a="pa", art="fm")]; redo(v, *BOOK)   # Science 5 lesson 5.1, one sentence long: 0 is seen for a moment, then the bag


FILMS["sc5-5.1"] = PIC("sc5", 5, "5.1", "6b7ed44e", gauge)
FILMS["sc5-5.5"] = PIC("sc5", 5, "5.5", "6a68486d", cans)


def torch(v):   # Science 2 lesson 6.3 (its script calls it 5.2): "Kai's torch will not light up" with the bulb on; wires with gaps while the voice says "the loop has no gaps"; "a switch makes a gap" with the switch closed
    redo(v, *LOOP); hide(v, 0, "sl", "L1g"); lever = lambda i: acts(v[i:i + 1], a="pa", art="sl", p="lever")
    loose = lever(0)[0]; step(v, loose).append(dict(a="pa", art="sl", p="lever", kf=[{"filter": "none"}, {"filter": "drop-shadow(0 0 12px #FFB800) drop-shadow(0 0 5px #FFB800) brightness(1.12)"}, {"filter": "none"}], dur=1.2, fill="none", on="come loose", pt=True)); loose.pop("on"); loose.pop("pt"); loose.update(at=0, nopoint=True)   # it is loose from the start, the hand shows it when it is found
    lit = [a for a in v[5]["steps"][3]["do"] if a.get("art") == "sl"]; v[5]["steps"][3]["do"] = [a for a in v[5]["steps"][3]["do"] if a.get("art") != "sl"]; v[5]["steps"][2]["do"] += [dict(a, at=.5) for a in lit]
    on(v, 6, "sl", "complete loop", "wires, to make"); [a.update(on="makes a gap") for a in acts(v[7:8], art="sl", on="turn things off")]; lever(8)[1]["on"] = "The loop is"; on(v, 8, "sl", "lights up", "complete, and")


FILMS["sc2-6.3"] = PIC("sc2", 2, "6.3", "ef2a489a", torch, script=(5, "5.2"))


KETTLE = (f'<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg"><path d="M150 184H196" stroke="{INK}" stroke-width="5" stroke-linecap="round"/><path d="M140 78H164Q178 78 178 92V136Q178 150 164 150H150" fill="none" stroke="{INK}" stroke-width="12"/><path d="M70 84L38 70L44 92L66 116Z" fill="#C9D3DE" {SW}/>'
          f'<path d="M56 172L70 72Q72 62 84 62H128Q140 62 142 72L156 172Z" fill="#C9D3DE" {SW}/><path d="M80 62Q106 38 132 62Z" fill="{GREY}" {SW}/><rect x="48" y="172" width="116" height="16" rx="7" fill="{INK}"/><path d="M34 58q-9 -10 0 -20t0 -20M20 62q-9 -10 0 -20" fill="none" stroke="{GREY}" stroke-width="4" stroke-linecap="round"/></svg>')


def as_filmed(v):   # not a repair: the emoji font of this machine has the torch upside down and the teapot turned round against the film; with this the old page is the film
    torch_ = '<text x="420" y="100" font-size="54" text-anchor="middle">🔦</text>'; redo(v, (torch_, f'<g transform="translate(0 162.6) scale(1 -1)">{torch_}</g>'))
    for i in (0, 9):
        a = next(a for a in acts(v[i:i + 1], a="emoji", html="🫖")); do = step(v, a); z = a["size"]; do[do.index(a)] = ART("ke", f'<svg viewBox="0 0 {z * 1.2:g} {z * 1.2:g}" xmlns="http://www.w3.org/2000/svg"><text transform="translate({z * 1.2:g} 0) scale(-1 1)" x="{z * .56:g}" y="{z * .856:g}" font-size="{z}" text-anchor="middle">🫖</text></svg>', a["x"], a["y"], z * 1.2, **{k: a[k] for k in ("on", "at") if k in a})


FILMS["sc2-6.2-as-filmed"] = PIC("sc2", 2, "6.2", "ef2a489a", as_filmed, script=(5, "5.1"))


def kitchen(v):   # Science 2 lesson 6.2: "the fridge hums, the kettle boils … all use electricity from the mains" with a melting ice cube and a teapot; the wires stopped short of the battery
    redo(v, *LOOP); ice = _re.compile(r'<text x="(\d+)" y="100" font-size="54" text-anchor="middle">🧊</text>'); n = 0
    for a in acts(v, a="art"): a["svg"], k = ice.subn(lambda m: FRIDGE.replace("<svg ", f'<svg x="{int(m[1]) - 23}" y="40" width="46" height="69" ', 1).replace('stroke-width="4"', 'stroke-width="9"'), a["svg"]); n += k
    assert n == 2
    for i, x, y in ((0, 655, 222), (9, 648, 222)):
        for html, id, svg, x, y, w in (("🧊", "fr", FRIDGE, x, y, 82), ("🫖", "ke", KETTLE, x + 122, y + 12, 112)): a = next(a for a in acts(v[i:i + 1]) if html in a.get("html", "") + a.get("svg", "")); do = step(v, a); do[do.index(a)] = ART(id, svg, x, y, w, **{k: a[k] for k in ("on", "at") if k in a})


FILMS["sc2-6.2"] = PIC("sc2", 2, "6.2", "ef2a489a", kitchen, script=(5, "5.1"), after="sc2-6.2-as-filmed")


# ---------------------------------------------------------------- second part (28 Dec): faults of the site's stills that the films share; the drawings come from the repaired stills
def still(name, a, b):
    """the piece of a still of the site (web/library/vfig) from `a` up to and with `b`"""
    s = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "..", "..", "..", "web", "library", "vfig", name + ".svg"), encoding="utf8").read(); i = s.index(a); return s[i:s.index(b, i) + len(b)]


def straw(v):
    """6 6.2: the part of the straw in the water was drawn steeper than the part in the air; seen from above it looks higher than it is. The light goes from the real end (dotted) to the eye, 36.3 degrees in the water and 51.9 in the air (n = 1.33)"""
    redo(v, ("M190 160 L160 340", "M190 160 L100 249"), ('d="M190 160 L120 280" stroke="#E0483E" stroke-width="14" stroke-linecap="round" stroke-dasharray="6 10" opacity=".5"', 'd="M190 160 L100 314" stroke="#E0483E" stroke-width="3" stroke-linecap="round" stroke-dasharray="2 9"'), ("M130 330 L170 160 L330 70", "M100 314 L213 160 L328 70"),
         ('<text  x="190" y="150" font-size="17" text-anchor="middle" fill="#1B2433">water surface</text>', '<text x="312" y="156" font-size="17" fill="#1B2433">water</text><text x="312" y="177" font-size="17" fill="#1B2433">surface</text>'))
    v[2]["steps"][1]["do"].append(PA("straw", "real", FADE(0, 1), on="passes")); glow = next(a for a in acts(v[:1], a="pa", p="bent"))   # the light starts at something that can be seen
    last = v[9]["steps"][0]["do"]; real = next(a for a in last if a.get("p") == "real"); last[last.index(real)] = PA("straw", "real", FADE(0, 1), at=.1, fill="both"); last.append({k: x for k, x in dict(glow, on="look broken").items() if k != "pt"})


FILMS["sc6-6.2"] = PIC("sc6", 6, "6.2", "b3c2e7d3", straw)

EMOJI = lambda e, x, y: f'<text x="{x}" y="{y}" font-size="70" text-anchor="middle">{e}</text>'
FROGS = "sc3/fb7bc4db66f2"; SPAWN, TADPOLE = still(FROGS, '<circle cx="218" cy="52" r="14"', '<circle cx="255" cy="82" r="5" fill="#3D4A3D" />'), still(FROGS, '<g transform="translate(360 156) scale(.68)">', "</g>")
CHRYSALIS = (f'<path d="M206 291H274" stroke="#7A5A3E" stroke-width="7" stroke-linecap="round"/><path d="M240 291V299" stroke="{INK}" stroke-width="3"/><path d="M240 298C257 301 260 319 255 335C251 349 245 358 240 363C235 358 229 349 225 335C220 319 223 301 240 298Z" fill="#8FBF5A" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/>'
             f'<path d="M223 319Q240 328 257 319M224 331Q240 340 256 331M229 344Q240 351 251 344" fill="none" stroke="{INK}" stroke-width="2"/>')


def cycles(v):
    """3 4.2: the tadpole was a fish, the froglet a lizard, the chrysalis red beans, the young hen a chick, the jelly "full of tiny black dots" bubbles without dots; an arrowhead stood on the words hen, frog and butterfly"""
    redo(v, ("M395 270 Q380 320 300 335", "M392 284 Q378 323 300 335"), ("M180 335 Q100 320 85 270", "M180 335 Q104 325 89 288"), (EMOJI("🐥", 240, 354), still("sc3/b241ab7d9850", '<g transform="translate(207 294) scale(.55)">', "</g></g>").replace("translate(207 294) scale(.55)", "translate(190 275) scale(.8)")), (EMOJI("🫘", 240, 354), CHRYSALIS),
         (EMOJI("🫧", 240, 94), SPAWN), (EMOJI("🐟", 400, 224), TADPOLE), (EMOJI("🦎", 240, 354), still(FROGS, '<g transform="translate(228 330) scale(.72)">', "</g>").replace("translate(228", "translate(222")), (EMOJI("🐸", 80, 224), still(FROGS, '<g transform="translate(80 203) scale(1.05)">', "</g>")))
    swim = "".join(f'<g transform="translate({x} {y})">{TADPOLE}</g>' for x, y in ((0, 0), (62, 26), (14, 56)))
    for e, box, x, y, w in (("🫧", "200 26 84 74", 622, 200, 130), ("🐟", "370 180 150 104", 796, 214, 130)):
        a = next(a for a in acts(v[:1], a="emoji") if a["html"] == e); do = step(v, a); do[do.index(a)] = ART(a.get("id", "jelly"), f'<svg viewBox="{box}" xmlns="http://www.w3.org/2000/svg">{SPAWN if e == "🫧" else swim}</svg>', x, y, w, on=a["on"])


FILMS["sc3-4.2"] = PIC("sc3", 3, "4.2", "07a6538b", cycles)

AIR = lambda x, y: (f'<g data-p="air" data-o="50% 100%"><g data-p="airS" data-o="50% 100%"><path d="M200 200V172" stroke="{BLUE}" stroke-width="10"/></g><g data-p="airH"><path d="M180 192L200 152L220 192Z" fill="{BLUE}"/></g>'
                    f'<g data-p="airL"><text x="{x}" y="{y}" font-size="18" fill="{BLUE}" style="fill:{BLUE}">air resistance</text></g></g>')
OLD_AIR = f'<g data-p="air" data-o="50% 100%"><path d="M200 200 L200 160" stroke="{BLUE}" stroke-width="10" stroke-linecap="round" marker-end="url(#afair)"/><text  x="216.0" y="180.0" font-size="18" text-anchor="start" fill="{BLUE}" style="fill:{BLUE}">air resistance</text></g>'
FILMED = '<image x="151.92" y="218.18" width="95.35" height="88.89" href="data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHYAAABuCAMAAADF/BfVAAAAwFBMVEUTqZ3p6+jmoSDmpKFYnN+eXl3lX14iy6PmnGdb1avi0bLkYKGl3d3RMZSZmZr29e8jYtOS5rMUqnpvZGRerKbQdBSXr9OalF9dbtKdYsfupNI3juusHXKxLonqyWdv1stjmWunVKQeVLu0ijTaW8G1fS1mdq8UzsB5xnWFxmn+/PXW1dDMysXu6eb8iIXo49v1SrD6+fP49/SoFG7v+PE4mvoWSsf6+PH2dXLs29QMqY4RyK9OedK2t7TjS0b29O/6gi59AAAAQHRSTlP/8v////////////////+Q//////////////////////////////////8A///9////L27/+f//TP////////+wXBMrnQAACshJREFUeNrFmglbo8oShmmJCcEImYljvK6jHufcS9P26ZYZQpTh//+rU1W9QBaXOMqtx8TEJS9frU1DkP1fLHj/vyp61g0riqZJS3pXfg5WlaVurVS6KJixAo3pT8AixFG8Tci+fJlMCJ2WH4vVKSKJMTA2cURvSGblB2LLhpiDdbu6WuECuCjUx2BVptLCM39aO6MnAK9yEaw/BovQYyKe/VyhooFggI3JvODCJIFWWfpuLCtI6c8Vaw8AueNx8PVrYME25pRhzXuxCmKK0LOznxt2Np1O0c/j8Ve0YGztiOyK2Ey9B6sKog42kIMBQn/BA7CBwQb0HbBBsFzCu/F4gi5Pd8fqYjJYx5JIfJr+QuwZYpfLJSKXXwMQPVoGj4+PI/gaEbjZGWupg7Mz6+UBUacGijYNBmMQh1h8hpejUQBAhMIzgEHwDliVlVqw45Mnayf2ADzQYs8GTq3HjlAqKSbuZKN5PY9VCqDs9Po/xk7Anp4I24X+urlBtR6Jjh6PEUpmPH01YW/Fpsg8PT1wWIMGyWvYXzfB1RVl8tLGF2I7MlRIq8e/R8R1eVW+jG2I6ewvMgveUDu+wqoZBYErI6AuHfdvk1iseF1tmYJS4v3TGr4l8PRmhXoT+HodIXVE2K4BGOSW5StYiOnpKrIlA9ernRL2LAhADtiVpz+uYkHzGJuWztQLWEPdhB6iIdeotVU0GARYKKOxNygf52SLXQbjL3EcM/aC2vIZrYcP5w8PDxfXgJ0S1eW2wRo2PMirG9j/Xl5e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"/>'   # the second parachute as the films have it (from 6 5.2, 12 s): the emoji font of this machine draws it otherwise
SKY = [(FILMED, still("sc6/73357adb8191", '<g transform="translate(200 291) scale(.95)">', "</g>")), ("M90 130 L190 230 M310 130 L210 230 M200 130 L200 230", "M90 130 L181 228 M310 130 L219 228 M200 130 L200 217")]
FLOAT = [("M160 190 L160 130", "M160 150 L160 94"), ('x="176.0" y="160.0"', 'x="186" y="98"'), ("M160 140 L160 200", "M160 150 L160 206"), ('x="144.0" y="170.0"', 'x="134" y="214"')]   # both arrows from the middle of the cork and as long (it floats), the words beside them


def sky(v, i, word=(230, 38), end=None):
    """scene i: a person on the lines, not a second parachute; "air resistance" is free at `word`; its arrow grows up to y = `end`, the head and the words keep their shape (they were stretched)"""
    redo(v, *SKY, (OLD_AIR, AIR(*word)), scenes=[i])
    if end is None: return
    a = next(a for a in acts(v[i:i + 1], a="pa", art="sky", p="air") if a["kf"][-1].get("transform") not in ("none", "scaleY(1)")); when = {k: a[k] for k in ("on", "at", "dur") if k in a}
    step(v, a).extend([PA("sky", "airS", [GO("scaleY(1)"), GO(f"scaleY({(200 - end) / 28:.3f})")], **when), PA("sky", "airH", [GO("translateY(0px)"), GO(f"translateY({end - 172}px)")], **when)] + ([PA("sky", "airL", [GO("translateY(0px)"), GO(f"translateY({38 - word[1]}px)")], **when)] if word[1] != 38 else []))
    a.update(kf=FADE(1, 1), dur=.1, fill="forwards")   # only the hand still goes there


def filmed(v): redo(v, ('<text x="200" y="290" font-size="80" text-anchor="middle">🪂</text>', FILMED))   # not a repair: with this the old page is the film


for _c, _s, _h in ((5, "5.3", "4157add6"), (6, "5.2", "b3c2e7d3")): FILMS[f"sc{_c}-{_s}-as-filmed"] = PIC(f"sc{_c}", _c, _s, _h, filmed)


def air(v):   # 5 5.3
    sky(v, 3, (226, 178), 40); sky(v, 7, end=40); redo(v, *FLOAT, scenes=[6])
    acts(v[3:4], a="pa", p="chute")[0]["kf"] = [dict(GO("scale(.1)"), opacity=0), dict(GO("scale(.25)"), opacity=1, offset=.2), dict(GO("scale(1)"), opacity=1)]   # no small parachute on the head before it is named


FILMS["sc5-5.3"] = PIC("sc5", 5, "5.3", "4157add6", air, after="sc5-5.3-as-filmed")


def skydiver(v):
    """6 5.2: as 5 5.3; "She falls faster and faster" under an open parachute; "Gravity pulls it down. The table pushes it up, just as hard." without any arrow (57-86 s: hidden, then only stretched); one of the two "same size" arrows was longer, "gravity" lay on the edge of the table"""
    sky(v, 0); acts(v[:1], a="pa", p="chute", on="opens")[0].pop("pt"); sky(v, 4, (226, 178)); sky(v, 6, end=90); sky(v, 9, end=40)   # 0: the hand would hide her; 6: "Now the arrows are balanced": 110 up, 110 down; 9: "She slowed down": more up than down
    redo(v, *BOOK)
    for a in acts(v[3:4], a="pa", art="book"):
        if "transform" in a["kf"][0]: a["kf"] = [dict(k, opacity=1) for k in a["kf"]]
    acts(v[9:10], a="pa", p="diver")[0]["p"] = ["diver", "grav", "air"]   # they float together, the parachute does not go over the words


FILMS["sc6-5.2"] = PIC("sc6", 6, "5.2", "b3c2e7d3", skydiver, after="sc6-5.2-as-filmed")
FILMS["sc6-5.3"] = PIC("sc6", 6, "5.3", "b3c2e7d3", lambda v: (redo(v, *FLOAT, scenes=[2, 9]), acts(v[9:10], a="pa", p="coin", on="sank")[0].update(on="The coin")))   # "so it sank!" was said while the coin hung above the water: it sinks during that sentence
FILMS["sc6-3.4"] = PIC("sc6", 6, "3.4", "b3c2e7d3", lambda v: redo(v, ('<circle cx="250" cy="60" r="6" fill="#2E1A0C"/>', ""), *[(f'x="450" y="{a}" font-size="18" text-anchor="end"', f'x="238" y="{b}" font-size="18" text-anchor="middle"') for a, b in ((94, 74), (186, 186), (286, 286))]))   # "humus" and "subsoil" ran out of the box, white on the paper
