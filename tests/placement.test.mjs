// The placement quiz of the sign-up (web/app.js, placement): which questions it may ask and what their answers say.
// It asks what its page can show and mark, and tells right, wrong, left open and lost apart (PLACE-ASK-01, PLACE-MARK-01).
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const need = createRequire(import.meta.url), SC = need('../shared/study-core.js'), G = need('../shared/grade-core.js'), PL = need('../shared/practice-levels.js'), { quizSays } = need('../shared/report-core.js');
const J = f => JSON.parse(fs.readFileSync(new URL('../web/content/' + f, import.meta.url), 'utf8'));
const COURSES = [1, 2, 3, 4, 5, 6, 7, 8].flatMap(n => [n, 10 + n, 20 + n]);   // the Stage before Stages 2 to 9
const units = k => J(`stage${k}.json`).units.filter(u => u.ready);
const skill = q => (q.listen || (q.tap || {}).part === 'listen' ? 'L' : (q.tap || {}).part === 'read' || (q.ctx || '').length >= 200 ? 'R' : 'G');
const shuffled = l => { l = l.slice(); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };

const packs = k => units(k).map(u => J(`${u.id}.json`)), lvl = (pack, q) => { for (const s of pack.sections) for (const p of PL.POOLS) if ((s[p] || []).includes(q)) { const l = PL.levelOf(q, p); return l === 'E' && !q.lvl && (p === 'prac' || p === 'more') && q.prompt.length > 59 ? 'M' : l; } };   // Stages 1 to 6 have no levels of their own: a problem in words of their Practice is Medium

