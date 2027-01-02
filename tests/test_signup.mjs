// node tests/test_signup.mjs — sign-up, the four age groups, codes and permissions with a fake database (EDGE=1: the deployed build)
import assert from 'node:assert/strict';
Object.assign(process.env, { SUPABASE_URL: 'https://condufamthngjudcdtgs.supabase.co', SUPABASE_ANON_KEY: 'a', SUPABASE_SERVICE_ROLE_KEY: 'service' });
if (process.env.EDGE) { globalThis.self = globalThis; globalThis.Deno = { env: { get: k => process.env[k] } }; }
const { handle } = await import(process.env.EDGE ? '../supabase/functions/_shared/signup.js' : '../api/signup.js');

const { default: CORE } = await import('../shared/signup-core.js'), HOME = '@home.camday.academy';
const T = { users: [], learners: [], consents: [], email_outbox: [], codes: {} }, res = (s, b) => ({ ok: s < 400, status: s, json: async () => b, text: async () => (b == null ? '' : JSON.stringify(b)) });
let broken = false, noMail = false;
const f = async (url, o = {}) => {
  const u = new URL(url), p = u.pathname, m = o.method || 'GET', body = o.body ? JSON.parse(o.body) : null, q = k => (u.searchParams.get(k) || '').replace(/^eq\./, '');
  if (p === '/auth/v1/user') { const x = T.users.find(v => 'Bearer ' + v.id === o.headers.Authorization); return x ? res(200, x) : res(401, {}); }
  if (p === '/auth/v1/admin/users') { if (body.password === 'leaked-pass') return res(422, { code: 'weak_password', msg: 'Password is known to be weak', weak_password: { reasons: ['pwned'] } }); if (T.users.some(x => x.email === body.email)) return res(422, { msg: 'already registered' }); const x = { id: `00000000-0000-4000-8000-${String(T.users.length + 1).padStart(12, '0')}`, ...body }; T.users.push(x); return res(200, x); }
  if (m === 'PUT' && p.startsWith('/auth/v1/admin/users/')) { if (body.password === 'leaked-pass') return res(422, { code: 'weak_password', msg: 'Password is known to be weak', weak_password: { reasons: ['pwned'] } }); T.users.find(x => p.endsWith(x.id)).password = body.password; return res(200, {}); }
  if (p.startsWith('/auth/v1/admin/users/')) { T.users = T.users.filter(x => !p.endsWith(x.id)); return res(200, {}); }
  if (p === '/rest/v1/rpc/code_new') { if (T.codes[body.p_email] && T.codes[body.p_email].fresh) return res(200, 'wait'); T.codes[body.p_email] = { h: body.p_hash, fresh: true }; return res(200, 'ok'); }
  if (p === '/rest/v1/rpc/code_check') { const c = T.codes[body.p_email], ok = !!c && !c.over && c.h === body.p_hash; if (ok) c.over = true; return res(200, ok); }
  if (p === '/rest/v1/rpc/email_account') { const x = T.users.find(v => v.email === body.p_email); return res(200, x ? { id: x.id, at: x.at || new Date().toISOString() } : null); }
  if (p === '/rest/v1/rpc/family_of') return res(200, T.users.filter(x => x.email === body.p_email || (x.app_metadata || {}).contact === body.p_email).map(x => ({ id: x.id, at: x.at || new Date().toISOString(), login: x.email.replace(HOME, ''), to: (x.app_metadata || {}).contact || x.email, name: (T.learners.find(l => l.user_id === x.id) || {}).nickname || null })));
  if (p === '/rest/v1/rpc/email_used') return res(200, T.users.some(x => x.email === body.p_email));
  const t = p.replace('/rest/v1/', '');
  if (t === 'email_codes' && m === 'PATCH') { const c = T.codes[q('email')], hit = !!c && c.h === q('code_hash'); if (hit) c.h = body.code_hash; return res(200, hit ? [{ email: q('email') }] : []); }   // one statement, as in the database
  if (m === 'POST') { if (broken && t === 'consents' || noMail && t === 'email_outbox' && body.kind === 'welcome') return res(500, 'x'); const rows = [].concat(body).map((r, i) => ({ id: t === 'learners' ? `10000000-0000-4000-8000-${String(T[t].length + 1 + i).padStart(12, '0')}` : T[t].length + 1 + i, ...r })); T[t].push(...rows); return res(201, rows); }
  let rows = T[t].filter(r => (!u.searchParams.has('id') || r.id === q('id')) && (!u.searchParams.has('learner_id') || r.learner_id === q('learner_id')) && (!u.searchParams.has('kind') || r.kind === q('kind')) && (!u.searchParams.has('or') || u.searchParams.get('or').includes(r.user_id)));
  if (m === 'PATCH') { rows.forEach(r => Object.assign(r, body)); return res(204, null); }
  return res(200, t === 'consents' ? rows.slice().reverse().slice(0, 1) : rows);
};
const call = (body, token) => handle({ method: 'POST', headers: token ? { authorization: 'Bearer ' + token } : {}, body }, f);
const err = async (body, token) => { const [s, b] = await call(body, token); assert.ok(s >= 400, JSON.stringify([s, b])); return b.error; };
const verify = async email => { const [, c] = await call({ action: 'code', email }); assert.match(c.echo, /^\d{6}$/); const [s, b] = await call({ action: 'check', email, code: c.echo }); assert.equal(s, 200); T.codes[email].fresh = false; return b; };
const Y = new Date(Date.now() + 7 * 36e5).getUTCFullYear(), AGREE = { terms: true, data: true, parent: true };
const mum = (email, years, more) => ({ who: 'parent', email, name: 'Trần  Thị Mai', password: 'password123', child: 'Nguyễn  Minh An', birthYear: Y - years, stage: CORE.stages(Y - years)[1], grade: 'Year 3', version: 'v1', agree: AGREE, ...more });
const last = () => T.learners.at(-1), given = lid => Object.fromEntries(T.consents.filter(c => c.learner_id === lid).map(c => [c.kind, c.given]));

