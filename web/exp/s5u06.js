/* Stage 5 · Unit 6 · Seasons and adaptation – unit experiment: Earth's orbit and seasons, habitats, predators and prey */
(function () {
  const { sorter, dragKit, slider } = CamExp.kit;
  CamExp.add('stage5-unit06', {
    title: 'Seasons and survival lab',
    aim: 'Move the Earth around the Sun to see summer and winter, match animals to the habitats they are adapted to, then sort predators and prey.',
    goal: 'explain seasons with the tilted Earth, and match adaptations to habitats, predators and prey.',
    video: 'media/xp/s5u06-guide.mp4', poster: 'media/xp/s5u06-guide.jpg',
    brief: {
      task: 'The Earth takes one year to go around the Sun. Its tilt gives us seasons. Living things are adapted to where they live.',
      todo: ['Slide the month to June, then to December.', 'Drag each animal to its habitat.', 'Drag each animal to Predator or Prey.'],
      nottodo: ['Think the Earth gets much closer to the Sun in summer – it is the tilt!', 'Rush – read the hints.']
    },
    start: 'Goal 1: find summer and winter.',
    missions: [
      { id: 'seasons', short: 'Seasons', t: 'Find June and December', how: 'Slide the month to June, then December. Watch the northern half of the Earth.' },
      { id: 'habitat', short: 'Habitats', t: 'Match four animals', how: 'Drag each animal to the habitat it is adapted to.' },
      { id: 'predator', short: 'Predators', t: 'Sort predators and prey', how: 'Drag each animal to Predator or Prey.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'The Earth going around the Sun with a month slider, then habitat and predator boxes' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const into = (g, f) => { const n = svg.childNodes.length, r = f(); while (svg.childNodes.length > n) g.append(svg.childNodes[n]); return r; };   // build a kit widget on svg, then move it into a panel
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      // 1 orbit
      const g = P[0], cx = 480, cy = 230, R = 280, ry = 130;
      g.append(S('rect', { x: 40, y: 40, width: 880, height: 380, rx: 16, fill: '#1B2433' }), S('ellipse', { cx, cy, rx: R, ry, fill: 'none', stroke: '#5B6577', 'stroke-dasharray': '6 6', 'stroke-width': 2 }), S('circle', { cx, cy, r: 46, fill: '#F5C542' }));
      const earth = S('g', {}, S('circle', { r: 26, fill: '#5AA7E0', stroke: '#fff', 'stroke-width': 2 }), S('path', { d: 'M-9 -34L9 34', stroke: '#fff', 'stroke-width': 2 }), S('text', { x: -4, y: -38, style: 'font-size:12px;font-weight:700;fill:#E6ECF4' }, 'N'));
      g.append(earth);
      const lbl = S('text', { x: 480, y: 400, 'text-anchor': 'middle', style: 'font-size:16px;font-weight:700;fill:#E6ECF4' }, ''); g.append(lbl);
      const MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
      const season = m => m >= 3 && m <= 5 ? 'spring' : m >= 6 && m <= 8 ? 'summer' : m >= 9 && m <= 11 ? 'autumn' : 'winter';
      const seen = new Set();
      const setM = m => { const a = (m - 6) / 12 * 2 * Math.PI; earth.setAttribute('transform', `translate(${cx + R * Math.cos(a)} ${cy - ry * Math.sin(a)})`); lbl.textContent = `${MON[m - 1]}: ${season(m)} in the northern half of the Earth`; };
      const s1 = into(g, () => slider(svg, 300, 470, 360, 1, 12, 1, 3, m => { setM(m); seen.add(m); if (seen.has(6) && seen.has(12) && !api.is('seasons')) { api.done('seasons', 'In June the north is tilted towards the Sun (summer). In December it is tilted away (winter).'); setTimeout(() => show(1), 1400); } }, api, { title: 'Month', label: 'month', fmt: m => MON[m - 1] }));
      s1.set(3, true); setM(3);
      const B = sorter(svg, api, K, { g: P[1], mid: 'habitat', msg: 'Each animal has features that help it survive in its own habitat.', r: 30,
        bins: [['Arctic', '#EAF5FC'], ['Desert', '#FBF0D9'], ['Ocean', '#D9EBF7'], ['Rainforest', '#E3F2DD']].map(([l, f], i) => ({ id: l, label: l, x: 40 + i * 225, y: 80, w: 200, h: 230, one: true, fill: f })),
        items: [{ n: 'camel', bin: 'Desert', col: '#D9A86C' }, { n: 'polar bear', bin: 'Arctic', col: '#fff' }, { n: 'monkey', bin: 'Rainforest', col: '#8C6A3E' }, { n: 'shark', bin: 'Ocean', col: '#8A94A6' }],
        homes: row(4), why: t => ({ camel: 'A camel stores fat in its hump and copes with heat and little water.', 'polar bear': 'Thick fur and fat keep a polar bear warm.', monkey: 'Long arms and a tail help a monkey climb trees.', shark: 'Gills and fins let a shark live in water.' })[t.n],
        after: () => setTimeout(() => show(2), 1200) });
      const C = sorter(svg, api, K, { g: P[2], mid: 'predator', msg: 'Predators hunt other animals; prey animals are hunted and need ways to escape.',
        bins: [{ id: 'p', label: 'Predator', x: 60, y: 70, w: 400, h: 330, fill: '#FBEDE6' }, { id: 'q', label: 'Prey', x: 500, y: 70, w: 400, h: 330, fill: '#EAF6E6' }],
        items: [{ n: 'lion', bin: 'p', col: '#F5B95E' }, { n: 'rabbit', bin: 'q', col: '#D8C3A5' }, { n: 'owl', bin: 'p', col: '#C9965A' }, { n: 'zebra', bin: 'q', col: '#fff' }, { n: 'eagle', bin: 'p', col: '#8C6A3E' }, { n: 'mouse', bin: 'q', col: '#B8B0A8' }],
        homes: row(6), why: t => t.bin === 'p' ? `The ${t.n} has sharp claws or teeth to catch food.` : `The ${t.n} gets hunted – it must watch out and run.` });
      function hint(mid) {
        if (mid === 'seasons') { const v = seen.has(6) ? 12 : 6; return { from: s1.knobXY(), to: s1.xyOf(v), say: `Slide to ${MON[v - 1]}.` }; }
        return ({ habitat: B, predator: C })[mid].hint();
      }
      async function slide(to, hand) { if (hand) await hand(s1.knobXY(), s1.xyOf(to)); while (s1.value !== to) { s1.set(s1.value + (to > s1.value ? 1 : -1)); await api.wait(200); } }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us travel around the Sun and meet some animals.'); await cue(0, 2600);
        await say('Goal one. The Earth is tilted. In June the north leans towards the Sun, so it is summer. In December it is winter.'); await slide(6, a.hand); await slide(12); await cue(1, 1700);
        await say('Goal two. A camel lives in the desert, a polar bear in the Arctic, a shark in the ocean, and a monkey in the rainforest.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. Lions, owls and eagles are predators. Rabbits, zebras and mice are prey.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await slide(6); await slide(12); await api.wait(1600); await B.all(); await api.wait(1300); await C.all(); }   // tests only
      const report = () => ['The tilted Earth goes around the Sun once a year, which gives us seasons.', 'Animals are adapted to their habitats, like a camel in the desert.', 'Predators hunt prey; both have adaptations to help them survive.'];
      return { hint, demo, auto, report };
    }
  });
})();
