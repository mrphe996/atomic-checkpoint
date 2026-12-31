// The functions `api` and `signup` take their shared files from the commit that is written into their index.ts. A shared file that has changed since is not on the server,
// whatever commit index.ts itself is deployed from: on 31 Dec 2026 the trial server marked with the rules of the night before all day long (API-PIN-01).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import { execFileSync } from 'node:child_process'; import { fileURLToPath } from 'node:url';
const ROOT = fileURLToPath(new URL('..', import.meta.url)), rd = f => fs.readFileSync(ROOT + f, 'utf8'), git = (...a) => execFileSync('git', a, { cwd: ROOT, maxBuffer: 1 << 28, stdio: ['ignore', 'pipe', 'ignore'] }).toString();
for (const [fn, src] of [['api', 'edge/index.ts'], ['signup', 'edge/signup-index.ts']]) test(`${fn}: the commit in its index.ts has the shared files of this tree`, t => {
  const idx = rd(`supabase/functions/${fn}/index.ts`), pin = [...new Set([...idx.matchAll(/atomic-checkpoint\/([0-9a-f]{40})\//g)].map(m => m[1]))], again = `build it again and deploy it from that commit (docs/camday-knowledge/standards/release-to-production.md, "The tree")`; assert.equal(pin.length, 1, 'one commit');
  assert.equal(idx, rd(src).replaceAll('__LIB__', `https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${pin[0]}/supabase/functions/_shared`).replaceAll('__UNITS__', './sealed.js').replaceAll('__SEALED__', 'storage'), `${src} has changed: ${again}`);
  try { git('cat-file', '-e', pin[0] + '^{commit}'); } catch (e) { return t.skip('this checkout does not hold the commit'); }
  const used = new Set(), walk = f => { if (used.has(f)) return; used.add(f); for (const m of rd('supabase/functions/_shared/' + f).matchAll(/(?:from|import) '\.\/([\w.-]+)'/g)) walk(m[1]); }; for (const m of idx.matchAll(/_shared\/([\w.-]+)'/g)) walk(m[1]);
  const old = [...used].filter(f => git('show', `${pin[0]}:supabase/functions/_shared/${f}`) !== rd('supabase/functions/_shared/' + f)); assert.ok(used.size > 1); assert.deepEqual(old, [], `changed since ${pin[0].slice(0, 8)}: ${again}`);
});
