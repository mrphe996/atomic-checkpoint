// SEALED-HEAT-01: no Science question lets a pupil heat (or light something in) a closed container. A simulation, a teacher demonstration or a historical account is fine.
import fs from 'node:fs'; import assert from 'node:assert';
const DIR = new URL('../web/content/', import.meta.url).pathname;
const HEAT = '(?:heats?|heated|heating|boils?|boiled|boiling|lit|lights)', SHUT = '(?:sealed|bunged|corked|stoppered|airtight|closed (?:flask|bottle|jar|can|tube|tin))';
const BAD = new RegExp(`\\b${HEAT}\\b[^.?!]{0,80}\\b${SHUT}\\b|\\b${SHUT}\\b[^.?!]{0,80}\\b${HEAT}\\b`, 'i');
const OK = /simulation|teacher|1770s|1774|1700s|aerosol|in a fire|canned|cans of food|gas is heated|jars are sealed/i;
export const unsafe = q => { const t = [q.ctx, q.prompt].filter(Boolean).join(' '); return BAD.test(t) && !OK.test(t); };
assert(unsafe({ ctx: 'Nia heats a sealed flask containing a little water.', prompt: 'What do the results show?' })); assert(unsafe({ prompt: 'Steel wool is lit inside a sealed glass flask that stands on a balance.' }));
assert(!unsafe({ ctx: 'In a simulation a sealed flask is heated.', prompt: 'What happens?' })); assert(!unsafe({ prompt: 'A pan of water is heated without a lid.' }));
let n = 0; const hit = [];
const walk = o => { if (Array.isArray(o)) o.forEach(walk); else if (o && typeof o === 'object') { if (o.id && o.prompt) { n++; if (unsafe(o)) hit.push(o.id + ' ' + [o.ctx, o.prompt].filter(Boolean).join(' ').slice(0, 160)); } Object.values(o).forEach(walk); } };
for (const f of fs.readdirSync(DIR).filter(f => /^stage[1-9]-unit\d+\.json$/.test(f))) walk(JSON.parse(fs.readFileSync(DIR + f, 'utf8')));
assert.deepStrictEqual(hit, []); console.log(n, 'Science questions, none heats a closed container');
// SPOKEN-ORDER-01: no film for Stages 1-6 tells a child to touch, cut, hold or light something that burns or carries electricity.
// WAIT: lines that still need a new sentence in the guide's voice (tools/film_patch.py); take the line out when its film is repaired. The three of 24 Dec 2026 are repaired.
const WAIT = [];
const ORDER = /(?:^|[.!?:;] |\b(?:then|now) )(?:touch|cut|hold|light(?= (?:an?|the|some|your) )|put|stick|poke|open|plug|unplug|pull|bend|grab|pick up)\b[^.?!]*\b(?:hot|flame|fire|candle|match|matches|bulb|wires?|plug|socket|mains|battery|batteries|boiling|kettle|oven|iron)\b/i;
assert(ORDER.test('Look! Touch the hot pan.') && !ORDER.test('Never touch a hot bulb.') && !ORDER.test('Look at the diagram.'));
const mv = JSON.parse(fs.readFileSync(new URL('../web/media/mv/index.json', import.meta.url), 'utf8')); let lines = 0; const said = [];
for (const [c, less] of Object.entries(mv)) if (/^(?:sc|e|e\dg|)[1-6]g?$/.test(c)) for (const [s, v] of Object.entries(less)) for (const [, t] of v.captions || []) { lines++; if (ORDER.test(t)) said.push(`${c} ${s} ${t}`); }
assert(lines > 40000, 'the subtitles were not found'); assert.deepStrictEqual(said.filter(x => !WAIT.includes(x)), []); assert.deepStrictEqual(WAIT.filter(x => !said.includes(x)), [], 'repaired: take it out of WAIT');
// until then the picture says the safe thing while the voice says the other (film_cards.py note(said=)); the line goes by itself with the repaired film
for (const [, st, u, sec, text] of WAIT.map(w => /^sc(\d) (\d+)\.(\d+) (.*)$/.exec(w))) { const s = JSON.parse(fs.readFileSync(`${DIR}stage${st}-unit${u.padStart(2, '0')}.json`, 'utf8')).sections.find(x => x.id === `${u}.${sec}`), c = s.lv.captions.find(x => x[1] === text);
  if (c) assert((s.fnotes || []).some(n => n.from <= c[0] + .1 && n.to >= c[0] + 3 && /\b(?:never|do not)\b/i.test(n.t)), `${st} ${u}.${sec}: no safe line on the picture`); }
