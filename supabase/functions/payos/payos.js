// payOS (Casso): bank transfer by VietQR into the company's account. One edge function, verify_jwt off, three routes:
//   POST …/payos/checkout  signed-in account: { learner, stages: [course keys], term, agree: version of the terms on screen, total: the price on screen } → { url, order }: payOS's payment page and the order number
//   POST …/payos/webhook   payOS, signed with the checksum key: the order is paid, public.bank_auto_confirm opens the courses, once per order
//   POST …/payos/check     { order } from the family's browser on the way back → { status }: asks payOS too, so a late or lost webhook does not matter
// payOS keeps no note of the learner or the courses, so each order is written to public.bank_txns before it can be paid: 'payos:<order>', status
// 'ordered', note = plan, detail = buyer, price, VAT and the terms agreed to (the contract page of the app is drawn from it). bank_auto_confirm puts 'sepay:' in front of everything it counts: a paid order is a second row, 'sepay:payos:<order>'.
// Secrets: PAYOS_CLIENT_ID, PAYOS_API_KEY, PAYOS_CHECKSUM_KEY (my.payos.vn, payment channel); prices as in sepay.js. payOS has no test mode:
// VND_COURSE=2000 on staging makes a real transfer cheap.
import { buyer, same, siteOf } from '../dodo/dodo.js';
import { confirm, prices } from '../sepay/sepay.js';

const ready = env => !!(env('PAYOS_CLIENT_ID') && env('PAYOS_API_KEY') && env('PAYOS_CHECKSUM_KEY'));
const SUBJECT = ['Khoa học', 'Toán', 'Tiếng Anh'];   // course keys 1–9, 11–19, 21–29

// what a plan costs: the sums web/app.js shows; with VAT it is what bank_auto_confirm checks
export function priceOf(env, n, term) {
  const P = prices(env); let b = n >= 3 ? P.p_bundle : n * P.p_course;
  if (term === '12m') b = Math.round(b * 2 * (100 - P.p_off12) / 100 / 1000) * 1000;
  return { base: b, vat: Math.round(b * P.p_vat / 100) };
}
export const dueFor = (env, n, term) => { const p = priceOf(env, n, term); return p.base + p.vat; };

