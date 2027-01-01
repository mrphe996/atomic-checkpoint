// POST /api/signup – who may open an account, and every permission a family gives. Nothing about a child is stored before the last step.
//   { action: 'code', email }                 six digits go to that address (public.code_new: 10 minutes, five guesses, six letters a day)
//   { action: 'code', use: 'child', email, name, child }   a child under 16 signs up alone: the letter tells the parent what giving the digits to the child means (CHILD-SIGNUP-01)
//   { action: 'check', email, code, use }     → { ticket, taken, kids }: this browser reads that mailbox (good for 2 hours); kids: who learns with this address already
//   { action: 'reset', email }                forgotten password: the code goes out only if the address has an account, and the answer is the same either way
//   { action: 'newpass', email, ticket, password, login }   login: for which child, when several learn with one address. The ticket of `check` stands for the code and sets one password (TICKET-ONCE-01); the old password and every open session end
//   { who: 'parent' | 'child' | 'self', ticket, name, email, password, child, birthYear, turned16, grade, stage, schoolOther, parentEmail, more, agree, version }   → { created, login }
//       parent: an adult registers a child under 16 with the adult's own name and address and the child's name; from 7 the child says yes on the first visit ('pending' until then)
//       child:  a learner under 16 fills it in; name and address are the parent's, whose yes is the code out of the letter; the learner's own yes is given on the page
//       self:   someone of 16 or over
//       more:   the parent's address opens the account of a brother or sister already. This child gets a login name; letters still go to the parent (FAMILY-LOGIN-01)
//   signed in: { action: 'confirm', learner, email, ticket, name, agree, version }   a parent stands behind an account a child made before these rules
//              { action: 'choose', learner, kind, code, version }                    no code yet: one goes to the parent's address; with it the purpose is switched on
// The courses of the stage are bought next. DIRECT_SIGNUP=off closes sign-up. The staging project has no mail key: only there the answer also carries the code
// (for a forgotten password only while the account is a day old, so nobody can take over an older one there).
import { send, readJson, env, db, Signup } from './_lib/supa.js';

const EMAIL = /^[^\s@<>]+@[^\s@<>]+\.[^\s@<>]{2,}$/;
const OPTIONAL = ['ai_text', 'ai_photo', 'voice', 'weekly_report', 'leaderboard'];   // never needed to learn, off unless ticked
const mail = x => { const e = String(x || '').trim().toLowerCase(); return EMAIL.test(e) && e.length <= 200 ? e : null; };
const person = x => { const n = String(x || '').replace(/[<>]/g, '').trim().replace(/\s+/g, ' '); return n.length >= 2 && n.length <= 80 ? n : null; };
const { age } = Signup, HOME = '@home.camday.academy';   // HOME: the login name of a further child, an address without a mailbox (public.family_of)
const inLetter = x => (person(x) || '').split(' ').filter(w => /^[\p{L}\p{M}'’-]+$/u.test(w)).join(' ').slice(0, 60);   // a name that a visitor types into a letter to somebody else: words of letters only, so no address of a page goes with it

async function hmac(text) {
  const enc = new TextEncoder(), k = await crypto.subtle.importKey('raw', enc.encode(env('SUPABASE_SERVICE_ROLE_KEY')), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(text)))].map(x => x.toString(16).padStart(2, '0')).join('');
}
const rpc = (name, body, f) => db('rpc/' + name, { method: 'POST', body }, f);