// the letter carries the code, nothing else is stored; a wrong or used code gives no ticket
assert.equal(await err({ action: 'code', email: 'bad' }), 'bad_email');
const [, c1] = await call({ action: 'code', email: 'Mum@x.vn' });
assert.ok(T.email_outbox.at(-1).to_email === 'mum@x.vn' && T.email_outbox.at(-1).body.includes(c1.echo) && !JSON.stringify(T.codes).includes(c1.echo));
assert.equal(await err({ action: 'code', email: 'mum@x.vn' }), 'code_wait');
assert.equal(await err({ action: 'check', email: 'mum@x.vn', code: c1.echo === '000000' ? '000001' : '000000' }), 'bad_code');
const [, ok] = await call({ action: 'check', email: 'mum@x.vn', code: c1.echo }); assert.equal(ok.taken, false);
assert.equal(await err({ action: 'check', email: 'mum@x.vn', code: c1.echo }), 'bad_code');

// nothing under 16 without a parent, an agreement and a checked address
assert.equal(await err({ ...mum('mum@x.vn', 10), who: undefined, ticket: ok.ticket }), 'who');
assert.equal(await err({ ...mum('mum@x.vn', 15), who: 'self', ticket: ok.ticket }), 'parent_first');
assert.equal(await err({ ...mum('mum@x.vn', 16), who: 'self', ticket: ok.ticket }), 'parent_first', 'the year of 16 needs a yes to "already 16"');
assert.equal(await err({ ...mum('mum@x.vn', 17), ticket: ok.ticket }), 'self_first');
assert.equal(await err({ ...mum('mum@x.vn', 16), turned16: true, ticket: ok.ticket }), 'self_first');
for (const k of ['terms', 'data', 'parent']) assert.equal(await err(mum('mum@x.vn', 10, { ticket: ok.ticket, agree: { ...AGREE, [k]: undefined } })), 'agree_first');
assert.equal(await err(mum('mum@x.vn', 10)), 'code_first');
assert.equal(await err(mum('dad@x.vn', 10, { ticket: ok.ticket })), 'code_first', 'the ticket belongs to one address');
assert.equal(await err(mum('mum@x.vn', 10, { ticket: '9999999999999.' + ok.ticket.split('.')[1] })), 'code_first', 'and to one time');
assert.equal((await handle({ method: 'POST', headers: {}, body: mum('mum@x.vn', 10, { ticket: ok.ticket }) }, f, Date.now() + 73e5))[1].error, 'code_first', 'two hours');
assert.equal(T.users.length + T.learners.length + T.consents.length, 0, 'no refusal left anything behind');

