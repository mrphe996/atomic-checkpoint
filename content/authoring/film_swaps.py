"""Sentences of published films that were not right (Codex, 24 Dec 2026): what is said, written and drawn instead. The rest of each film stays as it was.
  python3 tools/film_patch.py <published film> <name> <new film> <clips>     then: python3 tools/film_patch.py publish <name> <new film>
name = the first row of Codex's list · rows = all rows this film answers · film = folder, course key of the unit file, unit, lesson · code = the project on the day the film was made (its script and film engine draw the old picture again) · data = a later day for the lesson file, where the script needs it
say = [new recording, second it starts, how much faster] · keep = voice of the film that moves [from, to, new start] · mute = seconds whose old voice goes · caps = [from, to, the subtitles that now start there] · pic = what changes in the pictures · whole = [(from, to), …]: seconds that take the whole new picture (all but the guide), because an old one moved about there, or a question card flies in or a scene fades over the new drawing (blocks of two moments would tear its edges) · win = from, to: only these seconds are drawn again · own = x0, y0, x1, y1 in the film: a small drawing that moves by itself there stays the film's (the pointing hand fades in beside it a trace otherwise)
base = the film was repaired before: the new sentences go into that version · after = an entry whose changes the film has already, where both lie in the same seconds · script = unit and lesson of its script, where the lessons had other numbers · fix = (old, new[, how often]) or a list of them: numbers of pause questions in the lesson file of that day
  python3 content/authoring/film_swaps.py     checks the times and lists every change"""


def step(v, scene, k): return v[scene]["steps"][k]["do"]


def words(v, scene, k, old, new, **more):
    """other words in the one drawing of this step that holds `old`; at = seconds after the step starts"""
    a = [x for x in step(v, scene, k) if any(old in x.get(f, "") for f in ("html", "svg"))]; assert len(a) == 1, (old, len(a)); a = a[0]; f = "html" if old in a.get("html", "") else "svg"; a[f] = a[f].replace(old, new)
    if "at" in more: a.pop("on", None)
    a.update(more)


def scene(v, i, title):
    """no mistake any more: another title (`title` below: the same in the chapter list), and nothing is crossed out"""
    v[i].update(kind="wedo", title=title)
    for s in v[i]["steps"]: s["do"] = [a for a in s["do"] if a["a"] != "cross"]


HIDE = lambda art, p: dict(a="pa", art=art, p=p, kf=[{"opacity": 0}, {"opacity": 0}], dur=.05, fill="both", at=0, nopoint=True)
SHOW = lambda art, p, at: dict(a="pa", art=art, p=p, kf=[{"opacity": 0, "transform": "scale(.85)"}, {"opacity": 1, "transform": "none"}], dur=.5, at=at)
ART = lambda id, svg, x, y, w, **k: dict(a="art", id=id, svg=svg, x=x, y=y, w=w, **k)
INK, RED, BLUE, GREEN, GREY = "#1B2433", "#E0483E", "#2F6FEB", "#1F9D61", "#8A94A6"
SVG = lambda w, h, body: f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'
T = lambda t, x, y, size=20, color=INK, anchor="middle": f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" style="fill:{color}">{t}</text>'
LINE = f'stroke="{INK}" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"'


def arrow(x1, y1, x2, y2, color=RED, w=5):
    import math
    a = math.atan2(y2 - y1, x2 - x1); p = lambda d: f"{x2 - 13 * math.cos(a + d):.1f} {y2 - 13 * math.sin(a + d):.1f}"
    return f'<path d="M{x1} {y1}L{x2} {y2}M{p(.6)}L{x2} {y2}L{p(-.6)}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'


def balance():   # an egg against its own volume of water
    pan = lambda x, y, c: f'<path d="M{x} {y - 46}L{x - 40} {y}M{x} {y - 46}L{x + 40} {y}" {LINE}/><ellipse cx="{x}" cy="{y - 20}" rx="15" ry="19" fill="{c}" {LINE}/><path d="M{x - 44} {y}H{x + 44}Q{x} {y + 24} {x - 44} {y}Z" fill="#D7DEEA" {LINE}/>'
    return SVG(520, 170, f'<path d="M230 34V152M190 152H270" {LINE}/><path d="M90 50L370 18" stroke="{INK}" stroke-width="7" stroke-linecap="round"/><circle cx="230" cy="34" r="7" fill="{INK}"/>' + pan(90, 96, "#F6D7A8") + pan(370, 64, "#7EC8F2") + T("egg", 90, 146, 22) + T("same volume of water", 392, 114, 22))


def orbit():   # the spacecraft and the astronaut go round the Earth together, pulled by gravity
    ship = (f'<g transform="translate(330 60)"><path d="M-118 0H-52M52 0H118" {LINE}/><rect x="-118" y="-16" width="56" height="32" fill="#2F6FEB" {LINE}/><rect x="62" y="-16" width="56" height="32" fill="#2F6FEB" {LINE}/><rect x="-52" y="-34" width="104" height="68" rx="24" fill="#EAF2FF" {LINE}/>'
            f'<g transform="rotate(-24)"><rect x="-10" y="0" width="20" height="20" rx="7" fill="#fff" {LINE}/><path d="M-10 6L-24 -2M10 6L24 0M-5 20L-9 30M5 20L10 29" {LINE}/><circle cx="0" cy="-9" r="13" fill="#FBE3C8" {LINE}/><path d="M-9 -13Q0 -25 9 -13" fill="#5A3B22"/><circle cx="-4" cy="-9" r="1.8" fill="{INK}"/><circle cx="4" cy="-9" r="1.8" fill="{INK}"/><path d="M-4 -4Q0 0 4 -4" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round"/></g></g>')
    return SVG(660, 440, f'<circle cx="330" cy="235" r="175" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="9 9"/><circle cx="330" cy="235" r="84" fill="#7EC8F2" {LINE}/><path d="M272 214Q292 176 330 188Q346 206 322 222Q312 250 288 246ZM352 262Q388 236 398 262Q384 296 356 300Q340 284 352 262Z" fill="#7FB069"/>' + T("Earth", 330, 240, 22)
               + f'<g data-p="ship" data-o="50% 50%"><circle cx="330" cy="235" r="209" fill="none" stroke="none"/>{ship}{arrow(330, 98, 330, 140, w=7)}</g>')


def lamp():   # useful light, wasted heat; nobody touches the lamp
    wave = lambda x, y: f'<path d="M{x} {y}q-9 -11 0 -22t0 -22t0 -22" fill="none" stroke="{RED}" stroke-width="6" stroke-linecap="round"/>'
    ray = "".join(f'<path d="M{a}" stroke="#F2B705" stroke-width="7" stroke-linecap="round"/>' for a in ("190 118H156", "198 78L170 60", "330 118H364", "322 78L350 60"))
    return SVG(520, 225, f'<circle cx="260" cy="118" r="50" fill="#FFF3B0" {LINE}/><path d="M244 122l8-16 8 16 8-16 8 16" fill="none" stroke="#F28C28" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/><rect x="240" y="166" width="40" height="30" rx="6" fill="#C9CFDA" {LINE}/><path d="M240 180H280" {LINE}/>{ray}'
               + f'<g data-p="heat">{wave(232, 60)}{wave(260, 56)}{wave(288, 60)}</g>' + T("light", 112, 125, 24, "#9A6B00") + T("heat", 340, 30, 24, RED))


def helium(m=None):
    e = lambda y: f'<circle cx="100" cy="{y}" r="10" fill="{BLUE}" stroke="{INK}" stroke-width="2"/><path d="M96 {y}h8" stroke="#fff" stroke-width="2"/>'
    n = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{c}" stroke="{INK}" stroke-width="2"/>' for x, y, c in ((96, 166, RED), (105, 174, RED), (104, 165, "#8A94A6"), (96, 175, "#8A94A6")))
    return SVG(200, 340, f'<circle cx="100" cy="170" r="30" fill="none" stroke="{GREY}" stroke-width="3" stroke-dasharray="8 7"/>{e(140)}{e(200)}{n}' + T("helium 2: full", 100, 320, 19, GREEN))


def mark(v, i, old, new):
    """a mark on the timeline of scene i stands somewhere else (esl.py timeline: 1 = the line NOW, more = future)"""
    words(v, i, 0, f'x="{20 + old * 580}"', f'x="{20 + new * 580}"')


def e27(v): step(v, 4, 3).append(ART("bal", balance(), 540, 420, 490, at=.3)); words(v, 4, 3, "the egg is heavier than the water", "it weighs more than the same volume of water")


def e30(v): scene(v, 7, "Say it another way"); words(v, 7, 1, "Leo loves **swimming**", "Leo loves **swimming**", at=.4); words(v, 7, 1, "love + -ing.", "love + -ing or love + to: both are right.", at=2.7)


def e33(v): scene(v, 7, "Doesn't like or wouldn't like?"); words(v, 7, 1, "She **wouldn't**", "She **wouldn't**", at=1.75); words(v, 7, 1, "Negative: wouldn't like.", "**doesn't like**: in general · **wouldn't like**: if she had to choose", at=2.8)


def e42(v): scene(v, 9, "Ask about yesterday"); words(v, 9, 1, "from the village?", "from the village **yesterday**?", at=1.45); words(v, 9, 1, "Past question: Could …?", "Can't you …? shows surprise. Could you …? just asks.", at=2.8)


