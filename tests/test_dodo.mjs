// node tests/test_dodo.mjs — Dodo Payments checkout and webhook with a fake Dodo and a fake database
import assert from 'node:assert';
import { webcrypto } from 'node:crypto';
if (!globalThis.crypto) globalThis.crypto = webcrypto;
import { checkout, webhook, verify, checkCourses, productFor, fmt } from '../supabase/functions/dodo/dodo.js';

const P = { '6m': ['p6a', 'p6b', 'p6c'], '12m': ['p12a', 'p12b', 'p12c'] };
const env = v => k => v[k] || '';
const SECRET = 'whsec_' + Buffer.from('a-test-signing-key-32-bytes-long!').toString('base64');
const E = env({ DODO_API_KEY: 'dodo_test_x', DODO_WEBHOOK_SECRET: SECRET, DODO_PRODUCTS: JSON.stringify(P), SUPABASE_URL: 'http://db', SUPABASE_SERVICE_ROLE_KEY: 's', SUPABASE_ANON_KEY: 'a' });
const L = '11111111-2222-4333-8444-555555555555', U = '99999999-2222-4333-8444-555555555555';

// courses and products
assert.strictEqual(checkCourses([4, 14], '12m'), null);
assert.strictEqual(checkCourses([4, 15], '6m'), 'bad_courses');   // two stages
assert.strictEqual(checkCourses([4, 4], '6m'), 'bad_courses');
assert.strictEqual(checkCourses([4, 14, 24, 7], '6m'), 'bad_courses');
assert.strictEqual(checkCourses([10], '6m'), 'bad_courses');
assert.strictEqual(checkCourses([4], '3m'), 'bad_term');
assert.strictEqual(productFor(E, 2, '12m'), 'p12b');
assert.strictEqual(productFor(E, 4, '6m'), null);