// 6: the parent decides; 7 and 15: waits for the child; just 16: on their own
let t = ok.ticket;
for (const [years, status] of [[6, 'approved'], [7, 'pending'], [15, 'pending'], [16, 'pending']]) {
  const email = `p${years}@x.vn`; t = (await verify(email)).ticket;
  assert.equal((await call(mum(email, years, { ticket: t, agree: { ...AGREE, ai_text: true, voice: 'yes' } })))[0], 201);
  const l = last(), u = T.users.at(-1);
  assert.deepEqual([l.user_id, l.nickname, l.certificate_name, l.consent_status, l.parent_email], [u.id, 'An', 'Nguyễn Minh An', status, null], String(years));
  assert.deepEqual([u.email, u.email_confirm, u.user_metadata.display_name], [email, true, 'Trần Thị Mai'], 'the account carries the adult\'s own details');
  assert.deepEqual(given(l.id), { terms: true, privacy: true, parental_consent: true, ai_text: true, ai_photo: false, voice: false, weekly_report: false, leaderboard: false }, 'only a real tick counts');
  const w = T.email_outbox.at(-1); assert.deepEqual([w.kind, w.to_email, w.learner_id, w.data], ['welcome', email, l.id, { email, reports: false }], 'the welcome letter, when the child is known');
  const row = T.consents.at(-1); assert.deepEqual([row.actor, row.who, row.method, row.version], ['parent', `Trần Thị Mai <${email}>`, 'code', 'v1']);
}
t = (await verify('teen@x.vn')).ticket;
assert.equal((await call({ who: 'self', turned16: true, email: 'teen@x.vn', name: 'Lê Minh Cam', password: 'password123', birthYear: Y - 16, stage: 9, agree: { terms: true, data: true, weekly_report: true }, ticket: t }))[0], 201);
assert.deepEqual([last().consent_status, last().nickname, last().certificate_name], ['not_required', 'Cam', 'Lê Minh Cam']);
assert.ok(given(last().id).age16 && !given(last().id).parental_consent && !given(last().id).weekly_report, 'no address, no report');

// every field is checked, and kept the way it was meant
const teen = more => ({ who: 'self', turned16: true, email: 'bao@school.org', name: 'Trần  Gia Bảo', password: 'password123', birthYear: Y - 16, stage: 9, grade: 'Year 9', schoolOther: 'Home school', parentEmail: 'Mum@Family.org', agree: { terms: true, data: true, weekly_report: true }, ticket: t, ...more });
t = (await verify('bao@school.org')).ticket;
for (const [more, e] of [[{ email: 'bad' }, 'bad_email'], [{ password: 'short' }, 'weak_password'], [{ name: 'A' }, 'bad_name'], [{ birthYear: undefined }, 'bad_birth_year'], [{ parentEmail: 'nope' }, 'bad_parent_email'], [{ parentEmail: 'Bao@school.org' }, 'parent_email_same']]) assert.equal(await err(teen(more)), e);
process.env.DIRECT_SIGNUP = 'off'; for (const b of [teen({}), { action: 'code', email: 'new@x.vn' }]) assert.equal((await call(b))[0], 404, 'sign-up is closed'); delete process.env.DIRECT_SIGNUP;
noMail = true; assert.equal((await call(teen({ email: 'Bao@School.org' })))[0], 201, 'a welcome letter that cannot be written stops nobody'); noMail = false;
assert.deepEqual([last().nickname, last().certificate_name, last().grade, last().school_other, last().parent_email, last().stage], ['Bảo', 'Trần Gia Bảo', 'Year 9', 'Home school', 'mum@family.org', 9]);
assert.deepEqual([T.users.at(-1).email, T.users.at(-1).email_confirm, T.users.at(-1).user_metadata.role, given(last().id).weekly_report], ['bao@school.org', true, 'student', true]);

