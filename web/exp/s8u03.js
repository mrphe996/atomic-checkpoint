/* Stage 8 · Unit 3 · Ecosystems – unit experiment: a quadrat survey of daisies in the open and in the shade */
(function () {
  const { tone, dragKit, sbutton, notebook, press } = CamExp.kit;
  CamExp.add('stage8-unit03', {
    title: 'A quadrat survey',
    aim: 'Throw quadrats at random and count the daisies inside them, in the open field and under a tree, to compare how many plants grow in each place.',
    goal: 'sample a habitat with quadrats and compare two areas.',
    video: 'media/xp/s8u03-guide.mp4', poster: 'media/xp/s8u03-guide.jpg',
    brief: {
      task: 'Ecologists cannot count every plant in a field, so they take samples. A quadrat is a 1 m square frame. Throw it at random, count the daisies inside, and repeat. Then compare the open field with the shade under the tree.',
      todo: ['Press a Throw button – the quadrat lands at random.', 'Tap every daisy whose centre is inside the quadrat.', 'Do five quadrats in the open and three in the shade.'],
      nottodo: ['Choose where the quadrat lands – random sampling is fairer.', 'Work out the averages – they are worked out for you.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press "Throw in the open".',
    missions: [
      { id: 'one', short: 'Count one quadrat', t: 'Count the daisies in one quadrat', how: 'Press "Throw in the open". Tap each daisy inside the frame.' },
      { id: 'open', short: 'Sample the open field', t: 'Count five quadrats in the open', how: 'Keep throwing and counting until you have five quadrats in the open field.' },
      { id: 'shade', short: 'Sample the shade', t: 'Count three quadrats in the shade', how: 'Press "Throw in the shade" and count three quadrats under the tree.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A field of grass and daisies with a tree giving shade on the right, a quadrat frame and throw buttons' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#DDEFFA' }), S('rect', { x: 0, y: 80, width: 960, height: 440, fill: '#9BCB6B' }), S('rect', { x: 0, y: 520, width: 960, height: 80, fill: '#D8C3A5' }));
      const SH = 640;   // the shade starts here
      add(S('rect', { x: SH, y: 80, width: 320, height: 440, fill: '#2F5A2A', opacity: .35 }), S('rect', { x: 870, y: 40, width: 30, height: 200, fill: '#7A5230' }), S('circle', { cx: 885, cy: 60, r: 90, fill: '#3E7B2E' }), S('text', { x: 800, y: 500, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'shade under the tree'), S('text', { x: 320, y: 500, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'open field'));
      const nb = notebook(api, 'Results', ['Quadrat', 'Daisies', 'Average per m²']);
      const M = 80;   // 1 m = 80 px
      const plants = [], { pt, near } = dragKit(svg, api);
      const tap = p => e => { if (api.demoing) return; let hit = p; if (e.type === 'click') { const q = pt(e), d = a => Math.hypot(a.x - q.x, a.y - q.y), n = rest().sort((a, b) => d(a) - d(b))[0]; if (n && d(n) < near(16, 9)) hit = n; } if (hit) tapPlant(hit); };   // a tap counts the nearest daisy inside the frame: they are small on a phone, and one may lie under another
      const sow = (x0, x1, n, y0 = 100) => { for (let k = 0; k < n; k++) { const x = api.rnd(x0, x1), y = api.rnd(y0, 470); const g = add(S('g', { transform: `translate(${x} ${y})`, style: 'cursor:pointer' }, S('circle', { r: 13, fill: '#fff', 'fill-opacity': .01 }), ...[0, 1, 2, 3, 4, 5, 6, 7].map(i => S('ellipse', { cx: Math.cos(i * Math.PI / 4) * 6, cy: Math.sin(i * Math.PI / 4) * 6, rx: 4, ry: 2.4, fill: '#fff', transform: `rotate(${i * 45} ${Math.cos(i * Math.PI / 4) * 6} ${Math.sin(i * Math.PI / 4) * 6})` })), S('circle', { r: 3.5, fill: '#F2C21C' }))); const p = { x, y, g }; press(g, 'daisy', tap(p)); g.setAttribute('tabindex', '-1'); plants.push(p); } };
      sow(10, SH - 10, Math.round((SH - 20) * 370 / (M * M) * 3.2)); sow(SH + 10, 950, Math.round(300 * 220 / (M * M) * .8), 250);
      const ring = add(S('g'));
      const quad = add(S('rect', { x: 0, y: 0, width: M, height: M, fill: 'none', stroke: '#E2231A', 'stroke-width': 4, opacity: 0, 'pointer-events': 'none', class: 'xp-target' }));
      quad.addEventListener('click', tap());
      const qTxt = add(S('text', { x: 0, y: 0, 'text-anchor': 'middle', class: 'xp-lbl2', style: 'fill:#fff!important;paint-order:stroke;stroke:#2F3B57;stroke-width:3px', opacity: 0 }, ''));
      const st = { q: null, res: { open: [], shade: [] } };
      const inside = p => st.q && p.x >= st.q.x && p.x <= st.q.x + M && p.y >= st.q.y && p.y <= st.q.y + M;
      const rest = () => plants.filter(p => inside(p) && p.counted !== st.q);
      function aim() { if (st.aim) st.aim.g.setAttribute('tabindex', '-1'); st.aim = rest()[0]; if (st.aim) { st.aim.g.setAttribute('tabindex', '0'); st.aim.g.focus({ preventScroll: true }); } quad.setAttribute('pointer-events', st.aim ? 'all' : 'none'); }   // keys: Enter counts one daisy and goes to the next
      async function throwQ(where) {
        if (st.q && st.q.left) return api.slip('Finish counting this quadrat first.');
        if (where === 'shade' && st.res.open.length < 5) return api.slip('First count five quadrats in the open field.');
        if (where === 'open' && st.res.open.length >= 5) return api.say('You already have five open quadrats. Now throw in the shade.');
        if (where === 'shade' && st.res.shade.length >= 3) return;
        ring.innerHTML = '';
        const x = where === 'open' ? api.rnd(20, SH - M - 20) : api.rnd(SH + 10, 960 - M - 10), y = where === 'open' ? api.rnd(100, 470 - M) : api.rnd(250, 470 - M);
        tone('clink'); quad.setAttribute('opacity', 1);
        for (let k = 0; k <= 10; k++) { quad.setAttribute('x', 300 + (x - 300) * k / 10); quad.setAttribute('y', 520 - (520 - y) * k / 10 - Math.sin(k / 10 * Math.PI) * 120); await api.wait(25); }
        st.q = { x, y, where, n: 0, left: 0 }; st.q.left = plants.filter(inside).length; qTxt.setAttribute('x', x + M / 2); qTxt.setAttribute('y', y - 8); qTxt.setAttribute('opacity', 1); qTxt.textContent = '0';
        aim(); if (!st.q.left) return record(); api.say('Tap every daisy whose centre is inside the red frame.');
      }
      function tapPlant(p) {
        if (!st.q || !st.q.left) return api.slip('Throw a quadrat first, then count the daisies inside it.');
        if (!inside(p)) return api.slip('Only count the daisies inside the red frame.');
        if (p.counted === st.q) return;
        p.counted = st.q; st.q.n++; st.q.left--; ring.append(S('circle', { cx: p.x, cy: p.y, r: 11, fill: 'none', stroke: '#E2231A', 'stroke-width': 2.5 })); qTxt.textContent = st.q.n; tone('drip'); aim();
        if (!st.q.left) record();
      }
      function record() {
        const q = st.q, list = st.res[q.where]; list.push(q.n); q.left = 0;
        const avg = (list.reduce((a, b) => a + b, 0) / list.length).toFixed(1);
        nb.row(q.where + list.length, [`${q.where === 'open' ? 'Open' : 'Shade'} ${list.length}`, q.n, avg]);
        api.say(`${q.n} daisies in this quadrat. Average so far in the ${q.where === 'open' ? 'open' : 'shade'}: ${avg} per m².`, 'ok');
        api.done('one', 'One quadrat counted. Keep going – one sample is not enough.');
        if (st.res.open.length >= 5) api.done('open', 'Five quadrats in the open. Now sample the shade.');
        if (st.res.shade.length >= 3) { const a = st.res.open.reduce((x, y) => x + y, 0) / st.res.open.length, b = st.res.shade.reduce((x, y) => x + y, 0) / 3; api.done('shade', `Open: ${a.toFixed(1)} per m². Shade: ${b.toFixed(1)} per m². Daisies need light, so fewer grow in the shade.`); }
      }
      sbutton(svg, 160, 20, 200, 'Throw in the open', () => throwQ('open'), api, { h: 40 });
      sbutton(svg, 400, 20, 200, 'Throw in the shade', () => throwQ('shade'), api, { h: 40 });
      function hint(mid) {
        if (!st.q || !st.q.left) return mid === 'shade' && st.res.open.length >= 5 ? { from: [500, 40], say: 'Press "Throw in the shade".' } : { from: [260, 40], say: 'Press "Throw in the open".' };
        const p = plants.find(x => inside(x) && x.counted !== st.q); return { from: [p.x, p.y], say: 'Tap this daisy – its centre is inside the frame.' };
      }
      async function countAll(hand) { for (const p of plants.filter(x => inside(x))) { if (hand) await hand([p.x, p.y]); tapPlant(p); await api.wait(hand ? 0 : 20); } }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the field. A quadrat is a one metre square frame. You will use it to sample the daisies.'); await cue(0, 3800);
        await say('Goal one. Press Throw. The quadrat lands at random. Tap every daisy whose centre is inside the frame.'); await a.hand([260, 40]); await throwQ('open'); await countAll(a.hand); await cue(1, 600);
        await say('Goal two. Count five quadrats in the open field. More samples give a more reliable average.'); for (let k = 0; k < 4; k++) { await throwQ('open'); await countAll(); } await cue(2, 600);
        await say('Goal three. Now sample the shade under the tree, and compare the two averages.'); await a.hand([500, 40]); await throwQ('shade'); await countAll(); await cue(3, 1500);
      }
      async function auto() {   // tests only: reach every goal
        for (let k = 0; k < 5; k++) { await throwQ('open'); await countAll(); }
        for (let k = 0; k < 3; k++) { await throwQ('shade'); await countAll(); }
      }
      const report = () => { const a = st.res.open.reduce((x, y) => x + y, 0) / st.res.open.length, b = st.res.shade.reduce((x, y) => x + y, 0) / st.res.shade.length; return [`Open field: about ${a.toFixed(1)} daisies per m². Shade: about ${b.toFixed(1)} per m².`, `The open field is about ${Math.round((SH / M) * (440 / M))} m², so it has roughly ${Math.round(a * (SH / M) * (440 / M))} daisies.`, 'Light is an abiotic factor: less light under the tree means fewer daisies. Random quadrats make the sample fair.']; };
      return { hint, demo, auto, report };
    }
  });
})();
