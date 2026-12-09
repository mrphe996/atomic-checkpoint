/* CamDay drawings for Maths and Science Stages 1–2 (book rebuild): counters, simple shapes and a few things to count.
   Plain shapes on purpose: a counter must not look like anything else. Every drawing is in a 120×120 box. */
(function () {
  if (typeof window === 'undefined' || !window.Art) return;
  const O = 'stroke="#222" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"';
  const add = (n, f) => { if (!Art.has(n)) Art.add(n, f); };
  const dot = c => () => `<circle cx="60" cy="60" r="44" fill="${c}" ${O}/><path d="M38 44q10-14 26-12" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>`;
  for (const [n, c] of Object.entries({ red: '#E5484D', blue: '#3E7BD6', green: '#2EAD6B', yellow: '#FFD84D', purple: '#8E5BD0', orange: '#F28C28', black: '#2B2F38', white: '#FFFFFF' })) add('dot' + n, dot(c));
  add('sqblue', () => `<rect x="18" y="18" width="84" height="84" rx="8" fill="#3E7BD6" ${O}/>`);
  add('sqred', () => `<rect x="18" y="18" width="84" height="84" rx="8" fill="#E5484D" ${O}/>`);
  add('sqgreen', () => `<rect x="18" y="18" width="84" height="84" rx="8" fill="#2EAD6B" ${O}/>`);
  add('trired', () => `<path d="M60 14L106 100H14z" fill="#E5484D" ${O}/>`);
  add('tenrod', () => `<rect x="44" y="6" width="32" height="108" rx="5" fill="#F28C28" ${O}/>` + [1, 2, 3, 4, 5, 6, 7, 8, 9].map(i => `<path d="M44 ${6 + i * 10.8}h32" stroke="#222" stroke-width="2"/>`).join(''));
  add('balloon', () => `<path d="M60 84q-4 14 2 30" fill="none" ${O}/><ellipse cx="60" cy="48" rx="32" ry="38" fill="#E5484D" ${O}/><path d="M54 84h12l-6-8z" fill="#E5484D" ${O}/>`);
  add('ribbon', () => `<path d="M8 50q26-22 52 0t52 0v22q-26 22-52 0t-52 0z" fill="#E86FA8" ${O}/>`);
  add('cookie', () => `<circle cx="60" cy="60" r="44" fill="#D9A45B" ${O}/>` + [[44, 44], [72, 40], [80, 66], [52, 74], [64, 58]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="6" fill="#5A3A22"/>`).join(''));
  add('ladybird', () => `<ellipse cx="60" cy="66" rx="40" ry="36" fill="#E5484D" ${O}/><path d="M60 30v72" ${O}/><circle cx="60" cy="26" r="14" fill="#2B2F38" ${O}/>` + [[42, 56], [78, 56], [46, 82], [74, 82]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7" fill="#2B2F38"/>`).join(''));
  add('feather', () => `<path d="M24 98q8-50 60-78q10 44-34 70q-12 6-26 8z" fill="#DDE6F2" ${O}/><path d="M22 102q26-42 58-78" fill="none" ${O}/>`);
  add('dice', () => `<rect x="18" y="18" width="84" height="84" rx="14" fill="#fff" ${O}/>` + [[40, 40], [80, 40], [60, 60], [40, 80], [80, 80]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="7" fill="#2B2F38"/>`).join(''));
  add('grapes', () => `<path d="M60 14v18M60 20q14-10 22 0" fill="none" ${O}/>` + [[44, 44], [76, 44], [60, 48], [50, 66], [70, 66], [60, 86]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="14" fill="#8E5BD0" ${O}/>`).join(''));
  add('cherry', () => `<path d="M40 76q4-44 36-58M80 80q-2-34-4-62" fill="none" ${O}/><circle cx="38" cy="86" r="20" fill="#E5484D" ${O}/><circle cx="82" cy="90" r="20" fill="#E5484D" ${O}/>`);
  add('jug', () => `<path d="M34 24h44l8 10v58q0 10-10 10H40q-10 0-10-10V34z" fill="#EAF4FB" ${O}/><path d="M32 52h52v38q0 10-10 10H42q-10 0-10-10z" fill="#7CC4EE"/><path d="M86 44q22 0 22 18t-22 18" fill="none" ${O}/><path d="M34 24h44l8 10v58q0 10-10 10H40q-10 0-10-10V34z" fill="none" ${O}/>`);
  add('weighscale', () => `<rect x="24" y="66" width="72" height="40" rx="10" fill="#5B8DEF" ${O}/><circle cx="60" cy="86" r="14" fill="#fff" ${O}/><path d="M60 86l7-9" fill="none" ${O}/><path d="M60 66V50" fill="none" ${O}/><path d="M22 50h76l-8-14H30z" fill="#DDE6F2" ${O}/>`);
  [1, 2, 5, 10, 25].forEach(v => add('coin' + v, () => `<circle cx="60" cy="60" r="${v >= 10 ? 46 : v >= 5 ? 42 : 38}" fill="${v >= 10 ? '#D9DEE6' : '#F5C542'}" ${O}/><circle cx="60" cy="60" r="${v >= 10 ? 36 : v >= 5 ? 32 : 28}" fill="none" stroke="#2B2F38" stroke-width="2" opacity=".35"/><text x="60" y="${v >= 10 ? 73 : 74}" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="${v >= 10 ? 34 : 38}" fill="#2B2F38">${v}</text>`));   // a coin that shows its value
  add('bottle', () => `<path d="M50 14h20v16q14 8 14 26v40q0 10-10 10H46q-10 0-10-10V56q0-18 14-26z" fill="#EAF4FB" ${O}/><path d="M38 60h44v36q0 8-8 8H46q-8 0-8-8z" fill="#7CC4EE"/><rect x="48" y="8" width="24" height="10" rx="3" fill="#5B8DEF" ${O}/><path d="M50 14h20v16q14 8 14 26v40q0 10-10 10H46q-10 0-10-10V56q0-18 14-26z" fill="none" ${O}/>`);
})();