// an address already used says so before the form is filled in, and again at the end; a half-made account is taken back
const used = await verify('teen@x.vn'); assert.equal(used.taken, true); assert.equal(await err(teen({ email: 'teen@x.vn', ticket: used.ticket })), 'email_taken');
t = (await verify('half@x.vn')).ticket; broken = true; const n = T.users.length;
await assert.rejects(call(mum('half@x.vn', 9, { ticket: t }))); broken = false; assert.equal(T.users.length, n);

// a child under 16 signs up alone: the letter asks the parent, and only its code opens the account (CHILD-SIGNUP-01)
const kid = (email, years, more) => mum(email, years, { who: 'child', agree: { child: true }, ...more }), ask = async (email, more) => { delete T.codes[email]; const [, c] = await call({ action: 'code', email, use: 'child', child: 'Nguyễn Minh An', name: 'Trần Thị Mai', ...more }); const [, x] = await call({ action: 'check', email, code: c.echo, use: 'child' }); T.codes[email].fresh = false; return x; };
await call({ action: 'code', email: 'lan@x.vn', use: 'child', child: 'An www.evil.com/pay <b>1</b>', name: 'Lan http://evil.com' }); let L = T.email_outbox.at(-1);
assert.deepEqual([L.to_email, L.kind, L.data.use, L.data.child, L.data.to], ['lan@x.vn', 'code', 'child', 'An', 'Lan'], 'a letter carries a name, never an address of a page'); assert.ok(/An/.test(L.body) && /Terms of use/.test(L.body) && !/Xin chào/.test(L.body) && !/evil/.test(L.body + L.subject));
assert.equal(await err({ action: 'code', email: 'lan2@x.vn', use: 'child', child: '12', name: 'Lan' }), 'bad_name');
t = (await verify('ask1@x.vn')).ticket; assert.equal(await err(kid('ask1@x.vn', 12, { ticket: t })), 'code_first', 'a code whose letter did not ask the parent');
t = (await ask('ask1@x.vn')).ticket; assert.equal(await err(mum('ask1@x.vn', 12, { ticket: t })), 'code_first', '… and the other way round');
assert.equal(await err(kid('ask1@x.vn', 12, { ticket: t, agree: {} })), 'agree_first', 'from 7 the child says yes too'); assert.equal(await err(kid('ask1@x.vn', 17, { ticket: t })), 'self_first');
assert.equal((await call(kid('ask1@x.vn', 12, { ticket: t })))[0], 201);
assert.deepEqual([last().nickname, last().certificate_name, last().consent_status, T.users.at(-1).email, T.users.at(-1).user_metadata.display_name], ['An', 'Nguyễn Minh An', 'approved', 'ask1@x.vn', 'Trần Thị Mai']);
assert.deepEqual(given(last().id), { terms: true, privacy: true, parental_consent: true, child_yes: true }, 'nobody was asked about the rest, so nothing says no for them');
assert.deepEqual(T.consents.filter(c => c.learner_id === last().id).map(c => [c.kind, c.actor, c.method, c.who]).filter(c => /yes|parental/.test(c[0])), [['parental_consent', 'parent', 'code', 'Trần Thị Mai <ask1@x.vn>'], ['child_yes', 'learner', 'screen', 'An']]);
t = (await ask('ask2@x.vn')).ticket; assert.equal((await call(kid('ask2@x.vn', 6, { ticket: t, agree: {} })))[0], 201); assert.deepEqual([last().consent_status, given(last().id).child_yes], ['approved', undefined], 'under 7 the parent decides');

