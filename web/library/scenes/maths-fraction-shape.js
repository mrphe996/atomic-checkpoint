/* Maths · a shape cut into equal parts, some shaded. Picture, numbers and answer come from the same two numbers (parts, shaded):
   change 3/4 to 2/3 and the number of parts, the shading and the fraction label all change together. */
CamLib.scene({
  id: 'maths-fraction-shape', kind: 'scene', subject: 'Maths', stages: [3, 4], activity: 'Practice question picture',
  title: { en: 'Fraction of a shape: equal parts, some shaded', vi: 'Phân số của một hình: các phần bằng nhau, một số phần tô màu' },
  keywords: { en: 'fraction shaded equal parts bar circle numerator denominator simplest form', vi: 'phân số tô màu phần bằng nhau thanh hình tròn tử số mẫu số tối giản' },
  versions: [{
    v: 1, date: '2026-12-06', notes: 'First version: bar or circle, 2–12 parts, parts counted one by one, answer in simplest form.',
    w: 960, h: 540,
    params: [
      { k: 'n', label: 'Equal parts', type: 'int', min: 2, max: 12, def: 4 },
      { k: 'k', label: 'Shaded parts', type: 'int', min: 0, max: 12, def: 3 },
      { k: 'shape', label: 'Shape', type: 'choice', options: ['bar', 'circle'], def: 'bar' },
      { k: 'ask', label: 'The question asks about', type: 'choice', options: ['shaded', 'not shaded'], def: 'shaded' }],
    // the numbers the picture, the label and the answer all use
    data(P) { const n = Math.max(2, Math.min(12, P.n | 0)), k = Math.max(0, Math.min(n, P.k | 0)), a = P.ask === 'not shaded' ? n - k : k, g = gcd(a, n);
      return { n, k, a, sn: a / g, sd: n / g, simpler: g > 1 }; },
    dur(P) { const d = this.data(P); return 1.2 + d.n * 0.45 + d.k * 0.5 + 4.5; },
    studentEnd(P) { const d = this.data(P); return 1.2 + d.n * 0.45 + d.k * 0.5 + 0.6; },   // the shape and its shading only: the counting and the answer are for the teacher
    alt(P) { const d = this.data(P); return `A ${P.shape} cut into ${d.n} equal parts; ${d.k} are shaded.`; },
    captions(P) { const d = this.data(P), t1 = 1.2 + d.n * 0.45;
      return [[0, `${d.n} equal parts.`], [t1, `${d.k} ${d.k === 1 ? 'part is' : 'parts are'} shaded.`], [t1 + d.k * 0.5 + 0.8, `${d.a} out of ${d.n} parts ${P.ask === 'not shaded' ? 'are not shaded' : 'are shaded'}: ${d.a}/${d.n}${d.simpler ? ` = ${d.sn}/${d.sd}` : ''}.`]]; },
    phases: [{ id: 'look', label: 'Look', t0: () => 0, t1(P) { return 1.2 + CamLib.version('maths-fraction-shape', 1).data(P).n * 0.45; } },
             { id: 'shade', label: 'Shaded parts', t0(P) { return 1.2 + CamLib.version('maths-fraction-shape', 1).data(P).n * 0.45; }, t1(P) { return CamLib.version('maths-fraction-shape', 1).studentEnd(P); } },
             { id: 'answer', label: 'Answer (teacher)', t0(P) { return CamLib.version('maths-fraction-shape', 1).studentEnd(P); }, t1(P) { return CamLib.version('maths-fraction-shape', 1).dur(P); } }],
    draw(P, H) {
      const d = this.data(P), { K, PAL, label } = H, out = [`<rect width="960" height="540" fill="${PAL.paper}" data-layer="bg"/>`];
      const cells = [];
      if (P.shape === 'circle') {
        const cx = 330, cy = 270, r = 190;
        for (let i = 0; i < d.n; i++) { const a0 = -Math.PI / 2 + 2 * Math.PI * i / d.n, a1 = a0 + 2 * Math.PI / d.n, big = 0,
            p = (a) => [cx + r * Math.cos(a), cy + r * Math.sin(a)].map(v => v.toFixed(1)).join(' '), am = (a0 + a1) / 2;
          cells.push({ path: `M${cx} ${cy}L${p(a0)}A${r} ${r} 0 ${big} 1 ${p(a1)}Z`, lx: cx + (r + 34) * Math.cos(am), ly: cy + (r + 34) * Math.sin(am) + 8 }); }
      } else {
        const x0 = 90, w = 560, y = 190, h = 150, cw = w / d.n;
        for (let i = 0; i < d.n; i++) cells.push({ path: `M${(x0 + i * cw).toFixed(1)} ${y}h${cw.toFixed(1)}v${h}h-${cw.toFixed(1)}z`, lx: x0 + i * cw + cw / 2, ly: y - 24 });
      }
      cells.forEach((c, i) => out.push(`<path class="part" data-layer="obj" data-part="part ${i + 1}" ${K(PAL.ink, 4)} fill="#fff" d="${c.path}"/>`));
      cells.forEach((c, i) => out.push(`<path class="shade" data-layer="data" data-part="shading" fill="${PAL.blue}" opacity=".85" d="${c.path}" style="${i < d.k ? '' : 'display:none'}"/>`));
      cells.forEach((c, i) => out.push(`<path data-layer="obj" ${K(PAL.ink, 4)} fill="none" d="${c.path}"/>`));
      // counting: each number appears beside the part being counted (Stage 1–3 rule)
      cells.forEach((c, i) => out.push(`<text class="num" data-layer="hint" data-part="counting" x="${c.lx.toFixed(1)}" y="${c.ly.toFixed(1)}" text-anchor="middle" font-family="${H.FONT}" font-weight="800" font-size="26" fill="${PAL.ink}">${i + 1}</text>`));
      // the answer, from the same numbers
      out.push(`<g class="ans" data-layer="solution" data-part="answer">${fracSvg(760, 230, d.a, d.n, PAL)}${d.simpler ? `<text x="840" y="270" font-family="${H.FONT}" font-weight="800" font-size="44" fill="${PAL.ink}">=</text>${fracSvg(900, 230, d.sn, d.sd, PAL)}` : ''}
        ${label(800, 400, `${d.a} of ${d.n} parts ${P.ask === 'not shaded' ? 'not shaded' : 'shaded'}`, { layer: 'solution', size: 20 })}</g>`);
      out.push(`<g data-cap="1" data-layer="caption"><rect x="40" y="470" width="880" height="50" rx="14" fill="#2F3B57"/><text x="480" y="503" text-anchor="middle" font-family="${H.FONT}" font-weight="700" font-size="24" fill="#fff"></text></g>`);
      return out.join('');
    },
    timeline(P) { const d = this.data(P), t1 = 1.2 + d.n * 0.45;
      return [{ sel: '.part', kf: [{ opacity: 0, transform: 'scale(.6)' }, { opacity: 1, transform: 'scale(1)' }], at: 0.6, stag: 0.45, dur: 0.4, origin: 'center' },
              { sel: '.num', kf: [{ opacity: 0 }, { opacity: 1 }], at: 0.6, stag: 0.45, dur: 0.3 },
              { sel: '.shade', kf: [{ opacity: 0 }, { opacity: .85 }], at: t1, stag: 0.5, dur: 0.4 },
              { sel: '.ans', kf: [{ opacity: 0, transform: 'translateY(16px)' }, { opacity: 1, transform: 'none' }], at: t1 + d.k * 0.5 + 0.8, dur: 0.6 }]; },
    sheet: {
      place: 'Maths Stage 3 · Unit 6 Fractions of Shapes · Lesson 6.1 Fractions of shapes · Core and Practice questions (8). Reused: Maths Stage 4 · Unit 7 · Lesson 7.1 Understanding fractions (4 questions).',
      source: 'Question text in web/content/stage13-unit06.json (m3u06s1r01–r08, p01–p02) and stage14-unit07.json (m4u07s1r01–r07), e.g. “3 equal parts, 2 shaded? Give your answer as a fraction in its simplest form.” Before this scene the questions had no picture.',
      task: 'Count the equal parts and the shaded (or not shaded) parts, write the fraction and simplify it.',
      context: 'No people. One shape (bar or circle) on paper colour, cut into n equal parts; k parts shaded blue. Only the shape: nothing else competes for attention.',
      exact: 'Every part is exactly equal (computed). Number of parts = n, shaded = k from the question. The answer label is computed from the same n and k (and the “not shaded” wording), in simplest form.',
      order: 'Student: the parts appear one at a time, then the shading. Teacher (chữa bài) adds the counting numbers beside each part and the fraction label with simplest form.',
      stage: 'Stage 3–4: large shape, thick outlines, one colour for shading, up to 12 parts so parts stay wide enough to count on a phone; slow counting, 0.45 s per part.',
      check: 'Count the parts and the shaded parts; compare with the question text; the label must match; change the numbers in the controls and see all three change together.' },
    sources: [{ kind: 'question', ref: 'Maths S3 6.1 · m3u06s1r02', text: '3 equal parts, 2 shaded? Give your answer as a fraction in its simplest form.', params: { n: 3, k: 2 } },
              { kind: 'question', ref: 'Maths S3 6.1 · m3u06s1p02', text: '10 equal parts, 6 not shaded. Shaded? Give your answer as a fraction in its simplest form.', params: { n: 10, k: 4 } },
              { kind: 'question', ref: 'Maths S4 7.1 · m4u07s1r03', text: '6 equal parts, 5 shaded? Give your answer as a fraction in its simplest form.', params: { n: 6, k: 5 } }]
  }]
});
function gcd(a, b) { return b ? gcd(b, a % b) : Math.max(1, a); }
function fracSvg(x, y, a, b, PAL) { const F = CamLib.H.FONT; return `<text x="${x}" y="${y}" text-anchor="middle" font-family="${F}" font-weight="800" font-size="52" fill="${PAL.blue}">${a}</text><path d="M${x - 34} ${y + 18}h68" stroke="${PAL.ink}" stroke-width="5" stroke-linecap="round"/><text x="${x}" y="${y + 70}" text-anchor="middle" font-family="${F}" font-weight="800" font-size="52" fill="${PAL.ink}">${b}</text>`; }
