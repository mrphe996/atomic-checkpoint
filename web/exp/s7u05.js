/* Stage 7 · Unit 5 · Decomposers – unit experiment: which conditions make bread go mouldy fastest? */
(function () {
  const { tone, dragKit, slider } = CamExp.kit;
  CamExp.add('stage7-unit05', {
    title: 'Mould on bread',
    aim: 'Find out which conditions help mould – a decomposer – grow on bread: warm or cold, damp or dry.',
    goal: 'test how warmth and water affect mould, a decomposer.',
    video: 'media/xp/s7u05-guide.mp4', poster: 'media/xp/s7u05-guide.jpg',
    brief: {
      task: 'Mould is a fungus that breaks down (decomposes) dead material. Four slices of the same bread are sealed in bags. Give each bag a different mix of warm or cold and damp or dry, then watch a week go by.',
      todo: ['Spray water on two of the bags while they are on the table.', 'Put two bags in the fridge (cold) and two in the cupboard (warm), so every bag has a different mix.', 'Move through seven days, then mark the bag with the most mould.'],
      nottodo: ['Open the bags – mould spores can make people ill.', 'Count every spot – just compare.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: give each bag a different mix of warm or cold, damp or dry.',
    missions: [
      { id: 'setup', short: 'Set up four conditions', t: 'Set up four different conditions', how: 'Drag the sprayer onto two bags on the table. Then drag two bags into the fridge and two into the warm cupboard – one damp and one dry in each.' },
      { id: 'days', short: 'Watch a week go by', t: 'Watch the bread for a week', how: 'Drag the days slider slowly up to day 7 and watch the bags.' },
      { id: 'best', short: 'Find the best conditions', t: 'Find the best conditions for mould', how: 'Drag the "most mould" ribbon onto the bag with the most mould.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: four bags of bread, a water sprayer, a fridge at 4 degrees, a warm cupboard at 25 degrees and a days slider' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      add(S('rect', { x: 14, y: 462, width: 500, height: 10, rx: 3, fill: '#B89A74' }), S('text', { x: 264, y: 490, 'text-anchor': 'middle', class: 'xp-sm2' }, 'the table'));
      const K = dragKit(svg, api);
      const st = { day: 0 };
      // the fridge and the cupboard, two shelves each
      const box = (x, w, fill, label, temp) => { add(S('rect', { x, y: 110, width: w, height: 330, rx: 12, fill, stroke: '#2F3B57', 'stroke-width': 3 }), S('path', { d: `M${x + 10} 275h${w - 20}`, stroke: '#2F3B57', 'stroke-width': 3 }), S('text', { x: x + w / 2, y: 96, 'text-anchor': 'middle', class: 'xp-lbl2' }, label), S('text', { x: x + w / 2, y: 462, 'text-anchor': 'middle', class: 'xp-sm2' }, temp)); };
      box(520, 190, '#E3F1FB', 'fridge', '4 °C – cold'); box(740, 190, '#FCE9D6', 'warm cupboard', '25 °C – warm');
      const SLOT = [[615, 200, 'cold'], [615, 362, 'cold'], [835, 200, 'warm'], [835, 362, 'warm']].map(([x, y, t]) => ({ x, y, t, bag: null }));
      // four bags of bread
      const RATE = { 'warm,1': 1, 'warm,0': .22, 'cold,1': .12, 'cold,0': 0 };
      const bags = [0, 1, 2, 3].map(i => {
        const spots = Array.from({ length: 40 }, (_, k) => S('circle', { cx: api.rnd(-44, 44), cy: api.rnd(-28, 30), r: api.rnd(3, 9), fill: ['#4F7A3A', '#6E8C4A', '#3E5F8A', '#7A7F3A'][k % 4], opacity: 0 }));
        const drops = S('g', { opacity: 0 }, ...[[-30, -34], [0, -40], [28, -32]].map(([x, y]) => S('path', { d: `M${x} ${y}q-5 8 0 10q5 -2 0 -10z`, fill: '#5AA7E0' })));
        const g = add(S('g', {}, S('rect', { x: -66, y: -58, width: 132, height: 116, rx: 16, fill: '#fff', 'fill-opacity': .55, stroke: '#9AA6B8', 'stroke-width': 2 }),
          S('path', { d: 'M-52 -30q0 -22 26 -22h52q26 0 26 22v66h-104z', fill: '#E9C58A', stroke: '#B88A3E', 'stroke-width': 4 }), S('path', { d: 'M-44 -26q0 -16 20 -16h48q20 0 20 16v56h-88z', fill: '#F7E3B5' }), ...spots, drops,
          S('text', { x: 0, y: 52, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, 'bag ' + 'ABCD'[i])));
        const b = K.item(g, { label: 'bag ' + 'ABCD'[i], kind: 'bag', home: [80 + i * 122, 400] });
        Object.assign(b, { i, damp: false, slot: null, spots, drops });
        b.pick = () => { if (st.day > 0) { api.slip('Never open or move the bags once the test has started – mould spores can make you ill.'); return false; } if (b.slot) { b.slot.bag = null; b.slot = null; } };
        return b;
      });
      const cond = b => b.slot ? b.slot.t + ',' + (b.damp ? 1 : 0) : null;
      const sprayer = K.item(add(S('g', {}, S('rect', { x: -16, y: -40, width: 32, height: 56, rx: 8, fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-8 -40v-12h22v8', fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('text', { x: 0, y: -8, 'text-anchor': 'middle', class: 'xp-sm2' }, 'water'))), { label: 'water sprayer', kind: 'spray', home: [70, 230] });
      add(S('text', { x: 70, y: 268, 'text-anchor': 'middle', class: 'xp-sm2' }, 'sprayer'));
      bags.forEach(b => K.target(null, [b.home[0] - 66, b.home[1] - 60, 132, 120], { label: 'the table spot of ' + b.label, accept: it => it.kind === 'spray', take: async it => {
        if (b.slot || Math.hypot(b.x - b.home[0], b.y - b.home[1]) > 4) return api.slip('Spray the bags while they are on the table.'), false;
        if (st.day > 0) return false;
        if (b.damp) return api.slip(`${b.label} is already damp.`), false;
        await K.tween(it, [b.x + 40, b.y - 60], 200); tone('pour'); b.damp = true; b.drops.setAttribute('opacity', 1); api.say(`${b.label} is now damp.`); return false; } }));
      SLOT.forEach(s => K.target(null, [s.x - 90, s.y - 75, 180, 150], { label: `a shelf in the ${s.t === 'cold' ? 'fridge' : 'warm cupboard'}, ${s.y < 300 ? 'top' : 'bottom'}`, accept: it => it.kind === 'bag', take: async it => {
        if (st.day > 0) return false;
        if (s.bag) return api.slip('That shelf already has a bag.'), false;
        s.bag = it; it.slot = s; await K.tween(it, [s.x, s.y], 220); tone('clink'); checkSetup(); return true; } }));
      function checkSetup() {
        if (api.is('setup')) return;
        if (!bags.every(b => b.slot)) return api.say('Good. Keep going until all four bags are stored.');
        const c = new Set(bags.map(cond));
        if (c.size === 4) return api.done('setup', 'Each bag has a different mix of temperature and water. Now move the days slider.');
        api.slip(bags.filter(b => b.damp).length !== 2 ? 'You need exactly two damp bags. Start again to re-spray, or move the bags so each mix is different.' : 'Two bags have the same mix. Put one damp and one dry bag in the fridge, and one of each in the cupboard.');
      }
      const daysS = slider(svg, 560, 500, 320, 0, 7, 1, 0, v => setDay(v), api, { title: 'days', label: 'days' });
      function setDay(v) {
        if (!api.is('setup')) { daysS.set(0, true); return api.slip('Set up all four bags first.'); }
        if (v < st.day) { daysS.set(st.day, true); return; }
        st.day = v; tone('drip');
        bags.forEach(b => { const n = Math.round(40 * RATE[cond(b)] * Math.pow(v / 7, 1.4)); b.spots.forEach((s, k) => s.setAttribute('opacity', k < n ? .9 : 0)); });
        api.say(v === 7 ? 'One week later. Compare the bags.' : `Day ${v}.`);
        if (v === 7) api.done('days', 'Which bag has the most mould?');
      }
      const ribbon = K.item(add(S('g', {}, S('path', { d: 'M-50 -16h100l-12 16l12 16h-100l12 -16z', fill: '#E2231A', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 0, y: 5, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#fff!important;font-weight:700' }, 'most mould'))), { label: 'most mould ribbon', kind: 'ribbon', home: [300, 60] });
      const best = () => bags.find(b => cond(b) === 'warm,1');
      SLOT.forEach(s => K.target(null, [s.x - 90, s.y - 75, 180, 150], { label: `the bag on the ${s.y < 300 ? 'top' : 'bottom'} ${s.t} shelf`, accept: it => it.kind === 'ribbon', take: async it => {
        if (!api.is('days')) return api.slip('Wait a week first – move the days slider to 7.'), false;
        if (s.bag !== best()) return api.slip('Look closely – which bag has the most green and blue spots?'), false;
        await K.tween(it, [s.x, s.y - 74], 200); it.lock = true; tone('clink');
        api.done('best', 'Mould grows fastest when it is warm and damp. Cold and dry slow decomposers down – that is why we keep food in the fridge.'); return true; } }));
      function hint(mid) {
        if (mid === 'setup') {
          const damp = bags.filter(b => b.damp).length;
          if (damp < 2) { const b = bags.find(x => !x.damp && !x.slot); if (b) return { from: [sprayer.x, sprayer.y], to: [b.x, b.y], say: `Spray water onto ${b.label}.` }; }
          const want = ['cold,1', 'cold,0', 'warm,1', 'warm,0'].find(c => !bags.some(b => cond(b) === c));
          const b = bags.find(x => !x.slot && want && (x.damp ? 1 : 0) === +want[5]) || bags.find(x => !x.slot);
          const s = SLOT.find(x => !x.bag && x.t === (want || '').slice(0, 4)) || SLOT.find(x => !x.bag);
          return b && s ? { from: [b.x, b.y], to: [s.x, s.y], say: `Put ${b.label} (${b.damp ? 'damp' : 'dry'}) in the ${s.t === 'cold' ? 'fridge' : 'warm cupboard'}.` } : { from: [bags[0].x, bags[0].y], say: 'Two bags have the same mix. Press Start again to try a new set-up.' };
        }
        if (mid === 'days') return { from: daysS.knobXY(), to: daysS.xyOf(7), say: 'Drag the days slider to 7.' };
        const b = best(); return { from: [ribbon.x, ribbon.y], to: [b.x, b.y], say: 'Drag the ribbon onto the bag with the most mould.' };
      }
      const take = (lbl, it) => K.targets.find(t => t.label === lbl).take(it);
      async function setup(hand) {
        for (const b of [bags[0], bags[2]]) { if (hand) await hand([sprayer.x, sprayer.y], [b.x, b.y]); await take('the table spot of ' + b.label, sprayer); }
        sprayer.back();
        for (const [b, s] of [[bags[0], 2], [bags[1], 3], [bags[2], 0], [bags[3], 1]]) { if (hand) await hand([b.x, b.y], [SLOT[s].x, SLOT[s].y]); await SLOTT[s].take(b); }
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Mould is a decomposer. Which conditions help it grow on bread: warm or cold, damp or dry?'); await cue(0, 4000);
        await say('Goal one. Spray two bags with water. Then put one damp and one dry bag in the fridge, and one of each in the warm cupboard.'); await setup(a.hand); await cue(1, 800);
        await say('Goal two. Move the days slider slowly, and watch the bags for a week. Never open the bags.'); await a.hand(daysS.knobXY(), daysS.xyOf(7)); for (let d = 1; d <= 7; d++) { daysS.set(d); await api.wait(450); } await cue(2, 800);
        await say('Goal three. Drag the ribbon onto the bag with the most mould. Which conditions did it have?'); await a.hand([ribbon.x, ribbon.y], [best().x, best().y]); await cue(3, 2500);
      }
      async function auto() {   // tests only: reach every goal
        await setup();
        daysS.set(7); const s = SLOT.find(x => x.bag === best()); ribbon.place(s.x, s.y); await RIBT[SLOT.indexOf(s)].take(ribbon);
      }
      const SLOTT = K.targets.filter(t => /^a shelf/.test(t.label)), RIBT = K.targets.filter(t => /^the bag on/.test(t.label));
      const report = () => ['Warm and damp: lots of mould. Warm and dry, or cold and damp: only a little. Cold and dry: none in a week.', 'Mould is a microorganism that decomposes dead material. It needs warmth and water to grow.', 'You changed one thing at a time and kept the bread the same – a fair test.'];
      return { hint, demo, auto, report };
    }
  });
})();
