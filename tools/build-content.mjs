#!/usr/bin/env node
/* Camday content build.
   content/src/<unit>.json  (authoring source, full keys)
     → web/content/<unit>.json            public: practice + pause questions (keys kept for instant feedback),
                                           Unit Test papers WITHOUT keys
     → server/private/<unit>.tests.json   test papers WITH keys (read only by api/submit-test.js)
   Also validates the Camday content rules; exits 1 on any error.
   Refuses to overwrite a web/content file if that would drop fields it has (see the data-loss guard); --force overrides.
   Usage: node tools/build-content.mjs [--check] [--force]                                   */
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
const require = createRequire(import.meta.url);
const G = require('../shared/grade-core.js'), PL = require('../shared/practice-levels.js');
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'content/src');
// the figure library, loaded the way the browser loads it, so every fig:{kind} in the content is checked
const FIGLIB = (() => { const win = { GradeCore: G };   // figures2.js linegraph reads window.GradeCore.tickEvery
  try { for (const f of ['web/figures.js', 'web/figures2.js', 'web/figures3.js', 'web/figures4.js', 'web/figures5.js', 'web/figures6.js']) { const p = path.join(ROOT, f); if (fs.existsSync(p)) new Function('window', fs.readFileSync(p, 'utf8'))(win); } } catch (e) { console.error('figure library:', e.message); } return win.AtomicFig; })();
const ANCHORS = { // label anchors each figure provides (keep in sync with web/figures.js)
  microscope: ['eyepiece', 'objective', 'stage', 'clips', 'diaphragm', 'light', 'coarse', 'fine', 'arm', 'base'],
  plantcell: ['wall', 'membrane', 'cytoplasm', 'nucleus', 'vacuole', 'chloroplast', 'mito'],
  animalcell: ['membrane', 'cytoplasm', 'nucleus', 'mito'], roothair: ['extension', 'nucleus', 'vacuole', 'wall'],
  neurone: ['body', 'fibre', 'endings', 'nucleus'], ciliated: ['mucus', 'cilia', 'nucleus'],
  palisade: ['wall', 'nucleus', 'chloroplast', 'vacuole'], plant: ['flower', 'leaf', 'stem', 'root'], body: ['brain', 'lungs', 'heart', 'stomach'] };
// figures4.js (and any later figure file) report their own anchors
for (const k of ['leafsection', 'stainsetup', 'rootpath', 'polyp']) { if (FIGLIB && FIGLIB.F[k]) ANCHORS[k] = Object.keys(FIGLIB.get(k, {}).a || {}); }
const TYPES = ['mcq', 'multi', 'num', 'scale', 'label', 'order', 'match', 'explain', 'grid', 'table', 'graph', 'sim', 'short', 'cloze', 'expr', 'say', 'para', 'repeat'];
const WRITTEN = q => q.type === 'explain' || q.type === 'para';

