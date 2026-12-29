// POST /functions/v1/mailer — called by the email_outbox insert trigger (pg_net). It only sends rows already queued, so it needs no caller check.
// It answers after 4 seconds at the latest and goes on by itself: pg_net hangs up after 5, and an evening of letters takes longer.
import { flush } from './mailer.js';
declare const EdgeRuntime: { waitUntil(p: Promise<unknown>): void };
const env = (k: string) => Deno.env.get(k) || '';
Deno.serve(async () => {
  const work = flush(env).then(r => Response.json(r), e => { console.error(e); return Response.json({ error: 'server' }, { status: 500 }); });
  EdgeRuntime.waitUntil(work);
  return Promise.race([work, new Promise<Response>(x => setTimeout(() => x(Response.json({ running: true })), 4000))]);
});
