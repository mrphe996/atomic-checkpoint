// One-off: copies files from the repo (commit-pinned, while it is still public) into the private buckets. It can only read
//   supabase/sealed/units.enc, supabase/sealed/audio/<book>/<track>.enc      → bucket `sealed` (same name after supabase/sealed/)
//   web/media/books|read|xp/<file>                                           → bucket `lesson-docs` (name after web/media/)
// and only writes that same name, so it needs no secret of its own. Delete it once the copy is done.
const RULES: [RegExp, string, number][] = [
  [/^supabase\/sealed\/(units\.enc|audio\/[a-z0-9]+\/[a-z0-9-]+\.enc)$/, 'sealed', 'supabase/sealed/'.length],
  [/^web\/media\/((books|read|xp)\/[A-Za-z0-9_\-/.]+\.(pdf|webp|jpg|mp4|json))$/, 'lesson-docs', 'web/media/'.length],
];
const TYPES: Record<string, string> = { pdf: 'application/pdf', webp: 'image/webp', jpg: 'image/jpeg', mp4: 'video/mp4', json: 'application/json', enc: 'application/octet-stream' };
// batch mode { ref, from, n, only, again }: copies lines from..from+n of tools/private-files.txt at that commit (only = 'sealed' | 'lesson-docs'); again: also files that are there already (books printed again)
async function copy(ref: string, file: string, again: boolean) {
  const rule = RULES.find(([re]) => re.test(file || ''));
  if (!rule || String(file).includes('..')) return { file, error: 'bad file' };
  const name0 = String(file).slice(rule[2]), sk0 = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;   // already there (an earlier batch): skip
  const has = !again && await fetch(`${Deno.env.get('SUPABASE_URL')}/storage/v1/object/info/${rule[1]}/${name0}`, { headers: { apikey: sk0, Authorization: `Bearer ${sk0}` } });
  if (has && has.ok) return { file, bytes: 0, skipped: true };
  const r = await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${ref}/${file}`);
  if (!r.ok) return { file, error: 'fetch ' + r.status };
  const body = await r.arrayBuffer(), name = String(file).slice(rule[2]), sk = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
  const up = await fetch(`${Deno.env.get('SUPABASE_URL')}/storage/v1/object/${rule[1]}/${name}`, { method: 'POST',
    headers: { apikey: sk, Authorization: `Bearer ${sk}`, 'Content-Type': TYPES[name.split('.').pop()!] || 'application/octet-stream', 'x-upsert': 'true', 'cache-control': 'max-age=3600' }, body });
  return up.ok ? { file, bytes: body.byteLength } : { file, error: (await up.text()).slice(0, 120) };
}
Deno.serve(async (req: Request) => {
  const { ref, from = 0, n = 20, only, again = false } = await req.json().catch(() => ({}));
  if (!/^[0-9a-f]{40}$/.test(ref || '')) return Response.json({ error: 'bad ref' }, { status: 400 });
  const l = await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${ref}/tools/private-files.txt`);
  if (!l.ok) return Response.json({ error: 'list ' + l.status }, { status: 502 });
  const all = (await l.text()).split('\n').filter(Boolean).filter(f => !only || RULES.find(([re]) => re.test(f))?.[1] === only);
  const part = all.slice(Number(from), Number(from) + Math.min(Number(n), 60)), out = [];
  for (let i = 0; i < part.length; i += 2) out.push(...await Promise.all(part.slice(i, i + 2).map(f => copy(ref, f, again === true).catch(e => ({ file: f, error: String(e) })))));
  const bad = out.filter(x => x.error);
  return Response.json({ total: all.length, from, done: out.length - bad.length, bytes: out.reduce((t, x) => t + (x.bytes || 0), 0), bad }, { status: bad.length ? 207 : 200 });
});
