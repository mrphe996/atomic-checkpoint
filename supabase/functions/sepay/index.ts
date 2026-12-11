// POST /functions/v1/sepay — SePay bank-transaction webhook (verify_jwt off; checked with the SePay API key instead).
import { handle } from './sepay.js';
const env = (k: string) => Deno.env.get(k) || '';
Deno.serve(async (req) => {
  if (req.method !== 'POST') return Response.json({ success: false }, { status: 405 });
  try {
    const [status, out] = await handle(req.headers.get('authorization'), await req.json().catch(() => null), env);
    return Response.json(out, { status });
  } catch (e) { console.error(e); return Response.json({ success: false, error: 'server' }, { status: 500 }); }
});
