/* ESL families: every parameter changes what the learner hears about, reads about or must find. Uses CamDay drawings (art1/art2). */
(function () {
  const { family, part, ANS, K, T } = CamKho;
  const art = (n, x, y, s) => `<g transform="translate(${x} ${y}) scale(${(s / 120).toFixed(3)})">${window.Art && Art.has(n) ? Art.svg(n, 120).replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '') : ''}</g>`;
  part('townmap', { title: 'Town map (streets, buildings)' }); part('building', { title: 'Building with sign' }); part('person', { title: 'Person (hair, glasses, hat, top)' }); part('calendar', { title: 'Month calendar' }); part('pricetag', { title: 'Price tag' });

  /* ---- directions on a town map: the layout and the destination decide the route ---- */
  const PLACES = ['school', 'bank', 'park', 'library', 'hospital', 'post office', 'café', 'cinema', 'museum', 'supermarket', 'station', 'toy shop', 'bakery', 'swimming pool', 'zoo', 'police station'];
  const PCOL = ['#F6B26B', '#7FC8F8', '#9BD36B', '#D3A6EC', '#F49AC1', '#E5484D', '#C98B2B', '#B26BD9', '#E0A85A', '#2EAD6B', '#9C9C9C', '#FFD84D', '#F28C28', '#3E7BD6', '#7CC46A', '#2F3B57'];
  // 16 plots: street (main y 180 / north y 80), side (n/s), column 0–3 (x bands split by roads at 60, 160, 260)
  const PLOTS = []; for (const st of ['main', 'north']) for (const sd of ['n', 's']) for (let c = 0; c < 4; c++) PLOTS.push({ st, sd, c });
  const COLX = [6, 68, 168, 268], rnd = s => () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
  const layout = seed => { const r = rnd(seed * 7919 + 17), places = PLACES.slice(), plots = PLOTS.map((_, i) => i); const pick = a => a.splice(Math.floor(r() * a.length), 1)[0]; const L = {}; for (let k = 0; k < 10; k++) L[pick(plots)] = pick(places); return L; };
  const ORD = ['first', 'second', 'third'];
  function route(L, plot) {
    const P = PLOTS[plot], west = P.c < 2, say = [], pts = [[160, 236]];
    const along = c => west ? (c === 1 ? 0 : 1) : (c === 2 ? 0 : 1);   // 0 = the nearer block, 1 = the further one
    say.push('Go straight on.'); if (P.st === 'north') { say.push('Go past Main Street.'); pts.push([160, 80]); } else pts.push([160, 180]);
    say.push(`Turn ${west ? 'left' : 'right'} into ${P.st === 'main' ? 'Main Street' : 'North Street'}.`);
    if (along(P.c)) { const near = PLOTS.findIndex(q => q.st === P.st && q.sd === P.sd && q.c === (west ? 1 : 2)); say.push(L[near] ? `Go past the ${L[near]}.` : 'Go past the first block.'); }
    const y = P.st === 'main' ? 180 : 80, xd = COLX[P.c] + (P.c === 0 || P.c === 3 ? 25 : 42); pts.push([xd, y], [xd, y + (P.sd === 'n' ? -10 : 10)]);   // to the door, on the right side of the street
    const leftSide = west ? P.sd === 's' : P.sd === 'n'; say.push(`The ${L[plot]} is on your ${leftSide ? 'left' : 'right'}.`);
    return { say, pts };
  }
  family({ id: 'e-directions', subject: 'ESL', stages: [3, 4, 5, 6], title: { en: 'Follow directions on a map', vi: 'Nghe chỉ đường trên bản đồ' }, context: { en: 'a town', vi: 'thị trấn' }, action: { en: 'follow the route', vi: 'đi theo chỉ dẫn' }, topic: 'directions places in town',
    interact: { kind: 'tap', prompt: p => route(layout(p.seed), p.dest).say.join(' ') + ' Where are you?', answer: p => p.dest, transcript: p => route(layout(p.seed), p.dest).say },
    *space() { for (let seed = 1; seed <= 5000; seed++) { const L = layout(seed); for (const plot of Object.keys(L).map(Number)) yield { seed, dest: plot }; } },
    key: p => `${p.seed}-${p.dest}`, alt: () => 'A town map with streets and buildings', purpose: p => { const L = layout(p.seed); return `Route to the ${L[p.dest]}: ${route(L, p.dest).say.join(' ')}`; },
    draw(p) { const L = layout(p.seed); let s = `<rect width="320" height="240" fill="#DCEFD6"/><path fill="#9AA3B2" d="M0 172h320v16H0zM0 72h320v16H0zM52 0h16v240H52zM152 0h16v240h-16zM252 0h16v240h-16z"/>`;
      s += T(110, 183, 'Main Street', { size: 8, w: 800, fill: '#fff' }) + T(110, 83, 'North Street', { size: 8, w: 800, fill: '#fff' });
      PLOTS.forEach((q, i) => { const x = COLX[q.c] + (q.c === 0 ? 0 : 4), w = q.c === 0 || q.c === 3 ? 42 : 76, yB = q.st === 'main' ? (q.sd === 'n' ? 134 : 192) : (q.sd === 'n' ? 24 : 92), h = q.st === 'main' ? (q.sd === 'n' ? 34 : 42) : (q.sd === 'n' ? 42 : 34);   // the middle blocks hold two buildings back to back
        if (L[i]) { const k = PLACES.indexOf(L[i]); s += `<g data-tap="${i}"><rect ${K('#222', 1.5)} fill="${PCOL[k]}" x="${x}" y="${yB}" width="${w}" height="${h}" rx="3"/><path ${K('#222', 1.2)} fill="#fff" d="M${x + w / 2 - 5} ${q.sd === 'n' ? yB + h : yB}v${q.sd === 'n' ? -12 : 12}h10v${q.sd === 'n' ? 12 : -12}"/>` + T(x + w / 2, yB + 16, L[i].includes(' ') ? L[i].split(' ')[0] : L[i], { size: w < 50 && L[i].length > 7 ? 6 : 7.5, w: 800, fill: k === 15 ? '#fff' : '#222' }) + (L[i].includes(' ') ? T(x + w / 2, yB + 25, L[i].split(' ').slice(1).join(' '), { size: w < 50 ? 6 : 7.5, w: 800, fill: k === 15 ? '#fff' : '#222' }) : '') + '</g>'; }
        else s += `<rect fill="#C7E3BE" x="${x}" y="${yB}" width="${w}" height="${h}" rx="3"/>`; });
      s += `<circle fill="#E5484D" stroke="#fff" stroke-width="2" cx="160" cy="232" r="6"/>` + T(150, 236, 'You are here', { a: 'end', size: 8, w: 800, fill: '#E5484D' });
      const R = route(L, p.dest), q = PLOTS[p.dest], bx = COLX[q.c] + (q.c === 0 ? 0 : 4), bw = q.c === 0 || q.c === 3 ? 42 : 76, by = q.st === 'main' ? (q.sd === 'n' ? 134 : 192) : (q.sd === 'n' ? 24 : 92), bh = (q.st === 'main') === (q.sd === 'n') ? 34 : 42;
      return s + ANS(`<path ${K('#E5484D', 4)} fill="none" stroke-dasharray="7 5" d="M${R.pts.map(q => q.join(' ')).join('L')}"/><rect ${K('#E5484D', 4)} fill="none" x="${bx - 3}" y="${by - 3}" width="${bw + 6}" height="${bh + 6}" rx="6"/>`); } });

  /* ---- prepositions: where is the object? ---- */
  const OBJ = ['ball', 'teddy', 'book', 'bag', 'apple', 'banana', 'hat', 'shoes', 'doll', 'car', 'kite', 'egg', 'milk', 'bread', 'pencil', 'crayon', 'duck', 'blocks', 'socks', 'coat'];
  const REL = { box: ['in', 'on', 'under', 'next to', 'behind', 'in front of'], table: ['on', 'under', 'next to', 'behind', 'in front of'], chair: ['on', 'under', 'next to', 'behind', 'in front of'], bed: ['on', 'under', 'next to', 'in'] };
  family({ id: 'e-prepositions', subject: 'ESL', stages: [1, 2, 3], title: { en: 'Where is it? (in, on, under …)', vi: 'Ở đâu? (in, on, under …)' }, context: { en: 'a room', vi: 'trong phòng' }, action: { en: 'say where things are', vi: 'nói vị trí đồ vật' }, topic: 'prepositions my room',
    interact: { kind: 'choice', prompt: p => `Where is the ${p.o}?`, answer: p => `${p.rel} the ${p.ref}`, options: ['in', 'on', 'under', 'next to', 'behind', 'in front of'] },
    *space() { for (const ref of Object.keys(REL)) for (const rel of REL[ref]) for (const o of OBJ) yield { o, ref, rel }; },
    key: p => `${p.o}-${p.rel.replace(/ /g, '_')}-${p.ref}`, alt: p => `A ${p.o} and a ${p.ref}`, purpose: p => `The ${p.o} is ${p.rel} the ${p.ref}.`,
    draw(p) { const rx = 100, ry = 70, rs = 130, os = 64; let o = { in: [rx + 33, ry - 4], on: [rx + 33, ry - 34], under: [rx + 33, ry + rs - 54], 'next to': [rx + rs + 6, ry + rs - 70], behind: [rx + 62, ry - 6], 'in front of': [rx + 20, ry + rs - 40] }[p.rel];
      const ref = art(p.ref, rx, ry, rs), ob = art(p.o, o[0], o[1], os);
      const floor = `<path ${K('#C98B2B', 3)} d="M10 ${ry + rs - 6}H310"/>`;
      return floor + (p.rel === 'behind' || p.rel === 'in' || p.rel === 'under' ? ob + ref : ref + ob) + ANS(T(160, 230, `${p.rel} the ${p.ref}`, { size: 13, fill: '#E5484D', w: 800 })); } });

  /* ---- calendars: what day is it? ---- */
  const MON = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'], DL = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31], WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'];
  const ord = d => d + (d % 10 === 1 && d !== 11 ? 'st' : d % 10 === 2 && d !== 12 ? 'nd' : d % 10 === 3 && d !== 13 ? 'rd' : 'th');
  family({ id: 'e-calendar', subject: 'ESL', stages: [2, 3, 4, 5], title: { en: 'Days and dates on a calendar', vi: 'Thứ và ngày trên lịch' }, context: { en: 'dates', vi: 'ngày tháng' }, action: { en: 'find the day of a date', vi: 'tìm thứ của một ngày' }, topic: 'days months dates',
    interact: { kind: 'choice', prompt: p => `What day is ${MON[p.m]} the ${ord(p.d)}?`, answer: p => WD[(p.f + p.d - 1) % 7], options: WD },
    *space() { for (let m = 0; m < 12; m++) for (let f = 0; f < 7; f++) for (let d = 1; d <= DL[m]; d++) yield { m, f, d }; },
    key: p => `${p.m + 1}-${p.f}-${p.d}`, alt: p => `A calendar for ${MON[p.m]}`, purpose: p => `${MON[p.m]} starting on a ${WD[p.f]}: the ${ord(p.d)} is a ${WD[(p.f + p.d - 1) % 7]}.`,
    draw(p) { let s = `<rect ${K()} fill="#fff" x="16" y="8" width="288" height="224" rx="8"/><rect fill="#E5484D" x="17" y="9" width="286" height="30" rx="7"/>` + T(160, 30, MON[p.m], { size: 14, w: 800, fill: '#fff' });
      WD.forEach((w, i) => { s += T(36 + i * 41, 54, w.slice(0, 3), { size: 9, w: 800 }); });
      for (let d = 1; d <= DL[p.m]; d++) { const c = (p.f + d - 1) % 7, r = Math.floor((p.f + d - 1) / 7), x = 36 + c * 41, y = 76 + r * 31; s += T(x, y, d, { size: 12, w: d === p.d ? 800 : 500 }); if (d === p.d) s += `<circle ${K('#3E7BD6', 2.5)} fill="none" cx="${x}" cy="${y - 4}" r="12"/>`; }
      return s + ANS(T(160, 236, WD[(p.f + p.d - 1) % 7], { size: 11, fill: '#E5484D', w: 800 })); } });

  /* ---- prices in a shop ---- */
  const ITEMS = ['apple', 'banana', 'bread', 'milk', 'egg', 'book', 'pencil', 'crayon', 'ball', 'teddy', 'doll', 'car', 'kite', 'hat', 'shoes', 'socks', 'coat', 'bag', 'blocks', 'ruler'];
  family({ id: 'e-prices', subject: 'ESL', stages: [2, 3, 4], title: { en: 'How much is it?', vi: 'Giá bao nhiêu?' }, context: { en: 'a shop', vi: 'cửa hàng' }, action: { en: 'hear and read prices', vi: 'nghe và đọc giá' }, topic: 'shopping numbers',
    interact: { kind: 'input', prompt: p => `How much is the ${p.it}?`, answer: p => price(p.c) },
    *space() { for (const it of ITEMS) for (let c = 5; c <= 500; c += 5) yield { it, c }; },
    key: p => `${p.it}-${p.c}`, alt: p => `A ${p.it} with a price tag`, purpose: p => `The ${p.it} costs ${say(p.c)}.`,
    draw(p) { return art(p.it, 50, 50, 140) + `<path ${K()} fill="#FFD84D" d="M200 70h80l20 30-20 30h-80z"/><circle ${K()} fill="#fff" cx="210" cy="100" r="5"/>` + T(250, 108, price(p.c), { size: 20, w: 800 }) + ANS(T(160, 222, say(p.c), { size: 12, fill: '#E5484D', w: 800 })); } });
  const price = c => c < 100 ? `${c}c` : `$${(c / 100).toFixed(2)}`, say = c => c < 100 ? `${c} cents` : `${Math.floor(c / 100)} dollar${c >= 200 ? 's' : ''}${c % 100 ? ` ${c % 100}` : ''}`;

  /* ---- describing people: who is it? ---- */
  const HAIRC = { black: '#1F1A17', brown: '#6B3E1F', blonde: '#E8C25A', red: '#C0502B', grey: '#A8A8A8' }, TOPC = { red: '#E5484D', blue: '#3E7BD6', green: '#2EAD6B', yellow: '#FFD84D', purple: '#B26BD9', orange: '#F28C28' };
  const PEOPLE = []; for (const hc of Object.keys(HAIRC)) for (const hs of ['short', 'long', 'curly']) for (const gl of [0, 1]) for (const hat of [0, 1]) for (const top of Object.keys(TOPC)) PEOPLE.push({ hc, hs, gl, hat, top });
  const person = (q, x, y, s = 1) => { const hair = HAIRC[q.hc]; return `<g transform="translate(${x} ${y}) scale(${s})">
    ${q.hs === 'long' ? `<path fill="${hair}" d="M-24 -40q0-30 24-30t24 30v44h-48z"/>` : ''}<path ${K()} fill="${TOPC[q.top]}" d="M-30 70v-40q0-16 16-16h28q16 0 16 16v40z"/><circle ${K()} fill="#F6CFA8" cx="0" cy="-30" r="24"/>
    ${q.hs === 'short' ? `<path fill="${hair}" d="M-24 -34q2-26 24-26t24 26q-10-10-24-10t-24 10z"/>` : q.hs === 'curly' ? [...Array(7)].map((_, i) => `<circle fill="${hair}" cx="${-21 + i * 7}" cy="${-50 + Math.abs(i - 3) * 3}" r="8"/>`).join('') : `<path fill="${hair}" d="M-24 -34q2-26 24-26t24 26q-10-10-24-10t-24 10z"/>`}
    <circle fill="#222" cx="-8" cy="-30" r="2.5"/><circle fill="#222" cx="8" cy="-30" r="2.5"/><path ${K('#222', 2)} fill="none" d="M-7 -18q7 5 14 0"/>
    ${q.gl ? `<g ${K('#222', 2)} fill="none"><circle cx="-9" cy="-30" r="7"/><circle cx="9" cy="-30" r="7"/><path d="M-2 -30h4"/></g>` : ''}${q.hat ? `<path ${K()} fill="#2F3B57" d="M-26 -48h52l-6-6q-4-14-20-14t-20 14z"/>` : ''}</g>`; };
  const desc = q => `This person has ${q.hs} ${q.hc} hair${q.gl ? ', glasses' : ''}${q.hat ? ', a hat' : ''} and a ${q.top} top.`;
  family({ id: 'e-describe', subject: 'ESL', stages: [2, 3, 4], title: { en: 'Describe people: who is it?', vi: 'Tả người: đó là ai?' }, context: { en: 'people', vi: 'con người' }, action: { en: 'match a description', vi: 'ghép với lời tả' }, topic: 'describing people appearance',
    interact: { kind: 'tap', prompt: p => p.line ? desc(PEOPLE[p.t]) + ' Who is it?' : 'Describe this person.', answer: p => p.line ? lineup(p).indexOf(p.t) : desc(PEOPLE[p.t]) },
    *space() { for (let t = 0; t < PEOPLE.length; t++) yield { t, line: 0 }; for (let seed = 1; seed <= 2000; seed++) { const r = rnd(seed * 131), t = Math.floor(r() * PEOPLE.length); yield { t, line: seed }; } },
    key: p => p.line ? `L${p.line}` : `P${p.t}`, alt: () => 'People', purpose: p => p.line ? `Find the person: ${desc(PEOPLE[p.t])} Three others differ in one detail each.` : desc(PEOPLE[p.t]),
    draw(p) { if (!p.line) return person(PEOPLE[p.t], 160, 120, 1.6) + ANS(T(160, 236, desc(PEOPLE[p.t]), { size: 9, fill: '#E5484D', w: 800 }));
      const L = lineup(p); return L.map((i, k) => person(PEOPLE[i], 45 + k * 77, 110, 1) + T(45 + k * 77, 200, 'ABCD'[k], { size: 14, w: 800 })).join('') + ANS(`<rect ${K('#E5484D', 3)} fill="none" x="${45 + L.indexOf(p.t) * 77 - 36}" y="30" width="72" height="182" rx="10"/>`); } });
  // three look-alikes, each different from the target in exactly one detail, in a seeded order
  function lineup(p) { const q = PEOPLE[p.t], r = rnd(p.line * 977), keys = ['hc', 'hs', 'gl', 'hat', 'top'], opts = { hc: Object.keys(HAIRC), hs: ['short', 'long', 'curly'], gl: [0, 1], hat: [0, 1], top: Object.keys(TOPC) }, out = [p.t];
    while (out.length < 4) { const k = keys[Math.floor(r() * 5)], v = opts[k].filter(x => x !== q[k])[Math.floor(r() * (opts[k].length - 1))], c = Object.assign({}, q, { [k]: v }), i = PEOPLE.findIndex(z => keys.every(kk => z[kk] === c[kk])); if (!out.includes(i)) out.push(i); }
    for (let i = 3; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [out[i], out[j]] = [out[j], out[i]]; } return out; }

  /* ---- how many? counting and plurals ---- */
  family({ id: 'e-howmany', subject: 'ESL', stages: [1, 2], title: { en: 'How many? Numbers and plurals', vi: 'Bao nhiêu? Số và số nhiều' }, context: { en: 'toys and food', vi: 'đồ chơi, đồ ăn' }, action: { en: 'count and say the plural', vi: 'đếm và nói số nhiều' }, topic: 'numbers',
    interact: { kind: 'input', prompt: p => `How many ${p.o === 'shoes' || p.o === 'socks' || p.o === 'blocks' ? 'pairs of ' + p.o : p.o + 's'}?`, answer: p => p.n },
    *space() { for (const o of OBJ) for (let n = 1; n <= 10; n++) yield { o, n }; },
    key: p => `${p.o}-${p.n}`, alt: p => `${p.n} ${p.o}`, purpose: p => `Count ${p.n} ${p.o}${p.n > 1 ? '(s)' : ''}: “There ${p.n > 1 ? 'are' : 'is'} ${p.n} …”.`,
    draw(p) { const cols = p.n > 5 ? 5 : p.n, rows = Math.ceil(p.n / 5), s = 56; let g = ''; for (let i = 0; i < p.n; i++) g += art(p.o, 160 - cols * s / 2 + (i % 5) * s, 120 - rows * s / 2 + Math.floor(i / 5) * s, s); return g + ANS(T(300, 232, p.n, { a: 'end', size: 16, fill: '#E5484D', w: 800 })); } });
})();
