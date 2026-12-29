// Writes papers into public.pc_papers of the project it runs in, not live yet. Temporary function, two files (python3 tools/xfer/pack.py makes the first and prints the second):
//   p.ts = one piece of the JSON text of the papers (a call may have 64 KB) and index.ts:
//   import P from './p.ts'; import load from 'https://raw.githubusercontent.com/<repo>/<commit>/tools/xfer/load.ts'; load(P, '<name>', <piece>, <pieces>);
// Every call puts its piece into the private bucket (sealed/xfer/). Call the last piece when the others have answered: it writes the rows and removes the pieces.
// Afterwards: update pc_papers set live = true where …; then put a 410 stub in its place.
// deno-lint-ignore-file no-explicit-any
export default (piece: string, name: string, n: number, of: number) => Deno.serve(async () => {
  const k = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') || '', u = Deno.env.get('SUPABASE_URL') || '', auth = { apikey: k, Authorization: 'Bearer ' + k };
  const all = Array.from({ length: of }, (_, i) => i + 1), at = (i: number) => `${u}/storage/v1/object/sealed/xfer/${name}-${i}`;
  const put = await fetch(at(n), { method: 'POST', headers: { ...auth, 'Content-Type': 'text/plain', 'x-upsert': 'true' }, body: piece });
  if (!put.ok) return new Response(`${name} piece ${n}: ${put.status} ${await put.text()}`, { status: 500 });
  if (n < of) return new Response(`${name} piece ${n} of ${of} is there`);
  const got = await Promise.all(all.map((i) => fetch(at(i), { headers: auth })));
  if (got.some((r) => !r.ok)) return new Response(`${name}: call this one again after ${all.filter((i) => !got[i - 1].ok)}`, { status: 409 });
  const P: any[] = JSON.parse((await Promise.all(got.map((r) => r.text()))).join(''));
  // Checkpoint papers stand as stage 16 and 19, as in tools/cp_build.mjs
  const rows = P.map((p) => ({ id: p.id, subject: p.subject, set_code: p.set, level: p.level, stage: p.stage + (/^cp/.test(p.id) ? 10 : 0), number: p.number, title: p.title, minutes: p.minutes, max: p.max, live: false, body: p, updated_at: new Date().toISOString() }));
  const r = await fetch(u + '/rest/v1/pc_papers?on_conflict=id', { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(rows) });
  if (r.ok) await Promise.all(all.map((i) => fetch(at(i), { method: 'DELETE', headers: auth })));
  return new Response(rows.map((x) => x.id).join(' ') + ' ' + r.status + ' ' + (r.ok ? '' : await r.text()), { status: r.ok ? 200 : 500 });
});
