// Sends queued rows of public.email_outbox through Resend. Does nothing until RESEND_API_KEY and MAIL_FROM are set.
// Each row is claimed (queued → sent) before it is sent, so two runs never send it twice; a Resend error marks it failed.
// Rows with `data` and a known kind (weekly_report, placement_result) are rendered by report-core.js (HTML + text).
import './report-core.js';
const RC = globalThis.ReportCore;
export function view(m) {   // { text, html } for templated rows; {} keeps the plain body
  let r = null; try { r = m.data && RC ? RC.render(m.kind, m.data) : null; } catch (e) { console.error('render', m.id, e); }
  return r ? { text: r.text, html: r.html } : {};
}
export async function flush(env, f = fetch, max = 20) {
  const key = env('RESEND_API_KEY'), from = env('MAIL_FROM');
  if (!key || !from) return { skipped: 'no RESEND_API_KEY / MAIL_FROM' };
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const rest = (p, o = {}) => f(`${env('SUPABASE_URL')}/rest/v1/${p}`, { ...o, headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json', Prefer: 'return=representation' } }).then(async r => { if (!r.ok) throw new Error(`db ${r.status}`); return r.json(); });
  const rows = await rest(`email_outbox?status=eq.queued&order=id&limit=${max}&select=id,to_email,subject,body,kind,data`);
  let sent = 0, failed = 0;
  for (const m of rows) {
    const mine = await rest(`email_outbox?id=eq.${m.id}&status=eq.queued`, { method: 'PATCH', body: JSON.stringify({ status: 'sent', sent_at: new Date().toISOString() }) });
    if (!mine.length) continue;   // another run took it
    const r = await f('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: JSON.stringify(Object.assign({ from, to: [m.to_email], subject: m.subject, text: m.body }, view(m))) });
    if (r.ok) sent++;
    else { failed++; await rest(`email_outbox?id=eq.${m.id}`, { method: 'PATCH', body: JSON.stringify({ status: 'failed', sent_at: null, error: `resend ${r.status}: ${(await r.text()).slice(0, 300)}` }) }); }
  }
  return { sent, failed };
}
