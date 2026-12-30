// node tests/test_mailer.mjs — the mailer with a fake database, a fake site and a fake Resend
import assert from 'node:assert';
import { flush, view } from '../supabase/functions/mailer/mailer.js';
import { dayFacts } from '../supabase/functions/mailer/day.js';

let rows, tables, packs, mails, resend, asked;
const start = o => { rows = []; tables = { events: [], progress: [], attempts: [], pc_papers: [] }; packs = {}; mails = []; asked = []; resend = () => ({ status: 200 }); Object.assign(tables, o); };
const reply = (j, status = 200, headers = {}) => ({ ok: status < 400, status, headers: { get: k => headers[k] ?? null }, json: async () => j, text: async () => JSON.stringify(j) });
const fake = async (url, o = {}) => {
  if (url.startsWith('https://api.resend.com')) { const m = JSON.parse(o.body), r = resend(m, mails.length); if (r.status < 400) mails.push(m); return reply(r.body || {}, r.status, r.headers); }
  if (url.startsWith('https://x.dev/content/')) { const p = packs[url.slice(22, -5)]; return p ? reply(p) : reply({}, 404); }
  const u = new URL(url), table = u.pathname.split('/').pop(); asked.push(table);
  if (table !== 'email_outbox') return reply(tables[table]);
  const id = Number((/^eq\.(\d+)/.exec(u.searchParams.get('id')) || [])[1]);
  if (!o.method) return reply(rows.filter(r => r.status === 'queued').slice(0, 20));
  const r = rows.find(x => x.id === id); if (u.searchParams.get('status') === 'eq.queued' && r.status !== 'queued') return reply([]);
  Object.assign(r, JSON.parse(o.body)); return reply([r]);
};
const env = v => k => v[k] || '', on = env({ RESEND_API_KEY: 'k', MAIL_FROM: 'Camday <hi@camday.academy>', SUPABASE_URL: 'http://db' });
const t = async (name, f) => { start(); await f(); console.log('ok ' + name); };

await t('no key: nothing is sent, nothing is touched', async () => {
  rows = [{ id: 1, to_email: 'a@x.dev', subject: 'S', body: 'B', status: 'queued' }];
  assert.deepStrictEqual(await flush(env({}), fake), { skipped: 'no RESEND_API_KEY / MAIL_FROM' }); assert.strictEqual(mails.length, 0); assert.strictEqual(rows[0].status, 'queued');
});
await t('each letter once; one that is refused says why and holds up nobody', async () => {
  rows = [{ id: 1, to_email: 'team@camday.academy', subject: 'S1', body: 'B1', status: 'queued' }, { id: 2, to_email: 'bad', subject: 'S2', body: 'B2', status: 'queued' }, { id: 3, to_email: 'c@x.dev', kind: 'note', subject: 'S3', body: 'Hello,\n\nB3', status: 'queued' }];
  resend = m => (m.to[0] === 'bad' ? { status: 422, body: 'invalid to' } : { status: 200 });
  assert.deepStrictEqual(await flush(on, fake), { sent: 2, failed: 1 });
  assert.strictEqual(rows[0].status, 'sent'); assert.ok(rows[0].sent_at); assert.strictEqual(rows[1].status, 'failed'); assert.strictEqual(rows[1].sent_at, null); assert.match(rows[1].error, /resend 422/);
  assert.deepStrictEqual(mails[0], { from: 'Camday <hi@camday.academy>', to: ['team@camday.academy'], reply_to: 'support@camday.academy', subject: 'S1', text: 'B1' });   // our own mailbox: plain text
  assert.ok(mails[1].html.includes('B3') && mails[1].text.includes('B3') && mails[1].subject === 'S3');
  assert.deepStrictEqual(await flush(on, fake), { sent: 0, failed: 0 });
});
await t('more than twenty in one evening all leave', async () => {
  rows = Array.from({ length: 45 }, (_, i) => ({ id: i + 1, to_email: `p${i}@x.dev`, subject: 'S', body: 'B', status: 'queued' }));
  assert.deepStrictEqual(await flush(on, fake), { sent: 45, failed: 0 });
});
await t('too many in one second: wait and try again; the quota of the day used up: said, not tried again', async () => {
  rows = [{ id: 1, to_email: 'a@x.dev', subject: 'S', body: 'B', status: 'queued' }]; let n = 0;
  resend = () => (n++ ? { status: 200 } : { status: 429, headers: { 'retry-after': '0' }, body: { name: 'rate_limit_exceeded' } });
  assert.deepStrictEqual(await flush(on, fake), { sent: 1, failed: 0 });
  rows = [{ id: 2, to_email: 'a@x.dev', subject: 'S', body: 'B', status: 'queued' }]; n = 0; resend = () => { n++; return { status: 429, body: { name: 'daily_quota_exceeded' } }; };
  assert.deepStrictEqual(await flush(on, fake), { sent: 0, failed: 1 }); assert.strictEqual(n, 1); assert.match(rows[0].error, /daily_quota_exceeded/);
});

