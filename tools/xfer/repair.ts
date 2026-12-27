// One-off function `pack-repair` on STAGING: brings the sealed Unit Test papers in step with web/content at a commit after a repair of pictures and wording (27 Dec 2026).
// do=look counts what would change, do=write backs the pack up and writes it. Only the parts that the browser gets anyway are touched (`fig`), and one wrong option:
// m4u03v3Aq06 had two right answers, so the one that is not the key becomes an even number. Answers with counts and with the public words of that question, never with a key.
// Deployed as: globalThis.ONCE = '<random word>'; globalThis.AT = '<commit>'; and the import of this file at a commit; every call carries the word in the header x-once. Then a 410 stub.
// deno-lint-ignore-file no-explicit-any
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, auth = { apikey: SK, Authorization: `Bearer ${SK}` };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0)), S = `${URL0}/storage/v1/object/sealed/`;
Deno.serve(async (req) => {
  if (req.headers.get('x-once') !== (globalThis as any).ONCE) return new Response('not found', { status: 404 });
  try {
    const act = new URL(req.url).searchParams.get('do'), res = await fetch(S + 'units.enc', { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    let k = Deno.env.get('UNITS_KEY');
    if (!k) { const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: '{"p_name":"units_key"}' }); if (!r.ok) throw new Error('secret ' + r.status); k = await r.json(); }
    const old = await res.text(), raw = b64(old), key = await crypto.subtle.importKey('raw', b64(k!), 'AES-GCM', false, ['decrypt', 'encrypt']);
    const U: any = JSON.parse(await new Response(new Blob([await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, key, raw.slice(12))]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    const out: any = { units: Object.keys(U).length, pictures: 0, noPicture: 0, questions: 0, notPublic: 0, texts: [] };
    for (const u of Object.keys(U)) {
      const r = await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${(globalThis as any).AT}/web/content/${u}.json`); if (!r.ok) { out.notPublic++; continue; }
      const T = (await r.json()).tests || {}, P: any = {}; for (const l of Object.values(T)) if (Array.isArray(l)) for (const q of l) P[q.id] = q;
      for (const paper of Object.values(U[u].papers) as any[]) for (const q of paper) { const p = P[q.id]; if (!p) continue; out.questions++;
        if (p.fig && !q.fig) out.noPicture++; else if (p.fig && JSON.stringify(p.fig) !== JSON.stringify(q.fig)) { q.fig = p.fig; out.pictures++; }
        if (q.id === 'm4u03v3Aq06') { const x = q.options.find((o: any) => !o.ok && ['107', '113'].includes(o.t)); if (x) { x.t = String(+x.t - 1); x.fb = '103 is odd: odd + even is odd.'; } out.texts.push([u, q.prompt, q.options.map((o: any) => o.t)]); } }
    }
    if (act !== 'write') return Response.json(out);
    const bak = `units.enc.bak-${new Date().toISOString().replace(/[:.]/g, '-')}`, T = { ...auth, 'Content-Type': 'text/plain' };
    const b = await fetch(S + bak, { method: 'POST', headers: T, body: old }); if (!b.ok) throw new Error('backup ' + b.status);
    const iv = crypto.getRandomValues(new Uint8Array(12)), gz = new Uint8Array(await new Response(new Blob([JSON.stringify(U)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, gz)), all = new Uint8Array(12 + ct.length); all.set(iv); all.set(ct, 12);
    let s = ''; for (let i = 0; i < all.length; i += 0x8000) s += String.fromCharCode(...all.subarray(i, i + 0x8000));
    const up = await fetch(S + 'units.enc', { method: 'PUT', headers: { ...T, 'x-upsert': 'true' }, body: btoa(s) + '\n' }); if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
    return Response.json({ ...out, backup: bak, bytes: all.length });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
