"""Writing kit for the Checkpoint papers (Stage 6 and Stage 9, Mathematics and Science): the kit of Check Progress (tools/pc_fast.py) with the
questions, tables, drawings and mark schemes of the ten sets that the owner had written (content/private/cp/v4/src and, for Mathematics 9, content/private/cp/src: git-ignored).

    import sys; sys.path.insert(0, 'tools')
    from cp_kit import *
    P = CP('cp6-mat-b-p1')                     # Stage 6, Mathematics, Set B, Paper 1
    q = P.q(4, alt='Two rollers ...')          # question 4 of the set: its text, table and drawing are taken over
    q.num(1, 'How many cells are green?', 5, why='...')   # parts: the functions of pc_fast (num, word, every, oneof, time, order, table, plot, work, gaps, say) and expr
    P.save()

  python3 tools/cp_kit.py show <id>            the original questions with their mark scheme, as text; the drawings on one sheet, content/private/cp/look/<id>-src.png
  python3 tools/cp_kit.py look <id>            all pictures of the finished paper on one sheet, content/private/cp/look/<id>.png"""
import atexit, glob, io, json, math, os, re, shutil, subprocess, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pc_fast import *
import pc_fast as _f, camday_draw as _d
ROOT = _f.ROOT; DIR = os.path.join(ROOT, 'content/private/cp')
AREA = {'Number': 'NUM', 'Algebra': 'ALG', 'Geometry and measure': 'GEO', 'Statistics and probability': 'STA', 'Biology': 'BIO', 'Chemistry': 'CHE', 'Physics': 'PHY', 'Earth and Space': 'ESS'}
FRAME = {('Mathematics', 6): (45, 40), ('Mathematics', 9): (60, 50), ('Science', 6): (35, 40), ('Science', 9): (45, 50)}   # minutes, marks of a paper
COL = {None: 'none', 'ink': _d.INK, 'pale': '#E8EEF8', 'grey': '#B9C0CA', 'blue': _d.BLU, 'red': _d.RED, 'white': '#FFFFFF', 'green': _d.GRN, 'wine': '#783957', 'muted': '#5B6470', 'brown': '#8A491E'}


def cd(pid):   # cp6-mat-b-p1 -> set number 3, place of the paper in the file
    c, sub, st, n = pid.split('-'); return 'abcde'.index(st) * 2 + (1 if c == 'cp6' else 2), {'mat': 0, 'sci': 2, 'esl': 4}[sub] + int(n[1:]) - 1


def topic(sub, codes):   # V4 gives the codes of the curriculum only: 6Nf.02 is Number, 9Cc.01 Chemistry; codes of enquiry (6TWS..., 6SIC...) say nothing about the area
    M = {'N': 'Number', 'A': 'Algebra', 'G': 'Geometry and measure', 'S': 'Statistics and probability'} if sub == 'mat' else {'B': 'Biology', 'C': 'Chemistry', 'P': 'Physics', 'E': 'Earth and Space'}
    return next((M[c[1]] for c in codes if c[1] in M and not re.match(r'\d(TWS|SIC)', c)), None)


def source(pid):
    """questions and mark schemes of a paper: V4 (29 Dec 2026), Mathematics of Stage 9 as it was brought in with V3"""
    n, i = cd(pid); sub = pid.split('-')[1]; v4 = not pid.startswith('cp9-mat')
    A, B = (json.load(open(f'{DIR}/v4/src/CD{n:02d}-S{6 if n % 2 else 9}-{x}-V4.json' if v4 else f'{DIR}/src/{n}-{x}.json', encoding='utf-8'))['papers'][i] for x in ('Student', 'Private'))
    assert [x.get('id') for x in A['items']] == [y.get('id') for y in B['items']] or not v4, f'{pid}: questions and keys do not belong together'
    if v4 and sub != 'esl':
        for x, y in zip(A['items'], B['items']): x.update(title=y.get('skill', ''), topic=topic(sub, x['codes']), codes=', '.join(x['codes']))
    return A, B


