// One-off staging function `keys-swap`: the same A/B swaps as tools/ab_swap.py, done inside the sealed pack (21 units, 23 Dec 2026).
// NOT DEPLOYED YET. Runs from the owner's machine only, on staging (condufamthngjudcdtgs) only. It is given question ids, never an answer, and returns no answer.
// swaps.js next to it: `export const SWAPS = <output of python3 tools/ab_swap.py --keys>`.
// POST ?dry=1 reports only and gives the checksum. ?sha=<checksum> writes, after a backup of the old pack. Then replace the function with a 410 stub.
// Refuses to write unless every touched paper keeps 30 marks and every paper scores full marks with its own keys. A second run changes nothing.
import 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/04a0f2a97c2f9f39ab1d65ba275c5ea7708fd212/supabase/functions/_shared/grade-core.js';
// deno-lint-ignore no-explicit-any
const G = (globalThis as any).GradeCore;
import { SWAPS } from './swaps.js';
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0));
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const auth = { apikey: SK, Authorization: `Bearer ${SK}` };
async function unitsKey() {
  const k = Deno.env.get('UNITS_KEY'); if (k) return k;
  const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_name: 'units_key' }) });
  if (!r.ok) throw new Error('units key lookup ' + r.status); return await r.json();
}
// a number key is typed the way the question asks (same as the api health check): the stored value, as a fraction, or rounded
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
// deno-lint-ignore no-explicit-any
const full = (paper: any[]) => { const ans: any = {}; for (const q of paper) ans[q.id] = right(q); const r = G.scoreTest(paper, ans);
  return { auto: r.auto, want: paper.filter((q) => !q.teacher && q.type !== 'para').reduce((s, q) => s + q.pts, 0) }; };
Deno.serve(async (req) => {
  try {
    const dry = new URL(req.url).searchParams.get('dry') === '1';
    const want = new URL(req.url).searchParams.get('sha') || '';
    if (!dry && !want) return Response.json({ error: 'sha needed' }, { status: 400 });
    const res = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    const old64 = await res.text(), raw = b64(old64), keyRaw = b64(await unitsKey());
    const dk = await crypto.subtle.importKey('raw', keyRaw, 'AES-GCM', false, ['decrypt', 'encrypt']);
    const gz = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, dk, raw.slice(12));
    // deno-lint-ignore no-explicit-any
    const UNITS: any = JSON.parse(await new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    const problems: string[] = []; let merged = 0; const touched: string[] = [];
    // deno-lint-ignore no-explicit-any
    for (const [unit, swaps] of Object.entries(SWAPS as Record<string, [string[], string[]][]>)) {
      if (!UNITS[unit]) { problems.push(`${unit}: unknown unit`); continue; }
      const P = UNITS[unit].papers, sum = (l: any[]) => l.reduce((x, q) => x + q.pts, 0), was = { A: sum(P.A), B: sum(P.B) };
      for (const [a, b] of swaps) {
        const ia = P.A.map((q: any) => q.id), ib = P.B.map((q: any) => q.id);
        if (a.every((i) => ib.includes(i)) && b.every((i) => ia.includes(i))) continue;   // done before
        if (!a.every((i) => ia.includes(i)) || !b.every((i) => ib.includes(i))) { problems.push(`${unit}: ${a.concat(b).join(' ')} not where they should be`); continue; }
        const get = new Map([...P.A, ...P.B].map((q: any) => [q.id, q]));
        for (const [f, ids, out, into] of [['A', ia, a, b], ['B', ib, b, a]] as [string, string[], string[], string[]][]) {
          const k0 = Math.min(...out.map((i) => ids.indexOf(i))), keep = P[f].filter((q: any) => !out.includes(q.id));   // out of order papers keep their order
          P[f] = [...keep.slice(0, k0), ...into.map((i) => get.get(i)), ...keep.slice(k0)];
        }
        merged++;
      }
      touched.push(unit);
      for (const f of ['A', 'B'] as const) { const r = full(P[f]); if (sum(P[f]) !== was[f]) problems.push(`${unit}:${f}: total ${was[f]} -> ${sum(P[f])}`); if (Math.abs(r.auto - r.want) > 1e-6) problems.push(`${unit}:${f}: own keys score ${r.auto}/${r.want}`); }
    }
    const short = Object.entries(UNITS).flatMap(([u, p]: [string, any]) => Object.entries(p.papers).filter(([, paper]: [string, any]) => { const f = full(paper); return Math.abs(f.auto - f.want) > 1e-6; }).map(([f]) => u + ':' + f));
    if (short.length) problems.push('papers below full marks: ' + short.slice(0, 10).join(', '));
    const ph = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(JSON.stringify(SWAPS))))).map((x) => x.toString(16).padStart(2, '0')).join('');
    if (want && want !== ph) problems.push('swap checksum differs from the one asked for');
    const out = { dry, merged, swapped: touched.length, units: Object.keys(UNITS).length, patch: ph, problems };
    if (dry || problems.length) return Response.json(out, { status: problems.length ? 409 : 200 });
    const stamp = new Date().toISOString().replace(/[:.]/g, '-'), bak = `units.enc.bak-${stamp}`;
    const b = await fetch(`${URL0}/storage/v1/object/sealed/${bak}`, { method: 'POST', headers: { ...auth, 'Content-Type': 'text/plain' }, body: old64 });
    if (!b.ok) throw new Error('backup ' + b.status);
    const iv = crypto.getRandomValues(new Uint8Array(12));
    const ngz = new Uint8Array(await new Response(new Blob([JSON.stringify(UNITS)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, dk, ngz));
    const all = new Uint8Array(12 + ct.length); all.set(iv); all.set(ct, 12);
    let s = ''; for (let i = 0; i < all.length; i += 0x8000) s += String.fromCharCode(...all.subarray(i, i + 0x8000));
    const up = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { method: 'PUT', headers: { ...auth, 'Content-Type': 'text/plain', 'x-upsert': 'true' }, body: btoa(s) + '\n' });
    if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
    return Response.json({ ...out, backup: bak, bytes: all.length });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
