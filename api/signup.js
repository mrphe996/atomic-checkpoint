// POST /api/signup – who may open an account, and every permission a family gives. Nothing about a child is stored before the last step.
//   { action: 'code', email }                 six digits go to that address (public.code_new: 10 minutes, five guesses, six letters a day)
//   { action: 'check', email, code }          → { ticket, taken }: this browser reads that mailbox (good for 2 hours)
//   { who: 'parent' | 'self', ticket, name, email, password, child, birthYear, turned16, grade, stage, schoolOther, parentEmail, agree, version }
//       parent: an adult registers a child under 16 with the adult's own name and address; from 7 the child says yes on the first visit ('pending' until then)
//       self:   someone of 16 or over
//   signed in: { action: 'confirm', learner, email, ticket, name, agree, version }   a parent stands behind an account a child made before these rules
//              { action: 'choose', learner, kind, code, version }                    no code yet: one goes to the parent's address; with it the purpose is switched on
// The courses of the stage are bought next. DIRECT_SIGNUP=off closes sign-up. The staging project has no mail key: only there the answer also carries the code.
import { send, readJson, env, db } from './_lib/supa.js';

const EMAIL = /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]{2,}$/;
const OPTIONAL = ['ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard'];   // never needed to learn, off unless ticked
const mail = x => { const e = String(x || '').trim().toLowerCase(); return EMAIL.test(e) && e.length <= 200 ? e : null; };
const person = x => { const n = String(x || '').replace(/[<>]/g, '').trim().replace(/\s+/g, ' '); return n.length >= 2 && n.length <= 80 ? n : null; };
const age = by => new Date(Date.now() + 7 * 36e5).getUTCFullYear() - by;   // reached during this year (Vietnam); only the year of birth is asked
const under16 = b => age(Number(b.birthYear)) < 16 || (age(Number(b.birthYear)) === 16 && b.turned16 !== true);

async function hmac(text) {
  const enc = new TextEncoder(), k = await crypto.subtle.importKey('raw', enc.encode(env('SUPABASE_SERVICE_ROLE_KEY')), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(text)))].map(x => x.toString(16).padStart(2, '0')).join('');
}
const rpc = (name, body, f) => db('rpc/' + name, { method: 'POST', body }, f);

async function sendCode(email, f) {
  const code = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1e6).padStart(6, '0');
  const r = await rpc('code_new', { p_email: email, p_hash: await hmac(`${email}|${code}`) }, f);
  if (r !== 'ok') return [429, { error: 'code_' + r }];
  await db('email_outbox', { method: 'POST', prefer: 'return=minimal', body: { to_email: email, kind: 'code', subject: `${code} là mã xác nhận Camday / is your Camday code`,
    body: `Xin chào,\n\nMã xác nhận Camday của bạn là ${code}. Mã dùng được trong 10 phút.\nCamday không bao giờ gọi điện hỏi mã này. Nếu bạn không yêu cầu, hãy bỏ qua email.\n\nHello,\n\nYour Camday code is ${code}. It works for 10 minutes.\nCamday never calls to ask for it. If you did not ask for a code, ignore this email.\n\nCamday` } }, f);
  return [200, { sent: true, ...(env('SUPABASE_URL').startsWith('https://condufamthngjudcdtgs.') ? { echo: code } : {}) }];
}
const goodCode = async (email, code, f) => /^\d{6}$/.test(String(code || '')) && rpc('code_check', { p_email: email, p_hash: await hmac(`${email}|${code}`) }, f);
const ticketFor = async (email, now) => { const exp = now + 72e5; return `${exp}.${await hmac(`ticket|${email}|${exp}`)}`; };
const goodTicket = async (email, ticket, now) => { const [exp, sig] = String(ticket || '').split('.'); return Number(exp) > now && sig === await hmac(`ticket|${email}|${exp}`); };

