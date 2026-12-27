import test from 'node:test';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const S = createRequire(import.meta.url)('../shared/study-core.js');

const units = [1, 2, 3, 4].map(n => ({ unit: `stage7-unit0${n}`, n, t: 'U' + n }));
const it = (ok, tries) => ({ done: true, ok, tries });
const states = {
  'stage7-unit01': { items: { a: it(true, 1), b: it(true, 1), c: it(true, 1), d: it(false, 2), e: it(true, 2) } },   // 3/5 first try = 60
  'stage7-unit02': { items: { a: it(true, 1) } },                                                                       // too few: no score
  'stage7-unit03': { items: { a: it(false, 1) } },
  'stage8-unit01': { items: { z: it(false, 1) } },
};

test('strengths: Unit Test beats practice, weakest first, no data last', () => {
  const r = S.strengths(units, states, { 'stage7-unit03': 91 });
  assert.deepEqual(r.map(x => [x.n, x.score, x.band]), [[1, 60, 'ok'], [3, 91, 'strong'], [2, null, 'none'], [4, null, 'none']]);
  assert.equal(r[0].missed, 2);
  assert.deepEqual(S.targets(r).map(x => x.n), [1]);
  assert.deepEqual(S.targets([{ n: 9, score: 95 }, { n: 8, score: 85 }]).map(x => x.n), [9, 8]);   // all strong: still the lowest
});

test('cards: missed questions of this course and words still being learnt', () => {
  const k = S.cards(states, 7, [{ w: 'Cell', known: false }, { w: 'atom', known: true }]);
  assert.deepEqual(k.sort(), ['q|stage7-unit01|d', 'q|stage7-unit01|e', 'q|stage7-unit03|a', 'w|7|cell']);
  const r = S.cards(states, 7, [], { 'q|stage7-unit02|a': { b: 1, d: 0 }, 'q|stage7-unit01|d': { b: 2, d: 0 }, 'q|stage8-unit01|z': { b: 1, d: 0 } });
  assert.deepEqual(r.sort(), ['q|stage7-unit01|d', 'q|stage7-unit01|e', 'q|stage7-unit02|a', 'q|stage7-unit03|a']);   // a Target practice miss stays, no repeats
});

test('spaced repetition: right moves a box on, wrong goes back to box 1, learnt cards leave', () => {
  let c = S.grade(undefined, true, 100); assert.deepEqual(c, { b: 1, d: 101 });
  c = S.grade(c, true, 101); assert.deepEqual(c, { b: 2, d: 104 });
  assert.deepEqual(S.grade(c, false, 104), { b: 1, d: 105 });
  let x = { b: 5, d: 0 }; x = S.grade(x, true, 200); assert.equal(x.b, 6);
  const rev = { a: { b: 2, d: 104 }, b: x, c: { b: 1, d: 99 } };
  assert.deepEqual(S.dueToday(rev, ['a', 'b', 'c', 'new'], 103), ['c', 'new']);
  assert.equal(S.dueToday({}, Array.from({ length: 40 }, (_, i) => 'k' + i), 1).length, S.DAILY);
});

test('today list', () => {
  assert.deepEqual(S.today({ due: 0, reviewed: false, planUnit: null, target: false }), []);
  const t = S.today({ due: 4, planUnit: { n: 2 }, target: true, targetDone: true });
  assert.deepEqual(t.map(x => [x.k, x.done]), [['review', false], ['unit', false], ['target', true]]);
});

test('streak freezes: earned every 7th day, cover missed days only right after a streak', () => {
  const span = (from, n) => Array.from({ length: n }, (_, i) => S.addDay(from, i));
  let fz = S.freeze(span('2026-12-01', 7), {}, '2026-12-07'); assert.equal(fz.have, 1);
  assert.equal(S.freeze(span('2026-12-01', 7), fz, '2026-12-07').have, 1);                 // same day: earned once
  fz = S.freeze(span('2026-12-01', 7), fz, '2026-12-09');                                   // missed the 8th
  assert.deepEqual([fz.have, fz.used], [0, ['2026-12-08']]);
  assert.equal(S.run(new Set([...span('2026-12-01', 7), ...fz.used]), '2026-12-09'), 8);    // the streak lives on
  const two = S.freeze(span('2026-12-01', 7), { have: 1 }, '2026-12-10');                   // two days missed, one freeze
  assert.deepEqual([two.have, two.used], [1, []]);
  assert.equal(S.freeze(span('2026-12-01', 14), { have: 2, e: '' }, '2026-12-14').have, 2);  // never more than 2
  const late = S.freeze(span('2026-12-01', 7), {}, '2026-12-08');                          // the dashboard opened on day 8, before studying
  assert.equal(late.have, 1, 'the 7th-day freeze is not lost');
  assert.equal(S.freeze(span('2026-12-01', 7), late, '2026-12-08').have, 1, 'and not given twice');
  const again = S.freeze(span('2026-12-01', 7).concat(span('2026-12-10', 7)), { have: 0, used: [], r: '2026-12-01', k: 1 }, '2026-12-16');
  assert.equal(again.have, 1, 'a new run earns again');
  assert.equal(S.freeze(span('2026-12-01', 8), { have: 1, used: [], e: '2026-12-07' }, '2026-12-08').have, 1, 'a record from the old release is not paid twice');
});

