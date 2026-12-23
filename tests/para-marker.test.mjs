// the marker of writing tasks: short forms count as the long ones, a text about something else gets nothing, and a wrong choice says where to look
import test from 'node:test'; import assert from 'node:assert/strict'; import { createRequire } from 'node:module';
const { grade } = createRequire(import.meta.url)('../shared/grade-core.js');
const q = { type: 'para', sentences: [1, 3], minWords: 3, need: 2, topic: ['\\b(?:town|city)\\b'], rubric: [{ pt: 'says where it is', kw: ['\\bis\\b[^.]*\\bin\\b'] }, { pt: 'is sure', kw: ['\\bmust\\s+have\\s+[a-z]+'] }] };
test('short forms count: It’s = It is, must’ve = must have', () => { assert.ok(grade(q, 'It’s a town in the north. It must’ve been a village.').ok); assert.ok(!grade(q, 'The town and the north. It was a village.').ok); });
test('writing about something else scores nothing', () => { const g = grade(q, 'My cat is in the box. She must have been cold.'); assert.ok(g.off); assert.equal(g.frac, 0); });
test('a placeholder after a wrong choice is replaced by the place to look', () => { const m = { type: 'mcq', ev: 3, options: [{ t: 'a', ok: true }, { t: 'b', ok: false, fb: 'Not quite – work through the method again.' }] }; assert.match(grade(m, 1).fb[0], /paragraph 3/); });