const Q = (id, o = {}) => ({ id, type: 'num', prompt: 'Work out ' + id + '.', obj: 'O2', ...o });
const PACK = { unit: { n: 1, title: 'Numbers' }, objectives: { O1: { t: 'Count on.' }, O2: { t: 'Order negative numbers.' }, O3: { t: 'Place value.' } }, sections: [
  { id: '1.1', title: 'Sequences', stops: [], req: [Q('m4u01s1r01', { obj: 'O1' })], prac: [], adv: [] },
  { id: '1.2', title: 'Negative numbers', stops: [{ id: 'k', q: Q('m4u01s2k01') }], req: [Q('m4u01s2r01', { prompt: '* Advanced. Smaller: **−9** or −2?' }), Q('m4u01s2r02', { type: 'mcq', prompt: 'Which one is closest to −1?' }), Q('m4u01s2r03', { fig: {} })], prac: [Q('m4u01s2p01')], adv: [] },
  { id: '1.3', title: 'Place value', stops: [], req: [Q('m4u01s3r01', { obj: 'O3' }), Q('m4u01s3r02', { obj: 'O3' })], prac: [], adv: [] }] };
const ans = (q, ok, n = 1, unit = 'stage14-unit01') => ({ name: 'answer', props: { q, ok, try: n, unit } }), film = (sec, unit = 'stage14-unit01', name = 'video_complete') => ({ name, props: { sec, unit } });
const done = (...q) => Object.fromEntries(q.map(x => [x, { done: true }]));

