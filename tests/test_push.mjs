// node tests/test_push.mjs — daily reminders: skipped without keys, sends to each device, forgets gone devices
import assert from 'node:assert/strict';
import { run } from '../supabase/functions/push/push.js';
const E = o => k => o[k] || '';
assert.deepEqual(await run(E({}), () => {}), { skipped: 'no VAPID keys' });
const calls = [], rows = [{ endpoint: 'https://p/1', p256dh: 'x'.repeat(30), auth: 'y'.repeat(10), name: 'An' }, { endpoint: 'https://p/2', p256dh: 'x'.repeat(30), auth: 'y'.repeat(10), name: 'Ha' }, { endpoint: 'https://p/3', p256dh: 'x'.repeat(30), auth: 'y'.repeat(10), name: 'Bo' }];
const f = async (url, o) => { calls.push([url.split('/rpc/')[1], JSON.parse(o.body)]); return { ok: true, json: async () => rows }; };
const sent = [];
const send = async (sub, body) => { if (sub.endpoint.endsWith('2')) throw Object.assign(new Error('gone'), { statusCode: 410 }); if (sub.endpoint.endsWith('3')) throw new Error('net'); sent.push(JSON.parse(body)); };
const r = await run(E({ VAPID_PUBLIC_KEY: 'p', VAPID_PRIVATE_KEY: 'q', SUPABASE_URL: 'https://s', SUPABASE_SERVICE_ROLE_KEY: 'k' }), send, f);
assert.deepEqual(r, { sent: 1, gone: 1, failed: 1 });
assert.ok(sent[0].body.startsWith('An, time for today') && sent[0].url === '/#home');
assert.deepEqual(calls.map(c => c[0]), ['push_take', 'push_gone']); assert.equal(calls[1][1].p_endpoint, 'https://p/2');
console.log('push: all tests passed');