// ages and Stages (AGE-STAGE-01)
t = (await verify('age@x.vn')).ticket; const a10 = CORE.stages(Y - 10);
for (const [more, e] of [[{ birthYear: Y - 3 }, 'bad_birth_year'], [{ birthYear: Y - 19 }, 'bad_birth_year'], [{ stage: a10[1] + 1 }, 'bad_stage'], [{ stage: a10[0] - 2 }, 'bad_stage'], [{ stage: undefined }, 'bad_stage']]) assert.equal(await err(mum('age@x.vn', 10, { ticket: t, ...more })), e, JSON.stringify(more));
assert.equal(await err({ ...teen({ email: 'age@x.vn', ticket: t }), birthYear: Y - 20, stage: 3 }), 'bad_birth_year', 'nobody of 20 chooses Stage 3');
assert.equal((await call(mum('age@x.vn', 10, { ticket: t, stage: a10[0] - 1 })))[0], 201, 'one Stage lower, as the entry quiz may advise');

// one parent, several children: the first one logs in with the address, each further one with a login name (FAMILY-LOGIN-01)
let F = await verify('lan@fam.vn'); assert.deepEqual([F.taken, F.kids], [false, []]); assert.deepEqual((await call(mum('lan@fam.vn', 9, { ticket: F.ticket, child: 'Lê Bảo Minh' })))[1], { created: true });
F = await verify('lan@fam.vn'); assert.deepEqual([F.taken, F.kids], [true, ['Minh']], 'who has read the letter hears which children learn with this address');
assert.equal(await err(mum('lan@fam.vn', 7, { ticket: F.ticket })), 'email_taken', 'a second child only when the family said so');
const yy = by => String(by).slice(-2), more2 = { ticket: F.ticket, more: true }, [, n1] = await call(mum('lan@fam.vn', 7, more2)); assert.deepEqual(n1, { created: true, login: 'annm' + yy(Y - 7) });
const u2 = T.users.at(-1); assert.deepEqual([u2.email, u2.app_metadata, last().parent_email, T.email_outbox.at(-1).to_email, T.email_outbox.at(-1).data.email], [n1.login + HOME, { contact: 'lan@fam.vn' }, null, 'lan@fam.vn', n1.login]);
assert.equal(T.consents.at(-1).who, 'Trần Thị Mai <lan@fam.vn>', 'codes of the parent still go to the parent');
F = await ask('lan@fam.vn'); assert.deepEqual(F.kids, ['Minh', 'An']); assert.equal((await call(kid('lan@fam.vn', 7, { ticket: F.ticket, more: true })))[1].login, `annm${yy(Y - 7)}.2`, 'a name that is taken gets a number');
assert.equal(await err(teen({ email: 'lan@fam.vn', more: true, ticket: (await verify('lan@fam.vn')).ticket })), 'email_taken', 'from 16 everyone has an address of their own');
for (const e of [`x${HOME}`, `ann${HOME}`]) assert.equal(await err({ action: 'code', email: e }), 'bad_email', 'a login name is no address to sign up with');

// switching something on later: a code to the parent's address, not to whoever holds the tablet
const pup = T.learners.find(l => l.birth_year === Y - 7), tok = pup.user_id;
assert.equal(await err({ action: 'choose', learner: pup.id, kind: 'voice' }), 'sign_in');
assert.equal(await err({ action: 'choose', learner: pup.id, kind: 'voice' }, T.users.at(-1).id), 'not_your_learner');
assert.equal(await err({ action: 'choose', learner: pup.id, kind: 'terms' }, tok), 'bad_request');
const [, s1] = await call({ action: 'choose', learner: pup.id, kind: 'voice', email: 'kid@evil.vn' }, tok); assert.equal(s1.to, 'p***@x.vn'); assert.equal(T.email_outbox.at(-1).to_email, 'p7@x.vn');
assert.equal(await err({ action: 'choose', learner: pup.id, kind: 'voice', code: s1.echo === '000000' ? '000001' : '000000' }, tok), 'bad_code'); assert.equal(given(pup.id).voice, false);
assert.equal((await call({ action: 'choose', learner: pup.id, kind: 'voice', code: s1.echo, version: 'v2' }, tok))[0], 200); assert.equal(given(pup.id).voice, true);

