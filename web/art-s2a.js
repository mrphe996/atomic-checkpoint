/* CamDay drawings for ESL Stage 2 (Global English 2 order), same house style as art-terms1.js (CamTermKit).
   Unit 1 (A day at school): author, backpack, phone, jumper, key, sunglasses, notebook, octopus. */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, A, C, kid } = window.CamTermKit;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };
  const shadow = (y = 106, rx = 40) => `<ellipse fill="#000" opacity=".08" cx="60" cy="${y}" rx="${rx}" ry="6"/>`;

  add('author', () => `${kid(46, 112, 1.1, { top: C.purple, long: true, hair: '#6B3A1E', arms: 'front' })}<g ${A('artNod', 2.2)}><rect ${O} fill="#fff" x="64" y="40" width="44" height="56" rx="4"/>${[52, 62, 72, 82].map(y => `<path ${K('#9AA5B8', 2.5)} d="M72 ${y}h28"/>`).join('')}
    <path ${K(C.blue, 5)} d="M56 92l18 -26"/><path ${O} fill="${C.yellow}" d="M72 64l6 -8 4 3 -6 8z"/></g>`);
  add('backpack', () => shadow(110, 36) + `<g ${A('artBounce', 2)}><path ${K('#8A2E2E', 7)} fill="none" d="M44 30q16 -20 32 0"/><rect ${O} fill="${C.red}" x="26" y="28" width="68" height="80" rx="18"/>
    <rect ${O} fill="#F25C64" x="38" y="66" width="44" height="32" rx="8"/><path ${o} fill="none" d="M38 76h44"/><circle fill="${C.yellow}" cx="60" cy="76" r="3.5"/><path ${K('#8A2E2E', 5)} d="M30 46v40M90 46v40"/></g>`);
  add('phone', () => `<g ${A('artNod', 1.8)}><rect ${O} fill="#2F2F38" x="34" y="10" width="52" height="100" rx="10"/><rect fill="${C.sky}" x="40" y="22" width="40" height="70" rx="4"/>
    ${[[44, 28], [62, 28], [44, 46], [62, 46], [44, 64], [62, 64]].map(([x, y], i) => `<rect fill="${[C.red, C.green, C.yellow, C.purple, C.orange, C.blue][i]}" x="${x}" y="${y}" width="14" height="14" rx="3"/>`).join('')}<circle fill="#C8D2E0" cx="60" cy="101" r="4"/></g>`);
  add('jumper', () => `<g ${A('artBounce', 2.2)}><path ${O} fill="${C.yellow}" d="M40 18h40l28 18 -12 24 -12 -8v58H36V52l-12 8 -12 -24z"/><path ${O} fill="#E0A82E" d="M48 18q12 12 24 0"/>
    ${[56, 74, 92].map(y => `<path ${K('#E0A82E', 3)} d="M40 ${y}h40"/>`).join('')}<path ${O} fill="#E0A82E" d="M36 104h48v6H36z"/></g>`);
  add('key', () => `<g ${A('artRock', 2.4, '30% 50%')}><circle ${O} fill="${C.yellow}" cx="34" cy="60" r="22"/><circle ${O} fill="#FFF8EC" cx="34" cy="60" r="9"/><path ${O} fill="${C.yellow}" d="M54 54h52v12H54z"/><path ${O} fill="${C.yellow}" d="M84 66h8v14h-8zM98 66h8v10h-8z"/></g>`);
  add('sunglasses', () => `<g ${A('artNod', 2.2)}><path ${K('#2F2F38', 5)} fill="none" d="M10 46q4 -10 14 -8M110 46q-4 -10 -14 -8M52 56q8 -8 16 0"/><path ${O} fill="#2F2F38" d="M14 48h40q2 30 -20 30t-20 -30zM66 48h40q2 30 -20 30t-20 -30z"/>
    <path fill="#fff" opacity=".35" d="M22 54h10l-6 14h-6zM74 54h10l-6 14h-6z"/></g>`);
  add('notebook', () => `<g ${A('artNod', 2.4)}><rect ${O} fill="${C.green}" x="24" y="12" width="72" height="96" rx="6"/><rect ${O} fill="#fff" x="40" y="30" width="44" height="20" rx="3"/>${[24, 40, 56, 72, 88].map(y => `<circle ${o} fill="#FFF8EC" cx="24" cy="${y + 8}" r="4"/>`).join('')}</g>`);
  add('octopus', () => shadow(110, 40) + `<g ${A('artBounce', 2)}>${[-2, -1, 0, 1, 2].map((k, i) => `<path ${K('#2F2F38', 13)} fill="none" d="M${60 + k * 12} 70q${k * 6} 16 ${k * 14} 34"/><path ${K('#B86BD9', 9)} fill="none" d="M${60 + k * 12} 70q${k * 6} 16 ${k * 14} 34"/>`).join('')}
    <path ${O} fill="#B86BD9" d="M28 62q0 -46 32 -46t32 46q0 12 -32 12t-32 -12z"/><circle fill="#fff" cx="48" cy="50" r="8"/><circle fill="#fff" cx="72" cy="50" r="8"/><circle fill="#222" cx="49" cy="51" r="4"/><circle fill="#222" cx="73" cy="51" r="4"/><path ${o} fill="none" d="M52 64q8 6 16 0"/></g>`);

  /* Unit 2 (Good neighbours) */
  const cap = c => `<path ${o} fill="${c}" d="M-14 -70q0 -14 14 -14t14 14zM-14 -70h22l6 4h-28z"/>`;
  add('nurse', () => kid(46, 112, 1.2, { top: '#fff', long: true, arms: 'front', hat: `<path ${o} fill="#fff" d="M-10 -76h20l-2 -10h-16z"/><path ${K(C.red, 2.5)} d="M0 -84v6M-3 -81h6"/>` }) + `<g ${A('artNod', 2)}><rect ${O} fill="#fff" x="74" y="54" width="34" height="26" rx="5"/><path ${K(C.red, 5)} d="M91 60v14M84 67h14"/></g>`);
  add('police', () => kid(50, 112, 1.25, { top: '#2F4A8A', arms: 'point', face: 'proud', hat: cap('#1F2F5C') + `<circle fill="${C.yellow}" cx="0" cy="-76" r="3"/>` }) + `<g ${A('artNod', 2)}><path ${O} fill="${C.yellow}" d="M88 40l10 4v12q0 10 -10 14q-10 -4 -10 -14v-12z"/></g>`);
  add('busdriver', () => `<rect ${O} fill="${C.yellow}" x="8" y="22" width="104" height="80" rx="10"/><rect fill="${C.sky}" x="16" y="30" width="88" height="38" rx="4"/>` + kid(46, 94, 0.9, { top: C.blue, hat: cap('#2F4A8A') }) + `<g ${A('artRock', 2.4, '78px 62px')}><circle ${K('#2F2F38', 6)} fill="none" cx="78" cy="62" r="14"/><path ${K('#2F2F38', 4)} d="M64 62h28M78 62v14"/></g><circle ${O} fill="#2F2F38" cx="30" cy="104" r="9"/><circle ${O} fill="#2F2F38" cx="90" cy="104" r="9"/>`);
  add('reporter', () => kid(44, 112, 1.2, { top: C.red, long: true, hair: '#6B3A1E', arms: 'point' }) + `<g ${A('artNod', 1.8)}><path ${K('#2F2F38', 6)} d="M70 74l14 -14"/><circle ${O} fill="#2F2F38" cx="88" cy="56" r="9"/></g><rect ${O} fill="#fff" x="80" y="88" width="32" height="20" rx="3"/><path ${K(C.blue, 3)} d="M86 95h20M86 101h14"/>`);
  add('windowcleaner', () => `<rect ${O} fill="#C9D3E3" x="58" y="10" width="56" height="96"/>${[[64, 18], [88, 18], [64, 50], [88, 50]].map(([x, y]) => `<rect ${o} fill="${C.sky}" x="${x}" y="${y}" width="20" height="26"/>`).join('')}` + kid(34, 112, 1.15, { top: C.green, arms: 'point', hat: cap(C.green) }) + `<g ${A('artRock', 1.6, '60px 60px')}><path ${K('#8A5A3B', 4)} d="M48 74l18 -20"/><rect ${O} fill="${C.yellow}" x="60" y="44" width="16" height="8" rx="2"/></g>`);
  add('fireengine', () => shadow(108, 50) + `<g ${A('artBounce', 2)}><rect ${O} fill="${C.red}" x="8" y="48" width="104" height="48" rx="6"/><rect ${O} fill="${C.red}" x="78" y="30" width="34" height="30" rx="5"/><rect fill="${C.sky}" x="84" y="36" width="22" height="16" rx="3"/>
    <path ${K('#C8D2E0', 4)} d="M14 44l58 -16M20 42l4 -14M36 38l4 -14M52 34l4 -14"/><rect ${o} fill="${C.yellow}" x="16" y="62" width="54" height="8"/><circle ${O} fill="#2F2F38" cx="30" cy="98" r="11"/><circle ${O} fill="#2F2F38" cx="90" cy="98" r="11"/><rect fill="${C.blue}" x="92" y="24" width="10" height="6" rx="2"/></g>`);
  add('globe', () => `<g ${A('artRock', 3)}><circle ${O} fill="${C.sky}" cx="60" cy="56" r="40"/><path ${o} fill="#5DBB63" d="M34 36q14 -6 20 6q-4 10 4 16q-6 12 -16 8q-4 -10 -10 -14q-2 -10 2 -16zM66 28q14 2 22 14q-8 4 -14 0q-8 4 -8 -14zM70 62q12 -4 18 6q-2 14 -12 20q-4 -12 -6 -26z"/></g><path ${K('#8A5A3B', 6)} fill="none" d="M24 56a36 36 0 0 0 72 0"/><path ${K('#8A5A3B', 6)} d="M60 96v12M44 110h32"/>`);
  const box = (x, y) => `<rect ${O} fill="#E7B57A" x="${x}" y="${y}" width="40" height="36" rx="3"/><path ${o} fill="none" d="M${x} ${y + 10}h40"/>`;
  const ball = (x, y) => `<circle ${O} fill="${C.red}" cx="${x}" cy="${y}" r="12"/><path ${K('#fff', 3)} fill="none" d="M${x - 8} ${y - 4}q8 6 16 0"/>`;
  add('behind', () => shadow(104, 46) + `<g ${A('artNod', 2.4)}>${ball(70, 62)}</g>` + box(36, 66));
  add('infront', () => shadow(104, 46) + box(46, 50) + `<g ${A('artBounce', 2)}>${ball(48, 92)}</g>`);
  add('between', () => shadow(104, 54) + box(6, 66) + box(74, 66) + `<g ${A('artBounce', 2)}>${ball(60, 90)}</g>`);

  /* Unit 3 (Ready, steady, go!) */
  add('wave', () => shadow() + `<g ${A('artNod', 1.4)}>${kid(60, 110, 1.3, { arms: 'wave', top: C.orange })}</g>` + `<path ${K('#5b6475', 3)} fill="none" d="M88 28q6 4 6 12M96 22q8 6 8 18"/>`);
  add('hop', () => shadow(110, 22) + `<g ${A('artBounce', 1)}>${kid(60, 96, 1.25, { arms: 'out', legs: 'jump', top: C.green, face: 'proud' })}</g>`);
  add('clap', () => shadow() + kid(60, 110, 1.3, { arms: 'up', top: C.purple }) + `<g ${A('artNod', 0.8)}><path ${K('#F28C28', 3)} d="M42 14l-6 -6M60 8v-6M78 14l6 -6"/></g>`);
  add('sad', () => shadow() + kid(60, 110, 1.35, { face: 'sad', top: C.blue }) + `<path ${o} fill="#7FC4F0" d="M50 34q-4 8 0 10q4 -2 0 -10z"/>`);
  add('penguin', () => shadow(108, 30) + `<g ${A('artRock', 2)}><ellipse ${O} fill="#2F2F38" cx="60" cy="66" rx="30" ry="40"/><ellipse fill="#fff" cx="60" cy="74" rx="20" ry="30"/><circle fill="#222" cx="52" cy="42" r="3"/><circle fill="#222" cx="68" cy="42" r="3"/>
    <path ${O} fill="${C.orange}" d="M54 50h12l-6 8z"/><path ${O} fill="${C.orange}" d="M44 104h14v6H40zM62 104h14l4 6H62z"/><path ${O} fill="#2F2F38" d="M30 60q-14 16 -6 30zM90 60q14 16 6 30z"/></g>`);
  add('bear', () => shadow(110, 40) + `<g ${A('artNod', 2.6)}><circle ${O} fill="#8A5A3B" cx="36" cy="26" r="12"/><circle ${O} fill="#8A5A3B" cx="84" cy="26" r="12"/><ellipse ${O} fill="#8A5A3B" cx="60" cy="84" rx="34" ry="26"/><circle ${O} fill="#8A5A3B" cx="60" cy="46" r="28"/>
    <ellipse ${o} fill="#D9A876" cx="60" cy="56" rx="13" ry="10"/><circle fill="#222" cx="60" cy="51" r="4"/><circle fill="#222" cx="49" cy="40" r="3"/><circle fill="#222" cx="71" cy="40" r="3"/><path ${o} fill="none" d="M55 60q5 4 10 0"/></g>`);
})();
