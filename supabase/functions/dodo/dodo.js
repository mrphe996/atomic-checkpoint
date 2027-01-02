// Dodo Payments (international card; Dodo is the Merchant of Record). One edge function, verify_jwt off, two routes:
//   POST …/dodo/checkout  signed-in account: { learner, stages: [course keys], term } → { url } of Dodo's hosted checkout
//   POST …/dodo/webhook   Dodo, signed (Standard Webhooks): on payment.succeeded the payment is read back from Dodo, the product
//                         must be the one for that number of courses and plan, then public.card_grant opens the courses once.
//                         On refund.succeeded / dispute.lost / dispute.accepted the payment is read back too, and public.card_revoke closes
//                         the courses if the money went back in full (a partial refund is only noted).
// Secrets: DODO_API_KEY, DODO_WEBHOOK_SECRET (whsec_…); DODO_ENV (test | live, default test); DODO_PRODUCTS = {"6m":[1 course, 2, 3],"12m":[…]} (required for live).
const STAGES = [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 23, 24, 25, 26, 27, 28, 29];
const SITE = /^(https:\/\/(camday\.academy|camday-staging\.thidodaihochehe\.workers\.dev|atomic-checkpoint-[a-z0-9-]+-mrphe996s-projects\.vercel\.app)|http:\/\/localhost:\d+)$/;
const UUID = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const base = env => (env('DODO_ENV') === 'live' ? 'https://live.dodopayments.com' : 'https://test.dodopayments.com');
export const same = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };

// test-mode products (Dodo dashboard, 14 Dec 2026): 1, 2, 3 courses; live mode needs DODO_PRODUCTS (its ids differ)
const TEST_PRODUCTS = { '6m': ['pdt_0Nu5TMp8mRoD8rEjU2Q8L', 'pdt_0Nu5TTZFGYqT6EP6pTwz6', 'pdt_0Nu5TaJ9dQZwhMetCVaML'], '12m': ['pdt_0Nu5TeIqqzx0jOTzZnUkl', 'pdt_0Nu5TiG8TujbuxseEZbLp', 'pdt_0Nu5Tl4MCDn8CqG5JVVXz'] };
export function productFor(env, n, term) {
  let P = env('DODO_ENV') === 'live' ? {} : TEST_PRODUCTS; try { if (env('DODO_PRODUCTS')) P = JSON.parse(env('DODO_PRODUCTS')); } catch (e) { P = {}; }
  return ((P[term === '12m' ? '12m' : '6m']) || [])[n - 1] || null;
}
// 1–3 different courses of one stage (the same rule as bank transfers); null when fine
export function checkCourses(stages, term) {
  if (!Array.isArray(stages) || stages.length < 1 || stages.length > 3) return 'bad_courses';
  if (new Set(stages).size !== stages.length || stages.some(s => !STAGES.includes(s)) || stages.some(s => s % 10 !== stages[0] % 10)) return 'bad_courses';
  if (term !== '6m' && term !== '12m') return 'bad_term';
  return null;
}

// who buys what: the login token, a learner of that account and courses not open yet; { fail } is the answer when something is wrong (also used by payos)
export async function buyer(auth, body, env, f) {
  const fail = (status, error) => ({ fail: [status, { error }] });
  const tok = String(auth || '').replace(/^Bearer\s+/i, '');
  if (!tok) return fail(401, 'sign_in');
  const svc = env('SUPABASE_SERVICE_ROLE_KEY'), db = p => f(`${env('SUPABASE_URL')}${p}`, { headers: { apikey: svc, Authorization: `Bearer ${svc}` } });
  const ur = await f(`${env('SUPABASE_URL')}/auth/v1/user`, { headers: { apikey: env('SUPABASE_ANON_KEY') || svc, Authorization: `Bearer ${tok}` } });
  if (!ur.ok) return fail(401, 'sign_in');
  const user = await ur.json();
  const { learner, stages, term } = body || {};
  const bad = checkCourses(stages, term); if (bad) return fail(400, bad);
  if (!UUID.test(String(learner || '')) || !UUID.test(String(user.id || ''))) return fail(400, 'bad_learner');
  const lr = await db(`/rest/v1/learners?id=eq.${learner}&or=(user_id.eq.${user.id},parent_id.eq.${user.id})&select=id`);
  if (!lr.ok) return fail(500, 'db');
  if (!(await lr.json()).length) return fail(403, 'not_your_learner');
  const er = await db(`/rest/v1/enrolments?learner_id=eq.${learner}&status=eq.active&stage=in.(${stages.join(',')})&select=stage`);
  if (er.ok && (await er.json()).length) return fail(409, 'already_enrolled');
  // another Stage opens with 70 % of the Unit Tests of the present one, as the page says (the database has the rule; MOVE-ON-02)
  const mv = await db(`/rest/v1/rpc/may_open_level?p_learner=${learner}&p_level=${stages[0] % 10}`);
  if (mv.ok && (await mv.json()) === false) return fail(409, 'stage_locked');
  return { user, learner, stages, term };
}
// the page the family came from, when it is ours
export const siteOf = (origin, env) => (SITE.test(origin || '') ? origin : (env('SITE_URL') || 'https://camday.academy'));

