// Which ages and Stages the sign-up offers (shared/signup-core.js). The owner's rule, 1 January 2027: ages 4 to 18; a child of Grade 1 is 6, 5 or 7 is possible; nobody of 20 chooses Stage 3 (AGE-STAGE-01)
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { createRequire } from 'node:module';
const A = createRequire(import.meta.url)('../shared/signup-core.js'), JAN = Date.parse('2027-01-01T05:00:00Z'), SEP = Date.parse('2027-09-06T05:00:00Z');
test('ages 4 to 18, counted by the year', () => {
  assert.deepEqual([A.years(JAN)[0], A.years(JAN).at(-1), A.years(JAN).length], [2023, 2009, 15]);
  for (const [by, ok] of [[2023, true], [2009, true], [2024, false], [2008, false], [2007, false], [undefined, false], ['2015', false]]) assert.equal(A.fits(by, JAN), ok, String(by));
  assert.equal(A.age(2020, Date.parse('2026-12-31T18:00:00Z')), 7, 'midnight of Vietnam, not of London');
});
test('Stages: the usual one for the school year, one below and one above', () => {
  // Grade 1 of the school year 2026/27 = Year 2 = Stage 2: born in 2020, six in September 2026
  const at = now => Object.fromEntries(A.years(now).map(by => [A.atSchool(by, now), A.stages(by, now).join('-')])), want = { 5: '1-2', 6: '1-3', 7: '2-4', 8: '3-5', 9: '4-6', 10: '5-7', 11: '6-8', 12: '7-9', 13: '8-9', 14: '9-9', 15: '9-9', 16: '9-9', 17: '9-9' };
  assert.deepEqual(at(JAN), { 3: '1-1', 4: '1-1', ...want }); assert.deepEqual(at(SEP), { 4: '1-1', ...want, 18: '9-9' });
});
test('Stage 1 is open to children of 4, 5 and 6 all year long (owner, 1 January 2027)', () => {
  for (let m = 0; m < 12; m++) for (const age of [4, 5, 6]) { const now = Date.UTC(2027, m, 15), by = 2027 - age; assert.ok(A.fits(by, now), `${age}`); assert.equal(A.stages(by, now)[0], 1, `${age} years, month ${m + 1}`); }
  assert.match(fs.readFileSync(new URL('../web/app.js', import.meta.url), 'utf8'), /const ageOf = n => `Ages \$\{n === 1 \? 4 : n \+ 4\}–\$\{n \+ 5\}`/, 'and its card says so');
});
test('under 16 a parent stands behind the account', () => { for (const [by, turned, is] of [[2012, true, true], [2011, false, true], [2011, undefined, true], [2011, true, false], [2010, false, false]]) assert.equal(A.under16(by, turned, JAN), is, `${by} ${turned}`); });
test('the first name a learner is called by, and a login name for a second child', () => {
  for (const [name, first, login] of [['Nguyễn Minh An', 'An', 'annm18'], ['Trần  Gia Bảo', 'Bảo', 'baotg18'], ['Nguyen Thi Hoa', 'Hoa', 'hoant18'], ['Đỗ Đức', 'Đức', 'ducd18'], ['Emma Smith', 'Emma', 'emmas18'], ['Chloé Martin', 'Chloé', 'chloem18'], ['An', 'An', 'an18'], ['王小明', '王小明', 'camday18']]) assert.deepEqual([A.given(name), A.login(name, 2018)], [first, login], name);
});
test('the page and the server have the same file', () => { const s = f => fs.readFileSync(new URL('../' + f, import.meta.url), 'utf8'); for (const f of ['web/shared/signup-core.js', 'supabase/functions/_shared/signup-core.js']) assert.equal(s(f), s('shared/signup-core.js'), f); assert.match(s('web/index.html'), /src="shared\/signup-core\.js"/); });
