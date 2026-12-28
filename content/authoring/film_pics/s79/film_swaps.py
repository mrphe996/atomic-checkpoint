"""Pictures of published films that were not right (review of 27 Dec 2026): only the drawing changes; voice, words, seconds stay. Same form as content/authoring/film_swaps.py.
  FILM_SWAPS=content/authoring/film_pics/s79/film_swaps.py python3 tools/film_patch.py <published film> <name> <new film>
The films of 28 Dec were made with one more step (the whole picture between head line and subtitle from the new page): today's film_patch.py does that only while a card moves, so a film made again can differ from them by hundredths of a second."""
import importlib.util as _u, os as _os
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


def acts(v, **q): return [a for z in v for s in z["steps"] for a in s.get("do", []) if all(a.get(k) == x for k, x in q.items())]


def place(v, id, **k):   # a drawing or a card stands somewhere else
    L = [a for a in acts(v, id=id) if a["a"] in ("art", "text")]; assert L, id; [a.update(k) for a in L]


def step(v, a): return next(s["do"] for z in v for s in z["steps"] if any(x is a for x in s.get("do", [])))


def PIC(tag, course, sec, code, pic, **more): return dict(film=(tag, course, int(sec.split(".")[0]), sec), code=code, say=[], mute=[], caps=[], pic=pic, whole=[(0, 9999)], **more)   # whole: a changed picture comes as a whole from the new page; put together from two moments, the edge of a pause card broke while it opened


def cell(x, y):   # a cell in an upright wire, middle at x, y: its lines lie across the wire, the long line (+) above
    return [(f'<rect x="{x - 12}" y="{y - 30}" width="24" height="60"', f'<rect x="{x - 30}" y="{y - 8}" width="60" height="16"'), (f'M{x - 8} {y - 30}V{y + 30}', f'M{x - 30} {y - 8}H{x + 30}'), (f'M{x + 8} {y - 16}V{y + 16}', f'M{x - 16} {y + 8}H{x + 16}')]


# ---------------------------------------------------------------- Science 7, Unit 12: the cell stood beside its wire and the loop was open there
LOOPS = [('M30 60H330V230H200M140 230H30Z', 'M140 230H30V60H330V230H200'), ('M410 60H710V230H580M520 230H410Z', 'M520 230H410V60H710V230H580'), *cell(30, 145), *cell(410, 145)]   # both loops are drawn through, the cell stands across its wire
GAP = [('M60 60H520V230H340M240 230H60Z', 'M240 230H60V163M60 137V60H520V230H340'), ('<rect x="56" y="120" width="10" height="60"', '<rect x="30" y="153" width="60" height="10"'), ('<rect x="72" y="105" width="8" height="90"', '<rect x="15" y="137" width="90" height="8"'),
       ('<circle cx="290" cy="230" r="34"', '<circle cx="290" cy="230" r="42"')]   # the coin that lights the lamp touches both contacts
FILMS["sc7-12.1"] = PIC("sc7", 7, "12.1", "f141188f", lambda v: (redo(v, *LOOPS, *GAP), place(v, "f1", y=128), place(v, "fe", y=214)))   # the card lay over the title
BELL = [('M80 60H560V300H380M260 300H80Z', 'M260 300H80V60H560V300H380'), *cell(80, 180)]
FILMS["sc7-12.2"] = PIC("sc7", 7, "12.2", "f141188f", lambda v: (redo(v, *LOOPS, *BELL), place(v, "db", y=142)))   # the bell lay over the title
SIGNS = [(' x="58" y="160"', ' x="48" y="172"'), (' x="108" y="160" font-size="24" text-anchor="start"', ' x="48" y="214" font-size="24" text-anchor="end"')]   # + beside the long line, − beside the short one
WHOLE = [('M148 80H80V300H560V212M560 168V80H372M328 80H192', 'M80 80V300H560V80Z')]   # the lamps shone although the wire had gaps until the ammeters came
FILMS["sc7-12.3"] = PIC("sc7", 7, "12.3", "f141188f", lambda v: (redo(v, *cell(80, 190), *SIGNS, *WHOLE), place(v, "cd", y=132)))   # its words lay over the title
FILMS["sc7-12.4"] = PIC("sc7", 7, "12.4", "f141188f", lambda v: redo(v, *cell(80, 190)))


# ---------------------------------------------------------------- Science 7, lesson 2.2: seen from the left the end of the pencil lies over a bigger number, from the right over a smaller one
def px(v):
    redo(v, (">A: 19.8 cm<", ">A: 20.2 cm<"), (">C: 20.2 cm<", ">C: 19.8 cm<")); a, c = (next(x for x in acts(v, art="px", p=p) if "on" in x) for p in ("rA", "rC")); a["p"], c["p"] = "rC", "rA"   # each number still comes when it is said


FILMS["sc7-2.2"] = PIC("sc7", 7, "2.2", "8407438e", px)


# ---------------------------------------------------------------- Science 8
def kj(v):   # protein and fibre had a name and no bar
    bar, val = (next(x for x in acts(v, art="kj", p=p) if "on" in x) for p in ("bar1", "v1")); step(v, bar).extend(dict(q, p=p) for q, p in ((bar, "bar2"), (bar, "bar4"), (val, "v2"), (val, "v4")))
    for p in ("bar2", "bar4"): h = next(x for x in acts(v, art="kj", p=p) if "on" not in x); step(v, h).remove(h)


