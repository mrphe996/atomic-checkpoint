/* CamDay drawings, set 2: pictures that replace ready-made emoji in the lesson videos (Visual Library batch 1) and CamDay's own
   symbols (tick, cross, arrows, question, pause, writing hand). Same house style as art1.js: one dark outline, flat colours,
   a small movement that acts out the meaning. Every drawing is in a 120×120 box and is registered with Art.add.
   CamSym.fix(html, em) turns CamDay symbol glyphs and '@name' tokens inside text into inline drawings; any other emoji is reported
   (CamSym.missing) so a build can refuse instead of letting the device's emoji font fill the gap. */
(function () {
  if (typeof window === 'undefined' || !window.Art) return;
  const K = (c = '#222', w = 3) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`, O = K(), o = K('#222', 2);
  const A = (name, dur, origin = '50% 50%', delay = 0, ease = 'ease-in-out') => `style="animation:${name} ${dur}s ${ease} ${delay}s infinite;transform-origin:${origin}"`;
  const CSS = `@keyframes c2Up{0%,15%{transform:translateY(34px)}50%,65%{transform:translateY(-30px)}100%{transform:translateY(34px)}}
@keyframes c2Slide{0%,20%{transform:translateX(0)}60%,100%{transform:translateX(34px)}}
@keyframes c2Ghost{0%,20%{opacity:0}60%,100%{opacity:.35}}
@keyframes c2Roll{0%,100%{transform:translateX(-8px)}50%{transform:translateX(8px)}}
@keyframes c2Blink{0%,70%,100%{opacity:1}80%{opacity:.2}}
@keyframes c2Rub{0%,100%{transform:translateX(-10px)}50%{transform:translateX(10px)}}
@keyframes c2Draw{0%{stroke-dashoffset:200}70%,100%{stroke-dashoffset:0}}
@keyframes c2Pop{0%,100%{transform:scale(1)}50%{transform:scale(1.12)}}
@keyframes c2Nudge{0%,100%{transform:translateX(0)}50%{transform:translateX(6px)}}`;
  if (typeof document !== 'undefined') { const st = document.createElement('style'); st.textContent = CSS; (document.head || document.documentElement).append(st); }
  const D = {
    /* ---- Maths S7 14.2 / 14.3 ---- */
    // a warehouse delivery robot on its grid, carrying a parcel; it rolls along the grid line
    deliveryrobot: () => `<path ${K('#9CB3D9', 2)} fill="none" d="M8 104h104M8 84h104M30 64v52M60 64v52M90 64v52"/>
      <g ${A('c2Roll', 2.4)}><rect ${O} fill="#C98B2B" x="42" y="18" width="36" height="22" rx="3"/><path ${o} d="M42 29h36M60 18v22"/>
      <rect ${O} fill="#E7ECF5" x="36" y="40" width="48" height="40" rx="10"/><rect ${O} fill="#2F3B57" x="44" y="50" width="32" height="14" rx="6"/>
      <circle fill="#7FC8F8" cx="53" cy="57" r="3.5" ${A('c2Blink', 3)}/><circle fill="#7FC8F8" cx="67" cy="57" r="3.5" ${A('c2Blink', 3)}/>
      <circle ${O} fill="#555" cx="46" cy="84" r="7"/><circle ${O} fill="#555" cx="74" cy="84" r="7"/></g>`,
    // a lift as a vertical number line: floors −2 … 9 beside the shaft, the car moves straight up and down
    lift: () => `<rect ${O} fill="#EEF1F6" x="40" y="8" width="40" height="106" rx="4"/>
      ${[[-2, 104], [0, 84], [3, 56], [6, 34], [9, 14]].map(([f, y]) => `<path ${o} d="M80 ${y}h8"/><text x="96" y="${y + 5}" font-family="Lexend,Arial" font-weight="700" font-size="12" fill="#222">${f < 0 ? '−' + -f : f}</text>`).join('')}
      <g ${A('c2Up', 4)}><rect ${O} fill="#3E7BD6" x="46" y="44" width="28" height="30" rx="3"/><path ${o} d="M60 46v26"/></g>
      <path ${K('#E5484D', 3)} fill="none" d="M24 40l-6-10-6 10M18 30v60M12 80l6 10 6-10"/>`,
    // a chess rook on a board: it may only move along its row and its column
    chessrook: () => `${[...Array(25)].map((_, i) => `<rect x="${10 + (i % 5) * 20}" y="${10 + Math.floor(i / 5) * 20}" width="20" height="20" fill="${(i + Math.floor(i / 5)) % 2 ? '#C98B2B' : '#F6E3C0'}"/>`).join('')}
      <rect ${O} fill="none" x="10" y="10" width="100" height="100"/>
      <g ${A('c2Pop', 2)}><path ${K('#2EAD6B', 4)} fill="none" d="M14 60h92M60 14v92"/></g>
      <path ${O} fill="#2F3B57" d="M50 74h20l-2-6h-16zM53 68l2-14h10l2 14zM51 54v-8h4v3h3v-3h4v3h3v-3h4v8z"/>`,
    // a city built on a grid, seen from above: count blocks across, then up
    citygrid: () => `<rect fill="#D6D9DE" x="8" y="8" width="104" height="104" rx="6"/>
      ${[...Array(9)].map((_, i) => `<rect ${o} fill="${['#F28C28', '#7FC8F8', '#FFD84D', '#9BD36B'][i % 4]}" x="${16 + (i % 3) * 32}" y="${16 + Math.floor(i / 3) * 32}" width="24" height="24" rx="2"/>`).join('')}
      <path ${K('#E5484D', 4)} fill="none" stroke-dasharray="120" d="M12 108h64v-64" style="animation:c2Draw 3s ease-in-out infinite"/><circle fill="#E5484D" cx="12" cy="108" r="5"/>`,
    // a sofa in a room-planning app: it slides on the grid without turning; its old place stays as a faint outline
    sofaplan: () => `<path ${K('#C9D3E6', 1.5)} fill="none" d="${[...Array(6)].map((_, i) => `M${10 + i * 20} 20v84M10 ${24 + i * 16}h100`).join('')}"/>
      <g style="opacity:.35"><rect ${o} fill="none" stroke-dasharray="4 3" x="14" y="44" width="56" height="28" rx="6"/></g>
      <g ${A('c2Slide', 3)}><rect ${O} fill="#B26BD9" x="14" y="44" width="56" height="28" rx="6"/><rect ${o} fill="#D3A6EC" x="20" y="50" width="20" height="16" rx="4"/><rect ${o} fill="#D3A6EC" x="44" y="50" width="20" height="16" rx="4"/></g>`,
    // a video-game screen: the runner's picture is moved across, same shape, same way up
    gamescreen: () => `<rect ${O} fill="#2F3B57" x="8" y="18" width="104" height="72" rx="8"/><rect fill="#7FC8F8" x="14" y="24" width="92" height="60" rx="4"/><rect fill="#9BD36B" x="14" y="70" width="92" height="14"/>
      <g ${A('c2Slide', 2.4)}><circle ${O} fill="#FFD84D" cx="34" cy="46" r="7"/><path ${O} fill="#E5484D" d="M28 54h12v10h-12z"/><path ${o} d="M30 64l-3 6M38 64l3 6"/></g>
      <rect ${O} fill="#555" x="44" y="94" width="32" height="12" rx="6"/>`,
    // floor tiles: one shape slid again and again (translation)
    tilepattern: () => `${[...Array(16)].map((_, i) => { const x = 12 + (i % 4) * 24, y = 12 + Math.floor(i / 4) * 24; return `<path ${o} fill="${i % 2 ? '#7FC8F8' : '#FFD84D'}" d="M${x} ${y}h24v24h-24z"/><path ${o} fill="#F28C28" d="M${x + 4} ${y + 20}l8-14 8 14z"/>`; }).join('')}
      <path ${K('#E5484D', 4)} fill="none" d="M18 112h60M70 106l8 6-8 6" ${A('c2Nudge', 1.6)}/>`,
    /* ---- ESL S2 2.1 My school bag ---- */
    // a rubber (eraser) rubbing out a pencil line
    rubber: () => `<path ${K('#9C9C9C', 3)} fill="none" d="M14 88h60"/><g ${A('c2Rub', 1.2)}><rect ${O} fill="#F49AC1" x="54" y="54" width="44" height="26" rx="5" transform="rotate(-18 76 67)"/><path ${o} fill="#7FC8F8" d="M54 62l14-4 8 22-14 4z" transform="rotate(-18 76 67)"/></g>`,
    // a blue school bag ("My bag is blue")
    bagblue: () => `<g ${A('artBounce', 1.6, '50% 100%')}><path ${O} fill="none" d="M42 40q0-20 18-20t18 20"/><rect ${O} fill="#3E7BD6" x="28" y="38" width="64" height="66" rx="14"/>
      <rect ${O} fill="#7FC8F8" x="38" y="66" width="44" height="26" rx="6"/><path ${o} fill="none" d="M38 74h44"/><circle ${O} fill="#FFD84D" cx="60" cy="54" r="4"/></g>`,
    // a school desk: a table where you work, with a book on it
    desk: () => `<rect ${O} fill="#E0A85A" x="14" y="52" width="92" height="12" rx="3"/><path ${O} fill="none" d="M22 64v42M98 64v42"/><rect ${O} fill="#C98B2B" x="22" y="64" width="34" height="18"/>
      <g ${A('c2Pop', 2.2, '50% 100%')}><path ${O} fill="#E5484D" d="M62 50l14-12 22 6-14 12z"/><path ${o} fill="#fff" d="M64 49l12-10 20 5"/></g>`,
    // a pencil drawing a cat on paper ("I draw a cat with my pencil")
    catdrawing: () => `<rect ${O} fill="#fff" x="10" y="14" width="80" height="92" rx="4"/>
      <path ${K('#222', 3)} fill="none" stroke-dasharray="200" d="M30 84q-4-26 10-34l-4-14 10 8q8-3 16 0l10-8-4 14q14 8 10 34zM44 62h1M62 62h1M50 70q4 4 8 0" style="animation:c2Draw 3s ease-in-out infinite"/>
      <g ${A('c2Nudge', 1.5)}><path ${O} fill="#FFD84D" d="M92 40l16-16 8 8-16 16z"/><path ${O} fill="#F6CFA8" d="M92 40l-6 14 14-6z"/></g>`,
    // a book about dogs: a dog on the cover ("I read a book about dogs")
    dogbook: () => `<path ${O} fill="#3E7BD6" d="M18 16h72a6 6 0 0 1 6 6v84H24a6 6 0 0 1-6-6z"/><path ${O} fill="#fff" d="M24 106h72v6H24z"/>
      <g ${A('artNod', 1.8, '50% 80%')}><circle ${O} fill="#D9A06E" cx="56" cy="58" r="20"/><path ${O} fill="#8A5A3B" d="M36 48q-8 18 4 22zM76 48q8 18-4 22z"/><circle fill="#222" cx="49" cy="56" r="2.5"/><circle fill="#222" cx="63" cy="56" r="2.5"/><ellipse fill="#222" cx="56" cy="64" rx="4" ry="3"/></g>`,
    /* ---- CamDay symbols (replace →, ↔, ✓, ✗, ❓, ⏸, ✍ in every video and screen) ---- */
    symtick: () => `<circle fill="#2EAD6B" cx="60" cy="60" r="50"/><path ${K('#fff', 14)} fill="none" d="M34 62l18 18 36-40"/>`,
    symcross: () => `<circle fill="#E5484D" cx="60" cy="60" r="50"/><path ${K('#fff', 14)} fill="none" d="M40 40l40 40M80 40l-40 40"/>`,
    symarrow: () => `<path ${K('currentColor', 12)} fill="none" d="M14 60h84M72 34l28 26-28 26"/>`,
    symboth: () => `<path ${K('currentColor', 12)} fill="none" d="M18 60h84M44 34l-28 26 28 26M76 34l28 26-28 26"/>`,
    symask: () => `<circle fill="#3E7BD6" cx="60" cy="60" r="50"/><path ${K('#fff', 13)} fill="none" d="M42 46q0-20 18-20t18 18q0 12-18 18v8"/><circle fill="#fff" cx="60" cy="90" r="8"/>`,
    sympause: () => `<circle fill="#2F3B57" cx="60" cy="60" r="50"/><rect fill="#fff" x="42" y="36" width="12" height="48" rx="4"/><rect fill="#fff" x="66" y="36" width="12" height="48" rx="4"/>`,
    symstar: () => `<path ${K('#C98B2B', 5)} fill="#FFD84D" d="M60 10l14 30 32 4-24 22 7 32-29-16-29 16 7-32-24-22 32-4z" ${A('c2Pop', 1.8)}/><circle fill="#fff" cx="50" cy="48" r="5"/>`,
    // the video's pointing hand (it travels to whatever the narration talks about)
    sympoint: () => `<path ${K('#222', 4)} fill="#F6CFA8" d="M52 112q-16-2-18-22l-6-26q-2-8 6-9t10 7l4 14V20q0-9 8-9t8 9v40l2-4q2-8 9-7t8 8l2-3q3-7 10-5t6 10l1-2q4-6 10-3t4 12l-4 30q-3 18-22 18z"/><path ${K('#222', 3)} fill="none" d="M70 62v14M84 64v12"/>`,
    symwrite: () => `<path ${K('#3E7BD6', 5)} fill="none" stroke-dasharray="90" d="M12 100q10-10 20 0t20 0" style="animation:c2Draw 2s ease-in-out infinite"/>
      <path ${O} fill="#F6CFA8" d="M58 104q-10-18 4-30l18-18q8-6 14 0t0 14l-12 12 10 4q6 4 0 10l-16 10q-10 6-18-2z"/>
      <path ${O} fill="#FFD84D" d="M56 84l40-40 8 8-40 40z"/><path ${O} fill="#F6CFA8" d="M56 84l-6 14 14-6z"/>`,
  };
  Object.entries(D).forEach(([n, f]) => Art.add(n, f));
  // which CamDay symbol stands for which glyph, everywhere (text glyphs a font would otherwise draw)
  const SYM = { '→': 'symarrow', '➡': 'symarrow', '↔': 'symboth', '✓': 'symtick', '✔': 'symtick', '✅': 'symtick', '☑': 'symtick', '✗': 'symcross', '✘': 'symcross', '❌': 'symcross', '❓': 'symask', '⏸': 'sympause', '✍': 'symwrite', '⭐': 'symstar', '🌟': 'symstar', '👆': 'sympoint' };
  const EMO = /(?:[\u{1F1E6}-\u{1F1FF}]{2}|[\u{1F000}-\u{1FAFF}☀-➿⬅-⭕⌚⌛⏩-⏺←-⇿](?:️)?(?:‍[\u{1F000}-\u{1FAFF}☀-➿](?:️)?)*)/gu;
  const inl = (name, em) => Art.svg(name, 96, name).replace('width="96" height="96"', `width="${em}em" height="${em}em" style="vertical-align:-.18em;position:static;display:inline-block"`);
  const missing = new Set();
  function fix(html, em = 1) {
    if (typeof html !== 'string') return html;
    // '@name' tokens outside tags (CamDay drawings chosen for this exact place) and glyphs; tags and attributes are left alone
    return html.split(/(<[^>]*>)/).map(part => part[0] === '<' ? part : part
      .replace(/@([a-z][a-z0-9]*)/g, (m, n) => Art.has(n) ? inl(n, em * 1.45) : m)   // a drawing fills less of its box than an emoji glyph: 1.45 looks the same size
      .replace(EMO, g => { const s = SYM[g.replace(/️/g, '')]; if (s) return inl(s, em * (s === 'sympoint' ? 1.4 : 0.9)); missing.add(g); return g; })).join('');
  }
  window.CamSym = { fix, SYM, missing: () => [...missing] };
})();
