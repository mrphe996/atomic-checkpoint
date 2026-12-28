// One-off function `xfer-out` on STAGING: gives production's one-off function `xfer-in` the sealed answer pack, the Progress Check rows and a
// ten-minute link to one film of the private store, each encrypted with the public key that `xfer-in?do=key` made: only production can read the answer.
// Deployed as two lines: globalThis.XFER = { to: <public key>, until: '<time it dies>' }; and the import of this file at a commit. After the release both functions
// become 410 stubs. How to use it: docs/camday-knowledge/standards/release-to-production.md
// deno-lint-ignore no-explicit-any
const X = () => (globalThis as any).XFER || {};
const UNIT = /./, PAPER = '*';   // what the owner approved, 26 Dec 2026: everything
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const auth = { apikey: SK, Authorization: `Bearer ${SK}` };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0));
const zip = async (s: string) => new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
async function unitsKey() {
  const k = Deno.env.get('UNITS_KEY'); if (k) return k;
  const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_name: 'units_key' }) });
  if (!r.ok) throw new Error('units key lookup ' + r.status); return await r.json();
}
// answer = RSA-OAEP(AES key) 256 bytes + iv 12 bytes + AES-GCM(gzip(text))
async function sealed(text: string) {
  const pub = await crypto.subtle.importKey('jwk', X().to, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['encrypt']);
  const raw = crypto.getRandomValues(new Uint8Array(32)), iv = crypto.getRandomValues(new Uint8Array(12)), k = await crypto.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  return new Response(new Blob([await crypto.subtle.encrypt('RSA-OAEP', pub, raw), iv, await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, k, await zip(text))]));
}
Deno.serve(async (req) => {
  if (!(Date.now() < Date.parse(X().until))) return new Response('gone', { status: 410 });
  try {
    const q = new URL(req.url).searchParams;
    if (q.get('what') === 'papers') {
      const only = (q.get('only') || PAPER).replace(/[^a-z0-9*,-]/g, '');   // cp* or a list: the papers of the last release stay as they are
      const r = await fetch(`${URL0}/rest/v1/pc_papers?id=${only.includes('*') ? 'like.' + only : `in.(${only})`}&select=*&order=id&limit=20&offset=${Number(q.get('from')) || 0}`, { headers: auth });
      if (!r.ok) throw new Error('papers ' + r.status); return sealed(await r.text());
    }
    if (q.get('what') === 'film') {
      const f = q.get('f') || ''; if (!/^(sc?|e)\d\/b?\d+-\d+(-\d)?\.mp4$/.test(f)) return new Response('bad name', { status: 400 });
      const r = await fetch(`${URL0}/storage/v1/object/sign/lesson-videos/${f}`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: '{"expiresIn":600}' });
      if (!r.ok) throw new Error('film ' + r.status); return sealed(JSON.stringify({ url: `${URL0}/storage/v1${(await r.json()).signedURL}` }));
    }
    const res = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    const raw = b64(await res.text()), dk = await crypto.subtle.importKey('raw', b64(await unitsKey()), 'AES-GCM', false, ['decrypt']);
    const gz = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, dk, raw.slice(12));
    const text = await new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).text(); if (q.get('what') === 'pack') return sealed(text);
    const U = JSON.parse(text);
    return sealed(JSON.stringify(Object.fromEntries(Object.entries(U).filter(([k]) => UNIT.test(k)))));
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
