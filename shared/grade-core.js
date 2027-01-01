/* Camday — shared grading core (browser + Node). One source of truth for marking.
   Used by: web/qengine.js (practice feedback, demo mode), api/submit-test.js (server-side marking),
   tools/build-content.mjs (strips answer keys from the public content). */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.GradeCore = factory();
})(typeof self !== 'undefined' ? self : this, function () {
  'use strict';   // as the server runs it: a name that is not declared stops here, too, and not only there (STRICT-01)
  const SCOPE_COUNT = { 4: 12, 10: 5, 40: 1.25 };
  function rng(seedStr) { let h = 2166136261; for (const ch of seedStr) { h ^= ch.charCodeAt(0); h = Math.imul(h, 16777619); } return () => { h ^= h << 13; h ^= h >>> 17; h ^= h << 5; return ((h >>> 0) % 100000) / 100000; }; }
  function shuffle(arr, seed) { const r = rng(seed), a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }
  /* The order in which the options stand, on the screen and on paper: letters as in the alphabet, a `fixed` question as it is written, all others mixed, the same way each time (OPT-ORDER-01). */
  function optOrder(q, seed) {
    const ids = q.options.map((_, i) => i), t = i => q.options[i].t;
    return ids.every(i => /^[A-Z]$/.test(t(i))) ? ids.sort((a, b) => (t(a) < t(b) ? -1 : 1)) : q.fixed ? ids : shuffle(ids, seed);
  }
  const TYPE_VI = { steps: 'Show your working', mcq: 'Diagnostic multiple choice', multi: 'Select all that apply', num: 'Calculation', scale: 'Instrument reading', label: 'Label the diagram', order: 'Put in order', match: 'Matching', explain: 'Explain (mark scheme)', grid: 'Classification table', table: 'Data table', graph: 'Plot & read a graph', sim: 'Virtual experiment', short: 'Short answer (typed)', expr: 'Algebra (typed)', cloze: 'Complete the sentences (typed)', say: 'Say the word', repeat: 'Listen and say it', para: 'Paragraph answer' };
  const DIFF = { M: 'Medium', H: 'Hard', VH: 'Very hard' };
  const near = (a, b, tol) => Math.abs(a - b) <= Math.max(tol || 0, 1e-9 * Math.max(1, Math.abs(b)));
  // numbers: plain, decimal comma, fractions (3/4, -1 2/3), standard form (3.2 × 10^5, 3.2e5, 3.2×10⁵), and "x = 4" answers
  const SUP = { '⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-' };
  const WORDS = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty'.split(' ');
  const approx = s => String(s).trim().replace(/^(about|approx(?:imately|\.)?|around|roughly|~|≈)\s*/i, '');   // "about 12" = 12: estimates are asked for
  // number words to 999: "fifteen", "forty-five", "two hundred and forty"; -1 if it is not one ("twelve apples", "five five")
  const wordNum = s => { const w = approx(s).toLowerCase().replace(/[.!]$/, '').replace(/-/g, ' ').replace(/\band\b/g, ' ').split(/\s+/).filter(Boolean); if (!w.length) return -1; let n = 0;
    for (const x of w) { const u = WORDS.indexOf(x), t = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ').indexOf(x);
      if (u >= 0 && u < 20 && n % 10 === 0 && !(n % 100 && u > 9)) n += u; else if (t >= 0 && n % 100 === 0) n += 20 + 10 * t; else if (x === 'hundred' && n > 0 && n < 10) n *= 100; else return -1; }
    return n; };
  /* a number said in words: "two lamps" is 2 lamps, "2 and a half" 2 1/2, "2 thirds" 2/3, "3 hundred" 300 (MARKER-SAID-01). Number words are changed only where there is no digit: "the first one is 5" */
  const PARTS = [[2, 'hal(?:f|ves)'], [3, 'thirds?'], [4, '(?:quarter|fourth)s?'], [5, 'fifths?'], [6, 'sixths?'], [7, 'sevenths?'], [8, 'eighths?'], [9, 'ninths?'], [10, 'tenths?']], BIG = { hundred: 100, thousand: 1000, million: 1e6, dozen: 12 };
  const saidNum = (s, asked = '') => { let t = String(s == null ? '' : s); if (!/\d/.test(t)) t = inDigits(t);
    for (const [d, w] of PARTS) t = t.replace(new RegExp(`(\\d+)\\s+and\\s+(?:an?|one|(\\d+))\\s+${w}\\b`, 'gi'), (m, n, k) => `${n} ${k || 1}/${d}`).replace(new RegExp(`(^|[^\\d./])(\\d+|\\ban?|\\bone)[\\s-]+${w}\\b`, 'gi'), (m, a, n) => `${a}${/\d/.test(n) ? n : 1}/${d}`);
    return t.replace(/^\s*half\b/i, '1/2').replace(/^\s*quarter\s*$/i, '1/4').replace(/(^|[^\d./])(\d+|\ban?)\s+(hundred|thousand|million|dozen)\b/gi, (m, a, n, w) => (asked.toLowerCase().includes(w.toLowerCase()) ? m : a + (Number(n) || 1) * BIG[w.toLowerCase()])); };   // asked: "250 million years" where the unit is "million years"
  const FRAC = { '½': '1/2', '⅓': '1/3', '⅔': '2/3', '¼': '1/4', '¾': '3/4', '⅕': '1/5', '⅖': '2/5', '⅗': '3/5', '⅘': '4/5', '⅙': '1/6', '⅚': '5/6', '⅛': '1/8', '⅜': '3/8', '⅝': '5/8', '⅞': '7/8' };
  const fracs = s => String(s).replace(/[⁄∕]/g, '/').replace(/(\d)?(\s*)([½⅓⅔¼¾⅕⅖⅗⅘⅙⅚⅛⅜⅝⅞])/g, (m, w, gap, f) => (w ? w + ' ' : gap) + FRAC[f]);   // a phone writes ½ as one sign
  const lead0 = s => s.replace(/\.(?=\d)/g, (m, i, all) => (/(^|[^\w.,\s]|[a-z]\s)\s*$/i.test(all.slice(0, i)) ? '0.' : m));   // ".48" is 0.48
  /* "- 1", "minus 1", "negative one": the sign belongs to the number; "5 - 1" stays a calculation (MARKER-MINUS-01) */
  const minus = s => String(s == null ? '' : s).replace(/(^|=|[a-z]\s)\s*(?:minus|negative|[-−–])\s*(?=[$£€¥₹]?\s?\.?\d)/gi, '$1-'), minusWord = s => { const m = /^\s*(?:minus|negative)\s+(\D+)$/i.exec(s); return m && wordNum(m[1]) >= 0 ? -wordNum(m[1]) : null; };
  const parseNum = (s, old) => { if (s == null) return null;   // old: the Check Progress papers keep the reading they were reviewed with
    const wd = wordNum(s); if (wd >= 0) return wd; if (minusWord(s) != null) return minusWord(s);
    let t = approx(fracs(s)).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, m => '^' + m.split('').map(c => SUP[c]).join('')).replace(/[−–]/g, '-').trim().replace(/^[a-z]\s*=\s*/i, '').replace(/^-\s+/, '-').replace(/^(-?)\s*[$£€]\s*/, '$1').replace(/\s*((?:US )?dollars?|cents?)$/i, '').replace(/^(\d+)\s*(st|nd|rd|th)(\s+(term|place|position|one))?$/i, '$1');   // "20th", "3rd term"
    let m = t.match(/^(-?\d+(?:[.,]\d+)?)\s*(?:[×x*]|\\times)\s*10\s*\^\s*\(?\s*(-?\d+)\s*\)?$/i); if (m) return Number(m[1].replace(',', '.')) * Math.pow(10, Number(m[2]));
    m = t.match(/^(-?)(?:(\d+)\s+)?(\d+)\s*\/\s*(\d+)$/); if (m) { const v = (m[2] ? Number(m[2]) : 0) + Number(m[3]) / Number(m[4]); return Number(m[4]) ? (m[1] ? -v : v) : null; }
    if ((old ? /^-?\d{1,3}(,\d{3})+(\.\d+)?$/ : /^-?[1-9]\d{0,2}(,\d{3})+(\.\d+)?$/).test(t)) t = t.replace(/,/g, '');   // 16,000 and 12,345.6 use commas for thousands; 1,25 and 0,625 stay a decimal comma (MARKER-COMMA-01)
    if (!old) { t = t.replace(/^\s*[×x]\s*|\s*[×x]\s*$/gi, ''); if (/[×x]/i.test(t)) return null; }   // "400 ×" is 400, "3×4" is a calculation and not 34 (MARKER-TIMES-01)
    t = t.replace(/[×x,\s]/gi, c => c === ',' ? '.' : ''); if (t === '') return null; const v = Number(t); return isFinite(v) ? v : null; };
  /* algebra: a small, safe expression evaluator used to mark typed expressions by value.
     Supports numbers, single-letter variables, + − × ÷ * / ^ ² ³, brackets, implicit multiplication (2x, 3(x+1), (a+b)(a−b)) and √. */
  function exprFn(src) {
    let s = String(src == null ? '' : src).toLowerCase().replace(/(^|[^\d.\/])(\d+)\s+(\d+)\s*\/\s*(\d+)/g, '$1($2+$3/$4)').replace(/sqrt/g, '√').replace(/[−–]/g, '-').replace(/[×·]/g, '*').replace(/÷\s*(\d+(?:\.\d+)?\s*\/\s*\d+(?:\.\d+)?)/g, '/($1)').replace(/÷/g, '/').replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, m => '^(' + m.split('').map(c => SUP[c]).join('') + ')').replace(/\s+/g, '').replace(/\*\*/g, '^');
    if (!s || /[^0-9a-z.+\-*/^()√]/.test(s)) return null;
    const tk = []; for (let i = 0; i < s.length;) { const c = s[i];
      if (/[0-9.]/.test(c)) { let j = i; while (j < s.length && /[0-9.]/.test(s[j])) j++; tk.push({ n: Number(s.slice(i, j)) }); i = j; }
      else if (/[a-z]/.test(c)) { tk.push({ v: c }); i++; } else { tk.push({ o: c }); i++; } }
    if (tk.some(t => t.n != null && !isFinite(t.n))) return null;
    // implicit multiplication between value-ending and value-starting tokens
    const T = []; tk.forEach((t, i) => { const p = T[T.length - 1]; const pEnd = p && (p.n != null || p.v || p.o === ')'); const tStart = t.n != null || t.v || t.o === '(' || t.o === '√'; if (pEnd && tStart) T.push({ o: '*' }); T.push(t); });
    let k = 0; const peek = () => T[k], eat = o => (T[k] && T[k].o === o ? (k++, true) : false);
    function E() { let f = Tm(); for (;;) { if (eat('+')) { const a = f, b = Tm(); f = x => a(x) + b(x); } else if (eat('-')) { const a = f, b = Tm(); f = x => a(x) - b(x); } else return f; } }
    function Tm() { let f = U(); for (;;) { if (eat('*')) { const a = f, b = U(); f = x => a(x) * b(x); } else if (eat('/')) { const a = f, b = U(); f = x => a(x) / b(x); } else return f; } }
    function U() { if (eat('-')) { const a = U(); return x => -a(x); } if (eat('+')) return U(); return P(); }
    function P() { const b = A(); if (eat('^')) { const e = U(); return x => Math.pow(b(x), e(x)); } return b; }
    function A() { const t = peek(); if (!t) throw 0; k++;
      if (t.n != null) return () => t.n; if (t.v) return x => (t.v in x ? x[t.v] : NaN);
      if (t.o === '(') { const f = E(); if (!eat(')')) throw 0; return f; }
      if (t.o === '√') { const a = A(); return x => Math.sqrt(a(x)); } throw 0; }
    try { const f = E(); if (k !== T.length) return null; return f; } catch (e) { return null; }
  }
  const PTS = [[1.37, -0.62, 2.11], [-2.3, 1.9, 0.47], [0.83, 3.1, -1.4], [2.6, -1.15, 1.72], [-0.71, 0.58, -2.9]];
  function exprSame(a, b, vars) {
    const fa = exprFn(a), fb = exprFn(b); if (!fa || !fb) return false; const vs = Array.from(new Set((vars || 'xyz').toLowerCase().split('')));
    let tried = 0; for (const p of PTS) { const sc = {}; vs.forEach((v, i) => sc[v] = p[i % 3] + i * 0.31); const u = fa(sc), w = fb(sc); if (!isFinite(u) || !isFinite(w)) continue; tried++; if (Math.abs(u - w) > 1e-6 * Math.max(1, Math.abs(w))) return false; }
    return tried >= 3;
  }
  // the subject a question names itself: "Write x¹² in terms of y" (EXPR-SUBJECT-02)
  const askedFor = q => (/(?:^|\s)([a-z](?:\([a-z]\)|[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?) in terms of\b/i.exec(q.prompt || '') || [])[1], bareSubj = s => s.replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹]+/g, m => '^' + [...m].map(c => SUP[c]).join('')).replace(/[\s()]/g, '').toLowerCase();
  const exprClean = (raw, q) => { let t = String(raw || '').trim().replace(/[\s.!]+$/, ''); const l = LEAD.exec(t), vars = (q.vars || 'xyz').toLowerCase(), asked = askedFor(q); if (l) t = t.slice(l[0].length); if (q.lhs) t = t.replace(new RegExp('^\\s*' + q.lhs + '\\s*=\\s*', 'i'), '');
    else { const m = /^([a-z](?:\s?\([a-z]\)|\^\(?\d+\)?|[⁰¹²³⁴⁵⁶⁷⁸⁹]+)?)\s*=\s*(?=\S)/i.exec(t); if (m && (asked ? bareSubj(m[1]) === bareSubj(asked) : /^[a-z](?:\s?\(|$)/i.test(m[1]) && !vars.includes(m[1][0].toLowerCase()))) t = t.slice(m[0].length); }   // "w = 20 − l", "T(n) = 4n": the subject in front is not part of the answer; "l = 20 − l" says something else
    return t.replace(/\s+(mm|cm|km|m|kg|g|ml|l|ha|hectares?|cents?|dollars?|minutes?|hours?|seconds?|degrees?)(\^?[23²³])?$/i, (u, w) => w.length === 1 && vars.includes(w.toLowerCase()) ? u : ''); };   // "2n + 6 kg": a unit after a space is not part of the expression; "20 − l" with l a variable keeps its l
  const LEN = { 'µm': 0.001, 'mm': 1, 'cm': 10 };
  // other unit families a value may be given in (converted to the question's unit unless the question asks for a conversion)
  const CONV = [{ 'µm': 0.001, mm: 1, cm: 10, m: 1000, km: 1e6 }, { mg: 0.001, g: 1, kg: 1000 }, { ml: 1, 'cm³': 1, l: 1000, 'm³': 1e6 }, { s: 1, min: 60, h: 3600 }, { pa: 1, 'n/m²': 1, kpa: 1000, 'kn/m²': 1000 }];
  const UNITW = { kilo: 'kg', kilos: 'kg', cc: 'cm³', yr: 'year', yrs: 'year', o: '°', oc: '°c', celsius: '°c', 'deg c': '°c', mps: 'm/s', um: 'µm', hectare: 'ha', hectares: 'ha', mi: 'mile', 'n m': 'nm', 'newton metres': 'nm', 'newton metre': 'nm', 'newton meters': 'nm', 'n·m': 'nm', tonne: 't', tonnes: 't', ton: 't', tons: 't', 'km per hour': 'km/h', 'kilometres per hour': 'km/h', kmh: 'km/h', kph: 'km/h', 'km/hr': 'km/h', 'm per s': 'm/s', 'metres per second': 'm/s', deg: '°', degree: '°', degrees: '°', litre: 'l', litres: 'l', liter: 'l', liters: 'l', mins: 'min', minute: 'min', minutes: 'min', hr: 'h', hrs: 'h', hour: 'h', hours: 'h', sec: 's', secs: 's', second: 's', seconds: 's', metres: 'm', metre: 'm', meters: 'm', meter: 'm', grams: 'g', gram: 'g', kilograms: 'kg', kilogram: 'kg', milligrams: 'mg', milligram: 'mg',
    centimetres: 'cm', centimetre: 'cm', centimeters: 'cm', centimeter: 'cm', millimetres: 'mm', millimetre: 'mm', millimeters: 'mm', millimeter: 'mm', kilometres: 'km', kilometre: 'km', kilometers: 'km', kilometer: 'km',
    millilitres: 'ml', millilitre: 'ml', milliliters: 'ml', milliliter: 'ml', degrees: '°', degree: '°', 'degrees c': '°c', 'degree c': '°c', 'degrees celsius': '°c', '° c': '°c', 'degrees per minute': '°c/min', 'degrees each minute': '°c/min',
    newton: 'n', newtons: 'n', joule: 'j', joules: 'j', kilojoules: 'kj', watt: 'w', watts: 'w', kilowatts: 'kw', amp: 'a', amps: 'a', ampere: 'a', amperes: 'a', milliamps: 'ma', volt: 'v', volts: 'v', ohm: 'ω', ohms: 'ω', hertz: 'hz', decibels: 'db', pascals: 'pa', percent: '%', 'per cent': '%', bpm: 'beat/min', days: 'day', weeks: 'week', months: 'month', years: 'year', dollar: '$', dollars: '$', euro: '€', euros: '€', pound: 'lb', pounds: 'lb', lbs: 'lb', vertex: 'corner', vertices: 'corner', 'parts per million': 'ppm' };   // spelled-out units (QA-B2-UNITW: "14.3 centimetres", "8.8 degrees" got half)
  const unitKey = s => { const k = String(s || '').trim().replace(/\s+/g, ' ').replace(/ ?\^?2$/, '²').replace(/ ?\^?3$/, '³').toLowerCase(), r = k.match(/^(.+?)(?: ?\/ ?| (?:per|each|every) )(.+)$/), p = k.match(/^(square|sq\.?|cubic) (.+)$/) || k.match(/^(?=.* (squared|cubed)$)(.+) /);
    return UNITW[k] || (r ? unitKey(r[1]) + '/' + unitKey(r[2]) : p ? unitKey(p[2]) + (p[1][0] === 'c' ? '³' : '²') : k.replace(/^([a-z][a-z ]*[a-rt-z])s(?=²?$)/, '$1')); };   // "22 pupil" = "22 pupils", "units²" = "square units"; "cm3" = "cm^3" = "cm³" = "cubic centimetres", "Litres" = "l", "g per cm³" = "g/cm³" (MARKER-PER-01)
  const family = (a, b) => CONV.find(f => a in f && b in f);
  // units a learner may type after a bare number: only the unit asked for, or, when none is asked for, one the question uses (MARKER-BAREUNIT-01)
  const PHYS = new Set('µm mm cm m km mg g kg t ha ml l mm² cm² m² km² mm³ cm³ m³ s min h day week month year n j kj w kw a ma v °c °f °c/min km/h m/s'.split(' '));
  const physKey = s => { const k = unitKey(s); return PHYS.has(k) ? k : null; };
  // nothing is left to choose: the menu has only names of one unit ("min", "minutes"), or the question itself names the unit ("How many litres …?") (UNIT-GIVEN-01)
  const oneUnit = q => new Set((q.units || []).filter(Boolean).map(u => unitKey(u).replace('°c', '°').replace(/^ml$/, 'cm³'))).size < 2;
  const unitGiven = q => oneUnit(q) || promptUnits(String(q.prompt || '')).asked.has(physKey(q.unit)) || String(q.unit).length > 2 && new RegExp(`\\b(?:in|how many(?: [a-z]+){0,2}) ${esc(String(q.unit))}(?![a-z²³/])`, 'i').test(q.prompt || '');
  const UTOK = '((?:square |sq\\.? |cubic )?°?[a-zµ]+(?:\\/[a-z]+| per [a-z]+)?(?:\\^?[23²³])?)(?![a-z])';
  function promptUnits(p) {
    if (/temperature|°\s?C\b/i.test(p)) p = p.replace(/\bdegrees?\b(?: Celsius)?/gi, '°C');   // "By how many degrees does its temperature rise?": 20 °C is right (MARKER-DEGREE-01)
    const take = (re, bare) => { const o = new Set(); for (const m of p.matchAll(re)) { const u = m[1], k = physKey(u); if (k && !(bare && u.length === 1) && (u.length > 1 || !'anjwv'.includes(u))) o.add(k); } return o; };   // "a" is a word; one letter is a unit only after a number or "in"
    const asked = new Set([...take(new RegExp('\\b(?:in|to|into)\\s+(?:the nearest\\s+)?' + UTOK + '(?!\\s*\\d)', 'gi')), ...take(new RegExp('\\bhow many\\s+(?:more |extra |whole |full |fewer )?' + UTOK, 'gi')), ...take(new RegExp('\\(' + UTOK + '\\)\\s*\\?', 'gi'))]);
    const hm = [...p.matchAll(/\bhow many\s+([^?.]*)/gi)].pop();   // "How many fewer bubbles …?" counts things: no unit fits, also when the question gives a length
    const count = !!hm && !asked.size && !hm[1].split(/\s(?:per|each|every|in|of|at|for|from|to|is|are|was|were|can|does?|did|has|have)\b/i)[0].split(/\s+/).slice(0, 4).some(w => /^degrees?\b/i.test(w) || physKey(w.replace(/[^a-zµ°²³]/gi, '')) && w.length > 1) && /^[^?]*\?\s*(?:\([^)]*\))?\s*$/.test(p.slice(hm.index));
    return { asked, count, used: new Set([...asked, ...take(new RegExp('\\d\\s*' + UTOK, 'gi')), ...take(new RegExp('\\(' + UTOK + '\\)', 'gi')), ...take(new RegExp('(?:^|[^a-z°])' + UTOK, 'gi'), true)]) };
  }
  // the units that the worked solution itself writes behind the answer: "= 43 cm", "90°", "85 beats per minute" (OWN-UNIT-01)
  const ownUnits = (q, v) => new Set([...String(q.reason || '').replace(/−/g, '-').matchAll(/(^|[^\d.,/-])(-?\d+(?:[ ,]\d{3})*(?:\.\d+)?) ?(°\s?C|[°%]|[a-zµ]+[²³]?(?:\/[a-z]+[²³]?)?)((?: [a-z]+[²³]?){0,2})(?![\w²³/])/gi)]
    .filter(m => near(Number(m[2].replace(/[ ,]/g, '')), v, 1e-9) && !/^has$/i.test(m[3]) && !(/^a$/i.test(m[3]) && m[4])).flatMap(m => [m[3], ...m[4].split(' ').slice(1).map((w, i, W) => `${m[3]} ${W.slice(0, i + 1).join(' ')}`)].map(unitKey))), ownUnit = (q, v, u) => ownUnits(q, v).has(unitKey(u));
  /* °C the way learners type it: "20 C", "20 ºC", "20 ℃", "20oC", "20 degrees C" (many keyboards have no ° key). Only where the question is about °C: "20 c" can be cents (MARKER-CELSIUS-01) */
  const aboutC = q => q.unit === '°C' || (/°\s*C\b|\bcelsius\b|\btemperatures?\b/i.test(q.prompt || '') && !/kelvin|\bangles?\b/i.test(q.prompt || ''));
  const signs = s => lead0(fracs(s)).replace(/℃/g, '°C').replace(/[º˚ᵒ]/g, '°').replace(/°\s+(?=C\b)/g, '°').replace(/\u2126/g, 'Ω').replace(/μ/g, 'µ').replace(/(^|[^\d.,\/ ] ?)(\d+) ?(?:and|&) ?(?=\d+ ?\/ ?\d)/gi, '$1$2 ');   // keyboards have more than one sign for the degree, the ohm and the micro (OHM); ½ and .48 (SHORT-NUMBER-01); "2 and 1/2", but not "1/8 and 5/8" (MIXED-AND-01)
  const degC = s => signs(s).replace(/(\d)\s*o\s*C(?![a-z])/i, '$1 °C').replace(/(\d)\s*(?:°|deg(?:ree)?s?\.?)?\s*(?:c|celsius|celcius|centigrade)(?![a-z])/i, '$1 °C');
  /* a rate typed another way: "km per year" = "km/year", "grams per hour" = "g/h", "20 degrees a minute" where the question asks how many degrees each minute (MARKER-RATE-01) */
  const rateKey = (s, C) => { const m = String(s || '').trim().toLowerCase().replace(/\s+/g, ' ').match(/^(.+?)(?:\s*\/\s*| (?:per|an?|each|every) )(.+)$/); if (!m) return null; const a = unitKey(m[1]), b = unitKey(m[2]).replace(/([a-z]{2}[^s])s$/, '$1'); return (C && a === '°' ? '°c' : a) + '/' + b; };
  const ratesAsked = q => { const p = String(q.prompt || ''), C = aboutC(q), o = new Set(); if (q.unit !== '×') o.add(rateKey(q.unit, C));
    for (const m of p.matchAll(/(?:\(|\bin )((?:°\s?)?[$a-zµ]+[²³]?(?:\/| per )[a-z]+[²³]?(?: [a-z]+)?)(?=[)?.,\s])/gi)) o.add(rateKey(m[1], C));
    for (const m of p.matchAll(/\bhow many (?:more |fewer )?(°\s?C|[a-z]+)\b[^?.]*?\b(per|an?|each|every) ([a-z]+)/gi)) o.add(rateKey(`${m[1]} per ${m[3]}`, C)); o.delete(null); return o; };
  // decimal places / significant figures a typed number shows ("3.50" → 2 dp, 3 sf)
  const dpOf = s => { const m = String(s).match(/\.(\d+)/); return m ? m[1].length : 0; };
  const TEN = /\s*(?:[×x*·]|\\times)\s*10\s*(?:\^|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]).*$|e\s*[-+−]?\d+\s*$/i;   // the power of ten of a number in standard form: its digits are no significant figures
  const sfOf = s => { const d = String(s).replace(TEN, '').replace(/^[^\d]*/, '').replace(/[^\d.]/g, ''); const t = d.includes('.') ? d.replace('.', '').replace(/^0+/, '') : d.replace(/^0+/, '').replace(/0+$/, ''); return t.length; };
  const NUMW = { one: 1, two: 2, three: 3, four: 4, five: 5 };
  // the accuracy a number question asks for: q.dp / q.sf, else the prompt ("to 2 decimal places", "3 s.f.", "nearest whole number")
  function accuracy(q) {
    if (q.dp != null || q.sf != null) return { dp: q.dp, sf: q.sf };
    // only an instruction for the answer counts ("Give … to 2 d.p.", "… (3 d.p.)?" at the end), not a description of a given number ("5.6 to 1 d.p. Lower bound?")
    const p = String(q.prompt || ''), N = '(\\d|one|two|three|four|five)\\s*', DP = '(?:decimal places?|d\\.\\s?p\\.?|dp\\b)', SF = '(?:significant figures?|sig\\.? figs?|s\\.\\s?f\\.?|sf\\b)';
    const find = u => p.match(new RegExp('\\b(?:give|round|write|correct|answer)\\b(?:[^.?]|\\.(?=\\d))*?\\b' + N + u, 'i')) || p.match(new RegExp('\\([a-z]+,\\s*' + N + u + '\\)\\s*\\??\\s*$', 'i'));   // "(decimal, 3 d.p.)?"
    let m = find(DP); if (m) return { dp: NUMW[m[1].toLowerCase()] || Number(m[1]) };
    m = find(SF); if (m) return { sf: NUMW[m[1].toLowerCase()] || Number(m[1]) };
    if (/\b(?:give|round|write|correct|answer)\b[^.?]*nearest (whole number|integer)/i.test(p)) return { dp: 0 }; return {};
  }
  // the form a number answer must be typed in: q.form, else the prompt ("as a fraction in its simplest form", "as a decimal", "as an ordinary number", "Give your answer in standard form")
  const numForm = q => q.form || (/\bordinary number\b/i.test(q.prompt) ? 'ordinary' : /\bgive (?:your|the) answer in standard form\b/i.test(q.prompt) ? 'standard' : /\bfraction or (?:a )?decimal|decimal or (?:a )?fraction|\bor (?:as )?an? decimal\b/i.test(q.prompt) ? '' : /simplest form|lowest terms/i.test(q.prompt) ? 'simplest' : /\b(?:as|give|in) an? decimal\b|\(decimal\b/i.test(q.prompt) ? 'decimal' : /\bas an? (?:\w+ )?fraction\b(?! of)/i.test(q.prompt) ? 'fraction' : '');
  /* algebra form: top-level terms of a typed expression ("3x + 6" → 2, "3(x + 2)" → 1) */
  const signsOf = s => (s.match(/[a-z0-9).²³][+-]/gi) || []).length;   // + and − between terms, at any depth
  const termsOf = s => { let d = 0, n = 1, prev = ''; for (const c of s) { if (c === '(') d++; else if (c === ')') d--; else if ((c === '+' || c === '-') && d === 0 && prev && !/[*/^(+\-]/.test(prev)) n++; prev = c; } return n; };
  // the form an algebra answer must take: q.form ('expanded' | 'factorised' | 'simplified' | 'any'), else the command word in the prompt.
  // q.must / q.mustNot (patterns on the typed answer) still apply on top.
  const exprForms = q => { if (q.form) return [q.form]; const p = String(q.prompt || ''), f = [];
    const fac = /\bfactori[sz]/i.test(p), exp = /\b(expand|multiply out|remove the brackets|without brackets)/i.test(p);
    if (fac && !exp) f.push('factorised'); if (exp && !fac && !(q.must || q.mustNot)) f.push('expanded'); if (/\bsimplif|like terms/i.test(p)) f.push('simplified'); return f; };
  // factorised fully: no bracket of 2+ terms whose terms still share a number (2(3x+6)) or a letter (2(x²+x))
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  const fullyOk = c => [...c.matchAll(/\(([^()]*)\)/g)].every(([, b]) => { const ts = b.replace(/^\+/, '').replace(/([^*/^(+\-])[+-]/g, '$1\u0001').split('\u0001').filter(Boolean); if (ts.length < 2) return true;
    let g = 0, L = null; for (const t of ts) { const m = t.replace(/^[+-]/, '').match(/^(\d+)?(.*)$/); g = gcd(g, m[1] ? +m[1] : 1); const ls = new Set(m[2].replace(/[^a-z]/g, '')); L = L ? new Set([...L].filter(x => ls.has(x))) : ls; }
    return g === 1 && L.size === 0; });
  // one term with every letter once and one number: 15n^3, not 5n^4*3n^-1 (a question typed back unchanged is not simplified, OWN-EXPRESSION-01)
  const oneTerm = c => { const e = c.replace(/^\((.*)\)$/, '$1').replace(/\^\(?[-+]?\d+\)?|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, ''), L = e.match(/[a-z]/g) || []; return !/[()√/÷]|.[-+]/.test(e) && new Set(L).size === L.length && (e.match(/\d+(?:\.\d+)?/g) || []).length < 2; };
  function formOk(q, compact) {
    const model = String(q.show || q.expr).toLowerCase().replace(/[−–]/g, '-').replace(/\s+/g, '');
    return exprForms(q).every(f => f === 'expanded' ? !/[()]/.test(compact)
      : f === 'factorised' ? /\(/.test(compact) && termsOf(compact) === 1 && fullyOk(compact)
      : f === 'simplified' ? (q.qn != null || !oneTerm(model) || oneTerm(compact)) && (/[()]/.test(model) || ((!/[()]/.test(compact) || termsOf(compact) === 1) && (!/[/÷]\s*[(a-z]/.test(compact) || /\//.test(model)) && signsOf(compact) <= signsOf(model))) : true);   // 2(a + b) is simplified, a + b + a + b is not
  }
  /* answers with several unknowns ("x = 3, y = 5"): any order, or a point "(3, 5)" for x and y */
  function pairsOf(s) { const t = String(s == null ? '' : s).replace(/[−–]/g, '-').trim(), m = [...t.matchAll(/([a-z])\s*=\s*(-?[\d.]+(?:\s*\/\s*\d+)?)/gi)];
    if (m.length >= 2 && t.replace(/([a-z])\s*=\s*(-?[\d.]+(?:\s*\/\s*\d+)?)/gi, '').replace(/[,;&\s]|\band\b/gi, '') === '') { const o = {}; for (const x of m) { const k = x[1].toLowerCase(); if (k in o) return null; o[k] = parseNum(x[2]); } return o; }
    const p = t.match(/^\(\s*(-?[\d./]+)\s*[,;]\s*(-?[\d./]+)\s*\)$/); return p ? { x: parseNum(p[1]), y: parseNum(p[2]), pt: true } : null; }
  const FORMW = /fraction|decimal|percent|simplest|lowest terms|standard form|decimal place|d\.p\.|significant|s\.f\.|nearest|round/i;
  const NUMONLY = /^\s*(?:[a-z]\s*=\s*)?-?(?:\d[\d.]*|\.\d+)(?:\s*\/\s*\d+)?\s*$/i;   // no commas: "21,28" may be a list of two numbers
  // short answers on Practice and unit tests (Check Progress papers, which carry qn, keep their reviewed markers):
  // the same unknowns in any order, and the same number as a fraction or decimal unless the question asks for a form
  function shortEq(q, txt) {
    if (q.qn != null) return false; const t = pairsOf(txt);
    return (q.accept || []).some(a => { a = String(a); if (a[0] === '/' && a.lastIndexOf('/') > 0) return false;
      const w = pairsOf(a); if (w && t && !w.pt) { const ks = Object.keys(w); return (t.pt ? ks.join('') === 'xy' : Object.keys(t).length === ks.length) && ks.every(k => t[k] != null && near(t[k], w[k], 1e-9)); }
      if (w && w.pt && t && !t.pt) return Object.keys(t).sort().join('') === 'xy' && near(t.x, w.x, 1e-9) && near(t.y, w.y, 1e-9);   // a point "(3, 9)" also takes "x = 3, y = 9"
      if (FORMW.test(q.prompt) || !NUMONLY.test(a) || !NUMONLY.test(txt) || /^\s*0\d/.test(a) && !/^\s*0\d/.test(txt)) return false;
      const la = (a.match(/^\s*([a-z])\s*=/i) || [])[1], lt = (String(txt).match(/^\s*([a-z])\s*=/i) || [])[1];   // "x = 4" names a line: "y = 4" or a bare 4 is not it
      if (la && lt && la.toLowerCase() !== lt.toLowerCase()) return false; if (la && !lt && /\blines?\b|equation of/i.test(q.prompt || '')) return false;
      const u = parseNum(a), v = parseNum(txt); return u != null && v != null && near(v, u, 1e-9); });
  }
  // ESL: "Will you swim today, Dad?", "Tom, why did you run home?": the name of the person one speaks to is not part of the answer (a name out of the question; three words or more are left)
  const noName = (q, t) => { const cut = (m, n) => q.prompt.includes(n) ? '' : m, u = t.trim().replace(/^([A-Z][a-z]+), (?=\S)/, cut).replace(/, ?([A-Z][a-z]+)(?=[?.!]*$)/, cut); return u.split(/\s+/).length > 2 ? u : t; };
  /* English Progress Check papers (ids "esl6-a-p1-q5b"): the question is about the text, not about the form of the answer (MARKER-ENG-01).
     mend: a word with a small spelling slip is read as the key word it stands for ("her leg was brocken"), not in strict questions; q.near lists real words
     that are one slip away from a key word ("taking" is not "talking"; tools/pc_words.mjs writes it at the import).
     within: the answer may stand in a short sentence ("It showed 3.50.", "the word is tiny"); a list of several answers or a "not" does not count. */
  const eng = q => /^(?:esl\d|cp\d-esl)/.test(q.id || ''), other = (q, w) => (q.near || []).includes(w);
  const keyWords = q => [...new Set([q.type === 'para' ? '' : q.model, ...(q.accept || []), ...(q.blanks || []).flat(), ...(q.rubric || []).flatMap(p => p.kw || [])].join(' ').replace(/\\[a-z]/gi, ' ').toLowerCase().match(/[a-z]{5,}/g) || [])];
  function mend(q, txt) {
    if (!eng(q) || q.strict) return String(txt);
    const W = keyWords(q);
    return String(txt).replace(/[a-z]{4,}/gi, w => { const t = w.toLowerCase(); return W.includes(t) || other(q, t) ? w : W.find(k => lev(t, k) <= (k.length > 8 ? 2 : 1) && !otherIdea(t, k)) || w; });
  }
  /* Mathematics and Science: one letter wrong in a word that decides (five letters or more, the first and the last one right) is a slip of the pen, "evaporrates". OTHERS: words of the courses that are one letter away from such a word: "planet" is no slip for "plant" (DECIDING-SLIP-01)
     shortcut: the words of the courses as they were on 31 December 2026; gather them again after many new questions */
  const OTHERS = new Set('accent acted activation active activist addiction addition additive adopt adopted advantadge after agent agility aids aking algal alike alive alkal alley allows alloys ally along alter aluminium aluminum amnion among anchient anger angle animal ankle ankles anomal anther anyone appeals applied arent arguement arrivers arter ation ative atomos attached attacked auction avril aware aways back backed backs bake baked baker bakers bakes balls band bands bangs bank banks bans barely barked barking barks barley barns bars based bases basis bass bats batter battered batteries battle beach bead beads beak beaker beakers beaks beamed beams bean beans bearing bears beating beats beaver beavers became become beds beech began begin begun behavior behind beige being bells belts bend bends better biased biger bigest biking bills bing bins birds bites bitter black bladder blade blame blames blank blanks blaze bled bleed bleeding blend blind blink block blogs blouses blow blown blueberr blurs blush boarders boast boasted boasts boating boats boiling bolts bond bonding bonds bones booked books boom booths boots boring borrow bother bought boulder bounds bowing bowl bowling bowls bows boxers boxes brace brake brakes braking brand brands brave braver bread breads breaked breakers bred breed brides bridge bridges bring brisk broad broke broom brother brown bulls bunch bungee buns burger buried burned burns burnt burps burrow burrs burst buses bush bushes butter buttery cages called caller calls calmed calms calories camp camps cancer candies caption cards cared carefuly cares cargo carryed cars cart carton carts carve carved carves carving case cases cash cast castle casts caution caves celled cellos cells center centers centimeters centre centred centres centur certain chairs champion chance chances chang change changed changes chapt charg charge charged chargers charges charging charity charmed chars charter chase chat chats chatter chatting chatty cheat check checks cheek cheeks cheered cheese chefs chest chews chick chicks child chin chins chips choir choose chord chore chores chorus chose chung circel clack clap clapp claps clause clauses claws cleaned cleaner cleaning cleans cleared clearer clever click clicks clime clips close closer closes cloud clover cloze clubs cluck clump clumps clumsy coal coarse coasts coat coats cock cocks coders codes coding coiled coils coins cold colored coloring colors colour cols combs comes comet comets compet compete competes complete completed completes completing composite composition compress comput computer concert conclution conds cones confess connect connection contact contacts content contest contests context contract contracts contrast contrasting convect convection convents converge converging converse conversion convert converted converter cooked cooker cooking cooks cooled cooler cooling cools coord copes coping cord cords cores cost costing couch counter countr course court courts cover crack crash crate crater crates creased creat crept cress crest crick cried cries crisis crooked crops cross crowed crowned crows crumbl crumbled crumpl crumple crush crushes crust ctable cubed cubes cure cured cures curled curling curls currant curry curtain curve curved curves cushion cyclos daily dairy daisy dancer dashes daughter dawn death deaths decade decades decay decayed decide decides decomposers decomposes defeat defects defend defended defends define defined defining deflect deflects delay delayed dens depend depth depths derive desert dessert detect detects detention diameter diary died dies dimes ding dips discus disks displayed dive dived diver divers dives diving division does doing dong dont doses dove doves down draft drags drain drank draught drawn draws dress dried drier dries drink dripped dripping drips drive driver drivers drives drone drones drooping droops drop dropp drops drought droughts drove drown drowsy drugs drunk dryer drying dying eager eaking ears easter eater eaters eclipse eights election ement emission enter entered entire entries entry ethnic evens events exert exerts exit expansion expect expects expert explore explosion expose exposed extend extension extensive faced faces factorise factorised factorising facts fades faeces fail failing fails fairs fake falled falling falls false fame fares farmed farmer farming farms farther farthest father fathers fats fatter favorite favour feather feeding feeds feeling feels feely feets fertilises fever fiber fibre fibres fiction files filings filler filling fills filmed filming films filter finder finnish fins fire fired fires firmer fist fists fitter fives fixes flak flake flakes flame flames flaps flare flash flat flats flesh flied flies fling flips floods floor floors flops flour flours flute flying folds fond food foods foots force forced forceps forces forcing fore forget forgot forks formed former forming forms forth fouls four fourth fourty frame frames freezers fried friend fries frost froth frying fuels fund funnie funnier further furthest fuzzy gain gains gamers games gases gates gauge gauze geese genres genus gide giggle gills ging girls giude glass glazed glide globe glove glowed glowing glows goals gongs grabs grains grams gran granite granny grants grape grapes grass grasses grazing greater greet grin groan ground growing grows guests guide gulls haemoglobin hale halls hallway halving handed hangers hangs hard hares harms harness harps harvest hated hates hats haunted have haveing having head headed header heading heads healed healers healing heals heared hearing hears hearted hearts heat heats heavyer heavyest helps hemoglobin herd herds heroes heroine hers hires hisself hives holds holes homes hoods hoops hopes horse horses hose hoter hotest house houses humps hums hunger hungry hunter hurted hurting hurts huts hypotheses identity iland improper independant inert infect infected infectious infects infer injected inland insect insects insert intended intention inter internal invent invented invert inverted invest invested irrigation irritat island ites jingl jingle joined joins jointed joints jolly juggle juggling juicier keeper kids kill kills kilometers kilos kings knives laces lacks lambs lamps lanes laps laser lasers last lasted lasting lasts lately later latter launch lawyer lawyers layer leader leading leads leaflets leafs leaked leaking leaks lean leaned leaning leans leant leaped leapt learns leaving lefts lending lends lens letters levelled levels lever levers licks lied lies lifted lifting lifts liger liked likes liking limes lined liner lines lining linked linking links listed listing lists liter liters litter lived lively liver lives livid living loading loads loafs loaves locked locking locks logger longer longs looked looking looks loops loose loosed looser lose loser losers losses loved lovely lover loves loving loyal lucy lumps lunch lying magnetised maked makeing maker makers makes males mama mansion manure march marched marches marker markers marking mars masks masses master masters match mates maths mats mature mayor meal meals means meas meat medal medals meeting meets melting melts ment mental metals meteors meter meters metre metres micrometre micrometres miles milks mills minded minds mined miners mines mining ministry mins minus mislead misleading misread misreading misses mist misuse misused mixed mixes mixing modal modals modes moles monkey monst month months moods moose mosses most moth moths mouth mouths multiplied multiplier multipliers multiplies mutter myths naked naturel naughty nearby nearly neater neatly needed neigbour neighbur nests nets neuron neurons never newer news nicely nieghbour ninh nodes noisier nose noses nothing number obes officers older order organise organised organiser organises organising organization organs others otter otters outlier ovens overcame overheard ower oxigen pace paces pacient packed packets packing packs padding paddle pages pain paint painter painting paints pairs palace palaces paler pane panels panes pant pants paper paras paris parity parked parks particle particles parts party passed passenger passes patch patent path patiant pats patted paused pays peace pears peas pedal pedals peeks petal photons phrase phrases phyto picked picks pics pies piles pills pilot pilots pinch pints pipes pitch pitches pivot pivoted place placed places plan plane planes planet planets planned planner planning plans plant planted plants plaster plate plates played player plenty plot plots pocket pods point pointed points poisson poles police polls polys pond poorer pores ports posted poster potion pots potted potters pottery pounds powder powders power powers practise prais prayed prayers precious premise present presents press prevent previous price pride prim prime primes prince princess principle print printed printer printing prints prison prize prizes probe probes process producers produces products profession programmers project projects proper properly property proportion protected protest prove provid pulled pulley pulse pulses punch pups purity purr purse purses putted quack quadrants quantifying quieter quill quilt quit quote races racing racket radio radios rafting rained raining raises raising rally rangers ratio reached reaching reacted reacting reads receivers recomend record recorder recover reds reeds rees refers refugee refugees refuse refused register relaxed relaxes relied rely remainder remains remind reminder remote remover renting reorder repel repels repl replay replies repulsion resolution resort responded response rest rested resting rests retained reuse revers revise revolution reward reword reworded rices rickets ride rider riders rides riding ringed ringing rinse rinsed rinses ripen ripped rise rises rising risks river rivers roads roars robots rods roles roofs rooms root roses rotated rotating rots rotted rotting rover rulers rungs runing rushed rushing rusted rusting rustling sack sacks sacred safely safety sail sails salary sale sales salon salts sample sand saver savers saves sayed saying says scale scaled scales scaling scanner scans scare scared scares scars scarves scary scatter scattering scatters scene scenes scent scooter score scored scores scoring scrap scraps scream screams seabed sealed seals search seas seat seated seats seed seeds seems seen seep seeping seeps sees seine self sell selled selling sells selves send sends senior seniors sense senses sensing sent sepals series serves settling sewing shade shaded shades shak shake shakers shakes shaking shaky shale shall shallow shame shanked shape shaped shapes share shared shares shark sharks sharper shatter shatters shaved shavings sheds sheep sheet sheets shell shelled shells shelter shift shifts shinier shipped shipping ships shirt shirts shiver shock shoes shone shook shoot shopp shopper shopping shops shore shores short shorts shot shots shout shouts showed shower showing shows shrank shriek shrine shrines shrink shrunk shut shuts shutter shutting shyness sick side sided sides sighs sight silly silver simile simple sincere sing singed singer singing sings sinker sites siting sits sitting sive sixes sized sizes skate skates skill skilled skills skins skipped skipping skips skirt skirts slack slash slate sleep sleeper sleeps sleet slept slice slices slid slide slides slight sling slipped slipping slips slit sloping sloths slots slowed slower slowing slows small smart smell smelled smelling smells smoother smother snack snake snakes snapped snaps snare snares sneaked sneakers sniff snore snored snores snowed snowing snows snuck soaked society sock socks soil sold solder soldier sole soled soles sonar soon sooner soot sore sort sorts sown space spade spain span spanner spans spare spares spark spatter speak speaks sped speed speeds spell spelled spelling spells spelt spend spending spends spices spider spies spil spill spilt spinal spine spines spinner spins spire spit spits spitting splint split splits splitting spoils spoilt spoke spokes spools spore spores sport sports spot spots spotted spotting spotty spout sprang spring sprint sprung spurt spurts stable stack stacking stacks staff stage stages stain stains stairs stalk stall stalls stamp stand stank star stare stared stares staring stars started starter starts starved starving state stated states station stationery statue statues status stayed stays steal stealing steals steam steamy steep steeply stem stems step stepp stepped stepping steps sterling stick stiff still stilts sting stings stink stinking stinks stir stirs stitched stock stole stone stones stoped stopping stops store stored stores storing stork storks storms stove stoves strain strand strands strange stranger strangest strap straps straws stream stress strike strikes string stringed strings strip stripe striped stripes stripped strips strok stroke strokes strong struck struct stuck stuff stung stunt style suck suffer suits summary sung super supper surer surfer surfers survey swallow swamps swans swap swapped swapping swaps sways sweat sweep sweeps sweet sweets swell swells swept swerved swiftly swiming swing swings swung symbolise symbolises syringe syringes tablets tagged tailed tails tale tales talkers talking taller tapes tapped tapping taps tast tasted tastier tasting taxes teams tears teas teasing tech teenth teeth tend tenth tents termites terms terns tested tester testes testing tests texted texting texts thank thanks theat theme theory there these thick things think thinkers thinks thir thirsty thoroughly those though threat three threes threw throat throne through throw thrust tick tides tidier tidily tied ties tiger tigers tightness tiled tiles tiling tilts timed timers times ting tins tipped tired tiring titled titles tits toaster toasting tokens tone topic topped torch torches touch tough toward towers trace track tracking tracks trade trading tradition training trains traits trams trans transfers transmission traveled travelled travels trays treat tree trees trials trick tricked tried tries trips trired trough truck trucks trunk trust tubing tuck tues tuned tunes tuning turning twigs twins tying types tyres uncharged undoes unit unlucky unpaired untidy uses vague valley value values valve valves vanish vapor variation varnish victory violent violet violin vital volley volunter voters waist waited waiter waiting waits wakes waking walks walled wanes waning wanted wanting wants wards warming warms warned warning warns washed washer washers washes washing wasted wastes wasting water watts waves waving waxing weaker wearer weaver weeds weekend weekly weighs weighted weights wells were whale whales whenever wherever while white whiter whites whole wholes whose wigs wills winding winds wings winked winking winks winned winner winners winning wins winter wipes wired wires wisely wiser wished wishes witch with women wonder wonders woods word wording words wore worked worker working works world worlds worms worse would wound woven wring writ write writen writers writing wrote yogurt zoos'.split(' ')), TAILS = /^(?:e?s|e?d|ing|e?r|e|ion|y|ly)?$/;
  function penned(q, txt) {
    const W = keyWords(q), known = new Set([q.prompt, q.ctx].join(' ').toLowerCase().match(/[a-z]{4,}/g) || []);
    return String(txt).replace(/[a-z]{4,}/gi, w => { const t = w.toLowerCase(); if (OTHERS.has(t) || known.has(t) || W.some(k => t.startsWith(k) || k.startsWith(t))) return w;
      for (const k of W) if (k[0] === t[0]) for (const n of [k.length, k.length - 1, k.length + 1]) { const p = t.slice(0, n), end = t.slice(n); if (p.length === n && p[n - 1] === k[k.length - 1] && TAILS.test(end) && !OTHERS.has(p) && lev(p, k) === 1 && !otherIdea(p, k, PRE2, ALIKE2)) return k + end; }
      return w; });
  }
  // "his or her own ship", "two or three roofs": one answer, not two (MARKER-OR-02)
  const one = t => String(t).replace(/\b(s?he|him|his|hers?) or (?:s?he|him|his|hers?)\b/gi, '$1').replace(/\b(?:\d+|one|two|three|four|five|six|seven|eight|nine) or (?:\d+|two|three|four|five|six|seven|eight|nine|ten)\b/gi, 'a few');
  function within(q, txt) {
    const L = eng(q) && /^\W*(?:(?:i think|it|that|this|is|s|the|my|answer|letter|picture|gap|number|\d+)\W+)*([a-z])\W*$/i.exec(txt); if (L && (q.accept || []).includes(L[1].toUpperCase())) return true;   // "It is D", "picture D" (LETTER-SAID-01)
    txt = one(txt); const t = ' ' + normText(txt) + ' '; if (!eng(q) || t.split(' ').length > 14 || /[,;&/]| (?:or|and|not) |n't /.test(t + txt)) return false;
    return (q.accept || []).some(a => a[0] !== '/' && normText(a).length > 2 && t.includes(' ' + normText(a) + ' '));
  }
  /* explain / para rubrics: q.syn lists words that mean the same ([["subtract", "take away", "minus"], ...]); a rubric keyword
     that contains one of them also matches the others, so a point written from one model wording accepts other wording. */
  const esc = s => s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
  const kwRes = (q, k) => { const out = [k]; for (const g of q.syn || []) for (const w of g) { const re = new RegExp('\\b' + esc(w) + '\\b', 'i'); if (re.test(k)) out.push(k.replace(ms(q) ? new RegExp(re.source + '(\\?)?', 'i') : re, (m, opt) => '(?:' + g.map(esc).join('|') + (opt === '?' ? '|' + esc(w.slice(0, -1)) : '') + ')')); } return out; };   // "pairs?" → (?:even|pairs|pair): the "?" belongs to the s, or the whole word became optional and "not" alone scored (MARKER-SYN-OPT-01)
  // a pattern that begins with "[^\n;]*" finds from the start of a line what it finds from any place in it: tried only there, a long line takes milliseconds and no seconds. Not where the first group has a choice or may be left out (LONG-LINE-01)
  const fromLine = k => { const m = /^((?:\(\?:)*)\[\^((?:\\.|[^\]\\])+)\]\*/.exec(k); if (!m) return k; let first = m[1].length / 3, d = first, set = false;
    for (let i = m[1].length; i < k.length; i++) { const c = k[i]; if (c === '\\') i++; else if (set) set = c !== ']'; else if (c === '[') set = true; else if (c === '(') d++; else if (c === '|' && d === first) return k; else if (c === ')' && --d < first) { first--; if (/^(?:[?*]|\{0)/.test(k.slice(i + 1))) return k; } }
    return `(?:^|[${m[2]}])${k}`; };
  const kwHit = (q, k, txts) => kwRes(q, k).some(s => { const re = toRe(fromLine(s), 'i'); return txts.some(t => re.test(t)); });

  /* explanations are marked by key words. Three rules keep a word from scoring when the sentence takes it back; no AI (MARKER-DENY-01).
     unsure: what a learner says about not knowing is no answer. denied: "I don't think the pitch gets higher", "won't vibrate faster", "do not need enough energy".
     A point (or the word itself) that is about something NOT happening is left alone, and so is a contrast ("ice does not melt faster when it is cold"). */
  const UNSURE = /\b(?:but |and )?I(?: am|['’]?m)(?: still)? not (?:very |really |quite |completely )?sure\b(?:(?! but\b)[^.!?;,])*|\b(?:but |and )?I (?:do not|don['’]?t|did not|didn['’]?t) (?:know|understand)\b(?! that)(?:(?! but\b)[^.!?;,])*|\bI (?:think I )?need (?:more |some )?(?:time|help)\b[^.!?;]*|\bI (?:would like|['’]d like|want|need) to check (?:the|my) answers?\b[^.!?;]*/gi;
  /* … nor is a sentence that only talks: "Everyone knows that", "Please help me", "I have no idea" (TALK-01). "It is an opinion" answers a question about facts and opinions, "You can see through it" one about glass */
  const TALK = new RegExp(`\\b(?:(?:everyone|everybody|we all|I) (?:just )?knows? (?:it|that|this)|(?:I|we|you) can (?:easily |clearly )?see (?:it|that|this) (?:in|on|from) (?:the|my) (?:picture|graph|table|diagram|photo|drawing|text)|(?:it|that|this)(?: is|.s) (?:(?:very |so )?easy (?:to see|for me)|a fact|common knowledge|my (?:answer|opinion)|(?:always |just )?(?:like that|how it is|the way it is))|(?:please )?help me|please|thank you|thanks|good question|(?:my|our) teacher (?:told|taught|said) (?:me|us|it|so|that|this)(?: (?:it|so|that|this))?|(?:I|we) (?:learned|learnt|did|read|found|heard) (?:it|this|that)(?: (?:in|at|on|from|with|yesterday)(?: (?:my|our|the|a))?(?: (?!because|and|but|so)\\w+)?)*|I(?: have|.ve)(?: got)? no (?:idea|clue)|I(?: am|.m) (?:very |quite )?sure(?: (?:about|of) (?:it|this|that))?|I hope (?:it|this|that)(?: is|.s) (?:right|correct)|it (?:just )?makes sense)(?=\\s*(?:$|[.,;!?)]|(?:and|but|so|because)\\b))`, 'gi');
  const quiet = (q, s) => String(s || '').replace(UNSURE, ' ').replace(TALK, m => (/fact|opinion|sure/i.test(m) && /\b(?:facts?|opinions?|sure|certain)/i.test(q.prompt) ? m : ' '));
  /* what stands round the thought and is no part of it goes out before the patterns are asked: "I think", "I guess so", "in my opinion", "I don't know", "I'm not sure" hold key words of their own ("thin*", "not … know") and hide a
     "no" at the start (I-THINK). What stands behind them counts: "I don't know which box to tick" and "I'm not sure because it was done once" say something and stay, and so does "not sure" where the question asks how sure one can be.
     The verdict "no" gets its comma: "No because both are the same" denies nothing (LEADING-NO); "No change", "No two are alike" stay */
  const ENDS = '(?=\\s*(?:$|[.!?)]|[,;:](?!\\s*(?:bec|so\\b|since|as\\b))|(?:but|and|sorry)\\b))', aside = (...l) => new RegExp(`\\s*(?:${l.join('|')})(?:\\s*[.!?]+\\s*$|\\s*)`, 'gi');
  const THINK = aside(`\\bI (?:thin[gk](?! (?:of|about (?:my|his|her|it|them|the|this|that|how|what|you|him))\\b)|guess|believe|suppose)\\b(?: so\\b${ENDS}| that(?= (?!(?:is|isn|was|wasn|are|were|will|won|would|can|could|does|did|has|had|means?|makes?)\\b)))?,?`, '\\bin my opinion\\b,?', '\\bidk\\b', `(?:\\bI |^\\s*)(?:do not|don.?t)(?: really)? know\\b${ENDS}`);
  const NOTSURE = aside(`(?:\\bI(?: a|.)?m (?:still )?|^\\s*)not (?:\\w+ )?sure\\b${ENDS}`), VERDICT = /(^|[.!?]\s)(\s*no)\s+(?=(?:bec\w*|as(?! \w+ as\b)|since|he|she|it|its|they|the|this|that|these|those|there|both|i|we|you|his|her|their|not|is|are|if|when)\b)/gi;
  const told = (q, s) => { const cut = (t, re) => t.replace(re, (m, i) => (i ? ' ' : '')), t = cut(s, THINK); return (/\b(?:sure|certain)/i.test(q.prompt) ? t : cut(t, NOTSURE)).replace(VERDICT, '$1$2, '); };
  const NEG = /\b(?:not|no|never|without|cannot|nor|neither|none)\b|n['’]?t\b/i;
  // "faster", "water": the word in the answer must end there, "discovered" is no comparing word (MARKER-DENY-ER-01); "never pour water into acid" is advice, not a denial
  const MORE = /^\W*(?:\w+er|more|less|increas\w*|decreas\w*|rises?|rising)\b/i, ADVICE = /^\s*(?:so |and |but )?never\s+(?:\w+\s+){1,2}$/i;
  function denied(t, i, m, p) {
    if (NEG.test(m) || NEG.test(p.pt || '')) return false;
    const c = t.slice(0, i).split(/[.!?;:]|,|\b(?:because|since|as|so|but|while|although|and)\b/i).pop();
    if (/\bI (?:do not|don['’]?t|cannot|can['’]?t) (?:think|believe)\b|\b(?:it is|it['’]?s|that is) (?:not true|not correct|wrong|false|incorrect)(?: to (?:say|think))? that\b/i.test(c)) return true;
    if (/\b(?:do|does|did)(?: not|n['’]?t) (?:(?:need|have to)(?: to)?(?: have| be| get)?|matter (?:how|what|which|whether|if|that|about))\s+(?:\w+\s+)?$/i.test(c)) return true;   // "10 kg does not matter compared to its mass" takes nothing back
    return MORE.test(m) && MORE.test(t.slice(i)) && !ADVICE.test(c) && !/\b(?:only|if|when|unless|other|cold\w*|cool\w*)\b/i.test(c + ' ' + t.slice(i + m.length).split(/[.!?;,]/)[0])
      && /(?:\b(?:do|does|did|will|would|is|are|was|were|has|have|had|can|could)(?: not|n['’]?t)|\bwon['’]?t|\bnever)\s+(?:\w+\s+){0,2}$/i.test(c);
  }
  /* p: a point of Practice and films (denied); papers have none. "isn't", "doesnt", "can't" are also read as "is not", "does not", "cannot", because many patterns know one of the two (NT-TYPED).
     What a pattern refuses at its head it refuses with n't, too */
  const kwSaid = (q, k, txts, p) => kwRes(q, k).some(s => { const re = toRe(s, 'gi'), on = t => { for (const m of t.matchAll(re)) if (!p || !denied(t, m.index, m[0], p)) return true; return false; };
    return txts.some(t => { const u = notOut(t); if (u === t) return on(t);
      return on(u) || on(t) && toRe(refusals(s), 'i').test(u); }); });
  /* the question said again is no answer to it: every sentence stands word for word in the question (behind "because", "I think", "yes"). A choice out of the question ("a or b") is an answer, and so are a sum and four words or fewer (ECHO-01).
     Said in another order or form it is no answer either (again, ECHO-02), nor with some words left out, nor with the text above it (thinned); a decision without a reason is one point at most (repeats, ECHO-03) */
  const stripped = t => String(t || '').replace(/\W*\b(?:and )?(?:that is (?:the reason )?why|so it is)(?: it is(?: like that)?)?\W*$/i, '').replace(/^\W*(?:(?:yes|no|so|and|because|i think|it is|this is|that is why|the reason is|that)\b[^\w(−-]*)+/i, '');   // without "I think", "because", "…, that is why"
  const parted = t => String(t || '').split(/[!?;:\n]|\.(?!\d)|\b(?:because|so)\b/i).map(s => lower(stripped(s))).filter(s => s.trim()), letters = S => S.join(' ').match(/[a-z]{2,}/g) || [];
  const lower = t => ' ' + (String(t || '').toLowerCase().replace(/[‘’]/g, "'").replace(/(^|[^a-z\d])'|'(?![a-z\d])/g, '$1 ').replace(/[−–]/g, '-').match(/[a-z\d']+(?:\.\d+)?|[^\s\w.,!?;:"“”'()]/g) || []).join(' ') + ' ';
  const option = (q, s) => !s.includes(' or ') && [' or' + s, s + 'or '].some(x => lower(q.prompt).includes(x));   // one side of "a or b"
  const echoes = (q, t) => { const Q = lower(q.prompt), S = parted(t), at = S.map(s => Q.indexOf(s)), chosen = S.some(s => option(q, s));
    if (lower(t) === Q || bag(t) === bag(q.prompt) || row(t) === row(q.prompt) || thinned(q, t) || !chosen && (S.length && (letters(S).length > 4 || marks(stripped(t)).length > 5 && ` ${marks(q.prompt).join(' ')} `.includes(` ${marks(stripped(t)).join(' ')} `) && !lines(q.prompt).some(s => sense(s).some(w => NAMES.test(w)))) && at.every(i => i >= 0) || S.length && S.every(s => /\S \S/.test(s) && /[a-z]{2}|\S \S+ \S+ \S/.test(s) && tasks(q).some(p => p.includes(s))))) return true; if (chosen) return false;
    const P = lines(q.prompt), T = above(q).map(lines), L = lines(t).filter(s => sense(s).length), task = p => asks(p) || YESNO.test(p) || TASK.test(p) || p === P[P.length - 1];
    const same = (p, s) => alike(q, p, s), text = L.filter(s => T.flat().some(p => same(p, s)));
    // every sentence is one of the question's, or of the text above it: with the sentence that asks, or most of the text
    if (L.length && L.every(s => text.includes(s) || P.some(p => same(p, s))) && (P.some(p => task(p) && L.some(s => same(p, s))) || L.length - text.length > 1 || T.some(T => T.length && text.filter(s => T.some(p => same(p, s))).length >= Math.max(Math.min(2, T.length), 0.6 * T.length)))) return true;
    const mine = L.filter(s => !P.some(p => same(p, s) || !/\d/.test(s) && !YESNO.test(p) && sense(p).every(w => !NAMES.test(w) || sense(s).includes(w)) && (asks(p) || p === P[P.length - 1]) && sense(s).every(w => sense(p).includes(w))));
    const own = mine.join('. ') || t; return again(q, own, letters(parted(own)).filter(w => !/^(?:the|an)$/.test(w)).length < 5, mine.length < L.length); };   // own: behind sentences of the question the learner's begin
  /* again: whole sentences of the question, or pieces of the sentence that asks, in any order. Compared are the words that carry a meaning, without their endings. What the learner adds is the answer: a word, a number, another sum, a choice,
     a decision ("she is right"), or what the model answer says with words of the question. short: a few words or a sum, where only the thing asked about is looked for */
  const ASKS = 'why|how|what|which|who|whose|whether', YESNO = /^\W*(?:and )?(?:is|are|was|were|do|does|did|can|could|will|would|should|has|have|must)\b/i, NAMES = /^(?:or|which|who|whose|whether)$/, HALVES = `,(?!\\s*[\\d(])|\\b(?=(?:because|so|but|when|if|while|although|that|where|${ASKS}|and (?:${ASKS}|say|explain|give|describe|write|link|name|use))\\b)`;
  const FILLER = new Set('and so but if when while then than what why how where since also just very really well like think believe guess say says said mean means answer reason explain about me am us everyone everybody'.split(' '));
  const root = w => w.replace(/^([a-z]{2,}?)(?:ies|ied|ing|es|ed|s|d|e|y){1,3}$/, '$1').replace(/([b-df-hj-np-tv-z])\1$/, '$1');   // "carries", "carried", "carry"; "stopped", "stop"
  const memo = (f, seen = new Map()) => t => { if (!seen.has(t)) { if (seen.size > 999) seen.clear(); seen.set(t, f(t)); } return seen.get(t); };   // the same few sentences are read again and again; nobody changes the lists
  const inSum = (w, i, W) => /[\da-z]/.test(w) || /[=+\-×÷*/<>≤≥≠≈±√∛%°^()·]/.test(w) && ([W[i - 1], W[i + 1]].some(x => /^(?:\d|[b-hj-z][²³⁰¹⁴-⁹]*$)/.test(x || '')) || !!(i && W[i + 1]) && /[=+×÷<>≤≥≠]/.test(w));   // a bullet, an arrow, a bar, or a dash between two words is no sign of a sum
  const above = q => [[q.lead, q.ctx].join('\n'), q.tab || ''];   // what stands above the question: the text, the table
  const marks = memo(t => (` ${inDigits(notOut(String(t || '')).replace(/\bcannot\b/gi, 'can not'))}`.replace(/\b(?!(?:[Bb]ecause|[Ss]o|[Yy]es|[Nn]o|think|that|is)\b)([A-Za-z]+) A\b/g, '$1 a#').toLowerCase().replace(/ a(?= (?:is|are|was|were|has|will|can|and|or|because)\b|[\s.,!?]*$)/g, ' a#').replace(/[‘’]/g, "'").replace(/[−–]/g, '-').replace(/'s\b/g, '').replace(/(^|[^a-z])'|'(?![a-z])/g, '$1 ').match(/a#|[a-z']+[²³⁰¹⁴-⁹]*|\d+[²³⁰¹⁴-⁹]*|[^\s\w.,!?;:"“”'$£€]/g) || []).filter(inSum)), tokens = memo(t => marks(t).filter(w => !/[()]/.test(w)));   // a#: "taxi A", a name
  const slight = w => [w, w.length > 4 ? w.replace(/s$/, '') : w].some(x => SMALL.has(x) || FILLER.has(x)), sense = memo(t => tokens(t).filter(w => !slight(w) && !(/ing$/.test(w) && [root(w), root(w) + 'e'].some(x => SMALL.has(x)))).map(w => (NAMES.test(w) ? w : root(w)))), row = memo(t => ` ${sense(t).join(' ')} `), plainRow = t => ` ${tokens(t).join(' ')} `, stems = t => ` ${tokens(t).map(root).join(' ')} `, plainWords = t => tokens(t).filter(w => !FILLER.has(w)).map(w => w.replace('#', '')), bag = t => plainWords(t).sort().join(' ');
  const lines = t => String(t || '').split(/[!?;\n]|:(?!\s*\d)|\.(?!\d)/).filter(s => /\w/.test(s)), pieces = s => s.split(new RegExp(HALVES, 'i')), sums = T => T.map((w, i) => T.slice(i, i + 3)).filter(g => g.length === 3 && g.every(w => /^(?:\d+|[^a-z]|[b-hj-z])$/.test(w))).map(g => ` ${g.join(' ')} `).filter(g => /[=+\-×÷*/<>≤≥:^%°]|\( \S+ \S+|\d+ \d+ \)/.test(g));
  const asks = s => new RegExp(`\\b(?:${ASKS})\\b`, 'i').test(s), equations = t => lines(t).flatMap(s => s.split(/,\s|\b[a-z]{2,}\b/i)).map(s => marks(s).join(' ')).filter(s => /[=<>≤≥]/.test(s) && s.split(' ').length > 3);
  // the same sentence, small words aside; "x = 3 is the solution" is not "Is x = 3 the solution?"
  const alike = (q, p, s) => { const [x, y] = [p, s].map(z => marks(z).join().replace(/#/g, '')), [a, b] = [p, s].map(z => row(z).replace(' a#', '')); return x === y || a === b && !/^(?:said|not)$/.test(states(q, s)); };
  // a sum that does not stand in the question
  const newSum = (q, t) => [marks, tokens].some(f => sums(f(t)).some(s => (f === tokens || /[()]/.test(s)) && !` ${f(q.prompt).join(' ')} `.includes(s)));
  // words of the question put together as the model answer has them, and the question does not
  const modelled = (q, t) => { const at = (X, s) => X.flatMap(lines).some(m => row(m).includes(s)); return lines(t).flatMap(s => [s, ...pieces(s)]).map(row).some(s => s.split(' ').length > 3 && at([q.model, ...q.rubric.map(p => p.pt)], s) && !at([q.prompt], s)); };
  // most of the question in its own order, some words left out, or all of it in any order; with the text above it, too. A "not" left out of a short one says something else
  function thinned(q, t) {
    const A = sense(t), Q = sense(q.prompt), texts = above(q), nots = x => (String(x || '').match(/\b(?:not|no|never|cannot)\b|n['’]t\b/gi) || []).length;
    // the answer runs through these words, one text after the other, and has most of W
    const runs = (W, ...order) => { let i = 0, had = 0; for (const X of order) for (const w of X) if (w === A[i]) { i++; if (X === W) had++; } return i === A.length && had >= 0.6 * W.length; };
    if (texts.map(sense).some(T => T.length > 7 && A.every(w => T.includes(w)) && T.filter(w => A.includes(w)).length >= 0.9 * T.length) && !newSum(q, t)) return true;   // all of the text or the table, retold with small words
    if (A.length < 3 || !A.some(w => /[a-z]{3}/.test(w)) || A.length < 10 && nots(q.prompt) !== nots(t) || Q.some((w, i) => w === 'or' && A.includes(Q[i - 1]) !== A.includes(Q[i + 1])) || modelled(q, t)) return false;   // one side of an "or" is a choice
    return runs(Q, Q) || Q.length > 7 && A.length <= Q.length && !newSum(q, t) && A.every(w => Q.includes(w)) && Q.filter(w => A.includes(w)).length >= 0.9 * Q.length || texts.some(x => { const T = sense(x); return lines(x).length > 1 && (runs(T, T, Q) || runs(T, Q, T)); });
  }
  const TELLS = /^\W*(?:explain|show|describe|evaluate|give|write|use|using|plan|suggest|predict|state|say|find|compare|identify|decide|design|make|choose|draw|work|calculate|name|link|justify|discuss|tell)\b/i, TASK = new RegExp(`\\b(?:why|how|explain|show|describe)\\b|${TELLS.source}`, 'i'), tasks = q => lines(q.prompt).filter(s => TASK.test(s) && !YESNO.test(s) && !sense(s).some(w => NAMES.test(w))).map(lower);   // the lines that say what to do or explain
  const AUX = 'is|are|was|were|do|does|did|can|could|will|would|should|has|have|had|must', either = (q, t) => sense(q.prompt).some((w, i, W) => w === 'or' && i && row(t).includes(` ${W.slice(i - 1, i + 2).join(' ')} `));   // "more or less" said again is no choice
  // the yes/no questions of a prompt, without the rest of their sentence: "After paying in $40, is it positive?"
  const yesno = q => [...String(q.prompt || '').matchAll(new RegExp(`(?:^|[.!?;:,\\n"”’)]\\s*)((?:${AUX})\\b(?:[^.?\\n]|\\.\\d)*)(?=\\?)`, 'gi'))].map(m => m[1]);
  const the = w => !/^(?:an?|the)$/.test(w), WORK = /^(?:explain|show|describe|give|write|answers?|reasons?|reasoning|your|why|how)$/;
  // the verb of the yes/no question stands in a sentence behind its subject: not alone, not first, not behind the words that set the task ("Explain. Is")
  const inside = (C, t) => lines(t).map(l => tokens(l).filter(the)).some(L => L.some((w, i) => i && (w === C[0] || /n't$|^cannot$|^(?:is|are|was|were|can|will)$/.test(w)) && (C.includes(L[i - 1]) || !WORK.test(L[i - 1]))));
  // every word of the question and no other one is a statement only where that verb has moved behind the subject: "A cube is a prism. Explain your answer." (ECHO-05)
  const moved = (q, t) => yesno(q).some(c => { const words = x => plainWords(x).filter(the), [aux, ...C] = words(c); return lines(t).map(words).some(L => L.some((w, i) => w === aux && C.some((x, j) => j && i >= j && L.slice(i - j, i).concat(L.slice(i + 1)).join(' ').startsWith(C.join(' '))))); });
  // only words of the question, or of its sentence that asks: nearly all of them in an order that nobody can read, or in its own order with the task still in it ("Explain why 4 = 8")
  const mixed = (q, t) => [q.prompt, ...lines(q.prompt).filter(s => asks(s) || YESNO.test(s))].some(p => { const Q = tokens(p), T = tokens(t), rest = Q.slice(); let runs = 1, at = -1;
    if (T.length < 0.5 * Q.length || !T.every(w => { const i = rest.indexOf(w); if (i >= 0) rest.splice(i, 1); return i >= 0; })) return false;
    for (const w of T) { const i = Q.indexOf(w, at + 1); if (i < 0) runs++; at = i < 0 ? Q.indexOf(w) : i; } 
    return runs > Math.max(3, T.length / 4) && T.length >= 0.8 * Q.length || runs < 2 && T.some(w => /^(?:explain|describe|evaluate|compare|justify|discuss|suggest|design|advanced)$/.test(w)); });
  // said: the yes/no question as a statement ("4 hundreds is the same as 40 tens"); echo: all its words and no verb
  function states(q, t) {
    const T = tokens(stripped(t)).filter(the), no = T.some(w => /^(?:not|never|cannot|.*n't)$/.test(w)), A = [...new Set(sense(t))].filter(w => !/^(?:not|never|cannot|.*n't)$/.test(w) && (w !== 'a#' || marks(q.prompt).includes(w))); if (!A.length) return '';
    for (const c of yesno(q)) { const C = tokens(c).filter(the), W = [...new Set(sense(c))], aux = C[0]; if (!A.every(w => W.includes(w))) continue;
      if (/^is (?:it|this|that) /.test(C.join(' ')) && !either(q, t) && T.filter(w => !/^(?:not|.*n't)$/.test(w)).join(' ').replace(/^(?:it|this|that) (?:is )?/, '') === C.slice(2).join(' ')) return no ? 'not' : 'said';   // "It is always true", "always true" answer "Is this always true?" (DECISION-IT-01)
      if (` ${T.join(' ')} `.includes(` ${C.slice(0, C.findIndex((w, i) => i && !slight(w)) + 1).join(' ')} `) || either(q, t)) return 'echo'; if (/^do|^did/.test(aux) && (!T.includes(aux) || inside(C, stripped(t))) || inside(C, stripped(t)) || T.some(w => /^[a-z]{3,}$/.test(w) && !C.includes(w) && C.some(x => root(x) === root(w)))) return no ? 'not' : 'said'; if (A.length > 1 && A.length >= 0.9 * W.length) return 'echo'; }
    return '';
  }
  /* 'echo': nothing but the question. 'said': nothing but a decision on it, with or without the question around it: one point at most, the reason is missing (ECHO-03) */
  // the whole task copied with other numbers in it. "Write the correct sum …" may ask for just that (ECHO-04)
  const shape = s => tokens(s.replace(/\d+(?:\.\d+)?/g, ' 0 ')).join(' '), renumbered = (q, t) => { const L = lines(t), P = lines(q.prompt); return /\d/.test(t) && L.some(s => (asks(s) || YESNO.test(s) || TASK.test(s)) && !/\b(?:write|complete|correct)\b/i.test(s)) && L.every(s => P.some(p => shape(p) === shape(s))); };
  // the question typed without the points of its decimals ("075 kg") is still the question (ECHO-04)
  const undot = t => String(t || '').replace(/(\d)\.(?=\d)/g, '$1'), pointless = (q, t) => ([...above(q), q.prompt].join(' ').match(/\d+\.\d+/g) || []).some(n => new RegExp(`(?:^|[^\\d.])${undot(n)}(?![\\d.]*\\d)`).test(t));
  /* what a page prints round a question is compared with nothing: "3b)", "(2 marks)", a date; nor is a number at the edge, or a sentence with one, that neither the question nor the mark scheme knows and that earns no point (FRAME-01) */
  const FRAME = /^[^\S\n]*[-–—−*+>•·→][^\S\n]+|^[^\S\n]*(?:(?:question|q)\.? ?)?\d{1,2} ?[a-z]?[.):\]]+(?=\s)|[([] ?\d{1,2} ?(?:marks?|points?)? ?[)\]]\s*$|\b\d{1,4}([./-])\d{1,2}\1\d{2,4}\b/gim;
  const earns = (q, t) => q.rubric.map(p => !!p.nums && numsOk(p.nums, t) || (p.kw || []).some(k => kwHit(q, k, [t]))).join();
  // signs in words: "is greater than", "4 times 25"; "test it three times" multiplies nothing
  const SPOKEN = [['(?:is|are) (?:greater|more|bigger|larger|higher) than', '>'], ['(?:is|are) (?:less|smaller|lower) than', '<'], ['equals|(?:is|are) equal to', '='], ...[['times|multiplied by', '×'], ['divided by', '÷'], ['plus', '+'], ['minus', '−']].map(([w, x]) => [`(?:${w})(?= ?[-−(]?\\d| \\(?[b-hj-z]\\b)`, x])].map(([w, x]) => [new RegExp(` ?\\b(?:${w})(?![a-z])`, 'gi'), ' ' + x]);
  const inSigns = t => SPOKEN.reduce((s, [re, x]) => s.replace(re, x), inDigits(String(t || ''))).replace(/(\d) ?per ?cent\b/gi, '$1%').replace(/(\d) ?degrees?\b(?: celsius)?/gi, '$1°');
  const read = (q, t, f) => copied({ ...q, prompt: f(q.prompt), lead: f(q.lead), ctx: f(q.ctx), tab: f(q.tab) }, f(t));   // question and answer in another notation
  // the question as the page shows it: without the label of its level, with its table (SHOWN-TEXT-01)
  const shown = q => ({ ...q, prompt: String(q.prompt || '').replace(/^\* Advanced\.\s*/, ''), tab: q.data ? [q.data.head || [], ...(q.data.rows || [])].map(r => r.join(' ')).join('\n') : '' });
  function repeats(Q, r) {
    const q = shown(Q), has = new Set([...above(q), q.prompt, q.model, ...q.rubric.map(p => p.pt)].flatMap(sense)), far = l => !sense(l).some(w => has.has(w)), same = (a, b) => earns(q, a) === earns(q, b);
    const u = String(r || '').slice(0, 4000), t = u.replace(FRAME, (m, date) => (!date && /\d\d/.test(m) && !(far(m) && same(u.replace(m, ' '), u)) ? m : ' ')), s = lines(t).filter(l => !/\d/.test(l) || !far(l)).join('. ').replace(/^\W*\d+(?= )| \d+\W*$/g, n => (far(n) ? ' ' : n));
    const W = [...new Set([...above(q), q.prompt].join(' ').toLowerCase().match(/[a-z]{4,}/g) || [])], pen = t.replace(/\b[a-z]{4,}\b(?!['’])/gi, w => { const x = w.toLowerCase(); return has.has(root(x)) || W.includes(x) ? w : W.find(k => Math.abs(k.length - x.length) < 3 && lev(x, k) <= (k.length > 8 ? 2 : 1)) || w; });   // a misspelt word of the question is that word
    const signs = x => inSigns(x).replace(/(\d) (?=\d(?!\d))/g, '$1'), as = copied(q, t); if (as) return as;   // the points are asked for only where what is left is a copy: a pattern can be slow (LONG-TEXT-01)
    const cut = copied(q, s); if (cut && same(s, t)) return cut;
    return (pointless(q, t) ? read(q, t, undot) : '') || ((signs(t) !== t || signs(q.prompt) !== q.prompt) && read(q, t, signs) === 'echo' || pen !== t && copied(q, pen) === 'echo' ? 'echo' : '');
  }
  /* what is typed without the task that was copied into it: the lines that say what to do or ask go, each one once, and with them what stands beside them in the task, too; a title or a sentence that the task gives to the text stays (TASK-TEXT-01)
     a short answer is what stands beside the words of the question; a sentence that the question wants back is an answer (BESIDE-01) */
  function untask(Q, t) {
    const q = shown(Q), short = q.type === 'short', wanted = new Set(short ? [...(q.accept || []), q.model].map(a => normText(String(a || ''))) : []), key = p => wanted.has(normText(p)); if (!t.trim() || key(t)) return t;
    const own = lines(q.prompt), P = lines([q.lead, q.ctx, q.prompt].filter(Boolean).join('\n')), plain = s => s.replace(FRAME, ''), word = s => lower(s) + (/\d/.test(s) ? s.replace(/[^()]/g, '') : ''), W = P.map(p => word(plain(p))), top = P.length - own.length, order = P.some(p => TELLS.test(p)), beside = (at, j, k) => [at[j - 1], at[j + 1]].some(a => a && (a.includes(k - 1) || a.includes(k + 1)));
    const L = t.replace(q.prompt.trim(), '$&\n').split(/((?:[!?;\n]|:(?!\s*\d)|\.(?!\d))+)/), I = L.map((s, i) => i).filter(i => i % 2 < 1 && /\w/.test(L[i])), all = f => P.map((p, k) => k).filter(f), at = I.map(i => { const s = plain(L[i]), w = word(s), same = all(k => W[k] === w); return short || same.length || !sense(s).length ? same : all(k => alike(q, P[k], s)); });
    const full = own.every((p, k) => at.some(a => a.includes(top + k))), says = k => (short ? k >= top && !key(P[k]) && (full || !/^\W*["“‘']/.test(P[k]) && (q.prompt.includes(P[k] + '?') || TELLS.test(P[k]))) : order ? TELLS.test(P[k]) : TASK.test(P[k]) || asks(P[k])), gone = new Set(), C = [];
    for (const f of [beside, (at, j, k) => says(k)]) at.forEach((a, j) => { const k = C[I[j]] ? -1 : a.find(k => !gone.has(k) && (full || !key(P[k])) && f(at, j, k)); if (k >= 0) { gone.add(k); C[I[j]] = true; } });
    return [...gone].some(says) ? L.map((s, i) => (C[i -= i % 2] || !sense(L[i]).length && C[i - 2] && C[i + 2] ? '' : s)).join('').trim().replace(/^(?:[\s>"“”'’)\]]*\n)+|(?:\n[\s>"“”'’)\]]*)+$/g, '') : t;
  }
  // a text of the learner's own has words that the task does not have, more than one in five
  const freshWords = (q, t) => { const T = new Set(sense([...above(q), q.prompt].join('. '))), W = sense(t); return W.filter(w => !T.has(w)).length > 0.2 * W.length; };
  // nothing but sentences of the task, or a piece of it word for word; notes made into sentences are a text (TASK-PIECE-01)
  const piece = (q, t) => { const T = [q.lead, q.ctx, q.prompt].filter(Boolean).join('\n'), P = lines(T); return sense(t).length > 3 && lower(T).includes(lower(t)) || lines(t).every(s => P.some(p => alike(q, p, s))); };
  function copied(q, r) {
    const t = String(r || '').slice(0, 4000).replace(/^((?:\W*(?:yes|no|so|because|i think|it is)\b)*\W*)(\w[\s\S]{7,}?)(?:\W+(?:because|so|and|that is why)\W+\2)+\W*$/i, '$1$2'), y = /^\W*(yes|no)\b[\s.,:;!–-]*/i.exec(t) || /[\s.,:;!?]+(?:(?:so|because)\s+)?(yes|no)\W*$/i.exec(t), rest = y ? t.replace(y[0], ' ') : t;   // in front, or behind the question
    if (!/\w/.test(rest)) return '';
    if (bag(t) === bag(q.prompt) && !moved(q, t) || mixed(q, t) || renumbered(q, t)) return 'echo';
    const own = lines(rest).filter(s => !lines(q.prompt).some(p => alike(q, p, s))).join('. '), as = states(q, own || rest) || (echoes(q, rest) ? 'echo' : own && own.length < rest.trim().length - 9 && parted(own).every(s => option(q, s)) ? 'said' : '');   // or the question and one of its choices behind it
    return y && as && as !== { yes: 'said', no: 'not' }[y[1].toLowerCase()] ? y[1].toLowerCase() : as;   // "No, it is" says no
  }
  function again(q, t, short, behind) {
    const A = new Set(sense(t)), said = plainRow(t), P = lines(q.prompt), named = s => sense(s).some(w => NAMES.test(w)), choice = P.some((s, i) => (asks(s) || YESNO.test(s) || i === P.length - 1) && named(s));
    const text = new Set(sense([...above(q), q.prompt].join('. '))); if (!A.size) return false;
    const right = [q.model, ...q.rubric.map(p => p.pt)], key = new Set([...right, ...q.rubric.flatMap(p => p.kw || []).map(k => k.replace(/\\[a-z]/gi, ' '))].flatMap(sense));
    if (short && !choice && !P.some(s => YESNO.test(s)) && equations(t).length && equations(t).every(s => equations(q.prompt).includes(s)) && lines(t).every(s => ` ${plainWords(q.prompt).join(' ')} `.includes(` ${plainWords(s).join(' ')} `))) return true;
    const known = w => key.has(w) || w.length > 3 && [...key].some(k => k.length > 3 && (w.startsWith(k) || k.startsWith(w)));   // "quieter", "quiet"
    const back = new Set([q.prompt, ...P.flatMap(s => (asks(s) ? [s, ...pieces(s).filter(p => /^\W*(?:why|how)\b/i.test(p) || !named(s) && sense(p).length > 1)] : !short || YESNO.test(s) || s === P[P.length - 1] || (!choice || named(s)) && said.includes(plainRow(s)) ? [s] : []))].flatMap(s => { const w = [...new Set(sense(s))], m = w.filter(x => !NAMES.test(x));
      const c = m.filter(x => /^[a-z]/.test(x)), n = c.length > 2 ? c : m;   // of four words or more one may be missing or misspelt, figures aside (SAME-WORDS-01)
      return n.filter(x => A.has(x)).length < (n.length > 3 ? Math.min(0.8 * n.length, n.length - 1) : 0.8 * n.length) || !either(q, t) && (w.some(x => NAMES.test(x) && !A.has(x) && (/^(?:or|whether)$/.test(x) || [...A].some(y => text.has(y) && !w.includes(y)))) || YESNO.test(s) && !said.includes(` ${tokens(s).filter(x => x !== 'and').slice(0, 2).join(' ')} `)) ? [] : m; }));
    const added = [...A].filter(w => !back.has(w) && !NAMES.test(w)), odd = added.filter(w => /^[a-z]/.test(w) && !text.has(w) && !known(w) && !/^(?:not|never|without|cannot|.*n't)$/.test(w));   // odd: neither the question nor the mark scheme knows the word
    const says = [...said.matchAll(/ (?:is|are|was|were)(?: not)?(?: an?| the)? (\S+)(?= )/g)].some(m => (/\d/.test(m[1]) || P.some(s => YESNO.test(s) && sense(s).includes(root(m[1])))) && !stems(q.prompt).includes(stems(m[0])))   // "the answer is 7", "she is right"
      || newSum(q, t) || modelled(q, t);
    return !says && added.length <= odd.length && (behind || added.length < A.size);
  }
  /* "write 5 numbers with …": the numbers are checked, not the words (MARKER-LIST-01). A list: { n, max, mode, median, mean, distinct }. Pairs: { pair: '+' | '-' | '×', v, count, digits, not, exchange, squares } */
  function numsOk(c, text) {
    const T = String(text).replace(/[−–]/g, '-').replace(/(\d+)\s*(?:²|\^\s*2)/g, (m, a) => String(a * a));
    if (!c.pair) { const N = '-?\\d+(?:\\.\\d+)?';
      return (T.match(new RegExp(`${N}(?:(?:\\s*[,;&]\\s*(?:and\\s+)?|\\s+and\\s+|\\s+)${N})+`, 'gi')) || []).some(run => { const x = run.match(/-?\d+(?:\.\d+)?/g).map(Number).sort((a, b) => a - b); if (x.length !== c.n) return false;
        const cnt = v => x.filter(y => y === v).length, h = x.length / 2, med = x.length % 2 ? x[Math.floor(h)] : (x[h - 1] + x[h]) / 2, set = [...new Set(x)];
        return (c.max == null || x[x.length - 1] === c.max) && (c.mode == null || set.every(v => v === c.mode || cnt(v) < cnt(c.mode))) && (c.median == null || near(med, c.median, 1e-9)) && (c.mean == null || near(x.reduce((a, b) => a + b, 0) / x.length, c.mean, 1e-9)) && (!c.distinct || set.length === x.length); }); }
    const sq = n => Number.isInteger(Math.sqrt(n)), got = new Set(), sep = { '+': '\\+|and|&|,', '-': '-|and|&|,', '×': '×|x|\\*|times|by' }[c.pair];
    for (const m of T.matchAll(new RegExp(`(?:^|[^\\d.])(\\d+)\\s*(?:${sep})\\s*(\\d+)(?![\\d.]\\d)`, 'gi'))) { const a = +m[1], b = +m[2], hi = Math.max(a, b), lo = Math.min(a, b);
      if (c.v != null && (c.pair === '+' ? a + b : c.pair === '-' ? hi - lo : a * b) !== c.v) continue;
      if (c.digits && [a, b].some(n => String(n).length !== c.digits) || c.not && [a, b].some(n => n % c.not === 0) || c.squares && !(a && b && sq(a) && sq(b) && sq(a + b))) continue;
      if (c.exchange && ![...String(lo)].reverse().some((d, i) => +d > +[...String(hi)].reverse()[i])) continue;
      got.add(a + '|' + b); }
    return got.size >= (c.count || 1);
  }

  // writing is also read with its short forms written out: "It's in the north" meets a point that looks for "is … in", "must've" one that looks for "must have"
  const longForms = s => s.replace(/[‘’]/g, "'").replace(/\b(it|he|she|that|there|here|what|who|where)'s\b/gi, '$1 is').replace(/\bI'm\b/gi, 'I am').replace(/'re\b/gi, ' are').replace(/'ve\b/gi, ' have').replace(/'ll\b/gi, ' will');
  /* typed answers: case, spaces, punctuation and a leading "the/a/an" are ignored; a small spelling slip is accepted
     (1 letter in words of 5+ letters, 2 in words of 9+). Accepted answers starting and ending with "/" are regular expressions. */
  const normText = s => String(s == null ? '' : s).toLowerCase().replace(/^\s*\(?a\)\s*(?=\S)/, '').replace(/[‘’`]/g, "'").replace(/[“”]/g, '"').replace(/[−–]/g, '-').replace(/<=|=</g, '≤').replace(/>=|=>/g, '≥').replace(/₂/g, '2').replace(/₃/g, '3').replace(/₄/g, '4')
    .replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻]+/g, m => '^' + [...m].map(c => SUP[c]).join(''))   // 3⁸ = 3^8, never just 3
    .replace(/[^a-z0-9+\-./'%°<>=≤≥≠^ ]+/g, ' ').replace(/\s*\^\s*/g, '^').replace(/\s*([<>=≤≥≠])\s*/g, ' $1 ').replace(/\s+/g, ' ').trim().replace(/ ?[.]+$/, '').replace(/^(?:the |an |a (?!(?:(?:[a-z]|and) )*[a-z]$))/, '').replace(/\bpractis(?=e|ed|es|ing)/g, 'practic');   // the British verb spelling and practice/practiced are the same answer
  function lev(a, b) { // edit distance; swapping two neighbouring letters counts as one slip
    if (a === b) return 0; const m = a.length, n = b.length; if (!m || !n) return m || n; const d = Array.from({ length: m + 1 }, (_, i) => [i]);
    for (let j = 1; j <= n; j++) d[0][j] = j;
    for (let i = 1; i <= m; i++) for (let j = 1; j <= n; j++) { d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1); }
    return d[m][n]; }
  /* ESL grammar answers (q.strict): contractions count as their full form, but no spelling slip is forgiven (hasn't find ≠ hasn't found). */
  const CONTR = [[/\bwon't\b/g, 'will not'], [/\bcan't\b/g, 'can not'], [/\bcannot\b/g, 'can not'], [/\bshan't\b/g, 'shall not'], [/n't\b/g, ' not'], [/'ve\b/g, ' have'], [/'re\b/g, ' are'], [/'m\b/g, ' am'], [/'ll\b/g, ' will'], [/'d\b/g, ' would']];
  const HADP = "better|been|gone|done|seen|taken|given|eaten|written|had|made|got|found|lost|left|forgotten|broken|known|met|begun|bought|brought|caught|chosen|drawn|driven|fallen|felt|flown|grown|heard|kept|learnt|paid|said|sent|slept|sold|spent|spoken|stolen|swum|taught|thought|told|understood|won|worn|(?!need|feed|speed|bleed|breed|succeed|proceed|exceed)\\w{2,}ed";   // "I'd finished" is "I had finished", "I'd finish" is "I would finish"
  const expand = s => CONTR.reduce((t, [re, w]) => t.replace(re, w), normText(s).replace(new RegExp(`(\\w)'d (?=(?:(?:never|already|just|always|ever|only) )?(?:${HADP})\\b)`, 'g'), '$1 had ')).replace(/\b(he|she|it|that|there|who|what|where)'s (been|got|gone|just|never|already|finished|found|done|made|seen|had|lived|written|visited|[a-z]+ed)\b/g, '$1 has $2').replace(/\b(he|she|it|that|there|who|what|where)'s\b/g, '$1 is').replace(/\s+/g, ' ').trim();
  // "n.?t" in a pattern means the end of don't, isnt, can't ...; on its own it also met magnet, plant and want ("the plant grows" read as "n't grow")
  const VERBN = 'do|doe|does|doese|dos|dose|did|is|are|was|were|wo|ca|could|would|should|has|have|had|must|need';
  let NT = "(?:(?<=\\b(?:" + VERBN + "))n[^a-z]?t(?![a-z])|n['’]t)";   // "can take" is no "can't", a donut no "don't"
  try { new RegExp(NT); } catch (e) { NT = `(?:\\b(?:${VERBN})n[^a-z]?t(?![a-z])|n['’]t)`; }   // Safari before 16.4 has no look-behind (OLD-IPAD-01): never write one as /…/, the whole file would not load there
  // the question files hold look-behinds too (Science 7 alone has over 3,000): on those iPads every such answer list failed. There, "after x" reads x itself and "not after x" is left out, so a mark can be kinder there, never missing (OLD-IPAD-02)
  const LB = (() => { try { return !!new RegExp('(?<' + '!a)b'); } catch (e) { return false; } })();
  const shut = (src, i) => { let d = 0, set = false; for (; i < src.length; i++) { const x = src[i]; if (x === '\\') i++; else if (set) set = x !== ']'; else if (x === '[') set = true; else if (x === '(') d++; else if (x === ')' && !--d) break; } return i; };   // where the bracket that opens at i shuts
  const refusals = src => { let out = '', i = 1; if (src[0] === '^') while (/^\(\?[=!]/.test(src.slice(i, i + 3))) { const j = shut(src, i) + 1; if (src[i + 2] === '!') out += src.slice(i, j); i = j; } return '^' + out; };   // "^(?=A)(?!B)(?!C)D" → "^(?!B)(?!C)"
  const plainRe = src => { let out = '', set = false; const open = [];   // open: one entry a bracket, 'n' for "(?!": in there leaving it out would refuse more, so that choice never fits
    for (let i = 0; i < src.length; i++) { const c = src[i]; if (c === '\\') { out += c + (src[++i] || ''); continue; } if (set) { set = c !== ']'; out += c; continue; } if (c === '[') { set = true; out += c; continue; }
      if (c === ')') { open.pop(); out += c; continue; } if (c !== '(') { out += c; continue; }
      const k = src.slice(i, i + 4); if (k === '(?<' + '=') { out += '(?:'; open.push(''); i += 3; continue; }
      if (k !== '(?<' + '!') { open.push(src.startsWith('(?!', i) ? 'n' : ''); out += c; continue; }
      i = shut(src, i);
      if (open.filter(x => x).length % 2) out += '(?!)'; }
    return out; };
  // no word begins at the "n't" of "doesn't", so \b(?:not|n.?t|never) never met it: in front of a group with that choice the edge of a word may be the start of "n't", too (NT-GROUP).
  // (?:(?!\b(?:not |n't))[^.])* stays as it is: "It doesn't vanish, it becomes gas" is one sentence and right
  const IN = '(?:\\\\.|[^()\\\\]|\\((?:\\\\.|[^()\\\\]|\\((?:\\\\.|[^()\\\\])*\\))*\\))*', NTW = "n(?:\\.\\??|\\[['’]+\\]\\??|['’]\\??)t", NTG = new RegExp(`(?!!\\\\b\\([^()]*\\)\\)\\[\\^)(^|[^\\\\])\\\\b(?=\\((?:\\?:|(?!\\?))(?:${IN}\\|)?${NTW})`, 'g'), NTA = new RegExp(`(^|[(|!=:])${NTW}`, 'g');
  const SHORTNOT = new RegExp(`\\b(${VERBN})n[^a-z]?t(?![a-z])|n['’]t`, 'gi'), notOut = t => t.replace(/\bcan[^a-z]?t(?![a-z])/gi, 'cannot').replace(/\bwon[^a-z]?t(?![a-z])/gi, 'will not').replace(SHORTNOT, '$1 not');   // "it doesnt" → "it does not"
  // the letters M, S, T and D of an answer are not the ends of "I'm", "it's", "don't" and "I'd" (SHORT-FORM-LETTER)
  const LETTER = /\\b(?=(?:[dmst]|\[[^\]\\]*\]|\((?:\?:)?[a-z](?:\|[a-z])*\))\\b)/gi;
  const toRe = (src, flags) => { src = LB ? src.replace(LETTER, '(?<' + "![a-z]['’‘`´])\\b") : plainRe(src); return new RegExp(src.replace(NTG, '$1(?:\\b|(?=n.?t))').replace(NTA, (m, b) => b + NT), flags); };
  // a pattern sees what was typed, then (if that fails) the same text with the typed minus as "-" and a final full stop dropped
  // and, for an answer typed with its working ("1 − 0.15 = 0.85"), what comes after the last "="
  const reOk = (re, raw) => { const c = String(raw).replace(/[−–]/g, '-').trim().replace(/[.!]+$/, '').trim(); const why = c.replace(/\s*\b(because|since|as|so)\b[\s\S]*$/i, ''), lead = why.replace(/\s*[,;:(-]$/, '').trim();   // "Day 8 because 67 > 60": the answer comes before its reason; in "O- because …" the dash is a sign (why)
    const tail = (c.match(/\b(?:so|therefore|answer:?)\s+([^=]*)$/i) || [])[1];   // "5 ÷ 8 = 0.625 m so 62.5 cm": the answer comes after its working
    return re.test(raw) || re.test(c) || (c.includes('=') && re.test(c.split('=').pop().trim())) || (why !== c && lead !== '' && (re.test(lead) || re.test(why))) || (!!tail && re.test(tail.trim())); };
  const reEnd = (re, t) => reOk(re, t) || reOk(re, t.replace(/[\s.,;!?…]+$/, ''));   // a pattern that ends in $ also fits "When was it built?"
  /* a spelling slip never turns the answer into another idea (MARKER-OPPOSITE-01): "dependent" is two letters from "independent", "due south" two from "due north".
     Opposite prefixes, look-alike terms and number words are compared word by word. */
  const PRE = [['', 'un'], ['', 'in'], ['', 'im'], ['', 'ir'], ['', 'il'], ['', 'dis'], ['', 'non'], ['in', 'de'], ['a', 'de'], ['in', 'ex'], ['im', 'ex'], ['endo', 'exo'], ['inter', 'intra'], ['hyper', 'hypo'], ['macro', 'micro'], ['maxi', 'mini'], ['over', 'under']];
  const ALIKE = ['conduct convect', 'reflect refract deflect', 'qualitativ quantitativ', 'digest egest ingest', 'composition decomposition', 'chlorid chlorin chlorat', 'bromid bromin', 'iodid iodin', 'fluorid fluorin', 'hydroxid hydrid', 'sulfat sulfid sulfit', 'sulphat sulphid sulphit', 'nitrat nitrid nitrit', 'ammonia ammonium',
    'electrod electron', 'photon proton', 'filtrat titrat', 'fraction friction', 'expan explo', 'methan ethan', 'million billion', 'north south', 'east west', 'push pull', 'male female', 'weight height', 'spore pore', 'lower slower', 'respir perspir', 'millimet millilit', 'meios mitos', 'cation anion', 'numerator denominator', 'solution pollution', 'radiation variation'].map(g => g.split(' '));
  // since 26 Dec 2026, for Maths and Science only (slipOk): the English papers (mend) keep the lists they were reviewed with
  const PRE2 = [...PRE, ['re', 'de'], ['af', 'de'], ['', 'de']], ALIKE2 = [...ALIKE, ...['respir perspir inspir expir aspir', 'chromatogram chromatograph', 'constructi instructi obstructi destructi', 'exotherm isotherm', 'salt sand', 'astronom astrolog', 'qualit quantit', 'oxid monoxid dioxid trioxid'].map(g => g.split(' '))];
  const stemIn = (g, w) => g.reduce((b, x, i) => (w.startsWith(x) && (b < 0 || x.length > g[b].length) ? i : b), -1);
  const otherIdea = (a, b, pre = PRE, alike = ALIKE) => (WORDS.includes(a) && WORDS.includes(b)) || pre.some(([p, q]) => [[a, b], [b, a]].some(([x, y]) => x.startsWith(p) && y.startsWith(q) && x.length - p.length > 3 && x.slice(p.length) === y.slice(q.length)))
    || alike.some(g => { const i = stemIn(g, a), j = stemIn(g, b); return i >= 0 && j >= 0 && i !== j; });
  /* a word of one letter is a name ("point K", "plate F", "vitamin C"): another letter, or none, is another answer and no slip of the pen (LABEL-SLIP-01). "a" is a name only at the end ("as a gas", "point A"), 0 is an O, and "x-ray", "x ray", "xray" are one word */
  const label = (x, i, L) => /^[a-z]$/.test(x) && (x !== 'a' || i === L.length - 1);
  const sameLabels = (t, w) => { const [T, W] = [t, w].map(s => s.split(/[ -]/).map(x => (x === '0' ? 'o' : x))), flat = L => L.join('').replace(/[^a-z\d]/g, ''); return flat(T) === flat(W) || T.filter(label).join() === W.filter(label).join(); };
  const sameSigns = (t, w) => { const [a, b] = [t, w].map(s => (s.match(/[+=<>≤≥≠]| - /g) || []).join('')); return (!a || !b || a === b) && /\bor\b/.test(t) === /\bor\b/.test(w); };   // "magnesium or oxygen" and "magnesium - oxygen" are no slips for "magnesium + oxygen" (SIGN-SLIP-01)
  function slipOk(t, w, pre = PRE2, alike = ALIKE2) { const T = t.split(/[ -]/), W = w.split(/[ -]/); return sameLabels(t, w) && sameSigns(t, w) && (T.length !== W.length || W.every((y, i) => T[i] === y || !NOT1.test(y) && !NOT1.test(T[i]) && !otherIdea(T[i], y, pre, alike))); }   // "now living" is no slip for "not living" (NO-SLIP-01)
  // normText drops × ÷ ±, so "2^4 ÷ 3" used to equal "2^4 × 3": with ops (Practice and Unit Tests) the signs typed must be the signs of the answer.
  // A × left out, or written x * ·, is still fine (MARKER-OPS-01)
  const timesX = s => String(s).replace(/([\d)²³⁰¹⁴-⁹])\s*[x*·⋅∙]\s*(?=[\d(])/gi, '$1 × ');
  const opsOf = s => (timesX(s).replace(/[*·⋅∙]/g, '×').match(/[×÷±√]/g) || []).join('');
  const colon = (raw, a) => (/÷/.test(a) ? String(raw).replace(/:/g, '÷') : raw);   // ": 3" is ÷ 3 where the answer has a ÷
  const sameOps = (raw, a) => { const t = opsOf(colon(raw, a)), w = opsOf(a); return t === w || (!t && !/[±√÷]/.test(w)) || (!w && t === '×'); };
  const glue = s => s.replace(/(\d) (?=[a-zµω°%])/g, '$1');   // "70cm" = "70 cm", "0.45A" = "0.45 A"; between two digits the space stays ("1 1/2" is not "11/2") (UNIT-SPACE-01)
  const listOf = s => { const t = String(s).trim().replace(/[−–]/g, '-').replace(/\.$/, ''); return /^-?\d+(?:\.\d+)?(?:(?:, ?|,? and )-?\d+(?:\.\d+)?)+$/.test(t) && t.match(/-?\d+(?:\.\d+)?/g).join(); };   // "7, 14 and 21" (LIST-AND-01)
  const slipsOf = (t, w) => { const T = t.split(' '), W = w.split(' '); return W.length > 1 && T.length === W.length && W.every((y, i) => T[i] === y || lev(T[i], y) <= (y.length > 8 ? 2 : y.length > 4 ? 1 : 0)); };   // a slip in more than one word of a phrase (WORD-SLIP-01)
  function typedOk(raw, accept, strict, ops) {
    if (strict) { const t = expand(raw); if (!t) return false;
      return (accept || []).some(a => { a = String(a); if (a.length > 2 && a[0] === '/' && a.lastIndexOf('/') > 0) { const k = a.lastIndexOf('/'); try { return reEnd(toRe(a.slice(1, k), a.slice(k + 1) || 'i'), String(raw).replace(/[‘’]/g, "'")); } catch (e) { return false; } } return expand(a) === t; }); }
    const t = normText(ops ? timesX(raw) : raw); if (!t) return !!ops && !!String(raw || '').trim() && (accept || []).some(a => String(a).trim() === String(raw).trim());   // "Ω": an answer that is only a sign
    return (accept || []).some(a => { a = String(a);
      if (a.length > 2 && a[0] === '/' && a.lastIndexOf('/') > 0) { const k = a.lastIndexOf('/'); try { return reEnd(toRe(a.slice(1, k), a.slice(k + 1) || 'i'), String(raw)); } catch (e) { return false; } }
      const w = normText(a); if (t === w || /\d/.test(w) && glue(t) === glue(w)) return !ops || sameOps(raw, a); if (/\d/.test(w)) return !!listOf(a) && listOf(a) === listOf(raw); const tol = w.length >= 9 ? 2 : w.length >= 5 ? 1 : 0; return tol > 0 && (lev(t, w) <= tol || !!ops && slipsOf(t, w)) && (!ops || slipOk(t, w)); });
  }
  /* The words round a typed answer, in Practice, films and Unit Tests of Maths and Science (OWN-WORDS-01, DENIED-RIGHT-01, 26 Dec 2026). English, where the form of the words is what is learnt, and the Check Progress papers never come here.
     bare: "It's 3 : 2.", "The answer is 3 : 2", "= 45", "x = 45", "The mode is 5" → the answer alone. Words out of the question may go only before a number or an equation: "The liquid is more" says something else than "more".
     takenBack: "not steel", "I don't think it is steel", "steel and aluminium", "left or right" → true, or the wrong part. Only a short answer is taken back: "If the distance is not the same, the light changes" explains.
     A denial stays right where the answer needs it ("does not change", "no fan"), where the question asks what is missing ("no vegetables") and where it denies nothing ("not only oxygen", "It cannot rust without water"). */
  const NOT = "\\b(?:not|never|no|without|cannot|neither|nor|(?:is|are|was|were|do|does|did|wo|ca|has|have|had|could|would|should|must)n'?t)\\b", NOT1 = new RegExp(NOT, 'i'), NOTS = new RegExp(NOT, 'gi'), WORD = '(?:[^\\s,;:.!?]|[.,:](?=\\d))+';
  // how far a denial reaches: to a comma, "but", "because", "it" …; after "do not", "cannot" also only to "and" ("They do not move around and vibrate", but "not fruit and vegetables")
  const TILL = more => `(?: as\\b(?: (?!(?:and|but|because|since|so|it|only|just)\\b)${WORD}){0,6}| (?!but\\b)${WORD}(?: (?!(?:${more}but|because|since|as|so|it|they|instead|only|just)\\b)${WORD}){0,5})?`;
  const CUT = new RegExp(`\\bI (?:do not|don'?t|cannot|can'?t) (?:think|believe)\\b[^.!?;,]*|\\bno\\b(?: (?!(?:it|they|the|an?|because|but|so)\\b)${WORD})?|\\b(?:(?:do|does|did|can|could|will|would|should) not|cannot|(?:do|does|did|ca|could|wo|would|should)n'?t)\\b${TILL('and|')}|${NOT}${TILL('')}`, 'gi');
  const MISSING = /\b(?:missing|misses|lacks?|lacking|absent|left out)\b[^.?!]*\?/i, ISNOT = /^(?:(?:definitely |certainly )?not (?!enough|any|much|many)|(?:it|that|this|they|(?:(?:the|my) )?answer)(?: is| are| was| were|'s|'re)? ?(?:not|never|n'?t)\b|i (?:do not|don'?t|cannot|can'?t) (?:think|believe)\b)/i, AFFIRMS = new RegExp(`\\bnot (?:only|just)\\b|\\b(?:if|unless|otherwise|when(?:ever)?)\\b.*${NOT}|${NOT}(?: [\\w'-]+){0,4} without\\b`, 'i');
  const EMPTY = /\b(?:it|they|this|that|these|those|there|he|she|we|you|i|my|the|an?|is|are|was|were|be|do|does|did|has|have|had|ca|can|will|would|could|should|think|believe|definitely|certainly|really|so|then|of|in|on|at|to|for|as)\b/gi;
  const LEAD = /^(?:(?:(?:i think(?: that)?|because|so),? )?(?:(?:it|they|this|that|these|those|there|he|she|(?:(?:the|my|our) )?(?:(?:right|correct|final) )?answers?) (?:is|are|was|were|will(?: be)?)|(?:it|that|there)'?s|they'?re|(?:it|that|there|he|she|they)'(?:s|re|ll(?: be)?))(?: called| equal to)?:? |(?:(?:it|this|that) is )?because of |i think(?: that)? |(?:(?:the|my|our) )?ans(?:wers?)?(?: ?[.:=])? |so |= ?|(?:it|they) )/i, FILL = 'the a an my our your his her its their of in for to on and so then this that final total new'.split(' ');
  function bare(q, txt) {
    let t = String(txt).replace(/[‘’`´]/g, "'").replace(/\s+/g, ' ').trim().replace(/[\s.!]+$/, '').replace(/\b(is|are|was|were|do|does|did|has|have|had|could|would|should|must)n'?t\b/gi, '$1 not'); const l = LEAD.exec(t); if (l && l[0].length < t.length) t = t.slice(l[0].length);
    const m = t.match(/^([a-z][a-z' -]*?) ?(?:(?:is|are|was|were|equals)(?: equal to)? |= ?)((?:at )?[^a-z\d]{0,3}\d.*|[a-z] ?[=<>≤≥] ?\S.*)$/i), P = String(q.prompt || '').toLowerCase().match(/[a-z]+/g) || [];
    if (m && !(/(?:^|[ '-])[a-z]$/i.test(m[1]) && (q.accept || []).some(a => /(?:^|[^a-z])[a-z]\s*=/i.test(a))) && m[1].toLowerCase().split(/[ '-]+/).every(w => w.length < 2 || FILL.includes(w) || P.includes(w) && !NOT1.test(w))) t = m[2];   // "y = 4" is not the line x = 4
    return t.replace(/^at (?=[^a-z\d]?\d)/i, '');
  }
  // a short answer that is a number may have its unit, too: "85 bpm" (OWN-UNIT-01)
  const inUnit = (q, t) => { const m = /^(-?\d+(?:\.\d+)?) ?([a-zµ°%][^\d]*)$/i.exec(minus(t).trim()); return !!m && (q.accept || []).some(a => NUMONLY.test(String(a)) && near(parseNum(String(a)), Number(m[1]), 1e-9)) && (typedOk(m[1], q.accept, q.strict, true) || shortEq(q, m[1])) && ownUnit(q, Number(m[1]), m[2]); };
  const core = (t, fits) => { const lead = t.split(/\b(?:because|since|as|so)\b/i)[0]; return fits(lead) ? lead : t; };   // a right answer without the reason behind it
  function takenBack(q, t, fits, txt) {
    const A = (q.accept || []).map(String), open = Object.assign({}, q, { accept: A.filter(a => a[0] === '/' || !NOT1.test(a)) }); if (A.some(a => normText(a) === normText(t))) return false;   // word for word
    const cut = t.replace(CUT, ' '), denies = cut !== t && !AFFIRMS.test(t) && (!MISSING.test(q.prompt) || ISNOT.test(txt.trim().replace(/[‘’`´]/g, "'"))) && (cut.replace(EMPTY, ' ').match(/[a-z\d]+/gi) || []).length < 4;
    if (denies && fits(t.replace(NOTS, '¤'), open) && !fits(cut, open)) return true;
    const has = (s, x) => new RegExp(`\\b${esc(x)}\\b`, 'i').test(s), mis = x => (q.mis || []).some(m => typedOk(x, m[0], true)), told = A.some(a => a[0] !== '/' && has(q.prompt, a));
    const rival = x => new RegExp(`\\b${esc(x)}\\b(?:,[^.?!;:]*)? or\\b|\\bor (?:an? |the )?${esc(x)}\\b`, 'i').test(q.prompt) && !String(q.prompt).split(/[,:;?!()]|\bor\b/i).some(s => has(s, x) && fits(s));   // a choice of the question, but not a piece of the right one ("perfume in warm air")
    const parts = (s, cut, at) => s.replace(/([a-z]{3}) ?\/ ?(?=[a-z]{3})/gi, '$1 or ').split(cut).filter(x => /^no$/i.test(x) || !NOT1.test(x)).flatMap(x => at ? x.split(at) : x).map(x => bare(q, x).replace(/^(?:an?|the) /i, '')).filter(Boolean);
    const both = (P, wrong) => P.length > 1 && P.some(x => fits(x)) && P.find(x => !fits(x) && wrong(x));
    // "physical is chemical", "Physical. Chemical.": nothing in the answer but the two. "Magma is called lava" is right: what the question speaks of may be the subject, unless it names the right answer, too
    const P = parts(core(t, fits), / *(?:[,;.!] |&|\b(?:and|or|but|so|then)\b) */i, / *(?:=|\b(?:is|are|was|were|be|becomes?|became|turns?(?: into)?|means|called)\b) */i), wrong = x => mis(x) && (told || !has(q.prompt, x)) || rival(x);
    return both(parts(t, / *(?:[,;] |&|\b(?:and|or)\b) */i), x => mis(x) || rival(x)) || P.every(x => fits(x) || wrong(x) || x.toLowerCase().split(' ').every(w => SMALL.has(w))) && both(P, wrong) || false;
  }
  /* A sentence round the answer (OWN-WORDS-02, 26 Dec 2026): "It fell by 9 beats per minute", "infrared waves", "The extra is stored as fat", "20 thousand hertz". Off go small words, before the answer also words of the
     sentence that asks (for a number: of the whole question), behind it only words that stand there word for word ("times greater", "kind of waves"). The old rules judge what is left. Never off go: a denial, "and", "or", "than",
     what changes an amount, a unit by itself ("66 years ago" is not "66 million years ago"), a word of a known mistake. A question that holds the answer ("Talc is 1, quartz is 7: which can scratch the other?") gives no words
     to the front: "Talc can scratch quartz" is wrong. A name right before a word makes another one: "north west" is not "west". */
  const SMALL = new Set('it its they them their this that these those there he she her him his we us you i my our your the a an is are was were be been being will would should could can may must has have had do does did get gets got go goes went become becomes became make makes made form forms formed turn turns turned look looks by to in into on at for from as of with through called named because each other'.split(' '));
  const TURNS = new Set('and or nor but than not no more less fewer most least half quarter third twice double triple times minus negative plus left over under above below between nearly almost about around only both either neither except'.split(' '));
  const PASTS = { rose: 'rise', fell: 'fall', took: 'take', lost: 'lose', gave: 'give' }, stem = w => (PASTS[w] || w).replace(/(?:ies|es|s|ed|d|ing|e|y)$/, '');
  const NWORD = `(?:${WORDS.slice().reverse().join('|')}|(?:thir|for|fif|six|seven|eigh|nine)ty|hundred)`, NUMRUN = new RegExp(`\\b${NWORD}(?:[ -](?:and )?${NWORD})*\\b`, 'gi');
  const inDigits = t => t.replace(NUMRUN, m => { const n = wordNum(m); return n < 0 ? m : n; }).replace(/(^| )(\d+) thousand(?: (?:and )?(\d{1,3})\b)?/gi, (m, x, a, b) => x + (a * 1000 + +(b || 0)));   // "forty-six" → 46, "three thousand five hundred" → 3500
  function around(q, txt, right) {
    const S = (q.accept || []).map(String).filter(a => a[0] !== '/'), num = /^[^a-z\d]{0,2}\d/i.test(S[0] || ''), flat = s => String(s).toLowerCase().replace(/[‘’`´]/g, "'").replace(/\s+/g, ' ').trim();
    let t = flat(txt).replace(/[\s.!]+$/, ''); if (NOT1.test(t)) return false; if (num) { const d = inDigits(t); if (d !== t && right(d)) return true; t = d; }
    const W = t.split(' '); if (W.length < 2 || W.length > 16 || !num && (S[0] || '').length < 2) return false;   // a letter on a picture: "A B" is not B
    const P = flat(q.prompt), gap = P.match(/([^.?!]*?)\s*(?:_{2,}|…$)([^.?!]*)/), one = P.replace(/([.?!]) /g, '$1\n').split('\n').filter(s => /\?/.test(s)).pop() || P;
    const words = s => ' ' + String(s || '').replace(/(\d) (?=\d{3}\b)/g, '$1').replace(/[,;:()](?!\d)/g, ' ¤ ').replace(/\d[\d.,]*\s*[^\s\d]+|[^\s]*[\/²³][^\s]*/g, '¤').replace(/[^a-z¤' -]+/g, ' ').replace(/\s+/g, ' ').trim() + ' ', ask = words(gap ? gap[0] : one), before = gap && words(gap[1]), after = gap && words(gap[2]);
    const own = S.map(a => ` ${flat(a)} `).join(''), no = (q.mis || []).flatMap(m => m[0]).filter(a => a[0] !== '/').map(a => flat(a).match(/[a-z]+/g) || []).flatMap(a => a.every(w => SMALL.has(w)) ? a : a.filter(w => !SMALL.has(w))).filter(w => !own.includes(` ${w} `));
    if (W.some(w => no.includes(w.replace(/[^a-z]/g, '')))) return false;
    const known = new Set(((num ? words(P) : ask).match(/[a-z]+/g) || []).filter(w => w.length > 1).map(stem)), held = !num && (/ (?:or|than) /.test(ask.replace(/^.*? (?=(?:how|what|which|who|where|when|why) )/, '')) || S.some(a => words(P).includes(` ${flat(a)} `)));
    const asked = z => new RegExp(`\\b(?:which|what|who|one|of|name the|call an?)(?: [a-z-]+)? ${esc(z)} `).test(ask);   // the kind of thing that is wanted: "which gas", "what kind of waves"
    const deny = NOT1.test(gap ? gap[1] : one);   // "a vacuum has no ______": "it has particles" says the opposite
    const lead = L => !L.some(w => TURNS.has(w) || deny && !gap && /^(?:ha[sd]|have|do|does|did|will|would|should|could|can|may|must|gets?|got|makes?|made)$/.test(w)) && (gap ? before.endsWith(` ${L.join(' ')} `) || !deny && L.every(w => SMALL.has(w)) : L.every(w => SMALL.has(w) || !held && known.has(stem(w))) && (num || SMALL.has(L[L.length - 1]) || asked(L[L.length - 1])));
    const tail = (Z, last) => { if (/^(?:and|or)$/.test(last) || Z.some(w => /^(?:and|or|nor|but|than|no)$/.test(w))) return false; if (gap) return after.startsWith(` ${Z.join(' ')} `); let a = 0, b = Z.length; while (a < b && SMALL.has(Z[a])) a++; while (b > a && SMALL.has(Z[b - 1])) b--;
      const z = Z.slice(a, b).join(' '), next = !!z && new RegExp(` (?:${esc(last)}|many|much) ${esc(z)} `).test(ask); if (num && Z.some(physKey)) return next; return !z || next || ask.includes(` ${z} `) && (num || a > 0 || b - a > 1 || asked(z)); };
    for (let i = 0; i < W.length; i++) if (!i || !SMALL.has(W[i]) && lead(W.slice(0, i))) for (let j = W.length; j > i; j--) if ((i || j < W.length) && (j === W.length || !SMALL.has(W[j - 1]) && !/[,;:]$/.test(W[j - 1]) && tail(W.slice(j), W[j - 1])) && right(W.slice(i, j).join(' '))) return true;
    return false;
  }
  // a number in a sentence: "It is 45", "The area is 45 cm²", "= 45", "0.75." → what stands behind the words; "It is not 45" and "It is 4 or 5" stay as they are
  function numSaid(v) {
    const t = String(v).replace(/[‘’`´]/g, "'").trim().replace(/\s*[.!]+$/, ''), m = t.match(/^([^\d=]*?)(?:\b(?:is|are|was|were|equals?|costs?|weighs?|makes?|gives?|takes?|needs?|its|thats|theres|i think(?: that)?|so|ans(?:wer)?)\b[.:]?|'(?:s|re)\b|[=:])\s*(.+)$/i);
    return m && !NOT1.test(t) && !/\b(?:or|but|between)\b/i.test(m[2]) ? m[2] : t;
  }
  /* where the answer is a number, "less than 6", "nearly 6" and "> 6" are not 6 (LESS-THAN), unless the question or its key compares ("at least 6", "6 or more" stay as they were) or the number beside it is right as well (a reading, "write one
     number that …"). "about 6" is 6. key: the answer as it is shown */
  const NOTQUITE = /^\D*?(?:\b(?:(?:less|more|\w+er) th[ae]n|under|over|below|above|nearly|almost)\b|(?:^|[^-=<>])[<>](?![-=<>]))\s*([-−]?\s?[$£€]?\s?)(\d+(?:[.,]\d+)?)/i;
  const COMPARES = /\b(?:less|more|few\w*|least|most|than|under|over|below|above|nearly|almost|about|around|roughly|approx\w*|estimat\w*|between|within|enough|range|limits?|bounds?|inequalit\w*|max\w*|min\w*|melt\w*|fr[eo]+z\w*|boil\w*|(?:small|large?|big|great|high|low|long|short|tall|warm|cool|cold|hot|fast|slow|old|young|heavi|light|cheap|deep|wide?|thick|thin|strong|weak|near|close?|farth|furth|late?|earli)[a-z]?e(?:r|st))\b|[<>≤≥]/i;
  function notQuite(q, t, key, L, fits) {
    const m = NOTQUITE.exec(t); if (!m || !/^\W{0,3}(?:[a-z] ?= ?\W?)?\d/i.test(key) || COMPARES.test([q.prompt, q.text, q.lead, key, ...L].join(' ').replace(/\(\?<?[=!]|\\b/g, ' '))) return false;
    const n = m[2].replace(',', '.'), dp = dpOf(n); return ![1, -1].some(d => fits(m[1] + (Number(n) + d * 10 ** -dp).toFixed(dp) + t.slice(m[0].length)));
  }
  // "A, B and E" or "B or E" is not "B": where only letters are typed, all the right ones and one more are no answer (LETTER-TOO-MANY-01)
  const lettersIn = s => { const t = String(s || '').trim().replace(/\.$/, ''); return /^[a-z](?:(?:,? (?:and|or) | ?[,;&\/] ?| )[a-z])*$/i.test(t) ? [...new Set(t.toUpperCase().match(/\b[A-Z]\b/g))] : []; };
  const tooMany = (t, key) => { const T = lettersIn(t), K = lettersIn(key); return K.length > 0 && T.length > K.length && K.every(x => T.includes(x)); };
  /* the words typed in the gaps, in the order of the gaps. The page keeps each one under the number of its gap, and Progress Check papers number
     their gaps from {1}: index 0 stays empty, and all 175 gap questions of these papers were marked 0 (MARKER-GAP-01, 23 Dec 2026). */
  const gapsTyped = (q, r) => { const a = Array.isArray(r) ? r : []; return !String(a[0] || '').trim() && /^[^{]*\{1\}/.test(q.text || '') ? a.slice(1) : a; };
  /* gaps that may be filled in any order: a sum in an equation, "→ {1} + {2}" with nothing else in either term (glucose + oxygen = oxygen + glucose), MARKER-CLOZE-ORDER-01;
     not "carbon {0} + {1}", where the gap is only part of a term. Two gaps that list each other's answers do not take the same word twice. */
  const art = s => (String(s).trim().toLowerCase().match(/^(an?|the)\s+\S/) || [])[1], sameArt = (q, v, L) => eng(q) && q.strict && q.obj === 'USE' ? L.filter(b => /^\//.test(b) || art(b) === art(v)) : L;   // Use of English: "a plenty of" and "lot of" are mistakes, though elsewhere the article is not part of an answer
  /* English papers, not strict: a slip is counted word by word. "On Tuesday" is two letters away from "on Thursday" and "red boat" one from "red coat", but they are other answers;
     small words may differ ("in the zoo", "at the zoo") and two words may stand as one ("icecream"). Other short words are answers ("ten hours", "two hours"), and so are letters ("row F") (LABEL-SLIP-02). */
  const tiny = w => w.length < 4 && (SMALL.has(w) || /^(?:up|off|out|and|or|but|so|if|am|me|all|any|too)$/.test(w));
  // … and the papers of Maths and Science: a slip never makes another name or the opposite word (OPPOSITE-PAPER-01); of the look-alikes only the first list
  // ... and its signs are read like those of the courses: × may be left out, ÷ ± √ and the brackets round a sum may not (PAPER-OPS-01)
  const SUM = /\([^(),]*(?:[\w²³)]\s*[+×÷*/]\s*[\w(]|\d\s*[−-]|[−-]\s*\d|\b[a-z]\s*[−-]\s*[a-z]\b)[^(),]*\)/i;
  const paperOps = (raw, a) => { const [t, w] = [colon(raw, a), a].map(x => opsOf(x).replace(/×/g, '')); return t === w && (!SUM.test(a) || /[([]/.test(String(raw))); };
  const slipWords = (q, v, L) => !eng(q) ? q.qn == null || /^e\d/.test(q.id) || (L || []).map(String).some(a => (a[0] === '/' || slipOk(normText(v), normText(a), PRE, ALIKE) && paperOps(v, a)) && typedOk(v, [a], q.strict)) : q.strict || typedOk(v, L, true) || (L || []).some(a => { if (/^\//.test(a)) return true; if (!sameLabels(...[v, a].map(x => normText(x).replace(/ an$/, ' a')))) return false; const [T, W] = [v, a].map(x => normText(x).split(' ').filter(w => !/^(?:an?|the)$/.test(w)));
    return T.length !== W.length ? T.join('').replace(/-/g, '') === W.join('').replace(/-/g, '') : W.every((w, i) => w === T[i] || (tiny(w) && tiny(T[i])) || (w.length > 4 && !other(q, T[i]) && lev(T[i], w) <= (w.length > 8 ? 2 : 1))); });
  function clozeHits(q, a) {
    const ops = ms(q), ok = (v, i) => typedOk(v, sameArt(q, v, q.blanks[i]), q.strict, ops) && slipWords(q, v, q.blanks[i]) && (!other(q, normText(v)) || typedOk(v, q.blanks[i], true, ops)) && (eng(q) || !notQuite(q, String(v || ''), plainOf(q.blanks[i]), q.blanks[i], t => typedOk(t, q.blanks[i], q.strict, ops))), hits = q.blanks.map((b, i) => ok(a[i], i)); if (!ops && (eng(q) || q.qn == null)) return hits;
    for (const m of String(q.text || '').matchAll(/(?:^|[→=+(:.)])\s*(?:an? )?\{(\d+)\}((?:\s*\+\s*\{\d+\})+)(?=\s*(?:$|[.,;()→=+]))/g)) {
      const g = [+m[1], ...[...m[2].matchAll(/\{(\d+)\}/g)].map(x => +x[1])], best = { n: -1 };
      const go = (k, left, h) => { if (k === g.length) { const n = h.filter(Boolean).length; if (n > best.n) Object.assign(best, { n, h: h.slice() }); return; } left.forEach((j, x) => go(k + 1, left.filter((_, y) => y !== x), h.concat(ok(a[g[k]], j)))); };
      if (g.length < 5) { go(0, g, []); if (best.n > g.filter(i => hits[i]).length) g.forEach((i, k) => { hits[i] = best.h[k]; }); }
    }
    q.blanks.forEach((b, i) => { for (let j = 0; j < i; j++) if (hits[i] && hits[j] && normText(a[i]) === normText(a[j]) && normText(plainOf(b)) !== normText(plainOf(q.blanks[j])) && (q.qn == null || ok(plainOf(b), j) && ok(plainOf(q.blanks[j]), i))) hits[i] = false; });   // in a paper only where each gap takes the other's answer: "day" may stand in both of "every {0}" and "the {1}"
    return hits;
  }
  const plainOf = list => (list || []).find(a => !(String(a)[0] === '/' && String(a).lastIndexOf('/') > 0)) || '';

  /* ---------------- grading ---------------- */
  // a wrong option that has no explanation of its own: say where to look (reading: the paragraph; listening: the recording)
  const GENERIC = /^Not quite – work through the method again/;
  const whereTo = q => q.ev ? `Read paragraph ${q.ev} again: the answer is there.` : q.listen || q.audio ? 'Listen again. Wait for the words about this question.' : q.ctx ? 'Look back at the text: the answer is there.' : '';
  // Practice, video questions and Unit Tests of Maths and Science. Check Progress papers (qn) and English (ids "e7u…") keep the marking they were reviewed with.
  const ms = q => q.qn == null && !/^e\d+u/.test(String(q.id || ''));
  const plain = s => String(s).replace(/[’‘`´ʼ′]/g, "'").normalize('NFKC');
  /* A pause question where the reason counts (q.says, written by content/authoring/maths_video/says.py). Full marks at once only for an answer that is, word for word, made of the true sentences of that list; every other
     answer is asked which sentence is meant (q.follow) and loses nothing (sure: the thing asked for is named and not taken back, only the reason is asked). No word is skipped, counted or guessed: each reader that did so gave marks to wrong reasons (CLOSED-REASON-01). */
  function saysOnly(c, txt) {
    let t = CONTR.reduce((x, [re, w]) => x.replace(re, w), plain(txt).toLowerCase().replace(/["“”*_]/g, ' ').replace(/\b(it|that|there)'s\b/g, '$1 is')).replace(/'s\b/g, ' s').replace(/(\d)(?=[a-z])/g, '$1 ').replace(/\?/g, ' ? ').replace(/\.(?!\d)|[;!\n]/g, ' . ').replace(/[,:()]|(^|\s)[–—-]+(?=\s)/g, ' , ');
    t = c.names.reduce((x, [mark, words]) => x.replace(new RegExp(` (?:${words})(?= )`, 'g'), ' ' + mark), ` ${t} `.replace(/\s+/g, ' ')).replace(/(?: ,)* \.(?: [,.])*(?= )/g, ' .').replace(/(?: ,)+(?= )/g, ' ,').replace(/^[ ,.]+|[ ,.]+$/g, '');
    const said = new Set(), named = []; let who = 'A', was = '', before = '', sure = false, rest = t.replace(/^because /, ''), link = rest === t ? '' : 'because', open = !rest, group = new Set(), effect = '';
    while (rest && !open) {   // one sentence after the other: "it", or no name at all, is the thing spoken of last; after "although B is wider" or "not B" it may be either
      const [left, own, tag] = [rest, `${who} ${rest.replace(/^(?:it|they) /, '')}`].flatMap((x, i) => c.right.map(([tag, words]) => { const m = x.match(new RegExp(`^(?:${words})(?= |$)`)); return m && m[0].length > 2 * i && [x.slice(m[0].length), i ? '' : m[0], tag]; }).filter(Boolean)).sort((a, b) => a[0].length - b[0].length)[0] || [];
      const x = (own || '').replace(/ (?:than|then|like|of) (?:in )?B\b.*/, '').match(/[AB]/), idle = tag === 'x' || tag === 'w', last = tag === c.last;   // "its water is deeper than in B" is about its owner
      if (/because|so/.test(link)) { effect = link === 'because' ? was || 'x' : ''; if (link === 'because') group = new Set(); }
      // more pressure is no reason for depth, more power none for waste: not after "because", nor with others in one breath, nor before "so", and what is beside the point (x, w) has no consequence and is none; "it wastes heat because the LED is more efficient" gives no reason either
      open = left == null || who !== 'A' && own && !x || link === 'because' && (last || tag === 'x' || x && x[0] !== who && was && was !== c.last && c.need.indexOf(tag) >= c.need.indexOf(was)) || last && link === 'and' && effect && effect !== c.last || link === 'so' && (idle || /[xw]/.test(before) || !last && (was === c.last || group.has(c.last))); if (open) break;
      if (link === 'so') group = new Set(); if (link !== 'and' && link !== 'so') effect = link === 'because' ? effect : '';
      before = tag; if (x) { who = idle && x[0] === 'B' ? '' : x[0]; named.push(x[0] + tag); } [...tag].forEach(k => said.add(k)); group.add(tag); if (!idle) was = tag;
      sure = sure || last && who === 'A' && !!named.length && /^(?: [,.]| because|$)/.test(left);
      const j = left.match(/^( [,.])?(?: (and|so|because))?(?: |$)/); link = j[2] || ''; if (j[1] === ' .' && link !== 'so') group = new Set(); rest = left.slice(j[0].length); open = !rest && !!link || !!rest && !j[1] && !link && !(x && (/^(?:[AB]|the) /.test(rest) || last && /^it /.test(rest)));   // two sentences need something between them ("2 m deeper" is not "2 m" and "deeper"), or both name their thing
    }
    const A = named.some(x => x[0] === 'A' && x[1] !== 'x'), ok = !open && (c.pick ? A && ([...said].every(x => x === c.last || x === 'x') || said.has('d')) : c.need.every(x => said.has(x)));
    return { ok, hits: c.need.map(x => said.has(x)), sure: sure && !/\?|\b(?:or|either|both|sorry|mean|wait|actually|if|would|could|might|no|but|wrong|false|not A)\b|\bB(?= (?:has|because|is (?:right|correct|greater|bigger|higher|the)|[,.])|$)/.test(t.replace(/ (?:than|then|like|of|not) (?:in )?B\b/g, '')), wrong: !ok && new RegExp(c.no).test(t), fb: [c.fb] };
  }
  /* a number written another way: "3,5" is 3.5 (the comma of most of our learners), "2,000" and "2 000" are 2000 (COMMA-NUMBER-01). An answer that does not earn full marks as typed is read again and the better mark counts; English keeps its marking.
     Never one number: "3, 5", "(3,5)", "1,2,3", "2 3 5", "1 1/2". "0,625" holds no thousands and "3,000" no decimals. */
  const thousands = s => s.replace(/(^|[^\d.,])([1-9]\d{0,2}(?:(?:[ \u00a0\u202f]\d{3})+(?!\d|\s*\/)|(?:,\d{3})+(?![\d,])))/g, (m, p, n) => p + n.replace(/\D/g, ''));
  const comma = s => s.replace(/[([{]\s*[-−–]?\d+,\d+\s*[)\]}]|(^|[^\d.,])(\d+),(?!000(?!\d))(?=\d+(?![.,]?\d))/g, (m, p, n) => (n ? p + n + '.' : m));
  const NTSLIP = /\b(do|does|did|is|are|was|were|has|have|had|could|would|should|must|need|ca|wo)['’`´ ]?(?:n['’`´ ]?)?n['’`´ ]?t\b/gi;   // "does'nt", "cannt", "isnt": in Mathematics and Science the word counts, not its apostrophe (MARKER-NT-02)
  const short = (k, x) => (typeof x === 'string' ? x.replace(/([^a-z0-9])\1{9,}/gi, '$1$1$1').replace(/(\S)[ \u00a0]{2,}(?=\S)/g, '$1 ') : x);   // a long row of one sign says no more than three of it (MARKER-RUN-01), two spaces no more than one (TWO-SPACES-01)
  // other ways to write the same: an American spelling, the money of the question, "4 times 25 equals 100" and "4 * 25 = 100" (WORD-SLIP-01, MONEY-01, SIGN-WORDS-01)
  const US = [[/\b((?:multi)?colo|favo|flavo|neighbo|harbo|behavio|labo|hono|humo|vapo|odo|armo)r(?=s?\b|ed|ing|ful|less|hood|al\b|ite)/gi, '$1ur'], [/\b((?:kilo|centi|milli)?met|(?:milli)?lit|cent|theat|fib)er(?=s?\b|ed\b)/gi, '$1re'], [/\b(g)ray/gi, '$1rey'], [/\b(travel|label|cancel|model|signal|fuel|level)(?=ed\b|ing\b|ers?\b)/gi, '$1l'], [/\b(alumin)um\b/gi, '$1ium'], [/\b(s)ulf/gi, '$1ulph'], [/\b(s)ulph/gi, '$1ulf'], [/\b(jewel)ry\b/gi, '$1lery'], [/\b(program)(?=s?\b)/gi, '$1me'], [/\b(t)ire(?=s?\b)/gi, '$1yre'], [/\b(m)old(?=s|y|\b)/gi, '$1ould'], [/\b(pl)ow(?=s|ed|ing|\b)/gi, '$1ough'], [/\b(p)ajamas\b/gi, '$1yjamas'], [/\b(c)ozy\b/gi, '$1osy'], [/\b(cat)alog(?=s?\b)/gi, '$1alogue'], [/\b(def|lic)ense(?=s?\b)/gi, '$1ence']], british = (q, s) => (/\b(?:spell|american|british)/i.test(q.prompt) ? s : US.reduce((t, [re, w]) => (t.search(re) < 0 || JSON.stringify(q).search(re) >= 0 ? t : t.replace(re, w)), s));   // a spelling that the question has itself is left alone
  const CASH = [['$', 'US ?\\$|\\$|USD|dollars?'], ['£', '£|GBP|pounds?'], ['€', '€|EUR|euros?']].map(([x, w]) => [x, new RegExp(`^\\s*(?:(?:${w})\\s*([-−–]?\\d[\\d.,]*)|([-−–]?\\d[\\d.,]*)\\s*(?:${w}))\\s*[.!]?\\s*$`, 'i')]), coins = s => s.replace(/(\d+) ?(dollars?|pounds?|euros?),?(?: and)? (?:(\d\d)|(\d\d?) ?(?:cents?|pence))\s*[.!]?\s*$/i, (m, a, w, b, c) => `${a}.${(b || c).padStart(2, '0')} ${w}`), money = (q, x) => { const s = /\blike\b/i.test(q.prompt) ? x : coins(x), asked = [q.unit, q.prompt, ...(q.accept || []).filter(a => String(a)[0] !== '/')].join(' '); return CASH.reduce((t, [x, re]) => (asked.includes(x) ? t.replace(re, (m, a, b) => x + (a || b)) : t), s); };
  const BEHIND = /(\d(?: ?[^\s\d,]+)?),?\s+(?:altogether|in (?:total|all)|left(?: over)?|remaining|each|exactly|only|i think|is (?:the|my) answer|is (?:right|correct))\s*[.!]?\s*$/i;   // "43 in total" has no unit "in total" (BEHIND-01)
  // "18 / 2" and "18 : 2" are 18 ÷ 2; a fraction (1/4), "Step 3: 2 more" and a sign that the question itself has between two numbers (a fraction, a ratio, a time) are not (DIVIDE-SIGN-01)
  const bySigns = (q, s) => signs(SPOKEN.slice(3).reduce((t, [re, x]) => t.replace(re, x), s).replace(/ ?\bequals\b/gi, ' =').replace(/([\d)])(?: ?[*∗] ?(?=[\d(])| ?x ?(?=\d)| x (?=\())/gi, '$1 × ').replace(/(\d) ?\/ ?(?=\d)/g, '$1/'))
    .replace(/(\d+(?:\.\d+)?|\))( ?)([/:])\2(?=(\d+(?:\.\d+)?))/g, (m, a, gap, x, b) => (x === '/' && +a < +b || new RegExp(`\\d ?${x} ?\\d`).test(signs([...above(q), q.prompt].join(' '))) ? m : a + ' ÷ '));
  /* a typed answer the way children write it: "It is 6", "six", "six dips", "minus 6", "1 / 4", "a quarter", "90 degrees", "3 metres", "9 remainder 2", "(1; 2)" (PLAIN-ANSWER-01). Practice knew most of these, the papers did not.
     A number in words is a number only with its unit or the thing that is counted behind it: not "one of them", "five or six"; nor where the words of the question are to be written in figures */
  const flat = x => lower(x).replace(/ (?:and|-|,)(?= )/g, ''), sameWords = (q, s) => (!/\d/.test(s) || /\b(?:half|halves|(?:third|quarter|fourth|fifth|sixth|eighth|tenth)s?)\b/i.test(s)) && /\S[ -]\S/.test(String(s).trim()) && flat(q.prompt).includes(flat(s)) && (/\b(?:figures|digits|numerals|in numbers)\b/i.test(q.prompt) || (inDigits(q.prompt).match(/\d+/g) || []).length < 2);   // "nine hundred and six", "2 half squares" are the question, not its answer (OWN-NUMBER-01)
  const NUMBER = /^-?\d+(?:[ /]\d+(?:\/\d+)?)?(?: (?!(?:of|that|which|who|with|is|are|has|in|on|at|from|and|or|than|more|less|side|way|by)\b)[a-z²³/°%-]+){0,3}$/i, inNumber = (q, s) => { const t = minus(saidNum(s, `${q.unit || ''} ${q.prompt || ''}`)); return (/\d/.test(s) || NUMBER.test(t)) && (q.type === 'num' || !FRACT.test(t) || FRACT.test(s) || asFraction(q, t)) ? t : s; };
  // "a quarter" is 1/4 only where 1/4 is the answer: a pattern for 4 would find its 4 in it (QUARTER-FOUR-01)
  const FRACT = /(?:(\d+) +)?(\d+) ?\/ ?(\d+)/, worth = m => (m[3] ? Number(m[1] || 0) + m[2] / m[3] : Number(m[0])), asFraction = (q, t) => { const v = worth(FRACT.exec(t)); return [...JSON.stringify([q.accept, q.blanks, q.rows, q.answer]).replace(/\\+s[*+?]?/g, ' ').replace(/\\+/g, '').matchAll(/(?:(\d+) +)?(\d+) ?\/ ?(\d+)|\d*\.\d+/g)].some(m => Math.abs(worth(m) - v) < 0.004); };
  const alone = (q, s) => s.length > 200 || q.type === 'expr' && s.includes('=') ? s : bare(q, s.replace(/,? (?:i think|is (?:the|my) answer|is (?:right|correct))\s*[.!]?\s*$/i, '').replace(/[\s,;]+$/, ''));
  const clock = (q, s) => { const d = inDigits(s), t = /\b(?:numbers|digital|figures|clock|like)\b/i.test(q.prompt) || !/(?:^|[^\d:.])\d\d?:[0-5]\d(?![\d:])/.test(JSON.stringify([q.accept, q.blanks, q.rows, q.model])) ? d : d.replace(/^(?:at )?(?:(half)|(?:a )?(quarter)|(\d\d?)(?: minutes?)?) (past|to) (\d\d?)(?!\d)/i, (m, a, b, n, w, h) => { const k = a ? 30 : b ? 15 : +n; return lower(q.prompt).includes(lower(m)) ? m : w.toLowerCase() === 'to' ? `${+h - 1 || 12}:${60 - k}` : `${h}:${k < 10 ? '0' + k : k}`; }); return t === d ? s : t; };   // "half past 3", "twenty to six", where no way of writing is asked for
  const keyUnit = (q, k) => [q.unit && '1 ' + q.unit, ...(q.accept || []), ...(q.blanks || []).flat(), String(q.model || '').split(/\bAnswer:\s*/).pop().split(/[(;,]|\. /)[0]].some(a => { const m = /^[^\da-z/]{0,3}[\d.,/ ]*\d ?([a-zµ°%].*?)\.?$/i.exec(a || ''); return !!m && unitKey(m[1]) === k; });
  const figures = (q, x) => { if (x.length > 200) return x; if (/\bratio\b/i.test(q.prompt)) x = x.replace(/(\d) to (?=\d)/gi, '$1 : '); const s = clock(q, signs(comma(thousands(alone(q, x))))), t = inNumber(q, s).replace(/(\d) ?\/ ?(?=\d)/g, '$1/').replace(/^(?:table|steps)$/.test(q.type) ? / ?; ?(?=[^(]*\))/g : / ?; ?/g, ', ').replace(/ ?& ?/g, ' and ').replace(/(\d),? (?:and |with )?(?:a )?rem(?:ainder|\.)?(?: of| is)? (?=\d)/i, (m, a) => (/\d r \d/.test(JSON.stringify([q.accept, q.blanks, q.rows])) ? a + ' r ' : m)), text = [q.lead, q.prompt, q.text].join(' '), k = unitKey((/^-?[\d /]+ (\D+)$/.exec(t) || [])[1]);
    if (!/\d/.test(s) && /\d/.test(t) && (/\b(?:figures|digits|numerals|in numbers)\b/i.test(text) && flat(text).includes(flat(s)) || PHYS.has(k) && !keyUnit(q, k) && !promptUnits(text).used.has(k))) return s;
    return FORMW.test(q.prompt) ? t : t.replace(/(\d)\.0+(?![\d.])/g, '$1').replace(/(\.\d*?[1-9])0+(?!\d)/g, '$1'); };
  const unitSign = (q, s) => s.replace(/^(-?\d[\d.,/ ]*?) ?([a-zµ°%].*)$/i, (m, n, u) => { const k = unitKey(u); return !keyUnit(q, k) ? m : /^[°%]$/.test(k) ? n + k : `${n} ${k.replace(/^([km]?)([njwav])$|^°[cf]/, (x, a, b) => (b ? a + b.toUpperCase() : x.toUpperCase()))}`; });   // only the unit of the answer itself: "10 percent" is no 10
  // q.anyOrder: the items of the answer may stand in any order, "4, 3 and 2" is read as its key "2, 3, 4" (ANY-ORDER-01)
  const listed = s => { const L = s.split(/[,;&]|\band\b/i); return (L.length > 1 ? L : s.trim().split(/\s+/)).map(x => normText(minus(x))).filter(Boolean).sort().join(); }, inOrder = (q, s) => q.accept.find(a => a[0] !== '/' && listed(a) === listed(alone(q, s))) || s;
  // "in digits", or form "digits": a number said in words is not written yet. English tells the learner so itself (IN-DIGITS-01)
  const digitsOnly = q => q.form === 'digits' || !eng(q) && !/^e\d+u/.test(q.id) && /^(?:num|short|cloze|table)$/.test(q.type) && /\bin (?:digits|figures|numerals)\b/i.test(q.prompt) && !/\b(?:or|and) (?:in )?words\b|\bwords (?:or|and)\b/i.test(q.prompt);
  function grade(q, r, inTest, asTyped) {
    if (r != null && digitsOnly(q)) { const t = JSON.stringify(r, (k, x) => (typeof x === 'string' && saidNum(x) !== x ? '' : x)); if (t !== JSON.stringify(r)) { const g = grade(q, JSON.parse(t), inTest, asTyped); if (!g.ok) g.fb = ['Write the number in digits.']; return g; } }
    if (q.type === 'short' && typeof r === 'string' && !asTyped) { const t = untask(q, r); if (/\S/.test(t) || grade(q, r, inTest, true).ok) r = t; }   // only words of the question, "A or B": marked as they stand unless that would be right (CHOICE-BACK-01)
    const calm = eng(q) || q.type === 'para' || /^e\d+u/.test(q.id) ? short : (k, x) => (typeof x === 'string' ? short(k, x).replace(NTSLIP, "$1n't") : x);
    if (r != null && JSON.stringify(r, calm) !== JSON.stringify(r)) r = JSON.parse(JSON.stringify(r, calm));
    let best = gradeAs(q, r, inTest), was = JSON.stringify(r); if (r == null) return best;
    const reread = F => { for (const f of F) { const t = JSON.stringify(r, (k, x) => (typeof x === 'string' ? f(x) : x)); if (best.ok || best.ask || best.echo || t === was) continue; const g = gradeAs(q, JSON.parse(t), inTest); if (g.ok || g.ask || g.frac > best.frac) best = g; } return best; };
    reread([s => british(q, s), s => money(q, s), ...(q.anyOrder ? [s => inOrder(q, s)] : []), ...(ms(q) && q.type === 'num' ? [s => (sameWords(q, s) ? s : inNumber(q, s)), s => s.replace(BEHIND, '$1').replace(/[\s,;]+$/, '')] : [])]); if (eng(q) || /^e\d+u/.test(q.id) || !/^(?:short|cloze|table|explain|steps|expr)$/.test(q.type)) return best;
    // the signs of the units, n't and "I think", too; an explanation has read the last two itself (told, kwSaid)
    return reread([thousands, s => comma(thousands(s)), comma, signs, ...(q.type === 'explain' && !q.says ? [s => bySigns(q, comma(s)), s => (ms(q) ? penned(q, s) : s)] : [notOut, s => told(q, s), s => alone(q, s), s => figures(q, s), s => unitSign(q, figures(q, s))])]);
  }
  // "twenty-four", "four hundred" are no "four": the pattern met a part of the number, and the number in figures does not fit (WORD-IN-WORD-01)
  const inWord = (t, fits) => !/\d/.test(t) && (t.match(new RegExp(`\\b(?:${NWORD}|thousand|million)(?:[ -](?:and )?(?:${NWORD}|thousand|million))*\\b`, 'gi')) || []).some(w => { const W = w.split(/[ -]/), n = String(saidNum(w)), as = x => t.replace(w, x); return W.length > 1 && !fits(n) && !fits(as(n)) && W.some((x, i) => x !== 'and' && (i ? [x, W.slice(i).join(' ')] : [x, W.slice(0, -1).join(' ')]).some(p => p !== w && fits(as(p)))); });
  function gradeAs(q, r, inTest) {
    const out = { ok: false, frac: 0, fb: [], answered: r != null };
    if (r == null) { out.fb.push('You haven\'t answered yet.'); return out; }
    switch (q.type) {
      case 'mcq': {
        const o = q.options[r]; out.ok = !!(o && o.ok); out.frac = out.ok ? 1 : 0; if (o && o.fb) out.fb.push(GENERIC.test(o.fb) ? whereTo(q) || o.fb : o.fb); break;
      }
      case 'multi': {
        const sel = new Set(Array.isArray(r) ? r : []),   // a malformed answer scores 0, never throws
        nOk = q.options.filter(o => o.ok).length; let good = 0, bad = 0;
        q.options.forEach((o, i) => { if (sel.has(i)) { if (o.ok) good++; else { bad++; if (o.fb) out.fb.push('✗ “' + o.t + '” – ' + o.fb); } } });
        out.ok = good === nOk && bad === 0; out.frac = Math.max(0, (good - bad) / nOk);
        if (!out.ok && good < nOk) out.fb.push(`You have chosen ${good} of the ${nOk} correct statements. Re-read each one: is it true in EVERY case?`);
        break;
      }
      case 'num': case 'scale': {
        if (typeof r.v === 'string' && r.v.length > 300) { out.fb.push('Please enter a number.'); out.answered = false; break; }
        const old = q.qn != null, calc = !old && /\d\s*[×x*·÷:+]\s*\d/i.test(String(r.v == null ? '' : r.v));
        if (ms(q) && typeof r.v === 'string' && /\d\s*\.\s*$/.test(r.v)) r = { ...r, v: r.v.replace(/\s*\.\s*$/, '') };   // "49000." has two significant figures, as 49000 has
        const inC = !old && aboutC(q), typed = (inC ? degC : signs)(minus(r.v));
        let v = ms(q) && typeof typed === 'string' && sameWords(q, typed) ? null : parseNum(typed, old), u = r.u || q.unit, raw = String(typed == null ? '' : typed).trim(), typedU = false;
        if (v == null && !(calc && /\d\s*x\s*\d/i.test(raw))) { const m = raw.match(/^(.*?\d)\s*(?!(?:or|and)\b)([a-zµ°%Ω$][a-zµ°%Ω²³\/^\d ]*)$/i); if (m && parseNum(m[1], old) != null) { v = parseNum(m[1], old); u = m[2]; raw = m[1]; typedU = true; } }   // "22 pupils", "12.5 cm": the unit typed in the box
        if (v == null) { const said = ms(q) ? numSaid(raw) : raw, g = said !== raw && said.trim() ? grade(q, { ...r, v: said }, inTest) : null; if (g && g.answered) return g;   // OWN-WORDS-01: only what could not be read at all is read again without its words
          out.fb.push(calc ? 'Work it out and type one number, not a calculation.' : 'Please enter a number.'); out.answered = false; break; }
        if (!old && /^\D?\d+,\d+$/.test(raw)) { if (/,\d{3}$/.test(raw) && !Number.isInteger(q.answer) && near(v / 1000, q.answer, Math.min(q.tol || 0, 0.0005))) v /= 1000; if (!Number.isInteger(v)) raw = raw.replace(',', '.'); }   // "1,331" for 1.331: a decimal comma
        // a unit list is shown and nothing is chosen or typed: Practice asks for it, a test gives the number its half (MARKER-NOUNIT-01)
        const noUnit = ms(q) && r.u === '' && !typedU && q.unit !== '×' && (q.units || []).length > 1 && !q.units.includes('') && !unitGiven(q);
        if (noUnit && !inTest) { out.fb.push('Now choose a unit as well.'); out.answered = false; break; }
        const uk = unitKey(u), qk = unitKey(q.unit), fam = uk !== qk && family(uk, qk);
        let vInQ = v, unitOk = !noUnit && (u === q.unit || uk === qk || (uk === '°' && qk === '°c') || oneUnit(q) && (q.units || []).includes(u));   // "8.8 degrees" for °C
        // a bare-number answer ("×", or no unit at all): a unit or count word the question itself uses is fine ("60 km/h", "22 pupils")
        const free = q.unit === '×' || !old && !q.unit;
        if (!old && free && /^\s*c\s*$/i.test(u) && /\bcents?\b/i.test(q.prompt || '')) u = 'cents';
        const pk = q.qn == null && free && u && u !== '×' ? physKey(u) : null;
        if (pk) { const pu = promptUnits(String(q.prompt || '')), low = String(q.prompt || '').toLowerCase(), w = String(u).trim().toLowerCase(), own = [...ownUnits(q, v)].filter(x => PHYS.has(x)); unitOk = pu.count ? false : pu.asked.size ? pu.asked.has(pk) : own.length ? own.includes(pk) : pu.used.has(pk) || (w.length > 2 && low.includes(w)) || (pk === '°c' && inC && !/°\s*F\b/.test(q.prompt)); }
        else if (!unitOk && free && u && u !== '×' && !(q.qn == null && String(u).trim().length < 2 && /[a-z]/i.test(u))) { const w = String(u).trim().toLowerCase(), pr = String(q.prompt || '').toLowerCase(); unitOk = pr.includes(w) || q.qn == null && ownUnit(q, v, u) || (w === '%' && /\bper ?cent/.test(pr)) || (inC && w === '°') || (w === '¢' && /\bcents?\b/.test(pr)) || (w.endsWith('s') && new RegExp('\\b' + esc(w.slice(0, -1)) + '(?![a-z])').test(pr)) || (/^(°|degrees?)$/.test(w) && /\bangles?\b|\bdegrees?\b|°|\bbearing|\bturn/.test(pr)); }
        if (!unitOk && !old && u && u !== '×') { const k = rateKey(u, inC); unitOk = !!k && ratesAsked(q).has(k); }
        // things that are counted, with more or fewer of their words ("6 oxygen atoms" for "atoms"), and a unit as the solution writes it out ("11 percentage points", "4.8 mm per day"). Never one physical unit for another: "28 N" is no moment (OWN-UNIT-01)
        if (!unitOk && !old && !free && u) { const w = String(u).trim().toLowerCase(), Q = String(q.unit).toLowerCase(), things = !PHYS.has(uk) && !PHYS.has(qk);
          unitOk = things && (w.endsWith(' ' + Q) || Q.endsWith(' ' + w)) && w.split(' ').every(x => Q.includes(x) || String(q.prompt || '').toLowerCase().includes(x)) || (things || uk.startsWith(qk + '/')) && ownUnit(q, v, u); }
        // another unit of the same quantity is converted (µm/mm/cm always; others unless the question asks for its unit or a conversion)
        const conv = !unitOk && ((LEN[u] && LEN[q.unit]) || (fam && !/\bconvert|\bchange\b/i.test(q.prompt) && !new RegExp('\\bin\\s+' + esc(String(q.unit)) + '(?![a-z])', 'i').test(q.prompt)));
        if (conv) vInQ = LEN[u] && LEN[q.unit] ? v * LEN[u] / LEN[q.unit] : v * fam[uk] / fam[qk];
        const acc = accuracy(q), rnd = acc.dp != null ? +vInQ.toFixed(acc.dp) : acc.sf != null ? +vInQ.toPrecision(acc.sf) : null;
        const hit = x => [q.answer].concat(q.accept || []).some(a => near(x, Number(a), q.tol));   // accept: other right values
        if (hit(vInQ) || (rnd != null && !conv && hit(rnd))) {
          const over = !conv && (acc.dp != null ? dpOf(raw) > acc.dp || /\//.test(raw) : acc.sf != null && sfOf(raw) > acc.sf);
          const f = numForm(q), fm = raw.match(/(\d+)\s*\/\s*(\d+)\s*$/);
          const formBad = f === 'ordinary' ? TEN.test(raw) : f === 'standard' ? !/^\s*[-−]?\s*[1-9](?:[.,]\d+)?\s*(?:[×x*·]|\\times)\s*10\s*[\^⁰¹²³⁴⁵⁶⁷⁸⁹⁻]/i.test(raw) : f === 'decimal' ? /\//.test(raw) : (f === 'fraction' || f === 'simplest') && !Number.isInteger(vInQ) ? !fm || (f === 'simplest' && gcd(+fm[1], +fm[2]) !== 1) : false;
          if (over || !hit(vInQ)) { out.frac = 0.5; out.accErr = true; out.fb.push(`Your working value is right, but round it to ${acc.dp != null ? acc.dp + ' decimal place' + (acc.dp === 1 ? '' : 's') : acc.sf + ' significant figure' + (acc.sf === 1 ? '' : 's')}${acc.dp === 0 ? ' (a whole number)' : ''}.`); }
          else if (formBad) { out.frac = 0.5; out.formErr = true; out.fb.push(q.formFb || (f === 'ordinary' ? 'The value is right. Write it out as an ordinary number, without a power of ten.' : f === 'standard' ? 'The value is right. Write it in standard form: a number from 1 up to 10, times a power of ten.' : f === 'decimal' ? 'The value is right. Write it as a decimal, as the question asks.' : f === 'simplest' ? 'The value is right. Give the fraction in its simplest form: divide the top and bottom by their highest common factor.' : 'The value is right. Write it as a fraction, as the question asks.')); }
          else if (unitOk || conv) { out.ok = true; out.frac = 1; if (conv) out.fb.push(`Correct (unit converted: ${v} ${u} = ${numShow(vInQ)} ${q.unit}).`); }
          else { out.frac = 0.5; out.unitErr = true; out.fb.push(noUnit ? 'The value is right. Choose its unit as well.' : q.unitFb || `The value is right but the unit is not. What unit is this quantity measured in?`); }
          break;
        }
        const e = (q.errs || []).find(e => near(v, e.v, 1e-6) || near(vInQ, e.v, 1e-6));
        if (e) { out.fb.push(e.fb); out.divErr = q.type === 'scale'; }
        else if (q.type === 'scale') out.fb.push('Not quite. Step 1: find the two numbered marks nearest the liquid level. Step 2: count the small spaces between them. Step 3: how many mL is each space worth?');
        else out.fb.push(q.hint || 'Not quite. Write the method first, substitute the numbers, then check the answer makes sense.');
        if (!unitOk && !conv) out.fb.push(q.unitFb || 'Check the unit as well.');
        break;
      }
      case 'label': {
        const keys = Object.keys(q.spots); let good = 0;
        keys.forEach((k, i) => {
          const want = q.spots[k], got = r[k];
          if (got === want) { good++; return; }
          const cf = q.confuse || {}; const key = Object.keys(cf).find(c => { const [a, b] = c.split('|'); return (a === want && b === got) || (a === got && b === want); });
          out.fb.push(`Position ${i + 1}: ` + (got ? (key ? `you have mixed up “${got}” and “${want}”. ${cf[key]}` : `“${got}” is not in the right place. Where is this position on the diagram, and what job does that part do?`) : 'not labelled yet.'));
        });
        out.frac = good / keys.length; out.ok = good === keys.length; out.detail = `${good}/${keys.length} positions correct`; break;
      }
      case 'order': {
        let good = 0; q.items.forEach((it, i) => { if (r[i] === it) good++; });
        out.frac = good / q.items.length; out.ok = good === q.items.length;
        if (!out.ok) out.fb.push(`${good}/${q.items.length} in the right place. What must come first? Start there, then look for the next one.`); break;
      }
      case 'match': {
        let good = 0; q.pairs.forEach(p => { if (r[p.l] === p.r) good++; else if (r[p.l]) out.fb.push(`“${p.l}” is not matched correctly.`); });
        out.frac = good / q.pairs.length; out.ok = good === q.pairs.length; out.detail = `${good}/${q.pairs.length} pairs correct`; break;
      }
      case 'explain': {
        const now = ms(q), txt = told(q, now ? quiet(q, r) : String(r || '')), txt2 = mend(q, txt.replace(/[−–]/g, '-').replace(/(\d)\.(?=\s|$)/g, '$1')), listed = p => !!p.nums && numsOk(p.nums, txt);
        const said = q.says && saysOnly(q.says, String(r || '')), as = said ? '' : repeats(q, quiet(q, r)), echo = as === 'echo', all = said ? said.hits : q.rubric.map(p => !echo && listed(p) || !echo && (p.kw || []).some(k => kwSaid(q, k, [txt, txt2], now && p))),
          // a decision alone: the point it decides. Without such a point (or with a choice, or two decisions) the first one it meets, if there are more to earn
          by = w => q.rubric.findIndex(p => (p.kw || []).some(k => kwSaid(q, k, [w, w], now && p))), one = !as || echo ? -1 : by({ said: 'yes', not: 'no' }[as] || as), open = () => (q.need > 1 || !/\b(?:explain|why|how|reason|show)\b/i.test(q.prompt)) && /^(?:said|not)$/.test(as) && (yesno(q).length > 1 || yesno(q).some(c => /\bor\b/i.test(c)) || by('yes') < 0 && by('no') < 0),
          hits = !as || echo ? all : all.map((h, i) => i === ((one < 0 || !all[one] && (yesno(q).length > 1 || yesno(q).some(c => /\bor\b/i.test(c)))) && open() ? all.indexOf(true) : one));   // txt2: typed minus as -, a sentence's full stop after a number dropped
        const n = hits.filter(Boolean).length; out.hits = hits; if (as) out.echo = true;   // read once: written with other signs these would no longer be the words of the question
        out.frac = Math.min(1, n / q.need); out.ok = said ? said.ok : n >= q.need;
        if (said && !out.ok && !said.wrong) out.ask = true;
        else if (said && said.wrong && said.fb.length) out.fb.push(...said.fb);
        else if (echo) { out.fb.push('These are the words of the question. Now say why, in your own words.'); }
        else if (!said && !q.brief && !q.rubric.some(listed) && String(r || '').trim().split(/\s+/).reduce((n, w) => n + (/\d/.test(w) && w.match(/\d+(?:[.,/]\d+)*|[a-z]+|[=+×÷*<>≤≥−-]/gi).length || 1), 0) < (inTest ? 3 : 6)) {   // brief: an exam part marked point by point (a few words can score). A Unit Test gives no second try: "Divide 42 by 6" says it (EXPLAIN-SHORT-01)
         out.ok = false; out.frac = 0; out.fb.push('Your answer is too short – write full sentences using “because” or “so”.'); }
        else if (!out.ok) out.fb.push(`You have ${n} of the ${q.need} points needed. Missing point: ` + q.rubric.filter((p, i) => !hits[i]).map(p => p.pt).slice(0, 1).join(' '));
        if (!said && out.ok && q.follow) { out.ok = false; out.ask = true; }   // a pause question of a film: the key words are there; what is said with them, the learner chooses (KEY-WORDS-01)
        break;
      }
      case 'para': {
        // paragraph answer: length rules first, then the mark scheme (keyword fallback; the server can mark with AI)
        // the task typed above the text does not count (skip: how its sentences begin), and nobody needs more than 4,000 characters, 700 words: the patterns must not meet a whole book (PARA-TIME-01)
        const said = String((r && typeof r === 'object' ? r.text : r) || ''), typed = untask(q, said), last = q.skip ? [...typed.matchAll(toRe(q.skip, 'gi'))].pop() : null, own = last ? typed.slice(last.index + last[0].length).replace(/^[^.!?\n]*[.!?]?/, '') : typed, txt = own.slice(0, 4000);
        const st = paraStats(own); out.stats = st;
        const copy = typed !== said && !/[a-z]{2}/i.test(txt) || /\w/.test(txt) && !freshWords(q, txt) && [(q, t) => repeats(q, t) === 'echo', piece].some(f => f(q, txt) && !f(q, q.model));   // "Put these words in order" is answered with the words of the task
        if (copy || !txt.trim()) { out.answered = false; if (copy) out.echo = true; out.fb.push(copy ? 'These are the words of the task. Now write your own text.' : 'Write your answer in the box.'); break; }
        const [sMin] = q.sentences || [1], wMin = q.minWords || 0;
        // too short: practice asks for more before marking (answered = false); a test still credits what is there
        if (st.words < wMin || st.sentences < sMin) { out.short = true; out.answered = false;
          out.fb.push(`Your answer needs at least ${sMin} sentence${sMin > 1 ? 's' : ''}${wMin ? ` and ${wMin} words` : ''}. You have ${st.sentences} and ${st.words}.`); }
        const lang = !eng(q) || st.words >= wMin * 0.6;   // the language of a text far shorter than the task asks for earns nothing
        const txts = [txt, longForms(txt), ...(eng(q) ? [mend(q, txt), txt.normalize('NFD').replace(/[\u0300-\u036f]/g, '')] : [])], hits = q.rubric.map(p => (p.kw || []).some(k => k === '@neat' ? lang && neat(txt) : k === '@clean' ? lang && st.words > 5 && slips(txt) < 2 : /^@words \d+$/.test(k) ? st.words >= Number(k.slice(7)) : kwHit(q, k, txts)));
        const ai = r && typeof r === 'object' && Array.isArray(r.ai) && r.ai.length === q.rubric.length ? r.ai.map(Boolean) : null;
        // q.topic: words of the task itself; keywords alone gave full marks to a paragraph about something else (at least q.topicMin of them, else 1)
        // a text with one topic word that earns every one of four or more points is on the task (a good answer without the noun we expected got 0)
        const on = (q.topic || []).filter(k => kwHit(q, eng(q) ? `\\b(?:${k})\\b` : k, txts)).length, all = q.rubric.length > 3 && hits.every(Boolean);
        const off = !ai && (q.topic || []).length > 0 && on < (q.topicMin || 1) && !(on && all); if (off) out.off = true;
        const use = off ? hits.map(() => false) : ai || hits; const n = use.filter(Boolean).length; const need = q.need || q.rubric.length;
        out.hits = use; out.via = ai ? 'ai' : 'keywords'; out.frac = Math.min(1, n / need); out.ok = n >= need;
        out.detail = `${n}/${q.rubric.length} marking points`;
        if (out.short) out.ok = false;
        else if (off) out.fb.push('Your writing is not about this task yet. Read the task again: what must you write about?');
        else if (!out.ok) out.fb.push(`You have ${n} of the ${need} points needed. Missing: ` + q.rubric.filter((p, i) => !use[i]).map(p => p.pt).slice(0, 2).join('; ') + '.');
        break;
      }
      case 'grid': {
        const tick = isTick(q); let good = 0, tot = 0;
        q.rows.forEach((row, ri) => {
          if (tick) row.a.forEach((a, ci) => { tot++; if ((r[ri] || [])[ci] === a) good++; });
          else { tot++; if ((r[ri] || [])[0] === row.a[0]) good++; else if ((r[ri] || [])[0]) out.fb.push(`Row “${row.l}” is not right. Which feature decides the column it belongs in?`); }
        });
        out.frac = good / tot; out.ok = good === tot; out.detail = `${good}/${tot} cells correct`;
        if (!out.ok && tick) out.fb.push(`${good}/${tot} cells correct. Look at one row at a time and decide about each box.`); break;
      }
      case 'table': {
        let good = 0, tot = 0;
        q.rows.forEach((row, ri) => row.forEach((c, ci) => { if (c && typeof c === 'object') { tot++; const raw = (r[ri] || {})[ci];
          if (typeof c.ans === 'string') { const w = x => String(x || '').trim().toLowerCase().replace(/[,;]/g, ' ').replace(/\s+/g, ' ').replace(/^(a|an|the) /, '').replace(/[.!]$/, ''), d = x => w(x).replace(/ /g, '');
            if (glue(w(raw)) === glue(w(c.ans)) || (/^(yes|no)$/i.test(c.ans) && w(raw).split(' ')[0] === w(c.ans) && !/\b(yes|no)\b/.test(w(raw).split(' ').slice(1).join(' '))) || (/^[\d ./-]+$/.test(w(c.ans)) && d(raw) === d(c.ans)) || ((!/\d/.test(c.ans) || c.ans[0] === '/') && typedOk(w(raw), [c.ans], q.strict, q.qn == null) && (eng(q) || slipWords(q, w(raw), [c.ans])))) good++; }   // "a habitat." = "habitat"; stem-and-leaf leaves "3, 3, 6" = "3 3 6" = "336"
          else { const v = wordNum(String(raw == null ? '' : raw)) >= 0 ? parseNum(raw, q.qn != null) : parseNum(String(raw == null ? '' : raw).replace(/(\s*(°\s*c|(?!(?:and|or)\b)[a-zµΩ°%$£€][a-zµΩ²³\/ ^]*[23]?))?\s*\.?$/i, ''), q.qn != null); if (v != null && near(v, c.ans, c.tol || 1e-9)) good++; } } }));   // "46 cm³", "70 °C" = the number
        out.frac = good / tot; out.ok = good === tot; out.detail = `${good}/${tot} cells correct`;
        if (!out.ok) out.fb.push(q.hint || 'Find the pattern between the columns in the complete rows, then apply it to the blank cells.'); break;
      }
      case 'graph': {
        const want = new Set((q.plot || q.pts).map(p => p.join(','))), got = new Set((r.pts || []).map(p => p.join(',')));
        let good = 0, extra = 0; got.forEach(k => want.has(k) ? good++ : extra++);
        const plotFrac = Math.max(0, (good - Math.max(0, got.size - want.size)) / want.size);   // a wrong point in place of a right one costs that point once; only points beyond the number asked for count against
        let fOk = true; if (q.follow) { const o = q.follow.options[r.f]; fOk = !!(o && o.ok); if (o && !o.ok && o.fb) out.fb.push(o.fb); if (r.f == null) out.fb.push('Please answer the question about the trend shown by your graph.'); }
        out.frac = q.follow ? (plotFrac * 0.5 + (fOk ? 0.5 : 0)) : plotFrac; out.ok = plotFrac === 1 && fOk;
        if (plotFrac < 1) out.fb.push(`Correct points: ${good}/${want.size}${extra ? `, ${extra} extra point(s)` : ''}. For each row of the table: go along the x-axis to the value, then up to the y value.`); break;
      }
      case 'say': case 'repeat': { out.ok = !!(r && r.ok); out.frac = out.ok ? 1 : 0; out.answered = !!(r && r.tries); break; }
      case 'short': {
        const txt = String(r || ''); if (!txt.trim()) { out.answered = false; out.fb.push('Type your answer in the box.'); break; }
        const said = q.says && saysOnly(q.says, txt); out.ok = said ? said.ok : typedOk(txt, q.accept, q.strict, ms(q)) && slipWords(q, txt, q.accept) || shortEq(q, txt) || /^e\d/.test(q.id) && typedOk(noName(q, txt), q.accept, q.strict, ms(q)) || eng(q) && (typedOk(mend(q, txt), q.accept, true) || typedOk(txt.replace(/\bcan['’]t\b/gi, 'can not').replace(/\bwon['’]t\b/gi, 'will not').replace(/n['’]t\b/gi, ' not'), q.accept, true) || within(q, txt) || within(q, mend(q, txt))); if (out.ok && other(q, normText(txt)) && !typedOk(txt, q.accept, true)) out.ok = false;
        const mine = ms(q) && !said, own = mine ? bare(q, txt) : txt, fits = (t, x = q) => typedOk(t, x.accept, x.strict, true) || shortEq(x, t) || inUnit(x, t), back = mine && (out.ok = out.ok || fits(core(own, fits))) && takenBack(q, own, fits, txt); if (back) out.ok = false;
        // two answers that shut each other out ("O positive is O negative", "steel and aluminium"): Practice and films ask which one is meant, and no try is used (TWO-ANSWERS-01). q.one: lists of patterns, an answer holds one of each list (the letters, the signs
        // of blood groups); in an answer that is right so far, what is denied and the reason behind it do not count
        const seen = out.ok ? core(txt, fits).replace(CUT, ' ') : txt;
        if (mine && !inTest && (typeof back === 'string' || (q.one || []).some(L => L.filter(p => new RegExp(p, 'i').test(seen)).length > 1))) { out.ok = out.answered = false; out.fb.push('You named more than one answer. Type only the one you mean.'); break; }
        // in Unit Tests, too: tried with their keys on the staging server on 26 Dec 2026, 64,747 wrong answers, none taken
        if (mine && !out.ok && !back) out.ok = around(q, txt, t => { const o = bare(q, t); return (fits(t) || fits(o)) && !takenBack(q, o, fits, t); });
        if (out.ok && eng(q) && /\S\s+or\s+\S/i.test(txt) && !/(?:\b(?:not?|nobody|nothing|never|without|cannot)\b|n['’]t\b).*\sor\s/i.test(txt) && txt.trim().split(/\s+/).length < 9 && !(q.accept || []).some(a => normText(a) === normText(txt))) out.ok = one(txt).split(/\s+or\s+/i).every(h => grade(q, h, true).ok);   // "sweets or a pencil" is a guess: each half must be right ("nobody shouted or ran" is not)
        if (out.ok && !eng(q) && either(q, txt) && lower(q.prompt).includes(lower(txt)) && !(q.accept || []).some(a => normText(a) === normText(txt))) out.ok = false;   // nothing but both sides of the choice (CHOICE-COPY-01)
        if (out.ok && !eng(q) && q.type === 'short' && !(q.accept || []).some(a => normText(a) === normText(txt)) && inWord(txt, t => typedOk(t, q.accept, q.strict, ms(q)))) out.ok = false;
        const rightOne = plainOf(q.accept) || String(q.model || '').split(/\bAnswer:\s*/).pop();
        if (out.ok && !eng(q) && (tooMany(txt, rightOne) || notQuite(q, txt, rightOne, q.accept || [], t => gradeAs(q, t, inTest).ok))) out.ok = false;
        out.frac = out.ok ? 1 : 0;
        if (!out.ok && said) { out.ask = !said.wrong; out.sure = said.sure; out.fb.push(said.wrong ? said.fb[0] : q.hint); }
        else if (!out.ok) { const key = plainOf(q.accept), n = mine && /\d/.test(key) && !NOT1.test(own) && inDigits(own).match(/[-−]?\d(?:[\d.,]*\d)?/g) || [], m = (q.mis || []).find(x => [txt, own, back, n.length === 1 && n[0]].some(t => typeof t === 'string' && typedOk(t, x[0], true))); out.fb.push(m ? m[1] : q.hint || (/\d/.test(key) && !/[a-z]{4}/i.test(key) ? 'Not quite. Read the question again and check each number.' : 'Not quite. Check the key word from the topic and its spelling.')); } break;   // "9:25", "1, 2, 3, 6" have no key word; "in", "won't" and the label C have no number
      }
      case 'expr': {
        let txt = exprClean(r, q); if (!txt) { out.answered = false; out.fb.push('Type your answer in the box.'); break; }
        if (!/x/i.test(q.vars || 'xyz')) txt = txt.replace(/x/gi, '*');   // no x in this expression: "n x (n + 1)" means times
        const f = exprFn(txt); if (!f) { out.fb.push(/=/.test(txt) ? 'Write the expression only, with no letter and equals sign in front of it.' : 'Check how you typed it: use x^2 for x², * or nothing for ×, / for ÷ and brackets ( ).'); break; }
        const same = exprSame(txt, q.expr, q.vars); const compact = txt.toLowerCase().replace(/[−–]/g, '-').replace(/÷/g, '/').replace(/\s+/g, '').replace(/([\d)])[*·×](?=[a-z(])/g, '$1');
        const fOk = (q.must || []).every(re => new RegExp(re, 'i').test(compact)) && !(q.mustNot || []).some(re => new RegExp(re, 'i').test(compact)) && formOk(q, compact);
        out.ok = same && fOk; out.frac = out.ok ? 1 : 0; if (same && !fOk) out.formErr = true;
        if (same && !fOk) out.fb.push(q.formFb || ({ expanded: 'Your answer has the right value, but the question asks you to expand: write it without brackets.', factorised: 'Your answer has the right value, but the question asks you to factorise: write it as a number or letter times a bracket.', simplified: oneTerm(String(q.show || q.expr).replace(/\s+/g, '')) ? 'Your answer has the right value, but it is not simplified yet: write one number and every letter only once.' : 'Your answer has the right value, but it is not simplified: collect the like terms into as few terms as possible.' })[exprForms(q).find(f => !formOk({ ...q, form: f }, compact))] || 'Your answer has the right value but is not in the form asked for. Read the question again.');
        else if (!same) out.fb.push(q.hint || 'Not quite. Check each step: signs, brackets and like terms.');
        break;
      }
      case 'steps': {   // show your working: r = { w: [lines], v: final answer, why: option index }
        if (r && r.v != null) r = { ...r, v: minus(saidNum(r.v, `${q.unit || ''} ${q.prompt || ''}`)) }; const typed = String(r.v == null ? '' : r.v); if (q.qn == null && r && q.unit === '°C' && r.v != null) r = Object.assign({}, r, { v: degC(r.v) });
        const cur = x => String(x == null ? '' : x).replace(/(^|=)(\s*)[-−–]\s?[$£€¥₹]\s?(?=\d)/g, q.qn == null ? '$1$2-' : '$&').replace(/(^|=)\s*(?:[A-Z]{1,3}|[$£€¥₹])\s?(?=\d)/g, '$1');   // "Q116", "USD 40": a currency before the number
        const sent = x => String(x).replace(/^[^\d=]*?\b(?:is|are|was|were|costs?|equals|needs|gives|makes|takes)\s+(?=(?:about\s+)?[$£€¥₹]?\s?-?\d)/i, '');   // "The atlas costs $15": a sentence with no number before its verb
        // a full stop at the end ("36 cm.", "$2.80.") and a one-number sentence ("The sunflower grew 36 cm") are the same answer (MARKER-STEPS-STOP-01)
        const tidy = x => { x = String(x).replace(/[−–](?=\s?[$£€¥₹]?\s?[\d.])/g, '-').replace(/\s*[.!]+\s*$/, ''); const nums = x.match(/-?\d+(?:[.,]\d+)*/g) || [];
          return nums.length === 1 && !/=/.test(x) && !/\b(not|no|never|isn'?t|aren'?t)\b/i.test(x) ? x.replace(/^[^\d=]*?(?=[$£€¥₹]?\s?-?\.?\d)/, m => /\b(about|approx\w*|around|roughly)\s*$/i.test(m) ? m : '') : x; };
        // words after the number, however many: "27 small cubes have no coconut", "64 percent of the children" (MARKER-STEPS-TAIL-01); not when they change its value ("2 and a half", "7 twelfths")
        const tail = x => { const p = String(x).split('='), m = p[p.length - 1].match(/^\s*([$£€¥₹]?\s?-?(?:\d+\s+(?=\d+\s*\/))?\d+(?:[.,]\d+)*(?:\s*\/\s*\d+)?\s*[°%]?)\s*([a-z][^\d=]*)$/i);
          return m && !/^(and|or|to|half|halves|quarters?|thirds?|fifths?|sixths?|sevenths?|eighths?|ninths?|tenths?|elevenths?|twel(f|v)ths?|hundredths?|thousandths?|hundred|thousand|million|billion|dozen)\b|\b(not|never|wrong|isn'?t|aren'?t)\b/i.test(m[2]) ? [...p.slice(0, -1), m[1]].join('=') : x; };
        r = { ...r, v: r.v == null ? r.v : tail(cur(sent(tidy(q.qn == null ? cur(r.v) : r.v))).replace(/^\s*(?!about\b|approx\w*\b|around\b|roughly\b|not\b|never\b|isn'?t\b)[a-z]+(\s+[a-z]+)?\s+(?=-?\d)/i, '')) };   // "week 25", "wall 27": a label before the number
        const pi = x => x.replace(/(\d)\s*π/g, '$1*π').replace(/π/g, '(3.14159265)');   // "2 × π × 1.55", "2π"
        const lines = (Array.isArray(r.w) ? r.w : []).map(cur).map(pi).filter(x => x.trim()), last = String(r.v == null ? '' : r.v).split('=').pop(), v = /\d\s+(?:and|or|to)\b/i.test(last) ? null : parseNum(last.replace(/[°%$£€¥₹]|(\s*[a-zµΩ]+){1,3}(\^?[23²³])?(\s*(\/|per)\s*[a-zµΩ]+(\^?[23²³])?)?\s*$/gi, ''), q.qn != null);
        if (v == null && !lines.length) { out.answered = false; out.fb.push('Write your working and your answer.'); break; }
        // the answer box may hold the last line of working ("216 - 175 = 41"): its value is after the last =
        // working lines: a label ("P:"), x for times ("4 x 12"), mixed numbers ("6 8/20"), inequalities ("12n ≤ 126") and lists ("36, 72, 108")
        const vals = []; lines.forEach(l => l.replace(/(^|[^\d.])(\d{1,3})((?:[ \u00a0\u202f]\d{3})+)(?![\d\/.])/g, (m, p, a, b) => p + a + b.replace(/\D/g, '')).replace(/^\s*[a-z][a-z ]{0,20}:\s*/i, '').replace(/(\d)\s*[x×]\s*(?=[\d(])/gi, '$1*').replace(/(^|[^\d.\/])(\d+)\s+(\d+)\s*\/\s*(\d+)/g, '$1($2+$3/$4)').split(/=|≤|≥|<|>|⩽|⩾|,\s+|\s+and\s+/i).flatMap(x => (/\d\s*:\s*\d/.test(x) ? [x, x.replace(/:/g, '/')] : [x])).forEach(side => { const f = exprFn(side.replace(/[°%$£€]/g, '').replace(/\s*(mm|cm|km|m|kg|g|mg|ml|l|litres?|liters?|ha|hectares?|s|h|min|hours?|minutes?|seconds?|cents?|dollars?)(\^?[23²³])?\s*$/i, '')); const x = f ? f({}) : NaN; if (isFinite(x)) vals.push(x); else if (!/[=<>≤≥]/.test(side)) (side.match(/-?\d+(?:\.\d+)?/g) || []).forEach(n => vals.push(Number(n))); }));   // "41 tonnes removed": a worded line still shows its value
        const has = x => vals.some(y => near(y, x, q.mtol != null ? q.mtol : q.tol));   // mtol: method values may need a tighter tolerance than the answer (MARKER-007)
        let best = 0, bm = -1; (q.methods || []).forEach((m, i) => { const f = m.filter(has).length / m.length; if (f > best) { best = f; bm = i; } });
        const pct = v != null && Math.abs(q.answer) < 1 && /%\s*$/.test(String(r.v));   // "11.8%" for an answer of 0.118
        const fin = v != null && (near(v, q.answer, q.tol) || (pct && near(v / 100, q.answer, q.tol))) && !notQuite(q, typed, '' + q.answer, [], t => gradeAs(q, { ...r, v: t }, inTest).ok), whyOk = !q.why || r.why === q.why.ok;
        out.work = { method: bm, frac: best, lines: lines.length };
        if (fin) { out.ok = whyOk; out.frac = whyOk ? 1 : 0.75; if (!whyOk) out.fb.push('Your answer is right. Check the reason you chose.');
          else if (!lines.length) out.fb.push('Right answer. Next time write your steps too: in a test, right steps still earn marks when the final answer slips.'); break; }
        out.frac = q.pts > 1 ? best * (q.pts - 1) / q.pts : Math.round(best * 50) / 100;   // a wrong answer keeps the method marks: all but the answer mark for a full method (M2 A0 of 3), less for part of it; practice items (no marks) keep half
        // follow-through: q.ft is the last step as an expression in a ("a * 4"); a wrong earlier value carried through correctly keeps all but one mark
        const ftf = q.ft && v != null && exprFn(q.ft); if (ftf && vals.some(a => !near(a, v, 1e-9) && near(ftf({ a }), v, q.tol))) { out.ft = true; out.frac = Math.max(out.frac, q.pts > 1 ? (q.pts - 1) / q.pts : 0.5); }
        const t = v != null && (q.traps || []).find(t => near(v, t.v, 1e-6)); if (t) { out.fb.push(t.fb); out.trap = t; }
        else if (out.ft) out.fb.push('Your last step is right for the value you found, but that value is wrong (follow-through mark). Check your first steps.');
        else out.fb.push(best > 0 ? 'Part of your working is right. Check each line and your final answer.' : (q.hint || 'Not quite. Which fact or rule do you need first?'));
        break;
      }
      case 'cloze': {
        const a = gapsTyped(q, r); if (!a.some(x => String(x || '').trim())) { out.answered = false; out.fb.push('Type a word in each gap.'); break; }
        const hits = clozeHits(q, a); const good = hits.filter(Boolean).length;
        out.hits = hits; out.frac = good / q.blanks.length; out.ok = good === q.blanks.length; out.detail = `${good}/${q.blanks.length} gaps correct`;
        if (!out.ok) { const m = (q.mis || []).find(x => a.some((v, i) => !hits[i] && typedOk(v, x[0], true))); out.fb.push(m ? m[1] : q.hint || 'Read the whole sentence again. Which word makes it true?'); } break;
      }
      case 'sim': {
        const t = r.trials || []; const objs = new Set(t.map(x => x.obj));
        const countsOk = t.length >= 2 && t.every(x => { const exp = SCOPE_COUNT[x.obj]; const v = parseNum(x.count); return v != null && Math.abs(v - exp) <= Math.max(1, exp * 0.2); });
        const conclOk = r.concl === 'fewer';
        out.ok = objs.size >= 2 && countsOk && conclOk && !!r.pred; out.frac = out.ok ? 1 : (objs.size >= 2 ? 0.3 : 0) + (countsOk ? 0.3 : 0) + (conclOk ? 0.4 : 0);
        if (objs.size < 2) out.fb.push('You need at least 2 trials with 2 DIFFERENT objective lenses to compare.');
        if (t.length >= 2 && !countsOk) out.fb.push('Count again: count the cells sitting on the red line, from the left edge to the right edge of the field of view.');
        if (r.concl && !conclOk) out.fb.push('Compare your results table: when the magnification goes UP, does the number of cells on the red line go up or down?');
        break;
      }
    }
    return out;
  }
  /* '@neat', a point of a writing task in a Progress Check paper: sentences start with a capital letter and end with . ! or ?, "I", days and months have a capital letter and
     short forms have their apostrophe. One slip is let through; a short line (greeting, name, title) and a goodbye at the end need no full stop, words after "…!" do not need a capital. */
  const BYE = /^(?:from|love|yours|best|kind|warm|bye|goodbye|see you|your|regards|thanks|thank you|cheers|hugs|take care)\b/i;
  function neat(txt) {
    let n = 0, bad = 0; const t = String(txt || '').replace(/[‘’]/g, "'").replace(/[“”]/g, '"').replace(/\b(?:monday|tuesday|wednesday|thursday|friday|saturday|sunday|january|february|april|june|july|august|september|october|november|december|english|french|spanish|german|chinese|japanese|korean|vietnamese)s?\b|\bi\b(?!\.)|\b(?:im|ive|dont|doesnt|didnt|cant|couldnt|wasnt|werent|isnt|arent|wont|wouldnt|shouldnt|havent|hasnt|hadnt|thats)\b/g, () => { bad++; return 'X'; });   // X: a small "i" at the start is one slip, not two
    t.split(/\n+/).map(x => x.trim()).filter(Boolean).forEach(l => { const S = l.replace(/([.!?]+["')]*)\s+/g, '$1\u0001').split('\u0001').filter(Boolean);
      S.forEach((x, i) => { n++; if (!/^["'(]*[A-Z0-9]/.test(x) && !(i && /["']$/.test(S[i - 1]))) bad++;
        if (!/[.!?]["')]*$/.test(x) && !(x.split(/\s+/).length < 7 && (S.length === 1 || i === S.length - 1 && BYE.test(x)))) bad++; }); });   // "Thanks, Leo" at the end needs no full stop either
    return n > 1 && bad < 2;
  }
  /* '@clean': the common grammar mistakes of learners that a pattern can see ("we was", "he go", "didn't went", "more better", "a old man"); one is let through */
  const JOIN = "but|because|so|then|that|when|if|where", CL = `(?:^|[.!?,;:\\n]\\s*|\\b(?:and|${JOIN})\\s+)`, CL1 = `(?:^|[.!?,;:\\n]\\s*|\\b(?:${JOIN})\\s+)`;   // CL1 without "and": "my mum and my dad like …" is right
  const PAST = 'went|saw|came|took|got|found|gave|ate|made|knew|bought|was|were|had|did|ran|told|said|fell|broke|wrote|drank|swam|slept|felt|left|thought|began', NUM = 'two|three|four|five|six|seven|eight|nine|ten';
  const ONE = 'mum|dad|mother|father|brother|sister|friend|man|woman|boy|girl|dog|cat|teacher|grandma|grandpa|grandmother|grandfather|aunt|uncle|cousin|coach|driver|guide|neighbour', MANY = 'teachers|friends|parents|children|people|boys|girls|animals|dogs|cats|students|pupils|kids|men|women|books|games|shoes|trees|flowers|houses|cars|birds|brothers|sisters';
  const BASE = 'have|go|like|love|want|need|live|play|say|think|make|take|come|get|eat|see|know|look|work|help|walk|run|ask|use|buy|give|find|feel|start|open|teach|speak|talk|call|sleep|write|sit|stand|drink|cook|clean|sing|dance|learn|study|carry|bring|leave|keep|show|tell|stay|wear|drive|win|lose|finish|enjoy|hate|become|believe|laugh|smile|cry|swim|jump|fly|visit|travel|watch|wait|try|hope|remember|forget|arrive|begin|break|fall|mean|seem|happen|change|listen|follow|spend|send|pay|meet|hold|catch|throw|draw|paint|push|pull|grow';
  const SLIP = [`\\b(?:we|you|they) was\\b`, `${CL}(?:he|she|it|everybody|everyone|nobody|no one) (?:${BASE})\\b`, `${CL1}(?:my|the|his|her|our|a) (?:\\w+ )?(?:${ONE}) (?:${BASE})\\b`, `(?:\\w+ ){3}(?!(?:${ONE}|${MANY}|i|me)\\b)\\w+ and (?:my|the|his|her|our) (?:${ONE}) (?:${BASE})\\b`, `${CL}(?:(?:the|my|our|their|his|her|many|some|most|all|other|these|those|${NUM}) (?:\\w+ )?)?(?:${MANY}) (?:is|was|has)\\b`,
    `(?:^|[.!?,;:\\n]\\s*|\\b(?!of\\b)\\w+ )(?:i|we|you|they) has\\b`, `${CL1}(?:he|she|it) are\\b`, `${CL}(?:(?:the|my|our|their|his|her|many|some|most|all|other|these|those|${NUM}) (?:\\w+ )?)?(?:${MANY}) (?:goes|likes|loves|wants|needs|lives|plays|says|thinks|makes|takes|comes|gets|eats|sees|knows|looks|works|helps|walks|runs)\\b`,
    `\\b(?:every|each) (?!day|time|week|year|month|morning|evening|night|summer|weekend|other|one\\b)\\w+ (?:${BASE})\\b`, `(?:^|[.!?,;:\\n]\\s*|\\b(?!(?:year|class|grade|stage|unit|room|number|team)\\b)\\w+ )(?:${NUM}|many|several|twenty|thirty|forty|fifty|a hundred|\\d\\d?) (?:student|teacher|friend|book|animal|boy|girl|car|dog|cat|tree|flower|house|game|photo|thing|place|pupil|question|idea|bird|apple|floor|room|window|chair|page|lesson|player|picture|song|shop|bag|ticket|word|rule|reason|problem|mistake|(?:day|week|month|year|hour|minute) ago)\\b(?!-)`, `${CL}(?:i|we|you|they) (?:goes|likes|wants|does|is|says|thinks|needs|loves|plays|lives|makes|takes|comes|gets|eats|sees|knows|looks|works|helps|walks|runs|uses|buys|feels|finds)\\b`, `${CL}(?:i|we|they|he|she) (?:seen|gone|done|eaten|taken|given|written|drunk|broken|forgotten)\\b`, `\\b(?:he|she|it) (?:don'?t|do not|haven'?t|have not)\\b`, `${CL1}(?:my|the|his|her|our|a) (?:\\w+ )?(?:${ONE}) (?:don'?t|do not|haven'?t|have not)\\b`,
    `${CL}(?:the|my|our|their|his|her|these|those|many|some|all|${NUM}) (?:\\w+ )?(?!(?:${MANY}|\\w*(?:ss|us|is|as|ics|news|lens|maths|series|species|always|sometimes|perhaps|besides|states|netherlands))\\b)\\w{3,}s (?:is|was|has)\\b`, `\\bdoes(?:n'?t| not) (?:has|goes|likes|loves|wants|needs|knows|plays|says|makes|takes|comes|gets|eats|sees|looks|works|lives)\\b`, `\\bthere (?:is|was) (?:many|several|${NUM})\\b`, `\\bthere (?:is|was) (?:also |only )?(?:some|a lot of|lots of) (?:\\w+ )?(?!\\w*(?:ss|us|is|ics|news|maths)\\b)\\w{3,}s\\b`,
    `\\b(?:i|it|he|she|we|they) very (?!\\w+ly\\b|much\\b|often\\b|soon\\b)\\w+`, `${CL}(?:i|we|he|she|they) (?:happy|sad|hungry|afraid|angry|nervous|proud|tired)\\b`, `\\b(?:lets?|makes?|made) (?:me|us|him|her) to\\b`,
    `\\b(?:yesterday|last (?:night|week|month|year|summer|winter|weekend|monday|tuesday|wednesday|thursday|friday|saturday|sunday)),? (?:i|we|he|she|they|it|my \\w+|our \\w+) (?:go|am|is|are|play|eat|see|buy|make|take|come|get|visit|watch|meet|find|give|help|swim|cook)\\b`,
    `\\bdid(?:n'?t| not) (?:${PAST}|(?!succeed|proceed|exceed)\\w{3,}ed)\\b`, `\\b(?:can|could|must|should)(?:n'?t| not)? to\\b`,
    `\\b(?:to|can|could|must|should|will|would|might|can'?t|couldn'?t|won'?t) (?:${PAST})\\b`, `\\b(?:am|is|are|was|were) (?:go|play|eat|watch|make|have|see|take|come|buy|give|find|swim)\\b`, `\\bmany (?:money|water|food|information|homework|furniture|advice|bread|rice|milk|fun)\\b`,
    `\\bmuch (?:people|children|friends|things|books|games|animals|toys|places|photos)\\b`, `\\b(?:peoples|childs|childrens|mans|womans|foots|tooths|mouses|sheeps|informations|homeworks|furnitures|advices|luggages)\\b`,
    `\\bmore (?:better|worse|bigger|smaller|easier|faster|taller|nicer|happier|cheaper|older|younger|longer|colder|hotter)\\b`, `\\bmost (?:best|worst|biggest|smallest|easiest|fastest|tallest|nicest|happiest|cheapest|oldest|youngest|longest|coldest|hottest|funniest)\\b`,
    `\\b(?:goed|buyed|taked|eated|runned|finded|bringed|catched|teached|thinked|comed|maked|writed|drinked|swimmed|falled|feeled|gived|getted|sayed|sended|builded|spended|leaved|keeped|hurted|putted|cutted|breaked|losed|telled)\\b`,
    `\\ba (?:apple|orange|egg|umbrella|elephant|hour|old|ice|animal|island|idea|interesting|exciting|amazing|unusual|open|easy|email|uncle|aunt|eleven|eight|elephant|insect|octopus|airport|engineer|artist|actor)\\b`, `\\ban (?:[bcdgjkpqtvwz][a-z]{2,})\\b`,
    `\\b(?:gave|give|gives|sent|told|showed) to (?:me|us|him|her|them) (?:a|an|the|some|my|his|her)\\b`, `\\b(?:said|say|says|explain|explained) (?:me|us|him|them)\\b`, `\\bi am agree\\b`, `\\b(?:go|went|come|came|goes) to home\\b`, `\\blisten(?:ed|ing)? (?:music|the radio|songs?)\\b`,
    `\\b(?:go|goes|went|going|walk|walks|walked) (?:school|park|beach|zoo|cinema|library|museum|supermarket|market|hospital)\\b`, `\\b(?:am|is|are|was|were|been) (?:broke|wrote|took|gave|ate|drank|saw|did|went|came|knew|fell|spoke|chose|drove|forgot|stole|wore)\\b`,
    `${CL1}a (?!few\\b|lot\\b)\\w+ (?:have|go|want|say|think|make|take|come|get|eat|see|know|ask|give|find|feel|teach|speak|write|sit|bring|leave|keep|tell|wear|lose|enjoy|become|believe|remember|forget|arrive|begin)\\b`].map(x => new RegExp(x, /^\\ban /.test(x) ? 'g' : 'gi'));   // "an" in small letters only: An is a name
  const slips = t => { const x = String(t || '').replace(/[‘’]/g, "'"); return SLIP.reduce((n, re) => n + (x.match(re) || []).length, 0); };
  /* words and sentences in a typed paragraph (a sentence = 3+ words ending in . ! ? or the end of the text) */
  function paraStats(txt) {
    const t = String(txt || '').trim(); const words = t ? t.split(/\s+/).filter(w => /[a-z0-9]/i.test(w)).length : 0;
    const sentences = t ? t.split(/[.!?]+["'”’»)]*(?:\s+|$)/).filter(x => x.trim().split(/\s+/).filter(w => /[a-z0-9]/i.test(w)).length >= 2).length : 0;   // also a sentence that ends inside speech marks (She said: “Come in!”) and a two-word one (Be kind.)
    return { words, sentences };
  }
  const isTick = q => q.mode ? q.mode === 'tick' : q.rows.every(r => r.a && r.a.length === q.cols.length && r.a.every(a => a === '✓' || a === '✗'));
  /* a model number for display: 0.7222… → 13/18, 0.30000000000000004 → 0.3, -4 → −4 */
  function numShow(v) {
    if (typeof v !== 'number' || !isFinite(v)) return String(v);
    const neg = v < 0 ? '−' : '', a = Math.abs(v);
    if (Number.isInteger(a)) return neg + a;
    if (a < 1e-6) { const [c, e] = a.toExponential().split('e'); return neg + +(+c).toPrecision(6) + ' × 10^' + e; }   // 1.2 × 10^-7, not 1.2e-7
    const dec = (String(a).split('.')[1] || '').length;
    if (dec <= 4 || (dec <= 8 && a < 0.1) || dec === 5) return neg + String(a);   // 0.000008 used to be shown as 0
    for (let d = 2; d <= 1000; d++) { const n = Math.round(a * d); if (Math.abs(n / d - a) < 1e-9) return neg + n + '/' + d; }
    return neg + String(+a.toFixed(4));
  }
  // the answer in the form the question asks for: 0.75 for "as a fraction in its simplest form" is 3/4 (what was shown scored half when typed, SHOWN-FORM-01)
  function numText(q) {
    const f = q.qn == null && q.type === 'num' ? numForm(q) : '', v = q.answer;
    if ((f === 'fraction' || f === 'simplest') && typeof v === 'number' && !Number.isInteger(v)) { const a = Math.abs(v);
      for (let d = 2; d <= 10000; d++) { const n = Math.round(a * d); if (Math.abs(n / d - a) <= Math.min(q.tol || 1e-9, 1e-5)) { const w = Math.floor(n / d); return (v < 0 ? '−' : '') + (w && /mixed/i.test(q.prompt) ? w + ' ' + (n - w * d) : n) + '/' + d; } } }
    if (f === 'standard' && v) { const sf = accuracy(q).sf, [c, e] = v.toExponential(sf ? sf - 1 : undefined).split('e'); return c.replace('-', '−') + ' × 10^' + +e; }
    let p = q.qn == null && typeof v === 'number' ? accuracy(q).dp : null;
    if (f === 'decimal' && p == null && /\//.test(numShow(v))) for (p = 1; p < 4 && Math.abs(+v.toFixed(p) - v) > (q.tol || 0);) p++;   // a decimal that does not end: as many places as the marker needs
    return p > 4 || p != null && +v.toFixed(p) !== v ? (v < 0 ? '−' : '') + Math.abs(v).toFixed(p) : numShow(v);   // 0.571 for "3 d.p.", not 4/7
  }
  // a number with its unit, as people write it: $60, −$2.50, 45°, 40%, 24 cm², 1 litre; × is a pure number (ANSWER-UNIT-01)
  function withUnit(n, u) {
    if (!u || u === '×') return n;
    if (/^[$£€]$/.test(u)) { const m = n.replace(/^[−-]/, ''); return (m === n ? '' : '−') + u + (/^\d+\.\d$/.test(m) ? m + '0' : m); }
    if (/^[%°¢]$/.test(u)) return n + u;
    return n + ' ' + (u === 'units²' ? 'square units' : n === '1' && /^[a-z]{3,}[^s]s$/.test(u) ? u.slice(0, -1) : u);
  }
  function answerText(q) {
    switch (q.type) {
      case 'mcq': return q.options.find(o => o.ok).t;
      case 'multi': return q.options.filter(o => o.ok).map(o => o.t).join(' • ');
      case 'num': case 'scale': return withUnit(numText(q), q.unit);
      case 'label': return Object.values(q.spots).map((v, i) => `${i + 1} = ${v}`).join('; ');
      case 'order': return q.items.join(' → ');
      case 'match': { const to = q.pairs.some(p => /→/.test(p.l + p.r)) ? ': ' : ' → '; return q.pairs.map(p => p.l + to + p.r).join(';\n'); }
      case 'explain': case 'para': return q.model;
      case 'grid': { const tick = isTick(q); return q.rows.map(r => `${r.l}: ${tick ? q.cols.filter((c, i) => r.a[i] === '✓').join(', ') || 'none' : r.a.join(' / ')}`).join(';\n'); }
      case 'table': if (q.model && q.rows.some(r => r.some(c => c && typeof c === 'object' && String(c.ans)[0] === '/'))) return q.model;   // a pattern is not for people to read
        return tableText(q, c => c && typeof c === 'object' ? c.show || (String(c.ans)[0] === '/' ? literal(c.ans) || '…' : numShow(c.ans)) : null);   // show: the entry as it is written, with the unit or the form of its column
      case 'graph': return 'Points: ' + (q.plot || q.pts).map(p => `(${p[0]}, ${p[1]})`).join(' ') + (q.follow ? ' — ' + q.follow.options.find(o => o.ok).t : '');
      case 'short': return plainOf(q.accept);
      case 'say': return q.word;
      case 'expr': { const sh = q.show || q.expr; return sh.includes('=') || !q.lhs || /[\\|(]/.test(q.lhs) ? sh : q.lhs + ' = ' + sh; }   // a pattern lhs (f⁻¹(x) or y) is never shown
      case 'steps': return (q.model || []).concat(q.model && q.model.length ? [] : [withUnit(String(q.answer), q.unit)]).join('  →  ');
      case 'cloze': { let i = 0; return String(q.text).replace(/\{\d+\}/g, () => '[' + plainOf(q.blanks[i++]) + ']'); }
      case 'sim': return '×4 ≈ 12 cells, ×10 ≈ 5 cells, ×40 ≈ 1 cell across the line → higher magnification: cells look bigger, fewer fit across the field of view.';
    }
    return '';
  }


  /* Mark a whole test paper. items carry pts; teacher-marked items are left pending. */
  function scoreTest(items, answers, marks = {}) {   // marks: takes the whole result of each question, for a caller that needs more than the points
    let auto = 0; const per = {}; const pending = [];
    for (const q of items) {
      const r = answers[q.id];
      if (q.voided) { per[q.id] = { pts: q.pts, max: q.pts, voided: true }; auto += q.pts; continue; }   // withdrawn by an admin: full marks for everyone
      if (q.teacher && (r == null || (typeof r === 'string' && !r.trim()) || (r && typeof r === 'object' && 'text' in r && !String(r.text || '').trim()))) { per[q.id] = { pts: 0, max: q.pts }; continue; }   // nothing written: 0 marks, no marker needed
      if (q.teacher) { pending.push(q.id); const g = r != null ? grade(q, r, true) : null; per[q.id] = { pts: null, max: q.pts, teacher: true, suggest: g ? Math.round(q.pts * g.frac * 2) / 2 : 0 }; continue; }
      const g = marks[q.id] = grade(q, r == null ? null : r, true);
      let frac = g.frac; if ((q.type === 'num' || q.type === 'scale') && !g.ok) frac = g.unitErr || ((g.accErr || g.formErr) && q.pts > 1) ? 0.5 : 0;   // a right value in the wrong form or accuracy: the method mark of a 2+ mark question
      if (q.type === 'mcq') frac = g.ok ? 1 : 0;
      const pts = Math.round(q.pts * frac * 100) / 100; per[q.id] = { pts, max: q.pts }; auto += pts;
    }
    return { per, auto: Math.round(auto * 100) / 100, pending };
  }
  /* A filled table for people, a line of text for each row (a box with white-space:pre-line shows the lines, everything else runs them on); every entry keeps its column and its row:
     "Mass (g): carrot → 3; bread → 8", "cube: Faces → 6, Edges → 12", "Row 2: Input → 4", and for a table of one row "x → 3, y → 5".
     fill(cell, row, column) gives the entry of a blank, or null for a printed cell. The first cell names its row when no other row begins with the same one;
     mere quantities do so only when nothing else is printed beside them and the first column has no blank, and then with its heading: "Output: Input = 4 → 15"; so does a heading that is a quantity: "Matchsticks: Pattern = 2 → 5". */
  const BARE = /^(?!\d+(?:st|nd|rd|th)$)[^A-Za-z\d\s(]?\s?\d[\d\s.,/:]*[^\s\d()]{0,8}$/;   // 4, −2, ×10, 7 cm, 1 : 3; not 2nd, 0 ≤ t < 5, 1960 to 1970
  const tableText = (q, fill) => {
    const rows = q.rows || [], head = q.head || [], many = rows.length > 1, what = /[A-Za-z°]/.test(head[0] || ''), to = '\u00a0→\u00a0', said = rows.map(r => r.map(c => c == null || typeof c === 'object' ? '' : String(c).trim())), at = rows.map((r, i) => r.map((c, j) => fill(c, i, j)));
    const cols = [...new Set(at.flatMap(r => r.flatMap((x, j) => x == null ? [] : [j])))];
    const count = many && what && !cols.includes(0) && said.every((r, i) => at[i].every(x => x == null) || !BARE.test(r[0]) || r.filter(Boolean).length === 1);   // numbers may name the rows
    const name = (r, i) => { const n = r[0], bare = BARE.test(n);
      return !n || said.filter(x => x[0] === n).length > 1 || (bare && !count) ? (many ? `Row ${i + 1}` : '') : bare ? `${head[0]} = ${n}` : n; };
    const title = j => (!j && !what ? 'first column' : j && what && BARE.test(head[j]) ? `${head[0]} = ${head[j]}` : head[j]) || '', one = cols.length === 1 && (many || !!name(said[0] || [], 0));
    return (one && title(cols[0]) ? title(cols[0]) + ': ' : '') + at.map((r, i) => { const n = name(said[i], i), got = r.map((x, j) => x == null ? null : one ? n + to + x : (title(j) ? title(j) + to : '') + x).filter(Boolean).join(', '); return got && n && !one ? `${n}: ${got}` : got; }).filter(Boolean).join(';\n');
  };
  /* An answer that is only a pattern ("/^\\+?\\s*4\\s*x$/"), written as a person writes it ("4x"); '' when that cannot be done */
  const literal = a => { const t = String(a).replace(/^\/\^?|\$?\/[a-z]*$/g, '').replace(/\\s[*?]/g, '').replace(/\\s\+?/g, ' ').replace(/(\\.|[^\\])\?/g, '').replace(/\\(.)/g, '$1').replace(/\s+/g, ' ').trim(); return /[()[\]|{}*?^$\\]/.test(t) ? '' : t; };
  /* A copy of a question safe to show before submission: no keys, no feedback, no model answers. */
  /* a graph on a small screen: how far one press moves a point that lies between the lines, along x and along y. It is the widest step that reaches every value of the task; 0: all of them lie on crossings (GRAPH-FINE-01) */
  function between(q) {
    if (q.move) return q.move; const P = [q.plot, q.pts].find(Array.isArray) || [];
    return [q.x, q.y].map((a, k) => { const at = P.map(p => (p[k] - a.min) / a.step), d = [1, 2, 4, 5, 10, 20, 40, 50].find(n => at.every(v => Math.abs(v * n - Math.round(v * n)) < 1e-6)) || 100; return d > 1 ? a.step / d : 0; });
  }
  function stripKeys(q) {
    const s = { id: q.id, type: q.type, prompt: q.prompt, diff: q.diff, obj: q.obj, skill: q.skill };
    if (q.pts != null) s.pts = q.pts; if (q.teacher) s.teacher = true; if (q.fig) s.fig = q.fig; if (q.ctx) s.ctx = q.ctx; if (q.fixed) s.fixed = true; if (q.data) s.data = q.data; if (q.sec) s.sec = q.sec; if (q.listen && q.listen.audio) s.listen = { title: q.listen.title, set: q.listen.set, audio: q.listen.audio, pics: q.listen.pics };   // the recording, never its words
    if (q.audio) s.audio = q.audio; if (q.pic) s.pic = q.pic;   // a recording or picture to answer from (ESL Stage 1)
    if (q.tap) s.tap = { part: q.tap.part, say: q.tap.say, show: q.tap.show, scene: q.tap.scene };   // what the guide says or the child reads; never the answer picture
    switch (q.type) {
      case 'mcq': case 'multi': s.options = q.options.map(o => (o.e ? { t: o.t, e: o.e } : { t: o.t })); break;   // a picture card keeps its picture
      case 'num': case 'scale': s.unit = q.unit; s.units = q.units; if (q.bare) s.bare = true; break;
      case 'label': s.anchors = Object.keys(q.spots); s.labels = Object.values(q.spots).sort(); break;   // lists to choose from: in alphabetical order
      case 'order': s.items = q.items.slice().sort(); break;
      case 'match': s.lefts = q.pairs.map(p => p.l); s.rights = q.pairs.map(p => p.r).sort(); break;
      case 'grid': s.cols = q.cols; s.mode = isTick(q) ? 'tick' : 'classify'; s.rows = q.rows.map(r => ({ l: r.l })); break;
      case 'table': s.head = q.head; s.rows = q.rows.map(r => r.map(c => c && typeof c === 'object' ? { blank: true } : c)); break;
      case 'explain': break;
      case 'para': if (q.sentences) s.sentences = q.sentences; if (q.minWords) s.minWords = q.minWords; if (q.frame) s.frame = q.frame; break;
      case 'graph': s.x = q.x; s.y = q.y; if (between(q).some(Boolean)) s.move = between(q); if (q.table_rows) s.table_rows = q.table_rows; if (q.follow) s.follow = { prompt: q.follow.prompt, options: q.follow.options.map(o => ({ t: o.t })) }; break;
      case 'sim': s.sim = q.sim; break;
      case 'short': if (q.width) s.width = q.width; if (q.lines) s.lines = q.lines; break;
      case 'expr': if (q.lhs) s.lhs = q.lhs; if (q.vars) s.vars = q.vars; break;
      case 'steps': s.lines = q.lines || 3; if (q.unit) s.unit = q.unit; if (q.vars) s.vars = q.vars; if (q.why) s.why = { prompt: q.why.prompt, options: q.why.options }; break;
      case 'cloze': s.text = q.text; s.n = q.blanks.length; break;
    }
    return s;
  }
  /* Apply admin changes to a unit / exam pack. ov: { questionId: { hidden, patch } }.
     Practice lists drop hidden questions; test papers drop them too, or (server, voidHidden) keep them as voided = full marks. */
  function applyOverrides(pack, ov, opts) {
    if (!pack || !ov || !Object.keys(ov).length) return pack;
    const voidHidden = !!(opts && opts.voidHidden);
    const fix = q => { const o = ov[q.id]; return o && o.patch ? Object.assign({}, q, o.patch, { id: q.id }) : q; };
    const list = (arr, isTest) => (arr || []).filter(q => !(ov[q.id] && ov[q.id].hidden) || (isTest && voidHidden)).map(q => { const x = fix(q); if (isTest && ov[q.id] && ov[q.id].hidden) return Object.assign({}, x, { voided: true }); return x; });
    const out = Object.assign({}, pack);
    const secs = pack.sections || (pack.content && pack.content.sections);
    if (secs) {
      const ns = secs.map(s => Object.assign({}, s, { req: list(s.req), prac: list(s.prac), adv: s.adv ? list(s.adv) : s.adv,
        stops: (s.stops || []).filter(x => !(x.q && ov[x.q.id] && ov[x.q.id].hidden)).map(x => (x.q ? Object.assign({}, x, { q: fix(x.q) }) : x)) }));
      if (pack.sections) out.sections = ns; else out.content = Object.assign({}, pack.content, { sections: ns });
    }
    if (pack.tests) out.tests = Object.fromEntries(Object.entries(pack.tests).map(([k, v]) => [k, Array.isArray(v) ? list(v, true) : v]));
    if (pack.papers) out.papers = Object.fromEntries(Object.entries(pack.papers).map(([k, v]) => [k, Array.isArray(v) ? list(v, true) : v]));
    return out;
  }
  // graph axes: show every k-th tick label so neighbours do not touch (labels ~0.6 em wide per character; vertical labels need a line height)
  const tickEvery = (stepPx, labels, font = 11, vertical = false) => Math.max(1, Math.ceil((vertical ? font + 3 : Math.max(...labels.map(v => String(+(+v).toFixed(3)).length)) * font * 0.6 + 4) / stepPx));
  return { between, tickEvery, tableText, literal, applyOverrides, paraStats, gapsTyped, keyWords, lev, numShow, grade, answerText, scoreTest, stripKeys, isTick, shuffle, optOrder, oneUnit, rng, parseNum, near, typedOk, normText, expand, exprFn, exprSame, accuracy, numForm, exprForms, TYPE_VI, DIFF, SCOPE_COUNT };
});