def drawing(f):
    """a drawing of the set, [height, command ...] with the origin at the bottom left, in the look of the site and cut to what it shows"""
    xs = [v for c in f[1:] for v in ([p[0] for p in c[1]] if c[0] == 'P' else [c[1], c[1] + c[3]] if c[0] == 'R' else [c[1], c[3]] if c[0] in 'LDA' and c[0] != 'ARC' else [c[1], c[1] + c[3] * c[5]] if c[0] == 'G' else [c[1]])]
    S = 1.2 if max(xs) - min(xs) > 300 else 1.5   # one unit in pixels; words have at least 14 px, so on a phone the words of a wide drawing stay readable
    near = lambda c: c[0] == 'T' and str(c[3]) == '0' and any(d[0] == 'T' and str(d[3]) in ('-1', '−1') and d[2] == c[2] and 0 < c[1] - d[1] < 12 for d in f[1:])
    if any(map(near, f[1:])): S = 2; f = [f[0]] + [[c[0], c[1] + 4, *c[2:]] if near(c) else c for c in f[1:]]   # axes through the middle of a grid: "−1" and "0" stood so close that they read −10 (AXES-ZERO-01)
    H, out, box = f[0], [], []; Y = lambda y: (H - y) * S; X = lambda x: x * S; col = lambda c, d=_d.INK: COL.get(c, c) if c else d
    see = lambda *p: box.extend(p)
    for k, *a in f[1:]:
        g = lambda i, d=None: a[i] if len(a) > i else d
        if k in 'LDA' and k != 'ARC':
            x1, y1, x2, y2 = X(a[0]), Y(a[1]), X(a[2]), Y(a[3]); w = (g(4) or 1.2) * 1.4; c = col(g(5)); see((x1, y1), (x2, y2))
            out.append(_d.arrow(x1, y1, x2, y2, c, w, 10) if k == 'A' else _d.L(x1, y1, x2, y2, c, w, '7 6' if k == 'D' else ''))
        elif k == 'C': x, y, r = X(a[0]), Y(a[1]), a[2] * S; see((x - r, y - r), (x + r, y + r)); out.append(_d.C(x, y, r, COL.get(g(3 - 0), g(3)) if g(3) else 'none', col(g(4)), 1.7))
        elif k == 'R': x, y, w, h = X(a[0]), Y(a[1] + a[3]), a[2] * S, a[3] * S; see((x, y), (x + w, y + h)); out.append(_d.R(x, y, w, h, COL.get(g(4), g(4)) if g(4) else 'none', col(g(5)), 1.7))
        elif k == 'P': p = [(X(x), Y(y)) for x, y in a[0]]; see(*p); out.append(_d.poly(p, COL.get(g(1), g(1)) if g(1) else 'none', col(g(2)), 1.8))
        elif k == 'G':
            x, y, dx, dy, nx, ny = a[:6]; see((X(x), Y(y)), (X(x + dx * nx), Y(y + dy * ny)))
            out += [_d.L(X(x + dx * i), Y(y), X(x + dx * i), Y(y + dy * ny), '#BDBDBD', 1) for i in range(int(nx) + 1)] + [_d.L(X(x), Y(y + dy * j), X(x + dx * nx), Y(y + dy * j), '#BDBDBD', 1) for j in range(int(ny) + 1)]
        elif k == 'ARC':
            x, y, r, s0, sw = X(a[0]), Y(a[1]), a[2] * S, math.radians(a[3]), math.radians(a[4]); p, q = (x + r * math.cos(s0), y - r * math.sin(s0)), (x + r * math.cos(s0 + sw), y - r * math.sin(s0 + sw)); see(p, q, (x, y - r))
            out.append(_d.P(f'M {p[0]:.1f} {p[1]:.1f} A {r:.1f} {r:.1f} 0 {int(abs(sw) > math.pi)} 0 {q[0]:.1f} {q[1]:.1f}', 'none', _d.INK, 1.7))
        elif k == 'T':
            t, z = re.sub(r'^-(?=[\d.])', '−', str(a[2])), max(14, round((g(3) or 10) * S * .97)); al = {'L': 'start', 'R': 'end'}.get(g(4), 'middle'); x, y, w = X(a[0]), Y(a[1]), _d.text_w(t, z); x0 = x - (0 if al == 'start' else w if al == 'end' else w / 2)
            see((x0, y - z), (x0 + w, y + z * .3)); out.append(_d.T(x, y, t.replace('<', '&lt;'), al, z, fill=col('muted' if g(5) == 'grey' else g(5)), halo=True))   # words in the pale grey of the lines cannot be read
        elif k == 'V': z = max(14, round((g(3) or 9) * S * .97)); w = _d.text_w(a[2], z); x, y = X(a[0]), Y(a[1]); see((x - z, y - w / 2), (x + 4, y + w / 2)); out.append(_d.T(x, y, a[2], 'middle', z, rot=-90))   # a word along the y-axis
        else: raise ValueError(f'drawing command {k}')
    x0, y0, x1, y1 = min(p[0] for p in box) - 12, min(p[1] for p in box) - 10, max(p[0] for p in box) + 12, max(p[1] for p in box) + 10
    return ('svg', round(x1 - x0), round(y1 - y0), [f'<g transform="translate({-x0:.1f} {-y0:.1f})">', *out, '</g>'])