FILMS["past sc8-1.1"] = _m.FILMS["sc8-1.1"]   # what the film shows already (26 Dec)
FILMS["sc8-1.1"] = PIC("sc8", 8, "1.1", "3b362719", kj, after="past sc8-1.1")
HEAT = [(f"M520 {y}l14 10l-14 10", f"M472 {y}l-14 10l14 10") for y in (190, 280)] + [(f"M80 {y}l-14 10l14 10", f"M128 {y}l14 10l-14 10") for y in (190, 280)]   # endothermic: the heat goes into the beaker
FILMS["sc8-7.2"] = PIC("sc8", 8, "7.2", "fbd332ce", lambda v: redo(v, *HEAT))
SW3 = 'stroke="#1B2433" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'
TXT = lambda x, y, t, size, fill="#1B2433", anchor="middle": f'<text  x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"' + (f' style="fill:{fill}"' if fill != "#1B2433" else "") + f'>{t}</text>'   # as the film's own labels
TURN = lambda a, b: [{"transform": f"rotate({a}deg)"}, {"transform": f"rotate({b}deg)"}]


def balls(cx, cy, p, n, r):   # a nucleus with every proton and neutron to be seen: rows of balls round a middle, the nearest first, by turns
    import math
    S = 1.62 * r; pts = sorted(((S * (i + j / 2) - .2 * r, S * j * .866 - .5 * r) for i in range(-4, 5) for j in range(-4, 5)), key=lambda q: math.hypot(*q))[:p + n]; kind = []
    for i in range(p + n): kind.append("p" if (i % 2 == 0 or kind.count("n") == n) and kind.count("p") < p else "n")
    out = ""
    for (x, y), k in reversed(list(zip(pts, kind))):
        x, y = cx + x * .97 - y * .26, cy + x * .26 + y * .97; out += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{"#E0483E" if k == "p" else "#B8BEC9"}" stroke="#1B2433" stroke-width="2"/>' + (f'<path d="M{x - 4:.1f} {y:.1f}h8M{x:.1f} {y - 4:.1f}v8" stroke="#fff" stroke-width="2"/>' if k == "p" else "")
    return out


def nuclei(v):   # one of the two protons of helium lay under the other balls, and one of the six of carbon and of the eleven of sodium
    import re
    for id, a, b, q in (("he", '<g data-p="nuc">', "</g>", (200, 190, 2, 2, 18)), ("cb", '<g data-p="nuc">', "</g>", (230, 190, 6, 6, 9)), ("is", '<g data-p="c12">', "<text", (170, 140, 6, 6, 14)), ("is", '<g data-p="c14">', "<text", (470, 140, 6, 8, 14)), ("na", '<g data-p="nuc">', "</g>", (230, 210, 11, 12, 9))):
        for x in acts(v, a="art", id=id): x["svg"], k = re.subn(f"({a}).*?({b})", lambda m: m[1] + balls(*q) + m[2], x["svg"]); assert k == 1, id


def turns(v):   # the old page as the film has it: the electrons start to go round some hundredths of a second earlier than the page works it out
    for art, p, at in (("he", "s1", 1.5), ("cb", "s1", .11), ("cb", "s2", 2.55)): a = next(a for a in acts(v, art=art, p=p) if a.get("rep")); a.pop("on"); a["at"] = at


FILMS["past sc8-4.1"] = dict(caps=[], pic=turns)
FILMS["sc8-4.1"] = PIC("sc8", 8, "4.1", "a9f0a152", nuclei, after="past sc8-4.1")


def moments(v):   # the door goes the way it is pushed; the ruler tips as soon as the two coins lie on it, and the single coin comes when it is spoken of
    place(v, "dr", y=240); acts(v, art="dr", p="leaf")[0]["kf"] = TURN(0, -28)
    coin = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="20" ry="8" fill="#FFD84D" {SW3}/>'; two, one, lab = coin(200, 142) + coin(200, 126), coin(440, 142), TXT(200, 100, "2 coins at 10 cm", 19)
    redo(v, (two + one, f'<g data-p="two">{two}</g><g data-p="one">{one}</g>'), (lab, f'<g data-p="lab">{lab}</g>'))
    first = step(v, acts(v, a="art", id="cr")[0]); tips = next(a for a in acts(v, art="cr", p="tilt") if a.get("on") == "tips"); later = step(v, tips); later.remove(tips); show = [{"opacity": 0, "transform": "scale(.85)"}, {"opacity": 1, "transform": "none"}]
    first += [HIDE("cr", p) for p in ("two", "one", "lab")] + [dict(a="pa", art="cr", p=p, kf=show, dur=.5, on="Two coins") for p in ("two", "lab")] + [dict(tips, kf=TURN(0, -12), on="sit")]
    later += [dict(a="pa", art="cr", p="one", kf=show, dur=.5, on="One coin"), dict(tips, kf=TURN(-12, -6), on="placed")]


FILMS["sc8-8.4"] = PIC("sc8", 8, "8.4", "1aa77754", moments)


# ---------------------------------------------------------------- Science 9
def diamond():   # no line from atom to atom in a row: each atom inside keeps its four bonds
    I = '#1B2433'; line = lambda x, y, a, b: f'<path d="M{x} {y}L{a} {b}" stroke="{I}" stroke-width="4"/>'; old = new = ""
    for r in range(3):
        for c in range(4):
            x, y = 60 + c * 60 + (r % 2) * 30, 80 + r * 60; dot = f'<circle cx="{x}" cy="{y}" r="10" fill="{I}"/>'; old += dot; new += dot
            for dx, dy in ((60, 0), (30, 60), (-30, 60)):
                if 40 <= x + dx <= 300 and y + dy <= 200: old += line(x, y, x + dx, y + dy); new += line(x, y, x + dx, y + dy) if dy else ""
    return old, new + line(270, 140, 300, 80)


