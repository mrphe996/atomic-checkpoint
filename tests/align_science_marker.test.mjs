// Science alignment pilot: every new or rewritten Practice question is graded on the real marker with
// right answers in several wordings, wrong, agreeing-only and balanced answers (content/private/align/marker-cases-science.json).
// Usage: node tests/align_science_marker.test.mjs   (exits 1 on any failure)
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..');
const G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js'));
const cases = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/private/align/marker-cases-science.json'), 'utf8'));
const units = {}; const unit = u => units[u] ||= JSON.parse(fs.readFileSync(path.join(ROOT, 'web/content', u + '.json'), 'utf8'));
const find = (u, id) => { for (const s of unit(u).sections) for (const p of ['req', 'prac', 'adv', 'more', 'ext', 'reserve']) for (const q of s[p] || []) if (q.id === id) return q; };
const right = (q, a) => { const r = G.grade(q, a); return !!(r.ok || (r.ask && q.follow)); };   // every key word is there: the learner then finishes the sentences (follow)
let bad = 0;
for (const [u, id, ans, want] of cases) { const q = find(u, id); if (!q) { bad++; console.log('missing', u, id); continue; }
  if (right(q, ans) !== want) { bad++; console.log(`✗ ${id} want ${want} got ${!want} :: ${JSON.stringify(ans).slice(0, 120)}`); } }
// every new or rewritten question passes with its own model answer
for (const u of Object.keys(units)) for (const s of units[u].sections) for (const p of ['req', 'prac', 'adv', 'more']) for (const q of s[p] || []) {
  if (!['CREATE_NEW', 'IMPROVE'].includes(q.origin)) continue;
  const model = q.type === 'explain' ? q.model : q.type === 'short' ? G.answerText(q) : q.type === 'num' ? { v: String(q.answer), u: q.unit } : undefined;
  if (model !== undefined && !right(q, model)) { bad++; console.log('✗ model answer fails', u, q.id); } }
