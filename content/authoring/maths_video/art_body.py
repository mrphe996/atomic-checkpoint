# -*- coding: utf-8 -*-
"""Moving drawings for the Science Stage 6 body videos (engine.js `art`). Every part that moves or appears later carries
data-p="name" (data-o = its turning point). A data-p element must not carry its own transform attribute: the animation
replaces it, so wrap it in a <g> instead."""
INK, RED, BLUE, SKIN, YEL, GREEN = "#1B2433", "#E0483E", "#2F6FEB", "#F2C9A0", "#FFD84D", "#1F9D61"
REDT, BLUET, LUNG = "#F7B2AC", "#B7CDF7", "#F6B8C0"
SW = f'stroke="{INK}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"'


def svg(w, h, body):
    return f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


def label(x, y, text, p=None, size=22, anchor="middle", fill=INK):
    return f'<text {f"data-p={chr(34)}{p}{chr(34)}" if p else ""} x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{fill}"{f' style="fill:{fill}"' if fill != INK else ""}>{text}</text>'


HEART_L = "M230 320 C170 285 148 240 166 212 C183 186 218 190 230 212 Z"   # the heart's RIGHT side (on the left of the picture)
HEART_R = "M230 212 C242 190 277 186 294 212 C312 240 290 285 230 320 Z"


def heart_shape(dx=0, dy=0, k=1, p="heart"):
    return (f'<g transform="translate({dx} {dy}) scale({k})"><g data-p="{p}" data-o="50% 60%">'
            f'<path d="M206 196 L206 172 M252 196 L252 168 C252 150 280 150 284 168" fill="none" stroke="{INK}" stroke-width="12" stroke-linecap="round"/>'
            f'<path d="M206 196 L206 172 M252 196 L252 168 C252 150 280 150 284 168" fill="none" stroke="{REDT}" stroke-width="6" stroke-linecap="round"/>'
            f'<path data-p="heartR" d="{HEART_L}" fill="{BLUE}" {SW}/><path data-p="heartL" d="{HEART_R}" fill="{RED}" {SW}/>'
            f'<path d="M230 214 L230 316" stroke="{INK}" stroke-width="3" stroke-dasharray="6 6"/></g></g>')


def heart_only():
    """just the heart, cropped close"""
    return f'<svg viewBox="140 140 180 190" xmlns="http://www.w3.org/2000/svg">{heart_shape()}</svg>'


# the runner: legs and arms swing about the hip and shoulder; a heart on the chest
def runner():
    leg = lambda p, x: (f'<g data-p="{p}" data-o="50% 0%"><path d="M{x} 200 L{x} 292" stroke="{SKIN}" stroke-width="22" stroke-linecap="round"/>'
                        f'<path d="M{x} 200 L{x} 292" stroke="{INK}" stroke-width="26" stroke-linecap="round" opacity=".0"/>'
                        f'<ellipse cx="{x + 10}" cy="302" rx="22" ry="11" fill="{RED}" {SW}/></g>')
    arm = lambda p, x: f'<g data-p="{p}" data-o="50% 0%"><path d="M{x} 122 L{x} 196" stroke="{SKIN}" stroke-width="18" stroke-linecap="round"/><circle cx="{x}" cy="200" r="11" fill="{SKIN}" {SW}/></g>'
    return svg(300, 340, f'''
      <g data-p="wind"><path d="M30 150 h50 M18 190 h60 M40 230 h40" stroke="{INK}" stroke-width="5" stroke-linecap="round" opacity=".35"/></g>
      {leg("legB", 140)}{arm("armB", 118)}
      <rect x="112" y="108" width="76" height="104" rx="26" fill="{BLUE}" {SW}/>
      <text x="150" y="182" font-size="34" text-anchor="middle" fill="#fff">7</text>
      {leg("legA", 160)}
      <circle cx="150" cy="66" r="40" fill="{SKIN}" {SW}/>
      <path d="M112 58 C112 20 190 18 190 58 C176 44 140 40 112 58 Z" fill="#5B3A1E" {SW}/>
      <circle cx="137" cy="70" r="5" fill="{INK}"/><circle cx="165" cy="70" r="5" fill="{INK}"/>
      <path d="M138 88 Q151 98 164 88" fill="none" {SW}/>
      <g data-p="sweat"><path d="M200 50 q6 12 0 16 q-6 -4 0 -16 Z" fill="#7FB8F0" stroke="{INK}" stroke-width="2"/></g>
      {arm("armA", 182)}
      <g data-p="heart" data-o="50% 50%"><path d="M166 140 c-6 -10 -22 -6 -18 6 c3 8 18 16 18 16 c0 0 15 -8 18 -16 c4 -12 -12 -16 -18 -6 z" fill="{RED}" stroke="#fff" stroke-width="3"/></g>
      <g data-p="thump">{label(250, 118, "thump!", size=26, fill=RED)}</g>''')


