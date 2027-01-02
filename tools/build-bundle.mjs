// Joins the ~60 page scripts of web/index.html (everything after the head's config.js and theme.js) into one file,
// web/b/app.<hash>.js, and points index.html at it. One request instead of sixty, and the hashed name can be cached for a year
// (vercel.json: /b/*), so a returning visitor loads no script at all. Same order and same global scope as the separate tags.
// Runs in the build on the host (npm run build). Locally it changes nothing unless called with --write (the dev server keeps the separate files).
import fs from 'node:fs'; import crypto from 'node:crypto'; import { hosted } from './host.mjs';
const W = new URL('../web/', import.meta.url).pathname;
if (!hosted && !process.argv.includes('--write')) { console.log('bundle: skipped (not on a host; pass --write to build it here)'); process.exit(0); }
const html = fs.readFileSync(W + 'index.html', 'utf8');
const body = html.indexOf('<body>');
// the run of local script tags in the body: only whitespace between them, so nothing else changes position
const run = /(?:<script src="(?!https?:)[^"]+"><\/script>\s*)+/g; let m, best = null;
while ((m = run.exec(html))) if (m.index > body && (!best || m[0].length > best[0].length)) best = m;
if (!best) throw new Error('bundle: no script tags found in the body of index.html');
const files = [...best[0].matchAll(/src="([^"]+)"/g)].map(x => x[1]);
// ';' first: no file's 'use strict' becomes the directive of the whole bundle; ';\n' between: a file without a final semicolon cannot join the next
const js = ';' + files.map(f => `/* ${f} */\n` + fs.readFileSync(W + f, 'utf8')).join('\n;\n') + '\n';
const name = `b/app.${crypto.createHash('sha256').update(js).digest('hex').slice(0, 12)}.js`;
fs.mkdirSync(W + 'b', { recursive: true }); for (const f of fs.readdirSync(W + 'b')) if (/^app\..*\.js$/.test(f)) fs.unlinkSync(W + 'b/' + f);
fs.writeFileSync(W + name, js);
fs.writeFileSync(W + 'index.html', html.slice(0, best.index) + `<script src="${name}"></script>\n` + html.slice(best.index + best[0].length));
console.log(`bundle: ${files.length} scripts → web/${name} (${Math.round(js.length / 1024)} KB)`);