def e76(v):
    scene(v, 11, "A verb with a human sound"); words(v, 11, 0, " (a human action)", ""); words(v, 11, 1, " (a human action)", ""); words(v, 11, 1, "Groaning is a human action.", "Groaning is a human sound.", y=388)


def e95(v): words(v, 23, 0, "**If** you water the plants, they will grow.", "**If** you don't water the plants, they won't grow."); mark(v, 9, .5, 1); mark(v, 9, .8, 1.25)


def e99(v): step(v, 8, 1).append(dict(step(v, 8, 1)[0], html="🔎 I **should have called**. I regret not calling.", y=438, at=3.45)); step(v, 8, 2)[0]["y"] = 493; mark(v, 9, .75, 1)


def m62(v):
    step(v, 7, 1)[0].pop("on"); step(v, 7, 1)[0]["at"] = 1; words(v, 7, 1, "0.25", "0.25", at=2.7); words(v, 7, 2, "**×** bigger · **÷** smaller", "positive numbers: **× 10** → larger · **÷ 10** → smaller")


def m68(v):
    side = step(v, 5, 0)[-1]; step(v, 5, 0).extend(dict(side, x1=a, y1=b, x2=440 - a, y2=514 - b) for a, b in ((313, 203), (313, 311)))   # the lines through the other two pairs of opposite sides
    step(v, 7, 1)[1].pop("on"); step(v, 7, 1)[1].update(at=4.75); words(v, 7, 2, "Only a **square** has diagonal lines.", "Among rectangles, only **squares** have diagonal lines.")


def m72(v):
    words(v, 3, 3, "**One** negative number → the answer is **negative**", "Positive × negative → **negative** · a zero factor → **0**"); words(v, 6, 1, "Exactly one negative → the answer is **negative**", "Opposite signs (not zero) → the answer is **negative**")
    step(v, 6, 1).append(dict(a="text", html="Never divide by zero.", x=80, y=450, color=RED, at=4.6))


def m80(v): words(v, 0, 2, "Which property guarantees that the gardener's rectangle has right-angled corners?", "Both pairs of opposite sides are equal. Which extra check proves the flower bed is rectangular?"); words(v, 1, 1, "equal diagonals → a rectangle ✓", "parallelogram + equal diagonals → rectangle ✓", x=570, at=4.2); words(v, 13, 3, "• Check with the shape's properties", "• Parallelogram: opposite angles equal. Rectangle: equal diagonals too")


def m84(v): words(v, 14, 2, "• × a number less than 1 → smaller", "• positive number × factor between 0 and 1 → smaller", at=2.4); words(v, 14, 3, "• ÷ a number less than 1 → bigger", "• positive number ÷ factor between 0 and 1 → larger", at=2.0)


def s02(v):
    v[9]["steps"][0]["do"] = [ART("orb", orbit(), 90, 140, 660, nopoint=True), dict(a="pa", art="orb", p="ship", kf=[{"transform": "rotate(-30deg)"}, {"transform": "rotate(50deg)"}], dur=6.5, ease="linear", at=0, nopoint=True),
                              dict(a="text", html="<span style='color:#E0483E;font-weight:800'>→</span> gravity", x=780, y=200, w=300, at=.4), dict(a="text", html="They fall round Earth **together**.", x=780, y=270, w=290, at=2.2)]


def s03(v):
    words(v, 4, 0, "craters, no air, no water", "craters · no air to breathe · ice in some craters · nothing lives there")
    words(v, 4, 0, '<g data-p="fp">', f'<g data-p="ice"><ellipse cx="300" cy="246" rx="22" ry="13" fill="#CFF3FF" stroke="#7EC8F2" stroke-width="3"/><path d="M288 246l8-5 6 6 9-6" fill="none" stroke="#7EC8F2" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/><path d="M336 246H372" stroke="#CFF3FF" stroke-width="3"/>{T("ice", 396, 253, 24, "#CFF3FF")}</g><g data-p="fp">'); step(v, 4, 0).extend([HIDE("mc", "ice"), SHOW("mc", "ice", 7.5)])


def s05(v):   # with the plastic ruler in the gap no current flows: the dots go with the copper wire and the glow (their path lies in its own group, on top as before)
    wire = '<path data-p="pWire" d="M70 250 L70 70 L430 70 L430 250 L70 250" fill="none"/>'
    words(v, 2, 0, wire, ""); words(v, 2, 0, "</svg>", f'<g data-p="dots">{wire}</g></svg>'); step(v, 2, 2)[0]["p"].append("dots")


def s19(v): step(v, 0, 0).extend([ART("lh", lamp(), 380, 364, 520, at=.3), dict(a="pa", art="lh", p="heat", kf=[{"opacity": 0, "transform": "translate(0,8px)"}, {"opacity": 1, "transform": "none", "offset": .4}, {"opacity": 0, "transform": "translate(0,-10px)"}], dur=2, rep="end", at=.5, nopoint=True)])


def s23(v):
    words(v, 1, 1, "semi-molten <b>magma</b> above, solid below", "mostly <b>solid rock</b> that moves very slowly", at=2.9); melt = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * .6:.0f}" fill="{RED}"/>' for x, y, r in ((400, 84, 9), (468, 118, 11), (524, 178, 9), (556, 248, 8)))
    words(v, 1, 0, '<g data-p="outer">', f'<g data-p="melt">{melt}{T("small areas of", 566, 46, 17, RED)}{T("melted rock", 566, 66, 17, RED)}<path d="M534 74L478 110" stroke="{RED}" stroke-width="2"/></g><g data-p="outer">'); words(v, 1, 0, 'x="170" y="140" font-size="20" text-anchor="middle" fill="#1B2433">mantle<', 'x="112" y="140" font-size="20" text-anchor="middle" fill="#1B2433">mantle (mostly solid)<')
    step(v, 1, 0).append(HIDE("el", "melt")); step(v, 1, 1).append(SHOW("el", "melt", 3.3))


def s24(v):
    pull = arrow(366, 190, 462, 190) + arrow(260, 190, 322, 190) + arrow(110, 190, 142, 190) + T("strongest", 414, 176, 17) + T("weaker", 292, 176, 17) + T("weakest", 126, 176, 16)
    words(v, 0, 0, '<g data-p="l1">', f'<g data-p="pull">{pull}</g><g data-p="l1">'); words(v, 0, 0, "two bulges: two high tides a day", "two bulges: two high tides on many coasts"); step(v, 0, 0).append(HIDE("td", "pull"))
    next(a for a in step(v, 0, 2) if a.get("p") == "l1").update(on=None, at=8.2); step(v, 0, 2)[0].pop("on"); step(v, 0, 2).append(SHOW("td", "pull", .4))
    words(v, 0, 2, "A bulge on the <b>far side</b> too", "Weaker pull on the <b>far side</b>: a second bulge", at=1.4); step(v, 0, 2).append(dict([a for a in step(v, 0, 2) if a["a"] == "text"][0], id="t3", y=430, at=11.2)); step(v, 0, 2)[-1]["html"] = step(v, 0, 2)[-1]["html"].replace("Weaker pull on the <b>far side</b>: a second bulge", "Many coasts: 2 high and 2 low tides in about <b>24 h 50 min</b>").replace(GREEN, "#F28C28")


def s32(v):
    for a in step(v, 3, 3):
        if a.get("on") in ("tar", "coats"): a["at"] = {"tar": 11.87, "coats": 12.52}[a.pop("on")]


def s26(v):
    words(v, 1, 0, "not nutrients", "we need both"); words(v, 1, 3, "Water and fibre are <b>not nutrients</b>, but we still need them.", "Water and fibre both have <b>important roles</b>.")
    words(v, 3, 4, "We can't digest it, but it keeps the <b>gut moving</b>.", "We can't <b>fully</b> digest it, but it keeps the <b>gut moving</b>."); words(v, 4, 7, "last: muscle", "also gives energy")


def s38(v):
    words(v, 0, 7, "An unexpected result is an <b>anomaly</b>.", "A result outside a pattern is an <b>anomaly</b>.", at=9); words(v, 0, 9, "<b>no reaction</b>.", "<b>no reaction</b> with water or steam.", at=3)
    words(v, 0, 8, "Heated magnesium forms magnesium oxide with steam instead of the hydroxide. What is an unexpected result like this called?", "What do we call a result that does not fit a pattern?")
    words(v, 0, 10, "Select ALL the metals that do not react with water at all.", "Select ALL the metals that do not react with water or steam.")


def s40(v):
    old = '<path d="M10 120H88" stroke="#FFD84D" stroke-width="10"/><rect x="88" y="60" width="22" height="120" fill="#DFF3FF"'; rays = lambda x1, x2, c="#FFD84D": "".join(f'<path d="M{x1} {y}H{x2}" stroke="{c}" stroke-width="7"/>' for y in (92, 120, 148))
    words(v, 6, 0, old, rays(10, 88) + '<rect x="88" y="60" width="22" height="120" fill="#F7B267"'); words(v, 6, 0, '<path d="M110 120H200" stroke="#FFD84D" stroke-width="10" opacity="1"/>', rays(110, 200, "#F2A65A") + T("tinted glass:", 100, 26, 17) + T("clear view", 100, 46, 17))
    words(v, 6, 0, '<path d="M230 120H308" stroke="#FFD84D" stroke-width="10"/>', rays(230, 308)); fan = "".join(f'<path d="M330 {y}L{x} {z}" stroke="#FFD84D" stroke-width="5" stroke-linecap="round"/>' for y, x, z in ((92, 392, 58), (92, 408, 96), (92, 384, 124), (120, 402, 78), (120, 414, 122), (120, 398, 160), (148, 388, 112), (148, 410, 150), (148, 390, 184)))
    words(v, 6, 0, '<path d="M330 120H420" stroke="#FFD84D" stroke-width="10" opacity="0.35"/>', fan + T("frosted glass:", 320, 26, 17) + T("light scatters", 320, 46, 17))