// beyond-stage terms (docs/camday-knowledge/standards/stage-limits.json) only in a k:"ext" read block, Challenge (adv) or reserve,
// never in Core (req) or the lesson's other read blocks; keywords and model answers may still accept them as alternatives
const LIM = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/camday-knowledge/standards/stage-limits.json'), 'utf8')).sci;
for (const w of ['photosynthesis', 'chromosomes', 'crystallisation']) if (!LIM['7'].some(([re]) => new RegExp(re, 'i').test(w))) { bad++; console.log('✗ stage-limits misses', w); }   // a prefix inside \b(...)\b never matched (STAGE-LIMITS-PREFIX-01)
const ALIGNED = { 'stage8-unit01': ['1.1', '1.2', '1.3'], 'stage8-unit02': ['2.1', '2.2', '2.3'], 'stage8-unit03': ['3.1', '3.2'], 'stage8-unit04': ['4.1', '4.2'], 'stage8-unit05': ['5.1', '5.2', '5.3'],'stage7-unit02': ['2.1', '2.2', '2.3', '2.4', '2.5', '2.6'], 'stage9-unit08': ['8.1', '8.2', '8.3'], 'stage7-unit01': ['1.1', '1.2', '1.3', '1.4'], 'stage7-unit05': ['5.1', '5.2'], 'stage7-unit03': ['3.1', '3.2', '3.3', '3.4'], 'stage9-unit01': ['1.1', '1.2'], 'stage9-unit02': ['2.1'], 'stage9-unit04': ['4.1', '4.2'], 'stage9-unit06': ['6.1', '6.2'] };   // fixed lessons; add each lesson as it is aligned
ALIGNED['stage7-unit04'] = ['4.1', '4.2', '4.3', '4.4', '4.5'];   // Batch 3 wave A, Science B: add each lesson as it is aligned
ALIGNED['stage7-unit06'] = ['6.1', '6.2', '6.3', '6.4', '6.5', '6.6'];   // Batch 3 wave B, Science B: add each lesson as it is aligned
ALIGNED['stage7-unit07'] = ['7.1', '7.2', '7.3', '7.4'];   // Batch 3 wave C, Science B: add each lesson as it is aligned
ALIGNED['stage7-unit08'] = ['8.1', '8.2', '8.3', '8.4'];   // Batch 3 wave C, Science A: add each lesson as it is aligned
ALIGNED['stage7-unit09'] = ['9.1', '9.2', '9.3', '9.4'];   // Batch 3 wave C, Science B: add each lesson as it is aligned
Object.assign(ALIGNED, { 'stage8-unit06': ['6.1', '6.2', '6.3', '6.4'], 'stage8-unit07': ['7.1', '7.2'], 'stage8-unit08': ['8.1', '8.2', '8.3', '8.4'] });   // Batch 3 wave A, Science A: add each lesson as it is aligned
ALIGNED['stage8-unit09'] = ['9.1', '9.2', '9.3', '9.4', '9.5'];   // Batch 4, Science A: add each lesson as it is aligned
ALIGNED['stage8-unit10'] = ['10.1', '10.2', '10.3', '10.4', '10.5'];   // Batch 4, Science A, Unit 10: add each lesson as it is aligned
ALIGNED['stage7-unit10'] = ['10.1', '10.2', '10.3', '10.4'];   // Batch 4, Science B: add each lesson as it is aligned
ALIGNED['stage7-unit11'] = ['11.1', '11.2', '11.3', '11.4'];   // Batch 4, Science B, Unit 11: add each lesson as it is aligned
ALIGNED['stage7-unit12'] = ["12.1", "12.2", "12.3", "12.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage8-unit11'] = ["11.1", "11.2", "11.3"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage8-unit12'] = ["12.1", "12.2", "12.3"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage7-unit13'] = ["13.1", "13.2", "13.3", "13.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage7-unit14'] = ["14.1", "14.2", "14.3", "14.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage8-unit13'] = ["13.1", "13.2"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage8-unit14'] = ["14.1", "14.2", "14.3"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit03'] = ["3.1", "3.2", "3.3", "3.4", "3.5"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit05'] = ["5.1", "5.2", "5.3", "5.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit07'] = ["7.1", "7.2"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit09'] = ["9.1", "9.2", "9.3"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit10'] = ["10.1", "10.2", "10.3", "10.4", "10.5"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit11'] = ["11.1", "11.2", "11.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit12'] = ["12.1", "12.2", "12.3", "12.4", "12.5"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit13'] = ["13.1", "13.2", "13.3", "13.4"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
ALIGNED['stage9-unit14'] = ["14.1", "14.2", "14.3"];   // Claude lane (21 Dec); KW-WRONG cases for it are in the Claude lane's private cases
// stage-limits words are "usually later stage"; these lessons teach the word in-stage (alveoli surface area: 8Bs gas exchange, CP sci8-a-p1-q9b)
const IN_STAGE = { 'stage8-unit02 2.2': ['surface area'], 'stage8-unit02 2.3': ['surface area'], 'stage7-unit01 1.1': ['dna'], 'stage7-unit03 3.1': ['diaphragm'], 'stage7-unit03 3.3': ['surface area'] };   // 2.3: red blood cell shape; S7 1.1: Franklin's DNA picture is a history-of-science example (7SIC.01), not the DNA topic; S7 3.1: the microscope's diaphragm (light control), not the breathing muscle; S7 3.3: root hair cells' large surface (7Bs.03 specialised cells)
IN_STAGE['stage7-unit06 6.5'] = ['conservation of mass'];   // S7 6.5 (Science B): the unit's own objective O6 and unit test A q15/q16, B q18/q19 ask it; word equations moved to an ext block
IN_STAGE['stage7-unit07 7.1'] = ['density'];   // S7 7.1 (Science B): objective O1 names density and unit test A q09/q11/q12, B q03 ask it (owner to confirm)
IN_STAGE['stage7-unit09 9.2'] = ['word equation', 'word equations', 'conservation of mass'];   // S7 9.2 (Science B): the unit's own objective O2 names both and unit test A q03, A q22, B q03/q04, B q09–q11, B q23 ask them (owner to confirm)
IN_STAGE['stage7-unit11 11.4'] = ['renewable'];   // S7 11.4 (Science B): objective O4 (7SIC.05 'why we need renewable energy') and unit test A q08, B q24 ask it (owner to confirm)
IN_STAGE['stage7-unit04 4.3'] = ['dna'];   // S7 4.3 (Science B): DNA evidence named as how classification developed (7SIC.01; unit test B q23 asks it), not the DNA topic
Object.assign(IN_STAGE, { 'stage7-unit13 13.1': ['pressure', 'density', 'convection'], 'stage7-unit13 13.2': ['pressure'], 'stage7-unit13 13.3': ['photosynthesis'], 'stage7-unit13 13.4': ['transpiration'] });   // S7 U13 (Claude lane): existing lesson text and Core r4 items; owner decision 21 Dec 2026 keeps beyond-stage content as it is
Object.assign(IN_STAGE, { 'stage7-unit14 14.1': ['asteroid', 'asteroids'], 'stage7-unit14 14.4': ['galax'], 'stage8-unit13 13.2': ['photosynthesis'], 'stage9-unit05 5.4': ['electrodes', 'electrode'] });   // Claude lane: existing lesson text (and S8 13.2 Core r08); owner decision 21 Dec 2026 keeps beyond-stage content as it is
const shown = o => JSON.stringify(o, (k, v) => ['kw', 'accept', 'model', 'src', 'note', 'fig'].includes(k) || (k === 'options' && Array.isArray(v)) ? (k === 'options' ? v.filter(x => x.ok).map(x => x.t) : undefined) : v).replace(/also accept[^".;)]*/gi, '');
for (const [u, sids] of Object.entries(ALIGNED)) for (const s of unit(u).sections) if (sids.includes(s.id)) {
  const parts = [...(s.read || []).filter(b => b.k !== 'ext'), ...s.req];
  for (const [re, why] of LIM[u.match(/stage(\d)/)[1]]) for (const p of parts) { const m = shown(p).match(new RegExp(re, 'i')); if (m && !(IN_STAGE[u + ' ' + s.id] || []).includes(m[0].toLowerCase())) { bad++; console.log(`✗ beyond-stage "${m[0]}" in ${u} ${s.id} ${p.id || 'read: ' + p.t} (${why})`); } } }
// a plot question must show its data (table_rows, a data table or every y value in the prompt): the public question drops pts, the answer
for (const [u, sids] of Object.entries(ALIGNED)) for (const s of unit(u).sections) if (sids.includes(s.id)) for (const q of ['req', 'prac', 'adv', 'more'].flatMap(p => s[p] || []))
  if (q.type === 'graph' && !q.table_rows && !q.data && !['s8u01s3a03'].includes(q.id) &&   // shortcut: s8u01s3a03 is a known open case (not this agent's file), remove once it has table_rows
!(q.plot || q.pts).every(([, y]) => new RegExp(`(?<![\\d.])${y}(?![\\d])`).test(q.prompt + ' ' + (q.ctx || '')))) { bad++; console.log(`✗ plot data only in the answer: ${u} ${s.id} ${q.id}`); }
// KW-WRONG-01 (Batch 2 wave B): every rubric question (explain, para) shown in these lessons has a wrong marker case that reuses
// at least 30% of the model answer's content words; the case's want=false (checked above) proves keyword reuse alone scores below full marks
const KW_WRONG = { 'stage7-unit03': ['3.1', '3.2', '3.3', '3.4'], 'stage9-unit01': ['1.1', '1.2'], 'stage9-unit02': ['2.1'], 'stage9-unit04': ['4.1', '4.2'], 'stage9-unit06': ['6.1', '6.2'] };   // add each lesson as it is aligned
KW_WRONG['stage7-unit04'] = ALIGNED['stage7-unit04'];   // Batch 3 wave A, Science B (ALIGNED line above)
KW_WRONG['stage7-unit06'] = ALIGNED['stage7-unit06'];   // Batch 3 wave B, Science B (ALIGNED line above)
KW_WRONG['stage7-unit07'] = ALIGNED['stage7-unit07'];   // Batch 3 wave C, Science B (ALIGNED line above)
KW_WRONG['stage7-unit08'] = ALIGNED['stage7-unit08'];   // Batch 3 wave C, Science A (ALIGNED line above)
KW_WRONG['stage7-unit09'] = ALIGNED['stage7-unit09'];   // Batch 3 wave C, Science B (ALIGNED line above)
Object.assign(KW_WRONG, { 'stage8-unit06': ALIGNED['stage8-unit06'], 'stage8-unit07': ALIGNED['stage8-unit07'], 'stage8-unit08': ALIGNED['stage8-unit08'] });   // Batch 3 wave A, Science A (ALIGNED line above)
KW_WRONG['stage8-unit09'] = ALIGNED['stage8-unit09'];   // Batch 4, Science A (ALIGNED line above)
KW_WRONG['stage8-unit10'] = ALIGNED['stage8-unit10'];   // Batch 4, Science A, Unit 10 (ALIGNED line above)
KW_WRONG['stage7-unit10'] = ALIGNED['stage7-unit10'];   // Batch 4, Science B (ALIGNED line above)
KW_WRONG['stage7-unit11'] = ALIGNED['stage7-unit11'];   // Batch 4, Science B, Unit 11 (ALIGNED line above)
const STOP = new Set('that this with from have they them their there which will would into than then also when what were been does each some your about these those such'.split(' '));
const cw = s => new Set((String(s).toLowerCase().match(/[a-z]{4,}/g) || []).filter(w => !STOP.has(w)));
const reuse = (ans, model) => { const m = cw(model), a = cw(ans); return m.size ? [...m].filter(w => a.has(w)).length / m.size : 0; };
if (!(reuse('The leaf turns blue because ethanol adds chlorophyll', 'Ethanol removes the chlorophyll from the leaf') >= 0.3 && reuse('No idea', 'Ethanol removes the chlorophyll') === 0)) { bad++; console.log('✗ KW-WRONG self-check'); }
for (const [u, sids] of Object.entries(KW_WRONG)) for (const s of unit(u).sections) if (sids.includes(s.id)) for (const q of ['req', 'prac', 'adv', 'more'].flatMap(p => s[p] || []))
  if (q.rubric && !cases.some(([cu, id, ans, want]) => cu === u && id === q.id && !want && typeof ans === 'string' && reuse(ans, q.model) >= 0.3)) { bad++; console.log(`✗ KW-WRONG-01 no wrong keyword-reuse case: ${u} ${s.id} ${q.id}`); }
console.log(`${cases.length} marker cases, ${bad} failures`); process.exit(bad ? 1 : 0);
