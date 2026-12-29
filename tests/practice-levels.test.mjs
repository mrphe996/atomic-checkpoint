// Practice levels: the JS rule equals tools/align_inventory.py on every live question of the six courses, the Practice list
// holds every non-reserve question once in E → M → H → C order, and the worksheet is built from the same list.
// Run: node --test tests/practice-levels.test.mjs
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
const ROOT = new URL('..', import.meta.url).pathname, PL = createRequire(import.meta.url)('../shared/practice-levels.js');
const files = fs.readdirSync(ROOT + 'web/content').filter(f => /^stage(7|8|9|17|18|19)-unit\d+\.json$/.test(f)).sort();
const units = files.map(f => JSON.parse(fs.readFileSync(ROOT + 'web/content/' + f, 'utf8')));

test('level rule matches the Python first pass on every question', () => {
  const py = spawnSync('python3', ['-c', `
import sys, json, glob; sys.path.insert(0, 'tools'); from align_inventory import first_level, POOLS
out = {}
for f in sorted(glob.glob('web/content/stage*-unit*.json')):
    if not any(f'/stage{c}-unit' in f for c in (7, 8, 9, 17, 18, 19)): continue
    for s in json.load(open(f))['sections']:
        for p in POOLS:
            for q in s.get(p) or []: out[f + '|' + q['id']] = first_level(q, p)[0]
print(json.dumps(out))`], { cwd: ROOT, encoding: 'utf8', maxBuffer: 64 << 20 });
  assert.equal(py.status, 0, py.stderr);
  const want = JSON.parse(py.stdout); let n = 0;
  units.forEach((U, k) => U.sections.forEach(s => PL.practiceList(s).forEach(x => { n++; assert.equal(x.lvl, want[`web/content/${files[k]}|${x.q.id}`], x.q.id); })));
  assert.equal(n, Object.keys(want).length);
});

test('Practice list: all pools once, level order, no reserve', () => {
  units.forEach(U => U.sections.forEach(s => {
    const L = PL.practiceList(s), ids = L.map(x => x.q.id);
    const all = PL.POOLS.flatMap(p => (s[p] || []).map(q => q.id));
    assert.deepEqual([...ids].sort(), [...all].sort(), s.id);
    assert.ok(!(s.reserve || []).some(q => ids.includes(q.id)), s.id + ' shows a reserve question');
    const rank = L.map(x => PL.LEVELS.indexOf(x.lvl)); assert.deepEqual(rank, [...rank].sort((a, b) => a - b), s.id);
    const b = PL.byLevel(s); assert.deepEqual(PL.LEVELS.flatMap(l => b[l].map(q => q.id)), ids);
  }));
});

test('rule edges and author levels', () => {
  assert.equal(PL.levelOf({ diff: 'M', type: 'num', prompt: 'Find 3 + 4.' }, 'req'), 'E');
  assert.equal(PL.levelOf({ diff: 'VH', type: 'explain', prompt: 'x' }, 'adv'), 'C');
  assert.equal(PL.levelOf({ lvl: 'M', diff: 'VH' }, 'adv'), 'M');
  assert.equal(PL.levelOf({ type: 'mcq', prompt: 'x'.repeat(110) }, 'prac'), 'M');
  const s = { req: [{ id: 'r', type: 'explain' }], prac: [{ id: 'p', type: 'num', prompt: '1+1' }], reserve: [{ id: 'z', type: 'num', prompt: '2' }] };
  assert.deepEqual(PL.practiceList(s).map(x => x.q.id), ['p', 'r']);
  assert.ok(PL.applies(17) && !PL.applies(27) && !PL.applies(1));
});

