/* CamDay drawings for ESL Stage 1 practice: the same boy (Ben) doing different actions, a pointing hand and an open chest.
   Same house style as art-terms1.js (CamTermKit). Actions move with SMIL so the practice can play them once and replay
   (svg.setCurrentTime / pauseAnimations). Scenes are not drawn here: the practice composes them from object ids. */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { K, O, o, C, kid, book, paper } = window.CamTermKit;
  const BEN = { top: C.blue, hair: '#3B2A1E' };
  const go = (type, values, dur) => `<animateTransform attributeName="transform" type="${type}" values="${values}" dur="${dur}s" repeatCount="indefinite"/>`;
  const table = `<rect ${O} fill="${C.wood}" x="14" y="84" width="92" height="10" rx="3"/><path ${K('#222', 5)} d="M24 94v20M96 94v20"/>`;
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, () => `<g class="tk">${f()}</g>`); };

  add('benwave', () => {
    const arm = 'd="M-11 -46l-6 20M11 -46l10 -18"/>';
    return `<ellipse cx="60" cy="112" rx="26" ry="4" fill="#E7E1D2"/>` + kid(60, 110, 1.2, { ...BEN, arms: 'wave' }).replace(arm,
      `d="M-11 -46l-6 20"/><g>${go('rotate', '-12 11 -46;22 11 -46;-12 11 -46', .8)}<path ${K('#222', 4)} fill="none" d="M11 -46l10 -18"/><circle ${o} fill="${C.skin}" cx="21" cy="-65" r="4"/></g>`);
  });
  add('benjump', () => `<ellipse cx="60" cy="114" rx="22" ry="4" fill="#E7E1D2"/><g>${go('translate', '0 0;0 -16;0 0', .7)}${kid(60, 108, 1.15, { ...BEN, arms: 'up', legs: 'jump' })}</g>`);
  add('bendraw', () => kid(60, 112, 1.15, { ...BEN, arms: 'front' }) + table + paper(36, 66, 48, 20, 0)
    + `<path ${K(C.red, 3)} fill="none" d="M44 78l6 -6 6 6 6 -6 6 6"/><g>${go('translate', '0 0;10 -4;20 0;10 -4;0 0', 1)}<g transform="rotate(35 52 70)"><rect ${o} fill="${C.red}" x="48" y="56" width="8" height="20" rx="2"/><path ${o} fill="${C.red}" d="M48 76l4 7 4 -7z"/></g></g>`);
  add('benread', () => kid(60, 112, 1.15, { ...BEN, arms: 'front' }) + table
    + `<g>${go('rotate', '-4 60 80;4 60 80;-4 60 80', 1.4)}${book(38, 60, 44, 26, C.red)}</g>`);
  add('pointhand', () => `<path ${O} fill="${C.skin}" d="M54 70V22a6 6 0 0 1 12 0v40l4 -2a6 6 0 0 1 10 2l2 2a6 6 0 0 1 10 4v20q0 22 -24 22h-8q-16 0 -24 -16l-8 -16a6 6 0 0 1 10 -6z"/><path ${o} fill="none" d="M70 60v14M82 64v12"/>`);
  add('chestopen', () => `<path ${O} fill="${C.brown}" d="M22 60l10 -34h56l10 34z"/><path ${O} fill="#FFD84D" d="M28 62q32 -26 64 0z"/>`
    + `<circle ${o} fill="#FFE066" cx="46" cy="56" r="7"/><circle ${o} fill="#FFE066" cx="62" cy="50" r="7"/><circle ${o} fill="#FFE066" cx="76" cy="57" r="7"/>`
    + `<rect ${O} fill="${C.brown}" x="18" y="60" width="84" height="44" rx="4"/><path ${K('#FFC83D', 5)} d="M18 74h84"/><rect ${o} fill="#FFC83D" x="54" y="68" width="12" height="14" rx="2"/>`
    + `<path ${o} fill="#fff" d="M30 22l2 6 6 2 -6 2 -2 6 -2 -6 -6 -2 6 -2z"><animate attributeName="opacity" values="1;.2;1" dur="1.2s" repeatCount="indefinite"/></path><path ${o} fill="#fff" d="M92 18l2 5 5 2 -5 2 -2 5 -2 -5 -5 -2 5 -2z"/>`);
})();
/* letter blocks for "new words" in the Stage 1 video summary */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { O, C, T } = window.CamTermKit;
  const blk = (x, y, c, l, r = 0) => `<g transform="rotate(${r} ${x + 17} ${y + 17})"><rect ${O} fill="${c}" x="${x}" y="${y}" width="34" height="34" rx="5"/>${T(x + 17, y + 26, l, 24, '#fff')}</g>`;
  if (!Art.has('abcblocks')) Art.add('abcblocks', () => `<g class="tk">${blk(12, 70, C.red, 'A', -6)}${blk(43, 70, C.blue, 'B')}${blk(74, 70, C.green, 'C', 6)}${blk(28, 37, C.orange, 'D', 4)}${blk(59, 37, C.purple, 'E', -4)}</g>`);
})();
/* a speech bubble and a green tick for the Stage 1 videos (no emoji or text symbols) */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { O, K, C, bubble, tick } = window.CamTermKit;
  if (!Art.has('talkbubble')) Art.add('talkbubble', () => `<g class="tk">${bubble(14, 22, 92, 62, `<circle cx="40" cy="53" r="6" fill="${C.blue}"/><circle cx="60" cy="53" r="6" fill="${C.blue}"/><circle cx="80" cy="53" r="6" fill="${C.blue}"/>`)}</g>`);
  if (!Art.has('greentick')) Art.add('greentick', () => `<g class="tk"><circle ${O} fill="#DDF5E8" cx="60" cy="60" r="44"/>${tick(56, 62, 22, C.green)}</g>`);
})();
/* a toy duck that sits on things (no water), for in / on / under */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.CamTermKit) return;
  const { O, o, C } = window.CamTermKit;
  if (!Art.has('toyduck')) Art.add('toyduck', () => `<g class="tk"><path ${O} fill="${C.yellow}" d="M18 82q0 -28 34 -28h20q6 -22 26 -18q14 4 12 18q-2 10 -12 12q14 6 14 22q0 20 -34 22h-30q-30 0 -30 -28z"/>`
    + `<path ${o} fill="${C.orange}" d="M110 50l12 2 -10 6z"/><circle cx="100" cy="46" r="3.4" fill="#222"/><path ${o} fill="none" d="M40 84q14 12 34 0"/></g>`);
})();
