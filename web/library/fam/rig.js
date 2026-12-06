/* CamDay character rig: one drawn person built from parts – role (body size, clothes), hair style and colour, face,
   pose, top colour, an extra (glasses, hat, backpack). Poses are written as where the hands and feet go; elbows and knees are
   placed by two-bone inverse kinematics, so a new action is one line. Props (book, cup, tray, phone …) are CamDay drawings.
   CamRig.person(q, x, y, s) → SVG markup; the hip is at (x, y). Used by the people family and by scenes. */
window.CamRig = (function () {
  const K = (c = '#222', w = 2.5) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const SKIN = ['#F6D2B0', '#E2A877', '#B97A4C', '#7A4E2D'], HAIR = { black: '#1F1A17', brown: '#6B3E1F', blonde: '#E8C25A', red: '#C0502B', grey: '#A8A8A8' };
  const TOP = { red: '#E5484D', blue: '#3E7BD6', green: '#2EAD6B', yellow: '#FFD84D', purple: '#B26BD9', orange: '#F28C28' };
  const ROLE = { girl: { s: .78, head: 1.12, low: 'dress' }, boy: { s: .78, head: 1.12, low: 'shorts' }, woman: { s: 1, head: 1, low: 'skirt' }, man: { s: 1, head: 1, low: 'trousers' }, grandma: { s: .95, head: 1, low: 'longskirt', old: 1 }, grandpa: { s: .95, head: 1, low: 'trousers', old: 1 } };
  // hands R, L and feet R, L (x right, y down, hip = 0,0, adult size); bend: which way elbows/knees point; dy: whole body up/down
  const POSE = {
    stand: { h: [[21, 0], [-21, 0]], f: [[10, 58], [-10, 58]] },
    wave: { h: [[36, -100], [-21, 0]], f: [[10, 58], [-10, 58]], prop: 'wave' },
    point: { h: [[62, -50], [-21, 0]], f: [[10, 58], [-10, 58]] },
    walk: { h: [[22, -12], [-28, -16]], f: [[14, 58], [-14, 50]] },
    run: { h: [[34, -42], [-32, -6]], f: [[24, 50], [-20, 58]], lean: 1 },
    jump: { h: [[32, -104], [-32, -104]], f: [[18, 44], [-18, 44]], dy: -22 },
    sit: { h: [[22, -4], [-22, -4]], f: [[20, 42], [-20, 42]], dy: 14, prop: 'stool' },
    raise: { h: [[14, -112], [-21, 0]], f: [[10, 58], [-10, 58]] },
    clap: { h: [[3, -42], [-3, -42]], f: [[10, 58], [-10, 58]], prop: 'clap' },
    read: { h: [[12, -30], [-12, -30]], f: [[10, 58], [-10, 58]], prop: 'book' },
    write: { h: [[14, -26], [-14, -24]], f: [[10, 58], [-10, 58]], prop: 'paper' },
    eat: { h: [[6, -64], [-14, -28]], f: [[10, 58], [-10, 58]], prop: 'bowl' },
    drink: { h: [[6, -64], [-21, 0]], f: [[10, 58], [-10, 58]], prop: 'cup' },
    tray: { h: [[26, -24], [-26, -24]], f: [[10, 58], [-10, 58]], prop: 'tray' },
    phone: { h: [[19, -80], [-21, 0]], f: [[10, 58], [-10, 58]], prop: 'phone' },
  };
  // two-bone IK: from joint A towards target T with segment lengths a, b; side = +1/−1 picks the bend
  const ik = (A, T, a, b, side) => { let dx = T[0] - A[0], dy = T[1] - A[1], d = Math.hypot(dx, dy); const D = Math.min(d, a + b - .01); if (d > D) { dx *= D / d; dy *= D / d; d = D; }
    const c = Math.max(-1, Math.min(1, (a * a + d * d - b * b) / (2 * a * d))), ang = Math.atan2(dy, dx) + side * Math.acos(c); const E = [A[0] + a * Math.cos(ang), A[1] + a * Math.sin(ang)]; return [E, [A[0] + dx, A[1] + dy]]; };
  const P = ([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`;
  const FACE = {
    happy: { eye: 'dot', mouth: 'M-7 6q7 7 14 0', brow: '' }, sad: { eye: 'dot', mouth: 'M-7 9q7-6 14 0', brow: 'M-11 -9l6 2M11 -9l-6 2' },
    angry: { eye: 'dot', mouth: 'M-6 8h12', brow: 'M-11 -10l7 4M11 -10l-7 4' }, surprised: { eye: 'ring', mouth: 'O', brow: 'M-11 -11q4-3 7 0M4 -11q4-3 7 0' },
    scared: { eye: 'ring', mouth: 'M-7 9q2-4 4 0t4 0 4 0', brow: 'M-11 -8l6-3M11 -8l-6-3' }, tired: { eye: 'shut', mouth: 'M-5 8h10', brow: '' },
    thinking: { eye: 'up', mouth: 'M-5 8q5-2 10 0', brow: 'M4 -11q4-3 7 0' }, laughing: { eye: 'laugh', mouth: 'D', brow: '' } };
  function face(f) { const F = FACE[f]; let s = '';
    const eye = x => F.eye === 'dot' ? `<circle fill="#222" cx="${x}" cy="-1" r="2.6"/>` : F.eye === 'ring' ? `<circle fill="#fff" stroke="#222" stroke-width="1.6" cx="${x}" cy="-1" r="4"/><circle fill="#222" cx="${x}" cy="-1" r="1.6"/>` : F.eye === 'shut' ? `<path ${K('#222', 2)} fill="none" d="M${x - 4} 0q4 2 8 0"/>` : F.eye === 'up' ? `<circle fill="#222" cx="${x + 1}" cy="-3" r="2.4"/>` : `<path ${K('#222', 2)} fill="none" d="M${x - 4} 1q4-5 8 0"/>`;
    s += eye(-7) + eye(7); if (F.brow) s += `<path ${K('#222', 1.8)} fill="none" d="${F.brow}"/>`;
    s += F.mouth === 'O' ? `<ellipse fill="#7A2E2E" cx="0" cy="9" rx="3.5" ry="4.5"/>` : F.mouth === 'D' ? `<path ${K('#222', 1.6)} fill="#7A2E2E" d="M-8 5q8 11 16 0z"/>` : `<path ${K('#222', 2)} fill="none" d="${F.mouth}"/>`;
    return s; }
  function hair(style, c, r, layer) {   // layer 'back' (behind the head) or 'front'
    if (layer === 'back') return style === 'long' ? `<path fill="${c}" d="M${-r - 2} -4q0-${r + 8} ${r + 2}-${r + 8}t${r + 2} ${r + 8}v${r + 20}h-${2 * r + 4}z"/>` : style === 'ponytail' ? `<path ${K('#222', 1.5)} fill="${c}" d="M${r - 4} -${r - 4}q${r} 6 ${r - 4} ${r + 12}q-4-${r} -${r - 2}-${r - 6}z"/>` : style === 'bun' ? `<circle ${K('#222', 1.5)} fill="${c}" cx="0" cy="-${r + 6}" r="${r * .45}"/>` : '';
    if (style === 'curly') return [...Array(9)].map((_, i) => { const a = Math.PI * (1.05 + i * .11); return `<circle fill="${c}" cx="${(r * Math.cos(a)).toFixed(1)}" cy="${(r * .9 * Math.sin(a) - 2).toFixed(1)}" r="${(r * .32).toFixed(1)}"/>`; }).join('');
    if (style === 'spiky') return `<path fill="${c}" d="M${-r} -4l2-${r * .7}l5 4 3-${r * .55} 5 5 4-${r * .5} 5 6 5-${r * .4} 4 7 2-${r * .5} 3 ${r * .8}q-${r} -${r * .5} -${2 * r} 0z"/>`;
    return `<path fill="${c}" d="M${-r} -2q0-${r + 2} ${r}-${r + 2}t${r} ${r + 2}q-${r * .55}-${r * .55} -${r}-${r * .5}q-${r * .5} 0-${r} ${r * .5}z"/>`; }
  function prop(kind, H, R) { const [hx, hy] = H, [lx, ly] = R;
    if (kind === 'book') return `<path ${K()} fill="#E5484D" d="M${(hx + lx) / 2 - 18} ${hy - 14}h36v24h-36z"/><path ${K('#fff', 2)} d="M${(hx + lx) / 2} ${hy - 12}v20"/>`;
    if (kind === 'paper') return `<rect ${K()} fill="#fff" x="${lx - 4}" y="${ly - 6}" width="30" height="20" rx="2"/><path ${K('#3E7BD6', 1.5)} d="M${lx + 2} ${ly + 2}h16M${lx + 2} ${ly + 7}h12"/><path ${K('#222', 2)} fill="#FFD84D" d="M${hx} ${hy}l6-12 4 2-6 12z"/>`;
    if (kind === 'bowl') return `<path ${K()} fill="#7FC8F8" d="M${lx - 14} ${ly - 4}h28q-2 14-14 14t-14-14z"/><path ${K('#8A5A3B', 2.5)} d="M${hx} ${hy}l-2 14"/>`;
    if (kind === 'cup') return `<path ${K()} fill="#F28C28" d="M${hx - 7} ${hy - 4}h14l-2 16h-10z"/>`;
    if (kind === 'tray') return `<rect ${K()} fill="#C98B2B" x="${lx - 8}" y="${ly - 6}" width="${hx - lx + 16}" height="7" rx="2"/><circle ${K('#222', 1.5)} fill="#fff" cx="${(hx + lx) / 2 - 10}" cy="${ly - 9}" r="6"/><path ${K('#222', 1.5)} fill="#7FC8F8" d="M${(hx + lx) / 2 + 6} ${ly - 18}h9l-1 12h-7z"/>`;
    if (kind === 'phone') return `<rect ${K('#222', 1.5)} fill="#2F3B57" x="${hx - 4}" y="${hy - 12}" width="9" height="16" rx="2"/>`;
    if (kind === 'stool') return `<path ${K()} fill="#8A5A3B" d="M-26 6h52v8h-52z"/><path ${K('#222', 3)} d="M-20 14l-4 44M20 14l4 44"/>`;
    if (kind === 'clap') return `<path ${K('#F2B705', 2)} fill="none" d="M-14 ${hy - 14}l-6-6M14 ${hy - 14}l6-6M0 ${hy - 18}v-8"/>`;
    if (kind === 'wave') return `<path ${K('#9C9C9C', 1.6)} fill="none" d="M${hx + 10} ${hy - 6}q6 6 0 12M${hx + 15} ${hy - 10}q9 10 0 20"/>`;
    return ''; }
  function person(q, x = 100, y = 140, scale = 1, skin = 0) {
    const R = ROLE[q.role], s = R.s * scale, Po = POSE[q.act], top = TOP[q.top], hc = HAIR[q.hairc], sk = SKIN[skin % 4];
    const hr = 21 * R.head, lean = Po.lean ? 'rotate(8)' : '', dy = Po.dy || 0;
    const sh = [[16, -50], [-16, -50]], hp = [[9, 0], [-9, 0]];
    const arms = [0, 1].map(k => ik(sh[k], Po.h[k], 27, 26, k ? 1 : -1)), legs = [0, 1].map(k => ik(hp[k], Po.f[k], 30, 30, k ? 1 : -1));   // knees bend outwards, so legs never cross
    const trouser = R.low === 'shorts' ? '#5C6B80' : R.low === 'trousers' ? '#2F3B57' : null, legC = trouser || sk;
    let b = '';
    if (q.extra === 'backpack') b += `<rect ${K()} fill="#2EAD6B" x="-22" y="-54" width="44" height="46" rx="10"/>`;
    b += `<g transform="translate(0 ${-80 - (R.head - 1) * 10})">${hair(q.hair, hc, hr, 'back')}</g>`;
    if (Po.prop === 'stool') b += prop('stool', [0, 0], [0, 0]);
    legs.forEach(([E, F], k) => { const H = hp[k]; b += `<path ${K('#222', 12)} fill="none" d="M${P(H)}L${P(E)}L${P(F)}"/><path stroke="${R.low === 'shorts' ? sk : legC}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round" fill="none" d="M${P(H)}L${P(E)}L${P(F)}"/>`;
      if (R.low === 'shorts') b += `<path stroke="#5C6B80" stroke-width="9" stroke-linecap="round" fill="none" d="M${P(H)}L${P([(H[0] + E[0]) / 2, (H[1] + E[1]) / 2])}"/>`;
      b += `<ellipse ${K('#222', 2)} fill="#3B2416" cx="${(F[0] + (k ? -4 : 4)).toFixed(1)}" cy="${(F[1] + 3).toFixed(1)}" rx="9" ry="5"/>`; });
    const skirt = R.low === 'dress' ? `M-17 -6L-24 26H24L17 -6z` : R.low === 'skirt' ? `M-17 -4L-23 24H23L17 -4z` : R.low === 'longskirt' ? `M-17 -4L-24 44H24L17 -4z` : '';
    if (skirt) b += `<path ${K()} fill="${R.low === 'dress' ? top : '#5C6B80'}" d="${skirt}"/>`;
    b += `<path ${K()} fill="${top}" d="M-18 -54q0-6 8-6h20q8 0 8 6l2 50h-40z"/>`;
    if (q.extra === 'backpack') b += `<path ${K('#1E7D4C', 4)} d="M-12 -58v28M12 -58v28"/>`;
    const A = (t, v, d) => window.CamKho ? CamKho.anim(t, v, d) : '';
    const MOVE = { wave: ['rotate', '0 16 -50;-22 16 -50;0 16 -50', .9], eat: ['rotate', '0 16 -50;10 16 -50;0 16 -50', 1.4], drink: ['rotate', '0 16 -50;-8 16 -50;0 16 -50', 1.6], write: ['rotate', '0 16 -50;6 16 -50;0 16 -50', .6], point: ['translate', '0 0;4 0;0 0', 1], phone: ['rotate', '0 16 -50;-4 16 -50;0 16 -50', 1.8], clap: ['translate', '0 0;-4 0;0 0', .5] }[q.act];
    arms.forEach(([E, Hd], k) => { const S = sh[k]; b += (k === 0 && MOVE ? `<g>${A(...MOVE)}` : '') + `<path ${K('#222', 11)} fill="none" d="M${P(S)}L${P(E)}L${P(Hd)}"/><path stroke="${top}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round" fill="none" d="M${P(S)}L${P(E)}"/><path stroke="${sk}" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round" fill="none" d="M${P(E)}L${P(Hd)}"/><circle ${K('#222', 2)} fill="${sk}" cx="${Hd[0].toFixed(1)}" cy="${Hd[1].toFixed(1)}" r="5.5"/>` + (k === 0 && MOVE ? (Po.prop && Po.prop !== 'stool' && k === 0 ? '' : '') + '</g>' : ''); });
    if (Po.prop && Po.prop !== 'stool') b += prop(Po.prop, arms[0][1], arms[1][1]);
    const hy = -80 - (R.head - 1) * 10;
    b += `<g transform="translate(0 ${hy})">${['thinking', 'sad', 'tired', 'laughing'].includes(q.face) ? `<g>${A('rotate', `0 0 ${hr};${q.face === 'laughing' ? 5 : -4} 0 ${hr};0 0 ${hr}`, q.face === 'laughing' ? .5 : 2.2)}` : '<g>'}<path ${K()} fill="${sk}" d="M-5 ${hr - 2}v8h10v-8"/><circle ${K()} fill="${sk}" cx="0" cy="0" r="${hr}"/>${hair(q.hair, hc, hr, 'front')}<g transform="scale(${R.head})">${face(q.face)}</g>`;
    if (R.old) b += `<path ${K('#9C7A5A', 1.2)} fill="none" d="M-15 4q2 3 0 6M15 4q-2 3 0 6"/>`;
    if (q.extra === 'glasses') b += `<g ${K('#222', 2)} fill="none"><circle cx="-7" cy="-1" r="6.5"/><circle cx="7" cy="-1" r="6.5"/><path d="M-1 -1h2M-13 -2l-${hr - 13} -2M13 -2l${hr - 13} -2"/></g>`;
    if (q.extra === 'hat') b += `<path ${K()} fill="#2F3B57" d="M-${hr + 6} -${hr * .45}h${2 * hr + 12}l-2-5q-4-${hr * .9} -${hr + 4}-${hr * .9}t-${hr + 4} ${hr * .9}z"/>`;
    if (q.face === 'thinking') b += `<text x="${hr + 4}" y="-${hr}" font-family="Lexend,Arial" font-weight="800" font-size="16" fill="#3E7BD6">?</text>`;
    if (q.face === 'tired') b += `<text x="${hr + 2}" y="-${hr - 4}" font-family="Lexend,Arial" font-weight="800" font-size="11" fill="#3E7BD6">z</text>`;
    b += '</g></g>';
    const bob = { walk: ['translate', '0 0;0 -3;0 0', .5], run: ['translate', '0 0;0 -5;0 0', .35], jump: ['translate', '0 0;0 -16;0 0', .8] }[q.act];
    return `<g transform="translate(${x} ${y + dy * R.s}) scale(${s.toFixed(3)})${lean ? ' ' + lean : ''}"><g>${bob ? A(...bob) : ''}${b}</g></g>`;
  }
  return { person, POSE, FACE, ROLE, HAIR, TOP, SKIN };
})();
