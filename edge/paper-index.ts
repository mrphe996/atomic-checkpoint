// Edge Function `paper`: Progress Check papers (public.pc_papers), sat in the exam room and marked here, so keys never reach the browser.
// POST { action, ... }: list {stage} · get {id, learnerId} · start {id, learnerId} · quit {id, learnerId} · submit {id, learnerId, answers, clientKey, meta} · mine {learnerId} · result {id, learnerId, n?}
// Deploy: an index.ts of one line, import 'https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/<commit>/edge/paper-index.ts' (the marker then comes from the same commit);
// verify_jwt off: the user is checked here. When the repository is private, send this file with grade-core.js, paper-core.js and test-rules.js next to it instead.
import '../shared/grade-core.js';
import '../shared/paper-core.js';
import '../shared/test-rules.js';
const PC = (globalThis as any).PaperCore, { running, sittingOpen } = (globalThis as any).TestRules;
const env = (k: string) => Deno.env.get(k) || '';
const CORS = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, content-type, apikey, x-client-info', 'Access-Control-Allow-Methods': 'POST, OPTIONS' };
const out = (s: number, b: unknown) => new Response(JSON.stringify(b), { status: s, headers: { ...CORS, 'Content-Type': 'application/json; charset=utf-8', 'Cache-Control': 'no-store' } });
const UUID = /^[0-9a-f-]{36}$/i, PID = /^[a-z0-9-]{3,40}$/;

