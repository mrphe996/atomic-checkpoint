/* ESL Stage 6 · Unit 3 · Lesson 3.3 Plants that eat insects. Two scenes that must agree with each other:
   the listening (Track 23: how the sundew catches its prey) and the reading (fact cards: the sundew and the Venus flytrap). */
const ESL_PLANT = {
  // a sundew leaf: a long paddle with red hairs, each hair ending in a shining drop
  sundew(x, y, H, o = {}) { const { K, PAL } = H, hairs = [];
    for (let i = 0; i < 15; i++) { const a = -Math.PI / 2 + (i - 7) * 0.2, r = 70, x1 = x + 36 * Math.cos(a), y1 = y - 60 + 46 * Math.sin(a), x2 = x + (36 + r) * Math.cos(a), y2 = y - 60 + (46 + r) * Math.sin(a);
      hairs.push(`<g class="hair" data-part="tiny hairs"><path ${K('#C0392B', 3)} d="M${x1.toFixed(1)} ${y1.toFixed(1)}L${x2.toFixed(1)} ${y2.toFixed(1)}"/><circle class="drop" data-part="sticky liquid" cx="${x2.toFixed(1)}" cy="${y2.toFixed(1)}" r="7" fill="#FFF7B2" ${K('#C0392B', 2)}/><circle cx="${(x2 - 2).toFixed(1)}" cy="${(y2 - 2).toFixed(1)}" r="2" fill="#fff"/></g>`); }
    return `<g class="sundew" data-layer="obj" data-part="sundew leaf"><path ${K(PAL.ink, 3)} fill="#5DA34B" d="M${x - 6} ${y + 120}q-4-80 6-120"/><g class="leafhead">${hairs.join('')}<ellipse ${K(PAL.ink, 3)} fill="#E0604A" cx="${x}" cy="${y - 60}" rx="40" ry="50"/>
      ${[...Array(10)].map((_, i) => `<circle cx="${x - 24 + (i % 4) * 16}" cy="${y - 92 + Math.floor(i / 4) * 22}" r="3" fill="#FFE3A3"/>`).join('')}</g></g>`; },
  fly(x, y, H) { const { K } = H; return `<g class="fly" data-layer="char" data-part="insect"><g class="wings"><ellipse cx="${x - 8}" cy="${y - 14}" rx="12" ry="7" fill="#DDF1FF" ${K('#222', 2)}/><ellipse cx="${x + 8}" cy="${y - 14}" rx="12" ry="7" fill="#DDF1FF" ${K('#222', 2)}/></g>
    <ellipse cx="${x}" cy="${y}" rx="14" ry="10" fill="#3B3B3B" ${K('#222', 2)}/><circle cx="${x + 14}" cy="${y - 2}" r="7" fill="#3B3B3B" ${K('#222', 2)}/><circle cx="${x + 17}" cy="${y - 4}" r="2.5" fill="#E5484D"/><path ${K('#222', 2)} d="M${x - 6} ${y + 9}l-4 8M${x + 4} ${y + 9}l2 8"/></g>`; },
  ground(H) { return `<rect width="960" height="540" fill="#DFF0E3" data-layer="bg"/><path data-layer="bg" fill="#9BCB7E" d="M0 430q240-40 480 0t480 0v110H0z"/><path data-layer="bg" fill="#7DB6E0" opacity=".5" d="M0 470q240-20 480 0t480 0v70H0z"/>
    <circle data-layer="bg" cx="860" cy="80" r="40" fill="#FFD84D"/>${[[120, 430], [760, 440], [880, 420]].map(([x, y]) => `<path data-layer="bg" d="M${x} ${y}q-10-50 0-80M${x} ${y}q20-40 30-60" stroke="#4F8A3C" stroke-width="5" fill="none" stroke-linecap="round"/>`).join('')}`; },
  cap(H) { return `<g data-cap="1" data-layer="caption"><rect x="40" y="478" width="880" height="48" rx="14" fill="#2F3B57"/><text x="480" y="510" text-anchor="middle" font-family="${H.FONT}" font-weight="700" font-size="22" fill="#fff"></text></g>`; }
};

