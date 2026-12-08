/* CamDay drawings for ESL Stage 4 (Global English 4 order), same house style as art-terms1.js (CamTermKit).
   Unit 1 (Our community): aunt, uncle, cousin. Unit 7 (Australia): kangaroo, emu. */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, A, C, kid, heart } = window.CamTermKit;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };
  const shadow = (y = 110, rx = 40) => `<ellipse fill="#000" opacity=".08" cx="60" cy="${y}" rx="${rx}" ry="6"/>`;

  /* Unit 1 */
  add('aunt', () => shadow() + kid(46, 112, 1.25, { top: C.purple, long: true, hair: '#6B3A1E', arms: 'wave' }) + kid(88, 112, 0.8, { top: C.yellow, arms: 'up' })
    + `<g ${A('artBounce', 2)}>${heart(70, 30, 1.2)}</g>`);
  add('uncle', () => shadow() + kid(46, 112, 1.3, { top: C.green, hair: '#3B2A1E', arms: 'wave' }) + `<path ${o} fill="#3B2A1E" d="M38 34q8 6 16 0q-8 3 -16 0z"/>`
    + kid(90, 112, 0.8, { top: C.red, long: true, arms: 'up' }) + `<g ${A('artBounce', 2)}>${heart(72, 28, 1.1)}</g>`);
  add('cousin', () => shadow(110, 46) + kid(40, 112, 1, { top: C.orange, long: true, hair: '#6B3A1E', arms: 'hug' }) + kid(80, 112, 1, { top: C.blue, arms: 'hug' })
    + `<g ${A('artNod', 2.2)}><path ${K('#222', 4)} fill="none" d="M50 66h20"/></g>`);

  /* Unit 7 */
  add('kangaroo', () => shadow(110, 44) + `<g ${A('artBounce', 1.6)}><path ${K('#222', 3)} fill="#C98A4B" d="M30 96q-26 6 -26 -6q20 4 34 -8"/>
    <path ${O} fill="#C98A4B" d="M34 98q-8 -40 18 -56q8 -6 14 -2l6 -16q4 -10 10 -2l2 10 8 -8q6 -2 4 6l-6 12q6 10 0 18q-6 6 -14 6q4 18 -4 32z"/>
    <path ${O} fill="#E7B57A" d="M46 80q8 -6 16 0q2 12 -8 14q-10 -2 -8 -14z"/><circle fill="#222" cx="80" cy="40" r="3"/><circle fill="#222" cx="92" cy="46" r="2.5"/>
    <path ${K('#222', 5)} fill="none" d="M44 98l-10 12h22M60 96l6 14h16"/><path ${K('#222', 3)} fill="none" d="M66 62l12 10M70 58l14 4"/></g>`);
  add('emu', () => shadow(110, 34) + `<g ${A('artNod', 2.2)}><path ${O} fill="#6B5A4A" d="M24 70q0 -30 34 -30q30 0 34 26q-2 20 -34 22q-34 -2 -34 -18z"/>
    <path ${K('#222', 3)} fill="none" d="M34 62q10 -8 22 -4M40 74q12 -6 26 -2"/><path ${O} fill="#8FA3B8" d="M80 50q-2 -26 2 -36q6 -6 12 0q4 8 -4 14q-4 10 -2 24z"/>
    <path ${O} fill="#2F2F38" d="M86 8q8 -4 12 4l12 2 -12 4q-8 6 -14 -2z"/><circle fill="#fff" cx="94" cy="10" r="2.5"/><circle fill="#222" cx="94.5" cy="10" r="1.2"/>
    <path ${K('#222', 5)} fill="none" d="M48 88l-4 22h-8M66 88l4 22h10"/></g>`);
})();
