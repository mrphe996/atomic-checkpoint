/* Camday — Progress Check papers (browser, Node and the `paper` edge function).
   A paper is written once as text in the Atomic Paper Format and read by parse(); the result is a list of parts
   in the shapes grade-core already marks, plus the paper layout (question number, part letter, lead-in, picture).

   Atomic Paper Format
     paper: sci7-p1            first lines: paper fields (paper, subject, set, level, stage, number, title, minutes, note); set A, B… holds Paper 1 and Paper 2, level normal or hard
     === 3                     a question; the lines under it are its lead-in, `img: file.svg | caption` a picture
     --- a [2] cloze PHY        a part: letter, marks, type, strand; prompt lines follow
     key: value                part fields: img, text, gap, accept, point, need, model, answer, reason, lines
   Types: short, cloze, explain, and table, graph, order, steps, expr whose grade-core fields go in `spec: {json}` (every answer is
   written or placed by the learner: never a choice of A/B/C/D). A line starting with two spaces continues the field above.
   English papers: one paper has every skill (owner 23 Dec 2026: five papers a stage), each after its `section: A · Listening` line. In a lead-in:
     > # Title                  a framed reading text: heading, `> ` lines, a bare `>` starts a new paragraph
     pics: @tent | @canoe       drawings of the library in a row, lettered A, B, C…
     listen: 1.mp3 | title      a recording (web/media/papers/<id>/), and `script: Kate: …` its words, one line a turn: kept back until the paper is handed in;
     say: q1.mp3 | words        Stages 1–2: the instruction read aloud by the guide, as often as the child likes (a small button)
                                the paper field `cast: Kate girl, Mr Reed man2, Narrator guide` says who speaks (tools/pc_rec.py picks the voices)
   Type para is a piece of writing: one `point:` a mark (key words, `@words 40` = at least 40 words, `@neat` = capitals, full stops, apostrophes,
   `@clean` = no more than one of the common grammar mistakes a pattern can see),
   `topic:` words of the task (without two of them it is about something else: 0), `words:` how many are asked for, `skip:` a pattern: how the sentences of the task begin (typed above the text they do not count). \n in `model:` or in the `text:` of a cloze is a new line. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory(require('./grade-core.js'));
  else root.PaperCore = factory(root.GradeCore);
})(typeof self !== 'undefined' ? self : this, function (G) {
  'use strict';
  const TYPES = ['short', 'cloze', 'explain', 'table', 'graph', 'order', 'steps', 'expr', 'para', 'mcq'];   // all answers written or placed: no choices, no drop-downs; only the English papers of Checkpoint (ids cp…) have choices, like the real test
  const SPEC = { table: ['head', 'rows'], graph: ['x', 'y', 'plot'], order: ['items'], steps: ['answer'], expr: ['expr'] };   // fields each spec must have
  const PART_KEYS = ['img', 'text', 'gap', 'accept', 'point', 'need', 'model', 'answer', 'reason', 'lines', 'strict', 'spec', 'topic', 'skip', 'words', 'opt'];
  const HEAD_KEYS = ['paper', 'subject', 'set', 'level', 'stage', 'number', 'title', 'minutes', 'note', 'cast'];   // set: A, B, C… each set has Paper 1 and Paper 2; level: normal or hard
  const alts = s => String(s).split(/\s+\|\s+/).map(x => x.trim()).filter(Boolean);

  function parse(src) {
    const head = {}, qs = []; let q = null, p = null, last = null, sec = '';
    const err = (n, m) => { throw new Error(`line ${n}: ${m}`); };
    String(src).replace(/\r/g, '').split('\n').forEach((raw, i) => {
      const n = i + 1, line = raw.replace(/\s+$/, '');
      if (!line.trim() || line.trim().startsWith('#')) return;
      if (/^  \S/.test(raw) && last) { last.push(line.trim()); return; }   // continues the field above
      let m;
      if ((m = line.match(/^section:\s*(.+)$/))) { sec = m[1]; p = last = null; return; }
      if ((m = line.match(/^===\s*(\d+)\s*$/))) { q = { n: Number(m[1]), sec, lead: [], img: null, parts: [] }; qs.push(q); p = null; last = q.lead; return; }
      if ((m = line.match(/^---\s*([a-z])\s*\[(\d+)\]\s*([a-z]+)(?:\s+([A-Z]{2,4}))?\s*$/))) {
        if (!q) err(n, 'a part before any question'); if (!TYPES.includes(m[3]) || m[3] === 'mcq' && !/^cp\d-/.test(head.paper)) err(n, `type "${m[3]}": use ${TYPES.join(', ')} (answers are written, no choices)`);
        p = { part: m[1], pts: Number(m[2]), type: m[3], obj: m[4] || '', prompt: [], f: {} }; q.parts.push(p); last = p.prompt; return;
      }
      if (!q) { if ((m = line.match(/^([a-z]+):\s*(.*)$/)) && HEAD_KEYS.includes(m[1])) { head[m[1]] = m[2]; last = null; return; } err(n, 'expected a paper field'); }
      if (!p) { if ((m = line.match(/^img:\s*(.+)$/))) { q.img = m[1]; last = null; return; } if ((m = line.match(/^(pics|listen|say):\s*(.+)$/))) { q[m[1]] = m[2]; last = null; return; }
        if ((m = line.match(/^script:\s*(.+)$/))) { const w = (q.script = q.script || []); w.push(m[1]); last = { push: t => { w[w.length - 1] += ' ' + t; } }; return; }
        q.lead.push(line.trim()); last = q.lead; return; }
      if ((m = line.match(/^([a-z]+):\s*(.*)$/)) && PART_KEYS.includes(m[1])) { const arr = (p.f[m[1]] = p.f[m[1]] || []); arr.push(m[2]); last = { push: t => { arr[arr.length - 1] += ' ' + t; } }; return; }
      p.prompt.push(line.trim()); last = p.prompt;
    });
    const id = head.paper; if (!/^[a-z0-9-]{3,40}$/.test(id || '')) throw new Error('paper: needs an id like sci7-p1');
    const cast = Object.fromEntries(String(head.cast || '').split(',').map(x => x.trim().match(/^(.+) ([a-z]+)\d?$/)).filter(Boolean).map(m => [m[1], m[2]]));
    const items = []; qs.forEach(q0 => q0.parts.forEach((x, k) => items.push(item(id, q0, x, k, cast))));
    const max = items.reduce((a, x) => a + x.pts, 0);
    const set = String(head.set || 'A').trim().toUpperCase(); if (!/^[A-Z]$/.test(set)) throw new Error('set: one letter, A to Z');
    const level = String(head.level || 'normal').trim().toLowerCase(); if (!['normal', 'hard'].includes(level)) throw new Error('level: normal or hard');
    const subject = head.subject || 'Science', stage = Number(head.stage) || 0, number = Number(head.number) || 1;
    return { id, subject, set, level, stage, number, title: head.title || (/^English/.test(subject) ? `${subject} · Stage ${stage} · Paper ${set.charCodeAt(0) - 64}` : `${subject} · Stage ${stage} · Set ${set} · Paper ${number}`),
      minutes: Number(head.minutes) || 45, note: head.note || '', max, items };
  }

  function item(pid, q, x, k, cast) {
    const one = key => (x.f[key] || [])[0], f = x.f;
    const o = { id: `${pid}-q${q.n}${x.part}`, qn: q.n, part: x.part, type: x.type, pts: x.pts, obj: x.obj || 'GEN', diff: 'M', skill: 'Exam', prompt: x.prompt.join(' ') };
    if (q.sec) o.sec = q.sec;
    if (k === 0 && q.lead.length) o.lead = q.lead.join('\n');
    const pic = k === 0 && q.img ? q.img : one('img'); if (pic) { const [src, cap] = pic.split(/\s*\|\s*/); o.img = src; if (cap) o.cap = cap; }
    if (one('strict')) o.strict = true;   // no spelling slips (near-opposites such as conduction / convection)
    if (one('reason')) o.reason = one('reason'); if (one('model')) o.model = one('model').replace(/\\n/g, '\n');
    const bad = m => { throw new Error(`${o.id}: ${m}`); };
    if (k === 0 && q.say) { const [audio, t] = q.say.split(/\s*\|\s*/); if (!t) bad('say: q1.mp3 | the words that are read aloud'); o.say = { audio, t }; }
    if (k === 0 && q.pics) o.pics = alts(q.pics).map((e, i) => ({ e, t: String.fromCharCode(65 + i) }));
    if (k === 0 && q.listen) { const [audio, title] = q.listen.split(/\s*\|\s*/); if (!q.script) bad('a recording needs script: lines, its words');
      o.listen = { audio, title: title || '', lines: q.script.map(t => { const i = t.indexOf(': '); return i > 0 ? [t.slice(0, i), t.slice(i + 2), ...(cast[t.slice(0, i)] ? [cast[t.slice(0, i)]] : [])] : ['', t]; }) }; }
    const points = () => (f.point || []).map(s => { const k = s.indexOf(' = '), pt = k < 0 ? s : s.slice(0, k), kw = k < 0 ? '' : s.slice(k + 3); if (kw.includes(' = ')) bad(`point "${pt}": a second " = " means the label holds one; write the label without " = "`); return { pt, kw: alts(kw || pt) }; });   // only the first " = " splits: a key word may hold "="
    switch (x.type) {
      case 'short': o.accept = alts(one('accept') || bad('needs accept:')); if (one('lines')) o.lines = Number(one('lines'));
        if (!one('model') && o.accept.every(a => a[0] === '/' && a.lastIndexOf('/') > 0)) bad('a short answer given only as /patterns/ needs model: (the mark scheme shows it)'); break;
      case 'cloze': o.text = (one('text') || bad('needs text: with {1}, {2}…')).replace(/\\n/g, '\n'); o.blanks = (f.gap || []).map(alts);
        if ((o.text.match(/\{\d+\}/g) || []).length !== o.blanks.length) bad('every {n} gap needs a gap: line'); break;
      case 'mcq': o.options = (f.opt || []).map(t => t.startsWith('* ') ? { t: t.slice(2), ok: true } : { t }); o.fixed = true; if (o.options.length < 3 || o.options.filter(x => x.ok).length !== 1) bad('opt: three or more lines, the right one starts with "* "'); break;
      case 'explain': o.rubric = points();
        if (!o.rubric.length) bad('needs point: lines'); o.need = Number(one('need')) || Math.min(o.pts, o.rubric.length); o.brief = true;
        if (!o.model) o.model = o.rubric.map(r => r.pt).join('; '); break;
      case 'para': o.rubric = points(); if (o.rubric.length !== o.pts) bad(`${o.pts} marks need ${o.pts} point: lines, not ${o.rubric.length}`);
        o.topic = alts(one('topic') || bad('needs topic: words of the task')); o.topicMin = Math.min(2, o.topic.length); if (!o.model) bad('needs model:'); if (one('words')) o.minWords = Number(one('words')); if (one('skip')) o.skip = one('skip'); break;
      default: { let sp; try { sp = JSON.parse(f.spec ? f.spec.join(' ') : bad('needs spec: {json}')); } catch (e) { bad('spec: ' + e.message); }
        SPEC[x.type].forEach(k => sp[k] == null && bad(`spec needs "${k}"`)); ['id', 'pts', 'type', 'why', 'follow', 'options'].forEach(k => delete sp[k]);   // marks stay in [n]; no choice lists
        Object.assign(o, sp); }
    }
    if (one('answer')) o.model = o.model || one('answer');
    // every key word and /regex/ answer must compile: a bad pattern would stop the paper being marked
    const re = (src, flags) => { try { new RegExp(src, flags); } catch (e) { bad(`bad pattern ${src}: ${e.message}`); } };
    (o.rubric || []).forEach(r => r.kw.forEach(k => re(k, 'i'))); (o.accept || []).concat(...(o.blanks || [])).forEach(a => { a = String(a); if (a.length > 2 && a[0] === '/' && a.lastIndexOf('/') > 0) re(a.slice(1, a.lastIndexOf('/')), 'i'); });
    return o;
  }

  /* what the learner gets before handing in: the paper without keys */
  const publicPaper = P => ({ id: P.id, subject: P.subject, set: P.set || 'A', level: P.level || 'normal', stage: P.stage, number: P.number, title: P.title, minutes: P.minutes, note: P.note, max: P.max,
    items: P.items.map(q => Object.assign(G.stripKeys(q), pick(q, ['qn', 'part', 'lead', 'img', 'cap', 'text', 'lines', 'pics', 'say']))).map((o, i) => { if (o.type === 'order' && String(o.items) === String(P.items[i].items)) o.items.reverse(); return o; }) });   // the lines of an ordering question are handed out in another order than the answer (ORDER-PRINT-01)
  function pick(o, ks) { const r = {}; ks.forEach(k => { if (o[k] != null) r[k] = o[k]; }); if (o.type === 'cloze') r.n = o.blanks.length; return r; }

  /* marks, by question, and the mark scheme to show afterwards */
  function mark(P, answers) {
    const marks = {}, r = G.scoreTest(P.items, answers || {}, marks);
    Object.values(r.per).forEach(x => { if (x.pts != null && !x.voided) x.pts = Math.floor(x.pts + 1e-6); });   // a paper gives whole marks per part, like a printed mark scheme
    const score = Math.round(Object.values(r.per).reduce((a, x) => a + (x.pts || 0), 0) * 100) / 100;
    const byQ = {}; P.items.forEach(q => { const b = (byQ[q.qn] = byQ[q.qn] || { got: 0, max: 0 }); b.got += r.per[q.id].pts || 0; b.max += q.pts; });
    const byObj = {}; P.items.forEach(q => { const b = (byObj[q.obj] = byObj[q.obj] || { got: 0, max: 0 }); b.got += r.per[q.id].pts || 0; b.max += q.pts; });
    const scheme = Object.fromEntries(P.items.map(q => [q.id, { answer: q.type === 'explain' || q.type === 'para' ? q.rubric.map(p => p.pt).join(' / ') : q.type === 'steps' ? q.show || (q.unit === '$' ? '$' + (q.answer % 1 ? q.answer.toFixed(2) : q.answer) : G.numShow(q.answer) + (q.unit ? ' ' + q.unit : '')) : G.answerText(q), model: q.model || '', reason: q.reason || '', ...(q.solsvg ? { svg: q.solsvg } : {}) }]));   // svg: the answer as a drawing (Checkpoint)
    P.items.forEach(q => { const s = scheme[q.id], g = q.type === 'cloze' || q.type === 'para' ? marks[q.id] || G.grade(q, (answers || {})[q.id], true) : null, h = g && (g.hits || []);   // which gaps and which points of the writing were right; the words of the recording
      if (q.type === 'para' && g.off) s.off = true;   // about something else: no marks, and the page says why
      if (h) s.hits = q.type === 'para' ? q.rubric.map((p, i) => [p.pt, !!h[i]]) : q.blanks.map((_, i) => !!h[i]); if (q.listen) s.lines = q.listen.lines; });
    return { score, max: P.max, pct: Math.round(score / P.max * 1000) / 10, per: r.per, byQ, byObj, scheme };
  }

  // End of Year = Check Progress (the certificate's End of Year line, 19 Dec 2026). papers: one stage and subject's list
  // ({ id, level, number, max }); attempts: the learner's 'mine' summaries ({ paper, score, pct }). Best single paper and best
  // complete set (every paper of one set sat: two, or one in English; set % = marks / marks), each Standard (normal sets) or Advanced (hard sets).
  // Nothing here is a pass mark: the certificate rule (every Unit Test passed) does not change.
  function eoy(papers, attempts) {
    const best = {}, sets = {}, key = p => String(p.id).replace(/-p\d+$/, ''), size = {}, tier = p => (p.level === 'hard' ? 'Advanced' : 'Standard'); let paper = null, set = null;
    (attempts || []).forEach(a => { if (!best[a.paper] || a.score > best[a.paper].score) best[a.paper] = a; });
    (papers || []).forEach(p => { size[key(p)] = (size[key(p)] || 0) + 1; });
    (papers || []).forEach(p => { const a = best[p.id]; if (!a) return;
      if (!paper || a.pct > paper.pct) paper = { id: p.id, number: p.number, pct: a.pct, tier: tier(p) };
      (sets[key(p)] = sets[key(p)] || []).push({ p, a }); });
    let complete = 0;
    Object.entries(sets).forEach(([k, L]) => { if (new Set(L.map(x => Number(x.p.number))).size < size[k]) return; complete++;
      const got = L.reduce((t, x) => t + x.a.score, 0), max = L.reduce((t, x) => t + x.p.max, 0), pct = Math.round(got / max * 1000) / 10;
      if (!set || pct > set.pct) set = { set: k, pct, tier: tier(L[0].p) }; });
    return { paper, set, complete, sat: Object.keys(best).filter(id => (papers || []).some(p => p.id === id)).length };
  }

  // what a paper asks for, without its questions: the marks of each topic, and with (1) or without (0) a calculator in Mathematics. For the public lists of the papers
  const AREA = { EAR: 'ESS', GRA: 'ALG', GEN: 'TWS' };
  const facts = P => ({ questions: new Set(P.items.map(q => q.qn)).size, topics: P.items.reduce((o, q) => { const k = AREA[q.obj] || q.obj; o[k] = (o[k] || 0) + q.pts; return o; }, {}), ...(/^Math/.test(P.subject) ? { calc: /(not use|without) a calculator/i.test(P.note) ? 0 : 1 } : {}) });

  return { parse, publicPaper, mark, TYPES, eoy, facts, AREA };
});
