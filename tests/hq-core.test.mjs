import test from 'node:test';
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';
// web/ is an ES-module package for Node, so the browser file is read as a plain script
const m = { exports: {} }; vm.runInNewContext(fs.readFileSync(new URL('../web/hq/hq-core.js', import.meta.url), 'utf8'), { module: m, self: {}, Date, Math, Map, Set, console });
const H = m.exports, plain = x => JSON.parse(JSON.stringify(x)), now = Date.parse('2027-02-10T03:00:00Z');
const enr = (stage, o) => ({ stage, method: 'bank', amount: '1.375.000đ', term: '6m', status: 'active', created_at: '2027-02-01T02:00:00.1Z', expires_at: '2027-08-01T00:00:00Z', ...o });
const user = (id, enrolments, tester = false) => ({ learners: [{ learner: { id, nickname: id }, tester, enrolments }] });

test('money: đồng, đô la, trống', () => {
  assert.deepEqual(plain(H.money('1.375.000đ')), { cur: 'VND', v: 1375000 }); assert.deepEqual(plain(H.money('US$49')), { cur: 'USD', v: 49 });
  assert.equal(H.money(''), null); assert.equal(H.money('49'), null);
});
test('a bundle opens three courses but is one payment', () => {
  const p = H.payments([user('a', [enr(4, { amount: '4.604.600đ' }), enr(14, { amount: '4.604.600đ' }), enr(24, { amount: '4.604.600đ' })])], {});
  assert.equal(p.length, 1); assert.deepEqual(plain(p[0].stages), [4, 14, 24]); assert.equal(H.revenue(p, 10).VND.gross, 4604600); assert.equal(H.revenue(p, 10).VND.net, 4186000);
});
test('test checkouts and testers never count as revenue; currencies stay apart', () => {
  const p = H.payments([user('a', [enr(7)]), user('b', [enr(7)], true), user('c', [enr(8)]), user('d', [enr(7, { method: 'test' })]), user('e', [enr(7, { method: 'card', amount: 'US$49' })])], { c: 'test', a: 'real' });
  const r = H.revenue(p, 10); assert.equal(r.VND.real, 1375000); assert.equal(r.VND.test, 2750000); assert.equal(r.VND.gross, 1375000); assert.equal(r.USD.unknown, 49); assert.equal(p.length, 4);
  assert.deepEqual(plain(H.byMonth(p, 'VND', now, 2)), [{ k: '2027-01', v: 0 }, { k: '2027-02', v: 1375000 }]);
});
test('months follow Vietnam time', () => {
  const p = H.payments([user('a', [enr(7, { created_at: '2027-01-31T18:00:00Z' })])], {}); assert.equal(H.byMonth(p, 'VND', now, 1)[0].v, 1375000);
});
test('transfer claims are read, oldest first, and are not revenue', () => {
  const c = H.claims([{ id: 1, kind: 'billing', status: 'open', learner_id: 'a', message: 'VietQR: CAMDAY 3AC5F25D 4 14 24 12M · 4.604.600đ · gồm VAT', created_at: '2027-02-01T03:00:00Z' },
    { id: 2, kind: 'billing', status: 'open', learner_id: 'b', message: 'VietQR: CAMDAY 5C37C299 7 · 1.375.000đ · x', created_at: '2027-01-31T03:00:00Z' }, { id: 3, kind: 'billing', status: 'fixed', message: 'VietQR: x' }], now);
  assert.deepEqual(plain(c.map(x => [x.id, x.v, x.days, x.year, x.stages])), [[2, 1375000, 10, false, [7]], [1, 4604600, 9, true, [4, 14, 24]]]);
});
test('decisions: money first, noise left out, test accounts left out', () => {
  const errors = H.errors([{ at: '2027-02-09T00:00:00Z', msg: 'ResizeObserver loop completed' }, { at: '2027-02-09T00:00:00Z', msg: 'x is not defined' }], now); assert.equal(errors[0].msg, 'x is not defined');
  const d = { overview: { pending_marking: 2, open_reports: 1 }, claims: [{ learner: 'b', days: 3 }], errors, payments: [], marks: {}, orgRequests: [] };
  assert.deepEqual(plain(H.decisions(d, now).map(x => x.id)), ['claims', 'errors', 'mark']);
  assert.deepEqual(plain(H.decisions({ ...d, marks: { b: 'test' } }, now).map(x => x.id)), ['errors', 'mark']);
  assert.deepEqual(plain(H.decisions({}, now)), []);
});
test('ledger: monthly, last 30 days, tokens; a bad import is dropped', () => {
  const rows = H.cleanLedger([{ date: '2027-02-01', name: 'Máy chủ', cur: 'USD', amount: 35, per: 'month' }, { date: '2027-02-05', name: 'Viết đề', tokens: 450000 }, { date: '2026-01-01', name: 'cũ', amount: 9, cur: 'USD' }, { name: 'thiếu ngày', amount: 1 }, null, { date: '2027-02-01', name: 'rỗng' }]);
  assert.equal(rows.length, 3); assert.deepEqual(plain(H.ledger(rows, now)), { month: { USD: 35 }, once: {}, tokens: 450000, runs: 1 }); assert.equal(H.cleanLedger('x').length, 0);
});
test('people: newest first, course state, accounts without a learner stay visible', () => {
  const L = [{ id: 'a', account_id: 'A', nickname: 'An', email: 'a@x', stage: 7, created_at: '2027-02-01T00:00:00Z', enrolments: [7, 8] }, { id: 'b', account_id: 'B', nickname: 'Bi', email: 'b@x', stage: 4, created_at: '2026-10-01T00:00:00Z', enrolments: [] }, { id: 'c', account_id: 'C', nickname: 'Ad', email: 'c@x', stage: 4, created_at: '2027-02-02T00:00:00Z', enrolments: [] }];
  const A = [{ id: 'A', role: 'student', learners: 1 }, { id: 'B', role: 'parent', learners: 1 }, { id: 'C', role: 'admin', learners: 1 }, { id: 'D', role: 'parent', learners: 0, email: 'd@x', created_at: '2027-02-03T00:00:00Z' }];
  const P = H.people(L, A, [user('a', [enr(7), enr(8, { method: 'admin', expires_at: '2027-01-01T00:00:00Z' })])], now);
  assert.deepEqual(plain(P.map(p => [p.id, p.learner, p.fresh, p.waiting])), [['D', false, true, false], ['c', true, true, false], ['a', true, true, false], ['b', true, false, true]]);
  assert.deepEqual(plain(P[2].has), [{ stage: 7, method: 'bank', live: true }, { stage: 8, method: 'admin', live: false }]); assert.equal(H.people(null, null, null, now).length, 0);
});
test('grant plan: own Stage or a chosen one, never touches a course the learner already has', () => {
  const p = (id, o) => ({ id, account: id, name: id, learner: true, off: false, stage: 7, has: [], ...o }), rows = [p('a', { has: [{ stage: 7 }] }), p('b', { stage: 4 }), p('c', { stage: null }), p('d', { off: true }), p('e', { learner: false })];
  const g = H.grantPlan(rows, [0, 10], [0]); assert.deepEqual(plain(g.items.map(x => [x.id, x.stage])), [['a', 17], ['b', 4], ['b', 14]]); assert.equal(g.had, 1); assert.deepEqual(plain(g.noStage), ['c']);
  assert.deepEqual(plain(H.grantPlan(rows, [20], [9]).items.map(x => x.stage)), [29, 29, 29]); assert.equal(H.grantPlan(rows, [], [9]).items.length, 0); assert.equal(H.grantPlan(rows, [0], []).noStage.length, 0);
  assert.deepEqual(plain(H.grantPlan([p('b', { stage: 4 })], [10], [0, 4, 6]).items.map(x => x.stage)), [14, 16]);
});
test('one course of one learner: only empty and hand-opened ones can be changed here', () => {
  const k = o => { const c = H.cell(o && enr(7, o), now); return [c.k, c.can, c.held]; };
  assert.deepEqual(k(null), ['free', true, false]); assert.deepEqual(k({ method: 'admin', amount: null, expires_at: null }), ['hand', true, true]); assert.deepEqual(k({}), ['paid', false, true]); assert.deepEqual(k({ method: 'card' }), ['paid', false, true]);
  assert.deepEqual(k({ method: 'org' }), ['org', false, true]); assert.deepEqual(k({ method: 'test' }), ['trial', false, true]); assert.deepEqual(k({ status: 'expired' }), ['ended', false, false]); assert.deepEqual(k({ expires_at: '2027-01-01T00:00:00Z' }), ['ended', false, false]); assert.deepEqual(k({ method: 'card', status: 'refunded' }), ['refunded', false, false]);
});
test('a refunded payment is not revenue', () => { assert.equal(H.payments([user('a', [enr(7, { status: 'refunded' }), enr(8, { status: 'expired' })])], {}).length, 1); });
