import crypto from 'node:crypto';
// npm run audit -- sci7         structure + keys (check.cjs) and pc_lint for every paper of a prefix, one line each
// npm run audit -- status       how far each subject/stage is (papers written, reviewed, fixed, imported)
// Use this before asking an agent to look: it catches what a script can, so QA reads only what needs judgement.
import fs from 'node:fs'; import path from 'node:path'; import { execFileSync, spawnSync } from 'node:child_process';
const ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..'), PC2 = path.join(ROOT, 'content/private/pc2');
const arg = process.argv[2] || 'status', ls = (d, re) => fs.existsSync(d) ? fs.readdirSync(d).filter(f => re.test(f)) : [];

if (arg === 'status') {
  const S = JSON.parse(fs.readFileSync(path.join(ROOT, 'docs/camday-knowledge/progress/project-status.json'), 'utf8'));
  for (const pre of ['mat7', 'sci7', 'mat8', 'sci8', 'mat9', 'sci9']) {
    const bp = path.join(PC2, 'plan', pre + '-blueprint.json'), planned = fs.existsSync(bp) ? JSON.parse(fs.readFileSync(bp, 'utf8')).papers.length : 0;
    const n = re => ls(path.join(PC2, re[0]), re[1]).length;
    console.log(`${pre}: ${S.stages[pre] || '—'} · planned ${planned} · written ${n(['papers', new RegExp(`^${pre}-.*\\.paper\\.txt$`)])} · reviewed ${n(['reviews', new RegExp(`^${pre}-.*-qa\\.md$|^${pre}-.*-academic\\.md$`)])} · fixed ${n(['reviews', new RegExp(`^${pre}-.*-fixes\\.md$`)])} · imported ${ls(path.join(ROOT, 'web/content/demo/papers'), new RegExp(`^${pre}-.*\\.json$`)).length}`);
  }
  process.exit(0);
}
const files = ls(path.join(PC2, 'papers'), new RegExp(`^${arg}.*\\.paper\\.txt$`)).map(f => path.join(PC2, 'papers', f)); let bad = 0;
for (const f of files) {
  const r = spawnSync('node', [path.join(PC2, 'check.cjs'), f], { encoding: 'utf8' }), out = (r.stdout + r.stderr).trim().split('\n');
  const lv = (out.find(l => l.includes('levels by marks')) || '').replace(/^.*levels by marks: /, ''), ok = out.some(l => /: OK \(/.test(l));
  if (!ok) bad++; console.log(`${path.basename(f, '.paper.txt').padEnd(10)} ${ok ? 'OK  ' : 'FAIL'} ${lv}${ok ? '' : '  ' + out.filter(l => /^\s+- /.test(l)).join(' ').trim()}`);
}
// every picture of every checked paper must already be in the visual library (owner rule: save immediately)
for (const f of files) { const id = path.basename(f, '.paper.txt'), course = (id.startsWith('mat') ? 10 : 0) + Number(id[3]), lib = path.join(ROOT, `web/library/qfigs/stage${course}.json`);
  const pics = fs.existsSync(lib) ? JSON.parse(fs.readFileSync(lib, 'utf8')).pictures : [], used = new Set(pics.filter(p => p.fig && p.fig.src).map(p => p.fig.src)), ids = new Set(pics.map(p => p.id));
  // an identical picture is stored once under the hash id build_qfigs gives it, so a byte-equal copy counts as saved
  const saved = s => used.has(s) || (fs.existsSync(path.join(ROOT, 'web', s)) && ids.has('qf-' + crypto.createHash('sha1').update(fs.readFileSync(path.join(ROOT, 'web', s))).digest('hex').slice(0, 10)));
  const need = [...new Set([...fs.readFileSync(f, 'utf8').matchAll(/^img:\s*([^|\s]+)/gm)].map(m => `/media/papers/${id}/${m[1]}`))].filter(s => !saved(s));
  if (need.length) console.log(`LIBRARY ${id}: ${need.length} picture(s) not in the library yet (import, then python3 tools/build_qfigs.py ${course})`); }
// a graph whose gridlines are all lighter than #D0D0D0 cannot be read on paper (sci9-h-p1 hiker chart, VISUAL-007); warning only
const lum = h => { const n = parseInt(h.slice(1), 16); return 0.2126 * (n >> 16 & 255) + 0.7152 * (n >> 8 & 255) + 0.0722 * (n & 255); };
for (const f of files) { const id = path.basename(f, '.paper.txt');
  for (const m of fs.readFileSync(f, 'utf8').matchAll(/^img:\s*([^|\s]+)/gm)) { const s = path.join(ROOT, 'web/media/papers', id, m[1]); if (!fs.existsSync(s)) continue;
    const grid = [...fs.readFileSync(s, 'utf8').matchAll(/<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="(#[0-9A-Fa-f]{6})"/g)].filter(x => x[2] === x[4] && Math.abs(x[3] - x[1]) >= 150 && lum(x[5]) > 150);
    if (grid.length >= 5 && Math.min(...grid.map(x => lum(x[5]))) > 0xD0) console.log(`GRID    ${id} ${m[1]}: every gridline is lighter than #D0D0D0 and will not print; draw read-off lines #BDBDBD or darker`); } }
const lint = spawnSync('node', [path.join(ROOT, 'tools/pc_lint.mjs'), arg], { encoding: 'utf8' }); process.stdout.write(lint.stdout);
console.log(`audit ${arg}: ${files.length} papers, ${bad} failing check.cjs${lint.status ? ', pattern bugs found' : ''}`); process.exit(bad || lint.status ? 1 : 0);
