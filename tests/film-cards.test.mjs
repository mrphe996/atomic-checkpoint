// Extra cards beside the lesson films (content/authoring/film_cards.py; Codex check of 24 Dec 2026, L08-L62, M74, M82).
// 25 Dec 2026: the learner tries first (`do`), what a lesson is about is a pause question, what it is not about may be skipped (`was`), a line of the reading stands on the picture (`fnotes`).
// A rebuild of a unit drops them: run  python3 content/authoring/film_cards.py  again.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const R = new URL('../web/', import.meta.url).pathname, w = { console }; w.window = w; w.self = w; vm.createContext(w);
w.document = { createElement: () => ({ style: {}, setAttribute() { }, append() { } }) };
for (const f of ['../shared/grade-core.js', 'figures.js', 'figures2.js', 'figures3.js', 'figures4.js', 'figures5.js', 'figures6.js']) vm.runInContext(fs.readFileSync(R + f, 'utf8'), w);
const ART = new Set(JSON.parse(fs.readFileSync(R + 'library/catalog.json', 'utf8')).assets.map(a => a.id));
const S = []; for (const f of fs.readdirSync(R + 'content')) { const m = /^stage(\d+)-unit\d+\.json$/.exec(f); if (m) for (const s of JSON.parse(fs.readFileSync(R + 'content/' + f, 'utf8')).sections) S.push({ st: +m[1], s }); }
const NEED = { 11: '8.1 9.2 12.1 13.1 13.2 14.1', 12: '1.3 2.1 2.2 3.1 4.1 5.3 5.4 7.1 8.2 9.2 10.1 10.2 12.1 13.1', 16: '7.2', 17: '1.5', 22: '1.1 1.4 1.6 2.2 3.2 3.4 4.5 5.4 6.2 7.4',
  24: '2.2 4.3 4.4 4.5 5.4 6.4 6.5 8.4 8.5 9.2', 25: '1.4 1.5 2.4 3.2 4.2 4.4 6.1 6.5 7.1 7.5 8.2 8.5' };
const with_ = S.filter(x => x.s.cards);
test('the lessons that need a card have one', () => { for (const [st, l] of Object.entries(NEED)) for (const id of l.split(' ')) assert.ok(with_.some(x => x.st === +st && x.s.id === id), `course ${st} lesson ${id} has no card`); });
test('every question of a card has one right answer, says why a wrong one is wrong, and has its own code', () => {
  const ids = new Map(); const walk = o => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === 'object') { if (o.id && o.prompt) ids.set(o.id, (ids.get(o.id) || 0) + 1); Object.values(o).forEach(walk); } }; with_.forEach(x => walk(x.s));
  for (const { st, s } of with_) for (const c of s.cards) { assert.ok(c.qs.length >= 1 && c.qs.length <= 4);
    for (const q of c.qs) { const at = `${st} ${s.id} ${q.id}`; assert.equal(ids.get(q.id), 1, at);
      if (q.do) { assert.ok(q.model ? q.model.length > 1 : c.qs.indexOf(q) < c.qs.length - 1, `${at}: the learner tries alone, so words to compare with must follow`); continue; }
      if (c.was) continue;   // it was reviewed as a pause question
      assert.ok(q.reason, at);
      if (q.type === 'short') { assert.ok(q.accept.length, at); continue; }
      if (q.type === 'match') { assert.ok(new Set(q.pairs.map(p => p.r)).size === q.pairs.length && q.hint, at); continue; }
      assert.ok(q.type === 'mcq' ? q.options.filter(o => o.ok).length === 1 : q.type === 'multi' && q.options.filter(o => o.ok).length === 2 && /two/.test(q.prompt), at); assert.equal(new Set(q.options.map(o => o.t)).size, q.options.length, at); q.options.forEach(o => assert.ok(o.fb || (o.ok && q.type === 'multi'), at)); } } });
