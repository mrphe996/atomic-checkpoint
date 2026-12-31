// Extra cards beside the lesson films (content/authoring/film_cards.py; Codex check of 24 Dec 2026, L08-L62, M74, M82).
// 25 Dec 2026: the learner tries first (`do`), what a lesson is about is a pause question, what it is not about may be skipped (`was`), a line of the reading stands on the picture (`fnotes`).
// A rebuild of a unit drops them: run  python3 content/authoring/film_cards.py  again.
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm'; import { spawnSync } from 'node:child_process';
const R = new URL('../web/', import.meta.url).pathname, w = { console }; w.window = w; w.self = w; vm.createContext(w);
w.document = { createElement: () => ({ style: {}, setAttribute() { }, append() { } }) };
for (const f of ['../shared/grade-core.js', 'figures.js', 'figures2.js', 'figures3.js', 'figures4.js', 'figures5.js', 'figures6.js']) vm.runInContext(fs.readFileSync(R + f, 'utf8'), w);
const ART = new Set(JSON.parse(fs.readFileSync(R + 'library/catalog.json', 'utf8')).assets.map(a => a.id));
const S = []; for (const f of fs.readdirSync(R + 'content')) { const m = /^stage(\d+)-unit\d+\.json$/.exec(f); if (m) for (const s of JSON.parse(fs.readFileSync(R + 'content/' + f, 'utf8')).sections) S.push({ st: +m[1], s }); }
const NEED = { 7: '7.1', 11: '8.1 9.2 12.1 13.1 13.2 14.1', 12: '1.3 2.1 2.2 3.1 4.1 5.3 5.4 7.1 8.2 9.2 10.1 10.2 12.1 13.1', 16: '7.2', 17: '1.5 4.3', 22: '1.1 1.4 1.6 2.2 3.2 3.4 4.5 5.4 6.2 7.4',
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
test('Maths and Science Stages 1 and 2 show CamDay drawings, never an emoji, also on the button of a card (e2e_maths_book M3)', () => {
  for (const { st, s } of S) if ([1, 2, 11, 12].includes(st)) assert.doesNotMatch(JSON.stringify(s), /[\u{1F000}-\u{1FAFF}\u2600-\u27BF]/u, `course ${st} lesson ${s.id}`); });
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
  assert.deepEqual([...new Set(see.map(y => `${y.st} ${y.s.id}`))].sort(), ['12 13.1', '17 11.4', '21 8.2', '22 4.5', '22 6.2', '22 7.4', '3 6.2', '7 9.4', '8 5.3']);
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
test('the parts of a film about something else are called review, and its end says the key point of this lesson and its number (L37, L39, OLD-LESSON-01)', () => {
  const end = s => s.lv.captions.filter(c => c[0] > Math.max(0, ...(s.stops || []).map(x => s.lv.times[x.id] || 0))).map(c => c[1]).join(' ');
  for (const [id, say, not] of [['4.5', /Kite, night and fly have a long i sound/, /weather|sunny/i], ['6.2', /An insect has six legs/, /\bbird|\bcan\b/i]]) { const s = L(22, id); assert.match(s.lv.chapters[0][1], /^Review: /); assert.match(end(s), say); assert.doesNotMatch(end(s), not, id); assert.ok(end(s).includes(`practice lesson ${id} on Camday`), id); }
  assert.ok(S.filter(({ s }) => { const m = ((s.lv || {}).captions || []).map(c => c[1].match(/practi[sc]e lesson (\d+\.\d+)/i)).find(Boolean); return m && m[1] !== s.id; }).length <= 77, 'one more film sends the learner to another lesson');   // the 77 are listed in the progress notes; a repaired one lowers the number
});
test('a typed explanation in a film: the key words alone credit nothing, the learner chooses the sentence (KEY-WORDS-01)', () => {
  const Q = S.flatMap(({ s }) => (s.stops || []).map(x => x.q)).filter(q => q.type === 'explain'), G = w.GradeCore; assert.equal(Q.length, 105);
  for (const q of Q.filter(q => q.id !== 's7u01v3k3q' && !q.says)) {   // the first asks for an opinion
    const o = q.follow.lines[0].options, m = G.grade(q, q.model); assert.ok(q.follow.lines.length === 1 && o.length === 3 && o.filter(x => x.ok).length === 1 && new Set(o.map(x => x.t)).size === 3, q.id); assert.ok(o.every(x => x.ok || x.fb && !o.some(y => y.ok && x.fb.includes(y.t))), `${q.id}: a wrong sentence explains itself and does not give the right one away`);
    assert.ok(!m.ok && m.ask && m.frac === 1, q.id); assert.ok(o.every(x => x.t.length <= 100 && (x.fb || '').length <= 90), `${q.id}: too long`); }
  for (const [id, t] of [['s7u10v3k7q', 'Her mass changes from 70 kg to 26 kg. Her weight stays the same.'], ['s9u05v1k4q', 'Group 18 atoms have no full outer shell, so they react a lot.'], ['s8u02v2k4q', 'Limewater turns milky with carbon dioxide. Breathed-out air has less of it than room air.']]) assert.ok(!G.grade(Q.find(q => q.id === id), t).ok, t);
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
  const s = L(7, '9.4'); for (const [said, line] of [[/^Now mix two clear solutions/, /^Do not try this\. The drawing still shows the nail/], [/^Hold a lighted splint/, /^Watch the gas tests\. Do not try/]]) { const at = (s.lv.captions.find(c => said.test(c[1])) || [])[0]; if (at == null) continue;   // the film has its new sentence
    const n = (s.fnotes || []).find(x => x.from <= at + .1 && x.to > at + 3); assert.ok(n && line.test(n.t), String(said)); assert.ok(s.stops.every(x => !(s.lv.times[x.id] > n.from && s.lv.times[x.id] < n.to)), 'gone before a question'); } });
test("Lan's home is on the picture before the question about it, and not during it (E103)", () => {
  const s = L(28, '6.7'), n = s.fnotes[0]; assert.ok(n.t.includes(s.rd.paras[0].split('.')[0])); assert.ok(n.from > 20 && n.to - n.from > 20 && n.to < s.lv.times[s.stops[0].id]); });
// Independent check, 25 Dec 2026 (E22-E102 and the same kind elsewhere in English): a rule or a fact that is wrong or too wide, right English that is called a mistake, an answer nobody has asked for.
// Each waits for its new sentence in the guide's voice; until then the picture says the right thing in those seconds (film_cards.py note(said=)), and the line goes by itself with the repaired film.
const WAIT = `21 3.2 No, I can't fly.
21 5.4 Yes, they are.
21 6.2 Yes, I am.
21 9.4 No, it doesn't.
22 6.4 Yes, they do.
22 8.3 A very tall house with many homes.
22 8.4 No, it won't.
23 3.2 Leo writes: They see a tent under a tree.
23 5.3 We need Some.
23 5.6 Leo writes: This page was written with Linh.
24 1.1 Mai has two cousins, but Leo has ten.
24 3.6 We need of.
24 7.5 Leo writes: Why does the emu cut its wings?
25 6.5 We need would.
25 6.6 The script was written by Kim.
26 1.6 Also it is my grandmother's name is wrong here: also does not start the sentence.
26 2.4 We always say was born.
26 4.4 Furthermore: also; and more importantly.
26 4.4 Furthermore means also, and more importantly.
26 4.4 Furthermore adds another, more important reason.
26 6.1 Interested always goes with in.
26 6.3 There is almost no gravity on the space station.
26 6.3 There is no gravity on the space station.
26 7.5 We say thank you for the reason, not thank you to.
26 9.6 Go becomes gone.
27 1.2 A short word with one vowel and one consonant: double the consonant.
27 3.2 You can see the gold in the sandals, so made of.
27 4.6 Surprisingly, wood becomes harder in salt water.
27 4.6 And: Surprisingly, wood gets harder under water.
27 5.1 After prepositions like at, in, on, of and for, we always use the i n g form.
27 5.5 Double the last letter after one vowel.
27 7.2 Interested always takes in.
27 7.3 Not the i n g form: It's hard reading is wrong.
27 7.3 After It's hard, we use to plus the verb.
27 7.4 Enjoy is always followed by the i n g form.
27 8.4 Neither of them like is a common mistake.
27 8.4 Neither of them plus a singular verb: likes.
27 9.1 Live moves back to lived.
28 3.5 Five million, no s.
28 6.1 Ha Noi isn't as hot as Ho Chi Minh City.
28 7.3 And: She insisted on helping.
28 7.6 After said, use the past perfect.
28 7.6 I had been busy.
28 8.1 He hasn't started it yet.
28 9.7 Special for is wrong.
28 9.7 Special to me.
29 2.9 After the verb.
29 2.9 We need the adverb after the verb.
29 2.9 Put them after the verb.
29 3.7 While we were cycling.
29 6.3 Can moves back to could.
29 7.4 In reported speech, has been becomes had been.
29 8.1 It often rains.
29 8.4 Not to plus infinitive.
29 8.4 Stopped buying.
29 9.4 The tense moves back.
29 9.4 He was very happy.`.split('\n').map(x => /^(\d+) ([\d.]+) (.*)$/.exec(x)).map(([, st, id, say]) => ({ st: +st, id, say }));
test('while the voice says something wrong the picture says the right thing (E22-E102)', () => {
  for (const { st, id, say } of WAIT) { const s = L(st, id), at = s.lv.captions.filter(c => c[1] === say).map(c => c[0]); if (!at.length) continue;   // the film has its new sentence
    assert.ok(at.some(t => (s.fnotes || []).some(n => n.from <= t + .1 && n.to >= t + 1.7)), `${st} ${id}: no line on the picture while the film says "${say}"`); } });
test('a line on the picture can be read in its time, stands alone and is gone before a question', () => {
  for (const { st, s } of S) (s.fnotes || []).forEach((n, i, all) => { const at = `${st} ${s.id} "${n.t}"`; assert.ok(n.t.split(/\s+/).length <= 3.2 * (n.to - n.from), `${at}: too long for ${(n.to - n.from).toFixed(1)} s`);
    assert.ok(!all[i + 1] || all[i + 1].from >= n.to, `${at}: two lines at once`); assert.ok(!Object.values(s.lv.times).some(t => t > n.from && t < n.to), `${at}: still there while a question is asked`); }); });
test('what those films say wrong stands nowhere else in the lesson', () => {
  const gone = /wood (?:gets|becomes) harder|very tall house with many homes|and more importantly|Leo has ten\b|(?:is|was|almost) no gravity on the space station|written by Kim\.|keep, mention, spend time, stop|Neither of them like spicy|said she has been helped|[Ee]arly teens[^"]{0,30}12 to 14|12–14(?:"| → early teens)/;
  for (const { st, s } of S) if (st > 20) for (const p of ['lesson', 'vocab', 'stops', 'req', 'prac', 'adv', 'more', 'reserve']) { const m = gone.exec(JSON.stringify(s[p] || '')); assert.ok(!m, `${st} ${s.id} ${p}: ${m}`); }
  assert.ok(!L(28, '9.7').stops.some(x => /special ___ me/.test(x.q.prompt) && x.q.options.some(o => o.t === 'for')), '"special for me" is English, too'); });
test('every line, look and card of film_cards.py stands in the lesson files (after a rebuild or a merge: run it again)', () => { const r = spawnSync('python3', [R + '../content/authoring/film_cards.py', '--check'], { encoding: 'utf8' }); assert.equal(r.status, 0, r.stderr); });
// two viewers of the repaired films, 25 Dec 2026 (M62, M66, M70 and the same in ten other lessons)
test('a question that sends the learner to a table, a graph or a key brings it along, because the film is hidden while a question is open (HIDDEN-TABLE-01)', () => {
  const NAMES = /\b(?:use|look at|read|from) the (?:['‘“]?\w+['’”]?[ -]){0,3}?(?:tables?|graphs?|charts?|diagrams?|pictures?|keys?|curves?|column|row)\b/i, HERE = ['s9u09v2k7q'], Q = {}; let n = 0;   // HERE: the numbers stand in the question itself
  for (const { st, s } of S) for (const x of s.stops || []) for (const q of [x.q, x.twin]) if (q) { Q[q.id] = q; const says = [q.prompt, q.hint, ...(q.mis || []).map(m => m[1]), ...(q.options || []).map(o => o.fb), ...(q.errs || []).map(e => e.fb)].find(t => NAMES.test(t || ''));   // the hint "Read the 'made from' column." and "Look at the bar chart." had nothing to look at (26 Dec 2026)
    if (says && !HERE.includes(q.id)) { n++; assert.ok(q.fig || q.data || q.pic || x.look || x.clip, `${st} ${s.id} ${q.id}: "${says}"`); } }
  assert.ok(n > 14, `${n} questions`);
  const read = (id, v, k = 0) => { const p = Q[id].fig.series[0].pts, i = p.findIndex((a, j) => j && (a[k] - v) * (p[j - 1][k] - v) <= 0), [a, b] = [p[i - 1], p[i]]; return +(a[1 - k] + (b[1 - k] - a[1 - k]) * (v - a[k]) / (b[k] - a[k])).toFixed(6); };   // k = 1: from the upright axis
  for (const [id, v, k, is] of [['m7u11s4k02', 18, 1, 20], ['m6u15s2k04', 6, 0, 112], ['p6u01s2v3', 4, 0, 42], ['s7u08v4k4q', 7, 1, 20], ['s8u09v2k3q', 15, 0, 150], ['k9u08s2k02', 30, 0, 24]]) { assert.equal(read(id, v, k), is, id); if (Q[id].type === 'num') assert.equal(Q[id].answer, is, id); }
  for (const [id, row] of [['m4u04s2k02', '6'], ['m3u16s2k02', 'heads']]) assert.equal(Q[id].fig.rows.find(r => r[0] === row)[1].match(/[|/]/g).length, Q[id].answer, id);
  assert.equal(Q.m7u16s1k02.data.rows.reduce((a, r) => a + +r[3], 0), Q.m7u16s1k02.answer); });
test('a question of a Maths film brings its numbers along, in its words or in a figure, because the film is hidden while a question is open (HIDDEN-NUMBER-01)', () => {
  // no numbers to work with: how to write the answer, and weeks, rows or times of day, which only name a number that the film shows
  const FORM = /Give your answer as a fraction[^.]*\.|Type \/ between the two numbers\.|Write it like [^.]*(?:\.\d+)?\.|Use the 24-hour clock[^.]*\.|Write three figures[^.]*\. ?\d*\.?|\([12] d\.p\.\)|\b(?:pattern|week|row|day|lap|step) \d+(?: to (?:week )?\d+)?\b|\b\d+ [ap]\.?m\b/gi;
  const NUM = /\d+(?:[.,:]\d+)*|[½¼¾⅓⅔⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞]|\b(?:two|three|four|five|six|seven|eight|nine|ten|half|quarter|third)\b/gi;
  const ONE = { 13: '4.2-k1* 4.2-k2* 4.2-k3* 4.2-k4* 5.1-k2 5.1-k3 7.1-k3* 7.1-k4* 7.2-k4* 8.1-k3 8.2-k2* 8.2-k3 8.2-k4* 12.1-k2 12.1-k3 12.2-k2 12.2-k4 12.3-k2* 12.3-k4 14.1-k2* 15.1-k4 17.1-k2* 17.1-k3* 17.1-k4*', 14: '1.3-k4 2.1-k3 5.1-k2 5.1-k3 6.1-k2* 6.2-k1* 6.2-k2* 6.2-k3* 6.2-k4* 8.3-k1 8.3-k2 11.2-k3 12.1-k2* 12.1-k3* 12.1-k4* 12.2-k4* 15.2-k4 16.1-k4', 15: '1.2-k1 1.2-k2 1.2-k3 2.1-k2* 2.2-k2* 2.2-k3* 2.2-k4* 3.2-k2 3.2-k3 3.2-k4 3.3-k4* 4.2-k2 6.1-k2* 6.1-k4* 6.2-k2* 6.2-k3* 6.2-k4* 7.2-k2 7.2-k3 8.2-k3 10.1-k4* 10.2-k4 12.1-k4 14.1-k4', 16: '1.2-k2 1.2-k3 1.2-k4 2.2-k1 2.2-k2* 2.2-k3 2.2-k4 5.2-k2 5.2-k4 5.3-k1 5.3-k2* 5.3-k4* 6.3-k4 7.2-k2 7.2-k4 9.1-k4 10.3-k2 11.1-k2* 11.1-k3 11.1-k4* 11.2-k4 13.1-k3 13.2-k2* 13.2-k4*', 17: '1.6-k1 1.6-k2 5.1-k3 5.1-k4 5.2-k1 5.2-k4 5.3-k3 8.1-k1* 8.1-k2* 8.1-k3* 8.2-k3 8.3-k3 8.4-k1* 8.4-k2* 10.1-k3 10.2-k2 13.2-k2 13.2-k3 13.3-k1 15.1-k1 15.1-k2 15.1-k3 15.2-k2 15.2-k4 15.4-k2 15.4-k3 15.5-k2 15.5-k4 16.3-k1 16.3-k4', 18: '1.1-k2 1.2-k3 1.3-k2 1.3-k3 1.4-k1 1.4-k3 1.4-k4* 2.3-k1 2.3-k4 2.4-k2 2.6-k3 3.2-k2 5.1-k1 5.1-k4 5.2-k4* 5.3-k4 8.1-k3* 8.2-k2* 8.2-k3 8.2-k4 8.3-k2* 8.3-k4 9.1-k1 10.2-k2 10.2-k4 13.1-k2 13.1-k4 13.2-k1 14.1-k2 14.1-k4 15.3-k4 15.4-k2* 15.4-k4* 16.4-k4', 19: '1.3-k1 1.3-k2 1.3-k4 2.1-k2 2.1-k3 2.1-k4 2.2-k2* 2.2-k4 2.3-k2* 2.3-k3 2.6-k2* 2.6-k3 2.6-k4 3.3-k3 3.4-k1 5.1-k3 5.2-k2* 5.2-k3* 5.2-k4 5.3-k1* 5.3-k2* 5.3-k3 5.3-k4 5.4-k2 5.4-k3* 5.4-k4 7.1-k4 7.3-k3 7.3-k4 8.1-k3 9.3-k4 12.4-k1 14.3-k1 14.3-k2* 14.3-k3*' };   // read one by one: one number is enough ("Round 2.5 to the nearest whole number."), or none at all (*: "Faces on a cube?")
  const Q = {}; let n = 0; for (const { st, s } of S) if (st > 12 && st < 20) for (const { id, q } of s.stops || []) { Q[q.id] = q; if (!/^(?:num|short|expr)$/.test(q.type) || q.fig || q.data) continue; n++;
    const has = (q.prompt.replace(FORM, ' ').replace(/(?<=\d)[ , ](?=\d{3}\b)/g, '').match(NUM) || []).length; assert.ok(has > 1 || ONE[st].split(' ').includes(has ? id : id + '*'), `${st} ${id}: can "${q.prompt}" be answered without the film? Say its numbers, or show them in a figure.`); }
  assert.ok(n > 850, `${n} questions`);
  const f = id => Q[id].fig || Q[id].data, sum = a => a.reduce((x, y) => x + +y, 0), row = (id, name) => f(id).rows.find(r => r[0] === name), marks = t => sum([...t].map(c => ({ '𝍸': 5, '|': 1 })[c] || 0)), at = (id, ...names) => sum(names.map(x => (f(id).values || f(id).counts)[f(id).labels.indexOf(x)]));
  const edge = C => sum(C.map(([x, y]) => [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([a, b]) => !C.some(c => c[0] === x + a && c[1] === y + b)).length)), leaves = (id, side) => f(id)[side].flatMap((l, i) => l.map(d => f(id).stems[i] * 10 + d)), mid = a => (a[(a.length - 1) >> 1] + a[a.length >> 1]) / 2;
  for (const [id, v] of [['m3u07s1k02', marks(row('m3u07s1k02', 'sparrow')[1])], ['m3u07s2k02', marks(row('m3u07s2k02', 'mango')[1])], ['m4u10s1k02', sum(f('m4u10s1k02').rows.map(r => r[2]))], ['m5u12s2k02', sum(f('m5u12s2k02').rows.map(r => r[1]))],
    ['m4u14s1k02', f('m4u14s1k02').cells.length], ['m4u14s1k03', edge(f('m4u14s1k03').cells)], ['m5u14s1k02', edge(f('m5u14s1k02').cells)], ['m5u14s2k02', f('m5u14s2k02').cells.length], ['m4u16s2k02', at('m4u16s2k02', '4')], ['m4u16s2k03', sum(f('m4u16s2k03').counts)],
    ['m5u04s1k02', at('m5u04s1k02', '4')], ['m5u12s1k02', at('m5u12s1k02', 'rice', 'salad')], ['m7u16s2k02', at('m7u16s2k02', 'Sat boys', 'Sat girls')], ['m8u16s3k02', mid(leaves('m8u16s3k02', 'right'))], ['m9u15s3k02', leaves('m9u15s3k02', 'right')[0]], ['m9u15s3k03', mid(leaves('m9u15s3k03', 'left'))],
    ['m9u15s1k03', sum(f('m9u15s1k03').series[1].pts.map(p => p[1]))], ['m9u12s1k03', +(1 - sum(f('m9u12s1k03').rows.slice(0, 3).map(r => r[1]))).toFixed(6)]]) assert.equal(v, Q[id].answer, id); });
// an independent reader of 269 pause questions, 26 Dec 2026
test('the words of a Maths film question: no page to read on, no example that gives a part of the answer, simplest form only from Stage 5 on, a percentage with its sign; 46 choice questions bring what they need (FILM-WORDS-01)', () => {
  const G = w.GradeCore, parts = x => (x.match(/\d+/g) || []).map(Number); let n = 0, like = 0;
  for (const { st, s } of S) if (st > 12 && st < 20) for (const { id, q } of s.stops || []) { const p = q.prompt, at = `${st} ${id}: "${p}"`; n++;
    assert.doesNotMatch(p, /before you read on/i, at); if (st < 15) assert.doesNotMatch(p, /simplest form/i, at);
    if (q.type === 'num' && /per ?cent/i.test(p)) assert.ok(G.grade(q, { v: `${q.answer}%`, u: '×' }).ok, `${at} refuses "${q.answer}%"`);
    const ex = q.type === 'short' && (p.match(/(?:\blike|e\.g\.) ([^?]*\d[^?]*?)\.?$/) || [])[1]; if (!ex) continue; like++;
    const a = parts(q.accept.find(x => x[0] !== '/')), e = parts(ex); assert.ok(!(a.length === e.length && a.some((v, i) => v === e[i])), `${at} gives a part of the answer away`); }
  assert.ok(n > 1300 && like > 20, `${n} questions, ${like} examples`);
  const CHOICE = { 13: '6.2-k1 10.1-k1 13.2-k3 13.2-k4 14.1-k1 14.2-k1 15.1-k1 17.2-k1 17.2-k3', 14: '1.1-k2 2.1-k1 4.1-k1 7.1-k1 10.1-k3 10.2-k3 11.1-k1 11.2-k1 15.1-k1 18.1-k1', 15: '6.2-k1 7.1-k1 13.2-k1 16.1-k1 17.1-k1', 16: '1.1-k1 1.2-k1 2.3-k1 3.1-k1 6.3-k1 10.1-k1 10.3-k1 14.1-k1 17.1-k3', 18: '12.3-k1 14.3-k1 14.4-k1 16.2-k1 16.4-k1 16.6-k1', 19: '2.2-k1 3.3-k1 4.2-k1 13.4-k1 15.1-k4 15.3-k4 15.4-k3' };
  for (const [st, ids] of Object.entries(CHOICE)) for (const id of ids.split(' ')) { const q = L(+st, id.split('-')[0]).stops.find(x => x.id === id).q; assert.ok(q.hint && q.reason && q.options.every(o => o.ok || o.fb) && (q.fig || q.data || q.prompt.length > 45), `${st} ${id}: "${q.prompt}"`); } });
test('a Maths film question names the unit of its answer: the right number with the unit that the film says is taken (UNIT-LEFT-OUT-01)', () => {
  const OTHER = ['13 3.1-k4', '16 15.1-k3', '17 11.2-k2', '17 15.2-k4', '17 15.3-k3', '19 5.5-k3', '19 11.2-k1'];   // the same number stands there for another thing
  const UNIT = '(?:square |cubic )?(?:(?:centi|kilo|milli)?metres?|units?)(?: per (?:hour|second))?|squares|(?:kilo)?grams?|(?:milli)?litres?(?: per minute)?|degrees|percent|dollars|euros|seconds|minutes|hours|days|weeks|gigabytes'; let n = 0;
  for (const { st, s } of S) if (st > 12 && st < 20) for (const { id, q } of s.stops || []) { if (q.type !== 'num' || OTHER.includes(`${st} ${id}`)) continue;
    const said = s.lv.captions.filter(c => c[0] > s.lv.times[id]).slice(0, 5).map(c => c[1]).join(' ').replace(/(?<=\d)[, ](?=\d{3}\b)/g, '').replace(/\b(?:minus|negative) (?=\d)/gi, '-').replace(/per cent/g, 'percent');
    for (const m of said.matchAll(new RegExp(`(?<![\\d.])${String(q.answer).replace('.', '\\.')} (${UNIT})\\b`, 'gi'))) { n++; assert.ok(w.GradeCore.grade(q, { v: m[0], u: '×' }).ok, `${st} ${id}: "${q.prompt}" refuses "${m[0]}"`); } }
  assert.ok(n > 180, `${n} answers with a unit`); });
test('English 1 and 2: an answer to say comes right after its question, or its question stands on the picture (E22)', () => {
  let n = 0; for (const { st, s } of S) if (st === 21 || st === 22) (s.lv?.chapters || []).forEach(([a, name], i, ch) => { if (name !== 'Say it with me') return; const c = s.lv.captions, one = c.find(x => x[0] >= a), before = c.filter(x => x[0] < a).pop(); if (!/^(?:Yes|No), /.test(one[1])) return; n++;
    assert.ok(/^(?:Is|Are|Do|Does|Did|Can|Could|Will|Would|Have|Has|Was|Were|Shall|May) .*\?$/.test(before[1]) || (s.fnotes || []).some(x => x.from <= one[0] + .1 && x.to >= one[0] + 8 && /\?$/.test(x.t)), `${st} ${s.id} at ${one[0]}: "${one[1]}" after "${before[1]}"`); }); assert.ok(n > 5, `only ${n} answers`); });
// outside check, 25 Dec 2026 (M60-M86, S36): the voice stays until it is recorded again, so the picture completes it
test('a Maths rule has its condition: on the picture while the voice leaves it out, and in our own explanation (RULE-LIMIT-01)', () => {
  const RULES = [[/\b(?:multiplying|dividing|times|divide)(?! \d).*\b(?:(?:(?:less|smaller) than 1|between 0 and 1|proper fraction)\b.*\b|makes (?:a number |the number |it )?)(?:bigger|smaller)\b/i, /positive/i], [/divided by itself is 1\b/i, /except 0|non-zero/i], [/do the same to the top/i, /same number/i], [/less than 1\b.*negative power/i, /positive/i]];
  let n = 0; for (const { st, s } of S) if (st > 10 && st < 20) for (const [rule, limit] of RULES) {
    ((s.lv || {}).captions || []).forEach(([t, x], i, C) => { if (!rule.test(x) || limit.test((C[i - 1] || [0, ''])[1] + x)) return; n++; assert.ok((s.fnotes || []).some(l => l.from <= t + .2 && l.to >= t + 2 && limit.test(l.t)), `${st} ${s.id} at ${t} s: ${x}`); });
    for (const b of s.lesson || []) for (const x of [...(b.p || []), ...(b.p2 || [])]) if (rule.test(x)) assert.match(x, new RegExp(limit.source + '|proper fraction by a whole number', 'i'), `${st} ${s.id}, explanation`); }
  assert.ok(n > 15, `${n} spoken rules`); });
test('the question after "The duck goes in the middle" has a picture without the duck, and says so (M60)', () => { const s = L(11, '7.2'), q = s.stops[1].q; assert.ok(!q.fig.ab.length && /^The duck goes away\./.test(q.prompt) && q.tap.show === q.prompt && s.fnotes[0].t === 'The duck goes away.' && s.fnotes[0].to < s.lv.times['7.2-k2']); });
test('the questions that close a unit are called a review of the unit (S36)', () => {
  let n = 0; for (const { st, s } of S) if (st > 6 && st < 10) { const C = (s.lv || {}).captions || [], i = C.findIndex(c => /your turn to shine/i.test(c[1])); if (i < 0) continue; n++;
    const q = C.slice(i).find(c => /^Question 1/.test(c[1]))[0], l = (s.fnotes || []).find(x => x.t.startsWith(`Unit ${parseInt(s.id)} review`)); assert.ok(l && l.from <= C[i][0] + .1 && l.to < q, `${st} ${s.id}`); }
  assert.ok(n > 35, `${n} films`); });
// two viewers of the repaired films, 25 Dec 2026 (S18, S24, S32, S38, S41-S43): the right answer in the learner's own words was marked wrong (freer() in film_cards.py)
test("Science 7-9 and Maths 3-9: a typed answer in the learner's own words is right, another answer or a denial is not; Maths asks for the exact value, so not \"about\" (RIGHT-REFUSED-01, DENIED-RIGHT-01)", () => {
  const G = w.GradeCore, n = [0, 0];
  for (const { st, s } of S) if (st > 6 && st < 10 || st > 12 && st < 20) for (const { q } of s.stops || []) if (q.type === 'short' && !q.says) { const maths = +(st > 9), a = q.accept.find(x => x[0] !== '/'), at = `${st} ${s.id} ${q.id}`; n[maths]++;
    for (const t of [a, `${a}.`, `= ${a}`, `It is ${a}`, `It’s ${a}.`, `The answer is ${a}`]) assert.ok(G.grade(q, t).ok, `${at}: "${t}" is refused`);
    for (const t of [`not ${a}`, `It is not ${a}`, `It isn't ${a}`]) assert.ok(!G.grade(q, t).ok, `${at}: "${t}" is taken`);
    for (const t of [`about ${a}`, `It is about ${a}`]) assert.equal(G.grade(q, t).ok, !maths, `${at}: "${t}"`);
    for (const [no] of q.mis || []) for (const b of no) if (b[0] !== '/') for (const t of [b, `${a} and ${b}`, `${b} or ${a}`]) assert.ok(!G.grade(q, t).ok, `${at}: "${t}" is taken`); }
  assert.ok(n[0] > 280 && n[1] > 60, `${n} typed answers`);
  for (const [st, id, k, yes, no] of [[7, '7.1', 2, ['six', '6.0', 'about 6'], ['5.5', '60', '7']], [7, '14.2', 3, ['12½', '12 1/2 hours', '12 and a half hours', '12 hours 30 minutes'], ['12', '12 hours', '24', '125', '12.5 minutes']], [7, '14.2', 4, ['4', '4.0 m', 'four metres'], ['3.8', '6', '40']],
    [8, '1.3', 1, ['eight hours', 'about 8 hours', '8 to 10 hours'], ['5 hours', '18', '8 minutes']], [8, '10.1', 7, ['1,700 m', '1 700', '1700 meters'], ['170', '17', '1.7 m']], [8, '14.2', 1, ['the force of gravity', 'gravitational pull'], ['friction', 'the Sun']], [7, '6.4', 6, ['steel, not aluminium', 'not aluminium but steel'], ['aluminium, not steel', "it doesn't pull out the steel"]], [7, '7.2', 6, ['argon does not react', 'because it is not reactive'], ['it is not unreactive']], [7, '7.3', 4, ['It is not a metal'], ['it is not a non-metal', 'a metal']],
      [7, '1.2', 7, ['by 6 seconds', '6 seconds faster', 'He improved by 6 sec'], ['6 minutes', 'more than 6 seconds', 'twenty six']], [7, '2.3', 2, ['105 cm squared', '105 square cm'], ['105 cm³']], [7, '3.4', 7, ['x400', '400 times bigger'], ['x40', '50']], [7, '6.2', 4, ['100oC', '100 degrees Celsius', 'at 100° Celsius'], ['100 °F', 'more than 100 °C']], [7, '8.3', 5, ['pH3', 'the acid with pH 3'], ['pH 6']],
      [7, '7.1', 6, ['only hard', 'hard, not strong'], ['strong because it is hard', 'hard, strong too']], [7, '10.4', 7, ['still 70 kg', '70 kg on the Moon'], ['a sixth of 70 kg', 'less than 70 kg']], [8, '8.3', 3, ['18 N to the right'], ['18 N left', 'left 18 N']], [8, '6.1', 4, ['it turns into rust'], ['no rust']], [9, '10.2', 2, ['it stays the same'], ['almost the same']], [9, '14.1', 1, ['66 million years ago'], ['66 billion']],
      [8, '14.1', 1, ['No we see the past', 'not as they are now, as they were in the past'], ['not in the past but now']], [9, '10.5', 4, ['wind', 'a windier day', 'hotter air', 'less humidity', 'a larger surface area'], ['no wind', 'lower temperature', 'humid air', 'window', 'photosynthesis']], [9, '1.2', 1, ['it carries minerals', 'food is carried in water'], ['carrot']], [9, '5.4', 7, ['simple covalent'], ['giant molecular']], [9, '3.5', 6, ['a scar', 'the language you speak'], ['eye colour']], [9, '5.1', 6, ['chemical bonds'], ['chemical reactions']], [9, '13.1', 5, ['in the mantle', "the Earth's mantle"], ['crust', 'in the core']],
    [13, '2.3', 1, ['3.75 dollars', '$3,75'], ['$37.5', '$3.7']], [14, '5.1', 3, ['1, 18, 2, 9, 3, 6', 'They are 1, 2, 3, 6, 9 and 18'], ['1, 2, 3, 6, 9', '1, 2, 3, 4, 6, 9, 18', '18, 36, 54']], [15, '13.1', 2, ['3 to 2'], ['2:3', '2 to 3']], [15, '16.2', 1, ['London time is 12:00'], ['00:00']], [18, '1.1', 1, ['7 and 13', '7 × 13 = 91'], ['7 ÷ 13', '1 × 91']],
    [18, '1.1', 2, ['5² × 2²'], ['2² + 5²', '4 × 25']], [18, '1.3', 2, ['-12, 12', '+12 and −12', 'x = ±12'], ['12', '12 and 12']], [18, '14.1', 2, ['270 degrees', 'The bearing is 270°'], ['27', '090']], [18, '14.2', 3, ['B(4, 4)', 'B is (4, 4)', 'x = 4, y = 4'], ['B(2, 4)']], [19, '9.1', 1, ['21 and 28'], ['28, 21', '21 or 28']]]) {
    const q = L(st, id).stops[k - 1].q; for (const t of yes) assert.ok(G.grade(q, t).ok, `${st} ${id}: "${t}" is refused`); for (const t of no) assert.ok(!G.grade(q, t).ok, `${st} ${id}: "${t}" is taken`); }
  const all = L(8, '9.2').reserve.find(q => q.id === 's8u09s2f1'); for (const [t, ok] of [['in all directions', true], ['everywhere', true], ['small', false], ['wall', false], ['called', false]]) assert.equal(G.grade(all, t).ok, ok, t); });   // a pattern found inside another word
// 26 Dec 2026: "It 'hosts' the virus.", "Ligaments join bone to bone. Tendons join muscle to bone.", "Factors of 27: 27, 9, 3, 1.": the second try was only copying
test('Science 7-9 and Maths 3-9: neither the hint nor the words for a wrong answer say the right one; the marker itself reads them, one to four words at a time (HINT-TELLS-01)', () => {
  const LEFT = { 'the same word for the same thing': '7 1.3 k4 inflammable', '"vertebra" is the root, not the answer': '7 4.4 k3 hint', 'a word of the question, in the same sense': '7 3.2 k2 hint, 7 4.4 k1 hint, 8 1.1 k5 hint, 8 9.5 k5 in the lungs, 9 2.1 k5 1.5', 'how the fish looks, not where to aim': '8 10.3 k5 hint', '"night" is one letter from "light"': '9 3.4 k4 hint',
    'the film gives this rule only after the question': '8 4.1 k5 hint', '"two halves", "three edges" count something else': '13 17.1 k3 hint, 13 17.1 k4 hint, 14 6.2 k3 hint, 14 6.2 k4 hint, 15 2.2 k2 hint, 19 14.3 k1 9', 'the question in other words: three friends, a half each': '16 14.2 k1 hint' }, G = w.GradeCore, told = []; let n = 0;
  for (const { st, s } of S) if (st > 6 && st < 10 || st > 12 && st < 20) (s.stops || []).forEach(({ q }, i) => { if (!/^(?:short|cloze|num|expr)$/.test(q.type) || q.says) return; n++; const own = ` ${q.prompt} ${(q.text || '').replace(/\{\d\}/g, '')} `.replace(/[^a-z\d.]+/gi, ' ');
    const fits = t => q.type === 'cloze' ? q.blanks.some(b => G.typedOk(t, b)) : G.grade(q, q.type === 'num' ? { v: t, u: q.unit } : t).ok, runs = t => { const W = t.replace(/\.(?=\s|$)|[^\w\s.%/°²³₂+−-]/g, ' ').trim().split(/\s+/); return W.flatMap((_, a) => [1, 2, 3, 4].map(k => W.slice(a, a + k).join(' '))); };
    for (const [who, t, no = []] of [['hint', q.hint || ''], ...(q.mis || []).map(m => [m[0][0], m[1], m[0]]), ...(q.errs || []).map(e => [e.v, e.fb || ''])])
      if (runs(t).some(r => !/^(?:no|not|never|cannot|yes)\b/i.test(r) && fits(r) && !(/\d/.test(r) && own.includes(` ${r.match(/[\d.]+/)[0]} `)) && !no.includes(r.toLowerCase().replace(/^the /, '')))) told.push(`${st} ${s.id} k${i + 1} ${who}`); });   // a number of the question; the learner's own word, which is right in another gap
  assert.ok(n > 1300, `${n} questions`); assert.deepEqual(told.sort(), Object.values(LEFT).join(', ').split(', ').sort(), 'the words give the answer away: say where to look instead, or write down here why it may stay'); });
// 26 Dec 2026: in 17 lessons the voice said "Pause and decide: how could you get the salt back?" and the page asked about iron filings
test('Science 7-9: the question that opens asks what the voice has just asked (VOICE-ASKS-01)', () => {
  const LEFT = { '7 1.3 s7u01v3k3': 'the voice asks it one sentence earlier', '8 8.2 s8u08v2k5': 'the first half; question 6 asks the second', '8 10.5 s8u10v5k1': 'question 2, three seconds later, asks it', '9 9.3 s9u09v3k1': 'question 2, three seconds later, asks it',
    '8 9.3 s8u09v3k5': 'open: one more example', '8 11.3 s8u11v3k5': 'open: one more device', '8 12.1 s8u12v1k7': 'open: your home', '9 4.1 s9u04v1k3': 'open: another element', '9 5.2 s9u05v2k7': 'open: one more substance',
    '9 5.4 s9u05v4k7': 'the structure is the reason', '9 8.3 s9u08v3k7': 'asks whether the pattern holds; its reason explains it', '9 14.2 s9u14v2k7': 'word for word; the voice says it in two sentences' }, other = [];
  for (const { st, s } of S) if (st > 6 && st < 10) { const C = s.lv.captions, Q = s.stops.map(x => [s.lv.times[x.id], x.id, x.q]).concat((s.cards || []).map(c => [c.t, 'card', c.qs[0]])).sort((a, b) => a[0] - b[0]);
    C.forEach(([t, x], i) => { const m = /^(?:Predict|Can you predict|Pause and \w+)\b[:,]?\s*(.*)/.exec(x), n = Q.find(z => z[0] >= t - .3 && z[0] < t + 14); if (!m || !n || /own words/.test(x) || /PREDICT|Predict:/.test(n[2].prompt)) return;
      const q = n[2], ask = key(m[1].length > 12 ? m[1] : C[i - 1][1]).filter(w => !/^(?:what|which|how|why|who|where|would|will|could|can|do|doe|after|before)$/.test(w)), page = key([q.prompt, q.text, ...(q.pairs || []).flatMap(p => [p.l, p.r]), ...(q.options || []).map(o => o.t)].join(' ')); if (ask.filter(w => page.includes(w)).length < ask.length * .4) other.push(`${st} ${s.id} ${n[1]}`); }); }
  assert.deepEqual([...new Set(other)].sort(), Object.keys(LEFT).sort(), 'the page asks something else: change the question or put a card before it, or write down here why it stays'); });
// 26 Dec 2026: "Match each scientist to the discovery" wanted Rosalind Franklin's X-ray images two seconds before the voice named her
test('Science 7-9: a question asks only what the film has said by then (ASK-BEFORE-TOLD-01)', () => {
  const LEFT = { 'a prediction': '7 3.3 k3', 'the end of a unit, and an earlier lesson of it says so': '7 4.5 k7, 7 8.4 k7, 7 13.4 k6, 7 13.4 k7, 8 4.2 k7, 8 6.4 k7, 8 14.3 k6, 9 3.5 k6, 9 10.5 k5, 9 10.5 k6, 9 11.4 k6, 9 13.4 k8',
    'only one pair is new, and it is the one left over': '7 8.2 k2, 7 14.3 k5, 8 5.1 k1, 9 3.3 k3, 9 5.3 k5, 9 6.1 k3', 'said before in other words, or the name says it': '7 3.3 k2, 7 4.5 k4, 7 6.1 k1, 7 6.6 k2, 7 11.3 k1, 8 9.3 k2, 8 9.5 k2, 8 12.1 k4, 9 5.4 k4' }, late = new Set();
  for (const { st, s } of S) if (st > 6 && st < 10) s.stops.forEach(({ id, q }, i) => { const t = s.lv.times[id], C = s.lv.captions, own = key([q.prompt, q.text].join(' ')), plain = a => a.find(x => x[0] !== '/') || '';
    const said = key([...C.filter(c => c[0] < t).map(c => c[1]), ...(s.fnotes || []).filter(l => l.to <= t).map(l => l.t)].join(' ')), later = key(C.filter(c => c[0] >= t).map(c => c[1]).join(' '));
    for (const p of [...(q.pairs || []).map(p => `${p.l} ${p.r}`), ...(q.blanks || []).map(plain), ...(q.type === 'short' ? [plain(q.accept)].filter(a => !/^\W*\d/.test(a)) : [])]) { const k = key(p).filter(x => !own.includes(x)), miss = k.filter(x => !said.includes(x) && later.includes(x));
      if (miss.length && miss.length >= .34 * k.length) late.add(`${st} ${s.id} k${i + 1}`); } });
  assert.deepEqual([...late].sort(), Object.values(LEFT).join(', ').split(', ').sort(), 'the film says it only after the question: ask what has been said, or put a line or a look before it, or write down here why it stays'); });
test('the example that shows how to type an answer tells no part of it, in every typed Maths question (EXAMPLE-ANSWER-01)', () => {
  const num = s => (String(s).match(/\d+(?:\.\d+)?/g) || []), bad = [];
  const go = q => { if (Array.isArray(q)) return q.forEach(go); if (!q || typeof q !== 'object') return; Object.values(q).forEach(go);
    if (q.type !== 'short' || !q.prompt) return; const m = q.prompt.match(/\b(?:like|e\.g\.)\s+([^()?]*?\d[^()?]*?)(?:\)|\.\s*$|\.\s|$|\?)/i), key = (q.accept || []).find(a => a[0] !== '/'); if (!m || !key) return;
    const own = /10\^/.test(m[1]) ? x => x !== '10' : () => true; if (num(m[1]).filter(own).some(x => num(key).includes(x))) bad.push(`${q.id}: ${m[1]} / ${key}`); };
  for (const f of fs.readdirSync(new URL('../web/content/', import.meta.url)).filter(f => /^stage1[3-9]-unit\d+\.json$/.test(f))) go(JSON.parse(fs.readFileSync(new URL('../web/content/' + f, import.meta.url))).sections);
  assert.deepEqual(bad, []);
});
// an independent reader, 26 Dec 2026: "B: whole" stood on top of "A: crushed", and the question asks for line A; the same in 19 more of 1,250 graphs
test('two lines that end close to each other do not have their names on top of each other (NAMES-OVER-01)', () => {
  const bad = []; let n = 0, near = 0; const go = (o, id) => { if (Array.isArray(o)) return o.forEach(x => go(x, id)); if (!o || typeof o !== 'object') return; id = o.id || id; Object.values(o).forEach(x => go(x, id));
    if (o.kind !== 'linegraph' || (o.series || []).filter(s => s.label).length < 2) return; n++; const names = o.series.filter(s => s.label).map(s => s.label);
    const at = names.map(t => { const m = [...w.AtomicFig.get('linegraph', o).svg.matchAll(/<text x="([\d.]+)" y="([\d.]+)"[^>]*text-anchor="end"[^>]*>([^<]*)</g)].filter(m => m[3] === t).pop(); assert.ok(m, `${id}: no name "${t}"`); return { t, x: +m[1], y: +m[2], w: t.length * 7 }; });
    at.forEach((a, i) => at.slice(i + 1).forEach(b => { if (a.x - a.w < b.x && b.x - b.w < a.x) { near += Math.abs(a.y - b.y) < 40; if (Math.abs(a.y - b.y) < 13) bad.push(`${id}: ${a.t} / ${b.t}`); } })); };
  for (const { s } of S) go(s); assert.ok(n > 50 && near > 0, `${n} graphs, ${near} with near names`); assert.deepEqual(bad, []); });
