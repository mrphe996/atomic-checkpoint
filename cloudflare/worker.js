// Sound and small films on Cloudflare (CF-MOVE-01). Its store of files always answers with the whole file, and Safari on iPhone and iPad plays only what comes in pieces (206).
// wrangler.jsonc sends /media/*.mp3 and *.mp4 here; pages, pictures and scripts come straight from the store and cost no call.
// The AI model for our own functions (AI-CF-01, api/_lib/model.js): POST /ai with the key that the database of the site made for itself (migration ai_door). Here stands only its SHA-256, AI_DOOR in wrangler.jsonc.
const MODEL = '@cf/google/gemma-4-26b-a4b-it';
async function ai(req, env) {
  const h = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode((req.headers.get('Authorization') || '').replace(/^Bearer /, ''))));
  if (req.method !== 'POST' || !env.AI_DOOR || [...h].map(b => b.toString(16).padStart(2, '0')).join('') !== env.AI_DOOR) return new Response(null, { status: 404 });
  try { return Response.json(await env.AI.run(MODEL, await req.json())); } catch (e) { console.error('AI: ' + e); return new Response(null, { status: 502 }); }
}
export default {
  async fetch(req, env) {
    if (new URL(req.url).pathname === '/ai') return ai(req, env);
    const h = new Headers(req.headers), m = /^bytes=(\d*)-(\d*)$/.exec(h.get('Range') || ''), since = h.get('If-Range');
    h.delete('Range'); h.delete('If-Range');
    const res = await env.ASSETS.fetch(new Request(req, { headers: h }));
    if (res.status !== 200 && res.status !== 304) return res;
    const out = new Response(res.body, res); out.headers.set('Accept-Ranges', 'bytes');
    const whole = res.status === 304 || req.method !== 'GET' || !m || !(m[1] || m[2]) || (m[1] && m[2] && +m[2] < +m[1]) || (since && since !== res.headers.get('ETag'));
    if (whole) return out;
    // shortcut: the file is read whole before it is cut, good up to some tens of MB (largest now: 3 MB); longer films belong in an R2 bucket, which knows Range
    const all = await out.arrayBuffer(), n = all.byteLength, from = m[1] ? +m[1] : Math.max(0, n - m[2]), to = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
    if (from >= n) return new Response(null, { status: 416, headers: { 'Content-Range': `bytes */${n}`, 'Accept-Ranges': 'bytes' } });
    const headers = new Headers(out.headers); headers.set('Content-Range', `bytes ${from}-${to}/${n}`); headers.set('Content-Length', to - from + 1);
    return new Response(all.slice(from, to + 1), { status: 206, headers });
  }
};