def run(art_id, at=0.1):
    """the runner's limbs swing until the scene ends"""
    from maths_video.prim import PA, BEAT
    swing = lambda p, a, b: PA(art_id, p, [{"transform": f"rotate({a}deg)"}, {"transform": f"rotate({b}deg)"}], 0.32, rep="end", dir="alternate", fill="none", at=at, nopoint=True)
    return [swing("legA", -32, 30), swing("legB", 30, -32), swing("armA", 35, -35), swing("armB", -35, 35),
            PA(art_id, "wind", [{"transform": "translateX(0)", "opacity": .2}, {"transform": "translateX(-24px)", "opacity": 1}], 0.6, rep="end", dir="alternate", fill="none", at=at),
            BEAT(art_id, "heart", 0.45, 1.35, rep="end", at=at)]


# the circulatory system: lungs on top, the heart in the middle, the body below; four vessels carry the blood round
P_LUNGS_IN = "M200 214 C188 184 150 176 168 128"     # heart (right side) → lungs: little oxygen
P_LUNGS_OUT = "M292 128 C310 176 272 184 260 214"    # lungs → heart (left side): lots of oxygen
P_BODY_OUT = "M266 300 C380 300 430 400 345 424"     # heart (left side) → body
P_BODY_IN = "M115 424 C30 400 80 300 194 300"        # body → heart (right side)


def circulation(legend=True):
    tube = lambda d, c, p: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path data-p="{p}" d="{d}" fill="none" stroke="{c}" stroke-width="13" stroke-linecap="round"/>'
    leg = (f'<g data-p="legend"><circle cx="18" cy="20" r="9" fill="{RED}" stroke="#fff" stroke-width="2"/>{label(34, 27, "lots of oxygen", size=17, anchor="start")}'
           f'<circle cx="18" cy="48" r="9" fill="{BLUE}" stroke="#fff" stroke-width="2"/>{label(34, 55, "little oxygen", size=17, anchor="start")}</g>') if legend else ""
    return svg(460, 470, f'''{leg}
      <path d="M230 14 L230 66 M230 66 L200 86 M230 66 L260 86" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
      <g data-p="lungs"><path d="M215 72 C190 50 150 62 146 100 C141 136 160 150 216 140 Z" fill="{LUNG}" {SW}/>
         <path d="M245 72 C270 50 310 62 314 100 C319 136 300 150 244 140 Z" fill="{LUNG}" {SW}/>
         <path d="M170 104 q10 -8 20 0 t20 0 M250 104 q10 -8 20 0 t20 0" fill="none" stroke="{RED}" stroke-width="3" opacity=".7"/></g>
      {label(385, 106, "lungs", p="labLungs", size=26)}
      {tube(P_LUNGS_IN, BLUET, "vLungsIn")}{tube(P_LUNGS_OUT, REDT, "vLungsOut")}{tube(P_BODY_OUT, REDT, "vBodyOut")}{tube(P_BODY_IN, BLUET, "vBodyIn")}
      <g data-p="body"><rect x="112" y="398" width="236" height="62" rx="20" fill="#FFF1B8" {SW}/>
         {label(230, 438, "body", size=26)}</g>
      {heart_shape()}
      {label(146, 262, "right", p="labR", size=21, anchor="end")}{label(146, 286, "side", p="labR", size=21, anchor="end")}
      {label(316, 262, "left", p="labL", size=21, anchor="start")}{label(316, 286, "side", p="labL", size=21, anchor="start")}
      <path data-p="pLungsIn" d="{P_LUNGS_IN}" fill="none"/><path data-p="pLungsOut" d="{P_LUNGS_OUT}" fill="none"/>
      <path data-p="pBodyOut" d="{P_BODY_OUT}" fill="none"/><path data-p="pBodyIn" d="{P_BODY_IN}" fill="none"/>
      <g data-p="short">{label(92, 170, "short trip", size=19, fill=BLUE)}</g><g data-p="long">{label(456, 466, "long trip", size=19, fill=RED, anchor="end")}</g>''')


def blood_flow(art_id, at=0.1, lap=3.2, rep="end", which=("pLungsIn", "pLungsOut", "pBodyOut", "pBodyIn")):
    from maths_video.prim import FLOW
    col = dict(pLungsIn=BLUE, pLungsOut=RED, pBodyOut=RED, pBodyIn=BLUE)
    n = dict(pLungsIn=4, pLungsOut=4, pBodyOut=6, pBodyIn=6)
    ln = dict(pLungsIn=lap * 0.6, pLungsOut=lap * 0.6, pBodyOut=lap, pBodyIn=lap)
    return [FLOW(art_id, p, n=n[p], color=col[p], lap=ln[p], rep=rep, at=at, r=8) for p in which]


# a blood vessel close up: red blood cells carry oxygen and food to a muscle, and take carbon dioxide away
P_VESSEL = "M0 92 L460 92"


