// A practice question with its mark scheme, as the page has it (public anyway): /content/<unit>.json of the site that belongs to this project.
const PUB = {};
export const site = env => (String(env('SUPABASE_URL')).includes('condufamthngjudcdtgs') ? 'https://camday-staging.thidodaihochehe.workers.dev' : 'https://camday.academy');
export async function publicQ(unit, id, env, f = fetch) {
  if (!/^stage\d{1,2}-unit\d{2}$/.test(String(unit || ''))) return null;
  const get = PUB[unit] = PUB[unit] || f(`${site(env)}/content/${unit}.json`).then(r => (r.ok ? r.json() : null)).catch(() => null);
  for (const u of Object.keys(PUB).slice(0, -5)) delete PUB[u];   // a unit takes several MB of memory
  const c = await get; if (!c) { delete PUB[unit]; return null; }
  for (const s of c.sections || []) for (const k of ['req', 'prac', 'adv', 'ext', 'more', 'reserve']) for (const q of s[k] || []) if (q.id === id) return q;
  return null;
}
