/* Stage 9 · Unit 8 · Rate of reaction – unit experiment: marble chips and acid with a gas syringe */
(function () {
  const { tone, sbutton, slider, notebook } = CamExp.kit;
  CamExp.add('stage9-unit08', {
    title: 'Speed up a reaction',
    aim: 'Collect the carbon dioxide made by marble and acid in a gas syringe, and find out how concentration, temperature and surface area change the rate.',
    goal: 'investigate how concentration, temperature and surface area affect the rate of reaction.',
    video: 'media/xp/s9u08-guide.mp4', poster: 'media/xp/s9u08-guide.jpg',
    brief: {
      task: 'calcium carbonate + hydrochloric acid → calcium chloride + water + carbon dioxide. The gas syringe measures how much gas is made in 30 seconds. More gas means a faster rate. Change ONE factor at a time and compare two runs.',
      todo: ['Choose the acid, the temperature and the marble, then press Start.', 'Compare dilute and concentrated acid (keep the rest the same).', 'Compare 20 °C with 40 °C, and chips with powder.'],
      nottodo: ['Time 30 seconds yourself – the timer does it (sped up).', 'Read the syringe – the volume is shown.', 'Get it right first time – start again whenever you like.']
    },
    start: 'Goal 1: press Start and watch the syringe.',
    missions: [
      { id: 'conc', short: 'Concentration', t: 'Compare dilute and concentrated acid', how: 'Do one run with dilute acid and one with concentrated acid. Keep the temperature and marble the same.' },
      { id: 'temp', short: 'Temperature', t: 'Compare 20 °C and 40 °C', how: 'Do one run at 20 °C and one at 40 °C. Keep the acid and marble the same.' },
      { id: 'area', short: 'Surface area', t: 'Compare chips and powder', how: 'Do one run with marble chips and one with powder. Keep the acid and temperature the same.' }
    ],
    build(el, api) {
      const { S } = api;
      const svg = S('svg', { viewBox: '0 0 960 600', class: 'xp-svg', role: 'application', 'aria-label': 'Buttons to choose the acid and marble, a temperature slider, a flask of acid connected to a gas syringe, and a timer' });
      el.append(svg); const add = (...n) => (svg.append(...n), n[0]);
      add(S('rect', { x: 0, y: 0, width: 960, height: 600, fill: '#F4F8FD' }), S('rect', { x: 0, y: 528, width: 960, height: 72, fill: '#D8C3A5' }), S('rect', { x: 0, y: 520, width: 960, height: 10, fill: '#B89A74' }));
      const nb = notebook(api, 'Results', ['Acid', 'Temperature', 'Marble', 'Gas in 30 s']);
      const st = { conc: 'dilute', T: 20, area: 'chips', busy: false, runs: [] };
      // controls
      const pair = (y, title, a, b, key) => { add(S('text', { x: 30, y: y - 10, class: 'xp-lbl2' }, title)); const btn = {}; [a, b].forEach((v, i) => btn[v] = sbutton(svg, 30 + i * 130, y, 120, v, () => { if (st.busy) return; st[key] = v; paint(); }, api, { h: 36 })); return btn; };
      const B = { conc: pair(70, 'acid', 'dilute', 'concentrated', 'conc'), area: pair(170, 'marble', 'chips', 'powder', 'area') };
      const tS = slider(svg, 30, 280, 220, 20, 40, 10, 20, v => { if (st.busy) return tS.set(st.T, true); st.T = v; paint(); }, api, { title: 'temperature', label: 'temperature', unit: ' °C' });
      function paint() { for (const k of ['conc', 'area']) Object.entries(B[k]).forEach(([v, b]) => b.querySelector('rect').setAttribute('fill', st[k] === v ? '#FFD84D' : '#fff')); acid.setAttribute('fill', st.conc === 'dilute' ? '#E9F3F8' : '#CFE3F4'); bath.setAttribute('opacity', (st.T - 20) / 25); }
      // apparatus
      const FX = 430;
      const bath = add(S('rect', { x: FX - 90, y: 340, width: 180, height: 170, rx: 10, fill: '#F7B9A8', opacity: 0 }));
      const acid = add(S('path', { d: `M${FX - 52} 470l22 -60h60l22 60z`, fill: '#E9F3F8' }));
      add(S('path', { d: `M${FX - 14} 300v60l-50 110h128l-50 -110v-60`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 3 }), S('rect', { x: FX - 18, y: 290, width: 36, height: 16, fill: '#8C4F2A' }), S('path', { d: `M${FX} 290V200H560`, fill: 'none', stroke: '#2F3B57', 'stroke-width': 4 }), S('text', { x: FX, y: 540, 'text-anchor': 'middle', class: 'xp-sm2' }, 'hydrochloric acid'));
      const chips = add(S('g', { opacity: 0 }));
      const bub = add(S('g'));
      // gas syringe: 0–100 cm³ over 300 px
      const SX = 560;
      add(S('rect', { x: SX, y: 180, width: 320, height: 40, rx: 6, fill: '#fff', 'fill-opacity': .6, stroke: '#2F3B57', 'stroke-width': 3 }));
      for (let v = 0; v <= 100; v += 10) add(S('path', { d: `M${SX + 10 + v * 3} 180v${v % 50 ? 8 : 14}`, stroke: '#2F3B57', 'stroke-width': 1.5 }), ...(v % 20 ? [] : [S('text', { x: SX + 10 + v * 3, y: 172, 'text-anchor': 'middle', class: 'xp-sm2' }, String(v))]));
      add(S('text', { x: SX + 330, y: 172, class: 'xp-sm2' }, 'cm³'), S('text', { x: SX + 160, y: 250, 'text-anchor': 'middle', class: 'xp-sm2' }, 'gas syringe'));
      const plunger = add(S('g', {}, S('rect', { x: -6, y: 184, width: 12, height: 32, fill: '#5B6577' }), S('path', { d: 'M0 200h340', stroke: '#5B6577', 'stroke-width': 4 })));
      const setV = v => plunger.setAttribute('transform', `translate(${SX + 10 + v * 3} 0)`);
      setV(0);
      const timer = add(S('text', { x: 720, y: 330, 'text-anchor': 'middle', style: 'font:700 30px monospace;fill:#2F3B57' }, '0 s'));
      const volT = add(S('text', { x: 720, y: 372, 'text-anchor': 'middle', class: 'xp-lbl2' }, ''));
      sbutton(svg, 640, 420, 170, 'Add marble + start', () => run(), api, { h: 42 });
      const vol30 = () => Math.min(95, Math.round(12 * (st.conc === 'dilute' ? 1 : 2) * Math.pow(2, (st.T - 20) / 10) * (st.area === 'chips' ? 1 : 2.5)));
      async function run() {
        if (st.busy) return; st.busy = true; const V = vol30(), ms = api.demoing ? 2500 : 4000;
        chips.innerHTML = ''; chips.append(...Array.from({ length: st.area === 'chips' ? 5 : 26 }, (_, k) => st.area === 'chips' ? S('path', { d: `M${FX - 30 + k * 13} 462l5 -8l8 2l2 7l-7 4z`, fill: '#EEE9E2', stroke: '#8A8F98' }) : S('circle', { cx: FX - 40 + (k * 31) % 80, cy: 462 - (k % 3) * 2, r: 2, fill: '#EEE9E2', stroke: '#8A8F98' }))); chips.setAttribute('opacity', 1); tone('drip');
        const t0 = performance.now();
        await new Promise(res => { const f = t => { const k = Math.min(1, (t - t0) / ms); const v = V * (1 - Math.pow(1 - k, 1.6)); setV(v); timer.textContent = Math.round(k * 30) + ' s'; volT.textContent = Math.round(v) + ' cm³'; if (Math.random() < V / 300) { const b = S('circle', { cx: FX + api.rnd(-30, 30), cy: 455, r: 3, fill: '#fff', stroke: '#7FB2D9', class: 'xp-bubble-up', style: 'animation-duration:.8s' }); bub.append(b); setTimeout(() => b.remove(), 800); } if (k < 1) requestAnimationFrame(f); else res(); }; requestAnimationFrame(f); });
        tone('clink'); const r = { conc: st.conc, T: st.T, area: st.area, V }; st.runs.push(r);
        nb.row(st.runs.length, [st.conc, st.T + ' °C', st.area, V + ' cm³']); api.say(`${V} cm³ of gas in 30 seconds.`, 'ok');
        const pairWith = (key, other) => st.runs.some(a => st.runs.some(b => a[key] !== b[key] && other.every(o => a[o] === b[o])));
        if (pairWith('conc', ['T', 'area'])) api.done('conc', 'Concentrated acid: more acid particles, more collisions, a faster rate.');
        if (pairWith('T', ['conc', 'area'])) api.done('temp', 'Hotter: particles move faster and collide harder and more often – a faster rate.');
        if (pairWith('area', ['conc', 'T'])) api.done('area', 'Powder has a bigger surface area, so more particles can collide at once – a faster rate.');
        await api.wait(500); setV(0); chips.setAttribute('opacity', 0); timer.textContent = '0 s'; st.busy = false;
      }
      paint();
      const at = (k, v) => k === 'T' ? { from: tS.knobXY(), to: tS.xyOf(v) } : { from: [v === 'dilute' || v === 'chips' ? 90 : 220, k === 'conc' ? 88 : 188] };   // the control that sets k to v
      function hint(mid) {
        const key = { conc: 'conc', temp: 'T', area: 'area' }[mid], other = ['conc', 'T', 'area'].filter(k => k !== key);
        const open = st.runs.filter(a => !st.runs.some(b => a[key] !== b[key] && other.every(o => a[o] === b[o]))), base = open.find(a => other.every(o => st[o] === a[o])) || open[0];
        if (!base) return { from: [725, 441], say: 'Press "Add marble + start".' };
        const off = other.find(o => st[o] !== base[o]);
        if (!off && st[key] !== base[key]) return { from: [725, 441], say: 'Now press "Add marble + start".' };
        if (off) return { ...at(off, base[off]), say: `Keep everything else the same as before: ${base.conc} acid, ${base.T} °C, ${base.area}.` };
        return { ...at(key, key === 'T' ? (base.T === 20 ? 40 : 20) : { dilute: 'concentrated', concentrated: 'dilute', chips: 'powder', powder: 'chips' }[base[key]]), say: `Change only the ${{ conc: 'acid', T: 'temperature', area: 'marble' }[key]}.` };
      }
      async function demo(a) {
        let n = 0; const say = async t => { a.say(t); if (window.__xpMark) window.__xpMark(n); n++; };
        const cue = window.__xpCue || ((i, ms) => api.wait(ms));
        await say('Welcome to the lab. Marble and acid make carbon dioxide gas. The gas syringe measures how much is made in thirty seconds.'); await cue(0, 4500);
        await say('Goal one. Do a run with dilute acid, then one with concentrated acid. Change only one thing at a time.'); await a.hand([725, 441]); await run(); await a.hand([155, 88]); st.conc = 'concentrated'; paint(); await run(); await cue(1, 600);
        await say('Goal two. Compare twenty and forty degrees. Hotter particles move faster and collide more often.'); await a.hand(tS.knobXY(), tS.xyOf(40)); await cue(2, 1200);
        await say('Goal three. Compare marble chips with powder. Powder has a much bigger surface area.'); await a.hand([155, 188]); await cue(3, 2000);
      }
      async function auto() {   // tests only: reach every goal
        await run(); st.conc = 'concentrated'; await run(); tS.set(40); await run(); st.area = 'powder'; await run();
      }
      const report = () => ['Concentrated acid, higher temperature and powdered marble all made the gas faster.', 'Reactions happen when particles collide with enough energy. More, faster, harder collisions mean a faster rate.', 'You changed one factor at a time – a fair test.'];
      return { hint, demo, auto, report };
    }
  });
})();