test('room and worksheet take their questions from the one Practice list', () => {
  const app = fs.readFileSync(ROOT + 'web/app.js', 'utf8');
  const fn = name => app.slice(app.indexOf(`function ${name}(`), app.indexOf('\n  }\n', app.indexOf(`function ${name}(`)));
  for (const f of ['worksheetPages', 'wsAnswers']) assert.match(fn(f), /wsQs\(s, /, f + ' must use wsQs');
  assert.match(fn('wsQs'), /PracticeLevels\.practiceList\(s\)/);
  assert.match(fn('viewFocusPractice'), /PracticeLevels\.byLevel\(s\)/);
});

test('reserve: never in Practice or the worksheet, always found by id, keeps its counts', () => {
  let n = 0; const noPool = [];
  units.forEach((U, k) => U.sections.forEach(s => (s.reserve || []).forEach(q => { n++;
    assert.ok(!PL.practiceList(s).some(x => x.q.id === q.id), q.id + ' is shown in Practice');
    if (!['prac', 'adv', 'more'].includes(q.pool)) noPool.push(files[k] + ':' + q.id); })));
  assert.ok(n > 0, 'no reserve question in the live units to check');
  // the old pool decides XP and the gap/target pickers; never req, because lesson completion counts req
  assert.deepEqual(noPool, [], `${noPool.length} reserve questions do not record pool prac/adv/more: ${noPool.slice(0, 5).join(', ')}…`);
  const app = fs.readFileSync(ROOT + 'web/app.js', 'utf8'), core = fs.readFileSync(ROOT + 'web/core.js', 'utf8');
  assert.match(app, /function findQ\(id\) \{[^\n]*s\.reserve/, 'findQ (results, review lists) must search reserve');
  assert.match(app, /const qIn = [^\n]*s\.reserve/, 'qIn (review cards) must search reserve');
  assert.match(app, /const wrongList = [^\n]*\n\s*return allQs\(true\)/); assert.match(app, /const qs = allQs\(true\)\.filter\(q => q\.obj === o\)/);
  assert.match(app, /const allQs = past => [^\n]*past \? s\.reserve/);
  assert.match(core, /s\.req\.concat\(s\.prac, s\.adv, \(s\.reserve \|\| \[\]\)\.filter/, 'XP keeps counting a question moved to reserve');
});

test('progress: required = Core (req), the rest optional, every pool counted once', () => {
  const s = { req: [{ id: 'r1' }, { id: 'r2' }], prac: [{ id: 'p1' }], adv: [{ id: 'a1' }], ext: [{ id: 'x1' }], reserve: [{ id: 'z1' }] };
  const p = PL.progress(s, { r1: { done: true, ok: true, tries: 1 }, p1: { tries: 1 }, a1: { done: true, ok: false }, z1: { done: true, ok: true } });
  assert.deepEqual([p.total, p.done, p.attempted, p.correct, p.required, p.requiredDone, p.optional, p.complete, p.mastery], [5, 2, 3, 1, 2, 1, 3, false, 20]);
  assert.deepEqual(p.requiredLeft.map(q => q.id), ['r2']);
  assert.equal(Object.values(p.levels).reduce((a, l) => a + l.n, 0), 5);
  assert.ok(PL.progress(s, { r1: { done: true }, r2: { done: true } }).complete);
  units.forEach(U => U.sections.forEach(x => { const q = PL.progress(x, {}); assert.equal(q.total, PL.practiceList(x).length); assert.equal(q.required, x.req.length); }));
  assert.match(PL.rule(p), /^Complete the 2 required questions to finish this lesson · 5 practice questions in 4 levels$/);
});

// The 70 % that opens the next Stage (owner, 29 Dec 2026): Easy, Medium and Hard count; Reading, Extra and the grammar game are the optional parts of English.
// They were counted as done but stood in no total: 970 optional questions of English 9 and 50 others showed 70 %, and English filled up a Science course with nothing done (MOVE-ON-02)
test('what counts for the next Stage: every question on the practice pages, except the optional parts of English', () => {
  assert.deepEqual(['e9u01s1r01', 'e9u01s1p05', 'e9u01s1a02', 'e1u03s2w01', 'm6u03s1e04', 's8u03s1m06', 'p6u03s1p15'].map(PL.counts), [true, true, true, true, true, true, true]);
  assert.deepEqual(['e9u01s1m01', 'e9u01s1e08', 'e1u03s1g02'].map(PL.counts), [false, false, false]);
  for (const g of [21, 22, 23, 24, 25, 26, 27, 28, 29]) for (const f of fs.readdirSync(ROOT + 'web/content').filter(f => new RegExp(`^stage${g}-unit\\d+\\.json$`).test(f)))
    for (const s of JSON.parse(fs.readFileSync(ROOT + 'web/content/' + f, 'utf8')).sections) {
      for (const k of ['req', 'prac', 'adv', 'ext']) (s[k] || []).forEach(q => assert.ok(PL.counts(q.id), `${q.id} (${k}) counts`));
      const r = s.rd; [...(s.more || []), ...(s.grq || []), ...(r ? [r.first, ...r.close, ...r.lang, r.write] : [])].forEach(q => assert.ok(!PL.counts(q.id), `${q.id} is optional`)); }
});
test('done questions of a unit: only those that count, and never more than the unit has', () => {
  const items = ids => Object.fromEntries(ids.map(i => [i, { done: true }]));
  assert.equal(PL.countDone(items(['e9u01s1r01', 'e9u01s1p01', 'e9u01s1m01', 'e9u01s1e01']), 160), 2);
  assert.equal(PL.countDone({ ...items(['e9u01s1r01']), e9u01s1r02: { tries: 1 }, e9u01s1r03: null }, 160), 1, 'tried is not done');
  assert.equal(PL.countDone(items(['m9u01s1r01', 'm9u01s1r02', 'm9u01s1r03']), 2), 2, 'a question that has left the course cannot fill up another unit');
  assert.deepEqual([PL.countDone(undefined, 5), PL.countDone({}, 0)], [0, 0]);
  const s = { req: [{ id: 'e9u01s1r01', type: 'mcq', prompt: 'x' }], prac: [], adv: [], more: [{ id: 'e9u01s1m01', type: 'mcq', prompt: 'y' }] }, p = PL.progress(s, items(['e9u01s1m01']));
  assert.deepEqual([p.done, p.total], [0, 1], 'the ring of the unit counts the same questions');
});
