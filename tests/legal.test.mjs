// The policies: one file per version, never edited; a version to come is announced and counts from its day on (docs/camday-knowledge/standards/family-law.md)
import test from 'node:test'; import assert from 'node:assert'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { execFileSync } from 'node:child_process';
const D = 'web/legal/', read = (v, l) => JSON.parse(fs.readFileSync(`${D}${v}.${l}.json`, 'utf8')), versions = [...new Set(fs.readdirSync(D).map(f => f.slice(0, 10)))].sort();
const shape = x => Array.isArray(x) ? x.map(shape) : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([k, v]) => [k, shape(v)])) : 0;
function config(env, now) {
  const f = path.join(os.tmpdir(), `cfg-${process.pid}.js`); execFileSync('node', ['tools/write-config.mjs'], { env: { ...process.env, VERCEL_ENV: env, CONFIG_OUT: f }, stdio: 'ignore' });
  const window = {}, src = fs.readFileSync(f, 'utf8'); fs.unlinkSync(f); class Day extends Date { static now() { return Date.parse(now); } constructor(...a) { super(...(a.length ? a : [Day.now()])); } }
  new Function('window', 'document', 'Date', src)(window, { createElement: () => ({}), head: { appendChild() {} } }, Day); return window.ATOMIC_CONFIG;
}
test('both languages of a version have the same parts', () => { for (const v of versions) { assert.deepEqual(shape(read(v, 'vi')), shape(read(v, 'en')), v); assert.equal(read(v, 'vi').version, v); } });
test('a version to come differs from the one before only where it says so', () => {
  const next = config('preview', '2026-12-30T00:00:00Z').legalNext; if (!next) return; const old = versions[versions.indexOf(next) - 1];
  for (const l of ['vi', 'en']) { const a = JSON.stringify(read(old, l).pages), b = read(next, l), lines = x => new Set(JSON.stringify(x, null, 1).split('\n').map(s => s.trim().replace(/,$/, '')));
    const A = lines(JSON.parse(a)), fresh = [...lines(b.pages)].filter(s => !A.has(s)); assert.deepEqual(fresh.map(s => JSON.parse(s)), b.changes.map(c => c[1]), l); }
});
test('it counts from its day on, in Vietnam, and is announced before', () => {
  const next = config('preview', '2026-12-30T00:00:00Z').legalNext; if (!next) return; const eve = new Date(Date.parse(next) - 7 * 36e5 - 1000).toISOString(), day = new Date(Date.parse(next) - 7 * 36e5).toISOString();
  const a = config('preview', eve), b = config('preview', day); assert.equal(a.legalNext, next); assert.notEqual(a.legalVersion, next); assert.equal(b.legalVersion, next); assert.equal(b.legalNext, '');
});
