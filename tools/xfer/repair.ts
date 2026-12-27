// One-off function `pack-repair` (27 Dec 2026, second use): public words of Unit Test questions that changed in web/content also change in the sealed pack, so a solution shows the words of the question.
// WORDS = [unit, question, old words, new words]; only these words are replaced, never a key. do=look says how often each was found and which questions of the units still differ from web/content at COMMIT; do=write backs the pack up and writes it.
// Deployed as the import of this file at a commit and globalThis.ONCE = '<random word>'; every call carries the word in the header x-once and goes through net.http_post in the database. Then a 410 stub.
// deno-lint-ignore-file no-explicit-any
const WORDS: [string, string, string, string][] = [
  ["stage17-unit16", "m7u16v3Bq26", "Ella must not be more than 5 minutes late. Which bus should she choose, and why?", "Ella must not be more than 5 minutes late. Based on these five days, which bus should she choose, and why?"],
  ["stage17-unit16", "m7u16v3Bq26", "Bus A: its range is smaller", "Bus A: it was never over 5 minutes late"],
  ["stage19-unit02", "m9u02v3Aq26", "The distance travelled is s = (u + v)t/2. Make v the subject of the formula.", "The distance travelled is s = (u + v)t/2, where t ≠ 0. Make v the subject of the formula."],
  ["stage19-unit02", "m9u02v3Aq27", "Write 2/x − 1/(x + 2) as a single fraction.", "Write 2/x − 1/(x + 2) as a single fraction, where x ≠ 0 and x ≠ −2."],
  ["stage19-unit09", "m9u09v3Aq15", "Which is the first term of 3n − 1 that is greater than 140? Give its position n.", "What is the position n of the first term of 3n − 1 that is greater than 140?"],
  ["stage19-unit09", "m9u09v3Bq15", "Which is the first term of 7n + 4 that is greater than 300? Give its position n.", "What is the position n of the first term of 7n + 4 that is greater than 300?"],
  ["stage7-unit12", "s7u12v3Bq19", "Fatima wants to show that a pencil 'wire' conducts.", "Fatima wants to show that a pencil 'wire' conducts. She finishes her drawing before she connects anything."],
  ["stage7-unit12", "s7u12v3Bq20", "Fatima wants to show that a pencil 'wire' conducts.", "Fatima wants to show that a pencil 'wire' conducts. She finishes her drawing before she connects anything."],
  ["stage7-unit12", "s7u12v3Bq10", "How many of these cells, joined in series to the same lamp, would give a current of 0.9 A?", "If the pattern goes on, how many of these cells, joined in series to the same lamp, would give a current of 0.9 A?"],
  ["stage7-unit12", "s7u12v3Aq09", "A student builds series circuits and measures the current.", "A student builds series circuits from identical cells and identical lamps, and measures the current."],
  ["stage7-unit12", "s7u12v3Aq10", "A student builds series circuits and measures the current.", "A student builds series circuits from identical cells and identical lamps, and measures the current."],
  ["stage7-unit12", "s7u12v3Aq11", "A student builds series circuits and measures the current.", "A student builds series circuits from identical cells and identical lamps, and measures the current."],
  ["stage9-unit05", "s9u05v3Bq11", "Sodium chloride and water", "Potassium chloride and water"],
  ["stage9-unit05", "s9u05v3Bq11", "Magnesium oxide and silicon dioxide", "Calcium oxide and silicon dioxide"],
  ["stage9-unit05", "s9u05v3Bq11", "Oxygen and sodium chloride", "Oxygen and potassium chloride"],
  ["stage9-unit03", "s9u03v3Aq21", "Explain how identical twins form, and why they are always the same sex.", "Explain how identical twins form, and why they are normally the same sex."],
  ["stage9-unit03", "s9u03v3Bq01", "all the human genes are mapped", "the Human Genome Project is completed"],
  ["stage9-unit12", "s9u12v3Aq19", "Leo compares two torches with identical lamps: torch A has two cells in series and torch B has two identical cells in parallel.", "Leo compares two torches with identical lamps. All four cells are new and identical: torch A has two cells in series and torch B has two cells in parallel."],
  ["stage9-unit12", "s9u12v3Aq20", "Leo compares two torches with identical lamps: torch A has two cells in series and torch B has two identical cells in parallel.", "Leo compares two torches with identical lamps. All four cells are new and identical: torch A has two cells in series and torch B has two cells in parallel."],
  ["stage7-unit12", "s7u12v3Bq24", "A student connects an ammeter in a circuit and it reads a negative value. Explain what is wrong and how to fix it.", "The ammeter in a student's circuit reads −0.3 A, although it is not broken. Explain why the reading is negative, and how to get a positive reading."],
];
// the explanations of these questions are read once more, because their options or their task have new words
const READ = ['m7u16v3Bq26', 's9u05v3Bq11', 's9u03v3Aq21', 's7u12v3Bq24'];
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
    const differ: string[] = [], pub = (q: any) => JSON.stringify([q.prompt, q.ctx || '', (q.options || []).map((o: any) => o.t)]);
    for (const u of new Set(WORDS.map((w) => w[0]))) { const c = await (await fetch(`https://raw.githubusercontent.com/mrphe996/atomic-checkpoint/${(globalThis as any).COMMIT}/web/content/${u}.json`)).json();
      for (const q of all(c.tests)) { const p = all(U[u].papers).find((x) => x.id === q.id); if (!p || pub(p) !== pub(q)) differ.push(q.id); } }
    const say = (o: any): string[] => typeof o === 'string' ? [o] : o && typeof o === 'object' ? Object.entries(o).filter(([f]) => !/^(ok|a|answer|id|obj|skill|type|diff|sec|fig)$/.test(f)).flatMap(([, v]) => say(v)) : [];
    const read = Object.fromEntries(READ.map((id) => [id, say(Object.values(U).flatMap((x: any) => all(x.papers || {})).find((x) => x.id === id))]));
    const out = { units: Object.keys(U).length, found, changed, differ, ...(new URL(req.url).searchParams.get('do') === 'look' ? { read } : {}) };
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