// an account a child made earlier: the parent takes it over, the child is asked next
T.users.push({ id: '00000000-0000-4000-8000-0000000000aa', email: 'child@x.vn' }); T.learners.push({ id: '10000000-0000-4000-8000-0000000000aa', user_id: '00000000-0000-4000-8000-0000000000aa', birth_year: Y - 12, consent_status: 'not_required' });
const old = T.learners.at(-1), ot = old.user_id, conf = { action: 'confirm', learner: old.id, email: 'dad@x.vn', name: 'Bố Bo', agree: AGREE, version: 'v1' };
assert.equal(await err({ action: 'choose', learner: old.id, kind: 'voice' }, ot), 'confirm_first');
assert.equal(await err(conf, ot), 'code_first');
t = (await verify('dad@x.vn')).ticket; assert.equal(await err({ ...conf, ticket: t, agree: {} }, ot), 'agree_first');
assert.deepEqual((await call({ ...conf, ticket: t }, ot))[1], { status: 'pending' }); assert.equal(old.consent_status, 'pending');
assert.equal(await err({ ...conf, ticket: t }, ot), 'nothing_to_confirm');

// a password the leak list knows is named as such, not as "too short" and not as "this address is taken"
t = (await verify('new@x.vn')).ticket; assert.equal(await err(mum('new@x.vn', 10, { ticket: t, password: 'leaked-pass' })), 'pwned_password');