test('friend streak counts days both studied', () => {
  const me = ['2026-12-10', '2026-12-11', '2026-12-12', '2026-12-13'], fr = ['2026-12-11', '2026-12-12', '2026-12-13', '2026-12-14'];
  assert.equal(S.together(me, fr, '2026-12-14'), 3);
  assert.equal(S.together(me, ['2026-12-09'], '2026-12-14'), 0);
});

// "Watch this part again" (REWATCH-ZERO-01, Codex 25 Dec 2026): 2,684 of 4,014 questions sent the learner back to the first second of the film
import fs from 'node:fs';
const W = new URL('../web/content/', import.meta.url);
const films = fs.readdirSync(W).filter(f => /^stage\d+-unit\d+\.json$/.test(f)).flatMap(f => JSON.parse(fs.readFileSync(new URL(f, W))).sections.filter(s => s.lv).map(s => ({ f: f.slice(0, -5), id: s.id, lv: s.lv, stops: s.stops })));
test('the part to watch again starts where it is explained, ends at the question, and is never the whole film', () => {
  let n = 0; const bad = [];
  for (const { f, id, lv, stops } of films) { const first = Math.min(...stops.map(x => lv.times[x.id]));
    for (const x of stops) { const t = lv.times[x.id], [a, b] = S.filmPart(lv, x.id), say = w => bad.push(`${f} ${id} ${x.id} ${t}: ${a}-${b} ${w}`); n++;
      if (!(a < b && b <= t)) say('order'); else if (t > first && !(a > 0)) say('from 0'); else if (b - a < 8 && !(lv.rev || {})[x.id]) say('too short'); else if (b - a > 125) say('too long'); } }
  assert.equal(n, 5254); assert.deepEqual(bad.slice(0, 12), [], `${bad.length} of ${n}`);
});
test('English: the part to watch again says the right answer when the film said it (independent check of 25 Dec 2026: 363 of 543 questions of Stages 1-5 did not)', () => {
  const SMALL = /^(the|and|for|with|that|this|these|those|she|they|you|your|his|her|our|their|been|does|did|not|yes|from|than|then|because|very|can|will|would|there|here|what|which|who|when|where|why|how|has|have|had|one|two|but|about|into|out|down|all|some|more|most|are|was|were|its)$/;
  const key = t => new Set((String(t).toLowerCase().replace(/[’']/g, '').match(/[a-z]{3,}|\d+/g) || []).filter(w => !SMALL.test(w)).map(w => w.replace(/(ing|ed|es|s|ly)$/, ''))), late = []; let n = 0;
  for (const { f, id, lv, stops } of films) { if (!/^stage2/.test(f)) continue;
    for (const x of stops) { if (x.look || x.clip || !x.q.options) continue; const right = x.q.options.filter(o => o.ok).map(o => o.t).join(' '), [a, b] = S.filmPart(lv, x.id), said = (from, to) => lv.captions.filter(c => c[0] >= from - 0.35 && c[0] < to).map(c => key(c[1]));
      const ask = key(x.q.prompt), tap = /^Tap the picture/.test(x.q.prompt), need = [...key(right)].filter(w => tap || !ask.has(w)); if (!need.length) continue; n++;
      if (said(a, b).some(s => need.some(w => s.has(w)))) continue;   // the part has a word of the answer
      const near = said(0, a).filter(s => need.every(w => s.has(w)) && (tap || [...ask].filter(w => s.has(w)).length * 2 >= ask.size)); if (near.length) late.push(`${f} ${id} ${x.id} "${right}": shown ${a}-${b}`); } }
  assert.ok(n > 1500, `only ${n} questions looked at`); assert.deepEqual(late, []); });
test('where the film tells the answer at a known second, that second is in the part (103 places read by the independent checker, 25 Dec 2026; the list is TOLD in film_rev.py)', () => {
  const src = fs.readFileSync(new URL('../content/authoring/film_rev.py', import.meta.url), 'utf8'), body = src.slice(src.indexOf('\nTOLD = {'), src.indexOf('}', src.indexOf('\nTOLD = {'))), bad = []; let n = 0;
  const look = (g, id, k, at) => { const m = films.find(x => x.f.startsWith(`stage${g}-unit`) && x.id === id), x = m.stops.find(x => x.id.split('-').pop() === k), [a, b] = S.filmPart(m.lv, x.id); n++; if (!(a - .35 <= at && at < b)) bad.push(`${g} ${id} ${k}: ${at} is not in ${a}-${b}`); };
  for (const [, g, list] of body.matchAll(/(\d+): "([^"]+)"/g)) for (const z of list.split(' ')) { const [, id, k, at] = /^([\d.]+)-(\w+)@([\d.]+)$/.exec(z); look(+g, id, k, +at); }
  for (const id of '1.1 1.3 1.4 2.2 2.4 2.6 3.3 3.5 3.6 4.4 5.6 6.1 6.3 6.4 6.6 7.5 8.1 8.5 9.1 9.5'.split(' ')) look(23, id, 'k2', 8.6);   // English 3: the text that opens the film
  look(18, '16.2', 'k4', 77.05); look(19, '10.1', 'k4', 65.55); assert.equal(n, 104); assert.deepEqual(bad, []); });   // two more with new questions of 26 Dec (8 2.2, 9 11.1), one less (7 6.6: PART)
test('a mark a person chose stands; without one the chapter after the question before; without chapters that question', () => {
  const lv = { times: { a: 40, b: 100, c: 108 }, chapters: [[7, "Today's lesson"], [20, 'New words'], [38, 'Pause question'], [44, 'What it means'], [60, 'How to make it'], [97, 'Pause question']] };
  assert.deepEqual(['a', 'b', 'c'].map(k => S.filmPart(lv, k)), [[20, 40], [44, 100], [44, 108]]);
  assert.deepEqual(S.filmPart({ ...lv, rev: { b: 60 } }, 'b'), [60, 100]); assert.deepEqual(S.filmPart({ ...lv, rev: { b: [60, 75] } }, 'b'), [60, 75]); assert.deepEqual(S.filmPart({ ...lv, rev: { b: 0 } }, 'b'), [0, 100], 'the whole film, when somebody chose it');
  assert.deepEqual(['a', 'b', 'c'].map(k => S.filmPart({ times: lv.times }, k)), [[0, 40], [40, 100], [40, 108]]);
});
// points (shared/test-rules.js): a question stands in the Question Bank and in Practice; its points are counted once, and what was received never falls (POINTS-FALL-01, independent check of 25 Dec 2026)
const T = createRequire(import.meta.url)('../shared/test-rules.js');
test('Practice after the Question Bank never takes points back; records of before keep the points they have', () => {
  const xp = (drill, item) => T.xpOfState({ drill: { 'bank:q': drill }, items: item ? { q: item } : {} }), right = { done: true, ok: true, tries: 1, score: 1 }, second = { done: true, ok: true, tries: 2, score: .5 }, wrong = { done: true, ok: false, tries: 2, score: 0 };
  assert.deepEqual([xp(right), xp(second), xp(wrong)], [12, 7, 2]);
  assert.deepEqual([xp(right, { ...wrong, bank: 12 }), xp(right, { ...second, bank: 12 }), xp(second, { ...wrong, bank: 7 }), xp(second, { ...right, bank: 7 })], [12, 12, 7, 12]);
  assert.deepEqual([xp(right, { tries: 1, bank: 12 }), xp(right, wrong), xp(second, right)], [12, 2, 12], 'not done yet: the bank counts; a record from before this rule is not touched');
});
test('every place in the app that opens a practice record keeps the points the Question Bank gave (the class test and the tap room forgot it)', () => {
  const app = fs.readFileSync(new URL('../web/app.js', import.meta.url), 'utf8'), n = re => (app.match(re) || []).length;
  assert.equal(n(/st\.items\[q\.id\] = st\.items\[q\.id\] \|\| \{ tries: 0 \}/g), n(/Core\.banked\(/g));
});
// another Stage opens with 70 % of the practice and of the Unit Tests: counted, the way the server counts (MOVE-ON-01, checker's report of 27 Dec 2026: 16 of 23 showed 70 % and was refused at the checkout)
test('moving on to another Stage: the count decides, not the rounded percentage, and the page says how much is left', () => {
  for (let t = 1; t <= 1300; t++) for (const d of [0, Math.floor(t * 0.7) - 1, Math.floor(t * 0.7), Math.floor(t * 0.7) + 1, t]) { if (d < 0 || d > t) continue; const m = T.moveOn(d, t), want = d * 10 >= t * 7;
    assert.equal(m.ok, want, `${d} of ${t}`); assert.equal(m.left === 0, want); if (!want) { assert.ok(m.pct < 70, `${d} of ${t} shows ${m.pct}`); assert.ok(T.moveOn(d + m.left, t).ok && !T.moveOn(d + m.left - 1, t).ok); } }
  assert.deepEqual([T.moveOn(16, 23), T.moveOn(17, 23), T.moveOn(404, 578), T.moveOn(405, 578), T.moveOn(420, 600), T.moveOn(0, 0)], [{ ok: false, left: 1, pct: 69 }, { ok: true, left: 0, pct: 73 }, { ok: false, left: 1, pct: 69 }, { ok: true, left: 0, pct: 70 }, { ok: true, left: 0, pct: 70 }, { ok: false, left: 0, pct: 0 }]);
});
