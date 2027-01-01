// One-off function `xfer-in` on PRODUCTION: takes what `xfer-out` on staging gives (out.ts), encrypted for this project only.
// do=key makes the key pair (private half: sealed/xfer.jwk in the private bucket) and shows the public half for out.ts · do=film&f=sc7/1-1-4.mp4 copies one film into
// `lesson-videos` (a file that is there is never replaced) · do=papers&from=n copies twenty Progress Check rows, hidden (live: false), with &only=cp* or &only=<id>,<id> just these · do=check merges the units in memory and
// marks every paper of the pack with its own keys and the new marker · do=write&sha=<sha256 of the check> backs the pack up and writes the merged one · do=pack shows the sha256 of the
// whole pack of staging and with &sha=<it> puts that pack in the place of this one (all units at once are too much for `check`: compare the health checks of `api` instead) · do=done removes the key.
// Deployed as two lines: globalThis.ONCE = '<random word>'; and the import of this file at a commit; every call carries that word in the header x-once. Then deploy a 410 stub.
import '../../supabase/functions/_shared/grade-core.js';
// deno-lint-ignore no-explicit-any
const G = (globalThis as any).GradeCore;
const FROM = 'https://condufamthngjudcdtgs.supabase.co/functions/v1/xfer-out';
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const auth = { apikey: SK, Authorization: `Bearer ${SK}` }, J = { ...auth, 'Content-Type': 'application/json' };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0));
const secret = async (n: string) => { const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: J, body: JSON.stringify({ p_name: n }) }); if (!r.ok) throw new Error('secret ' + r.status); return await r.json(); };
const sha = async (s: string) => Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s)))).map((x) => x.toString(16).padStart(2, '0')).join('');
// the right answer of a question, as the health check of `api` types it (edge/index.ts)
// deno-lint-ignore no-explicit-any
function numKey(q: any): string {
  const v = Number(q.answer), c = [String(q.answer)];
  for (let d = 2; d <= 1000; d++) { const n = Math.round(v * d); if (Math.abs(n - v * d) < 1e-7) { c.push(`${n}/${d}`); break; } }
  for (let k = 0; k <= 4; k++) c.push(v.toFixed(k));
  for (let k = 1; k <= 4; k++) c.push(String(+v.toPrecision(k)));
  return c.find((x) => G.grade(q, { v: x, u: q.unit }).ok) || c[0];
}
// deno-lint-ignore no-explicit-any
const right = (q: any): unknown => { switch (q.type) {
  case 'mcq': return q.options.findIndex((o: any) => o.ok); case 'multi': return q.options.map((o: any, i: number) => (o.ok ? i : -1)).filter((i: number) => i >= 0);
  case 'num': case 'scale': return { v: numKey(q), u: q.unit }; case 'steps': return { w: [], v: String(q.answer), why: q.why ? q.why.ok : undefined }; case 'label': return { ...q.spots }; case 'order': return q.items.slice();
  case 'match': return Object.fromEntries(q.pairs.map((p: any) => [p.l, p.r])); case 'explain': case 'para': return q.model; case 'grid': return q.rows.map((r: any) => r.a.slice());
  case 'table': { const o: any = {}; q.rows.forEach((row: any[], ri: number) => row.forEach((c: any, ci: number) => { if (c && typeof c === 'object') (o[ri] = o[ri] || {})[ci] = String(c.ans); })); return o; }
  case 'short': return G.answerText(q); case 'expr': return q.expr; case 'cloze': return q.blanks.map((b: string[]) => b.find((a) => !(a[0] === '/' && a.lastIndexOf('/') > 0)) || '');
  case 'graph': return { pts: (q.plot || q.pts).map((p: number[]) => p.slice()), f: q.follow ? q.follow.options.findIndex((o: any) => o.ok) : null };
  case 'say': case 'repeat': return { ok: true, tries: 1 }; } return null; };
