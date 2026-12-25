/* Stage 8 · Unit 4 · The structure of an atom – unit experiment: build atoms from protons, neutrons and electrons */
(function () {
  const { tone, dragKit, press } = CamExp.kit;
  const EL = ['', 'hydrogen H', 'helium He', 'lithium Li', 'beryllium Be', 'boron B', 'carbon C', 'nitrogen N', 'oxygen O', 'fluorine F', 'neon Ne', 'sodium Na', 'magnesium Mg', 'aluminium Al'];
  CamExp.add('stage8-unit04', {
    title: 'Build an atom',
    aim: 'Build atoms from protons, neutrons and electrons, and find out what decides which element an atom is.',
    goal: 'build atoms and see how protons, neutrons and electrons are arranged.',
    video: 'media/xpv/s8u04-guide.mp4', poster: 'media/xpv/s8u04-guide.jpg',
    brief: {
      task: 'Drag protons and neutrons into the nucleus, and electrons into the shells around it. The panel tells you what you have made. Build a helium atom, a carbon atom and a sodium atom – each one neutral.',
      todo: ['Drag (or tap) particles from the left to add them. Tap a particle in the atom to take it out.', 'Watch the panel: the number of protons decides the element.', 'Make each atom neutral: the same number of electrons as protons.'],
      nottodo: ['Place the electrons in their shells – they fill the shells by themselves.', 'Learn the Periodic Table – the panel names the element.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: helium has 2 protons, 2 neutrons and 2 electrons.',
    missions: [
      { id: 'he', short: 'Build helium', t: 'Build a helium atom (2 p, 2 n, 2 e)', how: 'Add 2 protons and 2 neutrons to the nucleus, and 2 electrons.' },
      { id: 'c', short: 'Build carbon', t: 'Build a carbon atom (6 p, 6 n, 6 e)', how: 'Add particles until the panel says carbon, mass number 12, charge 0.' },
      { id: 'na', short: 'Build sodium', t: 'Build a sodium atom (11 p, 12 n, 11 e)', how: 'Keep adding until the panel says sodium, mass number 23, charge 0. See how the third shell starts.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Protons, neutrons and electrons to drag into an atom, and a panel naming the atom you have built' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#141A2E' }));
      const K = dragKit(svg, api);
      const CX = 470, CY = 290, SHR = [95, 150, 205], CAP = [2, 8, 8];
      SHR.forEach(r => add(S('circle', { cx: CX, cy: CY, r, fill: 'none', stroke: '#3B4766', 'stroke-width': 2, 'stroke-dasharray': '6 6' })));
      add(S('circle', { cx: CX, cy: CY, r: 52, fill: '#1F2840', stroke: '#3B4766', 'stroke-width': 2 }), S('text', { x: CX, y: CY + 74, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#8A94A6!important' }, 'nucleus'));
      const nucG = add(S('g')), eG = add(S('g', { class: 'xp-orbit', style: `transform-origin:${CX}px ${CY}px` }));
      const C = { p: '#E2231A', n: '#9AA6B8', e: '#3F9BEA' }, SIGN = { p: '+', n: '', e: '−' };
      const ball = (k, x, y, r) => S('g', { transform: `translate(${x} ${y})` }, S('circle', { r, fill: C[k], stroke: '#fff', 'stroke-width': 1.5 }), S('text', { y: 5, 'text-anchor': 'middle', style: `font:700 ${r + 2}px system-ui;fill:#fff` }, SIGN[k]));
      const st = { p: 0, n: 0, e: 0 };
      // the sources
      const SRC = [['p', 'proton', 150], ['n', 'neutron', 290], ['e', 'electron', 430]].map(([k, name, y]) => {
        add(S('text', { x: 90, y: y + 44, 'text-anchor': 'middle', class: 'xp-sm2', style: 'fill:#C9D3E0!important' }, name + (k === 'p' ? ' (+1)' : k === 'e' ? ' (−1)' : ' (0)')));
        const it = K.item(add(S('g', {}, S('circle', { r: 30, fill: '#fff', 'fill-opacity': .01 }), ball(k, 0, 0, 20))), { label: name, kind: k, home: [90, y] });
        it.tap = () => change(k, 1); return it;
      });
      add(S('text', { x: 90, y: 90, 'text-anchor': 'middle', class: 'xp-lbl2', style: 'fill:#fff!important' }, 'drag or tap'));
      // the panel
      const P = add(S('g'));
      function panel() {
        P.innerHTML = '';
        const name = EL[st.p] || (st.p ? 'element ' + st.p : 'nothing yet'), q = st.p - st.e;
        P.append(S('rect', { x: 720, y: 60, width: 220, height: 300, rx: 14, fill: '#1F2840', stroke: '#3B4766', 'stroke-width': 2 }),
          S('text', { x: 830, y: 100, 'text-anchor': 'middle', style: 'font:800 26px system-ui;fill:#FFD84D' }, name.split(' ')[1] || '?'),
          S('text', { x: 830, y: 128, 'text-anchor': 'middle', class: 'xp-lbl2', style: 'fill:#fff!important' }, name.split(' ')[0]),
          ...[['protons', st.p], ['neutrons', st.n], ['electrons', st.e], ['mass number', st.p + st.n], ['charge', q === 0 ? '0 (neutral)' : (q > 0 ? '+' : '−') + Math.abs(q) + ' (an ion)']].map(([a, b], i) => S('text', { x: 740, y: 170 + i * 36, class: 'xp-lbl2', style: 'fill:#C9D3E0!important' }, `${a}: ${b}`)));
      }
      const out = (b, k, stop) => { const f = () => { if (!api.demoing) change(k, -1); }; if (stop) press(b, `take out one ${{ p: 'proton', n: 'neutron', e: 'electron' }[k]}`, f); else b.addEventListener('click', f); b.style.cursor = 'pointer'; return b; };   // one stop for the tab key per kind
      function draw() {
        nucG.innerHTML = ''; eG.innerHTML = '';
        const nuc = []; for (let i = 0; i < Math.max(st.p, st.n); i++) { if (i < st.p) nuc.push('p'); if (i < st.n) nuc.push('n'); }
        nuc.forEach((k, i) => { const r = 6 * Math.sqrt(i), a = i * 2.4; nucG.append(out(ball(k, CX + Math.cos(a) * r, CY + Math.sin(a) * r, 10), k, i === nuc.lastIndexOf(k))); });
        // in the guide: a ring around the one outer electron of neutral sodium
        let left = st.e; SHR.forEach((R, s) => { const n = Math.min(CAP[s], left); left -= n; for (let i = 0; i < n; i++) { const a = i / n * 2 * Math.PI - Math.PI / 2, b = ball('e', CX + Math.cos(a) * R, CY + Math.sin(a) * R, 9); if (api.demoing && s === 2 && st.e === 11 && st.p === 11) b.append(S('circle', { r: 17, fill: 'none', stroke: '#FFD84D', 'stroke-width': 3 })); eG.append(out(b, 'e', !left && i === n - 1)); } });
        panel();
      }
      function change(k, d) {
        if (d > 0 && k !== 'e' && st[k] >= 13) return api.slip('That is enough for this model.');
        if (d > 0 && k === 'e' && st.e >= 18) return api.slip('The three shells are full.');
        st[k] = Math.max(0, st[k] + d); tone(d > 0 ? 'clink' : 'drip'); draw(); check();
      }
      function check() {
        const is = (p, n) => st.p === p && st.n === n && st.e === p;
        if (is(2, 2)) api.done('he', 'Helium: 2 protons, 2 neutrons and 2 electrons. The first shell is full.');
        else if (is(6, 6)) api.done('c', 'Carbon: 6 protons. Its electrons are arranged 2, 4.');
        else if (is(11, 12)) api.done('na', 'Sodium: 11 protons. Its electrons are arranged 2, 8, 1 – one electron in the third shell.');
        else if (st.p && st.e === st.p) api.say(`A neutral ${EL[st.p].split(' ')[0]} atom with mass number ${st.p + st.n}.`);
        else if (st.p && st.e !== st.p) api.say(`This is a ${EL[st.p] ? EL[st.p].split(' ')[0] : ''} ion: protons and electrons are not equal.`);
        if (api.demoing && is(11, 12)) api.say('Na • 11p = 11e • shells 2, 8, 1', 'ok');   // the guide has 2 s left: a line that can be read in that time
      }
      const atomT = K.target(null, [CX - 220, CY - 220, 440, 440], { label: 'the atom', accept: it => ['p', 'n', 'e'].includes(it.kind), take: async it => {
        const d = Math.hypot(it.x - CX, it.y - CY);
        if (it.kind !== 'e' && d > 70) return api.slip(`${it.label[0].toUpperCase() + it.label.slice(1)}s go in the nucleus, in the middle.`), false;
        if (it.kind === 'e' && d < 60) return api.slip('Electrons do not go in the nucleus – they move in shells around it.'), false;
        change(it.kind, 1); return false; } });
      draw();
      const goal = () => !api.is('he') ? [2, 2] : !api.is('c') ? [6, 6] : [11, 12];
      function hint() {
        const [p, n] = goal();
        for (const [k, want] of [['p', p], ['n', n], ['e', p]]) { if (st[k] > want) return { from: k === 'e' ? [CX + SHR[0], CY] : [CX, CY], say: `Too many ${k === 'p' ? 'protons' : k === 'n' ? 'neutrons' : 'electrons'} – tap one in the atom to take it out.` }; if (st[k] < want) { const s = SRC.find(x => x.kind === k); return { from: [s.x, s.y], to: k === 'e' ? [CX + SHR[1], CY] : [CX, CY], say: `Add ${want - st[k]} more ${s.label}${want - st[k] > 1 ? 's' : ''}.` }; } }
        return { from: [CX, CY], say: 'Check the panel.' };
      }
      async function makeTo(p, n, hand) { for (const [k, want] of [['p', p], ['n', n], ['e', p]]) { const s = SRC.find(x => x.kind === k); let first = true; while (st[k] < want) { if (hand && first) await hand([s.x, s.y], k === 'e' ? [CX + SHR[1], CY] : [CX, CY]); first = false; change(k, 1); await api.wait(hand ? 260 : 10); } } }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the atom lab. Drag protons and neutrons into the nucleus, and electrons into the shells around it.'); await cue(0, 4000);
        await say('Goal one. Helium has two protons, two neutrons and two electrons. Watch the panel name your atom.'); await makeTo(2, 2, a.hand); await cue(1, 800);
        await say('Goal two. Carbon has six protons. Its six electrons fill the shells: two, then four.'); await makeTo(6, 6, a.hand); await cue(2, 800);
        await say('Goal three. Build sodium. The number of protons decides the element. Keep the atom neutral.'); await makeTo(11, 12, a.hand); await cue(3, 1500);
      }
      async function auto() { await makeTo(2, 2); await makeTo(6, 6); await makeTo(11, 12); }   // tests only
      const report = () => ['The number of protons decides the element: 2 is helium, 6 is carbon, 11 is sodium.', 'Mass number = protons + neutrons. A neutral atom has as many electrons as protons.', 'Electrons fill shells from the inside: 2, then 8, then 8. Sodium is 2, 8, 1.'];
      return { hint, demo, auto, report };
    }
  });
})();
