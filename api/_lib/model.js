// The one place that asks an AI model (AI-CF-01): Gemma 4 on Cloudflare Workers AI, which keeps none of the words and trains on none (its docs, "Data usage").
// Secret CF_AI_TOKEN: a Cloudflare API token that may only use Workers AI. Without it, when the free share of the day (10,000 neurons, new at 07:00 in Vietnam) is used up,
// or when the answer cannot be read, ask() gives null and every caller goes on without AI. It never throws.
const URL_AI = 'https://api.cloudflare.com/client/v4/accounts/d15129fc90deb3d00d0b8194e6f16dfa/ai/v1/chat/completions';   // the number of the account, not a secret
export const hasModel = env => !!env('CF_AI_TOKEN');
/** A mark: one yes or no for every point of the scheme, then the words for the learner. */
export const marks = n => ({ points: { type: 'array', items: { type: 'boolean' }, minItems: n, maxItems: n }, feedback: { type: 'string' } });
/** One question → the JSON object that was asked for, or null. props: its fields (JSON Schema), in the order in which the model writes them; image: a data URL. */
export async function ask(env, f, { system, user, image, props, max, temperature = 0 }) {
  if (!hasModel(env)) return null;
  try {
    const r = await f(URL_AI, { method: 'POST', signal: AbortSignal.timeout(25000), headers: { Authorization: `Bearer ${env('CF_AI_TOKEN')}`, 'content-type': 'application/json' },
      body: JSON.stringify({ model: '@cf/google/gemma-4-26b-a4b-it', max_tokens: max, temperature, chat_template_kwargs: { enable_thinking: false },   // thinking first was no better at marking, six times as dear and cut off one answer in ten
        ...(props ? { response_format: { type: 'json_schema', json_schema: { name: 'reply', schema: { type: 'object', properties: props, required: Object.keys(props), additionalProperties: false } } } } : {}),
        messages: [{ role: 'system', content: system }, { role: 'user', content: image ? [{ type: 'image_url', image_url: { url: image } }, { type: 'text', text: user }] : user }] }) });
    if (!r.ok) { console.error('AI model: HTTP ' + r.status); return null; }
    const m = String((await r.json()).choices[0].message.content).match(/\{[\s\S]*\}/);
    return m ? JSON.parse(m[0]) : null;
  } catch (e) { return null; }
}