def vessel():
    arrow = lambda p, d, c: f'<path data-p="{p}" d="{d}" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" marker-end="url(#ah{p})"/>'
    mk = lambda p, c: f'<marker id="ah{p}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{c}"/></marker>'
    return svg(460, 400, f'''<defs>{mk("aO2", RED)}{mk("aFood", "#E08A00")}{mk("aCO2", "#6B7385")}</defs>
      <rect x="-10" y="44" width="480" height="96" rx="10" fill="#FCE3E0" stroke="{INK}" stroke-width="5"/>
      {label(16, 34, "blood vessel", p="labVessel", size=22, anchor="start")}
      <path data-p="pVessel" d="{P_VESSEL}" fill="none"/>
      <g data-p="muscle"><rect x="120" y="248" width="220" height="110" rx="26" fill="#F09A8C" {SW}/>
         <path d="M150 280 h160 M150 304 h160 M150 328 h160" stroke="#C6574A" stroke-width="5" stroke-linecap="round"/>
         {label(230, 392, "muscle", size=24)}</g>
      {arrow("aO2", "M170 150 L170 236", RED)}{arrow("aFood", "M230 150 L230 236", "#E08A00")}{arrow("aCO2", "M292 240 L292 154", "#6B7385")}
      <g data-p="tO2">{label(160, 200, "oxygen", size=20, anchor="end", fill=RED)}</g>
      <g data-p="tFood">{label(230, 186, "food", size=20, fill="#B86E00")}</g>
      <g data-p="tCO2">{label(304, 200, "carbon dioxide (waste)", size=20, anchor="start", fill="#4D5466")}</g>''')


def cells(art_id, at=0.1, lap=5, rep="end"):
    from maths_video.prim import FLOW
    return [FLOW(art_id, "pVessel", n=7, color=RED, lap=lap, rep=rep, at=at, r=19, shape="cell", nopoint=True)]


# feeling the pulse: two fingers of one hand press on the wrist of the other; rings spread out with every beat
def wrist():
    return svg(460, 330, f'''
      <path d="M-10 168 C100 156 230 156 300 162 L300 262 C230 270 100 270 -10 262 Z" fill="{SKIN}" {SW}/>
      <path d="M294 160 C330 146 372 146 402 156 C442 168 452 206 442 232 C430 258 380 268 330 262 L294 262 Z" fill="{SKIN}" {SW}/>
      <path d="M332 158 C342 126 374 110 394 118 C404 124 398 138 386 144 C372 152 362 158 352 166" fill="{SKIN}" {SW}/>
      <path d="M402 196 h34 M398 222 h38" stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".5"/>
      <g data-p="ring" data-o="50% 50%"><circle cx="276" cy="200" r="26" fill="none" stroke="{RED}" stroke-width="6"/></g>
      <g data-p="ring2" data-o="50% 50%"><circle cx="276" cy="200" r="26" fill="none" stroke="{RED}" stroke-width="4"/></g>
      <rect x="226" y="-14" width="104" height="46" rx="10" fill="{GREEN}" {SW}/>
      <rect x="240" y="24" width="32" height="170" rx="16" fill="#EBB98F" {SW}/><rect x="276" y="18" width="34" height="178" rx="17" fill="#EBB98F" {SW}/>
      <path d="M246 172 q10 12 20 0 M282 174 q11 12 22 0" fill="none" stroke="{INK}" stroke-width="3"/>
      {label(150, 312, "pulse on the wrist, below the thumb", size=20)}
      {heart_shape(dx=-60, dy=-70, k=0.5)}''')


def pulse(art_id, beat, rep="end", **k):
    """the wrist pulse and the small heart, `beat` seconds per beat"""
    from maths_video.prim import PA, BEAT
    ripple = [{"transform": "scale(.6)", "opacity": 1}, {"transform": "scale(2.2)", "opacity": 0}]
    return [PA(art_id, "ring", ripple, beat, rep=rep, fill="none", ease="ease-out", nopoint=True, **k),
            PA(art_id, "ring2", ripple, beat, rep=rep, fill="none", ease="ease-out", ist=0.5, nopoint=True, **k),
            BEAT(art_id, "heart", beat, 1.12, rep=rep, **k)]


# ---------- 1.2 breathing ----------
AIR = "#5FA8E8"


