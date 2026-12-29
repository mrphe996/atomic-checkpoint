// Owner rule (22 and 23 Dec 2026): every drawing enters the visual library at once, so that it can be used again.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const J = f => JSON.parse(fs.readFileSync(f, 'utf8')), W = 'web/content/', can = o => JSON.stringify(o, (k, v) => v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a < b ? -1 : 1)) : v);

test('every picture of a question, a Unit Test or an End of Unit Test is in the library (python3 tools/build_qfigs.py <course>)', () => {
  const need = [], P = c => J(`web/library/qfigs/stage${c}.json`).pictures;
  for (const c of [...Array(29).keys()].map(i => i + 1).filter(c => c % 10)) { const have = new Set(P(c).map(p => can(p.fig))), look = (fig, id) => { if (fig && fig.kind && !have.has(can(fig))) need.push(id); };
    for (const { id } of J(W + `stage${c}.json`).units) { const f = W + id + '.json', e = W + `eou/${id}.json`;
      if (fs.existsSync(f)) { const d = J(f); for (const s of d.sections) for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || []) look(q.fig, q.id); for (const F of ['A', 'B']) for (const q of (d.tests || {})[F] || []) look(q.fig, q.id); }
      if (fs.existsSync(e)) for (const s of J(e).sections) for (const q of s.qs) for (const x of [q, ...(q.parts || [])]) look(x.fig, `${id} End of Unit Test ${q.n}`); } }
  assert.deepEqual(need, []);
});

test('every CamDay drawing is in the catalogue (node tools/build-library.mjs) and the library page loads the drawing files of the site', () => {
  const files = f => [...fs.readFileSync(f, 'utf8').matchAll(/src="(?:\.\.\/)?(art[\w-]*)\.js"/g)].map(m => m[1]), site = files('web/index.html');
  assert.deepEqual(files('web/library/index.html').sort(), [...site].sort());
  const g = vm.createContext({ console }); g.window = g; vm.runInContext('globalThis.window = globalThis', g); for (const a of site) vm.runInContext(fs.readFileSync(`web/${a}.js`, 'utf8'), g);
  assert.deepEqual(J('web/library/catalog.json').assets.map(a => a.name).sort(), [...vm.runInContext('Art.names()', g)].sort());
  assert.match(fs.readFileSync('web/art1.js', 'utf8'), /\.art :has\(>animateTransform\)\{transform-box:view-box\}/);   // a part that turns about a point of the drawing: without it the arm of grandpa came off when he waved (ARM-OFF-01)
});

test('an icon of the interface has a name that no other drawing has: the download button showed the word picture of "download" (ICON-NAME-01)', () => {
  const site = [...fs.readFileSync('web/index.html', 'utf8').matchAll(/src="(art[\w-]*)\.js"/g)].map(m => m[1]).filter(a => a !== 'art-icons'), load = (g, a) => vm.runInContext(fs.readFileSync(`web/${a}.js`, 'utf8'), g);
  const g = vm.createContext({ console }); vm.runInContext('globalThis.window = globalThis', g); site.forEach(a => load(g, a)); const taken = new Set(vm.runInContext('Art.names()', g));
  const icons = [], h = vm.createContext({ console }); vm.runInContext('globalThis.window = globalThis', h); h.Art = { has: () => false, add: n => icons.push(n) }; load(h, 'art-icons');
  assert.ok(icons.length > 100); assert.deepEqual(icons.filter(n => taken.has(n)), []);
});

test('the words of Science 3-6 find the drawing they name (vocab-art.js: a sieve was a cobweb, a skull a brain)', async () => {
  const g = vm.createContext({ console, Response }); g.window = g; vm.runInContext('globalThis.window = globalThis', g); for (const [, a] of fs.readFileSync('web/index.html', 'utf8').matchAll(/src="(art[\w-]*)\.js"/g)) vm.runInContext(fs.readFileSync(`web/${a}.js`, 'utf8'), g);
  g.fetch = async f => new Response(fs.readFileSync('web/' + f, 'utf8')); vm.runInContext(fs.readFileSync('web/vocab-art.js', 'utf8'), g);
  const lost = Object.values(g.CamVocabArt.SCI).filter(n => !g.Art.has(n)); assert.deepEqual(lost, []);
  const d = await (await g.fetch('content/stage4-unit01.json')).json(), w = d.sections.flatMap(s => s.vocab || []); for (const k of ['skull', 'ribs', 'skeleton']) assert.equal(w.find(x => x.w === k).emoji, '@' + k);
  // WORD-PICTURE-02 (28 Dec 2026): "pour" and "juice" were a child who drinks, "vinegar" a lemon, "card" a log, "only oil" a drum; the games and the home page read their words from other files, and had them still
  const sci = o => { if (Array.isArray(o)) return o.flatMap(sci); if (!o || typeof o !== 'object') return []; return [...(typeof o.w === 'string' && o.emoji ? [[o.w, o.emoji]] : []), ...Object.values(o).flatMap(sci)]; }, fetched = async f => (await g.fetch('content/' + f)).json();
  const words = [...sci((await fetched('game-words.json')).words.filter(x => x.subj === 'science' && x.stage > 2)), ...sci(Object.entries(await fetched('home-try.json')).filter(([k]) => k > 2 && k < 7).map(([, v]) => v))];
  for (const [k, e] of words) { const n = g.CamVocabArt.SCI[g.CamVocabArt.key(k)]; if (n) assert.equal(e, '@' + n, k); }
  assert.ok(['pour', 'vinegar', 'juice', 'oil', 'card'].every(k => ['cardboard', k].includes(g.CamVocabArt.SCI[k])) && words.length > 100, String(words.length));
});
