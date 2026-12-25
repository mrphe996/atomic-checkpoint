/* Stage 9 · Unit 6 · Displacement reactions – unit experiment: metals in salt solutions */
(function () {
  const { tone, dragKit, safety, notebook } = CamExp.kit;
  CamExp.add('stage9-unit06', {
    title: 'Displacement on a spotting tile',
    aim: 'Put magnesium, zinc and copper into solutions of each other’s salts, find which ones react, and use the results to predict what iron will do.',
    goal: 'use displacement reactions to compare the reactivity of metals.',
    video: 'media/xp/s9u06-guide.mp4', poster: 'media/xp/s9u06-guide.jpg',
    brief: {
      task: 'A more reactive metal pushes a less reactive metal out of its salt solution. Each column of the tile holds one solution. Drop each metal into each solution and look for a coating on the metal or a colour change.',
      todo: ['Put on the safety goggles.', 'Drag magnesium, zinc and copper into the other metals’ solutions (6 tests).', 'Test iron in zinc sulfate and in copper sulfate.'],
      nottodo: ['Put a metal into its own solution – nothing happens.', 'Write the equations – they appear in your table.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: these solutions are harmful. Protect your eyes first.',
    missions: [
      { id: 'safe', short: 'Work safely', t: 'Get ready to work safely', how: 'Drag the safety goggles onto the scientist’s eyes.' },
      { id: 'grid', short: 'Six tests', t: 'Test Mg, Zn and Cu in the other solutions', how: 'Drag a metal onto a column. It lands in its own row. Do all six tests.' },
      { id: 'iron', short: 'Test iron', t: 'Test iron in zinc sulfate and copper sulfate', how: 'Drag the iron into those two columns. Where does iron fit in the order?' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A scientist, a spotting tile with columns of three salt solutions and rows for four metals, and the four metals' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api), safe = safety(svg, K, api);
      const nb = notebook(api, 'Results', ['Metal', 'Solution', 'What happened']);
      const MET = [{ s: 'Mg', n: 'magnesium', r: 4, col: '#C9CED6' }, { s: 'Zn', n: 'zinc', r: 3, col: '#A9B4C2' }, { s: 'Fe', n: 'iron', r: 2, col: '#7D848F' }, { s: 'Cu', n: 'copper', r: 1, col: '#C87533' }];
      const SOL = [{ s: 'Mg', n: 'magnesium sulfate', r: 4, col: '#EEF4F8' }, { s: 'Zn', n: 'zinc sulfate', r: 3, col: '#EEF4F8' }, { s: 'Cu', n: 'copper sulfate', r: 1, col: '#5B9BE0' }];
      const X0 = 330, Y0 = 130, DX = 140, DY = 92;
      add(S('rect', { x: X0 - 70, y: Y0 - 50, width: DX * 3 + 10, height: DY * 4 + 20, rx: 16, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 3 }));
      SOL.forEach((s, c) => add(S('text', { x: X0 + c * DX, y: Y0 - 60, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, s.n)));
      const W = MET.map((m, r) => { add(S('text', { x: X0 - 80, y: Y0 + r * DY + 5, 'text-anchor': 'end', class: 'xp-sm2', style: 'font-weight:700' }, m.n)); return SOL.map((s, c) => ({ m, s, x: X0 + c * DX, y: Y0 + r * DY, well: add(S('circle', { cx: X0 + c * DX, cy: Y0 + r * DY, r: 32, fill: s.col, stroke: '#9AA6B8', 'stroke-width': 2 })), done: false, same: m.s === s.s })); });
      W.flat().filter(w => w.same).forEach(w => add(S('text', { x: w.x, y: w.y + 5, 'text-anchor': 'middle', class: 'xp-sm2' }, '—')));
      const items = MET.map((m, i) => { const it = K.item(add(S('g', {}, S('rect', { x: -16, y: -10, width: 32, height: 20, rx: 4, fill: m.col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 32, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, m.n))), { label: m.n, kind: 'metal', home: [820, 110 + i * 100] }); it.m = m; return it; });
      const tileT = K.target(null, [X0 - 70, Y0 - 50, DX * 3 + 10, DY * 4 + 20], { label: 'the spotting tile', accept: it => it.kind === 'metal', at: () => SOL.map((s, c) => [s.n, [X0 + (c - .5) * DX, Y0 - 50, DX, DY * 4 + 20]]), take: async it => {
        if (!safe.safe()) return false;
        const c = Math.max(0, Math.min(2, Math.round((it.x - X0) / DX))), w = W[MET.indexOf(it.m)][c];
        if (w.same) return api.slip(`That is ${it.m.n} in its own solution – nothing can happen. Try another column.`), false;
        if (w.done) return api.slip('You already did that test.'), false;
        if (it.m.s === 'Fe' && !api.is('grid')) return api.slip('Do the six tests with magnesium, zinc and copper first, then test iron.'), false;
        await K.tween(it, [w.x, w.y], 200); w.done = true; tone('drip');
        const react = w.m.r > w.s.r;
        add(S('rect', { x: w.x - 12, y: w.y - 7, width: 24, height: 14, rx: 3, fill: react ? (w.s.s === 'Cu' ? '#B5651D' : '#6B7280') : w.m.col, stroke: '#2F3B57', 'stroke-width': 1.5 }));
        if (react && w.s.s === 'Cu') w.well.setAttribute('fill', '#BFD8EF');
        add(S('text', { x: w.x + 26, y: w.y - 22, 'text-anchor': 'middle', style: `font:800 18px system-ui;fill:${react ? '#2E8B3E' : '#C0392B'}` }, react ? '✓' : '✗'));
        nb.row(w.m.s + w.s.s, [w.m.n, w.s.n, react ? `reaction: ${w.s.s === 'Cu' ? 'brown copper coats the metal, blue colour fades' : 'grey zinc coats the metal'}` : 'no reaction']);
        api.say(react ? `${w.m.n[0].toUpperCase() + w.m.n.slice(1)} is more reactive than ${w.s.n.split(' ')[0]}, so it displaces it.` : `No reaction: ${w.m.n} is less reactive than ${w.s.n.split(' ')[0]}.`, react ? 'ok' : '');
        it.back();
        const grid = W.filter((r, i) => i !== 2).flat().filter(w => !w.same);
        if (grid.every(w => w.done)) api.done('grid', 'Magnesium displaced both others, zinc displaced copper, copper displaced nothing. Order: Mg > Zn > Cu.');
        if (W[2][1].done && W[2][2].done) api.done('iron', 'Iron displaced copper but not zinc: iron fits between zinc and copper. Mg > Zn > Fe > Cu.');
        return false; } });
      function hint(mid) {
        if (mid === 'safe') return safe.hint;
        const rows = mid === 'iron' ? [W[2][1], W[2][2]] : W.filter((r, i) => i !== 2).flat().filter(w => !w.same);
        const w = rows.find(x => !x.done), it = items.find(x => x.m === w.m); return { from: [it.x, it.y], to: [w.x, w.y], say: `Drag the ${w.m.n} into the ${w.s.n} column.` };
      }
      async function test(w, hand) { const it = items.find(x => x.m === w.m); if (hand) await hand([it.x, it.y], [w.x, w.y]); it.place(w.x, w.y); await tileT.take(it); }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Can a metal push another metal out of its salt? Only if it is more reactive.'); await cue(0, 3500);
        await say('These solutions are harmful, so first drag the safety goggles onto the scientist.'); await safe.demo(a); await cue(1, 600);
        await say('Goal two. Drop each metal into the other metals’ solutions. A coating, or a fading blue colour, means a reaction.'); const g = W.filter((r, i) => i !== 2).flat().filter(w => !w.same); for (const [i, w] of g.entries()) { await test(w, i < 2 ? a.hand : null); await api.wait(200); } await cue(2, 800);
        await say('Goal three. Now test iron. It displaces copper, but not zinc, so it fits between them.'); await test(W[2][2], a.hand); await cue(3, 1500);
      }
      async function auto() { await safe.demo({ hand: async () => { } }); for (const w of W.flat().filter(w => !w.same && (w.m.s !== 'Fe' || w.s.s !== 'Mg'))) { if (w.m.s === 'Fe') continue; await test(w); } await test(W[2][1]); await test(W[2][2]); }   // tests only
      const report = () => ['A more reactive metal displaces a less reactive metal from its salt solution.', 'Your results give the order: magnesium > zinc > iron > copper.', 'For example: zinc + copper sulfate → zinc sulfate + copper.'];
      return { hint, demo, auto, report };
    }
  });
})();
