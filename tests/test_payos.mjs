// node tests/test_payos.mjs — payOS checkout, webhook and check with a fake payOS and a fake database
import assert from 'node:assert';
import { webcrypto } from 'node:crypto';
if (!globalThis.crypto) globalThis.crypto = webcrypto;
import { checkout, webhook, check, sign, dueFor } from '../supabase/functions/payos/payos.js';

const env = v => k => v[k] || '';
const V = { PAYOS_CLIENT_ID: 'cid', PAYOS_API_KEY: 'ak', PAYOS_CHECKSUM_KEY: 'a-test-checksum-key', SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 's', SUPABASE_ANON_KEY: 'a' }, E = env(V);
const L = '11111111-2222-4333-8444-555555555555', U = '99999999-2222-4333-8444-555555555555', NOW = 1797300000000;
let calls = []; const log = []; console.error = (...a) => log.push(a.join(' '));
const fake = routes => async (url, o = {}) => { calls.push({ url, o }); for (const [re, res] of routes) if (re.test(url)) return { ok: res[0] < 400, status: res[0], json: async () => res[1], text: async () => JSON.stringify(res[1]) }; throw new Error('no route ' + url); };
const sent = re => { const c = calls.find(x => re.test(x.url)); return c && JSON.parse(c.o.body); };

// signature: the worked example of payOS's documentation (key and data are theirs, not ours)
const DOC_KEY = '1a54716c8f0efb2744fb28b6e38b25da7f67a925d98bc1c18bd8faaecadd7675';
const DOC = { orderCode: 123, amount: 3000, description: 'VQRIO123', accountNumber: '12345678', reference: 'TF230204212323', transactionDateTime: '2023-02-04 18:25:00', currency: 'VND', paymentLinkId: '124c33293c43417ab7879e14c8d9eb18',
  code: '00', desc: 'Thành công', counterAccountBankId: '', counterAccountBankName: '', counterAccountName: '', counterAccountNumber: '', virtualAccountName: '', virtualAccountNumber: '' };
const DOC_SIG = '412e915d2871504ed31be63c8f62a149a4410d34c4c42affc9006ef9917eaa03';
assert.strictEqual(await sign(DOC_KEY, DOC), DOC_SIG);
assert.strictEqual(await sign(DOC_KEY, { ...DOC, counterAccountName: null }), DOC_SIG, 'payOS signs null as an empty text');
assert.notStrictEqual(await sign(DOC_KEY, { ...DOC, amount: 3001 }), DOC_SIG);
assert.strictEqual(await sign('k', { b: [{ z: 1, a: 2 }], a: 1 }), await sign('k', { a: 1, b: '[{"a":2,"z":1}]' }), 'a list counts as JSON with its keys in order');

// prices with VAT: the same as the app shows and bank_auto_confirm expects
assert.deepStrictEqual([[1, '6m'], [2, '6m'], [3, '6m'], [1, '12m'], [3, '12m']].map(([n, t]) => dueFor(E, n, t)), [1375000, 2750000, 3289000, 1925000, 4604600]);
assert.strictEqual(dueFor(env({ ...V, VND_COURSE: '2000' }), 1, '6m'), 2200, 'a small price for a real test transfer');

// checkout
const order = { learner: L, stages: [4, 14], term: '12m', agree: '2026-12-24', total: 3850000 };
const paidLink = { code: '00', desc: 'success', data: { orderCode: NOW, checkoutUrl: 'https://pay.payos.vn/web/abc', status: 'PENDING' } };
const R = [[/auth\/v1\/user/, [200, { id: U, email: 'mum@example.com', user_metadata: { display_name: 'Trần Thị Mai' } }]], [/learners\?/, [200, [{ id: L }]]], [/enrolments\?/, [200, []]], [/rest\/v1\/bank_txns/, [201, null]], [/api-merchant\.payos\.vn\/v2\/payment-requests$/, [200, paidLink]], [/rpc\/may_open_level/, [200, true]]];
const swap = (i, res) => R.map((r, k) => (k === i ? [r[0], res] : r));
for (const k of ['PAYOS_CLIENT_ID', 'PAYOS_API_KEY', 'PAYOS_CHECKSUM_KEY'])
  assert.deepStrictEqual(await checkout('Bearer t', null, order, env({ ...V, [k]: '' }), fake(R), NOW), [503, { error: 'payments_closed' }], `closed without ${k}`);