const consents = (uid, lid, base, agree, by) => base.map(kind => [kind, true]).concat(OPTIONAL.map(k => [k, agree[k] === true])).map(([kind, given]) => ({ parent_id: uid, learner_id: lid, kind, given, ...by }));
const agreed = (b, parent) => { const a = b.agree && typeof b.agree === 'object' ? b.agree : {}; return a.terms === true && a.data === true && (!parent || a.parent === true) ? a : null; };
const versionOf = b => String(b.version || '').slice(0, 40) || 'signup';

async function signedIn(req, f) {
  const token = String((req.headers || {}).authorization || '').replace(/^Bearer\s+/i, ''); if (!token) return null;
  const r = await f(`${env('SUPABASE_URL')}/auth/v1/user`, { headers: { apikey: env('SUPABASE_ANON_KEY'), Authorization: `Bearer ${token}` } });
  return r.ok ? r.json() : null;
}
// the signed-in family's learner; org learners are the school's business
async function own(req, b, f) {
  const user = await signedIn(req, f); if (!user) return { fail: [401, { error: 'sign_in' }] };
  if (!/^[0-9a-f-]{36}$/i.test(String(b.learner || ''))) return { fail: [400, { error: 'bad_request' }] };
  const l = (await db(`learners?id=eq.${b.learner}&or=(user_id.eq.${user.id},parent_id.eq.${user.id})&select=id,user_id,parent_id,birth_year,consent_status,org_id`, {}, f))[0];
  return !l || l.org_id ? { fail: [403, { error: 'not_your_learner' }] } : { l, uid: l.user_id || l.parent_id };
}

