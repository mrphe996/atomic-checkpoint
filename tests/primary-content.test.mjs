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
    assert.equal(sub.flatMap(x => x.sections).flatMap(questions).length, stats[code].questions);
  }
});
test('optional practice, tap visuals, worksheet selection and wrong-answer checks', () => {
  let taps = 0, sheets = 0, quick = 0;
  for (const {stage, s} of lessons) {
    const fresh = s.prac.filter(q => q.origin === 'CREATE_NEW' && q.id.endsWith('n01'));
    assert.equal(fresh.length, 1, stage + ' ' + s.id);
    const checks = s.prac.filter(q => q.origin === 'CREATE_NEW' && /n0[23]$/.test(q.id));
    if (stage >= 13) assert.ok(checks.length && questions(s).length >= 27);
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
