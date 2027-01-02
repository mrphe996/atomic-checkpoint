// node tests/mail-core.test.mjs — every letter to a family: what stands in it, in both languages, as HTML and as text
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const req = createRequire(import.meta.url), M = req('../shared/mail-core.js'), TR = req('../shared/test-rules.js'), R = req('../shared/report-core.js');
const t = (name, f) => { f(); console.log('ok ' + name); }, now = new Date(2026, 11, 13);
const base = { lang: 'vi', name: 'Minh', to: 'Trần Thị Mai', site: 'https://x.test', unsub: 'tok-1', stage: 9 };
const units = [1, 2, 3, 4].map(n => ({ unit: `stage9-unit0${n}`, n, t: 'Unit ' + n }));
const week = { ...base, first: false, mins: 95, mins_prev: 40, lessons: 3, questions: 42, tests: [{ unit: 'stage9-unit02', n: 2, t: 'Forces', pct: 50, passed: false }], current: { unit: 'stage9-unit03', n: 3, t: 'Light' },
  courses: [{ code: 9, units: units.map(u => ({ ...u, best: u.n === 2 ? 50 : null })) }], exam: '2027-04' };
const daily = { ...base, day: '2026-12-29', mins: 25, answered: 18, first: 13, later: 4, courses: [14], tests: [], lessons: [{ code: 14, n: 1, ut: 'Numbers', id: '1.2', t: 'Negative numbers', film: true, done: true, left: 0, q: 14 }, { code: 14, n: 1, ut: 'Numbers', id: '1.3', t: 'Place value', film: false, done: false, left: 4, q: 4 }],
  fixes: [{ id: '1.2', t: 'Negative numbers', goal: 'Order negative numbers.', wrong: 3, eg: ['Smaller: −9 or −2?'] }], next: { id: '1.3', t: 'Place value' }, trial: false };