def torso(lung=LUNG):
    """front view: nose, windpipe, lungs, ribs and the diaphragm; air comes in along pAirL / pAirR"""
    ribs = "".join(f'<path d="M132 {y} Q230 {y + 30} 328 {y}" fill="none" stroke="#C9B39C" stroke-width="5" stroke-linecap="round" opacity=".85"/>' for y in (252, 288, 324, 358))
    return svg(520, 500, f'''
      <path d="M100 470 L110 196 C110 158 168 146 230 146 C292 146 350 158 350 196 L360 470 Z" fill="#E8F0FF" {SW}/>
      <rect x="206" y="112" width="48" height="44" fill="{SKIN}" {SW}/>
      <circle cx="230" cy="66" r="54" fill="{SKIN}" {SW}/>
      <path d="M180 50 C186 6 274 6 280 50 C262 34 200 32 180 50 Z" fill="#5B3A1E" {SW}/>
      <circle cx="210" cy="60" r="5" fill="{INK}"/><circle cx="250" cy="60" r="5" fill="{INK}"/>
      <path d="M230 66 L224 84 L236 84" fill="none" stroke="{INK}" stroke-width="3" stroke-linejoin="round"/><path d="M218 98 Q230 106 242 98" fill="none" {SW}/>
      <g data-p="lungs" data-o="50% 10%">
        <path d="M216 238 C190 212 140 222 132 282 C124 352 150 382 214 368 Z" fill="{lung}" {SW}/>
        <path d="M244 238 C270 212 320 222 328 282 C336 352 310 382 246 368 Z" fill="{lung}" {SW}/></g>
      <path d="M230 120 L230 224 M230 224 C216 236 198 246 186 264 M230 224 C244 236 262 246 274 264" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>
      <path d="M230 120 L230 224 M230 224 C216 236 198 246 186 264 M230 224 C244 236 262 246 274 264" fill="none" stroke="#F3D3D8" stroke-width="12" stroke-linecap="round"/>
      <g data-p="ribs">{ribs}</g>
      <g data-p="diaphragm" data-o="50% 100%"><path d="M114 408 C160 344 300 344 346 408 L346 420 C300 360 160 360 114 420 Z" fill="#E58F7E" {SW}/></g>
      <path data-p="pAirL" d="M230 84 L230 224 C214 236 196 248 176 300" fill="none"/>
      <path data-p="pAirR" d="M230 84 L230 224 C246 236 264 248 284 300" fill="none"/>
      <g data-p="lNose">{label(292, 82, "nose and mouth", size=21, anchor="start")}</g>
      <g data-p="lWind">{label(258, 190, "windpipe", size=21, anchor="start")}</g>
      <g data-p="lLungs">{label(374, 252, "lungs", size=22, anchor="start")}</g>
      <g data-p="lRibs">{label(376, 322, "ribs", size=22, anchor="start")}</g>
      <g data-p="lDia">{label(378, 402, "diaphragm", size=22, anchor="start")}</g>''')


def breathe(art_id, dur=2.2, rep="end", mode="loop", **k):
    """mode loop: in and out until the scene ends; "in" / "out": one breath that stays"""
    from maths_video.prim import PA, FLOW
    L, D, R = ([{"transform": "scale(1)"}, {"transform": "scale(1.12,1.08)"}], [{"transform": "scale(1)"}, {"transform": "scale(1,.35)"}],
               [{"transform": "translateY(0) scale(1)"}, {"transform": "translateY(-8px) scale(1.07,1.02)"}])
    if mode == "out": L, D, R = L[::-1], D[::-1], R[::-1]
    o = dict(rep=rep, dir="alternate", fill="none") if mode == "loop" else dict(fill="forwards")
    acts = [PA(art_id, "lungs", L, dur, nopoint=True, **o, **k), PA(art_id, "diaphragm", D, dur, nopoint=True, **o, **k), PA(art_id, "ribs", R, dur, nopoint=True, **o, **k)]
    flow = dict(dir="alternate", rep=rep) if mode == "loop" else dict(fade=True, rep=1, dir="reverse" if mode == "out" else "normal")
    return acts + [FLOW(art_id, p, n=5, color=AIR, lap=dur, r=7, nopoint=True, **flow, **k) for p in ("pAirL", "pAirR")]


def bottle():
    """the bottle model: bottle = chest, balloon = lung, straw = windpipe, rubber sheet = diaphragm"""
    return f'''<svg viewBox="104 -14 252 492" xmlns="http://www.w3.org/2000/svg">
      <path d="M140 160 C140 110 196 92 200 76 L260 76 C264 92 320 110 320 160 L320 392 L140 392 Z" fill="#DDEFFA" fill-opacity=".7" {SW}/>
      <rect x="196" y="50" width="68" height="34" rx="6" fill="#A0705A" {SW}/>
      <g data-p="straw"><rect x="222" y="-4" width="16" height="150" rx="5" fill="{YEL}" {SW}/></g>
      <g data-p="balloon" data-o="50% 0%"><path d="M222 140 L238 140 L240 152 L220 152 Z" fill="#E86A6A" {SW}/>
         <ellipse cx="230" cy="196" rx="38" ry="46" fill="#F47C7C" {SW}/></g>
      <g data-p="sheet" data-o="50% 0%"><path d="M136 392 Q230 404 324 392 Z" fill="#8A94A6" stroke="{INK}" stroke-width="4" vector-effect="non-scaling-stroke"/></g>
      <g data-p="knob"><rect x="220" y="398" width="20" height="24" rx="5" fill="#5B6478" {SW}/></g>
      <path data-p="pull" d="M300 420 L300 468" stroke="{RED}" stroke-width="7" stroke-linecap="round" marker-end="url(#ahpull)"/>
      <defs><marker id="ahpull" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{RED}"/></marker></defs></svg>'''


