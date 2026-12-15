// POST /functions/v1/media — see media.js. verify_jwt off: visitors may ask for the free preview videos; the login token is checked in media.js.
import { handle } from './media.js';
const env = (k: string) => Deno.env.get(k) || '';
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
  if (req.method !== 'POST') return Response.json({ error: 'method' }, { status: 405, headers: cors });
  try {
    const [status, out] = await handle(req.headers.get('authorization'), await req.json().catch(() => null), env);
    return Response.json(out, { status, headers: { ...cors, 'Cache-Control': 'no-store' } });
  } catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500, headers: cors }); }
});