const frac = v => { for (let d = 2; d <= 10000; d++) { const n = Math.round(v * d); if (Math.abs(n / d - v) < 1e-9) return `${n < 0 ? '-' : ''}${Math.abs(n)}/${d}`; } };
const typed = q => { const a = G.accuracy(q), v = a.dp != null ? q.answer.toFixed(a.dp) : a.sf != null ? String(+q.answer.toPrecision(a.sf)) : String(q.answer); return /fraction|simplest/.test(G.numForm(q)) && !Number.isInteger(q.answer) ? frac(q.answer) || v : v; };   // as the question asks for it
const right = q => ({ multi: () => q.options.map((o, i) => (o.ok ? i : -1)).filter(i => i >= 0), num: () => ({ v: typed(q), u: q.unit }), order: () => q.items.slice(), match: () => Object.fromEntries(q.pairs.map(p => [p.l, p.r])), grid: () => q.rows.map(r => r.a.slice()), expr: () => q.show || q.expr, short: () => G.answerText(q) || undefined }[q.type] || (() => undefined))();
test('PLACE-ASK-01: every question the quiz can ask has its choice, its recording and its text, and the right answer is marked right', () => {
  for (const k of COURSES) {
    const eng = k > 20;
    for (const u of units(k)) {
      const slots = SC.quizSlots(J(`${u.id}.json`), eng), at = `${k} unit ${u.n}`;
      assert.deepEqual(Object.keys(slots), eng ? ['L', 'R', 'G'] : ['E', 'M', 'H'], at);
      if (eng) { for (const [x, l] of Object.entries(slots)) assert.deepEqual([...new Set(l.map(skill))], [x], `${at}: listening, reading, language`); assert.ok(slots.R.length > 3 && slots.G.length > 5, `${at}: other questions when the quiz is taken again`); }
      else assert.ok(slots.E.length > 4 && slots.M.length + slots.H.length > 0, `${at}: other questions when the quiz is taken again (${slots.E.length}, ${slots.M.length}, ${slots.H.length})`);
      for (const q of new Set(Object.values(slots).flat())) {
        const w = `${at} ${q.id}`;
        assert.ok(!['say', 'explain', 'para', 'repeat', 'steps', 'sim'].includes(q.type) && !q.teacher && !q.audio, w);
        if (q.options) assert.ok(q.options.length > 1 && (q.type !== 'mcq' || q.options.filter(o => o.ok).length === 1), `${w}: a choice with one right answer`);
        if (q.listen) { assert.match(q.listen.audio, /^media\//, `${w}: a recording without an account`); assert.ok(fs.statSync(new URL('../web/' + q.listen.audio, import.meta.url)).size > 4000, w); }
        assert.doesNotMatch(SC.quizAsk(q).replace(/“[^”]*”/g, ''), /\bthe (lesson|video)\b|^(Listen|Read|Look)\b[^.?!]*\bagain\b|^\* Advanced/i, `${w}: nothing that was shown before`);
        if (/\bparagraph \d/i.test([q.prompt, q.hint, ...(q.options || []).map(o => o.t)].join())) assert.ok((q.ctx || '').length > 199, `${w}: the text it speaks of`);
        if (/\bparagraph \d/i.test([q.prompt, ...(q.options || []).map(o => o.t)].join()) && /e\d\d$/.test(q.id)) assert.match(q.ctx, /\n1\. .*\n2\. /, `${w}: the paragraphs have their numbers`);
        if (eng) assert.equal(q.type, 'mcq', w);
        if (q.type === 'mcq') q.options.forEach((o, i) => assert.equal(G.grade(q, i).ok, !!o.ok, w));
        else if (right(q) !== undefined) assert.ok(G.grade(q, right(q)).ok, `${w}: its own answer`);
      }
    }
  }
});
test('PLACE-SKILL-01: a question about a text that is not there is neither reading nor language', () => {
  for (const k of [21, 22, 23, 24, 25, 26, 27, 28]) for (const p of packs(k)) for (const q of SC.quizSlots(p, true).G) assert.doesNotMatch(q.skill, /^(Reading|Reasoning|Inference|Listening)/, `${k} ${q.id}`);
});
test('PLACE-LEVEL-01: every unit gives an easy question and, where it has one, a medium one (else a hard one); the easy ones alone do not open the next Stage, whatever is lost on the way', async () => {
  const back = (D, P, lost) => { const R = SC.quizResult(D.map((r, i) => ({ n: r.u + 1, t: '', k: r.k, e: r.e, s: lvl(P[r.u], r.q) === 'E' ? 'right' : lost(i) ? 'lost' : 'wrong' }))); return !R.enough || quizSays(R).kind === 'back'; };
  for (const k of COURSES.filter(k => k < 20)) {
    const P = packs(k), n = P.length, set = new Set(), has = P.map(p => { const real = Object.values(SC.quizSlots(p, false)).flat().map(q => lvl(p, q)); return real.includes('M') ? 'M' : real.includes('H') ? 'H' : 'E'; }), old = [];
    for (let i = 0; i < 40; i++) {
      const D = await SC.quizDraw(P, false, shuffled, undefined, i % 4 ? old : []), c = { E: 0, M: 0, H: 0 }, w = r => `${k} ${r.q.id}, quiz ${i % 4 + 1}, place ${r.k}`; if (!(i % 4)) old.length = 0; old.push(...D.map(r => r.q.id));   // four quizzes in a row, each asking others
      D.forEach(r => { const l = lvl(P[r.u], r.q); c[r.k]++; assert.equal(r.e, l === 'E', w(r)); if (r.k === 'E') assert.equal(l, 'E', w(r)); if (r.k === 'M' && !(i % 4) && D.find(x => x.u === r.u && x.k === 'M') === r) assert.equal(l, has[r.u], w(r)); }); set.add(JSON.stringify(c));
      assert.ok(c.H === Math.round(n / 4) && c.M >= n && c.E >= n && (i % 4 || D.filter(r => r.e).length * 2 < D.length), `${k}: ${JSON.stringify(c)}, easy: ${D.filter(r => r.e).length}`); assert.ok(P.every((p, u) => D.filter(r => r.u === u).length > 1), `${k}: a unit is judged by two questions or more`);
      assert.ok(back(D, P, () => false) && back(D, P, j => j % 2) && back(D, P, j => j % 5), `${k}: easy questions alone`);
    }
    assert.equal(set.size, 1, `${k}: ${[...set]}`);
  }
  const R = right => { const r = SC.quizResult(Array.from({ length: 36 }, (_, i) => ({ n: i % 16 + 1, t: '', k: i < 16 ? 'E' : 'M', e: i < 16, s: i < 16 + right ? 'right' : 'wrong' }))); return [r.pct, quizSays(r).kind]; };
  assert.deepEqual([R(2), R(4), R(5), R(20)], [[50, 'back'], [56, 'back'], [58, 'gaps'], [100, 'ready']], 'fewer than a quarter of the harder questions right is what guessing gives');
});
test('PLACE-TWICE-01: a draw asks nothing twice, also not the same words with the same answer from another lesson, and takes different lessons where the unit has them', async () => {
  for (const k of COURSES) { const P = packs(k), eng = k > 20;
    for (let i = 0; i < 25; i++) { const D = await SC.quizDraw(P, eng, shuffled), said = D.map(r => SC.quizKey(r.q)[0]); assert.equal(new Set(said).size, D.length, `${k}: ${said.filter((x, j) => said.indexOf(x) !== j)}`); if (eng) assert.equal(D.length, 27);
      P.forEach((p, u) => { const at = q => p.sections.findIndex(s => PL.POOLS.some(p => (s[p] || []).some(x => x.id === q.id))), S = D.filter(r => r.u === u).map(r => at(r.q)); if (p.sections.length > 1) assert.ok(new Set(S).size > 1, `${k} unit ${u + 1}: ${S}`); }); } }
  const same = (a, b, f) => { const q = id => J(f).sections.flatMap(s => s.req).find(x => x.id === id); assert.equal(SC.quizKey(q(a))[0], SC.quizKey(q(b))[0], `${a} ${b}`); };
  same('m3u03s1r02', 'm3u03s2r02', 'stage13-unit03.json'); same('m5u06s1r02', 'm5u06s2r04', 'stage15-unit06.json');
});
// the owner, 31 Dec 2026: the questions of the entry quiz must not come again and again
const task = q => `${q.prompt} ${(q.tap || {}).show || ''}`.toLowerCase().replace(/^\* advanced\.\s*/, '').replace(/\d[\d\s,.]*/g, '#').replace(/[^a-z#+×÷=<>%√°/−-]+/g, ' ').trim();   // what is to be done, without the figures
// the pictures a learner sees: the figure (not its source, nor the name of a scene, which stands nowhere), the drawing beside the question, on a card the picture to tap
const shown = q => { const f = { ...q.fig }; ['src', 'alt', ...(f.kind === 'scene' ? ['t'] : [])].forEach(x => delete f[x]); return [f.kind && JSON.stringify(f), q.pic, (((q.tap && q.options.find(o => o.ok)) || {}).e || '').replace(/^@sym.*/, '')].filter(Boolean); };
test('PLACE-MOULD-01, PLACE-PIC-01: a quiz does not ask the same task again with other figures, shows no picture twice, and seldom begins two tasks with the same words', async () => {
  for (const k of COURSES) { const P = packs(k), eng = k > 20; let words = 0;
    for (let i = 0; i < 25; i++) { const D = await SC.quizDraw(P, eng, shuffled), F = D.flatMap(r => shown(r.q)); assert.deepEqual(F.filter((x, j) => F.indexOf(x) !== j), [], `${k}: one picture twice`); const L = D.filter(r => !r.q.listen && (r.q.ctx || '').length < 200).map(r => task(r.q)), W = L.map(t => t.replace(/[^a-z]+/g, ' ').trim());
      assert.deepEqual(L.filter((x, j) => L.indexOf(x) !== j), [], `${k}`); words += W.filter((x, j) => W.indexOf(x) !== j).length; }
    assert.ok(words / 25 < 1, `${k}: the same words ${words / 25} times a quiz`); }
});
test('PLACE-AGAIN-01: a quiz taken again asks other questions; only a place with none left takes one back, the one asked longest ago first', async () => {
  for (const k of COURSES) { const P = packs(k), eng = k > 20, old = [], met = new Set();
    for (let t = 0; t < 3; t++) { const D = await SC.quizDraw(P, eng, shuffled, undefined, old); for (const { q } of D) { const w = SC.quizKey(q)[0]; assert.ok(!met.has(w), `${k}, quiz ${t + 1}: ${q.id} again`); met.add(w); old.push(q.id); } } }
  const P = packs(28).slice(0, 1), L = shuffled(SC.quizSlots(P[0], true).L), D = await SC.quizDraw(P, true, shuffled, undefined, L.map(q => q.id)); assert.equal(D[0].q.id, L[0].id);
});
test('PLACE-POOL-01, PLACE-RETAKE-LEVEL-01: the quiz draws from every pool of Practice, and with ten quizzes in a row the hard places of Stages 7 and 8 still get new hard questions', async () => {
  for (const k of COURSES.filter(k => k < 20)) for (const p of packs(k)) { const S = SC.quizSlots(p, false), has = new Set(Object.values(S).flat().map(q => q.id));   // a number to type in with no unit to choose is always fit for the quiz
    for (const s of p.sections) for (const o of PL.POOLS) for (const q of s[o] || []) if (q.type === 'num' && !q.audio && !q.teacher && !q.ctx && !/lesson|video/i.test(q.prompt) && lvl(p, q) !== 'C') assert.ok(has.has(q.id), `${k} ${o} ${q.id}`); }
  for (const k of [7, 8, 17, 18]) { const P = packs(k), n = P.length; for (let i = 0; i < 6; i++) { const old = []; for (let t = 1; t < 11; t++) { const D = await SC.quizDraw(P, false, shuffled, undefined, old), c = { E: 0, M: 0, H: 0 }; for (const r of D) { c[lvl(P[r.u], r.q)]++; old.push(r.q.id); } assert.ok(c.H >= Math.round(n / 4) && c.E * 2 < D.length, `${k}, quiz ${t}: ${JSON.stringify(c)}`); } assert.equal(new Set(old).size, old.length, `${k}: a question again`); } }
});
test('PLACE-SOUND-01: a recording that is gone gives its place to another one; none left, its place stays and counts as lost', async () => {
  const P = packs(28), gone = new Set(), tried = new Set(); let D = await SC.quizDraw(P, true, shuffled, async q => { const u = q.id.slice(0, 5); if (!q.listen || tried.has(u)) return true; tried.add(u); gone.add(q.id); return false; });   // in every unit the first one is gone
  assert.ok(gone.size === 9 && D.length === 27 && D.every(r => r.q && !gone.has(r.q.id)));
  D = await SC.quizDraw(P, true, shuffled, async q => !q.listen); assert.deepEqual(['L', 'R', 'G'].map(x => D.filter(r => r.k === x && r.q).length), [0, 9, 9]);
  const R = SC.quizResult(D.map(r => ({ n: r.u + 1, t: '', k: r.k, s: r.q ? 'right' : 'lost' }))); assert.deepEqual([R.pct, R.enough, R.lost, R.skills.filter(s => s.off).map(s => s.k)], [100, true, 9, ['L']]); assert.equal(quizSays(R).kind, 'part');
});
test('PLACE-MARK-01: only a wrong or an open answer counts against a learner, never what the quiz could not show or mark', () => {
  const rows = (...units) => units.flatMap((s, i) => [...s].map(c => ({ n: i + 1, t: 'Unit', s: { r: 'right', w: 'wrong', b: 'blank', x: 'lost' }[c] })));
  const R = (...u) => { const r = SC.quizResult(rows(...u)); return [r.pct, r.enough, r.units.map(x => `${x.n}:${x.right}/${x.total}=${x.pct}`).join(' '), r.blank, r.lost, r.unsure.map(x => x.n)]; };
  assert.deepEqual(R('rrw', 'www'), [33, true, '1:2/3=67 2:0/3=0', 0, 0, []]);
  assert.deepEqual(R('rrx', 'rww'), [60, true, '1:2/2=100 2:1/3=33', 0, 1, []], 'a recording that did not start is neither right nor wrong');
  assert.deepEqual(R('rxx', 'rrr'), [100, true, '2:3/3=100', 0, 2, [1]], 'one question says nothing about a unit');
  assert.deepEqual(R('bbb', 'rbb'), [17, false, '1:0/3=0 2:1/3=33', 5, 0, []], 'one answer in six is no result');
  assert.deepEqual(R('rrr', 'bbb'), [50, true, '1:3/3=100 2:0/3=0', 3, 0, []], 'half of the questions answered');
  assert.deepEqual(R('xxx', 'xxx'), [0, false, '', 0, 6, [1, 2]]);
  assert.deepEqual([R('rx', 'rx')[1], R('rr', 'rx', 'rx')[1], R('rr', 'rx')[1], R('rr', 'rr', 'rx', 'xx')[1]], [false, false, true, true], 'half of the units have to be judged, too (PLACE-COVER-01)');
  assert.deepEqual(R('rrrww'), [60, true, '1:3/5=60', 0, 0, []], '60 % is secure');
  const says = (L, R, G) => quizSays(SC.quizResult([...L].flatMap((_, i) => ['L', 'R', 'G'].map((k, j) => ({ n: i + 1, t: 'Unit', k, s: { r: 'right', w: 'wrong', b: 'blank', x: 'lost' }[[L, R, G][j][i]] })))));
  const all = 'rrrrrrrrr', none = 'wwwwwwwww', K = (...x) => { const y = says(...x); return [y.kind, y.low.map(s => s.k).join(''), y.off.map(s => s.k).join('')]; };
  assert.deepEqual([K(all, all, all), K('rrwwwwwww', all, all), K('xxxxxxxxx', all, all), K('xxxxxrrrr', all, all), K('xxxxrrrrr', all, all), K('xxxxxxxxx', none, 'rrrrwwwww'), K('bbbbbbbbb', all, all)],
    [['ready', '', ''], ['more', 'L', ''], ['part', '', 'L'], ['part', '', 'L'], ['ready', '', ''], ['back', 'RG', 'L'], ['more', 'L', '']], 'a skill that nobody could check is no reason to call a learner ready; one that went wrong is named (PLACE-SKILL-02)');
  assert.equal(quizSays(SC.quizResult(rows('rw', 'rw', 'rw', 'rr'))).kind, 'gaps', 'most units open: the next Stage is not simply recommended');
  const half = n => SC.quizResult(rows(...Array.from({ length: 9 }, (_, i) => [0, 1, 2].map(j => (i * 3 + j < n ? 'r' : 'w')).join('')))).pct;
  assert.deepEqual([half(13), half(14)], [48, 52], 'the two sides of 50 %');
});
