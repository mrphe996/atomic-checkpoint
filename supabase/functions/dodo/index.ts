// POST /functions/v1/dodo/checkout and /functions/v1/dodo/webhook — see dodo.js. verify_jwt off: checkout checks the login token itself,
// the webhook is checked with Dodo's signature.
import { checkout, webhook } from './dodo.js';
const env = (k: string) => Deno.env.get(k) || '';
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return Response.json({ error: 'method' }, { status: 405, headers: cors });
  const route = new URL(req.url).pathname.split('/').filter(Boolean).pop();
  try {
    if (route === 'webhook') {
      const h = Object.fromEntries(['webhook-id', 'webhook-timestamp', 'webhook-signature'].map(k => [k, req.headers.get(k) || '']));
      const [status, out] = await webhook(h, await req.text(), env);
      return Response.json(out, { status });
    }
    if (route === 'checkout') {
      const [status, out] = await checkout(req.headers.get('authorization'), req.headers.get('origin'), await req.json().catch(() => null), env);
      return Response.json(out, { status, headers: cors });
    }
    return Response.json({ error: 'not_found' }, { status: 404, headers: cors });
  } catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500, headers: cors }); }
});
