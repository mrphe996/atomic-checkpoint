// One Edge Function: /api/submit-test, /api/start-test, /api/marking, /api/account, /api/admin, /api/challenge  (+ /api/health self-check)
// Shared code is imported from the commit-pinned public repo; answer keys come from ./units.js locally, or are unsealed at cold start (sealed.js) when built with EDGE_SEALED=1.
import { handle as submitTest } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/submit-test.js';
import { handle as marking } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/marking.js';
import { handle as startTest } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/start-test.js';
import { handle as account } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/account.js';
import { handle as admin } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/admin.js';
import { handle as aiMark } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/ai-mark.js';
import { handle as challenge } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/challenge.js';
import { handle as speak } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/speak.js';
import { G, setUnits, getUser } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/supa.js';
import LESSONS from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/b41b5f5c6e0aca6917d201329007997dc0bef4b6/supabase/functions/_shared/lessons.js';
import * as KEYS from './sealed.js';
const { UNITS } = KEYS;
const openSealed = (KEYS as { openSealed?: (u: string) => Promise<Uint8Array> }).openSealed;   // sealed builds only
// the lists of lesson questions come with the code: the copy in the sealed pack was older, and lessons that had got new questions kept their learners out of the Unit Test (PACK-LISTS-01)
// deno-lint-ignore no-explicit-any
for (const [u, sections] of Object.entries(LESSONS)) if ((UNITS as any)[u]) (UNITS as any)[u].content = { ...(UNITS as any)[u].content, sections };
setUnits(UNITS);

const ROUTES: Record<string, (req: unknown) => Promise<[number, unknown, Record<string, string>?]>> = { 'submit-test': submitTest, 'start-test': startTest, marking, account, admin, 'ai-mark': aiMark, challenge, speak };
const ORIGINS = (Deno.env.get('ALLOWED_ORIGINS') || '*').split(',').map((s) => s.trim());