CamLib.scene({
  id: 'esl6-sundew-catch', kind: 'scene', subject: 'ESL', stages: [6], activity: 'Listening picture (Track 23)',
  title: { en: 'How the sundew catches an insect', vi: 'Cây gọng vó bắt côn trùng như thế nào' },
  keywords: { en: 'sundew carnivorous plant insect sticky hair leaf listening track 23', vi: 'cây gọng vó cây ăn thịt côn trùng chất dính lông lá bài nghe' },
  versions: [{
    v: 1, date: '2026-12-06', notes: 'First version, drawn from the four listening questions; the recording itself is waiting to be matched (timestamps).',
    w: 960, h: 540, params: [],
    dur: () => 16, studentEnd: () => 7.5,   // while listening, the learner only sees the leaf and the insect getting stuck: what happens next answers the questions
    alt: () => 'A sundew leaf with red hairs, each with a shining drop; a fly lands on it and gets stuck.',
    captions: () => [[0, 'A sundew leaf in a wet, sunny place.'], [1.6, 'Each tiny hair has something sticky at the end.'], [3.2, 'An insect flies to the leaf …'], [5.6, '… lands, and gets stuck.'], [7.5, 'Why did the insect come to the leaf?'], [10, 'What does the leaf do next?'], [13.5, 'Check your answers with your teacher.']],
    phases: [{ id: 'see', label: 'While listening', t0: () => 0, t1: () => 7.5 }, { id: 'check', label: 'Checking answers', t0: () => 7.5, t1: () => 16 }],
    draw(P, H) { const { PAL, label } = H;
      return ESL_PLANT.ground(H) + ESL_PLANT.sundew(470, 330, H)
        + `<g class="smell" data-layer="solution" data-part="smell lines">${[0, 1, 2].map(i => `<path class="sm" d="M${430 + i * 40} 190q-10-20 0-40t0-40" stroke="${PAL.pink}" stroke-width="5" fill="none" stroke-linecap="round"/>`).join('')}</g>`
        + `<g class="flywrap">${ESL_PLANT.fly(140, 120, H)}</g>`
        + `<g class="lab">` + label(300, 170, 'tiny hairs', { part: 'tiny hairs', size: 20 }) + H.arrow(352, 176, 418, 212)
        + label(720, 250, 'sticky liquid', { part: 'sticky liquid', size: 20 }) + H.arrow(650, 244, 562, 200) + `</g>`
        + ESL_PLANT.cap(H); },
    timeline: () => [
      { sel: '.hair', kf: [{ opacity: 0 }, { opacity: 1 }], at: 1.4, stag: 0.06, dur: 0.3 },
      { sel: '.drop', kf: [{ opacity: .6 }, { opacity: 1 }, { opacity: .6 }], at: 1.6, dur: 1.2, loop: true },
      { sel: '.fly .wings', kf: [{ transform: 'scaleY(1)' }, { transform: 'scaleY(.3)' }, { transform: 'scaleY(1)' }], at: 0, dur: 0.12, loop: true, origin: '50% 100%' },
      // one item per element: a second item on the same element would hold its first frame from t = 0 (fill: both)
      { sel: '.flywrap', kf: [{ transform: 'translate(0,0) scale(1)' }, { transform: 'translate(190px,10px) scale(1)', offset: .133 }, { transform: 'translate(365px,40px) scale(1)', offset: .267 }, { transform: 'translate(365px,40px) scale(1)', offset: .8 }, { transform: 'translate(352px,58px) scale(.6)' }], at: 3.2, dur: 9, ease: 'ease-in-out', origin: '50% 50%' },
      { sel: '.fly', kf: [{ transform: 'translate(0,0)' }, { transform: 'translate(-3px,1px)' }, { transform: 'translate(3px,-1px)' }, { transform: 'translate(0,0)' }], at: 5.6, dur: 0.25, loop: true },   // stuck: it wriggles but stays
      { sel: '.lab', kf: [{ opacity: 0 }, { opacity: 1 }], at: 2.2, dur: 0.5 }, { sel: '.smell', kf: [{ opacity: 0 }, { opacity: 1 }], at: 7.5, dur: 0.4 },
      { sel: '.smell .sm', kf: [{ opacity: 0, transform: 'translateY(10px)' }, { opacity: 1, transform: 'translateY(-8px)' }, { opacity: 0, transform: 'translateY(-22px)' }], at: 7.5, stag: 0.3, dur: 1.6, loop: true },
      { sel: '.leafhead', kf: [{ transform: 'rotate(0) scaleX(1)' }, { transform: 'rotate(16deg) scale(.72,.86)' }], at: 10, dur: 2.2, origin: '50% 100%' }],
    // no answer keys in this file: it is served publicly with the library, and the app grades these questions with sealed keys
    sheet: {
      place: 'ESL Stage 6 · Unit 3 · Lesson 3.3 Plants that eat insects · Listening (Track 23), Core questions e6u03s3r02–r05.',
      source: 'Chờ đối chiếu nguồn: the licensed recording (cup:ge6/track23, a girl explains how one carnivorous plant catches insects) has no transcript in CamDay yet, so the timestamps are not checked. The scene follows the four questions and their sealed answers (see the marking view, not this page).',
      task: 'Listen and complete: where the sundew grows, what is at the end of each hair, why the insect goes onto the leaf, what the leaf does.',
      context: 'One sundew leaf on its stem in a wet, sunny place; one fly. The fly flies in from the left, lands on the hair tips and is stuck. No people.',
      exact: 'Red hairs, each with something sticky at the tip (the fly wriggles but stays). The leaf moves slowly (2.2 s) – it does not snap shut like the flytrap. No words on the picture that fill a gap in the questions.',
      order: 'While listening (0–7.5 s): leaf, hairs, tips, the fly lands and is stuck. Checking answers (teacher, from 7.5 s): smell lines, the leaf closes around the fly.',
      stage: 'Stage 6: a clear real-life picture with two labels (tiny hairs, sticky liquid); the details that answer questions stay hidden until the answers are checked.',
      check: 'In student mode nothing shows what attracts the insect or what the leaf does. No label repeats a gap word. After the recording is matched, check the moment the fly lands against the audio.' },
    sources: [{ kind: 'question', ref: 'ESL S6 3.3 · e6u03s3r02', text: 'Where does the sundew grow? In Australia and South ___.' }, { kind: 'question', ref: 'e6u03s3r03', text: 'What is at the end of each tiny hair? A sticky ___ of liquid.' },
              { kind: 'question', ref: 'e6u03s3r04', text: 'Why does the insect go onto the leaf? (multiple choice)' }, { kind: 'question', ref: 'e6u03s3r05', text: 'The leaf curls around the insect and ___ it.' },
              { kind: 'audio', ref: 'cup:ge6/track23', text: 'Licensed recording – played only to signed-in learners; transcript not stored.', pending: true }]
  }]
});

