/* Hình rời: everyday objects drawn by CamDay, each in eight colours, big or small, one to five of them – the words a young
   learner uses ("three small red balls", "a big blue umbrella"). The colour is part of the meaning, so each colour counts. */
(function () {
  const { family, part, K, anim } = CamKho;
  part('object', { title: 'Everyday object (colourable)' });
  const C = { red: ['#E5484D', 'đỏ'], blue: ['#3E7BD6', 'xanh dương'], green: ['#2EAD6B', 'xanh lá'], yellow: ['#FFD84D', 'vàng'], orange: ['#F28C28', 'cam'], purple: ['#B26BD9', 'tím'], pink: ['#F49AC1', 'hồng'], brown: ['#A0663A', 'nâu'] };
  const dark = c => { const n = parseInt(c.slice(1), 16), f = v => Math.round(v * .75); return '#' + [n >> 16, (n >> 8) & 255, n & 255].map(f).map(v => v.toString(16).padStart(2, '0')).join(''); };
  // each object in a 100×100 box, bottom at y 100; c = colour, d = darker shade
  const O = {
    ball: ['ball', 'quả bóng', (c, d) => `<circle ${K()} fill="${c}" cx="50" cy="58" r="40"/><path ${K('#fff', 5)} fill="none" d="M22 40q28-14 56 0M18 66q32 14 64 0"/>`, 'bounce'],
    balloon: ['balloon', 'quả bóng bay', (c, d) => `<path ${K('#222', 2)} fill="none" d="M50 78q-6 10 2 22"/><ellipse ${K()} fill="${c}" cx="50" cy="40" rx="30" ry="36"/><path ${K()} fill="${c}" d="M46 76h8l-4 6z"/><ellipse fill="#fff" opacity=".6" cx="38" cy="26" rx="6" ry="10"/>`, 'float'],
    cup: ['cup', 'cái cốc', (c, d) => `<path ${K()} fill="${c}" d="M20 30h52l-6 66H26z"/><path ${K()} fill="none" d="M72 44q18 4 10 24q-4 8-14 6"/>`, 'steam'],
    hat: ['hat', 'cái mũ', (c, d) => `<ellipse ${K()} fill="${d}" cx="50" cy="84" rx="46" ry="12"/><path ${K()} fill="${c}" d="M22 84q0-56 28-56t28 56z"/><path ${K()} fill="${d}" d="M23 72h54v8H23z"/>`, ''],
    box: ['box', 'cái hộp', (c, d) => `<path ${K()} fill="${c}" d="M10 40h80v58H10z"/><path ${K()} fill="${d}" d="M10 40l12-16h56l12 16z"/><path ${K('#fff', 4)} d="M50 40v58"/>`, ''],
    bag: ['bag', 'cái cặp', (c, d) => `<path ${K()} fill="none" d="M34 30q0-22 16-22t16 22"/><rect ${K()} fill="${c}" x="14" y="28" width="72" height="70" rx="14"/><rect ${K()} fill="${d}" x="26" y="58" width="48" height="28" rx="6"/>`, 'bounce'],
    book: ['book', 'quyển sách', (c, d) => `<path ${K()} fill="${c}" d="M50 26L10 18v70l40 8z"/><path ${K()} fill="#fff" d="M50 26l40-8v70l-40 8z"/><path ${K('#9C9C9C', 2)} d="M58 36l24-4M58 48l24-4M58 60l24-4"/>`, ''],
    pencil: ['pencil', 'bút chì', (c, d) => `<g transform="rotate(-35 50 60)"><rect ${K()} fill="${c}" x="10" y="50" width="62" height="16"/><path ${K()} fill="#F6D2B0" d="M72 50l18 8-18 8z"/><path fill="#222" d="M84 56l6 2-6 2z"/><rect ${K()} fill="#F49AC1" x="2" y="50" width="10" height="16" rx="3"/></g>`, ''],
    crayon: ['crayon', 'bút sáp', (c, d) => `<g transform="rotate(-35 50 60)"><rect ${K()} fill="${c}" x="12" y="50" width="56" height="18" rx="2"/><path ${K()} fill="${c}" d="M68 50l20 9-20 9z"/><path ${K('#fff', 2)} d="M24 50v18M58 50v18"/></g>`, ''],
    car: ['car', 'ô tô', (c, d) => `<path ${K()} fill="${c}" d="M6 80V62l12-4 12-20h40l14 20 12 4v18z"/><path ${K()} fill="#BFE8FF" d="M36 44h14v14H28zM56 44h12l10 14H56z"/><circle ${K()} fill="#333" cx="28" cy="82" r="11"/><circle ${K()} fill="#333" cx="74" cy="82" r="11"/>`, 'drive'],
    bike: ['bike', 'xe đạp', (c, d) => `<circle ${K('#222', 4)} fill="none" cx="24" cy="72" r="20"/><circle ${K('#222', 4)} fill="none" cx="78" cy="72" r="20"/><path ${K(c, 6)} fill="none" d="M24 72l18-30h30l6 30M42 42l12 30h24M50 42l-4-10h-8M72 42l-2-10h10"/>`, 'drive'],
    kite: ['kite', 'con diều', (c, d) => `<path ${K()} fill="${c}" d="M50 6l30 34-30 50-30-50z"/><path ${K('#fff', 3)} d="M50 6v84M20 40h60"/><path ${K('#222', 2)} fill="none" d="M50 90q-10 6 0 10"/>`, 'float'],
    umbrella: ['umbrella', 'cái ô', (c, d) => `<path ${K()} fill="${c}" d="M6 52q4-42 44-42t44 42q-11-8-22 0-11-8-22 0-11-8-22 0-11-8-22 0z"/><path ${K('#222', 4)} fill="none" d="M50 52v38q0 8-8 8t-8-8"/>`, ''],
    shirt: ['T-shirt', 'áo phông', (c, d) => `<path ${K()} fill="${c}" d="M34 14l-26 16 10 18 10-6v52h44V42l10 6 10-18-26-16q-6 10-16 10t-16-10z"/>`, ''],
    dress: ['dress', 'váy', (c, d) => `<path ${K()} fill="${c}" d="M38 10h24l-2 20 20 66H20l20-66z"/><path ${K()} fill="${d}" d="M38 30h24v8H38z"/>`, ''],
    socks: ['socks', 'đôi tất', (c, d) => `<path ${K()} fill="${c}" d="M14 10h22v54q0 10 10 12l8 4q4 10-6 14l-22-4q-12-4-12-20z"/><path ${K()} fill="${c}" d="M56 14h22v50q0 10 10 12l4 4q2 10-8 12l-20-4q-10-4-8-20z"/><path ${K('#fff', 4)} d="M14 20h22M56 24h22"/>`, ''],
    shoes: ['shoes', 'đôi giày', (c, d) => `<path ${K()} fill="${c}" d="M6 86V62l18-4 8 10h16l2 18z"/><path ${K()} fill="${c}" d="M52 90V66l18-4 8 10h16l2 18z"/><path ${K('#fff', 3)} d="M6 80h44M52 84h44"/>`, ''],
    coat: ['coat', 'áo khoác', (c, d) => `<path ${K()} fill="${c}" d="M34 8l-22 14-6 74h24l2-40h36l2 40h24l-6-74-22-14q-8 8-16 8t-16-8z"/><path ${K('#222', 2)} d="M50 16v80"/><circle fill="#222" cx="56" cy="40" r="3"/><circle fill="#222" cx="56" cy="58" r="3"/>`, ''],
    scarf: ['scarf', 'khăn quàng', (c, d) => `<path ${K()} fill="${c}" d="M20 20q30-14 60 0v16q-30-14-60 0z"/><path ${K()} fill="${c}" d="M62 30h16v56H62z"/><path ${K('#fff', 3)} d="M62 80h16M62 72h16"/>`, 'float'],
    chair: ['chair', 'cái ghế', (c, d) => `<path ${K()} fill="${c}" d="M30 10h40v44H30z"/><path ${K()} fill="${d}" d="M24 52h52v12H24z"/><path ${K('#222', 4)} d="M30 64v34M70 64v34"/>`, ''],
    table: ['table', 'cái bàn', (c, d) => `<rect ${K()} fill="${c}" x="6" y="40" width="88" height="12" rx="3"/><path ${K('#222', 5)} d="M16 52v46M84 52v46"/>`, ''],
    bed: ['bed', 'cái giường', (c, d) => `<path ${K()} fill="${d}" d="M6 40h10v58H6zM84 54h10v44H84z"/><rect ${K()} fill="${c}" x="14" y="60" width="72" height="22" rx="4"/><rect ${K()} fill="#fff" x="18" y="50" width="22" height="12" rx="5"/>`, ''],
    door: ['door', 'cánh cửa', (c, d) => `<rect ${K()} fill="${c}" x="22" y="4" width="56" height="94" rx="3"/><rect ${K()} fill="${d}" x="30" y="14" width="40" height="30"/><rect ${K()} fill="${d}" x="30" y="52" width="40" height="36"/><circle fill="#FFD84D" stroke="#222" stroke-width="2" cx="68" cy="56" r="4"/>`, ''],
    flower: ['flower', 'bông hoa', (c, d) => `<path ${K('#2EAD6B', 4)} fill="none" d="M50 50v48M50 80q14-10 20-4"/>${[0, 1, 2, 3, 4].map(i => `<circle ${K()} fill="${c}" cx="${50 + Math.cos(i * 1.257) * 16}" cy="${36 + Math.sin(i * 1.257) * 16}" r="12"/>`).join('')}<circle ${K()} fill="#FFD84D" cx="50" cy="36" r="9"/>`, 'sway'],
    apple: ['apple', 'quả táo', (c, d) => `<path ${K()} fill="${c}" d="M50 30q-34-14-38 24t38 44q34-6 38-44t-38-24z"/><path ${K('#6B3E1F', 4)} d="M50 30q2-14 8-20"/><path ${K()} fill="#2EAD6B" d="M54 22q14-14 24-6q-12 12-24 6z"/>`, ''],
    car_toy: ['toy train', 'tàu hoả đồ chơi', (c, d) => `<rect ${K()} fill="${c}" x="8" y="40" width="40" height="36" rx="4"/><rect ${K()} fill="${d}" x="48" y="54" width="44" height="22" rx="4"/><rect ${K()} fill="${c}" x="14" y="26" width="16" height="14"/><circle ${K()} fill="#333" cx="22" cy="82" r="9"/><circle ${K()} fill="#333" cx="60" cy="82" r="9"/><circle ${K()} fill="#333" cx="82" cy="82" r="9"/>`, 'drive'],
    teddy: ['teddy bear', 'gấu bông', (c, d) => `<circle ${K()} fill="${c}" cx="32" cy="22" r="10"/><circle ${K()} fill="${c}" cx="68" cy="22" r="10"/><circle ${K()} fill="${c}" cx="50" cy="34" r="22"/><ellipse ${K()} fill="${c}" cx="50" cy="76" rx="26" ry="24"/><ellipse fill="#fff" opacity=".6" cx="50" cy="42" rx="9" ry="6"/><circle fill="#222" cx="43" cy="30" r="3"/><circle fill="#222" cx="57" cy="30" r="3"/>`, ''],
    cake: ['cake', 'bánh ngọt', (c, d) => `<rect ${K()} fill="${c}" x="14" y="50" width="72" height="44" rx="4"/><path ${K()} fill="#fff" d="M14 54q9 10 18 0t18 0 18 0 18 0v-8H14z"/><path ${K('#222', 3)} d="M50 30v16"/><path ${K()} fill="#FFD84D" d="M50 18q6 6 0 12q-6-6 0-12z"/>`, 'flame'],
    star: ['star', 'ngôi sao', (c, d) => `<path ${K()} fill="${c}" d="M50 6l12 28 30 3-23 20 7 30-26-16-26 16 7-30-23-20 30-3z"/>`, 'spin'],
  };
  const W = { 1: ['a', 'một'], 2: ['two', 'hai'], 3: ['three', 'ba'], 4: ['four', 'bốn'], 5: ['five', 'năm'] };
  const plural = (o, n) => n === 1 ? o : /s$/.test(o) ? o : o.replace(/(sh|ch|x|ss)$/, '$1e') + 's';
  const pair = o => o === 'socks' || o === 'shoes';
  const MOVE = { bounce: ['translate', '0 0;0 -8;0 0', .8], float: ['translate', '0 0;0 -5;0 0', 2], drive: ['translate', '-4 0;4 0;-4 0', 1.4], sway: ['rotate', '-6 50 98;6 50 98;-6 50 98', 2], spin: ['rotate', '0 50 50;360 50 50', 6], steam: ['translate', '0 0;0 -2;0 0', 1.6], flame: ['translate', '0 0;0 -1;0 0', .4] };
  family({ id: 'r-object', kind: 'asset', subject: 'Hình rời', stages: [1, 2, 3, 4], w: 260, h: 200,
    title: { en: 'Everyday objects', vi: 'Đồ vật quen thuộc' }, context: { en: 'school, home, toys, clothes', vi: 'trường, nhà, đồ chơi, quần áo' }, action: { en: 'count, say colour and size', vi: 'đếm, nói màu và kích thước' }, topic: 'colours numbers toys clothes classroom',
    dims: [{ k: 'o', values: Object.keys(O).map(v => ({ v, en: O[v][0], vi: O[v][1] })) }, { k: 'c', values: Object.keys(C).map(v => ({ v, en: v, vi: C[v][1] })) },
      { k: 'size', values: [{ v: 'big', en: 'big', vi: 'to' }, { v: 'small', en: 'small', vi: 'nhỏ' }] }, { k: 'n', values: [1, 2, 3, 4, 5].map(v => ({ v, en: W[v][0], vi: W[v][1] })) }],
    describe: (p, lang = 'en') => lang === 'vi' ? `${W[p.n][1]} ${O[p.o][1]} ${p.size === 'big' ? 'to' : 'nhỏ'} màu ${C[p.c][1]}` : pair(O[p.o][0]) ? `${W[p.n][0]} ${p.size} ${p.n > 1 ? 'pairs' : 'pair'} of ${p.c} ${O[p.o][0]}` : `${W[p.n][0]} ${p.size} ${p.c} ${plural(O[p.o][0], p.n)}`.replace(/^a ([aeiou])/, 'an $1').replace(/^./, x => x.toUpperCase()) + '.',
    match(w) { const o = Object.keys(O).find(k => O[k][0].toLowerCase() === w || plural(O[k][0], 2).toLowerCase() === w); return o ? { o, c: 'red', size: 'big', n: w === O[o][0].toLowerCase() || pair(O[o][0]) ? 1 : 3 } : null; },
    alt(p) { return this.describe(p); }, purpose(p) { return this.describe(p); },
    // small = half of big, in the same frame
    draw(p) { const [c] = C[p.c], d = dark(c), fit = Math.min(1.5, (236 - (p.n - 1) * 8) / (100 * p.n)), z = p.size === 'big' ? fit : fit * .5, step = 100 * z + 8, w0 = 130 - (step * p.n - 8) / 2, mv = MOVE[O[p.o][3]];
      let s = `<path stroke="#D8CFBF" stroke-width="2" d="M8 186H252"/>`;
      for (let i = 0; i < p.n; i++) s += `<g transform="translate(${(w0 + i * step).toFixed(1)} ${(186 - 100 * z).toFixed(1)}) scale(${z})"><g>${mv ? anim(mv[0], mv[1], mv[2] + i * .1) : ''}${O[p.o][2](c, d)}</g></g>`;
      return s; } });
})();
