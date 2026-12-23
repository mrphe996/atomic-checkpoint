#!/usr/bin/env node
// Reads a paper written in the Atomic Paper Format (shared/paper-core.js) and gets it ready for the platform:
//   web/content/demo/papers/<id>.json      the full paper for the local demo backend (git-ignored: it holds the keys)
//   content/private/papers/out/<id>.sql    an upsert into public.pc_papers (run it on the Supabase project; git-ignored)
// Pictures are web/media/papers/<id>/<file>. Usage: node tools/import-paper.mjs content/private/papers/sci7-p1.paper.txt
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';
import { addNear } from './pc_words.mjs'; import { expand } from './pc_points.mjs';
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const PC = createRequire(import.meta.url)(path.join(ROOT, 'shared/paper-core.js'));

const files = process.argv.slice(2); if (!files.length) { console.error('usage: node tools/import-paper.mjs <file.paper.txt> …'); process.exit(1); }
let bad = 0;
for (const f of files) {
  let P; try { P = addNear(PC.parse(expand(fs.readFileSync(f, 'utf8')))); } catch (e) { console.error(`${f}: ${e.message}`); bad++; continue; }
  const miss = P.items.filter(q => q.img && !fs.existsSync(path.join(ROOT, 'web/media/papers', P.id, q.img))).map(q => q.img);
  if (miss.length) { console.error(`${f}: missing pictures in web/media/papers/${P.id}/: ${miss.join(', ')}`); bad++; continue; }
  const quiet = P.items.filter(q => q.listen && !/\//.test(q.listen.audio) && !fs.existsSync(path.join(ROOT, 'web/media/papers', P.id, q.listen.audio))).map(q => q.listen.audio);
  if (quiet.length) console.error(`${f}: no recording yet in web/media/papers/${P.id}/: ${quiet.join(', ')}`);   // the preview works without; tools/pc_english.mjs --audio refuses it before loading
  const demo = path.join(ROOT, 'web/content/demo/papers'); fs.mkdirSync(demo, { recursive: true });
  fs.writeFileSync(path.join(demo, P.id + '.json'), JSON.stringify(P));
  const ix = path.join(demo, 'index.json'), list = (fs.existsSync(ix) ? JSON.parse(fs.readFileSync(ix, 'utf8')) : []).filter(x => x.id !== P.id);
  list.push({ id: P.id, subject: P.subject, set_code: P.set, level: P.level, stage: P.stage, number: P.number, title: P.title, minutes: P.minutes, max: P.max }); fs.writeFileSync(ix, JSON.stringify(list.sort((x, y) => x.stage - y.stage || String(x.subject).localeCompare(y.subject) || String(x.set_code).localeCompare(y.set_code) || x.number - y.number)));
  // the public list (no keys) that tools/build-seo.mjs turns into one search page per paper
  const pub = path.join(ROOT, 'web/content/pc-papers.json'), pl = (fs.existsSync(pub) ? JSON.parse(fs.readFileSync(pub, 'utf8')) : []).filter(x => x.id !== P.id);
  pl.push({ id: P.id, subject: P.subject, set: P.set, level: P.level, stage: P.stage, number: P.number, title: P.title, minutes: P.minutes, max: P.max, questions: new Set(P.items.map(q => q.qn)).size });
  fs.writeFileSync(pub, JSON.stringify(pl.sort((x, y) => x.stage - y.stage || String(x.subject).localeCompare(y.subject) || String(x.set).localeCompare(y.set) || x.number - y.number), null, 1) + '\n');
  const out = path.join(ROOT, 'content/private/papers/out'); fs.mkdirSync(out, { recursive: true });
  const q = s => "'" + String(s).replace(/'/g, "''") + "'";
  fs.writeFileSync(path.join(out, P.id + '.sql'), `insert into public.pc_papers (id, subject, set_code, level, stage, number, title, minutes, max, live, body) values (${q(P.id)}, ${q(P.subject)}, ${q(P.set)}, ${q(P.level)}, ${P.stage}, ${P.number}, ${q(P.title)}, ${P.minutes}, ${P.max}, true, ${q(JSON.stringify(P))}::jsonb)
on conflict (id) do update set subject = excluded.subject, set_code = excluded.set_code, level = excluded.level, stage = excluded.stage, number = excluded.number, title = excluded.title, minutes = excluded.minutes, max = excluded.max, body = excluded.body, updated_at = now();\n`);
  const types = {}; P.items.forEach(x => { types[x.type] = (types[x.type] || 0) + 1; });
  console.log(`${P.id}: ${new Set(P.items.map(x => x.qn)).size} questions, ${P.items.length} parts, ${P.max} marks, ${P.minutes} min · ${JSON.stringify(types)}`);
}
process.exit(bad ? 1 : 0);