// signature (Standard Webhooks)
const sign = async (id, ts, raw) => { const k = await crypto.subtle.importKey('raw', Buffer.from(SECRET.slice(6), 'base64'), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return Buffer.from(await crypto.subtle.sign('HMAC', k, new TextEncoder().encode(`${id}.${ts}.${raw}`))).toString('base64'); };
const now = 1797300000000, ts = String(now / 1000);
const raw = JSON.stringify({ type: 'payment.succeeded', data: { payment_id: 'pay_1' } });
const sig = await sign('msg_1', ts, raw);
assert.ok(await verify(SECRET, 'msg_1', ts, `v1,${sig}`, raw, now));
assert.ok(await verify(SECRET, 'msg_1', ts, `v1,bad v1,${sig}`, raw, now), 'any v1 signature may match');
assert.ok(!await verify(SECRET, 'msg_1', ts, `v1,${sig}`, raw + ' ', now), 'body changed');
assert.ok(!await verify(SECRET, 'msg_1', ts, `v1,${sig}`, raw, now + 6 * 60000), 'too old');
assert.ok(!await verify(SECRET, 'msg_1', ts, `v2,${sig}`, raw, now));

// checkout
let calls = [];
const fake = routes => async (url, o = {}) => { calls.push({ url, o }); for (const [re, res] of routes) if (re.test(url)) return { ok: res[0] < 400, status: res[0], json: async () => res[1], text: async () => JSON.stringify(res[1]) }; throw new Error('no route ' + url); };
const okRoutes = [[/auth\/v1\/user/, [200, { id: U, email: 'mum@example.com' }]], [/learners\?/, [200, [{ id: L }]]], [/enrolments\?/, [200, []]], [/rpc\/may_open_level/, [200, true]],
  [/test\.dodopayments\.com\/checkouts/, [200, { session_id: 'cks_1', checkout_url: 'https://test.checkout.dodopayments.com/session/cks_1' }]]];
const body = { learner: L, stages: [4, 14], term: '12m' };
assert.deepStrictEqual(await checkout('Bearer t', 'https://camday.academy', body, env({}), fake(okRoutes)), [503, { error: 'payments_closed' }]);
assert.strictEqual(productFor(env({}), 1, '6m'), 'pdt_0Nu5TMp8mRoD8rEjU2Q8L', 'test mode has the dashboard products built in');
assert.strictEqual(productFor(env({ DODO_ENV: 'live' }), 1, '6m'), null, 'live mode needs its own product ids');
assert.strictEqual((await checkout('', 'https://camday.academy', body, E, fake(okRoutes)))[0], 401);
assert.strictEqual((await checkout('Bearer t', 'https://camday.academy', body, E, fake([[/auth/, [401, {}]]])))[0], 401);
assert.strictEqual((await checkout('Bearer t', null, { ...body, stages: [4, 15] }, E, fake(okRoutes)))[0], 400);
assert.strictEqual((await checkout('Bearer t', null, body, E, fake([okRoutes[0], [/learners/, [200, []]]])))[0], 403);   // not this account's learner
assert.deepStrictEqual(await checkout('Bearer t', null, body, E, fake([okRoutes[0], okRoutes[1], [/enrolments/, [200, [{ stage: 4 }]]]])), [409, { error: 'already_enrolled' }]);
// another Stage: the database says whether 70 % of the Unit Tests are passed, and nobody is sent to pay for a locked Stage (MOVE-ON-02: only the page asked)
calls = [];
assert.deepStrictEqual(await checkout('Bearer t', null, body, E, fake([[/may_open_level/, [200, false]], ...okRoutes])), [409, { error: 'stage_locked' }]);
assert.ok(calls.find(c => /may_open_level/.test(c.url)).url.endsWith(`?p_learner=${L}&p_level=4`));
assert.ok(!calls.some(c => /checkouts/.test(c.url)));
assert.strictEqual((await checkout('Bearer t', null, body, E, fake([[/may_open_level/, [500, {}]], ...okRoutes])))[0], 200, 'a family may pay when this one question gets no answer');
calls = [];
const out = await checkout('Bearer t', 'https://evil.example', body, E, fake(okRoutes));
assert.deepStrictEqual(out, [200, { url: 'https://test.checkout.dodopayments.com/session/cks_1', session: 'cks_1' }]);
const sent = JSON.parse(calls.find(c => /checkouts/.test(c.url)).o.body);
assert.deepStrictEqual(sent.product_cart, [{ product_id: 'p12b', quantity: 1 }]);
assert.deepStrictEqual(sent.metadata, { learner_id: L, stages: '4,14', term: '12m' });
assert.strictEqual(sent.return_url, 'https://camday.academy/?card=back', 'an unknown origin never becomes the return address');
assert.strictEqual(sent.customer.email, 'mum@example.com');
assert.strictEqual(calls.find(c => /checkouts/.test(c.url)).o.headers.Authorization, 'Bearer dodo_test_x');
for (const trial of ['https://atomic-checkpoint-git-staging-mrphe996s-projects.vercel.app', 'https://camday-staging.thidodaihochehe.workers.dev']) {   // the trial site on Vercel and on Cloudflare
  calls = []; await checkout('Bearer t', trial, body, E, fake(okRoutes));
  assert.strictEqual(JSON.parse(calls.find(c => /checkouts/.test(c.url)).o.body).return_url, `${trial}/?card=back`);
}

// webhook
const H = async (r, t = ts) => ({ 'webhook-id': 'msg_1', 'webhook-timestamp': t, 'webhook-signature': `v1,${await sign('msg_1', t, r)}` });
const pay = (over = {}) => ({ payment_id: 'pay_1', status: 'succeeded', total_amount: 13300, currency: 'USD', product_cart: [{ product_id: 'p12b', quantity: 1 }], metadata: { learner_id: L, stages: '4,14', term: '12m' }, ...over });
const hook = p => fake([[/payments\/pay_1/, [200, p]], [/rpc\/card_grant/, [200, { granted: true }]]]);
assert.strictEqual((await webhook(await H(raw), raw, env({}), hook(pay()), now))[0], 503);
assert.strictEqual((await webhook({ ...(await H(raw)), 'webhook-signature': 'v1,nope' }, raw, E, hook(pay()), now))[0], 401);
const other = JSON.stringify({ type: 'payment.failed', data: { payment_id: 'pay_1' } });
assert.deepStrictEqual(await webhook(await H(other), other, E, hook(pay()), now), [200, { ignored: 'payment.failed' }]);
calls = [];
assert.deepStrictEqual(await webhook(await H(raw), raw, E, hook(pay()), now), [200, { result: { granted: true } }]);
const g = JSON.parse(calls.find(c => /card_grant/.test(c.url)).o.body);
assert.deepStrictEqual([g.p_txn, g.p_learner, g.p_stages, g.p_term, g.p_cents, g.p_amount, g.p_ok], ['pay_1', L, [4, 14], '12m', 13300, '133.00 USD', true]);
calls = [];
await webhook(await H(raw), raw, E, hook(pay({ product_cart: [{ product_id: 'p6a', quantity: 1 }] })), now);   // paid for 1 course, metadata says 2
assert.strictEqual(JSON.parse(calls.find(c => /card_grant/.test(c.url)).o.body).p_ok, false, 'a cheaper product never opens more courses');
calls = [];
assert.deepStrictEqual(await webhook(await H(raw), raw, E, hook(pay({ status: 'processing' })), now), [200, { ignored: 'status processing' }]);
assert.ok(!calls.some(c => /card_grant/.test(c.url)));
assert.strictEqual((await webhook(await H(raw), raw, E, fake([[/payments/, [500, {}]]]), now))[0], 502, 'Dodo down: let Dodo retry');
assert.deepStrictEqual(await webhook(await H(raw), raw, E, fake([[/payments/, [404, {}]]]), now), [200, { ignored: 'unknown payment' }]);
// refunds and disputes: read back, close only when the money went back in full
const rv = p => fake([[/payments\/pay_1/, [200, p]], [/rpc\/card_revoke/, [200, { revoked: true }]]]);
const refund = JSON.stringify({ type: 'refund.succeeded', data: { payment_id: 'pay_1', refund_id: 'ref_1' } });
const revoked = async (p, r = refund) => { calls = []; await webhook(await H(r), r, E, rv(p), now); const c = calls.find(x => /card_revoke/.test(x.url)); return c && JSON.parse(c.o.body); };
assert.deepStrictEqual(await revoked(pay({ refunds: [{ refund_id: 'ref_1', status: 'succeeded', amount: 13300, is_partial: false }] })), { p_txn: 'pay_1', p_full: true, p_note: 'refund.succeeded 133.00 USD' });
assert.strictEqual((await revoked(pay({ refunds: [{ status: 'succeeded', amount: 3000, is_partial: true }] }))).p_full, false, 'a partial refund keeps the course');
assert.strictEqual((await revoked(pay({ refunds: [{ status: 'succeeded', amount: 3000, is_partial: true }, { status: 'succeeded', amount: 10300, is_partial: true }] }))).p_full, true, 'partial refunds adding up to the whole');
assert.strictEqual((await revoked(pay({ refunds: [{ status: 'pending', amount: 13300, is_partial: false }] }))).p_full, false, 'a refund not yet through');
const lost = JSON.stringify({ type: 'dispute.lost', data: { payment_id: 'pay_1', dispute_id: 'dsp_1' } });
assert.strictEqual((await revoked(pay({ disputes: [{ dispute_status: 'dispute_lost' }] }), lost)).p_full, true);
const opened = JSON.stringify({ type: 'dispute.opened', data: { payment_id: 'pay_1' } });
assert.deepStrictEqual(await webhook(await H(opened), opened, E, rv(pay()), now), [200, { ignored: 'dispute.opened' }], 'an open dispute changes nothing yet');
assert.strictEqual(fmt(2573246, 'VND'), '2,573,246 VND'); assert.strictEqual(fmt(10165, 'USD'), '101.65 USD');
console.log('dodo ok');
