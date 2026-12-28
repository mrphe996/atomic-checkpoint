/* CamDay drawings for Science Stages 3-6 reasoning questions, same house style as art-terms1.js (CamTermKit).
   Stage 3 lesson 2.4 (filtering): filtercup, filtermix, filterstay, grainbig, grainsmall, grainheavy.
   Stage 4 lesson 5.6 (shadows): postaway, posttoward, postshort, sunhigher, postsmaller, sunbrighter.
   Phases of the Moon (moonnew … moonwancrescent), peas, ironnail, and answers of the reasoning questions (falledge … twochanges).
   27 Dec 2026: words of Science 3-6 (flowerstem … foodweb) and signs (cyclearrows … panbalance) that had the drawing of another thing.
   28 Dec 2026: pour, vinegar, oil, juice, cardboard, clingfilm, kiwibird, crowbird, kitchensink, booktitle, women; words of Mathematics 1 to 5 (mathtimes … mathlonger). */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, C } = window.CamTermKit;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };
  const WATER = '#7CC4F5', CHALK = '#FFFDF5';
  const grain = (x, y, r = 6) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${CHALK}" ${K('#222', 2)}/>`;
  const cup = inner => `${inner}<path ${O} fill="none" d="M28 28l8 78h48l8 -78"/>`;

  /* filtering */
  add('filtercup', () => cup(`<path fill="${WATER}" d="M31.5 60h57l-4.5 45h-48z"/><path ${K('#3E7BD6', 2)} fill="none" d="M34 60q8 -5 16 0t16 0t16 0"/>`));
  add('filtermix', () => cup(`<path fill="${WATER}" d="M31.5 60h57l-4.5 45h-48z"/><path ${K('#3E7BD6', 2)} fill="none" d="M34 60q8 -5 16 0t16 0t16 0"/>` + grain(48, 94, 7) + grain(66, 96, 7) + grain(58, 80, 7) + grain(75, 82, 7)));
  add('filterstay', () => `<path fill="${WATER}" d="M26 22h68l-28 32h-12z"/>${grain(48, 32, 6)}${grain(62, 34, 6)}${grain(72, 28, 6)}${grain(59, 46, 5)}<path ${O} fill="none" d="M18 14l36 42v12h12v-12l36 -42"/><path ${O} fill="#fff" d="M36 78l4 32h40l4 -32"/>`);
  // one paper hole, seen very large
  const paper = gap => `<path ${o} fill="#F1E6CF" d="M6 74h${54 - gap}v14h-${54 - gap}zM${60 + gap} 74h${54 - gap}v14h-${54 - gap}z"/>`;
  add('grainbig', () => paper(10) + `<circle cx="60" cy="50" r="24" fill="${CHALK}" ${O}/><path ${K('#3E7BD6', 4)} fill="none" d="M60 94v14M54 102l6 7 6 -7"/>`);
  add('grainsmall', () => paper(22) + grain(60, 40, 9) + grain(60, 66, 9) + grain(60, 100, 9));
  add('grainheavy', () => `<path ${o} fill="#F1E6CF" d="M6 78q54 22 108 0v12q-54 22 -108 0z"/><path ${O} fill="${C.grey}" d="M40 40h40l10 46q-30 6 -60 0z"/><path ${O} fill="none" d="M48 40q0 -18 12 -18t12 18"/><text x="60" y="74" text-anchor="middle" font-size="20" font-weight="800" fill="#fff">kg</text>`);

  /* shadows: a post in the sunshine, the ground is y = 98 */
  const ground = `<path fill="#DDEFC8" d="M0 98h120v22h-120z"/><path ${K('#6B8F3A', 2)} d="M0 98h120"/>`;
  const sun = (x, y, r = 10, c = C.yellow) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${K('#B98A00', 2)}/>` + [0, 45, 90, 135, 180, 225, 270, 315].map(a => { const t = a * Math.PI / 180; return `<path ${K('#E0A800', 2.5)} d="M${(x + Math.cos(t) * (r + 3)).toFixed(1)} ${(y + Math.sin(t) * (r + 3)).toFixed(1)}L${(x + Math.cos(t) * (r + 8)).toFixed(1)} ${(y + Math.sin(t) * (r + 8)).toFixed(1)}"/>`; }).join('');
  const post = (x, h = 34) => `<path ${o} fill="${C.wood}" d="M${x - 4} ${98 - h}h8v${h}h-8z"/>`;
  const shade = (x, len) => `<path fill="#3D4A5C" opacity=".75" d="M${x} 98h${len}l${len > 0 ? 6 : -6} 8h${-len}z"/>`;
  add('postaway', () => ground + sun(102, 42) + shade(66, -56) + post(66));
  add('posttoward', () => ground + sun(102, 42) + shade(42, 56) + post(42));
  add('postshort', () => ground + sun(102, 42) + shade(60, -16) + post(60));
  add('sunhigher', () => ground + `<g opacity=".45">${sun(24, 74, 9)}</g>` + sun(60, 20, 10) + `<path ${K('#E5484D', 4)} fill="none" d="M30 58q6 -24 16 -32M38 28l9 -3 1 10"/>` + post(84, 30));
  add('postsmaller', () => ground + post(36, 56) + post(88, 24) + `<path ${K('#E5484D', 4)} fill="none" d="M50 60h24M66 52l9 8 -9 8"/>`);
  add('sunbrighter', () => ground + `<g opacity=".5">${sun(26, 34, 8)}</g>` + `<path ${K('#E5484D', 4)} fill="none" d="M42 34h16M51 27l8 7 -8 7"/>` + sun(88, 36, 15, '#FFB300') + post(60, 30));

  /* the Moon's phases as seen from the north (emoji-art.js: every phase emoji used to show the same crescent) */
  const sky = '<rect x="4" y="4" width="112" height="112" rx="14" fill="#22305C"/><g fill="#FFE9A8"><circle cx="20" cy="24" r="2"/><circle cx="98" cy="20" r="2"/><circle cx="102" cy="92" r="2"/><circle cx="18" cy="88" r="2"/></g><circle cx="60" cy="60" r="36" fill="#3B4A78" stroke="#8C9AC6" stroke-width="2"/>';
  const lit = d => `<path fill="#FFE79A" d="${d}"/>`, R = '60 24A36 36 0 0 1 60 96', Lf = '60 24A36 36 0 0 0 60 96';
  add('moonnew', () => sky);
  add('moonwaxcrescent', () => sky + lit(`M${R}A46 46 0 0 0 60 24z`));
  add('moonfirstquarter', () => sky + lit(`M${R}z`));
  add('moonwaxgibbous', () => sky + lit(`M${R}A46 46 0 0 1 60 24z`));
  add('moonfull', () => sky + '<circle cx="60" cy="60" r="36" fill="#FFE79A"/><g fill="#EBCB6B"><circle cx="48" cy="50" r="6"/><circle cx="70" cy="64" r="8"/><circle cx="54" cy="76" r="4"/></g>');
  add('moonwangibbous', () => sky + lit(`M${Lf}A46 46 0 0 0 60 24z`));
  add('moonlastquarter', () => sky + lit(`M${Lf}z`));
  add('moonwancrescent', () => sky + lit(`M${Lf}A46 46 0 0 1 60 24z`));
  /* things whose emoji showed another thing: peas (was a pod of whales), a nail (was an acorn) */
  add('peas', () => `<path ${O} fill="#6BBF59" d="M10 66q50 -52 100 -18q-14 52 -62 48q-26 -4 -38 -30z"/>` + [[34, 68, 10], [54, 64, 12], [77, 58, 11], [95, 52, 7]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#B6E388" ${K('#2F7A35', 2.5)}/>`).join(''));
  add('ironnail', () => `<g transform="rotate(38 60 60)"><path ${O} fill="${C.grey}" d="M38 12h44v11h-44z"/><path ${O} fill="${C.grey}" d="M53 23h14v66l-7 18 -7 -18z"/><path ${K('#fff', 3)} opacity=".7" d="M58 30v50"/></g>`);
  /* answers of the reasoning questions */
  const arrow = (d, tip, c = '#E5484D') => `<path ${K(c, 6)} fill="none" d="${d}"/><path ${K(c, 6)} fill="none" d="${tip}"/>`;
  add('falledge', () => `<path ${o} fill="${C.wood}" d="M4 44h52v9h-52zM12 53h8v55h-8z"/><circle cx="50" cy="32" r="11" fill="${C.yellow}" ${O}/>` + arrow('M66 30q28 4 30 62', 'M86 82l10 14 10 -14'));
  add('pushapart', () => `<path ${O} fill="#E5484D" d="M22 48h26v24h-26z"/><path ${O} fill="#E5484D" d="M72 48h26v24h-26z"/><g font-size="17" font-weight="800" fill="#fff" text-anchor="middle"><text x="35" y="66">N</text><text x="85" y="66">N</text></g>` + arrow('M42 92h-30', 'M20 84l-10 8 10 8', '#3E7BD6') + arrow('M78 92h30', 'M100 84l10 8 -10 8', '#3E7BD6'));
  add('getlonger', () => arrow('M14 60h92', 'M28 46l-16 14 16 14M92 46l16 14 -16 14', '#2B9E63'));
  add('lightstripes', () => `<rect x="8" y="14" width="104" height="92" rx="6" fill="#FFF3B0" ${O}/>` + [20, 38, 56, 74, 92].map(x => `<rect x="${x}" y="16" width="9" height="88" fill="#3D4A5C"/>`).join(''));
  add('lightbends', () => `<path ${O} fill="#fff" d="M50 34h14v56h-14z"/>` + arrow('M8 50h26q14 -34 40 -26q26 10 8 50', 'M74 62l6 16 14 -9', '#E0A800'));
  add('lightstraight', () => `<path ${O} fill="#fff" d="M50 44h14v44h-14z"/>` + arrow('M8 30h100', 'M94 18l14 12 -14 12', '#E0A800') + arrow('M8 102h100', 'M94 90l14 12 -14 12', '#E0A800'));
  add('twochanges', () => `<rect x="14" y="26" width="24" height="42" rx="4" fill="#4CB782" ${O}/><path ${O} fill="#222" d="M21 18h10v8h-10z"/><path ${O} fill="${C.yellow}" d="M72 66q4 -4 4 -18q0 -16 14 -16t14 16q0 14 4 18z"/><circle cx="90" cy="73" r="5" ${O} fill="${C.yellow}"/><text x="60" y="110" text-anchor="middle" font-size="34" font-weight="800" fill="#E5484D">2</text>`);
  /* ---------- words of Science Stages 3-6 and signs that used to get the drawing of another thing (table SCI in vocab-art.js, table E in emoji-art.js) ---------- */
  const { arrow: go, sun: sunny } = window.CamTermKit, on = (yes, s) => `<g opacity="${yes ? 1 : .28}">${s}</g>`, red = (x1, y1, x2, y2) => go(x1, y1, x2, y2, C.red, 5);
  const line = (d, c = '#222', w = 4) => `<path ${K(c, w)} fill="none" d="${d}"/>`, shape = (d, c, w = 3) => `<path ${K('#222', w)} fill="${c}" d="${d}"/>`, ball = (x, y, r, c, w = 3) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${K('#222', w)}/>`;
  const tube = (d, c, w = 11) => line(d, '#222', w + 5) + line(d, c, w);
  const leafAt = (x, y, a, c = C.green, s = 1) => `<path ${o} fill="${c}" transform="translate(${x} ${y}) rotate(${a}) scale(${s})" d="M0 0Q10 -14 28 -10Q22 6 0 0z"/>`;
  const bloom = (x, y, r = 9, c = C.pink) => [0, 72, 144, 216, 288].map(a => ball((x + r * Math.sin(a * Math.PI / 180)).toFixed(1), (y - r * Math.cos(a * Math.PI / 180)).toFixed(1), r * .75, c, 2)).join('') + ball(x, y, r * .55, C.yellow, 2);
  // plants
  add('flowerstem', () => on(0, line('M60 92q-14 4 -18 18M60 92q0 8 0 20M60 92q14 4 18 18', C.brown) + bloom(60, 24, 12) + leafAt(62, 74, 0) + leafAt(58, 62, 180)) + line('M60 92V40', '#222', 13) + line('M60 92V40', C.green, 8) + red(110, 52, 72, 52));
  add('wilt', () => shape('M36 84h40l-6 30h-28z', C.orange) + line('M56 84C54 46 64 34 84 40q10 4 10 16', '#222', 7) + line('M56 84C54 46 64 34 84 40q10 4 10 16', '#9BAF4A', 4) + leafAt(58, 66, 118, '#B8A24A') + leafAt(66, 46, 100, '#B8A24A', .9) + `<g transform="translate(94 66) rotate(180)">${bloom(0, 0, 8, '#C98BA5')}</g>` + shape('M98 108q6 -8 12 0q-6 5 -12 0z', '#C98BA5', 2));
  add('sprig', () => line('M34 108Q58 74 88 16', '#222', 8) + line('M34 108Q58 74 88 16', C.green, 4) + leafAt(48, 88, 8) + leafAt(46, 92, 200) + leafAt(62, 66, 4) + leafAt(60, 68, 196) + leafAt(76, 42, 0) + leafAt(74, 44, 192) + leafAt(87, 18, -54, C.green, .8));
  add('potplant', () => shape('M38 80h44l-7 32h-30z', C.orange) + shape('M34 72h52v10h-52z', '#D9772B') + [-150, -120, -90, -60, -30].map(a => leafAt(60, 72, a + 20, C.green, 1.45)).join(''));
  add('spores', () => shape('M60 8C96 34 96 76 60 104C24 76 24 34 60 8z', C.green) + line('M60 16V114', '#1C7A4A') + [34, 50, 66, 82].map((y, i) => [-1, 1].map(k => ball(60 + k * 11, y, 4, C.brown, 2) + (i && i < 3 ? ball(60 + k * 23, y - 3, 4, C.brown, 2) : '')).join('')).join('') + ball(98, 96, 3, C.brown, 2) + ball(106, 106, 3, C.brown, 2) + ball(90, 110, 3, C.brown, 2));
  const spiky = c => [0, 45, 90, 135, 180, 225, 270, 315].map(a => { const t = a * Math.PI / 180, x = Math.cos(t), y = Math.sin(t); return line(`M${60 + 30 * x} ${60 + 30 * y}L${60 + 44 * x} ${60 + 44 * y}`, '#222', 5) + ball(60 + 46 * x, 60 + 46 * y, 5, c); }).join('') + ball(60, 60, 31, c, 4);
  add('pollen', () => [[38, 38, 17], [80, 44, 15], [54, 80, 19], [92, 84, 12], [22, 86, 9]].map(([x, y, r]) => ball(x, y, r, C.yellow) + [0, 60, 120, 180, 240, 300].map(a => ball(x + r * .55 * Math.cos(a / 57.3), y + r * .55 * Math.sin(a / 57.3), 1.8, '#B98A00', 1)).join('')).join(''));
  add('virus', () => spiky(C.red) + ball(50, 52, 5, '#F5A3A6', 2) + ball(70, 66, 6, '#F5A3A6', 2));
  // a flower cut in half: one part in full colour
  const half = part => { const p = x => on(part.includes(x), { petal: shape('M56 88C20 84 6 48 16 18Q46 30 56 88z', C.pink) + shape('M64 88C100 84 114 48 104 18Q74 30 64 88z', C.pink), stamen: line('M52 84Q42 62 40 44', '#6B8F3A') + line('M68 84Q78 62 80 44', '#6B8F3A') + `<ellipse cx="39" cy="38" rx="6" ry="9" fill="${C.yellow}" ${O}/><ellipse cx="81" cy="38" rx="6" ry="9" fill="${C.yellow}" ${O}/>`,
    ovary: `<ellipse cx="60" cy="82" rx="12" ry="14" fill="#8CCB7A" ${O}/>` + ball(56, 82, 3, '#fff', 2) + ball(64, 82, 3, '#fff', 2), style: line('M60 68V38', '#222', 9) + line('M60 68V38', '#8CCB7A', 5), stigma: shape('M50 38q10 -14 20 0z', '#2EAD6B') }[x]);
    return ['petal', 'stamen', 'style', 'stigma', 'ovary'].map(p).join('') + on(0, line('M60 96V116', C.green, 7)); };
  add('partstamen', () => half(['stamen']) + red(112, 66, 90, 46)); add('partcarpel', () => half(['ovary', 'style', 'stigma']) + red(104, 100, 76, 84)); add('partstigma', () => half(['stigma']) + red(60, 2, 60, 26)); add('partovary', () => half(['ovary']) + red(108, 98, 76, 86));
  // the body
  const cage = `${[0, 1, 2, 3, 4].map(i => { const y = 34 + i * 10, w = [20, 26, 29, 28, 23][i]; return tube(`M60 ${y}Q${60 - w} ${y - 6} ${60 - w + 2} ${y + 9}Q${60 - w + 6} ${y + 14} 57 ${y + 9}M60 ${y}Q${60 + w} ${y - 6} ${60 + w - 2} ${y + 9}Q${60 + w - 6} ${y + 14} 63 ${y + 9}`, '#FFFDF5', 3); }).join('')}`;
  add('ribs', () => tube('M60 14V108', '#E9E2CF', 6) + cage + tube('M60 40V84', '#FFFDF5', 6));
  add('skeleton', () => tube('M60 32V74M46 40h28M46 40L36 66M74 40L84 66M52 78L46 112M68 78L74 112', '#FFFDF5', 4) + [46, 53, 60].map(y => tube(`M48 ${y}q12 -6 24 0`, '#FFFDF5', 2)).join('') + shape('M48 72q12 -5 24 0l-4 10h-16z', '#FFFDF5') + shape('M46 18a14 14 0 0 1 28 0q0 8 -5 9v6h-18v-6q-5 -1 -5 -9z', '#FFFDF5') + ball(55, 19, 3, '#222', 1) + ball(65, 19, 3, '#222', 1) + line('M56 29h8', '#222', 2));
  const torso = shape('M46 6q14 -8 28 0l-2 18q30 4 32 22l2 68h-92l2 -68q2 -18 32 -22z', '#F6D3B3');
  const gut = part => { const p = (x, s) => on(part === x || part === 'all', s); return torso + p('oesophagus', tube('M60 12V48', '#F49AC1', 6)) + p('large', tube('M42 106V72H80V104', '#D98C5F', 9)) + p('small', tube('M52 82h18q5 5 0 8h-16q-5 4 0 8h16q4 4 -2 8', '#F49AC1', 4)) + p('stomach', shape('M60 44q4 6 10 4q14 -2 10 10q-6 12 -20 8q-10 -4 -6 -10q6 0 4 -10z', C.red)); };
  add('gutoesophagus', () => gut('oesophagus') + red(112, 26, 72, 26)); add('gutstomach', () => gut('stomach') + red(116, 40, 86, 54)); add('gutsmall', () => gut('small') + red(116, 96, 78, 94)); add('gutlarge', () => gut('large') + red(118, 74, 92, 84));
  add('bodyorgans', () => gut('all'));
  const lungs2 = part => { const p = (x, s) => on(part.includes(x), s); return p('lungs', shape('M52 40q-26 4 -32 46q12 8 30 0q4 -20 2 -46z', C.pink) + shape('M68 40q26 4 32 46q-12 8 -30 0q-4 -20 -2 -46z', C.pink)) + p('pipe', tube('M60 6V44M60 44L46 58M60 44L74 58', '#BFE3FF', 6)) + p('diaphragm', line('M14 106Q60 76 106 106', '#222', 12) + line('M14 106Q60 76 106 106', C.red, 7)); };
  add('partwindpipe', () => lungs2(['pipe']) + red(104, 20, 72, 20)); add('partdiaphragm', () => lungs2(['diaphragm']) + red(100, 74, 86, 90)); add('respiratory', () => lungs2(['lungs', 'pipe', 'diaphragm']));
  const cells = (y, c) => [26, 46, 66].map(x => `<ellipse cx="${x}" cy="${y}" rx="6" ry="4" fill="${c}" ${K('#222', 1.5)}/>`).join('');
  const heartR = (x, y) => shape(`M${x} ${y + 14}c-22 -14 -14 -32 0 -20c14 -12 22 6 0 20z`, C.red);
  add('artery', () => heartR(22, 58) + tube('M38 60H112', '#F27B7E', 22) + `<g transform="translate(24 0)">${cells(60, C.red)}</g>` + go(44, 92, 104, 92, C.red, 5));
  add('vein', () => tube('M8 60H82', '#8FB4EE', 22) + `<g transform="translate(-6 0)">${cells(60, C.blue)}</g>` + heartR(98, 58) + go(16, 92, 76, 92, C.blue, 5));
  add('bloodvessels', () => tube('M10 22H60L108 10M60 22L108 40', '#F27B7E', 10) + tube('M10 92H60L108 78M60 92L108 108', '#8FB4EE', 10) + heartR(20, 56));
  add('sperm', () => line('M52 60Q66 48 78 60T104 60T116 54', '#222', 4) + `<ellipse cx="36" cy="60" rx="20" ry="13" fill="#DDEBFF" ${O}/>` + ball(32, 60, 6, C.blue, 2));
  // materials, the Earth and space
  add('sieve', () => [[40, 30], [58, 24], [74, 32], [54, 40]].map(([x, y]) => ball(x, y, 8, C.grey)).join('') + shape('M14 42h78q-4 34 -39 34t-39 -34z', '#EEF2F7') + line('M26 44q4 20 16 29M42 43q3 20 8 32M58 43q0 20 -2 32M74 44q-4 20 -12 28M18 54h70M24 64h58', '#6B7688', 2) + line('M92 42h24', '#222', 8) + [[34, 88], [50, 94], [64, 86], [44, 106], [60, 108], [74, 100]].map(([x, y]) => ball(x, y, 2.5, C.wood, 1.5)).join(''));
  add('funnel', () => shape('M12 20h96l-38 46v40l-20 -10v-30z', '#BFE3FF', 4) + `<ellipse cx="60" cy="20" rx="48" ry="8" fill="#E8F4FF" ${O}/>`);
  add('muddy', () => shape('M32 44h56l-7 62h-42z', '#9C6B3F') + [[50, 60], [66, 72], [54, 86], [70, 92], [62, 56]].map(([x, y]) => ball(x, y, 3, '#5E3B1E', 1.5)).join('') + line('M28 16l11 92h42l11 -92'));
  add('particles', () => [[36, 34], [60, 30], [84, 36], [28, 58], [52, 56], [76, 60], [98, 58], [40, 82], [64, 82], [86, 86]].map(([x, y]) => ball(x, y, 11.5, C.blue) + ball(x - 3, y - 3, 2.5, '#fff', .1)).join(''));
  add('rustynail', () => `<g transform="rotate(40 60 60)">${shape('M40 10h40v12h-40z', '#C4642B') + shape('M52 22h16v68l-8 18l-8 -18z', '#C4642B')}</g>` + [[66, 44], [56, 58], [50, 72], [76, 30]].map(([x, y]) => ball(x, y, 4, '#E99A4E', 1.5)).join(''));
  const layers3 = part => { const c = (x, full, pale) => part === x ? full : pale;
    return ball(60, 60, 53, c('crust', '#8A5A3B', '#E4D8CE')) + ball(60, 60, 43, c('mantle', '#FF9F43', '#FFE9D3')) + ball(60, 60, 20, c('core', C.red, '#F9D9DA')) + { crust: red(116, 6, 100, 24), mantle: red(116, 6, 92, 34), core: red(116, 6, 74, 48) }[part]; };
  ['crust', 'mantle', 'core'].forEach(p => add('earth' + p, () => layers3(p)));
  add('groundcrack', () => shape('M6 40h108v70h-108z', '#A87B51') + shape('M6 32h108v12h-108z', '#6FBF73') + shape('M52 32l12 22l-12 16l10 18l-6 22l18 -22l-10 -18l12 -16l-10 -22z', '#2B1A10', 2));
  add('erosion', () => shape('M4 26Q40 22 58 44Q62 70 78 88H4z', '#A87B51') + shape('M4 26Q40 22 58 44L4 40z', '#6FBF73') + shape('M78 88Q90 78 116 82V112H4V88z', WATER) + [[70, 62], [82, 72], [92, 92], [104, 98]].map(([x, y]) => ball(x, y, 5, C.brown, 2)).join('') + go(66, 44, 96, 66, '#222', 4));
  const earth = `<circle cx="60" cy="62" r="32" fill="${WATER}" ${O}/><path ${o} fill="#4CB782" d="M44 42q14 -8 20 2q-2 10 -12 10q-10 0 -8 -12zM66 62q16 -6 20 4q-4 16 -14 18q-10 -8 -6 -22zM40 68q8 0 10 10q-2 6 -6 4q-6 -6 -4 -14z"/>`;
  add('earthaxis', () => `<g transform="rotate(23 60 62)">${line('M60 8V116', C.red, 5)}${earth}</g>` + `<path ${K('#222', 2)} stroke-dasharray="4 5" d="M60 6v112"/>`);
  add('earthspin', () => earth + line('M18 74Q60 108 102 74', C.red, 5) + shape('M108 66l-2 16l-13 -9z', C.red, 2));
  // forces, magnets, light and circuits
  add('forcemeter', () => ball(60, 12, 7, 'none') + shape('M46 20h28v60h-28z', '#EAF4FF') + line('M60 24l-6 4l12 5l-12 5l12 5l-6 4', '#6B7688', 2.5) + [52, 58, 64, 70, 76].map(y => line(`M68 ${y}h6`, '#222', 2)).join('') + line('M50 58h14', C.red, 4) + `<text x="56" y="75" text-anchor="middle" font-size="12" font-weight="800" fill="#222">N</text>` + line('M60 80v8q0 6 6 4') + shape('M46 92h28l5 22h-38z', C.grey));
  const box = shape('M42 44h36v36h-36z', C.wood);
  add('forcesbalanced', () => box + go(40, 62, 6, 62, C.red, 6) + go(80, 62, 114, 62, C.red, 6)); add('forcesunbalanced', () => box + go(40, 62, 22, 62, C.red, 6) + go(80, 62, 116, 62, C.red, 10));
  const bar = (x, y, l, r, w = 21) => shape(`M${x} ${y}h${w}v22h-${w}z`, l === 'N' ? C.red : C.blue) + shape(`M${x + w} ${y}h${w}v22h-${w}z`, r === 'N' ? C.red : C.blue) + [[l, x + w / 2], [r, x + w * 1.5]].map(([t, a]) => `<text x="${a}" y="${y + 16.5}" text-anchor="middle" font-size="15" font-weight="800" fill="#fff">${t}</text>`).join('');
  add('magnetsattract', () => bar(4, 36, 'N', 'S') + bar(74, 36, 'N', 'S') + go(14, 82, 54, 82, '#222', 5) + go(106, 82, 66, 82, '#222', 5)); add('magnetsrepel', () => bar(4, 36, 'S', 'N') + bar(74, 36, 'N', 'S') + go(50, 82, 10, 82, '#222', 5) + go(70, 82, 110, 82, '#222', 5));
  add('magneticfield', () => [16, 30, 44].map(r => line(`M30 60C${30 - r} ${60 - r * 1.2} ${90 + r} ${60 - r * 1.2} 90 60M30 60C${30 - r} ${60 + r * 1.2} ${90 + r} ${60 + r * 1.2} 90 60`, '#3E7BD6', 2.5)).join('') + bar(26, 49, 'S', 'N', 34));
  add('refraction', () => shape('M24 52h72l-7 58h-58z', WATER) + line('M20 22l11 88h58l11 -88') + line('M84 4L66 52', '#222', 10) + line('M84 4L66 52', C.red, 5) + line('M58 54L46 104', '#222', 10) + line('M58 54L46 104', C.red, 5));
  const lampAt = (x, y) => line(`M${x - 13} ${y - 13}l-5 -5M${x + 13} ${y - 13}l5 -5M${x} ${y - 19}v-6`, '#E0A800', 3) + ball(x, y, 12, C.yellow) + line(`M${x - 5} ${y + 3}l3 -6l4 6l3 -6`, '#222', 2), cellAt = (x, y) => shape(`M${x - 18} ${y - 9}h36v18h-36z`, C.green) + shape(`M${x + 18} ${y - 4}h5v8h-5z`, '#222');
  add('circuit', () => line('M16 44H104V96H16z') + lampAt(60, 44) + cellAt(58, 96)); add('circuitgap', () => line('M48 44H16V96H104V64M104 44V44H72M104 44L116 28') + `<g opacity=".45">${ball(60, 44, 12, '#fff')}</g>` + ball(104, 44, 4, '#222') + ball(104, 64, 4, '#222') + cellAt(58, 96)); add('circuitseries', () => line('M12 44H108V96H12z') + lampAt(38, 44) + lampAt(82, 44) + cellAt(58, 96)); add('circuitparallel', () => line('M16 32H104V100H16zM16 66H104') + lampAt(60, 32) + lampAt(60, 66) + cellAt(58, 100));
  add('energytransfer', () => cellAt(26, 74) + go(54, 74, 78, 74, '#E0A800', 7) + lampAt(98, 74) + shape('M68 34l-12 18h9l-5 16l16 -20h-9l6 -14z', C.yellow, 2));
  const small = (n, x, y, s) => Art.svg(n, s).replace('<svg ', `<svg x="${x}" y="${y}" `);
  add('foodweb', () => small('grass', 40, 82, 38) + small('rabbit', 4, 46, 38) + small('mouse', 78, 48, 36) + small('fox', 10, 2, 38) + small('owl', 72, 2, 38) + go(44, 90, 28, 82, '#222', 3) + go(74, 90, 92, 80, '#222', 3) + go(24, 50, 27, 40, '#222', 3) + go(96, 52, 93, 41, '#222', 3) + go(80, 56, 48, 34, '#222', 3));
  // 28 Dec 2026: things that were shown by another thing (a child who drinks for "pour" and "juice", a lemon for "vinegar", a musical drum for "oil", a log for "card", the fruit for the bird kiwi)
  const bottle = (glass, d, label, size) => shape('M48 6h24v14h-24z', '#8A5A3B') + shape(d, glass) + shape('M34 64h52v26h-52z', '#fff', 2) + `<text x="60" y="${77 + size * .36}" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="${size}" font-weight="800" fill="#222" textLength="${Math.min(45, label.length * size * .68)}" lengthAdjust="spacingAndGlyphs">${label}</text>`;
  add('pour', () => shape('M68 72h40l-6 40h-28z', '#EEF7FF') + line('M77 47q13 1 13 18V104', WATER, 9) + `<path fill="${WATER}" d="M71.4 90h33.2l-3.3 20h-26.6z"/>` + line('M68 72l6 40h28l6 -40') + `<g transform="rotate(55 44 44)">${line('M20 30Q2 30 4 46T22 60', '#222', 5) + shape('M20 22H58L66 18L62 68H22z', '#EEF7FF', .1)}<path fill="${WATER}" d="M65 20L62 68H32z"/>${line('M20 22H58L66 18L62 68H22z')}</g>`);
  add('vinegar', () => bottle('#F3DFA8', 'M50 20h20v14q20 8 20 26v44q0 8 -8 8h-44q-8 0 -8 -8v-44q0 -18 20 -26z', 'VINEGAR', 11));
  add('oil', () => bottle('#FFC83D', 'M50 20h20v14q20 8 20 26v44q0 8 -8 8h-44q-8 0 -8 -8v-44q0 -18 20 -26z', 'OIL', 19));
  add('juice', () => line('M62 60L74 8H92', '#222', 9) + line('M62 60L74 8H92', C.red, 5) + shape('M28 34h56l-8 76h-40z', '#fff') + `<path fill="#FFA63D" d="M30.4 50h51.2l-6.2 58.5h-38.8z"/>` + line('M28 34h56l-8 76h-40z') + ball(88, 38, 19, '#FF9F43') + ball(88, 38, 14, '#FFD9A0', 1) + line('M88 24v28M76 31l24 14M100 31l-24 14', '#FF9F43', 3));
  add('cardboard', () => shape('M14 30L88 14L106 84L32 102z', '#D9B47A') + shape('M32 102L106 84V96L32 114z', '#F0DBB2') + line('M35 111l6 -8l6 5l6 -8l6 5l6 -8l6 5l6 -8l6 5l6 -8l6 5l6 -7', '#A87B45', 2.5) + line('M28 42L86 29M33 58L62 51', '#C09A5E', 3));
  add('kiwibird', () => `<path ${K('#6BBF59', 5)} d="M8 106h104"/>` + line('M46 86v18h10M64 86v18h10', '#222', 5) + shape('M22 64Q24 34 58 36Q74 24 92 36Q100 46 90 56Q88 88 54 90Q22 90 22 64z', C.brown) + line('M94 44Q112 50 110 78', '#222', 7) + line('M94 44Q112 50 110 78', '#E3C08A', 3) + ball(84, 42, 2.6, '#222', 1) + line('M36 54l-5 10M50 50l-5 10M64 54l-5 10M42 72l-5 9M58 70l-5 10M72 68l-4 10', '#5E3B1E', 2.5));
  add('clingfilm', () => shape('M30 40H94V104l-11 -6l-10 6l-11 -6l-11 6l-10 -6l-11 6z', '#DDF0FF') + line('M42 58L58 48M44 72L74 52M52 82L84 60', '#fff', 4) + `<rect x="14" y="18" width="92" height="28" rx="14" fill="#BFE3FF" ${O}/><ellipse cx="94" cy="32" rx="10" ry="14" fill="#EEF7FF" ${O}/><ellipse cx="94" cy="32" rx="4" ry="6" fill="${C.wood}" ${o}/>`);
  // English 2: the word was shown by a drawing of the same name with another meaning (a rooster that crows for the bird crow, a boat that sinks for the kitchen sink, a champion's title for the title of a book, two children for women)
  add('crowbird', () => line('M8 104h104', C.brown, 6) + line('M56 86v18h-7M70 86v18h-7', '#222', 4) + shape('M10 92L36 70Q34 40 68 32Q90 26 97 45L114 53L97 58Q98 86 66 90Q46 91 36 84z', '#30343F') + shape('M42 64Q62 50 84 62Q76 84 48 82z', '#4A5062', 2) + shape('M95 46L114 53L96 58z', '#8A93A5', 2) + ball(85, 45, 4.5, '#fff', 1.5) + `<circle cx="86" cy="45" r="2.2" fill="#222"/>`);
  add('kitchensink', () => line('M40 62V30Q40 14 57 14Q74 14 74 30V36', '#222', 12) + line('M40 62V30Q40 14 57 14Q74 14 74 30V36', '#B9C3D2', 7) + shape('M14 66h92l-7 34q-2 9 -11 9h-56q-9 0 -11 -9z', '#EEF3F9') + `<ellipse ${K('#222', 3)} fill="#fff" cx="60" cy="66" rx="46" ry="12"/><ellipse ${K('#222', 2)} fill="${WATER}" cx="62" cy="67" rx="34" ry="7"/>` + line('M74 42V66', WATER, 6) + shape('M20 40h14v8h-14z', C.red) + line('M34 44h4', '#222', 4));
  add('booktitle', () => shape('M22 8h74a4 4 0 0 1 4 4v92h-74a6 6 0 0 1 -6 -6v-84a6 6 0 0 1 6 -6z', C.blue) + shape('M20 98h80v12h-76q-8 -4 -4 -12z', '#fff') + shape('M34 22h52v26h-52z', '#fff', 2) + `<text x="60" y="40" text-anchor="middle" font-family="Lexend, Arial, sans-serif" font-size="13" font-weight="800" fill="#222">My Cat</text>` + `<rect ${K(C.red, 4)} fill="none" x="26" y="14" width="68" height="42" rx="10"/>` + shape('M44 90v-14l-1 -11 8 6h18l8 -6 -1 11v14z', '#FFB454') + ball(53, 79, 1.6, '#222', 1) + ball(67, 79, 1.6, '#222', 1));
  add('women', () => [[28, 110, .92, C.purple, '#3B2A1E', '#8D5A3C'], [92, 110, .92, C.green, '#6B3A1E', C.skin], [60, 112, 1.06, C.red, '#222', '#D9A06B']].map(([x, y, s, top, hair, skin]) => window.CamTermKit.kid(x, y, s, { top, hair, skin, long: true }) + `<path ${O} fill="${top}" transform="translate(${x} ${y}) scale(${s})" d="M-10 -28h20l8 20h-36z"/>`).join(''));
  // signs (emoji-art.js)
  add('cyclearrows', () => tube('M26 48A38 38 0 0 1 92 42M94 72A38 38 0 0 1 28 78', '#3E7BD6', 6) + shape('M100 22v26h-26z', '#3E7BD6') + shape('M20 98v-26h26z', '#3E7BD6'));
  add('stopwatch', () => shape('M52 8h16v12h-16z', C.grey) + line('M94 30l8 -8', '#222', 8) + ball(60, 66, 42, '#fff', 5) + [0, 90, 180, 270].map(a => line(`M60 32v7`, '#222', 4).replace('<path ', `<path transform="rotate(${a} 60 66)" `)).join('') + line('M60 66L78 48', C.red, 5) + ball(60, 66, 4, '#222', 1));
  add('gradcap', () => shape('M32 58v26q28 18 56 0v-26z', '#3A4256') + shape('M60 22L116 50L60 78L4 50z', '#222B3D') + line('M60 50L98 60V88', C.yellow, 4) + shape('M93 86h10l3 18h-16z', C.yellow, 2));
  add('magnifier', () => line('M76 76L106 106', '#222', 17) + line('M78 78L104 104', C.wood, 10) + ball(50, 50, 34, '#DDF0FF', 7) + line('M32 48A19 19 0 0 1 48 31', '#fff', 5));
  add('hotdrink', () => line('M84 60h8q14 0 14 14t-14 14h-10', '#222', 7) + shape('M22 52h64v36q0 20 -20 20h-24q-20 0 -20 -20z', C.red) + line('M40 40q-8 -8 0 -16t0 -14M62 40q-8 -8 0 -16t0 -14', C.grey, 4));
  add('strawcup', () => line('M66 40L74 6H92', '#222', 9) + line('M66 40L74 6H92', C.red, 5) + shape('M26 36h68l-8 76h-52z', '#7CC4F5') + shape('M22 28h76v12h-76z', '#fff') + shape('M30 62h60l-3 24h-54z', '#fff', 2));
  add('cogwheel', () => [0, 45, 90, 135].map(a => `<rect x="50" y="8" width="20" height="104" rx="4" fill="${C.grey}" ${O} transform="rotate(${a} 60 60)"/>`).join('') + ball(60, 60, 36, C.grey) + [0, 45, 90, 135].map(a => `<rect x="52" y="12" width="16" height="96" fill="${C.grey}" transform="rotate(${a} 60 60)"/>`).join('') + ball(60, 60, 15, '#fff', 4));
  add('trireddown', () => shape('M12 24h96l-48 80z', C.red, 4));
  add('cricketbat', () => `<g transform="rotate(38 60 60)">${shape('M54 0h12v34h-12z', C.blue) + shape('M48 34h24l3 78q-15 8 -30 0z', '#E3B778') + line('M60 44v60', '#B98A4B', 2)}</g>` + ball(24, 32, 11, C.red) + line('M17 27q7 5 14 10', '#fff', 2));
  add('football', () => ball(60, 60, 46, '#fff', 4) + shape('M60 42l17 13l-7 20h-20l-7 -20z', '#222') + line('M60 42V16M77 55l24 -10M70 75l15 22M50 75l-15 22M43 55l-24 -10') + shape('M46 16l14 8l14 -8q-14 -5 -28 0zM98 34l-2 14l9 10q3 -12 -7 -24zM22 34l2 14l-9 10q-3 -12 7 -24zM92 90l-10 4l-4 11q9 -4 14 -15zM28 90l10 4l4 11q-9 -4 -14 -15z', '#222', 2));
  Object.entries({ green: C.green, blue: C.blue, yellow: C.yellow, orange: C.orange, purple: C.purple, pink: C.pink, grey: C.grey, black: '#333' }).forEach(([n, c]) => add('heart' + n, () => shape('M60 104C10 72 10 24 38 20Q54 18 60 34Q66 18 82 20C110 24 110 72 60 104z', c, 5)));
  add('diamondblue', () => shape('M60 14l46 46l-46 46l-46 -46z', C.blue, 4)); add('diamondorange', () => shape('M60 14l46 46l-46 46l-46 -46z', C.orange, 4));
  add('pickaxe', () => line('M34 104L78 36', '#222', 13) + line('M34 104L78 36', C.wood, 8) + shape('M34 26Q74 6 110 62L102 66Q74 28 38 36z', C.grey));
  add('housefly', () => line('M46 60L22 48M46 68H18M48 76L26 92M74 60L98 48M74 68H102M72 76L94 92', '#222', 3.5) + `<ellipse cx="60" cy="78" rx="16" ry="24" fill="#4A5568" ${O}/><ellipse cx="38" cy="84" rx="10" ry="25" fill="#DDF0FF" opacity=".9" ${o} transform="rotate(24 38 84)"/><ellipse cx="82" cy="84" rx="10" ry="25" fill="#DDF0FF" opacity=".9" ${o} transform="rotate(-24 82 84)"/>` + ball(60, 48, 13, '#4A5568') + ball(50, 34, 9, C.red) + ball(70, 34, 9, C.red));
  add('computermouse', () => line('M60 30Q60 8 84 8', '#222', 4) + `<rect x="30" y="28" width="60" height="84" rx="30" fill="#EEF2F7" ${K('#222', 4)}/>` + line('M31 62H89M60 28V62', '#222', 3) + `<rect x="55" y="38" width="10" height="16" rx="5" fill="${C.blue}" ${o}/>`);
  add('panbalance', () => line('M60 22V98M34 104h52', '#222', 7) + line('M18 30H102', '#222', 6) + line('M18 30L6 62M18 30L30 62M102 30L90 62M102 30L114 62', '#222', 2) + shape('M2 62h32q-4 14 -16 14t-16 -14z', C.yellow) + shape('M86 62h32q-4 14 -16 14t-16 -14z', C.yellow) + ball(60, 22, 6, C.yellow));
  // words of Mathematics 1 to 5 for the word banks and the word games. All begin with math, because vocab-art.js gives a word the drawing of its own name, and row, double or odd mean other things in the English course
  const { T } = window.CamTermKit, dots = (a, c = C.blue, r = 9) => a.map(([x, y]) => ball(x, y, r, c, 2.5)).join(''), rowOf = (n, y, d = 26) => Array.from({ length: n }, (_, i) => [60 + (i - (n - 1) / 2) * d, y]);
  const tile = (x, y, t, c = '#fff', w = 32, h = 40, z = 24) => `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="7" fill="${c}" ${O}/>` + T(x, y + z * .36, t, z), PALE = '#DCE6F5';
  const array = hit => [34, 60, 86].map((y, r) => rowOf(4, y).map(([x], c) => ball(x, y, 9, hit(r, c) ? C.red : PALE, 2.5)).join('')).join('');
  add('mathtimes', () => line('M34 34L86 86M86 34L34 86', C.orange, 13)); add('matharray', () => [34, 60, 86].map(y => dots(rowOf(4, y))).join(''));
  add('mathrow', () => array(r => r === 1)); add('mathcolumn', () => array((r, c) => c === 1));
  add('mathgroups', () => [[32, 36], [88, 36], [60, 86]].map(([x, y]) => ball(x, y, 25, '#FFF3C9') + dots([[x, y - 11], [x - 10, y + 7], [x + 10, y + 7]], C.blue, 6)).join(''));
  add('mathdouble', () => shape('M10 34h100v52h-100z', '#fff') + line('M60 34v52') + [0, 50].map(d => dots([[22 + d, 46], [35 + d, 60], [48 + d, 74]], C.red, 6)).join(''));
  add('mathmultiple', () => tile(22, 60, '4', C.yellow) + tile(60, 60, '8', C.yellow) + tile(98, 60, '12', C.yellow)); add('mathproduct', () => T(60, 44, '3 × 4 =', 27) + tile(60, 82, '12', C.yellow, 54));
  add('mathinverse', () => tile(26, 60, '×', '#FFE3C2', 38, 44, 32) + tile(94, 60, '÷', '#CFE2FF', 38, 44, 32) + go(36, 24, 84, 24, C.red, 4) + go(84, 96, 36, 96, C.red, 4));
  add('mathsymbol', () => shape('M30 34l26 46h-52z', C.green) + T(86, 74, '= 7', 34)); add('mathunknown', () => tile(60, 60, '?', C.yellow, 66, 72, 50));
  add('mathoperation', () => [['+', 34, 34, C.green], ['−', 86, 34, C.red], ['×', 34, 86, C.orange], ['÷', 86, 86, C.blue]].map(([t, x, y, c]) => `<rect x="${x - 22}" y="${y - 22}" width="44" height="44" rx="8" fill="#fff" ${O}/>` + T(x, y + 13, t, 38, c)).join(''));
  add('mathsum', () => T(60, 44, '2 + 3 =', 27) + tile(60, 82, '5', C.yellow, 44)); add('mathdifference', () => shape('M10 30h100v22h-100z', C.blue) + shape('M10 68h62v22h-62z', C.green) + `<rect x="72" y="68" width="38" height="22" fill="#FFF3C9" ${K(C.red, 3)} stroke-dasharray="6 5"/>`);
  const pairs = n => Array.from({ length: n }, (_, i) => `<rect x="${12 + i * 34}" y="26" width="28" height="68" rx="14" fill="#E3F6EA" ${o}/>` + dots([[26 + i * 34, 45], [26 + i * 34, 75]], C.green, 9)).join('');
  add('matheven', () => pairs(3)); add('mathodd', () => pairs(2) + dots([[94, 60]], C.red, 10)); add('mathdigit', () => tile(22, 60, '4') + tile(60, 60, '7', C.yellow) + tile(98, 60, '2'));
  add('mathterm', () => [['2', 16], ['5', 45], ['8', 75], ['11', 104]].map(([t, x], i) => tile(x, 74, t, i === 2 ? C.yellow : '#fff', 27, 36, 18)).join('') + go(75, 18, 75, 50, C.red, 4));
  add('mathrule', () => tile(26, 80, '5') + tile(94, 80, '8') + line('M28 54Q60 12 88 46', C.red, 4) + shape('M93 54l-13 -4l9 -10z', C.red, 2) + T(60, 24, '+ 3', 22, C.red));
  add('mathlinear', () => line('M12 104V86H36V66H60V46H84V26H108', C.blue, 6) + [[12, 86], [36, 66], [60, 46], [84, 26]].map(([x, y]) => ball(x, y, 5, C.red, 2)).join(''));
  add('mathsquare', () => shape('M20 20h80v80h-80z', '#EAF2FF', 2) + [34, 60, 86].map(y => dots(rowOf(3, y))).join('')); add('mathtriangular', () => [1, 2, 3, 4].map(n => dots(rowOf(n, 4 + n * 23), C.green)).join(''));
  add('mathprime', () => shape('M6 62h108v30h-108z', '#EAF2FF', 2) + dots(rowOf(5, 77, 21), C.blue, 8) + T(60, 44, '5', 34)); add('mathcomposite', () => shape('M22 48h76v58h-76z', '#EAF2FF', 2) + dots(rowOf(3, 64, 24), C.blue, 8) + dots(rowOf(3, 90, 24), C.blue, 8) + T(60, 36, '6', 34));
  add('mathfactor', () => tile(24, 42, '3', C.yellow) + T(60, 52, '×', 26) + tile(96, 42, '4', C.yellow) + T(60, 100, '= 12', 28)); add('mathnegative', () => line('M8 84H112') + [16, 38, 60, 82, 104].map(x => line(`M${x} 77v14`, '#222', 3)).join('') + T(82, 112, '0', 19) + ball(16, 84, 8, C.blue) + T(34, 54, '−3', 38, C.blue));
  const disc = '<circle cx="60" cy="60" r="46" fill="#FFF3C9" ' + K('#222', 4) + '/>';
  add('mathhalf', () => disc + shape('M60 14A46 46 0 0 0 60 106z', C.blue, 4)); add('mathwhole', () => ball(60, 60, 48, '#D9902F', 4) + ball(60, 60, 39, C.yellow, 2) + dots([[46, 44], [74, 42], [60, 64], [40, 72], [78, 74]], C.red, 7)); add('mathpart', () => disc + line('M60 14V106M14 60H106') + shape('M60 60V14A46 46 0 0 1 106 60z', C.red, 4));
  add('mathequal', () => shape('M6 30h36v60h-36z', C.blue) + shape('M78 30h36v60h-36z', C.blue) + line('M52 52h16M52 68h16', '#222', 5)); add('mathshare', () => dots(rowOf(4, 18, 22), C.red) + go(44, 34, 32, 66, '#222', 4) + go(76, 34, 88, 66, '#222', 4) + [30, 90].map(x => `<ellipse cx="${x}" cy="88" rx="26" ry="17" fill="#fff" ${O}/>` + dots([[x - 10, 86], [x + 10, 86]], C.red)).join(''));
  const rule = (y, h = 30) => shape(`M6 ${y}h108v${h}h-108z`, C.yellow) + Array.from({ length: 8 }, (_, i) => line(`M${18 + i * 12} ${y}v${i % 2 ? 9 : 14}`, '#222', 2.5)).join(''), both = (x1, x2, y) => go(60, y, x1, y, C.red, 4) + go(60, y, x2, y, C.red, 4);
  add('mathcentimetre', () => shape('M6 62h108v36h-108z', C.yellow) + [6, 42, 78, 114].map(x => line(`M${x} 62v18`)).join('') + line('M6 50H42', C.red, 7) + T(26, 36, '1 cm', 20, C.red) + ['0', '1', '2', '3'].map((t, i) => T([13, 49, 85, 106][i], 94, t, 13)).join(''));
  add('mathmetre', () => window.CamTermKit.kid(38, 108, 1.15, { arms: 'wave' }) + shape('M76 20h16v88h-16z', C.yellow) + [36, 52, 68, 84].map(y => line(`M76 ${y}h8`, '#222', 2.5)).join('') + T(84, 14, '1 m', 16) + line('M10 109H112'));
  add('mathlength', () => shape('M12 34h72l24 15l-24 15h-72z', C.green) + both(12, 108, 86)); add('mathline', () => line('M14 60H106', '#222', 6));
  add('mathmeasure', () => shape('M6 30h76l18 13l-18 13h-76z', '#7CC4F5') + rule(64, 34)); add('mathlonger', () => shape('M10 30h100v24h-100z', C.red) + shape('M10 68h54v24h-54z', PALE));
})();
