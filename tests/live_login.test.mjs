// The page's own files in live mode, without a screen, against a small database in memory: what the preview cannot show, because it has neither a login that runs out nor a server that two tabs share.
//   node tests/live_login.test.mjs
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
const read = f => fs.readFileSync(new URL('../web/' + f, import.meta.url), 'utf8'), UNIT = 'stage7-unit02', none = () => { };
function site() {   // one learner of Stage 7 with the Science course. net.away: no answer from anywhere; net.auth: what the auth server says when a login is renewed (each one lasts a moment, so every call renews it)
  const net = { away: false, auth: 200, lost: none }, saved = {}, kept = new Map([['atomic.session', JSON.stringify({ access_token: 'a', refresh_token: 'r', expires_at: 0, user: { id: 'u1' } })]]);
  const rows = { profiles: [{ id: 'u1', role: 'student' }], learners: [{ id: 'l1', user_id: 'u1', nickname: 'An', stage: 7 }], enrolments: [{ stage: 7, status: 'active' }], device_ok: true };
  const give = (x, status = 200) => ({ ok: status < 400, status, json: async () => x, text: async () => JSON.stringify(x) });
  const fetch = async (url, o = {}) => { if (url.startsWith('content/')) return give(JSON.parse(read(url))); if (net.away) throw new TypeError('Failed to fetch');
    const u = new URL(url, 'http://db'), t = u.pathname.split('/').pop(), b = o.body && JSON.parse(o.body), unit = (u.searchParams.get('unit') || '').slice(3), now = Date.now(); if (net.lost(t, unit)) throw new TypeError('Failed to fetch');
    if (t === 'token') return net.auth < 400 ? give({ access_token: 'a', refresh_token: 'r', expires_in: 59, user: { id: 'u1' } }) : give({ error_code: 'session_not_found' }, net.auth);
    if (t === 'start-test') return give({ startedAt: new Date(now - 6e4), minutes: 45, deadline: new Date(now + 44 * 6e4), now: new Date(now), fresh: false });
    if (t === 'progress' && b) { saved[b.unit] = b.state; return give(null); }
    return give(t === 'progress' ? Object.entries(saved).filter(([k]) => !unit || k === unit).map(([unit, state]) => ({ unit, state })) : rows[t] || []); };
  const box = m => ({ getItem: k => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: k => m.delete(k) });
  const tab = () => { const ticks = [], w = { console, crypto, URL, fetch, setTimeout: none, clearTimeout: none, setInterval: f => ticks.push(f), addEventListener: none, localStorage: box(kept), sessionStorage: box(new Map()), location: { hash: '' }, QE: { TYPE_VI: {} },
    document: { hidden: false, addEventListener: none, querySelector: none, querySelectorAll: () => [], body: { classList: { contains: () => false } } }, ATOMIC_CONFIG: { mode: 'live', supabaseUrl: 'http://db', supabaseAnonKey: 'a' } };
    w.window = w.self = w; vm.createContext(w); for (const f of ['shared/grade-core.js', 'shared/test-rules.js', 'backend.js', 'core.js']) vm.runInContext(read(f), w, { filename: f }); return Object.assign(w, { ticks }); };
  return { net, saved, tab, inside: () => kept.has('atomic.session') };
}

test('a pause of the network signs nobody out, only the auth server itself does (SESSION-NET-01)', async () => {
  const s = site(), w = s.tab(); await w.Core.boot(); assert.ok(w.Core.S.me);
  for (const [what, off, on] of [['no network', () => { s.net.away = true; }, () => { s.net.away = false; }], ['the auth server is down', () => { s.net.auth = 503; }, () => { s.net.auth = 200; }], ['too many logins at once', () => { s.net.auth = 429; }, () => { s.net.auth = 200; }]]) {
    off(); assert.equal(await w.Backend.deviceOk(), true, `${what}: nobody else has logged in`); await assert.rejects(w.Backend.saveProgress('l1', UNIT, {}), e => e.code !== 'sign_in', what);
    await assert.rejects(s.tab().Core.boot(), what); await assert.rejects(w.Core.refreshAccount(), what); assert.ok(w.Core.S.me, what);   // a page that loads, or the settings: "could not load", never the page of a visitor
    assert.ok(s.inside(), `${what}: the login is kept`); on(); await w.Backend.saveProgress('l1', UNIT, {}); assert.equal(await w.Backend.deviceOk(), true); }
  s.net.auth = 400; assert.equal(await w.Backend.deviceOk(), false); assert.ok(!s.inside()); const v = s.tab(); await v.Core.boot(); assert.equal(v.Core.S.me, null);   // a login elsewhere has ended this one
});

test('one request lost while the work of a learner loads: "could not load", never a course that is not bought or a work that is empty (LOAD-PART-01)', async () => {
  const s = site(), w = s.tab(); await w.Core.boot(); s.saved.review = { cards: 9 }; const good = s.tab(); await good.Core.boot(); assert.deepEqual([good.Core.freeMode(), !!good.Core.S.states.review], [false, true]);
  for (const lost of [t => t === 'enrolments', (t, unit) => t === 'progress' && !unit]) { s.net.lost = lost; await assert.rejects(s.tab().Core.boot(), String(lost)); await assert.rejects(good.Core.switchUnit(3 + (lost.length % 2)), String(lost)); s.net.lost = none; }
  await good.Core.switchUnit(5); assert.deepEqual([good.Core.freeMode(), !!good.Core.S.states.review], [false, true]);   // the next try has everything
});

test('a second tab that holds older answers of a running paper: the newer ones stay (TAB-OLD-01)', async () => {
  const s = site(), a = s.tab(), n = d => Object.keys(d.test.drafts.A.answers).length, write = async (ts, ids) => { const D = a.Core.cur().test.drafts, A = D.A = D.A || { answers: {}, deadline: Date.now() + 2e6 }; ids.forEach(q => { A.answers[q] = 0; }); A.ts = ts; a.Core.persist(); await a.Core.flush(); };
  await a.Core.boot(); await a.Core.switchUnit(2); await write(1, ['q1', 'q2']); const b = s.tab(); await b.Core.boot(); assert.deepEqual([b.Core.UNIT, n(b.Core.cur())], [UNIT, 2]); await write(2, ['q3', 'q4', 'q5']);
  b.Core.activity(); for (let i = 0; i < 8; i++) b.ticks.forEach(f => f()); await b.Core.flush(); assert.equal(n(s.saved[UNIT]), 5, 'two minutes of study time in the second tab');
  await b.Core.startClock(UNIT, 'A'); assert.deepEqual([n(b.Core.cur()), n(s.saved[UNIT])], [5, 5], 'back to the exam room in the second tab');
  b.Core.cur().test.drafts.A = { answers: {}, ts: Date.now() }; await b.Core.startClock(UNIT, 'A'); assert.deepEqual([n(b.Core.cur()), n(s.saved[UNIT])], [5, 5], 'a tab that stood in front of the paper before it was opened');
});
