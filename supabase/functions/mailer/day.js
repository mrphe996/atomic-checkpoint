// What only the lessons know. The database says who gets a letter, about which hours, and how long the child studied (supabase/migrations/20261229000400_letters.sql);
// here the answers of that day (table events) become lessons, numbers and mistakes, with the names and goals of the public lesson files of the site.
const UNIT = /^stage(\d+)-unit(\d+)$/, part = u => { const m = UNIT.exec(String(u || '')); return m && { code: +m[1], n: +m[2] }; };

// a question in a lesson file; what asks about a text (the reading room s.rd, a film that stops with one: look) is marked, its words alone say too little
const find = (pack, id) => { for (const s of (pack && pack.sections) || []) for (const v of [...Object.values(s), Object.values(s.rd || {}).flat().map(q => ({ q, look: 1 }))]) if (Array.isArray(v)) for (const x of v) { const q = x && (x.prompt ? x : x.q); if (q && q.id === id) return { sid: s.id, q: x.look ? { ...q, passage: 1 } : q }; } return null; };
// the lesson it stands in: by the file of the open unit, else (a review card, "Fix the gaps") by another one. In no file, or without the file of the open unit (some films stand in two lessons): nobody knows, and the letter names no lesson
const where = (packs, unit, id) => { for (const u of packs[unit] ? [unit, ...Object.keys(packs)] : []) { const x = find(packs[u], id); if (x) return { unit: u, ...x }; } return null; };
// which file to open for a question of another unit, by its number (m4u01s2r05: Mathematics 4, Unit 1; v2_s9u01_1_1_01; without a letter Science 7: u4s1r5, s31n04). Only where to look, never the answer
const fileOf = id => { const m = /^(?:v2_)?(?:([a-z])(\d))?u(\d+)|^s(\d)\d\D/.exec(String(id)); return m && `stage${{ e: 2, m: 1, k: 1 }[m[1]] || ''}${m[2] || 7}-unit${(m[3] || m[4]).padStart(2, '0')}`; };

// the words of a question, if they are enough without its picture, its recording, its text or its choices
const alone = q => { const s = String((q && q.prompt) || '').replace(/^\s*\*\s*Advanced\.\s*/i, '').replace(/<[^>]*>|\*\*|[\p{Extended_Pictographic}\uFE0F\u200D]/gu, '').replace(/“/g, '‘').replace(/”/g, '’').replace(/\s+/g, ' ').trim();
  return q && (q.type !== 'mcq' || /\?$/.test(s) && !/\bwhich\b/i.test(s)) && ['num', 'short', 'mcq', 'explain'].includes(q.type) && !q.fig && !q.audio && !q.listen && !q.pic && !q.passage && !q.ctx && !q.img && s.length > 7 && s.length <= 110 && !/[{}$\\]|\b(these|this|those|following|picture|photo|diagram|graph|chart|table|map|card|below|above|listen|recording|hear|tap|drag|match|choose|select|tick|gaps?|passage|story|text|sentences?)\b/i.test(s) ? s : null; };

