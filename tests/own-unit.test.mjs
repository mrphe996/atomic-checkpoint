// A right number with the unit that belongs to it is a right answer (OWN-UNIT-01): the unit the worked solution itself writes behind the answer, "90°", "65%", "43 cm" where the question names no other unit.
// A unit that belongs to something else is still sent back.
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { createRequire } from 'node:module';
const G = createRequire(import.meta.url)('../shared/grade-core.js'), DIR = new URL('../web/content/', import.meta.url), all = new Map();
for (const f of fs.readdirSync(DIR).filter(f => /^stage1?\d-unit\d+\.json$/.test(f))) for (const s of JSON.parse(fs.readFileSync(new URL(f, DIR), 'utf8')).sections) for (const p of ['req', 'prac', 'adv', 'more', 'ext']) for (const q of s[p] || []) all.set(q.id, q);
const ok = (id, v) => { const q = all.get(id); return G.grade(q, q.type === 'num' ? { v, u: (q.units || []).length === 1 ? q.units[0] : '' } : v).ok; };

test('typical answers with their unit', () => {
  for (const [id, ...yes] of [['m8u09s1r01', '43', '43 cm', '43cm'], ['m4u08s3r04', '90', '90°', '90 degrees'], ['m6u06s3r04', '90', '90%', '90 %', '90 percent'], ['m3u05s1r03', '1000', '1000 m'], ['m3u05s3p01', '18', '18 squares'], ['m5u14s2p03', '7', '7 cm', '7 centimetres'], ['p6u01s1p14', '85', '85 bpm', '85 beats per minute', '85 beats/min', 'It is 85 bpm.']]) for (const v of yes) assert.ok(ok(id, v), `${id}: ${v}`);
  for (const [id, ...yes] of [['m7u03s1n08', '5', '5 cups'], ['m7u02s5n07', '6 friends'], ['m7u02s6n07', '8 integers'], ['m7u04s4n18', '4.8 mm', '4.8 mm per day'], ['u6s5a4', '6 atoms', '6 oxygen atoms'], ['m9u11s2n08', '$75', '75 US dollars'], ['s8u12s1n11', '11%', '11 percentage points'], ['s8u08s4r01', '28 N m']]) for (const v of yes) assert.ok(ok(id, v), `${id}: ${v}`);
  for (const [id, ...no] of [['s8u08s4r01', '28 N', '28 J'], ['m7u03s1n08', '5 ml', '5 litres'], ['u6s5a4', '6 molecules'], ['m7u04s4n18', '4.8 days', '4.8 cm'], ['m8u09s1r01', '43 kg', '43 weeks', '44 cm'], ['m4u08s3r04', '90%', '90 cm'], ['m6u06s3r04', '90 cm', '0.9%'], ['m3u05s1r03', '1000 km', '1000 cm'], ['m5u14s2p03', '7 cm²', '7 kg'], ['p6u01s1p14', '86 bpm', '85 cm', '85 minutes', '84, 86 and 85 beats per minute']]) for (const v of no) assert.ok(!ok(id, v), `${id}: ${v}`);
});
test('no question refuses its answer with the unit of its own solution', () => {
  const WORD = /^(?:and|or|to|of|in|at|is|are|the|a|an|on|by|for|from|with|more|less|times|as|has|have|was|were|he|she|it|each|out|than|so|then|that|left|because|but|not|which|if|when|gives?|makes?|goes|into|remainder|r|o|d|full|whole|altogether|per|also|only|exactly|too|both|its|there|this|can|will|must|does|divided|add|take|minus|plus|multiplied|square|cubed?|squared|rounds?|lies|over|under|after|before|between|equals?|check|up|down|you|works?|comes?|itself|remain|divides|smaller|bigger|larger)$/, bad = []; let n = 0;
  for (const q of all.values()) {
    if (q.type !== 'num' || q.unit !== '×' || !q.reason || /\bin (?:cm|mm|km|m|kg|g|mg|ml|litres|hours|minutes|seconds|days|weeks|dollars|cents|euros)\b|\([^)]+\)\s*\?/i.test(q.prompt)) continue; const v = String(q.answer), esc = v.replace('.', '\\.').replace('-', '[−-]');
    const m = [...q.reason.matchAll(new RegExp(`(?:^|[^\\d.,/−-])${esc} ?(°C|°|%|[A-Za-zµ]+[²³]?)(?![\\w²³/°])`, 'g'))].map(x => x[1]).filter(u => !WORD.test(u) && /^(?:°C?|%|cm|mm|km|m|kg|g|mg|ml|mL|L|s|min|h|cm²|m²|mm²|km²|cm³|m³|litres?|hours?|minutes?|seconds?|days?|weeks?|months?|years?|squares|cubes|sides|degrees|dB)$/.test(u)).pop(); if (!m || /\bhow many\b/i.test(q.prompt) && !/^(?:squares|cubes|sides|degrees)$/.test(m)) continue; n++;   // "How many faces measure 2 cm by 5 cm?" counts faces
    if (G.grade(q, { v, u: '×' }).ok && !G.grade(q, { v: `${v} ${m}`, u: '×' }).ok) bad.push(`${q.id} "${v} ${m}": ${q.prompt.slice(-60)}`);
  }
  assert.ok(n > 300, `${n} asked`); assert.deepEqual(bad, []);
});
test('a word of the solution is no unit: "58.04 has 0 tenths", "12 a week"', () => {
  const q = (prompt, answer, reason) => ({ id: 'w', type: 'num', prompt, answer, unit: '×', units: ['×'], bare: true, reason }), is = (x, v) => G.grade(x, { v, u: '×' }).ok;
  const race = q('Four swimmers need 58.4 s, 58.39 s, 58.04 s and 58.415 s. Which time wins?', 58.04, '58.04 has 0 tenths, the others have 3 or 4.'); for (const v of ['58.04', '58.04 s', '58.04 seconds']) assert.ok(is(race, v), v); assert.ok(!is(race, '58.04 m'));
  const rope = q('A climber uses 84 m of rope in 7 weeks, the same every week. How much is that?', 12, '84 ÷ 7 = 12 a week.'); for (const v of ['12', '12 m']) assert.ok(is(rope, v), v);
});

test('the shared files run as strict code in every place, as they do on the server (STRICT-01)', () => {
  const dir = new URL('../shared/', import.meta.url);
  for (const f of fs.readdirSync(dir).filter(f => f.endsWith('.js'))) assert.match(fs.readFileSync(new URL(f, dir), 'utf8'), /function \([A-Z]*\) \{\n\s*'use strict';/, f);
});
