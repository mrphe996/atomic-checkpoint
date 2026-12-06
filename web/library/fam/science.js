/* Science families: each parameter changes what happens or what the learner must observe or measure. */
(function () {
  const { family, part, ANS, K, T, num } = CamKho;
  part('cell', { title: 'Cell / battery' }); part('bulb', { title: 'Bulb (lit, unlit, broken)' }); part('buzzer', { title: 'Buzzer' }); part('motor', { title: 'Motor' }); part('switch', { title: 'Switch (open, closed)' });
  part('wave', { title: 'Wave (amplitude, wavelength)' }); part('forcemeter', { title: 'Force meter' }); part('dtgraph', { title: 'Distance–time graph' }); part('organism', { title: 'Organism card (producer, consumer)' });

  /* ---- circuits: cells, parts in series or parallel, switch, a broken bulb ---- */
  const COMP = ['bulb', 'buzzer', 'motor'];
  const comp = (kind, x, y, on, broken) => { if (kind === 'bulb') return `<circle ${K()} fill="${on ? '#FFE46B' : '#F1F1F1'}" cx="${x}" cy="${y}" r="13"/>${broken ? `<path ${K('#222', 1.5)} fill="none" d="M${x - 6} ${y - 2}l4 4 3-6 4 5"/>` : `<path ${K('#222', 1.5)} fill="none" d="M${x - 6} ${y + 4}q6-14 12 0"/>`}${on ? `<path ${K('#F2B705', 2)} d="M${x} ${y - 18}v-7M${x + 15} ${y - 10}l5-5M${x - 15} ${y - 10}l-5-5"/>` : ''}`;
    if (kind === 'buzzer') return `<rect ${K()} fill="#B26BD9" x="${x - 12}" y="${y - 10}" width="24" height="20" rx="4"/>${on ? `<path ${K('#B26BD9', 2)} fill="none" d="M${x + 16} ${y - 8}q5 8 0 16M${x + 21} ${y - 12}q8 12 0 24"/>` : ''}`;
    return `<circle ${K()} fill="#9BD36B" cx="${x}" cy="${y}" r="13"/>${T(x, y + 4, 'M', { size: 11, w: 800 })}${on ? `<path ${K('#2EAD6B', 2)} fill="none" d="M${x - 16} ${y - 14}a20 20 0 0 1 20-6"/>` : ''}`; };
  family({ id: 's-circuit', subject: 'Science', stages: [4, 6, 8], title: { en: 'Will it work? Simple circuits', vi: 'Mạch điện có hoạt động không?' }, context: { en: 'electric circuits', vi: 'mạch điện' }, action: { en: 'predict which parts work', vi: 'dự đoán bộ phận nào hoạt động' }, topic: 'electricity',
    interact: { kind: 'tap', prompt: () => 'Tap every part that works.', answer: p => works(p).map((w, i) => w ? i : -1).filter(i => i >= 0) },
    *space() { for (const par of [0, 1]) for (let cells = 1; cells <= 3; cells++) for (const sw of [0, 1]) for (let n = 1; n <= 3; n++) for (let code = 0; code < 3 ** n; code++) { const kinds = [...Array(n)].map((_, i) => COMP[Math.floor(code / 3 ** i) % 3]); const bulbs = kinds.map((k, i) => k === 'bulb' ? i : -1).filter(i => i >= 0);
      for (const br of [-1, ...bulbs]) { if (n === 1 && par) continue; yield { par, cells, sw, kinds, br }; } } },
    key: p => `${p.par ? 'p' : 's'}${p.cells}${p.sw ? 'c' : 'o'}-${p.kinds.map(k => k[0]).join('')}-${p.br}`, alt: () => 'A circuit diagram',
    purpose: p => `${p.cells} cell${p.cells > 1 ? 's' : ''}, ${p.kinds.join(', ')} in ${p.par ? 'parallel' : 'series'}, switch ${p.sw ? 'closed' : 'open'}${p.br >= 0 ? ', one bulb broken' : ''}: ${works(p).some(Boolean) ? works(p).map((w, i) => w ? p.kinds[i] : null).filter(Boolean).join(', ') + ' work' : 'nothing works'}.`,
    draw(p, o, mode) { const w = mode === 'student' ? p.kinds.map(() => false) : works(p); let s = `<path ${K('#222', 2.5)} fill="none" d="M40 40H280V200H40Z"/>`;
      for (let i = 0; i < p.cells; i++) { const x = 70 + i * 26; s += `<rect fill="#FFFDF6" x="${x - 6}" y="192" width="18" height="16"/><path ${K('#222', 3)} d="M${x} 186v28M${x + 8} 192v16"/>`; } s += T(70 + p.cells * 13, 228, `${p.cells} cell${p.cells > 1 ? 's' : ''}`, { size: 9 });
      s += `<rect fill="#FFFDF6" x="196" y="194" width="44" height="12"/><circle fill="#222" cx="200" cy="200" r="3"/><circle fill="#222" cx="236" cy="200" r="3"/><path ${K('#222', 3)} d="M200 200L${p.sw ? '236 200' : '232 182'}"/>` + T(218, 222, p.sw ? 'closed' : 'open', { size: 9 });
      if (!p.par) p.kinds.forEach((k, i) => { const x = 160 + (i - (p.kinds.length - 1) / 2) * 70; s += `<g data-tap="${i}"><rect fill="#FFFDF6" x="${x - 18}" y="24" width="36" height="32"/>` + comp(k, x, 40, w[i], i === p.br) + '</g>'; });
      else { s += `<path ${K('#222', 2.5)} fill="none" d="${p.kinds.map((_, i) => `M80 ${40 + i * 0}`).join('')}"/>`; p.kinds.forEach((k, i) => { const y = 40 + i * 46; if (i) s += `<path ${K('#222', 2.5)} fill="none" d="M80 40V${y}H240V40"/>`; s += `<g data-tap="${i}"><rect fill="#FFFDF6" x="142" y="${y - 16}" width="36" height="32"/>` + comp(k, 160, y, w[i], i === p.br) + '</g>'; }); }
      return s + ANS(T(160, 236 - 0, works(p).some(Boolean) ? 'works: ' + works(p).map((x, i) => x ? p.kinds[i] : null).filter(Boolean).join(', ') : 'nothing works', { size: 10, fill: '#E5484D', w: 800 })); } });
  function works(p) { if (!p.sw) return p.kinds.map(() => false); if (!p.par) return p.kinds.map(() => p.br < 0); return p.kinds.map((_, i) => i !== p.br); }

  /* ---- waves: amplitude and wavelength; two waves compared (louder, higher) ---- */
  const waveP = (amp, wl, y0, x0 = 20, x1 = 300, z = 10) => { let d = ''; for (let x = x0; x <= x1; x += 2) { const v = y0 - amp * z * Math.sin(2 * Math.PI * (x - x0) / (wl * z)); d += (x === x0 ? 'M' : 'L') + x + ' ' + v.toFixed(1); } return d; };
  family({ id: 's-wave', subject: 'Science', stages: [7, 8, 9], title: { en: 'Waves: amplitude and wavelength', vi: 'Sóng: biên độ và bước sóng' }, context: { en: 'sound and water waves', vi: 'sóng âm, sóng nước' }, action: { en: 'measure from the rest line', vi: 'đo từ đường cân bằng' }, topic: 'waves sound',
    interact: { kind: 'input', also: 'drag-marker', prompt: p => p.amp2 ? 'Which sound is louder, and which is higher?' : 'What is the amplitude? (squares)', answer: p => p.amp2 ? `${p.amp > p.amp2 ? 'A' : p.amp < p.amp2 ? 'B' : 'same'} ${p.wl < p.wl2 ? 'A' : p.wl > p.wl2 ? 'B' : 'same'}` : p.amp },
    *space() { const A = [1, 2, 3, 4, 5], W = [4, 6, 8, 10, 12, 14, 16, 18, 20, 24, 28];
      for (const amp of A) for (const wl of W) yield { amp, wl };
      for (const amp of [1, 2, 3]) for (const wl of W) for (const amp2 of [1, 2, 3]) for (const wl2 of W) if (amp !== amp2 || wl !== wl2) yield { amp, wl, amp2, wl2 }; },
    key: p => p.amp2 ? `${p.amp}-${p.wl}_${p.amp2}-${p.wl2}` : `${p.amp}-${p.wl}`, alt: () => 'A wave on squared paper',
    purpose: p => p.amp2 ? `Compare wave A (amplitude ${p.amp}, wavelength ${p.wl}) with B (amplitude ${p.amp2}, wavelength ${p.wl2}): louder = bigger amplitude, higher pitch = shorter wavelength.` : `Amplitude ${p.amp} squares (rest line to crest, not crest to trough), wavelength ${p.wl} squares.`,
    draw(p) { let s = ''; for (let x = 20; x <= 300; x += 10) s += `<path ${K('#E1E6EF', 1)} d="M${x} 10V230"/>`; for (let y = 10; y <= 230; y += 10) s += `<path ${K('#E1E6EF', 1)} d="M20 ${y}H300"/>`;
      if (!p.amp2) { s += `<path ${K('#222', 1.5)} stroke-dasharray="6 4" d="M20 120H300"/>` + T(298, 114, 'rest line', { a: 'end', size: 9 }) + `<path ${K('#3E7BD6', 3)} fill="none" d="${waveP(p.amp, p.wl, 120)}"/>`;
        const cx = 20 + p.wl * 10 / 4; return s + ANS(`<path ${K('#E5484D', 2.5)} d="M${cx} 120V${120 - p.amp * 10}"/><path ${K('#2EAD6B', 2.5)} d="M20 ${120 + p.amp * 10 + 14}h${p.wl * 10}"/>` + T(cx + 6, 120 - p.amp * 5, `amplitude ${p.amp}`, { a: 'start', size: 10, fill: '#E5484D', w: 800 }) + T(20 + p.wl * 5, 120 + p.amp * 10 + 28, `wavelength ${p.wl}`, { size: 10, fill: '#2EAD6B', w: 800 })); }
      s += `<path ${K('#222', 1.2)} stroke-dasharray="6 4" d="M20 60H300M20 180H300"/>` + `<path ${K('#3E7BD6', 3)} fill="none" d="${waveP(p.amp, p.wl, 60)}"/><path ${K('#F28C28', 3)} fill="none" d="${waveP(p.amp2, p.wl2, 180)}"/>` + T(14, 64, 'A', { size: 12, w: 800 }) + T(14, 184, 'B', { size: 12, w: 800 });
      return s + ANS(T(300, 120, `louder: ${p.amp === p.amp2 ? 'same' : p.amp > p.amp2 ? 'A' : 'B'} · higher: ${p.wl === p.wl2 ? 'same' : p.wl < p.wl2 ? 'A' : 'B'}`, { a: 'end', size: 11, fill: '#E5484D', w: 800 })); } });

  /* ---- force meter (newton meter) ---- */
  const FM = [[5, .1], [5, .2], [10, .2], [10, .5], [20, .5], [20, 1], [50, 1], [50, 2]];
  family({ id: 's-forcemeter', subject: 'Science', stages: [4, 5, 7], title: { en: 'Read a force meter', vi: 'Đọc lực kế' }, context: { en: 'forces', vi: 'lực' }, action: { en: 'read the scale', vi: 'đọc vạch chia' }, topic: 'forces',
    interact: { kind: 'input', unit: 'N', prompt: () => 'What force does the meter show? (N)', answer: p => p.f },
    *space() { for (const [mx, st] of FM) for (let k = 1; k * st <= mx + 1e-9; k++) yield { mx, st, f: Math.round(k * st * 100) / 100 }; },
    key: p => `${p.mx}-${p.st}-${p.f}`, alt: () => 'A force meter holding a weight', purpose: p => `Read ${num(p.f)} N on a 0–${p.mx} N meter marked every ${num(p.st)} N.`,
    draw(p) { const x = 150, y0 = 30, y1 = 190, n = Math.round(p.mx / p.st), ls = [1, 2, 5, 10, 20, 25, 50].find(m => n / m <= 10), Y = v => y0 + (y1 - y0) * v / p.mx, yy = Y(p.f);
      let s = `<path ${K()} d="M${x} 6v14"/><rect ${K()} fill="#E7ECF5" x="${x - 20}" y="${y0 - 10}" width="40" height="${y1 - y0 + 24}" rx="6"/>`;
      for (let k = 0; k <= n; k++) { const v = k * p.st, big = k % ls === 0; s += `<path ${K('#222', big ? 1.4 : .7)} d="M${x - 20} ${Y(v).toFixed(1)}h${big ? 12 : 6}"/>`; if (big) s += T(x + 26, Y(v) + 3, num(v), { a: 'start', size: 9 }); }
      s += T(x + 26, y0 - 12, 'N', { a: 'start', size: 9 }) + `<path ${K('#E5484D', 3)} d="M${x - 14} ${yy.toFixed(1)}h28"/><path ${K()} d="M${x} ${yy}V${y1 + 26}"/><path ${K()} fill="#8A8A8A" d="M${x - 16} ${y1 + 26}h32l-6 24h-20z"/>`;
      return s + ANS(T(x - 30, yy + 4, `${num(p.f)} N`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- distance–time graphs: three parts, each stopped or moving at a speed ---- */
  family({ id: 's-dtgraph', subject: 'Science', stages: [7, 8, 9], title: { en: 'Distance–time graphs', vi: 'Đồ thị quãng đường – thời gian' }, context: { en: 'a journey', vi: 'một chuyến đi' }, action: { en: 'find speed from the slope', vi: 'tìm tốc độ từ độ dốc' }, topic: 'speed',
    interact: { kind: 'tap', also: 'input', prompt: () => 'Tap the part of the journey that is fastest.', answer: p => { const v = p.v; return v.indexOf(Math.max(...v)); } },
    *space() { const S = [0, 1, 2, 3, 4], D = [2, 3, 4]; for (const a of S) for (const b of S) for (const c of S) for (const d1 of D) for (const d2 of D) for (const d3 of D) { const v = [a, b, c]; if (v.filter(x => x === Math.max(...v)).length > 1 && Math.max(...v) > 0) continue; yield { v, d: [d1, d2, d3] }; } },
    key: p => `${p.v.join('')}-${p.d.join('')}`, alt: () => 'A distance–time graph',
    purpose: p => `Three parts: ${p.v.map((s, i) => s ? `${s} m/s for ${p.d[i]} s` : `stopped for ${p.d[i]} s`).join(', ')}; total ${p.v.reduce((t, s, i) => t + s * p.d[i], 0)} m.`,
    draw(p) { const zx = 20, zy = 8, X = t => 40 + t * zx, Y = d => 210 - d * zy; let s = '';
      for (let t = 0; t <= 12; t++) s += `<path ${K('#E1E6EF', 1)} d="M${X(t)} 20V210"/>` + (t % 2 ? '' : T(X(t), 222, t, { size: 8 })); for (let d = 0; d <= 22; d += 2) s += `<path ${K('#E1E6EF', 1)} d="M40 ${Y(d)}H${X(12)}"/>` + T(34, Y(d) + 3, d, { size: 8, a: 'end' });
      s += `<path ${K('#222', 2)} d="M40 20V210H${X(12)}"/>` + T(X(12), 234, 'time (s)', { a: 'end', size: 9 }) + T(44, 16, 'distance (m)', { a: 'start', size: 9 });
      let t = 0, d = 0, path = `M${X(0)} ${Y(0)}`; p.v.forEach((v, i) => { t += p.d[i]; d += v * p.d[i]; path += `L${X(t)} ${Y(d)}`; }); s += `<path ${K('#3E7BD6', 3)} fill="none" d="${path}"/>`;
      let tt = 0, dd = 0, lab = ''; p.v.forEach((v, i) => { lab += T(X(tt + p.d[i] / 2), Y(dd + v * p.d[i] / 2) - 8, v ? `${v} m/s` : 'stopped', { size: 9, fill: '#E5484D', w: 800 }); tt += p.d[i]; dd += v * p.d[i]; });
      return s + ANS(lab); } });

  /* ---- food chains: who eats whom, in four habitats ---- */
  const HAB = { pond: [['pondweed', 'algae', 'water lily'], ['tadpole', 'water snail', 'mayfly larva', 'small fish'], ['frog', 'dragonfly larva', 'newt'], ['heron', 'pike']],
    forest: [['oak leaves', 'grass', 'berries'], ['caterpillar', 'rabbit', 'mouse', 'deer'], ['blue tit', 'fox', 'snake'], ['owl', 'hawk']],
    ocean: [['seaweed', 'plankton', 'sea grass'], ['krill', 'sea urchin', 'small crab', 'sardine'], ['squid', 'mackerel', 'octopus'], ['shark', 'seal']],
    savanna: [['grass', 'acacia leaves', 'seeds'], ['zebra', 'gazelle', 'grasshopper', 'giraffe'], ['cheetah', 'lizard', 'jackal'], ['lion', 'eagle']] };
  const CARD = ['#9BD36B', '#FFD84D', '#F6B26B', '#E5484D'];
  family({ id: 's-foodchain', subject: 'Science', stages: [4, 5, 6, 7], title: { en: 'Food chains', vi: 'Chuỗi thức ăn' }, context: { en: 'habitats', vi: 'môi trường sống' }, action: { en: 'order who eats whom', vi: 'sắp xếp ai ăn ai' }, topic: 'living things habitats',
    interact: { kind: 'order', prompt: () => 'Put the living things in order: the arrow points to the eater.', answer: p => p.chain },
    *space() { for (const h of Object.keys(HAB)) { const [a, b, c, d] = HAB[h]; for (const x of a) for (const y of b) for (const z of c) { yield { h, chain: [x, y, z] }; for (const w of d) yield { h, chain: [x, y, z, w] }; } } },
    key: p => `${p.h}-${p.chain.join('>')}`.replace(/ /g, '_'), alt: p => `A ${p.h} food chain`, purpose: p => `${p.h}: ${p.chain.join(' → ')} (producer first; arrows show what is eaten by what).`,
    draw(p) { const n = p.chain.length, w = 64, gap = (300 - n * w) / (n - 1), y = 96; let s = T(160, 30, p.h[0].toUpperCase() + p.h.slice(1), { size: 14, w: 800 });
      p.chain.forEach((o, i) => { const x = 10 + i * (w + gap); s += `<rect ${K()} fill="${CARD[i]}" x="${x}" y="${y}" width="${w}" height="48" rx="10"/>` + T(x + w / 2, y + 22, o.split(' ')[0], { size: 9.5, w: 700 }) + (o.includes(' ') ? T(x + w / 2, y + 35, o.split(' ').slice(1).join(' '), { size: 9.5, w: 700 }) : '');
        if (i < n - 1) s += `<path ${K('#222', 2.5)} fill="none" d="M${x + w + 4} ${y + 24}h${gap - 8}M${x + w + gap - 10} ${y + 18}l6 6-6 6"/>`; });
      return s + ANS(T(160, 196, ['producer', 'primary consumer', 'secondary consumer', 'top consumer'].slice(0, n).join(' · '), { size: 9, fill: '#E5484D', w: 800 })); } });

  /* ---- heating curves: melting and boiling points ---- */
  family({ id: 's-heating', subject: 'Science', stages: [6, 7, 8], title: { en: 'Heating curve: melting and boiling points', vi: 'Đồ thị đun nóng: điểm nóng chảy, điểm sôi' }, context: { en: 'heating a solid', vi: 'đun nóng chất rắn' }, action: { en: 'find the flat parts', vi: 'tìm đoạn nằm ngang' }, topic: 'states of matter',
    interact: { kind: 'input', prompt: () => 'What is the melting point? (°C)', answer: p => p.mp },
    *space() { for (let mp = -20; mp <= 80; mp += 5) for (let bp = mp + 30; bp <= Math.min(mp + 120, 140); bp += 10) yield { mp, bp }; },
    key: p => `${p.mp}_${p.bp}`, alt: () => 'A heating curve', purpose: p => `Flat parts at ${p.mp} °C (melting) and ${p.bp} °C (boiling).`,
    draw(p) { const lo = Math.floor((p.mp - 30) / 20) * 20, hi = Math.ceil((p.bp + 20) / 20) * 20, Y = v => 210 - 190 * (v - lo) / (hi - lo), X = t => 50 + t * 24; let s = '';
      for (let v = lo; v <= hi; v += 10) s += `<path ${K('#E1E6EF', 1)} d="M50 ${Y(v).toFixed(1)}H300"/>` + (v % 20 ? '' : T(44, Y(v) + 3, num(v), { size: 8, a: 'end' }));
      s += `<path ${K('#222', 2)} d="M50 14V210H300"/>` + T(300, 226, 'time (min)', { a: 'end', size: 9 }) + T(54, 12, 'temperature (°C)', { a: 'start', size: 9 });
      s += `<path ${K('#E5484D', 3)} fill="none" d="M${X(0)} ${Y(lo + 5)}L${X(2)} ${Y(p.mp)}L${X(4)} ${Y(p.mp)}L${X(7)} ${Y(p.bp)}L${X(10)} ${Y(p.bp)}"/>`;
      return s + ANS(T(X(3), Y(p.mp) - 6, `${p.mp} °C melting`, { size: 9, fill: '#3E7BD6', w: 800 }) + T(X(8.5), Y(p.bp) - 6, `${p.bp} °C boiling`, { size: 9, fill: '#3E7BD6', w: 800 })); } });

  /* ---- moon phases ---- */
  const PH = ['new moon', 'waxing crescent', 'first quarter', 'waxing gibbous', 'full moon', 'waning gibbous', 'last quarter', 'waning crescent'];
  family({ id: 's-moon', subject: 'Science', stages: [5, 6, 7], title: { en: 'Phases of the Moon', vi: 'Các pha của Mặt Trăng' }, context: { en: 'the night sky', vi: 'bầu trời đêm' }, action: { en: 'name the phase', vi: 'gọi tên pha' }, topic: 'earth and space',
    interact: { kind: 'choice', prompt: () => 'Which phase is this?', answer: p => PH[p.k], options: PH },
    *space() { for (const hemi of ['north', 'south']) for (let k = 0; k < 8; k++) yield { k, hemi }; },
    key: p => `${p.k}-${p.hemi}`, alt: () => 'The Moon', purpose: p => `${PH[p.k]} as seen from the ${p.hemi}ern hemisphere${p.hemi === 'south' ? ' (lit side reversed)' : ''}.`,
    draw(p) { const cx = 160, cy = 110, r = 80, f = Math.cos(Math.PI * p.k / 4), right = (p.k < 4) !== (p.hemi === 'south'); let s = `<rect width="320" height="240" fill="#1B2440"/><circle cx="${cx}" cy="${cy}" r="${r}" fill="#3A4466"/>`;
      if (p.k === 4) s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#F4F1D8"/>`; else if (p.k) { const sx = right ? 1 : 0, rx = Math.abs(f) * r; s += `<path fill="#F4F1D8" d="M${cx} ${cy - r}A${r} ${r} 0 0 ${sx} ${cx} ${cy + r}A${rx.toFixed(1)} ${r} 0 0 ${(f > 0) === right ? 0 : 1} ${cx} ${cy - r}Z"/>`; }
      s += T(160, 220, `${p.hemi === 'north' ? 'Northern' : 'Southern'} hemisphere`, { size: 10, fill: '#fff' });
      return s + ANS(T(160, 205, PH[p.k], { size: 13, fill: '#FFD84D', w: 800 })); } });
})();