def leads(x):   # a lamp and a cell over each pair of electrodes
    return f'<circle cx="{x}" cy="44" r="26" fill="#fff" {SW3}/>', f'<path d="M{x - 24} 120V100M{x - 24} 89V54M{x + 24} 120V54M{x - 40} 89H{x - 8}" fill="none" {SW3}/><path d="M{x - 32} 98H{x - 16}" stroke="#1B2433" stroke-width="6"/>'


LAMPS = [('<circle cx="320" cy="60" r="26" fill="#fff" ' + SW3 + '/>', "".join(leads(x)[0] for x in (110, 320, 530))), ('<circle cx="320" cy="60" r="40"', '<circle cx="320" cy="44" r="40"'), ('<circle cx="320" cy="60" r="22"', '<circle cx="320" cy="44" r="22"'),
         ('<path d="M296 120V90H306M344 120V90H334" fill="none" ' + SW3 + '/>', "".join(leads(x)[1] for x in (110, 320, 530)))]
FILMS["sc9-5.4"] = PIC("sc9", 9, "5.4", "52771b07", lambda v: redo(v, diamond(), *LAMPS))


def lamp(x, y, part): return f'<g data-p="{part}"><circle cx="{x}" cy="{y}" r="34" fill="#FFD84D" opacity=".55"/></g><circle cx="{x}" cy="{y}" r="20" fill="#fff" {SW3}/><path d="M{x - 14} {y - 14}L{x + 14} {y + 14}M{x + 14} {y - 14}L{x - 14} {y + 14}" stroke="#1B2433" stroke-width="3"/>'


SHOWN = [{"opacity": 0, "transform": "scale(.85)"}, {"opacity": 1, "transform": "none"}]; OFF = [{"opacity": 1}, {"opacity": 0}]
def back(v, laps=None):   # the dots are the electrons: they leave the short line (−) of the cell
    a = acts(v, a="flow", art="sc")[0]; a["dir"] = "reverse"
    if laps: a["rep"] = laps


def broken(v):   # one lamp breaks: its wire is open, and with the light the dots stop (61.38 s = 23.1 s + 9.57 laps of 4 s); before that the third lamp shines like the others
    redo(v, *cell(80, 190), ("</svg>", f'<g data-p="brk"><rect x="334" y="284" width="38" height="32" fill="#FFFDF6"/><circle cx="320" cy="300" r="20" fill="#fff" {SW3.replace("#1B2433", RED)}/><path d="M306 286L334 314M334 286L306 314" stroke="{RED}" stroke-width="3"/>{TXT(320, 350, "broken lamp", 17, RED)}</g></svg>')); back(v, 9.57)
    next(a for a in acts(v, art="sc", p="g3") if a.get("on") == "dimmer" and "transform" in a["kf"][0])["on"] = "third"; out = next(a for a in acts(v, art="sc", p="g1") if a.get("on") == "out")
    step(v, acts(v, a="art", id="sc")[0]).append(HIDE("sc", "brk")); step(v, out).append(dict(out, p="brk", kf=SHOWN, fill="both"))


def late(art, path, at):   # the old page as the film has it: its dots start some hundredths of a second earlier or later than the page works it out
    def f(v): a = acts(v, a="flow", art=art, path=path)[0]; a.pop("on", None); a["at"] = at
    return dict(caps=[], pic=f)


FILMS["past sc9-12.1"] = late("sc", "cur", 5.39)
FILMS["sc9-12.1"] = PIC("sc9", 9, "12.1", "3f0fd0de", lambda v: (redo(v, *cell(80, 190)), back(v)), after="past sc9-12.1")
FILMS["past sc9-12.2"] = late("sc", "cur", .268)
FILMS["sc9-12.2"] = PIC("sc9", 9, "12.2", "3f0fd0de", broken, after="past sc9-12.2")


dim = lambda *q: lamp(*q).replace('opacity=".55"', 'opacity=".28"')   # two lamps share the voltage of the cell: each shines less than in the parallel circuit


def both():   # the two circuits of the sentence; before, a plain wire lay past the first lamp (no parallel circuit), and the series circuit was missing
    wire = lambda d: f'<path d="{d}" fill="none" stroke="#1B2433" stroke-width="5"/>'; dot = lambda x, y: f'<circle cx="{x}" cy="{y}" r="6" fill="#1B2433"/>'
    source = lambda x, y: f'<rect x="{x - 30}" y="{y - 8}" width="60" height="16" fill="#FFFDF6"/><path d="M{x - 30} {y - 8}H{x + 30}" stroke="#1B2433" stroke-width="5"/><path d="M{x - 16} {y + 8}H{x + 16}" stroke="#1B2433" stroke-width="9"/>'
    return SVG(640, 480, wire("M80 50H560V190H80Z") + source(80, 120) + dim(240, 50, "s1") + dim(400, 50, "s2") + TXT(320, 138, "series", 22) + f'<g data-p="sgap"><rect x="364" y="14" width="72" height="72" fill="#FFFDF6"/>{dot(364, 50)}{dot(436, 50)}{TXT(400, 84, "lamp removed", 17, RED)}</g>'
               + wire("M80 260H560V440H80ZM320 260V440") + source(80, 350) + lamp(320, 350, "g1") + lamp(560, 350, "g2") + TXT(200, 358, "parallel", 22) + f'<g data-p="gap"><rect x="524" y="314" width="72" height="72" fill="#FFFDF6"/>{dot(560, 314)}{dot(560, 386)}{TXT(450, 356, "lamp removed", 17, RED)}</g>')