test('a neighbouring number never passes for the right one in a typed film question, but where a range is meant (NEAR-NUMBER-01)', () => {   // freer() took the pattern for "2 ½" for the number 2 with a unit: "2" was right for 2.5 m
  const RANGE = { '7 4.3 k2': 'about 2.6 times: 3 is near enough', '7 11.1 k7': 'a prediction', '7 14.4 k7': '365 days', '8 1.3 k1': '8 to 10 hours', '9 8.3 k3': 'read off a graph' }, G = w.GradeCore, takes = []; let n = 0;
  for (const { st, s } of S) if (st > 6 && st < 10 || st > 12 && st < 20) (s.stops || []).forEach(({ q }, i) => { if (q.type !== 'short' || q.says) return; const z = String(q.accept.find(a => a[0] !== '/')).replace(/(\d)[ ,](?=\d{3}\b)/g, '$1').match(/^[^\d-]{0,2}(-?\d+(?:\.\d+)?)(?!.*\d)/); if (!z) return; const v = +z[1]; n++;
    if ([Math.floor(v), Math.ceil(v), v + 1, v - 1, v * 10, v / 10, v * 2, v / 2].map(t => String(+t.toFixed(6))).some(t => t !== String(v) && G.grade(q, t).ok)) takes.push(`${st} ${s.id} k${i + 1}`); });
  assert.ok(n > 110, `${n} questions`); assert.deepEqual(takes.sort(), Object.keys(RANGE).sort(), 'another number is taken for the right one: mend the pattern, or write down here why a range is meant'); });
