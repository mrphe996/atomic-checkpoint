// SEO-ROUTE-01: the search page of a Progress Check paper opens the paper list of its own course (Maths and English pages opened Science).
import test from 'node:test'; import assert from 'node:assert'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const R = new URL('..', import.meta.url).pathname;
test('every Progress Check page leads to its own course', () => {
  const T = fs.mkdtempSync(path.join(os.tmpdir(), 'seo-')); fs.mkdirSync(T + '/tools'); fs.mkdirSync(T + '/web/content', { recursive: true });
  for (const f of ['tools/build-seo.mjs', 'web/index.html', 'web/content/pc-papers.json']) fs.copyFileSync(R + f, path.join(T, f));
  execFileSync('node', [T + '/tools/build-seo.mjs']);
  const n = { science: 0, mathematics: 0, maths: 0, english: 0 };
  // a search result shows about 160 letters of the description; the start page links to these pages, not to a place inside itself (SEO-LONG-01)
  const long = [], page = f => fs.readFileSync(f, 'utf8'), all = d => fs.readdirSync(d, { recursive: true }).filter(f => f.endsWith('index.html')).map(f => path.join(d, f));
  for (const f of all(T + '/web')) { const m = page(f).match(/<meta name="description" content="([^"]*)">/)[1].replace(/&amp;/g, '&'); if (m.length > 165) long.push(`${f.slice(T.length)} ${m.length}`); }
  assert.deepEqual(long, []); for (const [, a] of page(T + '/web/index.html').match(/<main[\s\S]*<\/main>/)[0].matchAll(/href="([^"]+)"/g)) assert.ok(fs.existsSync(`${T}/web${a}index.html`), a);
  assert.match(page(T + '/web/index.html'), /<noscript>[^\n]*#splash\{display:none\}/);   // without scripts the logo covered the text (NOJS-SPLASH-01)
  for (const d of fs.readdirSync(T + '/web/progress-check')) { const m = d.match(/^stage-(\d)-([a-z]+)-/); if (!m) continue; n[m[2]]++;
    const route = fs.readFileSync(`${T}/web/progress-check/${d}/index.html`, 'utf8').match(/camday-route" content="([^"]+)"/)[1];
    assert.equal(route, 'pc-' + (+m[1] + { science: 0, mathematics: 10, maths: 10, english: 20 }[m[2]]), d); }
  assert.equal(n.science + n.mathematics + n.maths + n.english, JSON.parse(fs.readFileSync(R + 'web/content/pc-papers.json')).length); assert(n.english === 90);
  assert.match(fs.readFileSync(T + '/web/checkpoint/index.html', 'utf8'), /camday-route" content="checkpoint"/);
  fs.rmSync(T, { recursive: true });
});