export function validate(c) {
  const errs = [], warn = [];
  const primaryMaths = c.unit && c.unit.stage >= 13 && c.unit.stage <= 16 && c.unit.subject === 'maths';
  const ids = new Set();
  const objs = c.objectives || {};
  const checkQ = (q, where) => {
    const at = `${where} ${q.id}`;
    if (!q.id) errs.push(`${where}: question without id`);
    if (ids.has(q.id)) errs.push(`${at}: duplicate id`); ids.add(q.id);
    if (!TYPES.includes(q.type) && !(primaryMaths && q.type === 'steps')) errs.push(`${at}: unknown type ${q.type}`);
    if (!objs[q.obj]) errs.push(`${at}: objective ${q.obj} not defined`);
    if (!['M', 'H', 'VH'].includes(q.diff)) errs.push(`${at}: difficulty must be M, H or VH (medium to very hard)`);
    if (!q.prompt || q.prompt.length < 8) errs.push(`${at}: prompt missing`);
    if (/[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]/.test(JSON.stringify(q))) errs.push(`${at}: non-English text`);
    if (/Learner's Book|Workbook|LET'S MAP IT|\bp\.\s?\d/.test(JSON.stringify(q))) errs.push(`${at}: textbook reference`);
    switch (q.type) {
      case 'mcq': if (q.options.filter(o => o.ok).length !== 1) errs.push(`${at}: mcq needs exactly one correct option`);
        q.options.filter(o => !o.ok && !o.fb).forEach(() => warn.push(`${at}: wrong option without misconception feedback`)); break;
      case 'multi': if (!q.options.some(o => o.ok)) errs.push(`${at}: multi needs at least one correct option`); break;
      case 'num': case 'scale': if (!q.bare && !q.units.includes(q.unit)) errs.push(`${at}: unit not in unit list`); if (typeof q.answer !== 'number') errs.push(`${at}: numeric answer missing`); break;
      case 'label': { const a = ANCHORS[q.fig] || []; Object.keys(q.spots).forEach(k => { if (!a.includes(k)) errs.push(`${at}: figure ${q.fig} has no anchor "${k}"`); }); break; }
      case 'order': if (!q.items || q.items.length < 3) errs.push(`${at}: order needs 3+ items`); break;
      case 'match': if (!q.pairs || q.pairs.length < 2) errs.push(`${at}: match needs 2+ pairs`); break;
      case 'explain': if (!q.rubric || !q.model) errs.push(`${at}: explain needs a mark scheme and a model answer`); break;
      case 'para': {
        if (!Array.isArray(q.rubric) || q.rubric.length < 2 || q.rubric.length > 8 || q.rubric.some(p => !p.pt || !Array.isArray(p.kw) || !p.kw.length)) errs.push(`${at}: para needs 2–8 mark-scheme points, each with a description and fallback key words`);
        if (!q.model) errs.push(`${at}: para needs a model answer`);
        if (!(q.need >= 1 && q.need <= (q.rubric || []).length)) errs.push(`${at}: para needs "need" (points for full marks)`);
        if (!Array.isArray(q.sentences) || !(q.sentences[0] >= 1)) errs.push(`${at}: para needs a sentence range [min, max]`);
        if (q.tier === 'ext' && !q.source) errs.push(`${at}: Extreme questions need a source ("Camday original" or "Adapted from: …")`);
        if (!Array.isArray(q.partial) || q.partial.length < 2) warn.push(`${at}: para should carry 2+ part-mark examples`);
        (q.partial || []).forEach((x, i) => { const st = G.paraStats(x.text); if (st.sentences < q.sentences[0] || st.words < (q.minWords || 0)) errs.push(`${at}: part-mark example ${i + 1} is shorter than the length rule`); if (!(x.score >= 0 && x.score < q.rubric.length) || !x.why) errs.push(`${at}: part-mark example ${i + 1} needs a score below full marks and a reason`); });
        if (q.model) { const st = G.paraStats(q.model); if (st.sentences < q.sentences[0] || st.words < (q.minWords || 0)) errs.push(`${at}: the model answer is shorter than the length rule (${st.sentences} sentences, ${st.words} words)`); }
        break;
      }
      case 'grid': q.rows.forEach(r => { if (!r.a || !r.a.length) errs.push(`${at}: grid row without answer`); }); break;
      case 'table': if (!q.rows.some(r => r.some(c => c && typeof c === 'object'))) errs.push(`${at}: table has no blank`); break;
      case 'short': if (!Array.isArray(q.accept) || !q.accept.length || !G.answerText(q)) errs.push(`${at}: short answer needs accepted answers (the first plain one is the model)`); break;
      case 'say': if (!q.word || !q.audio) errs.push(`${at}: say needs the word and its audio`); break;
      case 'repeat': if (!Array.isArray(q.segs) || !q.segs.length || q.segs.some(g => !g.audio || !g.text || !g.ask || !(g.accept || []).length)) errs.push(`${at}: listen-and-repeat needs parts with audio, words, a question and answers`); break;
      case 'steps':
        if (!primaryMaths) break;
        if (!Number.isFinite(q.answer) || !Array.isArray(q.model) || !q.model.length ||
            !Array.isArray(q.methods) || !q.methods.length || q.methods.some(m => !Array.isArray(m) || !m.length || !m.every(Number.isFinite)))
          errs.push(`${at}: steps needs a numeric answer, worked solution and method values`);
        break;
      case 'expr': if (!q.expr || !G.exprFn(q.expr)) errs.push(`${at}: expr needs a valid model expression`); break;
      case 'cloze': { const n = (String(q.text || '').match(/\{\d+\}/g) || []).length; if (!n || !Array.isArray(q.blanks) || q.blanks.length !== n || q.blanks.some(b => !b.length)) errs.push(`${at}: cloze needs one accepted-answer list per {n} gap`); break; }
    }
    if (q.fig && typeof q.fig === 'object' && FIGLIB) { const f = FIGLIB.F[q.fig.kind]; if (!f) errs.push(`${at}: unknown figure kind ${q.fig.kind}`); else { try { if (!FIGLIB.get(q.fig.kind, q.fig).svg) errs.push(`${at}: figure ${q.fig.kind} drew nothing`); } catch (e) { errs.push(`${at}: figure ${q.fig.kind} failed: ${e.message}`); } } }
    if (q.data && !(Array.isArray(q.data.head) && Array.isArray(q.data.rows) && q.data.rows.every(r => r.length === q.data.head.length))) errs.push(`${at}: data table rows must match its headings`);
    if (q.twin) checkQ(q.twin, at + ' twin');
    if (q.follow && q.follow.lines) q.follow.lines.forEach(l => { if (l.options.filter(o => o.ok).length !== 1 || l.options.some(o => !o.t || !o.ok && !o.fb)) errs.push(`${at}: the reason step needs one right sentence and words for the others`); });
    else if (q.follow) checkQ(q.follow, at + ' follow-up');
  };
  for (const s of c.sections) {
    const ext = s.ext || [];
    const n = s.req.length + s.prac.length + s.adv.length + (s.more || []).length;
    // sections with a More practice pool keep ONE question of each kind in Practice (no copy-the-steps repeats), so 27 is enough
    const minQ = (s.more || []).length ? 27 : 30;
    const s1 = c.unit && c.unit.esl && c.unit.tiny;   // ESL Stage 1: one short listen-and-tap round per lesson (book audio, read, say)
    if (s1) { if (s.req.length < 4) errs.push(`section ${s.id}: needs 4+ Core questions`); }
    else if (n < minQ) errs.push(`section ${s.id}: ${n} questions (minimum ${minQ})`);
    if (!s1 && s.req.length !== 8) errs.push(`section ${s.id}: needs 8 Core questions (has ${s.req.length})`);
    const fig = s.req.filter(q => ['label', 'scale', 'grid', 'table', 'graph', 'sim'].includes(q.type) || q.skill === 'Data' || q.skill === 'Figure').length;
    if (c.unit && c.unit.primary) {
      // Primary: Core is the word check that unlocks the next lesson – listening and saying the key words
      if (s.req.filter(q => q.audio && q.type !== 'say').length < 3) errs.push(`section ${s.id}: Primary Core needs 3+ listening questions`);
      const more = s.prac.concat(s.adv); const fig2 = more.filter(q => ['label', 'scale', 'grid', 'table', 'graph', 'sim'].includes(q.type) || q.skill === 'Data' || q.skill === 'Figure').length;
      if (fig2 < 2) errs.push(`section ${s.id}: Practice needs 2+ diagram/data questions (has ${fig2})`);
      if (c.unit.young) {
        // Stages 3–4 (ages 7–9): they cannot type yet, so every answer is tapped; most questions have picture answers
        const TYPING = ['short', 'cloze', 'explain', 'para', 'num', 'expr', 'scale', 'table', 'graph', 'say'];
        const all = [...s.req, ...s.prac, ...s.adv, ...ext, ...(s.stops || []).flatMap(x => [x.q, x.twin]), ...((s.lab && s.lab.v && s.lab.v.qs) || []), ...((s.lab && s.lab.h && s.lab.h.qs) || [])];
        all.filter(q => q && TYPING.includes(q.type)).forEach(q => errs.push(`section ${s.id} ${q.id}: young learners cannot type – ${q.type} questions are not allowed`));
        const pics = all.filter(q => q && q.options && q.options.every(o => o.e)).length;
        if (pics < 15) errs.push(`section ${s.id}: young learners need 15+ picture-answer questions (has ${pics})`);
        if (!s.req.every(q => q.options && q.options.every(o => o.e))) errs.push(`section ${s.id}: every Core question must have picture answers`);
        if (s.lab && s.lab.v && s.lab.v.kind === 'test' && !s.lab.v.choose) errs.push(`section ${s.id}: the young-learner scale lab must use tap-to-choose readings`);
        if (s.lab && s.lab.h && s.lab.h.record && s.lab.h.record.rows.some(r => r.slice(1).some(c => !c.choices))) errs.push(`section ${s.id}: the home experiment results must be tapped, not typed`);
      } else {
        if (s.req.filter(q => q.type === 'say').length < 3) errs.push(`section ${s.id}: Primary Core needs 3+ say-the-word questions`);
        if (!more.some(WRITTEN)) errs.push(`section ${s.id}: Practice needs a written-reasoning question`);
      }
      if (!s.vocab || s.vocab.length < 4) errs.push(`section ${s.id}: Primary section needs a word bank (4+ words)`);
      if (!s.lab || !s.lab.v || !s.lab.h) errs.push(`section ${s.id}: Primary section needs an experiment room (virtual lab and home experiment)`);
      else [...(s.lab.v.qs || []), ...(s.lab.h.qs || [])].forEach(q => checkQ(q, `section ${s.id} lab`));
      if (s.lab && s.lab.v) { const V = s.lab.v;
        if (!['pulse', 'lungs', 'growth', 'germs', 'test', 'sort'].includes(V.kind)) errs.push(`section ${s.id}: unknown virtual lab kind ${V.kind}`);
        if (V.kind === 'test') (V.conds || []).forEach(c => { if (!(c.val >= 0 && c.val <= V.max)) errs.push(`section ${s.id} lab: ${c.t} value ${c.val} is off the scale (0–${V.max})`); if (Math.abs(c.val / V.step * 2 - Math.round(c.val / V.step * 2)) > 1e-9) errs.push(`section ${s.id} lab: ${c.t} value ${c.val} is not readable on a ${V.step} scale`); });
        if (V.kind === 'sort') (V.items || []).forEach(it => { if (!(it.g >= 0 && it.g < V.groups.length)) errs.push(`section ${s.id} lab: ${it.t} has no group`); }); }
    } else if (c.unit && c.unit.esl) {
      // ESL: a lesson video with two pause questions, a word bank, grammar, reading and spelling questions
      if (!s.vocab || s.vocab.length < 6) errs.push(`section ${s.id}: ESL lesson needs a word bank (6+ words)`);
      if (![2, 7].includes((s.stops || []).length)) errs.push(`section ${s.id}: ESL lesson video needs 2 pause questions (7 in rebuilt Stage 7–9 units)`);
      if (!s.video || !s.video.src) warn.push(`section ${s.id}: no lesson video yet`);
      if (!(c.unit.tiny) && ![...s.req, ...s.prac].some(q => q.ctx)) errs.push(`section ${s.id}: ESL needs reading questions on the lesson text`);
      if ((c.unit.stage - 20) <= 2) [...s.req, ...s.prac, ...s.adv, ...(s.more || [])].filter(q => !['mcq', 'multi', 'grid', 'match', 'order'].includes(q.type)).forEach(q => errs.push(`section ${s.id} ${q.id}: ESL Stage 2 is tap-only`));
    } else if (c.unit && c.unit.tiny) {
      // Stages 1–2 (ages 5–7): picture lessons; every answer is tapped and most answers are pictures
      const TYPING = ['short', 'cloze', 'explain', 'para', 'num', 'expr', 'scale', 'table', 'graph', 'say', 'label'];
      const all = [...s.req, ...s.prac, ...s.adv, ...(s.more || []), ...(s.stops || []).map(x => x.q)];
      all.filter(q => q && TYPING.includes(q.type)).forEach(q => errs.push(`section ${s.id} ${q.id}: young learners cannot type – ${q.type} questions are not allowed`));
      const pic = q => ['grid', 'match', 'order'].includes(q.type) || q.fig || q.pic || (q.options || []).some(o => o.e);
      if (s.req.filter(pic).length < 2) errs.push(`section ${s.id}: Core needs 2+ picture questions`);
      if (!s.vocab || s.vocab.length < 3) errs.push(`section ${s.id}: needs a word bank (3+ words) for the word games`);
    } else if (primaryMaths) {
      // Primary Maths prints the eight Core questions followed by the first six Practice tasks.
      // Keep the written explanation on that sheet without moving it into the completion gate.
      if (s.req.filter(q => q.fig || q.data).length < 2) errs.push(`section ${s.id}: Primary Maths Core needs two diagrams or data sets`);
      if (!s.req.concat(s.prac.slice(0, 6)).some(WRITTEN)) errs.push(`section ${s.id}: Primary Maths worksheet needs a written explanation`);
      s.req.forEach(q => { if (!q.twin && q.type !== 'sim') warn.push(`section ${s.id} ${q.id}: Core question without a similar (twin) question`); });
    } else {
      if (fig < 2) errs.push(`section ${s.id}: Core needs 2+ diagram/data questions (has ${fig})`);
      if (!s.req.some(WRITTEN)) errs.push(`section ${s.id}: Core needs a written-reasoning question`);
      s.req.forEach(q => { if (!q.twin && q.type !== 'sim') warn.push(`section ${s.id} ${q.id}: Core question without a similar (twin) question`); });
    }
    s.adv.forEach(q => { if ((!q.lvl || q.lvl === 'C') && !/^\* Advanced\./.test(q.prompt)) errs.push(`section ${s.id} ${q.id}: advanced prompt must start "* Advanced."`); });
    [...s.req, ...s.prac, ...s.adv, ...(s.more || []), ...(s.retired || []), ...(s.rd ? [s.rd.first, ...s.rd.close, ...s.rd.lang, s.rd.write] : [])].forEach(q => checkQ(q, `section ${s.id}`));
    ext.forEach(q => { checkQ({ ...q, tier: 'ext' }, `section ${s.id} extreme`); if (q.diff !== 'VH') errs.push(`section ${s.id} ${q.id}: Extreme questions are Very hard (VH)`); });
    if (ext.length && c.unit && !c.unit.young && c.unit.stage >= 5 && !ext.some(q => q.type === 'para')) errs.push(`section ${s.id}: Extreme needs a paragraph question from Stage 5`);
    (s.stops || []).forEach(st => { checkQ(st.q, `section ${s.id} stop`); if (!(st.t > 0 && st.t < s.video.dur)) errs.push(`section ${s.id} stop ${st.id}: time outside the clip`); });
  }
  for (const f of Object.keys(c.tests).filter(k => k.length === 1)) {
    const pts = c.tests[f].reduce((a, q) => a + q.pts, 0);
    if (c.unit && c.unit.young && !(c.unit.esl && c.unit.stage - 20 >= 3)) c.tests[f].filter(q => ['short', 'cloze', 'explain', 'para', 'num', 'expr', 'scale', 'table', 'graph'].includes(q.type)).forEach(q => errs.push(`test ${f} ${q.id}: young learners cannot type – ${q.type} is not allowed`));
    const four = c.tests[f].some(q => /Listening/.test(q.sec || ''));   // ESL four-section papers (Listening, Reading, Use of English, Writing) are worth 40
    if (pts !== (four ? 40 : 30)) errs.push(`test ${f}: ${pts} marks (must be ${four ? 40 : 30})`);
    if (!c.tests[f].some(q => ['label', 'grid', 'table', 'graph', 'scale'].includes(q.type) || q.fig || q.data || (c.unit && (c.unit.tiny || c.unit.esl) && (q.pic || q.ctx || ['match', 'order'].includes(q.type) || (q.options || []).some(o => o.e))))) errs.push(`test ${f}: needs a diagram or data question`);
    c.tests[f].forEach(q => checkQ(q, `test ${f}`));
    c.tests[f].filter(q => q.type === 'para' && !q.teacher).forEach(q => errs.push(`test ${f} ${q.id}: paragraph questions in a test must be teacher:true (the AI marks them first; unsure marks go to a teacher)`));
  }
  Object.entries(objs).forEach(([k, o]) => { if (!o.code) errs.push(`objective ${k}: curriculum code missing`); });
  return { errs, warn };
}

