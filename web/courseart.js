/* Camday — animated 2D pictures for the Courses page (the four steps of a unit).
   Colours come from CSS: .ca-s = subject colour, .ca-t = subject tint, .ca-g = gold, ink strokes = .ca-i. Motion is CSS and stops under prefers-reduced-motion. */
window.CourseArt = (function () {
  const svg = (vb, body, label) => `<svg viewBox="${vb}" role="img" aria-label="${label}" xmlns="http://www.w3.org/2000/svg">${body}</svg>`;
  const STEP = {
    learn: svg('0 0 96 72', `<rect class="ca-w ca-i" x="8" y="8" width="80" height="50" rx="5"/><path class="ca-s ca-i ca-pulse" style="transform-origin:48px 33px" d="M41 22l18 11-18 11z"/><path class="ca-i" d="M16 64h64"/><path class="ca-s-line ca-fill" d="M16 64h64"/><circle class="ca-g ca-i" cx="56" cy="64" r="4"/>`, 'A lesson video'),
    practice: svg('0 0 96 72', `<rect class="ca-w ca-i" x="14" y="6" width="68" height="60" rx="5"/><rect class="ca-t ca-i" x="24" y="18" width="14" height="14" rx="3"/><path class="ca-s-line ca-tick" d="M27 25l4 4 8-9"/><path class="ca-i" d="M46 25h26M24 46h48"/>`, 'A practice question being ticked'),
    worksheet: svg('0 0 96 72', `<path class="ca-w ca-i" d="M22 4h40l14 14v50H22z"/><path class="ca-i" fill="none" d="M62 4v14h14"/><path class="ca-i ca-write" fill="none" d="M30 28h36M30 38h36M30 48h24"/><g class="ca-pen"><path class="ca-g ca-i" d="M58 58l20-20 6 6-20 20-8 2z"/></g>`, 'A worksheet and a pencil'),
    test: svg('0 0 96 72', `<path class="ca-s ca-i" d="M38 40l-8 28 10-6 8 8 6-26zM58 40l8 28-10-6-8 8-6-26z"/><g class="ca-swing" style="transform-origin:48px 30px"><circle class="ca-g ca-i" cx="48" cy="30" r="22"/><path class="ca-i ca-w" d="M48 18l4 8 9 1-7 6 2 9-8-5-8 5 2-9-7-6 9-1z"/></g>`, 'A medal'),
  };
  return { step: k => STEP[k] || '' };
})();
