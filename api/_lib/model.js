// The one place that asks an AI model (AI-CF-01): Gemma 4 on Cloudflare Workers AI, which keeps none of the words and trains on none (its docs, "Data usage").
// The question goes to /ai of the site (cloudflare/worker.js) with a key that the database of this project made for itself (migration ai_door). Without that key, when the free share of the day
// (10,000 neurons, new at 07:00 in Vietnam) is used up, or when the answer cannot be read, ask() gives null and every caller goes on without AI. It never throws.
import { site } from './publicq.js';
const KEYS = {};
/** The key of the door to the model, or null: no AI here. */
export async function door(env, f) {
  const url = env('SUPABASE_URL'), svc = env('SUPABASE_SERVICE_ROLE_KEY'); if (!url || !svc) return null;
  return KEYS[url] = KEYS[url] || await f(`${url}/rest/v1/rpc/ai_door`, { method: 'POST', headers: { apikey: svc, Authorization: `Bearer ${svc}`, 'Content-Type': 'application/json' }, body: '{}' }).then(r => (r.ok ? r.json() : null)).catch(() => null);
}
/** A mark: one yes or no for every point of the scheme, then the words for the learner. */
export const marks = n => ({ points: { type: 'array', items: { type: 'boolean' }, minItems: n, maxItems: n }, feedback: { type: 'string' } });
/** One question → the JSON object that was asked for, or null. props: its fields (JSON Schema), in the order in which the model writes them; image: a data URL. */
export async function ask(env, f, { system, user, image, props, max, temperature = 0 }) {
  const key = await door(env, f); if (!key) return null;
  try {
    const r = await f(site(env) + '/ai', { method: 'POST', signal: AbortSignal.timeout(25000), headers: { Authorization: 'Bearer ' + key, 'content-type': 'application/json' },
      body: JSON.stringify({ max_tokens: max, temperature, chat_template_kwargs: { enable_thinking: false },   // thinking first was no better at marking, six times as dear and cut off one answer in ten
        ...(props ? { response_format: { type: 'json_schema', json_schema: { name: 'reply', schema: { type: 'object', properties: props, required: Object.keys(props), additionalProperties: false } } } } : {}),
        messages: [{ role: 'system', content: system }, { role: 'user', content: image ? [{ type: 'image_url', image_url: { url: image } }, { type: 'text', text: user }] : user }] }) });
    if (!r.ok) { console.error('AI model: HTTP ' + r.status); return null; }
    const m = String((await r.json()).choices[0].message.content).match(/\{[\s\S]*\}/);
    return m ? JSON.parse(m[0]) : null;
  } catch (e) { return null; }
}