// estimated study time (minutes): videos + pause questions, 30 questions per section, a worksheet, the Unit Test
export function estimate(c) {
  const video = c.sections.reduce((a, x) => a + ((x.lv || x.video).dur || 0), 0) / 60;   // x.video is an older film where a lesson has x.lv
  const pauses = c.sections.reduce((a, x) => a + x.stops.length, 0) * 1;
  const practice = c.sections.reduce((a, x) => a + (x.req.length + x.prac.length + x.adv.length) * 1.5, 0);
  const sheets = c.sections.length * 10;
  return Math.round(video + pauses + practice + sheets + 45);
}
// concept map laid out automatically from the unit's mind map (root in the middle, topics around it)
function autoMap(c) {
  const P = [[0, 1], [4, 1], [1, 2], [3, 2], [0, 3], [4, 3], [2, 3], [2, 2], [1, 4], [3, 4]];
  const kids = (c.mindmap.kids || []).slice(0, P.length);
  const nodes = [{ id: 'root', t: c.mindmap.t, s: c.sections[0].id, c: 2, r: 0, k: 'root' }].concat(kids.map((k, i) => ({ id: k.id, t: k.t, s: k.sec || c.sections[0].id, c: P[i][0], r: P[i][1], k: 'key', d: String(k.d || '').split('•').map(x => x.trim()).filter(Boolean).slice(0, 4) })));
  return { nodes, links: kids.map(k => ['root', k.id, '']) };
}
// end-of-year exams: papers only (no sections); same question rules, every paper worth c.max marks
export function validateFinal(c) {
  const errs = [], warn = [], ids = new Set();
  const fake = { objectives: c.objectives, sections: [], tests: {} };
  for (const [k, paper] of Object.entries(c.papers)) {
    const pts = paper.reduce((a, q) => a + q.pts, 0); if (pts !== c.max) errs.push(`paper ${k}: ${pts} marks (must be ${c.max})`);
    paper.forEach(q => { if (ids.has(q.id)) errs.push(`paper ${k} ${q.id}: duplicate id`); ids.add(q.id); });
    fake.tests['Z'] = paper; const r = validate({ ...fake, tests: { Z: paper.map(q => ({ ...q })) } });
    r.errs.filter(e => !/must be 30/.test(e)).forEach(e => errs.push(`paper ${k}: ${e}`));
  }
  const minPapers = c.kind === 'checkpoint' ? 2 : c.kind === 'challenge' ? 4 : 10; if (Object.keys(c.papers).length < minPapers) errs.push(`needs at least ${minPapers} papers`);
  return { errs, warn };
}
function buildFinal(file, c, check) {
  const name = path.basename(file, '.json'); const { errs, warn } = validateFinal(c);
  if (!errs.length && !check) {
    const papers = Object.fromEntries(Object.entries(c.papers).map(([k, p]) => [k, p.map(G.stripKeys)]));
    const pub = { final: true, kind: c.kind || 'final', unit: c.unit, meta: c.meta || null, objectives: c.objectives, minutes: c.minutes, max: c.max, pass: c.pass, level: c.level, papers, build: { at: new Date().toISOString().slice(0, 10), unit: name } };
    fs.writeFileSync(path.join(ROOT, 'web/content', name + '.json'), JSON.stringify(pub));
    fs.writeFileSync(path.join(ROOT, 'server/private', name + '.tests.json'), JSON.stringify({ unit: name, final: true, kind: c.kind || 'final', max: c.max, pass: c.pass, level: c.level, minutes: c.minutes, papers: c.papers }));
    const demoDir = path.join(ROOT, 'web/content/demo');
    if (process.env.ATOMIC_MODE !== 'live') { fs.mkdirSync(demoDir, { recursive: true }); fs.writeFileSync(path.join(demoDir, name + '.tests.json'), JSON.stringify({ unit: name, final: true, kind: c.kind || 'final', max: c.max, pass: c.pass, level: c.level, minutes: c.minutes, papers: c.papers })); }
  }
  return { name, errs, warn };
}
export function build(file, { check = false } = {}) {
  const c = JSON.parse(fs.readFileSync(file, 'utf8'));
  if (c.final) return buildFinal(file, c, check);
  const { errs, warn } = validate(c);
  const name = path.basename(file, '.json');
  if (!errs.length && !check) {
    const pub = JSON.parse(JSON.stringify(c));
    const papers = {}; for (const f of Object.keys(c.tests).filter(k => k.length === 1)) { papers[f] = c.tests[f].map(G.stripKeys); }
    pub.tests = { ...papers, pass: c.tests.pass };
    pub.build = { at: new Date().toISOString().slice(0, 10), unit: name };
    const cm = path.join(ROOT, 'content/authoring/cmaps.json'); const stg = Number((name.match(/^stage(\d+)/) || [0, 7])[1]); const un = stg === 7 ? String(Number(name.slice(-2))) : `${stg}-${Number(name.slice(-2))}`;
    if (fs.existsSync(cm)) { const maps = JSON.parse(fs.readFileSync(cm, 'utf8')); if (maps[un]) { const secIds = c.sections.map(x => x.id); maps[un].nodes.forEach(nd => { if (!secIds.includes(nd.s)) throw new Error(`${name}: concept map node ${nd.id} points to missing section ${nd.s}`); }); pub.cmap = maps[un]; } }
    if (!pub.cmap && c.mindmap) pub.cmap = autoMap(c);
    pub.est = estimate(c);
    // data-loss guard: many tools write web/content directly (Read the lesson, PDF pages, videos), so content/src can be behind.
    // Refuse to drop fields the live file has, unless --force.
    const live = path.join(ROOT, 'web/content', name + '.json');
    if (fs.existsSync(live) && !process.argv.includes('--force')) {
      const old = JSON.parse(fs.readFileSync(live, 'utf8')), lost = new Set();
      Object.keys(old.unit || {}).forEach(k => { if (pub.unit[k] === undefined) lost.add('unit.' + k); });
      (old.sections || []).forEach(o => { const n = (pub.sections || []).find(x => x.id === o.id); if (!n) lost.add('section ' + o.id); else Object.keys(o).forEach(k => { if (n[k] === undefined) lost.add(k); }); });
      if (lost.size) { errs.push(`would remove live fields from web/content/${name}.json: ${[...lost].slice(0, 8).join(', ')} – update content/src first, or run with --force`); return { name, errs, warn }; }
    }
    fs.mkdirSync(path.join(ROOT, 'web/content'), { recursive: true });
    fs.mkdirSync(path.join(ROOT, 'server/private'), { recursive: true });
    fs.writeFileSync(path.join(ROOT, 'web/content', name + '.json'), JSON.stringify(pub));
    fs.writeFileSync(path.join(ROOT, 'server/private', name + '.tests.json'), JSON.stringify({ unit: name, pass: c.tests.pass, papers: Object.fromEntries(Object.keys(papers).map(f => [f, c.tests[f]])) }));
    // demo bundle: keys included so the preview can mark tests without a server. Never shipped in live mode.
    const demoDir = path.join(ROOT, 'web/content/demo');
    if (process.env.ATOMIC_MODE === 'live') fs.rmSync(demoDir, { recursive: true, force: true });
    else {
      fs.mkdirSync(demoDir, { recursive: true });
      fs.writeFileSync(path.join(demoDir, name + '.tests.json'), JSON.stringify({ unit: name, papers: Object.fromEntries(Object.keys(papers).map(f => [f, c.tests[f]])) }));
    }
  }
  if (!check) { // the browser uses the same marking/test rules as the server
    const out = path.join(ROOT, 'web/shared'); fs.mkdirSync(out, { recursive: true });
    for (const f of ['grade-core.js', 'test-rules.js', 'report-core.js', 'mail-core.js', 'study-core.js', 'paper-core.js', 'practice-levels.js', 'exam-tools.js', 'signup-core.js']) fs.copyFileSync(path.join(ROOT, 'shared', f), path.join(out, f));
  }
  return { name, errs, warn };
}

