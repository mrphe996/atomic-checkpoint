// One-off, staging only: puts repaired films and printed notes into the project's private buckets, so the trial site can show them before anything goes to production.
// The files travel through the public repo locked (tools/media_out.py): AES-GCM with a new key each, that key wrapped for the RSA key made here; the private half stays in the private bucket.
// GET → the public key · POST { i } → takes the i-th file of `list`, the only files this deployment accepts: { "lesson-videos/sc7/9-4-3.mp4": "<sha256 of the plain file>" }
const U = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, H = { apikey: SK, Authorization: `Bearer ${SK}` };
const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'content-type', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS' };
const OAEP = { name: 'RSA-OAEP', hash: 'SHA-256' }, KEY = `${U}/storage/v1/object/lesson-videos/_in/key.json`, json = { ...H, 'Content-Type': 'application/json' };
const TYPES: Record<string, string> = { mp4: 'video/mp4', pdf: 'application/pdf', webp: 'image/webp' };
async function pair() {
  const r = await fetch(KEY, { headers: H }); if (r.ok) return await r.json();
  for (const id of ['lesson-videos', 'lesson-docs']) await fetch(`${U}/storage/v1/bucket`, { method: 'POST', headers: json, body: JSON.stringify({ id, name: id, public: false }) });
  const k = await crypto.subtle.generateKey({ ...OAEP, modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]) }, true, ['encrypt', 'decrypt']);
  const out = { pub: await crypto.subtle.exportKey('jwk', k.publicKey), priv: await crypto.subtle.exportKey('jwk', k.privateKey) };
  const w = await fetch(KEY, { method: 'POST', headers: json, body: JSON.stringify(out) }); if (!w.ok) throw new Error('key ' + w.status + ' ' + (await w.text()).slice(0, 120));
  return out;
}
async function take(ref: string, name: string, sha: string) {
  const r = await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${ref}/${name.replace(/\//g, '_')}.enc`); if (!r.ok) return { name, error: 'fetch ' + r.status };
  const b = new Uint8Array(await r.arrayBuffer()), priv = await crypto.subtle.importKey('jwk', (await pair()).priv, OAEP, false, ['decrypt']);
  const aes = await crypto.subtle.importKey('raw', await crypto.subtle.decrypt(OAEP, priv, b.subarray(0, 256)), 'AES-GCM', false, ['decrypt']);
  const plain = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: b.subarray(256, 268) }, aes, b.subarray(268));
  const got = [...new Uint8Array(await crypto.subtle.digest('SHA-256', plain))].map(x => x.toString(16).padStart(2, '0')).join(''); if (got !== sha) return { name, error: 'another file' };
  const up = await fetch(`${U}/storage/v1/object/${name}`, { method: 'POST', headers: { ...H, 'Content-Type': TYPES[name.split('.').pop()!], 'x-upsert': 'true', 'cache-control': 'max-age=3600' }, body: plain });
  return up.ok ? { name, bytes: plain.byteLength } : { name, error: (await up.text()).slice(0, 160) };
}
export function serve(ref: string, list: Record<string, string>) {
  Deno.serve(async (req: Request) => {
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    try {
      if (req.method === 'GET') return Response.json({ pub: (await pair()).pub, files: Object.keys(list).length }, { headers: cors });
      const e = Object.entries(list)[Number((await req.json().catch(() => ({}))).i)]; if (!e) return Response.json({ error: 'no such file' }, { status: 404, headers: cors });
      return Response.json(await take(ref, e[0], e[1]), { headers: cors });
    } catch (x) { return Response.json({ error: String(x).slice(0, 200) }, { status: 500, headers: cors }); }
  });
}