def pull(art_id, **k):
    """pull the sheet down: the balloon fills with air"""
    from maths_video.prim import PA, DRAW
    return [DRAW(art_id, "pull", 0.6, **k), PA(art_id, "sheet", [{"transform": "scaleY(1)"}, {"transform": "scaleY(5)"}], 1.4, fill="forwards", **k),
            PA(art_id, "knob", [{"transform": "translateY(0)"}, {"transform": "translateY(38px)"}], 1.4, fill="forwards", nopoint=True, **k),
            PA(art_id, "balloon", [{"transform": "scale(1)"}, {"transform": "scale(1.8)"}], 1.4, fill="forwards", nopoint=True, **k)]


def airsac():
    """close up of an air sac in the lung with a blood vessel round it: oxygen goes into the blood, carbon dioxide comes out"""
    return svg(460, 360, f'''
      <circle cx="170" cy="190" r="120" fill="#FDE3E6" {SW}/>
      {label(170, 52, "air sac in a lung", size=22)}
      <path d="M330 10 C430 110 430 270 330 350" fill="none" stroke="{INK}" stroke-width="46" stroke-linecap="round"/>
      <path data-p="pCap" d="M330 10 C430 110 430 270 330 350" fill="none" stroke="{REDT}" stroke-width="38" stroke-linecap="round"/>
      {label(440, 30, "blood", size=22, anchor="end")}
      <path data-p="pO2" d="M110 150 L384 150" fill="none"/><path data-p="pCO2" d="M388 240 L110 240" fill="none"/>
      <g data-p="tO2">{label(170, 128, "oxygen → blood", size=21, fill=RED)}</g>
      <g data-p="tCO2">{label(170, 346, "carbon dioxide → air", size=21, fill="#4D5466")}</g>''')


def blower():
    """Ruby blows up a balloon, puff by puff"""
    return svg(460, 300, f'''
      <circle cx="120" cy="150" r="72" fill="{SKIN}" {SW}/>
      <path d="M50 140 C40 60 190 50 196 130 C170 96 90 92 50 140 Z" fill="#7A3E1E" {SW}/>
      <path d="M54 150 C30 190 40 250 70 270" fill="none" stroke="#7A3E1E" stroke-width="16" stroke-linecap="round"/>
      <circle cx="150" cy="138" r="6" fill="{INK}"/>
      <g data-p="cheek"><circle cx="168" cy="178" r="20" fill="#F4A6A0" opacity=".8"/></g>
      <circle cx="192" cy="170" r="8" fill="{INK}"/>
      <g data-p="balloon" data-o="0% 50%"><path d="M196 170 L214 160 L214 180 Z" fill="#E86A6A" {SW}/>
         <ellipse cx="310" cy="170" rx="98" ry="80" fill="#F47C7C" {SW}/><path d="M260 120 q20 -14 40 -10" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".6"/></g>''')


def puffs(art_id, dur=3.2, **k):
    from maths_video.prim import PA
    kf = [{"transform": "scale(.2)"}, {"transform": "scale(.45)", "offset": .25}, {"transform": "scale(.45)", "offset": .4}, {"transform": "scale(.72)", "offset": .62},
          {"transform": "scale(.72)", "offset": .75}, {"transform": "scale(1)"}]
    ck = [{"transform": "scale(1)"}, {"transform": "scale(1.35)"}]
    return [PA(art_id, "balloon", kf, dur, fill="both", **k), PA(art_id, "cheek", ck, dur / 6, rep=6, dir="alternate", fill="none", nopoint=True, **k)]


# ---------- 1.3 growing up ----------
def person(x, h, shirt, p, ground=330, hair="#5B3A1E"):
    """a standing person h tall with feet on the ground line: head, shirt, arms, two legs"""
    r = max(14, h * 0.13); top = ground - h; bw = max(26, h * 0.26); sh = top + 2 * r - 2; hip = sh + h * 0.4 - 6
    lw, aw = bw * 0.36, max(7, bw * 0.2)
    legs = "".join(f'<rect x="{x + dx}" y="{hip - 4}" width="{lw}" height="{ground - hip + 4}" rx="{lw / 2}" fill="#3D4A66" {SW}/>' for dx in (-bw * 0.42, bw * 0.06))
    arms = "".join(f'<rect x="{x + dx}" y="{sh + 4}" width="{aw}" height="{h * 0.36}" rx="{aw / 2}" fill="{SKIN}" {SW}/>' for dx in (-bw / 2 - aw * 0.7, bw / 2 - aw * 0.3))
    return (f'<g data-p="{p}" data-o="50% 100%">{legs}{arms}<rect x="{x - bw / 2}" y="{sh}" width="{bw}" height="{h * 0.4}" rx="{bw * 0.35}" fill="{shirt}" {SW}/>'
            f'<circle cx="{x}" cy="{top + r}" r="{r}" fill="{SKIN}" {SW}/><path d="M{x - r} {top + r * 0.9} C{x - r} {top - r * 0.3} {x + r} {top - r * 0.3} {x + r} {top + r * 0.9} C{x + r * 0.4} {top + r * 0.3} {x - r * 0.4} {top + r * 0.3} {x - r} {top + r * 0.9} Z" fill="{hair}" stroke="{INK}" stroke-width="3"/></g>')


