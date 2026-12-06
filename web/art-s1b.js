/* CamDay drawings for ESL Stage 1, Starter and Unit 1 of the book-aligned course (Welcome to school): body parts, classroom
   things, more colours, school actions, ways to school, nature and feelings. Same house style as art-terms1.js (CamTermKit). */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, A, C, kid, book, tree, sun, clock, star } = window.CamTermKit;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };
  const ring = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#FFE066" fill-opacity=".5" stroke="#E5484D" stroke-width="5"><animate attributeName="r" values="${r};${r + 3};${r}" dur="1.2s" repeatCount="indefinite"/></circle>`;
  const BOY = { top: C.green, hair: '#3B2A1E' };

  // body parts: the same child, the part glows
  add('head', () => kid(60, 116, 1.35, BOY) + ring(60, 30, 22).replace('fill-opacity=".5"', 'fill-opacity="0"'));
  add('shoulders', () => kid(60, 116, 1.35, BOY) + ring(44, 52, 10) + ring(76, 52, 10));
  add('knees', () => kid(60, 116, 1.35, BOY) + ring(51, 101, 9) + ring(69, 101, 9));
  add('toes', () => kid(60, 112, 1.3, BOY) + `<ellipse ${O} fill="${C.skin}" cx="48" cy="114" rx="11" ry="5"/><ellipse ${O} fill="${C.skin}" cx="72" cy="114" rx="11" ry="5"/>` + ring(48, 113, 12) + ring(72, 113, 12));

  // more colours: the balloon of art1.js
  const bal = c => `<path ${o} fill="none" d="M60 74q-6 14 2 22t-4 18"/><g ${A('artFloat', 2)}><path ${O} fill="${c}" d="M60 8c20 0 30 16 30 32 0 20-16 34-30 34S30 60 30 40C30 24 40 8 60 8z"/><path ${O} fill="${c}" d="M56 74h8l-4 6z"/>
    <path fill="#fff" opacity=".6" d="M42 30c2-8 8-12 14-12-6 4-10 8-12 14z"/></g><g ${A('artGrowBig', 2)}><path ${O} fill="${c}" d="M78 96c4-8 14-8 18-2 6-2 12 4 8 10 4 6-4 12-10 8-6 6-16 2-14-6-6-2-6-10-2-10z"/></g>`;
  add('black', () => bal('#2B2B2B')); add('white', () => bal('#FFFFFF')); add('purple', () => bal(C.purple)); add('brown', () => bal(C.brown));

  // classroom
  add('computer', () => `<rect ${O} fill="#3A4252" x="22" y="22" width="76" height="52" rx="5"/><rect fill="#BFE3FF" x="29" y="29" width="62" height="38" rx="2"><animate attributeName="fill" values="#BFE3FF;#DDF2FF;#BFE3FF" dur="2s" repeatCount="indefinite"/></rect>`
    + `<path ${O} fill="#9AA5B8" d="M12 80h96l-8 14H20z"/><path ${K('#3A4252', 2)} d="M30 85h60"/><circle cx="60" cy="48" r="7" fill="${C.yellow}"/>`);
  add('whiteboard', () => `<path ${K('#222', 5)} d="M34 86l-8 28M86 86l8 28"/><rect ${O} fill="#9AA5B8" x="10" y="14" width="100" height="72" rx="4"/><rect fill="#fff" x="16" y="20" width="88" height="60" rx="2"/>`
    + `<path ${K(C.blue, 3)} fill="none" stroke-dasharray="70" d="M26 40q10-12 20 0t20 0"><animate attributeName="stroke-dashoffset" values="70;0;0" dur="2.4s" repeatCount="indefinite"/></path><path ${K(C.red, 3)} d="M28 62h40"/><rect ${o} fill="${C.green}" x="78" y="76" width="18" height="6" rx="2"/>`);
  add('clock', () => `<circle ${O} fill="${C.orange}" cx="60" cy="62" r="46"/>` + clock(60, 62, 38, 3, 0) + `<g><animateTransform attributeName="transform" type="rotate" values="0 60 62;360 60 62" dur="6s" repeatCount="indefinite"/><path ${K(C.red, 2)} d="M60 62v-30"/></g>`);

  // school actions (the same girl)
  const GIRL = { top: C.pink, hair: '#5A3A22', long: true };
  add('write', () => kid(34, 116, 1.15, { ...GIRL, arms: 'out' }) + `<rect ${O} fill="${C.paper}" x="58" y="66" width="48" height="34" rx="3"/><path ${K(C.blue, 3)} fill="none" stroke-dasharray="40" d="M64 78q4-6 8 0t8 0 8 0"><animate attributeName="stroke-dashoffset" values="40;0;0" dur="2s" repeatCount="indefinite"/></path>`
    + `<g><animateTransform attributeName="transform" type="translate" values="0 0;16 0;0 0" dur="2s" repeatCount="indefinite"/><path ${o} fill="${C.yellow}" d="M64 60l6 -4 8 18 -6 4z"/></g>`);
  add('sing', () => kid(52, 116, 1.3, { ...GIRL, face: 'shout', arms: 'out' }) + `<g>${[[88, 30], [100, 52], [80, 14]].map(([x, y], i) => `<g><animateTransform attributeName="transform" type="translate" values="0 6;0 -6;0 6" dur="${1.2 + i * .3}s" repeatCount="indefinite"/><path ${o} fill="${C.purple}" d="M${x} ${y}v-14l10 -3v14"/><circle ${o} fill="${C.purple}" cx="${x - 3}" cy="${y}" r="4"/><circle ${o} fill="${C.purple}" cx="${x + 7}" cy="${y - 3}" r="4"/></g>`).join('')}</g>`);
  add('maths', () => `<rect ${O} fill="#2F6B4F" x="8" y="12" width="104" height="64" rx="4"/><text x="60" y="56" font-family="Lexend, Arial, sans-serif" font-weight="800" font-size="28" fill="#fff" text-anchor="middle">2+3=5</text>` + kid(96, 118, .8, { ...BOY, arms: 'point' }));

  // ways to school
  add('bus', () => `<g><animateTransform attributeName="transform" type="translate" values="-3 0;3 0;-3 0" dur="1.6s" repeatCount="indefinite"/><rect ${O} fill="${C.yellow}" x="8" y="34" width="104" height="54" rx="10"/>`
    + [18, 42, 66].map(x => `<rect ${o} fill="#BFE3FF" x="${x}" y="44" width="18" height="16" rx="2"/>`).join('') + `<rect ${o} fill="#BFE3FF" x="90" y="44" width="16" height="30" rx="2"/><path ${K('#222', 3)} d="M8 70h82"/></g>`
    + `<circle ${O} fill="#3A4252" cx="32" cy="90" r="10"/><circle ${O} fill="#3A4252" cx="88" cy="90" r="10"/><circle fill="#9AA5B8" cx="32" cy="90" r="4"/><circle fill="#9AA5B8" cx="88" cy="90" r="4"/><path ${K('#9AA5B8', 3)} d="M4 104h112"/>`);
  add('boat', () => `<rect y="84" width="120" height="36" fill="#9ED3F5"/><g><animateTransform attributeName="transform" type="rotate" values="-4 60 84;4 60 84;-4 60 84" dur="2.4s" repeatCount="indefinite"/>`
    + `<path ${O} fill="${C.brown}" d="M14 70h92l-14 22H28z"/><path ${K('#222', 3)} d="M60 70V20"/><path ${O} fill="${C.red}" d="M62 22l30 40H62z"/><path ${O} fill="#fff" d="M58 30L34 62h24z"/></g><path ${K('#fff', 3)} fill="none" d="M10 100q8-6 16 0t16 0M70 108q8-6 16 0t16 0"/>`);

  // nature
  add('tree', () => tree(60, 112, 2.2) + `<circle fill="${C.red}" cx="46" cy="40" r="5"/><circle fill="${C.red}" cx="72" cy="30" r="5"/>`);
  add('grass', () => `<rect y="86" width="120" height="34" fill="#7CC36B"/>` + [...Array(12)].map((_, i) => `<path ${K('#2E8B3E', 3)} fill="#5DBB63" d="M${6 + i * 10} 90q2-30 6-40q-2 20 4 40z"><animateTransform attributeName="transform" type="rotate" values="-4 ${9 + i * 10} 90;4 ${9 + i * 10} 90;-4 ${9 + i * 10} 90" dur="${2 + (i % 3) * .4}s" repeatCount="indefinite"/></path>`).join(''));
  add('leaf', () => `<g><animateTransform attributeName="transform" type="rotate" values="-8 60 60;8 60 60;-8 60 60" dur="2.6s" repeatCount="indefinite"/><path ${O} fill="#5DBB63" d="M20 100C20 40 60 14 104 16 104 64 76 102 20 100z"/><path ${K('#2E8B3E', 3)} fill="none" d="M20 100L96 26M44 74l-4-20M58 60l-2-20M70 48l16 2M56 62l18 4"/></g>`);
  add('lizard', () => `<rect x="0" y="0" width="120" height="120" rx="8" fill="#E4A086"/>` + [10, 40, 70, 100].map((y, r) => [...Array(4)].map((_, i) => `<rect x="${(r % 2 ? 0 : 15) + i * 30}" y="${y - 10}" width="26" height="16" rx="2" fill="#D2876C"/>`).join('')).join('')
    + `<g><animateTransform attributeName="transform" type="translate" values="0 6;0 -6;0 6" dur="2.4s" repeatCount="indefinite"/><path ${O} fill="${C.yellow}" d="M60 22q12 2 10 16l-2 30q-2 14 6 24q8 10-2 16q4-10-8-16q-12-10-10-26l2-30q-4-12 4-14z"/>`
    + `<path ${o} fill="none" d="M56 44l-12-6M64 44l12-8M56 70l-14 6M66 70l12 8"/><circle fill="#222" cx="56" cy="30" r="2"/><circle fill="#222" cx="64" cy="30" r="2"/><circle fill="${C.orange}" cx="62" cy="54" r="3"/><circle fill="${C.orange}" cx="58" cy="64" r="3"/></g>`);
  add('sky', () => `<rect x="0" y="0" width="120" height="120" rx="8" fill="#BFE3FF"/>` + sun(30, 30, 14) + `<g><animateTransform attributeName="transform" type="translate" values="0 0;8 0;0 0" dur="4s" repeatCount="indefinite"/>${window.CamTermKit.cloud(80, 46, 1.2)}${window.CamTermKit.cloud(54, 86, .9)}</g>`);

  // feelings: the same girl's face
  const face = (mood, extra = '') => `<clipPath id="s1face"><rect width="120" height="120" rx="10"/></clipPath><g clip-path="url(#s1face)"><rect width="120" height="120" fill="#FFF4E0"/><g transform="translate(60 132) scale(1.55)">${kid(0, 0, 1, { ...GIRL, face: mood })}</g></g>` + extra;
  add('happy', () => face('happy', star(100, 18, 9)));
  add('surprised', () => face('surprised', `<path ${K(C.orange, 3)} d="M14 24l8 8M106 24l-8 8M60 4v10"/>`));
  add('curious', () => face('think', window.CamTermKit.mag(96, 26, 12)));
})();
