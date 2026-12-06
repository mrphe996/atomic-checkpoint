/* Sơ đồ và mô hình 2D (more): light rays at a mirror and into glass or water, shadows from a torch, a spring stretched by
   masses, the particle model of solids, liquids and gases, and nets of a cube. Each picture is worked out from its numbers. */
(function () {
  const { family, part, K, T, ANS, anim, num } = CamKho;
  part('ray', { title: 'Light ray, mirror, glass block' }); part('torch', { title: 'Torch, object, screen' }); part('spring', { title: 'Spring and masses' }); part('particles', { title: 'Particle model' }); part('cubenet', { title: 'Net of a cube' });
  const rad = d => d * Math.PI / 180;

  /* reflection and refraction: the angle of incidence, and the material the light goes into */
  const N = { mirror: null, water: 1.33, glass: 1.5 };
  family({ id: 'd-ray', subject: 'Science', stages: [3, 8], title: { en: 'Reflection and refraction of light', vi: 'Phản xạ và khúc xạ ánh sáng' }, context: { en: 'light rays', vi: 'tia sáng' }, action: { en: 'measure angles from the normal', vi: 'đo góc so với pháp tuyến' }, topic: 'light reflection refraction angles',
    interact: { kind: 'input', unit: '°', prompt: p => p.into === 'mirror' ? 'What is the angle of reflection?' : `What is the angle of refraction in ${p.into}?`, answer: p => p.into === 'mirror' ? p.i : Math.round(Math.asin(Math.sin(rad(p.i)) / N[p.into]) * 180 / Math.PI) },
    *space() { for (const into of Object.keys(N)) for (let i = 5; i <= 80; i += 5) for (const side of ['left', 'right']) yield { into, i, side }; },
    key: p => `${p.into}.${p.i}.${p.side}`, alt: p => `A ray hitting ${p.into === 'mirror' ? 'a mirror' : p.into}`, purpose: p => { const r = p.into === 'mirror' ? p.i : Math.round(Math.asin(Math.sin(rad(p.i)) / N[p.into]) * 180 / Math.PI); return p.into === 'mirror' ? `Angle of incidence ${p.i}° = angle of reflection ${r}°, measured from the normal.` : `Light from air into ${p.into} at ${p.i}°: it bends towards the normal, refracted at about ${r}°.`; },
    draw(p) { const cx = 160, cy = 130, L = 110, sg = p.side === 'left' ? -1 : 1, r = p.into === 'mirror' ? p.i : Math.asin(Math.sin(rad(p.i)) / N[p.into]) * 180 / Math.PI;
      const inc = [cx + sg * L * Math.sin(rad(p.i)), cy - L * Math.cos(rad(p.i))]; let s = '';
      if (p.into === 'mirror') s += `<rect fill="#BFE3FF" x="20" y="${cy}" width="280" height="10"/><path ${K('#222', 3)} d="M20 ${cy}H300"/>${[...Array(14)].map((_, i) => `<path ${K('#555', 1.5)} d="M${28 + i * 20} ${cy + 10}l-8 8"/>`).join('')}`;
      else s += `<rect fill="${p.into === 'water' ? '#9FD3F5' : '#DDEEF7'}" opacity=".8" x="20" y="${cy}" width="280" height="100"/><path ${K('#222', 2)} d="M20 ${cy}H300"/>` + T(290, cy + 92, p.into, { size: 11, a: 'end', w: 700 }) + T(290, cy - 8, 'air', { size: 11, a: 'end', w: 700 });
      s += `<path ${K('#222', 1.5)} stroke-dasharray="5 4" d="M${cx} ${cy - 110}V${cy + (p.into === 'mirror' ? 0 : 100)}"/>` + T(cx + 4, cy - 112, 'normal', { size: 9, a: 'start' });
      const out = p.into === 'mirror' ? [cx - sg * L * Math.sin(rad(r)), cy - L * Math.cos(rad(r))] : [cx - sg * 100 * Math.tan(rad(r)), cy + 100];
      s += `<path ${K('#E5A800', 3.5)} fill="none" d="M${inc[0].toFixed(1)} ${inc[1].toFixed(1)}L${cx} ${cy}L${out[0].toFixed(1)} ${out[1].toFixed(1)}"/><path ${K('#E5A800', 3)} fill="none" d="M${((inc[0] + cx) / 2 - 6 * sg).toFixed(1)} ${((inc[1] + cy) / 2 - 6).toFixed(1)}l${6 * sg} 6 ${-8 * sg} 2"/>`;
      s += `<path ${K('#3E7BD6', 2)} fill="none" d="M${cx} ${cy - 34}A34 34 0 0 ${sg > 0 ? 1 : 0} ${(cx + sg * 34 * Math.sin(rad(p.i))).toFixed(1)} ${(cy - 34 * Math.cos(rad(p.i))).toFixed(1)}"/>` + T(cx + sg * 22, cy - 42, `${p.i}°`, { size: 11, w: 800, fill: '#3E7BD6' });
      return s + ANS(T(cx - sg * 40, p.into === 'mirror' ? cy - 50 : cy + 60, `${Math.round(r)}°`, { size: 13, fill: '#E5484D', w: 800 })); } });

  /* shadows: the torch nearer the object makes a bigger shadow on the screen */
  family({ id: 'd-shadow', subject: 'Science', stages: [2, 3, 6], title: { en: 'Shadows: torch, object and screen', vi: 'Bóng: đèn pin, vật và màn' }, context: { en: 'light and shadows', vi: 'ánh sáng và bóng' }, action: { en: 'predict the size of the shadow', vi: 'dự đoán kích thước bóng' }, topic: 'light shadows opaque',
    interact: { kind: 'input', unit: 'cm', prompt: () => 'How tall is the shadow? (cm)', answer: p => Math.round(p.h * 200 / p.d) },
    *space() { for (const obj of ['tree', 'person', 'cup', 'rabbit']) for (let d = 40; d <= 160; d += 10) for (const h of [10, 15, 20, 25]) if (h * 200 / d <= 90) yield { obj, d, h }; },
    key: p => `${p.obj}.${p.d}.${p.h}`, alt: () => 'A torch, an object and its shadow on a screen', purpose: p => `A ${p.h} cm ${p.obj} ${p.d} cm from the torch (screen 200 cm away): shadow ${Math.round(p.h * 200 / p.d)} cm tall.`,
    draw(p) { const X = d => 20 + d * 1.35, gy = 200, sh = p.h * 200 / p.d, z = 1.6, ox = X(p.d);
      let s = `<rect width="320" height="240" fill="#2B2F45"/><path fill="#F7F0C6" opacity=".25" d="M${X(0) + 20} ${gy - 30}L${X(200)} ${gy - sh * z - 4}V${gy}z"/><rect ${K('#222', 2)} fill="#E8E2D8" x="${X(200)}" y="40" width="10" height="${gy - 40}"/>`;
      s += `<rect ${K()} fill="#FFD84D" x="${X(0)}" y="${gy - 38}" width="26" height="16" rx="3"/><path ${K()} fill="#FFE46B" d="M${X(0) + 26} ${gy - 42}v24l8 4v-32z"/>`;
      s += `<path fill="#111" d="M${X(200) - 1} ${gy - sh * z}h4v${sh * z}h-4z"/>`;
      s += `<rect fill="${p.obj === 'tree' ? '#2E7D3A' : p.obj === 'cup' ? '#F28C28' : p.obj === 'rabbit' ? '#F4F4F4' : '#3E7BD6'}" stroke="#222" stroke-width="2" x="${ox - 6}" y="${gy - p.h * z}" width="12" height="${p.h * z}" rx="${p.obj === 'cup' ? 2 : 6}"/>`;
      s += `<path ${K('#9C9C9C', 2)} d="M10 ${gy}H310"/>` + [0, 50, 100, 150, 200].map(d => `<path ${K('#9C9C9C', 1)} d="M${X(d)} ${gy}v6"/>` + T(X(d), gy + 18, d + ' cm', { size: 8, fill: '#ddd' })).join('') + T(ox, gy - p.h * z - 8, `${p.h} cm`, { size: 9, fill: '#fff' }) + T(160, 22, `${p.obj} ${p.d} cm from the torch`, { size: 11, fill: '#fff', w: 700 });
      return s + ANS(T(X(200) - 10, gy - sh * z - 8, `${Math.round(sh)} cm`, { size: 12, fill: '#FF8A8A', w: 800, a: 'end' })); } });

  /* springs: extension proportional to load until the limit */
  family({ id: 'd-spring', subject: 'Science', stages: [5, 7, 9], title: { en: 'Stretching a spring', vi: 'Kéo dãn lò xo' }, context: { en: 'forces and materials', vi: 'lực và vật liệu' }, action: { en: 'read the ruler, find the extension', vi: 'đọc thước, tìm độ dãn' }, topic: 'forces springs extension',
    interact: { kind: 'input', unit: 'cm', prompt: () => 'What is the extension of the spring? (cm)', answer: p => p.n * p.k },
    *space() { for (const k of [1, 1.5, 2, 2.5, 3]) for (let n = 0; n <= 6; n++) for (const m of [50, 100]) yield { k, n, m }; },
    key: p => `${p.k}.${p.n}.${p.m}`, alt: () => 'A spring with masses next to a ruler', purpose: p => `${p.n} × ${p.m} g masses (${num(p.n * p.m / 100)} N): extension ${num(p.n * p.k)} cm (${num(p.k)} cm per mass).`,
    draw(p) { const L0 = 40, z = 8, len = L0 + p.n * p.k * z, x = 140, y0 = 30; let s = `<rect width="320" height="240" fill="#F3F6FA"/><path ${K('#555', 4)} d="M100 ${y0}H200"/>`;
      s += `<path ${K('#555', 2.5)} fill="none" d="M${x} ${y0}${[...Array(12)].map((_, i) => `L${x + (i % 2 ? 8 : -8)} ${(y0 + (i + 1) * len / 12).toFixed(1)}`).join('')}L${x} ${y0 + len}"/>`;
      for (let i = 0; i < p.n; i++) s += `<rect ${K()} fill="#9C9C9C" x="${x - 12}" y="${y0 + len + i * 14}" width="24" height="12" rx="2"/>`;
      if (!p.n) s += `<path ${K('#555', 2)} d="M${x - 6} ${y0 + len}h12"/>`;
      s += `<rect ${K()} fill="#FFE48A" x="200" y="${y0}" width="40" height="190"/>` + [...Array(21)].map((_, i) => `<path ${K('#222', i % 5 ? .8 : 1.5)} d="M200 ${y0 + i * z}h${i % 5 ? 6 : 12}"/>` + (i % 5 ? '' : T(222, y0 + i * z + 3, i, { size: 8 }))).join('') + T(236, y0 - 6, 'cm', { size: 8 });
      s += `<path ${K('#3E7BD6', 1.5)} stroke-dasharray="4 3" d="M${x + 10} ${y0 + L0}H200"/><path ${K('#E5484D', 1.5)} stroke-dasharray="4 3" d="M${x + 10} ${y0 + len}H200"/>` + T(60, 120, `${p.n} × ${p.m} g`, { size: 12, w: 800 });
      return s + ANS(T(280, y0 + (L0 + len) / 2, `${num(p.n * p.k)} cm`, { size: 12, fill: '#E5484D', w: 800 })); } });

  /* particle model: solid, liquid, gas and the changes between them, for different particle colours / mixtures */
  const ST = { solid: ['solid', 'chất rắn'], liquid: ['liquid', 'chất lỏng'], gas: ['gas', 'chất khí'] };
  const CH = { none: null, melting: ['solid', 'liquid'], freezing: ['liquid', 'solid'], boiling: ['liquid', 'gas'], condensing: ['gas', 'liquid'], subliming: ['solid', 'gas'] };
  family({ id: 'd-particles', subject: 'Science', stages: [5, 7, 8], title: { en: 'Particle model of matter', vi: 'Mô hình hạt của vật chất' }, context: { en: 'states of matter', vi: 'trạng thái của chất' }, action: { en: 'name the state or the change', vi: 'gọi tên trạng thái hoặc sự chuyển thể' }, topic: 'states of matter particles melting boiling',
    interact: { kind: 'choice', prompt: p => p.ch === 'none' ? 'Which state of matter is this?' : 'Which change of state is shown?', answer: p => p.ch === 'none' ? p.st : p.ch, options: ['solid', 'liquid', 'gas', 'melting', 'freezing', 'boiling', 'condensing', 'subliming'] },
    *space() { for (const mix of ['pure', 'mixture']) for (const ch of Object.keys(CH)) for (const st of (ch === 'none' ? Object.keys(ST) : ['-'])) for (const col of ['blue', 'red', 'green']) yield { mix, ch, st, col }; },
    key: p => `${p.mix}.${p.ch}.${p.st}.${p.col}`, alt: () => 'Particles in boxes', purpose: p => p.ch === 'none' ? `Particles of a ${p.mix === 'mixture' ? 'mixture' : 'pure substance'} as a ${p.st}.` : `${p.ch[0].toUpperCase() + p.ch.slice(1)}: ${CH[p.ch][0]} → ${CH[p.ch][1]} (${p.mix === 'mixture' ? 'mixture' : 'pure substance'}).`,
    draw(p) { const c = { blue: '#3E7BD6', red: '#E5484D', green: '#2EAD6B' }[p.col], c2 = '#F28C28';
      const box = (st, x) => { let s = `<rect ${K()} fill="#fff" x="${x}" y="50" width="120" height="120" rx="4"/>`; const pts = [];
        if (st === 'solid') for (let r = 0; r < 5; r++) for (let k = 0; k < 5; k++) pts.push([x + 16 + k * 22, 66 + r * 22]);
        else if (st === 'liquid') for (let i = 0; i < 22; i++) pts.push([x + 14 + (i * 23) % 94 + (i % 3) * 3, 168 - 12 - Math.floor(i / 5) * 20 - (i % 2) * 4]);
        else [[18, 20], [70, 12], [100, 40], [40, 52], [88, 80], [20, 92], [60, 104], [104, 106], [56, 62]].forEach(([a, b]) => pts.push([x + a, 50 + b]));
        pts.forEach(([a, b], i) => { s += `<circle stroke="#222" stroke-width="1.5" fill="${p.mix === 'mixture' && i % 3 === 0 ? c2 : c}" cx="${a}" cy="${b}" r="${st === 'solid' ? 9 : 8.5}"/>`; });
        if (st === 'gas') s += pts.slice(0, 5).map(([a, b], i) => `<path ${K('#9C9C9C', 1.5)} d="M${a + 10} ${b}l${12 - i * 4} ${i * 3 - 6}"/>`).join('');
        return s + `<g>${anim('translate', st === 'solid' ? '0 0;1 0;0 0' : st === 'liquid' ? '0 0;3 1;0 0' : '0 0;6 -4;0 0', st === 'gas' ? .5 : .3)}</g>`; };
      if (p.ch === 'none') return box(p.st, 100) + ANS(T(160, 200, ST[p.st][0], { size: 14, fill: '#E5484D', w: 800 }));
      const [a, b] = CH[p.ch]; return box(a, 20) + box(b, 180) + `<path ${K('#222', 3)} fill="none" d="M146 110h28M166 102l8 8-8 8"/>` + T(160, 96, p.ch === 'condensing' || p.ch === 'freezing' ? 'cooling' : 'heating', { size: 9 }) + ANS(T(160, 200, p.ch, { size: 14, fill: '#E5484D', w: 800 })); } });

  /* nets of a cube: the 11 nets and shapes of six squares that do not fold into a cube */
  const NETS = ['0,1;1,0;1,1;1,2;1,3;2,1', '0,0;1,0;1,1;1,2;1,3;2,1', '0,0;1,0;1,1;1,2;1,3;2,2', '0,0;1,0;1,1;1,2;1,3;2,3', '0,1;1,0;1,1;1,2;1,3;2,2', '0,0;1,0;1,1;2,1;2,2;2,3', '0,0;0,1;1,1;1,2;1,3;2,3'.replace('2,3', '2,2'), '0,0;1,0;1,1;1,2;2,2;2,3', '0,0;0,1;1,1;1,2;2,2;2,3', '0,0;0,1;0,2;1,2;1,3;1,4', '0,1;1,0;1,1;1,2;2,2;2,3'];
  const NOT = ['0,0;0,1;0,2;0,3;1,0;1,1', '0,0;1,0;2,0;3,0;0,1;3,1', '0,0;0,1;1,1;1,2;1,3;1,4', '0,1;1,0;1,1;1,2;1,3;2,0', '0,0;1,0;2,0;2,1;2,2;2,3', '0,0;0,1;0,2;0,3;0,4;1,2', '0,0;1,0;1,1;2,1;3,1;3,2'];
  family({ id: 'm-cubenet', subject: 'Maths', stages: [4, 5, 6], title: { en: 'Nets of a cube', vi: 'Hình khai triển của hình lập phương' }, context: { en: '3D shapes', vi: 'hình khối' }, action: { en: 'decide if it folds into a cube', vi: 'xét có gấp thành hình lập phương không' }, topic: '3D shapes nets cube',
    interact: { kind: 'choice', prompt: () => 'Does this net fold into a cube?', answer: p => p.ok ? 'yes' : 'no', options: ['yes', 'no'] },
    *space() { for (const ok of [1, 0]) for (let i = 0; i < (ok ? NETS : NOT).length; i++) for (let rot = 0; rot < 4; rot++) for (const flip of [0, 1]) yield { ok, i, rot, flip }; },
    key: p => `${p.ok ? 'net' : 'not'}${p.i}.${p.rot}.${p.flip}`, alt: () => 'Six squares joined edge to edge', purpose: p => p.ok ? `Net ${p.i + 1} of the 11 nets of a cube (turned ${p.rot * 90}°${p.flip ? ', flipped' : ''}): it folds into a cube.` : `Six squares that do not fold into a cube (faces overlap).`,
    draw(p) { let cs = (p.ok ? NETS : NOT)[p.i].split(';').map(x => x.split(',').map(Number));
      for (let r = 0; r < p.rot; r++) cs = cs.map(([a, b]) => [b, -a]); if (p.flip) cs = cs.map(([a, b]) => [-a, b]);
      const mx = Math.min(...cs.map(c => c[0])), my = Math.min(...cs.map(c => c[1])); cs = cs.map(([a, b]) => [a - mx, b - my]);
      const w = Math.max(...cs.map(c => c[0])) + 1, h = Math.max(...cs.map(c => c[1])) + 1, z = Math.min(200 / h, 260 / w, 40), x0 = 160 - w * z / 2, y0 = 120 - h * z / 2;
      return cs.map(([a, b], i) => `<rect ${K()} fill="${['#7FC8F8', '#FFD84D', '#9BD36B', '#F49AC1', '#F6B26B', '#D3A6EC'][i]}" x="${x0 + a * z}" y="${y0 + b * z}" width="${z}" height="${z}"/>`).join('') + ANS(T(300, 232, p.ok ? 'folds into a cube' : 'does not fold', { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });
})();
