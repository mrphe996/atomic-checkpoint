// Sends the queued rows of public.email_outbox through Resend. Does nothing until RESEND_API_KEY and MAIL_FROM are set.
// Each row is claimed (queued → sent) before it is sent, so two runs never send it twice; an error marks it failed.
// The words and the look are in mail-core.js, the day of a learner is read by day.js; a letter to our own mailbox stays plain text.
import './report-core.js';
import './mail-core.js';
import { facts } from './day.js';
const MC = globalThis.MailCore;
export const view = m => (/@camday\.academy$/i.test(m.to_email || '') ? {} : MC.render(m.kind, m.data, new Date(), m) || {});
export async function flush(env, f = fetch, ms = 100000) {   // shortcut: about 100 letters in one run; the others wait for the next letter that wakes the mailer – give it a clock of its own when an evening has more
  const key = env('RESEND_API_KEY'), from = env('MAIL_FROM');
  if (!key || !from) return { skipped: 'no RESEND_API_KEY / MAIL_FROM' };
  const svc = env('SUPABASE_SERVICE_ROLE_KEY');
  const rest = (p, o = {}) => f(`${env('SUPABASE_URL')}/rest/v1/${p}`, { ...o, headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json', Prefer: 'return=representation' } }).then(async r => { if (!r.ok) throw new Error(`db ${r.status}`); return r.json(); });
  const set = (m, o, more = '') => rest(`email_outbox?id=eq.${m.id}${more}`, { method: 'PATCH', body: JSON.stringify(o) });
  const post = async mail => { for (let i = 0; ; i++) {
    const r = await f('https://api.resend.com/emails', { method: 'POST', headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' }, body: JSON.stringify(mail) }), why = r.ok ? '' : `resend ${r.status}: ${(await r.text()).slice(0, 300)}`;
    if (r.status !== 429 || i > 2 || !why.includes('rate_limit')) return { why, used: Number(r.headers.get('x-resend-daily-quota')) };   // only the free plan sends this header: the letters of the day so far, of 100
    await new Promise(x => setTimeout(x, 1000 * Math.min(5, Number(r.headers.get('retry-after') ?? 1)))); } };
  let sent = 0, failed = 0, used = 0;
  for (const end = Date.now() + ms, tried = new Set(); Date.now() < end;) {
    const rows = (await rest('email_outbox?status=eq.queued&order=id&limit=20&select=id,learner_id,to_email,subject,body,kind,data')).filter(m => !tried.has(m.id)); if (!rows.length) break;
    for (const m of rows) {
      tried.add(m.id); let mail = null, now = { status: 'sent', sent_at: new Date().toISOString() };
      if (m.kind === 'daily_report' && used >= 80) now = { status: 'skipped', error: 'the last letters of the day are kept for codes and payments (free plan of Resend: 100 a day)' };
      else try {
        m.data = await facts(m, rest, f); mail = m.data && { from, to: [m.to_email], reply_to: 'support@camday.academy', subject: m.subject, text: m.body, ...view(m) };
        if (!mail) now = { status: 'skipped', error: 'nothing was done that day' }; else if (!mail.text) throw new Error('a letter without words'); else now.subject = mail.subject;
      } catch (e) { now = { status: 'failed', error: String(e.message).slice(0, 300) }; }
      if (!(await set(m, now, '&status=eq.queued')).length) continue;   // another run took it
      if (now.status !== 'sent') { if (now.status === 'failed') failed++; continue; }
      const r = await post(mail); used = Math.max(used, r.used || 0);
      if (!r.why) sent++; else { failed++; await set(m, { status: 'failed', sent_at: null, error: r.why }); }
    }
  }
  return { sent, failed };
}
