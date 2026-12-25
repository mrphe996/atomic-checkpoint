// Made-up answer keys. The real keys of the Unit Tests, exams and challenges are private (server/private, git-ignored) and not on every machine, so tests/api.test.mjs did not
// run at all on most of them. Here every public paper gets keys of our own: which answer is right is decided by a question's place, never by its content. The rules of the server
// (unlock, attempts, clock, marks, overrides) can then be tried everywhere. A key file that is there is used as it is.
import fs from 'node:fs';
const word = k => 'point' + 'abcdefghijklmnopqrstuvwxyz'[k % 26], points = n => Array.from({ length: n }, (_, k) => ({ pt: `the text says ${word(k)}`, kw: [word(k)] }));
const said = n => `This made-up answer says ${points(n).map((_, k) => word(k)).join(' and ')}, because the test looks for these words.`;
const KEY = {
  mcq: (q, i) => ({ options: q.options.map((o, k) => ({ ...o, ok: k === i % q.options.length })) }), multi: q => ({ options: q.options.map((o, k) => ({ ...o, ok: k < 2 })) }),
  num: (q, i) => ({ answer: i + 2, tol: 0 }), order: () => ({}), match: q => ({ pairs: q.lefts.map((l, k) => ({ l, r: q.rights[k] })) }),
  grid: q => ({ rows: q.rows.map((r, k) => ({ ...r, a: [k % q.cols.length] })) }), table: q => ({ rows: q.rows.map((r, k) => r.map(c => (c && c.blank ? { ans: k + 2 } : c))) }),
  explain: q => ({ rubric: points(q.pts), need: q.pts, model: said(q.pts) }), para: q => ({ rubric: points(q.pts), model: Array(8).fill(said(q.pts)).join(' ') }),
  short: (q, i) => ({ accept: [word(i)] }), cloze: q => ({ blanks: Array.from({ length: q.n }, (_, k) => [word(k)]) }), expr: () => ({ expr: 'x+2', show: 'x + 2' }),
  graph: q => ({ pts: [[q.x.min, q.y.min], [q.x.max, q.y.max]], ...(q.follow ? { follow: { ...q.follow, options: q.follow.options.map((o, k) => ({ ...o, ok: !k })) } } : {}) }),
  steps: () => ({ answer: 7, tol: 0, methods: [[7], [12, 7]], traps: [{ v: 12, fb: 'That is the first step. Go on.' }], model: ['19 − 7 = 12', '12 − 5 = 7'] }) };
export function standIn(unit) {
  const d = JSON.parse(real(new URL(`../web/content/${unit}.json`, import.meta.url), 'utf8')), P = d.papers || d.tests;
  const papers = Object.fromEntries(Object.entries(P).filter(([, l]) => Array.isArray(l)).map(([k, l]) => [k, l.map((q, i) => { if (!KEY[q.type]) throw new Error(`no made-up key for ${q.type}`); return { reason: `Made-up reason ${i + 1}.`, ...q, ...KEY[q.type](q, i) }; })]));
  return d.final ? { unit, final: true, kind: d.kind, max: d.max, pass: d.pass, level: d.level, minutes: d.minutes, papers } : { unit, pass: d.tests.pass, papers };
}
const real = fs.readFileSync;
fs.readFileSync = (p, ...a) => { const m = /server\/private\/([\w-]+)\.tests\.json$/.exec(String(p)); return m && !fs.existsSync(p) ? JSON.stringify(standIn(m[1])) : real(p, ...a); };