def parallel(v):
    a = acts(v, a="art", id="pc")[0]; a["svg"] = both(); step(v, a).append(HIDE("pc", "sgap")); q = next(z["do"] for y in v for z in y["steps"] if z["say"].startswith("Watch. In the series circuit"))
    q += [dict(a="pa", art="pc", p="sgap", kf=SHOWN, dur=.5, on="removing")] + [dict(a="pa", art="pc", p=p, kf=OFF, dur=.3, on="removing", fill="forwards") for p in ("s1", "s2")]


FILMS["sc9-12.3"] = PIC("sc9", 9, "12.3", "3f0fd0de", parallel)


def key(v):   # the key hung in the water while the level was still read as 50, and then it went down through the bottom of the cylinder
    redo(v, ('<g data-p="key">', '<clipPath id="ck"><rect x="190" y="20" width="140" height="330"/></clipPath><g clip-path="url(#ck)"><g data-p="key">'), ('<path d="M260 20V240"', '<path d="M260 -100V240"'), ('<g data-p="v1">', '</g><g data-p="v1">'))
    k = next(a for a in acts(v, art="ck", p="key") if a.get("on")); k.update(kf=[{"transform": "translateY(-112px)"}, {"transform": "translateY(0)"}], fill="both"); w = next(a for a in acts(v, art="ck", p="w2") if a.get("on")); w.update(on="object, and", kf=[{"opacity": 0}, {"opacity": 1}], dur=.6)   # the water rises when the key goes in


FILMS["sc9-9.1"] = PIC("sc9", 9, "9.1", "d07461b0", key)


def scale(v):   # the arrow of 30 N was longer than the one of 50 N; now every newton is 1.2 points
    def arr(x, y, n, col, txt, size=21): s = 1 if n > 0 else -1; m = x + n / 2; return f'<path d="M{x} {y}H{x + n - 12 * s}" stroke="{col}" stroke-width="9"/><path d="M{x + n - 20 * s} {y - 14}L{x + n} {y}L{x + n - 20 * s} {y + 14}Z" fill="{col}"/>' + TXT(m, y - 18, txt, size)
    redo(v, *((arr(x, y, a, c, t, z), arr(X, y, b, c, t, z)) for x, X, y, a, b, c, t, z in ((390, 390, 200, 150, 120, BLUE, "100 N", 21), (390, 390, 270, 90, 60, BLUE, "50 N", 21), (250, 250, 235, -200, -216, "#F28C28", "180 N", 21), (330, 338, 90, -100, -36, RED, "resultant 30 N left", 22))))


FILMS["sc8-8.3"] = PIC("sc8", 8, "8.3", "1aa77754", scale)


# ================================================================ ELSEWHERE: films that are not in the table of 27 Dec
import re as _re
MV = "transform"


def swap1(v, id, pat, new):   # in the drawing `id`: every place that fits the pattern → new (text or function)
    L = acts(v, a="art", id=id); assert L, id
    for a in L: a["svg"], k = _re.subn(pat, new, a["svg"], flags=_re.S); assert k, (id, pat[:60])


def flow(art, path, on, **k): return dict(a="flow", art=art, path=path, on=on, **dict(dict(color=RED, lap=1.6, rep="end", r=7, fade=True), **k))


# ---------------------------------------------------------------- Science 7
def leaf(v):   # the voice counts 20 whole squares and 12 more than half covered; the drawing had 42 and 6
    q = {"full": "", "half": "", "small": ""}; n = dict.fromkeys(q, 0); col = {"full": "#8FD18F", "half": "#FFD84D", "small": "#DADDE3"}
    for r in range(8):
        for c in range(14):
            f = sum(((c + (i + .5) / 20 - 6.5) / 4.7) ** 2 + ((r + (j + .5) / 20 - 4) / 2.25) ** 2 < 1 for i in range(20) for j in range(20)) / 400; k = "full" if f == 1 else "half" if f > .5 else "small"
            if f: n[k] += 1; q[k] += f'<rect x="{30 + c * 40}" y="{30 + r * 40}" width="40" height="40" fill="{col[k]}" opacity=".85"/>'
    assert (n["full"], n["half"]) == (20, 12), n
    for k in q: swap1(v, "lg", f'(<g data-p="{k}">).*?(</g>)', lambda m, k=k: m[1] + q[k] + m[2])
    redo(v, ('cx="310" cy="170" rx="224" ry="116"', 'cx="290" cy="190" rx="188" ry="90"'), ("M90 170H530", "M106 190H474"))


FILMS["sc7-2.3"] = PIC("sc7", 7, "2.3", "8407438e", leaf)


def stone(v):   # the stone hung in the water while the level was read as 38; now it hangs above and goes down when the voice lowers it
    redo(v, ('<g data-p="st"><path d="M280 10V250"', '<clipPath id="cs"><rect x="200" y="12" width="160" height="380"/></clipPath><g clip-path="url(#cs)"><g data-p="st"><path d="M280 -190V250"'), ('<g data-p="v1">', '</g><g data-p="v1">'))
    acts(v, art="dp", p="st")[0].update(kf=[{MV: "translateY(-70px)"}, {MV: "translateY(80px)"}], fill="both")


FILMS["sc7-2.4"] = PIC("sc7", 7, "2.4", "8407438e", stone)