test('a card opens in the pause before a sentence, away from the pause questions; a clip comes from the film of that lesson', () => {
  for (const { st, s } of with_) for (const c of s.cards) { if (c.t == null) { assert.equal(st, 22, 'only English Stage 2 shows a card on the Grammar page'); continue; }
    const at = `${st} ${s.id} at ${c.t}`, nx = Math.min(...s.lv.captions.map(x => x[0]).filter(x => x > c.t)) - c.t; assert.ok(nx > .2 && nx < 1.3, `${at}: the next sentence starts ${nx} s later`);
    for (const t of Object.values(s.lv.times)) assert.ok(Math.abs(t - c.t) > 1.2, `${at}: too near a pause question at ${t}`);
    if (c.clip) { const o = S.find(x => x.st === st && x.s.lv && x.s.lv.src === c.clip.src); assert.ok(o && o.s.id !== s.id && c.clip.from < c.clip.to && c.clip.to < o.s.lv.dur, `${at}: the clip is not a part of a film of this course`); } } });
test('the pictures draw, and the spoken sentences have a recording', () => {
  const walk = (o, at) => { if (Array.isArray(o)) o.forEach(x => walk(x, at)); else if (o && typeof o === 'object') Object.values(o).forEach(x => walk(x, at)); else if (/^@\w+$/.test(o)) assert.ok(ART.has('art/' + o.slice(1)), `${at}: no picture ${o}`); };
  for (const { st, s } of with_) for (const c of s.cards) { for (const q of c.qs) if (q.fig) { walk(q.fig, q.id); assert.ok(w.AtomicFig.get(q.fig.kind, q.fig).svg.length > 200, q.id); }
    for (const t of c.say || []) assert.ok(fs.existsSync(`${R}media/practice/s${st}/` + t.toLowerCase().replace(/[‘’“”]/g, '').replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '') + '.mp3'), `${st} ${s.id}: no recording of "${t}"`); } });
