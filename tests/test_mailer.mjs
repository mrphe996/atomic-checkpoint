// node tests/test_mailer.mjs — the mailer with a fake database, a fake site and a fake Resend
import assert from 'node:assert';
import fs from 'node:fs';
import { flush, view } from '../supabase/functions/mailer/mailer.js';
import { dayFacts, facts as read } from '../supabase/functions/mailer/day.js';
const facts = (m, rest, f, wait = () => {}) => read(m, rest, f, wait);   // no test waits for an answer that is not told yet, unless it says so

let rows, tables, packs, mails, resend, asked;
const start = o => { rows = []; tables = { events: [], progress: [], attempts: [], pc_papers: [] }; packs = {}; mails = []; asked = []; resend = () => ({ status: 200 }); Object.assign(tables, o); };
const reply = (j, status = 200, headers = {}) => ({ ok: status < 400, status, headers: { get: k => headers[k] ?? null }, json: async () => j, text: async () => JSON.stringify(j) });
const fake = async (url, o = {}) => {
  if (url.startsWith('https://api.resend.com')) { const m = JSON.parse(o.body), r = resend(m, mails.length); if (r.status < 400) mails.push(m); return reply(r.body || {}, r.status, r.headers); }
  if (url.startsWith('https://x.dev/content/')) { const p = packs[url.slice(22, -5)]; return p ? reply(p) : reply({}, 404); }
  const u = new URL(url), table = u.pathname.split('/').pop(); asked.push(table);
  if (table === 'events' && u.searchParams.getAll('at').join().startsWith('gt.') && u.searchParams.getAll('at').length === 1) return reply([]);   // nothing was done after the last minute of the letter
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
await t('a required question done again in its own unit on a later day is practice: the lesson is not finished a second time', async () => {   // Codex, 30 Dec 2026 (DAY-AGAIN-01)
  const U = 'stage14-unit01', state = { video: { 1.1: { completed: true }, 1.2: { completed: true } }, items: done('m4u01s1r01', 'm4u01s2r01', 'm4u01s2r02', 'm4u01s2r03') }, from = '2026-12-28T14:07:00Z', asks = [];
  const day = (before, today, lang = 'en') => facts({ kind: 'daily_report', learner_id: 'L', data: { lang, name: 'An', site: 'https://x.dev', unsub: 'tok', day: '2026-12-29', from, until: '2026-12-29T14:07:00Z' } },
    async p => { if (p.startsWith('events')) asks.push(decodeURIComponent(p)); return p.startsWith('events') ? (p.includes('at=gt.') ? (p.includes('at=lte.') ? today : []) : before) : p.startsWith('progress') ? [{ unit: U, state }] : []; }, async u => reply(u.includes('unit02') ? { ...PACK, sections: [] } : PACK));
  const is = async (before, today) => (await day(before, today)).lessons.map(l => [l.id, l.done, l.left, l.q]);
  assert.deepStrictEqual(await is([ans('m4u01s1r01', true)], [ans('m4u01s1r01', true)]), [['1.1', false, 0, 1]]);   // right last week, right again today
  assert.deepStrictEqual(await is([ans('m4u01s1r01', false), ans('m4u01s1r01', false, 2)], [ans('m4u01s1r01', true)]), [['1.1', false, 0, 1]]);   // wrong twice, read the solution and went on; today from the first try again
  assert.deepStrictEqual(await is([ans('m4u01s1r01', false), ans('m4u01s1r01', false, 2)], [ans('m4u01s1r01', true, 3)]), [['1.1', true, 0, 1]]);   // wrong twice and left there; today it goes on, and that finishes the lesson
  assert.deepStrictEqual(await is([ans('m4u01s1r01', false)], [ans('m4u01s1r01', true, 2)]), [['1.1', true, 0, 1]]);
  assert.deepStrictEqual(await is([], [ans('m4u01s1r01', true)]), [['1.1', true, 0, 1]]);
  assert.deepStrictEqual(await is([ans('m4u01s2r01', true), ans('m4u01s2r02', true)], [ans('m4u01s2r01', true), ans('m4u01s2r03', true)]), [['1.2', true, 0, 2]]);   // one again, and the last one for the first time
  assert.ok(asks.some(x => x.includes(`at=lte.${from}`) && x.includes('props->>q=in.(m4u01s1r01)')), asks.join('\n'));   // only the required questions of today are looked up
  // answered outside its lesson: a review card, Target practice, "Fix the gaps". The lesson does not know about it: it finishes nothing, and it takes no completion away (Codex, 31 Dec 2026, DAY-APART-01)
  const apart = (...a) => { const e = ans(...a); e.props.apart = 1; return e; }, X = 'm4u01s1r01', other = ans(X, true, 1, 'stage14-unit02');
  for (const [before, today, finished] of [[[other], [ans(X, true)], true], [[apart(X, true)], [ans(X, true)], true], [[], [apart(X, true)], false], [[], [apart(X, true), ans(X, true)], true], [[ans(X, true)], [apart(X, true), ans(X, true)], false], [[other, ans(X, true)], [ans(X, true)], false], [[], [other], false], [[], [other, ans(X, true)], true]])
    assert.deepStrictEqual(await is(before, today), [['1.1', finished, 0, 1]], JSON.stringify([before, today]));
  for (const [lang, again] of [['en', /finish|complete/i], ['vi', /xong bài|hoàn thành bài/i]]) { const words = async before => { const m = view({ kind: 'daily_report', to_email: 'a@x.dev', data: await day(before, [ans('m4u01s1r01', true)], lang) }); return m.subject + '\n' + m.text; };
    assert.match(await words([]), again); assert.doesNotMatch(await words([ans('m4u01s1r01', true)]), again); }
});
await t('two letters side by side: what is finished after the last minute of the first one stands in the second one only, also when the first one is made late or sent again', async () => {   // Codex, 31 Dec 2026 (DAY-CUT-01)
  const U = 'stage14-unit01', CUT = Date.parse('2026-12-29T14:07:00Z'), iso = s => new Date(CUT + s * 1000).toISOString(), H = 3600, at = (s, e) => ({ at: iso(s), ...e }), X = 'm4u01s1r01';
  const db = (log, clock, saved, pace) => async p => { const u = new URL('http://db/' + p), q = u.searchParams, all = k => q.getAll(k), t = u.pathname.slice(1), now = CUT + clock.s * 1000, here = log.filter(e => Date.parse(e.at) <= now); clock.s += pace;   // what the database holds when the letter is made
    if (t === 'progress') return [{ unit: U, state: saved(log.filter(e => Date.parse(e.save || e.at) <= now)) }]; if (t === 'attempts') return here.filter(e => e.paper).map(e => ({ unit: U, pct: 90, passed: true, finalised_at: e.at })); if (t !== 'events') return [];
    const ids = k => { const m = /^in\.\((.*)\)$/.exec(q.get(k) || ''); return m && m[1].split(','); }, names = ids('name') || [String(q.get('name')).slice(3)], qs = ids('props->>q'), secs = ids('props->>sec');
    return here.filter(e => names.includes(e.name) && all('at').every(b => (b.startsWith('gt.') ? e.at > new Date(b.slice(3)).toISOString() : e.at <= new Date(b.slice(4)).toISOString())) && (!qs || qs.includes(e.props.q)) && (!secs || secs.includes(e.props.sec))); };
  const saved = here => ({ video: Object.fromEntries(['1.1', '1.2', '1.3'].filter(s => here.some(e => e.props && e.props.sec === s)).map(s => [s, { completed: true }])), items: done(...new Set(here.filter(e => e.name === 'answer' && !e.props.apart && (e.props.ok || e.props.try > 1)).map(e => e.props.q))) });
  const letter = async (log, day, made, pace = 0, clock = { s: day * 24 * H + made, waits: 0 }) => { const d = await facts({ kind: 'daily_report', learner_id: 'L', data: { site: 'https://x.dev', from: iso((day - 1) * 24 * H), until: iso(day * 24 * H) } }, db(log, clock, saved, pace), async () => reply(PACK), async ms => { clock.s += ms / 1000; clock.waits++; }); return d && [d.lessons.filter(l => l.done).map(l => l.id).join(), d.lessons.map(l => l.left).join(), d.next && (d.next.id || 'test')]; };
  const old = at(-30 * H, film('1.1')), last = at(3, ans(X, true)), other = at(-60, ans('m4u01s2r01', true));   // lesson 1.1: the film the day before, its last question three seconds after the cut
  for (const made of [0, 15, 60, 40 * H]) { const log = [old, at(-90, ans('m4u01s1r01', false)), other, at(3, ans(X, true, 2))]; assert.deepStrictEqual(await letter(log, 0, made), ['', '1,2', '1.1'], `made ${made} s after the cut`); assert.deepStrictEqual(await letter(log, 1, made), ['1.1', '0', '1.2'], `the next one, made ${made} s after its cut`); }
  for (const [name, log, first, second] of [
    ['finished just before the cut, practised after it', [old, at(-5, ans(X, true)), at(4, ans(X, true))], ['1.1', '0', '1.2'], ['', '0', '1.2']],
    ['wrong twice and gone on before the cut, from the first try again after it', [old, at(-9, ans(X, false)), at(-5, ans(X, false, 2)), at(4, ans(X, true))], ['1.1', '0', '1.2'], ['', '0', '1.2']],
    ['a review card after the cut takes nothing away', [old, at(-5, ans(X, true)), at(4, { name: 'answer', props: { ...ans(X, true).props, apart: 1 } })], ['1.1', '0', '1.2'], ['', '0', '1.2']],
    ['the film is the last thing, and it ends after the cut', [at(-9, ans(X, true)), at(6, film('1.1'))], ['', '0', '1.1'], ['1.1', '0', '1.2']],
    ['the film seen to its end again after the cut (a second tab that did not know)', [old, at(-5, ans(X, true)), at(6, film('1.1'))], ['1.1', '0', '1.2'], ['', '0', '1.2']]])   // DAY-FILM-01
    for (const made of [0, 15, 40 * H]) assert.deepStrictEqual([await letter(log, 0, made), await letter(log, 1, made)], [first, second], `${name}, made ${made} s after the cut`);
  for (let x = 0.5; x < 12; x++) for (const [log, first, second] of [[[old, at(-90, ans('m4u01s1r01', false)), other, at(x, ans(X, true, 2))], ['', '1,2', '1.1'], ['1.1', '0', '1.2']], [[at(-9, ans(X, true)), at(x, film('1.1'))], ['', '0', '1.1'], ['1.1', '0', '1.2']]])
    assert.deepStrictEqual([await letter(log, 0, 0, 1), await letter(log, 1, 0, 1)], [first, second], `the child goes on while the letter is made, a second for each reading: ${x} s after the cut`);   // DAY-CUT-RACE-01
  // the work is saved, and the answer that belongs to it is told seconds later (DAY-CUT-SPLIT-01, Codex, 1 Jan 2027): the letter waits once, and only then
  for (const [save, tell, waits] of [[1.5, 4.5, 1], [0.5, 11, 1], [3, 3.5, 0]]) for (const [log, first, second] of [[[old, at(-90, ans('m4u01s1r01', false)), other, { ...at(tell, ans(X, true, 2)), save: iso(save) }], ['', '1,2', '1.1'], ['1.1', '0', '1.2']], [[at(-9, ans(X, true)), { ...at(tell, film('1.1')), save: iso(save) }], ['', '0', '1.1'], ['1.1', '0', '1.2']]]) {
    const clock = { s: 1, waits: 0 }; assert.deepStrictEqual([await letter(log, 0, 0, 0.7, clock), await letter(log, 1, 0, 0.7)], [first, second], `saved ${save} s and told ${tell} s after the cut`); assert.strictEqual(clock.waits, waits); }
  const quiet = { s: 60, waits: 0 }; assert.deepStrictEqual(await letter([old, at(-5, ans(X, true)), other], 0, 0, 0, quiet), ['1.1', '0,2', '1.2']); assert.strictEqual(quiet.waits, 0);   // everything is told: no letter waits
  const lost = { s: 60, waits: 0 }; assert.deepStrictEqual(await letter([at(-5, ans(X, true)), { at: iso(9e6), save: iso(-30 * H), name: 'video_complete', props: { sec: '1.1', unit: U } }], 0, 0, 0, lost), ['1.1', '0', '1.2']); assert.strictEqual(lost.waits, 1);   // work from before answers were told, or told without a network: it still counts
  const whole = [film('1.1'), film('1.2'), film('1.3'), ...['m4u01s1r01', 'm4u01s2r01', 'm4u01s2r02', 'm4u01s2r03', 'm4u01s3r01', 'm4u01s3r02'].map(q => ans(q, true))].map(e => at(-60, e));
  assert.deepStrictEqual((await letter([...whole, at(5, { paper: 1 })], 0, 15))[2], 'test');   // the Unit Test is passed after the cut: in this letter it is still the next thing to do
});
await t('work of the evening before, after the last letter, is not called today\'s', async () => {   // DAY-EVE-01
  const U = 'stage14-unit01', make = async (at, lang) => { const d = await facts({ kind: 'daily_report', learner_id: 'L', data: { lang, name: 'An', site: 'https://x.dev', unsub: 'tok', day: '2026-12-29', from: '2026-12-28T14:07:00Z', until: '2026-12-29T14:07:00Z' } },
    async p => (p.startsWith('events') ? (p.includes('at=gt.') && p.includes('at=lte.') ? at.map(x => ({ at: x, ...ans('m4u01s1r01', true) })) : []) : p.startsWith('progress') ? [{ unit: U, state: { video: { 1.1: { completed: true } }, items: done('m4u01s1r01') } }] : []), async () => reply(PACK)); return view({ kind: 'daily_report', to_email: 'a@x.dev', data: d }); };
  for (const [lang, today, eve] of [['vi', /hôm nay/i, /tối qua/i], ['en', /\btoday\b(?!’)/i, /yesterday evening/i]]) for (const [at, late] of [[['2026-12-28T15:00:00Z'], true], [['2026-12-28T15:00:00Z', '2026-12-29T09:00:00Z'], false], [['2026-12-29T09:00:00Z'], false]]) {   // 22:00 the day before, 16:00 on the day
    const m = await make(at, lang), x = m.subject + '\n' + m.text; assert.match(x, late ? eve : today); assert.doesNotMatch(x, late ? today : eve); }
});
await t('a Unit Test that waits for its marker is not the next thing to do', async () => {   // DAY-WAIT-01
  const U = 'stage14-unit01', state = { video: { 1.1: { completed: true }, 1.2: { completed: true }, 1.3: { completed: true } }, items: done('m4u01s1r01', 'm4u01s2r01', 'm4u01s2r02', 'm4u01s2r03', 'm4u01s3r01', 'm4u01s3r02') };
  const next = async at => (await facts({ kind: 'daily_report', learner_id: 'L', data: { site: 'https://x.dev', from: '2026-12-28T14:07:00Z', until: '2026-12-29T14:07:00Z' } }, async p => (p.startsWith('events') ? (p.includes('at=gt.') && p.includes('at=lte.') ? [ans('m4u01s2p01', true)] : []) : p.startsWith('progress') ? [{ unit: U, state }]
    : p.startsWith('attempts') && !p.includes('status=eq.final') ? [{ unit: U, status: 'pending', pct: null, passed: null, created_at: at, finalised_at: null }] : []), async () => reply(PACK))).next;
  assert.deepStrictEqual([await next('2026-12-29T10:00:00Z'), await next('2026-12-29T15:00:00Z')], [null, { test: 1 }]);   // handed in before, after the last minute of the letter
});
await t('nine lessons on one day: the finished one stays in the letter, also when it is the only one without a mistake', async () => {   // DAY-NINE-01
  const P = { ...PACK, sections: Array.from({ length: 10 }, (_, i) => ({ id: `1.${i + 1}`, title: 'L', stops: [], req: [Q(`q${i + 1}`)], prac: [], adv: [] })) }, U = 'stage14-unit01';
  const d = dayFacts({ events: [film('1.10'), ans('q10', true), ...P.sections.slice(0, 9).map((s, i) => ans(`q${i + 1}`, false))], states: { [U]: { video: { '1.10': { completed: true } }, items: done('q10') } }, packs: { [U]: P } });
  assert.deepStrictEqual([d.lessons.filter(l => l.done).map(l => l.id), d.lessons.length], [['1.10'], 9]);
});
await t('a question that no lesson file has is counted and names no lesson; a film names its own', async () => {
  const day = packs => { const d = dayFacts({ events: [ans('m4u01s2r01', false), ans('bank-7', true), film('1.3')], states: {}, papers: [], packs }); return [d.answered, d.first, d.courses, d.lessons.map(l => l.id), d.fixes.map(f => f.id)]; };
  assert.deepStrictEqual(day({}), [2, 1, [14], ['1.3'], []]);
  assert.deepStrictEqual(day({ 'stage14-unit01': null, 'stage14-unit02': PACK }), [2, 1, [14], ['1.3'], []]);   // some films are used in two lessons: without the file of the open unit nobody knows which
  assert.deepStrictEqual(day({ 'stage14-unit01': PACK }), [2, 1, [14], ['1.2', '1.3'], ['1.2']]);
});
await t('a review card of another unit, "Fix the gaps" of another Stage: their own subject, unit, lesson and goal; nothing is finished by them', async () => {
  const OLD = { unit: { n: 2, title: 'Shapes' }, objectives: { O1: { t: 'Name the solids.' } }, sections: [{ id: '2.1', title: 'Solids', stops: [], req: [Q('m3u02s1r01', { obj: 'O1' })], prac: [], adv: [], rd: { title: 'T', paras: ['p'], first: Q('m3u02s1e01', { obj: 'O1' }), close: [], lang: [], write: Q('m3u02s1e08') } }] };
  const all = { video: { 1.1: { completed: true } }, items: done('m4u01s1r01') }, packs = { 'stage14-unit02': { ...PACK, sections: [{ id: '2.1', title: 'Adding', stops: [], req: [Q('m4u02s1r01')], prac: [], adv: [] }] }, 'stage14-unit01': PACK, 'stage13-unit02': OLD }, open = 'stage14-unit02';
  let d = dayFacts({ events: [ans('m4u01s1r01', true, 1, open)], states: { 'stage14-unit01': all, [open]: {} }, packs });
  assert.deepStrictEqual([d.lessons.map(l => [l.code, l.n, l.id, l.done, l.q]), d.next], [[[14, 1, '1.1', false, 1]], { id: '2.1', t: 'Adding' }]);   // that lesson was finished weeks ago
  d = dayFacts({ events: [ans('m3u02s1r01', false, 1, open)], states: { [open]: {} }, packs });
  assert.deepStrictEqual([d.courses, d.lessons, d.fixes, d.next], [[13], [{ code: 13, n: 2, ut: 'Shapes', id: '2.1', t: 'Solids', film: false, read: false, done: false, left: 0, q: 1 }], [{ code: 13, id: '2.1', t: 'Solids', goal: 'Name the solids.', wrong: 1, eg: ['Work out m3u02s1r01.'] }], null]);
  d = dayFacts({ events: [ans('m3u02s1e01', false, 1, 'stage13-unit02')], states: {}, packs }); assert.deepStrictEqual(d.fixes, [{ code: 13, id: '2.1', t: 'Solids', goal: 'Name the solids.', wrong: 1, eg: [] }]);   // a question about a text: its goal, not its words
});
await t('fifteen review cards do not push out the lesson that was finished, and the files of the wrong answers come first', async () => {
  const U = n => `stage14-unit${String(n).padStart(2, '0')}`, P = n => ({ ...PACK, unit: { n, title: 'U' + n }, sections: [{ id: n + '.1', title: 'L' + n, stops: [], req: [Q(`m4u${String(n).padStart(2, '0')}s1r01`)], prac: [], adv: [] }] }), id = n => P(n).sections[0].req[0].id, units = Array.from({ length: 12 }, (_, i) => i + 1);
  const events = [film('12.1', U(12)), ans(id(12), true, 1, U(12)), ...units.slice(0, 11).map(n => ans(id(n), n < 10, 1, U(12)))], progress = units.map(n => ({ unit: U(n), state: { video: { [n + '.1']: { completed: true } }, items: done(id(n)) } }));
  const d = await facts({ kind: 'daily_report', learner_id: 'L', data: { site: 'https://x.dev' } }, async p => (p.startsWith('events') ? events : p.startsWith('progress') ? progress.filter(r => p.includes(r.unit)) : []), async u => reply(P(Number(u.slice(-7, -5)))));
  assert.deepStrictEqual([d.answered, d.lessons.length, d.lessons.filter(l => l.done).map(l => l.id), d.fixes.map(f => [f.id, f.t])], [12, 8, ['12.1'], [['10.1', 'L10'], ['11.1', 'L11']]]);
});
await t('every question of every course, asked alone: its own subject, Stage, unit, lesson and goal, in its unit and away from it', async () => {   // red: a question stands in a unit that its number does not name, and fileOf (day.js) does not know it
  const dir = new URL('../web/content/', import.meta.url), P = Object.fromEntries(fs.readdirSync(dir).filter(f => /^stage\d+-unit\d+\.json$/.test(f)).map(f => [f.slice(0, -5), JSON.parse(fs.readFileSync(new URL(f, dir)))])), lost = []; let n = 0;
  for (const [unit, p] of Object.entries(P)) for (const s of p.sections) {
    const code = Number(/\d+/.exec(unit)[0]), away = unit === 'stage14-unit01' ? 'stage7-unit01' : 'stage14-unit01', rd = s.rd ? [s.rd.first, ...s.rd.close, ...s.rd.lang, s.rd.write] : [];
    const cards = ['req', 'prac', 'adv', 'more', 'ext', 'reserve'].flatMap(k => s[k] || []);   // review cards, target practice and "Fix the gaps" ask these, also while another unit is open
    for (const [open, q] of [...[...cards, ...rd, ...(s.grq || []), ...(s.retired || []), ...s.stops.map(x => x.q)].map(q => [unit, q]), ...cards.map(q => [away, q])]) {
      const d = await facts({ kind: 'daily_report', learner_id: 'L', data: { site: 'https://x.dev' } }, async x => (x.startsWith('events') ? [ans(q.id, false, 1, open)] : []), async u => reply(P[u.slice(22, -5)])), l = d.lessons[0] || {}, f = d.fixes[0] || {}; n++;
      if (d.lessons.length !== 1 || l.code !== code || l.n !== p.unit.n || l.id !== s.id || l.t !== s.title || f.goal !== p.objectives[q.obj].t || String(d.courses) !== String(code)) lost.push(`${q.id} of ${unit} ${s.id}${open === unit ? '' : ', asked from another unit'}`);
    }
  }
  assert.deepStrictEqual(lost.slice(0, 12), []); assert.ok(n > 90000, String(n));
});
await t('the letter of the day from the database to the mailbox', async () => {
  const base = { lang: 'vi', name: 'An', to: 'Mai', stage: 4, site: 'https://x.dev', unsub: 'tok', trial: true };
  start({ events: [film('1.2'), ans('m4u01s2r01', false), ans('m4u01s2r01', false, 2), ans('m4u01s2r02', true), ans('m4u01s2r03', true)], progress: [{ unit: 'stage14-unit01', state: { video: { 1.2: { completed: true } }, items: done('m4u01s2r01', 'm4u01s2r02', 'm4u01s2r03') } }],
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
