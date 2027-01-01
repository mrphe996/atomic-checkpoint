// Speaking is checked by one rule everywhere (web/say.js): the tap rooms of English 1-2 and "Say the word" of Science 5-6 (read), "Listen and repeat" of English 3-9 and the entry quiz (compare).
// The words count in the order of the sentence, and a phone writes "3 June" for "the third of June" (ORDER-SAID-01). Only the same word, or one that sounds the same, is right, and nine words in ten let the learner go on (SAY-90-01)
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import { createRequire } from 'node:module';
const w = { QE: { el() { }, en() { } }, GradeCore: createRequire(import.meta.url)('../shared/grade-core.js'), document: { addEventListener() { } }, Audio: class { }, addEventListener() { }, CustomEvent: class { }, setTimeout, clearTimeout, console };
w.window = w; vm.createContext(w); for (const f of ['primary.js', 'say.js']) vm.runInContext(fs.readFileSync(new URL('../web/' + f, import.meta.url), 'utf8'), w, { filename: f });
const missing = (text, heard) => { const W = text.split(/\s+/), k = w.CamSay.clear(W, heard); return W.filter((x, i) => /[a-z\d]/i.test(x) && !k.includes(i)); };
const all = new Set(); for (const c of [21, 22]) for (let u = 1; u < 10; u++) for (const s of JSON.parse(fs.readFileSync(new URL(`../web/content/stage${c}-unit0${u}.json`, import.meta.url), 'utf8')).sections) for (const l of Object.values(s)) if (Array.isArray(l)) for (const q of l) if (q && q.tap && q.tap.part === 'speak') all.add(q.tap.show);
const plain = t => t.replace(/%/g, ' percent').replace(/[^A-Za-z0-9' ]/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();

test('every sentence is taken as it is written, and with its contractions written together', () => {
  assert.ok(all.size > 390); for (const t of all) { assert.deepEqual(missing(t, plain(t)), [], t); assert.deepEqual(missing(t, plain(t).replace(/'/g, '')), [], t); }
});
test('the words count in the order of the sentence', () => {
  for (const t of all) if (new Set(plain(t).split(' ')).size > 3) assert.ok(missing(t, plain(t).split(' ').reverse().join(' ')).length > 1, t);
});
// the whole rule of the tap room (CamSay.read): is it this sentence? Another word in the place of one, or one more, makes another sentence (WORD-SWAP-01)
const fits = (text, heard, had) => w.CamSay.read(text.split(/\s+/), heard, had && new Set(had)).fits, red = (text, heard) => { const W = text.split(/\s+/), { ok } = w.CamSay.read(W, heard); return W.filter((x, i) => !ok[i]).join(' '); };
const key = t => plain(w.GradeCore.expand(t)).replace(/\b4\b/g, 'four').replace(/\b2\b/g, 'two').replace(/\b1\b/g, 'one');
test('every sentence is taken when it is read, and none takes another sentence of the course', () => {
  const S = [...all].map(t => [t, key(t), key(t).split(' ')]), wrong = []; let n = 0; for (const [t] of S) for (const h of [t, plain(t), plain(t).replace(/'/g, '')]) assert.ok(fits(t, h), `${t} <- ${h}`);
  // only the pairs that could be taken for each other, at most one word of the sentence is not in the other one: all 174,000 take two minutes (measured on 31 Dec 2026: none)
  for (const [t, k, W] of S) for (const [o, l, O] of S) if (k !== l && W.filter(w => !O.includes(w)).length < 2) { n++; if (fits(t, plain(o))) wrong.push(`${t} <- ${o}`); }
  assert.deepEqual(wrong, []); assert.ok(n > 1000, String(n));
});
test('another word in the place of a little one, or a "not" more or less, is another sentence', () => {
  const SWAP = [['on', 'under'], ['on', 'in'], ['in', 'on'], ['in', 'under'], ['my', 'your'], ['the', 'a'], ['a', 'the'], ['is', 'was'], ['is', "isn't"], ['can', "can't"], ["can't", 'can'], ['like', "don't like"], ['he', 'she'], ['to', 'from']]; let n = 0;
  for (const t of all) for (const [a, z] of SWAP) { const h = plain(t).split(' '), i = h.indexOf(a); if (i < 0) continue; h[i] = z; const x = h.join(' '); if (/(\S+n't) (\1|not)\b/.test(x)) continue; n++; assert.ok(!fits(t, x), `${t} <- ${x}`); } assert.ok(n > 600, String(n));
  const D = 'The duck is on the table.'; assert.equal(red(D, 'the duck is under the table'), 'on'); assert.equal(red('I can throw the ball.', "I can't throw the ball"), 'can'); assert.equal(red('We can climb.', 'we can climb and slide'), 'climb.');
  assert.ok(!fits(D, 'is the duck on the table')); assert.ok(!fits('a table', 'table a'));
});
test('what a child or a phone does to the right sentence: a word twice, a hesitation. A word that is missing is a mistake, the little ones too', () => {
  const D = 'The duck is on the table.', B = 'My birthday is on the third of June.'; for (const [t, h] of [[D, 'duck is on the table'], [D, 'the duck on the table'], ['a table', 'table'], ['There are 4 windows.', 'there are 4 window']]) assert.ok(!fits(t, h), `${t} <- ${h}`);
  for (const [t, h] of [[D, 'um the the duck is on the table'], [B, 'my birthday my birthday is on 3 June'], [B, 'my birthday is on the uh third of June'], ["No, I can't fly.", "no I can't I can't fly"], ['There are two trees.', 'there are too trees'], ['I like bananas.', 'I like a bananas'], ["Let's go!", 'let us go'], [B, 'my birthday is on 3 June my birthday is on 3 June']]) assert.ok(fits(t, h), `${t} <- ${h}`);
});
test('numbers, dates and times as a phone writes them', () => {
  const S = 'My birthday is on the third of June.';
  for (const h of ['my birthday is on the 3rd of June', 'my birthday is on 3 June', 'my birthday is on June 3', 'my birthday is on June 3rd']) assert.deepEqual(missing(S, h), [], h);
  assert.deepEqual(missing(S, 'my birthday is on 3 July'), ['June.']); assert.deepEqual(missing(S, 'my birthday is on 4 June'), ['third']);
  for (const [t, h] of [["It's three o'clock.", "it's 3:00"], ['Two, four, six, eight, ten.', '2468 10'], ['Ten, twenty, thirty, forty.', '10 20 30 40'], ['I live on the second floor.', 'I live on the 2nd floor'], ['There are 4 windows.', 'there are four windows'], ['I ate eight apples.', 'I ate 8 apples']]) assert.deepEqual(missing(t, h), [], h);
  assert.deepEqual(missing("It's three o'clock.", "it's 5:00"), ['three']);
});

/* ---------- a sentence read aloud in the entry quiz (READ-CHECK-01) ---------- */
const { CamSay } = w, show = (text, heard) => { const c = CamSay.compare(text.split(/\s+/), heard); return [c.words.map(x => (x.ok ? x.w : x.parts.map(p => (p.ok ? '' : '!') + p.t).join('·'))).join(' '), c.said.map(x => (x.ok ? '' : '!') + x.t).join(' ')]; };
const packs = c => Array.from({ length: 9 }, (_, u) => JSON.parse(fs.readFileSync(new URL(`../web/content/stage${c}-unit0${u + 1}.json`, import.meta.url), 'utf8'))), SC = createRequire(import.meta.url)('../shared/study-core.js'), mix = seed => l => [...l].sort((a, b) => ((a.id + seed).split('').reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7)) - ((b.id + seed).split('').reduce((h, c) => (h * 31 + c.charCodeAt(0)) % 9973, 7)));
test('the words of the sentence and the words that were heard, side by side', () => {
  assert.deepEqual(show('The duck is under the table.', 'the duck is on the table'), ['The duck is !un·!der the table.', 'the duck is !on the table']);
  assert.deepEqual(show('An elephant has many parts.', 'an elegant has many parts'), ['An e·le·!phant has many parts.', 'an !elegant has many parts']);
  assert.deepEqual(show('I ate a banana two hours ago.', 'I ate a bandana 2 hours ago'), ['I ate a !ba·!na·!na two hours ago.', 'I ate a !bandana 2 hours ago']);   // every part is there, and still it is another word
  assert.deepEqual(show("My kite can't fly.", 'my kite can fly'), ["My kite !can't fly.", 'my kite !can fly']);
  assert.deepEqual(show('We put two bins near the hole.', 'we put to bins near the whole'), ['We put two bins near the hole.', 'we put to bins near the whole']);   // the sound is right, the browser chose the spelling
  assert.deepEqual(show('I walk my dog.', 'I walk my my dog please'), ['I walk my dog.', 'I walk !my my dog !please']);
  assert.deepEqual(show('I walk my dog.', ''), ['!I !walk !my !dog', '']);
});
test('every sentence that can come is right when it is read right, and three come from three units, without a name, not those of the quiz before', () => {
  let n = 0; for (let c = 21; c < 29; c++) { const P = packs(c), every = new Map(), old = [];
    for (let i = 0; i < 12; i++) { const L = SC.quizRead(P, mix('s' + i), old); assert.deepEqual([L.length, new Set(L.map(x => x.u)).size], [3, 3]); assert.ok(!L.some(x => old.includes(x.id)), `quiz ${i + 1} of course ${c}`); old.push(...L.map(x => x.id)); }
    SC.quizRead(P, l => { l.forEach(x => every.set(x.id, x)); return l; });   // all that can come
    for (const x of every.values()) { const W = x.text.split(/\s+/), t = plain(x.text); n++; assert.ok(W.length > 3 && W.length < 13 && !/\b(Leo|Lucy|Ben|Vietnam)\b/.test(x.text), x.text); assert.ok(c < 23 || fs.existsSync(new URL('../web/' + x.audio, import.meta.url)), x.audio);
      for (const h of [x.text, t, t.replace(/'/g, '')]) { const s = CamSay.compare(W, h); assert.ok(s.words.every(y => y.ok) && s.said.every(y => y.ok), `${x.text} <- ${h}`); } } }
  assert.ok(n > 1500, String(n));
});
test('the parts of a word', () => {
  for (const t of "el-e-phant e-le-phants ta-ble bot-tles cy-cling walk-ing run-ning bright-est tick-et flow-er is-n't could-n't pi-a-no ear-li-er go-ing un-der-stand ham-ster some-thing qui-et wa-ter-me-lon like liked needed watch-ing I friends".split(' ').slice(1)) { const word = t.replace(/-/g, ''), want = t === 'needed' ? 'nee-ded' : t; assert.equal(CamSay.parts(word).join('-'), want); assert.equal(CamSay.parts(word).join(''), word); }
});

/* ---------- nine words in ten (SAY-90-01) ---------- */
const load = f => JSON.parse(fs.readFileSync(new URL('../web/content/' + f, import.meta.url), 'utf8')), each = (c, n) => Array.from({ length: n }, (_, u) => load(`stage${c}-unit0${u + 1}.json`)).flatMap(d => d.sections).flatMap(s => Object.values(s)).filter(Array.isArray).flat().filter(q => q && typeof q === 'object');
const PARTS = [3, 4, 5, 6, 7, 8, 9].flatMap(c => each(20 + c, 9)).filter(q => q.type === 'repeat').flatMap(q => q.segs.map(g => g.text)), TERMS = [...new Set([5, 6].flatMap(c => each(c, 6)).filter(q => q.type === 'say').map(q => q.word))];
const share = (text, heard, typed) => { const c = CamSay.compare(text.split(/\s+/), heard, typed); return CamSay.enough(c.words.filter(x => x.ok).length, c.words.length); };
test('nine words in ten: one slip in ten words goes through, one in nine does not', () => {
  const ten = 'The last bus to the old town leaves at ten.', nine = 'The last bus to the town leaves at ten.';
  assert.ok(share(ten, 'the last bus to the cold town leaves at 10')); assert.ok(!share(ten, 'the last bus to a cold town leaves at 10')); assert.ok(!share(nine, 'the last bus to the crown leaves at 10')); assert.ok(share(nine, 'the last bus to the town leaves at 10'));
  assert.deepEqual([[9, 10], [18, 20], [4, 4], [3, 4], [10, 11], [9, 11], [0, 1]].map(x => CamSay.enough(...x)), [true, true, true, false, true, false, false]);
});
test('a word of one letter more or less is another word, in every course', () => {
  for (const [t, h] of [['There is one clock.', 'there is one block'], ['The train is here.', 'the rain is here'], ['I have new boots.', 'I have new books'], ['I see three sheep.', 'I see three sleep'], ['The house is big.', 'the mouse is big'], ['Turn right.', 'turn light'], ['I like apples.', 'I like apple'], ['Unfortunately, it rains.', 'fortunately it rains'], ['She celebrated.', 'she celebrates']]) { assert.ok(!fits(t, h), `${t} <- ${h}`); assert.ok(!share(t, h), `${t} <- ${h}`); }
});
test('the words that were right stay right: the red ones may be said alone, also a word that stands in the sentence twice', () => {
  const W = 'The duck is under the table.'.split(' '), had = new Set([0, 1, 2, 3, 4]), R = (h, x = had) => CamSay.read(W, h, new Set(x)).fits;
  assert.ok(R('table')); assert.ok(R('the table')); assert.ok(!R('cable')); assert.ok(!R('')); assert.ok(R('the', [0, 1, 2, 3, 5])); assert.ok(!R('the', [0, 1, 2, 5])); assert.ok(R('the duck is under the table', [])); assert.ok(R('the truck is under the table', [1]));
  const c = CamSay.compare(W, 'table', false, had); assert.ok(c.words.every(x => x.ok)); assert.deepEqual(CamSay.compare(W, 'cable', false, had).words.filter(x => !x.ok).map(x => [x.w, x.by]), [['table.', 'cable']]);
});
test('"not" makes another sentence; other words too many are only shown', () => {
  assert.ok(!share('He is happy.', 'he is not happy')); assert.ok(!share('He is happy.', "he isn't happy")); assert.ok(share("He isn't happy.", 'he is not happy')); assert.ok(share('We can go home.', 'OK we can go home now')); assert.ok(share('I am not, and I will not.', 'I am not and I will not'));
});
// the same sentence the way a browser writes it down: figures, "he's" for he is and he has, "gonna", 2:30, 75%
const N = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '), TY = { twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 }, ANY = `(${N.slice(1).join('|')})`, TENS = `(${Object.keys(TY).join('|')})`;
const figures = t => t.replace(/\bhalf past (\w+)/g, (x, h) => (N.includes(h) ? N.indexOf(h) + ':30' : x)).replace(new RegExp(`\\b${ANY} o'clock`, 'g'), (_, h) => N.indexOf(h) + ":00").replace(/\ba hundred\b/g, '100').replace(new RegExp(`\\b${ANY} hundred\\b`, 'g'), (_, h) => N.indexOf(h) * 100).replace(new RegExp(`\\b${TENS}[- ]${ANY}\\b`, 'g'), (_, a, b) => TY[a] + N.indexOf(b)).replace(new RegExp(`\\b${TENS}\\b`, 'g'), x => TY[x]).replace(new RegExp(`\\b${ANY}\\b`, 'g'), x => N.indexOf(x)).replace(/ per cent\b/g, '%').replace(/(\d) metres\b/g, '$1 m');
const short = t => t.replace(/\b(i|he|she|it|we|you|they|there|who|what|that) (is|has)\b/g, "$1's").replace(/\b(i|he|she|we|you|they) (had|would)\b(?! an?\b)/g, "$1'd").replace(/\b(i|we|you|they) have\b/g, "$1've").replace(/\b(i|he|she|it|we|you|they) will\b/g, "$1'll").replace(/\b(we|you|they) are\b/g, "$1're").replace(/\bi am\b/g, "i'm");
const long = t => t.replace(/\b(he|she|it|who|there|that|what)'s (?=been|got|lost|gone)/g, '$1 has ').replace(/\b(\w+)'s\b(?= (a|an|the|not|very|my|too|so|no|only|just)\b)/g, '$1 is').replace(/'ll\b/g, ' will').replace(/'ve\b/g, ' have').replace(/'re\b/g, ' are').replace(/\bi'm\b/g, 'i am').replace(/\bcan't\b/g, 'cannot').replace(/\bwon't\b/g, 'will not').replace(/n't\b/g, ' not');
const loose = t => t.replace(/\bgoing to\b/g, 'gonna').replace(/\bwant to\b/g, 'wanna'), plainly = t => plain(t.replace(/’/g, "'").replace(/%/g, ' per cent').replace(/[-–]/g, ' '));
test('every sentence of English 1 to 9 is right however a browser writes it down', () => {
  assert.equal(PARTS.length, 1738); const bad = []; for (const t of [...all, ...PARTS]) for (const f of [x => x, plainly, x => figures(plainly(x)), x => short(plainly(x)), x => long(plainly(x)), x => loose(plainly(x)), x => plainly(x).replace(/'/g, '')]) { const h = f(t), red = CamSay.compare(t.split(/\s+(?=\S*[\p{L}\p{N}])/u), h).words.filter(x => !x.ok).map(x => x.w); if (red.length) bad.push(`${t} <- ${h}: ${red}`); }
  assert.deepEqual(bad, []);
});
test('a name is right whatever the browser makes of it, but it has to be said; every name of the sentences is known', () => {
  assert.ok(share('Huy and Mai live in Da Lat.', 'we and my live in the lot')); assert.ok(share('Huy and Mai live in Da Lat.', 'Hugh and may live in Dalat')); assert.ok(!share('Huy likes cats.', 'likes cats')); assert.ok(!share('Huy likes cats.', 'Huy likes bats'));
  const KNOWN = /^(I|I'.*|Mums?|Dads?|Grand(ma|pa)('s)?|(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)days?|January|February|March|April|May|June|July|August|September|October|November|December|English|Thai|Viet|Vietnam|Canada|Italy|Rome|Korea|Africa|Pacific|Ocean|Red|Sea|North|Star|New|Zealand|Year's|Eve|Great|Sandy|Desert|Darwin|Emperor|Moon|Earth|Sun|Dog|Ant|Happy|Birthday|TV|Bodyboarding|Caving)$/, low = new Set((JSON.stringify([1, 2, 3, 4, 5, 6, 7, 8, 9].map(c => each(20 + c, 9))).match(/(?<![\w’'])[a-z][a-z’']*/g)).map(x => x.replace(/’/g, "'")));
  const odd = new Set([...all, ...PARTS].flatMap(t => t.match(/[A-Z][A-Za-z’']*[A-Za-z]/g) || []).map(x => x.replace(/’/g, "'")).filter(x => !KNOWN.test(x) && !low.has(x.toLowerCase()) && !CamSay.NAME.test(x.toLowerCase().replace(/'s$/, ''))));
  assert.deepEqual([...odd].sort().join(' '), '');
});
test('"Say the word" of Science: the term itself, and no other term of the two courses', () => {
  const ok = (t, h) => CamSay.read(t.split(/\s+/), h).fits; assert.ok(TERMS.length > 250, String(TERMS.length)); const bad = []; for (const t of TERMS) { for (const h of [t, t.toLowerCase(), t.replace(/-/g, ' '), 'a ' + t, t + ' ' + t]) if (!ok(t, h)) bad.push(`refused: ${t} <- ${h}`); for (const o of TERMS) if (o.toLowerCase() !== t.toLowerCase() && ok(t, o)) bad.push(`taken: ${t} <- ${o}`); }
  assert.deepEqual(bad, []); for (const [t, h] of [['heart', 'heat'], ['light', 'right'], ['blood', 'flood'], ['petal', 'metal'], ['reversible', 'irreversible'], ['conduction', 'conductor']]) assert.ok(!ok(t, h), `${t} <- ${h}`); for (const [t, h] of [['vapour', 'vapor'], ['sound source', 'sound sauce']]) assert.ok(ok(t, h), `${t} <- ${h}`);
});
test('typed instead of said: the letters count, 90% of the words', () => { assert.ok(share('We put two bins near the hole.', 'we put 2 bins near the hole', true)); assert.ok(!share('We put two bins near the hole.', 'we put two bins near the whole', true)); assert.ok(share("I'd like a colourful hat.", 'I would like a colorful hat', true)); });
