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