assert.strictEqual((await checkout('', null, order, E, fake(R), NOW))[0], 401);
assert.strictEqual((await checkout('Bearer t', null, { ...order, stages: [4, 15] }, E, fake(R), NOW))[0], 400);
assert.strictEqual((await checkout('Bearer t', null, order, E, fake(swap(1, [200, []])), NOW))[0], 403, 'not this account\'s learner');
assert.deepStrictEqual(await checkout('Bearer t', null, order, E, fake(swap(2, [200, [{ stage: 4 }]])), NOW), [409, { error: 'already_enrolled' }]);
calls = [];
assert.deepStrictEqual(await checkout('Bearer t', null, order, E, fake(swap(5, [200, false])), NOW), [409, { error: 'stage_locked' }], 'another Stage before 70 % (MOVE-ON-02)');
assert.ok(!calls.some(c => /bank_txns|payos\.vn/.test(c.url)), 'no order and no payment page for a locked Stage'); calls = [];
assert.deepStrictEqual(await checkout('Bearer t', null, { ...order, agree: undefined }, E, fake(R), NOW), [400, { error: 'agree_first' }]);
for (const total of [3500000, undefined]) assert.deepStrictEqual(await checkout('Bearer t', null, { ...order, total }, E, fake(R), NOW), [409, { error: 'price_changed' }]);
assert.ok(!calls.some(c => c.o.method === 'POST'), 'no order without a yes to its price and terms, and none for another price than the one on screen');
assert.strictEqual((await checkout('Bearer t', null, order, env({ ...V, SUPABASE_URL: 'https://condufamthngjudcdtgs.supabase.co', VND_COURSE: '2000' }), fake(R), NOW))[0], 200, 'the staging project may take a small test price');
calls = [];
assert.deepStrictEqual(await checkout('Bearer t', 'https://evil.example', { ...order, amount: 1000 }, E, fake(R), NOW), [200, { url: 'https://pay.payos.vn/web/abc', order: NOW }]);
assert.deepStrictEqual(sent(/bank_txns/), { txn: `payos:${NOW}`, learner_id: L, stages: [4, 14], amount: 3850000, status: 'ordered', note: '12m',
  detail: { buyer: { name: 'Trần Thị Mai', email: 'mum@example.com' }, base: 3500000, vat: 350000, version: '2026-12-24', agreed_at: new Date(NOW).toISOString() } });
assert.ok(calls.findIndex(c => /bank_txns/.test(c.url)) < calls.findIndex(c => /payos\.vn/.test(c.url)), 'the order is written down before anybody can pay it');
const q = sent(/payos\.vn/), back = 'https://camday.academy/?card=back';
assert.deepStrictEqual([q.orderCode, q.amount, q.description, q.returnUrl, q.cancelUrl], [NOW, 3850000, 'CAMDAY', back, back], 'the server sets the price; an unknown origin never becomes the return address');
assert.strictEqual(q.expiredAt, NOW / 1000 + 3600);
assert.strictEqual(q.items.reduce((t, x) => t + x.quantity * x.price, 0), q.amount);
assert.strictEqual(q.signature, await sign(V.PAYOS_CHECKSUM_KEY, { amount: 3850000, cancelUrl: back, description: 'CAMDAY', orderCode: NOW, returnUrl: back }));
assert.ok(!JSON.stringify(q).includes('mum@') && !JSON.stringify(q).includes(L), 'payOS is not told who the learner is');
const ph = calls.find(c => /payos\.vn/.test(c.url)).o.headers; assert.deepStrictEqual([ph['x-client-id'], ph['x-api-key']], ['cid', 'ak']);
// payOS says no with HTTP 200 and a code (seen live: 214, the channel does not exist or is paused)
assert.deepStrictEqual(await checkout('Bearer t', null, order, E, fake(swap(4, [200, { code: '214', desc: 'Cổng thanh toán không tồn tại hoặc đã tạm dừng', data: null }])), NOW), [502, { error: 'payments_unavailable' }]);
calls = [];
assert.strictEqual((await checkout('Bearer t', null, order, E, fake(swap(3, [500, null])), NOW))[0], 500);
assert.ok(!calls.some(c => /payos\.vn/.test(c.url)), 'no payment page for an order that was not written down');

