/* Typed answers that hang on one letter (tank A, group O, point B): another letter must never pass as a slip of the pen (LETTER-LABEL-01, 24 Dec 2026).
   node tests/stop_answers.mjs    1) the two pause questions Codex reported  2) every typed question of every course */
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module'; import { fileURLToPath } from 'node:url';
const ROOT = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'), G = createRequire(import.meta.url)(path.join(ROOT, 'shared/grade-core.js')), dir = path.join(ROOT, 'web/content');
const units = fs.readdirSync(dir).filter(f => /^stage\d+-unit\d+\.json$/.test(f)).map(f => [f, JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'))]);
const qs = units.flatMap(([f, d]) => d.sections.flatMap(s => [...(s.stops || []).map(x => x.q), ...['req', 'prac', 'adv', 'more', 'ext'].flatMap(k => s[k] || [])].map(q => [f, s.id, q]))), find = id => qs.find(x => x[2].id === id)[2];
let bad = 0, n = 0; const want = (id, right, list) => list.forEach(t => { n++; const g = G.grade(find(id), t); if (g.ok !== right) { bad++; console.log('FAIL', id, JSON.stringify(t), right ? 'should be right' : 'should be wrong'); } });
want('s8u02v3k7q', true, ['O negative', 'o negative', 'O negative.', 'O neg', 'O-', 'O−', 'type O negative', 'O negative blood']);
want('s8u02v3k7q', false, ['A negative', 'B negative', 'AB negative', 'A neg', 'B neg', 'AB neg', 'type A negative', 'type AB negative', 'A negative blood', 'B negative blood', 'AB negative blood', 'A-', 'B-', 'AB-', 'O+', 'O positive', 'O', '0', '0 negative', 'negative', 'AB positive', 'AB+', 'O negative or A negative', '']);
want('s8u09v2k1q', true, ['A', 'a', 'A.', 'Tank A', 'tank a', 'Tank A.', 'the tank A', 'Tank A because it is deeper', 'Tank A, because it is deeper.', 'A because the water is deeper', 'Tank A has the greater pressure', 'Tank A has greater water pressure at the bottom.', 'Tank A since its water is 2 m deep']);
want('s8u09v2k1q', false, ['B', 'Tank B', 'Tank C', 'Tank Z', 'Tank 1', 'Tank 2', 'A or B', 'A and B', 'Tank A or Tank B', 'Tank A and Tank B', 'both', 'tank', 'A B', 'Tank B because it is wider', 'B because A is narrow', 'a tank', '']);
want('m6u17s2n02', true, ['B', 'b', 'point B', 'Point B.', 'B (-2, -2)', 'B (−2, −2)']); want('m6u17s2n02', false, ['A', 'C', 'point A', 'point C', 'A (-2, 2)']);
const g = G.grade(find('s8u09v2k1q'), 'Tank B'); n++; if (!/Width does not matter/.test(g.fb.join(' '))) { bad++; console.log('FAIL tank B gets no reason', g.fb); }
// everywhere: the label of an accepted answer ("tank A", "O negative"), changed to another letter that the question does not accept
const LABEL = /^((?:the )?(?:[a-z]{3,}s? )?)([A-Z])( (?:negative|positive|neg|pos)(?: blood)?)?$/; let m = 0;
for (const [f, sec, q] of qs) if (q.type === 'short') for (const a of q.accept || []) { const p = String(a).match(LABEL); if (!p || p[2] === 'I') continue;
  for (const c of 'ABCDOX') { const v = p[1] + c + (p[3] || ''); if (c === p[2] || q.accept.some(x => x.toLowerCase() === v.toLowerCase())) continue; m++; if (G.grade(q, v).ok) { bad++; console.log(`FAIL ${f.slice(0, -5)} ${sec} ${q.id}: "${v}" passes for "${a}"`); } } }
console.log(`${bad ? bad + ' FAILED' : 'all passed'}: ${n} answers to three questions, ${m} other letters in ${qs.filter(x => x[2].type === 'short').length} typed questions`); process.exit(bad ? 1 : 0);