function cors(origin: string | null) {
  const allow = ORIGINS.includes('*') ? '*' : origin && ORIGINS.includes(origin) ? origin : ORIGINS[0];
  return { 'Access-Control-Allow-Origin': allow, 'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'GET, POST, OPTIONS', Vary: 'Origin' };
}

Deno.serve(async (req: Request) => {
  const h = cors(req.headers.get('origin'));
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: h });
  const url = new URL(req.url);
  const name = url.pathname.split('/').filter(Boolean).pop() || '';
  const route = ROUTES[name];
  if (name === 'health') return Response.json(await health(url.searchParams), { headers: h });
  if (name === 'audio') return audio(req, url, h);
  if (!route) return Response.json({ error: 'not_found' }, { status: 404, headers: h });
  let body: unknown = {};
  if (req.method === 'POST') { try { body = await req.json(); } catch { body = {}; } }
  const headers: Record<string, string> = { authorization: req.headers.get('authorization') || '' };
  const r = { method: req.method, headers, body, query: Object.fromEntries(url.searchParams) };
  try {
    const [status, out, extra] = await route(r);
    return new Response(JSON.stringify(out), { status, headers: { ...h, ...(extra || {}), 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
  } catch (e) {
    console.error(e);
    const s = (e as { status?: number }).status;
    return Response.json({ error: 'server' }, { status: s && s < 500 ? s : 500, headers: h });
  }
});

// Licensed audio (Cambridge Global English): signed-in users only; decrypted from the sealed copy (private bucket), never public.
const SEALED_FROM = 'storage';   // 'storage' = the private bucket `sealed` of this project
const SEALED = SEALED_FROM === 'storage' ? `${Deno.env.get('SUPABASE_URL')}/storage/v1/object/sealed` : SEALED_FROM;
const AUDIO: Record<string, Uint8Array> = {};
async function audio(req: Request, url: URL, h: Record<string, string>) {
  const f = url.searchParams.get('f') || '';
  if (!openSealed || !SEALED.startsWith('http') || !/^[a-z0-9]+\/[a-z0-9-]+$/.test(f)) return Response.json({ error: 'not_found' }, { status: 404, headers: h });
  const user = await getUser({ headers: { authorization: req.headers.get('authorization') || '' } });
  if (!user) return Response.json({ error: 'auth' }, { status: 401, headers: h });
  try {
    const bytes = AUDIO[f] = AUDIO[f] || await openSealed(`${SEALED}/audio/${f}.enc`);
    return new Response(bytes, { headers: { ...h, 'Content-Type': 'audio/mpeg', 'Cache-Control': 'private, max-age=3600' } });
  } catch (e) { console.error(e); const s = (e as { status?: number }).status; return Response.json({ error: 'audio' }, { status: s || 502, headers: h }); }
}

// Deployment self-check: answer-key checksum + every paper marked with its own keys must score full automatic marks. A request has about two seconds of processor time, so all papers come in parts: ?part=1&of=4 … (the checksum with ?sha=1)
async function health(p: URLSearchParams) {
  const of = Math.max(1, Number(p.get('of')) || 1), part = p.has('part') ? Number(p.get('part')) : 1; if (!Number.isInteger(part) || part < 1 || part > of) return { ok: false, error: `part 1 to ${of}` };
  const sha = p.has('sha') || of === 1 ? Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(JSON.stringify(UNITS))))).map((b) => b.toString(16).padStart(2, '0')).join('') : undefined;
  const papers: Record<string, unknown> = {};
  for (const [u, pack] of Object.entries(UNITS as Record<string, { papers: Record<string, any[]> }>).filter((_, i) => i % of === part - 1)) for (const [f, paper] of Object.entries(pack.papers)) {
    const answers: Record<string, unknown> = {};
    for (const q of paper) answers[q.id] = right(q);
    const r = G.scoreTest(paper, answers);
    papers[u + ':' + f] = { auto: r.auto, pending: r.pending.length, expectedAuto: paper.filter((q) => !q.teacher && q.type !== 'para').reduce((s, q) => s + q.pts, 0) };
  }
  return { ok: true, sha256: sha, papers };
}
// a number key is typed the way the question asks: the stored value, as a fraction, or rounded (2 d.p. etc.)
// deno-lint-ignore no-explicit-any
function numKey(q: any): string {
  const v = Number(q.answer), s = String(q.answer), ok = (x: string) => G.grade(q, { v: x, u: q.unit }).ok; if (ok(s)) return s;   // the other forms only when they are needed: the health check marks 762 papers in one call
  const c = [G.answerText({ ...q, unit: '×' })];
  for (let d = 2; d <= 1000; d++) { const n = Math.round(v * d); if (Math.abs(n - v * d) < 1e-7) { c.push(`${n}/${d}`); break; } }
  for (let k = 0; k <= 4; k++) c.push(v.toFixed(k));
  for (let k = 1; k <= 4; k++) c.push(String(+v.toPrecision(k)));
  return c.find(ok) || s;
}
// deno-lint-ignore no-explicit-any
function right(q: any): unknown {
  switch (q.type) {
    case 'mcq': return q.options.findIndex((o: any) => o.ok);
    case 'multi': return q.options.map((o: any, i: number) => (o.ok ? i : -1)).filter((i: number) => i >= 0);
    case 'num': case 'scale': return { v: numKey(q), u: q.unit };
    case 'label': return { ...q.spots };
    case 'order': return q.items.slice();
    case 'match': return Object.fromEntries(q.pairs.map((p: any) => [p.l, p.r]));
    case 'explain': case 'para': return q.model;
    case 'grid': return q.rows.map((r: any) => r.a.slice());
    case 'table': { const o: Record<string, Record<string, string>> = {}; q.rows.forEach((row: any[], ri: number) => row.forEach((c: any, ci: number) => { if (c && typeof c === 'object') (o[ri] = o[ri] || {})[ci] = String(c.ans); })); return o; }
    case 'short': return G.answerText(q);
    case 'expr': return q.expr;
    case 'steps': return { w: [], v: String(q.answer), why: q.why ? q.why.ok : undefined };
    case 'cloze': return q.blanks.map((b: string[]) => b.find((a) => !(a[0] === '/' && a.lastIndexOf('/') > 0)) || '');
    case 'graph': return { pts: (q.plot || q.pts).map((p: number[]) => p.slice()), f: q.follow ? q.follow.options.findIndex((o: any) => o.ok) : null };
  }
  return null;
}