const has = (r, ...xs) => xs.forEach(x => assert.ok(r.text.includes(x), `text has: ${x}\n${r.text}`)), sane = r => { for (const s of [r.subject, r.html, r.text]) { const m = /undefined|NaN|\[object|null/.exec(s); assert.ok(s && !m, m && s.slice(Math.max(0, m.index - 90), m.index + 40)); } assert.ok(r.html.startsWith('<!doctype html>') && r.html.endsWith('</html>')); };

t('the day: who, how long, how many, right at the first try, what needs work, how the family helps, and two ways to stop', () => {
  const r = M.render('daily_report', daily); sane(r);
  assert.equal(r.subject, 'Minh hôm nay: xong bài 1.2, 18 câu, 25 phút');
  has(r, 'Kính gửi Quý phụ huynh Trần Thị Mai,', 'Hôm nay Minh học Toán Stage 4. Có 4 câu con sai lần đầu, xem gợi ý rồi tự sửa đúng.', '25 phút học · 18 câu đã làm · 72% đúng ngay lần đầu', '✓ Bài 1.2: Negative numbers\n', '- Bài 1.3: Place value (Còn 4 câu bắt buộc)', 'Bài 1.2: Negative numbers: 3 câu sai\n  Ví dụ: “Smaller: −9 or −2?”', 'Nhờ Minh làm lại câu “Smaller: −9 or −2?”', 'Lần học tới: bài 1.3.', 'https://x.test/#report-tok-1', 'https://x.test/#unsubday-tok-1', 'https://x.test/#unsub-tok-1');
  has(M.render('daily_report', { ...daily, fixes: [{ ...daily.fixes[0], code: 24, eg: ['Spell: ‘page’'] }] }), 'Nhờ Minh làm lại câu “Spell: ‘page’” rồi đọc to');
  has(M.render('daily_report', { ...daily, fixes: [{ ...daily.fixes[0], eg: [] }] }), '3 câu sai. Order negative numbers.');   // no question to show: the goal says what it is about
  has(M.render('daily_report', { ...daily, courses: [14, 13], fixes: [{ ...daily.fixes[0], code: 14 }, { ...daily.fixes[0], code: 13, wrong: 1 }] }), 'Bài 1.2: Negative numbers · Toán Stage 4: 3 câu sai', 'Bài 1.2: Negative numbers · Toán Stage 3: 1 câu sai');   // two Stages on one day can have a lesson of the same number and name
  has(M.render('daily_report', { ...daily, lang: 'en' }), 'Dear Trần Thị Mai,', 'Today Minh studied Mathematics Stage 4. 4 questions went wrong at first and came right with a hint.', '25 minutes · 18 questions done · 72% right first time', 'Next time: lesson 1.3.');
});
t('the day without a count of time claims none; without a mistake it says so; a paper alone is a letter too', () => {
  const r = M.render('daily_report', { ...daily, mins: undefined, first: 18, later: 0, fixes: [] }); sane(r);
  assert.ok(!/phút/.test(r.text) && r.text.includes('Hôm nay con không sai câu nào ở lần đầu.'));
  const p = M.render('daily_report', { ...daily, mins: undefined, answered: 0, first: 0, later: 0, lessons: [], fixes: [], next: null, tests: [{ t: 'Science · Stage 9 · Set C · Paper 1', pct: 78 }], courses: [9] }); sane(p);
  assert.equal(p.subject, 'Minh hôm nay: làm xong 1 đề, 78%'); has(p, 'Science · Stage 9 · Set C · Paper 1: 78%'); assert.ok(!p.text.includes('không sai câu nào') && !p.text.includes('0 câu'), p.text);
});
t('all lessons of the unit done: the next step is its test, or the next unit', () => {
  has(M.render('daily_report', { ...daily, next: { test: 1 } }), 'Lần học tới: bài kiểm tra Unit 1.');
  assert.ok(!M.render('daily_report', { ...daily, next: null }).text.includes('Lần học tới'));
});
t('a Unit Test that was not passed: what helps stands only at the last paper of the unit, and no word of another paper, which may wait for a marker or need a plan', () => {   // MAIL-PAPER-01, MAIL-PAPER-02
  const at = (lang, ...pcts) => M.render('daily_report', { ...daily, lang, tests: pcts.map(pct => ({ code: 14, n: 1, t: 'Numbers', pct, passed: pct > 70 })) }).text.split('\n').filter(l => /Unit 1: \d+%|Unit Test 1: \d+%/.test(l) || /Chưa đạt|Not passed/.test(l)).join(' ');
  const both = at('vi', 55, 87); assert.match(both, /Chưa đạt/); assert.doesNotMatch(both, /ôn lại/); assert.equal(at('vi', 55, 60).match(/Con nên ôn lại các câu làm sai/g).length, 1);
  assert.match(at('en', 60), /Not passed yet\. It helps to review the wrong answers/); assert.doesNotMatch(at('en', 55, 87), /review/); for (const l of ['vi', 'en']) assert.doesNotMatch(at(l, 55, 60), /đề|paper/i);
});
t('a finished unit: weak goals by name, and nothing about them when nobody knows their names', () => {
  const d = { ...base, unit: 'stage14-unit01', n: 1, t: 'Numbers', pct: 86.7, secs: 11400, done: 96 };
  const r = M.render('unit_complete', { ...d, weak: ['Order negative numbers.'] }); sane(r); has(r, 'Chúc mừng, Minh đã hoàn thành Unit 1', '87% bài kiểm tra · 190 phút học unit này · 96 câu luyện tập', 'Order negative numbers.');
  has(M.render('unit_complete', { ...d, weak: [] }), 'Con làm tốt ở mọi mục tiêu của unit.');
  assert.ok(!/ôn thêm|mọi mục tiêu/.test(M.render('unit_complete', d).text));
});
t('the week: numbers, tests, weak units, estimate, next steps and the links, in both languages', () => {
  let r = M.render('weekly_report', week, now); sane(r);
  has(r, '95 phút học', 'Tuần trước con học 40 phút', 'Khoa học Stage 9 · Unit 2: Forces (chưa đạt): 50%', 'Ôn lại Khoa học Stage 9 · Unit 2: Unit 2', 'Dự đoán điểm Checkpoint', 'Còn 19 tuần đến kỳ thi tháng 4/2027', 'Học tiếp', 'https://x.test/#unsub-tok-1');
  assert.equal(r.text.split(' · Unit 2: ').length, 3, 'a test of this week stands once with its bar, and once in the plan for next week');
  has(M.render('weekly_report', { ...week, tests: [] }, now), 'Chỗ cần cải thiện\n- Khoa học Stage 9 · Unit 2: Unit 2: 50%');   // failed in an earlier week
  r = M.render('weekly_report', { ...week, lang: 'en', mins: 0, questions: 0, tests: [], courses: [{ code: 17, units: units.map(u => ({ ...u, unit: u.unit.replace('stage9', 'stage17'), best: null })) }] }, now); sane(r);
  has(r, 'did not study on Camday this week', 'End-of-stage estimate', 'Mathematics Stage 7');
  // a school student's homework: its due date and whether it is done; absent for others
  r = M.render('weekly_report', { ...week, lang: 'en', homework: [{ unit: 'stage9-unit03', n: 3, t: 'Light', due: '2026-12-22', passed: false, started: true }, { unit: 'stage9-unit01', n: 1, t: 'Cells', due: '2026-12-10', passed: true, started: true }] }, now);
  has(r, 'Homework from school', '- Science Stage 9 · Unit 3: Light (due 22 Dec: started, not passed yet)', '✓ Science Stage 9 · Unit 1: Cells (due 10 Dec: done)');
  assert.ok(!M.render('weekly_report', week, now).text.includes('Bài về nhà'));
  // the page #report-… shows the same report without the letter around it
  const live = M.render('weekly_report', { ...week, live: true }, now); assert.ok(!live.html.includes('Kính gửi') && !live.html.includes('#report-') && live.html.includes('95'));
});
t('placement, payment, end of a plan, a pause, welcome', () => {
  let r = M.render('placement_result', { ...base, lang: 'en', name: 'Lan', chose_stage: 7, quiz_stage: 6, results: { 6: { pct: 55, units: [{ n: 1, t: 'Cells', pct: 80 }, { n: 2, t: 'Rocks', pct: 33 }] }, 16: { pct: 40, units: [{ n: 1, t: 'Number', pct: 40 }] } } }); sane(r);
  has(r, 'Science Stage 6: 55%', 'Unit 2: Rocks: 33%', 'We suggest studying Stage 6 first', 'gap-repair', '#plans'); assert.ok(r.subject.includes('Lan'));
  assert.ok(!r.text.includes('Not checked')); has(M.render('placement_result', { ...base, lang: 'en', name: 'Lan', chose_stage: 7, quiz_stage: 6, results: { 6: { pct: 100, units: [{ n: 2, t: 'Rocks', pct: 100 }], unsure: [{ n: 1, t: 'Cells' }, { n: 5, t: 'Light' }] } } }), 'Not checked this time: Unit 1, Unit 5.');   // a unit without enough answers is named (PLACE-MARK-01)
  for (const [lang, none, ready] of [['en', 'there is no advice yet', 'Ready to start'], ['vi', 'chưa có lời khuyên', 'sẵn sàng']]) { r = M.render('placement_result', { ...base, lang, name: 'Lan', chose_stage: 8, quiz_stage: 7, results: { 7: { pct: 100, units: [], unsure: [{ n: 1, t: 'Cells' }] } } }); has(r, none); assert.ok(!(r.text + r.html).includes(ready)); }   // no unit was judged (PLACE-COVER-01)
  const skill = (k, right, total) => ({ k, right, total, n: 9, pct: total ? Math.round(right / total * 100) : 0, off: total * 2 < 9 }), U = (...p) => p.map((pct, i) => ({ n: i + 1, t: 'Unit', pct })), eng = (lang, res, chose = 9) => M.render('placement_result', { ...base, lang, name: 'Lan', chose_stage: chose, quiz_stage: 8, results: { 28: res } });
  for (const [lang, ear, open, most, ready] of [['en', 'Listening', 'Listening was not checked', 'most Stage 8 units are not secure yet', 'Ready to start'], ['vi', 'Nghe', 'chưa kiểm tra được phần nghe', 'phần lớn unit của Stage 8 chưa vững', 'sẵn sàng học']]) {   // the letter says no more than the page does (PLACE-SKILL-02)
    r = eng(lang, { pct: 100, units: U(100, 100), skills: [skill('L', 0, 0), skill('R', 9, 9), skill('G', 9, 9)] }); sane(r); has(r, open); assert.ok(!r.text.includes(ready), r.text);
    r = eng(lang, { pct: 74, units: U(100, 67), skills: [skill('L', 2, 9), skill('R', 9, 9), skill('G', 9, 9)] }); has(r, `${ear}: 22%`); assert.ok(!r.text.includes(ready), r.text);
    r = eng(lang, { pct: 55, units: U(50, 50, 100), skills: [] }); has(r, most); assert.ok(!r.text.includes(ready)); }
  for (const [lang, lost, open, none] of [['en', '4 of 32 questions could not be shown or played. They do not count.', '4 of 32 questions were left open. They count as not known yet.', /shown or played|left open/], ['vi', '4 trong 32 câu không hiện hoặc không phát được, nên không tính.', '4 trong 32 câu để trống, tính là chưa biết.', /không phát được|để trống/]]) {   // the parent reads what the page said under the result (PLACE-MAIL-02)
    r = eng(lang, { pct: 100, units: U(100, 100), n: 32, lost: 4, blank: 0 }); sane(r); has(r, lost); assert.ok(r.html.includes(lost)); r = eng(lang, { pct: 88, units: U(100, 60), n: 32, lost: 0, blank: 4 }); has(r, open); assert.ok(!r.text.includes(lost));
    assert.doesNotMatch(eng(lang, { pct: 100, units: U(100, 100), n: 32, lost: 0, blank: 0 }).text, none); }
  has(eng('en', { pct: 100, units: U(100), lost: 1 }), '1 question could not be shown or played. It does not count.'); has(eng('vi', { pct: 100, units: U(100), blank: 1 }), '1 câu để trống, tính là chưa biết.');   // a result from before the total was kept
  r = eng('en', { pct: 80, units: U(100, 60) }, 8); has(r, 'Ready to start Stage 9'); assert.ok(!r.text.includes('before Stage 8'));   // Stage 8 chosen after its own quiz
  // one rule for the page, the dashboard and the letter (quizSays): the letter says what the page says, and "ready" only then (PLACE-ADVICE-01)
  const all = [skill('L', 9, 9), skill('R', 9, 9), skill('G', 9, 9)], CASES = { back: [{ pct: 40, units: U(40, 40) }, { pct: 53, easy: true, units: U(50, 60) }], part: [{ pct: 100, units: U(100), skills: [skill('L', 0, 0), ...all.slice(1)] }], gaps: [{ pct: 55, units: U(50, 50, 100) }],
    more: [{ pct: 80, units: U(100, 50, 100) }, { pct: 74, units: U(100, 67), skills: [skill('L', 2, 9), ...all.slice(1)] }], rest: [{ pct: 100, units: U(100), unsure: [{ n: 2, t: 'Unit' }] }], ready: [{ pct: 100, units: U(100, 100), skills: all, unsure: [] }] };
  for (const [lang, words] of [['en', { back: 'We suggest studying Stage 8 first', part: 'not checked this time, so', gaps: 'most Stage 8 units', more: 'A little more practice will help with', rest: 'Every unit that was checked is secure', ready: 'Ready to start Stage 9' }], ['vi', { back: 'học lại Stage 8 trước', part: 'chưa thể nói', gaps: 'phần lớn unit', more: 'Nên luyện thêm một chút', rest: 'Các unit đã kiểm tra đều vững', ready: 'Con đã sẵn sàng học Stage 9' }]])
    for (const [kind, list] of Object.entries(CASES)) for (const res of list) { assert.equal(R.quizSays(res).kind, kind); r = eng(lang, res); sane(r); for (const [k, w] of Object.entries(words)) assert.equal(r.text.includes(w), k === kind, `${lang} ${kind}, "${w}": ${r.text}`); }
  has(eng('en', CASES.back[1]), 'mostly easy questions'); assert.ok(!eng('en', CASES.back[0]).text.includes('mostly easy')); has(eng('vi', CASES.back[1]), 'phần lớn là câu dễ'); has(eng('en', CASES.more[0]), 'help with Unit 2.'); has(eng('en', CASES.more[1]), 'help with listening.'); has(eng('vi', CASES.more[1]), 'phần nghe.');
  r = M.render('payment_confirmed', { ...base, stages: [14, 4], term: '12m', ends: '2027-12-29T17:00:00Z', amount: '2.300.000đ' }); sane(r); has(r, 'Toán Stage 4 và Khoa học Stage 4', '1 năm, có Tutor Camday', '2.300.000đ', '30/12/2027');
  r = M.render('plan_ending', { ...base, stages: [14], ends: '2027-01-12', left: 3 }); sane(r); has(r, 'còn 3 ngày', '12/1/2027', 'Unit 1 và Unit 3');
  r = M.render('study_nudge', { ...base, last: '2026-12-25T12:00:00Z', days: 4, current: { unit: 'stage14-unit02', n: 2, t: 'Addition' } }); sane(r); has(r, '25/12/2026', 'Toán Stage 4 · Unit 2: Addition');
  r = M.render('welcome', { ...base, email: 'mai@x.test', reports: true }); sane(r); has(r, 'Chúc mừng gia đình đã có Minh học cùng Camday', 'mai@x.test', 'Sau mỗi ngày con có học', 'https://x.test/#forgot');
  has(M.render('welcome', { ...base, reports: false }), 'bật mục');
  r = M.render('welcome', { ...base, self: true, lang: 'en', email: 'a@x.test' }); sane(r); has(r, 'Hello Minh,', 'Welcome to Camday, Minh'); assert.ok(!r.text.includes('How you follow'));
});
// every letter goes out in English (owner, 3 Jan 2027): names of people are the only Vietnamese words in it
const VI = /[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/i, english = (r, ...names) => { for (const s of [r.subject, r.text, r.html]) { const m = VI.exec(names.reduce((x, n) => x.replaceAll(n, ''), s)); assert.ok(!m, m && s.slice(Math.max(0, m.index - 60), m.index + 40)); } };
t('a code: in English, the digits in the subject, what it is for', () => {
  const r = M.render('code', { code: '482915', use: 'reset' }); sane(r); has(r, '482915', 'new password'); english(r); assert.equal(r.subject, '482915 is your Camday password code');
  const a = M.render('code', { code: '482915', use: 'any' }); english(a); assert.equal(a.subject, '482915 is your Camday code');
  const k = M.render('code', { code: '482915', use: 'child', child: 'Nguyễn Minh An', to: 'Trần Thị Mai' }); sane(k); has(k, '482915', 'Trần Thị Mai', 'Nguyễn Minh An', '18 or over', 'Terms of use', 'name, year of birth, school year', 'no account is opened', '/#terms', '/#privacy'); english(k, 'Trần Thị Mai', 'Nguyễn Minh An'); assert.ok(!k.subject.includes('482915'), 'the subject asks the parent, the code stands in the letter');
  has(M.render('welcome', { lang: 'vi', name: 'An', stage: 2, email: 'annm18' }), 'Tên đăng nhập', 'annm18'); has(M.render('welcome', { lang: 'vi', name: 'An', stage: 2, email: 'mai@x.vn' }), 'Email đăng nhập');
});
t('a letter in English has no Vietnamese word in it: the company, the address and the money too', () => {
  const en = { ...base, lang: 'en', name: 'An', to: 'Mai' }, pay = { stages: [14, 4], term: '12m', ends: '2027-12-29T17:00:00Z', amount: '2.300.000đ' };
  for (const [k, d] of Object.entries({ daily_report: daily, weekly_report: week, unit_complete: { unit: 'stage9-unit01', n: 1, t: 'A', pct: 90, weak: ['g'] }, welcome: { email: 'e', reports: true }, payment_confirmed: pay, plan_ending: { stages: [14], ends: '2027-01-12', left: 3 }, study_nudge: { last: '2026-12-25T12:00:00Z', days: 4 } })) english(M.render(k, { ...d, ...en }, now));
  has(M.render('payment_confirmed', { ...en, ...pay }), '2,300,000 VND'); has(M.render('payment_confirmed', { ...en, ...pay, amount: 'US$69' }), 'US$69');
  const r = M.render('age16', null, now, { subject: 'Camday: Nguyễn An is 16 now', body: 'Hello,\n\nNguyễn An is 16.' }); english(r, 'Nguyễn An'); has(r, M.COMPANY.en[0]);   // a name does not turn the frame into Vietnamese
});
t('names cannot break the page, and a mailbox gets no script, no style sheet and no picture from elsewhere', () => {
  const kinds = { daily_report: daily, weekly_report: week, unit_complete: { ...base, unit: 'stage9-unit01', n: 1, t: 'A', pct: 90, weak: ['<i>g'] }, welcome: { ...base, email: 'e' }, code: { code: '1' } };
  for (const [k, d] of Object.entries(kinds)) { const h = M.render(k, { ...d, name: '<b>x', to: '"><script>' }, now).html; assert.ok(!h.includes('<b>x') && !/<script|<style|<svg|<link|javascript:/i.test(h), k); for (const [, u] of h.matchAll(/<img src="([^"]+)"/g)) assert.ok(u.startsWith('https://x.test/') || u.startsWith('https://camday.academy/'), u); assert.ok(h.length < 60000, 'Gmail cuts a letter over 102 KB'); }
});
t('any other letter keeps its own words, in the frame; a row from before the design too', () => {
  const r = M.render('account_closed', null, now, { subject: 'Camday: đã xoá', body: 'Xin chào,\n\nĐã xoá. Viết cho https://camday.academy/#help.\n<b>' }); sane(r);
  assert.equal(r.subject, 'Camday: đã xoá'); has(r, 'Xin chào,', 'https://camday.academy/#help.'); assert.ok(r.html.includes('<a href="https://camday.academy/#help"') && r.html.includes('&lt;b&gt;'));
  assert.ok(M.render('payment_confirmed', null, now, { subject: 'S', body: 'Old words' }).text.includes('Old words')); assert.equal(M.render('other', {}), null);
});
t('the letters name the units that are really open, the real company, and drawings that are there', () => {
  assert.deepEqual(M.FREE.map(Number), TR.FREE_UNITS);
  const cfg = fs.readFileSync(new URL('../tools/write-config.mjs', import.meta.url), 'utf8'); for (const w of [M.COMPANY.vi[0], M.COMPANY.en[0]]) assert.ok(cfg.includes(w), w);
  const src = fs.readFileSync(new URL('../shared/mail-core.js', import.meta.url), 'utf8'), art = src.match(/const ART = \[([^\]]+)\]/)[1].match(/[a-z]+/g); art.forEach(a => assert.ok(fs.existsSync(new URL(`../web/mail/${a}.png`, import.meta.url)), a));
  for (const [, a] of src.matchAll(/art: '([a-z]+)'/g)) assert.ok(art.includes(a), a);
});