def lifecycle():
    xs, hs, cs, ns = (60, 160, 275, 395), (70, 130, 185, 215), ("#F6B8C0", YEL, BLUE, GREEN), ("baby", "child", "teenager", "adult")
    figs = "".join(person(x, h, c, f"f{i + 1}") + f'<g data-p="n{i + 1}">{label(x, 362, n, size=21)}</g>' for i, (x, h, c, n) in enumerate(zip(xs, hs, cs, ns)))
    arr = "".join(f'<path data-p="ar{i + 1}" d="M{xs[i] + 28} 300 L{xs[i + 1] - 32} 300" stroke="{INK}" stroke-width="5" stroke-linecap="round" marker-end="url(#ahlc)"/>' for i in range(3))
    return svg(460, 420, f'''<defs><marker id="ahlc" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{INK}"/></marker>
      <marker id="ahlo" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{RED}"/></marker></defs>
      <path d="M10 332 H450" stroke="{INK}" stroke-width="4"/>{figs}{arr}
      <path data-p="loop" d="M395 378 C395 420 60 420 60 380" fill="none" stroke="{RED}" stroke-width="5" stroke-linecap="round" marker-end="url(#ahlo)"/>''')


def hormones():
    """hormones: chemical messengers carried in the blood to every part of the body"""
    return svg(320, 460, f'''{person(160, 400, BLUE, "who", ground=440)}
      <circle data-p="gland" cx="160" cy="70" r="12" fill="#8E5BD6" stroke="#fff" stroke-width="3"/>
      <path data-p="pH1" d="M160 80 L160 230" fill="none"/><path data-p="pH2" d="M160 80 C150 150 120 240 140 420" fill="none"/>
      <path data-p="pH3" d="M160 80 C170 150 200 240 180 420" fill="none"/>''')


def two_kids():
    return svg(360, 380, f'''<path d="M10 332 H350" stroke="{INK}" stroke-width="4"/>{person(110, 200, YEL, "kidA")}{person(250, 150, GREEN, "kidB", hair="#222")}
      {label(110, 366, "age 11", size=22)}{label(250, 366, "age 11", size=22)}''')


def repro():
    """a simple front-view diagram: ovaries, oviducts and the uterus; an egg travels along pEgg"""
    tube = lambda d: f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F6B8C0" stroke-width="12" stroke-linecap="round"/>'
    return svg(460, 360, f'''
      {tube("M198 156 C150 112 110 106 84 136")}{tube("M262 156 C310 112 350 106 376 136")}
      <path data-p="uterus" d="M188 150 C188 116 272 116 272 150 C272 214 252 252 242 292 L218 292 C208 252 188 214 188 150 Z" fill="#F6B8C0" {SW}/>
      <g data-p="ovaries"><ellipse cx="88" cy="176" rx="28" ry="19" fill="#F2A36B" {SW}/><ellipse cx="372" cy="176" rx="28" ry="19" fill="#F2A36B" {SW}/></g>
      <g data-p="oviduct"><path d="M198 156 C150 112 110 106 84 136" fill="none" stroke="#FFD84D" stroke-width="6" stroke-linecap="round" opacity=".0"/></g>
      <path data-p="pEgg" d="M92 166 C96 130 128 112 158 122 C176 128 190 140 204 160 L226 210" fill="none"/>
      <g data-p="lOv">{label(88, 226, "ovary", size=22)}</g>
      <g data-p="lOd">{label(128, 92, "oviduct", size=22)}</g>
      <g data-p="lUt">{label(230, 330, "uterus", size=22)}</g>
      <g data-p="fert" data-o="50% 50%"><path d="M150 96 l5 12 13 1 -10 8 4 13 -12 -7 -12 7 4 -13 -10 -8 13 -1 z" fill="{YEL}" stroke="{INK}" stroke-width="2"/></g>''')


