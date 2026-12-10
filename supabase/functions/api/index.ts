// One Edge Function: /api/paddle-webhook, /api/submit-test, /api/start-test, /api/marking, /api/account, /api/admin, /api/challenge  (+ /api/health self-check)
// Shared code is imported from the commit-pinned public repo; answer keys come from ./units.js locally, or are unsealed at cold start (sealed.js) when built with EDGE_SEALED=1.
import { handle as submitTest } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/submit-test.js';
import { handle as marking } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/marking.js';
import { handle as startTest } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/start-test.js';
import { handle as account } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/account.js';
import { handle as admin } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/admin.js';
import { handle as aiMark } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/ai-mark.js';
import { handle as challenge } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/challenge.js';
import { handle as speak } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/speak.js';
import { handle as paddleWebhook } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/paddle-webhook.js';
import { G, setUnits, getUser } from 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/functions/_shared/supa.js';
import * as KEYS from './sealed.js';
const { UNITS } = KEYS;
const openSealed = (KEYS as { openSealed?: (u: string) => Promise<Uint8Array> }).openSealed;   // sealed builds only
setUnits(UNITS);

const ROUTES: Record<string, (req: unknown) => Promise<[number, unknown, Record<string, string>?]>> = { 'submit-test': submitTest, 'start-test': startTest, marking, account, admin, 'ai-mark': aiMark, challenge, speak, 'paddle-webhook': paddleWebhook };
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
  if (name === 'health') return Response.json(await health(), { headers: h });
  if (name === 'audio') return audio(req, url, h);
  if (!route) return Response.json({ error: 'not_found' }, { status: 404, headers: h });
  let body: unknown = {};
  const hook = name === 'paddle-webhook';   // the webhook needs the raw body and the Paddle-Signature header
  if (req.method === 'POST') { if (hook) body = await req.text(); else { try { body = await req.json(); } catch { body = {}; } } }
  const headers: Record<string, string> = { authorization: req.headers.get('authorization') || '' };
  if (hook) headers['paddle-signature'] = req.headers.get('paddle-signature') || '';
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

// Licensed audio (Cambridge Global English): signed-in users only; decrypted from the commit-pinned sealed copy, never public.
const SEALED = 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/8bd0d677f16f997c8766fff75ac1795e94d7a8ea/supabase/sealed';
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

// Deployment self-check: answer-key checksum + every paper marked with its own keys must score full automatic marks.
async function health() {
  const buf = new TextEncoder().encode(JSON.stringify(UNITS));
  const sha = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', buf))).map((b) => b.toString(16).padStart(2, '0')).join('');
  const papers: Record<string, unknown> = {};
  for (const [u, pack] of Object.entries(UNITS as Record<string, { papers: Record<string, any[]> }>)) for (const [f, paper] of Object.entries(pack.papers)) {
    const answers: Record<string, unknown> = {};
    for (const q of paper) answers[q.id] = right(q);
    const r = G.scoreTest(paper, answers);
    papers[u + ':' + f] = { auto: r.auto, pending: r.pending.length, expectedAuto: paper.filter((q) => !q.teacher && q.type !== 'para').reduce((s, q) => s + q.pts, 0) };
  }
  return { ok: true, sha256: sha, papers };
}
// deno-lint-ignore no-explicit-any
function right(q: any): unknown {
  switch (q.type) {
    case 'mcq': return q.options.findIndex((o: any) => o.ok);
    case 'multi': return q.options.map((o: any, i: number) => (o.ok ? i : -1)).filter((i: number) => i >= 0);
    case 'num': case 'scale': return { v: String(q.answer), u: q.unit };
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