def svg_text(d):
    with tempfile.TemporaryDirectory() as t: _d.svg('x', d[1], d[2], d[3], t); return open(t + '/v2-x.svg', encoding='utf-8').read()


class Part(_f.Question):
    def strand(s): return s.k['area']

    def expr(s, m, prompt, ex, vars='', lhs='', must=(), L=2, why='', slip='', ok=(), bad=()):
        """an answer in algebra: every equal form is right (must = patterns the typed form, without spaces, has to fit, e.g. '^n\\\\(' for a factorised one)"""
        sp = {'expr': ex, 'vars': vars or ''.join(sorted(set(re.findall('[a-z]', ex)))), **({'lhs': lhs} if lhs else {}), **({'must': list(must)} if must else {})}
        return s.add(m, 'expr', prompt, [('spec', J(sp))], L, why or f'{m} mark for {ex}.', slip, ex, ok, (), bad)

    def pick(s, m, prompt, letter, thing='', others='', L=1, why='', slip='', ok=(), bad=()):
        """the answer is one label (A, B, C ...) of the question; thing = the word that may stand before it ('tray'); others = the other labels, 'BC'"""
        th = f'(?:{thing}|' if thing else '(?:'; rx = rf"/^\W*(?:{th}it is|it.?s|the|answer|number|letter)\W+)*{letter}\W*$/i"
        return s.add(m, 'short', prompt, [('accept', rx)], L, why or f'{m} mark for {letter}.', slip, f'{why} Answer: {letter}' if why else letter, (letter, letter.lower(), f'{thing} {letter}'.strip(), f'It is {letter}.', *ok), (), [x for o in others for x in (o, f'{thing} {o}'.strip())] + [f'{letter} or {others[:1] or "Z"}', *bad])

    def mcq(s, m, prompt, options, right, L=1, why='', slip=''):
        """choose one: the options as they are written, in this order; right = the text of the right one. For "Circle ..." and "Tick one ..." of the original"""
        o = [str(x) for x in options]
        if not 3 <= len(set(o)) == len(o) <= 6 or str(right) not in o: s.P.fail(s.n, 'mcq: 3 to 6 different options, one of them right')
        return s.add(m, 'mcq', prompt, [('opt', ('* ' if x == str(right) else '') + x) for x in o], L, why, slip, '')

    def tell(s, m, prompt, pts, verdict='', of='', L=3, model='', slip='', ok=(), half=(), bad=()):
        """say, but a point can be earned in several ways: pts = [(what it says, (group, group), (group,), ...)]. A group: 'a/b' words as in say; '§…' a pattern; '!' in front: must not be there"""
        def look(x):
            w = x.lstrip('!'); r = f'(?:{w[1:]})' if w[0] == '§' else _f.alts(w)
            if x[0] == '!' and re.search(r'(?:^|/)not(?:/|$)', w): r = r[:-1] + r'|n.?t\b|\bcannot\b)'   # "isn't", "can't" and "cannot", too
            return f'(?{"!" if x[0] == "!" else "="}[\\s\\S]*{r})'
        if len(ok) < 1 or len(bad) < 2: s.P.fail(s.n, 'tell: give 1 or more ok and 2 or more bad learner answers')
        g = _f.guard(verdict, of, ''); f = [('point', f'{t.replace(" = ", " is ")} = ^{g}(?:' + '|'.join(''.join(map(look, w)) for w in ways) + ')') for t, *ways in pts]
        return s.add(m, 'explain', prompt, f + [('need', min(m, len(pts)))], L, f'{m} mark(s): ' + '; '.join(p[0] for p in pts) + '.', slip, model or s.P.fail(s.n, 'tell: model missing'), (model, *ok), half, bad)

    def typed(s, *cases):   # more learner answers for the part before this line, also for gaps, tables, points and working: (answer, marks)
        s.P.cases += [(f'{s.n}{"abcdef"[len(s.parts) - 1]}', a, w) for a, w in cases]; return s

    def sol(s, d=None):   # a drawing for the mark scheme, shown only after the paper is handed in; it belongs to the part before this line. sol() = the drawing in the mark scheme of this question
        d = d or next(z['solutionFig'] for z in (s.k['key'], *s.k['key']['parts']) if z.get('solutionFig')); s.P.sols[f'{s.n}{"abcdef"[len(s.parts) - 1]}'] = svg_text(d if isinstance(d, tuple) else drawing(d)); return s


