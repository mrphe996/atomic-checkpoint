// POST /functions/v1/mailer — called by the email_outbox insert trigger (pg_net). It only sends rows already queued, so it needs no caller check.
import { flush } from './mailer.js';
const env = (k: string) => Deno.env.get(k) || '';
Deno.serve(async () => {
  try { return Response.json(await flush(env)); }
  catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500 }); }
});
