"""Sign-up steps shared by the browser tests. account(): who signs up, name, e-mail, password and the code of the preview (123456);
permissions(): the boxes needed to learn, then the choices; child_yes(): the child's own answer on the first visit;
start_quiz(), run_quiz(), percent(): the placement quiz, its questions answered right or wrong by their own marks."""
def account(pg, name, email, who='self', password='password123'):
    pg.wait_for_selector('#whoParent'); pg.click('#whoSelf' if who == 'self' else '#whoParent')
    pg.fill('#suName', name); pg.fill('#suEmail', email); pg.fill('#suPw', password); pg.click('#suNext1')
    pg.wait_for_selector('#suCode'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('#suYear')
def permissions(pg, *extra):
    pg.wait_for_selector('#suTerms')
    for i in ('#suGuardian', '#suTerms', '#suData'):
        if pg.query_selector(i): pg.check(i)
    pg.click('#suNext4'); pg.wait_for_selector('#suNext5')
    for k in extra: pg.check('#suOpt-' + k)
    pg.click('#suNext5'); pg.wait_for_selector('.su-plan')
def child_yes(pg):
    pg.wait_for_selector('#childYes'); pg.click('#childYes'); pg.wait_for_selector('#childGate', state='detached')
LOAD = r"""async k => { const idx = await (await fetch(`content/stage${k}.json`)).json(); window.__Q = {};
  await Promise.all(idx.units.filter(u => u.ready).map(async u => Object.values(StudyCore.quizSlots(await (await fetch(`content/${u.id}.json`)).json(), k > 20)).flat().forEach(q => { __Q[q.id] = q; })));
  if (!window.__draw) { __draw = QE.renderBody; QE.renderBody = (q, h, o) => { window.__say = o.onChange; return __draw(q, h, o); }; }
  const frac = v => { for (let d = 2; d < 10001; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) return `${n}/${d}`; } }, turn = l => l.slice(1).concat(l[0]);
  const typed = q => { const a = GradeCore.accuracy(q), v = a.dp != null ? q.answer.toFixed(a.dp) : a.sf != null ? String(+q.answer.toPrecision(a.sf)) : String(q.answer); return /fraction|simplest/.test(GradeCore.numForm(q)) && !Number.isInteger(q.answer) ? frac(q.answer) : v; };
  const kinds = { multi: (q, ok) => q.options.map((o, i) => (!!o.ok === ok ? i : -1)).filter(i => i >= 0).slice(0, ok ? 9 : 1), num: (q, ok) => ({ v: ok ? typed(q) : '987654', u: q.unit }), scale: (q, ok) => ({ v: ok ? String(q.answer) : '987654', u: q.unit }), order: (q, ok) => (ok ? q.items.slice() : turn(q.items)),
    match: (q, ok) => { const r = q.pairs.map(p => p.r); return Object.fromEntries(q.pairs.map((p, i) => [p.l, (ok ? r : turn(r))[i]])); }, grid: (q, ok) => q.rows.map(r => (ok ? r.a.slice() : [[].concat(r.a)[0] === 0 ? 1 : 0])), expr: (q, ok) => (ok ? q.show || q.expr : '987654'), short: (q, ok) => (ok ? QE.answerText(q) : 'zzz'),
    cloze: (q, ok) => q.blanks.map(b => (ok ? b.find(a => a[0] !== '/') : 'zzz')), label: (q, ok) => (ok ? { ...q.spots } : Object.fromEntries(Object.keys(q.spots).map((k, i, l) => [k, q.spots[turn(l)[i]]]))),
    table: (q, ok) => Object.fromEntries(q.rows.map((r, i) => [i, Object.fromEntries(r.map((c, j) => [j, c && typeof c === 'object' ? (ok ? String(c.ans) : 'zzz') : null]).filter(x => x[1] !== null))])), graph: (q, ok) => ({ pts: ok ? (q.plot || q.pts).map(p => p.slice()) : [], f: q.follow ? q.follow.options.findIndex(o => !!o.ok === ok) : null }) };
  window.__ans = right => { const h = document.querySelector('.pl-q'), q = __Q[h.dataset.qid], i = (q.options || []).findIndex(o => !!o.ok === right);
    if (q.type === 'mcq') h.querySelector(`.opt[data-i="${i}"],.opt[data-oi="${i}"]`).click(); else __say(kinds[q.type](q, right)); return q.id; }; }"""
def start_quiz(pg, k):
    pg.evaluate(LOAD, k); pg.click(f'[data-pl="{k}"]'); pg.wait_for_selector('#plNext', timeout=30000); return int(pg.inner_text('.plbox-n').split('/')[1])
def run_quiz(pg, k, right=lambda i: False):   # right(i): is question i to be answered right; None leaves it open
    n = start_quiz(pg, k)
    for i in range(n):
        r = right(i)
        if r is not None: pg.evaluate('r => __ans(r)', r)
        pg.click('#plNext')
    pg.wait_for_selector('#plScore,#plFew'); return n
percent = lambda pg: int(pg.inner_text('#plScore').split()[-1].strip('%'))
