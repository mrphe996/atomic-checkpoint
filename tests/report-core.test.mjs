// node tests/report-core.test.mjs — exam estimate and revision plan
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
const R = createRequire(import.meta.url)('../shared/report-core.js');
const units = [1, 2, 3, 4].map(n => ({ unit: `stage9-unit0${n}`, n, t: 'Unit ' + n }));

// estimate: untested units count as 35%, the range narrows as more units are tested
let e = R.estimate(units, {});
assert.equal(e.pct, 35); assert.equal(e.tested, 0); assert.equal(e.scale, 2.1);
e = R.estimate(units, { 'stage9-unit01': 90, 'stage9-unit02': 70, 'stage9-unit03': 80, 'stage9-unit04': 60 });
assert.equal(e.pct, 75); assert.equal(e.scale, 4.5); assert.ok(e.high - e.low < R.estimate(units, { 'stage9-unit01': 90 }).high - R.estimate(units, { 'stage9-unit01': 90 }).low);
assert.ok(e.low >= 0 && e.high <= 6);

// sessions: April and October, always in the future
const now = new Date(2026, 11, 13);
assert.deepEqual(R.sessions(now, 3).map(s => s.key), ['2027-04', '2027-10', '2028-04']);
assert.deepEqual(R.sessions(new Date(2027, 4, 1), 1).map(s => s.key), ['2027-10']);
assert.equal(R.weeksLeft('2027-04', now), 19);

// plan: weakest/untested first, units with 80%+ left out, mock weeks at the end, never more weeks than are left
const est = R.estimate(units, { 'stage9-unit01': 95, 'stage9-unit02': 50 });
const pl = R.plan(est, 8);
assert.deepEqual(pl.todo.map(u => u.n), [3, 4, 2]);
assert.equal(pl.weeks.filter(w => w.mock).length, 2); assert.ok(pl.weeks.length <= 8);
assert.deepEqual(R.plan(est, 2).weeks.flatMap(w => (w.units || []).map(u => u.n)), [3, 4, 2]);
assert.equal(R.plan(est, 0).weeks.length, 0);

console.log('report-core: all tests passed');