export async function checkout(auth, origin, body, env, f = fetch) {
  const key = env('DODO_API_KEY');
  if (!key) return [503, { error: 'payments_closed' }];
  const { fail, user, learner, stages, term } = await buyer(auth, body, env, f);
  if (fail) return fail;
  const product = productFor(env, stages.length, term);
  if (!product) return [503, { error: 'payments_closed' }];
  const r = await f(`${base(env)}/checkouts`, { method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ product_cart: [{ product_id: product, quantity: 1 }], customer: { email: user.email }, return_url: `${siteOf(origin, env)}/?card=back`,
      metadata: { learner_id: learner, stages: stages.join(','), term } }) });
  if (!r.ok) { console.error('dodo checkout', r.status, await r.text().catch(() => '')); return [502, { error: 'payments_unavailable' }]; }
  const j = await r.json();
  if (!j.checkout_url) return [502, { error: 'payments_unavailable' }];
  return [200, { url: j.checkout_url, session: j.session_id }];
}

const b64enc = buf => btoa(String.fromCharCode(...new Uint8Array(buf)));
const b64dec = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));
// Standard Webhooks: HMAC-SHA256 of "<id>.<timestamp>.<raw body>" with the base64 key after "whsec_"; header "v1,<sig> v1,<sig2>"; 5 minutes
export async function verify(secret, id, ts, header, raw, now = Date.now()) {
  if (!secret || !id || !ts || !header || !/^\d+$/.test(String(ts)) || Math.abs(now / 1000 - Number(ts)) > 300) return false;
  let keyBytes; try { keyBytes = b64dec(String(secret).replace(/^whsec_/, '')); } catch (e) { return false; }
  const key = await crypto.subtle.importKey('raw', keyBytes, { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  const mine = b64enc(await crypto.subtle.sign('HMAC', key, new TextEncoder().encode(`${id}.${ts}.${raw}`)));
  return String(header).split(' ').some(p => { const [v, s] = p.split(','); return v === 'v1' && same(s || '', mine); });
}

// amounts come in the currency's smallest unit: cents for USD, whole dong for VND (Dodo may charge in the buyer's currency)
export function fmt(n, cur) {
  let d = 2; try { d = new Intl.NumberFormat('en', { style: 'currency', currency: cur || 'USD' }).resolvedOptions().maximumFractionDigits; } catch (e) { }
  return `${(n / 10 ** d).toLocaleString('en', { minimumFractionDigits: d, maximumFractionDigits: d })} ${cur || ''}`.trim();
}

export async function webhook(h, raw, env, f = fetch, now = Date.now()) {
  if (!env('DODO_WEBHOOK_SECRET') || !env('DODO_API_KEY')) return [503, { error: 'not configured' }];
  if (!await verify(env('DODO_WEBHOOK_SECRET'), h['webhook-id'], h['webhook-timestamp'], h['webhook-signature'], raw, now)) return [401, { error: 'signature' }];
  let ev; try { ev = JSON.parse(raw); } catch (e) { return [400, { error: 'json' }]; }
  const back = REVOKE.includes(ev.type);
  if (ev.type !== 'payment.succeeded' && !back) return [200, { ignored: ev.type || 'no type' }];
  const id = ev.data && ev.data.payment_id;
  if (!id) return [200, { ignored: 'no payment_id' }];
  // only what Dodo holds counts: read the payment back
  const pr = await f(`${base(env)}/payments/${encodeURIComponent(id)}`, { headers: { Authorization: `Bearer ${env('DODO_API_KEY')}` } });
  if (pr.status === 404) return [200, { ignored: 'unknown payment' }];   // e.g. the dashboard's sample event: retrying never helps
  if (!pr.ok) return [502, { error: `dodo ${pr.status}` }];   // Dodo retries the webhook
  const p = await pr.json(), md = p.metadata || {};
  if (back) {
    const refunds = (p.refunds || []).filter(x => x.status === 'succeeded'), sum = refunds.reduce((t, x) => t + (Number(x.amount) || 0), 0);
    const full = refunds.some(x => x.is_partial === false) || (p.total_amount > 0 && sum >= p.total_amount)
      || (p.disputes || []).some(d => ['dispute_lost', 'dispute_accepted'].includes(d.dispute_status));
    return rpc(env, f, 'card_revoke', { p_txn: String(id), p_full: full, p_note: `${ev.type}${sum ? ' ' + fmt(sum, p.currency) : ''}` });
  }
  if (p.status !== 'succeeded') return [200, { ignored: `status ${p.status}` }];
  const stages = String(md.stages || '').split(',').filter(Boolean).map(Number), term = md.term === '12m' ? '12m' : '6m';
  const product = productFor(env, stages.length, term), bought = (p.product_cart || []).map(x => x.product_id);
  const ok = !checkCourses(stages, term) && !!product && bought.length === 1 && bought[0] === product && UUID.test(String(md.learner_id || ''));
  const cents = Number.isInteger(p.total_amount) ? p.total_amount : 0, money = fmt(cents, p.currency);
  return rpc(env, f, 'card_grant', { p_txn: String(id), p_learner: UUID.test(String(md.learner_id || '')) ? md.learner_id : null, p_stages: stages, p_term: term, p_cents: cents, p_amount: money, p_ok: ok,
      p_note: `${money} · ${bought.join(',')} · ${md.stages || '-'} ${term}${ok ? '' : ' · product or courses do not match'}` });
}
const REVOKE = ['refund.succeeded', 'dispute.lost', 'dispute.accepted'];
async function rpc(env, f, fn, args) {
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const r = await f(`${env('SUPABASE_URL')}/rest/v1/rpc/${fn}`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' }, body: JSON.stringify(args) });
  if (!r.ok) return [500, { error: `db ${r.status}` }];
  return [200, { result: await r.json() }];
}
