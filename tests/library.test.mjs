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
  assert.equal(vm.runInContext('Art.names().filter(n => /<rect width="2\\d\\d" height="2\\d\\d" fill="(?!none)/.test(Art.thing(n, 60))).join()', g), 'foodweb');   // placed in a picture, a thing stands without the cream card of its word picture (ART-CARD-01); a food web is a card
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

test('two answers of a question in Science 3-6 never show one drawing: a child could not tell them apart (SAME-PICTURE-01)', () => {
  const g = vm.createContext({ console, Response, fetch: async () => new Response('{}') }); g.window = g; vm.runInContext('globalThis.window = globalThis', g); const run = a => vm.runInContext(fs.readFileSync(`web/${a}.js`, 'utf8'), g); for (const [, a] of fs.readFileSync('web/index.html', 'utf8').matchAll(/src="(art[\w-]*)\.js"/g)) run(a);
  run('vocab-art'); const node = { style: {}, append() { }, setAttribute() { } }; g.document = { createElement: () => node, head: node, addEventListener() { } }; run('emoji-art');
  const draw = e => /^@/.test(e) ? e.slice(1) : (String(e).match(g.CamEmoji.RE) || [e]).map(x => g.CamEmoji.name(x) || x).join('+'), same = []; let n = 0;   // the table of words (vocab-art.js) goes before the picture of the file, so new words can change a picture
  for (const f of fs.readdirSync(W).filter(f => /^stage[3-6]-unit\d+\.json$/.test(f))) { const d = J(W + f); g.CamVocabArt.sci(d); for (const s of d.sections) for (const k of ['req', 'prac', 'adv', 'more']) for (const q of s[k] || []) if (q.type === 'mcq' && q.options.every(o => o.e)) { n++; if (new Set(q.options.map(o => draw(o.e))).size < q.options.length) same.push(q.id); } }
  assert.deepEqual(same, []); assert.ok(n > 900, String(n));
});

test('no question a learner sees has one small icon in an empty box, which looked like a picture that did not load (EMPTY-PIC-01); a scene names a place and drawings that exist, and is printed without its ground', () => {
  const g = vm.createContext({ console }); g.window = g; vm.runInContext('globalThis.window = globalThis', g);
  for (const [, a] of fs.readFileSync('web/index.html', 'utf8').matchAll(/src="((?:art|figures)[\w-]*)\.js"/g)) vm.runInContext(fs.readFileSync(`web/${a}.js`, 'utf8'), g);
  const icon = [], lost = [], mars = [], look = (o, id) => { if (Array.isArray(o)) return o.forEach(x => look(x, id)); if (!o || typeof o !== 'object') return; id = o.id || id; const f = o.fig;
    if (f && f.kind === 'sciCards' && (f.cards || []).length === 1) icon.push(id);
    if (f && f.kind === 'scene' && f.of) { const s = g.AtomicFig.get('scene', f).svg; if (!s.includes('class="scbg"') || />@/.test(s) || f.of.length > 3) lost.push(id); if (/\bmars\b/i.test(f.t) && f.of.includes('@planet')) mars.push(id); }
    for (const [k, v] of Object.entries(o)) if (!['reserve', 'retired'].includes(k)) look(v, id); };
  for (const f of fs.readdirSync(W)) if (/^stage\d+-unit\d+\.json$/.test(f)) look(J(W + f), f);
  assert.deepEqual(icon, []); assert.deepEqual(lost, []); assert.deepEqual(mars, []);   // the planet with rings is no picture of Mars (SCENE-MARS-01)
  assert.match(fs.readFileSync('web/styles.css', 'utf8'), /\.a4 \.scbg\{display:none\}/);   // printed sheets stay white
});

test('a library picture that did not come over a weak connection is asked for again, and is never kept as an empty box (FIG-RETRY-01)', async () => {
  let asked = 0, bad = 2; const g = vm.createContext({ console, setTimeout: f => f(), fetch: async () => { asked++; if (asked <= bad) throw new TypeError('Failed to fetch'); return { ok: true, text: async () => '<svg id="ok"></svg>' }; } });
  vm.runInContext('globalThis.window = globalThis', g); for (const f of ['figures', 'figures6']) vm.runInContext(fs.readFileSync(`web/${f}.js`, 'utf8'), g);
  const F = g.AtomicFig.F, f = 'sc7/0123456789ab';
  assert.equal(await F.vfig.load(f), '<svg id="ok"></svg>'); assert.equal(asked, 3); await F.vfig.load(f); assert.equal(asked, 3);   // kept once it is there
  assert.match(F.vfig({ f }).svg, /<svg id="ok">/);
  asked = 0; bad = 1e9; assert.equal(await F.vfig.load('sc7/ffffffffffff'), ''); const n = asked; bad = 0; assert.equal(await F.vfig.load('sc7/ffffffffffff'), '<svg id="ok"></svg>'); assert.ok(n > 1 && n < 9 && asked === n + 1);
});