// forgotten password: the answer never tells whether the address has an account, and only a known address gets a letter
const mails = () => T.email_outbox.length, reset = async email => { delete T.codes[email]; return (await call({ action: 'reset', email }))[1]; }, U = T.users.find(u => u.email === 'dad7@x.vn') || (T.users.push({ id: '00000000-0000-4000-8000-0000000000bb', email: 'dad7@x.vn', password: 'old-password' }), T.users.at(-1));
let n0 = mails(), r1 = await reset('dad7@x.vn'); assert.equal(mails(), n0 + 1);
const letter = T.email_outbox.at(-1); assert.deepEqual([letter.to_email, letter.kind, letter.data], ['dad7@x.vn', 'code', { code: r1.echo, use: 'reset' }]); assert.ok(letter.subject.includes(r1.echo) && /password code/.test(letter.body) && !/Xin chào|mật khẩu/.test(letter.body + letter.subject));
n0 = mails(); assert.deepEqual(await reset('nobody@x.vn'), { sent: true, trial: true }); assert.deepEqual(await reset('an.nguyen@hanoi.students.camday.academy'), { sent: true, trial: true }); assert.equal(mails(), n0, 'no letter to strangers or to a school login');
U.at = '2026-01-01T00:00:00Z'; assert.deepEqual(await reset('dad7@x.vn'), { sent: true, trial: true }, 'the trial site shows no code for an older account'); delete U.at;
assert.equal(await err({ action: 'reset', email: 'dad7@x.vn' }), 'code_wait');
r1 = await reset('dad7@x.vn'); assert.equal(await err({ action: 'check', email: 'dad7@x.vn', code: r1.echo }), 'bad_code', 'a code for a password signs nobody up'); const T1 = (await call({ action: 'check', email: 'dad7@x.vn', code: r1.echo, use: 'reset' }))[1]; assert.equal(T1.taken, true);
const np = more => ({ action: 'newpass', email: 'dad7@x.vn', ticket: T1.ticket, password: 'new-password', ...more });
assert.equal(await err(np({ password: 'short' })), 'weak_password'); assert.equal(await err(np({ password: 'leaked-pass' })), 'pwned_password'); assert.equal(await err(np({ ticket: undefined })), 'code_first');
assert.equal(await err(np({ email: 'mum@x.vn' })), 'code_first', 'the ticket opens one address only'); assert.equal(U.password, 'old-password', 'no refusal changed anything');
assert.deepEqual((await call(np()))[1], { changed: true }); assert.equal(U.password, 'new-password');
// TICKET-ONCE-01: a ticket sets one password. Used, too old, forged, or overtaken by a newer code: refused, and the password stays
assert.equal(await err(np({ password: 'second-password' })), 'code_first', 'used'); assert.equal(U.password, 'new-password');
const again = async () => { const c = await reset('dad7@x.vn'); return (await call({ action: 'check', email: 'dad7@x.vn', code: c.echo, use: 'reset' }))[1].ticket; };
let tk = await again(); assert.equal((await handle({ method: 'POST', headers: {}, body: np({ ticket: tk }) }, f, Date.now() + 73e5))[1].error, 'code_first', 'two hours');
assert.equal(await err(np({ ticket: tk.replace(/.$/, x => (x === '0' ? '1' : '0')) })), 'code_first', 'forged'); assert.equal(U.password, 'new-password');
assert.equal(await err(np({ ticket: tk, password: 'leaked-pass' })), 'pwned_password'); const six = await Promise.all([1, 2, 3, 4, 5, 6].map(i => call(np({ ticket: tk, password: 'at-once-' + i + i }))));
assert.deepEqual(six.map(([s]) => s).sort(), [200, 403, 403, 403, 403, 403], 'six at the same moment: one sets the password'); assert.match(U.password, /^at-once-/);
tk = await again(); await reset('dad7@x.vn'); assert.equal(await err(np({ ticket: tk })), 'code_first', 'a newer code ends the older ticket');
const c3 = await reset('dad7@x.vn'), both = await Promise.all([1, 2].map(() => call({ action: 'check', email: 'dad7@x.vn', code: c3.echo, use: 'reset' }))); assert.deepEqual(both.map(([s]) => s).sort(), [200, 400], 'one code, one ticket');
delete T.codes['dad7@x.vn']; const [, c2] = await call({ action: 'code', email: 'dad7@x.vn' }); assert.equal(await err({ action: 'check', email: 'dad7@x.vn', code: c2.echo, use: 'reset' }), 'bad_code', 'a code whose letter speaks of signing up');
const s2 = (await call({ action: 'check', email: 'dad7@x.vn', code: c2.echo }))[1]; assert.equal(await err(np({ ticket: s2.ticket })), 'code_first', '… and its ticket change no password');
// a family with several logins: the letter goes to the parent, who then says for which child (FAMILY-LOGIN-01)
const set = b => call({ action: 'newpass', password: 'fresh-password', ...b }), chk = async email => { const c = await reset(email); return (await call({ action: 'check', email, code: c.echo, use: 'reset' }))[1]; };
let R = await chk('lan@fam.vn'); assert.deepEqual(R.logins, [{ login: 'lan@fam.vn', name: 'Minh' }, { login: n1.login, name: 'An' }, { login: n1.login + '.2', name: 'An' }]);
assert.equal((await set({ email: 'lan@fam.vn', ticket: R.ticket, login: 'baotg12' }))[1].error, 'no_account', 'only a child of this address'); assert.deepEqual((await set({ email: 'lan@fam.vn', ticket: R.ticket, login: n1.login }))[1], { changed: true });
assert.deepEqual([u2.password, T.users.find(u => u.email === 'lan@fam.vn').password], ['fresh-password', 'password123']);
R = await chk(n1.login + HOME); assert.equal(T.email_outbox.at(-1).to_email, 'lan@fam.vn', 'a login name: the letter goes to the parent'); assert.equal(R.logins, undefined); assert.equal((await set({ email: n1.login + HOME, ticket: R.ticket, password: 'other-password' }))[0], 200); assert.equal(u2.password, 'other-password');
assert.deepEqual(await reset('nobody17' + HOME), { sent: true, trial: true }, 'and nothing tells whether a login name exists');
const users = T.users; T.users = users.filter(u => u !== U); assert.equal(await err(np({})), 'no_account'); T.users = users;

process.env.SUPABASE_URL = 'https://camrubtiydncxqyjmkja.supabase.co'; assert.deepEqual((await call({ action: 'code', email: 'z@x.vn' }))[1], { sent: true }, 'on production the code is only in the letter');
assert.deepEqual([await reset('dad7@x.vn'), await reset('nobody@x.vn')], [{ sent: true }, { sent: true }], 'and nothing on the page tells the two apart');
console.log('signup: all checks passed');