await t('a day: each question once, by its first answer; the lesson that is complete; the mistakes under their goal', async () => {
  const events = [film('1.2'), ans('m4u01s2k01', true), ans('m4u01s2r01', false), ans('m4u01s2r01', true, 2), ans('m4u01s2r02', false), ans('m4u01s2r02', false, 2), ans('m4u01s2r03', false), ans('m4u01s2p01', true), ans('m4u01s2p01', false), ans('m4u01s3r01', true)];
  const d = dayFacts({ events, states: { 'stage14-unit01': { video: { 1.1: { completed: true }, 1.2: { completed: true } }, items: done('m4u01s1r01', 'm4u01s2r01', 'm4u01s2r02', 'm4u01s2r03', 'm4u01s3r01') } }, papers: [], packs: { 'stage14-unit01': PACK } });
  assert.deepStrictEqual({ ...d, lessons: null, fixes: null }, { answered: 6, first: 3, later: 1, courses: [14], lessons: null, tests: [], fixes: null, next: { id: '1.3', t: 'Place value' } });
  assert.deepStrictEqual(d.lessons, [{ code: 14, n: 1, ut: 'Numbers', id: '1.2', t: 'Negative numbers', film: true, read: false, done: true, left: 0, q: 5 }, { code: 14, n: 1, ut: 'Numbers', id: '1.3', t: 'Place value', film: false, read: false, done: false, left: 1, q: 1 }]);
  assert.deepStrictEqual(d.fixes, [{ code: 14, id: '1.2', t: 'Negative numbers', goal: 'Order negative numbers.', wrong: 3, eg: ['Smaller: −9 or −2?'] }]);   // an example only where the words are enough without a picture or the choices
});
await t('more practice in a lesson finished last week does not finish it again; a finished unit points to its test, a passed one to nothing', async () => {
  const all = { video: { 1.1: { completed: true }, 1.2: { completed: true }, 1.3: { completed: true } }, items: done('m4u01s1r01', 'm4u01s2r01', 'm4u01s2r02', 'm4u01s2r03', 'm4u01s3r01', 'm4u01s3r02') }, o = { events: [ans('m4u01s2p01', true)], states: { 'stage14-unit01': all }, packs: { 'stage14-unit01': PACK } };
  const d = dayFacts({ ...o, papers: [] }); assert.strictEqual(d.lessons[0].done, false); assert.strictEqual(d.lessons[0].left, 0); assert.deepStrictEqual(d.next, { test: 1 });
  assert.strictEqual(dayFacts({ ...o, papers: [], passed: ['stage14-unit01'] }).next, null);
});
await t('without the lesson files the numbers stay and the lessons keep their numbers', async () => {
  const d = dayFacts({ events: [ans('m4u01s2r01', false), ans('bank-7', true), film('1.3')], states: {}, papers: [], packs: {} });
  assert.deepStrictEqual([d.answered, d.first, d.lessons.map(l => l.id), d.fixes.map(f => [f.id, f.wrong, f.eg.length]), d.next], [2, 1, ['1.2', '1.3'], [['1.2', 1, 0]], null]);
});
await t('the letter of the day from the database to the mailbox', async () => {
  const base = { lang: 'vi', name: 'An', to: 'Mai', stage: 4, site: 'https://x.dev', unsub: 'tok', trial: true };
  start({ events: [film('1.2'), ans('m4u01s2r01', false), ans('m4u01s2r02', true), ans('m4u01s2r03', true)], progress: [{ unit: 'stage14-unit01', state: { video: { 1.2: { completed: true } }, items: done('m4u01s2r01', 'm4u01s2r02', 'm4u01s2r03') } }],
    attempts: [{ unit: 'stage14-unit01', pct: 86.67, passed: true, finalised_at: '2026-12-29T10:00:00Z' }, { unit: 'stage14-unit09', pct: 50, passed: false, finalised_at: '2026-12-20T10:00:00Z' }, { unit: 'pc-mat4-c-p2', pct: 71, passed: true, finalised_at: '2026-12-29T11:00:00Z' }], pc_papers: [{ id: 'mat4-c-p2', title: 'Mathematics · Stage 4 · Set C · Paper 2' }] });
  packs = { 'stage14-unit01': PACK };
  rows = [{ id: 5, learner_id: 'L', to_email: 'mai@x.dev', kind: 'daily_report', subject: 'Camday: An', body: '', status: 'queued', data: { ...base, day: '2026-12-29', from: '2026-12-28T14:07:00Z', until: '2026-12-29T14:07:00Z', mins: 25 } }];
  assert.deepStrictEqual(await flush(on, fake), { sent: 1, failed: 0 });
  const m = mails[0]; assert.strictEqual(m.subject, 'An hôm nay: xong bài 1.2, 3 câu, 25 phút'); assert.strictEqual(rows[0].subject, m.subject);   // the outbox shows what was sent
  for (const w of ['Kính gửi Quý phụ huynh Mai,', 'Bài kiểm tra Unit 1: 87%', 'Mathematics · Stage 4 · Set C · Paper 2: 71%', 'Ví dụ: “Smaller: −9 or −2?”', '#unsub-tok']) assert.ok(m.text.includes(w), w); assert.ok(!m.text.includes('Unit 9'));
});
await t('a day with nothing in it is not sent; a day that cannot be read is not sent half', async () => {
  const d = { lang: 'vi', name: 'An', site: 'https://x.dev', unsub: 'tok', day: '2026-12-29', from: '2026-12-28T14:07:00Z', until: '2026-12-29T14:07:00Z' };
  rows = [{ id: 1, learner_id: 'L', to_email: 'a@x.dev', kind: 'daily_report', subject: 's', body: '', status: 'queued', data: d }]; assert.deepStrictEqual(await flush(on, fake), { sent: 0, failed: 0 }); assert.strictEqual(rows[0].status, 'skipped');
  rows = [{ id: 2, learner_id: 'L', to_email: 'a@x.dev', kind: 'daily_report', subject: 's', body: '', status: 'queued', data: d }]; const broken = (u, o) => (u.includes('/events') ? reply({}, 500) : fake(u, o));
  assert.deepStrictEqual(await flush(on, broken), { sent: 0, failed: 1 }); assert.strictEqual(rows[0].status, 'failed'); assert.strictEqual(mails.length, 0);
});
await t('the goals of a finished unit by name; without the lesson file no word about them', async () => {
  const row = () => [{ id: 1, learner_id: 'L', to_email: 'a@x.dev', kind: 'unit_complete', subject: 'old', body: 'old', status: 'queued', data: { lang: 'en', name: 'An', site: 'https://x.dev', unsub: 'tok', unit: 'stage14-unit01', n: 1, t: 'Numbers', pct: 80, weak: ['O2'] } }];
  packs = { 'stage14-unit01': PACK }; rows = row(); await flush(on, fake); assert.ok(mails[0].text.includes('Order negative numbers.'));
  packs = {}; rows = row(); await flush(on, fake); assert.ok(!/O2|Worth another look|Every goal/.test(mails[1].text));
});
await t('on the free plan of Resend the last letters of the day are kept for codes and payments', async () => {
  tables.events = [ans('a', true)]; const d = { lang: 'vi', name: 'An', site: 'https://x.dev', unsub: 'tok', day: '2026-12-29', from: '2026-12-28T14:07:00Z', until: '2026-12-29T14:07:00Z' };
  rows = [1, 2].map(id => ({ id, learner_id: 'L', to_email: 'a@x.dev', kind: 'daily_report', subject: 's', body: '', status: 'queued', data: d })).concat({ id: 3, to_email: 'b@x.dev', kind: 'code', subject: 's', body: 'b', status: 'queued', data: { code: '123456', use: 'any' } });
  resend = () => ({ status: 200, headers: { 'x-resend-daily-quota': '80' } });
  assert.deepStrictEqual(await flush(on, fake), { sent: 2, failed: 0 }); assert.deepStrictEqual(rows.map(r => r.status), ['sent', 'skipped', 'sent']);
});
assert.ok(view({ kind: 'weekly_report', to_email: 'a@x.dev', data: { lang: 'en', name: 'Ann', mins: 30, lessons: 1, questions: 5, tests: [], courses: [], unsub: 't', site: 'https://x.dev' } }).text.includes('https://x.dev/#unsub-t'));
console.log('mailer ok');
