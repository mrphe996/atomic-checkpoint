/* Stage 9 · Unit 3 · Variation and inheritance – unit experiment: natural selection of peppered moths */
(function () {
  const { tone, sbutton, notebook, press } = CamExp.kit;
  CamExp.add('stage9-unit03', {
    title: 'Peppered moths',
    aim: 'Be a hungry bird hunting moths on a tree, then watch over several generations how the moth population changes – first on pale bark, then on bark blackened by pollution.',
    goal: 'model natural selection with light and dark moths.',
    video: 'media/xp/s9u03-guide.mp4', poster: 'media/xp/s9u03-guide.jpg',
    brief: {
      task: 'Moths rest on tree bark. Some are pale, some are dark – this variation is inherited. You are a bird: tap the moths you can see before time runs out. The survivors breed, and their young look like them.',
      todo: ['Press Hunt and tap as many moths as you can in 8 seconds.', 'Hunt for three generations on the pale bark and watch the numbers.', 'Press "Sooty bark" (pollution) and hunt for three more generations.'],
      nottodo: ['Choose which moths to eat on purpose – just catch the ones you spot.', 'Do the maths – the percentages are worked out for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Hunt and catch moths!',
    missions: [
      { id: 'hunt', short: 'Hunt for moths', t: 'Hunt for moths', how: 'Press Hunt, then tap every moth you can see.' },
      { id: 'pale', short: 'Pale bark: 3 generations', t: 'Hunt for three generations on pale bark', how: 'Keep pressing Hunt. After each hunt, the survivors breed.' },
      { id: 'sooty', short: 'Sooty bark: 3 generations', t: 'Make dark moths the majority on sooty bark', how: 'Press "Sooty bark", then hunt for three more generations.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A tree trunk with pale and dark moths resting on it, hunt and pollution buttons, and a chart of the moth population' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#DDEFFA' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#8BAE6A' }));
      const nb = notebook(api, 'Results', ['Generation', 'Bark', 'Dark moths']);
      const bark = add(S('rect', { x: 160, y: 20, width: 520, height: 500, rx: 30, fill: '#D9D2C3' }));
      const lichen = add(S('g', {}, ...Array.from({ length: 70 }, (_, k) => S('ellipse', { cx: 180 + (k * 97) % 480, cy: 40 + (k * 61) % 460, rx: 8 + k % 9, ry: 4 + k % 5, fill: k % 3 ? '#E8E2D4' : '#BFB6A3', opacity: .9 }))));
      const soot = add(S('g', { opacity: 0 }, ...Array.from({ length: 60 }, (_, k) => S('ellipse', { cx: 180 + (k * 89) % 480, cy: 40 + (k * 67) % 460, rx: 10 + k % 9, ry: 5 + k % 5, fill: k % 2 ? '#2A2622' : '#4A443D' }))));
      const mothG = add(S('g'));
      const st = { gen: 0, sooty: false, pale: 0, sootGen: 0, dark: .3, moths: [], hunting: false };
      const mothArt = (dark) => S('g', {}, S('path', { d: 'M0 0l-14 -9q-6 8 2 14zM0 0l14 -9q6 8 -2 14z', fill: dark ? '#2B2724' : '#E6E0D2', stroke: dark ? '#1A1715' : '#CFC7B5', 'stroke-width': 1 }), S('ellipse', { rx: 2.5, ry: 7, fill: dark ? '#1A1715' : '#BDB4A0' }), ...(dark ? [] : [S('circle', { cx: -7, cy: -2, r: 1.2, fill: '#5B544A' }), S('circle', { cx: 7, cy: -2, r: 1.2, fill: '#5B544A' })]));
      function populate() {
        mothG.innerHTML = ''; st.moths = [];
        const n = 20, nd = Math.round(n * st.dark);
        for (let i = 0; i < n; i++) { const dark = i < nd, x = api.rnd(190, 650), y = api.rnd(50, 490); const g = S('g', { transform: `translate(${x} ${y}) rotate(${api.rnd(-30, 30)})`, style: 'cursor:pointer' }, S('circle', { r: 18, fill: '#fff', 'fill-opacity': .01 }), mothArt(dark)); mothG.append(g); const m = { dark, g, x, y, alive: true }; g.addEventListener('pointerdown', () => { if (!api.demoing) eat(m); }); press(g, dark ? 'dark moth' : 'pale moth', () => { if (!api.demoing) eat(m); }); g.setAttribute('tabindex', '-1'); st.moths.push(m); }
      }
      populate();
      function eat(m) { if (!st.hunting || !m.alive) return; m.alive = false; m.g.remove(); tone('clink'); caught.textContent = ++st.caught + ' caught'; }
      const caught = add(S('text', { x: 420, y: 560, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      // the chart
      add(S('text', { x: 820, y: 40, 'text-anchor': 'middle', class: 'xp-lbl2' }, '% dark moths'), S('rect', { x: 710, y: 50, width: 230, height: 230, fill: '#fff', stroke: '#C9D3E0' }));
      const bars = add(S('g'));
      const drawBars = () => { bars.innerHTML = ''; const off = Math.max(0, st.hist.length - 7); st.hist.slice(off).forEach((h, j) => { const i = j + off, bh = h.d * 210, x = 720 + j * 30; bars.append(S('rect', { x, y: 270 - bh, width: 22, height: bh, fill: h.s ? '#4A443D' : '#B8AE98' }), S('text', { x: x + 11, y: 296, 'text-anchor': 'middle', class: 'xp-sm2' }, String(i))); }); };
      st.hist = [{ d: st.dark, s: false }]; drawBars();
      add(S('text', { x: 825, y: 316, 'text-anchor': 'middle', class: 'xp-sm2' }, 'generation'));
      const huntB = sbutton(svg, 720, 340, 210, 'Hunt (8 seconds)', () => hunt(), api, { h: 42 });
      sbutton(svg, 720, 400, 210, 'Sooty bark (pollution)', () => pollute(), api, { h: 42 });
      async function hunt(auto) {
        if (st.hunting) return; st.hunting = true; st.caught = 0; caught.textContent = '0 caught'; st.moths.forEach(m => m.g.setAttribute('tabindex', '0'));
        const T = api.demoing || auto ? 3500 : 8000, t0 = performance.now();
        if (auto) (async () => { const vis = st.moths.filter(m => m.dark !== st.sooty); for (const m of vis.slice(0, 6)) { await api.wait(T / 8); if (api.demoing && auto !== 'quiet') await auto([m.x, m.y]); eat(m); } })();
        while (performance.now() - t0 < T) { await api.wait(100); huntB.querySelector('text').textContent = 'Hunting… ' + Math.ceil((T - (performance.now() - t0)) / 1000) + ' s'; }
        st.hunting = false; huntB.querySelector('text').textContent = 'Hunt (8 seconds)';
        // other birds hunt too: moths that stand out are caught more often
        st.moths.forEach(m => { if (m.alive && Math.random() < (m.dark !== st.sooty ? .55 : .08)) { m.alive = false; m.g.remove(); } });
        const live = st.moths.filter(m => m.alive), d = live.length ? live.filter(m => m.dark).length / live.length : st.dark;
        st.gen++; st.dark = Math.min(.95, Math.max(.05, d)); if (st.sooty) st.sootGen++; else st.pale++;
        st.hist.push({ d: st.dark, s: st.sooty }); drawBars(); nb.row(st.gen, [st.gen, st.sooty ? 'sooty' : 'pale', Math.round(st.dark * 100) + '%']);
        api.say(`${live.length} moths survived and bred. Generation ${st.gen}: ${Math.round(st.dark * 100)}% dark.`); tone('drip');
        await api.wait(600); populate();
        api.done('hunt', 'The moths that stood out were easier to catch. The survivors bred.');
        if (st.pale >= 3) api.done('pale', 'On pale bark, pale moths are camouflaged, so more of them survive to breed.');
        if (st.sootGen >= 3 && st.dark >= .6) api.done('sooty', 'On sooty bark, dark moths survive and breed – natural selection changed the population.');
        else if (st.sootGen >= 3) api.say('Keep hunting – the dark moths are not the majority yet.');
      }
      function pollute() { if (!api.is('pale')) return api.slip('First hunt for three generations on the pale bark.'); if (st.sooty) return; st.sooty = true; soot.setAttribute('opacity', 1); lichen.setAttribute('opacity', 0); bark.setAttribute('fill', '#3A3530'); tone('pour'); api.say('Factory smoke has blackened the bark and killed the lichen. Now hunt again.'); }
      function hint(mid) {
        if (st.hunting) { const m = st.moths.find(m => m.alive && m.dark !== st.sooty) || st.moths.find(m => m.alive); return { from: [m.x, m.y], say: 'Tap this moth!' }; }
        if (mid === 'sooty' && !st.sooty) return { from: [825, 420], say: 'Press "Sooty bark".' };
        return { from: [825, 360], say: 'Press Hunt.' };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the woods. You are a bird hunting moths. Some moths are pale and some are dark.'); await cue(0, 3500);
        await say('Goal one. Press Hunt and tap every moth you can see. The dark moths stand out on pale bark.'); await a.hand([825, 360]); await hunt(a.hand); await cue(1, 600);
        await say('Goal two. Keep hunting for three generations. The survivors breed, so pale moths become more common.'); await hunt('quiet'); await hunt('quiet'); await cue(2, 600);
        await say('Goal three. Pollution blackens the bark. Hunt again and watch natural selection favour the dark moths.'); await a.hand([825, 420]); pollute(); await cue(3, 2000);
      }
      async function auto() { for (let k = 0; k < 3; k++) await hunt('quiet'); pollute(); for (let k = 0; k < 8 && !api.is('sooty'); k++) await hunt('quiet'); }   // tests only
      const report = () => ['Moths that matched the bark were camouflaged, so they were more likely to survive and breed.', 'Their offspring inherited the same colour, so over generations that colour became more common.', 'When pollution darkened the bark, dark moths had the advantage. This is natural selection.'];
      return { hint, demo, auto, report };
    }
  });
})();
