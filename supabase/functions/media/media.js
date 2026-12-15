// Lesson videos live in the private bucket `lesson-videos` (production project). POST /functions/v1/media { f: "sc7/3-1-2.mp4" },
// with the learner's login token when signed in (either Camday project: production or staging). Answers { url } signed for 4 hours, or 401/403.
// Who may watch what (the same rules as the app):
//   anyone, no account   topic x.1 of Unit 1 and Unit 3 (the visitor preview and the home-page demo)
//   any account          all of Unit 3 (the free plan)
//   the course itself    an active, unexpired enrolment of one of the account's learners, a tester, admin, marker or school staff (public.media_access)
const PATH = /^(sc|s|e)([1-9])(g?)\/(\d{1,2})-(\d{1,2})(?:-\d{1,2})?\.mp4$/;
const STAGING = { url: 'https://condufamthngjudcdtgs.supabase.co', key: 'sb_publishable_4qi61SaPrMO_cDsEWcfOag_QJac0izy' };   // public key

// "sc7/3-1-2.mp4" → { stage: 7, unit: 3, sec: 1 }; course keys: Science n, Mathematics 10+n, English 20+n
export function parse(f) {
  const m = PATH.exec(String(f || '')); if (!m) return null;
  return { stage: (m[1] === 's' ? 10 : m[1] === 'e' ? 20 : 0) + Number(m[2]), unit: Number(m[4]), sec: Number(m[5]) };
}
export const openToAll = v => (v.unit === 1 || v.unit === 3) && v.sec <= 1;

// the project that issued the login token (its "iss"): production or staging only
export function issuer(tok, env) {
  try {
    const p = JSON.parse(atob(String(tok).split('.')[1].replace(/-/g, '+').replace(/_/g, '/')));
    const iss = String(p.iss || '');
    if (iss === `${env('SUPABASE_URL')}/auth/v1`) return { url: env('SUPABASE_URL'), key: env('SUPABASE_ANON_KEY') };
    if (iss === `${STAGING.url}/auth/v1`) return STAGING;
  } catch (e) { }
  return null;
}

export async function handle(auth, body, env, f = fetch) {
  const path = String((body || {}).f || '').split('?')[0], v = parse(path);
  if (!v) return [400, { error: 'bad_file' }];
  let ok = openToAll(v);
  if (!ok) {
    const tok = String(auth || '').replace(/^Bearer\s+/i, ''), p = tok && issuer(tok, env);
    if (!p) return [401, { error: 'sign_in' }];
    const h = { apikey: p.key, Authorization: `Bearer ${tok}`, 'Content-Type': 'application/json' };
    const u = await f(`${p.url}/auth/v1/user`, { headers: h });
    if (!u.ok) return [401, { error: 'sign_in' }];
    if (v.unit === 3) ok = true;   // the free plan
    else {
      const r = await f(`${p.url}/rest/v1/rpc/media_access`, { method: 'POST', headers: h, body: JSON.stringify({ p_stage: v.stage }) });
      ok = r.ok && (await r.json()) === true;
    }
    if (!ok) return [403, { error: 'not_in_your_courses' }];
  }
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const s = await f(`${env('SUPABASE_URL')}/storage/v1/object/sign/lesson-videos/${path}`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ expiresIn: 4 * 3600 }) });
  if (!s.ok) return [s.status === 404 || s.status === 400 ? 404 : 502, { error: 'no_video' }];
  const j = await s.json();
  return [200, { url: `${env('SUPABASE_URL')}/storage/v1${j.signedURL}` }];
}
