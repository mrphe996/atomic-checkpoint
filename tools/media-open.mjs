// node tools/media-open.mjs [--check] → supabase/functions/media/open.js: which films belong to the lessons that open without a plan, read from the lessons.
// A film's name does not say which lesson plays it (ESL 2 lesson 1.1 plays e2/2-1.mp4, ESL 3 lesson 1.1 e3/b1-1.mp4): the gate must not work it out from the name (MEDIA-NAME-01).
import fs from 'node:fs';
const W = new URL('../web/content/', import.meta.url), OUT = new URL('../supabase/functions/media/open.js', import.meta.url), guest = new Set(), free = new Set();
const PREVIEW = JSON.parse(/ PREVIEW = (\[[\d, ]+\]);/.exec(fs.readFileSync(new URL('../web/core.js', import.meta.url), 'utf8'))[1]);   // the units a visitor may try
for (const f of fs.readdirSync(W).sort()) {
  const u = Number((/^stage\d+-unit(\d+)\.json$/.exec(f) || [])[1]); if (!PREVIEW.includes(u) && u !== 3) continue;
  JSON.parse(fs.readFileSync(new URL(f, W))).sections.forEach((s, i) => {
    const films = [...JSON.stringify(s).matchAll(/media\/mv\/([a-z]+\d(g?)\/b?\d+-\d+)(?:-\d+)?\.mp4/g)];
    if (PREVIEW.includes(u) && (s.id === u + '.1' || (u === 1 && !i))) films.forEach(m => { if (s.id === u + '.1' || !m[2]) guest.add(m[1]); });   // the first film of a course is also the demo of the home page
    if (u === 3) films.forEach(m => free.add(m[1]));
  });
}
const list = x => [...x].sort().map(k => `'${k}'`).join(', ');
const text = `// made by tools/media-open.mjs from web/content: do not edit. Names without the version: sc7/1-1 covers sc7/1-1-2.mp4
export const GUEST = [${list(guest)}];   // no account: the preview topic (1.1 or 3.1) and the home page demo
export const FREE = [${list(free)}];   // any account: every lesson of Unit 3
`;
if (process.argv.includes('--check')) { if (fs.readFileSync(OUT, 'utf8') !== text) { console.error('open.js is not in step with the lessons: run node tools/media-open.mjs'); process.exit(1); } }
else fs.writeFileSync(OUT, text);
console.log(`open without an account ${guest.size} films, with a free account ${free.size}`);
