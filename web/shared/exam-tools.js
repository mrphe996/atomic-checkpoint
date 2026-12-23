/* Camday — exam-room tools (browser + Node): the calculator's arithmetic and the Periodic Table's data.
   Used by: web/app.js (Check Progress exam room: Tools → Calculator / Periodic table), tests/exam-tools.test.mjs. */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) module.exports = factory();
  else root.ExamTools = factory();
})(typeof globalThis !== 'undefined' ? globalThis : this, function () {
  /* ---- calculator: + − × ÷, brackets, negatives, powers (^, ²), √, %, standard form (E), sin/cos/tan in degrees, Ans.
     No equation solving. x% = x ÷ 100. Throws Error('Syntax ERROR' | 'Math ERROR'). */
  function calc(src, ans = 0) {
    const t = String(src).replace(/\s+/g, '').replace(/\*/g, '×').replace(/\//g, '÷').replace(/−/g, '-');
    let i = 0;
    const peek = s => t.startsWith(s, i), eat = s => peek(s) && (i += s.length, true), bad = () => { throw new Error('Syntax ERROR'); };
    const ok = v => { if (!isFinite(v) || isNaN(v)) throw new Error('Math ERROR'); return v; };
    const deg = f => x => { const r = f(x * Math.PI / 180); return Math.abs(r) < 1e-12 ? 0 : r; };
    const FN = { sin: deg(Math.sin), cos: deg(Math.cos), tan: x => { if (Math.abs(((x % 180) + 180) % 180 - 90) < 1e-9) throw new Error('Math ERROR'); return deg(Math.tan)(x); } };
    const startsTerm = () => i < t.length && /[\d.(√sctA]/.test(t[i]);
    function expr() { let v = term(); for (;;) { if (eat('+')) v = ok(v + term()); else if (eat('-')) v = ok(v - term()); else return v; } }
    function term() { let v = unary(); for (;;) { if (eat('×')) v = ok(v * unary()); else if (eat('÷')) { const d = unary(); if (d === 0) throw new Error('Math ERROR'); v = v / d; } else if (startsTerm()) v = ok(v * unary()); else return v; } }   // 2(3) and 2√9 multiply
    function unary() { if (eat('-')) return -unary(); if (eat('+')) return unary(); return power(); }
    function power() { const b = postfix(); if (eat('^')) return ok(Math.pow(b, unary())); return b; }
    function postfix() { let v = primary(); for (;;) { if (eat('%')) v = v / 100; else if (eat('²')) v = ok(v * v); else return v; } }
    function primary() {
      if (eat('(')) { const v = expr(); eat(')'); return v; }   // a missing last ')' is closed for you, like a school calculator
      if (eat('√')) { const v = postfixOf(); if (v < 0) throw new Error('Math ERROR'); return Math.sqrt(v); }
      for (const f of Object.keys(FN)) if (eat(f)) return ok(FN[f](postfixOf()));
      if (eat('Ans')) return ans;
      const m = /^(\d+\.?\d*|\.\d+)(E[-+]?\d+)?/.exec(t.slice(i)); if (!m) bad(); i += m[0].length; return ok(Number(m[0]));
    }
    function postfixOf() { const neg = eat('-'); const v = postfix(); return neg ? -v : v; }   // √-4 and sin-30 read the sign
    if (!t) return 0;
    const v = expr(); if (i < t.length) bad(); return ok(+v.toPrecision(12));
  }
  // a result as text: 10 significant figures, standard form for very large or small numbers, or a fraction when asked and exact
  function show(v, frac) {
    if (frac) { const f = toFraction(v); if (f) return f; }
    if (v === 0) return '0';
    const a = Math.abs(v);
    if (a >= 1e10 || a < 1e-9) { const [m, e] = v.toExponential(9).split('e'); return `${+m} × 10^${+e}`; }
    return String(+v.toPrecision(10));
  }
  function toFraction(v) {   // continued fractions, denominator up to 9999; null when the value is not such a fraction
    if (!isFinite(v) || Number.isInteger(v)) return null;
    let h0 = 0, h1 = 1, k0 = 1, k1 = 0, x = Math.abs(v);
    for (let n = 0; n < 30; n++) { const a = Math.floor(x); [h0, h1] = [h1, a * h1 + h0]; [k0, k1] = [k1, a * k1 + k0]; if (k1 > 9999) return null;
      if (Math.abs(h1 / k1 - Math.abs(v)) < 1e-10 * Math.max(1, Math.abs(v))) return (v < 0 ? '−' : '') + `${h1}/${k1}`; x = 1 / (x - a); if (!isFinite(x)) break; }
    return null;
  }
  // Paper 2 of Mathematics allows a calculator; a paper's own `calculator` field wins
  const calcAllowed = P => !!P && P.subject === 'Mathematics' && (P.calculator != null ? !!P.calculator : Number(P.number) === 2);

  /* ---- Periodic Table: 118 elements. Relative atomic masses: IUPAC abridged standard atomic weights (the values school
     tables print); [n] = mass number of the longest-lived isotope for elements with no stable isotope. */
  const SYM = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og'.split(' ');
  const NAME = 'Hydrogen Helium Lithium Beryllium Boron Carbon Nitrogen Oxygen Fluorine Neon Sodium Magnesium Aluminium Silicon Phosphorus Sulfur Chlorine Argon Potassium Calcium Scandium Titanium Vanadium Chromium Manganese Iron Cobalt Nickel Copper Zinc Gallium Germanium Arsenic Selenium Bromine Krypton Rubidium Strontium Yttrium Zirconium Niobium Molybdenum Technetium Ruthenium Rhodium Palladium Silver Cadmium Indium Tin Antimony Tellurium Iodine Xenon Caesium Barium Lanthanum Cerium Praseodymium Neodymium Promethium Samarium Europium Gadolinium Terbium Dysprosium Holmium Erbium Thulium Ytterbium Lutetium Hafnium Tantalum Tungsten Rhenium Osmium Iridium Platinum Gold Mercury Thallium Lead Bismuth Polonium Astatine Radon Francium Radium Actinium Thorium Protactinium Uranium Neptunium Plutonium Americium Curium Berkelium Californium Einsteinium Fermium Mendelevium Nobelium Lawrencium Rutherfordium Dubnium Seaborgium Bohrium Hassium Meitnerium Darmstadtium Roentgenium Copernicium Nihonium Flerovium Moscovium Livermorium Tennessine Oganesson'.split(' ');
  const MASS = ('1.008 4.0026 6.94 9.0122 10.81 12.011 14.007 15.999 18.998 20.180 22.990 24.305 26.982 28.085 30.974 32.06 35.45 39.95 39.098 40.078 ' +
    '44.956 47.867 50.942 51.996 54.938 55.845 58.933 58.693 63.546 65.38 69.723 72.630 74.922 78.971 79.904 83.798 85.468 87.62 88.906 91.224 ' +
    '92.906 95.95 [98] 101.07 102.91 106.42 107.87 112.41 114.82 118.71 121.76 127.60 126.90 131.29 132.91 137.33 138.91 140.12 140.91 144.24 ' +
    '[145] 150.36 151.96 157.25 158.93 162.50 164.93 167.26 168.93 173.05 174.97 178.49 180.95 183.84 186.21 190.23 192.22 195.08 196.97 200.59 ' +
    '204.38 207.2 208.98 [209] [210] [222] [223] [226] [227] 232.04 231.04 238.03 [237] [244] [243] [247] [247] [251] [252] [257] ' +
    '[258] [259] [266] [267] [268] [269] [270] [269] [278] [281] [282] [285] [286] [289] [290] [293] [294] [294]').split(' ');
  const FAMILY = { alkali: 'Alkali metal', alkaline: 'Alkaline earth metal', transition: 'Transition metal', lanthanoid: 'Lanthanoid', actinoid: 'Actinoid',
    metal: 'Other metal', metalloid: 'Metalloid', nonmetal: 'Non-metal', halogen: 'Halogen', noble: 'Noble gas' };
  const ENDS = [2, 10, 18, 36, 54, 86, 118];
  function place(z) {   // [period, group]; group null for the lanthanoid and actinoid rows
    const p = ENDS.findIndex(e => z <= e) + 1, first = p === 1 ? 1 : ENDS[p - 2] + 1, k = z - first;
    if (p === 1) return [1, z === 1 ? 1 : 18];
    if (p <= 3) return [p, k < 2 ? k + 1 : k + 11];
    if (p <= 5) return [p, k + 1];
    if (k < 2) return [p, k + 1];
    if (k < 17) return [p, null];
    return [p, k - 13];   // Hf / Rf start group 4: group 3 of periods 6–7 points to the rows below
  }
  function family(z, g, s) {
    if (z >= 57 && z <= 71) return 'lanthanoid'; if (z >= 89 && z <= 103) return 'actinoid';
    if (g === 18) return 'noble'; if (g === 17) return 'halogen';
    if (g === 1) return z === 1 ? 'nonmetal' : 'alkali'; if (g === 2) return 'alkaline';
    if (g >= 3 && g <= 12) return 'transition';
    if (['B', 'Si', 'Ge', 'As', 'Sb', 'Te'].includes(s)) return 'metalloid';
    if (['C', 'N', 'O', 'P', 'S', 'Se'].includes(s)) return 'nonmetal';
    return 'metal';
  }
  const ELEMENTS = SYM.map((s, i) => { const z = i + 1, [period, group] = place(z); return { z, s, name: NAME[i], mass: MASS[i], group, period, family: family(z, group, s) }; });
  // ESL papers: neighbouring questions about one recording or one text are ONE question with parts (1.1, 1.2 …), shown on one page (LISTEN-GROUP-01)
  function paperGroups(qs) {
    const same = (a, b) => (a.listen && a.listen.audio) ? !!b.listen && b.listen.audio === a.listen.audio : !!a.ctx && !b.listen && a.ctx === b.ctx, groups = [];
    (qs || []).forEach((q, k) => { const g = groups[groups.length - 1]; if (g && !q.tap && same(qs[k - 1], q)) g.push(k); else groups.push([k]); });
    const label = []; groups.forEach((g, n) => g.forEach((k, j) => { label[k] = g.length > 1 ? `${n + 1}.${j + 1}` : String(n + 1); }));
    return { groups, label };
  }
  return { calc, show, toFraction, calcAllowed, ELEMENTS, FAMILY, paperGroups };
});