def s42(v): words(v, 1, 2, "Full outer shell of 8: <b>stable</b>", "Full outer shell (helium 2, neon 8): <b>stable</b>"); step(v, 1, 2).append(ART("he", helium(), 260, 140, 200, at=2.8)); step(v, 1, 4).insert(0, dict(a="fadeout", id="he", at=.1))


def long_i(q):   # ESL 2 lesson 4.5: the three spellings of the lesson, each with its word
    W = lambda x, html, at: dict(a="text", html=html, x=x + 92, y=250, w=200, at=at, nopoint=True)
    q[0]["do"] = [dict(a="text", html="**Long i**", x=100, y=176, w=880, at=1.3, nopoint=True)] + [d for x, art, html, at in ((100, "🪁", "k**i**t**e**", 1.32), (400, "🌙", "n**igh**t", 2.05), (700, "🦋", "fl**y**", 2.72)) for d in (dict(a="emoji", html=art, x=x, y=236, size=64, at=at), W(x, html, at))]
    q[1]["do"] = [dict(a="text", html="• My kite can fly high.", x=100, y=360, w=880, color=BLUE)]


CRICKET = lambda more="": f'''<svg viewBox="130 4 206 184" xmlns="http://www.w3.org/2000/svg"><path d="M235 118l-8 34M260 118l7 34M278 78l19-36 9 104" fill="none" stroke="#7A8794" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><g transform="translate(140) scale(1.6667)"><ellipse fill="#000" opacity=".08" cx="60" cy="100" rx="46" ry="6"/><path stroke="#2F2F38" stroke-width="4" stroke-linejoin="round" stroke-linecap="round" fill="none" d="M28 52q-6 -24 -20 -30M32 50q4 -22 -4 -36M50 74l-6 24M64 74l2 24M88 64l14 -26 6 56"/><g stroke="#222" stroke-width="3" stroke-linejoin="round" fill="#5DBB63"><ellipse cx="66" cy="64" rx="36" ry="14"/><path fill="#3F9A48" d="M44 58q30 -14 58 2q-28 6 -58 -2z"/><circle cx="32" cy="60" r="12"/></g><circle fill="#222" cx="28" cy="57" r="2.5"/></g>{more}</svg>'''   # the cricket of the library with its three far legs, as on the lesson's card


def pet(q):   # ESL 2 lesson 6.2: the writing task leaves room for the pet of this lesson; the film's own task is back before its example comes
    q, own = q[0]["do"], dict(q[0]["do"][2], at=9.3); q[2].update(html="✍️ Write a sentence about a **pet**.", at=1.7, out=7.25)
    q += [ART("cr", CRICKET(), 100, 290, 210, at=4.1), dict(a="text", html="It can be a **cricket**!", x=400, y=360, w=580, at=4.3, out=4.65), dict(a="fadeout", id="cr", at=8.95), own]


def insect(q):
    q[0]["do"] = [ART("cr", CRICKET(), 100, 180, 300, at=1.3, nopoint=True), dict(a="text", html="A **cricket** is an **insect**.", x=460, y=220, w=520, at=1.45)]
    q[1]["do"] = [dict(a="text", html="• An insect has **six** legs.", x=460, y=300, w=520, color=BLUE), ART("n", CRICKET("".join(T(i + 1, x, 184, 17, RED) for i, x in enumerate((206, 228, 249, 269, 302, 322)))), 100, 180, 300, at=.9, nopoint=True)]


