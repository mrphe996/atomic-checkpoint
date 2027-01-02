// What a question of Maths takes for granted stands in it (Codex, 2 Jan 2027: M8-UT-PROB-ASSUMPTIONS-01, M7-UT-TERM-08, M9-UT-DISTRACTOR-01, M9-UT-FIG-SCALE-01): a fair coin, one ticket drawn at random, a ratio with two different parts,
// no two options of one value where the value is asked for, equal boxes for unequal lengths only with the words "not drawn to scale". Who was asked in a survey, and how, is for a reader to see.
import fs from 'node:fs'; import assert from 'node:assert/strict';
const DIR = new URL('../web/content/', import.meta.url).pathname;
const val = t => { const s = String(t).replace(/(\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)/g, '($1/$2)').replace(/−/g, '-').replace(/×/g, '*').replace(/÷/g, '/'); if (!/^[\d.+\-*/() ]+$/.test(s) || !/\d/.test(s)) return null; try { const v = Function(`return ${s}`)(); return Number.isFinite(v) ? v : null; } catch { return null; } };
const size = b => (Array.isArray(b) ? b.slice(2, 4) : [b.w, b.h]).join(' × ');
// the value of a label on a number line in its smallest unit: "2 hours", "3 3/4 minutes", "20 000 cm"; null when it is no number, and the kind of its unit
const UNIT = { second: ['time', 1], minute: ['time', 60], hour: ['time', 3600], cm: ['length', 1], m: ['length', 100], km: ['length', 1e5] };
const label = t => { const m = /^[$£€]?(\d[\d ,]*(?:\.\d+)?)\s*(.*)$/.exec(String(t).replace(/\u00a0|\u202f/g, ' ').replace(/(?:(\d+) )?(\d+)\/(\d+)/, (_, a, b, c) => +(a || 0) + b / c)); if (!m) return null; const u = UNIT[m[2].replace(/s$/, '')] || [m[2], 1]; return [m[1].replace(/[ ,]/g, '') * u[1], u[0]]; };
const offScale = l => { const p = l.map(([x, t]) => [x, label(t)]).filter(([x, v]) => x && v), kinds = new Set(p.map(([, v]) => v[1]).filter(Boolean)), k = p.map(([x, v]) => v[0] / x), o = l.find(([x, t]) => !x && label(t) && label(t)[0]); return !o && kinds.size < 2 && p.length > 1 && Math.max(...k) / Math.min(...k) > 1.03; };
const RULES = {
  'a coin or a dice is fair': (q, t) => /\b(?:coin|dice|die)\b/i.test(t) && /\bcloser to (?:0\.5|the expected)|\b(?:flips|tosses|rolls) (?:it )?again\b[^?]*\bchance\b/i.test(t) && !/\bfair\b/i.test(t),
  'one ticket is drawn at random': (q, t) => /\braffle\b/i.test(t) && /\bprobability\b/i.test(t) && !/\bdrawn at random\b/i.test(t),
  'a ratio to share has two different parts': (q, t) => /\b(?:shared?|sharing|divided?|split)\b[^?]*\bratio\b|\bratio\b[^?]*\b(?:shared?|sharing|divided?|split)\b/i.test(t) && !/\bbecomes\b/.test(t) && /(?<!: )\b(\d+) : \1\b(?! :)/.test(t),
  'an integer is called one': (q, t) => /\bwhole number\b[^.?!]{0,40}\bnegative\b/i.test(t),
  'two options have one value': q => q.type === 'mcq' && /\b(?:equal to|same as|same answer as|same value as)\b/i.test(q.prompt) && !/\bNOT\b/i.test(q.prompt) && (V => V.some((v, i) => v != null && V.findIndex(w => w != null && Math.abs(w - v) < 1e-9) < i))((q.options || []).map(o => val(o.t))),
  'equal boxes, unequal lengths': q => (q.fig || {}).kind === 'scene' && (q.fig.boxes || []).length > 1 && new Set(q.fig.boxes.map(size)).size === 1 && (q.fig.text || []).some(x => /\bside of each\b/.test(x[0]) && !/not drawn to scale/.test(x[0])),
  // (M9-UT-NONCHOICE-DIAG-01, M9-UT-NONCHOICE-CLARITY-01, M9-UT-METHOD-01)
  'the base of a power of zero is not zero': (q, t) => [...t.matchAll(/\b([a-z])⁰/g)].some(([, b]) => { const v = new RegExp(`\\b${b} = ([−-]?\\d+(?:\\.\\d+)?)`).exec(t); return v ? +v[1].replace('−', '-') === 0 : !new RegExp(`\\b${b} (?:is not|≠) (?:0|zero)\\b|\\bnon-?zero\\b`).test(t); }),
  'a bar for a percentage has its length': q => (q.fig || {}).kind === 'bars' && q.fig.rows.some(r => r.segs.some((s, i) => { const m = /^\+(\d+)%$|^(\d+)% more$/.exec(s.t || ''); return m && i && !/%/.test(r.segs[i - 1].t || '') && r.segs[i - 1].t && Math.abs(s.w / r.segs[i - 1].w - (m[1] || m[2]) / 100) > .012; })),
  'consecutive numbers are not drawn equal': (q, t) => (q.fig || {}).kind === 'bars' && /\bconsecutive\b/.test(t) && q.fig.rows.some(r => r.segs.length > 2 && new Set(r.segs.map(s => s.w)).size === 1),
  'a number line keeps its scale or says that it does not': q => (q.fig || {}).kind === 'dnl' && !/not drawn to scale/.test(q.fig.note || '') && [q.fig.top, q.fig.bot].some(offScale),
  'a test asks only for what it marks': (q, t) => !!q.sec && /^(?:num|table)$/.test(q.type) && /\b(?:form|write|set up)(?: down)?(?: and solve)?(?: an?| the| two| a pair of)?(?: [a-z]+){0,2} (?:equations?|inequalit(?:y|ies))\b/i.test(t),
};
const broken = q => { const t = [q.ctx, q.prompt].filter(Boolean).join(' '); return Object.keys(RULES).filter(k => RULES[k](q, t)); };
const mcq = (prompt, ...o) => ({ type: 'mcq', prompt, options: o.map(t => ({ t })) });
for (const [q, want] of [[mcq('Jo tosses a coin 8 times. Whose result is closer to 0.5?'), 1], [mcq('Jo tosses a fair coin 8 times. Whose result is closer to 0.5?'), 0], [mcq('A raffle has 9 tickets. What is the probability that Jo wins?'), 1], [mcq('$9 is shared in the ratio 3 : 3.'), 1], [mcq('Divide 9 in the ratio 1 : 2 : 2.'), 0], [mcq('The ratio becomes 1 : 1.'), 0],
  [mcq('Which is equal to 8 ÷ 1/4?', '8 × 1/4', '8/4', '8 × 4'), 1], [mcq('Which is equal to 8 ÷ 1/4?', '8 × 1/4', '1/8 × 1/4', '8 × 4'), 0], [mcq('Which is NOT equal to 1/2?', '2/4', '3/6', '3/5'), 0],
  // the four controls of MATHS-TERMS-GUARD-01: a division by a fraction equals its product, 6 ÷ 1/3 is not 6 ÷ 1 ÷ 3, equal parts may be simplified, boxes of two sizes need no note
  [mcq('Which is equal to 1/2 × 6?', '6 ÷ 1/3', '6 × 3', '3'), 1], [mcq('Which is equal to 2?', '6 ÷ 1/3', '2'), 0], [mcq('Write the ratio 4 : 4 in its simplest form.'), 0],
  [{ type: 'num', prompt: 'Which is longer?', fig: { kind: 'scene', boxes: [[0, 0, 50, 50], [90, 0, 70, 70]], text: [['the side of each square', 0, 0]] } }, 0], [{ type: 'num', prompt: 'Which is longer?', fig: { kind: 'scene', boxes: [[0, 0, 50, 50], [90, 0, 50, 50]], text: [['the side of each square', 0, 0]] } }, 1],
  [{ type: 'num', prompt: 'What is x⁰ ?' }, 1], [{ type: 'num', prompt: 'x is not 0. What is x⁰ ?' }, 0], [{ type: 'num', prompt: 'How far in 2 hours?', fig: { kind: 'dnl', top: [[0, '0'], [1, '1 second'], [3, '2 hours']], bot: [[0, '0'], [1, '5 m'], [3, '?']] } }, 1],
  [{ type: 'num', prompt: 'How far in 3 3/4 minutes?', fig: { kind: 'dnl', top: [[0, '0'], [1, '1 minute'], [3.75, '3 3/4 minutes']], bot: [[0, '0'], [1, '1 3/5 km'], [3.75, '?']] } }, 0],
  [{ type: 'num', prompt: 'How far in 2 hours?', fig: { kind: 'dnl', top: [[0, '0'], [1, '30 minutes'], [4, '2 hours']], bot: [[0, '0'], [1, '5 km'], [4, '?']] } }, 0], [{ type: 'num', sec: 'C', prompt: 'Form and solve an equation to find n.' }, 1], [{ type: 'num', sec: 'C', prompt: 'Solve an equation to find n.' }, 0],
  // the four controls of Codex of 2 January, 09:26: the value of the base itself counts, and a number to write into a given equation is no equation to write
  [{ type: 'num', prompt: 'x = −3. What is x⁰ ?' }, 0], [{ type: 'num', prompt: 'x = 0. What is x⁰ ?' }, 1], [{ type: 'num', prompt: 'y = 4. What is x⁰ ?' }, 1], [{ type: 'num', sec: 'C', prompt: 'Write the missing number in the equation.' }, 0],
  [{ type: 'num', prompt: 'Find the price.', fig: { kind: 'bars', rows: [{ segs: [{ t: '$80', w: 100 }, { t: '+15%', w: 21 }] }] } }, 1]]) assert.equal(broken(q).length, want, q.prompt);
let n = 0; const bad = [];
for (const f of fs.readdirSync(DIR).filter(f => /^stage1[1-9]-unit\d+\.json$/.test(f))) { const c = JSON.parse(fs.readFileSync(DIR + f, 'utf8'));
  for (const q of [...Object.values(c.tests || {}).filter(Array.isArray).flat(), ...c.sections.flatMap(s => ['req', 'prac', 'adv', 'ext', 'more'].flatMap(k => s[k] || []))]) { n++; for (const k of broken(q)) bad.push(`${f} ${q.id}: ${k}`); } }
assert.deepEqual(bad, []); assert(n > 15000, 'the questions were not found'); console.log(n, 'questions of Maths, nothing taken for granted that these rules can see');
