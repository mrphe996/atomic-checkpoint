// Reading aloud in the tap rooms of English Stages 1-2: what the browser writes down is compared with the sentence (web/say.js: read, for web/tap.js; clear with soft finds its words).
// The words count in the order of the sentence, and a phone writes "3 June" for "the third of June" (ORDER-SAID-01)
import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
import { createRequire } from 'node:module';
const w = { QE: { el() { }, en() { } }, GradeCore: createRequire(import.meta.url)('../shared/grade-core.js'), document: { addEventListener() { } }, Audio: class { }, addEventListener() { }, CustomEvent: class { }, setTimeout, clearTimeout, console };
w.window = w; vm.createContext(w); for (const f of ['primary.js', 'say.js']) vm.runInContext(fs.readFileSync(new URL('../web/' + f, import.meta.url), 'utf8'), w, { filename: f });
const missing = (text, heard) => { const W = text.split(/\s+/), k = w.CamSay.clear(W, heard, false, true); return W.filter((x, i) => /[a-z\d]/i.test(x) && !k.includes(i)); };
const all = new Set(); for (const c of [21, 22]) for (let u = 1; u < 10; u++) for (const s of JSON.parse(fs.readFileSync(new URL(`../web/content/stage${c}-unit0${u}.json`, import.meta.url), 'utf8')).sections) for (const l of Object.values(s)) if (Array.isArray(l)) for (const q of l) if (q && q.tap && q.tap.part === 'speak') all.add(q.tap.show);
const plain = t => t.replace(/[^A-Za-z0-9' ]/g, ' ').replace(/\s+/g, ' ').trim().toLowerCase();

test('every sentence is taken as it is written, and with its contractions written together', () => {
  assert.ok(all.size > 390); for (const t of all) { assert.deepEqual(missing(t, plain(t)), [], t); assert.deepEqual(missing(t, plain(t).replace(/'/g, '')), [], t); }
});
test('the words count in the order of the sentence', () => {
  for (const t of all) if (new Set(plain(t).split(' ')).size > 3) assert.ok(missing(t, plain(t).split(' ').reverse().join(' ')).length > 1, t);
});
// the whole rule of the tap room (CamSay.read): is it this sentence? A little word may be missing; another word in its place, or one more, makes another sentence (WORD-SWAP-01)
const fits = (text, heard) => w.CamSay.read(text.split(/\s+/), heard).fits, red = (text, heard) => { const W = text.split(/\s+/), { ok } = w.CamSay.read(W, heard); return W.filter((x, i) => !ok[i]).join(' '); };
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
test('what a child or a phone does to the right sentence: a little word swallowed, a word twice, a hesitation', () => {
  const D = 'The duck is on the table.', B = 'My birthday is on the third of June.';
  for (const [t, h] of [[D, 'duck is on the table'], [D, 'the duck on the table'], [D, 'um the the duck is on the table'], [B, 'my birthday my birthday is on 3 June'], [B, 'my birthday is on the uh third of June'], ["No, I can't fly.", "no I can't I can't fly"], ['a table', 'table'], ['There are two trees.', 'there are too tree'], ['I like bananas.', 'I like a bananas'], ["Let's go!", 'let us go'], [B, 'my birthday is on 3 June my birthday is on 3 June']]) assert.ok(fits(t, h), `${t} <- ${h}`);
});
test('numbers, dates and times as a phone writes them', () => {
  const S = 'My birthday is on the third of June.';
  for (const h of ['my birthday is on the 3rd of June', 'my birthday is on 3 June', 'my birthday is on June 3', 'my birthday is on June 3rd']) assert.deepEqual(missing(S, h), [], h);
  assert.deepEqual(missing(S, 'my birthday is on 3 July'), ['June.']); assert.deepEqual(missing(S, 'my birthday is on 4 June'), ['third']);
  for (const [t, h] of [["It's three o'clock.", "it's 3:00"], ['Two, four, six, eight, ten.', '2468 10'], ['Ten, twenty, thirty, forty.', '10 20 30 40'], ['I live on the second floor.', 'I live on the 2nd floor'], ['There are 4 windows.', 'there are four windows'], ['I ate eight apples.', 'I ate 8 apple']]) assert.deepEqual(missing(t, h), [], h);
  assert.deepEqual(missing("It's three o'clock.", "it's 5:00"), ['three']);
});

/* ---------- a sentence read aloud in the entry quiz (READ-CHECK-01) ---------- */
const { CamSay } = w, show = (text, heard, soft) => { const c = CamSay.compare(text.split(/\s+/), heard, soft); return [c.words.map(x => (x.ok ? x.w : x.parts.map(p => (p.ok ? '' : '!') + p.t).join('·'))).join(' '), c.said.map(x => (x.ok ? '' : '!') + x.t).join(' ')]; };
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
      for (const h of [x.text, t, t.replace(/'/g, '')]) { const s = CamSay.compare(W, h, c < 23); assert.ok(s.words.every(y => y.ok) && s.said.every(y => y.ok), `${x.text} <- ${h}`); } } }
  assert.ok(n > 1500, String(n));
});
test('the parts of a word', () => {
  for (const t of "el-e-phant e-le-phants ta-ble bot-tles cy-cling walk-ing run-ning bright-est tick-et flow-er is-n't could-n't pi-a-no ear-li-er go-ing un-der-stand ham-ster some-thing qui-et wa-ter-me-lon like liked needed watch-ing I friends".split(' ').slice(1)) { const word = t.replace(/-/g, ''), want = t === 'needed' ? 'nee-ded' : t; assert.equal(CamSay.parts(word).join('-'), want); assert.equal(CamSay.parts(word).join(''), word); }
});
