// SEO-ROUTE-01: the search page of a Progress Check paper opens the paper list of its own course (Maths and English pages opened Science).
import test from 'node:test'; import assert from 'node:assert'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const R = new URL('..', import.meta.url).pathname;
test('every Progress Check page leads to its own course', () => {
  const T = fs.mkdtempSync(path.join(os.tmpdir(), 'seo-')); fs.mkdirSync(T + '/tools'); fs.mkdirSync(T + '/web/content', { recursive: true });
  for (const f of ['tools/build-seo.mjs', 'web/index.html', 'web/content/pc-papers.json']) fs.copyFileSync(R + f, path.join(T, f));
  execFileSync('node', [T + '/tools/build-seo.mjs']);
  const n = { science: 0, mathematics: 0, maths: 0, english: 0 };
  for (const d of fs.readdirSync(T + '/web/progress-check')) { const m = d.match(/^stage-(\d)-([a-z]+)-/); if (!m) continue; n[m[2]]++;
    const route = fs.readFileSync(`${T}/web/progress-check/${d}/index.html`, 'utf8').match(/camday-route" content="([^"]+)"/)[1];
    assert.equal(route, 'pc-' + (+m[1] + { science: 0, mathematics: 10, maths: 10, english: 20 }[m[2]]), d); }
  assert.equal(n.science + n.mathematics + n.maths + n.english, JSON.parse(fs.readFileSync(R + 'web/content/pc-papers.json')).length); assert(n.english === 90);
  assert.match(fs.readFileSync(T + '/web/checkpoint/index.html', 'utf8'), /camday-route" content="checkpoint"/);
  fs.rmSync(T, { recursive: true });
});
