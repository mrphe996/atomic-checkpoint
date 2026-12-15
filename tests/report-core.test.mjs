// node tests/report-core.test.mjs — exam estimate, revision plan and parent e-mails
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

// weekly e-mail: numbers, tests, weak units, estimate, next steps and the unsubscribe link, in both languages
const d = { lang: 'vi', name: 'Minh', first: false, mins: 95, mins_prev: 40, lessons: 3, questions: 42, unsub: 'tok-1', site: 'https://x.test',
  tests: [{ unit: 'stage9-unit02', n: 2, t: 'Forces', pct: 50, passed: false }], current: { unit: 'stage9-unit03', n: 3, t: 'Light' },
  courses: [{ code: 9, units: units.map(u => ({ ...u, best: u.n === 2 ? 50 : null })) }], exam: '2027-04' };
let m = R.weeklyEmail(d, now);
for (const s of ['95 phút học', 'tuần trước: 40 phút', 'Khoa học Stage 9 · Unit 2: Forces – 50% (chưa đạt)', 'Cần ôn thêm', 'Dự đoán điểm Checkpoint', 'còn 19 tuần đến kỳ thi tháng 4/2027', 'Học tiếp', 'https://x.test/#unsub-tok-1'])
  assert.ok(m.text.includes(s), 'vi text has: ' + s);
assert.ok(m.html.includes('<html') && m.html.includes('#unsub-tok-1') && !m.html.includes('undefined'));
m = R.weeklyEmail({ ...d, lang: 'en', mins: 0, tests: [], courses: [{ code: 17, units: units.map(u => ({ ...u, unit: u.unit.replace('stage9', 'stage17'), best: null })) }] }, now);
assert.ok(m.text.includes('did not study this week') && m.text.includes('End-of-stage estimate') && m.text.includes('Mathematics Stage 7'));
// a school student's homework: listed with its due date and whether it is done; absent for others
m = R.weeklyEmail({ ...d, lang: 'en', homework: [{ unit: 'stage9-unit03', n: 3, t: 'Light', due: '2026-12-22', passed: false, started: true }, { unit: 'stage9-unit01', n: 1, t: 'Cells', due: '2026-12-10', passed: true, started: true }] }, now);
assert.ok(m.text.includes('Homework from school:') && m.text.includes('Unit 3: Light – due 22 Dec: started, not passed yet') && m.text.includes('Unit 1: Cells – due 10 Dec: done'));
assert.ok(m.html.includes('Homework from school') && !R.weeklyEmail(d, now).text.includes('Bài về nhà'));
assert.ok(R.weeklyEmail({ ...d, homework: [{ unit: 'stage9-unit03', n: 3, t: 'Light', due: '2026-12-22', passed: false, started: false }] }, now).text.includes('hạn') );
// html escapes names
assert.ok(!R.weeklyEmail({ ...d, name: '<b>x' }, now).html.includes('<b>x'));

// placement e-mail
const pm = R.placementEmail({ lang: 'en', name: 'Lan', chose_stage: 7, quiz_stage: 6, results: { 6: { pct: 55, units: [{ n: 1, t: 'Cells', pct: 80 }, { n: 2, t: 'Rocks', pct: 33 }] }, 16: { pct: 40, units: [{ n: 1, t: 'Number', pct: 40 }] } } });
assert.ok(pm.subject.includes('Lan') && pm.text.includes('Science Stage 6 – Stage 6 quiz: 55%') && pm.text.includes('Unit 2: Rocks (33%)') && pm.text.includes('We suggest studying Stage 6 first'));
assert.ok(pm.text.includes('gap-repair') && pm.html.includes('#plans'));
assert.equal(R.render('other', {}), null);
console.log('report-core: all tests passed');