# ---------- 1.4 germs ----------
def microbes():
    hairs = "".join(f'<path d="M{x} {y1} l{dx} {dy}" stroke="{INK}" stroke-width="3" stroke-linecap="round"/>' for x, y1, dx, dy in ((200, 150, -8, -12), (226, 146, 0, -14), (252, 150, 8, -12), (200, 196, -8, 12), (226, 200, 0, 14), (252, 196, 8, 12)))
    spikes = "".join(f'<path d="M{390 + 22 * __import__("math").cos(a / 8 * 6.283):.0f} {172 + 22 * __import__("math").sin(a / 8 * 6.283):.0f} L{390 + 32 * __import__("math").cos(a / 8 * 6.283):.0f} {172 + 32 * __import__("math").sin(a / 8 * 6.283):.0f}" stroke="{INK}" stroke-width="3"/><circle cx="{390 + 34 * __import__("math").cos(a / 8 * 6.283):.0f}" cy="{172 + 34 * __import__("math").sin(a / 8 * 6.283):.0f}" r="4" fill="{RED}" stroke="{INK}" stroke-width="2"/>' for a in range(8))
    return svg(460, 320, f'''
      <g data-p="fungus" data-o="50% 100%"><rect x="54" y="150" width="28" height="80" rx="10" fill="#F4E6CF" {SW}/><path d="M10 160 C10 70 126 70 126 160 Z" fill="#D9534F" {SW}/>
         <circle cx="44" cy="120" r="9" fill="#fff"/><circle cx="84" cy="106" r="7" fill="#fff"/><circle cx="96" cy="138" r="8" fill="#fff"/></g>
      <g data-p="bact"><rect x="186" y="150" width="80" height="46" rx="23" fill="#7BC67E" {SW}/>{hairs}</g>
      <g data-p="virus" data-o="50% 50%"><circle cx="390" cy="172" r="22" fill="#B48EE8" {SW}/>{spikes}</g>
      <g data-p="lF">{label(68, 268, "fungus", size=22)}</g><g data-p="lB">{label(226, 268, "bacterium", size=22)}</g><g data-p="lV">{label(390, 268, "virus", size=22)}</g>
      <g data-p="size"><path d="M30 300 L430 300" stroke="{INK}" stroke-width="4" marker-end="url(#ahsz)"/>{label(30, 292, "big", size=18, anchor="start")}{label(430, 292, "tiny", size=18, anchor="end")}</g>
      <defs><marker id="ahsz" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{INK}"/></marker></defs>''')


def wiggle(art_id, **k):
    from maths_video.prim import PA
    return [PA(art_id, "bact", [{"transform": "rotate(-8deg)"}, {"transform": "rotate(8deg)"}], 0.5, rep="end", dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, "virus", [{"transform": "rotate(0deg)"}, {"transform": "rotate(360deg)"}], 4, rep="end", ease="linear", fill="none", nopoint=True, **k)]


def sneeze():
    paths = "".join(f'<path data-p="pS{i}" d="M120 150 C200 {150 + dy * 0.4} 300 {150 + dy} 430 {150 + dy * 1.4}" fill="none"/>' for i, dy in enumerate((-70, -25, 15, 60)))
    return svg(460, 300, f'''
      <g data-p="head" data-o="50% 100%"><circle cx="70" cy="150" r="58" fill="{SKIN}" {SW}/><path d="M118 140 L136 156 L116 162" fill="{SKIN}" {SW}/>
         <path d="M30 120 C30 70 120 70 116 116 C90 96 56 96 30 120 Z" fill="#5B3A1E" {SW}/><path d="M84 130 l12 6" stroke="{INK}" stroke-width="4" stroke-linecap="round"/>
         <ellipse cx="104" cy="182" rx="10" ry="7" fill="{INK}"/></g>{paths}
      {label(300, 290, "tiny drops carry germs", size=21)}''')


def spray(art_id, **k):
    from maths_video.prim import PA, FLOW
    return [PA(art_id, "head", [{"transform": "rotate(0)"}, {"transform": "rotate(-8deg)", "offset": .5}, {"transform": "rotate(6deg)", "offset": .7}, {"transform": "rotate(0)"}], 2.0, rep=3, fill="none", nopoint=True, **k)] + \
           [FLOW(art_id, f"pS{i}", n=8, color=["#7BC67E", "#9ED3F2"], lap=2.0, fade=True, r=8, rep=3, ease="ease-out", nopoint=True, **k) for i in range(4)]


def hands(germs=True):
    def hand(cx, flip):
        s = -1 if flip else 1
        fingers = "".join(f'<rect x="{cx + s * dx - 13}" y="{110 - h}" width="26" height="{h + 30}" rx="13" fill="{SKIN}" {SW}/>' for dx, h in ((-36, 50), (-12, 66), (12, 62), (36, 46)))
        return (f'{fingers}<path d="M{cx + s * 50} 160 C{cx + s * 78} 140 {cx + s * 92} 118 {cx + s * 84} 108 C{cx + s * 74} 100 {cx + s * 56} 120 {cx + s * 46} 136" fill="{SKIN}" {SW}/>'
                f'<rect x="{cx - 54}" y="110" width="108" height="120" rx="40" fill="{SKIN}" {SW}/><rect x="{cx - 40}" y="226" width="80" height="60" fill="#9EC1F2" {SW}/>')
    gpos = ((100, 160), (140, 200), (86, 70), (320, 150), (356, 194), (300, 86), (124, 120), (340, 112))
    g = "".join(f'<g data-p="germ" data-o="50% 50%"><circle cx="{x}" cy="{y}" r="13" fill="#7BC67E" stroke="{INK}" stroke-width="2.5"/><circle cx="{x - 4}" cy="{y - 3}" r="2.5" fill="{INK}"/><circle cx="{x + 4}" cy="{y - 3}" r="2.5" fill="{INK}"/></g>' for x, y in gpos) if germs else ""
    bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" fill-opacity=".75" stroke="#9ED3F2" stroke-width="3"/>' for x, y, r in ((110, 140, 16), (150, 180, 12), (90, 196, 10), (330, 130, 15), (300, 180, 12), (360, 170, 10), (220, 120, 14), (240, 160, 10)))
    return svg(460, 300, f'''<g data-p="handL">{hand(120, False)}</g><g data-p="handR">{hand(340, True)}</g>{g}<g data-p="bubbles">{bub}</g>''')