const purpose = use => (use === 'reset' || use === 'child' ? '|' + use : '');   // a code opens only what its letter speaks of: nobody gets at a password with a code "to confirm your address", and no child brings a parent's yes that the letter did not ask for
const SUBJECT = { reset: c => `${c} là mã đặt lại mật khẩu Camday / is your Camday password code`, any: c => `${c} là mã xác nhận Camday / is your Camday code`, child: (c, n) => `${n} muốn học trên Camday: cha mẹ xem và đồng ý / ${n} wants to learn on Camday` };
async function sendCode(email, f, { use = 'any', to = email, echo = true, child, name } = {}) {   // use: what the code is for, told in the letter; to: null when nobody is to get one
  const code = String(crypto.getRandomValues(new Uint32Array(1))[0] % 1e6).padStart(6, '0'), trial = env('SUPABASE_URL').startsWith('https://condufamthngjudcdtgs.'), reset = use === 'reset';
  const r = await rpc('code_new', { p_email: email, p_hash: await hmac(`${email}|${code}${purpose(use)}`) }, f);
  if (r !== 'ok') return [429, { error: 'code_' + r }];
  const ask = use === 'child' && `Xin chào ${name},\n\nCon ${child} đang mở tài khoản học trên Camday và ghi email này là của cha mẹ. Nếu đồng ý, gia đình đọc mã này cho con: ${code}. Mã dùng được trong 10 phút.\nĐưa mã cho con nghĩa là: bạn đủ 18 tuổi và là cha, mẹ hoặc người giám hộ của con; bạn đồng ý với Điều khoản sử dụng, và đồng ý để Camday dùng họ tên, năm sinh, lớp và kết quả học của con để dạy, chấm bài và báo tiến độ.\nNếu không đồng ý, hãy bỏ qua email: tài khoản không được mở.\n\nHello ${name},\n\n${child} is opening an account to learn on Camday and gave this address as a parent's. If you agree, read this code to your child: ${code}. It works for 10 minutes.\nGiving the code means: you are 18 or over and the parent or guardian of ${child}; you agree to the Terms of use, and that Camday uses the child's name, year of birth, school year and results to teach, mark and show progress.\nIf you do not agree, ignore this email: no account is opened.\n\nCamday`;
  if (to) await db('email_outbox', { method: 'POST', prefer: 'return=minimal', body: { to_email: to, kind: 'code', subject: SUBJECT[use](code, child), data: { code, use, ...(ask ? { child, to: name } : {}) },
    body: ask || `Xin chào,\n\nMã ${reset ? 'đặt lại mật khẩu' : 'xác nhận'} Camday của bạn là ${code}. Mã dùng được trong 10 phút.\nCamday không bao giờ gọi điện hỏi mã này. Nếu bạn không yêu cầu, hãy bỏ qua email${reset ? ', mật khẩu cũ vẫn giữ nguyên' : ''}.\n\nHello,\n\nYour Camday ${reset ? 'password ' : ''}code is ${code}. It works for 10 minutes.\nCamday never calls to ask for it. If you did not ask for a code, ignore this email${reset ? ': your password stays as it is' : ''}.\n\nCamday` } }, f);
  return [200, { sent: true, ...(trial ? echo ? { echo: code } : { trial: true } : {}) }];
}
const goodCode = async (email, code, f, use) => /^\d{6}$/.test(String(code || '')) && rpc('code_check', { p_email: email, p_hash: await hmac(`${email}|${code}${purpose(use)}`) }, f);
const ticketFor = async (email, now, use) => { const exp = now + 72e5; return `${exp}.${await hmac(`ticket|${email}|${exp}${purpose(use)}`)}`; };
const goodTicket = async (email, ticket, now, use) => { const [exp, sig] = String(ticket || '').split('.'); return Number(exp) > now && sig === await hmac(`ticket|${email}|${exp}${purpose(use)}`); };

// A ticket for a new password is good once. Its mark stands in the row of the code; taking it is one conditional update, so of many requests at the same moment one gets it, and a newer code ends it (TICKET-ONCE-01).
const mark = ticket => hmac(`once|${ticket}`);
const swap = async (email, from, to, f) => ((await db(`email_codes?email=eq.${encodeURIComponent(email)}&code_hash=eq.${encodeURIComponent(from)}`, { method: 'PATCH', prefer: 'return=representation', body: { code_hash: to } }, f)) || []).length === 1;

const consents = (uid, lid, base, agree, by) => base.map(kind => [kind, true]).concat(agree ? OPTIONAL.map(k => [k, agree[k] === true]) : []).map(([kind, given]) => ({ parent_id: uid, learner_id: lid, kind, given, ...by }));
const agreed = (b, parent) => { const a = b.agree && typeof b.agree === 'object' ? b.agree : {}; return a.terms === true && a.data === true && (!parent || a.parent === true) ? a : null; };
const versionOf = b => String(b.version || '').slice(0, 40) || 'signup';

