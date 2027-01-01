"""Sign-up steps shared by the browser tests. AGE(stage): the usual age of a Stage; learner(): who fills it in, then the learner; account(): the parent (or the learner of 16) with e-mail, password and the code of the preview (123456);
sign_up(): both, from the first step to the Stages; permissions(): the boxes needed to learn, then the choices, or the one question of a child who fills it in alone; child_yes(): the child's own answer on the first visit;
start_quiz(), run_quiz(), percent(): the placement quiz, its questions answered right or wrong by their own marks; ask(): which questions it takes; leave(): out of it."""
import datetime
Y = datetime.date.today().year
AGE = lambda stage: stage + (5 if datetime.date.today().month < 8 else 4)   # reached during this calendar year; the school year begins in August
def learner(pg, name, age, who='self', school=None):   # the page chooses the usual school year by itself
    pg.wait_for_selector('#whoParent'); pg.click('#whoSelf' if who == 'self' else '#whoParent')
    pg.fill('#suChild', name); pg.select_option('#suYear', str(Y - age))
    if age == 16: pg.select_option('#su16', 'yes' if who == 'self' else 'no')
    if school: pg.fill('#suSchool', school)
    pg.click('#suNext2'); pg.wait_for_selector('#suEmail')
def account(pg, email, parent='Trần Thị Mai'):   # the parent is asked only under 16
    if pg.query_selector('#suName'): pg.fill('#suName', parent)
    pg.fill('#suEmail', email); pg.fill('#suPw', 'password123'); pg.click('#suNext1')
    pg.wait_for_selector('#suCode'); pg.fill('#suCode', '123456'); pg.click('#suCodeOk'); pg.wait_for_selector('.su-stage,#suTaken')
def sign_up(pg, name, email, age=AGE(7), who='self', school=None): learner(pg, name, age, who, school); account(pg, email)
def permissions(pg, *extra):
    pg.wait_for_selector('#suNext4')
    if not pg.query_selector('#suTerms'): pg.click('#suNext4'); pg.wait_for_selector('.su-plan'); return
    for i in ('#suGuardian', '#suTerms', '#suData'):
        if pg.query_selector(i): pg.check(i)
    pg.click('#suNext4'); pg.wait_for_selector('#suNext5')
    for k in extra: pg.check('#suOpt-' + k)
    pg.click('#suNext5'); pg.wait_for_selector('.su-plan')
def child_yes(pg):
    pg.wait_for_selector('#childYes'); pg.click('#childYes'); pg.wait_for_selector('#childGate', state='detached')
