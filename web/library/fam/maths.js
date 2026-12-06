/* Maths families. Every parameter changes what the learner reads, counts or works out; nothing is decoration. */
(function () {
  const { family, part, ANS, K, T, num } = CamKho;
  const R = (lo, hi, st = 1) => { const a = []; for (let v = lo; v <= hi + 1e-9; v += st) a.push(Math.round(v * 1000) / 1000); return a; };
  const labelStep = (n, i) => { for (const m of [1, 2, 5, 10, 20, 25, 50]) if (n / m <= 10) return m; return 100; };   // label every m ticks: at most 10 numbers
  part('cylinder', { title: 'Measuring cylinder (scale, liquid, meniscus)' }); part('thermometer', { title: 'Thermometer (scale, liquid column)' });
  part('clockface', { title: 'Analogue clock (face, hands)' }); part('numberline', { title: 'Number line' }); part('grid', { title: 'Coordinate grid' });
  part('protractor', { title: 'Protractor' }); part('ruler', { title: 'Ruler (cm, mm)' }); part('dial', { title: 'Kitchen scale dial' });
  part('baseten', { title: 'Base-ten blocks' }); part('spinner', { title: 'Spinner' });

  /* ---- measuring cylinder: capacity, scale interval and level are the reading ---- */
  const CYL = { 10: [0.5, 1], 25: [1], 50: [1, 2, 5], 100: [2, 5, 10], 200: [5, 10], 250: [5, 10, 25], 500: [10, 25, 50], 1000: [20, 50, 100] };
  family({ id: 'm-cylinder', subject: 'Maths', stages: [4, 5, 6], title: { en: 'Read a measuring cylinder', vi: 'Đọc thể tích trên bình chia độ' },
    context: { en: 'measuring liquid', vi: 'đo chất lỏng' }, action: { en: 'read the scale', vi: 'đọc vạch chia' }, topic: 'capacity',
    interact: { kind: 'input', also: 'drag-level', unit: 'ml', prompt: p => `How much liquid is in the cylinder? (ml)`, answer: p => p.level, set: p => ({ field: 'level', min: 0, max: p.cap, step: p.i }) },
    *space() { for (const c of Object.keys(CYL).map(Number)) for (const i of CYL[c]) for (const l of R(i, c, i)) yield { cap: c, i, level: l }; },
    key: p => `${p.cap}-${p.i}-${p.level}`, alt: p => `Measuring cylinder up to ${p.cap} ml, marks every ${p.i} ml`,
    purpose: p => `Read ${p.level} ml on a ${p.cap} ml cylinder marked every ${p.i} ml (labels every ${labelStep(p.cap / p.i) * p.i} ml).`,
    draw(p) { const x = 130, w = 60, y0 = 214, y1 = 26, n = Math.round(p.cap / p.i), ls = labelStep(n), Y = v => y0 - (y0 - y1) * v / p.cap, ly = Y(p.level);
      let s = `<path ${K()} fill="#EEF6FF" d="M${x} ${y1 - 10}v${y0 - y1 + 10}q0 8 8 8h${w - 16}q8 0 8-8v-${y0 - y1 + 10}"/><path ${K()} fill="none" d="M${x - 6} ${y1 - 10}h${w + 12}"/>`;
      s += `<path fill="#7FC8F8" opacity=".85" d="M${x + 1.5} ${ly}q${w / 2 - 1.5} 7 ${w - 3} 0V${y0}q0 6.5-6.5 6.5h-${w - 16}q-6.5 0-6.5-6.5z" data-part="liquid"/>`;
      for (let k = 1; k <= n; k++) { const yy = Y(k * p.i), big = k % ls === 0, mid = !big && ls % 2 === 0 && k % (ls / 2) === 0;
        s += `<path ${K(INKc(), big ? 1.6 : 1)} d="M${x + w} ${yy.toFixed(1)}h-${big ? 22 : mid ? 15 : 9}"/>`; if (big) s += T(x + w + 6, yy + 4, num(k * p.i), { a: 'start', size: 10 }); }
      s += T(x + w + 6, y1 - 14, 'ml', { a: 'start', size: 10 });
      return s + ANS(`<path ${K('#E5484D', 2)} fill="none" d="M${x - 40} ${ly.toFixed(1)}h34M${x - 12} ${(ly - 5).toFixed(1)}l6 5-6 5"/>${T(x - 44, ly + 4, num(p.level) + ' ml', { a: 'end', size: 12, fill: '#E5484D', w: 800 })}`); } });
  function INKc() { return '#222'; }

  /* ---- thermometer ---- */
  const TH = [[-10, 40, 1], [-10, 40, 2], [-20, 50, 2], [-20, 50, 5], [0, 100, 2], [0, 100, 5], [-30, 30, 1], [-30, 30, 2], [34, 42, 0.2], [30, 45, 0.5]];
  family({ id: 'm-thermometer', subject: 'Maths', stages: [3, 4, 5, 6, 7], title: { en: 'Read a thermometer', vi: 'Đọc nhiệt kế' }, context: { en: 'temperature', vi: 'nhiệt độ' }, action: { en: 'read the scale', vi: 'đọc vạch chia' }, topic: 'temperature',
    interact: { kind: 'input', unit: '°C', prompt: () => 'What temperature does the thermometer show? (°C)', answer: p => p.t },
    *space() { for (const [lo, hi, st] of TH) for (const t of R(lo, hi, st)) yield { lo, hi, st, t }; },
    key: p => `${p.lo}_${p.hi}_${p.st}_${p.t}`, alt: p => `Thermometer from ${p.lo} to ${p.hi} °C`, purpose: p => `Read ${num(p.t)} °C on a scale from ${num(p.lo)} to ${p.hi} marked every ${num(p.st)} °C${p.t < 0 ? ' (below zero)' : ''}.`,
    draw(p) { const x = 150, y0 = 200, y1 = 22, n = Math.round((p.hi - p.lo) / p.st), ls = labelStep(n), Y = v => y0 - (y0 - y1) * (v - p.lo) / (p.hi - p.lo);
      let s = `<rect ${K()} fill="#fff" x="${x - 8}" y="${y1 - 10}" width="16" height="${y0 - y1 + 18}" rx="8"/><circle ${K()} fill="#E5484D" cx="${x}" cy="${y0 + 18}" r="14"/><rect fill="#E5484D" x="${x - 4}" y="${Y(p.t).toFixed(1)}" width="8" height="${(y0 + 10 - Y(p.t)).toFixed(1)}" data-part="liquid"/>`;
      for (let k = 0; k <= n; k++) { const v = p.lo + k * p.st, yy = Y(v), big = k % ls === 0; s += `<path ${K('#222', big ? 1.6 : 1)} d="M${x + 10} ${yy.toFixed(1)}h${big ? 16 : 8}"/>`; if (big) s += T(x + 30, yy + 4, num(v), { a: 'start', size: 10 }); }
      s += T(x + 30, y1 - 12, '°C', { a: 'start', size: 10 });
      return s + ANS(`${T(x - 20, Y(p.t) + 4, num(p.t) + ' °C', { a: 'end', size: 12, fill: '#E5484D', w: 800 })}`); } });

  /* ---- analogue clock: every minute, with and without numerals ---- */
  family({ id: 'm-clock', subject: 'Maths', stages: [1, 2, 3, 4], title: { en: 'Tell the time on a clock', vi: 'Xem giờ trên đồng hồ kim' }, context: { en: 'time', vi: 'thời gian' }, action: { en: 'read the hands', vi: 'đọc kim giờ, kim phút' }, topic: 'time',
    interact: { kind: 'input', prompt: () => 'What time is it? (h:mm)', answer: p => `${p.h}:${String(p.m).padStart(2, '0')}` },
    *space() { for (const nums of [1, 0]) for (let h = 1; h <= 12; h++) for (let m = 0; m < 60; m++) yield { h, m, nums }; },
    key: p => `${p.h}-${p.m}-${p.nums ? 'n' : 'x'}`, alt: p => 'An analogue clock', purpose: p => `Read ${p.h}:${String(p.m).padStart(2, '0')} ${p.nums ? 'on a clock with numbers' : 'on a clock without numbers (count the marks)'}.`,
    draw(p) { const cx = 160, cy = 120, r = 100, a = d => (d - 90) * Math.PI / 180, P = (d, rr) => [cx + rr * Math.cos(a(d)), cy + rr * Math.sin(a(d))].map(v => v.toFixed(1)).join(' ');
      let s = `<circle ${K('#222', 4)} fill="#fff" cx="${cx}" cy="${cy}" r="${r}"/>`;
      for (let k = 0; k < 60; k++) s += `<path ${K('#222', k % 5 ? 1.2 : 3)} d="M${P(k * 6, r - (k % 5 ? 6 : 12))}L${P(k * 6, r - 2)}"/>`;
      if (p.nums) for (let k = 1; k <= 12; k++) { const [x, y] = P(k * 30, r - 26).split(' ').map(Number); s += T(x, y + 6, k, { size: 17, w: 700 }); }
      const hd = (p.h % 12 + p.m / 60) * 30, md = p.m * 6;
      s += `<path ${K('#222', 8)} d="M${cx} ${cy}L${P(hd, 52)}"/><path ${K('#3E7BD6', 5)} d="M${cx} ${cy}L${P(md, 80)}"/><circle fill="#222" cx="${cx}" cy="${cy}" r="6"/>`;
      return s + ANS(T(cx, cy + r + 14 > 236 ? 236 : cy + 60, `${p.h}:${String(p.m).padStart(2, '0')}`, { size: 16, fill: '#E5484D', w: 800 })); } });

  /* ---- number line: scale, start and labelled ticks decide the reading ---- */
  const NLS = [0.01, 0.1, 0.2, 0.25, 0.5, 1, 2, 5, 10, 20, 25, 50, 100, 1000];
  family({ id: 'm-numberline', subject: 'Maths', stages: [2, 3, 4, 5, 6, 7], title: { en: 'Read a number line', vi: 'Đọc số trên tia số' }, context: { en: 'number line', vi: 'tia số' }, action: { en: 'find the marked number', vi: 'tìm số được đánh dấu' }, topic: 'number',
    interact: { kind: 'input', prompt: () => 'What number is the arrow pointing to?', answer: p => p.a + p.k * p.s, also: 'tap-tick' },
    *space() { for (const lab of ['ends', 'fives']) for (const s of NLS) for (let j = -2; j <= 3; j++) for (let k = 1; k <= 9; k++) { if (lab === 'fives' && k === 5) continue; yield { s, a: Math.round(j * 10 * s * 1000) / 1000, k, lab }; } },
    key: p => `${p.s}_${p.a}_${p.k}_${p.lab}`, alt: () => 'A number line with an arrow', purpose: p => `Count the steps of ${num(p.s)} from ${num(p.a)} to find ${num(p.a + p.k * p.s)}; ${p.lab === 'ends' ? 'only the ends are labelled' : 'every fifth mark is labelled'}.`,
    draw(p) { const x0 = 30, x1 = 290, y = 130, X = k => x0 + (x1 - x0) * k / 10; let s = `<path ${K('#222', 2.5)} d="M${x0 - 12} ${y}H${x1 + 12}"/>`;
      for (let k = 0; k <= 10; k++) { const lab = k === 0 || k === 10 || (p.lab === 'fives' && k === 5); s += `<path ${K('#222', lab ? 2.2 : 1.4)} d="M${X(k)} ${y - (lab ? 10 : 7)}v${lab ? 20 : 14}"/>`; if (lab) s += T(X(k), y + 28, num(p.a + k * p.s), { size: 12 }); }
      s += `<path ${K('#E5484D', 3)} fill="none" d="M${X(p.k)} ${y - 50}v36M${X(p.k) - 6} ${y - 22}l6 8 6-8"/>`;
      return s + ANS(T(X(p.k), y - 58, num(p.a + p.k * p.s), { size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- fractions of a shape: bar, circle, rectangle grid ---- */
  const GR = [[2, 2], [2, 3], [2, 4], [2, 5], [3, 3], [3, 4], [3, 5], [4, 4], [4, 5]];
  family({ id: 'm-fraction', subject: 'Maths', stages: [2, 3, 4, 5], title: { en: 'Fraction of a shape', vi: 'Phân số của một hình' }, context: { en: 'shapes in equal parts', vi: 'hình chia phần bằng nhau' }, action: { en: 'count shaded parts', vi: 'đếm phần tô màu' }, topic: 'fractions',
    interact: { kind: 'input', prompt: () => 'What fraction is shaded?', answer: p => `${p.k}/${p.n}` },
    *space() { for (const sh of ['bar', 'circle']) for (let n = 2; n <= 12; n++) for (let k = 0; k <= n; k++) yield { sh, n, k }; for (const [r, c] of GR) for (let k = 0; k <= r * c; k++) yield { sh: `grid${r}x${c}`, n: r * c, k }; },
    key: p => `${p.sh}-${p.n}-${p.k}`, alt: p => `A ${p.sh} in ${p.n} equal parts`, purpose: p => `${p.k} of ${p.n} equal parts shaded (${p.sh.startsWith('grid') ? 'rectangle ' + p.sh.slice(4) : p.sh}).`,
    draw(p) { let s = ''; const sh = i => i < p.k ? '#3E7BD6' : '#fff';
      if (p.sh === 'bar') { const w = 260 / p.n; for (let i = 0; i < p.n; i++) s += `<rect ${K('#222', 2.5)} fill="${sh(i)}" x="${(30 + i * w).toFixed(1)}" y="85" width="${w.toFixed(1)}" height="70"/>`; }
      else if (p.sh === 'circle') { const cx = 160, cy = 120, r = 95; for (let i = 0; i < p.n; i++) { const a0 = -Math.PI / 2 + 2 * Math.PI * i / p.n, a1 = a0 + 2 * Math.PI / p.n, q = a => `${(cx + r * Math.cos(a)).toFixed(1)} ${(cy + r * Math.sin(a)).toFixed(1)}`; s += `<path ${K('#222', 2.5)} fill="${sh(i)}" d="M${cx} ${cy}L${q(a0)}A${r} ${r} 0 0 1 ${q(a1)}Z"/>`; } }
      else { const [r, c] = p.sh.slice(4).split('x').map(Number), z = Math.min(260 / c, 190 / r), x0 = 160 - z * c / 2, y0 = 120 - z * r / 2; for (let i = 0; i < r * c; i++) s += `<rect ${K('#222', 2.5)} fill="${sh(i)}" x="${(x0 + (i % c) * z).toFixed(1)}" y="${(y0 + Math.floor(i / c) * z).toFixed(1)}" width="${z.toFixed(1)}" height="${z.toFixed(1)}"/>`; }
      return s + ANS(T(300, 26, `${p.k}/${p.n}`, { size: 16, a: 'end', fill: '#E5484D', w: 800 })); } });

  /* ---- arrays: rows × columns, optionally split for the distributive law ---- */
  family({ id: 'm-array', subject: 'Maths', stages: [2, 3, 4], title: { en: 'Arrays for multiplication', vi: 'Mảng chấm cho phép nhân' }, context: { en: 'objects in rows', vi: 'đồ vật xếp hàng' }, action: { en: 'count rows and columns', vi: 'đếm hàng và cột' }, topic: 'multiplication',
    interact: { kind: 'input', prompt: p => p.cut ? `Write the two multiplications and the total.` : 'How many dots?', answer: p => p.r * p.c },
    *space() { for (let r = 1; r <= 12; r++) for (let c = 1; c <= 12; c++) for (let cut = 0; cut < c; cut++) yield { r, c, cut }; },
    key: p => `${p.r}x${p.c}-${p.cut}`, alt: p => `${p.r} rows of ${p.c} dots`, purpose: p => `${p.r} rows of ${p.c}${p.cut ? `, split after ${p.cut} columns: ${p.r}×${p.cut} + ${p.r}×${p.c - p.cut}` : ''}.`,
    draw(p) { const z = Math.min(270 / p.c, 200 / p.r, 26), x0 = 160 - z * p.c / 2, y0 = 120 - z * p.r / 2; let s = '';
      for (let i = 0; i < p.r; i++) for (let j = 0; j < p.c; j++) s += `<circle fill="${p.cut && j >= p.cut ? '#F28C28' : '#3E7BD6'}" cx="${(x0 + z * (j + .5)).toFixed(1)}" cy="${(y0 + z * (i + .5)).toFixed(1)}" r="${(z * .36).toFixed(1)}"/>`;
      if (p.cut) s += `<path ${K('#E5484D', 2)} stroke-dasharray="5 4" d="M${(x0 + z * p.cut).toFixed(1)} ${y0 - 8}v${z * p.r + 16}"/>`;
      return s + ANS(T(300, 232, `${p.r} × ${p.c} = ${p.r * p.c}`, { a: 'end', size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- base-ten blocks: hundreds, tens, ones ---- */
  family({ id: 'm-baseten', subject: 'Maths', stages: [1, 2, 3], title: { en: 'Base-ten blocks', vi: 'Khối trăm, chục, đơn vị' }, context: { en: 'place value', vi: 'giá trị theo hàng' }, action: { en: 'count hundreds, tens, ones', vi: 'đếm trăm, chục, đơn vị' }, topic: 'place value',
    interact: { kind: 'input', prompt: () => 'What number do the blocks show?', answer: p => p.h * 100 + p.t * 10 + p.o },
    *space() { for (let h = 0; h <= 9; h++) for (let t = 0; t <= 9; t++) for (let o = 0; o <= 9; o++) if (h + t + o) yield { h, t, o }; },
    key: p => `${p.h}${p.t}${p.o}`, alt: p => 'Base-ten blocks', purpose: p => `${p.h} hundreds, ${p.t} tens, ${p.o} ones = ${p.h * 100 + p.t * 10 + p.o}.`,
    draw(p) { let s = '', x = 12; const sq = 5.4;
      for (let i = 0; i < p.h; i++) { const X = 12 + (i % 3) * 58, Y = 14 + Math.floor(i / 3) * 74; s += `<rect ${K('#222', 1.5)} fill="#F28C28" x="${X}" y="${Y}" width="54" height="54"/><path ${K('#B5541E', .6)} d="${[...Array(9)].map((_, k) => `M${X + (k + 1) * sq} ${Y}v54M${X} ${Y + (k + 1) * sq}h54`).join('')}"/>`; }
      x = 192; for (let i = 0; i < p.t; i++) { const X = x + (i % 5) * 12, Y = 14 + Math.floor(i / 5) * 62; s += `<rect ${K('#222', 1.5)} fill="#3E7BD6" x="${X}" y="${Y}" width="${sq + 1}" height="54"/><path ${K('#1F4F9E', .6)} d="${[...Array(9)].map((_, k) => `M${X} ${Y + (k + 1) * sq}h${sq + 1}`).join('')}"/>`; }
      for (let i = 0; i < p.o; i++) s += `<rect ${K('#222', 1.5)} fill="#2EAD6B" x="${258 + (i % 3) * 16}" y="${18 + Math.floor(i / 3) * 16}" width="11" height="11"/>`;
      return s + ANS(T(160, 232, String(p.h * 100 + p.t * 10 + p.o), { size: 16, fill: '#E5484D', w: 800 })); } });

  /* ---- coordinates: a point; two points on a row or column (distance); a shape and a translation ---- */
  const grid = (lo, hi, ox = 160, oy = 120, z = 16) => { let s = ''; for (let v = lo; v <= hi; v++) { s += `<path ${K(v ? '#CBD3E1' : '#222', v ? 1 : 2)} d="M${ox + v * z} ${oy - hi * z}V${oy - lo * z}M${ox + lo * z} ${oy - v * z}H${ox + hi * z}"/>`; if (v && v % 2 === 0) s += T(ox + v * z, oy + 12, num(v), { size: 8 }) + T(ox - 8, oy - v * z + 3, num(v), { size: 8, a: 'end' }); } return s; };
  const SHAPES = { tri: [[0, 0], [2, 0], [0, 2]], ell: [[0, 0], [2, 0], [2, 1], [1, 1], [1, 3], [0, 3]], rect: [[0, 0], [3, 0], [3, 2], [0, 2]], flag: [[0, 0], [1, 0], [1, 2], [2, 2.5], [1, 3], [0, 3]] };
  family({ id: 'm-coord', subject: 'Maths', stages: [5, 6, 7, 8], title: { en: 'Coordinates: points, distances, translations', vi: 'Toạ độ: điểm, khoảng cách, phép tịnh tiến' }, context: { en: 'coordinate grid', vi: 'lưới toạ độ' }, action: { en: 'read, measure, describe a move', vi: 'đọc, đo, mô tả dịch chuyển' }, topic: 'coordinates',
    interact: { kind: 'input', also: 'drag-point', prompt: p => p.t === 'pt' ? 'Write the coordinates of A.' : p.t === 'dist' ? 'How far is it from A to B?' : 'Describe the translation from A to B.', answer: p => p.t === 'pt' ? `(${p.x}, ${p.y})` : p.t === 'dist' ? Math.abs(p.x2 - p.x) + Math.abs(p.y2 - p.y) : `${p.dx} ${p.dy}` },
    *space() { for (let x = -6; x <= 6; x++) for (let y = -6; y <= 6; y++) yield { t: 'pt', x, y };
      for (let y = -6; y <= 6; y++) for (let x = -6; x <= 6; x++) for (let x2 = x + 1; x2 <= 6; x2++) { yield { t: 'dist', x, y, x2, y2: y }; yield { t: 'dist', x: y, y: x, x2: y, y2: x2 }; }
      for (const sh of Object.keys(SHAPES)) for (let dx = -4; dx <= 4; dx++) for (let dy = -4; dy <= 4; dy++) if (dx || dy) yield { t: 'tr', sh, dx, dy }; },
    key: p => p.t === 'pt' ? `pt${p.x},${p.y}` : p.t === 'dist' ? `d${p.x},${p.y}-${p.x2},${p.y2}` : `tr-${p.sh}-${p.dx},${p.dy}`,
    alt: () => 'A coordinate grid', purpose: p => p.t === 'pt' ? `Read the point (${p.x}, ${p.y}).` : p.t === 'dist' ? `Distance between (${p.x}, ${p.y}) and (${p.x2}, ${p.y2}) along a ${p.y === p.y2 ? 'row' : 'column'}.` : `Translate the ${p.sh} shape ${Math.abs(p.dx)} ${p.dx < 0 ? 'left' : 'right'} and ${Math.abs(p.dy)} ${p.dy < 0 ? 'down' : 'up'}.`,
    draw(p) { const z = 16, X = v => 160 + v * z, Y = v => 120 - v * z; let s = grid(-6, 6);
      const dot = (x, y, l) => `<circle fill="#E5484D" cx="${X(x)}" cy="${Y(y)}" r="4.5"/>` + T(X(x) + 9, Y(y) - 6, l, { size: 11, w: 800, fill: '#E5484D' });
      if (p.t === 'pt') return s + dot(p.x, p.y, 'A') + ANS(T(300, 236, `(${p.x}, ${p.y})`, { a: 'end', size: 13, fill: '#E5484D', w: 800 }));
      if (p.t === 'dist') return s + dot(p.x, p.y, 'A') + dot(p.x2, p.y2, 'B') + ANS(`<path ${K('#2EAD6B', 3)} d="M${X(p.x)} ${Y(p.y)}L${X(p.x2)} ${Y(p.y2)}"/>` + T(300, 236, `${Math.abs(p.x2 - p.x) + Math.abs(p.y2 - p.y)} units`, { a: 'end', size: 13, fill: '#2EAD6B', w: 800 }));
      const base = SHAPES[p.sh].map(([a, b]) => [a - 2, b - 2]), poly = (pts, fill, op) => `<path ${K('#222', 2)} fill="${fill}" opacity="${op}" d="M${pts.map(([a, b]) => `${X(a)} ${Y(b)}`).join('L')}Z"/>`;
      return s + poly(base, '#3E7BD6', .85) + T(X(base[0][0]) - 6, Y(base[0][1]) + 12, 'A', { size: 11, w: 800 }) + poly(base.map(([a, b]) => [a + p.dx, b + p.dy]), '#F28C28', .85) + T(X(base[0][0] + p.dx) - 6, Y(base[0][1] + p.dy) + 12, 'B', { size: 11, w: 800 })
        + ANS(T(300, 236, `${Math.abs(p.dx)} ${p.dx < 0 ? 'left' : 'right'}, ${Math.abs(p.dy)} ${p.dy < 0 ? 'down' : 'up'}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- protractor ---- */
  family({ id: 'm-protractor', subject: 'Maths', stages: [5, 6, 7], title: { en: 'Measure an angle with a protractor', vi: 'Đo góc bằng thước đo góc' }, context: { en: 'angles', vi: 'góc' }, action: { en: 'read the right scale', vi: 'đọc đúng thang đo' }, topic: 'angles',
    interact: { kind: 'input', unit: '°', prompt: () => 'What is the size of the angle?', answer: p => p.deg },
    *space() { for (const side of ['right', 'left']) for (let d = 1; d <= 179; d++) yield { deg: d, side }; },
    key: p => `${p.deg}-${p.side}`, alt: () => 'An angle on a protractor', purpose: p => `Measure ${p.deg}° with the zero line on the ${p.side}: read the scale that starts at 0 on that side.`,
    draw(p) { const cx = 160, cy = 200, r = 130, P = (d, rr) => [cx + rr * Math.cos(Math.PI - d * Math.PI / 180), cy - rr * Math.sin(Math.PI - d * Math.PI / 180)];
      let s = `<path ${K('#222', 2)} fill="#EAF4FF" fill-opacity=".8" d="M${cx - r} ${cy}A${r} ${r} 0 0 1 ${cx + r} ${cy}Z"/>`;
      for (let d = 0; d <= 180; d++) { const L = d % 10 ? (d % 5 ? 5 : 9) : 14, [a, b] = P(d, r), [c, e] = P(d, r - L); s += `<path ${K('#222', d % 10 ? .7 : 1.3)} d="M${a.toFixed(1)} ${b.toFixed(1)}L${c.toFixed(1)} ${e.toFixed(1)}"/>`;
        if (d % 10 === 0) { const [o1, o2] = P(d, r - 24), [i1, i2] = P(d, r - 40); s += T(o1, o2 + 3, d, { size: 7.5 }) + T(i1, i2 + 3, 180 - d, { size: 7.5, fill: '#3E7BD6' }); } }
      const a0 = p.side === 'right' ? 180 : 0, a1 = p.side === 'right' ? 180 - p.deg : p.deg, [x0, y0] = P(a0, r + 6), [x1, y1] = P(a1, r + 10);
      s += `<path ${K('#E5484D', 3)} d="M${cx} ${cy}L${x0.toFixed(1)} ${y0.toFixed(1)}M${cx} ${cy}L${x1.toFixed(1)} ${y1.toFixed(1)}"/><circle fill="#222" cx="${cx}" cy="${cy}" r="3"/>`;
      return s + ANS(T(cx, 228, `${p.deg}°`, { size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- ruler: the object need not start at 0 ---- */
  family({ id: 'm-ruler', subject: 'Maths', stages: [2, 3, 4, 5], title: { en: 'Measure length with a ruler', vi: 'Đo độ dài bằng thước' }, context: { en: 'length', vi: 'độ dài' }, action: { en: 'read both ends', vi: 'đọc hai đầu vật' }, topic: 'length',
    interact: { kind: 'input', unit: 'mm', prompt: () => 'How long is the pencil? (mm)', answer: p => p.len },
    *space() { for (let st = 0; st <= 3; st++) for (let len = 5; len + st * 10 <= 140; len++) yield { st, len }; },
    key: p => `${p.st}-${p.len}`, alt: () => 'A pencil above a ruler', purpose: p => `A ${p.len} mm pencil starting at ${p.st} cm${p.st ? ': subtract the start' : ''}.`,
    draw(p) { const x0 = 20, mm = 2, y = 140, X = v => x0 + v * mm; let s = `<rect ${K()} fill="#FFE48A" x="${x0 - 8}" y="${y}" width="${150 * mm + 16}" height="46" rx="4"/>`;
      for (let v = 0; v <= 145; v++) s += `<path ${K('#222', v % 10 ? .7 : 1.4)} d="M${X(v)} ${y}v${v % 10 ? (v % 5 ? 6 : 10) : 15}"/>` + (v % 10 ? '' : T(X(v), y + 28, v / 10, { size: 9 }));
      s += T(x0 + 150 * mm - 4, y + 40, 'cm', { size: 8, a: 'end' });
      const a = X(p.st * 10), b = X(p.st * 10 + p.len); s += `<path ${K('#222', 1.5)} fill="#F28C28" d="M${a} ${y - 30}h${b - a - 12}l12 6-12 6h-${b - a - 12}z"/><path ${K('#222', 1)} stroke-dasharray="3 3" d="M${a} ${y - 30}v30M${b} ${y - 24}v24"/>`;
      return s + ANS(T(160, 40, `${p.len} mm = ${num(p.len / 10)} cm`, { size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- kitchen scale dial ---- */
  const DIAL = [[1000, 10], [2000, 20], [2000, 50], [5000, 50], [5000, 100]];
  family({ id: 'm-scales', subject: 'Maths', stages: [3, 4, 5], title: { en: 'Read a weighing scale', vi: 'Đọc cân đồng hồ' }, context: { en: 'mass', vi: 'khối lượng' }, action: { en: 'read the pointer', vi: 'đọc kim chỉ' }, topic: 'mass',
    interact: { kind: 'input', unit: 'g', prompt: () => 'What does the scale show? (g)', answer: p => p.g },
    *space() { for (const [mx, st] of DIAL) for (const g of R(st, mx - st, st)) yield { mx, st, g }; },
    key: p => `${p.mx}-${p.st}-${p.g}`, alt: () => 'A dial scale', purpose: p => `Read ${p.g} g on a 0–${p.mx / 1000} kg dial marked every ${p.st} g.`,
    draw(p) { const cx = 160, cy = 126, r = 100, n = p.mx / p.st, ls = labelStep(n), P = (v, rr) => { const a = -Math.PI / 2 + 2 * Math.PI * v / p.mx * 0.9; return [cx + rr * Math.cos(a), cy + rr * Math.sin(a)]; };
      let s = `<rect ${K()} fill="#E7ECF5" x="40" y="10" width="240" height="226" rx="22"/><circle ${K()} fill="#fff" cx="${cx}" cy="${cy}" r="${r}"/>`;
      for (let k = 0; k <= n; k++) { const v = k * p.st, big = k % ls === 0, [a, b] = P(v, r - 2), [c, e] = P(v, r - (big ? 14 : 7)); s += `<path ${K('#222', big ? 1.6 : .8)} d="M${a.toFixed(1)} ${b.toFixed(1)}L${c.toFixed(1)} ${e.toFixed(1)}"/>`; if (big) { const [t1, t2] = P(v, r - 26); s += T(t1, t2 + 3, v >= 1000 && v % 1000 === 0 ? `${v / 1000} kg` : v, { size: 8 }); } }
      const [nx, ny] = P(p.g, r - 18); s += `<path ${K('#E5484D', 3)} d="M${cx} ${cy}L${nx.toFixed(1)} ${ny.toFixed(1)}"/><circle fill="#222" cx="${cx}" cy="${cy}" r="5"/>`;
      return s + ANS(T(cx, cy + 50, `${p.g} g`, { size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- bar chart: scale and values (read between gridlines) ---- */
  const rng = seed => () => { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; };
  family({ id: 'm-barchart', subject: 'Maths', stages: [3, 4, 5, 6], title: { en: 'Read a bar chart', vi: 'Đọc biểu đồ cột' }, context: { en: 'school survey', vi: 'khảo sát ở trường' }, action: { en: 'read and compare bars', vi: 'đọc và so sánh cột' }, topic: 'statistics',
    interact: { kind: 'input', prompt: p => `How many children chose ${['Mon', 'Tue', 'Wed', 'Thu', 'Fri'][p.ask]}?`, answer: p => barData(p)[p.ask] },
    *space() { for (const sc of [1, 2, 5, 10]) for (let seed = 1; seed <= 100; seed++) for (let ask = 0; ask < 5; ask++) yield { sc, seed, ask }; },
    key: p => `${p.sc}-${p.seed}-${p.ask}`, alt: () => 'A bar chart', purpose: p => `Read the ${['Mon', 'Tue', 'Wed', 'Thu', 'Fri'][p.ask]} bar (${barData(p)[p.ask]}) on a scale going up in ${p.sc}s${p.sc > 1 ? ', between gridlines when it is not a multiple' : ''}.`,
    draw(p) { const d = barData(p), top = p.sc * 10, X = i => 60 + i * 50, Y = v => 200 - 170 * v / top; let s = '';
      for (let k = 0; k <= 10; k++) s += `<path ${K(k ? '#CBD3E1' : '#222', k ? 1 : 2)} d="M50 ${Y(k * p.sc)}H300"/>` + T(44, Y(k * p.sc) + 3, k * p.sc, { size: 8, a: 'end' });
      d.forEach((v, i) => { s += `<rect ${K('#222', 1.5)} fill="${i === p.ask ? '#F28C28' : '#3E7BD6'}" x="${X(i)}" y="${Y(v)}" width="34" height="${200 - Y(v)}"/>` + T(X(i) + 17, 216, ['Mon', 'Tue', 'Wed', 'Thu', 'Fri'][i], { size: 9 }); });
      return s + ANS(T(X(p.ask) + 17, Y(d[p.ask]) - 6, d[p.ask], { size: 12, fill: '#E5484D', w: 800 })); } });
  function barData(p) { const r = rng(p.seed * 31 + p.sc); return [0, 1, 2, 3, 4].map(() => Math.max(p.sc / 2, Math.round(r() * 20) * p.sc / 2)).map(v => p.sc === 1 ? Math.max(1, Math.round(v)) : v); }

  /* ---- polyomino shapes on a square grid: area and perimeter (every free polyomino up to 8 squares) ---- */
  const norm = cs => { const mx = Math.min(...cs.map(c => c[0])), my = Math.min(...cs.map(c => c[1])); return cs.map(([x, y]) => [x - mx, y - my]).sort((a, b) => a[0] - b[0] || a[1] - b[1]); };
  const canon = cs => { let best = null; for (let r = 0; r < 8; r++) { const t = norm(cs.map(([x, y]) => { let a = x, b = y; for (let k = 0; k < r % 4; k++) [a, b] = [-b, a]; return r > 3 ? [-a, b] : [a, b]; })); const k = t.map(c => c.join(',')).join(';'); if (!best || k < best) best = k; } return best; };
  let POLY = null; const polys = () => { if (POLY) return POLY; POLY = []; let lvl = new Map([[canon([[0, 0]]), [[0, 0]]]]);
    for (let n = 1; n <= 8; n++) { POLY.push(...lvl.values()); if (n === 8) break; const nx = new Map(); for (const cs of lvl.values()) for (const [x, y] of cs) for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const c = [x + dx, y + dy]; if (cs.some(q => q[0] === c[0] && q[1] === c[1])) continue; const nc = [...cs, c], k = canon(nc); if (!nx.has(k)) nx.set(k, norm(nc)); } lvl = nx; } return POLY; };
  const perim = cs => cs.reduce((s, [x, y]) => s + [[1, 0], [-1, 0], [0, 1], [0, -1]].filter(([a, b]) => !cs.some(q => q[0] === x + a && q[1] === y + b)).length, 0);
  family({ id: 'm-polyomino', subject: 'Maths', stages: [3, 4, 5, 6], title: { en: 'Area and perimeter on squared paper', vi: 'Diện tích và chu vi trên giấy ô vuông' }, context: { en: 'shapes made of squares', vi: 'hình ghép từ ô vuông' }, action: { en: 'count squares and edges', vi: 'đếm ô và cạnh' }, topic: 'area perimeter',
    interact: { kind: 'input', prompt: p => p.ask === 'area' ? 'What is the area? (squares)' : 'What is the perimeter? (units)', answer: p => p.ask === 'area' ? polys()[p.i].length : perim(polys()[p.i]) },
    *space() { for (let i = 0; i < polys().length; i++) for (const ask of ['area', 'perimeter']) yield { i, ask }; },
    key: p => `${p.i}-${p.ask}`, alt: () => 'A shape on squared paper', purpose: p => `${p.ask === 'area' ? 'Area' : 'Perimeter'} of a shape made of ${polys()[p.i].length} squares (${p.ask === 'area' ? polys()[p.i].length + ' squares' : perim(polys()[p.i]) + ' units'}).`,
    draw(p) { const cs = polys()[p.i], z = 22, w = Math.max(...cs.map(c => c[0])) + 1, h = Math.max(...cs.map(c => c[1])) + 1, x0 = 160 - w * z / 2, y0 = 120 - h * z / 2; let s = '';
      for (let x = -6; x <= 6; x++) s += `<path ${K('#E1E6EF', 1)} d="M${160 + x * z} 0v240"/>`; for (let y = -5; y <= 5; y++) s += `<path ${K('#E1E6EF', 1)} d="M0 ${120 + y * z}h320"/>`;
      cs.forEach(([x, y]) => { s += `<rect fill="#9BD36B" stroke="#4F8A3C" stroke-width="1" x="${x0 + x * z}" y="${y0 + y * z}" width="${z}" height="${z}"/>`; });
      cs.forEach(([x, y]) => [[1, 0], [-1, 0], [0, 1], [0, -1]].forEach(([a, b]) => { if (cs.some(q => q[0] === x + a && q[1] === y + b)) return; const X = x0 + x * z, Y = y0 + y * z; s += `<path ${K('#222', 2.5)} d="${a === 1 ? `M${X + z} ${Y}v${z}` : a === -1 ? `M${X} ${Y}v${z}` : b === 1 ? `M${X} ${Y + z}h${z}` : `M${X} ${Y}h${z}`}"/>`; }));
      return s + ANS(T(310, 232, p.ask === 'area' ? `${cs.length} squares` : `${perim(cs)} units`, { a: 'end', size: 13, fill: '#E5484D', w: 800 })); } });

  /* ---- translations of tetrominoes and pentominoes ---- */
  family({ id: 'm-translate', subject: 'Maths', stages: [6, 7, 8], title: { en: 'Describe a translation', vi: 'Mô tả phép tịnh tiến' }, context: { en: 'shape slides on a grid', vi: 'hình trượt trên lưới' }, action: { en: 'count across, then up or down', vi: 'đếm sang ngang rồi lên xuống' }, topic: 'transformations',
    interact: { kind: 'input', also: 'drag-shape', prompt: () => 'Describe the translation from A to B.', answer: p => `${p.dx} ${p.dy}` },
    *space() { const P = polys().map((cs, i) => [cs, i]).filter(([cs]) => cs.length === 4 || cs.length === 5); for (const [, i] of P) for (let dx = -4; dx <= 4; dx++) for (let dy = -3; dy <= 3; dy++) if (dx || dy) yield { i, dx, dy }; },
    key: p => `${p.i}:${p.dx},${p.dy}`, alt: () => 'Two copies of a shape on a grid', purpose: p => `Shape A moves ${Math.abs(p.dx)} ${p.dx < 0 ? 'left' : 'right'} and ${Math.abs(p.dy)} ${p.dy < 0 ? 'down' : 'up'}.`,
    draw(p) { const cs = polys()[p.i], z = 16, ox = 160 - 1.5 * z, oy = 120 - 1 * z; let s = '';
      for (let x = -10; x <= 10; x++) s += `<path ${K('#E1E6EF', 1)} d="M${160 + x * z} 0v240"/>`; for (let y = -8; y <= 8; y++) s += `<path ${K('#E1E6EF', 1)} d="M0 ${120 + y * z}h320"/>`;
      const draw = (dx, dy, fill, lab) => cs.map(([x, y]) => `<rect ${K('#222', 1.4)} fill="${fill}" x="${ox + (x + dx) * z}" y="${oy + (y - dy) * z}" width="${z}" height="${z}"/>`).join('') + T(ox + (cs[0][0] + dx) * z + z / 2, oy + (cs[0][1] - dy) * z + z * .72, lab, { size: 10, w: 800 });
      return s + draw(0, 0, '#7FC8F8', 'A') + draw(p.dx, p.dy, '#F6B26B', 'B') + ANS(T(310, 232, `${Math.abs(p.dx)} ${p.dx < 0 ? 'left' : 'right'}, ${Math.abs(p.dy)} ${p.dy < 0 ? 'down' : 'up'}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- spinners for probability ---- */
  family({ id: 'm-spinner', subject: 'Maths', stages: [5, 6, 7, 8], title: { en: 'Probability on a spinner', vi: 'Xác suất trên vòng quay' }, context: { en: 'games of chance', vi: 'trò chơi may rủi' }, action: { en: 'count equal sections', vi: 'đếm phần bằng nhau' }, topic: 'probability',
    interact: { kind: 'input', prompt: () => 'What is the probability of landing on red?', answer: p => `${p.r}/${p.r + p.b + p.y}` },
    *space() { for (let n = 2; n <= 12; n++) for (let r = 0; r <= n; r++) for (let b = 0; b <= n - r; b++) { const y = n - r - b; if ([r, b, y].filter(Boolean).length >= 2) yield { r, b, y }; } },
    key: p => `${p.r}-${p.b}-${p.y}`, alt: () => 'A spinner', purpose: p => `${p.r + p.b + p.y} equal sections: ${p.r} red, ${p.b} blue, ${p.y} yellow.`,
    draw(p) { const n = p.r + p.b + p.y, cs = [...Array(p.r).fill('#E5484D'), ...Array(p.b).fill('#3E7BD6'), ...Array(p.y).fill('#FFD84D')], cx = 160, cy = 120, r = 95; let s = '';
      cs.forEach((c, i) => { const a0 = -Math.PI / 2 + 2 * Math.PI * i / n, a1 = a0 + 2 * Math.PI / n, q = a => `${(cx + r * Math.cos(a)).toFixed(1)} ${(cy + r * Math.sin(a)).toFixed(1)}`; s += `<path ${K('#222', 2)} fill="${c}" d="M${cx} ${cy}L${q(a0)}A${r} ${r} 0 0 1 ${q(a1)}Z"/>`; });
      s += `<path ${K('#222', 3)} fill="#222" d="M${cx} ${cy}l4-50 4 50z" transform="rotate(20 ${cx} ${cy})"/><circle fill="#fff" stroke="#222" stroke-width="2" cx="${cx}" cy="${cy}" r="7"/>`;
      return s + ANS(T(310, 232, `P(red) = ${p.r}/${n}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- straight-line graphs ---- */
  family({ id: 'm-linegraph', subject: 'Maths', stages: [8, 9], title: { en: 'Straight-line graph y = mx + c', vi: 'Đồ thị đường thẳng y = mx + c' }, context: { en: 'graphs', vi: 'đồ thị' }, action: { en: 'find gradient and intercept', vi: 'tìm hệ số góc và tung độ gốc' }, topic: 'graphs',
    interact: { kind: 'input', also: 'drag-point', prompt: () => 'Write the equation of the line.', answer: p => `y=${p.m}x+${p.c}` },
    *space() { for (const m of [-3, -2, -1, -0.5, 0, 0.5, 1, 2, 3]) for (let c = -4; c <= 4; c++) yield { m, c }; },
    key: p => `${p.m}_${p.c}`, alt: () => 'A straight line on a grid', purpose: p => `Line with gradient ${num(p.m)} and y-intercept ${num(p.c)}.`,
    draw(p) { const z = 16, X = v => 160 + v * z, Y = v => 120 - v * z; let s = grid(-6, 6); const x0 = -6, x1 = 6;
      s += `<clipPath id="cl"><rect x="${X(-6)}" y="${Y(6)}" width="${12 * z}" height="${12 * z}"/></clipPath><path clip-path="url(#cl)" ${K('#3E7BD6', 3)} d="M${X(x0)} ${Y(p.m * x0 + p.c)}L${X(x1)} ${Y(p.m * x1 + p.c)}"/>`;
      return s + ANS(T(310, 18, p.m === 0 ? `y = ${num(p.c)}` : `y = ${p.m === 1 ? '' : p.m === -1 ? '−' : num(p.m)}x${p.c ? ` ${p.c < 0 ? '−' : '+'} ${Math.abs(p.c)}` : ''}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });
  /* ---- two points anywhere: gradient and midpoint (Stage 8–9) ---- */
  const gcd = (a, b) => b ? gcd(b, a % b) : Math.abs(a);
  const frac = (n, d) => { if (!d) return 'undefined'; const g = gcd(Math.abs(n), Math.abs(d)) || 1, s = (n < 0) !== (d < 0) && n !== 0 ? '−' : ''; n = Math.abs(n / g); d = Math.abs(d / g); return d === 1 ? s + n : `${s}${n}/${d}`; };
  family({ id: 'm-twopoints', subject: 'Maths', stages: [8, 9], title: { en: 'Two points: gradient and midpoint', vi: 'Hai điểm: hệ số góc và trung điểm' }, context: { en: 'coordinate grid', vi: 'lưới toạ độ' }, action: { en: 'rise over run, average the coordinates', vi: 'độ tăng chia độ dài ngang, trung bình toạ độ' }, topic: 'coordinates graphs',
    interact: { kind: 'input', also: 'drag-point', prompt: p => p.ask === 'grad' ? 'What is the gradient of AB?' : 'What are the coordinates of the midpoint of AB?', answer: p => p.ask === 'grad' ? frac(p.y2 - p.y1, p.x2 - p.x1) : `(${num((p.x1 + p.x2) / 2)}, ${num((p.y1 + p.y2) / 2)})` },
    *space() { const P = []; for (let x = -6; x <= 6; x++) for (let y = -6; y <= 6; y++) P.push([x, y]);
      for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const [x1, y1] = P[i], [x2, y2] = P[j]; if (x1 === x2 || y1 === y2) continue; yield { x1, y1, x2, y2, ask: (i + j) % 2 ? 'grad' : 'mid' }; } },
    key: p => `${p.x1},${p.y1}-${p.x2},${p.y2}-${p.ask}`, alt: () => 'Two points on a grid', purpose: p => p.ask === 'grad' ? `Gradient of A(${p.x1}, ${p.y1}) B(${p.x2}, ${p.y2}): ${p.y2 - p.y1} up over ${p.x2 - p.x1} across = ${frac(p.y2 - p.y1, p.x2 - p.x1)}.` : `Midpoint of A(${p.x1}, ${p.y1}) and B(${p.x2}, ${p.y2}): (${num((p.x1 + p.x2) / 2)}, ${num((p.y1 + p.y2) / 2)}).`,
    draw(p) { const z = 16, X = v => 160 + v * z, Y = v => 120 - v * z; let s = grid(-6, 6); const dot = (x, y, l) => `<circle fill="#E5484D" cx="${X(x)}" cy="${Y(y)}" r="4.5"/>` + T(X(x) + 9, Y(y) - 6, l, { size: 11, w: 800, fill: '#E5484D' });
      s += `<path ${K('#3E7BD6', 2.5)} d="M${X(p.x1)} ${Y(p.y1)}L${X(p.x2)} ${Y(p.y2)}"/>` + dot(p.x1, p.y1, 'A') + dot(p.x2, p.y2, 'B');
      const ans = p.ask === 'grad' ? `<path ${K('#2EAD6B', 2.5)} stroke-dasharray="5 4" fill="none" d="M${X(p.x1)} ${Y(p.y1)}H${X(p.x2)}V${Y(p.y2)}"/>` + T(310, 236, `gradient ${frac(p.y2 - p.y1, p.x2 - p.x1)}`, { a: 'end', size: 12, fill: '#2EAD6B', w: 800 })
        : `<circle fill="#2EAD6B" cx="${X((p.x1 + p.x2) / 2)}" cy="${Y((p.y1 + p.y2) / 2)}" r="5"/>` + T(310, 236, `M(${num((p.x1 + p.x2) / 2)}, ${num((p.y1 + p.y2) / 2)})`, { a: 'end', size: 12, fill: '#2EAD6B', w: 800 });
      return s + ANS(ans); } });

  /* ---- 24-hour times: an analogue clock with morning / afternoon / evening / night shown by the sky ---- */
  const SKY = h => h < 6 ? ['#1B2440', 'night'] : h < 12 ? ['#BFE3FF', 'morning'] : h < 18 ? ['#FFE9A8', 'afternoon'] : ['#3A3F6B', 'evening'];
  family({ id: 'm-clock24', subject: 'Maths', stages: [3, 4, 5], title: { en: '24-hour clock times', vi: 'Giờ theo 24 giờ' }, context: { en: 'time of day', vi: 'thời điểm trong ngày' }, action: { en: 'use the sky to choose a.m. or p.m.', vi: 'dựa vào bầu trời chọn sáng hay chiều tối' }, topic: 'time',
    interact: { kind: 'input', prompt: () => 'Write the time on a 24-hour clock.', answer: p => `${String(p.H).padStart(2, '0')}:${String(p.m).padStart(2, '0')}` },
    *space() { for (let H = 0; H < 24; H++) for (let m = 0; m < 60; m += 5) yield { H, m }; },
    key: p => `${p.H}-${p.m}`, alt: () => 'A clock and the sky', purpose: p => `${String(p.H).padStart(2, '0')}:${String(p.m).padStart(2, '0')}: the clock shows ${(p.H % 12) || 12}:${String(p.m).padStart(2, '0')} in the ${SKY(p.H)[1]}.`,
    draw(p) { const [sky, part] = SKY(p.H), cx = 210, cy = 120, r = 90, a = d => (d - 90) * Math.PI / 180, P = (d, rr) => `${(cx + rr * Math.cos(a(d))).toFixed(1)} ${(cy + rr * Math.sin(a(d))).toFixed(1)}`;
      let s = `<rect x="10" y="20" width="96" height="200" rx="12" fill="${sky}" stroke="#222" stroke-width="2"/>` + (p.H >= 6 && p.H < 18 ? `<circle fill="#FFD84D" stroke="#C98B2B" stroke-width="2" cx="58" cy="${60 + Math.abs(p.H - 12) * 18}" r="18"/>` : `<path fill="#F4F1D8" d="M70 50a22 22 0 1 0 0 40a16 16 0 1 1 0-40z"/>`) + T(58, 236, part, { size: 10, w: 700 });
      s += `<circle ${K('#222', 4)} fill="#fff" cx="${cx}" cy="${cy}" r="${r}"/>`; for (let k = 1; k <= 12; k++) s += T(...P(k * 30, r - 20).split(' ').map(Number).map((v, i) => i ? v + 5 : v), k, { size: 14, w: 700 });
      for (let k = 0; k < 60; k++) s += `<path ${K('#222', k % 5 ? 1 : 2.5)} d="M${P(k * 6, r - (k % 5 ? 5 : 9))}L${P(k * 6, r - 2)}"/>`;
      s += `<path ${K('#222', 7)} d="M${cx} ${cy}L${P(((p.H % 12) + p.m / 60) * 30, 48)}"/><path ${K('#3E7BD6', 4)} d="M${cx} ${cy}L${P(p.m * 6, 72)}"/><circle fill="#222" cx="${cx}" cy="${cy}" r="5"/>`;
      return s + ANS(T(cx, 18, `${String(p.H).padStart(2, '0')}:${String(p.m).padStart(2, '0')}`, { size: 14, fill: '#E5484D', w: 800 })); } });

  /* ---- number line estimation: the arrow is between marks ---- */
  family({ id: 'm-estimate', subject: 'Maths', stages: [3, 4, 5, 6], title: { en: 'Estimate on a number line', vi: 'Ước lượng trên tia số' }, context: { en: 'number line', vi: 'tia số' }, action: { en: 'estimate between marks', vi: 'ước lượng giữa hai vạch' }, topic: 'number estimation',
    interact: { kind: 'input', also: 'tap-tick', prompt: () => 'Estimate the number at the arrow.', answer: p => p.lo + (p.hi - p.lo) * p.t / 100 },
    *space() { for (const [lo, hi] of [[0, 10], [0, 20], [0, 50], [0, 100], [0, 200], [0, 500], [0, 1000], [100, 200], [0, 1], [0, 10000]]) for (let t = 3; t <= 97; t++) if (t % 10) yield { lo, hi, t }; },
    key: p => `${p.lo}-${p.hi}-${p.t}`, alt: () => 'A number line with only its ends labelled', purpose: p => `Estimate about ${num(p.lo + (p.hi - p.lo) * p.t / 100)} between ${p.lo} and ${p.hi} (no marks in between: use halfway and quarters).`,
    draw(p) { const x0 = 30, x1 = 290, y = 130, X = x0 + (x1 - x0) * p.t / 100;
      return `<path ${K('#222', 2.5)} d="M${x0} ${y}H${x1}M${x0} ${y - 10}v20M${x1} ${y - 10}v20"/>` + T(x0, y + 28, num(p.lo), { size: 12 }) + T(x1, y + 28, num(p.hi), { size: 12 }) + `<path ${K('#E5484D', 3)} fill="none" d="M${X} ${y - 50}v36M${X - 6} ${y - 22}l6 8 6-8"/>`
        + ANS(`<path ${K('#9C9C9C', 1)} stroke-dasharray="3 3" d="M${(x0 + x1) / 2} ${y - 14}v28"/>` + T(X, y - 58, '≈ ' + num(p.lo + (p.hi - p.lo) * p.t / 100), { size: 13, fill: '#E5484D', w: 800 })); } });

  /* ---- angles in a triangle ---- */
  family({ id: 'm-triangle', subject: 'Maths', stages: [6, 7, 8], title: { en: 'Missing angle in a triangle', vi: 'Góc còn thiếu trong tam giác' }, context: { en: 'triangles', vi: 'tam giác' }, action: { en: 'use 180°', vi: 'dùng tổng 180°' }, topic: 'angles',
    interact: { kind: 'input', unit: '°', prompt: () => 'Work out the angle marked x.', answer: p => 180 - p.a - p.b },
    *space() { for (let a = 20; a <= 140; a += 5) for (let b = 20; a + b <= 160; b += 5) yield { a, b }; },
    key: p => `${p.a}-${p.b}`, alt: () => 'A triangle with two angles given', purpose: p => `${p.a}° and ${p.b}° given: x = 180 − ${p.a} − ${p.b} = ${180 - p.a - p.b}°.`,
    draw(p) { const A = [40, 200], B = [280, 200], ra = p.a * Math.PI / 180, rb = p.b * Math.PI / 180, L = 240 * Math.sin(rb) / Math.sin(ra + rb), C = [A[0] + L * Math.cos(ra), A[1] - L * Math.sin(ra)];
      const sc = Math.min(1, 180 / (200 - C[1])), Cy = 200 - (200 - C[1]) * sc, Cx = C[0];
      return `<path ${K('#222', 2.5)} fill="#EAF4FF" d="M${A[0]} ${A[1]}L${B[0]} ${B[1]}L${Cx.toFixed(1)} ${Cy.toFixed(1)}Z"/>` + T(A[0] + 34, A[1] - 8, `${p.a}°`, { size: 12, w: 800 }) + T(B[0] - 34, B[1] - 8, `${p.b}°`, { size: 12, w: 800 }) + T(Cx, Cy + 30, 'x', { size: 14, w: 800, fill: '#3E7BD6' }) + T(160, 228, 'not drawn to scale', { size: 8, fill: '#666' })
        + ANS(T(Cx + 30, Cy + 8, `x = ${180 - p.a - p.b}°`, { a: 'start', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- area on a grid: triangles and parallelograms (base × height, same area different shapes) ---- */
  family({ id: 'm-area', subject: 'Maths', stages: [5, 6, 7], title: { en: 'Area of triangles and parallelograms', vi: 'Diện tích tam giác và hình bình hành' }, context: { en: 'squared paper', vi: 'giấy ô vuông' }, action: { en: 'find base and perpendicular height', vi: 'tìm đáy và chiều cao vuông góc' }, topic: 'area',
    interact: { kind: 'input', unit: 'cm²', prompt: () => 'What is the area? (squares)', answer: p => p.k === 'tri' ? p.b * p.h / 2 : p.b * p.h },
    *space() { for (const k of ['tri', 'par']) for (let b = 2; b <= 12; b++) for (let h = 2; h <= 9; h++) for (let o = 0; o <= (k === 'tri' ? b : 4); o++) yield { k, b, h, o }; },
    key: p => `${p.k}-${p.b}-${p.h}-${p.o}`, alt: p => p.k === 'tri' ? 'A triangle on squared paper' : 'A parallelogram on squared paper', purpose: p => `${p.k === 'tri' ? 'Triangle' : 'Parallelogram'} with base ${p.b} and height ${p.h} (top moved ${p.o} along): area ${p.k === 'tri' ? p.b * p.h / 2 : p.b * p.h}.`,
    draw(p) { const z = 18, x0 = 160 - (p.b + (p.k === 'par' ? p.o : 0)) * z / 2, y0 = 120 + p.h * z / 2; let s = '';
      for (let x = 0; x <= 320; x += z) s += `<path ${K('#E1E6EF', 1)} d="M${x} 0v240"/>`; for (let y = 120 % z; y <= 240; y += z) s += `<path ${K('#E1E6EF', 1)} d="M0 ${y}h320"/>`;
      const pts = p.k === 'tri' ? [[0, 0], [p.b, 0], [p.o, p.h]] : [[0, 0], [p.b, 0], [p.b + p.o, p.h], [p.o, p.h]];
      s += `<path ${K('#222', 2.5)} fill="#F6B26B" fill-opacity=".8" d="M${pts.map(([a, b]) => `${x0 + a * z} ${y0 - b * z}`).join('L')}Z"/>`;
      return s + ANS(`<path ${K('#E5484D', 2)} stroke-dasharray="4 3" d="M${x0 + p.o * z} ${y0 - p.h * z}V${y0}"/>` + T(310, 232, `area ${p.k === 'tri' ? p.b * p.h / 2 : p.b * p.h}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });

  /* ---- pictograms: the key decides what one picture is worth ---- */
  family({ id: 'm-pictogram', subject: 'Maths', stages: [2, 3, 4], title: { en: 'Read a pictogram', vi: 'Đọc biểu đồ tranh' }, context: { en: 'favourite fruit survey', vi: 'khảo sát trái cây yêu thích' }, action: { en: 'use the key', vi: 'dùng chú giải' }, topic: 'statistics',
    interact: { kind: 'input', prompt: p => `How many children chose ${PF[p.ask]}?`, answer: p => picData(p)[p.ask] },
    *space() { for (const key of [1, 2, 4, 5, 10]) for (let seed = 1; seed <= 60; seed++) for (let ask = 0; ask < 4; ask++) yield { key, seed, ask }; },
    key: p => `${p.key}-${p.seed}-${p.ask}`, alt: () => 'A pictogram', purpose: p => `One circle = ${p.key}; ${PF[p.ask]}: ${picData(p)[p.ask]}${p.key > 1 ? ' (a part circle is a part of ' + p.key + ')' : ''}.`,
    draw(p) { const d = picData(p); let s = T(300, 22, `● = ${p.key} children`, { a: 'end', size: 11, w: 800 });
      d.forEach((v, r) => { const y = 50 + r * 44; s += T(70, y + 5, PF[r], { a: 'end', size: 11, w: 700 }); const full = Math.floor(v / p.key), part = (v % p.key) / p.key;
        for (let k = 0; k < full; k++) s += `<circle fill="${r === p.ask ? '#F28C28' : '#3E7BD6'}" stroke="#222" stroke-width="1.5" cx="${92 + k * 22}" cy="${y}" r="9"/>`;
        if (part) { const x = 92 + full * 22; s += `<path fill="${r === p.ask ? '#F28C28' : '#3E7BD6'}" stroke="#222" stroke-width="1.5" d="${part === .5 ? `M${x} ${y - 9}a9 9 0 0 0 0 18z` : `M${x} ${y}L${x} ${y - 9}A9 9 0 ${part > .5 ? 1 : 0} 0 ${(x - 9 * Math.sin(2 * Math.PI * part)).toFixed(1)} ${(y - 9 * Math.cos(2 * Math.PI * part)).toFixed(1)}Z`}"/>`; } });
      return s + ANS(T(300, 228, `${PF[p.ask]}: ${d[p.ask]}`, { a: 'end', size: 12, fill: '#E5484D', w: 800 })); } });
  const PF = ['apples', 'bananas', 'grapes', 'oranges'];
  function picData(p) { const r = rng(p.seed * 53 + p.key), half = p.key === 2 || p.key === 10 ? p.key / 2 : p.key === 4 ? 1 : p.key === 5 ? 5 : 1; return PF.map(() => Math.max(half, Math.round(r() * 9 * p.key / half) * half)).map(v => Math.min(v, 9 * p.key)); }

})();