// events: [{ name, props }] in their order; states: { unit: progress.state }; papers: [{ n, t, pct, passed, code }] handed in that day; packs: { unit: lesson file }; passed: units whose test was ever passed or waits for its marker, it is not the next thing to do (DAY-WAIT-01); early: [{ q, ok, try }] how the required questions of the day were answered before
// answered outside its lesson, on a review card, in Target practice or in "Fix the gaps": the lesson does not know about it, so it finishes nothing and takes no completion away (DAY-APART-01)
// shortcut: such an answer from before 31 December 2026 carries no mark (apart); in its own unit it still counts as one of the lesson
const outside = (p, unit) => !!p.apart || p.unit !== unit;
// was the question of answer p finished by the answers in list: right, or wrong twice and asked from its first try once more (DAY-AGAIN-01)
const before = (list, p, unit) => list.some(x => x.q === p.q && !outside(x, unit) && (x.ok || x.try > 1 && (p.try || 1) === 1));
export function dayFacts({ events, states, papers = [], packs, passed = [], early = [] }) {
  const Q = new Map(), L = new Map(), codes = new Map(), count = (c, k = 1) => codes.set(c, (codes.get(c) || 0) + k);
  const lesson = (unit, id) => { const k = `${unit} ${id}`; if (!L.has(k)) L.set(k, { unit, id, own: false, film: false, read: false, q: 0, wrong: [] }); return L.get(k); };   // own: something was done in its unit, not only a review card
  let last = null;
  for (const e of events) {
    const p = e.props || {}, u = part(p.unit); if (!u) continue;
    const film = e.name !== 'answer', was = Q.get(p.q), at = film ? { unit: p.unit, sid: p.sec } : was ? was.at : where(packs, p.unit, p.q), l = at && lesson(at.unit, at.sid), code = at ? part(at.unit).code : u.code;
    count(code); if (code === u.code) last = p.unit;   // the course of the question: "Fix the gaps" asks about another Stage than the one that is open
    if (l && at.unit === p.unit) l.own = true;
    if (film) { l[e.name === 'video_complete' ? 'film' : 'read'] = true; if (!e.was) l.now = true; continue; }
    const again = !!at && (outside(p, at.unit) || before(early, p, at.unit));   // done before: that is practice, no lesson is finished by it
    if (was) { was.ok = was.ok || !!p.ok; was.again = was.again && again; continue; }   // each question once, by its first answer of the day
    const now = { first: !!p.ok && (p.try || 1) === 1, ok: !!p.ok, at, again }; Q.set(p.q, now);
    if (l) { l.q++; if (!now.first) l.wrong.push({ q: at.q, now }); }
  }
  papers.forEach(p => { if (!codes.has(p.code)) count(p.code); });
  const sec = (unit, id) => ((packs[unit] || {}).sections || []).find(s => s.id === id), left = (unit, s) => s.req.filter(q => !(((states[unit] || {}).items || {})[q.id] || {}).done).length, over = (unit, id) => !!(((states[unit] || {}).video || {})[id] || {}).completed;
  const all = [...L.values()].sort((a, b) => b.own - a.own || b.wrong.length - a.wrong.length), courses = [...codes].sort((a, b) => b[1] - a[1]).map(x => x[0]);
  const lessons = all.map(l => { const u = part(l.unit), s = sec(l.unit, l.id), open = s && states[l.unit] ? left(l.unit, s) : 0;
    return { code: u.code, n: u.n, ut: ((packs[l.unit] || {}).unit || {}).title, id: l.id, t: s && s.title, film: l.film, read: l.read, done: !!s && !open && over(l.unit, l.id) && (l.now || l.own && s.req.some(q => Q.has(q.id) && !Q.get(q.id).again)), left: open, q: l.q }; }).filter((l, i) => l.done || i < 8)   // a long day: what is finished always stands in the letter (DAY-NINE-01)
    .sort((a, b) => courses.indexOf(a.code) - courses.indexOf(b.code) || a.id.localeCompare(b.id, 'en', { numeric: true }));
  const fixes = all.filter(l => l.wrong.length).sort((a, b) => b.wrong.length - a.wrong.length).slice(0, 3).map(l => { const s = sec(l.unit, l.id), goals = {}; l.wrong.forEach(w => { const o = w.q && w.q.obj; if (o) goals[o] = (goals[o] || 0) + 1; });
    const o = Object.keys(goals).sort((a, b) => goals[b] - goals[a])[0], g = (((packs[l.unit] || {}).objectives || {})[o] || {}).t;
    return { code: part(l.unit).code, id: l.id, t: s && s.title, goal: g, wrong: l.wrong.length, eg: [...l.wrong].sort((a, b) => a.now.ok - b.now.ok).map(w => alone(w.q)).filter(Boolean).slice(0, 2) }; });
  const pack = packs[last], go = pack && pack.sections.find(s => !over(last, s.id) || left(last, s)), rows = [...Q.values()];
  return { answered: Q.size, first: rows.filter(x => x.first).length, later: rows.filter(x => !x.first && x.ok).length, courses, lessons, tests: papers, fixes,
    next: !pack ? null : go ? { id: go.id, t: go.title } : passed.includes(last) ? null : { test: part(last).n } };
}