// webhook
const row = { learner_id: L, stages: [4, 14], amount: 3850000, note: '12m' };
const db = (rows, link, grant = { granted: true, learner: L }) => fake([[/bank_txns\?txn=eq\.payos:/, [200, rows]], [/payment-requests\/\d+$/, [200, link]], [/rpc\/bank_auto_confirm/, [200, grant]]]);
const hook = async (data, key = V.PAYOS_CHECKSUM_KEY) => JSON.stringify({ code: '00', desc: 'success', success: true, data, signature: await sign(key, data) });
const paid = { ...DOC, orderCode: NOW, amount: 3850000, reference: 'FT26358001' };
const want = { p_txn: `payos:${NOW}`, p_code: L.replace(/-/g, ''), p_stages: [4, 14], p_amount: 3850000, p_course: 1250000, p_bundle: 2990000, p_vat: 10, p_memo: `payOS ${NOW} 12m`, p_term: '12m', p_off12: 30 };
assert.strictEqual((await webhook(await hook(paid), env({}), db([row])))[0], 503);
calls = [];
assert.strictEqual((await webhook(await hook(paid, 'another key'), E, db([row])))[0], 401);
assert.strictEqual((await webhook(JSON.stringify({ code: '00', data: paid }), E, db([row])))[0], 401, 'no signature');
assert.strictEqual((await webhook('not json', E, db([row])))[0], 400);
assert.strictEqual(calls.length, 0, 'an unsigned message touches nothing');
assert.strictEqual((await webhook(await hook(DOC), E, db([])))[0], 200, 'the sample payOS sends when the webhook address is saved');
assert.ok(!calls.some(c => /rpc/.test(c.url)));
calls = [];
assert.deepStrictEqual(await webhook(await hook(paid), E, db([row])), [200, { status: 'PAID' }]);
assert.deepStrictEqual(sent(/bank_auto_confirm/), want);
// a part payment opens nothing until payOS says the order is paid in full
const link = (status, amountPaid) => ({ code: '00', desc: 'success', data: { orderCode: NOW, amount: 3850000, amountPaid, status } });
calls = [];
assert.deepStrictEqual(await webhook(await hook({ ...paid, amount: 1000000 }), E, db([row], link('UNDERPAID', 1000000))), [200, { status: 'UNDERPAID' }]);
assert.ok(!sent(/bank_auto_confirm/));
await webhook(await hook({ ...paid, amount: 2850000 }), E, db([row], link('PAID', 3850000)));
assert.strictEqual(sent(/bank_auto_confirm/).p_amount, 3850000);
assert.strictEqual((await webhook(await hook(paid), E, fake([[/bank_txns/, [500, null]]])))[0], 500, 'database down: payOS sees a failure, not "done"');
assert.strictEqual((await webhook(await hook(paid), E, fake([[/bank_txns/, [200, [row]]], [/rpc/, [500, null]]])))[0], 500);

// check: the family is back on Camday; the courses open even when the webhook is late or lost
calls = [];
assert.deepStrictEqual(await check({ order: NOW }, E, db([row], link('PAID', 3850000))), [200, { status: 'PAID' }], 'the answer names no learner');
assert.deepStrictEqual(sent(/bank_auto_confirm/), want);
calls = [];
for (const s of ['PENDING', 'CANCELLED', 'EXPIRED']) assert.deepStrictEqual(await check({ order: NOW }, E, db([row], link(s, 0))), [200, { status: s }]);
assert.ok(!sent(/bank_auto_confirm/));
assert.strictEqual((await check({ order: NOW }, E, db([])))[0], 404);
assert.strictEqual((await check({ order: '1&select=*' }, E, db([row])))[0], 400);
assert.strictEqual((await check(null, E, db([row])))[0], 400);
assert.strictEqual((await check({ order: NOW }, env({}), db([row])))[0], 503);
assert.strictEqual((await check({ order: NOW }, E, db([row], { code: '101', desc: 'x', data: null })))[0], 502);
assert.ok(log.some(x => x.includes('214')), 'a refusal by payOS is in the log with its code');
console.log('payos ok');
