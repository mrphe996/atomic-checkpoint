// The numbers and the tasters of the home page (web/content/stats.json, home-try.json) are what tools/build_stats.py reads from the published content.
// The page once said 40,013 practice questions: it counted a pool that Stages 1-5 never show, and left the reading rounds of English 6-9 out (HOME-COUNT-01, 28 Dec 2026).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { createHash } from 'node:crypto'; import { execFileSync } from 'node:child_process'; import { createRequire } from 'node:module';
const ROOT = path.resolve(new URL('..', import.meta.url).pathname), C = path.join(ROOT, 'web/content'), load = f => JSON.parse(fs.readFileSync(path.join(C, f), 'utf8'));
const S = load('stats.json'), TRY = load('home-try.json'), ALL = [0, 10, 20].flatMap(k => [1, 2, 3, 4, 5, 6, 7, 8, 9].map(n => k + n));
test('the files are what the content makes', () => {
  const keep = ['stats.json', 'home-try.json', 'catalog.json', ...ALL.map(g => `stage${g}.json`)].map(f => [f, fs.readFileSync(path.join(C, f))]);
  try { execFileSync('python3', ['tools/build_stats.py'], { cwd: ROOT }); for (const [f, b] of keep) assert.ok(fs.readFileSync(path.join(C, f)).equals(b), `${f} is not in step with the content: run python3 tools/build_stats.py`); }
  finally { keep.forEach(([f, b]) => fs.writeFileSync(path.join(C, f), b)); }
});
test('27 courses, and the totals are their sums', () => {
  assert.deepEqual(Object.keys(S.courses).map(Number).sort((a, b) => a - b), ALL);
  for (const k of ['units', 'lessons', 'films', 'sec', 'stops', 'questions', 'tests', 'eou', 'xp', 'words', 'books', 'pc', 'cp']) assert.equal(ALL.reduce((a, g) => a + S.courses[g][k], 0), S.total[k], k);
  for (const g of ALL) assert.equal(S.courses[g].cp > 0, g % 10 === 6 || g % 10 === 9, `Checkpoint papers are for Stage 6 and Stage 9 only: ${g}`);
});
test('practice questions: what counts (qs) and what is optional (xq) in the course index are together what the practice rooms show', () => {
  const PL = createRequire(import.meta.url)('../shared/practice-levels.js');
  for (const g of ALL) { const U = load(`stage${g}.json`).units; assert.equal(U.reduce((a, u) => a + u.qs + (u.xq || 0), 0), S.courses[g].questions, `course ${g}`);
    for (const u of U) { const ids = load(u.id + '.json').sections.flatMap(s => ['req', 'prac', 'adv', 'ext', ...(g % 10 <= 5 ? [] : ['more'])].flatMap(k => (s[k] || []).map(q => q.id)));
      assert.equal(u.qs, ids.filter(PL.counts).length, `${u.id}: the 70 % is counted from qs (MOVE-ON-02)`); assert.equal(!!u.xq, g > 20 && (g <= 22 || g >= 26), u.id); } }
});
// the letters to parents, the certificate and the 70 % of the Unit Tests read the list of units on the server; English 6-9 had six old units there after the courses had grown to nine (UNITS-ON-SERVER-01)
test('the server lists the units that the courses have, with their names', () => {
  const dir = path.join(ROOT, 'supabase/migrations'), have = {}, row = /\((\d+), '(stage\d+-unit\d+)', '((?:[^']|'')*)'(?:, array|\))/g, same = t => t.toLowerCase().replace(/\s+/g, ' ');
  for (const f of ['../seed.sql', ...fs.readdirSync(dir).sort()]) for (const part of fs.readFileSync(path.join(dir, f), 'utf8').split(/insert into public\.stage_units/).slice(1)) for (const m of part.slice(0, part.search(/on conflict|;\s*\n(?! *\()/)).matchAll(row)) have[m[2]] = m[3].replaceAll("''", "'");
  const want = Object.fromEntries(ALL.flatMap(g => load(`stage${g}.json`).units.map(u => [u.id, u.t])));
  assert.deepEqual(Object.keys(want).filter(u => have[u] == null), [], 'units the server does not know');
  assert.deepEqual(Object.keys(have).filter(u => !(u in want)), [], 'units that no course has');
  assert.deepEqual(Object.entries(have).filter(([u, t]) => same(t) !== same(want[u])).map(([u, t]) => `${u}: "${t}" is "${want[u]}"`), [], 'names');
});
// "Your course" said 150 % after the nine units of an English course and 200 % after the sixteen of Mathematics 1: the numbers in the page were older than the courses (PROGRESS-150-01, 1 Jan 2027)
test('the progress of a course is counted from the units that it has', () => {
  const [, n, rule] = fs.readFileSync(path.join(ROOT, 'web/app.js'), 'utf8').match(/const STAGE_N = (\{[^}]*\}), unitsOf = g => ([^;]+);/), unitsOf = new Function('STAGE_N', 'g', `return ${rule}`).bind(null, new Function(`return ${n}`)());
  for (const g of ALL) assert.equal(unitsOf(g), load(`stage${g}.json`).units.length, `course ${g}`);
});
test('numbers that stand as words in the page and in its translations', () => {
  const page = fs.readFileSync(path.join(ROOT, 'web/home.js'), 'utf8'), src = fs.readFileSync(path.join(ROOT, 'web/games.js'), 'utf8'), at = src.indexOf('const GAMES = ['), games = src.slice(at, src.indexOf('];', at)).match(/\bid: '/g).length;
  assert.equal(games, 5, 'web/home.js says "Five games": change the word there and in tools/i18n/app_home.py'); assert.equal((page.match(/\bFive games\b/g) || []).length, 1);
  // every other number of the page is read from stats.json, so it cannot grow old in a sentence
  assert.deepEqual([...page.matchAll(/'[^'\n]*\b(\d[\d,]*) (courses|lessons|films|questions|Unit Tests|papers|experiments|models|words|games)\b[^'\n]*'/g)].map(m => m[0]), []);
});
test('the tasters are practice questions of Unit 3, never a question of a test', () => {
  for (const g of ALL) { const d = load(`stage${g}-unit03.json`), pool = new Set(d.sections.flatMap(s => ['req', 'prac', 'adv', 'grq'].flatMap(k => (s[k] || []).map(q => q.id)))), t = TRY[g], qs = [...(t.q || []), ...(t.tap || [])];
    assert.ok(g % 10 <= 2 ? t.tap.length === 6 : t.q.length === 3, `course ${g}`); qs.forEach(q => assert.ok(pool.has(q.id), `${g} ${q.id}`));
    assert.equal(S.courses[g].u3.l[0][0], '3.1'); if (g > 20) { assert.equal(t.say.length, 6); t.say.forEach(x => assert.ok(fs.existsSync(path.join(ROOT, 'web', x.audio)), x.audio)); } }
});
// 28 Dec 2026, testers of the home page: questions without a hint, "Use the same graph", a pencil that is not drawn, no words of the unit in Mathematics 3-5, "Type two words" for a learner who speaks (TASTER-ALONE-01, HOME-WORDS-01, SAY-OR-TYPE-01)
test('the tasters stand alone and help after a wrong answer', () => {
  const art = new Set(JSON.parse(fs.readFileSync(path.join(ROOT, 'web/library/catalog.json'), 'utf8')).assets.map(a => a.id));
  for (const g of ALL) { const t = TRY[g], who = `course ${g}`; assert.ok(fs.existsSync(path.join(ROOT, 'web', S.courses[g].u3.f.poster)), who);
    if (t.q) { assert.equal(new Set(t.q.map(q => q.type)).size, g === 8 ? 1 : 3, who); assert.equal(t.q[0].diff, 'M', who); }
    for (const q of t.q || []) { assert.ok(q.hint && q.reason && q.hint !== q.reason, q.id); assert.ok(q.prompt.split(/\s+/).length > 4 && !/same (graph|table|picture|text)|(from|in) the lesson/.test(q.prompt), `${q.id}: ${q.prompt}`); }
    if (g < 20) for (const q of t.tap || []) assert.ok((q.fig || q.pic || q.options.every(o => o.e)) && q.options.every(o => o.ok || o.fb && o.fb !== q.reason), q.id);
    if (t.words) { assert.ok(t.words.length >= 8 && new Set(t.words.map(w => w.w)).size === t.words.length, `${who}: ${t.words.length} words`); for (const w of t.words) assert.ok(w.def && w.emoji && (w.emoji[0] !== '@' || art.has('art/' + w.emoji.slice(1))), `${who} ${w.w} ${w.emoji}`); }
    for (const x of t.say || []) assert.ok(!/\btyp/i.test(x.ask || ''), x.ask); }
});
test('no film shows the still of another film (STILL-OTHER-01: two lessons of English 4 had the first picture of the films that they replaced)', () => {
  const seen = {}, dir = path.join(ROOT, 'web/media/mv'), all = fs.readdirSync(dir).filter(d => fs.statSync(path.join(dir, d)).isDirectory()).flatMap(d => fs.readdirSync(path.join(dir, d)).filter(f => f.endsWith('_poster.jpg')).map(f => d + '/' + f)); assert.ok(all.length >= S.total.films, `${all.length} stills`);
  for (const f of all) { const k = createHash('sha1').update(fs.readFileSync(path.join(dir, f))).digest('hex'); assert.ok(!seen[k], `${f} is the same picture as ${seen[k]}`); seen[k] = f; }
});
