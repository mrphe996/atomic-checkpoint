/* Stage 7 · Unit 3 · Cells – unit experiment: make an onion slide and focus the microscope */
(function () {
  const { tone, dragKit, sbutton, slider } = CamExp.kit;
  CamExp.add('stage7-unit03', {
    title: 'Onion cells under the microscope',
    aim: 'Make a slide of onion skin, stain it, and focus a microscope at low power and then at high power to see the cells.',
    goal: 'make a slide of onion cells and focus a microscope on them.',
    video: 'media/xp/s7u03-guide.mp4', poster: 'media/xp/s7u03-guide.jpg',
    brief: {
      task: 'Make a slide of onion skin and look at its cells. The skin must be thin enough for light to pass through. Stain it with iodine so the cells show up, and cover it. Then focus the microscope, first at low power and then at high power.',
      todo: ['Put a thin layer of onion skin on the slide, add a drop of iodine, then the coverslip.', 'Put the slide on the microscope stage and focus at ×4 with the coarse focus.', 'Change to ×40 and sharpen the picture with the fine focus only.'],
      nottodo: ['Label the cells – just get a sharp picture.', 'Draw what you see.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: make the slide. Which piece of onion will let light through?',
    missions: [
      { id: 'slide', short: 'Make a slide', t: 'Make a stained slide of onion skin', how: 'Drag the thin onion skin onto the slide, then the iodine dropper, then the coverslip.' },
      { id: 'low', short: 'Focus at low power', t: 'Focus at low power (×4)', how: 'Drag the slide onto the microscope stage. With the ×4 lens, move the coarse focus until the cells look sharp.' },
      { id: 'high', short: 'Focus at high power', t: 'Focus at high power (×40)', how: 'Press ×40. Use only the fine focus to make the cells sharp again.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Lab bench: an onion, a glass slide, iodine, a coverslip, a microscope and the view through the eyepiece' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const K = dragKit(svg, api);
      const f0 = api.rnd(30, 70), off = api.shuffle([-4, -3, 3, 4])[0];
      const objBtns = {};
      const st = { skin: false, stain: false, cover: false, onStage: false, obj: 4, coarse: 10, fine: 0 };
      // the onion and the prep kit
      add(S('path', { d: 'M40 300q0 -90 70 -100q70 10 70 100z', fill: '#E9C9E8', stroke: '#8C4F8A', 'stroke-width': 3 }), S('path', { d: 'M60 300q0 -70 50 -80q50 10 50 80M80 300q0 -50 30 -58q30 8 30 58', fill: 'none', stroke: '#8C4F8A', 'stroke-width': 2 }), S('text', { x: 110, y: 322, 'text-anchor': 'middle', class: 'xp-sm2' }, 'onion'));
      const thin = K.item(add(S('g', {}, S('path', { d: 'M-26 -10q26 -10 52 0l-4 20q-22 6 -44 0z', fill: '#F7EEF7', 'fill-opacity': .8, stroke: '#B48BB2', 'stroke-width': 1.5 }))), { label: 'thin onion skin', kind: 'thin', home: [70, 380] });
      add(S('text', { x: 70, y: 410, 'text-anchor': 'middle', class: 'xp-sm2' }, 'thin skin'));
      const thick = K.item(add(S('g', {}, S('path', { d: 'M-26 -18q26 -12 52 0v30q-26 10 -52 0z', fill: '#E9C9E8', stroke: '#8C4F8A', 'stroke-width': 3 }))), { label: 'thick piece of onion', kind: 'thick', home: [160, 380] });
      add(S('text', { x: 160, y: 410, 'text-anchor': 'middle', class: 'xp-sm2' }, 'thick piece'));
      const drop = K.item(add(S('g', {}, S('rect', { x: -7, y: -60, width: 14, height: 46, rx: 4, fill: '#F3E3B0', stroke: '#2F3B57', 'stroke-width': 2 }), S('path', { d: 'M-7 -14l7 14l7 -14z', fill: '#F3E3B0', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: -9, y: -78, width: 18, height: 20, rx: 6, fill: '#8C4F2A' }))), { label: 'iodine dropper', kind: 'iodine', home: [60, 500] });
      add(S('text', { x: 60, y: 516, 'text-anchor': 'middle', class: 'xp-sm2' }, 'iodine'));
      const cover = K.item(add(S('g', {}, S('rect', { x: -26, y: -4, width: 52, height: 8, fill: '#DDEFFA', 'fill-opacity': .8, stroke: '#7FB2D9', 'stroke-width': 1.5 }))), { label: 'coverslip', kind: 'cover', home: [160, 480] });
      add(S('text', { x: 160, y: 510, 'text-anchor': 'middle', class: 'xp-sm2' }, 'coverslip'));
      // the glass slide: the parts appear on it as they go on
      const skinOn = S('path', { d: 'M-26 -4q26 -8 52 0v6q-26 4 -52 0z', fill: '#F7EEF7', opacity: 0 }), stainOn = S('ellipse', { cx: 0, cy: -1, rx: 30, ry: 6, fill: '#C98A2A', opacity: 0 }), coverOn = S('rect', { x: -30, y: -8, width: 60, height: 6, fill: '#DDEFFA', 'fill-opacity': .8, stroke: '#7FB2D9', opacity: 0 });
      const slideG = add(S('g', {}, S('rect', { x: -80, y: 0, width: 160, height: 12, rx: 2, fill: '#E6F3FB', stroke: '#2F3B57', 'stroke-width': 2 }), skinOn, stainOn, coverOn));
      const slide = K.item(slideG, { label: 'slide', kind: 'slide', home: [330, 440] }); slide.lock = true;
      add(S('text', { x: 330, y: 478, 'text-anchor': 'middle', class: 'xp-sm2' }, 'glass slide'));
      const prepT = K.target(null, [230, 380, 200, 90], { label: 'the slide', accept: it => ['thin', 'thick', 'iodine', 'cover'].includes(it.kind), take: async it => {
        if (st.onStage || api.is('slide')) return false;
        if (it.kind === 'thick') return api.slip('Too thick! Light cannot pass through it, so you would see nothing. Use a thin layer of skin.'), false;
        if (it.kind === 'thin') { if (st.skin) return false; st.skin = true; await K.tween(it, [330, 436], 200); it.g.style.display = 'none'; skinOn.setAttribute('opacity', .9); tone('clink'); api.say('The thin skin is on the slide. Now stain it so the cells show up.'); return true; }
        if (it.kind === 'iodine') { if (!st.skin) return api.slip('Put the onion skin on the slide first.'), false; if (st.stain) return false; await K.tween(it, [330, 420], 200); tone('drip'); st.stain = true; stainOn.setAttribute('opacity', .55); api.say('A drop of iodine stains the cells. Now cover them.'); return false; }
        if (!st.skin) return api.slip('Put the onion skin on the slide first.'), false;
        if (!st.stain) return api.slip('Add the iodine stain before the coverslip – without stain the cells are almost invisible.'), false;
        await K.tween(it, [330, 432], 250); it.g.style.display = 'none'; coverOn.setAttribute('opacity', 1); st.cover = true; tone('clink'); slide.lock = false;
        api.done('slide', 'Your slide is ready. Now drag it onto the microscope stage.'); return true;
      } });
      // the microscope
      const M = { x: 560, y: 120 };
      add(S('path', { d: 'M500 500h170v20h-170z', fill: '#5B6577' }), S('path', { d: 'M640 500v-290q0 -40 -50 -40h-10', fill: 'none', stroke: '#5B6577', 'stroke-width': 26, 'stroke-linecap': 'round' }),
        S('rect', { x: 548, y: 120, width: 34, height: 152, rx: 6, fill: '#8A94A6', stroke: '#2F3B57', 'stroke-width': 2 }), S('rect', { x: 550, y: 88, width: 30, height: 36, rx: 4, fill: '#2F3B57' }),
        S('rect', { x: 500, y: 330, width: 130, height: 12, fill: '#2F3B57' }), S('circle', { cx: 565, cy: 400, r: 14, fill: '#FFE9A8', stroke: '#2F3B57', 'stroke-width': 2 }), S('text', { x: 565, y: 440, 'text-anchor': 'middle', class: 'xp-sm2' }, 'lamp'),
        S('text', { x: 565, y: 78, 'text-anchor': 'middle', class: 'xp-sm2' }, 'eyepiece'));
      const lens = add(S('rect', { x: 556, y: 272, width: 16, height: 30, rx: 3, fill: '#C9D3E0', stroke: '#2F3B57', 'stroke-width': 2 }));
      const stageT = K.target(null, [480, 280, 180, 90], { label: 'the microscope stage', accept: it => it.kind === 'slide', take: async it => { await K.tween(it, [565, 318], 250); it.lock = true; st.onStage = true; tone('clink'); view(); api.say('The slide is on the stage, over the light. Now turn the coarse focus.'); return true; } });
      // the view through the eyepiece
      const VX = 810, VY = 180, VR = 120;
      const defs = add(S('defs', {}, S('clipPath', { id: 'xpEye' }, S('circle', { cx: VX, cy: VY, r: VR })), S('filter', { id: 'xpBlur', x: '-20%', y: '-20%', width: '140%', height: '140%' }, S('feGaussianBlur', { stdDeviation: 0 })),
        S('pattern', { id: 'xpOnion', width: 120, height: 60, patternUnits: 'userSpaceOnUse' }, S('rect', { width: 120, height: 60, fill: '#F6E3B8' }),
          ...[[0, 0], [60, 0], [-30, 30], [30, 30], [90, 30]].map(([x, y]) => S('g', {}, S('rect', { x: x + 1, y: y + 1, width: 58, height: 28, rx: 3, fill: '#F0D79E', stroke: '#9A6A1E', 'stroke-width': 2 }), S('ellipse', { cx: x + 22, cy: y + 15, rx: 5, ry: 4, fill: '#8C5A1A' }))))));
      const blurEl = defs.querySelector('feGaussianBlur'), pat = defs.querySelector('pattern');
      add(S('circle', { cx: VX, cy: VY, r: VR + 8, fill: '#2F3B57' }));
      const sample = add(S('g', { 'clip-path': 'url(#xpEye)' }, S('rect', { x: VX - VR, y: VY - VR, width: 2 * VR, height: 2 * VR, fill: '#FFFDF2' }), S('rect', { class: 'xp-cells', x: VX - VR, y: VY - VR, width: 2 * VR, height: 2 * VR, fill: 'url(#xpOnion)', filter: 'url(#xpBlur)', opacity: 0 })));
      const cellsR = sample.querySelector('.xp-cells');
      const magTxt = add(S('text', { x: VX, y: VY + VR + 30, 'text-anchor': 'middle', class: 'xp-lbl2' }, 'view through the eyepiece – ×4'));
      const focusAt = () => f0 + (st.obj === 40 ? off : st.obj === 10 ? off / 2 : 0), tol = () => st.obj === 40 ? .8 : st.obj === 10 ? 1.5 : 3;
      const miss = () => Math.abs(st.coarse + st.fine - focusAt());
      function view() {
        cellsR.setAttribute('opacity', st.onStage ? 1 : 0);
        const s = st.obj === 40 ? 1.4 : st.obj === 10 ? .4 : .17;
        pat.setAttribute('patternTransform', `translate(${VX + 13} ${VY + 7}) scale(${s})`);
        blurEl.setAttribute('stdDeviation', Math.min(14, miss() * (st.obj === 40 ? 1.6 : .6)).toFixed(2));
        magTxt.textContent = 'view through the eyepiece – ×' + st.obj;
        Object.entries(objBtns).forEach(([n, b]) => b.querySelector('rect').setAttribute('fill', +n === st.obj ? '#FFD84D' : '#fff'));
        lens.setAttribute('height', st.obj === 40 ? 44 : st.obj === 10 ? 36 : 30);
      }
      view();
      const coarse = slider(svg, 690, 400, 220, 0, 100, 1, st.coarse, v => onFocus('coarse', v), api, { title: 'coarse focus', label: 'coarse focus' });
      const fine = slider(svg, 690, 470, 220, -10, 10, .5, 0, v => onFocus('fine', v), api, { title: 'fine focus', label: 'fine focus' });
      function onFocus(which, v) {
        if (!st.onStage) { (which === 'coarse' ? coarse : fine).set(st[which], true); return api.slip('Put your slide on the microscope stage first.'); }
        if (which === 'coarse' && st.obj === 40) { coarse.set(st.coarse, true); return api.slip('Not the coarse focus at high power! The lens is very close – it could crack the slide. Use the fine focus.'); }
        st[which] = v; view();
        if (miss() <= tol()) {
          if (st.obj === 4 && !api.is('low')) { tone('clink'); api.done('low', 'You can see lots of small cells. Now press ×40 to look closer.'); }
          if (st.obj === 40 && api.is('low') && !api.is('high')) { tone('clink'); api.done('high', 'Now you can see each cell wall and the dark nucleus inside.'); }
        }
      }
      const objBtn = n => objBtns[n] = sbutton(svg, 690 + [4, 10, 40].indexOf(n) * 76, 496, 66, '×' + n, () => setObj(n), api, { h: 34 });
      [4, 10, 40].forEach(objBtn); view();
      function setObj(n) {
        if (n === st.obj) return;
        if (n > 4 && !api.is('low')) return api.slip('Always focus at low power (×4) first – it is much easier to find the cells.');
        st.obj = n; tone('clink'); view();
        api.say(miss() <= tol() ? `×${n}: still sharp.` : `×${n}: the cells are bigger but a little blurred. Use the fine focus.`);
        if (n === 40 && miss() <= tol() && !api.is('high')) api.done('high', 'Now you can see each cell wall and the dark nucleus inside.');
      }
      function hint(mid) {
        if (mid === 'slide') {
          if (!st.skin) return { from: [thin.x, thin.y], to: [330, 436], say: 'Drag the THIN onion skin onto the slide.' };
          if (!st.stain) return { from: [drop.x, drop.y - 40], to: [330, 420], say: 'Drag the iodine dropper onto the slide.' };
          return { from: [cover.x, cover.y], to: [330, 432], say: 'Now drag the coverslip onto the slide.' };
        }
        if (!st.onStage) return { from: [slide.x, slide.y], to: [565, 318], say: 'Drag the slide onto the microscope stage.' };
        if (mid === 'low') return { from: coarse.knobXY(), to: coarse.xyOf(focusAt()), say: 'Slide the coarse focus slowly until the picture is sharp.' };
        if (st.obj !== 40) return { from: [690 + 2 * 76 + 33, 513], say: 'Press ×40 for high power.' };
        return { from: fine.knobXY(), to: fine.xyOf(Math.max(-10, Math.min(10, focusAt() - st.coarse))), say: 'Use only the fine focus to make the cells sharp.' };
      }
      const glideSlider = async (sl, to) => { const a = sl.value, n = 14; for (let k = 1; k <= n; k++) { sl.set(a + (to - a) * k / n); await api.wait(70); } };
      async function demo(a) {
        let line = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(line); line++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Today you will make a slide of onion skin and look at its cells under a microscope.'); await cue(0, 3500);
        await say('Goal one. Use a thin layer of skin, so light can pass through. Add a drop of iodine to stain it, then the coverslip.');
        await a.hand([thin.x, thin.y], [330, 436]); await prepT.take(thin); await a.hand([drop.x, drop.y - 40], [330, 420]); await prepT.take(drop); drop.back(); await a.hand([cover.x, cover.y], [330, 432]); await prepT.take(cover); await cue(1, 800);
        await say('Goal two. Put the slide on the stage. With the times four lens, turn the coarse focus until the cells are sharp.');
        await a.hand([slide.x, slide.y], [565, 318]); await stageT.take(slide); await a.hand(coarse.knobXY(), coarse.xyOf(focusAt())); await glideSlider(coarse, focusAt()); await cue(2, 1000);
        await say('Goal three. Press times forty. At high power, use only the fine focus.'); await a.hand([690 + 2 * 76 + 33, 513]); setObj(40); await cue(3, 800);
        await say('Now you can see each cell wall and the dark nucleus. You can start again as often as you like.'); await a.hand(fine.knobXY(), fine.xyOf(focusAt() - st.coarse)); await glideSlider(fine, focusAt() - st.coarse); await cue(4, 2000);
      }
      async function auto() {   // tests only: reach every goal
        await prepT.take(thin); await prepT.take(drop); await prepT.take(cover); await stageT.take(slide);
        coarse.set(focusAt()); setObj(40); fine.set(focusAt() - st.coarse);
      }
      const report = () => ['You used a thin layer of skin so light could pass through, and iodine so the cells showed up.', 'You focused at low power first, then changed to high power.', 'At high power you used only the fine focus – the safe way to protect the lens and the slide.'];
      return { hint, demo, auto, report };
    }
  });
})();
