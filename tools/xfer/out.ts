// One-off function `xfer-out` on STAGING: gives production's one-off function `xfer-in` the units of the sealed answer pack
// and the Progress Check rows of one release, encrypted with the public key that `xfer-in?do=key` made: only production can read the answer.
// After the release both functions become 410 stubs. How to use it: docs/camday-knowledge/standards/release-to-production.md
const TO = { kty: 'RSA', n: 'wFBZXRUiLfWjxqa3Ts_klXjy7f_7x1CgDg7f1iCGidZWKzSnuMSMpXrkw8rCUhMmbIbe_cukR0Yg4IQJ6Kkhf8EihUkqXfB2SiYs4yQsFhrPL5eHf6bwdNtJ7qTiWmNlun6-cX48q0cooNkg1RzJ1mIJc42BxzpighNrx7_NTqjTxZTG_BWXnPwuqj6iazybPSu0oSHL2XgXWbxRSl3dEfHUDV5jIKJn_25yM8kZYnQoMXV5mKzOwKQmAPjy4iDJZRqJOvjc0hQDLjolB0-n_cfoSRBrZtW0my4MHOcrEt5aadZaGX46UmJ6k_Ab3ML9XxiGSS4gdaSabjTTgX1neQ', e: 'AQAB', alg: 'RSA-OAEP-256' }, UNTIL = Date.parse('2026-12-24T02:00:00Z');
const UNIT = /^stage2[3-9]-unit\d\d$/, PAPER = 'esl*';   // what the owner approved: English Stages 3–9 and the English papers
const URL0 = Deno.env.get('SUPABASE_URL')!, SK = Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!;
const auth = { apikey: SK, Authorization: `Bearer ${SK}` };
const b64 = (s: string) => Uint8Array.from(atob(s.trim()), (c) => c.charCodeAt(0));
const zip = async (s: string) => new Uint8Array(await new Response(new Blob([s]).stream().pipeThrough(new CompressionStream('gzip'))).arrayBuffer());
async function unitsKey() {
  const k = Deno.env.get('UNITS_KEY'); if (k) return k;
  const r = await fetch(`${URL0}/rest/v1/rpc/get_app_secret`, { method: 'POST', headers: { ...auth, 'Content-Type': 'application/json' }, body: JSON.stringify({ p_name: 'units_key' }) });
  if (!r.ok) throw new Error('units key lookup ' + r.status); return await r.json();
}
// answer = RSA-OAEP(AES key) 256 bytes + iv 12 bytes + AES-GCM(gzip(text))
async function sealed(text: string) {
  const pub = await crypto.subtle.importKey('jwk', TO, { name: 'RSA-OAEP', hash: 'SHA-256' }, false, ['encrypt']);
  const raw = crypto.getRandomValues(new Uint8Array(32)), iv = crypto.getRandomValues(new Uint8Array(12)), k = await crypto.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  return new Response(new Blob([await crypto.subtle.encrypt('RSA-OAEP', pub, raw), iv, await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, k, await zip(text))]));
}
Deno.serve(async (req) => {
  if (Date.now() > UNTIL) return new Response('gone', { status: 410 });
  try {
    const q = new URL(req.url).searchParams;
    if (q.get('what') === 'papers') {
      const r = await fetch(`${URL0}/rest/v1/pc_papers?id=like.${PAPER}&select=*&order=id&limit=9&offset=${Number(q.get('from')) || 0}`, { headers: auth });
      if (!r.ok) throw new Error('papers ' + r.status); return sealed(await r.text());
    }
    const res = await fetch(`${URL0}/storage/v1/object/sealed/units.enc`, { headers: auth }); if (!res.ok) throw new Error('fetch ' + res.status);
    const raw = b64(await res.text()), dk = await crypto.subtle.importKey('raw', b64(await unitsKey()), 'AES-GCM', false, ['decrypt']);
    const gz = await crypto.subtle.decrypt({ name: 'AES-GCM', iv: raw.slice(0, 12) }, dk, raw.slice(12));
    const U = JSON.parse(await new Response(new Blob([gz]).stream().pipeThrough(new DecompressionStream('gzip'))).text());
    return sealed(JSON.stringify(Object.fromEntries(Object.entries(U).filter(([k]) => UNIT.test(k)))));
  } catch (e) { return Response.json({ error: String((e as Error).message || e) }, { status: 500 }); }
});