// who logs in with this address or gave it as the parent's: [{ id, at, login, to: the mailbox, name }], the oldest first
const family = (e, f) => rpc('family_of', { p_email: e }, f);
const admin = (path, method, body, f) => { const key = env('SUPABASE_SERVICE_ROLE_KEY'); return f(`${env('SUPABASE_URL')}/auth/v1/admin/users${path}`, { method, headers: { apikey: key, Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: body && JSON.stringify(body) }); };
const goodPassword = p => typeof p === 'string' && p.length >= 8 && p.length <= 72;
const passwordError = j => (((j.weak_password || {}).reasons || []).includes('pwned') ? 'pwned_password' : /password/i.test(String(j.msg || j.message || j.error_description || j.error || '')) ? 'weak_password' : null);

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
  if (e.endsWith(HOME) && !['reset', 'newpass'].includes(b.action) && b.use !== 'reset') return [400, { error: 'bad_email' }];
  if (b.action === 'code') {
    if (env('DIRECT_SIGNUP', 'on') !== 'on') return [404, { error: 'not_found' }];
    if (b.use !== 'child') return sendCode(e, f);
    const child = inLetter(b.child), to = inLetter(b.name); return child.length > 1 && to.length > 1 ? sendCode(e, f, { use: 'child', child, name: to }) : [400, { error: 'bad_name' }];
  }
  if (b.action === 'reset') {   // a school's logins have no mailbox: the school gives those a new password
    const F = e.endsWith('.students.camday.academy') ? [] : await family(e, f);
    return sendCode(e, f, { use: 'reset', to: F.length ? F[0].to : null, echo: F.length > 0 && F.every(a => now - Date.parse(a.at) < 864e5) });
  }
  if (b.action === 'check') {
    if (!(await goodCode(e, b.code, f, b.use))) return [400, { error: 'bad_code' }];
    const ticket = await ticketFor(e, now, b.use);
    if (b.use === 'reset' && !(await swap(e, await hmac(`${e}|${b.code}${purpose(b.use)}`), await mark(ticket), f))) return [400, { error: 'bad_code' }];
    const F = await family(e, f);
    if (b.use === 'reset') return [200, { ticket, taken: F.length > 0, ...(F.length > 1 ? { logins: F.map(({ login, name }) => ({ login, name })) } : {}) }];
    return [200, { ticket, taken: F.some(a => a.login === e), kids: F.map(a => a.name).filter(Boolean) }];
  }
  if (b.action === 'newpass') {
    if (!goodPassword(b.password)) return [400, { error: 'weak_password' }];
    if (!(await goodTicket(e, b.ticket, now, 'reset'))) return [403, { error: 'code_first' }];
    const F = await family(e, f), a = F.find(x => x.login === (b.login || e)) || (!b.login && F.length === 1 && F[0]); if (!a) return [404, { error: 'no_account' }];
    const m = await mark(b.ticket); if (!(await swap(e, m, `taken|${m}`, f))) return [403, { error: 'code_first' }];
    const r = await admin('/' + a.id, 'PUT', { password: b.password }, f); if (r.ok) return [200, { changed: true }];
    if (r.status < 500) await swap(e, `taken|${m}`, m, f);   // refused, nothing has changed: the ticket may bring a better password
    const bad = passwordError(await r.json().catch(() => ({}))); return bad ? [400, { error: bad }] : [502, { error: 'server' }];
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
  const alone = b.who === 'child', parent = b.who === 'parent' || alone; if (!parent && b.who !== 'self') return [400, { error: 'who' }];
  const password = b.password, by = Number(b.birthYear), country = b.country === 'VN' ? 'VN' : 'XX';   // VN: reports in Vietnamese
  if (!goodPassword(password)) return [400, { error: 'weak_password' }];
  if (!Signup.fits(by, now)) return [400, { error: 'bad_birth_year' }];
  const young = Signup.under16(by, b.turned16, now), stage = Number(b.stage), [low, high] = Signup.stages(by, now);
  if (!parent && young) return [403, { error: 'parent_first' }];
  if (parent && !young) return [409, { error: 'self_first' }];
  if (!(Number.isInteger(stage) && stage >= Math.max(1, low - 1) && stage <= high)) return [400, { error: 'bad_stage' }];   // one lower than the page offers: the entry quiz may advise it (AGE-STAGE-01)
  const learner = parent ? person(b.child) : name; if (!learner) return [400, { error: 'bad_nickname' }];
  const parentEmail = parent ? null : b.parentEmail ? mail(b.parentEmail) : null;
  if (!parent && b.parentEmail && !parentEmail) return [400, { error: 'bad_parent_email' }];
  if (parentEmail && parentEmail === e) return [400, { error: 'parent_email_same' }];
  const asked = alone && age(by, now) >= 7, agree = !alone ? agreed(b, parent) : !asked || (b.agree || {}).child === true ? {} : null; if (!agree) return [400, { error: 'agree_first' }];
  if (!parent && !parentEmail) agree.weekly_report = false;   // nobody to send it to
  if (!(await goodTicket(e, b.ticket, now, alone ? 'child' : undefined))) return [403, { error: 'code_first' }];

  let r, j, login = null;
  for (let n = 0; n < 30; n++) {   // the parent's address first; with `more` then login names until one is free
    if (n) login = Signup.login(learner, by) + (n > 1 ? '.' + n : '');
    r = await admin('', 'POST', { email: login ? login + HOME : e, password, email_confirm: true, user_metadata: { display_name: name, country, role: 'student' }, ...(login ? { app_metadata: { contact: e } } : {}) }, f); j = await r.json().catch(() => ({}));
    if (r.ok || !(parent && b.more === true) || passwordError(j) || !(r.status === 422 || /already/i.test(String(j.msg || j.message || '')))) break;
  }
  if (!r.ok) {
    const bad = passwordError(j); if (bad) return [400, { error: bad }];   // before the 422: a leaked password is refused with that number too
    return r.status === 422 || /already/i.test(String(j.msg || j.message || '')) ? [409, { error: 'email_taken' }] : [502, { error: 'signup_failed' }];
  }
  try {
    const l = (await db('learners', { method: 'POST', prefer: 'return=representation', body: {
      user_id: j.id, nickname: Signup.given(learner).slice(0, 24).padEnd(2, '.'), certificate_name: learner, birth_year: by, grade: String(b.grade || '').trim().slice(0, 40) || null, country,
      school_other: String(b.schoolOther || '').trim().slice(0, 120) || null, parent_email: parentEmail, consent_status: !parent ? 'not_required' : alone || age(by, now) < 7 ? 'approved' : 'pending', stage } }, f))[0];
    await db('consents', { method: 'POST', prefer: 'return=minimal', body: consents(j.id, l.id, ['terms', 'privacy', parent ? 'parental_consent' : 'age16'], alone ? null : agree, { actor: parent ? 'parent' : 'learner', who: `${name} <${e}>`, method: 'code', version: versionOf(b) })
      .concat(asked ? [{ parent_id: j.id, learner_id: l.id, kind: 'child_yes', given: true, actor: 'learner', who: l.nickname, method: 'screen', version: versionOf(b) }] : []) }, f);
    // the welcome letter (shared/mail-core.js), now that the child and the permissions are known; a sign-up never fails for it
    await db('email_outbox', { method: 'POST', prefer: 'return=minimal', body: { learner_id: l.id, to_email: e, kind: 'welcome', subject: 'Camday', body: '', data: { email: login || e, reports: agree.weekly_report === true } } }, f).catch(x => console.error('welcome', x));
  } catch (x) { await admin('/' + j.id, 'DELETE', null, f).catch(() => { }); throw x; }   // no login without its profile and its permissions
  return [201, { created: true, ...(login ? { login } : {}) }];
}

export default async function handler(req, res) {
  try { const [s, b] = await handle(req); send(res, s, b); }
  catch (e) { console.error(e); send(res, 500, { error: 'server' }); }
}
