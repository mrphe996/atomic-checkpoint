// POST /functions/v1/org  { action, ... } — schools, centres and tutors (docs/superpowers/specs/2026-12-14-schools-design.md)
// Everything here creates or changes logins, so it runs with the service key and checks the caller first:
//   create_org (Camday admin) · add_teacher, add_students, remove_student (org manager) · reset_password (manager, or the student's class teacher)
// Students have no inbox: their login is <user>@<slug>.students.camday.academy and only the school resets their password.
export const STUDENT_DOMAIN = 'students.camday.academy';
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const UUID = /^[0-9a-f-]{36}$/i;
const PW = 'abcdefghjkmnpqrstuvwxyz23456789';   // no 0/o, 1/l/i: slips are read by children

export const password = () => { const b = new Uint8Array(8); crypto.getRandomValues(b); return Array.from(b, x => PW[x % PW.length]).join(''); };
// Vietnamese order "Family Middle Given" → "given.family", ascii only
export function username(name) {
  const w = String(name || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[đĐ]/g, 'd').toLowerCase().replace(/[^a-z0-9 ]/g, ' ').trim().split(/\s+/).filter(Boolean);
  if (!w.length) return '';
  return (w.length > 1 ? `${w[w.length - 1]}.${w[0]}` : w[0]).slice(0, 36);
}
export function uniqueLogin(base, taken) { let x = base, n = 2; while (taken.has(x)) x = base + n++; taken.add(x); return x; }