test('a picture that still did not come is asked for by itself although nothing else on the page changes: after a pause, at once when the network is back, and never again when it has left the page (FIG-RETRY-02)', async () => {
  let asked = 0, down = true, look, watched; const waits = new Set(), online = new Set(), page = [], rest = () => new Promise(r => setImmediate(r));
  const pic = () => { const a = { 'data-f': 'sc7/0123456789ab' }, told = k => page.includes(n) && (watched.attributeFilter || []).includes(k) && Promise.resolve().then(look);   // as in a browser: told only of what it watches, and only on the page
    const n = { innerHTML: '', getAttribute: k => a[k] || null, setAttribute: (k, v) => { a[k] = v; told(k); }, removeAttribute: k => { delete a[k]; told(k); } }; page.push(n); return n; };
  const g = vm.createContext({ console, setTimeout: f => { const w = { f }; waits.add(w); return w; }, clearTimeout: w => waits.delete(w), addEventListener: (k, f) => k === 'online' && online.add(f), removeEventListener: (k, f) => online.delete(f),
    document: { documentElement: {}, querySelectorAll: () => page.filter(n => n.getAttribute('data-f')) }, MutationObserver: class { constructor(f) { look = f; } observe(n, o) { watched = o; } }, fetch: async () => { asked++; if (down) throw new TypeError('Failed to fetch'); return { ok: true, text: async () => '<svg id="ok"></svg>' }; } });
  vm.runInContext('globalThis.window = globalThis', g); for (const f of ['figures', 'figures6']) vm.runInContext(fs.readFileSync(`web/${f}.js`, 'utf8'), g);
  const pass = async n => { for (let i = 0; i < n; i++) { for (const w of [...waits]) { waits.delete(w); w.f(); } await rest(); } };
  const a = pic(), b = pic(); look(); await rest(); await pass(3); assert.equal(asked, 4); assert.equal(waits.size, 2);   // every try is used up: both wait, one request serves both
  await pass(1); assert.equal(asked, 5); await pass(8); assert.ok(asked > 8 && asked <= 13 && waits.size <= 2, `${asked} requests, ${waits.size} waits`);
  while (waits.size !== 2) await pass(1);
  down = false; [...online].forEach(f => f()); await rest(); assert.deepEqual([a.innerHTML, b.innerHTML], ['<svg id="ok"></svg>', '<svg id="ok"></svg>']); assert.deepEqual([waits.size, online.size], [0, 0]);
  down = true; page.length = 0; const c = pic(); c.setAttribute('data-f', 'sc7/ffffffffffff'); look(); await rest(); await pass(3); page.length = 0; const n = asked; await pass(9); assert.equal(asked, n); assert.deepEqual([waits.size, online.size], [0, 0]);
});
// The owner's 60 % (10 and 30 Dec 2026) is a share of drawings: a table of numbers is no picture (PIC-TABLE-01; found by Codex). The same count as python3 tools/fig_coverage.py
test('Practice of Science and Mathematics 3 to 9 and their Unit Tests: at least 60 % of the questions have a drawing or a graph', () => {
  const lib = new Set([...fs.readFileSync('web/library/usage.js', 'utf8').matchAll(/"q":"([^"]+)"/g)].map(m => m[1])), pic = q => q.fig || lib.has(q.id) || ['graph', 'label', 'sim'].includes(q.type) || (q.options || []).some(o => o && (o.e || o.fig)), low = [];
  for (const c of [3, 4, 5, 6, 7, 8, 9, 13, 14, 15, 16, 17, 18, 19]) { const Q = J(W + `stage${c}.json`).units.filter(u => u.ready).flatMap(u => J(W + u.id + '.json').sections).flatMap(s => ['req', 'prac', 'adv', 'more', 'ext'].flatMap(k => s[k] || [])), n = Q.filter(pic).length; if (n < Q.length * .6) low.push(`stage${c}: ${n} of ${Q.length}`);
    const T = J(W + `stage${c}.json`).units.filter(u => u.ready).flatMap(u => Object.values(J(W + u.id + '.json').tests || {})).filter(Array.isArray).flat(), t = T.filter(pic).length; if (t < T.length * .6) low.push(`stage${c}, Unit Tests: ${t} of ${T.length}`); }   // UT-PIC-60-01
  assert.deepEqual(low, []);
});
