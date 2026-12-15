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