def trials(v):   # the five bars were hidden for the whole scene, the caught ruler vanished, the ring stood round nothing
    for i in range(1, 6):
        hid, bar = (next(a for a in acts(v, art="rd", p=f"t{i}") if (len({str(k) for k in a["kf"]}) == 1) == w) for w in (True, False)); step(v, hid).remove(hid); bar["fill"] = "both"
    acts(v, art="rd", p="ru")[0]["kf"] = [{MV: "translateY(0)"}, {MV: "translateY(70px)"}]; redo(v, ('cx="430" cy="164" r="50"', 'cx="430" cy="84" r="50"'))


FILMS["sc7-2.6"] = PIC("sc7", 7, "2.6", "8407438e", trials)
FILMS["sc7-3.3"] = PIC("sc7", 7, "3.3", "106630e6", lambda v: (place(v, "rh", y=130), place(v, "rw", y=130), swap1(v, "bc", r'<text [^>]*>(white cell:|phagocytosis|platelets:|clots)</text>', "")))   # the soil lay over the title; two names without a cell


def web7(v):   # the arrows were lines with a dot at the end, and the dots of the slanting ones lay under the boxes
    pos = {"grass": (360, 340), "gh": (140, 230), "rab": (360, 220), "mou": (580, 230), "frog": (140, 110), "eagle": (360, 40)}
    def edge(a, b):   # from the rim of box a to the rim of box b
        import math
        (x, y), (X, Y) = pos[a], pos[b]; L = math.hypot(X - x, Y - y); ux, uy = (X - x) / L, (Y - y) / L; out = min(94 / abs(ux) if ux else 1e9, 32 / abs(uy)); x, y, X, Y = x + ux * out, y + uy * out, X - ux * out, Y - uy * out
        return f'<path d="M{x:.0f} {y:.0f}L{X - ux * 12:.0f} {Y - uy * 12:.0f}" stroke="{INK}" stroke-width="4"/><path d="M{X:.1f} {Y:.1f}L{X - ux * 17 - uy * 9:.1f} {Y - uy * 17 + ux * 9:.1f}L{X - ux * 17 + uy * 9:.1f} {Y - uy * 17 - ux * 9:.1f}Z" fill="{INK}"/>'
    for i, (a, b) in enumerate((("grass", "gh"), ("grass", "rab"), ("grass", "mou"), ("gh", "frog"), ("frog", "eagle"), ("rab", "eagle"), ("mou", "eagle")), 1): swap1(v, "fw", f'(<g data-p="e{i}">).*?(</g>)', lambda m, a=a, b=b: m[1] + edge(a, b) + m[2])
    place(v, "fw", y=126)


FILMS["sc7-5.2"] = PIC("sc7", 7, "5.2", "8818ebf0", web7)


def syringe(v):   # the plunger went through the particles of the air, which stayed where they were; now they are pushed together in front of it
    P = [150 + k * 40 for k in range(7)]
    redo(v, *((f'<circle cx="{x}" cy="{58 + k % 2 * 16}" r="6" fill="{BLUE}"/>',) * 2 for k, x in enumerate(P)), ("H560", "H580"), ('<text  x="590"', '<text  x="604"'))
    for k, x in enumerate(P): redo(v, (f'<circle cx="{x}" cy="{58 + k % 2 * 16}" r="6" fill="{BLUE}"/>', f'<g data-p="g{k}"><circle cx="{x}" cy="{58 + k % 2 * 16}" r="6" fill="{BLUE}"/></g>'))
    push = acts(v, art="sy", p="pa")[0]; push["kf"] = [{MV: "translateX(0)"}, {MV: "translateX(-140px)"}]
    step(v, push).extend(dict(push, p=f"g{k}", kf=[{MV: "translateX(0)"}, {MV: f"translateX({(120 - x) * 140 / 316:.1f}px)"}]) for k, x in enumerate(P))


FILMS["sc7-6.1"] = PIC("sc7", 7, "6.1", "307cf465", syringe)


def ice(v):   # "The temperature rises, then levels off, then rises again …": the first rise was missing, the curve began at 0 °C
    from maths_video.lib_sc8 import dtg
    s = dtg(20, 140, 2, 20, "time (minutes)", "temperature (°C)", [("ln", [(0, 10), (2, 20), (7, 20), (15, 120), (20, 120)], RED)])
    s = _re.sub(r'(<text  x="78"[^>]*>)(\d+)(</text>)', lambda m: m[1] + (f"−{20 - int(m[2])}" if int(m[2]) < 20 else str(int(m[2]) - 20)) + m[3], s); assert ">−20<" in s and ">120<" in s
    acts(v, a="art", id="ic")[0]["svg"] = s.replace("</svg>", f'<g data-p="m0">{TXT(206, 272, "melting: 0 °C", 17, BLUE)}</g><g data-p="m100">{TXT(545, 58, "boiling: 100 °C", 17, RED)}</g></svg>')


FILMS["sc7-6.2"] = PIC("sc7", 7, "6.2", "307cf465", ice)


def split(v):   # "water can be broken down into oxygen and hydrogen": the drawing showed the reaction the other way round
    s = acts(v, a="art", id="wa")[0]; g = dict(_re.findall(r'<g data-p="(\w+)">(.*?)</g>', s["svg"], flags=_re.S)); move = lambda dx, p: f'<g transform="translate({dx} 0)">{g[p]}</g>'
    s["svg"] = _re.sub(r'<g data-p="h1">.*</svg>', move(-390, "w1") + move(-390, "w2") + move(-120, "arr") + move(270, "h1") + move(270, "h2") + move(270, "o") + '<g data-p="n1"></g><g data-p="n2"></g></svg>', s["svg"], flags=_re.S)