class CP(_f.Paper):
    def __init__(s, pid):
        c, sub, st, x = pid.split('-'); s.id = pid; s.stage = int(c[2:]); s.subject = {'mat': 'Mathematics', 'sci': 'Science'}[sub]; s.set = st.upper(); s.num = int(x[1:]); s.level = 'hard'
        s.qs, s.cases, s.errs, s.sols, s.used = [], [], [], {}, []; s.min, s.max = FRAME[s.subject, s.stage]; s.A, s.B = source(pid); s.v = {'V3': 'v3', 'V4': 'v4'}.get(s.A.get('version'), 'v1')   # name of the pictures: a browser keeps the old ones, so new questions need new names
        s.note = (f"You may {'use' if s.num == 2 else 'not use'} a calculator. Show your working: it can earn marks." if sub == 'mat' else 'You may use a calculator. Give units where a question asks for them.') + ' An original Camday paper in the format of the Cambridge Checkpoint test, written to be a little harder than the test.'

    def q(s, n, lead=None, pic='keep', alt='', area=None, swap=None):
        """question n of the set. lead: other words than the original (tables as | a | b | lines); pic: None (no picture), fig(...), draw(...), drawing([...]); area: only to change it;
        swap: {'A': 'P'} other labels in the drawing and the table (write the new letters in lead= yourself)"""
        x, y = s.A['items'][n - 1], s.B['items'][n - 1]; s.used.append(n); sw = swap or {}
        if sw: x = {**x, 'table': [[sw.get(c, c) for c in r] for r in x['table']] if x.get('table') else None, 'fig': [x['fig'][0]] + [[c[0], c[1], c[2], sw.get(c[3], c[3]), *c[4:]] if c[0] == 'T' else c for c in x['fig'][1:]] if x.get('fig') else None}
        if lead is None: lead = x['stem'].strip() + ''.join('\n| ' + ' | '.join(map(str, r)) + ' |' for r in x.get('table') or [])
        if pic == 'keep': pic = drawing(x['fig']) if x.get('fig') else None
        if not area and not x['topic']: s.fail(n, "only codes of enquiry: say where its story belongs, area='BIO', 'CHE', 'PHY' or 'ESS'"); area = 'BIO'
        q = Part(s, len(s.qs) + 1, lead, area=area or AREA[x['topic']], pic=pic, alt=alt, obj=x.get('codes', ''), src=x, key=y); s.qs.append(q)
        if pic and len(alt) < 15: s.fail(q.n, 'a picture needs an alt text')
        return q

    def save(s):
        med = os.path.join(ROOT, 'web/media/papers', s.id); os.makedirs(med, exist_ok=True); jobs, out = [], []
        for q in s.qs:
            img = ''
            if q.k['pic']:
                name = f'{s.v}-q{q.n}.svg'; img = f'img: {name} | {q.k["alt"]}\n'
                if isinstance(q.k['pic'], dict): jobs.append({'file': os.path.join(med, name), 'fig': q.k['pic']})
                else: open(os.path.join(med, name), 'w', encoding='utf-8').write(svg_text(q.k['pic']))
            got, want = sum(p['m'] for p in q.parts), sum(p['marks'] for p in q.k['src']['parts'])
            if got != want: s.fail(q.n, f'{got} marks, the original question has {want}')
            out.append(f'=== {q.n}\n' + (q.lead.strip() + '\n' if q.lead.strip() else '') + img + ''.join(p['txt'] for p in q.parts))
        if sorted(s.used) != list(range(1, len(s.A['items']) + 1)): s.fail(0, f'questions used {s.used}, the set has 1 to {len(s.A["items"])}')
        what = {'Mathematics': ('No calculator', 'Calculator')[s.num - 1], 'Science': ''}[s.subject]
        head = f'paper: {s.id}\nsubject: {s.subject}\nset: {s.set}\nlevel: hard\nstage: {s.stage}\nnumber: {s.num}\ntitle: Checkpoint {s.subject} · Stage {s.stage} · Set {s.set} · Paper {s.num}{" · " + what if what else ""}\nminutes: {s.min}\nnote: {s.note}\n\n'
        open(f'{DIR}/txt/{s.id}.paper.txt', 'w', encoding='utf-8').write(head + '\n'.join(out)); tmp = tempfile.mkdtemp(); atexit.register(shutil.rmtree, tmp, True); run = lambda *a: subprocess.run(a, capture_output=True, text=True, cwd=ROOT)
        if jobs: json.dump(jobs, open(tmp + '/j.json', 'w')); r = run('node', 'tools/pc_figs.mjs', tmp + '/j.json'); s.errs += r.stdout.split('\n')[:-1] + ([r.stderr[:300]] if r.stderr else [])
        T = {}; [T.setdefault(k, []).append([a, w]) for k, a, w in s.cases]; json.dump({'max': s.max, 'cases': T, 'sols': s.sols}, open(f'{DIR}/txt/{s.id}.extra.json', 'w'), ensure_ascii=False)
        r = run('node', 'tools/cp_build.mjs', s.id); print(r.stdout.strip()[-4500:] + r.stderr[-600:])
        for e in s.errs: print('ERROR', e)
        sys.exit(1 if s.errs or r.returncode else 0)