LOAD = r"""async k => { const idx = await (await fetch(`content/stage${k}.json`)).json(); window.__Q = {};
  await Promise.all(idx.units.filter(u => u.ready).map(async u => Object.values(StudyCore.quizSlots(await (await fetch(`content/${u.id}.json`)).json(), k > 20)).flat().forEach(q => { __Q[q.id] = q; })));
  if (!window.__aloud) StudyCore.quizRead = () => [];   // an English quiz ends with its questions here; the sentences that are read aloud after them have a test of their own (e2e_reading.py)
  if (!document.getElementById('quick')) document.head.insertAdjacentHTML('beforeend', '<style id="quick">.plbox.fresh .plbox-in{pointer-events:auto!important}</style>');   // the tests need not wait after every question; the checks of a double tap take this away
  if (!window.__draw) { __draw = QE.renderBody; QE.renderBody = (q, h, o) => { window.__say = o.onChange; return __draw(q, h, o); }; }
  const frac = v => { for (let d = 2; d < 10001; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) return `${n}/${d}`; } }, turn = l => l.slice(1).concat(l[0]);
  const typed = q => { const a = GradeCore.accuracy(q), v = a.dp != null ? q.answer.toFixed(a.dp) : a.sf != null ? String(+q.answer.toPrecision(a.sf)) : String(q.answer); return /fraction|simplest/.test(GradeCore.numForm(q)) && !Number.isInteger(q.answer) ? frac(q.answer) : v; };
  const kinds = { multi: (q, ok) => q.options.map((o, i) => i).sort((a, b) => (!!q.options[b].ok - !!q.options[a].ok) * (ok ? 1 : -1)).slice(0, q.options.filter(o => o.ok).length), num: (q, ok) => ({ v: ok ? typed(q) : '987654', u: q.unit }), scale: (q, ok) => ({ v: ok ? String(q.answer) : '987654', u: q.unit }), order: (q, ok) => (ok ? q.items.slice() : turn(q.items)),
    match: (q, ok) => { const r = q.pairs.map(p => p.r); return Object.fromEntries(q.pairs.map((p, i) => [p.l, (ok ? r : turn(r))[i]])); }, grid: (q, ok) => q.rows.map(r => (ok ? r.a.slice() : GradeCore.isTick(q) ? turn(r.a) : [turn(q.cols)[q.cols.indexOf(r.a[0])]])), expr: (q, ok) => (ok ? q.show || q.expr : '987654'), short: (q, ok) => (ok ? QE.answerText(q) : 'zzz'),
    cloze: (q, ok) => q.blanks.map(b => (ok ? b.find(a => a[0] !== '/') : 'zzz')), label: (q, ok) => (ok ? { ...q.spots } : Object.fromEntries(Object.keys(q.spots).map((k, i, l) => [k, q.spots[turn(l)[i]]]))),
    table: (q, ok) => Object.fromEntries(q.rows.map((r, i) => [i, Object.fromEntries(r.map((c, j) => [j, c && typeof c === 'object' ? (ok ? String(c.ans) : 'zzz') : null]).filter(x => x[1] !== null))])), graph: (q, ok) => ({ pts: (q.plot || q.pts).map(p => (ok ? p.slice() : [p[0], q.y.min - 1])), f: q.follow ? q.follow.options.findIndex(o => !!o.ok === ok) : null }) };
  window.__whole = (q, right) => kinds[q.type](q, right); window.__ans = right => { const h = document.querySelector('.pl-q'), q = __Q[h.dataset.qid], i = (q.options || []).findIndex(o => !!o.ok === right);
    if (q.type === 'mcq') h.querySelector(`.opt[data-i="${i}"],.opt[data-oi="${i}"]`).click(); else __say(kinds[q.type](q, right)); return q.id; }; }"""
def ask(pg, key=None):   # key, a function of the page: (question, its place, number of the unit) => a name; the quiz takes the first question of every name. Without a key it draws by itself again
    pg.evaluate("(() => { const d = window.__draw0 = window.__draw0 || StudyCore.quizDraw, key = " + (key or 'null') + """; StudyCore.quizDraw = !key ? d : async (packs, eng) => { const M = new Map();
      packs.forEach((p, u) => Object.entries(StudyCore.quizSlots(p, eng)).forEach(([k, l]) => l.forEach(q => { const n = key(q, k, u); if (n && !M.has(n) && ![...M.values()].some(x => x.q === q)) M.set(n, { u, k, q }); }))); return [...M.values()]; }; })()""")
def start_quiz(pg, k):
    pg.evaluate(LOAD, k); pg.click(f'[data-pl="{k}"]'); pg.wait_for_selector('#plNext', timeout=30000); return int(pg.inner_text('.plbox-n').split('/')[1])
def run_quiz(pg, k, right=lambda i: False):   # right(i): is question i to be answered right; None leaves it open
    n = start_quiz(pg, k)
    for i in range(n):
        r = right(i)
        if r is not None: pg.evaluate('r => __ans(r)', r)
        pg.click('#plNext')
    pg.wait_for_selector('#plScore,#plFew'); return n
def leave(pg):   # the X; with answers in it the quiz asks first
    pg.click('#plClose'); pg.wait_for_timeout(100)
    if pg.query_selector('.modal'): pg.click('.modal button:has-text("Leave the quiz")')
    pg.wait_for_selector('.plbox', state='detached')
percent = lambda pg: int(pg.inner_text('#plScore').split()[-1].strip('%'))