FILMS["sc7-6.3"] = PIC("sc7", 7, "6.3", "307cf465", split)


def dam(v):   # "At a hydroelectric dam, rushing water spins turbines …": the drawing showed a boiler with a fire
    w = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'
    swap1(v, "ps", r'<rect x="30" y="170".*?<path data-p="steam"', lambda m: f'<path d="M6 122Q24 114 42 122T78 122T112 122V330H6Z" fill="#6FB1E8"/><path d="M108 96H142L186 330H108Z" fill="#C9CFD8" {w}/><path d="M112 210H252" stroke="#6FB1E8" stroke-width="18"/>'
          f'<path d="M264 250Q234 262 226 324" fill="none" stroke="#6FB1E8" stroke-width="16"/><path d="M192 324H252" stroke="#6FB1E8" stroke-width="12" stroke-linecap="round"/>{TXT(146, 358, "dam", 20)}<path data-p="steam"')


FILMS["sc7-11.1"] = PIC("sc7", 7, "11.1", "0e149418", dam)
FILMS["sc7-14.1"] = PIC("sc7", 7, "14.1", "08b9f16d", lambda v: redo(v, ("M72.4 120L107.6 260", "M107.6 120L72.4 260"), ("M532.4 120L567.6 260", "M567.6 120L532.4 260")))   # summer in the north: the northern end of the axis leans to the Sun


# ---------------------------------------------------------------- Science 8
def ink(v):   # the spot of black ink was yellow: the dyes lay on top of it
    s = acts(v, a="art", id="cg")[0]; b = _re.search(r'<g data-p="ink">.*?</g>', s["svg"])[0]; s["svg"] = _re.sub(r'(<g data-p="y">.*?</g>)', lambda m: m[1] + b, s["svg"].replace(b, ""))


FILMS["sc8-5.2"] = PIC("sc8", 8, "5.2", "a5896555", ink)


def carats(v):   # "the percentage of gold in four common types": there were two; 22 and 14 carat = 22/24 and 14/24
    out = TXT(320, 34, "percentage of gold", 24, "#8A94A6")
    for i, (k, p) in enumerate(((24, 99.9), (22, 91.7), (18, 75), (14, 58.3))):
        y = 54 + i * 62; out += (TXT(140, y + 33, f"{k} carat", 24, anchor="end") + f'<rect x="155" y="{y}" width="460" height="48" rx="12" fill="#fff" {SW3}/><g data-p="c{k}" data-o="0% 50%"><rect x="155" y="{y}" width="{460 * p / 100:.0f}" height="48" rx="12" fill="#F2C230" {SW3}/></g>'
                                 f'<g data-p="v{k}">{TXT(round(141 + 4.6 * p), y + 33, f"{p}%", 26, anchor="end")}</g>')
    acts(v, a="art", id="ct")[0]["svg"] = SVG(640, 304, out); bar, val = acts(v, art="ct", p="c18")[0], next(a for a in acts(v, art="ct", p="v18") if a.get("on"))
    step(v, acts(v, a="art", id="ct")[0]).extend(HIDE("ct", p) for p in ("v22", "v14")); step(v, bar).extend(dict(q, p=q["p"][0] + k, on=w) for q, w in ((bar, "metals"), (val, "copper")) for k in ("22", "14"))   # each number when its bar has grown


FILMS["sc8-5.1"] = PIC("sc8", 8, "5.1", "a5896555", carats)
FAN = "106.4 371.8 8E24AA|107.7 375.4 7230AA|109.1 379.0 553DAB|110.5 382.6 3949AB|112.0 386.1 305EBE|113.5 389.6 2773D2|115.1 393.1 1E88E5|116.7 396.6 2A90B0|118.5 400.0 37987C|120.2 403.4 81B341|122.1 406.8 BFC53B|124.0 410.1 FDD835|125.9 413.4 FCBF23|127.9 416.7 FCA512|130.0 419.9 FB8C00|132.1 423.1 F47012|134.3 426.3 EC5523|136.5 429.4 E53935"   # x, y, colour: the colours fan out, violet highest


def drop(v):   # red came out highest, the light broke the law of reflection at the back and was split inside the drop; now the path traced for the still of this scene (sc8/f2265e701096): 59.6° → 40.2°, equal angles at the back
    s = acts(v, a="art", id="rn")[0]; ray = lambda p, d, w: f'<path data-p="{p}" d="{d}" stroke="#FFD84D" stroke-width="{w}" fill="none"/>'; fan = "".join(f'<path d="M314 300L{x} {y}L138.8 432.5Z" fill="#{c}"/>' for x, y, c in (q.split() for q in FAN.split("|")))
    assert s["svg"].count('viewBox="0 0 640 420"') == 1; s["svg"], k = _re.subn(r'<path data-p="r_in".*</g>', ray("r_in", "M40 -15L283 45L449 154", 6) + ray("r_back", "M449 154L314 300", 5) + f'<g data-p="r_out">{fan}</g>', s["svg"].replace('viewBox="0 0 640 420"', 'viewBox="0 -24 640 464"'), flags=_re.S); assert k == 1
    s["y"] = 126   # the ray comes in below the title


FILMS["sc8-10.4"] = PIC("sc8", 8, "10.4", "97fcd646", drop)
FILMS["sc8-10.5"] = PIC("sc8", 8, "10.5", "97fcd646", lambda v: (place(v, "lt", y=130), place(v, "mx", y=130)))   # both drawings covered half of the title


