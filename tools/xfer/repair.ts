// One-off function `pack-repair` (31 Dec 2026, fifth use: MOVES; the lists of words of the earlier uses are in the history of this file): questions of the Unit Tests that changed in web/content change in the sealed pack too.
// Deployed as imports: set.ts (globalThis.ONCE = '<random word>', COMMIT, PATCHES), _shared/grade-core.js and tools/xfer/ut-scan.js at the commit (the server cannot load a module that is not in the deployed text)
// and this file at the commit; every call carries the word in the header x-once and goes through net.http_post in the SQL editor, so no key leaves the database. Afterwards the function becomes a 410 stub.
// PATCHES = [{ u: unit, id, set: { field: new value, null takes it away }, opt: { place: words or { t, e } } or full: the whole question with its keys, or sort: true (the options P, Q, R in the order of the picture, each with its key), ans: the right answer as a learner gives it }]
// stands only in the deployed text, never in git. do=look says what would change, which `ans` the key does not take (wrong), which questions of the units differ from web/content at COMMIT, and the
// explanations of the questions whose words changed (they may speak of the old ones); do=write backs the pack up and writes it when nothing is wrong and no learner has one of the units open; do=scan&also=stage13-,stage14-: ids of questions whose picture does not fit the key. do=revs&also=…: papers whose version on the page and in the pack is not the same. do=words&also=…: the sealed copy takes the wording of the page (what stands around the answers); took lists what, question and field, to be read beside the keys: other numbers in a text, a table or a picture need another key. Written with &sure=1.
// deno-lint-ignore-file no-explicit-any
const PATCHES: any[] = (globalThis as any).PATCHES || [];
// MOVES = [{ u: unit, a: [ids of Paper A], b: [ids of Paper B] }]: a[i] and b[i] change places, with their keys; a second run finds nothing to move and writes nothing.
const MOVES: any[] = (globalThis as any).MOVES || [], ids = (P: any[]) => P.map((q) => q.id).join();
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
    const all = (P: any): any[] => Object.values(P).filter(Array.isArray).flat() as any[], find = (u: string, id: string) => all(U[u]?.papers || {}).find((x) => x.id === id), found: Record<string, number> = {}; let changed = 0;
    for (const { u, id, set, opt, full, sort } of PATCHES) { const at = Object.values(U[u]?.papers || {}).filter(Array.isArray).flatMap((P: any) => P.map((q: any, i: number) => [P, i]).filter(([, i]: any) => P[i].id === id)); if (!at.length) found[id] = -1;
      for (const [P, i] of at as [any[], number][]) { const was = JSON.stringify(P[i]), q = full || JSON.parse(was);
        if (!full) { for (const f in set || {}) if (set[f] === null) delete q[f]; else q[f] = set[f]; for (const j in opt || {}) Object.assign(q.options[j], typeof opt[j] === 'string' ? { t: opt[j] } : opt[j]); if (sort) q.options.sort((a: any, b: any) => (a.t < b.t ? -1 : 1)); }
        P[i] = q; const n = JSON.stringify(q) === was ? 0 : 1; found[id] = (found[id] || 0) + n; changed += n; } }
    for (const { u, a, b } of MOVES) for (const i in a) { const { A, B } = U[u].papers, x = A.findIndex((q: any) => q.id === a[i]), y = B.findIndex((q: any) => q.id === b[i]); if (x < 0 || y < 0) { found[a[i]] = -1; continue; } [A[x], B[y]] = [B[y], A[x]]; changed += 2; }
    const G = (globalThis as any).GradeCore, flat = (o: any): string => JSON.stringify(o, (_, v) => v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a < b ? -1 : 1)) : v);
    const ask = new URL(req.url).searchParams, also = (ask.get('also') || '').split(',').filter(Boolean), more = Object.keys(U).filter((u) => /-unit\d+$|^ch-/.test(u) && also.some((a) => u.startsWith(a))), took: string[] = [], differ: string[] = [], apart: Record<string, string[]> = {}, pub = (q: any) => JSON.stringify([q.prompt, q.ctx || '', (q.options || []).map((o: any) => o.t)]);
    const mine = new Set(PATCHES.map((p) => p.id));
    const page = async (u: string) => (await fetch(`${(globalThis as any).PAGES || `https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${(globalThis as any).COMMIT}/web/content/`}${u}.json`)).json();   // PAGES: the content folder of the site, when GitHub answers 429
    if (ask.get('do') === 'scan') { const out: Record<string, string[]> = {};   // the learner sees the picture of the page: it is laid against the key of the pack
      await Promise.all(more.map(async (u) => { const T = Object.fromEntries(all((ask.get('own') ? U[u].papers : (await page(u)).tests) || {}).map((q) => [q.id, q]));   /* own=1: the pictures of the pack, when GitHub answers 429 */ for (const q of all(U[u].papers || {})) for (const k of (globalThis as any).utScan({ ...q, ctx: T[q.id]?.ctx, prompt: T[q.id]?.prompt || q.prompt, fig: T[q.id]?.fig }, G)) (out[k] = out[k] || []).push(q.id); })); return Response.json(out); }
    if (ask.get('do') === 'revs') { const R = (globalThis as any).TestRules, out: string[] = [];   // papers that do not read the same on the page and in the pack: the learner would get the ones of the pack at the start (needs _shared/test-rules.js)
      for (const u of more.filter((u) => U[u].papers)) { const c = await page(u), T = c.tests || c.papers; for (const F in U[u].papers) { const a = R.toShow(U[u].papers[F]), b = T[F] || [];
        if (R.paperRev(a) !== R.paperRev(b)) out.push(`${u} ${F}: ` + b.flatMap((q: any, i: number) => Object.keys({ ...a[i], ...q }).filter((f) => flat((a[i] || {})[f]) !== flat(q[f])).map((f) => `${q.id} ${f}`)).join(', ')); } } return Response.json({ units: more.length, out }); }
    if (ask.get('do') === 'places') { const out: Record<string, number[]> = {};   // how evenly the options are used, by course: numbers only
      for (const u in U) for (const q of all(U[u].papers || {})) if (q.type === 'mcq') { const o = out[u.split('-')[0]] ||= [0, 0, 0, 0, 0, 0]; o[q.options.findIndex((x: any) => x.ok)]++; } return Response.json(out); }
    if (ask.get('do') === 'words') for (const u of more) { const c = await page(u), T = Object.fromEntries(all(c.tests || c.papers || {}).map((q) => [q.id, q]));   // what stands around the answers, as the page has it. Taken only when the whole question then reads as on the page: where the options or the units differ, too, the key may not fit
      const put = (o: any, q: any, F: string[]) => { const n = { ...o }; for (const f of F) if (q[f] == null) delete n[f]; else n[f] = q[f]; return n; };
      const take = (p: any, q: any) => { const n = put(p, q, ['prompt', 'ctx', 'fig', 'data', 'sec', 'audio', 'pic', 'diff', 'obj', 'skill']); if (p.tap && q.tap) n.tap = put(p.tap, q.tap, ['part', 'say', 'show', 'scene']); if (p.listen && q.listen) n.listen = put(p.listen, q.listen, ['title', 'set', 'audio', 'pics']);
        if (p.options && q.options) n.options = p.options.map((o: any, i: number) => put(o, q.options[i] || {}, ['e'])); return n; };
      for (const P of Object.values(U[u].papers || {}).filter(Array.isArray) as any[][]) for (const i in P) { const q = T[P[i].id], n = q && take(P[i], q); if (q && flat(G.stripKeys(P[i])) !== flat(q) && flat(G.stripKeys(n)) === flat(q)) { const s = G.stripKeys(P[i]); took.push(`${q.id} ${Object.keys({ ...s, ...q }).filter((f) => flat(s[f]) !== flat(q[f])).join(', ')}`); P[i] = n; changed++; } } }
    for (const u of new Set([...PATCHES, ...MOVES].map((p) => p.u).concat(more))) { const c = await page(u);
      for (const F of ['A', 'B']) if (MOVES.length && c.tests && ids(c.tests[F]) !== ids(U[u].papers[F])) differ.push(`${u} Paper ${F}`);   // the page and the pack hold the same questions in the same order
      for (const q of all(c.tests || c.papers || {})) { const p = all(U[u].papers || {}).find((x) => x.id === q.id); if (!p || pub(p) !== pub(q) || mine.has(q.id) && flat(G.stripKeys(p)) !== flat(q)) { differ.push(q.id); if (p) { const s = G.stripKeys(p); apart[q.id] = pub(p) === pub(q) ? Object.keys({ ...s, ...q }).filter((f) => flat(s[f]) !== flat(q[f])).map((f) => `${f}: ${flat(s[f])} | ${flat(q[f])}`.slice(0, 300)) : [pub(p), pub(q)]; } } } }
    const say = (o: any): string[] => typeof o === 'string' ? [o] : o && typeof o === 'object' ? Object.entries(o).filter(([f]) => !/^(ok|a|answer|id|obj|skill|type|diff|sec|fig)$/.test(f)).flatMap(([, v]) => say(v)) : [];
    const words = (p: any) => p.opt || Object.keys(p.set || {}).some((f) => f !== 'fig'), read = Object.fromEntries(PATCHES.filter(words).map((p) => [p.id, say(find(p.u, p.id))]));
    const wrong = PATCHES.filter((p) => !p.sort && Object.keys(p.set || { full: 1 }).join() !== 'obj').filter((p) => { const q = find(p.u, p.id); return !q || !G.grade(q, ['num', 'scale'].includes(q.type) ? { v: String(p.ans), u: q.unit } : p.ans).ok; }).map((p) => p.id);
    // a sitting keeps its own copy of the questions and is marked on it. One without a copy (from before that, or the copy was not written) would be marked on the new ones: then nothing is written (AB-LIVE-SITTING-01, AB-WORD-GUARD-01)
    const st = await fetch(`${URL0}/rest/v1/test_starts?select=unit,test_papers(unit)&test_papers=is.null&unit=not.like.pc-*&started_at=gt.${new Date(Date.now() - 864e5).toISOString()}`, { headers: auth }); if (!st.ok) throw new Error('sittings ' + st.status);
    const open = (await st.json()).length;
    const out = { units: Object.keys(U).length, open, changed, missing: Object.keys(found).filter((k) => found[k] < 0), same: Object.keys(found).filter((k) => !found[k]), wrong, differ, ...(took.length ? { took } : {}), ...(ask.get('do') === 'look' ? { read, apart, key: Object.fromEntries(PATCHES.filter((p) => wrong.includes(p.id)).map((p) => [p.id, find(p.u, p.id)])) } : {}) };   // key: the question as it lies in the pack, only where the answer and the key do not agree
    if (!(ask.get('do') === 'write' || ask.get('do') === 'words' && ask.get('sure')) || !changed || wrong.length || out.missing.length || open) return Response.json(out);
    const bak = `units.enc.bak-${new Date().toISOString().replace(/[:.]/g, '-')}`, T = { ...auth, 'Content-Type': 'text/plain' };
    const b = await fetch(S + bak, { method: 'POST', headers: T, body: old }); if (!b.ok) throw new Error('backup ' + b.status);
    const iv = crypto.getRandomValues(new Uint8Array(12)), gz = new Uint8Array(await new Response(new Blob([JSON.stringify(U)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, gz)), full = new Uint8Array(12 + ct.length); full.set(iv); full.set(ct, 12);
    let s = ''; for (let i = 0; i < full.length; i += 0x8000) s += String.fromCharCode(...full.subarray(i, i + 0x8000));
    const up = await fetch(S + 'units.enc', { method: 'PUT', headers: { ...T, 'x-upsert': 'true' }, body: btoa(s) + '\n' }); if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
    return Response.json({ ...out, backup: bak, bytes: full.length });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