export async function handle(req, f = fetch, now = Date.now()) {
  if (req.method !== 'POST') return [405, { error: 'method' }];
  const b = (await readJson(req)) || {}, e = mail(b.email);

  if (b.action === 'choose') {
    const { fail, l, uid } = await own(req, b, f); if (fail) return fail;
    if (!OPTIONAL.includes(b.kind)) return [400, { error: 'bad_request' }];
    if (l.consent_status === 'not_required') return [409, { error: 'confirm_first' }];
    const who = ((await db(`consents?learner_id=eq.${l.id}&kind=eq.parental_consent&given=eq.true&order=id.desc&limit=1&select=who`, {}, f))[0] || {}).who, to = mail((/<([^<>]+)>$/.exec(who || '') || [])[1]);
    if (!to) return [409, { error: 'confirm_first' }];
    if (!b.code) { const [s, out] = await sendCode(to, f); return [s, { ...out, to: to.replace(/^(.).*(@.*)$/, '$1***$2') }]; }
    if (!(await goodCode(to, b.code, f))) return [400, { error: 'bad_code' }];
    await db('consents', { method: 'POST', prefer: 'return=minimal', body: { parent_id: uid, learner_id: l.id, kind: b.kind, given: true, actor: 'parent', who, method: 'code', version: versionOf(b) } }, f);
    return [200, { on: b.kind }];
  }
  if (!e) return [400, { error: 'bad_email' }];
  if (b.action === 'code') return env('DIRECT_SIGNUP', 'on') === 'on' ? sendCode(e, f) : [404, { error: 'not_found' }];
  if (b.action === 'check') {
    if (!(await goodCode(e, b.code, f))) return [400, { error: 'bad_code' }];
    return [200, { ticket: await ticketFor(e, now), taken: await rpc('email_used', { p_email: e }, f) === true }];
  }
  const name = person(b.name); if (!name) return [400, { error: 'bad_name' }];
  if (b.action === 'confirm') {
    const { fail, l, uid } = await own(req, b, f); if (fail) return fail;
    if (l.consent_status !== 'not_required' || (l.birth_year && age(l.birth_year) > 16)) return [409, { error: 'nothing_to_confirm' }];
    const agree = agreed(b, true); if (!agree) return [400, { error: 'agree_first' }];
    if (!(await goodTicket(e, b.ticket, now))) return [403, { error: 'code_first' }];
    await db('consents', { method: 'POST', prefer: 'return=minimal', body: consents(uid, l.id, ['terms', 'privacy', 'parental_consent'], agree, { actor: 'parent', who: `${name} <${e}>`, method: 'code', version: versionOf(b) }) }, f);
    const status = l.birth_year && age(l.birth_year) < 7 ? 'approved' : 'pending';
    await db(`learners?id=eq.${l.id}`, { method: 'PATCH', prefer: 'return=minimal', body: { consent_status: status } }, f);
    return [200, { status }];
  }

  // a new account
  if (env('DIRECT_SIGNUP', 'on') !== 'on') return [404, { error: 'not_found' }];
  const parent = b.who === 'parent'; if (!parent && b.who !== 'self') return [400, { error: 'who' }];
  const password = b.password, by = Number(b.birthYear), country = b.country === 'VN' ? 'VN' : 'XX';   // VN: reports in Vietnamese
  if (typeof password !== 'string' || password.length < 8 || password.length > 72) return [400, { error: 'weak_password' }];
  if (!(by >= 2005 && age(by) >= 5)) return [400, { error: 'bad_birth_year' }];
  if (!parent && under16(b)) return [403, { error: 'parent_first' }];
  if (parent && !under16(b)) return [409, { error: 'self_first' }];
  const child = parent ? person(b.child) : null; if (parent && !child) return [400, { error: 'bad_nickname' }];
  const parentEmail = parent ? null : b.parentEmail ? mail(b.parentEmail) : null;
  if (!parent && b.parentEmail && !parentEmail) return [400, { error: 'bad_parent_email' }];
  if (parentEmail && parentEmail === e) return [400, { error: 'parent_email_same' }];
  const agree = agreed(b, parent); if (!agree) return [400, { error: 'agree_first' }];
  if (!parent && !parentEmail) agree.weekly_report = false;   // nobody to send it to
  if (!(await goodTicket(e, b.ticket, now))) return [403, { error: 'code_first' }];

  const key = env('SUPABASE_SERVICE_ROLE_KEY'), admin = (path, method, body) => f(`${env('SUPABASE_URL')}/auth/v1/admin/users${path}`, { method, headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) });
  const r = await admin('', 'POST', { email: e, password, email_confirm: true, user_metadata: { display_name: name, country, role: 'student' } });
  const j = await r.json().catch(() => ({}));
  if (!r.ok) {
    const msg = String(j.msg || j.message || j.error_description || j.error || '');
    if (r.status === 422 || /already/i.test(msg)) return [409, { error: 'email_taken' }];
    if (/password/i.test(msg)) return [400, { error: 'weak_password' }];
    return [502, { error: 'signup_failed' }];
  }
  try {
    const l = (await db('learners', { method: 'POST', prefer: 'return=representation', body: {
      user_id: j.id, nickname: (child || name.split(' ').pop()).slice(0, 24).padEnd(2, '.'), certificate_name: parent ? null : name, birth_year: by, grade: String(b.grade || '').trim().slice(0, 40) || null, country,
      school_other: String(b.schoolOther || '').trim().slice(0, 120) || null, parent_email: parentEmail, consent_status: !parent ? 'not_required' : age(by) < 7 ? 'approved' : 'pending',
      stage: [1, 2, 3, 4, 5, 6, 7, 8, 9].includes(Number(b.stage)) ? Number(b.stage) : 7 } }, f))[0];
    await db('consents', { method: 'POST', prefer: 'return=minimal', body: consents(j.id, l.id, ['terms', 'privacy', parent ? 'parental_consent' : 'age16'], agree, { actor: parent ? 'parent' : 'learner', who: `${name} <${e}>`, method: 'code', version: versionOf(b) }) }, f);
  } catch (x) { await admin('/' + j.id, 'DELETE').catch(() => { }); throw x; }   // no login without its profile and its permissions
  return [201, { created: true }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, 500, { error: 'server' }); }
}