def poles(v):   # the nail and the clip hung on the back of the magnet; now one hangs on each pole
    for p, dx, dy in (("nail", 109, -149), ("clip", 187, -147)): next(a for a in acts(v, art="mp", p=p) if a.get("on"))["kf"] = [{MV: "translate(0,0)"}, {MV: f"translate({dx}px,{dy}px)"}]


FILMS["sc8-11.1"] = PIC("sc8", 8, "11.1", "06ba8df2", poles)


def coil(v):   # the dots of the current went on running through the open switch; the wire went to the nail, not to the coil, and on between the two lines of the cell
    redo(v, ("M120 300H80V60H560V300H520", "M150 320V340H80V60H560V340H458V320"), (f'<rect x="500" y="40" width="16" height="40" fill="{INK}"/><rect x="524" y="48" width="10" height="24" fill="{INK}"/>', f'<rect x="506" y="40" width="22" height="40" fill="#FFFDF6"/><path d="M506 40V80" stroke="{INK}" stroke-width="5"/><path d="M528 49V71" stroke="{INK}" stroke-width="10"/>'))
    acts(v, a="flow", art="em")[0]["rep"] = COIL_LAPS


COIL_LAPS = 3.76   # from "current" (46.69 s) until the switch opens (55.7 s), in laps of 2.4 s
FILMS["sc8-11.2"] = PIC("sc8", 8, "11.2", "06ba8df2", coil)


def sun(v):   # "Our Sun is on one of its spiral arms": the mark stood beside the arms, and they turned past it
    s = acts(v, a="art", id="gx")[0]; g = _re.search(r'<g data-p="sun">.*?</g>', s["svg"])[0]; s["svg"] = s["svg"].replace(g, ""); s["svg"] = _re.sub(r'(<g data-p="spin">.*?<ellipse [^>]*/>)(</g>)', lambda m: m[1] + g.replace('cx="430" cy="250"', 'cx="400" cy="170"') + m[2], s["svg"], flags=_re.S); assert 'cx="400" cy="170"' in s["svg"]


FILMS["sc8-14.1"] = PIC("sc8", 8, "14.1", "5477b05c", sun)


# ---------------------------------------------------------------- Science 9
def celery(v): acts(v, art="ce", p="red")[0]["fill"] = "both"   # the red stood in the whole stalk before the day of the test had begun


FILMS["sc9-1.2"] = PIC("sc9", 9, "1.2", "f79b3872", celery)


def kidneys(v):   # only red vessels, one of them joined to the blue vein; and in the second drawing the vessels ran across the outside of the kidney
    redo(v, (f'<path d="M320 20V140" stroke="{RED}" stroke-width="14"/><path d="M290 20V140" stroke="{BLUE}" stroke-width="14"/>', f'<path d="M320 20V146" stroke="{RED}" stroke-width="14"/><path d="M224 114H396" stroke="{RED}" stroke-width="8"/><path d="M290 20V146" stroke="{BLUE}" stroke-width="14"/><path d="M224 142H396" stroke="{BLUE}" stroke-width="8"/>'),
         (f'<path d="M226 150H290M394 150H320" stroke="{RED}" stroke-width="8"/>', "")); acts(v, art="ex", p="bl")[0]["fill"] = "both"
    k = 'M470 80C360 80 340 330 470 360C560 380 570 290 540 250C525 230 540 200 540 180C560 120 540 80 470 80Z'; m = _re.sub(r'(\d+) (\d+)', lambda q: f"{960 - int(q[1])} {q[2]}", k)
    redo(v, (k, m), ("M30 170H540", "M30 170H424"), ("M540 220H30", "M424 220H30"), ("M30 170H530", "M30 170H418"), ("M530 220H30", "M418 220H30"), ("M540 280C600 300 630 340 640 400", "M420 280C360 300 330 340 320 400"), ('<text  x="630" y="430" font-size="19" text-anchor="end"', '<text  x="320" y="430" font-size="19" text-anchor="middle"'))


FILMS["sc9-2.1"] = PIC("sc9", 9, "2.1", "e085b738", kidneys)


def alpha(v):   # "fired alpha particles … some bounced back!" with nothing flying; and one of the six protons of carbon lay under the others
    for id in ("at", "sh"): swap1(v, id, '(<g data-p="nuc">).*?(</g>)', lambda m: m[1] + balls(230, 190, 6, 6, 9) + m[2])
    step(v, acts(v, a="art", id="gf")[0]).append(flow("gf", "p1", "fired", n=8)); hit = next(a for a in acts(v, art="gf", p="p4") if a.get("on")); step(v, hit).append(flow("gf", "p4", hit["on"], n=1, color=INK, lap=1.8))


FILMS["sc9-4.1"] = PIC("sc9", 9, "4.1", "30972571", alpha)
FILMS["sc9-7.2"] = PIC("sc9", 9, "7.2", "bafb1e45", lambda v: redo(v, ("M400 120V70H520V210", "M400 120V70H520V200"), ('<path d="M480 170V320C480 334', '<path d="M520 196V296" stroke="#8A94A6" stroke-width="8"/><path d="M480 170V320C480 334')))   # the tube ended at the top of the limewater, nothing could bubble through