def sheet(ims, out, W=430):   # [(name, svg text)] -> one picture
    import cairosvg; from PIL import Image, ImageDraw
    P = []
    for n, t in ims:
        t = re.sub(r'<text[^>]*>', lambda m: re.sub(r'\sstroke(-width)?="[^"]*"', '', m[0]), t); w = int(re.search(r'viewBox="[-\d.]+ [-\d.]+ ([\d.]+)', t)[1].split('.')[0])
        i = Image.open(io.BytesIO(cairosvg.svg2png(bytestring=t.encode(), output_width=min(W, w)))).convert('RGB'); c = Image.new('RGB', (W, i.height + 18), '#ddd'); c.paste(i, (0, 18)); ImageDraw.Draw(c).text((4, 3), n, fill='#c00'); P.append(c)
    rows = [P[k:k + 3] for k in range(0, len(P), 3)]; Z = Image.new('RGB', (W * 3, sum(max(i.height for i in r) for r in rows) or 10), '#ddd'); y = 0
    for r in rows:
        for k, i in enumerate(r): Z.paste(i, (k * W, y))
        y += max(i.height for i in r)
    Z.save(out); print(out, len(P), 'pictures')


if __name__ == '__main__':
    for pid in sys.argv[2:]:
        if sys.argv[1] == 'look':
            t = open(f'{DIR}/txt/{pid}.paper.txt', encoding='utf-8').read(); X = json.load(open(f'{DIR}/txt/{pid}.extra.json'))['sols']
            sheet([(os.path.basename(f), open(f, encoding='utf-8').read()) for f in sorted(glob.glob(f'{ROOT}/web/media/papers/{pid}/v?-*.svg'), key=lambda f: (len(f), f)) if os.path.basename(f) in t] + [(f'mark scheme {k}', v) for k, v in X.items()], f'{DIR}/look/{pid}.png'); continue
        A, B = source(pid); ims = []; print(f'##### {pid} = {A["id"]} · {A["subject"]} · {A["name"]} · {A["duration_min"]} min · {A["marks"]} marks')
        for i, (x, y) in enumerate(zip(A['items'], B['items']), 1):
            print(f'\n=== {i} · {x["title"]} · {x["topic"]} · {x.get("codes", "")}{" · DRAWING" if x.get("fig") else ""}\n{x["stem"]}'); [print('| ' + ' | '.join(map(str, r)) + ' |') for r in x.get('table') or []]
            if x.get('fig'): ims.append((f'question {i}', svg_text(drawing(x['fig']))))
            for p, k in zip(x['parts'], y['parts']): print(f'  [{p["marks"]}] {p["question"]}\n     KEY {k["worked"]}')
            for z in [y, *y['parts']]:
                if z.get('solutionFig'): ims.append((f'mark scheme {i}', svg_text(drawing(z['solutionFig'])))); print('     DRAWING IN THE MARK SCHEME')
        if ims: sheet(ims, f'{DIR}/look/{pid}-src.png')
