/* Stage 6 · Unit 4 · Food chains, food webs and energy – unit experiment: build two food chains, then see what happens when one animal is lost */
(function () {
  const { tone, dragKit, sbutton } = CamExp.kit;
  CamExp.add('stage6-unit04', {
    title: 'Food chain builder',
    aim: 'Put living things in order to build a field food chain and a pond food chain, then find out what happens when pollution kills the tadpoles.',
    goal: 'build food chains in the right order and predict what happens when one animal is lost.',
    video: 'media/xp/s6u04-guide.mp4', poster: 'media/xp/s6u04-guide.jpg',
    brief: {
      task: 'A food chain starts with a plant (the producer). The arrows show energy moving from the food to the eater. Build two chains, then see what pollution does.',
      todo: ['Drag each living thing into its box, from the producer to the top predator.', 'Press the pollution button.', 'Tap the living thing whose number goes up.'],
      nottodo: ['Draw the arrows – they are drawn for you.', 'Count the animals – the bars show it.', 'Get it right first time – a wrong box sends it back.']
    },
    start: 'Goal 1: build the field food chain.',
    missions: [
      { id: 'field', short: 'Field chain', t: 'Build the field food chain', how: 'Drag grass, rabbit and fox into the boxes, starting with the producer.' },
      { id: 'pond', short: 'Pond chain', t: 'Build the pond food chain', how: 'Drag algae, tadpole, fish and heron into the boxes.' },
      { id: 'harm', short: 'Pollution', t: 'Find what happens when the tadpoles die', how: 'Press Pollution, then tap the living thing that becomes more common.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Boxes for a field food chain and a pond food chain, with living things to drag into them' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const org = (n, col, x, y, kind) => K.item(add(S('g', {}, S('circle', { r: 34, fill: col, stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { y: 5, 'text-anchor': 'middle', class: 'xp-sm2', style: 'font-weight:700' }, n))), { label: n, kind, home: [x, y] });
      const row = (y, names, title) => { add(S('text', { x: 40, y: y - 52, class: 'xp-sm2', style: 'font-weight:700' }, title)); return names.map((n, i) => { const x = 420 + i * 140; add(S('rect', { x: x - 42, y: y - 42, width: 84, height: 84, rx: 14, fill: '#fff', stroke: '#8A94A6', 'stroke-dasharray': '6 5', 'stroke-width': 2 })); if (i) add(S('path', { d: `M${x - 92} ${y}h40m-10 -8l10 8l-10 8`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 })); return { n, x, y, it: null }; }); };
      const F = row(110, ['grass', 'rabbit', 'fox'], 'Field food chain');
      const P = row(280, ['algae', 'tadpole', 'fish', 'heron'], 'Pond food chain');
      const cols = { grass: '#8BC97A', rabbit: '#D8C3A5', fox: '#F0A35E', algae: '#6FBF8E', tadpole: '#8A94A6', fish: '#7FB7E6', heron: '#E8E3D8' };
      const homes = { fox: [60, 110], grass: [140, 110], rabbit: [220, 110], heron: [60, 280], fish: [140, 280], algae: [220, 280], tadpole: [300, 280] };
      const items = {}; Object.keys(homes).forEach(n => items[n] = org(n, cols[n], ...homes[n], n));
      const slot = (s, chain, mid, msg) => K.target(null, [s.x - 42, s.y - 42, 84, 84], { label: `box ${chain.indexOf(s) + 1} of the ${mid} chain`, accept: () => true, take: async it => {
        if (s.it) return false;
        if (it.kind !== s.n) { const want = chain.findIndex(x => !x.it); api.slip(want === chain.indexOf(s) ? `Not the ${it.kind}. What does the ${chain[want - 1] ? chain[want - 1].n + ' get eaten by' : 'chain start with – a plant'}?` : `The ${it.kind} does not go there. Start from the producer.`); return false; }
        await K.tween(it, [s.x, s.y], 150); it.lock = true; s.it = it; tone('clink');
        if (chain.every(x => x.it)) api.done(mid, msg); return true; } });
      F.forEach(s => s.t = slot(s, F, 'field', 'grass → rabbit → fox. Grass is the producer; the fox is the top predator.'));
      P.forEach(s => s.t = slot(s, P, 'pond', 'algae → tadpole → fish → heron. Energy passes along the chain.'));
      // pollution: bars of how many of each pond living thing
      const N = { algae: 60, tadpole: 40, fish: 25, heron: 10 }; const bars = {};
      add(S('text', { x: 40, y: 400, class: 'xp-sm2', style: 'font-weight:700' }, 'How many in the pond?'));
      P.forEach(s => { add(S('rect', { x: s.x - 30, y: 400, width: 60, height: 140, fill: '#EEF2F8' })); bars[s.n] = add(S('rect', { x: s.x - 30, y: 540 - N[s.n] * 1.4, width: 60, height: N[s.n] * 1.4, fill: cols[s.n], stroke: '#2F3B57' })); add(S('text', { x: s.x, y: 560, 'text-anchor': 'middle', class: 'xp-sm2' }, s.n)); });
      const st = { polluted: false };
      async function grow(n, v) { const a = N[n]; for (let k = 1; k <= 15; k++) { const h = (a + (v - a) * k / 15) * 1.4; bars[n].setAttribute('y', 540 - h); bars[n].setAttribute('height', h); await api.wait(40); } N[n] = v; }
      async function pollute() {
        if (!api.is('pond')) return api.slip('Build the pond chain first.');
        if (st.polluted) return; st.polluted = true; tone('pour'); api.say('Pollution kills the tadpoles. Watch the bars.');
        P[1].it.g.setAttribute('opacity', .25); await grow('tadpole', 0); await grow('fish', 8);
        api.say('Which living thing becomes MORE common now? Tap its button.');
      }
      function pick(n) {
        if (!st.polluted) return api.slip('Press Pollution first.');
        if (api.is('harm')) return;
        if (n !== 'algae') return api.slip(n === 'fish' ? 'The fish have lost their food – they go down.' : 'The heron eats fish, and there are fewer fish now.');
        grow('algae', 95).then(() => api.done('harm', 'Nothing eats the algae now, so it grows more. Losing one animal changes the whole chain.'));
      }
      sbutton(svg, 40, 430, 150, 'Pollution', pollute, api, { h: 40 });
      add(S('text', { x: 40, y: 500, class: 'xp-sm2' }, 'Which goes up?'));
      ['algae', 'fish', 'heron'].forEach((n, i) => sbutton(svg, 40 + i * 95, 512, 88, n, () => pick(n), api, { h: 34 }));
      function hint(mid) {
        const chain = mid === 'field' ? F : P;
        if (mid !== 'harm') { const s = chain.find(x => !x.it); const it = items[s.n]; return { from: [it.x, it.y], to: [s.x, s.y], say: `Drag the ${s.n} into the next box.` }; }
        return st.polluted ? { from: [80, 529], to: [80, 529], say: 'Nothing eats the algae now. Tap algae.' } : { from: [115, 450], to: [115, 450], say: 'Press Pollution.' };
      }
      async function put(n, chain, hand) { const it = items[n], s = chain.find(x => x.n === n); if (hand) await hand([it.x, it.y], [s.x, s.y]); it.place(s.x, s.y); if (!(await s.t.take(it))) it.back(); await api.wait(200); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us build some food chains.'); await cue(0, 2800);
        await say('Goal one. Every food chain starts with a plant, the producer. Grass, then rabbit, then fox.'); for (const [i, s] of F.entries()) await put(s.n, F, i ? null : a.hand); await cue(1, 600);
        await say('Goal two. Now the pond. Algae, tadpole, fish, and the heron at the top.'); for (const [i, s] of P.entries()) await put(s.n, P, i ? null : a.hand); await cue(2, 600);
        await say('Goal three. Pollution kills the tadpoles. Nothing eats the algae now, so the algae grows.'); await pollute(); await api.wait(400); pick('algae'); await cue(3, 1500);
      }
      async function auto() { for (const s of F) await put(s.n, F); for (const s of P) await put(s.n, P); await pollute(); pick('algae'); await api.wait(800); }   // tests only
      const report = () => ['A food chain starts with a producer (a plant) and the arrows show energy moving to the eater.', 'When pollution killed the tadpoles, the fish went down and the algae went up.', 'Losing one living thing can change every other part of a food chain or web.'];
      return { hint, demo, auto, report };
    }
  });
})();
