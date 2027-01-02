// What a question of Maths takes for granted stands in it (Codex, 2 Jan 2027: M8-UT-PROB-ASSUMPTIONS-01, M7-UT-TERM-08, M9-UT-DISTRACTOR-01, M9-UT-FIG-SCALE-01): a fair coin, one ticket drawn at random, a ratio with two different parts,
// no two options of one value where the value is asked for, equal boxes for unequal lengths only with the words "not drawn to scale". Who was asked in a survey, and how, is for a reader to see.
import fs from 'node:fs'; import assert from 'node:assert/strict';
const DIR = new URL('../web/content/', import.meta.url).pathname;
const val = t => { const s = String(t).replace(/−/g, '-').replace(/×/g, '*').replace(/÷/g, '/'); if (!/^[\d.+\-*/() ]+$/.test(s) || !/\d/.test(s)) return null; try { const v = Function(`return ${s}`)(); return Number.isFinite(v) ? v : null; } catch { return null; } };
const RULES = {
  'a coin or a dice is fair': (q, t) => /\b(?:coin|dice|die)\b/i.test(t) && /\bcloser to (?:0\.5|the expected)|\b(?:flips|tosses|rolls) (?:it )?again\b[^?]*\bchance\b/i.test(t) && !/\bfair\b/i.test(t),
  'one ticket is drawn at random': (q, t) => /\braffle\b/i.test(t) && /\bprobability\b/i.test(t) && !/\bdrawn at random\b/i.test(t),
  'a ratio to share has two different parts': (q, t) => /\bratio\b/i.test(t) && !/\bbecomes\b/.test(t) && /(?<!: )\b(\d+) : \1\b(?! :)/.test(t),
  'an integer is called one': (q, t) => /\bwhole number\b[^.?!]{0,40}\bnegative\b/i.test(t),
  'two options have one value': q => q.type === 'mcq' && /\b(?:equal to|same as|same answer as|same value as)\b/i.test(q.prompt) && !/\bNOT\b/i.test(q.prompt) && (V => V.some((v, i) => v != null && V.findIndex(w => w != null && Math.abs(w - v) < 1e-9) < i))((q.options || []).map(o => val(o.t))),
  'equal boxes, unequal lengths': q => (q.fig || {}).kind === 'scene' && (q.fig.boxes || []).length > 1 && (q.fig.text || []).some(x => /\bside of each\b/.test(x[0]) && !/not drawn to scale/.test(x[0])),
};
const broken = q => { const t = [q.ctx, q.prompt].filter(Boolean).join(' '); return Object.keys(RULES).filter(k => RULES[k](q, t)); };
const mcq = (prompt, ...o) => ({ type: 'mcq', prompt, options: o.map(t => ({ t })) });
for (const [q, want] of [[mcq('Jo tosses a coin 8 times. Whose result is closer to 0.5?'), 1], [mcq('Jo tosses a fair coin 8 times. Whose result is closer to 0.5?'), 0], [mcq('A raffle has 9 tickets. What is the probability that Jo wins?'), 1], [mcq('$9 is shared in the ratio 3 : 3.'), 1], [mcq('Divide 9 in the ratio 1 : 2 : 2.'), 0], [mcq('The ratio becomes 1 : 1.'), 0],
  [mcq('Which is equal to 8 ÷ 1/4?', '8 × 1/4', '8/4', '8 × 4'), 1], [mcq('Which is equal to 8 ÷ 1/4?', '8 × 1/4', '1/8 × 1/4', '8 × 4'), 0], [mcq('Which is NOT equal to 1/2?', '2/4', '3/6', '3/5'), 0]]) assert.equal(broken(q).length, want, q.prompt);
let n = 0; const bad = [];
for (const f of fs.readdirSync(DIR).filter(f => /^stage1[1-9]-unit\d+\.json$/.test(f))) { const c = JSON.parse(fs.readFileSync(DIR + f, 'utf8'));
  for (const q of [...Object.values(c.tests || {}).filter(Array.isArray).flat(), ...c.sections.flatMap(s => ['req', 'prac', 'adv', 'ext', 'more'].flatMap(k => s[k] || []))]) { n++; for (const k of broken(q)) bad.push(`${f} ${q.id}: ${k}`); } }
assert.deepEqual(bad, []); assert(n > 15000, 'the questions were not found'); console.log(n, 'questions of Maths, nothing taken for granted that these rules can see');
