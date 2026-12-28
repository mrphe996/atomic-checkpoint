// The translation files of the page are made from the tables in tools/i18n (python3 tools/i18n_public.py). Texts had been added to the files alone, so the next run would have taken them out (I18N-DRIFT-01, 28 Dec 2026).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const ROOT = path.resolve(new URL('..', import.meta.url).pathname);
test('the translation files are what the tables make', () => {
  const dir = path.join(ROOT, 'web/i18n'), keep = fs.mkdtempSync(path.join(os.tmpdir(), 'i18n-')), L = ['vi', 'ar', 'hi', 'zh']; L.forEach(l => fs.copyFileSync(path.join(dir, l + '.json'), path.join(keep, l + '.json')));
  try { execFileSync('python3', ['tools/i18n_public.py'], { cwd: ROOT }); for (const l of L) assert.ok(fs.readFileSync(path.join(dir, l + '.json')).equals(fs.readFileSync(path.join(keep, l + '.json'))), `web/i18n/${l}.json was changed by hand: change tools/i18n and run python3 tools/i18n_public.py`); }
  finally { L.forEach(l => fs.copyFileSync(path.join(keep, l + '.json'), path.join(dir, l + '.json'))); }
});
