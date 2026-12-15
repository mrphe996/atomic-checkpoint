// Daily study reminders: takes today's devices from the database (push_take marks them sent), sends each a Web Push message,
// and forgets devices the push service says are gone (404/410). Does nothing until VAPID_PUBLIC_KEY and VAPID_PRIVATE_KEY are set.
export async function run(env, send, f = fetch) {
  if (!env('VAPID_PUBLIC_KEY') || !env('VAPID_PRIVATE_KEY')) return { skipped: 'no VAPID keys' };
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const rpc = (fn, body = {}) => f(`${env('SUPABASE_URL')}/rest/v1/rpc/${fn}`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
  const r = await rpc('push_take'); if (!r.ok) throw new Error('push_take ' + r.status);
  let sent = 0, gone = 0, failed = 0;
  for (const d of await r.json()) {
    const msg = { title: 'Camday', body: `${d.name}, time for today's practice – your review cards are waiting.`, url: '/#home', tag: 'camday-daily' };
    try { await send({ endpoint: d.endpoint, keys: { p256dh: d.p256dh, auth: d.auth } }, JSON.stringify(msg)); sent++; }
    catch (e) { if (e && (e.statusCode === 404 || e.statusCode === 410)) { await rpc('push_gone', { p_endpoint: d.endpoint }); gone++; } else failed++; }
  }
  return { sent, gone, failed };
}
