/* Camday — animated 2D pictures for the Courses page (hero per subject, one per level, the four steps of a unit).
   Colours come from CSS: .ca-s = subject colour, .ca-t = subject tint, .ca-g = gold, ink strokes = .ca-i. Motion is CSS and stops under prefers-reduced-motion. */
window.CourseArt = (function () {
  const svg = (vb, body, label) => `<svg viewBox="${vb}" role="img" aria-label="${label}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
  const HERO = {
    science: svg('0 0 360 280', `
      <circle class="ca-t" cx="190" cy="145" r="118"/>
      <path class="ca-i ca-w" d="M60 226h250"/>
      <g class="ca-sway" style="transform-origin:78px 226px"><path class="ca-i" d="M78 226 V150" fill="none"/><path class="ca-s ca-i" d="M78 182 C52 176 44 152 52 136 C72 142 82 160 78 182z"/><path class="ca-s ca-i" d="M78 160 C100 150 108 128 100 112 C82 120 74 140 78 160z"/></g>
      <path class="ca-w ca-i" d="M164 46h40v62l52 104a10 10 0 0 1-9 14H121a10 10 0 0 1-9-14l52-104z"/>
      <path class="ca-s" d="M140 162h88l26 50a8 8 0 0 1-7 12H121a8 8 0 0 1-7-12z"/>
      <path class="ca-i" fill="none" d="M164 46h40v62l52 104a10 10 0 0 1-9 14H121a10 10 0 0 1-9-14l52-104z"/>
      <path class="ca-i" d="M158 46h52"/>
      <circle class="ca-w ca-bub" cx="168" cy="200" r="6"/><circle class="ca-w ca-bub d2" cx="190" cy="206" r="4"/><circle class="ca-w ca-bub d3" cx="206" cy="198" r="5"/>
      <g transform="translate(292 78)"><ellipse class="ca-i" fill="none" rx="40" ry="14" transform="rotate(30)"/><ellipse class="ca-i" fill="none" rx="40" ry="14" transform="rotate(-30)"/><ellipse class="ca-i" fill="none" rx="40" ry="14" transform="rotate(90)"/>
        <circle class="ca-g ca-i" r="9"/><g class="ca-spin"><circle class="ca-s ca-i" cx="40" cy="0" r="5" transform="rotate(30)"/></g></g>`, 'A flask of bubbling liquid, a growing plant and an atom'),
    maths: svg('0 0 360 280', `
      <circle class="ca-t" cx="190" cy="145" r="118"/>
      <rect class="ca-w ca-i" x="92" y="46" width="196" height="176" rx="6"/>
      <path class="ca-grid" d="M92 68h196M92 90h196M92 112h196M92 134h196M92 156h196M92 178h196M92 200h196M114 46v176M136 46v176M158 46v176M180 46v176M202 46v176M224 46v176M246 46v176M268 46v176"/>
      <path class="ca-i" d="M108 200h168M120 210V58"/>
      <path class="ca-s-line ca-draw" d="M126 66 Q190 330 262 66"/>
      <circle class="ca-g ca-i ca-dot" cx="194" cy="198" r="6"/>
      <g class="ca-bob"><path class="ca-s ca-i" d="M44 222 L96 222 L44 160z"/><path class="ca-i" fill="none" d="M44 210h12v12"/></g>
      <g class="ca-bob d2"><circle class="ca-g ca-i" cx="312" cy="70" r="24"/><text x="312" y="80" text-anchor="middle" class="ca-txt">π</text></g>
      <g class="ca-bob d3"><text x="304" y="200" class="ca-txt big">x²</text></g>`, 'A graph being drawn on squared paper, a triangle and the number pi'),
    esl: svg('0 0 360 280', `
      <circle class="ca-t" cx="190" cy="145" r="118"/>
      <g class="ca-pop"><path class="ca-w ca-i" d="M70 52h150a14 14 0 0 1 14 14v56a14 14 0 0 1-14 14h-96l-28 24v-24H70a14 14 0 0 1-14-14V66a14 14 0 0 1 14-14z"/><text x="145" y="104" text-anchor="middle" class="ca-txt">Hello!</text></g>
      <g class="ca-pop d2"><path class="ca-s ca-i" d="M176 116h120a14 14 0 0 1 14 14v46a14 14 0 0 1-14 14h-10v22l-26-22h-84a14 14 0 0 1-14-14v-46a14 14 0 0 1 14-14z"/><text x="236" y="161" text-anchor="middle" class="ca-txt inv">Hi there!</text></g>
      <path class="ca-w ca-i" d="M92 232c30-14 64-14 92 0c28-14 62-14 92 0v-30c-30-14-64-14-92 0c-28-14-62-14-92 0z"/><path class="ca-i" d="M184 202v30"/>
      <g class="ca-bob"><rect class="ca-g ca-i" x="30" y="176" width="40" height="40" rx="5"/><text x="50" y="205" text-anchor="middle" class="ca-txt">A</text></g>
      <g class="ca-bob d3"><rect class="ca-w ca-i" x="296" y="214" width="34" height="34" rx="5"/><text x="313" y="238" text-anchor="middle" class="ca-txt">b</text></g>`, 'Two speech bubbles, an open book and letter blocks'),
  };
  const LEVEL = {
    'science-primary': svg('0 0 160 120', `<circle class="ca-g ca-i ca-spin-s" cx="122" cy="30" r="14"/><path class="ca-i" d="M122 6v6M122 48v6M98 30h6M140 30h6"/>
      <path class="ca-s ca-i" d="M46 96h44l-6 20H52z"/><g class="ca-grow" style="transform-origin:68px 96px"><path class="ca-i" fill="none" d="M68 96V56"/><path class="ca-s ca-i" d="M68 70c-16-2-22-14-18-24c12 2 18 12 18 24z"/><path class="ca-s ca-i" d="M68 62c14-4 18-16 14-26c-12 4-16 14-14 26z"/></g>`, 'A plant growing in the sun'),
    'science-lsec': svg('0 0 160 120', `<path class="ca-i" fill="none" d="M44 110h60M74 110V92M58 92h34M88 30l-14 46"/><rect class="ca-w ca-i" x="82" y="14" width="16" height="30" rx="3" transform="rotate(18 90 29)"/>
      <circle class="ca-t ca-i" cx="126" cy="64" r="24"/><g class="ca-pulse" style="transform-origin:126px 64px"><ellipse class="ca-s ca-i" cx="126" cy="64" rx="14" ry="10"/><circle class="ca-g ca-i" cx="129" cy="62" r="4"/></g>`, 'A microscope and a cell'),
    'maths-primary': svg('0 0 160 120', `<g class="ca-drop"><rect class="ca-s ca-i" x="30" y="78" width="28" height="28" rx="4"/></g><g class="ca-drop d2"><rect class="ca-g ca-i" x="62" y="78" width="28" height="28" rx="4"/><rect class="ca-s ca-i" x="62" y="46" width="28" height="28" rx="4"/></g>
      <g class="ca-drop d3"><rect class="ca-w ca-i" x="94" y="78" width="28" height="28" rx="4"/><rect class="ca-g ca-i" x="94" y="46" width="28" height="28" rx="4"/><rect class="ca-s ca-i" x="94" y="14" width="28" height="28" rx="4"/></g><path class="ca-i" d="M20 108h120"/>`, 'Counting blocks in towers of one, two and three'),
    'maths-lsec': svg('0 0 160 120', `<path class="ca-i" d="M20 100h124M34 112V10"/><path class="ca-s-line ca-draw" d="M40 20 Q86 170 136 20"/><circle class="ca-g ca-i ca-dot" cx="88" cy="94" r="5"/><text x="66" y="46" class="ca-txt sm">y = x²</text>`, 'A curve drawn on a graph'),
    'esl-primary': svg('0 0 160 120', `<g class="ca-wob"><rect class="ca-s ca-i" x="22" y="58" width="36" height="36" rx="5"/><text x="40" y="84" text-anchor="middle" class="ca-txt inv">A</text></g>
      <g class="ca-wob d2"><rect class="ca-g ca-i" x="62" y="58" width="36" height="36" rx="5"/><text x="80" y="84" text-anchor="middle" class="ca-txt">B</text></g><g class="ca-wob d3"><rect class="ca-w ca-i" x="102" y="58" width="36" height="36" rx="5"/><text x="120" y="84" text-anchor="middle" class="ca-txt">C</text></g>
      <rect class="ca-w ca-i" x="62" y="18" width="36" height="36" rx="5"/><text x="80" y="44" text-anchor="middle" class="ca-txt">!</text><path class="ca-i" d="M14 96h132"/>`, 'Letter blocks A, B and C'),
    'esl-lsec': svg('0 0 160 120', `<path class="ca-w ca-i" d="M20 104c20-10 40-10 60 0c20-10 40-10 60 0V44c-20-10-40-10-60 0c-20-10-40-10-60 0z"/><path class="ca-i" d="M80 44v60"/>
      <path class="ca-i ca-write" fill="none" d="M30 58h38M30 70h38M30 82h28M92 58h38M92 70h38M92 82h24"/><g class="ca-pop"><path class="ca-s ca-i" d="M98 6h46a8 8 0 0 1 8 8v16a8 8 0 0 1-8 8h-30l-12 10v-10h-4a8 8 0 0 1-8-8V14a8 8 0 0 1 8-8z"/><text x="121" y="27" text-anchor="middle" class="ca-txt inv sm">“…”</text></g>`, 'An open book and a speech bubble'),
  };
  const STEP = {
    learn: svg('0 0 96 72', `<rect class="ca-w ca-i" x="8" y="8" width="80" height="50" rx="5"/><path class="ca-s ca-i ca-pulse" style="transform-origin:48px 33px" d="M41 22l18 11-18 11z"/><path class="ca-i" d="M16 64h64"/><path class="ca-s-line ca-fill" d="M16 64h64"/><circle class="ca-g ca-i" cx="56" cy="64" r="4"/>`, 'A lesson video'),
    practice: svg('0 0 96 72', `<rect class="ca-w ca-i" x="14" y="6" width="68" height="60" rx="5"/><rect class="ca-t ca-i" x="24" y="18" width="14" height="14" rx="3"/><path class="ca-s-line ca-tick" d="M27 25l4 4 8-9"/><path class="ca-i" d="M46 25h26M24 46h48"/>`, 'A practice question being ticked'),
    worksheet: svg('0 0 96 72', `<path class="ca-w ca-i" d="M22 4h40l14 14v50H22z"/><path class="ca-i" fill="none" d="M62 4v14h14"/><path class="ca-i ca-write" fill="none" d="M30 28h36M30 38h36M30 48h24"/><g class="ca-pen"><path class="ca-g ca-i" d="M58 58l20-20 6 6-20 20-8 2z"/></g>`, 'A worksheet and a pencil'),
    test: svg('0 0 96 72', `<path class="ca-s ca-i" d="M38 40l-8 28 10-6 8 8 6-26zM58 40l8 28-10-6-8 8-6-26z"/><g class="ca-swing" style="transform-origin:48px 30px"><circle class="ca-g ca-i" cx="48" cy="30" r="22"/><path class="ca-i ca-w" d="M48 18l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/></g>`, 'A medal'),
  };
  return { hero: s => HERO[s] || HERO.science, level: (s, l) => LEVEL[s + '-' + l] || '', step: k => STEP[k] || '' };
})();