// 26 Dec 2026: "Opening a drawer is a pull" stood beside a picture whose arrow "pull" was cut off
test('stills from the films keep their repairs, and long names beside a pie chart are not cut (BOOK-EDGES-01)', () => {
  const R = new URL('../', import.meta.url); for (const [k, L] of Object.entries(JSON.parse(fs.readFileSync(new URL('content/authoring/vfig_fixes.json', R))))) { const s = fs.readFileSync(new URL(`web/library/vfig/${k}.svg`, R), 'utf8'); for (const [, b] of L) assert.ok(s.includes(b), `${k}: ${b}`); }
  const wide = t => +/viewBox="0 0 (\d+) 320"/.exec(w.AtomicFig.get('pie', { labels: ['a', t], values: [1, 2] }).svg)[1]; assert.equal(wide('did not'), 480); assert.ok(wide('hospitals, offices and data centres 12%') > 595);
});
test('Maths drawings: the parts of a power are multiplied, the label of a tall picture is inside, the decimal point is whole (POWER-BAR-01)', () => {
  const svg = f => w.window.AtomicFig.get(f.kind, f).svg, bar = (label, ...t) => svg({ kind: 'bars', rows: [{ label, segs: t.map(t => ({ t })) }] }), times = s => (s.match(/>×</g) || []).length;
  assert.deepEqual([bar('x³', 'x', 'x', 'x'), bar('(a²)⁵', ...Array(5).fill('a²')), bar('−9² = −(9²)', '9', '9'), bar('7e³ + 2e³', ...Array(9).fill('e³')), bar('3 packs', '5', '5', '5')].map(times), [2, 4, 1, 0, 0]);   // the last two are sums
  const ys = [...svg({ kind: 'bars', rows: Array.from({ length: 5 }, (_, i) => ({ label: 'row ' + i, segs: [{ t: '1' }] })) }).matchAll(/<text[^>]* y="([\d.]+)"/g)].map(m => +m[1]); assert.ok(Math.min(...ys) >= 12, String(Math.min(...ys)));
  const pv = svg({ kind: 'pvchart', cols: ['O', '.', 't'], rows: [['0', '.', '6']] }); assert.ok(pv.lastIndexOf('<circle') > pv.lastIndexOf('<rect'));   // drawn after the cell that covered half of it
});
