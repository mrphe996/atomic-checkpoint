// Where does this build run? Vercel and Cloudflare (Workers Builds) say it in different words. hosted: false on our own machine, where every file stays (CF-MOVE-01).
const e = process.env;
export const hosted = !!(e.VERCEL || e.WORKERS_CI), branch = e.VERCEL_GIT_COMMIT_REF || e.WORKERS_CI_BRANCH || '', sha = e.VERCEL_GIT_COMMIT_SHA || e.WORKERS_CI_COMMIT_SHA || '';
export const production = e.VERCEL_ENV === 'production' || (!!e.WORKERS_CI && branch === 'main');
// Vercel keeps the settings of both sites in its dashboard; for Cloudflare they stand here. All of them are public: the site sends them to every visitor in /config.js (the keys are of the kind sb_publishable_)
const site = (ref, key) => ({ ATOMIC_MODE: 'live', SUPABASE_URL: `https://${ref}.supabase.co`, SUPABASE_ANON_KEY: key, API_BASE: `https://${ref}.supabase.co/functions/v1/api`, SIGNUP_URL: `https://${ref}.supabase.co/functions/v1/signup`, DIRECT_SIGNUP: 'on', PAYOS: 'on' });
if (e.WORKERS_CI) for (const [k, v] of Object.entries(production ? site('camrubtiydncxqyjmkja', 'sb_publishable_AMpQHxADPL3BTxwVIbtbAA_zsgPu57E') : { ...site('condufamthngjudcdtgs', 'sb_publishable_4qi61SaPrMO_cDsEWcfOag_QJac0izy'), CARD_PAY: 'dodo' })) e[k] ||= v;