// Codex, 25 Dec 2026 (L21, L26, L30, L37, L39): what must be answered to finish the lesson, and what may be skipped
const L = (st, id) => S.find(x => x.st === st && x.s.id === id).s;
test('what the lesson is about must be answered, what it is not about may be skipped', () => {
  for (const [st, id, must, may] of [[12, '4.1', /tally.*14.*Carroll.*7/s, /Key: @ball/], [12, '9.2', /cats.*4 balls/s, /Where does 14/], [12, '13.1', /mass of a dog.*thermometer/s, /1 litre/], [22, '4.5', /kite.*fly.*light/s, /sun is shining.*weather/s], [22, '6.2', /legs.*insect/s, /long ears.*pets/s],
    [22, '7.4', /market.*tomatoes and the apples/s, /buy first/], [24, '8.4', /headline|title of a news story.*in the order it happened/s, /hero of the report/]]) {
    const s = L(st, id), spare = s.cards.filter(c => c.was), at = `${st} ${id}`; assert.match(s.stops.map(x => x.q.prompt).join('\n'), must, at); assert.match(spare.flatMap(c => c.qs.map(q => q.prompt)).join('\n'), may, at);
    for (const x of s.stops) assert.ok(!may.test(x.q.prompt), at);
    assert.deepEqual(Object.keys(s.lv.times).sort(), s.stops.map(x => x.id).sort(), `${at}: every pause question has its second`); const T = s.stops.map(x => s.lv.times[x.id]); assert.deepEqual(T, [...T].sort((a, b) => a - b), `${at}: in the order of the film`);
    for (const x of s.stops) { const nx = Math.min(...s.lv.captions.map(c => c[0]).filter(c => c > s.lv.times[x.id])) - s.lv.times[x.id]; assert.ok(nx > .2 && nx < 1.3, `${at} ${x.id}: the next sentence starts ${nx} s later`); if (x.q.fig) assert.ok(w.AtomicFig.get(x.q.fig.kind, x.q.fig).svg.length > 200, x.id); } }
  assert.deepEqual(L(22, '4.5').stops.map(x => x.q.options.find(o => o.ok).t), ['i_e', 'y', 'night'], 'all three spellings are asked, the last one with a new word');
});
// second check of 25 Dec 2026 (L30, L37, L39, L40): a question about something the film never shows comes after a look that teaches it, with other things than the question asks about
test('what the film does not show is shown, heard and said before the question about it', () => {
  const see = S.flatMap(({ st, s }) => (s.stops || []).filter(x => x.look && x.look.fig).map(x => ({ st, s, x, k: x.look }))), slug = t => t.toLowerCase().replace(/[[\]]/g, '').replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '');
  assert.deepEqual([...new Set(see.map(y => `${y.st} ${y.s.id}`))].sort(), ['12 13.1', '22 4.5', '22 6.2', '22 7.4']);
  for (const { st, s, x, k } of see) { const at = `${st} ${s.id} ${x.id}`; assert.ok(k.t && w.AtomicFig.get(k.fig.kind, k.fig).svg.length > 200, at); assert.notDeepEqual(k.fig, x.q.fig === undefined ? null : x.id === '6.2-k1' ? null : x.q.fig, `${at}: the question has a picture of its own`);
    for (const t of k.say || []) assert.ok(fs.existsSync(`${R}media/practice/s${st}/${slug(t)}.mp3`), `${at}: no recording of "${t}"`); }
  const first = (st, id) => see.find(y => y.st === st && y.s.id === id && y.k.first), i = first(22, '4.5'); assert.equal(i.x.id, '4.5-k1'); assert.deepEqual(i.k.say, ['k[i]t[e]', 'n[igh]t', 'fl[y]']);
  assert.ok(first(12, '13.1').k.fig.value === 20 && first(22, '7.4').x.id === '7.4-k2' && see.filter(y => y.st === 22 && y.s.id === '6.2' && y.k.first).length === 2);
});
// READ-FIRST-01 (Codex E93, E97, E98, E101 and its 111 first questions; all 270 films of English 6-9 read on 25 Dec 2026): a question about the reading comes after its paragraph
const SMALL = /^(a|an|the|and|for|with|that|this|these|those|she|he|it|its|they|you|your|his|her|our|their|was|were|are|is|in|on|at|of|to|about|by|from|than|because|so|as|like|when|while)$/;
const key = t => [...new Set((t.toLowerCase().replace(/[’']/g, '').match(/[a-z]+|\d+(?:[.,]\d+)*/g) || []).filter(w => !SMALL.test(w)).map(w => w.replace(/(ing|ed|es|s|ly)$/, '')))], right = x => x.q.options.filter(o => o.ok).map(o => o.t);
const E69 = S.filter(x => x.st >= 26).flatMap(({ st, s }) => s.stops.map(x => ({ at: `${st} ${x.id}`, st, s, x, first: x.id.endsWith('-k1') })));
test('English 6-9: a question about the reading comes after its paragraph, word for word, and the paragraph holds the answer', () => {
  const read = E69.filter(y => y.x.look), n = {}; read.forEach(y => { const k = `${y.st}${y.first ? '' : ' later'}`; n[k] = (n[k] || 0) + 1; }); assert.deepEqual(n, { 26: 4, 27: 6, 28: 41, '28 later': 10, 29: 51, '29 later': 24 });
  const OTHER = { '28 1.6-k1': 'it was a piece of cake', '28 5.9-k7': 'will you act now?', '28 9.9-k7': 'my hands were shaking', '29 3.2-k7': 'I want to see the old houses first' };   // the text says it in other words
  for (const { at, s, x } of read) { const k = x.look, P = k.t.split('\n'), T = new Set(key(k.t)), need = key(right(x)[0]); assert.ok(k.first && k.do && !k.fig && P.length <= 2 && P.every(p => s.rd.paras.includes(p)), `${at}: not the words of the reading`); assert.ok(k.t.split(/\s+/).length <= 90, `${at}: too long for a pause`);
    assert.ok(OTHER[at] ? k.t.includes(OTHER[at]) : need.filter(w => T.has(w)).length * 2 >= need.length, `${at}: "${right(x)}" is not in the text`); assert.equal(right(x).length, 1, at); }
  for (const { at, x } of E69) assert.equal(x.q.options.filter(o => /^The text gives another answer/.test(o.fb)).length, x.look ? x.q.options.length - 1 : 0, `${at}: what a wrong answer says`); });
test('English 6-9: no first question asks for what was neither said, shown nor read', () => {
  // the film says it in other words: this sentence comes before the question
  const SAYS = { '26 5.4-k1': 'a little pocket money is a good idea', '26 5.5-k1': 'every guest got a big bag of presents', '26 7.2-k1': 'the pieces of ice bump into each other', '26 8.2-k1': 'music was played by a pianist', '27 1.9-k1': 'He was proud', '27 2.7-k1': 'we lift it up together, which is the most exciting moment',
    '27 3.1-k1': 'the first thing I do is take off my uniform', '27 4.5-k1': 'an imaginary city', '27 4.7-k1': 'one of the busiest ports', '27 6.6-k1': "I don't think it's fair", '27 6.7-k1': 'para-swimmers', '27 6.9-k1': "hers wasn't there", '27 8.7-k1': 'he fell into the Perfume River', '28 6.9-k1': 'It was a young dolphin', '29 1.5-k1': 'Young people speak up for their river' };
  const said = ({ s, x }) => s.lv.captions.filter(c => c[0] < s.lv.times[x.id]).map(c => c[1]).concat((s.fnotes || []).filter(n => n.to <= s.lv.times[x.id]).map(n => n.t)), one = y => said(y).some(t => { const w = new Set(key(t)); return key(right(y.x)[0]).every(z => w.has(z)); });
  const left = E69.filter(y => y.first && !y.x.look && !one(y)); assert.deepEqual(left.map(y => y.at).sort(), Object.keys(SAYS).sort(), 'put the paragraph before it (read_first in film_cards.py), or write down the sentence that says it'); for (const y of left) assert.ok(said(y).join(' ').includes(SAYS[y.at]), y.at);
  const n = L(29, '1.9').fnotes[0]; assert.ok(/^First person: I, me, my\./.test(n.t) && n.to - n.from > 6 && n.to < L(29, '1.9').lv.times['1.9-k3']); });   // a term the film explains only after the question
test('a card asks about nothing the film has not said yet, or shows it first (independent check, 25 Dec 2026)', () => {
  const has = (st, id, re) => { const s = L(st, id); return [s, s.cards.find(c => re.test(JSON.stringify(c.qs)))]; };
  const [m, c] = has(12, '13.1', /in degrees Celsius/); assert.ok(c.t > m.lv.times['13.1-k3'] && c.qs.length === 1, 'degrees Celsius: after the thermometer');
  const [, e] = has(25, '6.1', /shows a contrast/); assert.ok(e.look && /[Bb]ut shows a contrast/.test(e.look.t) && /[Aa]lso adds/.test(e.look.t) && /[Ss]o shows a result/.test(e.look.t) && w.AtomicFig.get(e.look.fig.kind, e.look.fig).svg.length > 200);
});
test('the needle of a dial never covers a number or the unit', () => {
  for (let v = 0; v <= 500; v += 50) { const t = [...w.AtomicFig.get('meter', { kind: 'meter', max: 500, value: v, unit: 'g', minor: 100, major: 100 }).svg.matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*>([^<]+)</g)]; assert.equal(t.length, 7);
    for (const [, x, y, n] of t) assert.ok(+y - 6 > 239 || Math.hypot(x - 240, y - 6 - 230) > 156, `${n} at ${x},${y}`); } });
test('the parts of a film about something else are called review, and its end says the key point of this lesson (L37, L39)', () => {
  for (const [id, say] of [['4.5', /kite \(i_e\), night \(igh\), fly \(y\)/], ['6.2', /insect.*six legs/]]) { const s = L(22, id), n = s.fnotes.at(-1), end = s.lv.captions.at(-1)[0]; assert.match(s.lv.chapters[0][1], /^Review: /); assert.match(n.t, say); assert.ok(n.from > Math.max(...s.stops.map(x => s.lv.times[x.id])) && n.to < end, id); }
});
test('the learner tries before the words are shown (L10, L24, L28, L46, L48, L54, L57)', () => {
  const c = (st, id) => L(st, id).cards.find(x => x.t != null && !x.was).qs;
  assert.ok(c(11, '9.2')[0].flash <= 4, 'the dots show for a moment'); assert.ok(!c(11, '9.2')[1].flash, 'and stay for counting');
  assert.ok(c(12, '7.1')[1].do && /5 April/.test(JSON.stringify(c(12, '7.1')[2])) && !/5 April/.test(JSON.stringify(c(12, '7.1').slice(0, 2))), 'the date is written before it is seen');
  const four = ['34 + 23 = 57', '23 + 34 = 57', '57 − 23 = 34', '57 − 34 = 23'], q = c(12, '10.2'); assert.ok(q[1].do && four.every(x => q[1].model.includes(x)) && !four.some(x => (q[0].prompt + q[1].prompt).includes(x)));
  assert.ok(c(24, '6.4')[2].do && /looked like.*sounded like/.test(c(24, '6.4')[2].prompt)); assert.ok(c(24, '8.4')[0].do && c(25, '3.2')[0].do); const d = c(25, '3.2'); assert.match(JSON.stringify(d[0].fig), /painteddoor/); assert.ok(d[1].type === 'multi' && /bricks under it and no step/.test(JSON.stringify(d[1])), 'a second clue beside the paint'); assert.ok(d[3].do && d[3].model && !/painteddoor/.test(JSON.stringify(d[3].fig)), 'then a door that was not seen before');
  const m = c(25, '6.1')[0], ok = Object.fromEntries(m.pairs.map(p => [p.l, p.r])); assert.deepEqual(Object.keys(ok), ['first', 'also', 'but', 'so']); assert.ok(w.GradeCore.grade(m, ok).ok); assert.ok(!w.GradeCore.grade(m, { ...ok, but: ok.so, so: ok.but }).ok); assert.equal(ok.but, 'shows a contrast'); assert.match(c(25, '6.1')[1].prompt, /but it was warm/);
});
test('no feedback says "These is" or "Those is" (L40)', () => { for (const c of L(22, '7.4').cards) for (const q of c.qs) for (const o of q.options || []) assert.doesNotMatch(o.fb || '', /\b(These|Those) is\b/); });
test('Science 7 9.4: where the film says "Now mix ...", "Hold a lighted splint ...", the picture says that it is something to watch', () => {   // Codex, 25 Dec 2026, part 3: the voice stays until its sentence is recorded again
  const s = L(7, '9.4'); for (const [said, line] of [[/^Now mix two clear solutions/, /^Watch two clear solutions mix\. Do not try/], [/^Hold a lighted splint/, /^Watch the gas tests\. Do not try/]]) { const at = (s.lv.captions.find(c => said.test(c[1])) || [])[0]; if (at == null) continue;   // the film has its new sentence
    const n = (s.fnotes || []).find(x => x.from <= at + .1 && x.to > at + 3); assert.ok(n && line.test(n.t), String(said)); assert.ok(s.stops.every(x => !(s.lv.times[x.id] > n.from && s.lv.times[x.id] < n.to)), 'gone before a question'); } });
test("Lan's home is on the picture before the question about it, and not during it (E103)", () => {
  const s = L(28, '6.7'), n = s.fnotes[0]; assert.ok(n.t.includes(s.rd.paras[0].split('.')[0])); assert.ok(n.from > 20 && n.to - n.from > 20 && n.to < s.lv.times[s.stops[0].id]); });
