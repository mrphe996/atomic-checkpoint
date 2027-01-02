// node tests/ai-model.test.mjs — the one place that asks the AI model (api/_lib/model.js, AI-CF-01), with a stand-in for the database and for /ai on the site
import assert from 'node:assert';
import fs from 'node:fs';
import { ask, door, marks } from '../api/_lib/model.js';
const E = k => ({ SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 's' })[k], sent = []; let key = null, keys = 0; const log = []; console.error = x => log.push(x);
const f = (status, content) => async (url, o) => {
  if (url === 'http://db/rest/v1/rpc/ai_door') { keys++; assert.equal(o.headers.Authorization, 'Bearer s', 'only the server may ask for the key'); return { ok: true, json: async () => key }; }
  sent.push({ url, o, b: JSON.parse(o.body) }); return { ok: status === 200, status, json: async () => ({ choices: [{ message: { content } }] }) }; };
const q = { system: 'S', user: 'U', props: marks(3), max: 300 };
assert.equal(await door(() => '', f(200, '{}')), null); assert.equal(await ask(E, f(200, '{}'), q), null); assert.equal(sent.length, 0, 'the database has no key: nothing leaves Camday');
key = 'made by the database'; assert.equal(await door(E, f(200, '{}')), key, 'a key that comes later counts at once');
assert.deepEqual(await ask(E, f(200, '{"points":[true,false,true],"feedback":"x"}'), q), { points: [true, false, true], feedback: 'x' });
const { url, o, b } = sent[0]; assert.equal(url, 'https://camday.academy/ai'); assert.equal(o.headers.Authorization, 'Bearer made by the database');
assert.deepEqual(b.messages, [{ role: 'system', content: 'S' }, { role: 'user', content: 'U' }]); assert.equal(b.chat_template_kwargs.enable_thinking, false); assert.equal(b.max_tokens, 300);
const P = b.response_format.json_schema.schema.properties.points; assert.deepEqual([P.minItems, P.maxItems], [3, 3], 'as many marks as the scheme has points');
assert.deepEqual(await ask(E, f(200, '```json\n{"a":1}\n```'), { ...q, props: null }), { a: 1 }, 'also with a fence round it'); assert.equal(sent[1].b.response_format, undefined);
for (const [s, t] of [[502, '{"a":1}'], [200, 'no object'], [200, '{"a":'], [200, null]]) assert.equal(await ask(E, f(s, t), q), null, `${s} ${t}`);
assert.deepEqual(log, ['AI model: HTTP 502'], 'a door that stays shut is seen in the log'); assert.equal(keys, 2, 'the key is asked for once');
assert.equal(await ask(E, async () => { throw new Error('down'); }, q), null, 'never throws');
await ask(E, f(200, '{}'), { ...q, image: 'data:image/png;base64,AA' }); assert.deepEqual(sent.at(-1).b.messages[1].content.map(c => c.type), ['image_url', 'text']);
// nobody else talks to a model, and the copy for the server is the same file
for (const p of ['api/ai-mark.js', 'api/speak.js', 'supabase/functions/tutor/tutor.js']) assert.doesNotMatch(fs.readFileSync(p, 'utf8'), /https:\/\/api\.(anthropic|cloudflare|openai)|\/ai`/, p);
for (const p of ['model.js', 'publicq.js', 'hide.js']) assert.equal(fs.readFileSync('supabase/functions/_shared/' + p, 'utf8'), fs.readFileSync('api/_lib/' + p, 'utf8'), p);
console.log('ai model ok');
