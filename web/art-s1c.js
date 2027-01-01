/* CamDay drawings for ESL Stage 1, Units 2-9 of the book-aligned course: Unit 2 (Family time) at home, a house, short a, food and music;
   Unit 3 (Fun and games) ball moves, rock-paper-scissors, next to, short u and the pond;
   Unit 4 (Making things) clothes, puppets, shapes, the mural, short e and the shoemaker;
   Unit 5 (On the farm) farm work, life cycles, vegetables, short i and the little red hen. Same house style as art-terms1.js (CamTermKit). */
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

  // Unit 3: ball moves
  const ball = (x, y, r = 9, c = C.red) => `<circle ${O} fill="${c}" cx="${x}" cy="${y}" r="${r}"/><path ${o} fill="none" d="M${x - r} ${y}q${r} ${-r * .6} ${2 * r} 0"/>`;
  add('kick', () => `${kid(54, 112, 1.2, { top: C.green, arms: 'out', legs: 'run' })}<g ${A('artRoll', 1.6)}>${ball(92, 100, 10, '#fff')}</g>`);
  add('bounce', () => `${kid(46, 112, 1.2, { top: C.orange, long: true, hair: '#222', arms: 'point' })}<g ${A('artBounce', .8)}>${ball(78, 92, 10, C.orange)}</g><path ${K('#9AA5B8', 3)} d="M70 112h18"/>`);
  add('roll', () => `${kid(36, 112, 1.2, { top: C.blue, arms: 'point', legs: 'kneel' })}<g ${A('artRoll', 2)}>${ball(70, 102, 10, C.purple)}</g><path ${K('#9AA5B8', 3)} stroke-dasharray="4 6" d="M64 113h50"/>`);
  add('hit', () => `${kid(40, 112, 1.2, { top: C.red, arms: 'out' })}<g ${A('artHit', .9, '0% 100%')}><path ${K('#8A5A3B', 5)} d="M58 70l22 -22"/><ellipse ${O} fill="${C.red}" cx="86" cy="42" rx="10" ry="12"/></g>${ball(106, 36, 6, '#fff')}`);
  // rock, paper, scissors (and the game's water)
  add('rock', () => `<ellipse fill="#000" opacity=".08" cx="60" cy="100" rx="42" ry="7"/><path ${O} fill="#A8AFBB" d="M18 96q-6 -30 18 -44q20 -14 44 -4q26 10 24 34q-2 16 -16 14z"/><path ${o} fill="none" d="M40 62q8 -6 18 -4M70 70q8 2 12 10"/>`);
  add('paper', () => `<g ${A('artFloat', 2.4)}><path ${O} fill="#fff" d="M28 18h50l16 16v70H28z"/><path ${o} fill="#E9EEF5" d="M78 18v16h16"/>${[40, 52, 64, 76, 88].map(y => `<path ${K('#9AA5B8', 3)} d="M38 ${y}h44"/>`).join('')}</g>`);
  add('scissors', () => `<g ${A('artKick', 1.6, '50% 55%')}><path ${K('#9AA5B8', 6)} d="M60 62l38 -44"/><path ${K('#7C8696', 6)} d="M60 62l-38 -44"/></g><circle ${O} fill="none" cx="44" cy="88" r="14" stroke="${C.red}" stroke-width="7"/><circle ${O} fill="none" cx="76" cy="88" r="14" stroke="${C.red}" stroke-width="7"/><path ${K(C.red, 7)} d="M52 77l8 -15 8 15"/>`);
  add('water', () => `<path ${O} fill="#fff" d="M34 22h52l-8 84H42z"/><path fill="#7CC4F5" d="M37 50h46l-6 54H43z"/><path ${o} fill="none" d="M34 22h52l-8 84H42z"/><g ${A('artFloat', 1.8)}><path ${o} fill="#BFE3FF" d="M60 8q8 10 0 14q-8 -4 0 -14z"/></g><path fill="#fff" opacity=".7" d="M44 56h6l-3 40h-4z"/>`);
  // where: next to
  add('nextto', () => `<path ${O} fill="${C.wood}" d="M14 62h62v10H14z"/><path ${O} fill="none" d="M20 72v38M70 72v38"/><g ${A('artBounce', 1.4)}><g transform="translate(97 109) scale(.75)"><path ${K('#222', 4)} fill="${C.yellow}" d="M-22-14c0 14 10 14 22 14s24-2 24-14c-10 4-18 0-22-6-8 2-16 2-24 6z"/><circle ${K('#222', 4)} fill="${C.yellow}" cx="10" cy="-26" r="10"/><path ${K('#222', 2.6)} fill="${C.orange}" d="M18-26l10 3-10 4z"/><circle fill="#222" cx="12" cy="-28" r="2"/></g></g>`);
  // short u
  add('bug', () => `<g ${A('artBounce', .9)}><path ${K('#222', 3)} d="M46 64l-14 -6M46 74h-16M48 84l-14 8M74 64l14 -6M74 74h16M72 84l14 8M54 44q-6 -12 -14 -14M66 44q6 -12 14 -14"/><ellipse ${O} fill="${C.purple}" cx="60" cy="74" rx="20" ry="24"/><path ${o} d="M60 52v46"/><circle ${O} fill="#3B2A5E" cx="60" cy="50" r="10"/><circle fill="${C.red}" cx="52" cy="72" r="4"/><circle fill="${C.red}" cx="68" cy="84" r="4"/></g>`);
  add('sun', () => `<g ${A('artSpin', 12)}>${sun(60, 60, 26).replace(/r="26"/, 'r="26"')}</g><circle ${O} fill="#FFD43B" cx="60" cy="60" r="26"/><circle fill="#222" cx="52" cy="56" r="3"/><circle fill="#222" cx="68" cy="56" r="3"/><path ${o} fill="none" d="M50 68q10 8 20 0"/>`);
  add('nut', () => `<ellipse fill="#000" opacity=".08" cx="60" cy="102" rx="30" ry="6"/><path ${O} fill="#B5773C" d="M30 66q0 -26 30 -26t30 26q0 32 -30 34t-30 -34z"/><path ${O} fill="#7A4A22" d="M26 58q34 -26 68 0q-34 10 -68 0z"/><path ${o} fill="none" d="M46 74q14 10 28 0"/><path ${K('#5A3416', 4)} d="M60 34v-12"/>`);
  add('truck', () => `<g ${A('artDrive', 2)}><rect ${O} fill="${C.orange}" x="10" y="44" width="60" height="40" rx="4"/><path ${O} fill="${C.blue}" d="M70 56h22l16 16v12H70z"/><rect ${o} fill="${C.sky}" x="76" y="60" width="14" height="10"/><circle ${O} fill="#333" cx="32" cy="88" r="10"/><circle ${O} fill="#333" cx="88" cy="88" r="10"/><circle fill="#ccc" cx="32" cy="88" r="4"/><circle fill="#ccc" cx="88" cy="88" r="4"/></g>`);
  add('rug', () => `<path ${O} fill="${C.red}" d="M14 46h92v44H14z"/><path ${O} fill="${C.yellow}" d="M24 54h72v28H24z"/><path ${o} fill="${C.green}" d="M60 58l12 10 -12 10 -12 -10z"/>${[20, 32, 44, 56, 68, 80, 92, 100].map(x => `<path ${o} d="M${x} 90v8M${x} 46v-8"/>`).join('')}`);
  add('pond', () => `<ellipse ${O} fill="#7CC4F5" cx="60" cy="76" rx="50" ry="22"/><g ${A('artFloat', 2)}><ellipse ${K('#fff', 2)} fill="none" cx="46" cy="74" rx="12" ry="4"/></g><path ${O} fill="#5DBB63" d="M80 70q12 -8 18 4q-10 6 -18 -4z"/><path ${K('#3E8E41', 4)} fill="none" d="M18 64q-4 -22 4 -34M26 62q4 -20 12 -28M104 66q4 -20 -2 -32"/><ellipse ${o} fill="#8A5A3B" cx="22" cy="30" rx="4" ry="8"/><ellipse ${o} fill="#8A5A3B" cx="38" cy="34" rx="4" ry="8"/>`);

  // Unit 4: clothes
  add('trousers', () => `<path ${O} fill="${C.purple}" d="M34 14h52l6 92H68l-8 -62 -8 62H28z"/><path ${o} fill="none" d="M34 26h52M60 26v18"/>`);
  add('jacket', () => `<path ${O} fill="${C.blue}" d="M40 14l20 10 20 -10 22 14 8 44 -14 4 -4 -26v62H38V48l-4 26 -14 -4 8 -44z"/><path ${o} fill="none" d="M60 24v78M52 22l8 22 8 -22"/><circle fill="#fff" cx="64" cy="56" r="2.5"/><circle fill="#fff" cx="64" cy="72" r="2.5"/><circle fill="#fff" cx="64" cy="88" r="2.5"/>`);
  add('skirt', () => `<g ${A('artKick', 2.4, '50% 0%')}><path ${O} fill="${C.pink}" d="M40 24h40l22 76H18z"/><path ${o} fill="none" d="M46 30l-12 68M60 30v70M74 30l12 68"/><rect ${O} fill="${C.red}" x="38" y="18" width="44" height="10" rx="3"/></g>`);
  add('glasses', () => `<circle ${K('#222', 5)} fill="#DDF2FF" cx="38" cy="62" r="18"/><circle ${K('#222', 5)} fill="#DDF2FF" cx="82" cy="62" r="18"/><path ${K('#222', 5)} fill="none" d="M56 60q4 -6 8 0M20 58l-10 -8M100 58l10 -8"/><path fill="#fff" opacity=".8" d="M30 54q4 -6 10 -6l-10 10zM74 54q4 -6 10 -6l-10 10z"/>`);
  // puppets
  add('glove', () => `<g ${A('artFloat', 2.4)}><path ${O} fill="${C.yellow}" d="M38 108V62l-10 -16q-4 -8 4 -10l14 16V22q0 -6 6 -6t6 6v28V14q0 -6 6 -6t6 6v36V20q0 -6 6 -6t6 6v34V32q0 -6 6 -6t6 6v42q0 22 -16 34z"/><path ${O} fill="${C.red}" d="M33 98h54v17H33z"/><path ${o} d="M46 98v17M60 98v17M74 98v17"/></g>`);
  add('spoon', () => `<g ${A('artKick', 2.2, '50% 90%')}><ellipse ${O} fill="#D9DEE6" cx="60" cy="34" rx="18" ry="24"/><path ${K('#222', 9)} d="M60 58v52"/><path ${K('#D9DEE6', 5)} d="M60 58v52"/><path fill="#fff" opacity=".7" d="M50 24q4 -8 10 -8l-8 12z"/></g>`);
  add('crown', () => `<path ${O} fill="${C.yellow}" d="M18 90l-4 -54 26 24 20 -36 20 36 26 -24 -4 54z"/><rect ${O} fill="${C.yellow}" x="18" y="88" width="84" height="14" rx="3"/><circle ${o} fill="${C.red}" cx="60" cy="72" r="6"/><circle ${o} fill="${C.blue}" cx="38" cy="78" r="5"/><circle ${o} fill="${C.green}" cx="82" cy="78" r="5"/>`);
  add('puppet', () => `<g ${A('artBounce', 1.4)}><path ${O} fill="${C.green}" d="M36 112V48q0 -30 24 -30t24 30v64z"/><circle ${O} fill="#fff" cx="50" cy="40" r="8"/><circle ${O} fill="#fff" cx="70" cy="40" r="8"/><circle fill="#222" cx="52" cy="41" r="3.5"/><circle fill="#222" cx="68" cy="41" r="3.5"/><path ${O} fill="${C.red}" d="M44 60q16 14 32 0q-16 4 -32 0z"/><path ${o} fill="${C.purple}" d="M48 18q-4 -10 4 -12M60 16q0 -10 6 -12M72 18q6 -8 10 -4"/></g>`);
  // shapes
  add('circle', () => `<circle ${K('#222', 5)} fill="${C.blue}" cx="60" cy="60" r="40"/>`);
  add('square', () => `<rect ${K('#222', 5)} fill="${C.red}" x="22" y="22" width="76" height="76"/>`);
  add('triangle', () => `<path ${K('#222', 5)} fill="${C.green}" d="M60 16l46 84H14z"/>`);
  add('rectangle', () => `<rect ${K('#222', 5)} fill="${C.yellow}" x="10" y="34" width="100" height="52"/>`);
  add('diamond', () => `<path ${K('#222', 5)} fill="${C.purple}" d="M60 10l40 50 -40 50 -40 -50z"/>`);
  // the mural
  add('paint', () => `<rect ${O} fill="#fff" x="14" y="56" width="48" height="50" rx="4"/><path ${o} fill="${C.blue}" d="M14 70h48v36H14z"/><ellipse ${O} fill="#fff" cx="38" cy="56" rx="24" ry="6"/><ellipse fill="${C.blue}" cx="38" cy="57" rx="20" ry="4"/>
    <g ${A('artKick', 1.6, '20% 90%')}><path ${K('#8A5A3B', 6)} d="M66 104l34 -64"/><path ${O} fill="${C.blue}" d="M98 44l6 -14 10 6 -8 12z"/></g>`);
  add('jet', () => `<g ${A('artDrive', 2.2)}><path ${O} fill="${C.red}" d="M10 64q6 -12 30 -12h50q20 0 22 10t-22 10H40q-24 0 -30 -8z"/><path ${O} fill="${C.red}" d="M50 54l20 -26h12l-8 26zM54 70l14 22h10l-6 -22zM16 58l-6 -18h10l10 14z"/><circle fill="${C.sky}" cx="92" cy="60" r="4"/><circle fill="${C.sky}" cx="80" cy="60" r="4"/></g>`);
  add('star', () => `<g ${A('artGrowBig', 2)}><path ${K('#222', 4)} fill="${C.yellow}" d="M60 10l14 30 32 4 -24 22 6 32 -28 -16 -28 16 6 -32 -24 -22 32 -4z"/></g>`);
  // short e
  add('pen', () => `<g ${A('artKick', 1.8, '20% 80%')}><path ${O} fill="${C.purple}" d="M30 98l60 -76 10 8 -60 76z"/><path ${O} fill="#F2C9A0" d="M30 98l10 8 -14 6z"/><path ${o} fill="#fff" d="M84 30l6 4 -4 6z"/></g><path ${K(C.purple, 3)} fill="none" d="M20 108q14 -6 26 0t26 0"/>`);
  add('tent', () => `<path ${O} fill="${C.red}" d="M10 102l50 -78 50 78z"/><path ${O} fill="#8B1E22" d="M60 24l-14 78h28z"/><path ${o} fill="none" d="M60 24v-10"/><path ${o} fill="${C.yellow}" d="M60 14l14 4 -14 4z"/><path ${K('#9AA5B8', 3)} d="M4 104h112"/>`);
  // the shoemaker
  add('shoemaker', () => `${kid(46, 112, 1.25, { top: '#8A5A3B', old: true, arms: 'out' })}<path ${o} fill="#5A3416" d="M32 74h28v30H32z" opacity=".35"/><g ${A('artBounce', 1.4)}><path ${O} fill="${C.red}" d="M78 96v-20h12v10q14 0 18 10z"/></g>`);
  add('elf', () => `${kid(60, 114, 1.3, { top: C.green, arms: 'up', hat: `<path ${O} fill="${C.red}" d="M-14 -72l14 -30 14 30z"/><circle ${o} fill="#fff" cx="0" cy="-102" r="3"/>` })}<path ${o} fill="#F2C9A0" d="M45 31l-8 -6 4 10zM75 31l8 -6 -4 10z"/>`);

  // Unit 5: the farm
  add('tractor', () => `<g ${A('artDrive', 2.4)}><path ${O} fill="${C.red}" d="M20 52h40l6 -22h26v40H20z"/><rect ${o} fill="${C.sky}" x="70" y="36" width="16" height="16"/><path ${K('#222', 4)} d="M34 52v-16"/><circle ${O} fill="#333" cx="78" cy="80" r="20"/><circle fill="#ccc" cx="78" cy="80" r="7"/><circle ${O} fill="#333" cx="32" cy="88" r="12"/><circle fill="#ccc" cx="32" cy="88" r="4"/></g>`);
  add('farmer', () => kid(60, 114, 1.35, { top: C.blue, arms: 'wave', hat: `<path ${O} fill="${C.yellow}" d="M-22 -70h44q-6 -4 -10 -4v-10q-12 -6 -24 0v10q-4 0 -10 4z"/>` }) + `<path ${o} fill="#3E7BD6" d="M50 66h20v20H50z" opacity=".6"/>`);
  add('feed', () => `${kid(38, 112, 1.15, { top: C.green, long: true, hair: '#6B3A1E', arms: 'point' })}<g ${A('artHop', 1.2)}><path ${O} fill="#fff" d="M74 96q0 -16 16 -16q14 0 14 14q0 10 -14 10z"/><circle ${O} fill="#fff" cx="102" cy="78" r="8"/><path ${o} fill="${C.orange}" d="M110 78l6 2 -6 3z"/><path ${o} fill="${C.red}" d="M100 70l2 -5 3 5z"/></g><circle fill="${C.yellow}" cx="64" cy="104" r="2"/><circle fill="${C.yellow}" cx="70" cy="108" r="2"/><circle fill="${C.yellow}" cx="76" cy="106" r="2"/>`);
  add('pick', () => `<rect ${O} fill="${C.brown}" x="54" y="70" width="12" height="42"/><circle ${O} fill="#5DBB63" cx="60" cy="48" r="34"/><circle ${o} fill="${C.red}" cx="44" cy="40" r="6"/><circle ${o} fill="${C.red}" cx="70" cy="58" r="6"/><g ${A('artBounce', 1.2)}><circle ${o} fill="${C.red}" cx="78" cy="30" r="6"/><path ${K('#F2C9A0', 8)} d="M98 18l-14 10"/></g><path ${O} fill="${C.wood}" d="M14 92h28l-4 20H18z"/>`);
  add('plant', () => `<path ${O} fill="${C.orange}" d="M38 76h44l-6 34H44z"/><g ${A('artGrow', 2.4, '50% 100%')}><path ${K('#3E8E41', 5)} d="M60 76V34"/><path ${O} fill="#5DBB63" d="M60 56q-24 -2 -26 -20q20 -2 26 20zM60 46q22 -4 26 -22q-22 0 -26 22z"/></g>`);
  add('seed', () => `<path ${O} fill="#8A5A3B" d="M0 96h120v24H0z"/><g ${A('artBounce', 1.6)}><ellipse ${O} fill="#E8C27A" cx="60" cy="56" rx="22" ry="30" transform="rotate(20 60 56)"/><path ${o} fill="none" d="M52 40q10 16 4 34"/></g><circle fill="#C29A5E" cx="30" cy="106" r="3"/><circle fill="#C29A5E" cx="90" cy="110" r="3"/>`);
  add('bean', () => `<path ${O} fill="#5DBB63" d="M18 90q-6 -40 30 -56q34 -14 58 6q-8 -4 -26 6q-24 14 -30 40q-6 14 -32 4z"/>${[42, 56, 70].map((x, i) => `<ellipse ${o} fill="#8FD694" cx="${x}" cy="${68 - i * 10}" rx="7" ry="9"/>`).join('')}<path ${K('#3E8E41', 4)} fill="none" d="M100 38q8 -10 4 -20"/>`);
  add('potato', () => `<ellipse fill="#000" opacity=".08" cx="60" cy="100" rx="40" ry="6"/><path ${O} fill="#C9A06A" d="M18 66q0 -30 40 -34q46 -2 46 28q0 34 -44 36q-42 2 -42 -30z"/><circle fill="#8A6A3E" cx="44" cy="54" r="3"/><circle fill="#8A6A3E" cx="76" cy="62" r="3"/><circle fill="#8A6A3E" cx="58" cy="80" r="3"/><circle fill="#8A6A3E" cx="86" cy="48" r="2.5"/>`);
  add('onion', () => `<path ${O} fill="#B65B9E" d="M60 26q-36 22 -32 54q4 26 32 26t32 -26q4 -32 -32 -54z"/><path ${o} fill="none" d="M60 30q-18 26 -14 70M60 30q18 26 14 70M60 30v74"/><path ${K('#5DBB63', 5)} d="M60 28q-4 -14 -12 -18M60 28q4 -14 12 -18"/>`);
  add('pepper', () => `<path ${O} fill="${C.red}" d="M34 46q-8 34 10 56q14 12 22 0q8 12 22 0q16 -22 6 -56q-14 -10 -30 -2q-16 -8 -30 2z"/><path ${o} fill="none" d="M60 48v54"/><path ${O} fill="#3E8E41" d="M54 44q0 -14 10 -22l6 4q-8 6 -8 18z"/><path fill="#fff" opacity=".5" d="M42 56q-2 16 4 30l4 -2q-4 -14 -2 -28z"/>`);
  add('ship', () => `<path ${K('#3E7BD6', 4)} fill="none" d="M4 100q14 -8 28 0t28 0 28 0 28 0"/><g ${A('artFloat', 2.4)}><path ${O} fill="${C.red}" d="M14 74h92l-14 22H28z"/><rect ${O} fill="#fff" x="34" y="50" width="52" height="24"/><rect ${o} fill="${C.sky}" x="40" y="56" width="10" height="10"/><rect ${o} fill="${C.sky}" x="56" y="56" width="10" height="10"/><rect ${o} fill="${C.sky}" x="72" y="56" width="10" height="10"/><rect ${O} fill="${C.yellow}" x="52" y="32" width="14" height="18"/></g>`);
  add('wheat', () => [36, 60, 84].map((x, k) => `<g ${A('artKick', 2 + k * .3, '50% 100%')}><path ${K('#B8860B', 4)} d="M${x} 112V46"/>${[0, 1, 2, 3].map(i => `<ellipse ${o} fill="#E8C27A" cx="${x - 7}" cy="${50 + i * 12}" rx="6" ry="4" transform="rotate(-30 ${x - 7} ${50 + i * 12})"/><ellipse ${o} fill="#E8C27A" cx="${x + 7}" cy="${50 + i * 12}" rx="6" ry="4" transform="rotate(30 ${x + 7} ${50 + i * 12})"/>`).join('')}<ellipse ${o} fill="#E8C27A" cx="${x}" cy="40" rx="4" ry="7"/></g>`).join(''));
})();