def wash(art_id, **k):
    """soap bubbles come, hands rub, germs go"""
    from maths_video.prim import PA, SHOW
    return [SHOW(art_id, "bubbles", nopoint=True, **k),
            PA(art_id, "handL", [{"transform": "translateX(0)"}, {"transform": "translateX(26px)"}], 0.35, rep=10, dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, "handR", [{"transform": "translateX(0)"}, {"transform": "translateX(-26px)"}], 0.35, rep=10, dir="alternate", fill="none", nopoint=True, **k),
            PA(art_id, "germ", [{"opacity": 1, "transform": "scale(1)"}, {"opacity": 0, "transform": "scale(.2)"}], 0.5, stag=0.35, fill="forwards", nopoint=True, **k)]


def bread():
    return svg(320, 240, f'''<g data-p="dough" data-o="50% 100%"><path d="M50 170 C40 70 280 70 270 170 Z" fill="#E9B872" {SW}/>
      <path d="M100 120 q20 -14 40 0 M170 112 q20 -14 40 0" fill="none" stroke="#B9813F" stroke-width="4" stroke-linecap="round"/></g>
      <path d="M40 160 L280 160 L262 228 L58 228 Z" fill="#8A94A6" {SW}/>''')


# ---------- organs and animal life cycles (Stage 3 Unit 4) ----------
def organs():
    """a child's body outline with brain, lungs, heart and stomach (parts oB, oL, oH, oS) and labels lB, lL, lH, lS"""
    lab = lambda p, y, x2, t: f'<g data-p="{p}"><path d="M{x2} {y} H340" stroke="#8A94A6" stroke-width="2" stroke-dasharray="4 4"/>{label(348, y + 7, t, size=22, anchor="start")}</g>'
    return svg(480, 500, f'''<path d="M120 480 L128 200 C128 162 180 150 230 150 C280 150 332 162 332 200 L340 480 Z" fill="#E8F0FF" {SW}/>
      <rect x="208" y="118" width="44" height="40" fill="{SKIN}" {SW}/><circle cx="230" cy="72" r="56" fill="{SKIN}" {SW}/>
      <g data-p="oB" data-o="50% 50%"><path d="M190 64 C186 30 274 30 270 64 C276 84 186 86 190 64 Z" fill="#F4A7B9" {SW}/><path d="M230 36 V80 M206 52 q10 8 0 16 M254 52 q-10 8 0 16" fill="none" stroke="{INK}" stroke-width="2"/></g>
      <g data-p="oL" data-o="50% 10%"><path d="M214 216 C192 196 156 206 152 256 C148 310 168 330 214 318 Z" fill="{LUNG}" {SW}/><path d="M246 216 C268 196 304 206 308 256 C312 310 292 330 246 318 Z" fill="{LUNG}" {SW}/></g>
      <g data-p="oH" data-o="50% 50%"><path d="M236 300 C214 286 204 266 214 256 C222 248 232 252 236 260 C240 252 250 248 258 256 C268 266 258 286 236 300 Z" fill="{RED}" {SW}/></g>
      <g data-p="oS" data-o="50% 50%"><path d="M220 360 C190 360 186 400 214 410 C248 420 276 398 266 368 C258 346 238 352 236 362 Z" fill="#F2B880" {SW}/></g>
      {lab("lB", 58, 272, "brain")}{lab("lL", 236, 310, "lungs")}{lab("lH", 280, 262, "heart")}{lab("lS", 384, 270, "stomach")}''')


def cycle4(items, names):
    """four stages in a ring (top, right, bottom, left) with arrows; nodes c0…c3 and arrows k0…k3"""
    pos = ((240, 70), (400, 200), (240, 330), (80, 200))
    nodes = "".join(f'<g data-p="c{i}" data-o="50% 50%"><text x="{x}" y="{y + 24}" font-size="70" text-anchor="middle">{e}</text>{label(x, y + 62, n, size=19)}</g>' for i, ((x, y), e, n) in enumerate(zip(pos, items, names)))
    arcs = (("M300 80 Q380 100 395 140"), ("M395 270 Q380 320 300 335"), ("M180 335 Q100 320 85 270"), ("M85 140 Q100 90 180 75"))
    arr = "".join(f'<path data-p="k{i}" d="{d}" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" marker-end="url(#ahc4)"/>' for i, d in enumerate(arcs))
    return svg(480, 420, f'<defs><marker id="ahc4" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10 Z" fill="{INK}"/></marker></defs>{nodes}{arr}')


def go_cycle(art_id, words, **k):
    """each stage appears as its word is said, then its arrow draws on"""
    from maths_video.prim import SHOW, DRAW
    a = []
    for i, w in enumerate(words):
        a.append(SHOW(art_id, f"c{i}", on=w, pt=True, **k))
        if i: a.append(DRAW(art_id, f"k{i - 1}", 0.5, on=w, **k))
    return a
