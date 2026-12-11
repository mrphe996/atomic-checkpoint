// POST /functions/v1/tutor — Tutor Camday (the learner's own login token; see tutor.js).
import { handle } from './tutor.js';
const env = (k: string) => Deno.env.get(k) || '';
const ORIGINS = (env('ALLOWED_ORIGINS') || '*').split(',').map((s) => s.trim());
const cors = (o: string | null) => ({ 'Access-Control-Allow-Origin': ORIGINS.includes('*') ? '*' : o && ORIGINS.includes(o) ? o : ORIGINS[0],
  'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'POST, OPTIONS', Vary: 'Origin' });
Deno.serve(async (req) => {
  const h = cors(req.headers.get('origin'));
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: h });
  if (req.method !== 'POST') return Response.json({ error: 'method' }, { status: 405, headers: h });
  try {
    const [status, out] = await handle(req.headers.get('authorization'), await req.json().catch(() => null), env);
    return Response.json(out, { status, headers: { ...h, 'Cache-Control': 'no-store' } });
  } catch (e) { console.error(e); return Response.json({ error: 'server' }, { status: 500, headers: h }); }
});
