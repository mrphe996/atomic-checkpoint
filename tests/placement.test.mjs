// The placement quiz of the sign-up (web/app.js, placement): which questions it may ask and what their answers say.
// It asks what its page can show and mark, and tells right, wrong, left open and lost apart (PLACE-ASK-01, PLACE-MARK-01).
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const need = createRequire(import.meta.url), SC = need('../shared/study-core.js'), G = need('../shared/grade-core.js');
const J = f => JSON.parse(fs.readFileSync(new URL('../web/content/' + f, import.meta.url), 'utf8'));
const COURSES = [1, 2, 3, 4, 5, 6, 7, 8].flatMap(n => [n, 10 + n, 20 + n]);   // the Stage before Stages 2 to 9
const units = k => J(`stage${k}.json`).units.filter(u => u.ready), per = U => (U.length <= 9 ? 3 : 2), same = l => l;
const skill = q => (q.listen || (q.tap || {}).part === 'listen' ? 'L' : (q.tap || {}).part === 'read' || (q.ctx || '').length >= 200 ? 'R' : 'G');
const shuffled = l => { l = l.slice(); for (let i = l.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [l[i], l[j]] = [l[j], l[i]]; } return l; };

test('PLACE-ASK-01: every question the quiz can ask has its choice, its recording and its text, and the right answer is marked right', () => {
  for (const k of COURSES) {
    const U = units(k), n = per(U), eng = k > 20;
    for (const u of U) {
      const pack = J(`${u.id}.json`), slots = SC.quizSlots(pack, eng), at = `${k} unit ${u.n}`;
      assert.equal(SC.quizPick(pack, n, eng, same).length, n, at);
      if (eng) { assert.deepEqual(slots.map(l => [...new Set(l.map(skill))].join()), ['L', 'R', 'G'], `${at}: listening, reading, language`); assert.ok(slots[1].length > 3, `${at}: other texts when the quiz is taken again`); }
      for (const q of new Set(slots.flat())) {
        const w = `${at} ${q.id}`;
        assert.ok(!['say', 'explain', 'para', 'repeat'].includes(q.type) && !q.teacher && !q.audio, w);
        if (q.options) assert.ok(q.options.length > 1 && (q.type !== 'mcq' || q.options.filter(o => o.ok).length === 1), `${w}: a choice with one right answer`);
        if (q.listen) { assert.match(q.listen.audio, /^media\//, `${w}: a recording without an account`); assert.ok(fs.statSync(new URL('../web/' + q.listen.audio, import.meta.url)).size > 4000, w); }
        assert.doesNotMatch(SC.quizAsk(q).replace(/“[^”]*”/g, ''), /\bthe (lesson|video)\b|^(Listen|Read)\b[^.?!]*\bagain\b/i, `${w}: nothing that was shown before`);
        if (/\bparagraph \d/i.test([q.prompt, ...(q.options || []).map(o => o.t)].join()) && /e\d\d$/.test(q.id)) assert.match(q.ctx, /\n1\. .*\n2\. /, `${w}: the paragraphs have their numbers`);
        if (eng) assert.equal(q.type, 'mcq', w);
        if (q.type === 'mcq') q.options.forEach((o, i) => assert.equal(G.grade(q, i).ok, !!o.ok, w));
      }
    }
  }
});
test('a draw asks no question twice, and takes different lessons where the unit has them', () => {
  for (const k of COURSES) { const U = units(k), n = per(U); for (const u of U) {
    const pack = J(`${u.id}.json`), used = new Set(), at = q => pack.sections.findIndex(s => [...(s.req || []), ...(s.prac || [])].some(x => x.id === q.id));
    const S = SC.quizPick(pack, n, k > 20, shuffled).map(l => { const q = l.find(x => !used.has(x.id)); used.add(q.id); return at(q); }), can = new Set(SC.quizSlots(pack, k > 20).flat().map(at)).size;
    assert.equal(used.size, n); if (k < 20) assert.equal(new Set(S).size, Math.min(n, can), `${k} unit ${u.n}`); else assert.ok(new Set(S).size > 1, `${k} unit ${u.n}: ${S}`);
  } }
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
  const half = n => SC.quizResult(rows(...Array.from({ length: 9 }, (_, i) => [0, 1, 2].map(j => (i * 3 + j < n ? 'r' : 'w')).join('')))).pct;
  assert.deepEqual([half(13), half(14)], [48, 52], 'the two sides of 50 %');
});
