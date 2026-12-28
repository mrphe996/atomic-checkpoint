// Facts the unit experiments must keep (faults found on 24 Dec 2026, docs/camday-knowledge/experience/mistakes.jsonl EXP-FACTS-01).  node --test tests/exp_facts.test.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { execFileSync } from 'node:child_process';
const WEB = new URL('../web/', import.meta.url), dir = new URL('exp/', WEB);
const SRC = Object.fromEntries(fs.readdirSync(dir).filter(f => /^s\du\d\d\.js$/.test(f)).map(f => [f.slice(0, 5), fs.readFileSync(new URL(f, dir), 'utf8')]));

test('every experiment has its guide clip and poster in the site or in the private list', () => {
  const priv = fs.readFileSync(new URL('../tools/private-files.txt', import.meta.url), 'utf8');
  for (const [k, s] of Object.entries(SRC)) for (const [, p] of s.matchAll(/(?:video|poster): '([^']+)'/g)) assert.ok(fs.existsSync(new URL(p, WEB)) || priv.includes('web/' + p), `${k}: ${p}`);
});
test('the private list names every page of the printed books and notes and every file of the experiments, and nothing else (BOOK-LIST-01)', () => {
  const root = new URL('../', import.meta.url), of = l => l.split('\n').filter(f => /^web\/media\/(books|read|xp)\/.+\.(pdf|webp|jpg|mp4)$/.test(f)).sort();
  assert.deepEqual(of(execFileSync('git', ['ls-files', 'web/media/books', 'web/media/read', 'web/media/xp'], { cwd: root, encoding: 'utf8', maxBuffer: 1 << 24 })), of(fs.readFileSync(new URL('tools/private-files.txt', root), 'utf8')));
});
test('the list of experiments (web/exp.js: home page, unit page, what is still to do) has the names of the experiments themselves (XP-NAME-01)', () => {
  const list = [...fs.readFileSync(new URL('exp.js', WEB), 'utf8').matchAll(/'(stage\d-unit\d\d)': \{ title: '((?:[^'\\]|\\.)*)', file: '(\w+)' \}/g)]; assert.equal(list.length, Object.keys(SRC).length);
  for (const [, id, title, file] of list) { let real; new Function('CamExp', 'window', SRC[file])({ add: (k, d) => { if (k === id) real = d.title; }, kit: new Proxy({}, { get: () => () => ({}) }) }, {}); assert.equal(title.replace(/\\'/g, "'"), real, id); }
});
test('a moment is force × distance, never mass × distance', () => {
  for (const [k, s] of Object.entries(SRC)) assert.doesNotMatch(s, /mass (?:times|×) (?:the )?distance|kg × \$\{?/i, k);
});
test('melting times are not called melting temperatures', () => {
  for (const [k, s] of Object.entries(SRC)) if (/Time to melt/i.test(s)) assert.doesNotMatch(s, /melt at different temperatures/i, k);
});
test('an object that children could burn at home carries the warning', () => {
  for (const [k, s] of Object.entries(SRC)) if (/burn (?:the )?paper|paper burn/i.test(s)) assert.match(s, /never try this with real fire/i, k);
});
test('the atom guide builds the atoms its goals name', () => {
  const goals = [...SRC.s8u04.matchAll(/is\((\d+), (\d+)\)\) api\.done/g)].map(m => m.slice(1).join()), demo = [...SRC.s8u04.matchAll(/await makeTo\((\d+), (\d+), a\.hand\)/g)].map(m => m.slice(1).join());
  assert.deepEqual(demo, goals);
});
test('the coin ray obeys refraction (n = 1.33) and clears the rim of the cup', () => {
  const [, ex, ey, cx, cy, sx, sy] = SRC.s6u06.match(/eye = \[(\d+), (\d+)\], cupX = (\d+), cupY = (\d+), surface = \[(\d+), (\d+)\]/).map(Number);
  const sin = (x0, y0, x1, y1) => Math.abs(x1 - x0) / Math.hypot(x1 - x0, y1 - y0), n = sin(sx, sy, ex, ey) / sin(cx + 30, cy - 6, sx, sy);
  assert.ok(Math.abs(n - 1.33) < .03, 'n = ' + n.toFixed(3));
  const rimX = cx - 60, rimY = cy - 100, at = (x0, y0, x1, y1) => y0 + (rimX - x0) * (y1 - y0) / (x1 - x0);
  assert.ok(at(sx, sy, ex, ey) < rimY, 'with water the ray passes above the rim'); assert.ok(at(cx + 30, cy - 6, ex, ey) > rimY, 'without water the cup is in the way');
});
test('the planets may be placed in any order, and the words say so (X5, 25 Dec 2026)', () => {
  const s = SRC.s6u06; assert.doesNotMatch(s, /the Sun first|next place|places in order/i); assert.equal([...s.matchAll(/Place 1 is nearest the Sun/g)].length, 3); assert.match(s, /start with any planet/i);
  assert.match(s, /if \(it\.kind !== p\.n\) \{ api\.slip\(`Not /); assert.doesNotMatch(s, /p (?:!==|===) want/);   // only the wrong place sends a planet back
});
test('the pan is dry when the salt is back', () => {
  const [, h, dh, y, dy] = SRC.s6u02.match(/'height', (\d+) - k \* (\d+)\); water\.setAttribute\('y', (\d+) \+ k \* (\d+)\)/).map(Number);
  assert.deepEqual([h - 10 * dh, y + 10 * dy], [0, h + y]);
});
test('in the guides the result comes after the hand has pressed the button, and a panel opens with its own words', () => {
  assert.match(SRC.s6u02, /await a\.hand\(\[480, 508\]\);[^;]*;? ?await doCool\(\)/); assert.match(SRC.s6u05, /await a\.hand\(\[820, 560\]\); flip\(\)/);
  assert.match(SRC.s4u06, /if \(!api\.demoing\) setTimeout\(\(\) => show\(2\)/); assert.match(SRC.s4u06, /show\(2\); await say\('Goal three/);
});
test('a thing that is held keeps its place, and what can be clicked also works with the keys (XP-HOLD-01, XP-REACH-01)', () => {   // the benches themselves are played by tests/e2e_exp.py
  for (const f of ['styles.css', 'styles-oak.css']) { const [, rule] = fs.readFileSync(new URL(f, WEB), 'utf8').match(/\.xp-hold\{([^}]*)\}/); assert.doesNotMatch(rule, /transform/, f + ': CSS transform replaces the place of the drawing'); }
  for (const [k, s] of Object.entries(SRC)) { if (/addEventListener\('(?:click|pointerdown)'/.test(s)) assert.match(s, /\bpress\(|'keydown'/, k); assert.equal(s.split('K.target(').length, s.split(/K\.target\((?:[^{]|\{(?! label: ))*\{ label: /).length, k + ': every place has a name'); }
});
test('a hidden part of a bench is known by its style: Safari gives it its full size (XP-SAFARI-01)', () => {
  for (const [k, s] of Object.entries({ ...SRC, kit: fs.readFileSync(new URL('exp.js', WEB), 'utf8') })) assert.doesNotMatch(s, /getClientRects|getBBox|offsetParent/, k);
});
