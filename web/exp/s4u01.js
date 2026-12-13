/* Stage 4 · Unit 1 · Skeletons, muscles and germs – unit experiment: build a skeleton, sort skeleton types, stop germs */
(function () {
  const { sorter, dragKit } = CamExp.kit;
  CamExp.add('stage4-unit01', {
    title: 'Skeleton and germ lab',
    aim: 'Put the main bones into a skeleton, sort animals by the kind of skeleton they have, then decide which habits spread germs and which stop them.',
    goal: 'name main bones, sort skeleton types, and choose habits that stop germs spreading.',
    video: 'media/xp/s4u01-guide.mp4', poster: 'media/xp/s4u01-guide.jpg',
    brief: {
      task: 'Our skeleton holds us up, protects organs and helps us move with our muscles. Germs can make us ill, but good habits stop them spreading.',
      todo: ['Drag each bone to its place on the body.', 'Drag each animal to its kind of skeleton.', 'Drag each habit to Spreads germs or Stops germs.'],
      nottodo: ['Learn every bone name – just these five.', 'Share medicines – they are only for the person they are for.']
    },
    start: 'Goal 1: build the skeleton.',
    missions: [
      { id: 'bones', short: 'Skeleton', t: 'Build the skeleton', how: 'Drag skull, ribs, spine, pelvis and thigh bone to their places.' },
      { id: 'types', short: 'Skeleton types', t: 'Sort six animals', how: 'Drag each animal to Inside skeleton, Outside skeleton or No skeleton.' },
      { id: 'germs', short: 'Germs', t: 'Stop the germs', how: 'Drag each habit to Spreads germs or Stops germs.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A body outline with five places for bones, then boxes for skeleton types and germ habits' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }));
      const K = dragKit(svg, api);
      const P = [0, 1, 2].map(i => add(S('g', i ? { style: 'display:none' } : {})));
      const show = i => P.forEach((g, k) => g.style.display = k === i ? '' : 'none');
      const row = n => Array.from({ length: n }, (_, i) => [480 - (n - 1) * 72 + i * 144, 500]);
      P[0].append(S('path', { d: 'M480 30a44 44 0 1 1 -0.1 0zM420 122h120q30 0 30 30v170h-50v150h-40v-150h-20v150h-40v-150h-50v-170q0 -30 30 -30z', fill: '#FBE3D6', stroke: '#2F3B57', 'stroke-width': 3 }));
      const spots = { skull: [480, 74], ribs: [480, 180], spine: [480, 262], pelvis: [480, 334], 'thigh bone': [440, 410] };
      const A = sorter(svg, api, K, { g: P[0], mid: 'bones', msg: 'The skull protects the brain, the ribs protect the heart and lungs, and the spine holds us up.', r: 24,
        bins: Object.entries(spots).map(([n, p]) => ({ id: n, x: p[0] - 44, y: p[1] - 32, w: 88, h: 64, one: true, fill: 'none' })),
        items: ['pelvis', 'skull', 'thigh bone', 'ribs', 'spine'].map(n => ({ n, bin: n, col: '#F4F1E8' })),
        homes: [[120, 140], [120, 300], [120, 460], [840, 220], [840, 400]], why: t => ({ skull: 'The skull is in the head.', ribs: 'The ribs make a cage around the chest.', spine: 'The spine runs down the middle of the back.', pelvis: 'The pelvis is at the hips.', 'thigh bone': 'The thigh bone is in the top of the leg.' })[t.n],
        after: () => setTimeout(() => show(1), 1200) });
      const B = sorter(svg, api, K, { g: P[1], mid: 'types', msg: 'Vertebrates have a skeleton inside; insects and crabs have one outside; worms and jellyfish have none.',
        bins: ['Inside skeleton', 'Outside skeleton', 'No skeleton'].map((l, i) => ({ id: l, label: l, x: 40 + i * 300, y: 70, w: 280, h: 330 })),
        items: [{ n: 'dog', bin: 'Inside skeleton', col: '#D8C3A5' }, { n: 'beetle', bin: 'Outside skeleton', col: '#3E8E4E' }, { n: 'worm', bin: 'No skeleton', col: '#F2A7B8' }, { n: 'fish', bin: 'Inside skeleton', col: '#7FB7E6' }, { n: 'crab', bin: 'Outside skeleton', col: '#E0533B' }, { n: 'jellyfish', bin: 'No skeleton', col: '#E6D6F2' }],
        homes: row(6), why: t => ({ 'Inside skeleton': `A ${t.n} has bones inside its body.`, 'Outside skeleton': `A ${t.n} has a hard case on the outside.`, 'No skeleton': `A ${t.n} has a soft body with no bones or shell.` })[t.bin],
        after: () => setTimeout(() => show(2), 1200) });
      const C = sorter(svg, api, K, { g: P[2], mid: 'germs', msg: 'Washing hands, covering sneezes and keeping cuts clean all stop germs spreading.',
        bins: [{ id: 'bad', label: 'Spreads germs', x: 60, y: 70, w: 400, h: 330, fill: '#FBEDE6' }, { id: 'good', label: 'Stops germs', x: 500, y: 70, w: 400, h: 330, fill: '#EAF6E6' }],
        items: [{ n: 'wash hands', bin: 'good', col: '#9CC9EC' }, { n: 'sneeze in the air', bin: 'bad', col: '#E6ECF4' }, { n: 'cover a sneeze', bin: 'good', col: '#fff' }, { n: 'share a cup', bin: 'bad', col: '#F5C542' }, { n: 'clean a cut', bin: 'good', col: '#FBD3DC' }, { n: 'eat with dirty hands', bin: 'bad', col: '#C9965A' }],
        homes: row(6), why: t => t.bin === 'good' ? 'That habit keeps germs away.' : 'That passes germs from person to person.' });
      function hint(mid) { return ({ bones: A, types: B, germs: C })[mid].hint(); }
      async function demo(a) {
        let k = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(k); k++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Hello! Let us look inside our bodies.'); await cue(0, 2400);
        await say('Goal one. The skull, ribs, spine, pelvis and thigh bone. Bones hold us up and protect us.'); await A.all(a.hand); await cue(1, 1500);
        await say('Goal two. Dogs and fish have a skeleton inside. Beetles and crabs have one outside. Worms have none.'); await B.all(a.hand); await cue(2, 1500);
        await say('Goal three. Washing hands and covering sneezes stop germs. Sharing cups spreads them.'); await C.all(a.hand); await cue(3, 1500);
      }
      async function auto() { await A.all(); await api.wait(1300); await B.all(); await api.wait(1300); await C.all(); }   // tests only
      const report = () => ['The skull, ribs and spine protect organs and hold us up.', 'Some animals have a skeleton inside, some outside, and some none.', 'Good habits like washing hands stop germs spreading.'];
      return { hint, demo, auto, report };
    }
  });
})();
