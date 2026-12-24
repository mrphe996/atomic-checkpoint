// POST /functions/v1/payos/checkout, /payos/check and /payos/webhook — see payos.js. verify_jwt off: checkout checks the login token itself,
// the webhook is checked with payOS's signature.
import { check, checkout, webhook } from './payos.js';
const env = (k: string) => Deno.env.get(k) || '';
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return Response.json({ error: 'method' }, { status: 405, headers: cors });
  const route = new URL(req.url).pathname.split('/').filter(Boolean).pop(), raw = await req.text();
  try {
    let body = null; if (route !== 'webhook') try { body = JSON.parse(raw); } catch (e) { /* the route answers 400 */ }
    const [status, out] = route === 'webhook' ? await webhook(raw, env) : route === 'checkout' ? await checkout(req.headers.get('authorization'), req.headers.get('origin'), body, env)
      : route === 'check' ? await check(body, env) : [404, { error: 'not_found' }];
    return Response.json(out, { status, headers: cors });
  } catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500, headers: cors }); }
});
