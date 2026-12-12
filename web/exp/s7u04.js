/* Stage 7 · Unit 4 · Classification – unit experiment: sort small animals with a branching key */
(function () {
  const { tone, dragKit } = CamExp.kit;
  CamExp.add('stage7-unit04', {
    title: 'Using a branching key',
    aim: 'Use a branching key to sort five small animals into groups, then use a hand lens to name a mystery animal.',
    goal: 'use a branching key to name animals, and a hand lens to look closely.',
    video: 'media/xp/s7u04-guide.mp4', poster: 'media/xp/s7u04-guide.jpg',
    brief: {
      task: 'Five small animals were found under a log, and one more that is too small to see well. Move each animal down the key, one question at a time, until you reach its group.',
      todo: ['Start every animal at the top question.', 'At each question, drag the animal onto Yes or No.', 'Look at the tiny mystery animal with the hand lens before you key it.'],
      nottodo: ['Know the animals’ names – the key tells you.', 'Count every leg of the centipede – "lots" is enough.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: drag an animal onto Yes or No under the top question.',
    missions: [
      { id: 'one', short: 'Key one animal', t: 'Key out one animal', how: 'Pick an animal. Drag it onto Yes or No under "Does it have legs?". Keep answering until it reaches a group.' },
      { id: 'all', short: 'Key all five', t: 'Sort all five animals', how: 'Key out the other animals in the same way.' },
      { id: 'mystery', short: 'Name the mystery animal', t: 'Name the mystery animal', how: 'Drag the hand lens onto the tiny animal to see its legs. Then key it out.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'A tray of small animals, a hand lens and a branching key of yes or no questions' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      add(S('rect', { x: 16, y: 20, width: 200, height: 500, rx: 14, fill: '#EFE6D8', stroke: '#B89A74', 'stroke-width': 2 }), S('text', { x: 116, y: 44, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'found under a log'));
      const K = dragKit(svg, api);
      // the key: questions, and where each answer leads
      const Q = {
        q1: { x: 590, y: 64, t: 'Does it have legs?', yes: 'q2', no: 'q4', f: a => a.legs > 0 },
        q2: { x: 430, y: 170, t: 'Does it have 6 legs?', yes: 'insect', no: 'q3', f: a => a.legs === 6 },
        q3: { x: 520, y: 300, t: 'Does it have 8 legs?', yes: 'arach', no: 'many', f: a => a.legs === 8 },
        q4: { x: 800, y: 170, t: 'Does it have a shell?', yes: 'mollusc', no: 'worm', f: a => a.shell }
      };
      const LEAF = { insect: { x: 300, y: 474, t: 'Insect' }, arach: { x: 445, y: 474, t: 'Arachnid' }, many: { x: 590, y: 474, t: 'Myriapod' }, mollusc: { x: 740, y: 474, t: 'Mollusc' }, worm: { x: 880, y: 474, t: 'Worm' } };
      const line = (a, b) => add(S('path', { d: `M${a[0]} ${a[1]}L${b[0]} ${b[1]}`, stroke: '#9AA6B8', 'stroke-width': 3 }));
      const box = {};   // the Yes / No answer boxes
      for (const [id, q] of Object.entries(Q)) {
        for (const [ans, dx] of [['yes', -70], ['no', 70]]) { const to = Q[q[ans]] || LEAF[q[ans]]; line([q.x + dx, q.y + 62], [to.x, to.y - 18]); }
      }
      for (const [id, q] of Object.entries(Q)) {
        add(S('rect', { x: q.x - 110, y: q.y - 20, width: 220, height: 40, rx: 10, fill: '#2F3B57' }), S('text', { x: q.x, y: q.y + 6, 'text-anchor': 'middle', class: 'xp-sm', style: 'fill:#fff!important' }, q.t));
        for (const [ans, dx] of [['yes', -70], ['no', 70]]) {
          const g = add(S('g', {}, S('rect', { x: q.x + dx - 44, y: q.y + 30, width: 88, height: 34, rx: 8, fill: ans === 'yes' ? '#E3F5E1' : '#FDE7E5', stroke: ans === 'yes' ? '#2E8B3E' : '#C0392B', 'stroke-width': 2 }), S('text', { x: q.x + dx, y: q.y + 53, 'text-anchor': 'middle', class: 'xp-lbl2' }, ans === 'yes' ? 'Yes' : 'No')));
          box[id + ans] = K.target(g, [q.x + dx - 50, q.y + 24, 100, 46], { label: `${ans} under “${q.t}”`, accept: it => it.kind === 'animal', take: it => answer(it, id, ans) });
        }
      }
      for (const L of Object.values(LEAF)) add(S('rect', { x: L.x - 64, y: L.y - 18, width: 128, height: 36, rx: 18, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: L.x, y: L.y + 6, 'text-anchor': 'middle', class: 'xp-lbl2' }, L.t));
      // the animals
      const legs = (n, w, sp) => Array.from({ length: n }, (_, i) => { const k = Math.floor(i / 2), sd = i % 2 ? 1 : -1, x = -w / 2 + (k + .5) * w / (n / 2); return S('path', { d: `M${x} 0l${sd * 4} ${sd * sp}l${sd * 3} ${sd * 6}`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2.5 }); });
      const ART = {
        beetle: () => [...legs(6, 34, 16), S('ellipse', { rx: 22, ry: 13, fill: '#3B7D4F', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: 24, cy: 0, r: 6, fill: '#2F3B57' })],
        spider: () => [...legs(8, 34, 18), S('circle', { cx: -6, r: 13, fill: '#5A4636', stroke: '#2F3B57', 'stroke-width': 2 }), S('circle', { cx: 13, r: 7, fill: '#5A4636', stroke: '#2F3B57', 'stroke-width': 2 })],
        centipede: () => [...legs(24, 70, 10), S('rect', { x: -38, y: -6, width: 76, height: 12, rx: 6, fill: '#B5652A', stroke: '#2F3B57', 'stroke-width': 2 })],
        snail: () => [S('path', { d: 'M-30 10h56q6 0 6 -6', fill: 'none', stroke: '#C9A56A', 'stroke-width': 8, 'stroke-linecap': 'round' }), S('circle', { cx: -4, cy: -6, r: 16, fill: '#D99A4E', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-4 -6m-9 0a9 9 0 1 1 9 9a5 5 0 1 1 -4 -5', fill: 'none', stroke: '#2F3B57', 'stroke-width': 2 })],
        worm: () => [S('path', { d: 'M-36 4q12 -16 24 0t24 0t24 -6', fill: 'none', stroke: '#E58AA0', 'stroke-width': 9, 'stroke-linecap': 'round' })],
        mite: () => [...legs(8, 24, 12), S('ellipse', { rx: 14, ry: 11, fill: '#C0392B', stroke: '#2F3B57', 'stroke-width': 2 })]
      };
      const A = [
        { id: 'beetle', name: 'beetle', legs: 6, shell: false, leaf: 'insect' }, { id: 'snail', name: 'snail', legs: 0, shell: true, leaf: 'mollusc' },
        { id: 'spider', name: 'spider', legs: 8, shell: false, leaf: 'arach' }, { id: 'worm', name: 'earthworm', legs: 0, shell: false, leaf: 'worm' },
        { id: 'centipede', name: 'centipede', legs: 30, shell: false, leaf: 'many' }, { id: 'mite', name: 'mystery animal', legs: 8, shell: false, leaf: 'arach', tiny: true }
      ];
      A.forEach((a, i) => {
        a.inner = S('g', { transform: a.tiny ? 'scale(.25)' : '' }, ...ART[a.id]());
        a.it = K.item(add(S('g', {}, S('circle', { r: 34, fill: '#fff', 'fill-opacity': .01 }), a.inner)), { label: a.name, kind: 'animal', home: [116, 150 + i * 68] });
        a.it.a = a; a.node = 'q1';
        a.tag = add(S('text', { x: 116, y: 150 + i * 68 + 32, 'text-anchor': 'middle', class: 'xp-sm2' }, a.tiny ? 'mystery (very small)' : a.name));
      });
      const lens = K.item(add(S('g', {}, S('circle', { r: 22, fill: '#DDEFFA', 'fill-opacity': .5, stroke: '#2F3B57', 'stroke-width': 4 }), S('path', { d: 'M16 16l24 24', stroke: '#8C4F2A', 'stroke-width': 9, 'stroke-linecap': 'round' }))), { label: 'hand lens', kind: 'lens', home: [86, 84] });
      add(S('text', { x: 160, y: 90, 'text-anchor': 'middle', class: 'xp-sm2' }, 'hand lens'));
      const mite = A[5];
      K.target(null, [56, 150 + 5 * 68 - 36, 120, 72], { label: 'the mystery animal', accept: it => it.kind === 'lens', take: async it => {
        if (mite.seen) return false; await K.tween(it, [mite.it.x, mite.it.y], 200); mite.seen = true; tone('clink');
        mite.inner.setAttribute('transform', 'scale(1)'); mite.tag.textContent = 'mystery: 8 legs'; api.say('Through the lens you can see it clearly: it has 8 legs. Now key it out.'); return false; } });
      const seen = [];
      async function answer(it, id, ans) {
        const a = it.a;
        if (a.done) return false;
        if (a.tiny && !a.seen) return api.slip('It is too small to see its legs! Look at it with the hand lens first.'), false;
        if (a.node !== id) return api.slip(a.node === 'q1' ? 'Every animal starts at the top question: "Does it have legs?"' : `Follow the key from where the ${a.name} is now – answer the question just above it.`), false;
        const q = Q[id], right = q.f(a) ? 'yes' : 'no';
        if (ans !== right) return api.slip(`Look again at the ${a.name}: ${id === 'q4' ? (a.shell ? 'it does have a shell.' : 'it has no shell.') : a.legs === 0 ? 'it has no legs.' : a.legs > 8 ? 'it has lots of legs – far more than 8.' : `count its legs: ${a.legs}.`}`), false;
        tone('clink'); const next = q[ans];
        if (Q[next]) { a.node = next; const n = Q[next]; it.home = next === 'q4' ? [n.x + 40, n.y - 56] : [n.x - 160, n.y]; await K.tween(it, it.home, 250); api.say(`Yes – now answer the next question for the ${a.name}.`); return true; }
        const L = LEAF[next], k = A.filter(x => x.done && x.leaf === next).length; a.done = true; it.lock = true; it.home = [L.x - 24 + k * 52, L.y - 56];
        await K.tween(it, it.home, 250); a.tag.setAttribute('x', it.home[0]); a.tag.setAttribute('y', it.home[1] - 26); a.tag.textContent = a.tiny ? 'mite' : a.name;
        seen.push(a);
        if (!api.is('one')) api.done('one', `The ${a.name} is ${/^[AEIOU]/.test(L.t) ? 'an' : 'a'} ${L.t.toLowerCase()}. Now key out the others.`);
        if (a.tiny) api.done('mystery', 'The mystery animal is a mite – a tiny arachnid, like a spider.');
        else if (A.filter(x => !x.tiny).every(x => x.done)) api.done('all', 'All five are sorted into groups.');
        else api.say(`The ${a.name} is ${/^[AEIOU]/.test(L.t) ? 'an' : 'a'} ${L.t.toLowerCase()}.`, 'ok');
        return true;
      }
      const boxXY = (id, ans) => [Q[id].x + (ans === 'yes' ? -70 : 70), Q[id].y + 47];
      function hint(mid) {
        const a = mid === 'mystery' ? mite : A.find(x => !x.tiny && !x.done);
        if (a.tiny && !a.seen) return { from: [lens.x, lens.y], to: [a.it.x, a.it.y], say: 'Drag the hand lens onto the tiny animal.' };
        const ans = Q[a.node].f(a) ? 'yes' : 'no';
        return { from: [a.it.x, a.it.y], to: boxXY(a.node, ans), say: `${Q[a.node].t} Look at the ${a.name}, then drag it onto ${ans === 'yes' ? 'Yes' : 'No'}.` };
      }
      async function keyOut(a, hand) {
        while (!a.done) { const ans = Q[a.node].f(a) ? 'yes' : 'no'; if (hand) await hand([a.it.x, a.it.y], boxXY(a.node, ans)); await answer(a.it, a.node, ans); }
      }
      async function demo(h) {
        let n = 0; const say = async t => { h.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. You will use a branching key to sort small animals into groups, one question at a time.'); await cue(0, 3500);
        await say('Goal one. Start at the top. Does the beetle have legs? Yes. Does it have six legs? Yes. So the beetle is an insect.'); await keyOut(A[0], h.hand); await cue(1, 800);
        await say('Goal two. Key out the other animals the same way. The snail has no legs, but it has a shell.'); await keyOut(A[1], h.hand); await cue(2, 800);
        await say('Goal three. The mystery animal is too small to see. Look at it with the hand lens first, then key it out.'); await h.hand([lens.x, lens.y], [mite.it.x, mite.it.y]); lens.place(mite.it.x, mite.it.y); await K.targets.find(t => t.label === 'the mystery animal').take(lens); await cue(3, 1500);
        await say('Count the legs carefully at each question. You can start again as often as you like.'); await cue(4, 2500);
      }
      async function auto() {   // tests only: reach every goal
        for (const a of A.filter(x => !x.tiny)) await keyOut(a);
        await K.targets.find(t => t.label === 'the mystery animal').take(lens); await keyOut(mite);
      }
      const report = () => ['Beetle – insect (6 legs). Spider – arachnid (8 legs). Centipede – myriapod (many legs).', 'Snail – mollusc (no legs, a shell). Earthworm – worm (no legs, no shell).', 'The mystery animal has 8 legs, so it is an arachnid: a mite. The hand lens let you see the feature the key asks about.'];
      return { hint, demo, auto, report };
    }
  });
})();
