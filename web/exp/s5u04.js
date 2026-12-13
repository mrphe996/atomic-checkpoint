/* Stage 5 · Unit 4 · Digestion and diet – unit experiment: build the digestive system, sort food groups, plan a balanced plate */
(function () {
  const { sorter, dragKit } = CamExp.kit;
  CamExp.add('stage5-unit04', {
    title: 'Digestion and food lab',
    aim: 'Put the parts of the digestive system in order, sort foods into food groups, then decide which foods to eat lots of and which only a little.',
    goal: 'order the digestive system, sort food groups and plan a balanced diet.',
    video: 'media/xp/s5u04-guide.mp4', poster: 'media/xp/s5u04-guide.jpg',
    brief: {
      task: 'Food travels through the digestive system, which breaks it down. A balanced diet has the right amounts of each food group.',
      todo: ['Drag each organ into its numbered place, in the order food travels.', 'Drag each food into its food group.', 'Drag each food to Eat lots or Eat a little.'],
      nottodo: ['Learn long words first – the labels help.', 'Think any food is "banned" – some are just for a little.']
    },
    start: 'Goal 1: which way does food travel?',
    missions: [
      { id: 'organs', short: 'Digestive system', t: 'Build the digestive system', how: 'Drag mouth, oesophagus, stomach, small and large intestine into places 1 to 5.' },
      { id: 'groups', short: 'Food groups', t: 'Sort six foods', how: 'Drag each food into Carbohydrates, Proteins or Fruit and vegetables.' },
      { id: 'plate', short: 'Balanced', t: 'Plan a balanced diet', how: 'Drag each food to Eat lots or Eat a little.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A body outline with five numbered places, and boxes for food groups' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      // body outline
      P[0].append(S('path', { d: 'M480 40a42 42 0 1 1 -0.1 0zM430 128h100q40 0 40 40v300h-180v-300q0 -40 40 -40z', fill: '#FBE3D6', stroke: '#2F3B57', 'stroke-width': 3 }));
      const spots = [[480, 82], [480, 170], [500, 245], [480, 320], [480, 400]];
      const names = ['mouth', 'oesophagus', 'stomach', 'small intestine', 'large intestine'];
      spots.forEach((p, i) => P[0].append(S('text', { x: p[0] - 56, y: p[1] + 5, 'text-anchor': 'end', class: 'xp-lbl2' }, String(i + 1))));
      const homesA = [[110, 140], [110, 300], [110, 460], [850, 200], [850, 400]];
      const A = sorter(svg, api, K, { g: P[0], mid: 'organs', msg: 'Mouth, oesophagus, stomach, small intestine, large intestine.', r: 24,
        bins: spots.map((p, i) => ({ id: names[i], x: p[0] - 46, y: p[1] - 34, w: 92, h: 68, one: true, fill: 'none' })),
        items: [3, 0, 4, 1, 2].map(i => ({ n: names[i], bin: names[i], col: ['#F2A7B8', '#F0A35E', '#E0533B', '#F5B95E', '#C9965A'][i] })),
        homes: homesA, why: t => `Food goes mouth, oesophagus, stomach, small intestine, then large intestine. Where is the ${t.n}?`,
        after: () => setTimeout(() => show(1), 1200) });
      const B = sorter(svg, api, K, { g: P[1], mid: 'groups', msg: 'Carbohydrates give energy, proteins help us grow, and fruit and vegetables keep us healthy.',
        bins: ['Carbohydrates', 'Proteins', 'Fruit and vegetables'].map((l, i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330 })),
        items: [{ n: 'bread', bin: 'Carbohydrates', col: '#E8C98A' }, { n: 'fish', bin: 'Proteins', col: '#BFD8F0' }, { n: 'apple', bin: 'Fruit and vegetables', col: '#E0533B' }, { n: 'rice', bin: 'Carbohydrates', col: '#fff' }, { n: 'beans', bin: 'Proteins', col: '#C9693A' }, { n: 'carrot', bin: 'Fruit and vegetables', col: '#F0A35E' }],
        homes: row(6), why: t => ({ Carbohydrates: `${t.n} is a carbohydrate – it gives us energy.`, Proteins: `${t.n} has lots of protein – it helps us grow.`, 'Fruit and vegetables': `An ${t.n === 'apple' ? 'apple is a fruit' : t.n + ' is a vegetable'}.` })[t.bin],
        after: () => setTimeout(() => show(2), 1200) });
      const C = sorter(svg, api, K, { g: P[2], mid: 'plate', msg: 'Eat lots of fruit, vegetables and water; only a little of sweets, crisps and fizzy drinks.',
        bins: [{ id: 'lots', label: 'Eat lots', x: 60, y: 70, w: 400, h: 330, fill: '#EAF6E6' }, { id: 'little', label: 'Eat a little', x: 500, y: 70, w: 400, h: 330, fill: '#FBEDE6' }],
        items: [{ n: 'sweets', bin: 'little', col: '#F2A7B8' }, { n: 'vegetables', bin: 'lots', col: '#8BC97A' }, { n: 'crisps', bin: 'little', col: '#F5C542' }, { n: 'water', bin: 'lots', col: '#9CC9EC' }, { n: 'fizzy drink', bin: 'little', col: '#C9693A' }, { n: 'fruit', bin: 'lots', col: '#F0A35E' }],
        homes: row(6), why: t => t.bin === 'lots' ? `${t.n} is good for you every day.` : `${t.n} has lots of sugar, fat or salt – just a little.` });
      function hint(mid) { return ({ organs: A, groups: B, plate: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us follow our food on its journey.'); await cue(0, 2400);
        await say('Goal one. Food goes from the mouth, down the oesophagus, to the stomach, then the small and large intestines.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Sort the foods into carbohydrates, proteins, and fruit and vegetables.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. A balanced diet: lots of fruit, vegetables and water, and only a little of sweet or salty snacks.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1300); await C.all(); }   // tests only
      const report = () => ['Food travels: mouth, oesophagus, stomach, small intestine, large intestine.', 'Carbohydrates give energy, proteins help growth, fruit and vegetables keep us healthy.', 'A balanced diet has lots of fruit, vegetables and water and only a little sugar, fat and salt.'];
      return { hint, demo, auto, report };
    }
  });
})();
