// node tests/test_sepay.mjs — the SePay webhook with a fake database
import assert from 'node:assert';
import { handle, parseMemo } from '../supabase/functions/sepay/sepay.js';

assert.deepStrictEqual(parseMemo('CAMDAY 5C37C299 7'), { code: '5C37C299', stages: [7], term: '6m' });
assert.deepStrictEqual(parseMemo('MBVCB.123 camday 5c37c299 7 17 27 chuyen tien'), { code: '5C37C299', stages: [7, 17, 27], term: '6m' });
assert.deepStrictEqual(parseMemo('CAMDAY5C37C299'), { code: '5C37C299', stages: [], term: '6m' });
assert.deepStrictEqual(parseMemo('CAMDAY 5C37C299 7 17 12M'), { code: '5C37C299', stages: [7, 17], term: '12m' });   // 12 is the plan, not a course
assert.deepStrictEqual(parseMemo('MBVCB.9 camday 5c37c299 21 12m chuyen khoan'), { code: '5C37C299', stages: [21], term: '12m' });
assert.deepStrictEqual(parseMemo('CAMDAY 5C37C299 2024'), { code: '5C37C299', stages: [], term: '6m' });   // a trailing number is not a course
assert.strictEqual(parseMemo('tien hoc thang 12'), null);

const calls = [];
const fake = async (url, o) => { calls.push(JSON.parse(o.body)); return { ok: true, json: async () => ({ granted: true }) }; };
const env = (v) => (k) => v[k] || '';
const E = env({ SEPAY_API_KEY: 'k1', SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 's' });
const tx = { id: 92704, transferType: 'in', transferAmount: 1375000, content: 'CAMDAY 5C37C299 7' };

assert.strictEqual((await handle('Apikey k1', tx, env({}), fake))[0], 503);
assert.strictEqual((await handle('Apikey nope', tx, E, fake))[0], 401);
assert.strictEqual((await handle(null, tx, E, fake))[0], 401);
assert.deepStrictEqual(await handle('Apikey k1', { ...tx, transferType: 'out' }, E, fake), [200, { success: true, ignored: 'not an incoming transfer' }]);
assert.deepStrictEqual(await handle('Apikey k1', { ...tx, content: 'hello' }, E, fake), [200, { success: true, ignored: 'no CAMDAY code' }]);
assert.strictEqual(calls.length, 0);
assert.deepStrictEqual(await handle('Apikey k1', tx, E, fake), [200, { success: true, result: { granted: true } }]);
assert.deepStrictEqual(calls[0], { p_txn: '92704', p_code: '5C37C299', p_stages: [7], p_amount: 1375000, p_course: 1250000, p_bundle: 2990000, p_vat: 10, p_memo: 'CAMDAY 5C37C299 7', p_term: '6m', p_off12: 30 });
assert.strictEqual((await handle('Apikey k1', tx, E, async () => ({ ok: false, status: 500 })))[0], 500);   // SePay retries
console.log('sepay ok');