def tea(v):   # the voice: 16 degrees in the first five minutes, 5 between 30 and 40; the curve showed 18 and 3
    from maths_video.lib_sc8 import dtg
    P = [(0, 80), (5, 64), (10, 53.5), (15, 46), (20, 40.5), (25, 36.5), (30, 33.5), (35, 30.8), (40, 28.5), (45, 26.8), (50, 25.6), (55, 24.7), (60, 24.1)]; n = len(P); X = [p[0] for p in P]; Y = [p[1] for p in P]
    S = [(Y[1] - Y[0]) / 5 * 1.18] + [(Y[i + 1] - Y[i - 1]) / 10 for i in range(1, n - 1)] + [-.1]; pts = []
    for i in range(n - 1):
        for u in (0, .2, .4, .6, .8): pts.append((X[i] + 5 * u, (1 + 2 * u) * (1 - u) ** 2 * Y[i] + u * (1 - u) ** 2 * 5 * S[i] + u * u * (3 - 2 * u) * Y[i + 1] + u * u * (u - 1) * 5 * S[i + 1]))
    acts(v, a="art", id="tc")[0]["svg"] = dtg(60, 80, 10, 20, "time (minutes)", "temperature (°C)", [("ln", pts + [P[-1]], RED), ("room", [(0, 22), (60, 22)], BLUE)])


FILMS["sc9-10.3"] = PIC("sc9", 9, "10.3", "5e6c9f76", tea)


def cycle(v):   # five lines without an arrowhead: the way the carbon goes could not be seen
    import math
    def arrow(x, y, X, Y, c): L = math.hypot(X - x, Y - y); a, b = (X - x) / L, (Y - y) / L; return f'<path d="M{x} {y}L{X - a * 14:.1f} {Y - b * 14:.1f}" fill="none" stroke="{c}" stroke-width="6"/><path d="M{X} {Y}L{X - a * 22 - b * 12:.1f} {Y - b * 22 + a * 12:.1f}L{X - a * 22 + b * 12:.1f} {Y - b * 22 - a * 12:.1f}Z" fill="{c}"/>'
    line = lambda d, c: f'<path d="{d}" fill="none" stroke="{c}" stroke-width="6"/>'; G = "#8A94A6"
    redo(v, *((line(d, c), arrow(*q, c)) for d, c, q in (("M250 70L140 190", GREEN, (248, 80, 142, 188)), ("M200 220H440", "#F28C28", (202, 220, 438, 220)), ("M500 190L390 72", RED, (500, 190, 394, 80)), ("M140 250L280 340", G, (140, 250, 278, 339)), ("M385 342V78", INK, (375, 340, 375, 80)))))


FILMS["sc9-13.3"] = PIC("sc9", 9, "13.3", "42da9fd8", cycle)


# ---------------------------------------------------------------- smaller ones: words covered, a name without its drawing, water before the ice has melted
def melt(v):   # beaker A held water from the start, before the test had begun
    s = acts(v, a="art", id="si")[0]; w = '<rect x="62" y="270" width="196" height="28" fill="#9DC3F2"/>'; redo(v, (w, f'<g data-p="waterA">{w}</g>')); step(v, s).append(HIDE("si", "waterA"))
    b = next(a for a in acts(v, art="si", p="waterB") if a.get("on")); step(v, b).append(dict(b, p="waterA", kf=SHOWN, on="mostly ice"))


FILMS["sc7-1.2"] = PIC("sc7", 7, "1.2", "1b200ab9", melt)
ARROW = f'<path d="M469 254H495M487 246l8 8-8 8" fill="none" stroke="{BLUE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
FILMS["sc7-8.2"] = PIC("sc7", 7, "8.2", "962c7741", lambda v: (swap1(v, "lt", r"<text [^>]*>in acid</text>", ""), swap1(v, "lt", r"<text [^>]*>red → blue</text>", TXT(462, 260, "red", 19, BLUE, "end") + ARROW + TXT(502, 260, "blue", 19, BLUE, "start"))))   # the arrow was missing: "red blue" stood under the blue paper and the red one
FILMS["sc7-6.4"] = PIC("sc7", 7, "6.4", "307cf465", lambda v: redo(v, ('<text  x="310" y="16" font-size="15" text-anchor="middle"', '<text  x="600" y="16" font-size="15" text-anchor="end"')))   # "period: a row" lay in the title
FILMS["sc7-4.1"] = PIC("sc7", 7, "4.1", "9f85fe8e", lambda v: place(v, "yb", y=138))   # the full balloon covered the words beside the title
FILMS["sc8-8.2"] = PIC("sc8", 8, "8.2", "1aa77754", lambda v: place(v, "lr", y=128))   # the name D of the last point lay in the title


# ---------------------------------------------------------------- the same tube as in 9 7.2: it ended above the limewater although the gas "is bubbled through clear limewater"
TUBE = [("M400 120V70H520V210", "M400 120V70H520V200"), ('<path d="M480 170V320C480 334', '<path d="M520 196V296" stroke="#8A94A6" stroke-width="8"/><path d="M480 170V320C480 334')]
FILMS["past sc7-8.1"] = dict(_m.FILMS["sc7-8.1"], pic=lambda v: None)
FILMS["sc7-8.1"] = PIC("sc7", 7, "8.1", "962c7741", lambda v: redo(v, *TUBE), after="past sc7-8.1")


def bubble(v):   # copper carbonate: "Bubbles pass through the limewater"
    s = acts(v, a="art", id=next(a["id"] for a in acts(v, a="art") if "limewater</text>" in a["svg"] and 'data-p="flame"' in a["svg"]))[0]; t = _re.search(r'<path data-p="b" d="M70 84C40 60 420 20 470 200"[^>]*/>', s["svg"])[0]
    s["svg"] = _re.sub(r'(<g data-p="milky">.*?</g>)', lambda m: m[1] + t.replace("470 200", "470 200V318"), s["svg"].replace(t, ""))


FILMS["sc7-9.4"] = PIC("sc7", 7, "9.4", "ecbc9cdd", bubble)
