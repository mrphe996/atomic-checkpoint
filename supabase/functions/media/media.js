// Lesson videos live in the private bucket `lesson-videos`, lesson books, reading packs and experiment media in `lesson-docs` (production project).
// POST /functions/v1/media { f: "sc7/3-1-2.mp4" | "books/c7u03.pdf" | "books/c7u03/p0005.webp" | "read/m7u03.pdf" | "xp/s7u05-guide.mp4" },
// with the learner's login token when signed in (either Camday project: production or staging). Answers { url } signed for 4 hours, or 401/403.
// Who may watch what (the same rules as the app; open.js names the films, a file name alone does not say which lesson plays it):
//   everybody            the whole of Unit 3 of every course, films and documents (the home page shows it), and the film of lesson 1.1; the Unit 1 experiment guide
//   a learner who tries  all of Units 1 and 3 of the own Stage; a school's student has the subjects of the school only (mayTry, the same rule as the page and the Unit Test)
//   the course itself    an active, unexpired enrolment of one of the account's learners, a tester, admin, marker or school staff (public.media_access)
import { UNITS, OPEN, GUEST, FREE, mayTry } from './open.js';
const PATH = /^((sc|s|e)([1-9])g?\/b?\d{1,2}-\d{1,2})(?:-\d{1,2})?\.mp4$/;
const STAGING = { url: 'https://condufamthngjudcdtgs.supabase.co', key: 'sb_publishable_4qi61SaPrMO_cDsEWcfOag_QJac0izy' };   // public key

// books: c = Mathematics, s = Science, e = English; reading packs: m = Mathematics; experiments: s = Science
const DOC = /^(?:books\/([cse])([1-9])u(\d{2})(?:\.pdf|\/p\d{4}\.webp)|read\/(m)([1-9])u(\d{2})\.pdf|xp\/(s)([1-9])u(\d{2})-(?:guide\.(?:mp4|jpg)|bench\.webp))$/;
// "sc7/3-1-2.mp4" → { stage: 7, film: 'sc7/3-1' }; "books/c7u03.pdf" → { stage: 17, unit: 3, doc: 'books' }; course keys: Science n, Mathematics 10+n, English 20+n
export function parse(f) {
  f = String(f || '');
  const d = DOC.exec(f);
  if (d) { const [k, n, u] = d[1] ? d.slice(1, 4) : d[4] ? d.slice(4, 7) : d.slice(7, 10); return { stage: (k === 'c' || k === 'm' ? 10 : k === 'e' ? 20 : 0) + Number(n), unit: Number(u), doc: f.split('/')[0] }; }
  const m = PATH.exec(f); if (!m) return null;
  return { stage: (m[2] === 's' ? 10 : m[2] === 'e' ? 20 : 0) + Number(m[3]), film: m[1] };
}
export const openToAll = v => (v.doc ? OPEN.includes(v.unit) || v.doc === 'xp' && v.unit === 1 : GUEST.includes(v.film));
export const freePlan = v => (v.doc ? UNITS.includes(v.unit) : FREE.includes(v.film));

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
    if (freePlan(v)) {   // free for the learners of the Stage (TRY-RIGHT-01); whose learners they are: ownsLearner in edge/supa.js
      const { id } = await u.json(), l = await f(`${p.url}/rest/v1/learners?or=(parent_id.eq.${id},and(user_id.eq.${id},consent_status.neq.pending))&select=stage,org_id`, { headers: h });
      ok = l.ok && (await l.json()).some(x => mayTry(x, v.stage));
    }
    if (!ok) {
      const r = await f(`${p.url}/rest/v1/rpc/media_access`, { method: 'POST', headers: h, body: JSON.stringify({ p_stage: v.stage }) });
      ok = r.ok && (await r.json()) === true;
    }
    if (!ok) return [403, { error: 'not_in_your_courses' }];
  }
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const s = await f(`${env('SUPABASE_URL')}/storage/v1/object/sign/${v.doc ? 'lesson-docs' : 'lesson-videos'}/${path}`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' }, body: JSON.stringify({ expiresIn: 4 * 3600 }) });
  if (!s.ok && env('SUPABASE_URL') === STAGING.url) {   // staging keeps only the files that are being tried out
    const p = await f('https://camrubtiydncxqyjmkja.supabase.co/functions/v1/media', { method: 'POST', headers: { 'Content-Type': 'application/json', ...(auth ? { Authorization: auth } : {}) }, body: JSON.stringify({ f: path }) });
    return [p.status, await p.json()];
  }
  if (!s.ok) return [s.status === 404 || s.status === 400 ? 404 : 502, { error: 'no_video' }];
  const j = await s.json();
  return [200, { url: `${env('SUPABASE_URL')}/storage/v1${j.signedURL}` }];
}
