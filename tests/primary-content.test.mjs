// Run with node --test tests/primary-content.test.mjs (Maths and Science Stages 3–6).
import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
const PL = require('../shared/practice-levels.js'), grade = require('../shared/grade-core.js').grade;
const read = f => readFileSync(new URL('../web/' + f, import.meta.url), 'utf8');
const json = name => JSON.parse(read('content/' + name + '.json'));
const stages = [1, 2, 3, 4, 5, 6, 11, 12, 13, 14, 15, 16];
const stats = json('stats').courses;
const units = stages.flatMap(stage => json('stage' + stage).units.map(u => ({stage, u, ...json(u.id)})));
const lessons = units.flatMap(({stage,sections}) => sections.map(s => ({stage, s})));
const questions = s => PL.POOLS.flatMap(p => s[p] || []);
const app = read('app.js');
const sheet = new Function('PracticeLevels', 'Core', 's',
  app.slice(app.indexOf('  function wsQs('), app.indexOf('  function printQ(')) + '\nreturn wsQs(s).map(x => x.q);');
test('primary indexes, eight Core questions and unique IDs including reserve', () => {
  const ids = new Set();
  for (const {stage, u, sections} of units) {
    assert.equal(sections.flatMap(s => questions(stage % 10 <= 5 ? {...s,more:[]} : s)).length, u.qs, u.id);
    assert.equal(PL.applies(stage), false);
    for (const s of sections) {
      assert.equal(s.req.length, 8, u.id + ' ' + s.id);
      for (const q of questions(s).concat(s.reserve || [])) {
        assert.ok(q.id && !ids.has(q.id), q.id);
        ids.add(q.id);
      }
      for (const q of s.reserve || []) assert.ok(['prac', 'adv', 'more'].includes(q.pool), q.id);
    }
  }
  for (const code of stages) {
    const sub = units.filter(x => x.stage === code);
    assert.equal(sub.length, stats[code].units);
    assert.equal(sub.flatMap(x => x.sections).length, stats[code].lessons);
    assert.equal(sub.flatMap(x => x.sections).flatMap(s => questions(code % 10 <= 5 ? {...s, more: []} : s)).length, stats[code].questions);   // the page of a lesson leaves `more` out in Stages 1-5 (HOME-COUNT-01)
  }
});
test('optional practice, tap visuals, worksheet selection and wrong-answer checks', () => {
  let taps = 0, sheets = 0, quick = 0;
  for (const {stage, s} of lessons) {
    const fresh = s.prac.filter(q => q.origin === 'CREATE_NEW' && q.id.endsWith('n01'));
    assert.equal(fresh.length, 1, stage + ' ' + s.id);
    const checks = s.prac.filter(q => q.origin === 'CREATE_NEW' && /n0[23]$/.test(q.id));
    if (stage >= 13) assert.ok(checks.length && questions(s).length >= 27);
    if (stage % 10 < 3) for (const q of questions(s)) { const l = (q.options || []).map(o => o.t);
      assert.ok(!l.every(t => /^[A-Z]$/.test(t)) || l.join() === l.slice().sort().join(), `${q.id}: ${l} stand in another order than in the picture`);   // LETTER-ORDER-01
      if (/ends at the arrow/.test(q.prompt)) assert.ok(q.fig.thing, q.id + ': the thing that is measured is not drawn'); }   // THING-DRAWN-01
    for (const q of fresh.concat(checks)) {
      assert.ok(s.objs.includes(q.obj) && q.reason, q.id);
      if (stage % 10 < 3) {
        assert.equal(q.tap.part, 'look');
        assert.equal(q.tap.show, q.prompt);
        assert.equal(q.type, 'mcq');
        assert.ok(q.fig || q.pic || q.options.every(x => x.e), q.id);
        taps++;
      } else {
        const printed = sheet(PL, {STAGE: stage}, s);
        assert.equal(printed.filter(p => p.id === q.id).length, 1, q.id);
        assert.ok(printed.every(p => !p.audio && p.type !== 'say'), q.id);
        assert.equal(new Set(printed.map(p => p.id)).size, printed.length);
        if (q === fresh[0]) sheets++; else quick++;
      }
      if (q.type === 'mcq') assert.equal(q.options.filter(o => o.ok).length, 1, q.id);
      const wrong = { mcq: () => q.options.findIndex(o => !o.ok), multi: () => [],
        num: () => ({v:'99999999',u:q.unit}), steps: () => ({v:'99999999',w:[]}),
        short: () => 'xxx', explain: () => 'xxx', order: () => q.items.slice().reverse(),
        match: () => ({}), grid: () => q.rows.map(() => []) };
      assert.ok(!grade(q, wrong[q.type]()).ok, q.id);
    }
  }
  assert.deepEqual([taps,sheets,quick], [110,256,160]);
});
test('every graph data point corresponds to a selectable grid position', () => {
  const graphs = lessons.flatMap(({s}) => questions(s)).filter(q => q.type === 'graph');
  assert.equal(graphs.length, 29);
  for (const q of graphs) {
    assert.deepEqual(q.table_rows.map(r => r.map(Number)), q.plot || q.pts, q.id);
    for (const [index,axis] of [q.x, q.y].entries()) {
      const n = (axis.max - axis.min) / axis.step;
      assert.ok(Number.isInteger(n) && n > 0, q.id);
      if (index && 250/n < 18) assert.ok(q.fineGrid, q.id);
      const ticks = Array.from({length:n+1}, (_,i) => +(axis.min+i*axis.step).toFixed(6));
      for (const row of q.table_rows) assert.ok(ticks.includes(+row[index]), q.id);
    }
  }
});
test('both public test forms have no embedded answer keys or option feedback', () => {
  for (const {tests} of units) for (const form of ['A','B']) {
    assert.ok(tests[form].length);
    for (const q of tests[form]) {
      assert.ok(['answer','model','rubric','accept','reason','plot'].every(k => !(k in q)),q.id);
      assert.ok((q.options || []).every(o => typeof o === 'string' || !('ok' in o || 'fb' in o)),q.id);
    }
  }
});
test('author checks for Primary Maths and Science, excluding the server-only test keys', async () => {
  const {validate} = await import('../tools/build-content.mjs');
  // video-stop questions keep their old short wording (owner rule: stops are not reworded), so the "prompt missing" length rule is not applied to them
  for (const u of units) assert.deepEqual(validate({...u,tests:{}}).errs.filter(e => !/ stop \S+: prompt missing$/.test(e)), [], u.u.id);
  const sample = JSON.parse(JSON.stringify(units.find(x => x.stage === 16)));
  sample.tests = {};
  const s = sample.sections[0];
  for (const q of s.req) { delete q.fig; delete q.data; }
  s.prac = s.prac.filter(q => q.type !== 'explain');
  s.prac.find(q => q.type === 'steps').methods = [];
  const errors = validate(sample).errs.join(' ');
  for (const label of ['two diagrams','written explanation','method values']) assert.ok(errors.includes(label),errors);
});
test('a question about a lab\'s results shows the results table', () => {
  for (const {s} of lessons) for (const q of questions(s))
    if (q.type === 'mcq' && /^In the (lab )?“/.test(q.prompt)) assert.ok(q.data && q.data.rows.length, q.id);
});
test('a tally has as many marks as the number beside it (TALLY-COUNT-01, Maths 4 4.2: nine marks for 8)', () => {
  let n = 0;
  for (const stage of [11, 12, 13, 14, 15, 16, 17, 18, 19]) for (const u of json('stage' + stage).units) for (const [, tally, total] of JSON.stringify(json(u.id)).matchAll(/"([𝍸| ]*[𝍸|])","(\d+)"/gu)) {
    n++; assert.equal(5 * tally.split('𝍸').length - 5 + tally.split('|').length - 1, +total, `${u.id}: ${tally}`); }
  assert.ok(n > 60, `${n} tallies`); });
