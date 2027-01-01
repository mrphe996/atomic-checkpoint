// tools/xfer/repair.ts changes the sealed answers of the Unit Tests. A learner who has a paper open was given the old questions:
// on 1 Jan 2027 52 pairs had changed places, and such a sitting would have lost the marks of every question that moved (AB-LIVE-SITTING-01). Since then a sitting
// keeps its own copy of the questions (api/start-test.js, table test_papers): only one without a copy stops the tools.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { stripTypeScriptTypes } from 'node:module'; import { webcrypto } from 'node:crypto'; import GradeCore from '../shared/grade-core.js'; import TestRules from '../shared/test-rules.js';
const q = (id, answer) => ({ id, type: 'num', prompt: `Question ${id}`, pts: 1, unit: '×', units: ['×'], bare: true, answer, tol: 0 }), pack = { 'stage7-unit01': { papers: { A: [q('a1', 5), q('a2', 6)], B: [q('b1', 7)] } } };
const keyBytes = webcrypto.getRandomValues(new Uint8Array(32)), b64 = b => Buffer.from(b).toString('base64');
const key = await webcrypto.subtle.importKey('raw', keyBytes, 'AES-GCM', false, ['encrypt', 'decrypt']), iv = new Uint8Array(12);
const seal = async P => b64(Buffer.concat([iv, Buffer.from(await webcrypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, await new Response(new Blob([JSON.stringify(P)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer()))]));
const open = async s => { const b = Buffer.from(s, 'base64'); return JSON.parse(await new Response(new Blob([await webcrypto.subtle.decrypt({ name: 'AES-GCM', iv: b.subarray(0, 12) }, key, b.subarray(12))]).stream().pipeThrough(new DecompressionStream('gzip'))).text()); };
let sealed = await seal(pack); const moves = [{ u: 'stage7-unit01', a: ['a1'], b: ['b1'] }];
let sittings = [], written = [], last, handler, page = pack['stage7-unit01'].papers;
const Deno = { env: { get: n => ({ SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 'x', UNITS_KEY: b64(keyBytes) })[n] }, serve: f => { handler = f; } };
const fetchStub = async (url, o = {}) => {
  if (url.includes('/rest/v1/test_starts')) { const p = new URL(url).searchParams, from = Date.parse(p.get('started_at').slice(3)); assert.deepEqual([p.get('select'), p.get('test_papers'), p.get('unit')], ['unit,test_papers(unit)', 'is.null', 'not.like.pc-*']);
    return Response.json(sittings.filter(s => !s.copy && !s.unit.startsWith('pc-') && Date.parse(s.started_at) > from)); }
  if (url.startsWith('http://db/storage')) { if (o.method) written.push(url.split('/').pop()); if (o.method === 'PUT') last = o.body; return new Response(sealed); }
  return Response.json({ tests: page });
};
Object.assign(globalThis, { GradeCore, TestRules }); globalThis.ONCE = 'word'; globalThis.COMMIT = 'c'; globalThis.PATCHES = []; globalThis.MOVES = moves;
new Function('Deno', 'fetch', stripTypeScriptTypes(fs.readFileSync(new URL('../tools/xfer/repair.ts', import.meta.url), 'utf8')))(Deno, fetchStub);
const run = async d => { written = []; return (await handler(new Request(`http://f/?do=${d}`, { headers: { 'x-once': 'word' } }))).json(); }, hours = h => new Date(Date.now() - h * 36e5).toISOString();
test('nothing is written while a learner may still hand in a paper without a copy of its questions, whatever unit it is (AB-WORD-GUARD-01)', async () => {
  for (const [list, open] of [[[{ unit: 'stage7-unit01', started_at: hours(0.2) }], 1], [[{ unit: 'stage7-unit01', started_at: hours(23) }, { unit: 'stage7-unit02', started_at: hours(1) }], 2]]) { sittings = list; const r = await run('write'); assert.equal(r.open, open); assert.equal(r.changed, 2); assert.deepEqual(written, []); }
});
test('it is written, with a copy of the old pack, when the sittings are over or have their own questions', async () => {
  sittings = [{ unit: 'stage7-unit01', started_at: hours(25) }, { unit: 'stage7-unit01', started_at: hours(0.2), copy: true }, { unit: 'pc-m7-p1', started_at: hours(0.2) }]; const look = await run('look'); assert.equal(look.open, 0); assert.deepEqual(written, []);
  const r = await run('write'); assert.equal(r.open, 0); assert.ok(r.backup, JSON.stringify(r)); assert.deepEqual(written, [r.backup, 'units.enc']);
});
const read = q => GradeCore.stripKeys(q), { A, B } = page; page = { A: A.map(read), B: B.map(read) };   // the page never holds a key
test('papers that do not read the same on the page and in the pack are named, with the questions and what differs', async () => {
  const ask = async () => (await handler(new Request('http://f/?do=revs&also=stage7-', { headers: { 'x-once': 'word' } }))).json(), was = page;
  page = { A: [was.B[0], was.A[1]], B: [was.A[0]] }; assert.deepEqual(await ask(), { units: 1, out: [] }, 'the page has the questions where the pack will have them');
  page = { A: page.A, B: [{ ...was.A[0], prompt: 'Another question', fig: { kind: 'x' } }] }; assert.deepEqual(await ask(), { units: 1, out: ['stage7-unit01 B: a1 prompt, a1 fig'] }); page = was;
});
test('the sealed copy takes what the learner reads from the page and keeps its keys; where the options differ, too, nothing is taken', async () => {
  const was = page;
  page = { A: [{ ...was.B[0], prompt: 'Better words', fig: { kind: 'x' } }, { ...was.A[1], prompt: 'Other', options: [{ t: 'x' }] }], B: [was.A[0]] }; written = []; const words = sure => handler(new Request('http://f/?do=words&also=stage7-' + sure, { headers: { 'x-once': 'word' } }));
  assert.deepEqual([(await (await words('')).json()).took, written.length], [['b1 prompt, fig'], 0], 'first the list, to be read beside the keys: other numbers in a text or a picture need another key'); const r = await words('&sure=1'); page = was;
  const P = (await open(last))['stage7-unit01'].papers; assert.equal(written.length, 2, await r.text()); assert.deepEqual(P.A.map(q => [q.id, q.prompt, q.answer, q.fig]), [['b1', 'Better words', 7, { kind: 'x' }], ['a2', 'Question a2', 6, undefined]]);
});
test('pictures of the options, the card of the youngest and a recording are taken, too; the right option, the answer picture and the words that are read aloud stay', async () => {
  const secret = { id: 'a1', type: 'mcq', prompt: 'Which?', pts: 1, options: [{ t: 'cat', e: '@old', ok: true }, { t: 'dog' }], tap: { part: 'look', show: 'old', pic: '@cat' }, listen: { title: 'T', audio: 'x', lines: [['A', 'It is a cat.']], pics: [] } };
  const was = page, full = { 'stage7-unit01': { papers: { A: [secret], B: [q('b1', 7)] } } }, kept = GradeCore.stripKeys(secret); moves.length = 0; sealed = await seal(full);
  page = { A: [{ ...kept, options: [{ t: 'cat' }, { t: 'dog', e: '@dog' }], tap: { part: 'look', show: 'new' }, listen: { ...kept.listen, pics: ['@cat'] } }], B: [read(q('b1', 7))] }; const r = await (await handler(new Request('http://f/?do=words&also=stage7-&sure=1', { headers: { 'x-once': 'word' } }))).json(); page = was;
  assert.equal(r.changed, 1); assert.deepEqual((await open(last))['stage7-unit01'].papers.A, [{ ...secret, options: [{ t: 'cat', ok: true }, { t: 'dog', e: '@dog' }], tap: { ...secret.tap, show: 'new' }, listen: { ...secret.listen, pics: ['@cat'] } }]);
});
test('a call without the word gets nothing', async () => assert.equal((await handler(new Request('http://f/?do=write'))).status, 404));
test('the copy of a whole pack asks the same before it writes', () => { const s = fs.readFileSync(new URL('../tools/xfer/in.ts', import.meta.url), 'utf8'), put = s.indexOf('const put ='), ask = s.indexOf('/rest/v1/test_starts', put); assert.ok(put > 0 && ask > put && ask < s.indexOf('units.enc.bak-', put)); stripTypeScriptTypes(s);
  const papers = s.indexOf("act === 'papers'"), asks = s.indexOf('/rest/v1/test_starts', papers); assert.ok(papers > 0 && asks > papers && asks < s.indexOf('/rest/v1/pc_papers?on_conflict', papers), 'papers of Progress Check and Checkpoint, too'); });