FILMS = {
    "E03": dict(film=("e1", 21, 9, "9.6"), code="33aadf4f", say=[("E03-1", 69.92, 1.2)], keep=[(73.8, 75.06, 74.36)], mute=[(69.86, 75.95)], caps=[(69.5, 75.5, [[69.87, "An adult male chicken that says cock-a-doodle-doo."], [74.45, "Rooster!"]])],
                pic=lambda v: words(v, 2, 4, "a boy hen", "an adult male chicken")),
    "E26": dict(film=("e3", 23, 2, "2.5"), code="719b5775", say=[("E26-1", 80.42, 1)], mute=[(80.2, 83.6), (87.86, 89.9)], caps=[(80.2, 83.5, [[80.37, "She rode to school every day last year."]]), (87.8, 89.9, [])],
                pic=lambda v: (words(v, 6, 2, "Now she is very good.", "She rode to school every day."), words(v, 6, 3, " Now she is very good.", ""), words(v, 6, 3, "The past of can: could.", "The past of can: could.", y=498))),
    "E27": dict(film=("e3", 23, 4, "4.4"), code="719b5775", say=[("E27-1", 46.7, 1.05)], mute=[(46.58, 50.28)], caps=[(46.6, 50.1, [[46.65, "Because it weighs more than the same volume of water."]])], pic=e27),
    "E30": dict(title=("Spot the mistake", "Say it another way"), film=("e4", 24, 1, "1.2"), code="357b286e", say=[("E30-1", 117.2, 1), ("E30-2", 122.45, 1), ("E30-3", 125.1, 1)], mute=[(117, 119.6), (122.3, 126.9)], caps=[(116.6, 126.9, [[117.15, "Can you use the -ing form?"], [122.4, "Leo loves swimming in the sea."], [125.05, "Both forms work."]])], pic=e30),
    "E33": dict(title=("Spot the mistake", "Doesn't like or wouldn't like?"), film=("e4", 24, 3, "3.1"), code="357b286e", say=[("E33-1", 129.8, 1), ("E33-2", 132.45, 1), ("E33-3", 136.85, 1)], mute=[(129.6, 140.1)], caps=[(129.3, 140, [[129.75, "What if she were choosing a room?"], [132.4, "Use wouldn't like."], [136.8, "She wouldn't like to share a bedroom."]])], pic=e33),
    "E42": dict(title=("Spot the mistake", "Ask about yesterday"), own=(136, 272, 344, 480), film=("e4", 24, 5, "5.5"), code="7f07dedc", fix=('"1.2-k', '"5.4-k'), say=[("E42-1", 138.8, 1), ("E42-2", 145.9, 1)], mute=[(138.55, 149.95)], caps=[(138.7, 149.8, [[138.75, "Ask a neutral question about yesterday."], [145.85, "Could you see the mountain from the village yesterday?"]])], pic=e42),
    "E76": dict(title=("Spot the mistake", "A verb with a human sound"), film=("e5", 25, 8, "8.5"), script=(3, "3.1"), code="d12fc0f7", say=[("E76-1", 130.3, 1), ("E76-2", 136.4, 1), ("E76-3", 137.75, 1)], mute=[(129.72, 141.4)],
                caps=[(129.7, 141.3, [[130.25, "Which verb gives the bus a human sound?"], [136.35, "Try groaned."], [137.7, "The tired old bus groaned up the hill."]])], pic=e76),
    "E78": dict(film=("e6", 26, 2, "2.6"), code="7bfc467a", data="0c70e8c5", say=[("E78-1", 292.96, 1.2), ("E78-2", 297.25, 1.2)], mute=[(292.86, 298.7)], caps=[(293, 298.6, [[292.95, "Drop ends in one short vowel sound and one consonant letter."], [297.2, "Double the p in dropped."]])],
                pic=lambda v: words(v, 22, 1, "Drop has one vowel and one consonant, so we double the p: dropped.", "Dr**op** ends in one short vowel sound and one consonant letter. Double the **p**: dro**pp**ed.")),
    "E82": dict(film=("e6", 26, 6, "6.1"), code="4f2521ee", data="63b8b891", say=[("E82-1", 216.12, 1)], mute=[(215.6, 218.2)], caps=[(215.6, 218, [[216.05, "Use good at for skills."]])], pic=lambda v: words(v, 17, 1, "Good always goes with at.", "Use good at for skills.")),
    "E83": dict(film=("e6", 26, 7, "7.4"), code="cd34ed04", data="cc2bbb83", say=[("E83-1", 395.22, 1.1)], mute=[(395.14, 397.9)], caps=[(395, 397.8, [[395.15, "Use famous for to give the reason."]])], pic=lambda v: words(v, 28, 2, "Famous always goes with for.", "Use famous for to give the reason.")),
    "E84": dict(film=("e6", 26, 7, "7.5"), code="cd34ed04", data="cc2bbb83", say=[("E84-1", 381.72, 1)], mute=[(381.3, 383.42)], caps=[(381.6, 383.3, [[381.74, "Which pair rhymes?"]])], pic=lambda v: words(v, 28, 1, "Which pair has rhythm?", "Which pair rhymes?")),
    "E85": dict(rows="E85 E86", film=("e7", 27, 2, "2.4"), code="c3f4019d", say=[("E85-1", 136.95, 1), ("E85-2", 139.4, 1), ("E86-1", 278.42, 1)], mute=[(136.2, 142.4), (278.15, 280.9)],
                caps=[(136.8, 142.2, [[136.91, "The answer is: 13."], [139.35, "Thirteen is in your early teens."]]), (278, 280.9, [[278.4, "Thirteen is in your early teens."]])],
                pic=lambda v: (words(v, 10, 0, "In your early teens means you are …", "Which age is an example of early teens?"), words(v, 10, 1, "12–14", "13"), words(v, 10, 1, "Early teens means 12 to 14.", "Thirteen is in your early teens."), words(v, 20, 1, "12 to 14 is early teens.", "Thirteen is in your early teens."))),
    "E95": dict(film=("e7", 27, 9, "9.5"), code="6be5cddd", say=[("E95-1", 283.12, 1.1)], keep=[(285.4, 285.9, 286.06)], mute=[(283, 286.6)], caps=[(283.2, 285.5, [[283.2, "If you don't water the plants, they won't grow."]])], pic=e95),
    "E99": dict(film=("e8", 28, 5, "5.6"), code="51cf0798", say=[("E99-1", 103.25, 1), ("E99-2", 106.55, 1)], mute=[(103, 110.25)], caps=[(103, 110.2, [[103.2, "Criticism judges a choice."], [106.5, "Regret means wishing you had chosen differently."]])], pic=e99),
    "M62": dict(rows="M62 M63", film=("6", 16, 1, "1.1"), code="1f43617b", say=[("M62-1", 173.35, 1.2), ("M62-2", 179.68, 1.25), ("M62-3", 183.4, 1.25)], keep=[(177.2, 180.2, 176.5)], mute=[(173.2, 185.6)],
                caps=[(173.2, 185.2, [[173.3, "Dividing 2.5 by 10 makes it smaller."], [176.55, "The digits move right: 0.25."], [179.65, "For positive numbers, multiplying by 10 makes them larger."], [183.35, "Dividing by 10 makes them smaller."]])], pic=m62),
    "M66": dict(film=("4", 14, 4, "4.2"), code="6cca0b99", say=[("M66-1", 45.15, 1)], mute=[(45.02, 48.2)], caps=[(45, 48.4, [[45.1, "Counts can match, but they don't have to."]])], pic=lambda v: words(v, 3, 0, "same chance → results **close**", "same chance → counts **can** match, but don't have to")),
    "M68": dict(film=("5", 15, 2, "2.2"), code="1f43617b", say=[("M68-1", 152.86, 1.1), ("M68-2", 156.2, 1.1)], mute=[(152.7, 160.3)], caps=[(152.8, 160.2, [[152.82, "This non-square rectangle has 2 lines of symmetry."], [156.15, "Among rectangles, only squares have diagonal lines of symmetry."]])],
                pic=m68),
    "M69": dict(film=("7", 17, 11, "11.1"), code="8652583b", say=[("M69-1", 281.95, 1.1)], mute=[(281.6, 285.95)], caps=[(281.8, 285.9, [[281.9, "For a linear rule, use the change in y when x increases by one."]])], pic=lambda v: words(v, 15, 3, "• Table: the step in y → the **multiplier** of x", "• Linear rule: change in y when x goes up by 1 → **multiplier**")),
    "M70": dict(film=("7", 17, 11, "11.4"), code="8652583b", say=[("M70-1", 244.42, 1.13)], keep=[(249.3, 253.35, 249.85)], mute=[(244.3, 253.92)], caps=[(244.7, 253.5, [[244.6, "For directly proportional conversions, the graph is a straight line through the origin."], [250, "Read up and across, or across and down, using the scale carefully."]])],
                pic=lambda v: words(v, 14, 0, "• Conversion graph: a line through **(0, 0)**", "• Directly proportional: a straight line through **(0, 0)**")),
    "M72": dict(rows="M72 M73", film=("7", 17, 1, "1.2"), code="183ecccf", say=[("M72-1", 88.05, 1.06), ("M72-2", 91.35, 1.06), ("M73-1", 144.6, 1.18)], keep=[(92.72, 95.95, 93.12)], mute=[(87.96, 96.45), (144.53, 148.25)],
                caps=[(87.9, 93, [[88, "Positive times negative gives a negative product."], [91.3, "A zero factor gives zero."], [93.15, "So find the size first, then put a minus sign in front."]]), (144.3, 148.1, [[144.55, "For non-zero numbers, opposite signs give a negative answer."]])], pic=m72),
    "M80": dict(rows="M79 M80 M81", film=("7", 17, 5, "5.3"), code="456608f7", say=[("M80-1", 49.7, 1.12), ("M80-2", 53.92, 1.12), ("M81-1", 285.12, 1.15), ("M81-2", 290.62, 1.15)], keep=[(292.62, 295.9, 293)], mute=[(49.58, 56.7), (285.02, 296.3)],
                caps=[(50, 56.6, [[49.72, "Both pairs of opposite sides are equal, so we have a parallelogram."], [53.87, "Equal diagonals now prove it is a rectangle."]]), (285.5, 293, [[285.1, "In parallelograms, opposite angles match and adjacent angles total 180 degrees."], [290.57, "Rectangles also have equal diagonals."], [293.07, "Great work! Now practise lesson 5.3 on Camday."]])], pic=m80),
    "M84": dict(film=("8", 18, 3, "3.1"), code="11ba98f2", say=[("M84-1", 270.85, 1), ("M84-2", 273.2, 1)], mute=[(270.5, 280)], caps=[(270.6, 280.1, [[270.8, "Start with a positive number."], [273.15, "For a factor between zero and one, multiplying makes it smaller and dividing makes it larger."]])], pic=m84),
    "S02": dict(whole=[(101, 108.4)], film=("sc3", 3, 5, "5.2"), code="17711a8c", say=[("S02-1", 101.6, 1.24), ("S02-2", 106.1, 1.24)], keep=[(108, 112.6, 108.28)], mute=[(101.52, 112.92)], caps=[(102, 108.2, [[101.95, "Astronauts and their spacecraft fall together as they orbit Earth."], [106.05, "That's why they float."], [108.3, "So Lily's ball came back down because gravity pulled it towards the Earth!"]])], pic=s02),
    "S03": dict(whole=[(55.24, 55.66)], film=("sc3", 3, 6, "6.2"), code="7a7d8b7d", say=[("S03-1", 51.68, 1.25), ("S03-2", 53.66, 1.25)], mute=[(51.55, 55.5)], caps=[(51.6, 55.4, [[51.65, "There is no breathable air."], [53.6, "Some craters hold ice."]])], pic=s03),
    "S05b": dict(rows="S05", base="S05", win=(54.5, 58.1), film=("sc4", 4, 6, "6.3"), code="f7cb9817", say=[], mute=[], caps=[], pic=s05),   # no new voice: only the drawing
    "S07": dict(film=("sc5", 5, 3, "3.1"), code="8dd077da", say=[("S07-1", 64.42, 1)], mute=[(64.2, 66.4)], caps=[(63.8, 66.3, [[64.35, "Many living things need it."]])]),
    "S09": dict(film=("sc7", 7, 1, "1.1"), code="1b200ab9", say=[("S09-1", 230.95, 1), ("S09-2", 233.4, 1)], mute=[(230.6, 236.4)], caps=[(230.6, 236.3, [[230.9, "Röntgen discovered X-rays."], [233.35, "Marie Curie studied radioactivity."]])], pic=lambda v: words(v, 4, 2, "<b>Marie Curie</b>: radioactivity → X-rays, cancer treatment", "<b>Röntgen</b>: X-rays · <b>Marie Curie</b>: radioactivity")),
    "S10": dict(film=("sc7", 7, 1, "1.4"), code="1b200ab9", say=[("S10-1", 243, 1), ("S10-2", 245.7, 1)], mute=[(242.5, 250.4)], caps=[(242.4, 250.3, [[242.9, "Some cancers can be cured."], [245.65, "Different cancers need different treatments."]])], pic=lambda v: words(v, 5, 0, "No drug yet <b>completely cures</b> cancer.", "Some cancers <b>can be cured</b>, each with its own treatment.")),
    "S11": dict(film=("sc7", 7, 2, "2.1"), code="8407438e", say=[("S11-1", 176.1, 1), ("S11-2", 180.3, 1)], mute=[(175.5, 185.28)], caps=[(175.6, 184.8, [[176.05, "The Metre Convention was signed in 1875."], [180.25, "The international prototype metre was adopted in 1889."]])],
                pic=lambda v: words(v, 3, 4, "1875: a <b>platinum–iridium</b> metre bar in Paris", "1875: Metre Convention · 1889: <b>platinum–iridium</b> metre", at=4.6)),
    "S12": dict(film=("sc7", 7, 4, "4.2"), code="9f85fe8e", say=[("S12-1", 76.65, 1)], mute=[(76.35, 79.4)], caps=[(76.2, 79.1, [[76.6, "Viruses cannot respire on their own."]])]),
    "S13": dict(film=("sc7", 7, 6, "6.5"), code="307cf465", say=[("S13-1", 48.9, 1.1), ("S13-2", 51.9, 1.1)], mute=[(48.4, 53.8)], caps=[(48.5, 53.6, [[48.85, "Water, aspirin and baking soda are compounds."], [51.85, "Vinegar is a mixture."]])]),
    "S14": dict(film=("sc7", 7, 7, "7.1"), code="0d693f0f", say=[("S14-1", 304.62, 1)], mute=[(304.3, 309.6)], caps=[(304.4, 309.5, [[304.6, "For the same volume, silver has more mass than wood, so it is denser."]])]),
    "S18": dict(film=("sc7", 7, 10, "10.4"), code="809b77c6", say=[("S18-1", 172.82, 1.18)], mute=[(172.7, 179.7)], caps=[(169.2, 179, [[169.38, "Later, Galileo Galilei experimented with falling objects."], [172.78, "When air resistance is negligible, objects released together from rest fall at the same rate, whatever their mass."]])],
                pic=lambda v: words(v, 3, 1, "same shape and size fall together", "with no air resistance, all fall together")),
    "S19": dict(base="S20", film=("sc7", 7, 11, "11.3"), code="0e149418", say=[("S19-1", 22.6, 1)], mute=[(22.3, 25.5)], caps=[(22.3, 25.4, [[22.55, "Look at the heat shown around the lamp."]])], pic=s19),
    "S23": dict(whole=[(75.5, 76.2)], film=("sc7", 7, 13, "13.1"), code="db2e8c10", say=[("S23-1", 56.45, 1)], keep=[(124.765, 129.85, 124.23)], mute=[(56.2, 59.5), (124.23, 129.9)],   # the second passage only loses the words "magma in"
                caps=[(56.1, 59.1, [[56.4, "Most of the upper mantle is solid rock."]]), (120.9, 121, [[120.97, "Scientists believe they move because the hot core heats the mantle, making it rise, spread and sink, dragging the plates along."]])], pic=s23),
    "S24": dict(rows="S24a S24b", whole=[(56.82, 57.5)], film=("sc7", 7, 14, "14.2"), code="08b9f16d", say=[("S24-1", 40.5, 1.06), ("S24-2", 44.9, 1.06), ("S24-3", 48, 1.06), ("S24-4", 54.95, 1.06)], mute=[(40.2, 56.7)],
                caps=[(40.4, 56.5, [[40.5, "The Moon pulls less strongly on the far side than on Earth's centre."], [44.85, "This difference helps form the second bulge."], [47.95, "Many coasts have two high tides and two low tides in a lunar day, about 24 hours and 50 minutes."], [54.9, "Local patterns vary."]])], pic=s24),
    "S26": dict(rows="S26 S28 S30", film=("sc8", 8, 1, "1.1"), code="3b362719", say=[("S26-1", 63.9, 1), ("S28-1", 163.75, 1), ("S30-1", 223, 1)], mute=[(63.45, 66.95), (163, 166.3), (221, 227.4)],
                caps=[(63.3, 66.9, [[63.85, "Water and fibre both have important roles."]]), (163.6, 166.2, [[163.7, "Our enzymes cannot fully digest fibre."]]), (221.4, 227.4, [[222.95, "The body can also use protein for energy."]])], pic=s26),
    "S32": dict(film=("sc8", 8, 1, "1.3"), code="ee555291", say=[("S32-2", 142.84, 1.1)], keep=[(146.1, 150.15, 146.86)], mute=[(142.76, 151.1)], caps=[(137, 137.5, [[137.21, "Tobacco smoke contains nicotine, which is addictive and raises heart rate and blood pressure; carbon monoxide, which reduces the amount of oxygen the blood can carry; and tar, which coats the lungs and increases the risk of lung cancer."]])], pic=s32),
    "S33": dict(rows="S33 S34", base="S35", film=("sc8", 8, 2, "2.3"), code="3b362719", say=[("S33-1", 45.6, 1), ("S33-2", 49, 1), ("S34-1", 162.36, 1)], mute=[(45.3, 51.25), (162.28, 165.7)],
                caps=[(45.3, 51.1, [[45.55, "Arteries carry blood away from the heart."], [48.95, "Veins bring it back."]]), (162, 165.6, [[162.3, "ABO groups depend on markers on red blood cells."]])]),
    "S37": dict(film=("sc8", 8, 5, "5.3"), code="a5896555", say=[("S37-1", 28.72, 1)], mute=[(28.6, 33.9)], caps=[(28.3, 33.9, [[28.67, "Here, concentration is the mass of solute per unit volume of solution."]])], pic=lambda v: words(v, 0, 0, "how much solute in a given amount of solvent.", "mass of solute per unit volume of solution.")),
    "S38": dict(rows="S38a S38b", whole=[(72.06, 72.75), (81.74, 82.45)], film=("sc8", 8, 6, "6.2"), code="6ae0eaca", say=[("S38a-1", 63.05, 1), ("S38a-2", 66.4, 1), ("S38a-3", 69.1, 1), ("S38-1", 74.95, 1.05), ("S38-2", 77.9, 1.05)], mute=[(62.85, 72.2), (74.6, 81.6)],
                caps=[(62.8, 73, [[63, "Liquid water and steam can give different products."], [66.35, "With steam, magnesium forms an oxide."], [69.05, "A result outside a pattern is called an anomaly."]]), (74.8, 81.3, [[74.92, "Heated zinc and iron also react with steam."], [77.85, "Copper, silver and gold do not under these conditions."]])], pic=s38),
    "S40": dict(film=("sc8", 8, 10, "10.1"), code="97fcd646", say=[("S40-1", 159.6, 1), ("S40-2", 165.95, 1)], mute=[(159.2, 172.3)], caps=[(159.1, 172.2, [[159.55, "Transparent materials can be tinted and still give a clear view."], [165.9, "Translucent materials, such as frosted glass, scatter light."]])], pic=s40),
    "S41": dict(film=("sc8", 8, 14, "14.2"), code="5477b05c", say=[("S41-1", 58.82, 1.1)], mute=[(58.7, 62.6)], caps=[(58.6, 62.4, [[58.78, "Moving air bends starlight, making stars appear to twinkle."]])], pic=lambda v: words(v, 0, 4, "sunlight: they shine steadily.", "sunlight. Moving air makes stars <b>twinkle</b>.")),
    "S42": dict(film=("sc9", 9, 5, "5.1"), code="dd76bf57", say=[("S42-1", 50.72, 1.05), ("S42-2", 53.72, 1.05), ("S42-3", 55.98, 1.05)], mute=[(50.5, 57.26)], caps=[(50.7, 57, [[50.68, "Group 18 atoms have full outer shells."], [53.67, "Helium has two outer electrons."], [55.93, "Neon has eight."]])], pic=s42),
    "S43": dict(film=("sc9", 9, 13, "13.1"), code="42da9fd8", say=[("S43-1", 104, 1), ("S43-2", 107.2, 1)], mute=[(103.75, 110.1)], caps=[(103.8, 109.8, [[103.95, "Mostly solid mantle rock moves very slowly."], [107.15, "Warmer rock rises and cooler rock sinks."]])], pic=lambda v: words(v, 2, 0, ">mantle<", ">mantle: mostly solid rock, moving slowly<")),
    # -- 26 Dec 2026: 75 sentences that Nghia approved in the list of 26 Dec (clips <film>-<number> of that round) --
    "e2-8.3": dict(film=('e2', 22, 8, '8.3'), code="bde64721", say=[('e2-01', 50.95, 1)], mute=[(50.86, 53.4)], caps=[(50.56, 53.21, [[50.9, 'A house, a shop or a school.']])],
        pic=lambda v: words(v, 2, 4, "a very tall house with many homes", "a house, a shop or a school")),
    "e3-5.3": dict(film=('e3', 23, 5, '5.3'), code="7f07dedc", say=[('e3-01', 113.67, 1)], mute=[(113.5, 117.75)], caps=[(113.52, 117.73, [[113.62, 'We need of.'], [114.9, 'A lot of straws are made of paper, but not all.']])],
        pic=lambda v: (words(v, 9, 1, "**Some** straws", "**A lot of** straws", at=1.3), words(v, 9, 1, "A small number: Some.", "A lot + **of** + noun: a lot of straws.", at=1.8))),
    "e4-1.1": dict(film=('e4', 24, 1, '1.1'), code="357b286e", say=[('e4-01', 94.26, 1)], mute=[(94.0, 97.9)], caps=[(93.99, 97.9, [[94.21, 'Mai has two cousins, but Leo has twelve.']])],
        pic=lambda v: words(v, 6, 1, "but Leo has ten.", "but Leo has twelve.")),
    "e6-4.4": dict(film=('e6', 26, 4, '4.4'), code="877834d1", data="2ae959c2", say=[('e6-02', 96.95, 1), ('e6-03', 223.95, 1), ('e6-01', 273.94, 1)], mute=[(96.6, 101.1), (223.5, 227.4), (273.7, 277.9)], caps=[(97.35, 101.11, [[96.9, 'Furthermore: also; as well as that.']]), (223.35, 227.36, [[223.9, 'Furthermore means also, as well as that.']]), (273.7, 277.92, [[273.89, 'Furthermore adds one more reason.']])],
        pic=lambda v: (words(v, 6, 0, "also; and more importantly", "also; as well as that"), words(v, 16, 1, "Furthermore = also, and more importantly.", "Furthermore = also, as well as that.", at=2.5), words(v, 19, 1, "Furthermore adds another, more important reason.", "Furthermore adds one more reason.", at=3.3))),
    "e7-4.6": dict(film=('e7', 27, 4, '4.6'), code="4505df22", say=[('esl-01', 186.1, 1.1), ('esl-02', 194.95, 1.1), ('esl-03', 324.5, 1.16)], mute=[(185.97, 191.4), (194.7, 198.5), (324.32, 330.3)], caps=[(185.69, 190.0, [[186.05, 'Blank, the palaces stand on wooden platforms.'], [189.05, 'Use: a surprise.'], [190.19, 'Think first.']]), (195.18, 198.57, [[194.9, 'Surprisingly, the palaces stand on wooden platforms.']]), (324.44, 330.26, [[324.45, 'The palaces stand on wooden platforms.'], [326.8, 'And: Surprisingly, the palaces stand on wooden platforms.']])], keep=[(188.41, 190.66, 189.07)],
        pic=lambda v: (words(v, 10, 2, "wood gets harder.", "the palaces stand on wood."), words(v, 14, 0, "wood becomes harder in salt water", "the palaces stand on wooden platforms"), words(v, 14, 1, "wood becomes harder in salt water", "the palaces stand on wooden platforms"), words(v, 21, 0, "wood gets harder in salt water", "the palaces stand on wooden platforms"), words(v, 23, 0, "A  Wood gets harder under water.", "A  The palaces stand on wooden platforms."), words(v, 23, 0, "**Surprisingly**, wood gets harder under water.", "**Surprisingly**, the palaces stand on wooden platforms."))),
    "e7-7.3": dict(film=('e7', 27, 7, '7.3'), code="c03349ef", say=[('esl-04', 125.84, 1), ('esl-05', 270.35, 1.1), ('esl-06', 281.14, 1)], mute=[(125.3, 129.3), (270.1, 272.05), (280.6, 284.3)], caps=[(125.68, 129.29, [[125.79, 'Today we practise hard to, not hard reading.']]), (270.56, 271.74, [[270.3, 'Which one uses to?']]), (280.82, 284.29, [[281.09, 'A uses hard, then to plus the verb.']])],
        pic=lambda v: (words(v, 10, 2, "hard reading ✗ · hard to read ✓", "today: hard **to read**, not hard reading"), words(v, 22, 1, "❓ Which is correct?", "❓ Which one uses **to**?"), words(v, 22, 2, "A. After It's hard, we use to plus the verb.", "A. hard, then **to** + verb"))),
    "e9-2.9": dict(film=('e9', 29, 2, '2.9'), code="0a7a1510", data="1da2b028", say=[('esl-08', 112.16, 1), ('esl2-01', 273.62, 1), ('esl-08', 342.05, 1.15)], mute=[(111.7, 114.3), (273.46, 275.95), (341.85, 343.95)], caps=[(112.09, 114.25, [[112.11, 'Before or after the verb.']]), (273.04, 275.93, [[273.57, 'The adverb is wisely, not wise.']]), (342.31, 343.95, [[342.0, 'Before or after the verb.']])],
        pic=lambda v: (words(v, 10, 3, "He shouted **angrily**.", "He shouted **angrily**. · He **angrily** shouted."), words(v, 23, 2, "B. We need the adverb after the verb.", "B. The adverb is **wisely**, not wise."))),
    "e6-1.6": dict(film=('e6', 26, 1, '1.6'), code="c79c0e91", say=[('e6-04', 250.9, 1)], mute=[(250.4, 257.5)], caps=[(250.75, 257.51, [[250.85, 'In writing, put also after is, not at the start of the sentence.']])]),
    "e6-2.4": dict(film=('e6', 26, 2, '2.4'), code="7bfc467a", say=[('e6-05', 297.15, 1), ('e6-05', 544.5, 1.2)], mute=[(296.9, 299.95), (544.4, 546.86)], caps=[(297.02, 299.9, [[297.1, 'He or she was born. They were born.']]), (544.91, 546.68, [[544.45, 'He or she was born. They were born.']])],
        pic=lambda v: words(v, 20, 1, "We always say was born.", "he or she **was** born · they **were** born", at=3.2)),
    "e6-6.1": dict(film=('e6', 26, 6, '6.1'), code="4f2521ee", data="63b8b891", say=[('e6-09', 28.1, 1), ('e6-10', 161.3, 1), ('e6-06', 397.98, 1), ('e6-11', 449.07, 1)], mute=[(27.8, 31.7), (160.9, 165.3), (397.5, 400.9), (448.6, 453.4)], caps=[(27.94, 31.66, [[28.05, 'Each phrase has its own small word.']]), (161.18, 165.83, [[161.25, 'Many adjectives go with one preposition.']]), (397.83, 400.84, [[397.93, 'Before a noun, use interested in.']]), (448.91, 453.49, [[449.02, 'Learn each adjective with its preposition.']])],
        pic=lambda v: (words(v, 1, 0, "These phrases always use the same small word.", "Each phrase has its own small word."), words(v, 13, 0, "Some adjectives are always followed by the same preposition.", "Many adjectives go with one preposition.", at=.6), words(v, 29, 2, "2. Interested always goes with in.", "2. Before a noun: interested in."))),
    "e6-6.3": dict(film=('e6', 26, 6, '6.3'), code="4f2521ee", say=[('e6-07', 109.35, 1), ('e6-07', 163.27, 1.25)], mute=[(108.85, 113.2), (163.13, 166.35)], caps=[(109.26, 113.2, [[109.3, 'Astronauts feel no gravity on the space station.']]), (162.63, 166.39, [[163.22, 'Astronauts feel no gravity on the space station.']])],
        pic=lambda v: (words(v, 8, 0, "There is almost no **gravity** on the space station.", "Astronauts feel no **gravity** on the space station."), words(v, 12, 1, "there is no gravity on the space station.", "Astronauts feel no gravity on the space station.", at=2.2))),
    "e6-7.5": dict(film=('e6', 26, 7, '7.5'), code="cd34ed04", data="cc2bbb83", say=[('e6-13', 151.31, 1), ('e6-08', 364.76, 1)], mute=[(150.95, 157.3), (364.55, 368.4)], caps=[(151.27, 157.29, [[151.26, 'We give a reason with for, and we use rhyming words and a steady beat.']]), (364.15, 368.41, [[364.71, 'After thank you for, we say the reason.']])],
        pic=lambda v: (words(v, 13, 0, "we use rhyming words to give the poem rhythm.", "we use rhyming words and a steady beat.", at=.7), words(v, 27, 2, "Line A. We say thank you for the reason, not thank you to.", "Line A. After **thank you for**, we say the reason."))),
    "e7-1.2": dict(film=('e7', 27, 1, '1.2'), code="301cddbb", say=[('esl-09', 171.56, 1)], mute=[(171.0, 175.95)], caps=[(171.41, 176.16, [[171.51, 'One vowel, then one consonant at the end: double the consonant.']])]),
    "e7-5.1": dict(film=('e7', 27, 5, '5.1'), code="f4133657", say=[('esl-10', 113.99, 1)], mute=[(113.4, 119.15)], caps=[(113.84, 119.12, [[113.94, 'After prepositions like at, in, on, of and for, a verb takes the ‑ing form.']])]),
    "e7-5.5": dict(film=('e7', 27, 5, '5.5'), code="f4133657", say=[('esl-11', 130.1, 1)], mute=[(129.9, 133.1)], caps=[(129.87, 133.04, [[130.05, 'One vowel, one consonant: double it.']])]),
    "e7-7.2": dict(film=('e7', 27, 7, '7.2'), code="c03349ef", say=[('esl-19', 98.95, 1), ('esl-A', 282.98, 1), ('esl-12', 283.5, 1.12)], mute=[(98.5, 102.5), (282.95, 285.6)], caps=[(98.79, 102.9, [[98.9, 'Many adjectives go with one preposition.']]), (283.08, 285.57, [[283.45, 'Before a noun, interested takes in.']])],
        pic=lambda v: (words(v, 8, 0, "Some adjectives are always followed by the same preposition.", "Many adjectives go with one preposition."), words(v, 22, 2, "A. Interested always takes in.", "A. Before a noun: interested **in**."))),
    "e7-7.4": dict(film=('e7', 27, 7, '7.4'), code="c03349ef", say=[('esl-13', 283.45, 1)], mute=[(283.28, 286.4)], caps=[(282.94, 286.37, [[283.4, 'After enjoy, a verb takes the -ing form.']])],
        pic=lambda v: words(v, 22, 2, "B. Enjoy is always followed by the i n g form.", "B. After **enjoy**, a verb takes -ing.")),
    "e7-8.4": dict(film=('e7', 27, 8, '8.4'), code="2d7cd085", say=[('esl-14', 217.24, 1)], mute=[(216.8, 220.5)], caps=[(217.09, 220.45, [[217.19, 'In writing, say likes, not like.']])]),
    "e8-7.3": dict(film=('e8', 28, 7, '7.3'), code="4a0742ab", say=[('esl-15', 276.3, 1)], mute=[(276.08, 280.35)], caps=[(276.09, 280.05, [[276.25, 'She insisted on help us.'], [277.95, 'And: She insisted on helping us.']])],
        pic=lambda v: (words(v, 23, 0, "on **help**.", "on **help us**."), words(v, 23, 0, "on **helping**.", "on **helping us**."))),
    "e8-7.6": dict(film=('e8', 28, 7, '7.6'), code="bdb20dac", data="3153b062", say=[('esl-16', 304.98, 1)], mute=[(304.73, 307.9)], caps=[(304.52, 307.27, [[304.93, 'Has seen moves back to had seen.']])],
        pic=lambda v: words(v, 22, 2, "B. After said, use the past perfect.", "B. **has** seen → **had** seen")),
    "e8-9.7": dict(film=('e8', 28, 9, '9.7'), code="4a0742ab", say=[('esl-17', 173.75, 1.08)], mute=[(173.6, 175.55)], caps=[(174.06, 175.48, [[173.7, 'Here we use to, not for.']])],
        pic=lambda v: words(v, 15, 2, "↔ special for me ✗ · special to me ✓", "↔ here: special **to** me, not for me")),
    "e5-6.6": dict(film=('e5', 25, 6, '6.6'), code="0bb0888e", fix=[('"5.2-k', '"6.1-k'), ('"6.2-k', '"6.5-k'), ('"6.5-k', '"6.2-k', 6)], say=[('e5-01', 92.05, 1.04)], mute=[(91.7, 94.5)], caps=[(92.11, 94.47, [[92.0, 'The script was written by Kim and Diego.']])],
        pic=lambda v: words(v, 6, 0, "by Kim.", "by Kim and Diego.")),
    "e8-6.1": dict(film=('e8', 28, 6, '6.1'), code="dac005bf", say=[('esl-18', 183.25, 1.2)], mute=[(183.0, 186.0)], caps=[(183.69, 186.52, [[183.2, "In winter, Ha Noi isn't as hot as Ho Chi Minh City."]])],
        pic=lambda v: (words(v, 15, 0, "Ho Chi Minh City.", "Ho Chi Minh City. (in winter)"), words(v, 15, 1, "Ha Noi isn't as hot **as**", "In winter, Ha Noi isn't as hot **as**"))),
    "sc8-9.2": dict(film=('sc8', 8, 9, '9.2'), code="6ffccd1e", say=[('sci-01', 65.92, 1)], mute=[(64.5, 73.8)], caps=[(65.8, 73.25, [[65.87, 'Scuba divers must rise slowly from any depth, often stopping on the way up, to avoid decompression sickness.']])],
        pic=lambda v: words(v, 2, 0, "Below about 40 m: rise <b>slowly</b>", "From any depth: rise <b>slowly</b>")),
    "sc3-2.3": dict(film=('sc3', 3, 2, '2.3'), code="69778a8d", say=[('sc3b-01', 96.6, 1.1)], mute=[(96.5, 97.44)], caps=[(96.53, 97.12, [[96.55, 'It is not gone.']])]),
    "sc5-3.4": dict(film=('sc5', 5, 3, '3.4'), code="cb2da9eb", say=[('sc5-01', 119.85, 1.3)], mute=[(119.74, 124.2)], caps=[(119.81, 124.12, [[119.8, 'The tea is sweet, and you can get the sugar back by evaporating the water!']])]),
    "sc8-2.3": dict(film=('sc8', 8, 2, '2.3'), code="3b362719", say=[('sci-02', 94.95, 1.14)], mute=[(94.75, 107.05)], caps=[(94.93, 110.96, [[94.9, 'Spin it fast in a centrifuge, and it separates into layers: about 55 percent is pale yellow plasma, 44 percent is red blood cells, and about 1 percent is white blood cells and platelets.']])]),
    "sc7-12.4": dict(film=('sc7', 7, 12, '12.4'), code="f141188f", say=[('sci-03', 102.55, 1)], mute=[(102.1, 109.0)], caps=[(102.8, 108.55, [[102.5, 'Astronauts float, so their muscles lose strength, and they must exercise for hours every day.']])]),
    "m3-6.2": dict(film=('3', 13, 6, '6.2'), code="37b7d083", say=[('m3-01', 198.05, 1.04), ('m3-02', 234.75, 1.06)], mute=[(197.75, 202.05), (234.5, 238.8)], caps=[(198.26, 202.01, [[198.0, 'Remember: multiply the top and the bottom by the same number.']]), (234.99, 238.76, [[234.7, 'To find one, multiply the top and the bottom by the same number.']])],
        pic=lambda v: (words(v, 6, 2, "Do the same to the top and the bottom.", "Multiply top and bottom by the same number.", y=462), words(v, 8, 2, "Do the same to **the top and the bottom**.", "Multiply **the top and the bottom** by the same number."))),
    "m4-4.2": dict(film=('4', 14, 4, '4.2'), code="6cca0b99", say=[('m4-01', 33.82, 1.15), ('m4-02', 58.92, 1), ('m4-03', 80.34, 1.22)], mute=[(33.73, 35.08), (58.66, 60.85), (80.23, 81.9)], caps=[(33.67, 35.24, [[33.77, 'That fits a fair dice.']]), (58.37, 60.79, [[58.87, 'That fits a fair coin.']]), (80.12, 81.83, [[80.29, 'The red part is probably bigger.']])],
        pic=lambda v: (words(v, 2, 1, "**equally likely**", "fits a **fair** dice", at=1.7), words(v, 4, 1, "→ **equally likely**", "→ fits a **fair** coin", at=1.6, y=456))),
    "sc3-2.5": dict(film=('sc3', 3, 2, '2.5'), code="365ff6a5", say=[('sc3b-02', 102.82, 1)], mute=[(102.55, 104.02)], caps=[(102.82, 103.84, [[102.77, 'Iron does.']])]),
    "sc8-1.1": dict(film=('sc8', 8, 1, '1.1'), code="3b362719", say=[('sci-04', 202.31, 1)], mute=[(201.8, 207.05)], caps=[(202.18, 207.03, [[202.26, 'Nuts and olive oil have mostly unsaturated fats, which are healthier.']])],
        pic=lambda v: words(v, 4, 4, "Plant fats (nuts, olive oil) are <b>healthier</b>.", "Nuts, olive oil: mostly <b>unsaturated</b> fats, healthier.")),
    "sc8-13.2": dict(film=('sc8', 8, 13, '13.2'), code="11dd3bf9", say=[('sci-05', 26.5, 1.1)], mute=[(26.3, 34.8)], caps=[(26.38, 34.77, [[26.45, 'Over the last 500 thousand years, warm periods like today have come and gone, with cold periods about 5 degrees colder.']])],
        pic=lambda v: words(v, 0, 0, "Average temperature cycled between about <b>4.5 and 12 °C</b>.", "Cold periods were about <b>5 °C colder</b> than warm ones.")),
    "sc7-8.1": dict(film=('sc7', 7, 8, '8.1'), code="962c7741", say=[('sci-06', 173.95, 1.04)], mute=[(173.78, 179.45)], caps=[(173.5, 179.09, [[173.9, 'Your teacher can test for hydrogen with a lighted splint: it gives a squeaky pop!']])]),
    "sc8-5.3": dict(film=('sc8', 8, 5, '5.3'), code="a5896555", say=[('sci-11', 85.55, 1.08), ('sci-07', 103.37, 1.18), ('sci-12', 196.06, 1)], mute=[(85.42, 92.58), (103.22, 109.25), (195.6, 199.2)], caps=[(85.58, 92.24, [[85.5, 'At 40 degrees Celsius, about a quarter more sugar can dissolve in the same water than at 10 degrees.']]), (103.3, 108.9, [[103.32, 'Different solids have different solubilities, and for most of them it rises as the water gets hotter.']]), (195.94, 198.99, [[196.01, 'Answer: The ink has only one dye in it.']])],
        pic=lambda v: (words(v, 1, 3, "rises with temperature: 1 cube at 10 °C, 3 at 40 °C.", "rises with temperature: about 1/4 more sugar at 40 °C."), words(v, 2, 0, "Every solubility rises as the water gets hotter.", "Most solids dissolve better as the water gets hotter."), words(v, 3, 7, "The ink is a pure substance.", "The ink has only <b>one dye</b> in it."))),
    "sc8-1.3": dict(film=('sc8', 8, 1, '1.3'), code="ee555291", say=[('sci-08', 234.0, 1), ('sci-09', 242.4, 1.02)], mute=[(233.6, 236.48), (242.0, 247.75)], caps=[(234.26, 236.21, [[233.95, 'Question 3: Is fibre important?']]), (242.52, 247.75, [[242.35, "Answer: Yes. It isn't fully digested, but it keeps the digestive system healthy."]])],
        pic=lambda v: (words(v, 5, 6, "3. Is <b>fibre</b> a nutrient?", "3. Is <b>fibre</b> important?"), words(v, 5, 7, "No – it isn't digested, but it keeps the gut healthy.", "Yes – it isn't fully digested, but it keeps the gut healthy."))),
    "sc7-10.4": dict(film=('sc7', 7, 10, '10.4'), code="809b77c6", say=[('sci-10', 125.2, 1.15)], mute=[(125.05, 131.2)], caps=[(125.92, 131.67, [[125.15, 'Galileo found that heavy and light objects of the same shape and size hit the ground almost together.']])]),
    "sc9-5.1": dict(film=('sc9', 9, 5, '5.1'), code="dd76bf57", say=[('sci-13', 25.25, 1)], mute=[(24.6, 31.75)], caps=[(24.67, 31.76, [[25.2, 'Diamond is carbon and coal is mostly carbon, yet one sparkles and the other is dull and crumbly.']])],
        pic=lambda v: (words(v, 0, 0, "Diamond and coal: both <b>carbon</b>.", "Diamond: <b>carbon</b> · coal: mostly <b>carbon</b>"), words(v, 0, 2, "Diamond and coal are both made of carbon, yet", "Diamond is carbon and coal is mostly carbon, yet"))),
    "sc7-1.1": dict(film=('sc7', 7, 1, '1.1'), code="1b200ab9", say=[('sci-14', 217.14, 1)], mute=[(216.5, 224.3)], caps=[(216.43, 223.88, [[217.09, 'A friend asked Hypatia of Alexandria to have an instrument made that measures the density of liquids.']])],
        pic=lambda v: words(v, 4, 0, "<b>Hypatia</b>: measured the density of liquids", "<b>Hypatia</b>: an instrument for the density of liquids")),
    "sc7-13.1": dict(film=('sc7', 7, 13, '13.1'), code="db2e8c10", say=[('sci-15', 96.85, 1.17)], mute=[(96.4, 99.16)], caps=[(96.93, 99.19, [[96.8, 'Plates carry two kinds of crust on top.']])]),
    "sc7-14.2": dict(film=('sc7', 7, 14, '14.2'), code="08b9f16d", say=[('sci-16', 47.9, 1)], mute=[(47.72, 54.85)], caps=[(47.85, 54.8, [[47.85, 'As Earth turns, many coasts pass through both bulges, so they get two high tides and two low tides a day.']])],
        after="S24"),
    "sc8-10.1": dict(film=('sc8', 8, 10, '10.1'), code="97fcd646", say=[('sci-17', 159.4, 1.02), ('sci-18', 165.95, 1.06)], mute=[(159.2, 165.8), (165.82, 172.9)], caps=[(159.45, 165.8, [[159.35, 'Transparent materials let light straight through, so we see clearly, even if they are tinted.']]), (165.8, 172.89, [[165.9, "Translucent materials, like frosted glass, let some light through but scatter it, so we can't see clearly."]])],
        after="S40"),
    "m6-1.1": dict(film=('6', 16, 1, '1.1'), code="1f43617b", say=[('m6-02', 66.85, 1.18), ('m6-03', 73.72, 1.1), ('m6-01', 131.0, 1.18)], mute=[(66.72, 70.68), (73.5, 75.72), (130.6, 132.9)], caps=[(66.87, 70.7, [[66.97, 'In 52.307, what is the 7 worth?'], [70.9, 'Pause the video and answer.']]), (73.77, 75.6, [[73.87, '0.007!'], [75.8, '7 thousandths.']]), (131.14, 132.9, [[131.24, '4.05!']])]),
    "sc6-2.2": dict(film=('sc6', 6, 2, '2.2'), code="a4ae1868", say=[('sc6-01', 82.88, 1.14)], mute=[(82.76, 87.2)], caps=[(82.62, 87.14, [[82.83, 'Heat goes through it very slowly, so the handle stays cool!']])]),
    "sc3-6.2": dict(film=('sc3', 3, 6, '6.2'), code="7a7d8b7d", say=[('sc3-03', 10.62, 1.08), ('sc3-04', 105.9, 1.17)], mute=[(10.5, 13.15), (105.5, 109.12)], caps=[(10.83, 13.1, [[10.57, 'Each night it is in a new place!']]), (106.04, 109.12, [[105.85, 'So Nadia watched the Moon move a little every night.']])]),
    "m7-11.4": dict(film=('7', 17, 11, '11.4'), code="8652583b", say=[('sci-19', 56.42, 1.17)], mute=[(56.3, 61.38)], caps=[(56.57, 61.34, [[56.37, 'For money it is a straight line through 0, 0, because 0 dollars is 0 euros.']])]),
    "e1-8.2": dict(film=('e1', 21, 8, '8.2'), code="8e27cb93", say=[('e1-01', 217.45, 1.08), ('e1-01', 221.86, 1), ('e1-01', 228.2, 1.08)], mute=[(217.0, 220.25), (221.3, 224.9), (228.05, 230.9)], caps=[(217.57, 220.19, [[217.4, 'Green means look, then go.']]), (221.62, 227.12, [[221.81, 'Green means look, then go.']]), (227.69, 230.8, [[228.15, 'Green means look, then go.']])],
        pic=lambda v: words(v, 10, 0, "Green means go.", "Green means look, then go.")),
    "e3-4.4": dict(film=('e3', 23, 4, '4.4'), code="719b5775", say=[('e3-02', 61.95, 1.33), ('e3-02', 116.15, 1.27)], mute=[(61.84, 65.45), (116.0, 119.85)], caps=[(61.6, 65.38, [[61.9, 'Because a glass of salt water weighs more than a glass of fresh water.']]), (116.06, 119.85, [[116.1, 'Because a glass of salt water weighs more than a glass of fresh water.']])],
        pic=lambda v: [words(v, i, k, "salt water is heavier than fresh water", "a glass of salt water weighs more than a glass of fresh water") for i, k in ((5, 3), (9, 1))]),
    "e4-1.2": dict(film=('e4', 24, 1, '1.2'), code="357b286e", say=[('e4-02', 138.28, 1.03)], mute=[(138.05, 145.0)], caps=[(138.26, 144.95, [[138.23, 'After enjoy, use verb plus -ing. After love and like, -ing or to are both right.']])],
        pic=lambda v: (words(v, 9, 0, "**Verb + -ing and verb + to**", "**Verb + -ing and verb + to**", at=.3, nopoint=True), words(v, 9, 0, "After enjoy, love and like, use verb + -ing: She enjoys swimming.", "After **enjoy**: verb + -ing. After **love** and **like**: -ing or to."))),
    "e6-7.4": dict(film=('e6', 26, 7, '7.4'), code="cd34ed04", data="cc2bbb83", say=[('e6-12', 164.75, 1.02)], mute=[(164.3, 171.85)], caps=[(164.68, 171.46, [[164.7, 'When we describe places, most adjectives go with one preposition, and some go with two.']])],
        pic=lambda v: (words(v, 13, 0, "**Adjectives with prepositions for places**", "**Adjectives with prepositions for places**", at=.3, nopoint=True), words(v, 13, 0, "many adjectives are followed by the same preposition every time. Learn them together.", "most adjectives go with one preposition, and some go with two. Learn them together."))),
    "sc8-14.3": dict(film=('sc8', 8, 14, '14.3'), code="3e624ba3", say=[('sci-20', 74.48, 1)], mute=[(73.9, 80.2)], caps=[(74.37, 84.54, [[74.43, 'And spacecraft can use solar sails, pushed by sunlight, to travel through space.']])],
        pic=lambda v: words(v, 0, 8, "ride the solar wind.", "are pushed by sunlight.")),
    # -- end of 26 Dec --
    # -- 26 Dec 2026, Codex's acceptance: two films of the old Stage 2 course speak of the lesson they stand in. Narrator: MiniMax "Teen Boy" at 0.9, then four semitones up (rubberband) --
    "e2-4.5": dict(film=('e2', 22, 4, '4.5'), code="b0799bf2", script=(5, "5.1"), lesson="4.5", say=[('e2-45-1', 146.95, 1), ('e2-45-2', 151.15, 1), ('e2-45-3', 157.0, 1)], mute=[(146.6, 154.6), (156.8, 161.0)],
        caps=[(146.7, 154.5, [[146.9, 'Kite, night and fly have a long i sound.'], [151.1, 'For example: My kite can fly high.']]), (154.6, 161.8, [[154.81, 'Well done, shining star! Now practice lesson 4.5 on Camday.']])], pic=lambda v: long_i(v[13]["steps"])),
    "e2-6.2": dict(film=('e2', 22, 6, '6.2'), code="b0799bf2", script=(3, "3.1"), lesson="6.2", say=[('e2-62-1', 57.3, 1), ('e2-62-2', 151.5, 1), ('e2-62-3', 155.7, 1), ('e2-62-4', 160.78, 1)], mute=[(57.2, 61.95), (151.15, 158.15), (160.65, 164.45)],
        caps=[(57.0, 66.1, [[57.2, 'Pause the video and write about a pet.'], [60.5, 'It can be a cricket!']]), (151.2, 158.4, [[151.45, 'A cricket is an insect.'], [155.65, 'An insect has six legs.']]), (158.5, 165.6, [[158.58, 'Well done, shining star! Now practice lesson 6.2 on Camday.']])],
        pic=lambda v: (pet(v[7]["steps"]), insect(v[13]["steps"]))),
}


if __name__ == "__main__":
    for name, c in FILMS.items():
        say, lines = c["say"], [x for _, _, q in c["caps"] for x in q]
        assert [t for _, t, _ in say] == sorted(t for _, t, _ in say) and all(any(p <= t < q for p, q in c["mute"]) and .9 < k <= 1.35 for _, t, k in say), (name, "a sentence outside the silent seconds, or too fast")   # over 1.25 only where the recording is slower than its film
        assert all(a < b and all(a - 1.3 <= t < b + .3 for t, _ in q) for a, b, q in c["caps"]) and lines == sorted(lines), (name, "subtitles")
        assert all(any(p <= t and t + b - a <= q + .02 for p, q in c["mute"]) for a, b, t in c.get("keep", [])), (name, "a moved piece of the old voice lands on another one")
        assert all(any(-1.4 < t - x < 6 for x, _ in lines) for _, t, _ in say), (name, "a sentence without its subtitle")
        print(f"{c.get('rows', name):8} {c['film'][0]:4} {c['film'][3]:5} " + " · ".join(f"{t:.2f} {x}" for t, x in lines))