Deno.serve(async (req) => {
  // deno-lint-ignore no-explicit-any
  if (req.headers.get('x-once') !== (globalThis as any).ONCE) return new Response('not found', { status: 404 });
  try {
    const q = new URL(req.url).searchParams, act = q.get('do'), KEY = `${URL0}/storage/v1/object/sealed/xfer.jwk`, OAEP = { name: 'RSA-OAEP', hash: 'SHA-256' };
    if (act === 'key') {
      const k = await crypto.subtle.generateKey({ ...OAEP, modulusLength: 2048, publicExponent: new Uint8Array([1, 0, 1]) }, true, ['encrypt', 'decrypt']);
      const r = await fetch(KEY, { method: 'POST', headers: { ...auth, 'Content-Type': 'text/plain', 'x-upsert': 'true' }, body: JSON.stringify(await crypto.subtle.exportKey('jwk', k.privateKey)) }); if (!r.ok) throw new Error('key ' + r.status);
      const { kty, n, e, alg } = await crypto.subtle.exportKey('jwk', k.publicKey); return Response.json({ kty, n, e, alg });
    }
    if (act === 'done') return Response.json({ removed: (await fetch(KEY, { method: 'DELETE', headers: auth })).ok });
    const get = async (p: string, plain = false) => {
      const r = await fetch(`${FROM}?${p}`); if (!r.ok) throw new Error('staging ' + r.status); const x = new Uint8Array(await r.arrayBuffer());
      const own = await fetch(KEY, { headers: auth }); if (!own.ok) throw new Error('no key: call do=key first');
      const priv = await crypto.subtle.importKey('jwk', await own.json(), OAEP, false, ['decrypt']);
      const k = await crypto.subtle.importKey('raw', await crypto.subtle.decrypt('RSA-OAEP', priv, x.slice(0, 256)), 'AES-GCM', false, ['decrypt']);
      const gz = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: x.slice(256, 268) }, k, x.slice(268));
      const s = await new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).text(); return plain ? s : JSON.parse(s);
    };
    if (act === 'film') {
      const f = q.get('f') || ''; if (!/^(sc?|e)\d\/b?\d+-\d+(-\d)?\.mp4$/.test(f)) return Response.json({ error: 'bad name' }, { status: 400 });
      const r = await fetch((await get('what=film&f=' + f)).url); if (!r.ok) throw new Error('film ' + r.status); const body = await r.arrayBuffer();
      const up = await fetch(`${URL0}/storage/v1/object/lesson-videos/${f}`, { method: 'POST', headers: { ...auth, 'Content-Type': 'video/mp4', 'cache-control': 'max-age=86400' }, body });
      return Response.json({ f, bytes: body.byteLength, status: up.status, error: up.ok ? '' : (await up.text()).slice(0, 200) }, { status: up.ok ? 200 : 500 });
    }
    if (act === 'papers') {
      const rows = await get('what=papers&from=' + (Number(q.get('from')) || 0) + '&only=' + (q.get('only') || '').replace(/[^a-z0-9*,-]/g, '')); if (!rows.length) return Response.json({ rows: 0 });
      // deno-lint-ignore no-explicit-any
      const st = await fetch(`${URL0}/rest/v1/test_starts?select=unit&unit=in.(${rows.map((x: any) => 'pc-' + x.id).join()})&started_at=gt.${new Date(Date.now() - 864e5).toISOString()}`, { headers: auth }); if (!st.ok) throw new Error('sittings ' + st.status);
      const open = (await st.json()).length; if (open) return Response.json({ open, error: 'a learner has one of these papers open: nothing was written' }, { status: 409 });   // shortcut: a paper of Progress Check or Checkpoint keeps no copy with its sitting, as a Unit Test does; keep one (edge/paper-index.ts) when learners sit them at every hour
      // deno-lint-ignore no-explicit-any
      const r = await fetch(`${URL0}/rest/v1/pc_papers?on_conflict=id`, { method: 'POST', headers: { ...J, Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(rows.map(({ created_at: _c, ...x }: any) => ({ ...x, live: false }))) });
      // deno-lint-ignore no-explicit-any
      return Response.json({ rows: rows.length, ids: rows.map((x: any) => x.id).join(' '), status: r.status, error: r.ok ? '' : (await r.text()).slice(0, 300) });
    }
    const res = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    const old64 = await res.text(), raw = b64(old64), dk = await crypto.subtle.importKey('raw', b64(Deno.env.get('UNITS_KEY') || await secret('units_key')), 'AES-GCM', false, ['decrypt', 'encrypt']);
    const put = async (text: string) => {
      const st = await fetch(`${URL0}/rest/v1/test_starts?select=unit,test_papers(unit)&test_papers=is.null&unit=not.like.pc-*&started_at=gt.${new Date(Date.now() - 864e5).toISOString()}`, { headers: auth }); if (!st.ok) throw new Error('sittings ' + st.status);   // as in repair.ts (AB-LIVE-SITTING-01)
      const open = (await st.json()).length; if (open) return { open, error: 'a learner has a paper open: nothing was written' };
      const bak = `units.enc.bak-${new Date().toISOString().replace(/[:.]/g, '-')}`;
      const b = await fetch(`${URL0}/storage/v1/object/sealed/${bak}`, { method: 'POST', headers: { ...auth, 'Content-Type': 'text/plain' }, body: old64 }); if (!b.ok) throw new Error('backup ' + b.status);
      const iv = crypto.getRandomValues(new Uint8Array(12)), ngz = new Uint8Array(await new Response(new Blob([text]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
      const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, dk, ngz)), all = new Uint8Array(12 + ct.length); all.set(iv); all.set(ct, 12);
      let s = ''; for (let i = 0; i < all.length; i += 0x8000) s += String.fromCharCode(...all.subarray(i, i + 0x8000));
      const up = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { method: 'PUT', headers: { ...auth, 'Content-Type': 'text/plain', 'x-upsert': 'true' }, body: btoa(s) + '\n' });
      if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
      return { backup: bak, bytes: all.length };
    };
    if (act === 'pack') { const text = await get('what=pack', true), now = await sha(text); return Response.json({ sha256: now, length: text.length, ...(q.get('sha') === now ? await put(text) : {}) }); }
    const gz = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, dk, raw.slice(12));
    // deno-lint-ignore no-explicit-any
    const U: any = JSON.parse(await new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).text()), N: any = await get('what=units');
    const before = Object.keys(U).length, unknown = Object.keys(N).filter((k) => !U[k]), changed = Object.keys(N).filter((k) => JSON.stringify(U[k]) !== JSON.stringify(N[k])).length;
    if (unknown.length) return Response.json({ error: 'units not in this pack', unknown }, { status: 409 });
    Object.assign(U, N); const text = JSON.stringify(U), now = await sha(text), out = { before, copied: Object.keys(N).length, changed, sha256: now };
    if (act === 'check') {
      let papers = 0; const short: string[] = [];
      // deno-lint-ignore no-explicit-any
      for (const [u, pack] of Object.entries(U as Record<string, { papers: Record<string, any[]> }>)) for (const [f, paper] of Object.entries(pack.papers)) { papers++;
        const ans: Record<string, unknown> = {}; for (const x of paper) ans[x.id] = right(x); const r = G.scoreTest(paper, ans), full = paper.filter((x) => !x.teacher && x.type !== 'para').reduce((s, x) => s + x.pts, 0);
        if (Math.abs(r.auto - full) > 1e-6) short.push(`${u}:${f} ${r.auto}/${full}`); }
      return Response.json({ ...out, papers, short });
    }
    if (act !== 'write' || q.get('sha') !== now) return Response.json({ ...out, error: 'say do=write&sha=<sha256 of the check>' }, { status: 409 });
    return Response.json({ ...out, ...await put(text) });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
