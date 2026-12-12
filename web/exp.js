/* Camday unit experiments (Science): one hands-on experiment per unit, done on the picture itself, before the Unit Test.
   Not a quiz: the learner changes things and sees what happens; each mission is a goal reached by experimenting
   (make it green, find the drops…). Any number of tries; "Start again" sets up a fresh bench with new amounts.
   The Unit Test opens once every mission is done (Core.missingForTest asks CamExp.get(unitId)).
   CamExp.add(unitId, { title, aim, missions: [{ id, t, how }], build(api) }) – build draws the bench and calls api.done(missionId). */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const H = (tag, a = {}, ...kids) => { const n = document.createElement(tag); for (const [k, v] of Object.entries(a)) { if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (v != null && v !== false) n.setAttribute(k, v); } kids.flat(9).forEach(c => c != null && c !== false && n.append(c.nodeType ? c : document.createTextNode(c))); return n; };
  const S = (tag, a = {}, ...kids) => { const n = document.createElementNS(NS, tag); for (const [k, v] of Object.entries(a)) { if (k.startsWith('on')) n.addEventListener(k.slice(2), v); else if (v != null && v !== false) n.setAttribute(k, v); } kids.flat(9).forEach(c => c != null && c !== false && n.append(c.nodeType ? c : document.createTextNode(c))); return n; };
  const rnd = (a, b) => a + Math.floor(Math.random() * (b - a + 1));
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const REG = {};

  /* room(def, saved, onSave): the experiment page body. saved = the learner's record for this unit ({ done, tries, best, missions }) */
  function room(def, saved, onSave) {
    const rec = Object.assign({ done: false, tries: 0, missions: {} }, saved || {});
    const wrap = H('div', { class: 'xp' });
    const list = H('ol', { class: 'xp-missions' }), msg = H('p', { class: 'xp-msg', role: 'status', 'aria-live': 'polite' });
    const bench = H('div', { class: 'xp-bench' }), side = H('div', { class: 'xp-side' }), passBox = H('div', { class: 'xp-pass' });
    let now = {}, stop = null;   // missions reached in this run
    const restart = H('button', { type: 'button', class: 'btn small', onclick: () => { if (Object.keys(now).length && !confirm('Start the experiment again from the beginning? The bench is cleared and the amounts change.')) return; setup(); } }, '↺ Start again');
    wrap.append(H('div', { class: 'xp-head' }, H('div', {}, H('p', { class: 'eyebrow', style: 'margin:0' }, 'Unit experiment'), H('h2', { style: 'margin:2px 0 4px' }, def.title), H('p', { class: 'muted', style: 'margin:0' }, def.aim)), restart),
      list, H('div', { class: 'xp-grid' }, bench, side), msg, passBox);
    function drawList() {
      list.innerHTML = ''; const cur = def.missions.find(m => !now[m.id]);
      def.missions.forEach((m, i) => list.append(H('li', { class: now[m.id] ? 'ok' : m === cur ? 'cur' : '' }, H('span', { class: 'xp-dot', 'aria-hidden': 'true' }, now[m.id] ? '✓' : i + 1), H('div', {}, H('b', {}, m.t), m === cur ? H('div', { class: 'xp-how' }, m.how) : null))));
      passBox.innerHTML = '';
      if (rec.done) passBox.append(H('div', { class: 'xp-done' }, H('b', {}, '✓ Experiment passed'), H('span', {}, def.missions.every(m => now[m.id]) ? ' You reached every goal. You can start again to try for a better result, or go on to the Unit Test.' : ' You have passed this experiment before. Try it again any time.'), def.next ? H('a', { class: 'btn primary small', href: def.next }, 'Go to the Unit Test →') : null));
    }
    const api = {
      say(t, kind) { msg.textContent = t; msg.className = 'xp-msg' + (kind ? ' ' + kind : ''); },
      done(id, note) {
        if (now[id]) return; now[id] = true; rec.missions[id] = true;
        const m = def.missions.find(x => x.id === id); api.say('Goal reached: ' + m.t + '.' + (note ? ' ' + note : ''), 'ok');
        if (def.missions.every(x => now[x.id])) { rec.done = true; rec.at = Date.now(); }
        onSave(rec); drawList();
      },
      is: id => !!now[id], side, rec, save: () => onSave(rec), rnd, shuffle, S, H
    };
    function setup() {
      if (stop) try { stop(); } catch (e) { }
      now = {}; rec.tries = (rec.tries || 0) + 1; onSave(rec);
      bench.innerHTML = ''; side.innerHTML = ''; api.say(def.start || 'Read the first goal, then try things on the bench.');
      stop = def.build(bench, api) || null; drawList();
    }
    setup();
    wrap.stop = () => { if (stop) try { stop(); } catch (e) { } };
    return wrap;
  }

  /* ---------------------------------------------------------------- shared colours: universal indicator */
  const UI_COL = ['#C8102E', '#E2231A', '#F15A22', '#F7941D', '#FBB116', '#F4E21C', '#B5D334', '#3FAE49', '#169C7A', '#1B8FA9', '#2363AE', '#2E3F95', '#4B2F8C', '#5B2A86', '#4A1F6E'];   // pH 0–14
  const uiCol = ph => UI_COL[Math.max(0, Math.min(14, Math.round(ph)))];

  /* ================================================================ Stage 7 · Unit 8 · Acids and alkalis */
  REG['stage7-unit08'] = {
    title: 'Testing and neutralising',
    aim: 'Use universal indicator to find out how acidic or alkaline some everyday liquids are, then neutralise an acid one drop at a time.',
    start: 'Goal 1: you are about to handle acids and alkalis. What should you do first?',
    missions: [
      { id: 'safe', t: 'Get ready to work safely', how: 'Tap the safety goggles to put them on before you touch any bottle.' },
      { id: 'test', t: 'Test all six liquids', how: 'Tap a bottle, then an empty test tube, to pour. Tap the universal indicator, then the tube. Tap the tube, then the colour on the pH chart that matches it. Your notebook fills in as you go.' },
      { id: 'neut', t: 'Neutralise the acid', how: 'The beaker holds hydrochloric acid with indicator. Add sodium hydroxide from the dropper until the mixture is exactly neutral (green, pH 7). Then press "It is neutral". Too far? Add a drop of acid back, or start again.' }
    ],
    build(el, api) {
      const { S, H } = api;
      const LIQ = api.shuffle([['lemon juice', 2, '#FFF3B0'], ['vinegar', 3, '#FBF6E9'], ['pure water', 7, '#EAF6FF'], ['baking soda solution', 9, '#F4F6F8'], ['soap solution', 10, '#F1ECF8'], ['dilute sodium hydroxide', 13, '#EEF3F5']]);
      const V = api.rnd(10, 18), N = api.rnd(12, 26), state = { goggles: false, held: null, tubes: LIQ.map(() => ({ liq: null, ind: false, read: false, guess: null })), alk: 0, acid: 0 };
      const svg = S('svg', { viewBox: '0 0 900 540', class: 'xp-svg', role: 'img', 'aria-label': 'Lab bench with six bottles, universal indicator, a rack of six test tubes, a pH colour chart and a beaker of acid with a dropper' });
      el.append(svg);
      const add = n => (svg.append(n), n);
      add(S('rect', { x: 0, y: 500, width: 900, height: 60, fill: '#D8C3A5' })); add(S('rect', { x: 0, y: 492, width: 900, height: 10, fill: '#B89A74' }));
      // notebook
      const nb = H('table', { class: 'xp-table' }, H('caption', {}, 'Notebook'), H('thead', {}, H('tr', {}, H('th', {}, 'Liquid'), H('th', {}, 'I predict'), H('th', {}, 'Colour'), H('th', {}, 'pH'), H('th', {}, 'Type'))));
      const nbody = H('tbody'); nb.append(nbody);
      const nrow = H('p', { class: 'xp-note' }); api.side.append(H('div', {}, nb, nrow));
      const drawNb = () => { nbody.innerHTML = ''; LIQ.forEach((L, i) => { const t = state.tubes.find(x => x.liq === i);
        const known = t && t.read, type = L[1] < 7 ? 'acid' : L[1] > 7 ? 'alkali' : 'neutral';
        const guess = !t ? '–' : t.guess ? H('span', { class: known && t.guess !== type ? 'xp-miss' : '' }, t.guess) : H('span', { class: 'xp-guess' }, ...['acid', 'neutral', 'alkali'].map(g => H('button', { type: 'button', class: 'chip', onclick: () => { t.guess = g; drawNb(); api.say(`Prediction noted: ${L[0]} – ${g}. Now add the indicator and see.`); } }, g)));
        nbody.append(H('tr', {}, H('td', {}, L[0]), H('td', {}, guess), H('td', {}, t && t.ind ? H('span', { class: 'xp-sw', style: `background:${uiCol(L[1])}` }) : '–'), H('td', {}, known ? String(L[1]) : '–'), H('td', {}, known ? type : '–'))); });
        nrow.textContent = state.alk || state.acid ? `Beaker: ${V} cm³ of acid · drops of alkali added: ${state.alk}${state.acid ? ` · drops of acid added back: ${state.acid}` : ''}` : ''; };
      const sel = (k, g) => { state.held = k; svg.querySelectorAll('.xp-hold').forEach(n => n.classList.remove('xp-hold')); if (g) g.classList.add('xp-hold'); };
      const tap = (g, f, label) => { g.setAttribute('tabindex', '0'); g.setAttribute('role', 'button'); g.setAttribute('aria-label', label); g.classList.add('xp-tap');
        g.addEventListener('click', f); g.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); f(); } }); return g; };
      const needSafe = () => { if (state.goggles) return false; api.say('Stop! Put on your safety goggles first: acids and alkalis can hurt your eyes.', 'warn'); return true; };
      // goggles
      const gog = add(S('g', { transform: 'translate(30 30)' }, S('rect', { x: 0, y: 0, width: 120, height: 70, rx: 14, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 2 }),
        S('path', { d: 'M18 30q0 -14 20 -14h44q20 0 20 14v8q0 14 -18 14h-10q-8 0 -12 -8q-4 8 -12 8h-14q-18 0 -18 -14z', fill: '#BFE3F7', stroke: '#2F3B57', 'stroke-width': 3 }),
        S('text', { x: 60, y: 92, 'text-anchor': 'middle', class: 'xp-lbl' }, 'goggles')));
      tap(gog, () => { if (state.goggles) return; state.goggles = true; gog.querySelector('rect').setAttribute('fill', '#E5F6EC'); gog.querySelector('text').textContent = 'goggles on ✓'; api.done('safe', 'Now the bottles are safe to use.'); }, 'Safety goggles');
      // bottles
      const bottles = LIQ.map((L, i) => { const x = 190 + i * 88;
        const g = add(S('g', { transform: `translate(${x} 40)` }, S('rect', { x: 14, y: 0, width: 24, height: 16, rx: 3, fill: '#2F3B57' }), S('path', { d: 'M4 26q0 -10 10 -10h24q10 0 10 10v86h-44z', fill: L[2], stroke: '#2F3B57', 'stroke-width': 2.5 }),
          S('rect', { x: 8, y: 52, width: 36, height: 34, rx: 4, fill: '#fff', stroke: '#2F3B57', 'stroke-width': 1.5 }), S('text', { x: 26, y: 74, 'text-anchor': 'middle', class: 'xp-sm' }, String.fromCharCode(65 + i))));
        add(S('text', { x: x + 26, y: 170, 'text-anchor': 'middle', class: 'xp-lbl2' }, ...L[0].split(' ').reduce((a, w) => { const l = a[a.length - 1]; if (l && (l + ' ' + w).length <= 11) a[a.length - 1] = l + ' ' + w; else a.push(w); return a; }, []).map((t, k) => S('tspan', { x: x + 26, dy: k ? 15 : 0 }, t))));
        return tap(g, () => { if (needSafe()) return; sel('liq' + i, g); api.say(`You picked up the ${L[0]}. Now tap an empty test tube.`); }, L[0]); });
      // indicator
      const ind = add(S('g', { transform: 'translate(730 40)' }, S('rect', { x: 18, y: 0, width: 14, height: 30, rx: 4, fill: '#2F3B57' }), S('path', { d: 'M8 40q0 -10 10 -10h14q10 0 10 10v70h-34z', fill: '#3FAE49', stroke: '#2F3B57', 'stroke-width': 2.5 }),
        S('text', { x: 25, y: 136, 'text-anchor': 'middle', class: 'xp-lbl2' }, S('tspan', { x: 25 }, 'universal'), S('tspan', { x: 25, dy: 15 }, 'indicator'))));
      tap(ind, () => { if (needSafe()) return; sel('ind', ind); api.say('Indicator in the dropper. Tap a test tube that has a liquid in it.'); }, 'Universal indicator');
      // rack of tubes
      add(S('rect', { x: 170, y: 410, width: 520, height: 18, rx: 4, fill: '#8A6A4A' }));
      const tubes = state.tubes.map((T, i) => { const x = 195 + i * 84;
        const fill = S('rect', { x: x + 4, y: 476, width: 28, height: 0, fill: 'transparent', class: 'xp-liq' });
        const g = add(S('g', {}, S('path', { d: `M${x} 330v140a18 18 0 0 0 36 0v-140`, fill: '#fff', 'fill-opacity': '.6', stroke: '#2F3B57', 'stroke-width': 2.5 }), fill,
          S('path', { d: `M${x} 330v140a18 18 0 0 0 36 0v-140`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 2.5 }), S('text', { x: x + 18, y: 322, 'text-anchor': 'middle', class: 'xp-sm' }, '')));
        g.fill = fill; g.lbl = g.querySelector('text');
        return tap(g, () => tubeTap(i), `Test tube ${i + 1}`); });
      function tubeTap(i) {
        if (needSafe()) return; const T = state.tubes[i], g = tubes[i], h = state.held;
        if (h && h.startsWith('liq')) { if (T.liq != null) return api.say('That tube already has a liquid in it. Choose an empty tube.', 'warn');
          const k = +h.slice(3); if (state.tubes.some(x => x.liq === k)) return api.say(`You have already tested the ${LIQ[k][0]}. Pick another bottle.`, 'warn');
          T.liq = k; g.fill.setAttribute('fill', LIQ[k][2]); g.fill.setAttribute('y', 410); g.fill.setAttribute('height', 76); g.lbl.textContent = String.fromCharCode(65 + k);
          sel(null); api.say(`Poured the ${LIQ[k][0]} into tube ${i + 1}. Predict in your notebook: acid, neutral or alkali?`); drawNb(); return; }
        if (h === 'ind') { if (T.liq == null) return api.say('Pour a liquid into the tube first.', 'warn'); if (T.ind) return api.say('This tube already has indicator in it.', 'warn');
          if (!T.guess) return api.say(`Predict first: will the ${LIQ[T.liq][0]} be an acid, neutral or an alkali? Choose in your notebook.`, 'warn');
          T.ind = true; drip(g, () => { g.fill.setAttribute('fill', uiCol(LIQ[T.liq][1])); api.say('Look at the colour. Tap the tube, then the colour on the pH chart that matches it.'); drawNb(); }); sel(null); return; }
        if (T.ind && !T.read) { sel('tube' + i, g); api.say(`Tube ${i + 1} is selected. Find the matching colour on the pH chart.`); return; }
        api.say(T.liq == null ? 'Pick a bottle first, then tap this tube to pour.' : T.read ? `Tube ${i + 1}: ${LIQ[T.liq][0]}, pH ${LIQ[T.liq][1]}.` : 'Pick the indicator, then tap this tube.');
      }
      function drip(g, then) { const x = +g.fill.getAttribute('x') + 14; const d = add(S('circle', { cx: x, cy: 300, r: 5, fill: '#3FAE49', class: 'xp-drop' })); setTimeout(() => { d.remove(); then(); }, 420); }
      // pH chart
      add(S('text', { x: 170, y: 252, class: 'xp-lbl' }, 'pH chart'));
      UI_COL.slice(1).forEach((c, k) => { const ph = k + 1, x = 250 + k * 34;
        const g = add(S('g', {}, S('rect', { x, y: 230, width: 32, height: 30, rx: 4, fill: c, stroke: '#fff', 'stroke-width': 1 }), S('text', { x: x + 16, y: 278, 'text-anchor': 'middle', class: 'xp-sm' }, String(ph))));
        tap(g, () => chart(ph), `pH ${ph}`); });
      svg.append(S('text', { x: 250, y: 298, class: 'xp-sm2' }, '← more acidic'), S('text', { x: 726, y: 298, 'text-anchor': 'end', class: 'xp-sm2' }, 'more alkaline →'));
      function chart(ph) {
        const h = state.held; if (!h || !h.startsWith('tube')) return api.say(`pH ${ph}: ${ph < 7 ? 'acid' : ph > 7 ? 'alkali' : 'neutral'}. To record a result, tap a coloured tube first.`);
        const i = +h.slice(4), T = state.tubes[i], real = LIQ[T.liq][1];
        if (ph !== real) return api.say(`Look again: the tube is ${Math.abs(ph - real) > 2 ? 'a very different colour' : 'close, but not quite that colour'}. Compare it with the chart and try another square.`, 'warn');
        T.read = true; sel(null); drawNb();
        const ty = real < 7 ? 'acid' : real > 7 ? 'alkali' : 'neutral';
        api.say(`Recorded: ${LIQ[T.liq][0]} has pH ${real}, so it is ${ty === 'neutral' ? 'neutral' : 'an ' + ty}. ${T.guess === ty ? 'Your prediction was right.' : 'Your prediction was different – that is how scientists learn.'}`, 'ok');
        if (state.tubes.every(x => x.read)) api.done('test', 'Look at your notebook: which liquids are acids, which are alkalis?');
      }
      // neutralisation beaker
      const bx = 740, by = 360;
      add(S('text', { x: bx + 60, y: by - 40, 'text-anchor': 'middle', class: 'xp-lbl2' }, S('tspan', { x: bx + 60 }, `${V} cm³ dilute`), S('tspan', { x: bx + 60, dy: 15 }, 'hydrochloric acid')));
      const liquid = add(S('rect', { x: bx + 6, y: by + 50, width: 108, height: 72, fill: uiCol(1), class: 'xp-liq' }));
      add(S('path', { d: `M${bx} ${by}v124h120v-124`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }));
      const phOf = () => { const n = state.alk - N - state.acid; return n === 0 ? 7 : n < 0 ? (n >= -1 ? 4 : n >= -2 ? 3 : n >= -4 ? 2 : 1) : (n <= 1 ? 10 : n <= 2 ? 11 : n <= 4 ? 12 : 13); };
      const btn = (t, f, cls) => H('button', { type: 'button', class: 'btn small ' + (cls || ''), onclick: f }, t);
      const ctr = H('div', { class: 'xp-ctrl' }, H('b', {}, 'Beaker'), btn('+1 drop of alkali', () => drop(1)), btn('+5 drops of alkali', () => drop(5)), btn('+1 drop of acid', () => drop(-1)), btn('It is neutral', check, 'primary'));
      api.side.append(ctr);
      function drop(n) {
        if (needSafe()) return; if (!api.is('test')) return api.say('Finish goal 2 first: test all six liquids.', 'warn'); if (api.is('neut')) return api.say('You have neutralised it. Start again for a new beaker.');
        if (n > 0) state.alk += n; else state.acid += 1;
        const d = add(S('circle', { cx: bx + 60, cy: by - 8, r: 5, fill: n > 0 ? '#9fb3c8' : '#f3b0b0', class: 'xp-drop' })); setTimeout(() => d.remove(), 400);
        liquid.setAttribute('fill', uiCol(phOf())); liquid.setAttribute('height', 72 + (state.alk + state.acid) * 0.8); liquid.setAttribute('y', by + 50 - (state.alk + state.acid) * 0.8); drawNb();
        const p = phOf(); api.say(p < 7 ? `The mixture is ${p <= 2 ? 'still red: plenty of acid left' : 'turning orange-yellow: you are close'}.` : p > 7 ? 'It has gone blue-purple: now it is alkaline. Add acid back drop by drop, or start again.' : 'Green! Is it neutral? If you think so, press "It is neutral".', p > 7 ? 'warn' : '');
      }
      function check() {
        if (!api.is('test')) return api.say('Finish goal 2 first: test all six liquids.', 'warn');
        const p = phOf(); if (p !== 7) return api.say(p < 7 ? 'Not yet: the colour shows it is still acidic. Keep adding alkali, one drop at a time near the end.' : 'Not neutral: the colour shows it is alkaline. Add acid back, or start again.', 'warn');
        api.rec.best = api.rec.best && Math.abs(api.rec.best.extra) <= state.acid ? api.rec.best : { drops: state.alk, extra: state.acid }; api.save();
        api.done('neut', `It took ${state.alk} drops of alkali${state.acid ? ` and ${state.acid} drop${state.acid > 1 ? 's' : ''} of acid back` : ''} to neutralise ${V} cm³ of acid.`);
      }
      drawNb();
    }
  };

  window.CamExp = { get: id => REG[id] || null, room, add: (id, def) => { REG[id] = def; } };
})();