if (process.argv[1] && fileURLToPath(import.meta.url) === path.resolve(process.argv[1])) {
  const check = process.argv.includes('--check'); let bad = 0;
  for (const f of fs.readdirSync(SRC).filter(f => f.endsWith('.json'))) {
    const r = build(path.join(SRC, f), { check });
    console.log(`${r.name}: ${r.errs.length} error(s), ${r.warn.length} warning(s)`);
    r.errs.forEach(e => console.log('  ERROR ' + e)); r.warn.slice(0, 20).forEach(w => console.log('  warn  ' + w));
    bad += r.errs.length;
  }
  if (!check && !bad) writeIndex();   // no index rewrite while any unit was refused
  process.exit(bad ? 1 : 0);
}

// web/content/stage7.json – the stage's units; "ready" when a unit's content has been built
export function writeIndex() {
  const T = {
    // 1, 2 = Science Stages 1–2; 11, 12 = Mathematics Stages 1–2 (picture lessons for ages 5–7)
    1: [["Living things", "Biology"], ["Sound", "Physics"], ["Materials in my world", "Chemistry"], ["The Earth", "Earth and Space"], ["Humans", "Biology"], ["Forces", "Physics"]],   // Stage 1 Science follows the Learner's Book
    2: [["Environments and habitats", "Biology"], ["Forces and movement", "Physics"], ["Getting materials right", "Chemistry"], ["Humans and animals grow", "Biology"], ["Light", "Physics"], ["Electricity", "Physics"]],   // Stage 2 Science follows the Learner's Book
    11: [["Numbers to 10", "Number"], ["Geometry", "Geometry and measure"], ["Fractions", "Number"], ["Measures", "Geometry and measure"], ["Working with numbers to 10", "Number"], ["Position", "Geometry and measure"], ["Statistics", "Statistics and probability"], ["Time", "Geometry and measure"], ["Numbers to 20", "Number"], ["Geometry (2)", "Geometry and measure"], ["Fractions (2)", "Number"], ["Measures (2)", "Geometry and measure"], ["Working with numbers to 20", "Number"], ["Statistics (2)", "Statistics and probability"], ["Time (2)", "Geometry and measure"], ["Position, direction and patterns", "Geometry and measure"]],   // Stage 1 Maths follows the Learner's Book: 16 units
    12: [["Numbers to 100", "Number"], ["Geometry", "Geometry and measure"], ["Measures", "Geometry and measure"], ["Statistics", "Statistics and probability"], ["Working with numbers to 100", "Number"], ["Money", "Number"], ["Time", "Geometry and measure"], ["Numbers to 100 (2)", "Number"], ["Statistics (2)", "Statistics and probability"], ["Calculating", "Number"], ["Geometry (2)", "Geometry and measure"], ["Telling the time", "Geometry and measure"], ["Measures (2)", "Geometry and measure"], ["Pattern and probability", "Statistics and probability"], ["Symmetry, position and movement", "Geometry and measure"]],   // Stage 2 Maths follows the Learner's Book: 15 units
    3: [['Plants Are Living Things', 'Biology'], ['Mixing Materials', 'Chemistry'], ['Light and Shadows', 'Physics'], ['Staying Alive', 'Biology'], ['Forces and Magnets', 'Physics'], ['The Earth and the Moon', 'Earth and Space']],
    4: [['Living Things', 'Biology'], ['Energy', 'Physics'], ['Materials', 'Chemistry'], ['Earth and Its Habitats', 'Earth and Space'], ['Light', 'Physics'], ['Electricity', 'Physics']],
    5: [['Life Cycles of Flowering Plants', 'Biology'], ['Sound', 'Physics'], ['States and Properties of Matter', 'Chemistry'], ['The Digestive System', 'Biology'], ['Forces and Magnetism', 'Physics'], ['Seasons and Adaptations', 'Earth and Space']],
    6: [['The Human Body', 'Biology'], ['Materials: Properties and Changes', 'Chemistry'], ['Rocks, the Rock Cycle and Soil', 'Earth and Space'], ['Food Chains and Food Webs', 'Biology'], ['Forces and Electricity', 'Physics'], ['Light and the Solar System', 'Physics']],
    7: [['Introducing Science', 'Enquiry'], ['Measurements', 'Enquiry'], ['Cells', 'Biology'], ['Classifying Living Things', 'Biology'], ['Food Chains and Food Webs', 'Biology'],
    ['Materials and Their Structure', 'Chemistry'], ['Properties of Materials', 'Chemistry'], ['Acids and Alkalis', 'Chemistry'], ['Chemical Reactions', 'Chemistry'], ['Forces', 'Physics'],
    ['Energy', 'Physics'], ['Electricity', 'Physics'], ['Earth Processes', 'Earth and Space'], ['Earth and Beyond', 'Earth and Space']],
    8: [['Diet and Growth', 'Biology'], ['Human Body Systems', 'Biology'], ['Ecosystems', 'Biology'], ['The Structure of an Atom', 'Chemistry'], ['Mixtures and Solubility', 'Chemistry'],
      ['Chemical Reactivity', 'Chemistry'], ['Exothermic and Endothermic Changes', 'Chemistry'], ['Forces and Motion', 'Physics'], ['Pressure and Diffusion', 'Physics'], ['Light', 'Physics'],
      ['Magnetism', 'Physics'], ['Renewable and Non-Renewable Energy Resources', 'Physics'], ['Weather and Climate', 'Earth and Space'], ['Planetary Systems', 'Earth and Space']],
    9: [['Photosynthesis and Transport in Plants', 'Biology'], ['Excretion', 'Biology'], ['Variation and Inheritance', 'Biology'], ['The Structure of the Atom and the Periodic Table', 'Chemistry'],
      ['Chemical Bonding and Structure of Materials', 'Chemistry'], ['Displacement Reactions', 'Chemistry'], ['Salts', 'Chemistry'], ['Rate of Reaction', 'Chemistry'], ['Density', 'Physics'],
      ['Transfer of Thermal Energy', 'Physics'], ['Sound', 'Physics'], ['Electrical Circuits', 'Physics'], ['Earth and Climate Change', 'Earth and Space'], ['Astronomy', 'Earth and Space']],
    // 13 = Mathematics Stage 3 (Primary)
    13: [['Numbers to 1000', 'Number'], ['Addition, Subtraction and Money', 'Number'], ['Multiplication and Division', 'Number'], ['3D Shapes', 'Geometry'], ['Measurement, Area and Perimeter', 'Geometry'], ['Fractions of Shapes', 'Number'], ['Statistics: Tally Charts and Frequency Tables', 'Statistics'], ['Time', 'Geometry'], ['More Addition and Subtraction', 'Number'], ['More Multiplication and Division', 'Number'], ['More Fractions', 'Number'], ['Measure', 'Geometry'], ['Time (2)', 'Geometry'], ['Angles and Movement', 'Geometry'], ['Graphs', 'Statistics'], ['Chance', 'Probability'], ['Pattern and Symmetry', 'Geometry']],
    // 14 = Mathematics Stage 4 (Primary)
    14: [['Numbers and the Number System', 'Number'], ['Time and Timetables', 'Geometry'], ['Addition and Subtraction of Whole Numbers', 'Number'], ['Probability', 'Probability'], ['Multiplication, Multiples and Factors', 'Number'], ['2D Shapes', 'Geometry'], ['Fractions', 'Number'], ['Angles', 'Geometry'], ['Comparing, Rounding and Dividing', 'Number'], ['Collecting and Recording Data', 'Statistics'], ['Fractions and Percentages', 'Number'], ['Investigating 3D Shapes and Nets', 'Geometry'], ['Addition and Subtraction', 'Number'], ['Area and Perimeter', 'Geometry'], ['Special Numbers', 'Number'], ['Data Display and Interpretation', 'Statistics'], ['Multiplication and Division', 'Number'], ['Position, Direction and Movement', 'Geometry']],
    // 15 = Mathematics Stage 5 (Primary)
    15: [['The Number System', 'Number'], ['2D Shapes', 'Geometry'], ['Numbers and Sequences', 'Number'], ['Averages', 'Statistics'], ['Addition and Subtraction (1)', 'Number'], ['3D Shapes', 'Geometry'], ['Fractions, Decimals and Percentages', 'Number'], ['Probability', 'Probability'], ['Addition and Subtraction (2)', 'Number'], ['Angles', 'Geometry'], ['Multiplication and Division', 'Number'], ['Data', 'Statistics'], ['Ratio and Proportion', 'Number'], ['Area and Perimeter', 'Geometry'], ['Multiplying and Dividing Fractions and Decimals', 'Number'], ['Time', 'Geometry'], ['Number and the Laws of Arithmetic', 'Number'], ['Position and Direction', 'Geometry']],
    // 16 = Mathematics Stage 6 (Primary)
    16: [['The Number System', 'Number'], ['Numbers and Sequences', 'Number'], ['Averages', 'Statistics'], ['Addition and Subtraction (1)', 'Number'], ['2D Shapes', 'Geometry'], ['Fractions and Percentages', 'Number'], ['Exploring Measures', 'Geometry'], ['Addition and Subtraction (2)', 'Number'], ['Probability', 'Probability'], ['Multiplication and Division (1)', 'Number'], ['3D Shapes', 'Geometry'], ['Ratio and Proportion', 'Number'], ['Angles', 'Geometry'], ['Multiplication and Division (2)', 'Number'], ['Data', 'Statistics'], ['The Laws of Arithmetic', 'Number'], ['Transformations', 'Geometry']],
    // 17 = Mathematics Stage 7
    17: [['Integers', 'Number'], ['Expressions, Formulae and Equations', 'Algebra'], ['Place Value and Rounding', 'Number'], ['Decimals', 'Number'], ['Angles and Constructions', 'Geometry'],
      ['Collecting Data', 'Statistics'], ['Fractions', 'Number'], ['Shapes and Symmetry', 'Geometry'], ['Sequences and Functions', 'Algebra'], ['Percentages', 'Number'],
      ['Graphs', 'Algebra'], ['Ratio and Proportion', 'Number'], ['Probability', 'Probability'], ['Position and Transformation', 'Geometry'], ['Shapes, Area and Volume', 'Geometry'], ['Interpreting and Discussing Results', 'Statistics']],
    // 18 = Mathematics Stage 8
    18: [['Integers', 'Number'], ['Expressions, Formulae and Equations', 'Algebra'], ['Place Value and Rounding', 'Number'], ['Decimals', 'Number'], ['Angles and Constructions', 'Geometry'],
      ['Collecting Data', 'Statistics'], ['Fractions', 'Number'], ['Shapes and Symmetry', 'Geometry'], ['Sequences and Functions', 'Algebra'], ['Percentages', 'Number'],
      ['Graphs', 'Algebra'], ['Ratio and Proportion', 'Number'], ['Probability', 'Probability'], ['Position and Transformation', 'Geometry'], ['Distance, Area and Volume', 'Geometry'], ['Interpreting and Discussing Results', 'Statistics']],
    // 19 = Mathematics Stage 9
    19: [['Number and Calculation', 'Number'], ['Expressions and Formulae', 'Algebra'], ['Decimals, Percentages and Rounding', 'Number'], ['Equations and Inequalities', 'Algebra'], ['Angles', 'Geometry'],
      ['Statistical Investigations', 'Statistics'], ['Shapes and Measurements', 'Geometry'], ['Fractions', 'Number'], ['Sequences and Functions', 'Algebra'], ['Graphs', 'Algebra'],
      ['Ratio and Proportion', 'Number'], ['Probability', 'Probability'], ['Position and Transformation', 'Geometry'], ['Volume, Surface Area and Symmetry', 'Geometry'], ['Interpreting and Discussing Results', 'Statistics']] };
  // 22–29 = ESL Stages 2–9: titles come from the built units themselves
  for (let k = 21; k <= 29; k++) {
    const fs0 = fs.readdirSync(path.join(ROOT, 'content/src')).filter(f => new RegExp(`^stage${k}-unit\\d{2}\\.json$`).test(f)).sort();
    if (fs0.length) T[k] = fs0.map(f => { const u = JSON.parse(fs.readFileSync(path.join(ROOT, 'content/src', f), 'utf8')).unit; return [u.title, u.strand]; });
  }
  for (const [stage, list] of Object.entries(T)) {
    const units = list.map(([t, strand], i) => { const id = `stage${stage}-unit${String(i + 1).padStart(2, '0')}`; const f = path.join(ROOT, 'web/content', id + '.json');
      if (!fs.existsSync(f)) return { n: i + 1, id, t, strand, ready: false };
      const c = JSON.parse(fs.readFileSync(f, 'utf8'));
      // Match core.js: the primary question bank hides More practice in stages 1–5. qs = the questions that count for the next Stage; the number of the optional ones (xq) comes from tools/build_stats.py
      const hideMore = +stage < 20 && stage % 10 >= 1 && stage % 10 <= 5;
      return { n: i + 1, id, t, strand, ready: true, est: c.est || null, sections: c.sections.map(x => ({ id: x.id, t: x.title, r: x.req.length !== 8 ? x.req.length : undefined })), qs: c.sections.reduce((a, x) => a + PL.practiceList(hideMore ? { ...x, more: [] } : x).filter(y => PL.counts(y.q.id)).length, 0) }; });
    const fin = path.join(ROOT, 'web/content', `stage${stage}-final.json`);
    const final = fs.existsSync(fin) ? (({ minutes, max, pass, level, papers }) => ({ id: `stage${stage}-final`, minutes, max, pass, level, papers: Object.keys(papers).length }))(JSON.parse(fs.readFileSync(fin, 'utf8'))) : null;
    const cpf = path.join(ROOT, 'web/content', `stage${stage}-cp.json`);
    const cp = fs.existsSync(cpf) ? (({ minutes, max, meta, unit }) => ({ id: `stage${stage}-cp`, minutes, max, syllabus: unit.syllabus, papers: Object.keys(meta || {}) }))(JSON.parse(fs.readFileSync(cpf, 'utf8'))) : null;
    const est = units.reduce((a, u) => a + (u.est || 0), 0) + (final ? final.minutes * 2 : 0);
    fs.writeFileSync(path.join(ROOT, 'web/content', `stage${stage}.json`), JSON.stringify({ stage: Number(stage), units, final, cp, est }));
  }
}