console.log(lines, 'spoken lines of Stages 1-6,', said.length, 'dangerous orders, all waiting for their new voice');
// SPOKEN-TASTE-01, LAB-ORDER-01 (outside check, 25 Dec 2026: S00, S08, S16): where a Science film says "Taste it", or gives an order with a flame, an acid or a harmful solution, the picture says in those seconds that it is not to be tried, or only with a teacher (film_cards.py note(said=)). DIVE-SLOW-01 (S39): a diver comes up slowly from any depth, never only from deep dives.
// Our own words never tell a learner to taste; "Taste it" may stand as a wrong answer.
const TASTE = /(?:^|[.!?] )taste (?:it|the|them|some)\b|\byou can taste\b/i, LAB = /(?:^|[.!?:;,] |\b(?:then|now) )(?:hold|heat|add|mix|place|drop|put|hang|light|boil|warm)\b[^.?!]*\b(?:Bunsen|splint|ethanol|sulfuric|hydrochloric|sulfate|nitrate|copper carbonate)\b/i, DEEP = /\bdeeper than about \d+ m(?:etres)?\b.*\brise\b|\bris(?:e|ing)\b.*\bdeep dives\b/i, SAFE = /\b(?:never|watch|teacher|do not|from any depth)\b/i;
assert(TASTE.test('Taste it.') && !TASTE.test('Never taste it.') && LAB.test('For oxygen, light a wooden splint.') && !LAB.test('A lit splint goes out with a pop.') && DEEP.test('Divers deeper than about 40 m must rise…') && DEEP.test('rise slowly from deep dives') && !DEEP.test('rise slowly from any depth'));
let lined = 0; const open = [], told = [];
for (const f of fs.readdirSync(DIR).filter(f => /^stage[1-9]-unit\d+\.json$/.test(f))) for (const { lv, captions, ...s } of JSON.parse(fs.readFileSync(DIR + f, 'utf8')).sections) {
  for (const [t, x] of (lv || {}).captions || []) if (TASTE.test(x) || LAB.test(x) || DEEP.test(x)) (s.fnotes || []).some(n => n.from <= t + .2 && n.to >= t + 3 && SAFE.test(n.t)) ? lined++ : open.push(`${f} ${s.id} ${t} ${x}`);
  const say = (o, k) => { if (typeof o === 'string') { if (k !== 't' && TASTE.test(o) || DEEP.test(o)) told.push(`${f} ${s.id} ${o.slice(0, 120)}`); } else if (Array.isArray(o)) o.forEach(x => say(x, k)); else if (o) for (const [q, v] of Object.entries(o)) if (!['kw', 'accept'].includes(q)) say(v, q); }; say(s, ''); }
assert.deepStrictEqual(open, [], 'a spoken order without a safe line on the picture'); assert.deepStrictEqual(told, [], 'tells the learner to taste, or to rise slowly only from deep dives'); console.log(lined, 'spoken orders with a safe line on the picture');
// FIRST-AID-01 (Codex, 1 Jan 2027): a bee sting with baking soda on it was the example for neutralising. Health services say: no home remedies on a sting. No text offers one, unless it says so itself.
const REMEDY = /\b(?:vinegar|baking soda|bicarbonate|toothpaste|butter|lemon juice)\b/i, HURT = /\b(?:bee|wasp|insect|nettle|jellyfish)s?\b[^.?!]{0,40}\b(?:stings?|bites?)\b|\bstung\b|\bburn(?:t|ed)? (?:skin|hand|finger|arm)s?\b|\bon (?:a|the|your) (?:burn|wound|cut)\b/i, DONT = /doctors today say: do not/i;
const firstAid = t => REMEDY.test(t) && HURT.test(t) && !DONT.test(t); assert(firstAid('A bee sting is acidic. Which would neutralise it? Vinegar Baking soda') && !firstAid('Vinegar is a mild acid that can sting eyes') && !firstAid('Put vinegar on a wasp sting? Doctors today say: do not.'));
const aid = []; const look = (o, f) => { if (Array.isArray(o)) o.forEach(x => look(x, f)); else if (o && typeof o === 'object') { const t = [o.ctx, o.prompt, ...[].concat(o.p || []), ...(o.options || []).map(x => x && x.t)].filter(x => typeof x === 'string').join(' '); if (firstAid(t)) aid.push(`${f} ${o.id || o.t} ${t.slice(0, 120)}`); Object.values(o).forEach(x => look(x, f)); } };
for (const f of fs.readdirSync(DIR).filter(f => /^stage[1-9]-unit\d+\.json$/.test(f))) look(JSON.parse(fs.readFileSync(DIR + f, 'utf8')), f); assert.deepStrictEqual(aid, [], 'a home remedy for a sting, a burn or a wound'); console.log('no home remedy on a sting, a burn or a wound');
