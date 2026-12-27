// One-off function `pack-repair` (27 Dec 2026): one wrong option of a sealed Unit Test paper. m4u03v3Aq06 (Maths 4, Unit 3) had two right answers, so the one that is not the key becomes an even number.
// do=look says what the options would be, do=write backs the pack up and writes it. Answers with the public words of that question, never with a key. The same change stands in web/content/stage14-unit03.json.
// Deployed as the import of this file at a commit and globalThis.ONCE = '<random word>'; every call carries the word in the header x-once and goes through net.http_post in the database. Then a 410 stub.
// deno-lint-ignore-file no-explicit-any
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, auth = { apikey: SK, Authorization: `Bearer ${SK}` };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0)), S = `${URL0}/storage/v1/object/sealed/`;
Deno.serve(async (req) => {
  if (req.headers.get('x-once') !== (globalThis as any).ONCE) return new Response('not found', { status: 404 });
  try {
    const res = await fetch(S + 'units.enc', { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    let k = Deno.env.get('UNITS_KEY');
    if (!k) { const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: '{"p_name":"units_key"}' }); if (!r.ok) throw new Error('secret ' + r.status); k = await r.json(); }
    const old = await res.text(), raw = b64(old), key = await crypto.subtle.importKey('raw', b64(k!), 'AES-GCM', false, ['decrypt', 'encrypt']);
    const U: any = JSON.parse(await new Response(new Blob([await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, key, raw.slice(12))]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    const q = Object.values(U['stage14-unit03'].papers).flat().find((x: any) => x.id === 'm4u03v3Aq06') as any, x = q.options.find((o: any) => !o.ok && ['107', '113'].includes(o.t));
    if (x) { x.t = String(+x.t - 1); x.fb = '103 is odd: odd + even is odd.'; }
    const out = { units: Object.keys(U).length, prompt: q.prompt, options: q.options.map((o: any) => o.t), changed: !!x };
    if (new URL(req.url).searchParams.get('do') !== 'write' || !x) return Response.json(out);
    const bak = `units.enc.bak-${new Date().toISOString().replace(/[:.]/g, '-')}`, T = { ...auth, 'Content-Type': 'text/plain' };
    const b = await fetch(S + bak, { method: 'POST', headers: T, body: old }); if (!b.ok) throw new Error('backup ' + b.status);
    const iv = crypto.getRandomValues(new Uint8Array(12)), gz = new Uint8Array(await new Response(new Blob([JSON.stringify(U)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, gz)), all = new Uint8Array(12 + ct.length); all.set(iv); all.set(ct, 12);
    let s = ''; for (let i = 0; i < all.length; i += 0x8000) s += String.fromCharCode(...all.subarray(i, i + 0x8000));
    const up = await fetch(S + 'units.enc', { method: 'PUT', headers: { ...T, 'x-upsert': 'true' }, body: btoa(s) + '\n' }); if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
    return Response.json({ ...out, backup: bak, bytes: all.length });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
