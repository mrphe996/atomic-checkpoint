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
  assert.match(app, /const wrongList = \(\) => allQs\(true\)/); assert.match(app, /const qs = allQs\(true\)\.filter\(q => q\.obj === o\)/);
  assert.match(app, /const allQs = past => [^\n]*past \? s\.reserve/);
  assert.match(core, /s\.req\.concat\(s\.prac, s\.adv, \(s\.reserve \|\| \[\]\)\.filter/, 'XP keeps counting a question moved to reserve');
});
