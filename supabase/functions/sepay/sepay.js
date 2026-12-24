// SePay webhook: SePay POSTs each bank transaction with "Authorization: Apikey <SEPAY_API_KEY>".
// Incoming transfers whose memo holds "CAMDAY <8 hex> [course keys] [12M]" go to public.bank_auto_confirm, which grants once per
// transaction id. SePay wants 200 {"success":true}; any other answer makes it retry, so only real failures return 5xx.
const MEMO = /CAMDAY\s*([0-9A-F]{8})((?:\s+\d{1,2}(?![\dM]))*)(\s*12M\b)?/i;   // " 12M" = the 1-year plan (web/app.js vietqrCard)

const same = (a, b) => { if (a.length !== b.length) return false; let d = 0; for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i); return d === 0; };

export function parseMemo(s) {
  const m = MEMO.exec(String(s || ''));
  return m && { code: m[1].toUpperCase(), stages: m[2].trim() ? m[2].trim().split(/\s+/).map(Number) : [], term: m[3] ? '12m' : '6m' };
}

// prices in đồng before VAT, the ones the app shows (tools/write-config.mjs, vietqr); payos uses both of these too
export const prices = env => ({ p_course: Number(env('VND_COURSE') || 1250000), p_bundle: Number(env('VND_BUNDLE') || 2990000), p_vat: Number(env('VAT_PCT') || 10), p_off12: Number(env('PLAN_YEAR_OFF') || 30) });
export const confirm = (env, f, payment) => { const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  return f(`${env('SUPABASE_URL')}/rest/v1/rpc/bank_auto_confirm`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' },
    body: JSON.stringify({ ...payment, ...prices(env) }) }); };

export async function handle(auth, body, env, f = fetch) {
  const key = env('SEPAY_API_KEY');
  if (!key) return [503, { success: false, error: 'not configured' }];
  if (!same(String(auth || ''), `Apikey ${key}`)) return [401, { success: false }];
  if (!body || body.transferType !== 'in' || !Number.isInteger(body.transferAmount) || body.id == null) return [200, { success: true, ignored: 'not an incoming transfer' }];
  const memo = parseMemo(body.content) || parseMemo(body.description);
  if (!memo) return [200, { success: true, ignored: 'no CAMDAY code' }];
  const r = await confirm(env, f, { p_txn: String(body.id), p_code: memo.code, p_stages: memo.stages, p_amount: body.transferAmount,
    p_memo: String(body.content || body.description || ''), p_term: memo.term });
  if (!r.ok) return [500, { success: false, error: `db ${r.status}` }];
  return [200, { success: true, result: await r.json() }];
}
