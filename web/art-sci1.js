/* CamDay drawings for Science Stages 3-6 reasoning questions, same house style as art-terms1.js (CamTermKit).
   Stage 3 lesson 2.4 (filtering): filtercup, filtermix, filterstay, grainbig, grainsmall, grainheavy.
   Stage 4 lesson 5.6 (shadows): postaway, posttoward, postshort, sunhigher, postsmaller, sunbrighter.
   Phases of the Moon (moonnew … moonwancrescent), peas, ironnail, and answers of the reasoning questions (falledge … twochanges). */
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
})();