// payOS's signature: HMAC-SHA256 (hex) of "key=value&…", keys in order, null as an empty text
const sorted = o => Object.fromEntries(Object.keys(o).sort().map(k => [k, o[k]]));
export async function sign(key, data) {
  const enc = new TextEncoder(), text = Object.entries(sorted(data)).map(([k, v]) => `${k}=${[null, 'null', 'undefined'].includes(v) ? '' : Array.isArray(v) ? JSON.stringify(v.map(sorted)) : v}`).join('&');
  const k = await crypto.subtle.importKey('raw', enc.encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return [...new Uint8Array(await crypto.subtle.sign('HMAC', k, enc.encode(text)))].map(b => b.toString(16).padStart(2, '0')).join('');
}

// payOS answers HTTP 200 even when it refuses: only code '00' is a yes
async function api(env, f, path, body) {
  const r = await f(`https://api-merchant.payos.vn/v2/payment-requests${path}`, { method: body ? 'POST' : 'GET', body: body && JSON.stringify(body),
    headers: { 'x-client-id': env('PAYOS_CLIENT_ID'), 'x-api-key': env('PAYOS_API_KEY'), 'Content-Type': 'application/json' } });
  const j = await r.json().catch(() => ({}));
  if (j.code === '00' && j.data) return j.data;
  console.error('payos', path || 'create', r.status, j.code, j.desc); return null;
}
const ledger = (env, f, query, row) => { const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  return f(`${env('SUPABASE_URL')}/rest/v1/bank_txns${query}`, { method: row ? 'POST' : 'GET', body: row && JSON.stringify(row), headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' } }); };

export async function checkout(auth, origin, body, env, f = fetch, now = Date.now()) {
  if (!ready(env)) return [503, { error: 'payments_closed' }];
  const { fail, user, learner, stages, term } = await buyer(auth, body, env, f);
  if (fail) return fail;
  const version = String(body.agree || '').slice(0, 40); if (!version) return [400, { error: 'agree_first' }];   // no order without a yes to its price and terms
  const { base, vat } = priceOf(env, stages.length, term), amount = base + vat, order = now;   // the time in ms: one number per order, also when two sites share a channel
  if (Number(body.total) !== amount && !env('SUPABASE_URL').startsWith('https://condufamthngjudcdtgs.')) return [409, { error: 'price_changed' }];   // never charge another sum than the one agreed to (staging takes a small test price)
  const w = await ledger(env, f, '', { txn: `payos:${order}`, learner_id: learner, stages, amount, status: 'ordered', note: term,
    detail: { buyer: { name: (user.user_metadata || {}).display_name || '', email: (user.app_metadata || {}).contact || user.email || '' }, base, vat, version, agreed_at: new Date(now).toISOString() } });
  if (!w.ok) return [500, { error: 'db' }];
  const url = `${siteOf(origin, env)}/?card=back`, signed = { amount, cancelUrl: url, description: 'CAMDAY', orderCode: order, returnUrl: url };   // description: 9 characters at most
  const link = await api(env, f, '', { ...signed, signature: await sign(env('PAYOS_CHECKSUM_KEY'), signed), expiredAt: Math.floor(now / 1000) + 3600,
    items: [{ name: `Camday Stage ${stages[0] % 10}: ${stages.map(s => SUBJECT[Math.floor(s / 10)]).join(', ')} (${term === '12m' ? '1 năm' : '6 tháng'})`, quantity: 1, price: amount }] });
  return link && link.checkoutUrl ? [200, { url: link.checkoutUrl, order }] : [502, { error: 'payments_unavailable' }];
}

// Opens the courses of an order that is paid. `paid` = the amount in a signed webhook; without it, or when it is only a part, payOS is asked.
async function settle(env, f, order, paid) {
  const r = await ledger(env, f, `?txn=eq.payos:${order}&select=learner_id,stages,amount,note`);
  if (!r.ok) return [500, { error: 'db' }];
  const o = (await r.json())[0];
  if (!o) return [404, { error: 'no_order' }];
  if (!(paid >= o.amount)) {
    const p = await api(env, f, `/${order}`);
    if (!p) return [502, { error: 'payments_unavailable' }];
    if (p.status !== 'PAID') return [200, { status: p.status }];
    paid = p.amountPaid;
  }
  const c = await confirm(env, f, { p_txn: `payos:${order}`, p_code: String(o.learner_id || 'deleted').replace(/-/g, ''), p_stages: o.stages, p_amount: paid, p_memo: `payOS ${order} ${o.note}`, p_term: o.note });
  if (!c.ok) return [500, { error: `db ${c.status}` }];
  const out = await c.json(); if (out.review) console.error('payos: paid but not opened', order, out.review);
  return [200, { status: 'PAID' }];
}

export async function webhook(raw, env, f = fetch) {
  if (!ready(env)) return [503, { error: 'not configured' }];
  let ev; try { ev = JSON.parse(raw) || {}; } catch (e) { return [400, { error: 'json' }]; }
  const d = ev.data;
  if (!d || typeof d !== 'object' || !same(String(ev.signature || ''), await sign(env('PAYOS_CHECKSUM_KEY'), d))) return [401, { error: 'signature' }];
  const [status, out] = await settle(env, f, Number(d.orderCode), d.code === '00' ? d.amount : 0);
  return status === 404 ? [200, { ignored: 'not our order' }] : [status, out];   // e.g. the sample payOS sends when the address is saved
}

// no login needed: the answer is one word, and only an order payOS calls paid is opened
export async function check(body, env, f = fetch) {
  if (!ready(env)) return [503, { error: 'payments_closed' }];
  return body && Number.isSafeInteger(body.order) ? settle(env, f, body.order) : [400, { error: 'bad_order' }];
}