// 28 Dec 2026, readers of Unit 3: the learner must be able to answer from what stands there
test('Maths 3-9: a picture asks for the number the question asks for, 4.0 is as good as 4 in a list, "Spot the mistake" has lines to choose from', () => {
  const N = t => /^-?\d+(\.\d+)?$/.test(t = String(t ?? '').replace('−', '-').replace(/ /g, '')) ? +t : NaN, sum = a => a.reduce((x, y) => x + y, 0), eq = (a, b) => Math.abs(a - b) < 1e-9;
  let asks = 0, charts = 0, lists = 0, one = 0;
  for (const stage of [13, 14, 15, 16, 17, 18, 19]) for (const u of json('stage' + stage).units) for (const s of json(u.id).sections) {
    for (const b of s.lesson || []) if (b.k === 'error' && b.lines && b.lines.length < 2) { one++; assert.ok(!u.id.endsWith('-unit03') && s.id !== '1.1', b.id + ': one line only'); }   // SPOT-LINE-01
    for (const q of questions(s)) {
      if (Array.isArray(q.model) && q.model.some(l => !/[.!?]\s*$/.test(l)) && q.model.length > 1) assert.notEqual(q.reason, q.model.join(' '), q.id + ': the lines of the solution run into each other');   // LINES-RUN-01
      const list = q.type === 'short' ? String(q.accept[0]).split(', ') : [], F = q.fig || {};
      if (list.length > 2 && list.every(x => /^-?\d+(\.\d+)?$/.test(x)) && list.some(x => x.includes('.')) && !list.every(x => x.includes('.'))) {   // LIST-ZERO-01
        lists++; assert.ok(grade(q, list.map(x => x.includes('.') ? x : x + '.0').join(', ')).ok, q.id); }
      if (F.kind === 'pvchart') {   // PV-CHART-02: the chart shows a number of the question, the arrow goes where its words say
        const v = '0' + F.rows[0].join('').replace(/\.$/, ''), in_q = (q.prompt.replace(/(\d) (?=\d)/g, '$1').match(/\d+(\.\d+)?/g) || []), w = ((F.move || {}).text || '').match(/\bleft\b|\bright\b|\bstay\b/);
        charts++; if (/[1-9]/.test(v)) assert.ok(in_q.some(x => +x === +v) || v.match(/[1-9]/g).every(x => in_q.includes(x)), `${q.id}: ${v} is not in the question`);
        if (w) assert.equal(F.move.dir || 'right', w[0] === 'stay' ? 'none' : w[0], q.id);
        const p = F.cols.indexOf('.'), a = String(q.answer).split('.');   // room for the answer
        if (q.type === 'num' && p > 0 && F.rows.length > 1 && !q.prompt.includes('☐')) assert.ok(a[0].length <= p && (a[1] || '').length < F.cols.length - p, `${q.id}: no column for a digit of the answer`); }
      if (F.kind === 'bars') for (const r of F.rows) {   // BAR-ASK-01
        const t = r.segs.map(x => String(x.t ?? '')), asked = t.filter(x => x === '?').length, known = sum(t.filter(x => x !== '?').map(N)), total = String(r.total ?? '');
        assert.ok(!(r.label === 'sequence' && t.at(-1) === '?' && t.at(-2) === ''), q.id + ': an empty box before the ?');
        if (total) assert.ok(asked < 2 || !t.includes('') || /shared into/.test(r.label), q.id + ': several ? for one answer');
        const v = q.type !== 'num' ? NaN : total === '?' && !asked ? known : asked && total ? (N(total) - known) / asked : NaN;
        if (!Number.isNaN(v)) { asks++; assert.ok(eq(v, q.answer), `${q.id}: the ? of the picture is ${v}`); } } } }
  assert.ok(asks > 350 && charts > 100 && lists > 3, [asks, charts, lists].join(' '));
  assert.ok(one <= 177, one + ' parts "Spot the mistake" with one line only: 177 on 28 Dec 2026, this number may only go down');
});
test('English: the examples of a grammar note are cut between two examples (EX-CUT-01, English 7 3.1: "put my coat on · put it on · do up the buttons" was one example)', () => {
  let n = 0;
  for (let stage = 21; stage < 30; stage++) for (const u of json('stage' + stage).units) for (const s of json(u.id).sections) for (const b of s.lesson || []) if (b.k === 'method') {
    const ex = b.p.filter(p => p.startsWith('Example: ')); n++; assert.ok(ex.length < 2 || !ex.some(p => p.includes(' · ')), `${u.id} ${s.id}`); }
  assert.ok(n > 450, String(n));
});
test('English 1 and 2: one answer fits a gap, no picture twice in a row of answers, the drawing has the meaning of the word (CHOICE-TWO-02, MEANING-01)', () => {
  const IRR = { saw: 'see', went: 'go', ate: 'eat', won: 'win', were: 'are' }, MEAN = { title: 'booktitle', actor: 'performance', crow: 'crowbird', sink: 'kitchensink', roots: 'root', women: 'women', kiwi: 'kiwibird' }; let gaps = 0, rows = 0, words = 0;
  for (const stage of [21, 22]) for (const u of json('stage' + stage).units) for (const s of json(u.id).sections) {
    if (stage === 22) for (const v of s.vocab || []) if (MEAN[v.w]) { words++; assert.equal(v.emoji, '@' + MEAN[v.w], `${u.id} ${v.w}`); }   // MEANING-01: @crow is a rooster that crows, @sink a boat that sinks
    for (const q of [...questions(s), ...(s.grq || [])]) {
      const o = q.options || [], right = (o.find(x => x.ok) || {}).t, who = ((q.tap || {}).show || '').match(/^(I|We|They|You|He|She|It|[A-Z][a-z]+) ___/);
      if (o.length > 1 && o.every(x => x.e)) { rows++; assert.equal(new Set(o.map(x => x.e)).size, o.length, q.id); }
      if (!who || !right) continue;   // "We ___ to the Moon" without a word for the time: travelled and travel are both right
      const many = /^(I|We|They|You)$/.test(who[1]), base = IRR[right] ? [IRR[right]] : right.endsWith('ed') ? [1, 2, 3].map(k => right.slice(0, -k)) : [], now = right === 'was' ? [who[1] === 'I' ? 'am' : 'is'] : many ? base : base.map(x => x + 's');
      gaps++; assert.ok(!o.some(x => now.includes(x.t)), `${q.id}: ${who[0]} takes ${right} and the present`); } }
  assert.ok(gaps > 60 && rows > 900 && words === 7, [gaps, rows, words].join(' '));
});
// 29 Dec 2026: the Unit Tests get the checks that yesterday's Practice got; what needs the key is asked on the server (tools/xfer/repair.ts, do=scan)
test('Unit Tests, all 27 courses: no option twice, P Q R in the order of the picture, one ? for one answer, the number of the question in its place value chart (UT-PICTURES-01)', () => {
  const off = []; let n = 0, bars = 0, charts = 0;
  for (const stage of [1, 2, 3, 4, 5, 6, 7, 8, 9].flatMap(g => [g, 10 + g, 20 + g])) for (const u of json('stage' + stage).units) for (const P of Object.values(json(u.id).tests || {})) for (const q of Array.isArray(P) ? P : []) {
    n++; const F = q.fig || {}, o = q.options || [], t = o.map(x => String(x.t ?? '').trim()), bad = what => off.push(`${q.id}: ${what}`);
    if (o.length && t.every(Boolean) && new Set(t).size < t.length) bad('the same option twice');
    if (o.length > 1 && o.every(x => x.e) && new Set(o.map(x => x.e)).size < o.length) bad('the same picture twice');
    if (o.length > 1 && t.every(x => /^[A-Z]$/.test(x)) && t.join() !== t.slice().sort().join()) bad('letters in another order than in the picture');
    if (/ends at the arrow/.test(q.prompt) && !F.thing) bad('the thing that is measured is not drawn');
    if (/\b[Aa] (isosceles|equilateral|octagon|obtuse|acute|angle|hour|even|odd|eight|eleven)\b|\b1 (tens|ones|hundreds|squares|children|people|cubes|counters)\b/.test(q.prompt)) bad('a octagon, 1 squares');
    if (F.kind === 'pvchart') { charts++; const row = F.rows[0], v = '0' + row.join('').replace(/\.$/, ''), said = q.prompt.replace(/(\d) (?=\d)/g, '$1').match(/\d+(\.\d+)?/g) || [], w = ((F.move || {}).text || '').match(/\bleft\b|\bright\b|\bstay\b/);
      // said in parts ("14 tens" is one cell), with its missing digit ("6☐15"), or in the chart only
      if (said.length && /[1-9]/.test(v) && !said.some(x => +x === +v || x.startsWith(v.replace(/^0(?=\d)/, ''))) && !row.filter(c => /[1-9]/.test(c)).every(c => said.includes(String(c))) && !q.prompt.includes(row.join('').replace('?', '☐'))) bad(`${v} is not in the question`); if (w && (F.move.dir || 'right') !== (w[0] === 'stay' ? 'none' : w[0])) bad('the arrow goes against its words'); }
    if (F.kind === 'bars') for (const r of F.rows) { bars++; const s = r.segs.map(x => String(x.t ?? '')), asked = s.filter(x => x === '?').length;
      if (r.label === 'sequence' && s.at(-1) === '?' && s.at(-2) === '') bad('an empty box before the ?'); if (String(r.total ?? '') && asked > 1 && s.includes('') && !/shared into/.test(r.label)) bad('several ? for one answer'); } }
  assert.ok(n > 14000 && bars > 700 && charts > 60, [n, bars, charts].join(' ')); assert.deepEqual(off, []);
});