export async function handle(auth, body, env, f = fetch) {
  const url = env('SUPABASE_URL'), svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const token = String(auth || '').replace(/^Bearer\s+/i, ''); if (!token) return [401, { error: 'sign_in' }];
  const u = await f(`${url}/auth/v1/user`, { headers: { apikey: env('SUPABASE_ANON_KEY'), Authorization: `Bearer ${token}` } });
  if (!u.ok) return [401, { error: 'sign_in' }];
  const me = await u.json();
  const H = { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' };
  const db = async (p, o = {}) => { const r = await f(`${url}/rest/v1/${p}`, { method: o.method || 'GET', headers: { ...H, Prefer: o.prefer || 'return=representation' }, body: o.body ? JSON.stringify(o.body) : undefined });
    if (!r.ok) throw new Error(`db ${r.status}`); return r.status === 204 || o.prefer === 'return=minimal' ? null : r.json(); };   // minimal: 201 with an empty body
  const authApi = (p, method, b) => f(`${url}/auth/v1/admin/users${p}`, { method, headers: H, body: b ? JSON.stringify(b) : undefined });
  const newLogin = async (email, meta) => { const pw = password(); const r = await authApi('', 'POST', { email, password: pw, email_confirm: true, user_metadata: meta });
    const j = await r.json().catch(() => ({})); if (!r.ok) return { error: r.status === 422 || /already/i.test(JSON.stringify(j)) ? 'email_taken' : 'login_failed' }; return { id: j.id, password: pw }; };

  const b = body || {}, action = String(b.action || '');
  const mem = (await db(`org_members?user_id=eq.${me.id}&select=org_id,role`))[0] || null;
  const org = mem ? (await db(`orgs?id=eq.${mem.org_id}&select=*`))[0] : null;
  const active = org && org.status === 'active' && Date.parse(org.expires_at) > Date.now();

  if (action === 'create_org') {
    const p = (await db(`profiles?id=eq.${me.id}&select=role`))[0];
    if (!p || p.role !== 'admin') return [403, { error: 'admin_only' }];
    const name = String(b.name || '').trim(), slug = String(b.slug || '').trim().toLowerCase(), email = String(b.manager_email || '').trim().toLowerCase();
    const subjects = Array.isArray(b.subjects) ? [...new Set(b.subjects)].filter(s => ['sci', 'maths', 'eng'].includes(s)) : [];
    const seats = Number(b.seats), term = b.term === '6m' ? '6m' : b.term === '12m' ? '12m' : '';
    if (name.length < 2 || name.length > 120 || !/^[a-z0-9]{3,20}$/.test(slug) || !EMAIL.test(email) || !Number.isInteger(seats) || seats < 50 || seats > 5000 || !term || !subjects.length
      || !['school', 'centre', 'teacher'].includes(b.kind)) return [400, { error: 'bad_request' }];
    if ((await db(`orgs?slug=eq.${slug}&select=id`)).length) return [409, { error: 'slug_taken' }];
    const end = b.expires_at && Date.parse(b.expires_at) > Date.now() ? new Date(b.expires_at) : (() => { const d = new Date(); d.setMonth(d.getMonth() + (term === '12m' ? 12 : 6)); return d; })();
    const login = await newLogin(email, { display_name: String(b.manager_name || name).slice(0, 80), country: 'VN' });
    if (login.error) return [409, { error: login.error }];
    const o = (await db('orgs', { method: 'POST', body: { name, kind: b.kind, seats, term, subjects, slug, expires_at: end.toISOString(), contact_email: email, contact_phone: String(b.phone || '').slice(0, 40) || null, note: String(b.note || '').slice(0, 1000) || null } }))[0];
    await db('org_members', { method: 'POST', prefer: 'return=minimal', body: { org_id: o.id, user_id: login.id, role: 'manager' } });
    return [200, { org_id: o.id, manager: { email, password: login.password } }];
  }

  if (!mem || !org) return [403, { error: 'not_in_org' }];
  const manager = mem.role === 'manager';

  if (action === 'add_teacher') {
    if (!manager) return [403, { error: 'manager_only' }];
    const email = String(b.email || '').trim().toLowerCase(); if (!EMAIL.test(email) || email.endsWith(STUDENT_DOMAIN)) return [400, { error: 'bad_email' }];
    const login = await newLogin(email, { display_name: String(b.name || '').slice(0, 80), country: org.country });
    if (login.error) return [409, { error: login.error }];
    await db('org_members', { method: 'POST', prefer: 'return=minimal', body: { org_id: org.id, user_id: login.id, role: 'teacher' } });
    return [200, { email, password: login.password }];
  }

  if (action === 'add_students') {
    if (!manager) return [403, { error: 'manager_only' }];
    if (!active) return [409, { error: 'licence_ended' }];
    const cls = (await db(`org_classes?id=eq.${Number(b.class_id)}&org_id=eq.${org.id}&select=*`))[0]; if (!cls) return [400, { error: 'bad_class' }];
    const names = (Array.isArray(b.names) ? b.names : []).map(x => String(x || '').trim().replace(/\s+/g, ' ')).filter(x => x.length >= 2);
    if (b.consent !== true) return [400, { error: 'consent_first' }];   // the school has the parents' written yes: it answers for that
    if (!names.length || names.length > 100 || names.some(x => x.length > 80 || !username(x))) return [400, { error: 'bad_names' }];
    const existing = await db(`learners?org_id=eq.${org.id}&select=login`);
    if (existing.length + names.length > org.seats) return [409, { error: 'seats_full', free: Math.max(0, org.seats - existing.length) }];
    const taken = new Set(existing.map(x => x.login).filter(Boolean)), out = [];
    for (const name of names) {
      const login = uniqueLogin(username(name), taken), email = `${login}@${org.slug}.${STUDENT_DOMAIN}`;
      const l = await newLogin(email, { display_name: name, country: org.country, role: 'student' });
      if (l.error) return [207, { students: out, error: l.error, at: name }];   // keep what was made; the school sees which name stopped it
      await db('learners', { method: 'POST', prefer: 'return=minimal', body: { user_id: l.id, nickname: name.split(' ').pop().slice(0, 24).padEnd(2, '.'), certificate_name: name,
        stage: cls.stage, consent_status: 'not_required', country: org.country, org_id: org.id, class_id: cls.id, login } });
      const lr = (await db(`learners?user_id=eq.${l.id}&select=id`))[0];
      if (lr) await db('consents', { method: 'POST', prefer: 'return=minimal', body: [['terms', true], ['privacy', true], ['parental_consent', true], ['ai_text', b.ai === true], ['ai_photo', b.ai === true], ['voice', b.ai === true]]
        .map(([kind, given]) => ({ parent_id: l.id, learner_id: lr.id, kind, given, actor: 'school', who: `${org.name} <${me.email}>`.slice(0, 300), method: 'school', version: String(b.version || '').slice(0, 40) || 'school' })) });
      if (lr) await db('rpc/org_enrol', { method: 'POST', prefer: 'return=minimal', body: { p_learner: lr.id } });
      out.push({ name, login: `${login}@${org.slug}`, password: l.password });
    }
    return [200, { students: out }];
  }

  if (action === 'reset_password' || action === 'remove_student') {
    if (!UUID.test(String(b.learner_id || ''))) return [400, { error: 'bad_request' }];
    const l = (await db(`learners?id=eq.${b.learner_id}&org_id=eq.${org.id}&select=id,user_id,login,class_id`))[0]; if (!l) return [403, { error: 'forbidden' }];
    if (action === 'remove_student') {
      if (!manager) return [403, { error: 'manager_only' }];
      const r = await authApi(`/${l.user_id}`, 'DELETE'); if (!r.ok) return [502, { error: 'remove_failed' }];   // profile and learner records cascade
      return [200, { removed: true }];
    }
    if (!manager) { const c = (await db(`org_classes?id=eq.${l.class_id}&select=teacher_id`))[0]; if (!c || c.teacher_id !== me.id) return [403, { error: 'forbidden' }]; }
    const pw = password(); const r = await authApi(`/${l.user_id}`, 'PUT', { password: pw }); if (!r.ok) return [502, { error: 'reset_failed' }];
    return [200, { login: `${l.login}@${org.slug}`, password: pw }];
  }
  return [400, { error: 'bad_action' }];
}
