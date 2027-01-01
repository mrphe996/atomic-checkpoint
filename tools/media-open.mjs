// node tools/media-open.mjs [--check] → supabase/functions/media/open.js: which films belong to the lessons that open without a plan, read from the lessons.
// A film's name does not say which lesson plays it (ESL 2 lesson 1.1 plays e2/2-1.mp4, ESL 3 lesson 1.1 e3/b1-1.mp4): the gate must not work it out from the name (MEDIA-NAME-01).
import fs from 'node:fs';
import { createRequire } from 'node:module';
const { GUEST_UNITS, FREE_UNITS, forAll, mayTry } = createRequire(import.meta.url)('../shared/test-rules.js');   // what a visitor and a family may try, and in which course: the page, the tests and this gate agree (PREVIEW-RIGHT-01, TRY-RIGHT-01, GUEST-UNIT-01)
const W = new URL('../web/content/', import.meta.url), OUT = new URL('../supabase/functions/media/open.js', import.meta.url), guest = new Set(), free = new Set();
for (const f of fs.readdirSync(W).sort()) {
  const u = Number((/^stage\d+-unit(\d+)\.json$/.exec(f) || [])[1]); if (!FREE_UNITS.includes(u)) continue;
  for (const s of JSON.parse(fs.readFileSync(new URL(f, W))).sections)
    for (const m of JSON.stringify(s).matchAll(/media\/mv\/([a-z]+\dg?\/b?\d+-\d+)(?:-\d+)?\.mp4/g)) { free.add(m[1]); if (forAll(s.id)) guest.add(m[1]); }
}
const list = x => [...x].sort().map(k => `'${k}'`).join(', ');
const text = `// made by tools/media-open.mjs from web/content: do not edit. Names without the version: sc7/1-1 covers sc7/1-1-2.mp4
export const mayTry = ${mayTry};   // the rule of shared/test-rules.js: which learners may try a course (7 Science, 17 Mathematics, 27 English) without a plan
export const UNITS = [${FREE_UNITS.join(', ')}];   // these learners: the books, reading packs and experiment files of these units
export const OPEN = [${GUEST_UNITS.join(', ')}];   // everybody: the same files of these units
export const GUEST = [${list(guest)}];   // everybody: every lesson of Unit 3, and lesson 1.1
export const FREE = [${list(free)}];   // these learners: every lesson of these units
`;
if (process.argv.includes('--check')) { if (fs.readFileSync(OUT, 'utf8') !== text) { console.error('open.js is not in step with the lessons: run node tools/media-open.mjs'); process.exit(1); } }
else fs.writeFileSync(OUT, text);
console.log(`open to everybody ${guest.size} films, to a learner of the Stage ${free.size}`);