CamLib.scene({
  id: 'esl6-flytrap-two-touches', kind: 'scene', subject: 'ESL', stages: [6], activity: 'Reading picture (flytrap fact card)',
  title: { en: 'Why the Venus flytrap needs two touches', vi: 'Vì sao cây bắt ruồi cần hai lần chạm' },
  keywords: { en: 'venus flytrap carnivorous plant two touches hairs close raindrop insect reading fact card', vi: 'cây bắt ruồi venus cây ăn thịt hai lần chạm lông đóng lại giọt mưa côn trùng bài đọc thẻ thông tin' },
  versions: [{
    v: 1, date: '2026-12-06', notes: 'First version, from the CamDay reading text (the flytrap fact card).',
    w: 960, h: 540, params: [],
    dur: () => 15, studentEnd: () => 15,   // the text gives the reason; the picture only shows it, so the learner may watch it all while reading
    alt: () => 'A Venus flytrap leaf with two halves. A raindrop touches a hair once and the trap stays open; an ant touches the hairs twice and the trap closes.',
    captions: () => [[0, 'The leaf has two halves, like a mouth.'], [2, 'A raindrop touches a hair once …'], [4.2, '… and the trap stays open.'], [6.5, 'An ant touches the hairs: one …'], [8.6, '… two!'], [9.2, 'The halves close in less than a second.'], [11.5, 'Two touches, so it does not close on a falling raindrop.']],
    phases: [{ id: 'drop', label: 'One touch (a raindrop)', t0: () => 0, t1: () => 6.5 }, { id: 'ant', label: 'Two touches (an insect)', t0: () => 6.5, t1: () => 15 }],
    draw(P, H) { const { K, PAL, label } = H;
      // side view: two lobes on a hinge at (480, 340), open like a mouth (±38°); each lobe is drawn upright and turned by the timeline
      const lobe = (s, cls, part) => `<g class="${cls}" data-layer="obj" data-part="${part}"><path ${K(PAL.ink, 3)} fill="#9BD36B" d="M0 0C${s * 120} -30 ${s * 110} -150 0 -185z"/><path fill="#E0604A" d="M${s * 3} -12C${s * 80} -36 ${s * 78} -140 ${s * 3} -172z"/>
        ${[...Array(9)].map((_, i) => { const y = -30 - i * 18, x = s * (Math.sin((i + 1) / 10 * Math.PI) * 88 + 8); return `<path ${K(PAL.ink, 2.5)} d="M${x.toFixed(0)} ${y}l${s * 26} ${-6 - i}"/>`; }).join('')}
        <path class="trig t${s < 0 ? 0 : 1}" data-part="trigger hairs" ${K('#6B2F1E', 3.5)} d="M${s * 8} -60l${s * 22} -6M${s * 8} -110l${s * 20} -4"/></g>`;
      return ESL_PLANT.ground(H) + `<path ${K('#5DA34B', 7)} fill="none" d="M480 340q-10 60 0 110"/>`
        + `<g transform="translate(480 340)">${lobe(-1, 'lobeL', 'left half')}${lobe(1, 'lobeR', 'right half')}</g>`
        + `<g class="ant" data-layer="char" data-part="ant"><ellipse cx="0" cy="0" rx="10" ry="7" fill="#3B2416"/><circle cx="16" cy="-2" r="6" fill="#3B2416"/><circle cx="-15" cy="2" r="8" fill="#3B2416"/><path ${K('#3B2416', 2)} d="M-8 6l-6 10M2 6l0 10M10 4l6 10"/></g>`
        + `<circle class="rain" data-layer="obj" data-part="raindrop" cx="426" cy="60" r="10" fill="${PAL.water}" ${K(PAL.ink, 2)}/>`
        + `<g class="c1" data-layer="label" data-part="touch count">${label(250, 170, '1 touch: stays open', { size: 20, color: PAL.blue })}</g>`
        + `<g class="c2" data-layer="label" data-part="touch count">${label(720, 170, '2 touches: closes!', { size: 20, color: PAL.red })}</g>`
        + `<g class="why" data-layer="solution" data-part="reason">${label(480, 44, 'Why two touches? So it does not close on a raindrop.', { size: 20, layer: 'solution', color: PAL.green })}</g>`
        + ESL_PLANT.cap(H); },
    timeline: () => [
      { sel: '.rain', kf: [{ transform: 'translateY(0)', opacity: 1 }, { transform: 'translateY(234px)', opacity: 1, offset: .85 }, { transform: 'translateY(240px)', opacity: 0 }], at: 2, dur: 2.2, ease: 'ease-in' },
      // the left hairs flash for the raindrop (3.9 s) and for the ant's second touch (8.6 s): one item, so neither hides the other
      { sel: '.trig.t0', kf: [{ stroke: '#6B2F1E' }, { stroke: '#FFD84D', offset: .04 }, { stroke: '#6B2F1E', offset: .1 }, { stroke: '#6B2F1E', offset: .78 }, { stroke: '#FFD84D', offset: .82 }, { stroke: '#6B2F1E' }], at: 3.7, dur: 6, ease: 'linear' },
      { sel: '.trig.t1', kf: [{ stroke: '#6B2F1E' }, { stroke: '#FFD84D' }, { stroke: '#6B2F1E' }], at: 7.4, dur: 0.6 },
      { sel: '.c1', kf: [{ opacity: 0 }, { opacity: 1 }], at: 4.2, dur: 0.4 },
      { sel: '.ant', kf: [{ transform: 'translate(800px,420px)', opacity: 1 }, { transform: 'translate(640px,400px)', offset: .3 }, { transform: 'translate(545px,285px)', offset: .5 }, { transform: 'translate(432px,288px)', offset: .75 }, { transform: 'translate(452px,290px)', opacity: 1, offset: .9 }, { transform: 'translate(462px,290px)', opacity: 0 }], at: 5.6, dur: 4, ease: 'linear' },
      { sel: '.lobeL', kf: [{ transform: 'rotate(-38deg)' }, { transform: 'rotate(-3deg)' }], at: 9.2, dur: 0.5, ease: 'cubic-bezier(.7,0,.9,.4)' },
      { sel: '.lobeR', kf: [{ transform: 'rotate(38deg)' }, { transform: 'rotate(3deg)' }], at: 9.2, dur: 0.5, ease: 'cubic-bezier(.7,0,.9,.4)' },
      { sel: '.c2', kf: [{ opacity: 0 }, { opacity: 1 }], at: 9.3, dur: 0.4 }, { sel: '.why', kf: [{ opacity: 0 }, { opacity: 1 }], at: 11.5, dur: 0.6 }],
    sheet: {
      place: 'ESL Stage 6 · Unit 3 · Lesson 3.3 Plants that eat insects · Reading “The sundew and the flytrap” (fact cards), the Venus flytrap card; Read questions e6u03s3e04, e05, e07.',
      source: 'CamDay reading text, Venus flytrap card: the leaf has two halves, like a mouth; when an insect touches the hairs inside twice, the halves close in less than a second; two touches, so it does not close on a falling raindrop.',
      task: 'Read the fact cards: find the card that explains the two touches; compare how fast the two plants move.',
      context: 'One flytrap leaf: two green halves with red insides and teeth, two trigger hairs inside each half. A raindrop falls on one hair; later an ant walks in and touches the hairs twice.',
      exact: 'One touch – stays open; two touches – closes; closing takes less than a second (0.5 s here). The sundew scene moves slowly (2.2 s), as in the texts.',
      order: 'Raindrop (0–6.5 s) then ant (6.5–15 s). The reason (so it does not close on a raindrop) is in the answer layer.',
      stage: 'Stage 6 reading support: the picture follows the card in order and adds no facts that are not in the text.',
      check: 'Counts of touches; speed of the snap (well under 1 s); no paragraph numbers on the picture.' },
    sources: [{ kind: 'text', ref: 'ESL S6 3.3 · Read · Venus flytrap card', text: 'Two halves like a mouth; two touches on the hairs inside; closes in less than a second; not on a falling raindrop.' },
              { kind: 'question', ref: 'e6u03s3e05', text: 'Which plant moves fastest? (multiple choice)' }]
  }]
});
