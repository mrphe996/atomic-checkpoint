/* CamDay drawings for ESL Stage 1, Unit 2 of the book-aligned course (Family time): at home, a house, the short a words,
   food for the shopping list and music. Same house style as art-terms1.js (CamTermKit). */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, A, C, kid, house, sun, cloud } = window.CamTermKit;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };
  const note = (x, y, c = '#9B6BD9') => `<g ${A('artFloat', 2)}><path ${K(c, 3)} fill="none" d="M${x + 6} ${y}v-18l10 -3v18"/><ellipse fill="${c}" cx="${x + 3}" cy="${y}" rx="4" ry="3"/><ellipse fill="${c}" cx="${x + 13}" cy="${y - 3}" rx="4" ry="3"/></g>`;

  // at home
  add('dance', () => `<g ${A('artBounce', 1)}>${kid(42, 112, 1.15, { top: C.pink, long: true, hair: '#6B3A1E', arms: 'up', legs: 'tiptoe' })}</g><g ${A('artBounce', 1.2)}>${kid(82, 112, 1.15, { top: C.blue, arms: 'out', legs: 'jump' })}</g>` + note(10, 34) + note(96, 26, C.orange));
  add('tv', () => `<rect ${O} fill="#2F3B4C" x="14" y="18" width="92" height="64" rx="8"/><rect ${o} fill="${C.sky}" x="22" y="26" width="76" height="48" rx="4"/>
    <g ${A('artFloat', 2)}>${sun(44, 44, 7)}${cloud(76, 50, .7)}</g><path ${K('#222', 3)} d="M50 82l-8 14M70 82l8 14"/><rect ${O} fill="${C.wood}" x="22" y="96" width="76" height="10" rx="3"/>`);
  add('games', () => `<rect ${O} fill="${C.yellow}" x="12" y="30" width="96" height="68" rx="6"/>` +
    [...Array(5)].map((_, i) => `<rect ${o} fill="${[C.red, C.blue, C.green, C.orange, C.purple][i]}" x="${20 + i * 17}" y="40" width="14" height="14" rx="2"/><rect ${o} fill="${[C.green, C.orange, C.purple, C.red, C.blue][i]}" x="${20 + i * 17}" y="74" width="14" height="14" rx="2"/>`).join('') +
    `<g ${A('artHop', 1.4)}><rect ${O} fill="#fff" x="46" y="52" width="22" height="22" rx="4"/><circle cx="52" cy="58" r="2.5" fill="#222"/><circle cx="62" cy="68" r="2.5" fill="#222"/><circle cx="57" cy="63" r="2.5" fill="#222"/></g>
    <path ${O} fill="${C.red}" d="M84 62l6 -12 6 12z"/><circle ${O} fill="${C.red}" cx="90" cy="48" r="4"/>`);
  add('house', () => `<rect fill="#E9F6FF" x="0" y="0" width="120" height="120" rx="10" opacity=".6"/>${house(60, 108, 2.3)}`);

  // short a
  add('map', () => `<path ${O} fill="#F6E2B3" d="M12 26l30 -8 36 10 30 -8v76l-30 8 -36 -10 -30 8z"/><path ${o} fill="none" d="M42 18v76M78 28v76"/>
    <path ${K(C.red, 3)} fill="none" stroke-dasharray="5 6" d="M22 86q16 -24 36 -10t36 -36"/><path ${K(C.red, 5)} d="M86 32l10 10M96 32l-10 10"/><path ${O} fill="#5DBB63" d="M20 40q8 -10 16 0q-8 6 -16 0z"/>`);
  add('cap', () => `<g ${A('artFloat', 2.4)}><path ${O} fill="${C.blue}" d="M22 74q0 -44 38 -44t38 44z"/><path ${O} fill="${C.blue}" d="M60 74h46q4 10 -6 12h-40z"/><path ${o} fill="none" d="M60 30v44M40 40q-6 16 -4 34M80 40q6 16 4 34"/><circle ${O} fill="${C.red}" cx="60" cy="30" r="5"/></g>`);

  // food and music
  add('chicken', () => `<ellipse fill="#000" opacity=".08" cx="60" cy="104" rx="40" ry="6"/><g ${A('artBounce', 1.6)}><path ${O} fill="#E8A94A" d="M20 70q0 -30 34 -30q30 0 36 22q4 22 -26 30q-44 6 -44 -22z"/>
    <path ${O} fill="#F6D08A" d="M30 64q10 -12 28 -10"/><path ${O} fill="#E8A94A" d="M84 60l16 -12"/><circle ${O} fill="#fff" cx="102" cy="46" r="6"/><circle ${O} fill="#fff" cx="98" cy="38" r="5"/></g>`);
  add('music', () => `<rect ${O} fill="#fff" x="12" y="58" width="96" height="36" rx="5"/>` + [...Array(7)].map((_, i) => `<path ${o} d="M${25 + i * 12} 58v36"/>`).join('') +
    [0, 1, 3, 4, 5].map(i => `<rect fill="#222" x="${21 + i * 12}" y="58" width="8" height="20" rx="1"/>`).join('') + note(28, 46) + note(74, 40, C.orange));
})();
