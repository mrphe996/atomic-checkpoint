// Extra cards beside the lesson films (content/authoring/film_cards.py; Codex check of 24 Dec 2026, L08-L62, M74, M82).
// A rebuild of a unit drops them: run  python3 content/authoring/film_cards.py  again.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const R = new URL('../web/', import.meta.url).pathname, w = { console }; w.window = w; w.self = w; vm.createContext(w);
for (const f of ['figures.js', 'figures2.js', 'figures3.js', 'figures4.js', 'figures5.js', 'figures6.js']) vm.runInContext(fs.readFileSync(R + f, 'utf8'), w);
const ART = new Set(JSON.parse(fs.readFileSync(R + 'library/catalog.json', 'utf8')).assets.map(a => a.id));
const S = []; for (const f of fs.readdirSync(R + 'content')) { const m = /^stage(\d+)-unit\d+\.json$/.exec(f); if (m) for (const s of JSON.parse(fs.readFileSync(R + 'content/' + f, 'utf8')).sections) S.push({ st: +m[1], s }); }
const NEED = { 11: '8.1 9.2 12.1 13.1 13.2 14.1', 12: '1.3 2.1 2.2 3.1 4.1 5.3 5.4 7.1 8.2 9.2 10.1 10.2 12.1 13.1', 16: '7.2', 17: '1.5', 22: '1.1 1.4 1.6 2.2 3.2 3.4 4.5 5.4 6.2 7.4',
  24: '2.2 4.3 4.4 4.5 5.4 6.4 6.5 8.4 8.5 9.2', 25: '1.4 1.5 2.4 3.2 4.2 4.4 6.1 6.5 7.1 7.5 8.2 8.5' };
const with_ = S.filter(x => x.s.cards);
test('the lessons that need a card have one', () => { for (const [st, l] of Object.entries(NEED)) for (const id of l.split(' ')) assert.ok(with_.some(x => x.st === +st && x.s.id === id), `course ${st} lesson ${id} has no card`); });
test('every question of a card has one right answer, says why a wrong one is wrong, and has its own code', () => {
  const ids = new Map(); const walk = o => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === 'object') { if (o.id && o.prompt) ids.set(o.id, (ids.get(o.id) || 0) + 1); Object.values(o).forEach(walk); } }; with_.forEach(x => walk(x.s));
  for (const { st, s } of with_) for (const c of s.cards) { assert.ok(c.qs.length >= 1 && c.qs.length <= 4);
    for (const q of c.qs) { const at = `${st} ${s.id} ${q.id}`; assert.equal(ids.get(q.id), 1, at); assert.ok(q.reason, at);
      if (q.type === 'short') { assert.ok(q.accept.length, at); continue; }
      assert.equal(q.type, 'mcq', at); assert.equal(q.options.filter(o => o.ok).length, 1, at); assert.equal(new Set(q.options.map(o => o.t)).size, q.options.length, at); q.options.forEach(o => assert.ok(o.fb, at)); } } });
test('a card opens in the pause before a sentence, away from the pause questions; a clip comes from the film of that lesson', () => {
  for (const { st, s } of with_) for (const c of s.cards) { if (c.t == null) { assert.equal(st, 22, 'only English Stage 2 shows a card on the Grammar page'); continue; }
    const at = `${st} ${s.id} at ${c.t}`, nx = Math.min(...s.lv.captions.map(x => x[0]).filter(x => x > c.t)) - c.t; assert.ok(nx > .2 && nx < 1.3, `${at}: the next sentence starts ${nx} s later`);
    for (const t of Object.values(s.lv.times)) assert.ok(Math.abs(t - c.t) > 1.2, `${at}: too near a pause question at ${t}`);
    if (c.clip) { const o = S.find(x => x.st === st && x.s.lv && x.s.lv.src === c.clip.src); assert.ok(o && o.s.id !== s.id && c.clip.from < c.clip.to && c.clip.to < o.s.lv.dur, `${at}: the clip is not a part of a film of this course`); } } });
test('the pictures draw, and the spoken sentences have a recording', () => {
  const walk = (o, at) => { if (Array.isArray(o)) o.forEach(x => walk(x, at)); else if (o && typeof o === 'object') Object.values(o).forEach(x => walk(x, at)); else if (/^@\w+$/.test(o)) assert.ok(ART.has('art/' + o.slice(1)), `${at}: no picture ${o}`); };
  for (const { st, s } of with_) for (const c of s.cards) { for (const q of c.qs) if (q.fig) { walk(q.fig, q.id); assert.ok(w.AtomicFig.get(q.fig.kind, q.fig).svg.length > 200, q.id); }
    for (const t of c.say || []) assert.ok(fs.existsSync(`${R}media/practice/s${st}/` + t.toLowerCase().replace(/[‘’“”]/g, '').replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '') + '.mp3'), `${st} ${s.id}: no recording of "${t}"`); } });
