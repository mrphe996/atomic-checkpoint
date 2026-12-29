// Writes papers into public.pc_papers of the project it runs in, not live yet. Temporary function, two files: p.json (an array of papers) and index.ts:
//   import P from './p.json' with { type: 'json' }; import load from 'https://raw.githubusercontent.com/<repo>/<commit>/tools/xfer/load.ts'; load(P);
// Several papers in one call (a file may have 64 KB): p.ts = export default '<base64 of the gzipped array>' (python3 tools/xfer/pack.py <id> …) and import P from './p.ts'.
// Afterwards: update pc_papers set live = true where …; then put a 410 stub in its place.
// deno-lint-ignore-file no-explicit-any
export default (x: any[] | string) => Deno.serve(async () => {
  const P: any[] = typeof x === 'string' ? await new Response(new Blob([Uint8Array.from(atob(x), (c) => c.charCodeAt(0))]).stream().pipeThrough(new DecompressionStream('gzip'))).json() : x;
  const k = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY') || '', u = Deno.env.get('SUPABASE_URL') || '';
  const rows = P.map((p) => ({ id: p.id, subject: p.subject, set_code: p.set, level: p.level, stage: p.stage, number: p.number, title: p.title, minutes: p.minutes, max: p.max, live: false, body: p, updated_at: new Date().toISOString() }));
  const r = await fetch(u + '/rest/v1/pc_papers?on_conflict=id', { method: 'POST', headers: { apikey: k, Authorization: 'Bearer ' + k, 'Content-Type': 'application/json', Prefer: 'resolution=merge-duplicates,return=minimal' }, body: JSON.stringify(rows) });
  return new Response(rows.map((x) => x.id).join(' ') + ' ' + r.status + ' ' + (r.ok ? '' : await r.text()), { status: r.ok ? 200 : 500 });
});
