/* Hình rời: animals. Three CamDay body plans – four legs, bird, and a few of their own (fish, frog, snake, turtle,
   butterfly, bee) – each species set by its proportions, ears, tail, pattern and colours. An action moves the body
   (head down to eat or drink, lying to sleep, legs apart to run …) and plays a small movement. Baby animals are drawn
   with a bigger head, shorter legs and a shorter body. Every picture has its words (en/vi), e.g. "a baby cow eating". */
(function () {
  const { family, part, K, anim } = CamKho;
  part('quadruped', { title: 'Four-legged animal body plan' }); part('bird', { title: 'Bird body plan' }); part('critter', { title: 'Fish, frog, snake, turtle, butterfly, bee' });
  // species: plan, body [rx, ry], leg length, neck, head r, ears, tail, pattern, colours [body, pattern/second, nose], en, vi, baby word
  const Q = {
    cat: { b: [34, 18], leg: 22, neck: 6, hr: 15, ear: 'point', tail: 'thin', col: { ginger: ['#F28C28', '#C9661A'], black: ['#2B2B2B', '#555'], grey: ['#9C9C9C', '#6F6F6F'], white: ['#F4F4F4', '#D8D8D8'] }, pat: 'stripes', en: 'cat', vi: 'con mèo', baby: 'kitten', bvi: 'mèo con' },
    dog: { b: [38, 20], leg: 26, neck: 10, hr: 16, ear: 'floppy', tail: 'thin', col: { brown: ['#A0663A', '#6B3E1F'], black: ['#2B2B2B', '#555'], white: ['#F4F4F4', '#C98B2B'], golden: ['#E0A85A', '#B57A2F'] }, pat: 'patch', en: 'dog', vi: 'con chó', baby: 'puppy', bvi: 'chó con' },
    cow: { b: [50, 28], leg: 30, neck: 8, hr: 18, ear: 'horn', tail: 'tuft', col: { 'black and white': ['#F4F4F4', '#2B2B2B'], brown: ['#8A5A3B', '#F4F4F4'] }, pat: 'patch', en: 'cow', vi: 'con bò', baby: 'calf', bvi: 'bê con' },
    horse: { b: [48, 24], leg: 42, neck: 26, hr: 15, ear: 'point', tail: 'bushy', mane: 1, col: { brown: ['#8A5A3B', '#3B2416'], white: ['#F4F4F4', '#B5B5B5'], black: ['#2B2B2B', '#555'] }, pat: 'none', en: 'horse', vi: 'con ngựa', baby: 'foal', bvi: 'ngựa con' },
    sheep: { b: [40, 26], leg: 20, neck: 6, hr: 13, ear: 'floppy', tail: 'short', wool: 1, col: { white: ['#F4F1E6', '#2B2B2B'], black: ['#3A3A3A', '#2B2B2B'] }, pat: 'none', en: 'sheep', vi: 'con cừu', baby: 'lamb', bvi: 'cừu con' },
    pig: { b: [40, 26], leg: 16, neck: 2, hr: 17, ear: 'point', tail: 'curly', snout: 1, col: { pink: ['#F7B2C4', '#E58FA8'], spotted: ['#F7B2C4', '#3B2416'] }, pat: 'spots', en: 'pig', vi: 'con lợn', baby: 'piglet', bvi: 'lợn con' },
    goat: { b: [36, 20], leg: 28, neck: 14, hr: 13, ear: 'horn', tail: 'short', beard: 1, col: { white: ['#F4F4F4', '#C9C9C9'], brown: ['#A0663A', '#F4F4F4'] }, pat: 'none', en: 'goat', vi: 'con dê', baby: 'kid', bvi: 'dê con' },
    rabbit: { b: [26, 18], leg: 12, neck: 4, hr: 13, ear: 'long', tail: 'puff', col: { white: ['#F4F4F4', '#F49AC1'], brown: ['#A0663A', '#F4F4F4'], grey: ['#9C9C9C', '#F4F4F4'] }, pat: 'none', en: 'rabbit', vi: 'con thỏ', baby: 'bunny', bvi: 'thỏ con' },
    mouse: { b: [20, 12], leg: 8, neck: 2, hr: 10, ear: 'round', tail: 'thin', col: { grey: ['#9C9C9C', '#F49AC1'], brown: ['#A0663A', '#F49AC1'] }, pat: 'none', en: 'mouse', vi: 'con chuột', baby: 'baby mouse', bvi: 'chuột con' },
    lion: { b: [46, 24], leg: 28, neck: 8, hr: 18, ear: 'round', tail: 'tuft', mane: 2, col: { golden: ['#E0A85A', '#8A4B1F'] }, pat: 'none', en: 'lion', vi: 'con sư tử', baby: 'cub', bvi: 'sư tử con' },
    tiger: { b: [48, 24], leg: 28, neck: 8, hr: 17, ear: 'round', tail: 'thin', col: { orange: ['#F28C28', '#2B2B2B'], white: ['#F4F4F4', '#2B2B2B'] }, pat: 'stripes', en: 'tiger', vi: 'con hổ', baby: 'cub', bvi: 'hổ con' },
    elephant: { b: [56, 36], leg: 32, neck: 2, hr: 24, ear: 'big', tail: 'thin', trunk: 1, col: { grey: ['#9AA3B2', '#7A8494'] }, pat: 'none', en: 'elephant', vi: 'con voi', baby: 'calf', bvi: 'voi con' },
    giraffe: { b: [40, 22], leg: 46, neck: 54, hr: 12, ear: 'horn', tail: 'tuft', col: { yellow: ['#F2C14E', '#A0663A'] }, pat: 'patch', en: 'giraffe', vi: 'con hươu cao cổ', baby: 'calf', bvi: 'hươu cao cổ con' },
    zebra: { b: [44, 24], leg: 38, neck: 20, hr: 14, ear: 'point', tail: 'tuft', mane: 1, col: { white: ['#F4F4F4', '#2B2B2B'] }, pat: 'stripes', en: 'zebra', vi: 'con ngựa vằn', baby: 'foal', bvi: 'ngựa vằn con' },
    bear: { b: [46, 30], leg: 22, neck: 6, hr: 19, ear: 'round', tail: 'short', col: { brown: ['#6B3E1F', '#A0663A'], black: ['#2B2B2B', '#8A5A3B'], white: ['#F4F1E6', '#C9C2A8'] }, pat: 'none', en: 'bear', vi: 'con gấu', baby: 'cub', bvi: 'gấu con' },
    fox: { b: [34, 16], leg: 22, neck: 8, hr: 14, ear: 'point', tail: 'bushy', col: { red: ['#E06A2B', '#F4F4F4'] }, pat: 'none', en: 'fox', vi: 'con cáo', baby: 'cub', bvi: 'cáo con' },
    deer: { b: [40, 20], leg: 38, neck: 22, hr: 13, ear: 'antler', tail: 'short', col: { brown: ['#B5793F', '#F4F4F4'] }, pat: 'spots', en: 'deer', vi: 'con hươu', baby: 'fawn', bvi: 'hươu con' },
    camel: { b: [46, 22], leg: 44, neck: 26, hr: 13, ear: 'round', tail: 'tuft', hump: 1, col: { sand: ['#D9B07A', '#A97E46'] }, pat: 'none', en: 'camel', vi: 'con lạc đà', baby: 'calf', bvi: 'lạc đà con' } };
  const B = {
    hen: { col: { brown: ['#A0663A', '#E5484D'], white: ['#F4F4F4', '#E5484D'] }, en: 'hen', vi: 'con gà mái', baby: 'chick', bvi: 'gà con', comb: 1, leg: 16 },
    duck: { col: { white: ['#F4F4F4', '#F28C28'], brown: ['#A0663A', '#2EAD6B'] }, en: 'duck', vi: 'con vịt', baby: 'duckling', bvi: 'vịt con', flat: 1, leg: 12 },
    owl: { col: { brown: ['#8A5A3B', '#E0A85A'], white: ['#F4F4F4', '#C9C9C9'] }, en: 'owl', vi: 'con cú', baby: 'owlet', bvi: 'cú con', owl: 1, leg: 8 },
    parrot: { col: { green: ['#2EAD6B', '#E5484D'], red: ['#E5484D', '#FFD84D'], blue: ['#3E7BD6', '#FFD84D'] }, en: 'parrot', vi: 'con vẹt', baby: 'chick', bvi: 'vẹt con', hook: 1, leg: 10 },
    penguin: { col: { black: ['#2B2B2B', '#F4F4F4'] }, en: 'penguin', vi: 'chim cánh cụt', baby: 'chick', bvi: 'chim cánh cụt con', peng: 1, leg: 6 },
    eagle: { col: { brown: ['#6B3E1F', '#F4F4F4'] }, en: 'eagle', vi: 'con đại bàng', baby: 'eaglet', bvi: 'đại bàng con', hook: 1, leg: 12 },
    sparrow: { col: { brown: ['#A0663A', '#E8D3B5'] }, en: 'bird', vi: 'con chim', baby: 'baby bird', bvi: 'chim non', leg: 10 } };
  const QACT = { stand: ['standing', 'đứng'], walk: ['walking', 'đi'], run: ['running', 'chạy'], eat: ['eating', 'ăn'], drink: ['drinking', 'uống nước'], sleep: ['sleeping', 'ngủ'], sit: ['sitting', 'ngồi'], jump: ['jumping', 'nhảy'] };
  const BACT = { stand: ['standing', 'đứng'], walk: ['walking', 'đi'], fly: ['flying', 'bay'], eat: ['pecking at food', 'mổ thức ăn'], drink: ['drinking', 'uống nước'], sleep: ['sleeping', 'ngủ'], sing: ['singing', 'hót'], swim: ['swimming', 'bơi'] };
  const eye = (x, y, shut, r = 2.8) => shut ? `<path ${K('#222', 2)} fill="none" d="M${x - 4} ${y}q4 3 8 0"/>` : `<circle fill="#222" cx="${x}" cy="${y}" r="${r}"/><circle fill="#fff" cx="${x + 1}" cy="${y - 1}" r="${r * .35}"/>`;
  const zz = (x, y) => `<g><text x="${x}" y="${y}" font-family="Lexend,Arial" font-weight="800" font-size="14" fill="#3E7BD6">z<tspan font-size="10" dy="-8">z</tspan></text>${anim('translate', '0 0;4 -6;0 0', 2)}</g>`;
  const food = (x, y) => `<path ${K('#2EAD6B', 3)} fill="none" d="M${x - 10} ${y}l2-10M${x - 3} ${y}l1-13M${x + 4} ${y}l-1-11M${x + 10} ${y}l-2-9"/>`;
  const water = (x, y) => `<ellipse ${K('#3E7BD6', 2)} fill="#7FC8F8" cx="${x}" cy="${y}" rx="26" ry="6"/>`;
  function quad(sp, colour, act, baby) {
    const S = Q[sp], [c1, c2] = S.col[colour], bs = baby ? .62 : 1, [rx0, ry0] = S.b, rx = rx0 * (baby ? .8 : 1), ry = ry0 * (baby ? .85 : 1), leg = S.leg * (baby ? .75 : 1), hr = S.hr * (baby ? 1.25 : 1), neck = S.neck * (baby ? .7 : 1);
    const sleep = act === 'sleep', sit = act === 'sit', down = act === 'eat' || act === 'drink', run = act === 'run', jump = act === 'jump';
    const gy = 0, by = sleep ? gy - ry * .8 : gy - leg - ry * .7 + (jump ? -18 : 0), hx = rx * .85 + (S.trunk ? 4 : 0), headY = down ? gy - hr * .9 : sleep ? by - ry * .2 : sit ? by - ry - neck - hr * .4 : by - ry * .6 - neck * .9, headX = down ? rx + hr * .6 : rx + neck * .45 + hr * .2;
    let s = '';
    if (act === 'eat') s += food(headX + 6, gy); if (act === 'drink') s += water(headX + 4, gy + 2);
    // tail
    const tx = -rx * .92, ty = by - ry * .2;
    const tail = { thin: `<path ${K(c1 === '#F4F4F4' ? '#222' : c1, 5)} fill="none" d="M${tx} ${ty}q-24 -${sleep ? 4 : 20} -18 -${sleep ? 2 : 34}"/>`, bushy: `<path ${K()} fill="${S.mane ? c2 : c1}" d="M${tx} ${ty}q-34 4 -30 ${run ? -10 : 26}q14 -6 30 -16z"/>`, tuft: `<path ${K(c1 === '#F4F4F4' ? '#222' : '#222', 3)} fill="none" d="M${tx} ${ty}q-12 10 -14 26"/><path ${K()} fill="${c2}" d="M${tx - 18} ${ty + 24}l4 10 6-8z"/>`,
      short: `<circle ${K()} fill="${c1}" cx="${tx}" cy="${ty - 2}" r="6"/>`, curly: `<path ${K('#E58FA8', 3)} fill="none" d="M${tx} ${ty}c-10 -4 -10 -14 -2 -12s2 10 -6 10"/>`, puff: `<circle ${K()} fill="#fff" cx="${tx}" cy="${ty - 4}" r="8"/>` }[S.tail];
    s += `<g>${!sleep && (act === 'stand' || act === 'sit') ? anim('rotate', `0 ${tx} ${ty};-10 ${tx} ${ty};0 ${tx} ${ty}`, 1.4) : ''}${tail}</g>`;
    // legs: back pair darker, then body, then front pair
    const legAt = (x, ang, back) => { const a = ang * Math.PI / 180, x2 = x + Math.sin(a) * leg, y2 = by + ry * .5 + Math.cos(a) * leg; return `<path ${K('#222', 9)} d="M${x} ${by + ry * .3}L${x2.toFixed(1)} ${y2.toFixed(1)}"/><path stroke="${back ? c2 === '#F4F4F4' ? c1 : shade(c1) : c1}" stroke-width="6" stroke-linecap="round" d="M${x} ${by + ry * .3}L${x2.toFixed(1)} ${y2.toFixed(1)}"/>`; };
    const ang = run ? [-35, 30, 35, -30] : act === 'walk' ? [-14, 10, 14, -10] : jump ? [40, 40, -40, -40] : sit ? [60, 60, 0, 0] : [0, 4, -4, 0];
    if (!sleep) { s += legAt(-rx * .55, ang[0], 1) + legAt(rx * .5, ang[2], 1); }
    if (S.hump) s += `<path ${K()} fill="${c1}" d="M${-rx * .5} ${by - ry * .6}q${rx * .5} -${ry * 1.5} ${rx} 0z"/>`;
    s += `<ellipse ${K()} fill="${c1}" cx="0" cy="${by}" rx="${rx}" ry="${ry}"/>`;
    if (S.wool) s += [...Array(9)].map((_, i) => `<circle ${K('#222', 1.5)} fill="${c1}" cx="${(-rx * .75 + (i % 5) * rx * .38).toFixed(1)}" cy="${(by - ry * .45 + Math.floor(i / 5) * ry * .6).toFixed(1)}" r="${(ry * .42).toFixed(1)}"/>`).join('');
    if (S.pat === 'stripes') s += [...Array(5)].map((_, i) => `<path ${K(c2, 3.5)} fill="none" d="M${-rx * .6 + i * rx * .3} ${by - ry * .9}q4 ${ry * .6} 0 ${ry * .9}"/>`).join('');
    if (S.pat === 'patch') s += `<path fill="${c2}" d="M${-rx * .4} ${by - ry * .6}q${rx * .3} -6 ${rx * .35} ${ry * .5}t-${rx * .3} ${ry * .4}q-${rx * .25} -${ry * .2} -${rx * .05} -${ry * .9}z"/><circle fill="${c2}" cx="${rx * .4}" cy="${by + ry * .1}" r="${ry * .35}"/>`;
    if (S.pat === 'spots' && (colour !== 'pink' && sp !== 'deer' || sp === 'deer' && baby || colour === 'spotted')) s += [[-.4, -.3], [.1, -.5], [.4, 0], [-.1, .2], [-.6, .1]].map(([a, b]) => `<circle fill="${c2 === '#E58FA8' ? '#3B2416' : sp === 'deer' ? '#fff' : c2}" cx="${(a * rx).toFixed(1)}" cy="${(by + b * ry).toFixed(1)}" r="${(ry * .16).toFixed(1)}"/>`).join('');
    if (!sleep) { s += legAt(-rx * .35, ang[1], 0) + legAt(rx * .7, ang[3], 0); }
    // neck, head
    if (neck > 4 && !sleep) s += `<path ${K('#222', 13)} d="M${rx * .65} ${by - ry * .4}L${headX - hr * .3} ${headY + hr * .3}"/><path stroke="${c1}" stroke-width="10" stroke-linecap="round" d="M${rx * .65} ${by - ry * .4}L${headX - hr * .3} ${headY + hr * .3}"/>`;
    if (S.mane === 1 && !sleep) s += `<path ${K(S.col[colour][1] === '#B5B5B5' ? '#9C9C9C' : '#2B2B2B', 6)} fill="none" d="M${rx * .6} ${by - ry * .7}L${headX - hr * .5} ${headY - hr * .4}"/>`;
    let h = '';
    if (S.mane === 2) h += [...Array(12)].map((_, i) => { const a = i / 12 * 2 * Math.PI; return `<circle fill="${c2}" stroke="#222" stroke-width="1.5" cx="${(Math.cos(a) * hr * .95).toFixed(1)}" cy="${(Math.sin(a) * hr * .95).toFixed(1)}" r="${(hr * .45).toFixed(1)}"/>`; }).join('');
    const ear = { point: `<path ${K()} fill="${c1}" d="M${-hr * .7} ${-hr * .5}l${hr * .1} -${hr * .8} ${hr * .5} ${hr * .5}zM${hr * .1} ${-hr * .7}l${hr * .4} -${hr * .7} ${hr * .3} ${hr * .9}z"/>`, round: `<circle ${K()} fill="${c1}" cx="${-hr * .6}" cy="${-hr * .75}" r="${hr * .32}"/><circle ${K()} fill="${c1}" cx="${hr * .45}" cy="${-hr * .85}" r="${hr * .32}"/>`,
      floppy: `<path ${K()} fill="${c2 === '#F4F4F4' ? shade(c1) : c2}" d="M${-hr * .8} ${-hr * .5}q-${hr * .5} ${hr * .3} -${hr * .2} ${hr}q${hr * .4} -${hr * .2} ${hr * .5} -${hr * .8}z"/>`, long: `<path ${K()} fill="${c1}" d="M${-hr * .4} ${-hr * .6}q-${hr * .3} -${hr * 1.8} ${hr * .1} -${hr * 1.9}q${hr * .3} ${hr * .9} ${hr * .2} ${hr * 1.8}zM${hr * .15} ${-hr * .6}q${hr * .1} -${hr * 1.8} ${hr * .5} -${hr * 1.7}q${hr * .1} ${hr} -${hr * .2} ${hr * 1.7}z"/>`,
      horn: `<path ${K()} fill="#E8D3B5" d="M${-hr * .5} ${-hr * .7}q-${hr * .3} -${hr * .5} -${hr * .1} -${hr * .8}l${hr * .3} ${hr * .7}zM${hr * .3} ${-hr * .75}q${hr * .1} -${hr * .5} ${hr * .4} -${hr * .7}l-${hr * .1} ${hr * .8}z"/>`,
      antler: `<path ${K('#6B3E1F', 3)} fill="none" d="M${-hr * .3} ${-hr * .8}l-${hr * .3} -${hr * .9}m${hr * .1} ${hr * .4}l-${hr * .4} -${hr * .1}M${hr * .3} ${-hr * .8}l${hr * .3} -${hr * .9}m-${hr * .1} ${hr * .4}l${hr * .4} -${hr * .1}"/>`,
      big: `<path ${K()} fill="${shade(c1)}" d="M${-hr * .3} ${-hr * .6}q-${hr * 1.3} -${hr * .3} -${hr * 1.1} ${hr * .9}q${hr * .5} ${hr * .5} ${hr * .9} 0z"/>` }[S.ear];
    if (!baby || sp !== 'deer') h += ear; else h += { antler: '' }.antler + `<path ${K()} fill="${c1}" d="M${-hr * .7} ${-hr * .5}l${hr * .1} -${hr * .7} ${hr * .5} ${hr * .5}z"/>`;
    h += `<circle ${K()} fill="${c1}" cx="0" cy="0" r="${hr}"/>`;
    if (S.wool) h += `<circle fill="#2B2B2B" cx="${hr * .15}" cy="${hr * .1}" r="${hr * .72}"/>`;
    if (S.snout) h += `<ellipse ${K()} fill="${c2 === '#3B2416' ? '#E58FA8' : c2}" cx="${hr * .7}" cy="${hr * .25}" rx="${hr * .35}" ry="${hr * .28}"/><circle fill="#222" cx="${hr * .62}" cy="${hr * .25}" r="1.6"/><circle fill="#222" cx="${hr * .8}" cy="${hr * .25}" r="1.6"/>`;
    else if (S.trunk) h += `<path ${K('#222', 12)} fill="none" d="M${hr * .8} ${hr * .1}q${hr * .5} ${hr * .5} ${hr * .3} ${down ? hr * 1.4 : hr * 1.2}"/><path stroke="${c1}" stroke-width="9" stroke-linecap="round" fill="none" d="M${hr * .8} ${hr * .1}q${hr * .5} ${hr * .5} ${hr * .3} ${down ? hr * 1.4 : hr * 1.2}"/>`;
    else h += `<ellipse fill="${sp === 'cow' || sp === 'horse' || sp === 'zebra' || sp === 'camel' ? '#F2C7B5' : c1}" stroke="#222" stroke-width="2" cx="${hr * .75}" cy="${hr * .3}" rx="${hr * .4}" ry="${hr * .32}"/><circle fill="#222" cx="${hr * 1.05}" cy="${hr * .2}" r="${hr * .12}"/>`;
    if (S.beard) h += `<path ${K()} fill="#F4F4F4" d="M${hr * .4} ${hr * .7}l${hr * .2} ${hr * .7}l${hr * .2} -${hr * .6}z"/>`;
    h += eye(hr * .25, -hr * .2, sleep, baby ? 3.6 : 2.8);
    if (sp === 'cat' || sp === 'tiger' || sp === 'lion' || sp === 'mouse' || sp === 'rabbit') h += `<path ${K('#222', 1)} fill="none" d="M${hr * .95} ${hr * .35}l${hr * .6} -${hr * .1}M${hr * .95} ${hr * .45}l${hr * .6} ${hr * .15}"/>`;
    const nod = down ? anim('rotate', `0 0 0;8 0 0;0 0 0`, act === 'eat' ? .7 : 1.1) : act === 'stand' ? anim('rotate', '0 0 0;-4 0 0;0 0 0', 2.4) : '';
    s += `<g transform="translate(${headX.toFixed(1)} ${headY.toFixed(1)})"><g>${nod}${h}</g></g>`;
    if (sleep) s += zz(headX + hr, headY - hr - 4);
    const bob = run ? anim('translate', '0 0;0 -4;0 0', .35) : act === 'walk' ? anim('translate', '0 0;0 -2;0 0', .6) : jump ? anim('translate', '0 0;0 -12;0 0', .8) : sleep ? anim('translate', '0 0;0 -1.5;0 0', 2.4) : '';
    return `<g>${bob}${s}</g>`;
  }
  function shade(c) { const n = parseInt(c.slice(1), 16), f = v => Math.max(0, Math.round(v * .78)); return '#' + [n >> 16, (n >> 8) & 255, n & 255].map(f).map(v => v.toString(16).padStart(2, '0')).join(''); }
  function bird(sp, colour, act, baby) {
    const S = B[sp], [c1, c2] = S.col[colour], r = baby ? 18 : 26, hr = baby ? 14 : 13, sleep = act === 'sleep', fly = act === 'fly', swim = act === 'swim', peck = act === 'eat' || act === 'drink', leg = (S.leg || 10) * (baby ? .7 : 1);
    const by = swim ? -8 : fly ? -70 : -leg - r * .8; let s = '';
    if (act === 'eat') s += `<g fill="#E0A85A">${[0, 1, 2, 3].map(i => `<circle cx="${26 + i * 6}" cy="-2" r="2"/>`).join('')}</g>`; if (act === 'drink' || swim) s += water(swim ? 0 : 34, 2);
    if (!fly && !swim && !sleep) s += `<path ${K('#E08A1E', 3)} fill="none" d="M-6 ${by + r * .7}v${leg}l-5 2M-6 ${by + r * .7 + leg}l5 2M6 ${by + r * .7}v${leg}l-5 2M6 ${by + r * .7 + leg}l5 2"/>`;
    const bodyCol = baby && (sp === 'hen' || sp === 'duck') ? '#FFE46B' : c1;
    s += S.peng ? `<ellipse ${K()} fill="${c1}" cx="0" cy="${by - 6}" rx="${r * .75}" ry="${r * 1.15}"/><ellipse fill="${c2}" cx="4" cy="${by}" rx="${r * .5}" ry="${r * .9}"/>` : S.owl ? `<ellipse ${K()} fill="${c1}" cx="0" cy="${by - 4}" rx="${r * .85}" ry="${r * 1.05}"/><ellipse fill="${c2}" cx="0" cy="${by + 2}" rx="${r * .5}" ry="${r * .65}"/>` : `<ellipse ${K()} fill="${bodyCol}" cx="0" cy="${by}" rx="${r * (S.flat ? 1.2 : 1)}" ry="${r * .8}"/>`;
    // wing
    const wing = fly ? `<g>${anim('rotate', `0 -4 ${by - 4};-30 -4 ${by - 4};0 -4 ${by - 4}`, .45)}<path ${K()} fill="${baby ? '#FFE46B' : shade(c1)}" d="M-4 ${by - 4}q-14 -40 -42 -34q12 24 42 40z"/></g>` : `<path ${K()} fill="${baby && (sp === 'hen' || sp === 'duck') ? '#F6D23C' : S.peng ? '#2B2B2B' : shade(c1)}" d="M-${r * .5} ${by - r * .2}q${r * .5} -${r * .2} ${r * .8} ${r * .3}q-${r * .4} ${r * .5} -${r * .9} ${r * .2}z"/>`;
    s += wing;
    if (!S.peng && !S.owl) s += `<path ${K()} fill="${bodyCol}" d="M-${r * (S.flat ? 1.1 : .9)} ${by - 4}l-${r * .55} -${r * .45}l${r * .2} ${r * .7}z"/>`;
    const hx = S.peng || S.owl ? 0 : r * .85, hy = S.peng || S.owl ? by - r * (S.peng ? 1.2 : 1.05) : peck ? by + r * .3 : by - r * .75;
    let h = S.peng || S.owl ? '' : `<circle ${K()} fill="${bodyCol}" cx="0" cy="0" r="${hr}"/>`;
    if (S.owl) h += `<circle fill="#fff" stroke="#222" stroke-width="2" cx="-8" cy="0" r="8"/><circle fill="#fff" stroke="#222" stroke-width="2" cx="8" cy="0" r="8"/>` + eye(-8, 0, sleep, 3.5) + eye(8, 0, sleep, 3.5) + `<path ${K()} fill="#E08A1E" d="M-3 7l3 6 3-6z"/><path ${K()} fill="${c1}" d="M-16 -8l-4-12 10 6zM16 -8l4-12-10 6z"/>`;
    else if (S.peng) h += `<ellipse fill="#fff" cx="4" cy="2" rx="8" ry="6"/>` + eye(5, -2, sleep) + `<path ${K()} fill="#E08A1E" d="M10 2l10 3-10 3z"/>`;
    else { if (S.comb && !baby) h += `<path ${K()} fill="${c2}" d="M-6 -${hr - 2}q2 -10 6 -2q3 -9 6 0q4 -6 4 4z"/>`; h += eye(hr * .3, -hr * .2, sleep);
      h += S.flat ? `<path ${K()} fill="#F28C28" d="M${hr * .8} -2q${hr * .9} 0 ${hr * .9} 4q0 4 -${hr * .9} 3z"/>` : S.hook ? `<path ${K()} fill="${sp === 'parrot' ? '#2B2B2B' : '#FFD84D'}" d="M${hr * .8} -6q${hr * .8} 0 ${hr * .5} 10l-${hr * .5} -3z"/>` : `<path ${K()} fill="#F2B705" d="M${hr * .85} -4l${hr * .6} ${act === 'sing' ? -2 : 3}l-${hr * .6} 4z"/>${act === 'sing' ? `<path ${K('#F2B705', 2)} d="M${hr * .85} 1l${hr * .5} 5"/>` : ''}`; }
    if (sp === 'parrot') h += `<circle fill="#fff" stroke="#222" stroke-width="1.5" cx="${hr * .3}" cy="${-hr * .2}" r="5"/>` + eye(hr * .3, -hr * .2, sleep, 2.2);
    s += `<g transform="translate(${hx} ${hy.toFixed(1)})"><g>${peck ? anim('rotate', '0 0 0;25 0 0;0 0 0', .5) : act === 'sing' ? anim('rotate', '0 0 0;-10 0 0;0 0 0', .8) : ''}${h}</g></g>`;
    if (act === 'sing') s += `<g fill="#3E7BD6"><text x="${hx + 26}" y="${hy - 14}" font-family="Lexend,Arial" font-size="16" font-weight="800">♪</text>${anim('translate', '0 0;3 -5;0 0', 1)}</g>`;
    if (sleep) s += zz(hx + 14, hy - 18);
    const bob = fly ? anim('translate', '0 0;0 -6;0 0', .9) : swim ? anim('translate', '0 0;3 0;0 0', 1.4) : act === 'walk' ? anim('rotate', `-4 0 ${by};4 0 ${by};-4 0 ${by}`, .6) : '';
    return `<g>${bob}${s}</g>`;
  }
  // a few with their own bodies
  const OWN = {
    fish: { col: { orange: '#F28C28', blue: '#3E7BD6', yellow: '#FFD84D' }, act: ['swim', 'eat', 'sleep'], en: 'fish', vi: 'con cá', baby: 'small fish', bvi: 'cá con',
      draw: (c, a, b) => { const r = b ? 18 : 28; return water(0, 6).replace('rx="26"', 'rx="70"').replace('ry="6"', 'ry="8"') + `<g>${a === 'swim' ? anim('translate', '-6 0;6 0;-6 0', 1.6) : ''}<g transform="translate(0 -40)"><path ${K()} fill="${c}" d="M-${r * 1.5} 0l-${r * .7} -${r * .6}v${r * 1.2}z"/><ellipse ${K()} fill="${c}" cx="0" cy="0" rx="${r * 1.4}" ry="${r * .8}"/><path ${K('#222', 2)} fill="none" d="M${r * .3} -${r * .6}q${r * .3} ${r * .6} 0 ${r * 1.2}"/>${eye(r * .8, -r * .15, a === 'sleep')}${a === 'eat' ? `<circle fill="#E0A85A" cx="${r * 1.9}" cy="0" r="3"/><circle fill="#E0A85A" cx="${r * 2.2}" cy="-8" r="2.5"/>` : ''}</g></g>${a === 'sleep' ? zz(30, -70) : ''}`; } },
    frog: { col: { green: '#5DB84A', brown: '#8A6A3B' }, act: ['sit', 'jump', 'eat', 'swim', 'sleep'], en: 'frog', vi: 'con ếch', baby: 'tadpole', bvi: 'nòng nọc',
      draw: (c, a, b) => b ? `<g transform="translate(0 -30)">${water(0, 34).replace('rx="26"', 'rx="60"')}<g>${anim('rotate', '-8 0 0;8 0 0;-8 0 0', .7)}<path ${K('#222', 3)} fill="none" d="M-12 0q-20 -8 -34 4"/><ellipse ${K()} fill="#3B3B3B" cx="0" cy="0" rx="16" ry="12"/>${eye(6, -3, a === 'sleep')}</g></g>` :
        `<g>${a === 'jump' ? anim('translate', '0 0;0 -26;0 0', .8) : ''}<g transform="translate(0 ${a === 'jump' ? -40 : -24})">${a === 'swim' ? water(0, 18).replace('rx="26"', 'rx="50"') : ''}<path ${K()} fill="${c}" d="M-30 14q-12 -2 -8 -16l14 6zM30 14q12 -2 8 -16l-14 6z"/><ellipse ${K()} fill="${c}" cx="0" cy="0" rx="30" ry="20"/><circle ${K()} fill="${c}" cx="-12" cy="-18" r="9"/><circle ${K()} fill="${c}" cx="12" cy="-18" r="9"/>${eye(-12, -18, a === 'sleep')}${eye(12, -18, a === 'sleep')}<path ${K('#222', 2)} fill="none" d="M-12 4q12 8 24 0"/>${a === 'eat' ? `<path ${K('#E5484D', 3)} d="M0 6l30 -20"/><circle fill="#2B2B2B" cx="32" cy="-16" r="4"/>` : ''}</g></g>${a === 'sleep' ? zz(26, -60) : ''}` },
    snake: { col: { green: '#5DB84A', yellow: '#E8C25A', red: '#D9534F' }, act: ['slither', 'eat', 'sleep'], en: 'snake', vi: 'con rắn', baby: 'baby snake', bvi: 'rắn con',
      draw: (c, a, b) => { const z = b ? .65 : 1; return `<g transform="scale(${z})"><g>${a === 'slither' ? anim('translate', '-6 0;6 0;-6 0', 1.2) : ''}<path ${K('#222', 14)} fill="none" d="M-60 -10q15 -20 30 0t30 0 30 0"/><path stroke="${c}" stroke-width="10" stroke-linecap="round" fill="none" d="M-60 -10q15 -20 30 0t30 0 30 0"/><ellipse ${K()} fill="${c}" cx="38" cy="-14" rx="14" ry="10"/>${eye(42, -18, a === 'sleep')}${a !== 'sleep' ? `<path ${K('#E5484D', 2)} fill="none" d="M52 -12l8 0l4 -3M60 -12l4 3"/>` : ''}${a === 'eat' ? `<ellipse ${K()} fill="#E8D3B5" cx="70" cy="-10" rx="7" ry="9"/>` : ''}</g>${a === 'sleep' ? zz(40, -40) : ''}</g>`; } },
    turtle: { col: { green: '#2EAD6B', brown: '#8A6A3B' }, act: ['walk', 'swim', 'eat', 'hide'], en: 'turtle', vi: 'con rùa', baby: 'baby turtle', bvi: 'rùa con',
      draw: (c, a, b) => { const z = b ? .6 : 1; return `<g transform="scale(${z})">${a === 'swim' ? water(0, 4).replace('rx="26"', 'rx="70"') : ''}${a === 'eat' ? food(52, 0) : ''}<g>${a === 'walk' ? anim('translate', '-4 0;4 0;-4 0', 2.4) : ''}${a !== 'hide' ? `<path ${K()} fill="#9BD36B" d="M-30 -4l-6 10h10zM24 -4l6 10h-10z"/><g transform="translate(46 -18)"><circle ${K()} fill="#9BD36B" r="11"/>${eye(4, -3, false)}</g>` : ''}<path ${K()} fill="${c}" d="M-40 -6q0 -40 40 -40t40 40z"/><path ${K('#1E7D4C', 2)} fill="none" d="M-20 -6l10 -20h20l10 20M-10 -26l10 -16 10 16"/></g></g>`; } },
    butterfly: { col: { orange: '#F28C28', blue: '#3E7BD6', yellow: '#FFD84D', purple: '#B26BD9' }, act: ['fly', 'rest', 'drink'], en: 'butterfly', vi: 'con bướm', baby: 'caterpillar', bvi: 'sâu bướm',
      draw: (c, a, b) => b ? `<g transform="translate(-40 -16)"><g>${anim('translate', '0 0;6 0;0 0', 1.2)}${[0, 1, 2, 3, 4, 5].map(i => `<circle ${K()} fill="${i % 2 ? '#9BD36B' : c}" cx="${i * 14}" cy="${i % 2 ? -4 : 0}" r="9"/>`).join('')}${eye(72, -6, a === 'rest')}</g></g>` :
        `${a === 'drink' ? `<g transform="translate(0 -20)"><path ${K('#2EAD6B', 3)} d="M0 10v30"/>${[0, 1, 2, 3, 4].map(i => `<circle ${K()} fill="#F49AC1" cx="${Math.cos(i * 1.26) * 10}" cy="${Math.sin(i * 1.26) * 10}" r="8"/>`).join('')}<circle fill="#FFD84D" r="6"/></g>` : ''}<g transform="translate(0 ${a === 'fly' ? -70 : -44})"><g>${a === 'fly' ? anim('translate', '0 0;0 -8;0 0', .8) : ''}<g>${anim('scale', a === 'rest' ? '1 1;.9 1;1 1' : '1 1;.4 1;1 1', a === 'rest' ? 2 : .3)}<path ${K()} fill="${c}" d="M0 0q-40 -36 -38 -6q2 18 38 6zM0 0q40 -36 38 -6q-2 18 -38 6zM0 2q-30 30 -16 30q10 0 16 -28zM0 2q30 30 16 30q-10 0 -16 -28z"/></g><path ${K('#222', 5)} d="M0 -10v24"/><path ${K('#222', 1.5)} fill="none" d="M0 -10q-4 -10 -8 -12M0 -10q4 -10 8 -12"/></g></g>` },
    bee: { col: { yellow: '#FFD84D' }, act: ['fly', 'drink', 'rest'], en: 'bee', vi: 'con ong', baby: 'young bee', bvi: 'ong non',
      draw: (c, a, b) => { const z = b ? .65 : 1; return `${a === 'drink' ? `<g transform="translate(0 -10)"><path ${K('#2EAD6B', 3)} d="M0 10v30"/>${[0, 1, 2, 3, 4].map(i => `<circle ${K()} fill="#fff" cx="${Math.cos(i * 1.26) * 10}" cy="${Math.sin(i * 1.26) * 10}" r="8"/>`).join('')}<circle fill="#FFD84D" r="6"/></g>` : ''}<g transform="translate(0 ${a === 'fly' ? -70 : -36}) scale(${z})"><g>${a === 'fly' ? anim('translate', '-8 0;8 -4;-8 0', 1) : ''}<g>${anim('scale', '1 1;1 .5;1 1', a === 'rest' ? 1.6 : .2)}<ellipse ${K()} fill="#DDF1FF" cx="-4" cy="-18" rx="10" ry="14"/><ellipse ${K()} fill="#DDF1FF" cx="8" cy="-16" rx="9" ry="12"/></g><ellipse ${K()} fill="${c}" cx="0" cy="0" rx="20" ry="13"/><path ${K('#222', 4)} d="M-6 -12v24M4 -12v24"/><circle ${K()} fill="#2B2B2B" cx="20" cy="-2" r="8"/>${eye(22, -4, a === 'rest', 2)}<path ${K()} fill="#2B2B2B" d="M-20 0l-8 2 8 3z"/></g></g>`; } } };
  // one list: species × colour × action × baby/adult
  const ALL = []; for (const sp of Object.keys(Q)) for (const c of Object.keys(Q[sp].col)) for (const a of Object.keys(QACT)) for (const baby of [0, 1]) ALL.push({ plan: 'q', sp, c, a, baby });
  for (const sp of Object.keys(B)) for (const c of Object.keys(B[sp].col)) for (const a of Object.keys(BACT)) for (const baby of [0, 1]) { if (a === 'swim' && sp !== 'duck' && sp !== 'penguin') continue; if (a === 'fly' && (sp === 'penguin' || baby)) continue; ALL.push({ plan: 'b', sp, c, a, baby }); }
  for (const sp of Object.keys(OWN)) for (const c of Object.keys(OWN[sp].col)) for (const a of OWN[sp].act) for (const baby of [0, 1]) ALL.push({ plan: 'o', sp, c, a, baby });
  const info = p => p.plan === 'q' ? Q[p.sp] : p.plan === 'b' ? B[p.sp] : OWN[p.sp];
  const actWords = p => p.plan === 'q' ? QACT[p.a] : p.plan === 'b' ? BACT[p.a] : ({ swim: ['swimming', 'bơi'], eat: ['eating', 'ăn'], sleep: ['sleeping', 'ngủ'], sit: ['sitting', 'ngồi'], jump: ['jumping', 'nhảy'], slither: ['moving along', 'trườn'], walk: ['walking', 'bò'], hide: ['hiding in its shell', 'rụt vào mai'], fly: ['flying', 'bay'], rest: ['resting', 'đậu nghỉ'], drink: ['drinking nectar from a flower', 'hút mật hoa'] })[p.a];
  const COLVI = { ginger: 'màu cam', black: 'màu đen', grey: 'màu xám', white: 'màu trắng', brown: 'màu nâu', golden: 'màu vàng nâu', 'black and white': 'đen trắng', pink: 'màu hồng', spotted: 'có đốm', orange: 'màu cam', yellow: 'màu vàng', red: 'màu đỏ', sand: 'màu cát', green: 'màu xanh lá', blue: 'màu xanh dương', purple: 'màu tím' };
  // ducklings and chicks are drawn yellow whatever the grown bird's colour
  const colOf = p => p.baby && (p.sp === 'hen' || p.sp === 'duck') ? 'yellow' : p.c;
  const describe = (p, lang = 'en') => { const S = info(p), [aen, avi] = actWords(p), c = colOf(p);
    if (lang === 'vi') return `${p.baby ? S.bvi : S.vi} ${COLVI[c] || c} đang ${avi}`;
    const n = p.baby ? S.baby : S.en; return `${/^[aeiou]/.test(c) ? 'An' : 'A'} ${c} ${n} ${aen}.`; };
  family({ id: 'r-animal', kind: 'asset', subject: 'Hình rời', stages: [1, 2, 3, 4, 5, 6, 7, 8, 9], w: 240, h: 200,
    title: { en: 'Animals', vi: 'Con vật' }, context: { en: 'animals at home, on the farm, in the wild', vi: 'con vật ở nhà, nông trại, hoang dã' }, action: { en: 'describe, find, place in a scene', vi: 'mô tả, tìm, đặt vào cảnh' }, topic: 'animals farm wild pets baby animals',
    *space() { yield* ALL; },
    // a word → the plainest picture of it (adult or baby, first colour, first action)
    match(w) { return ALL.find(p => { const S = info(p); return !p.baby && (S.en === w || S.en + 's' === w) || p.baby && (S.baby === w || S.baby + 's' === w); }) || null; }, key: p => `${p.sp}.${p.c.replace(/ /g, '_')}.${p.a}.${p.baby ? 'baby' : 'adult'}`, alt: p => describe(p), purpose: p => describe(p), describe, all: ALL,
    words: p => { const S = info(p), c = colOf(p); return [S.en, S.vi, ...(p.baby ? [S.baby, S.bvi, 'baby con non'] : ['adult']), c, COLVI[c], ...actWords(p)].join(' '); },
    draw(p) { const body = p.plan === 'q' ? quad(p.sp, p.c, p.a, p.baby) : p.plan === 'b' ? bird(p.sp, p.c, p.a, p.baby) : OWN[p.sp].draw(OWN[p.sp].col[p.c], p.a, p.baby);
      const tall = p.plan === 'q' && (p.sp === 'giraffe' || p.sp === 'elephant' || p.sp === 'camel' || p.sp === 'horse') && !p.baby ? .75 : 1;
      return `<path stroke="#D8CFBF" stroke-width="2" d="M10 182H230"/><g transform="translate(118 180) scale(${tall})">${body}</g>`; } });
})();
