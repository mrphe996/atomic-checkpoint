/* CamDay drawings for Science Stages 3-6 reasoning questions, same house style as art-terms1.js (CamTermKit).
   Stage 3 lesson 2.4 (filtering): filtercup, filtermix, filterstay, grainbig, grainsmall, grainheavy.
   Stage 4 lesson 5.6 (shadows): postaway, posttoward, postshort, sunhigher, postsmaller, sunbrighter. */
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
})();