async function db(p: string, init: { method?: string; body?: unknown; prefer?: string } = {}) {
  const k = env('SUPABASE_SERVICE_ROLE_KEY'); const h: Record<string, string> = { apikey: k, Authorization: `Bearer ${k}`, 'Content-Type': 'application/json' };
  if (init.prefer) h.Prefer = init.prefer;
  const r = await fetch(`${env('SUPABASE_URL')}/rest/v1/${p}`, { method: init.method || 'GET', headers: h, body: init.body == null ? undefined : JSON.stringify(init.body) });
  const t = await r.text(); if (!r.ok) throw new Error(`db ${r.status} ${t.slice(0, 200)}`); return t ? JSON.parse(t) : null;
}
async function user(req: Request) {
  const tok = (req.headers.get('authorization') || '').replace(/^Bearer\s+/i, ''); if (!tok) return null;
  const r = await fetch(`${env('SUPABASE_URL')}/auth/v1/user`, { headers: { apikey: env('SUPABASE_ANON_KEY'), Authorization: `Bearer ${tok}` } });
  return r.ok ? r.json() : null;
}
// the parent, or the student once consent is settled (same rule as the api function)
async function learner(uid: string, id: string) {
  if (!UUID.test(String(id))) return null;
  const r = await db(`learners?id=eq.${id}&or=(parent_id.eq.${uid},and(user_id.eq.${uid},consent_status.neq.pending))&select=id`); return r && r[0] ? r[0] : null;
}
// Sets A and B are free for every signed-in learner; the rest are part of the course: an active enrolment, a tester account or an admin
const FREE_SETS = ['A', 'B'];
// papers store the level; enrolments use the course key (Science 1-9, Maths 11-19, ESL 21-29)
const SUBJECT_OFFSET: Record<string, number> = { Mathematics: 10, Maths: 10, 'English as a Second Language': 20 };
const courseKey = (P: any) => Number(P.stage) % 10 + (SUBJECT_OFFSET[P.subject] || 0);
async function mayUse(uid: string, lid: string, P: any) {
  if (FREE_SETS.includes(String(P.set || 'A'))) return true;
  const stage = courseKey(P);
  const [e, t, p] = await Promise.all([db(`enrolments?learner_id=eq.${lid}&stage=eq.${stage}&select=status,expires_at`), db(`testers?learner_id=eq.${lid}&select=learner_id`).catch(() => []), db(`profiles?id=eq.${uid}&select=role`)]);
  return (e || []).some(running) || (t && t.length) || (p && p[0] && p[0].role === 'admin');
}
const paper = async (id: string) => { if (!PID.test(String(id))) return null; const r = await db(`pc_papers?id=eq.${id}&live=is.true&select=body`); return r && r[0] ? r[0].body : null; };
const summary = (a: any) => ({ id: a.id, paper: String(a.unit).slice(3), n: a.n, score: Number(a.score), pct: Number(a.pct), at: a.created_at, duration: a.duration_s, leaves: a.leaves, auto: a.auto_submitted, by: a.by_obj });

Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
  if (req.method !== 'POST') return out(405, { error: 'method' });
  try {
    const b = await req.json().catch(() => ({}));
    if (b.action === 'list') { const s = Number(b.stage); if (!(s >= 1 && s <= 29)) return out(400, { error: 'stage' });
      return out(200, { papers: await db(`pc_papers?stage=eq.${s}&live=is.true&select=id,subject,stage,number,title,minutes,max&order=number.asc`) }); }
    const u = await user(req); if (!u) return out(401, { error: 'sign_in' });
    const L = await learner(u.id, b.learnerId); if (!L) return out(403, { error: 'not_your_learner' });
    if (b.action === 'mine') return out(200, { attempts: (await db(`attempts?learner_id=eq.${L.id}&unit=like.pc-*&order=created_at.desc&limit=100`)).map(summary) });
    const P = await paper(b.id); if (!P) return out(404, { error: 'no_paper' });
    const unit = 'pc-' + P.id, old = await db(`test_starts?learner_id=eq.${L.id}&unit=eq.${unit}&form=eq.1&select=started_at`), live = old && old[0] && Date.parse(old[0].started_at) + (P.minutes + 2) * 60000 > Date.now();
    if (!live && !(await mayUse(u.id, L.id, P))) return out(402, { error: 'not_enrolled' });   // live: a plan that ends in the middle of a paper does not take the answers away (PLAN-END-01)
    if (b.action === 'get') return out(200, { paper: PC.publicPaper(P) });
    if (b.action === 'start') {
      const s = live ? old[0].started_at : new Date().toISOString();
      if (!live) { if (old && old[0]) await db(`test_starts?learner_id=eq.${L.id}&unit=eq.${unit}&form=eq.1`, { method: 'DELETE' });
        await db('test_starts', { method: 'POST', body: { learner_id: L.id, unit, form: '1', started_at: s } }); }
      return out(200, { startedAt: s, now: new Date().toISOString(), deadline: Date.parse(s) + P.minutes * 60000, fresh: !live });
    }
    if (b.action === 'submit') {
      const key = String(b.clientKey || ''); if (!key || key.length > 64 || !b.answers || typeof b.answers !== 'object') return out(400, { error: 'bad_request' });
      if (Object.keys(b.answers).length > 200 || Object.values(b.answers).some((v) => JSON.stringify(v ?? '').length > 12000)) return out(400, { error: 'too_long' });   // no learner writes 2,000 words into one box; the patterns of the marker must not meet a book
      const prev = await db(`attempts?learner_id=eq.${L.id}&unit=eq.${unit}&select=*&order=n.asc`);
      const same = prev.find((r: any) => r.client_key === key);
      const r = PC.mark(P, same ? same.answers : b.answers);
      if (same) return out(200, { attempt: summary(same), result: r, duplicate: true });
      const at = old && old[0] ? old[0].started_at : null, m = b.meta || {}; if (!sittingOpen(at, m.at)) return out(409, { error: 'old_sitting' });
      const dur = Math.round((Date.now() - Date.parse(at)) / 1000);
      const row = { learner_id: L.id, unit, n: prev.length + 1, form: '1', client_key: key, answers: b.answers, per: r.per, auto: r.score, score: r.score, pct: r.pct, status: 'final',
        passed: r.pct >= 50, by_obj: r.byObj, weak: Object.keys(r.byObj).filter(k => r.byObj[k].got / r.byObj[k].max < 0.5), remed: [], finalised_at: new Date().toISOString(),
        started_at: at, duration_s: dur, overtime: dur > P.minutes * 60 + 120, leaves: Math.max(0, Math.min(99, Math.floor(Number(m.leaves) || 0))), auto_submitted: !!m.auto };
      const saved = await db('attempts', { method: 'POST', body: row, prefer: 'return=representation' });
      await db(`test_starts?learner_id=eq.${L.id}&unit=eq.${unit}&form=eq.1`, { method: 'DELETE' });
      return out(201, { attempt: summary(saved[0]), result: r });
    }
    if (b.action === 'quit') {   // the learner left the paper: the next sitting starts again from the beginning
      await db(`test_starts?learner_id=eq.${L.id}&unit=eq.${unit}&form=eq.1`, { method: 'DELETE' }); return out(200, { ok: true });
    }
    if (b.action === 'result') {   // the latest attempt, or attempt n
      const nth = Number.isInteger(b.n) && b.n > 0 ? `&n=eq.${b.n}` : '';
      const a = await db(`attempts?learner_id=eq.${L.id}&unit=eq.${unit}${nth}&order=n.desc&limit=1`); if (!a || !a[0]) return out(404, { error: 'no_attempt' });
      return out(200, { attempt: summary(a[0]), answers: a[0].answers, result: PC.mark(P, a[0].answers), paper: PC.publicPaper(P) });
    }
    return out(400, { error: 'action' });
  } catch (e) { console.error(e); return out(500, { error: 'server' }); }
});
