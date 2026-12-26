// node tests/test_account.mjs — the copy of a family's data holds every table and also the letters without a learner
import assert from 'node:assert';
Object.assign(process.env, { SUPABASE_URL: 'http://db', SUPABASE_ANON_KEY: 'a', SUPABASE_SERVICE_ROLE_KEY: 's' });
const { handle } = await import('../api/account.js');
const urls = []; const f = async (u, o = {}) => { urls.push([o.method || 'GET', u]); const b = /auth\/v1\/user/.test(u) ? { id: 'U', email: 'me+1@x.vn' } : /learners\?user_id/.test(u) ? [{ id: 'L' }] : /email_outbox\?learner_id=is\.null/.test(u) ? [{ kind: 'code' }] : /email_outbox/.test(u) ? [{ kind: 'weekly_report' }] : []; return { ok: true, status: 200, json: async () => b, text: async () => JSON.stringify(b) }; };
const [s, out] = await handle({ method: 'GET', headers: { authorization: 'Bearer t' }, query: { export: '1' } }, f);
assert.equal(s, 200); assert.deepEqual(out.email_outbox.map(x => x.kind), ['weekly_report', 'code']); assert.ok(urls.some(([, u]) => u.includes('to_email=eq.me%2B1%40x.vn'))); assert.deepEqual(Object.keys(out).filter(k => k === 'ai_marks' || k === 'bank_txns' || k === 'enrolments').length, 3); console.log('account ok');
