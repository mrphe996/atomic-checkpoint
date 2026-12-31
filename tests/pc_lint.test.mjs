// node tests/pc_lint.test.mjs: the cheap checks catch the Stage 8 mistakes they were written for
import assert from 'node:assert/strict';
import { patternBugs, contextPairs, articleBug, numFormBug } from '../tools/pc_lint.mjs';
// a number answer must score as a sentence and after its working (mat6-b-p1 10b rejected "It is 3.", 22 Dec). Beside a pattern the marker reads both by itself since 31 Dec 2026 (PAPER-PLAIN-01); a plain number alone still needs one
assert.ok(numFormBug({ type: 'short', qn: 10, accept: ['3'] }) && !numFormBug({ type: 'short', qn: 10, accept: ['3', '/^\\W*(change )?3(?![\\d.])/i'] }));
assert.ok(!numFormBug({ type: 'short', qn: 10, accept: ['3', '/(?<![\\d.])3(?!\\.?\\d)/'] }) && !numFormBug({ type: 'short', qn: 1, accept: ['Mars'] }) && !numFormBug({ type: 'explain', qn: 1 }));
// a plain answer that starts with the label A loses it in the marker (sci7-e-p2 Q, 22 Dec): "D and E" scored for "A, D and E"
assert.ok(articleBug('A, D and E') && articleBug('A and C') && articleBug('A B'));
assert.ok(!articleBug('a cat') && !articleBug('the Sun') && !articleBug('an acid') && !articleBug('B, D and E'));
// a "[^.]" span that the model's own 1.5 cuts in two (sci8-h-p1 9b, 18 Dec 2026)
assert.equal(patternBugs('both[^.]{0,20}deep', 'both are 1.5 m deep').length, 1);
assert.equal(patternBugs('both(?:[^.]|\\.\\d){0,20}deep', 'both are 1.5 m deep').length, 0);
// blocking every "is right" also blocks the balanced answer (sci8-j-p1 2a)
assert.equal(patternBugs('^(?![\\s\\S]*\\b(he|she) is right\\b)[\\s\\S]*\\bsteel\\b', 'Use steel because it is strong').length, 1);
assert.equal(patternBugs('^(?![\\s\\S]*\\b(he|she) is right\\b(?! that|,? but))[\\s\\S]*\\bsteel\\b', 'Use steel because it is strong').length, 0);
// "He is right, but <model>" is balanced too (sci7 final QA, 19 Dec)
assert.equal(patternBugs('^(?![\\s\\S]*\\b(he|she) is right\\b(?! that))[\\s\\S]*\\bsteel\\b', 'Use steel because it is strong').length, 1);
// two papers using the same setting (sci8-c-p1 Q9 Pinatubo / h-p2 Q4 Tambora)
const P = (id, t) => ({ id, qs: [{ qn: 1, text: t }] });
const pairs = contextPairs([P('x-a', 'A volcano eruption threw sulfur haze into the stratosphere and cooled summers'), P('x-b', 'After the eruption the sulfur haze in the stratosphere cooled the planet'), P('x-c', 'A cyclist rides up a hill at steady speed'), P('x-d', 'A kettle boils water in the kitchen')]);
assert.ok(pairs.some(p => p.a === 'x-a Q1' && p.b === 'x-b Q1'));
assert.ok(!pairs.some(p => [p.a, p.b].includes('x-c Q1')));
// a guard that names the learner must still let "<Name> is right, but …" through (sci9-b QA, 19 Dec)
assert.equal(patternBugs('^(?!\\s*(yes|ravi is right)\\b)(?![\\s\\S]*\\b(ravi|he) (is|was) right(?! that|,? but))[\\s\\S]*\\bsteel\\b', 'Use steel because it is strong').length, 1);
assert.equal(patternBugs('^(?!\\s*(yes|ravi is right(?! that|,? but))\\b)(?![\\s\\S]*\\b(ravi|he) (is|was) right(?! that|,? but))[\\s\\S]*\\bsteel\\b', 'Use steel because it is strong').length, 0);
// a leading lookahead without ^ only sees the text after the match (sci9-e-p2 16a, 19 Dec)
assert.equal(patternBugs('(?=[\\s\\S]*mendel)(chromosomes?[^.]{0,60}pairs?)', '').filter(b => b.startsWith('ANCHOR')).length, 1);
assert.equal(patternBugs('^(?=[\\s\\S]*mendel)[\\s\\S]*(chromosomes?[^.]{0,60}pairs?)', '').filter(b => b.startsWith('ANCHOR')).length, 0);
assert.equal(patternBugs('(?=[\\s\\S]*coal)[\\s\\S]*(warm)', '').filter(b => b.startsWith('ANCHOR')).length, 0);
assert.equal(patternBugs('/(?=[\\s\\S]*\\ba1\\b)(?=[\\s\\S]*\\ba5\\b)/', '').filter(b => b.startsWith('ANCHOR')).length, 0);
assert.equal(patternBugs('/(sa|as)\u0008\\s*=/i', '').filter(b => b.includes('control character')).length, 1);
assert.equal(patternBugs('/smoke[^.]{0,60}(can ?n.?t|cannot) be made/i', '').filter(b => b.startsWith('CANT')).length, 1);   // MARKING-022: no second n in can't
assert.equal(patternBugs('/smoke[^.]{0,60}(can.?t|cannot) be made/i', '').filter(b => b.startsWith('CANT')).length, 0);   // MARKING-018: backspace from a non-raw Python "\b"
assert.equal(patternBugs('/3 ?mg ?\\+ ?n[2₂] ?→ ?mg[3₃] ?n[2₂]\\b/i', '').filter(b => b.includes('subscript')).length, 1);   // MARKING-010
assert.equal(patternBugs('/3 ?mg ?\\+ ?n[2₂] ?→ ?mg[3₃] ?n[2₂](?!\\w)/i', '').filter(b => b.includes('subscript')).length, 0);
assert.equal(patternBugs('/(?<![\\d.])40\\s*(π|pi)\\b/i', '').filter(b => b.includes('subscript')).length, 1);   // MARKING-017
assert.equal(patternBugs('/(?<![\\d.])40\\s*(π|pi\\b)/i', '').filter(b => b.includes('subscript')).length, 0);
// two-variable inequality regions are IGCSE, not Stage 9 (mat9-f-p2 Q17 / family A-S39, 19 Dec)
{ const { readFileSync } = await import('node:fs'); const lim = JSON.parse(readFileSync(new URL('../docs/camday-knowledge/standards/stage-limits.json', import.meta.url))).mat['9'];
  const hit = t => lim.some(([re]) => new RegExp(re, 'i').test(t));
  assert.ok(hit('Write the two inequalities: y < x + 1 and x + y > 7')); assert.ok(hit('Shade the region where both are true'));
  assert.ok(!hit('Solve 10 − 3x > −2 and show it on a number line')); assert.ok(!hit('The stream is y = x + 1 and the path is x + y = 7')); }
