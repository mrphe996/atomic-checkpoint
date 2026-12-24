// node tests/test_org.mjs — the `org` edge function: usernames, passwords, seat limit, who may do what
import assert from 'node:assert/strict';
import { handle, username, uniqueLogin, password } from '../supabase/functions/org/org.js';

assert.equal(username('Nguyễn Văn Đức'), 'duc.nguyen');
assert.equal(username('  An  '), 'an');
assert.equal(username('Trần Thị Mai Anh'), 'anh.tran');
assert.equal(uniqueLogin('an.nguyen', new Set(['an.nguyen'])), 'an.nguyen2');
assert.equal(uniqueLogin('an.nguyen', new Set(['an.nguyen', 'an.nguyen2'])), 'an.nguyen3');
for (let i = 0; i < 50; i++) assert.match(password(), /^[abcdefghjkmnpqrstuvwxyz23456789]{8}$/);

// a tiny fake of the Supabase REST + auth API
function fake({ role = 'manager', used = 49, seats = 50, admin = false } = {}) {
  const calls = [], consents = [];
  const f = async (url, o = {}) => {
    const u = String(url), method = o.method || 'GET'; calls.push(method + ' ' + u.replace('http://x', ''));
    const ok = b => ({ ok: true, status: 200, json: async () => b });
    if (method === 'POST' && u.endsWith('/rest/v1/consents')) consents.push(...JSON.parse(o.body));
    if (((o.headers || {}).Prefer || '') === 'return=minimal') return { ok: true, status: 201, json: async () => { throw new SyntaxError('Unexpected end of JSON input'); } };   // as PostgREST answers
    if (u.endsWith('/auth/v1/user')) return ok({ id: 'me', email: 'head@school.vn' });
    if (u.includes('/rest/v1/profiles')) return ok([{ role: admin ? 'admin' : 'parent' }]);
    if (u.includes('/rest/v1/org_members')) return ok(role ? [{ org_id: 1, role }] : []);
    if (u.includes('/rest/v1/orgs?')) return ok([{ id: 1, name: 'ABC School', seats, slug: 'abc', country: 'VN', status: 'active', expires_at: new Date(Date.now() + 864e5).toISOString() }]);
    if (u.includes('/rest/v1/org_classes')) return ok([{ id: 5, org_id: 1, stage: 7, teacher_id: 't1' }]);
    if (u.includes('/rest/v1/learners?user_id=')) return ok([{ id: 'l1' }]);
    if (u.includes('/rest/v1/learners?') && method === 'GET') return ok(Array.from({ length: used }, (_, i) => ({ login: 'kid' + i })));
    if (u.includes('/auth/v1/admin/users') && method === 'POST') return { ok: true, status: 200, json: async () => ({ id: 'u' + calls.length }) };
    return { ok: true, status: 201, json: async () => null };
  };
  return { f, calls, consents };
}
const env = k => ({ SUPABASE_URL: 'http://x', SUPABASE_SERVICE_ROLE_KEY: 'svc', SUPABASE_ANON_KEY: 'anon' })[k] || '';

{ // seat limit: nothing is created when the batch does not fit
  const { f, calls } = fake({ used: 49, seats: 50 });
  const [st, out] = await handle('Bearer t', { action: 'add_students', class_id: 5, names: ['An Nguyen', 'Binh Tran'], consent: true }, env, f);
  assert.equal(st, 409); assert.equal(out.error, 'seats_full');
  assert.ok(!calls.some(c => c.startsWith('POST /auth/v1/admin/users')), 'no login was created');
}
{ // fits: two logins, the duplicate name numbered
  const { f, calls, consents } = fake({ used: 0 });
  assert.equal((await handle('Bearer t', { action: 'add_students', class_id: 5, names: ['Nguyễn An'] }, env, f))[1].error, 'consent_first', 'the school answers for the parents\' yes');
  assert.ok(!calls.some(c => c.startsWith('POST')), 'and nothing is made before it');
  const [st, out] = await handle('Bearer t', { action: 'add_students', class_id: 5, names: ['Nguyễn An', 'Nguyen An', ' '], consent: true, version: 'v1' }, env, f);
  assert.equal(st, 200); assert.deepEqual(out.students.map(s => s.login), ['an.nguyen@abc', 'an.nguyen2@abc']);
  assert.equal(calls.filter(c => c.startsWith('POST /auth/v1/admin/users')).length, 2);
  assert.deepEqual(consents.slice(0, 6).map(c => [c.kind, c.given]), [['terms', true], ['privacy', true], ['parental_consent', true], ['ai_text', false], ['ai_photo', false], ['voice', false]]);
  assert.deepEqual([consents[0].actor, consents[0].who, consents[0].version, consents.length], ['school', 'ABC School <head@school.vn>', 'v1', 12]);
}
{ // a teacher cannot add students, a stranger cannot do anything, only a Camday admin opens an org
  assert.equal((await handle('Bearer t', { action: 'add_students', class_id: 5, names: ['A B'] }, env, fake({ role: 'teacher' }).f))[0], 403);
  assert.equal((await handle('Bearer t', { action: 'reset_password', learner_id: '00000000-0000-0000-0000-000000000000' }, env, fake({ role: null }).f))[0], 403);
  assert.equal((await handle('Bearer t', { action: 'create_org', name: 'X School', kind: 'school', seats: 60, term: '12m', subjects: ['sci'], slug: 'xschool', manager_email: 'a@b.co' }, env, fake().f))[0], 403);
  assert.equal((await handle('Bearer t', { action: 'create_org', name: 'X School', kind: 'school', seats: 40, term: '12m', subjects: ['sci'], slug: 'xschool', manager_email: 'a@b.co' }, env, fake({ admin: true }).f))[1].error, 'bad_request');
  assert.equal((await handle('', { action: 'add_students' }, env, fake().f))[0], 401);
}
console.log('test_org ok');
