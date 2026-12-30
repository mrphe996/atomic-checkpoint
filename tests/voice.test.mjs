// Reading aloud in the tap rooms of English Stages 1-2: what the browser writes down is compared with the sentence (web/say.js, clear with soft; used by web/tap.js).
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
test('numbers, dates and times as a phone writes them', () => {
  const S = 'My birthday is on the third of June.';
  for (const h of ['my birthday is on the 3rd of June', 'my birthday is on 3 June', 'my birthday is on June 3', 'my birthday is on June 3rd']) assert.deepEqual(missing(S, h), [], h);
  assert.deepEqual(missing(S, 'my birthday is on 3 July'), ['June.']); assert.deepEqual(missing(S, 'my birthday is on 4 June'), ['third']);
  for (const [t, h] of [["It's three o'clock.", "it's 3:00"], ['Two, four, six, eight, ten.', '2468 10'], ['Ten, twenty, thirty, forty.', '10 20 30 40'], ['I live on the second floor.', 'I live on the 2nd floor'], ['There are 4 windows.', 'there are four windows'], ['I ate eight apples.', 'I ate 8 apple']]) assert.deepEqual(missing(t, h), [], h);
  assert.deepEqual(missing("It's three o'clock.", "it's 5:00"), ['three']);
});
