// node tests/test_tutor.mjs — Tutor Camday with a fake database and a fake model
import assert from 'node:assert';
import { handle } from '../supabase/functions/tutor/tutor.js';

const L = '11111111-2222-3333-4444-555555555555';
const mk = ({ enrolled = true, plans, term = '12m', open = false, used = 0, model = true, yes = ['ai_text'] } = {}) => {
  const calls = { model: [], marks: 0 };
  const ok = (j, status = 200) => ({ ok: true, status, json: async () => j });
  const f = async (url, o = {}) => {
    if (url.endsWith('/auth/v1/user')) return o.headers.Authorization === 'Bearer good' ? ok({ id: 'u1' }) : { ok: false, status: 401 };
    if (url.endsWith('/rpc/ai_door')) return ok('key');
    if (url === 'https://camday.academy/ai') { calls.model.push(JSON.parse(o.body)); return model ? ok({ choices: [{ message: { content: JSON.stringify({ draft: 'the answer is 5/6', reply: 'What do you\nknow already?' }) } }] }) : { ok: false, status: 429 }; }
    const p = url.split('/rest/v1/')[1];
    if (p.startsWith('learners?')) return ok(p.includes(`id=eq.${L}`) ? [{ id: L, nickname: 'Minh', certificate_name: 'Trần Nhật Minh' }] : []);
    if (p === 'rpc/may') return ok(yes.includes(JSON.parse(o.body).p_kind));
    if (p.startsWith('enrolments?')) return ok(plans || (enrolled ? [{ stage: 17, term, expires_at: null }] : []));
    if (p.startsWith('testers?')) return ok([]);
    if (p.startsWith('test_starts?')) return ok(open ? [{ unit: 'stage17-unit02', form: 'A', started_at: new Date().toISOString() }] : []);
    if (p.startsWith('attempts?')) return ok([]);
    if (p.startsWith('ai_marks?')) return ok(Array.from({ length: used }, (_, i) => ({ id: i })));
    if (p === 'ai_marks') { calls.marks++; return ok(null, 201); }
    throw new Error('unexpected ' + p);
  };
  return { f, calls };
};
const env = (v) => (k) => v[k] || '';
const E = env({ SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 's', SUPABASE_ANON_KEY: 'a' });
const q = { learnerId: L, stage: 17, topic: 'Fractions', goal: 'Add fractions', question: 'How do I add 1/2 + 1/3?', history: [] };

assert.deepStrictEqual(await handle('Bearer good', q, env({}), mk().f), [200, { via: 'none', reason: 'off' }]);
assert.strictEqual((await handle('Bearer bad', q, E, mk().f))[0], 401);
assert.strictEqual((await handle('Bearer good', { ...q, learnerId: '99999999-2222-3333-4444-555555555555' }, E, mk().f))[0], 403);
assert.strictEqual((await handle('Bearer good', { ...q, question: '' }, E, mk().f))[0], 400);
assert.deepStrictEqual(await handle('Bearer good', q, E, mk({ enrolled: false }).f), [200, { via: 'none', reason: 'not_enrolled' }]);
assert.deepStrictEqual(await handle('Bearer good', q, E, mk({ term: '6m' }).f), [200, { via: 'none', reason: 'plan' }]);   // the 6-month plan has no Tutor
const ended = new Date(Date.now() - 3e5).toISOString();   // the row still says active: the job that ends plans comes once an hour (PLAN-END-01)
assert.deepStrictEqual(await handle('Bearer good', q, E, mk({ plans: [{ stage: 17, term: '12m', expires_at: ended }, { stage: 7, term: '12m', expires_at: null }] }).f), [200, { via: 'none', reason: 'not_enrolled' }]);
let m = mk({ open: true });
assert.deepStrictEqual(await handle('Bearer good', q, E, m.f), [200, { via: 'none', reason: 'test' }]);   // a test is open: no help
assert.strictEqual(m.calls.model.length, 0);
assert.deepStrictEqual(await handle('Bearer good', q, E, mk({ used: 30 }).f), [200, { via: 'none', reason: 'limit' }]);
assert.deepStrictEqual(await handle('Bearer good', q, E, mk({ model: false }).f), [200, { via: 'none', reason: 'model' }]);
m = mk({ used: 3 });
assert.deepStrictEqual(await handle('Bearer good', q, E, m.f), [200, { via: 'ai', reply: 'What do you\nknow already?', left: 26 }]);
assert.strictEqual(m.calls.marks, 1);
assert.match(m.calls.model[0].messages[0].content, /Mathematics/); assert.match(m.calls.model[0].messages[0].content, /never give the final answer straight away/);
assert.match(m.calls.model[0].messages[1].content, /Learner's new message: How do I add 1\/2 \+ 1\/3\?/);
assert.doesNotMatch(JSON.stringify(await handle('Bearer good', q, E, mk().f)), /5\/6/, 'the rough work of the model stays on the server');
// no yes from the family: nothing leaves Camday, whatever the plan; a yes to photos is not a yes to words
for (const yes of [[], ['ai_photo', 'voice']]) { m = mk({ yes }); assert.deepStrictEqual(await handle('Bearer good', q, E, m.f), [200, { via: 'none', reason: 'consent' }]); assert.strictEqual(m.calls.model.length, 0); }
// own names, addresses and phone numbers stay here; the maths does not change
m = mk(); await handle('Bearer good', { ...q, question: 'I am Minh (tran nhật minh), call 0912 345 678 or +84912345678, mail minh.t@school.edu.vn. Is 0.333333333 the same as 1/3 and 1234567890 even?', history: [{ r: 'u', t: 'Minh here' }] }, E, m.f);
const told = m.calls.model[0].messages[1].content;
assert.match(told, /I am \[name\] \(\[name\]\), call \[phone\] or \[phone\], mail \[email\]\.? Is 0\.333333333 the same as 1\/3 and 1234567890 even\?/); assert.match(told, /Learner: \[name\] here/);
console.log('tutor ok');
