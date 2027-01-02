// node tests/ai-model.test.mjs — the one place that asks the AI model (api/_lib/model.js, AI-CF-01), with a stand-in for Cloudflare
import assert from 'node:assert';
import fs from 'node:fs';
import { ask, hasModel, marks } from '../api/_lib/model.js';
const E = k => ({ CF_AI_TOKEN: 'secret' })[k], sent = [], f = (status, content) => async (url, o) => { sent.push({ url, o, b: JSON.parse(o.body) }); return { ok: status === 200, status, json: async () => ({ choices: [{ message: { content } }] }) }; };
const q = { system: 'S', user: 'U', props: marks(3), max: 300 };
assert.equal(hasModel(() => ''), false); assert.equal(hasModel(E), true);
assert.equal(await ask(() => '', f(200, '{}'), q), null); assert.equal(sent.length, 0, 'no key: nothing leaves Camday');
assert.deepEqual(await ask(E, f(200, '{"points":[true,false,true],"feedback":"x"}'), q), { points: [true, false, true], feedback: 'x' });
const { url, o, b } = sent[0]; assert.match(url, /^https:\/\/api\.cloudflare\.com\/client\/v4\/accounts\/[0-9a-f]{32}\/ai\/v1\/chat\/completions$/); assert.equal(o.headers.Authorization, 'Bearer secret');
assert.deepEqual(b.messages, [{ role: 'system', content: 'S' }, { role: 'user', content: 'U' }]); assert.equal(b.chat_template_kwargs.enable_thinking, false); assert.equal(b.max_tokens, 300);
const P = b.response_format.json_schema.schema.properties.points; assert.deepEqual([P.minItems, P.maxItems], [3, 3], 'as many marks as the scheme has points');
assert.deepEqual(await ask(E, f(200, '```json\n{"a":1}\n```'), { ...q, props: null }), { a: 1 }, 'also with a fence round it'); assert.equal(sent[1].b.response_format, undefined);
for (const [s, t] of [[429, '{"a":1}'], [200, 'no object'], [200, '{"a":'], [200, null]]) assert.equal(await ask(E, f(s, t), q), null, `${s} ${t}`);
assert.equal(await ask(E, async () => { throw new Error('down'); }, q), null, 'never throws');
await ask(E, f(200, '{}'), { ...q, image: 'data:image/png;base64,AA' }); assert.deepEqual(sent.at(-1).b.messages[1].content.map(c => c.type), ['image_url', 'text']);
// nobody else talks to a model, and the copy for the server is the same file
const files = ['api/ai-mark.js', 'api/speak.js', 'supabase/functions/tutor/tutor.js']; for (const p of files) assert.doesNotMatch(fs.readFileSync(p, 'utf8'), /https:\/\/api\.(anthropic|cloudflare|openai)/, p);
for (const p of ['model.js', 'publicq.js', 'hide.js']) assert.equal(fs.readFileSync('supabase/functions/_shared/' + p, 'utf8'), fs.readFileSync('api/_lib/' + p, 'utf8'), p);
console.log('ai model ok');
