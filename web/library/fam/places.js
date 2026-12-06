/* Bối cảnh và cảnh lắp ghép. Places drawn by CamDay (classroom, canteen, kitchen, living room, park, playground, market,
   street, farm, beach, forest, snowy hill), each outdoor place at a time of day and in a weather – what the listening and
   reading texts talk about ("It was a rainy evening in the park"). Scenes put CamDay people and animals into a place,
   each doing something that fits it; the question "Who is …?" is answered by tapping a person (data-tap). */
(function () {
  const { family, part, K, ANS, T, anim } = CamKho;
  const PL = {
    classroom: { en: 'classroom', vi: 'lớp học', inside: 1, acts: ['read', 'write', 'raise', 'sit', 'point', 'clap', 'stand'] },
    canteen: { en: 'school canteen', vi: 'căng tin', inside: 1, acts: ['eat', 'drink', 'tray', 'sit', 'wave', 'stand', 'walk'] },
    kitchen: { en: 'kitchen', vi: 'nhà bếp', inside: 1, acts: ['eat', 'drink', 'stand', 'point', 'phone', 'wave'] },
    living: { en: 'living room', vi: 'phòng khách', inside: 1, acts: ['read', 'sit', 'phone', 'clap', 'stand', 'wave'] },
    library: { en: 'library', vi: 'thư viện', inside: 1, acts: ['read', 'write', 'sit', 'point', 'stand', 'walk'] },
    park: { en: 'park', vi: 'công viên', acts: ['walk', 'run', 'jump', 'wave', 'sit', 'eat', 'phone'], animals: ['dog', 'duck', 'sparrow', 'rabbit'] },
    playground: { en: 'playground', vi: 'sân chơi', acts: ['run', 'jump', 'clap', 'wave', 'point', 'walk'], animals: ['dog', 'sparrow'] },
    market: { en: 'market', vi: 'chợ', acts: ['walk', 'point', 'phone', 'stand', 'eat', 'drink'], animals: ['cat', 'sparrow'] },
    street: { en: 'street', vi: 'đường phố', acts: ['walk', 'run', 'wave', 'phone', 'point', 'stand'], animals: ['dog', 'cat', 'sparrow'] },
    farm: { en: 'farm', vi: 'nông trại', acts: ['walk', 'point', 'wave', 'stand', 'run'], animals: ['cow', 'sheep', 'hen', 'pig', 'horse', 'duck', 'goat'] },
    beach: { en: 'beach', vi: 'bãi biển', acts: ['run', 'jump', 'sit', 'drink', 'wave', 'walk'], animals: ['sparrow', 'dog'] },
    forest: { en: 'forest', vi: 'khu rừng', acts: ['walk', 'point', 'stand', 'run'], animals: ['deer', 'fox', 'rabbit', 'owl', 'bear'] },
    snow: { en: 'snowy hill', vi: 'đồi tuyết', acts: ['walk', 'run', 'jump', 'wave', 'point'], animals: ['rabbit', 'fox', 'dog'] } };
  const TIME = { morning: ['in the morning', 'buổi sáng', '#CFE9FF'], afternoon: ['in the afternoon', 'buổi chiều', '#FFE3A8'], evening: ['in the evening', 'buổi tối', '#F2A65A'], night: ['at night', 'ban đêm', '#24305A'] };
  const WEA = { sunny: ['sunny', 'nắng'], cloudy: ['cloudy', 'nhiều mây'], rainy: ['rainy', 'mưa'], windy: ['windy', 'gió'] };
  const sky = (time, w) => { const [, , c] = TIME[time]; let s = `<rect width="320" height="240" fill="${w === 'rainy' || w === 'cloudy' ? ({ morning: '#B8C3D3', afternoon: '#CFC6AE', evening: '#8E86A6', night: '#1B2238' })[time] : c}"/>`;   // grey skies still show the time of day
    if (time === 'night') s += [[30, 20], [80, 40], [140, 16], [210, 30], [290, 24], [250, 50]].map(([x, y]) => `<circle fill="#fff" cx="${x}" cy="${y}" r="1.6"/>`).join('') + (w === 'sunny' ? `<path fill="#F4F1D8" d="M280 30a16 16 0 1 0 0 30a12 12 0 1 1 0-30z"/>` : '');
    else if (w === 'sunny') s += `<circle fill="#FFD84D" stroke="#F2B705" stroke-width="3" cx="${time === 'morning' ? 50 : time === 'evening' ? 270 : 160}" cy="${time === 'afternoon' ? 30 : 60}" r="18"/>`;
    if (w === 'cloudy' || w === 'rainy') s += [[60, 36], [170, 28], [270, 42]].map(([x, y]) => `<path fill="${time === 'night' ? '#3A4466' : '#fff'}" stroke="#8E9AAF" stroke-width="1.5" d="M${x - 30} ${y + 10}q-6-14 10-14q4-14 22-10q14-8 22 6q16 0 12 18z"/>`).join('');
    return s; };
  const rain = () => `<g>${anim('translate', '0 0;-6 20;0 0', .6)}${[...Array(26)].map((_, i) => `<path stroke="#5F86C9" stroke-width="1.6" d="M${(i * 37) % 320} ${(i * 53) % 200}l-3 10"/>`).join('')}</g>`;
  const windy = () => `<g>${anim('translate', '-10 0;10 0;-10 0', 1.4)}<path fill="none" stroke="#9BB0CC" stroke-width="2.5" stroke-linecap="round" d="M20 70h70q10 0 10-8M120 100h90q10 0 10 8M200 60h60"/></g>`;
  function place(pl, time = 'morning', w = 'sunny') {
    const P = PL[pl]; let s = '';
    if (P.inside) {
      const wall = { classroom: '#F6E3C0', canteen: '#E7F4E0', kitchen: '#FFF1D6', living: '#F3E4F2', library: '#E8EEF8' }[pl];
      s += `<rect width="320" height="170" fill="${wall}"/><rect y="170" width="320" height="70" fill="${pl === 'canteen' ? '#D6DEE8' : '#E0B98A'}"/><path stroke="#B08A5A" stroke-width="2" d="M0 170h320"/>`;
      s += `<rect ${K()} fill="${time === 'night' ? '#24305A' : TIME[time][2]}" x="236" y="24" width="64" height="56"/><path ${K('#222', 2)} d="M268 24v56M236 52h64"/>`;
      if (pl === 'classroom') s += `<rect ${K()} fill="#2F5D4E" x="20" y="24" width="150" height="80" rx="3"/><text x="95" y="68" text-anchor="middle" font-family="Lexend,Arial" font-weight="700" font-size="18" fill="#fff">Monday</text><rect ${K()} fill="#C98B2B" x="40" y="150" width="70" height="10"/><rect ${K()} fill="#C98B2B" x="200" y="150" width="70" height="10"/>`;
      if (pl === 'canteen') s += `<rect ${K()} fill="#9AA3B2" x="10" y="90" width="140" height="40"/><rect ${K()} fill="#fff" x="10" y="80" width="140" height="10"/>${[30, 60, 90, 120].map(x => `<ellipse ${K('#222', 1.5)} fill="#F28C28" cx="${x}" cy="78" rx="10" ry="4"/>`).join('')}<rect ${K()} fill="#C98B2B" x="166" y="104" width="54" height="24"/><text x="193" y="120" text-anchor="middle" font-family="Lexend,Arial" font-weight="700" font-size="9" fill="#fff">TRAYS</text><rect ${K()} fill="#7FC8F8" x="190" y="150" width="110" height="10"/>`;
      if (pl === 'kitchen') s += `<rect ${K()} fill="#fff" x="20" y="110" width="80" height="60"/><circle ${K('#222', 2)} fill="#555" cx="40" cy="104" r="6"/><circle ${K('#222', 2)} fill="#555" cx="70" cy="104" r="6"/><rect ${K()} fill="#7FC8F8" x="110" y="96" width="50" height="74"/><rect ${K()} fill="#C98B2B" x="20" y="40" width="140" height="30"/><rect ${K()} fill="#C98B2B" x="186" y="150" width="90" height="10"/>`;
      if (pl === 'living') s += `<path ${K()} fill="#B26BD9" d="M20 170v-50q0-10 10-10h120q10 0 10 10v50zM30 140h120v20H30z"/><rect ${K()} fill="#2F3B57" x="180" y="96" width="60" height="40" rx="3"/><rect ${K()} fill="#C98B2B" x="184" y="136" width="52" height="34"/><circle ${K()} fill="#FFD84D" cx="80" cy="40" r="10"/><path ${K('#222', 2)} d="M80 30V6"/>`;
      if (pl === 'library') s += [0, 1, 2].map(i => `<rect ${K()} fill="#8A5A3B" x="${16 + i * 70}" y="30" width="60" height="140"/>${[0, 1, 2, 3].map(r => [...Array(6)].map((_, k) => `<rect fill="${['#E5484D', '#3E7BD6', '#2EAD6B', '#FFD84D', '#B26BD9', '#F28C28'][(k + r + i) % 6]}" x="${20 + i * 70 + k * 9}" y="${38 + r * 32}" width="7" height="26"/>`).join('')).join('')}`).join('');
      return s; }
    s += sky(time, w);
    const ground = { park: '#9BD36B', playground: '#9BD36B', market: '#D6C3A5', street: '#B8B8B8', farm: '#A7D46F', beach: '#F2DDA4', forest: '#6FAF55', snow: '#F4F8FF' }[pl];
    s += `<path fill="${ground}" d="M0 150q160-20 320 0v90H0z"/>`;
    if (pl === 'beach') s += `<path fill="#4FA3E0" d="M0 130h320v26q-160-10-320 0z"/><path fill="none" stroke="#fff" stroke-width="2" d="M0 150q20-6 40 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0"/><path ${K()} fill="#E5484D" d="M250 150l30-40 30 40z"/><path ${K('#222', 3)} d="M280 150v60"/>`;
    if (pl === 'park' || pl === 'forest') s += [[30, 120], [100, 110], [290, 118], ...(pl === 'forest' ? [[200, 108], [150, 116], [250, 104]] : [])].map(([x, y]) => `<path ${K('#6B3E1F', 6)} d="M${x} ${y + 40}v-30"/><circle ${K()} fill="${pl === 'forest' ? '#2E7D3A' : '#4FA84A'}" cx="${x}" cy="${y}" r="${pl === 'forest' ? 24 : 20}"/>`).join('') + (pl === 'park' ? `<path ${K()} fill="#C98B2B" d="M180 176h70v8h-70zM186 184v14M244 184v14"/><ellipse ${K('#3E7BD6', 2)} fill="#7FC8F8" cx="250" cy="214" rx="40" ry="10"/>` : '');
    if (pl === 'playground') s += `<path ${K('#E5484D', 5)} d="M30 170V110h30v60"/><path ${K()} fill="#FFD84D" d="M60 110l50 60h-12l-42-54z"/><path ${K('#3E7BD6', 4)} d="M220 100h70M226 100v70M284 100v70"/><path ${K('#222', 2)} d="M240 100v40M270 100v40"/><rect ${K('#222', 2)} fill="#F28C28" x="236" y="140" width="38" height="5"/>`;
    if (pl === 'market') s += [0, 1, 2].map(i => `<path ${K()} fill="${['#E5484D', '#2EAD6B', '#3E7BD6'][i]}" d="M${10 + i * 104} 110l8-24h80l8 24z"/><path ${K('#8A5A3B', 4)} d="M${16 + i * 104} 110v50M${108 + i * 104} 110v50"/><rect ${K()} fill="#C98B2B" x="${12 + i * 104}" y="136" width="96" height="12"/>${[0, 1, 2, 3, 4].map(k => `<circle ${K('#222', 1.5)} fill="${['#E5484D', '#FFD84D', '#F28C28', '#9BD36B'][(k + i) % 4]}" cx="${26 + i * 104 + k * 17}" cy="130" r="6"/>`).join('')}`).join('');
    if (pl === 'street') s += `<rect fill="#555" y="190" width="320" height="30"/><path stroke="#fff" stroke-width="3" stroke-dasharray="16 12" d="M0 205h320"/>${[[10, '#F28C28', 'BAKERY'], [116, '#7FC8F8', 'BANK'], [222, '#B26BD9', 'CAFÉ']].map(([x, c, n]) => `<rect ${K()} fill="${c}" x="${x}" y="70" width="88" height="96"/><rect ${K()} fill="#fff" x="${x + 10}" y="80" width="68" height="16"/><text x="${x + 44}" y="92" text-anchor="middle" font-family="Lexend,Arial" font-weight="800" font-size="10" fill="#222">${n}</text><rect ${K()} fill="#2F3B57" x="${x + 32}" y="126" width="24" height="40"/>`).join('')}`;
    if (pl === 'farm') s += `<path ${K()} fill="#E5484D" d="M220 160V100l40-30 40 30v60z"/><rect ${K()} fill="#fff" x="246" y="120" width="28" height="40"/><path ${K('#8A5A3B', 3)} d="M0 176h200M10 166v20M50 166v20M90 166v20M130 166v20M170 166v20"/>`;
    if (pl === 'snow') s += `<path fill="#fff" stroke="#C9D6EA" stroke-width="2" d="M0 120l60-50 50 40 60-60 80 70 70-30v100H0z"/>` + [...Array(18)].map((_, i) => `<circle fill="#fff" cx="${(i * 41) % 320}" cy="${(i * 29) % 140}" r="2.5"/>`).join('');
    if (w === 'rainy') s += rain(); if (w === 'windy') s += windy();
    return s; }
  part('place', { title: 'Place background (13 places)' });

  // places: every place, at every time, in every weather (inside: time only, through the window)
  const PLACES = []; for (const pl of Object.keys(PL)) for (const t of Object.keys(TIME)) for (const w of (PL[pl].inside ? ['sunny'] : Object.keys(WEA))) PLACES.push({ pl, t, w });
  const pdesc = (p, lang = 'en') => lang === 'vi' ? `${PL[p.pl].vi}, ${TIME[p.t][1]}${PL[p.pl].inside ? '' : ', trời ' + WEA[p.w][1]}` : `The ${PL[p.pl].en} ${TIME[p.t][0]}${PL[p.pl].inside ? '' : `, ${WEA[p.w][0]}`}.`;
  family({ id: 'b-place', kind: 'asset', subject: 'Bối cảnh', stages: [1, 2, 3, 4, 5, 6, 7, 8, 9], title: { en: 'Places', vi: 'Bối cảnh' }, context: { en: 'where a text happens', vi: 'nơi diễn ra bài nghe, bài đọc' }, action: { en: 'say where and when', vi: 'nói ở đâu, khi nào' }, topic: 'places time weather',
    *space() { yield* PLACES; }, key: p => `${p.pl}.${p.t}.${p.w}`, describe: pdesc, alt: p => pdesc(p), purpose: p => pdesc(p), words: p => pdesc(p) + ' ' + pdesc(p, 'vi'),
    draw: p => place(p.pl, p.t, p.w) });

  /* scenes: a place with three people doing things that belong there (and an animal outside); who is doing what */
  const rnd = s => () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
  const ROLES = ['girl', 'boy', 'woman', 'man', 'grandma', 'grandpa'], TOPS = ['red', 'blue', 'green', 'yellow', 'purple', 'orange'];
  const HAIRS = ['short', 'long', 'curly', 'ponytail', 'spiky', 'bun'], HC = ['black', 'brown', 'blonde', 'red', 'grey'];
  const ACTW = { stand: 'standing', wave: 'waving', point: 'pointing', walk: 'walking', run: 'running', jump: 'jumping', sit: 'sitting', raise: 'putting up a hand', clap: 'clapping', read: 'reading', write: 'writing', eat: 'eating', drink: 'drinking', tray: 'carrying a tray', phone: 'talking on the phone' };
  function cast(p) { const P = PL[p.pl], r = rnd(p.seed * 7907 + Object.keys(PL).indexOf(p.pl) * 131), pick = a => a[Math.floor(r() * a.length)], acts = P.acts.slice(), out = [];
    for (let i = 0; i < 3; i++) { const act = acts.splice(Math.floor(r() * acts.length), 1)[0]; const role = pick(p.pl === 'classroom' || p.pl === 'playground' || p.pl === 'canteen' ? ['girl', 'boy', 'girl', 'boy', 'woman', 'man'] : ROLES);
      out.push({ role, hair: pick(HAIRS), hairc: role.startsWith('grand') ? 'grey' : pick(HC.slice(0, 4)), face: pick(['happy', 'happy', 'laughing', 'thinking', 'surprised', 'tired']), act, top: TOPS[(i * 2 + Math.floor(r() * 2)) % 6], extra: pick(['none', 'none', 'glasses', 'hat', 'backpack']) }); }
    const an = P.animals ? { sp: pick(P.animals), a: pick(['stand', 'walk', 'eat', 'sleep']) } : null; return { people: out, an, ask: Math.floor(r() * 3) }; }
  const sdesc = (p, lang = 'en') => { const C = cast(p); return lang === 'vi' ? `${PL[p.pl].vi}, ${TIME[p.t][1]}: ${C.people.map(q => `${({ girl: 'bé gái', boy: 'bé trai', woman: 'cô', man: 'chú', grandma: 'bà', grandpa: 'ông' })[q.role]} áo ${q.top}`).join(', ')}` :
    `In the ${PL[p.pl].en} ${TIME[p.t][0]}: ${C.people.map(q => `a ${q.role} in a ${q.top} top is ${ACTW[q.act]}`).join('; ')}${C.an ? `; a ${C.an.sp} is there too` : ''}.`; };
  const SCENES = []; for (const pl of Object.keys(PL)) for (const t of ['morning', 'afternoon', 'evening']) for (let seed = 1; seed <= 400; seed++) SCENES.push({ pl, t, w: PL[pl].inside ? 'sunny' : Object.keys(WEA)[seed % 4], seed });
  family({ id: 'c-scene', subject: 'ESL', stages: [1, 2, 3, 4, 5, 6], title: { en: 'Who is doing what? (place scenes)', vi: 'Ai đang làm gì? (cảnh lắp ghép)' }, context: { en: 'people in a place', vi: 'người ở một nơi' }, action: { en: 'find the person by the action', vi: 'tìm người theo hành động' }, topic: 'present continuous actions places describing people',
    interact: { kind: 'tap', prompt: p => { const C = cast(p), q = C.people[C.ask]; return `Who is ${ACTW[q.act]}? Tap the person.`; }, answer: p => cast(p).ask },
    *space() { yield* SCENES; }, key: p => `${p.pl}.${p.t}.${p.w}.${p.seed}`, describe: sdesc, alt: p => sdesc(p), purpose: p => sdesc(p),
    draw(p) { const C = cast(p); let s = place(p.pl, p.t, p.w);
      if (C.an && window.CamKho.FAM['r-animal']) { const A = CamKho.FAM['r-animal'], ap = A.match(C.an.sp); if (ap) { const q = Object.assign({}, ap, { a: C.an.a }); s += `<g transform="translate(250 150) scale(.42)">${A.draw(q).replace(/<path stroke="#D8CFBF"[^>]*\/>/, '')}</g>`; } }
      C.people.forEach((q, i) => { s += `<g data-tap="${i}">${CamRig.person(q, 60 + i * 95, 212, .62, (p.seed + i) % 4)}</g>`; });
      const q = C.people[C.ask]; return s + ANS(`<rect fill="none" stroke="#E5484D" stroke-width="4" rx="10" x="${60 + C.ask * 95 - 34}" y="110" width="68" height="124"/>` + T(160, 18, `${q.role} – ${ACTW[q.act]}`, { size: 12, fill: '#E5484D', w: 800 })); } });
})();