// taking without replacement (dependent events) is IGCSE, not Stage 9 9Sp.02 (mat9-g-p1 Q8 / mat9-i-p2 Q11, 19 Dec, ACADEMIC-MAT9FG-01)
{ const { readFileSync } = await import('node:fs'); const lim = JSON.parse(readFileSync(new URL('../docs/camday-knowledge/standards/stage-limits.json', import.meta.url))).mat['9'];
  const hit = t => lim.some(([re]) => new RegExp(re, 'i').test(t));
  assert.ok(hit('Two cards are taken at random. The first card is not put back before the second is taken.'));
  assert.ok(hit('Kim takes a sweet at random and eats it. Then she takes a second sweet.')); assert.ok(hit('Two beads are drawn without replacement.'));
  assert.ok(!hit('Kim takes a sweet, writes down its flavour and puts it back in the bag.')); assert.ok(!hit('A player takes a counter, looks at it and puts it back.'));
  assert.ok(!hit('The first token is put back, so the same letter can come up twice.')); }
// a [^.]{n} span next to a decimal anchor breaks on another decimal in the answer: "add to 0.42 A but A1 reads 0.36" (sci9-g-p1 3a, MARKING-011)
assert.equal(patternBugs('(add|sum)[^.]{0,80}(a1|0?\\.36)', 'They add up to the main current.').filter(b => b.includes('next to a decimal')).length, 1);
assert.equal(patternBugs('(add|sum)(?:[^.]|\\.\\d){0,80}(a1|0?\\.36)', 'They add up to the main current.').filter(b => b.includes('next to a decimal')).length, 0);
assert.equal(patternBugs('(roots?)[^.]{0,40}(water)', 'Roots take in water.').filter(b => b.includes('next to a decimal')).length, 0);
// a first-word guard blocks a right answer that starts by ruling the word out: "Plastic melts at 110 °C, so steel" (sci9-g-p2 2a/4a, MARKING-012)
assert.equal(patternBugs('^(?!\\W*(the )?(plastic|silver)\\b)[\\s\\S]*steel', 'Use steel because it stays cool').filter(b => b.includes('starts with')).length, 1);
assert.equal(patternBugs('^(?!\\W*(the )?(plastic|silver)\\W*(because|so|\\.|,|$))[\\s\\S]*steel', 'Use steel because it stays cool').filter(b => b.includes('starts with')).length, 0);
assert.equal(patternBugs('^(?!\\W*(yes|true)\\b)[\\s\\S]*steel', 'Use steel because it stays cool').filter(b => b.includes('starts with')).length, 0);
assert.equal(patternBugs('/^\\W*(call )?b\\b(?!\\s*(or|and)\\b)/i', 'B').filter(b => b.includes('starts with')).length, 0);   // a lookahead after the anchor is not a first-word guard
// Stage 6 Maths limits must not flag what Stage 6 teaches: scatter graphs (6Ss.02), mutually exclusive (6Sp.02), HCF and LCM by name (Camday Stage 6 lessons); 22 Dec
{ const { readFileSync } = await import('node:fs'); const lim = JSON.parse(readFileSync(new URL('../docs/camday-knowledge/standards/stage-limits.json', import.meta.url))).mat['6'];
  const hit = t => lim.some(([re]) => new RegExp(re, 'i').test(t));
  assert.ok(!hit('The scatter graph shows two events that are mutually exclusive. Find the highest common factor and the lowest common multiple.'));
  assert.ok(hit('Describe the correlation.') && hit('Work out the percentage increase.') && hit('Find the nth term.')); }
console.log('pc_lint tests passed');
