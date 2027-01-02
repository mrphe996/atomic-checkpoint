// The function `paper` with a small stand-in database: who may open a Progress Check paper when a plan ends (PLAN-END-01).
import test from 'node:test'; import assert from 'node:assert/strict'; import { createRequire } from 'node:module';
const require = createRequire(import.meta.url), PC = require('../shared/paper-core.js'); Object.assign(globalThis, { PaperCore: PC, GradeCore: require('../shared/grade-core.js'), TestRules: require('../shared/test-rules.js') });
const L = '00000000-0000-4000-8000-000000000001', at = min => new Date(Date.now() + min * 60000).toISOString();
const paper = set => ({ ...PC.parse(`paper: sci7-${set.toLowerCase()}-p1\nsubject: Science\nstage: 7\nset: ${set}\nminutes: 30\n=== 1\n--- a [1] short BIO\nName it.\naccept: right\n`), set });
let T, serve; globalThis.Deno = { env: { get: () => 'http://db' }, serve: h => { serve = h; } };
globalThis.fetch = async (url, init = {}) => { const u = new URL(url), name = u.pathname.split('/').pop(); if (name === 'user') return Response.json({ id: 'u1' });
  if (init.method === 'DELETE') { T[name] = []; return new Response(''); } if (init.method === 'POST') { T[name].push(JSON.parse(init.body)); return Response.json([JSON.parse(init.body)]); }
  return Response.json(name === 'pc_papers' ? [{ body: paper(u.searchParams.get('id').split('-')[1].toUpperCase()) }] : name === 'enrolments' ? T.enrolments.filter(e => u.searchParams.get('stage') === 'eq.' + e.stage && (!u.searchParams.get('status') || u.searchParams.get('status') === 'eq.' + e.status)) : T[name] || []); };
await import('../edge/paper-index.ts');
const ask = async (action, id, more) => (await serve(new Request('http://x', { method: 'POST', headers: { authorization: 'Bearer t' }, body: JSON.stringify({ action, id, learnerId: L, ...more }) }))).status;
const as = (enrolments, starts = []) => { T = { learners: [{ id: L }], testers: [], profiles: [{ role: 'parent' }], enrolments, attempts: [], test_starts: starts.map(started_at => ({ started_at })) }; };
const plan = (end, status = 'active', stage = 7) => [{ stage, status, expires_at: end }];

test('a paper of the course opens while the plan runs and shuts at its end, before the row says "expired"', async () => {
  for (const [who, e, want] of [['running', plan(at(5)), 200], ['no end', plan(null), 200], ['ended five minutes ago', plan(at(-5)), 402], ['expired', plan(at(-90), 'expired'), 402], ['refunded', plan(at(900), 'refunded'), 402], ['another subject', plan(at(5), 'active', 17), 402], ['no plan', [], 402]])
    for (const a of ['get', 'start']) { as(e); assert.equal(await ask(a, 'sci7-c-p1'), want, who + ' ' + a); }
});
test('the list of sittings carries the marks by topic, and no answer (PC-FACTS-01)', async () => {
  as([]); T.attempts = [{ id: 'a1', unit: 'pc-sci7-a-p1', n: 1, score: 1, pct: 100, by_obj: { BIO: { got: 1, max: 1 } }, answers: { '1a': 'right' } }];
  const r = await (await serve(new Request('http://x', { method: 'POST', headers: { authorization: 'Bearer t' }, body: JSON.stringify({ action: 'mine', learnerId: L }) }))).json(); assert.deepEqual(r.attempts[0].by, { BIO: { got: 1, max: 1 } }); assert.equal(JSON.stringify(r).includes('right'), false);
});
test('sets A and B stay free after the plan', async () => { for (const id of ['sci7-a-p1', 'sci7-b-p1']) { as(plan(at(-5))); assert.equal(await ask('start', id), 200, id); } });
test('a paper that is open when the plan ends may be finished and handed in', async () => {
  const sent = { answers: { '1a': 'right' }, clientKey: 'k1' };
  as(plan(at(-5)), [at(-20)]); assert.equal(await ask('start', 'sci7-c-p1'), 200); assert.equal(await ask('submit', 'sci7-c-p1', sent), 201);
  as(plan(at(-5)), [at(-33)]); assert.equal(await ask('submit', 'sci7-c-p1', sent), 402);   // 30 minutes and 2 to spare are over
});