// the papers that are no Unit Test, by name
const PAPERS = [[/-final$/, 'Bài thi cuối Stage', 'End-of-stage exam'], [/-cp$/, 'Đề luyện Checkpoint', 'Checkpoint practice paper'], [/^ch-/, 'Đề Maths Challenge', 'Maths Challenge paper']];
const codeOf = (unit, stage) => { const m = /^pc-(?:cp(\d)-)?(sci|mat|esl)(\d)?/.exec(unit); return m ? { sci: 0, mat: 10, esl: 20 }[m[2]] + Number(m[1] || m[3]) : /^ch-/.test(unit) ? 10 + Number(stage || 0) : Number((/^stage(\d+)-/.exec(unit) || [])[1]); };

// m: a row of email_outbox → the facts of its letter; null: there is nothing to say
export async function facts(m, rest, f, wait = ms => new Promise(r => setTimeout(r, ms))) {
  const d = m.data || {}, site = String(d.site || 'https://camday.academy').replace(/\/$/, ''), enc = encodeURIComponent;
  const pack = async u => { try { const r = await f(`${site}/content/${u}.json`, { signal: AbortSignal.timeout(8000) }); return r.ok ? await r.json() : null; } catch (e) { return null; } };   // without it the letter has the numbers and no names
  if (m.kind === 'unit_complete' && d.weak && d.weak.length) { const p = await pack(d.unit); return { ...d, weak: p ? d.weak.map(o => (p.objectives[o] || {}).t).filter(Boolean) : undefined }; }
  if (m.kind !== 'daily_report') return d;
  const mine = `learner_id=eq.${enc(m.learner_id)}`, events = await rest(`events?${mine}&at=gt.${enc(d.from)}&at=lte.${enc(d.until)}&name=in.(answer,video_complete,lesson_done)&order=at,id&select=at,name,props`);
  const tried = await rest(`attempts?${mine}&order=finalised_at&select=unit,status,pct,passed,created_at,finalised_at`), sat = tried.filter(a => a.status !== 'pending'), today = sat.filter(a => new Date(a.finalised_at) > new Date(d.from) && new Date(a.finalised_at) <= new Date(d.until));
  if (!events.length && !today.length) return null;
  const packs = {}, load = async units => { for (const u of units) if (part(u) && !(u in packs) && Object.keys(packs).length < 8) packs[u] = await pack(u); };
  await load(new Set(events.map(e => (e.props || {}).unit)));
  await load(new Set(events.filter(e => e.name === 'answer' && !find(packs[e.props.unit], e.props.q)).sort((a, b) => a.props.ok - b.props.ok).map(e => fileOf(e.props.q))));   // a review card or a gap practice: its lesson is in another unit; what went wrong first, because the letter names it
  // the saved work first, then what came after the last minute: an answer that comes in between is in the second reading (DAY-CUT-RACE-01)
  const units = Object.keys(packs), states = units.length ? Object.fromEntries((await rest(`progress?${mine}&unit=in.(${units.join(',')})&select=unit,state`)).map(p => [p.unit, p.state])) : {};
  // a letter made later than its last minute (the queue waited, or it is sent again) tells the lessons as they stood then: what the child finished after it belongs to the next letter (DAY-CUT-01)
  const P = l => l.map(e => e.props || {}), of = l => P(l.filter(e => e.name === 'answer')), lessons = units.flatMap(u => ((packs[u] || {}).sections || []).map(s => ({ u, s, ids: s.req.map(q => q.id) })));
  const here = lessons.filter(l => P(events).some(p => l.ids.includes(p.q) || p.unit === l.u && p.sec === l.s.id)); let late, early, seen;   // the lessons of this day
  // the saved work and the answer that finished it are sent apart: what is done in a lesson of this day and nobody has told yet gets ten seconds to be told (DAY-CUT-SPLIT-01)
  const untold = ({ u, s, ids }) => { const st = states[u] || {}, told = new Set([...early, ...of(events), ...of(late)].filter(p => (p.ok || p.try > 1) && !outside(p, u)).map(p => p.q)); return ids.some(id => ((st.items || {})[id] || {}).done && !told.has(id)) || !!((st.video || {})[s.id] || {}).completed && !P([...events, ...late, ...seen]).some(p => p.unit === u && p.sec === s.id); };
  for (const again of [true, false]) {
    late = await rest(`events?${mine}&at=gt.${enc(d.until)}&name=in.(answer,video_complete,lesson_done)&order=at,id&select=name,props`);
    const asked = new Set(of(late).map(p => p.q)), need = lessons.flatMap(l => l.ids.filter(id => here.includes(l) || asked.has(id))), secs = new Set([...here.map(l => l.s.id), ...P(late.filter(e => e.name !== 'answer')).map(p => p.sec)]);
    early = need.length ? (await rest(`events?${mine}&at=lte.${enc(d.from)}&name=eq.answer&props->>q=in.(${need.map(enc).join(',')})&select=props`)).map(e => e.props) : [];
    seen = secs.size ? await rest(`events?${mine}&at=lte.${enc(d.until)}&name=in.(video_complete,lesson_done)&props->>sec=in.(${[...secs].map(enc).join(',')})&select=at,props`) : [];
    if (!again || !here.some(untold)) break; await wait(10000);
  }
  const films = [...events, ...late].filter(e => e.name !== 'answer'), known = [...early, ...of(events)], told = new Set();
  const undo = (unit, k, id, v) => { const s = states[unit]; if (s && (s[k] || {})[id]) states[unit] = { ...s, [k]: { ...s[k], [id]: { ...s[k][id], ...v } } }; };
  const had = (p, by) => seen.some(x => x.props.unit === p.unit && x.props.sec === p.sec && new Date(x.at) <= new Date(by));   // was this film at its end by then: a tab that has stood open since yesterday does not know it and writes it down again (DAY-FILM-01)
  for (const e of films) if (events.includes(e)) e.was = had(e.props || {}, d.from); else if (!had(e.props, d.until)) undo(e.props.unit, 'video', e.props.sec, { completed: false });
  for (const p of of(late)) { const k = `${p.unit} ${p.q}`; if (p.apart || told.has(k)) continue; told.add(k); if (!before(known, p, p.unit)) undo(p.unit, 'items', p.q, { done: false }); }   // its first answer after the last minute decides
  const ids = today.filter(a => /^pc-/.test(a.unit)).map(a => a.unit.slice(3)), titles = ids.length ? Object.fromEntries((await rest(`pc_papers?id=in.(${ids.join(',')})&select=id,title`)).map(p => [p.id, p.title])) : {};
  const papers = today.map(a => { const u = part(a.unit), name = PAPERS.find(p => p[0].test(a.unit)); return u ? { code: u.code, n: u.n, t: ((packs[a.unit] || {}).unit || {}).title, pct: Number(a.pct), passed: a.passed } : { code: codeOf(a.unit, d.stage), t: titles[a.unit.slice(3)] || (name ? name[d.lang === 'vi' ? 1 : 2] : 'Camday'), pct: Number(a.pct) }; });
  // a letter goes from one evening to the next: when everything was done before midnight, it was yesterday evening (DAY-EVE-01)
  const eve = [...events.map(e => e.at), ...today.map(a => a.finalised_at)].every(x => new Date(x) < new Date(d.day + 'T00:00:00+07:00'));
  return { ...d, eve, ...dayFacts({ events, states, papers, packs, passed: tried.filter(a => (a.status === 'pending' ? new Date(a.created_at) <= new Date(d.until) : a.passed && new Date(a.finalised_at) <= new Date(d.until))).map(a => a.unit), early }) };
}
