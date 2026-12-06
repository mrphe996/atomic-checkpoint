/* Phòng thí nghiệm: CamDay lab equipment (beaker, test tube, Bunsen burner, tripod and gauze, funnel and filter paper,
   conical flask, gas syringe, measuring cylinder, balance, thermometer) and experiments built from it. Each experiment
   changes one variable at a time, so its pictures can be read in order: predict → observe → explain. */
(function () {
  const { family, part, K, T, ANS, anim, num } = CamKho;
  ['beaker', 'test tube and rack', 'Bunsen burner', 'tripod and gauze', 'funnel and filter paper', 'conical flask', 'gas syringe', 'measuring cylinder', 'balance', 'thermometer', 'evaporating dish', 'displacement can'].forEach(n => part('lab-' + n.replace(/ /g, '-'), { title: n }));
  const G = '#EAF6FF';
  const beaker = (x, y, w, h, fill, level, col) => `<path ${K()} fill="${G}" d="M${x} ${y}v${h}q0 6 6 6h${w - 12}q6 0 6-6v-${h}"/><path ${K()} fill="none" d="M${x - 4} ${y}h${w + 8}"/>${level ? `<path fill="${col}" opacity=".85" d="M${x + 2} ${y + h * (1 - level)}h${w - 4}v${h * level - 1}q0 5-5 5h-${w - 14}q-5 0-5-5z"/>` : ''}`;
  const burner = (x, y, on) => `<path ${K()} fill="#9C9C9C" d="M${x - 16} ${y}h32v-6h-32z"/><rect ${K()} fill="#B5B5B5" x="${x - 5}" y="${y - 46}" width="10" height="40"/>${on ? `<g>${anim('scale', '1 1;1 1.12;1 1', .3)}<path fill="#3E7BD6" opacity=".85" d="M${x - 6} ${y - 46}q6-30 6-34q0 4 6 34z"/><path fill="#7FC8F8" d="M${x - 3} ${y - 46}q3-16 3-18q0 2 3 18z"/></g>` : ''}`;
  const tripod = (x, y, h) => `<path ${K('#555', 3)} d="M${x - 30} ${y}l8-${h}M${x + 30} ${y}l-8-${h}M${x} ${y}v-${h}"/><path ${K('#555', 3)} d="M${x - 30} ${y - h}h60"/><path ${K('#9C9C9C', 1)} d="M${x - 28} ${y - h - 2}h56"/>`;
  const bubbles = (x, y, n, w) => `<g>${anim('translate', '0 6;0 -6;0 6', .9)}${[...Array(n)].map((_, i) => `<circle fill="#fff" stroke="#7A8FAF" stroke-width="1" cx="${x + ((i * 37) % w)}" cy="${y - ((i * 23) % 30)}" r="${1.6 + (i % 3)}"/>`).join('')}</g>`;
  const steam = (x, y) => `<g>${anim('translate', '0 0;0 -8;0 0', 1.2)}<path ${K('#B5B5B5', 2.5)} fill="none" d="M${x - 8} ${y}q-4-8 0-14M${x} ${y - 2}q-4-8 0-14M${x + 8} ${y}q-4-8 0-14"/></g>`;

  /* separating mixtures: filtering, evaporating, distilling – each step of the method */
  const MIX = { 'sand and water': ['#C9A66B', '#7FC8F8', 'sand'], 'chalk and water': ['#F4F4F4', '#7FC8F8', 'chalk'], 'salt water': [null, '#BFE3FF', 'salt'], 'copper sulfate solution': [null, '#5FA8E8', 'blue crystals'], 'ink and water': [null, '#5B5BD6', 'ink'] };
  const METH = { filter: ['filtering', 'lọc'], evaporate: ['evaporating', 'cô cạn'], distil: ['distilling', 'chưng cất'] };
  const SEP = []; for (const m of Object.keys(MIX)) for (const meth of Object.keys(METH)) { if (meth === 'filter' && !MIX[m][0]) continue; if (meth !== 'filter' && MIX[m][0]) continue; for (const step of [0, 1, 2, 3]) SEP.push({ m, meth, step }); }
  const STEPW = { filter: ['pour the mixture into the filter funnel', 'the liquid (filtrate) drips through', 'the solid (residue) stays on the filter paper', 'clear filtrate in the beaker, residue on the paper'], evaporate: ['pour the solution into an evaporating dish', 'heat it gently', 'the water evaporates', 'crystals are left'], distil: ['heat the solution in the flask', 'the water boils and the vapour goes into the condenser', 'the vapour cools and condenses', 'pure water collects; the solute stays in the flask'] };
  family({ id: 'l-separate', subject: 'Science', stages: [3, 5, 6, 7, 8], title: { en: 'Separating mixtures', vi: 'Tách hỗn hợp' }, context: { en: 'school laboratory', vi: 'phòng thí nghiệm' }, action: { en: 'put the steps in order, name the method', vi: 'sắp xếp các bước, gọi tên phương pháp' }, topic: 'mixtures solutions filtration evaporation distillation',
    interact: { kind: 'order', prompt: p => `Step ${p.step + 1} of ${METH[p.meth][0]} ${p.m}: what is happening?`, answer: p => STEPW[p.meth][p.step] },
    *space() { yield* SEP; }, key: p => `${p.m.replace(/ /g, '_')}.${p.meth}.${p.step}`, alt: p => `${METH[p.meth][0]} ${p.m}, step ${p.step + 1}`, purpose: p => `${METH[p.meth][0][0].toUpperCase() + METH[p.meth][0].slice(1)} ${p.m} – step ${p.step + 1}: ${STEPW[p.meth][p.step]}.`,
    draw(p) { const [sol, liq] = MIX[p.m]; let s = `<rect width="320" height="240" fill="#F3F6FA"/><path stroke="#C9C1B1" stroke-width="3" d="M0 222h320"/>` + T(160, 18, `${METH[p.meth][0]} · step ${p.step + 1}`, { size: 12, w: 800 });
      if (p.meth === 'filter') { s += `<path ${K('#555', 3)} fill="none" d="M220 222V40M220 70h-60"/>` + beaker(120, 150, 80, 66, 0, p.step === 0 ? 0 : p.step === 1 ? .18 : .4, '#BFE3FF');
        s += `<path ${K()} fill="#fff" d="M126 70h68l-28 44v26h-12v-26z"/><path ${K('#C9C9C9', 1.5)} fill="#fff" d="M132 74h56l-28 38z"/>`;
        if (p.step >= 1) s += `<path fill="${sol}" stroke="#222" stroke-width="1" d="M${p.step === 3 ? 146 : 140} ${p.step === 3 ? 98 : 88}h${p.step === 3 ? 28 : 40}l-${p.step === 3 ? 14 : 20} ${p.step === 3 ? 14 : 24}z"/>`;
        if (p.step === 1 || p.step === 2) s += `<g>${anim('translate', '0 0;0 30;0 0', .7)}<circle fill="${liq}" cx="160" cy="146" r="3"/></g>`;
        if (p.step === 0) s += `<g transform="rotate(-40 70 80)">${beaker(40, 60, 56, 50, 0, .7, sol)}</g><path ${K('#C9A66B', 4)} stroke-dasharray="4 4" d="M96 70l40 6"/>`; }
      else if (p.meth === 'evaporate') { s += burner(160, 222, p.step >= 1) + tripod(160, 222, 80); s += `<path ${K()} fill="#fff" d="M120 138q40 30 80 0z"/>`;
        if (p.step < 3) s += `<path fill="${liq}" d="M${126 + p.step * 6} 141q${34 - p.step * 6} ${18 - p.step * 5} ${68 - p.step * 12} 0z"/>`; else s += [...Array(9)].map((_, i) => `<rect fill="${p.m.startsWith('copper') ? '#2F6FD0' : '#fff'}" stroke="#555" stroke-width="1" x="${134 + i * 6}" y="${144 - (i % 3) * 3}" width="5" height="5" transform="rotate(${i * 20} ${136 + i * 6} ${146})"/>`).join('');
        if (p.step === 2) s += steam(160, 130); if (p.step === 0) s += `<g transform="rotate(-40 80 70)">${beaker(56, 50, 50, 46, 0, .7, liq)}</g>`; }
      else { s += burner(70, 222, p.step >= 1) + tripod(70, 222, 70) + `<path ${K()} fill="${G}" d="M58 152v-36h24v36l20 30q4 10-6 10H44q-10 0-6-10z"/><path fill="${liq}" opacity=".85" d="M${44 + p.step * 2} ${178 - (3 - p.step) * 0}l${-4 + p.step} ${10}h${56 - p.step * 4}l-4-10z"/>`;
        s += `<path ${K('#555', 3)} fill="none" d="M70 112l120 50"/><path ${K()} fill="#BFE3FF" opacity=".6" d="M104 116l96 40-6 14-96-40z"/>` + beaker(210, 170, 60, 46, 0, p.step === 3 ? .45 : p.step === 2 ? .12 : 0, '#DDF1FF');
        if (p.step >= 1) s += `<g>${anim('translate', '0 0;40 16;0 0', 1.2)}<circle fill="#fff" stroke="#9C9C9C" cx="110" cy="122" r="4"/></g>`; if (p.step >= 2) s += `<g>${anim('translate', '0 0;0 20;0 0', .8)}<circle fill="#7FC8F8" cx="200" cy="166" r="3"/></g>`; }
      return s + ANS(T(160, 236, STEPW[p.meth][p.step], { size: 10, fill: '#E5484D', w: 800 })); } });

  /* indicators: what colour does each substance turn universal indicator / litmus? */
  const SUB = [['battery acid', 0], ['lemon juice', 2], ['vinegar', 3], ['cola', 3], ['orange juice', 4], ['black coffee', 5], ['milk', 6], ['pure water', 7], ['blood', 7], ['sea water', 8], ['baking soda solution', 9], ['toothpaste', 9], ['soap solution', 10], ['ammonia cleaner', 11], ['bleach', 13], ['oven cleaner', 14]];
  const UI = ['#E5242B', '#EE4A2D', '#F06B2D', '#F5932F', '#F9B932', '#F5DE2F', '#C7DB32', '#4FB848', '#2B9E5E', '#2196A6', '#2F6FB6', '#3B4CA8', '#5B3B9E', '#6E2F8E', '#5A2475'];
  family({ id: 'l-indicator', subject: 'Science', stages: [7, 8, 9], title: { en: 'Indicators and pH', vi: 'Chất chỉ thị và pH' }, context: { en: 'testing household substances', vi: 'thử chất trong nhà' }, action: { en: 'read the colour, give the pH', vi: 'đọc màu, cho biết pH' }, topic: 'acids alkalis pH indicators',
    interact: { kind: 'input', prompt: p => p.ind === 'universal' ? `What is the pH of ${p.s}?` : `Is ${p.s} acidic, neutral or alkaline?`, answer: p => p.ind === 'universal' ? SUB.find(x => x[0] === p.s)[1] : ph2w(SUB.find(x => x[0] === p.s)[1]) },
    *space() { for (const [s] of SUB) for (const ind of ['universal', 'red litmus', 'blue litmus']) yield { s, ind }; },
    key: p => `${p.s.replace(/ /g, '_')}.${p.ind.replace(/ /g, '_')}`, alt: p => `${p.ind} indicator in ${p.s}`, purpose: p => { const ph = SUB.find(x => x[0] === p.s)[1]; return `${p.s}: pH ${ph} (${ph2w(ph)}); ${p.ind} turns ${indCol(p.ind, ph)[1]}.`; },
    draw(p) { const ph = SUB.find(x => x[0] === p.s)[1], [c, w] = indCol(p.ind, ph); let s = `<rect width="320" height="240" fill="#F3F6FA"/>`;
      s += `<path ${K()} fill="${G}" d="M90 40v120q0 22 22 22t22-22V40"/><path fill="${c}" opacity=".9" d="M92 90v70q0 20 20 20t20-20V90z"/>` + T(112, 206, p.s, { size: 11, w: 800 });
      if (p.ind !== 'universal') s += `<rect ${K()} fill="${p.ind === 'red litmus' ? '#E5484D' : '#3E7BD6'}" x="190" y="40" width="22" height="70"/><rect fill="${c}" x="191" y="80" width="20" height="29"/>` + T(201, 128, p.ind, { size: 10 });
      s += `<g transform="translate(160 150)">${UI.map((u, i) => `<rect fill="${u}" x="${i * 10}" y="0" width="10" height="14"/>`).join('')}${[0, 7, 14].map(v => T(v * 10 + 5, 28, v, { size: 9 })).join('')}</g>`;
      return s + ANS(T(220, 210, `pH ${ph} · ${ph2w(ph)}`, { size: 12, fill: '#E5484D', w: 800 }) + `<path ${K('#E5484D', 3)} d="M${160 + ph * 10 + 5} 140v8"/>`); } });
  function ph2w(ph) { return ph < 7 ? 'acidic' : ph > 7 ? 'alkaline' : 'neutral'; }
  function indCol(ind, ph) { if (ind === 'universal') return [UI[ph], 'colour ' + ph]; if (ind === 'red litmus') return ph > 7 ? ['#3E7BD6', 'blue'] : ['#E5484D', 'stays red']; return ph < 7 ? ['#E5484D', 'red'] : ['#3E7BD6', 'stays blue']; }

  /* rate of reaction: marble chips in acid, gas collected in a syringe; size, concentration, temperature, time */
  const rate = p => ({ lumps: 1, small: 2, powder: 4 })[p.size] * ({ 0.5: .5, 1: 1, 2: 2 })[p.conc] * ({ 20: 1, 40: 2, 60: 4 })[p.temp];
  const vol = p => Math.round(100 * (1 - Math.exp(-rate(p) * p.t / 160)));
  family({ id: 'l-rate', subject: 'Science', stages: [9], title: { en: 'Rate of reaction: marble chips and acid', vi: 'Tốc độ phản ứng: đá vôi và axit' }, context: { en: 'collecting gas', vi: 'thu khí' }, action: { en: 'read the gas syringe, compare conditions', vi: 'đọc xi lanh khí, so sánh điều kiện' }, topic: 'rate of reaction surface area concentration temperature',
    interact: { kind: 'input', unit: 'cm³', prompt: p => `How much gas has been collected after ${p.t} s? (cm³)`, answer: vol },
    *space() { for (const size of ['lumps', 'small', 'powder']) for (const conc of [0.5, 1, 2]) for (const temp of [20, 40, 60]) for (let t = 0; t <= 120; t += 10) yield { size, conc, temp, t }; },
    key: p => `${p.size}.${p.conc}.${p.temp}.${p.t}`, alt: p => 'Marble chips reacting with acid; gas in a syringe', purpose: p => `${p.size} marble, ${p.conc} mol/dm³ acid at ${p.temp} °C: ${vol(p)} cm³ of carbon dioxide after ${p.t} s.`,
    draw(p) { const v = vol(p); let s = `<rect width="320" height="240" fill="#F3F6FA"/><path stroke="#C9C1B1" stroke-width="3" d="M0 222h320"/>`;
      s += `<path ${K()} fill="${G}" d="M50 110V80h24v30l30 60q6 16-10 16H30q-16 0-10-16z"/><path fill="#DDEFE0" d="M26 176l12-30h48l12 30q4 10-6 10H32q-10 0-6-10z"/>`;
      s += p.size === 'powder' ? `<path fill="#E8E2D8" d="M36 182h52v4H36z"/>` : [...Array(p.size === 'lumps' ? 4 : 9)].map((_, i) => `<rect fill="#E8E2D8" stroke="#888" stroke-width="1" x="${36 + (i * 13) % 50}" y="${176 - (i % 2) * 6}" width="${p.size === 'lumps' ? 12 : 6}" height="${p.size === 'lumps' ? 9 : 5}"/>`).join('');
      if (p.t > 0 && v < 99) s += bubbles(36, 176, Math.min(30, Math.round(rate(p) * 4)), 50);
      s += `<path ${K('#555', 3)} fill="none" d="M62 80V62h60"/><rect ${K()} fill="${G}" x="122" y="52" width="150" height="20" rx="3"/><rect fill="#fff" stroke="#222" stroke-width="2" x="${124 + v * 1.4}" y="48" width="6" height="28"/><path ${K()} d="M${130 + v * 1.4} 62h${150 - v * 1.4 + 10}"/>`;
      for (let k = 0; k <= 100; k += 10) s += `<path ${K('#222', k % 50 ? 1 : 1.6)} d="M${124 + k * 1.4} 72v${k % 50 ? 4 : 8}"/>` + (k % 20 ? '' : T(124 + k * 1.4, 92, k, { size: 8 }));
      s += T(278, 92, 'cm³', { size: 8, a: 'start' }) + `<rect ${K()} fill="#fff" x="190" y="130" width="110" height="64" rx="6"/>` + T(245, 150, `${p.size} chips`, { size: 10 }) + T(245, 166, `acid ${p.conc} mol/dm³`, { size: 10 }) + T(245, 182, `${p.temp} °C`, { size: 10 }) + T(80, 36, `t = ${p.t} s`, { size: 12, w: 800 });
      return s + ANS(T(200, 112, `${v} cm³`, { size: 13, fill: '#E5484D', w: 800 })); } });

  /* density: mass on a balance, volume by displacement */
  family({ id: 'l-density', subject: 'Science', stages: [8, 9], title: { en: 'Density: mass and volume by displacement', vi: 'Khối lượng riêng: khối lượng và thể tích bằng nước dâng' }, context: { en: 'measuring an irregular object', vi: 'đo vật không đều' }, action: { en: 'read both instruments, divide', vi: 'đọc hai dụng cụ, chia' }, topic: 'density mass volume displacement',
    interact: { kind: 'input', unit: 'g/cm³', prompt: () => 'Work out the density of the stone. (g/cm³)', answer: p => Math.round(p.m / p.v * 100) / 100 },
    *space() { for (let m = 20; m <= 200; m += 10) for (let v = 5; v <= 50; v += 5) if (m / v >= 1 && m / v <= 11.5) yield { m, v }; },
    key: p => `${p.m}.${p.v}`, alt: () => 'A stone on a balance and in a measuring cylinder', purpose: p => `Mass ${p.m} g, water rises from 50 to ${50 + p.v} cm³: density ${num(Math.round(p.m / p.v * 100) / 100)} g/cm³.`,
    draw(p) { let s = `<rect width="320" height="240" fill="#F3F6FA"/><path stroke="#C9C1B1" stroke-width="3" d="M0 222h320"/>`;
      s += `<rect ${K()} fill="#E7ECF5" x="20" y="176" width="110" height="46" rx="6"/><rect ${K()} fill="#2F3B57" x="46" y="190" width="58" height="22" rx="3"/>` + T(75, 206, `${p.m} g`, { size: 12, w: 800, fill: '#9BE89B' }) + `<rect ${K()} fill="#C9C9C9" x="34" y="168" width="82" height="8"/><path ${K()} fill="#8A8A8A" d="M60 168q-4-18 14-20t18 8q6 12-6 12z"/>`;
      const x = 200, y0 = 214, y1 = 34, Y = v => y0 - (y0 - y1) * v / 100, lv = 50 + p.v;
      s += `<path ${K()} fill="${G}" d="M${x} ${y1 - 8}V${y0}q0 6 6 6h36q6 0 6-6V${y1 - 8}"/><path fill="#7FC8F8" opacity=".8" d="M${x + 2} ${Y(lv)}h44V${y0}q0 4-4 4h-36q-4 0-4-4z"/><path fill="#8A8A8A" stroke="#222" stroke-width="2" d="M${x + 12} ${y0 - 4}q0-${6 + p.v / 2} 12-${8 + p.v / 2}t12 ${8 + p.v / 2}z"/>`;
      for (let k = 0; k <= 100; k += 5) s += `<path ${K('#222', k % 10 ? .8 : 1.4)} d="M${x + 48} ${Y(k).toFixed(1)}h-${k % 10 ? 6 : 12}"/>` + (k % 10 ? '' : T(x + 54, Y(k) + 3, k, { size: 8, a: 'start' }));
      s += `<path ${K('#3E7BD6', 1.5)} stroke-dasharray="3 3" d="M${x - 20} ${Y(50)}h20"/>` + T(x - 24, Y(50) + 3, 'before: 50', { size: 8, a: 'end', fill: '#3E7BD6' }) + T(x + 54, y1 - 14, 'cm³', { size: 8, a: 'start' });
      return s + ANS(T(160, 18, `V = ${lv} − 50 = ${p.v} cm³ · ρ = ${p.m} ÷ ${p.v} = ${num(Math.round(p.m / p.v * 100) / 100)} g/cm³`, { size: 11, fill: '#E5484D', w: 800 })); } });

  /* dissolving: temperature, stirring and grain size change how fast sugar dissolves */
  const dt = p => Math.round(240 / (({ 10: 1, 30: 1.8, 50: 3, 70: 4.5 })[p.temp] * (p.stir ? 2 : 1) * ({ cubes: 1, granulated: 2.5, icing: 5 })[p.grain]));
  family({ id: 'l-dissolve', subject: 'Science', stages: [5, 6, 7, 8], title: { en: 'How fast does sugar dissolve?', vi: 'Đường tan nhanh hay chậm?' }, context: { en: 'a fair test', vi: 'thí nghiệm công bằng' }, action: { en: 'compare, keep other variables the same', vi: 'so sánh, giữ các biến khác như nhau' }, topic: 'dissolving solutions fair test variables',
    interact: { kind: 'input', unit: 's', prompt: () => 'How long does the sugar take to dissolve? (s)', answer: dt },
    *space() { for (const temp of [10, 30, 50, 70]) for (const stir of [0, 1]) for (const grain of ['cubes', 'granulated', 'icing']) for (const stage of [0, 1, 2]) yield { temp, stir, grain, stage }; },
    key: p => `${p.temp}.${p.stir}.${p.grain}.${p.stage}`, alt: () => 'Sugar in a beaker of water', purpose: p => `${p.grain} sugar in water at ${p.temp} °C, ${p.stir ? 'stirred' : 'not stirred'}: dissolves in about ${dt(p)} s (${['start', 'half way', 'all dissolved'][p.stage]}).`,
    draw(p) { let s = `<rect width="320" height="240" fill="#F3F6FA"/><path stroke="#C9C1B1" stroke-width="3" d="M0 222h320"/>` + beaker(100, 80, 110, 136, 0, .8, p.temp >= 50 ? '#C7E6FF' : '#DDF1FF');
      const left = [1, .45, 0][p.stage], n = p.grain === 'cubes' ? 3 : p.grain === 'granulated' ? 30 : 60;
      s += [...Array(Math.round(n * left))].map((_, i) => p.grain === 'cubes' ? `<rect fill="#fff" stroke="#888" x="${120 + i * 22}" y="${196 - (1 - left) * 0}" width="${16 * Math.max(.5, left)}" height="${16 * Math.max(.5, left)}"/>` : `<circle fill="#fff" stroke="#AAA" stroke-width=".6" cx="${110 + (i * 37) % 90}" cy="${210 - (i * 7) % 10}" r="${p.grain === 'icing' ? 1.2 : 2}"/>`).join('');
      if (p.stir) s += `<g>${anim('rotate', '-12 155 60;12 155 60;-12 155 60', .6)}<path ${K('#8A8A8A', 5)} d="M155 40v150"/></g>`;
      s += `<path ${K()} fill="#fff" d="M232 60h10v120q6 4 6 12a11 11 0 0 1-22 0q0-8 6-12z"/><rect fill="#E5484D" x="234" y="${180 - p.temp * 1.4}" width="6" height="${p.temp * 1.4 + 6}"/>` + T(260, 70, `${p.temp} °C`, { size: 11, w: 800, a: 'start' });
      s += T(160, 30, `${p.grain} sugar · ${p.stir ? 'stirred' : 'not stirred'} · ${['start', 'half way', 'dissolved'][p.stage]}`, { size: 11, w: 700 });
      return s + ANS(T(160, 236, `about ${dt(p)} s to dissolve`, { size: 11, fill: '#E5484D', w: 800 })); } });
})();
