// Sound and small films on Cloudflare (CF-MOVE-01). Its store of files always answers with the whole file, and Safari on iPhone and iPad plays only what comes in pieces (206).
// wrangler.jsonc sends /media/*.mp3 and *.mp4 here; pages, pictures and scripts come straight from the store and cost no call.
// Temporary (AI-CF-01): compares models on the trial site, opened only by a key whose hash stands here. It goes out again when the model is chosen.
const PROBE = '09a326a08e95cd9856a4a384450ed58c9150589d5efdc4836b3f4a126c1b3181';
async function probe(req, env) {
  const d = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(req.headers.get('x-probe') || ''));
  if (!env.AI || [...new Uint8Array(d)].map(b => b.toString(16).padStart(2, '0')).join('') !== PROBE) return new Response(null, { status: 404 });
  const { model, ...input } = await req.json(), t = Date.now();
  try { const out = await env.AI.run(model, input); return Response.json({ ms: Date.now() - t, out }); } catch (e) { return Response.json({ ms: Date.now() - t, error: String(e).slice(0, 400) }, { status: 502 }); }
}
export default {
  async fetch(req, env) {
    if (new URL(req.url).pathname === '/ai-probe') return probe(req, env);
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
