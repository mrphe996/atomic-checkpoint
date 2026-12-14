// node tests/test_mailer.mjs — the mailer with a fake database and a fake Resend
import assert from 'node:assert';
import { flush } from '../supabase/functions/mailer/mailer.js';

const rows = [{ id: 1, to_email: 'a@x.dev', subject: 'S1', body: 'B1', status: 'queued' }, { id: 2, to_email: 'bad', subject: 'S2', body: 'B2', status: 'queued' }];
const mails = [];
const fake = async (url, o = {}) => {
  const ok = (j) => ({ ok: true, json: async () => j, text: async () => JSON.stringify(j) });
  if (url.startsWith('https://api.resend.com')) { const m = JSON.parse(o.body); mails.push(m); return m.to[0] === 'bad' ? { ok: false, status: 422, text: async () => 'invalid to' } : ok({ id: 'r1' }); }
  const id = Number((url.match(/id=eq\.(\d+)/) || [])[1]);
  if (!o.method) return ok(rows.filter(r => r.status === 'queued'));
  const r = rows.find(x => x.id === id);
  if (url.includes('status=eq.queued') && r.status !== 'queued') return ok([]);
  Object.assign(r, JSON.parse(o.body)); return ok([r]);
};
const env = (v) => (k) => v[k] || '';

assert.deepStrictEqual(await flush(env({}), fake), { skipped: 'no RESEND_API_KEY / MAIL_FROM' });
assert.strictEqual(mails.length, 0);
const out = await flush(env({ RESEND_API_KEY: 'k', MAIL_FROM: 'Camday <hi@camday.academy>', SUPABASE_URL: 'http://db' }), fake);
assert.deepStrictEqual(out, { sent: 1, failed: 1 });
assert.strictEqual(rows[0].status, 'sent'); assert.ok(rows[0].sent_at);
assert.strictEqual(rows[1].status, 'failed'); assert.match(rows[1].error, /resend 422/);
assert.deepStrictEqual(mails[0], { from: 'Camday <hi@camday.academy>', to: ['a@x.dev'], subject: 'S1', text: 'B1' });
assert.deepStrictEqual(await flush(env({ RESEND_API_KEY: 'k', MAIL_FROM: 'x' }), fake), { sent: 0, failed: 0 });   // nothing sent twice
console.log('mailer ok');

// templated rows: the weekly report is rendered as HTML + text from its data
import { view } from '../supabase/functions/mailer/mailer.js';
const v = view({ id: 9, kind: 'weekly_report', data: { lang: 'en', name: 'Ann', mins: 30, lessons: 1, questions: 5, tests: [], courses: [], unsub: 't', site: 'https://x.dev' } });
assert.ok(v.html.includes('<html') && v.text.includes("Ann's week on Camday") && v.text.includes('https://x.dev/#unsub-t'));
assert.deepStrictEqual(view({ id: 10, kind: 'unit_complete', data: null, body: 'B' }), {});
console.log('mailer templates ok');
