// One-off function `pack-repair` (27 Dec 2026, third use): public words of Unit Test questions that changed in web/content also change in the sealed pack, so a solution shows the words of the question.
// WORDS = [unit, question, old words, new words]; only these words are replaced, never a key. do=look says how often each was found and which questions of the units (with also=stage8-: of all units whose name begins so) still differ from web/content at COMMIT; do=write backs the pack up and writes it.
// Deployed as three imports: set.ts (globalThis.ONCE = '<random word>', COMMIT, NEW), _shared/grade-core.js at the commit (the server cannot load a module that is not in the deployed text) and this file at the commit; every call carries the word in the header x-once and goes through net.http_post in the database. Then a 410 stub.
// deno-lint-ignore-file no-explicit-any
const WORDS: [string, string, string, string][] = [
  ["stage5-unit02", "p5u02v3Aq13", "Ruby tapped bottles filled with different amounts of water.", "Ruby blew across the top of bottles filled with different amounts of water."],
  ["stage5-unit02", "p5u02v3Aq14", "Ruby tapped bottles filled with different amounts of water.", "Ruby blew across the top of bottles filled with different amounts of water."],
  ["stage5-unit02", "p5u02v3Aq13", "Which bottle gave the highest note when tapped?", "Which bottle gave the highest note?"],
  ["stage5-unit02", "p5u02v3Aq14", "What is the pattern when tapping?", "What is the pattern when she blows across the bottles?"],
  ["stage4-unit04", "p4u04v3Bq12", "A survey counted animals in two habitats in a park.", "A survey counted the animals at a pond in a park."],
  ["stage4-unit04", "p4u04v3Bq13", "A survey counted animals in two habitats in a park.", "A survey counted the animals at a pond in a park."],
  ["stage4-unit04", "p4u04v3Bq14", "A survey counted animals in two habitats in a park.", "A survey counted the animals at a pond in a park."],
  ["stage8-unit13", "s8u13v3Bq12", "Carbon dioxide and temperature from an ice core.", "Carbon dioxide in the air, measured in an ice core."],
  ["stage8-unit13", "s8u13v3Bq13", "Carbon dioxide and temperature from an ice core.", "Carbon dioxide in the air, measured in an ice core."],
  ["stage8-unit13", "s8u13v3Bq14", "Carbon dioxide and temperature from an ice core.", "Carbon dioxide in the air, measured in an ice core."],
  ["stage7-unit08", "s7u08v3Aq22", "A person with indigestion has too much acid in their stomach.", "A lake has become acidic because of acid rain."],
  ["stage7-unit08", "s7u08v3Aq22", "A lake has become acidic because of acid rain. What do farmers and scientists add to neutralise it?", "What do farmers and scientists add to neutralise the water?"],
  ["stage6-unit03", "p6u03v3Bq09", "A rock was tested for hardness by scratching it with different objects.", "Three rocks were tested for hardness by scratching them with different objects."],
  ["stage6-unit03", "p6u03v3Bq10", "A rock was tested for hardness by scratching it with different objects.", "Three rocks were tested for hardness by scratching them with different objects."],
  ["stage6-unit03", "p6u03v3Bq11", "A rock was tested for hardness by scratching it with different objects.", "Three rocks were tested for hardness by scratching them with different objects."],
  ["stage6-unit03", "p6u03v3Bq12", "A rock was tested for hardness by scratching it with different objects.", "Three rocks were tested for hardness by scratching them with different objects."],
  ["stage8-unit14", "s8u14v3Bq08", "light and particles from the Sun", "light from the Sun"],
  ["stage7-unit04", "s7u04v3Bq15", "Ben puts yeast into three flasks of warm water: one with sugar, one without sugar, and one with sugar but in ice water. A balloon covers each flask.", "Ben puts yeast into three flasks: one with warm water and sugar, one with warm water and no sugar, and one with ice water and sugar. A balloon covers each flask."],
  ["stage7-unit04", "s7u04v3Bq16", "Ben puts yeast into three flasks of warm water: one with sugar, one without sugar, and one with sugar but in ice water. A balloon covers each flask.", "Ben puts yeast into three flasks: one with warm water and sugar, one with warm water and no sugar, and one with ice water and sugar. A balloon covers each flask."],
  ["stage7-unit04", "s7u04v3Bq17", "Ben puts yeast into three flasks of warm water: one with sugar, one without sugar, and one with sugar but in ice water. A balloon covers each flask.", "Ben puts yeast into three flasks: one with warm water and sugar, one with warm water and no sugar, and one with ice water and sugar. A balloon covers each flask."],
  ["stage8-unit05", "s8u05v3Aq11", "Solubility curves for two salts.", "Solubility curves for two salts. The saturated solution is made with 100 g of water. No water evaporates during cooling."],
  ["stage2-unit01", "y2u01tAq10", "Which letter is made from rock?", "Which letter shows a thing made from rock?"],
  ["stage2-unit05", "y2u05tAq03", "Which letter gives out its own light?", "Which letter shows a thing that gives out its own light?"],
  ["stage2-unit05", "y2u05tBq03", "The Sun is low in the morning. Which shadow is then?", "The Sun is low in the morning. Which shadow do you see then?"],
];
// pictures that belong to another question go out
const NOFIG: [string, string][] = [["stage7-unit02", "s7u02v3Bq15"], ["stage8-unit05", "s8u05v3Aq05"]];
// the explanations of these questions are read once more, because their options or their task have new words
const READ = ['p5u02v3Aq13', 'p5u02v3Aq14', 'p4u04v3Bq12', 's8u13v3Bq12', 's8u13v3Bq13', 's7u08v3Aq22', 'p6u03v3Bq12', 's7u04v3Bq15', 's7u04v3Bq17', 's8u12v3Bq10', 's8u14v3Bq08', 'y2u02tBq03'];
// globalThis.NEW = { unit: { question id: the whole question with its keys } } stands only in the deployed text, never in git: that question is replaced. What stripKeys leaves of it has to be the question of web/content at COMMIT.
const NEW: Record<string, Record<string, any>> = (globalThis as any).NEW || {};
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!, auth = { apikey: SK, Authorization: `Bearer ${SK}` };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0)), S = `${URL0}/storage/v1/object/sealed/`;
Deno.serve(async (req) => {
  if (req.headers.get('x-once') !== (globalThis as any).ONCE) return new Response('not found', { status: 404 });
  try {
    const res = await fetch(S + 'units.enc', { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    let k = Deno.env.get('UNITS_KEY');
    if (!k) { const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: '{"p_name":"units_key"}' }); if (!r.ok) throw new Error('secret ' + r.status); k = await r.json(); }
    const old = await res.text(), raw = b64(old), key = await crypto.subtle.importKey('raw', b64(k!), 'AES-GCM', false, ['decrypt', 'encrypt']);
    const U: any = JSON.parse(await new Response(new Blob([await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, key, raw.slice(12))]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    const all = (P: any): any[] => Object.values(P).filter(Array.isArray).flat() as any[], found: Record<string, number[]> = {}; let changed = 0;
    for (const [u, id, a, b] of WORDS) {
      const q = all(U[u].papers).find((x) => x.id === id); let n = 0;
      const go = (o: any) => { for (const f in o) { if (typeof o[f] === 'string') { if (o[f].includes(a) && !o[f].includes(b)) { o[f] = o[f].split(a).join(b); n++; } } else if (o[f] && typeof o[f] === 'object') go(o[f]); } };
      if (q) go(q); (found[id] = found[id] || []).push(q ? n : -1); changed += n;
    }
    for (const [u, id] of NOFIG) { const q = all(U[u].papers).find((x) => x.id === id), n = q?.fig ? 1 : 0; if (n) delete q.fig; (found[id] = found[id] || []).push(q ? n : -1); changed += n; }
    for (const u in NEW) for (const id in NEW[u]) for (const P of Object.values(U[u].papers) as any[]) { const i = Array.isArray(P) ? P.findIndex((x) => x.id === id) : -1; if (i >= 0) { const n = JSON.stringify(P[i]) === JSON.stringify(NEW[u][id]) ? 0 : 1; P[i] = NEW[u][id]; found[id] = [n]; changed += n; } }
    const G = (globalThis as any).GradeCore, flat = (o: any): string => JSON.stringify(o, (_, v) => v && typeof v === 'object' && !Array.isArray(v) ? Object.fromEntries(Object.entries(v).sort(([a], [b]) => a < b ? -1 : 1)) : v);
    const also = new URL(req.url).searchParams.get('also') || '', differ: string[] = [], apart: Record<string, string[]> = {}, pub = (q: any) => JSON.stringify([q.prompt, q.ctx || '', (q.options || []).map((o: any) => o.t)]);
    for (const u of new Set([...WORDS.map((w) => w[0]), ...NOFIG.map((w) => w[0]), ...Object.keys(NEW), ...Object.keys(U).filter((u) => also && u.startsWith(also))])) { const c = await (await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${(globalThis as any).COMMIT}/web/content/${u}.json`)).json();
      for (const q of all(c.tests || {})) { const p = all(U[u].papers || {}).find((x) => x.id === q.id); if (!p || pub(p) !== pub(q) || NEW[u]?.[q.id] && flat(G.stripKeys(p)) !== flat(q)) { differ.push(q.id); if (p) apart[q.id] = [pub(p), pub(q)]; } } }
    const say = (o: any): string[] => typeof o === 'string' ? [o] : o && typeof o === 'object' ? Object.entries(o).filter(([f]) => !/^(ok|a|answer|id|obj|skill|type|diff|sec|fig)$/.test(f)).flatMap(([, v]) => say(v)) : [];
    const read = Object.fromEntries(READ.map((id) => [id, say(Object.values(U).flatMap((x: any) => all(x.papers || {})).find((x) => x.id === id))]));
    const out = { units: Object.keys(U).length, found, changed, differ, ...(new URL(req.url).searchParams.get('do') === 'look' ? { read, apart } : {}) };
    if (new URL(req.url).searchParams.get('do') !== 'write' || !changed) return Response.json(out);
    const bak = `units.enc.bak-${new Date().toISOString().replace(/[:.]/g, '-')}`, T = { ...auth, 'Content-Type': 'text/plain' };
    const b = await fetch(S + bak, { method: 'POST', headers: T, body: old }); if (!b.ok) throw new Error('backup ' + b.status);
    const iv = crypto.getRandomValues(new Uint8Array(12)), gz = new Uint8Array(await new Response(new Blob([JSON.stringify(U)]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
    const ct = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, gz)), full = new Uint8Array(12 + ct.length); full.set(iv); full.set(ct, 12);
    let s = ''; for (let i = 0; i < full.length; i += 0x8000) s += String.fromCharCode(...full.subarray(i, i + 0x8000));
    const up = await fetch(S + 'units.enc', { method: 'PUT', headers: { ...T, 'x-upsert': 'true' }, body: btoa(s) + '\n' }); if (!up.ok) throw new Error('upload ' + up.status + ' (backup ' + bak + ' kept)');
    return Response.json({ ...out, backup: bak, bytes: full.length });
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
