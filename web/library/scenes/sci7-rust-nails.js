/* Science Stage 7 · what makes iron rust: three nails over one week. Predict (the set-up only) → observe (a week passes,
   only nail A rusts) → explain (what each tube had). Each tube's contents are data, so the result follows from them. */
CamLib.scene({
  id: 'sci7-rust-nails', kind: 'scene', subject: 'Science', stages: [7], activity: 'Lesson video · predict, observe, explain',
  title: { en: 'What makes iron rust? Three nails over a week', vi: 'Điều gì làm sắt bị gỉ? Ba chiếc đinh trong một tuần' },
  keywords: { en: 'rust rusting iron nail oxygen water air oil drying agent chemical change test tube week predict observe explain', vi: 'gỉ sét sắt đinh oxi nước không khí dầu chất hút ẩm biến đổi hoá học ống nghiệm dự đoán quan sát giải thích' },
  versions: [{
    v: 1, date: '2026-12-06', notes: 'First version: tubes A (air + water), B (air, drying powder), C (boiled water under oil); one week; only A rusts.',
    w: 960, h: 600,
    params: [{ k: 'days', label: 'Days left', type: 'int', min: 1, max: 14, def: 7 }],
    tubes: [{ id: 'A', air: true, water: true, say: 'air and water' }, { id: 'B', air: true, water: false, say: 'air, no water (drying powder)' }, { id: 'C', air: false, water: true, say: 'water, no air (boiled water under oil)' }],
    T: { setup: 0, predict: 6, observe: 7, explain: 15, end: 22 },
    dur() { return this.T.end; }, studentEnd() { return this.T.predict; },   // the predict question: only the set-up may be seen
    alt() { return 'Three test tubes with an iron nail in each: A with air and water, B with dry air, C with boiled water under oil.'; },
    captions(P) { const T = this.T; return [[0, 'Three iron nails are set up in test tubes.'], [1.4, 'A: air and water.'], [2.8, 'B: air, but no water – a drying powder.'], [4.2, 'C: water, but no air – boiled water under oil.'], [T.predict, 'Predict: which nail will rust?'],
      [T.observe, `The tubes are left for ${P.days} days.`], [T.observe + 5, `After ${P.days} days, only nail A has rusted.`], [T.explain, 'A had oxygen and water. B had no water. C had no oxygen.'], [T.explain + 3.5, 'Iron needs both oxygen and water to rust.']]; },
    phases: [{ id: 'predict', label: 'Predict', t0: () => 0, t1: () => 7 }, { id: 'observe', label: 'Observe', t0: () => 7, t1: () => 15 }, { id: 'explain', label: 'Explain', t0: () => 15, t1: () => 22 }],
    draw(P, H) {
      const { K, PAL, label } = H, out = [`<rect width="960" height="600" fill="#EEF5FB" data-layer="bg"/><rect y="420" width="960" height="180" fill="#C9A27A" data-layer="bg"/><path d="M0 420h960" ${K(PAL.ink, 3)} data-layer="bg"/>`];
      // rack
      out.push(`<g data-layer="obj"><rect x="150" y="372" width="660" height="22" rx="6" fill="#8A5A3B" ${K()}/><path ${K()} d="M170 394v30M790 394v30"/></g>`);
      this.tubes.forEach((tb, i) => {
        const x = 250 + i * 230, top = 90, bot = 400;
        out.push(`<g data-layer="obj" data-part="tube ${tb.id}">
          ${tb.water ? `<path data-layer="obj" fill="${PAL.water}" opacity=".75" d="M${x - 38} 250h76v120a38 38 0 0 1-76 0z"/>` : ''}
          ${tb.id === 'B' ? `<path data-layer="obj" data-part="drying powder" fill="#fff" d="M${x - 38} 340h76v30a38 38 0 0 1-76 0z"/>${[0, 1, 2, 3, 4, 5].map(k => `<circle data-layer="obj" cx="${x - 26 + k * 10}" cy="${352 + (k % 2) * 10}" r="4" fill="#C9C9C9"/>`).join('')}` : ''}
          ${tb.id === 'C' ? `<rect data-layer="obj" data-part="oil" x="${x - 38}" y="232" width="76" height="18" fill="#F2C531" opacity=".9"/>` : ''}
          <path ${K(PAL.ink, 4)} fill="none" d="M${x - 40} ${top}v280a40 40 0 0 0 80 0v-280"/><rect ${K(PAL.ink, 3)} fill="#E7D3B4" x="${x - 46}" y="${top - 24}" width="92" height="26" rx="5" ${tb.id === 'A' ? 'opacity=".001"' : ''}/>
          <g class="nail nail${tb.id}" data-part="nail ${tb.id}"><rect ${K(PAL.ink, 3)} fill="#B9C2CC" x="${x - 6}" y="140" width="12" height="200" rx="3"/><rect ${K(PAL.ink, 3)} fill="#B9C2CC" x="${x - 18}" y="132" width="36" height="12" rx="4"/><path ${K(PAL.ink, 3)} fill="#B9C2CC" d="M${x - 6} 338l6 18 6-18z"/>
            <path fill="#fff" opacity=".7" d="M${x - 3} 150h3v170h-3z"/></g>
          ${tb.id === 'A' ? `<g class="rust" data-part="rust" data-layer="data">${[150, 178, 205, 236, 262, 290, 318].map((y, k) => `<path fill="${PAL.rust}" d="M${x - 7} ${y}q${8 + k % 3 * 3} 4 ${14} 0v${16 + k % 2 * 6}q-8 -4 -14 0z"/>`).join('')}<rect x="${x - 18}" y="132" width="36" height="12" rx="4" fill="${PAL.rust}" opacity=".8"/></g>` : ''}
        </g>${label(x, 470, tb.id, { size: 30, part: 'tube ' + tb.id })}`);
        out.push(label(x, 512, tb.id === 'A' ? 'air + water' : tb.id === 'B' ? 'air, drying powder' : 'boiled water + oil', { size: 17, part: 'contents ' + tb.id }));
        // explanation: what each tube had (teacher)
        out.push(`<g class="why" data-layer="solution" data-part="explanation ${tb.id}">${label(x, 58, `${tb.air ? '✔' : '✘'} oxygen   ${tb.water ? '✔' : '✘'} water`, { size: 19, color: tb.air && tb.water ? PAL.rust : '#2F3B57', layer: 'solution' })}</g>`);
      });
      // calendar for the week
      out.push(`<g class="cal" data-layer="data" data-part="days"><rect ${K()} fill="#fff" x="800" y="96" width="120" height="110" rx="10"/><rect fill="${PAL.red}" x="801.5" y="97.5" width="117" height="28" rx="9"/><text x="860" y="118" text-anchor="middle" font-family="${H.FONT}" font-weight="800" font-size="16" fill="#fff">DAY</text>
        ${[...Array(P.days + 1).keys()].map(dn => `<text class="dn" x="860" y="182" text-anchor="middle" font-family="${H.FONT}" font-weight="800" font-size="52" fill="${PAL.ink}" opacity="0">${dn}</text>`).join('')}</g>`);
      out.push(`<g class="rule" data-layer="solution" data-part="rule">${label(480, 30, 'iron + oxygen + water → rust (iron oxide)', { size: 21, color: PAL.rust, layer: 'solution' })}</g>`);
      out.push(`<g data-cap="1" data-layer="caption"><rect x="40" y="546" width="880" height="46" rx="14" fill="#2F3B57"/><text x="480" y="577" text-anchor="middle" font-family="${H.FONT}" font-weight="700" font-size="22" fill="#fff"></text></g>`);
      return out.join('');
    },
    timeline(P) { const T = this.T, step = 7 / (P.days + 1);
      const days = [...Array(P.days + 1).keys()].map(dn => ({ sel: `.cal .dn:nth-of-type(${dn + 1})`, kf: [{ opacity: 0 }, { opacity: 1, offset: .1 }, { opacity: 1, offset: .9 }, { opacity: dn === P.days ? 1 : 0 }], at: T.observe + dn * step, dur: dn === P.days ? 0.4 : step }));
      return [{ sel: '[data-part^="tube"]', kf: [{ opacity: 0, transform: 'translateY(20px)' }, { opacity: 1, transform: 'none' }], at: 0.2, stag: 1.4, dur: 0.6 },
              { sel: '.cal', kf: [{ opacity: 0 }, { opacity: 1 }], at: T.observe - 0.2, dur: 0.4 }, ...days,
              { sel: '.rust path, .rust rect', kf: [{ opacity: 0 }, { opacity: 1 }], at: T.observe + 1, stag: 0.7, dur: 0.8 },
              { sel: '.why', kf: [{ opacity: 0, transform: 'translateY(-10px)' }, { opacity: 1, transform: 'none' }], at: T.explain, stag: 0.8, dur: 0.5 },
              { sel: '.rule', kf: [{ opacity: 0 }, { opacity: 1 }], at: T.explain + 3.5, dur: 0.6 }]; },
    sheet: {
      place: 'Science Stage 7 · Unit 7 Properties of Materials · Lesson 7.2 Chemical properties · chapter “Predict, watch, explain: what makes iron rust?” (pause question 2).',
      source: 'Lesson video media/mv/sc7/7-2.mp4, 53.9–82.6 s: “Three iron nails are left for a week. Nail A has air and water. Nail B has air, but no water: a drying powder soaks up any moisture. Nail C has water, but no air … Predict. Which nails will rust? … After a week, only nail A has rusted. Iron needs both oxygen from the air and water to rust.” Pause question s7u07v2k2 at 72.6 s.',
      task: 'Predict which nail will rust, watch what happens over a week, then explain using what each tube had (oxygen, water).',
      context: 'A lab bench, a rack with three test tubes A, B, C. A: water half way, open to air. B: closed, drying powder, no water. C: boiled water under a layer of oil. One iron nail in each. A calendar counts the days.',
      exact: 'Contents of each tube as in the video. Only nail A rusts; B and C stay shiny. One week = 7 days (parameter). Rust is orange-brown and flaky. Explanation ticks: A oxygen ✔ water ✔; B oxygen ✔ water ✘; C oxygen ✘ water ✔.',
      order: 'Predict (0–6 s): the tubes appear one by one with their labels – no rust, no ticks. Observe (7–15 s): the days count up, rust grows on A only. Explain (15–22 s, teacher layer): ✔/✘ for oxygen and water above each tube, then the word equation.',
      stage: 'Stage 7: an academic diagram style, clear labels, three items to compare, the change shown over a counted time; the explanation is a separate layer so the prediction is not given away.',
      check: 'In student mode the scene must stop before any rust or tick appears. Tube contents must match the video (B dry, C oil layer). Only A rusts. Ticks agree with the contents.' },
    sources: [{ kind: 'video', ref: 'Science S7 7.2 · media/mv/sc7/7-2.mp4', t: 53.95, text: 'Three iron nails are left for a week.' }, { kind: 'video', ref: 'Science S7 7.2', t: 56.07, text: 'Nail A has air and water.' },
              { kind: 'video', ref: 'Science S7 7.2', t: 57.5, text: 'Nail B has air, but no water: a drying powder soaks up any moisture.' }, { kind: 'video', ref: 'Science S7 7.2', t: 61.4, text: 'Nail C has water, but no air: the water was boiled to remove dissolved air, and a layer of oil stops more getting in.' },
              { kind: 'video', ref: 'Science S7 7.2', t: 69.15, text: 'Which nails will rust?' }, { kind: 'video', ref: 'Science S7 7.2', t: 73.97, text: 'After a week, only nail A has rusted.' }, { kind: 'video', ref: 'Science S7 7.2', t: 76.1, text: 'Iron needs both oxygen from the air and water to rust.' }]
  }]
});
