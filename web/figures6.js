/* Camday — science lesson illustrations (SVG, viewBox 480×320), used in the "Read the lesson" part under a Science video
   and in the lesson document. Original Camday artwork. Gentle CSS animations (off for reduced motion and in print).
   Use in a lesson block as fig: { kind: 'sciGlass' }. Each returns { svg, a } like figures.js. */
(function () {
  const AF = window.AtomicFig; if (!AF) return;
  const F = AF.F, INK = '#0B2545', BLUE = '#0149AF', GOLD = '#F3BF69', GREEN = '#3FA34D', DGREEN = '#1F6F2B', RED = '#D64545', GREY = '#6B7A90', SKY = '#D6ECFF', SOFT = '#F4F7FB', ORANGE = '#F08A4B', PURPLE = '#7A4BD1';
  const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const CSS = `<style>.sa{transform-box:view-box}.a-rise{animation:sr var(--t,3s) linear infinite}@keyframes sr{0%{transform:translate(0,0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translate(var(--dx,0),var(--dy,-30px));opacity:0}}
.a-spin{animation:ss var(--t,8s) linear infinite;transform-origin:var(--o)}@keyframes ss{to{transform:rotate(360deg)}}
.a-swing{animation:sw 2.4s ease-in-out infinite alternate;transform-origin:var(--o)}@keyframes sw{from{transform:rotate(-14deg)}to{transform:rotate(14deg)}}
.a-flow{stroke-dasharray:8 8;animation:sf 1.2s linear infinite}@keyframes sf{to{stroke-dashoffset:-16}}
.a-draw{stroke-dasharray:420;animation:sd 3s linear infinite}@keyframes sd{from{stroke-dashoffset:420}to{stroke-dashoffset:0}}
.a-pulse{animation:sp 2s ease-in-out infinite;transform-origin:var(--o)}@keyframes sp{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(1.12);opacity:.75}}
.a-blink{animation:sb var(--t,2.4s) ease-in-out infinite}@keyframes sb{0%,100%{opacity:.15}50%{opacity:1}}
@media (prefers-reduced-motion:reduce){.sa{animation:none!important}}@media print{.sa{animation:none!important}}</style>`;
  // colours written as rgb(): the site theme recolours #hex (blue → grey), but water, sky and plants must keep their real colours; a white card keeps the picture readable in dark mode
  const rgb = s => s.replace(/#([0-9a-fA-F]{6})\b/g, (m, h) => `rgb(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4), 16)})`);
  const W = inner => `<svg viewBox="0 0 480 320" xmlns="http://www.w3.org/2000/svg" role="img" font-family="Figtree, Arial, sans-serif">${CSS}<rect width="480" height="320" rx="10" fill="rgb(255,255,255)"/>${rgb(inner)}</svg>`;
  const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-size="${o.size || 13}" fill="${o.fill || INK}" text-anchor="${o.anchor || 'middle'}"${o.bold ? ' font-weight="700"' : ''}>${esc(s)}</text>`;
  const box = (x, y, w, h, fill, stroke) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill || SOFT}" stroke="${stroke || '#C9D4E3'}" stroke-width="1.5"/>`;
  const arrow = (x1, y1, x2, y2, c = INK, anim) => { const a = Math.atan2(y2 - y1, x2 - x1), h = 8;
    return `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${c}" stroke-width="2.4"${anim ? ' class="sa a-flow"' : ''}/><path d="M${x2} ${y2} L${x2 - h * Math.cos(a - 0.45)} ${y2 - h * Math.sin(a - 0.45)} L${x2 - h * Math.cos(a + 0.45)} ${y2 - h * Math.sin(a + 0.45)}Z" fill="${c}"/>`; };

  // a picture of one thing alone has the coloured ground of a scene (figures5.js), a printed sheet leaves it out
  const alone = (s, name) => W(s).replace('<svg ', '<svg class="sc" ').replace(/<rect width="480" height="320"[^>]*>/, m => m + F.scene.ground(320, name));

  // small icons (centred on x, y, about 50 px)
  const ICON = {
    leaf: (x, y) => `<path d="M${x - 22} ${y + 20} C${x - 26} ${y - 14} ${x} ${y - 26} ${x + 24} ${y - 24} C${x + 24} ${y} ${x + 6} ${y + 24} ${x - 22} ${y + 20}Z" fill="${GREEN}" stroke="${DGREEN}" stroke-width="2"/><path d="M${x - 22} ${y + 20} L${x + 14} ${y - 14}" stroke="${DGREEN}" stroke-width="2"/>`,
    flask: (x, y) => `<path d="M${x - 8} ${y - 24} V${y - 6} L${x - 24} ${y + 20} H${x + 24} L${x + 8} ${y - 6} V${y - 24}Z" fill="#fff" stroke="${INK}" stroke-width="2.4"/><path d="M${x - 18} ${y + 10} H${x + 18} L${x + 24} ${y + 20} H${x - 24}Z" fill="#B9E3C6"/>` +
      [0, 1, 2].map(i => `<circle cx="${x - 6 + i * 6}" cy="${y + 8}" r="2.5" fill="${GREEN}" class="sa a-rise" style="--dy:-28px;--t:2s;animation-delay:${i * 0.6}s"/>`).join(''),
    bolt: (x, y) => `<g class="sa a-pulse" style="--o:${x}px ${y}px"><path d="M${x + 4} ${y - 26} L${x - 14} ${y + 4} H${x} L${x - 6} ${y + 26} L${x + 16} ${y - 6} H${x + 2}Z" fill="${GOLD}" stroke="${INK}" stroke-width="2"/></g>`,
    volcano: (x, y) => `<path d="M${x - 28} ${y + 22} L${x - 8} ${y - 12} H${x + 8} L${x + 28} ${y + 22}Z" fill="#A1887F" stroke="${INK}" stroke-width="2"/><path d="M${x - 8} ${y - 12} Q${x} ${y - 4} ${x + 8} ${y - 12}" fill="${RED}"/>` +
      [0, 1].map(i => `<circle cx="${x - 2 + i * 6}" cy="${y - 16}" r="5" fill="#B0BEC5" class="sa a-rise" style="--dy:-16px;--dx:${6 - i * 10}px;--t:2.6s;animation-delay:${i * 1.2}s"/>`).join(''),
    planet: (x, y) => `<circle cx="${x}" cy="${y}" r="14" fill="${BLUE}"/><ellipse cx="${x}" cy="${y}" rx="26" ry="8" fill="none" stroke="${GOLD}" stroke-width="2.5"/><g class="sa a-spin" style="--o:${x}px ${y}px;--t:5s"><circle cx="${x + 24}" cy="${y - 14}" r="4" fill="${GREY}"/></g>`,
    plug: (x, y) => ICON.bolt(x, y),
    bottle: (x, y) => `<path d="M${x - 6} ${y - 26} H${x + 6} V${y - 16} Q${x + 14} ${y - 10} ${x + 14} ${y} V${y + 24} H${x - 14} V${y} Q${x - 14} ${y - 10} ${x - 6} ${y - 16}Z" fill="#CFE6FF" stroke="${INK}" stroke-width="2"/><rect x="${x - 14}" y="${y - 2}" width="28" height="10" fill="${BLUE}"/>`,
    car: (x, y) => `<path d="M${x - 28} ${y + 8} V${y - 2} L${x - 16} ${y - 4} L${x - 8} ${y - 16} H${x + 12} L${x + 20} ${y - 4} L${x + 28} ${y - 2} V${y + 8}Z" fill="${RED}" stroke="${INK}" stroke-width="2"/><circle cx="${x - 14}" cy="${y + 10}" r="6" fill="${INK}"/><circle cx="${x + 14}" cy="${y + 10}" r="6" fill="${INK}"/>`,
    pill: (x, y) => `<g transform="rotate(-35 ${x} ${y})"><rect x="${x - 24}" y="${y - 10}" width="48" height="20" rx="10" fill="#fff" stroke="${INK}" stroke-width="2"/><path d="M${x} ${y - 10} H${x + 14} A10 10 0 0 1 ${x + 14} ${y + 10} H${x}Z" fill="${RED}"/></g>`,
    smoke: (x, y) => [0, 1, 2].map(i => `<circle cx="${x + (i - 1) * 8}" cy="${y}" r="${7 + i}" fill="#9AA6B8" class="sa a-rise" style="--dy:-22px;--dx:${(i - 1) * 6}px;--t:3s;animation-delay:${i}s"/>`).join(''),
    sun: (x, y) => `<g class="sa a-spin" style="--o:${x}px ${y}px;--t:14s">${Array.from({ length: 8 }, (_, i) => { const a = i * Math.PI / 4; return `<line x1="${x + 16 * Math.cos(a)}" y1="${y + 16 * Math.sin(a)}" x2="${x + 24 * Math.cos(a)}" y2="${y + 24 * Math.sin(a)}" stroke="${ORANGE}" stroke-width="3" stroke-linecap="round"/>`; }).join('')}</g><circle cx="${x}" cy="${y}" r="12" fill="${GOLD}"/>`,
    bug: (x, y) => `<ellipse cx="${x}" cy="${y}" rx="16" ry="9" fill="#C5E1A5" stroke="${DGREEN}" stroke-width="2"/>` + [-10, 0, 10].map(d => `<line x1="${x + d}" y1="${y - 9}" x2="${x + d - 3}" y2="${y - 15}" stroke="${DGREEN}" stroke-width="2"/>`).join('')
  };

  // the cold glass: water vapour in the air moves to the cold glass and condenses into droplets; o.labels adds labels
  F.sciGlass = (o = {}) => {
    let s = `<rect x="0" y="262" width="480" height="58" fill="#E9DCC6"/>`;
    for (let i = 0; i < 14; i++) { const x = 40 + (i * 53) % 400, y = 40 + (i * 37) % 190, toL = x < 240;
      s += `<circle cx="${x}" cy="${y}" r="4" fill="${BLUE}" opacity=".8" class="sa a-rise" style="--dx:${toL ? 200 - x : 280 - x}px;--dy:${(160 - y) * 0.6}px;--t:${3 + (i % 4) * 0.6}s;animation-delay:${(i % 5) * 0.7}s"/>`; }
    s += `<path d="M190 70 L200 262 H280 L290 70Z" fill="#EAF6FF" stroke="${GREY}" stroke-width="3"/><path d="M196 120 L203 258 H277 L284 120Z" fill="#B3DDF7"/>`;
    s += `<rect x="214" y="128" width="22" height="18" rx="4" fill="#fff" stroke="#9CC9E8" transform="rotate(12 225 137)"/><rect x="246" y="150" width="20" height="17" rx="4" fill="#fff" stroke="#9CC9E8" transform="rotate(-10 256 158)"/>`;
    [[196, 110], [287, 128], [198, 170], [286, 190], [201, 220], [283, 236], [194, 150], [289, 160]].forEach(([x, y], i) =>
      s += `<g class="sa a-rise" style="--dy:26px;--t:${4 + i % 3}s;animation-delay:${i * 0.5}s"><path d="M${x} ${y - 6} Q${x + 5} ${y + 1} ${x} ${y + 5} Q${x - 5} ${y + 1} ${x} ${y - 6}Z" fill="${BLUE}"/></g>` + `<path d="M${x} ${y - 6} Q${x + 5} ${y + 1} ${x} ${y + 5} Q${x - 5} ${y + 1} ${x} ${y - 6}Z" fill="${BLUE}" opacity=".55"/>`);
    s += `<ellipse cx="240" cy="266" rx="56" ry="6" fill="#9CC9E8" opacity=".7"/>`;
    if (o.labels) s += T(80, 30, 'water vapour in the air', { size: 14, bold: true }) + arrow(96, 38, 120, 70, GREY) + T(400, 100, 'cold glass', { size: 14, bold: true }) + arrow(366, 104, 296, 120, GREY) +
      T(400, 214, 'droplets of water', { size: 14, bold: true }) + arrow(360, 218, 292, 232, GREY) + T(240, 306, 'water vapour condenses on the cold surface', { size: 14 });
    else s += T(240, 306, 'Where did the water on the outside come from?', { size: 15, bold: true });
    return { svg: W(s), a: {} };
  };

  // the two parts of science: what we know (a book of tested ideas) and how we find out (the cycle of enquiry, a dot runs round it)
  F.sciParts = () => {
    let s = box(14, 20, 200, 250, '#FFFBEA', '#E3B505') + T(114, 50, 'What we know', { size: 17, bold: true });
    s += `<path d="M44 110 Q79 96 114 110 V214 Q79 200 44 214Z" fill="#fff" stroke="${INK}" stroke-width="2.4"/><path d="M114 110 Q149 96 184 110 V214 Q149 200 114 214Z" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
    for (let i = 0; i < 5; i++) s += `<line x1="56" y1="${128 + i * 16}" x2="102" y2="${124 + i * 16}" stroke="#B0BEC5" stroke-width="2"/><line x1="126" y1="${124 + i * 16}" x2="172" y2="${128 + i * 16}" stroke="#B0BEC5" stroke-width="2"/>`;
    s += `<g class="sa a-pulse" style="--o:114px 78px"><circle cx="114" cy="76" r="14" fill="${GOLD}" stroke="${INK}" stroke-width="2"/><rect x="108" y="88" width="12" height="8" fill="${GREY}"/></g>`;
    s += T(114, 244, 'ideas tested again and again', { size: 13 });
    s += box(232, 20, 234, 250, '#EEF6FF', '#9CC9E8') + T(349, 50, 'How we find out', { size: 17, bold: true });
    const P = [[349, 86, 'Ask a question'], [418, 150, 'Predict'], [349, 214, 'Test fairly'], [294, 150, 'Look at evidence']];
    s += `<circle cx="349" cy="150" r="64" fill="none" stroke="${BLUE}" stroke-width="2.4" class="sa a-flow"/>`;
    s += `<g class="sa a-spin" style="--o:349px 150px;--t:6s"><circle cx="349" cy="86" r="7" fill="${ORANGE}"/></g>`;
    P.forEach(([x, y, t]) => { const w = t.length * 6.4 + 16; s += `<rect x="${x - w / 2}" y="${y - 14}" width="${w}" height="26" rx="13" fill="#fff" stroke="${BLUE}" stroke-width="2"/>` + T(x, y + 4, t, { size: 11, bold: true }); });
    s += T(349, 254, 'new evidence can change our ideas', { size: 13 });
    return { svg: W(s), a: {} };
  };

  // science in daily life: four things we use, the problem each has caused, and how science can help
  F.sciImpact = () => {
    const cols = [['Electricity', 'bolt', 'smoke', 'carbon dioxide', 'sun', 'solar power'], ['Materials', 'bottle', 'bottle', 'plastic waste', 'recycle', 'recycling'],
      ['Transport', 'car', 'smoke', 'air pollution', 'plug', 'electric cars'], ['Medicine', 'pill', 'bug', 'resistant bacteria', 'pill', 'new medicines']];
    let s = T(6, 92, 'we use', { size: 11, anchor: 'start', fill: GREY }) + T(6, 176, 'problem', { size: 11, anchor: 'start', fill: RED }) + T(6, 266, 'solution', { size: 11, anchor: 'start', fill: DGREEN });
    cols.forEach(([name, a, b, bt, c, ct], i) => { const x = 110 + i * 100;
      s += `<rect x="${x - 46}" y="20" width="92" height="292" rx="12" fill="${SOFT}"/>` + T(x, 42, name, { size: 14, bold: true }) + ICON[a](x, 84);
      s += arrow(x, 116, x, 140, GREY) + `<circle cx="${x}" cy="172" r="26" fill="#FDE2E2"/>` + (b === 'bottle' ? ICON.bottle(x, 170) + `<path d="M${x - 26} 194 q8 -6 16 0 t16 0 t16 0" fill="none" stroke="${BLUE}" stroke-width="2"/>` : ICON[b](x, b === 'smoke' ? 178 : 172)) + T(x, 214, bt, { size: 10 });
      s += arrow(x, 222, x, 238, GREY) + (c === 'recycle' ? `<g class="sa a-spin" style="--o:${x}px 262px;--t:6s">${[0, 120, 240].map(r => `<path d="M${x} 248 A14 14 0 0 1 ${x + 12} 255" fill="none" stroke="${DGREEN}" stroke-width="4" transform="rotate(${r} ${x} 262)"/>`).join('')}</g>` : c === 'sun' ? ICON.sun(x, 262) : c === 'plug' ? ICON.car(x, 262).replace(RED, GREEN) : `<g transform="translate(0 0)">${ICON.pill(x, 262).replace(RED, GREEN)}</g>`) + T(x, 300, ct, { size: 11 }); });
    return { svg: W(s), a: {} };
  };

  // the five areas of study, each with its own picture (small animations: bubbles, a moon going round, smoke …)
  F.sciAreas = () => {
    const A = [['Biology', 'living things', 'leaf', '#E8F5E9'], ['Chemistry', 'substances', 'flask', '#E7F6EE'], ['Physics', 'energy and forces', 'bolt', '#FFF6D6'],
      ['Earth science', 'rocks and weather', 'volcano', '#F3EDE8'], ['Astronomy', 'space', 'planet', '#E8EEFF']];
    let s = '';
    A.forEach(([n, d, ic, bg], i) => { const x = 52 + i * 94, y = 130;
      s += `<circle cx="${x}" cy="${y}" r="42" fill="${bg}" stroke="${INK}" stroke-width="2"/>` + ICON[ic](x, y) + T(x, 200, n, { size: 13, bold: true }) + T(x, 218, d, { size: 11, fill: GREY }); });
    s += T(240, 40, 'Areas of study in science', { size: 17, bold: true }) + `<path d="M60 262 H420" stroke="#C9D4E3" stroke-width="2"/>` + T(240, 290, 'Real problems often need several areas together.', { size: 13 });
    return { svg: W(s), a: {} };
  };

  // four scientists at work today, each in a small animated scene
  F.sciJobs = () => {
    let s = '';
    const cell = (x, y, title, area, inner) => box(x, y, 226, 140, '#fff') + inner + T(x + 113, y + 118, title, { size: 13, bold: true }) + T(x + 113, y + 133, area, { size: 11, fill: GREY });
    // water scientist: a test tube of river water, changing colour
    s += cell(10, 10, 'Water scientist', 'chemistry', `<path d="M20 90 q20 -10 40 0 t40 0 t40 0 t40 0 t36 0 V100 H20Z" fill="${SKY}"/>` +
      `<rect x="160" y="22" width="22" height="70" rx="11" fill="#fff" stroke="${INK}" stroke-width="2"/><rect x="162" y="56" width="18" height="34" rx="9" fill="#90CAF9" class="sa a-blink" style="--t:3s"/><rect x="162" y="56" width="18" height="34" rx="9" fill="#A5D6A7" opacity=".5"/>` +
      T(100, 50, 'a sample of river water', { size: 11 }) + arrow(150, 52, 158, 60, GREY));
    // crop scientist: rice plants swaying in salty soil
    s += cell(244, 10, 'Crop scientist', 'biology', `<rect x="254" y="84" width="206" height="16" fill="#D7CCC8"/>` + [0, 1, 2, 3].map(i => { const x = 290 + i * 46;
      return `<g class="sa a-swing" style="--o:${x}px 86px;animation-delay:${i * 0.3}s"><path d="M${x} 86 Q${x - 4} 50 ${x - 10} 28 M${x} 86 Q${x + 4} 52 ${x + 12} 30 M${x} 86 V36" stroke="${GREEN}" stroke-width="3" fill="none"/><circle cx="${x + 12}" cy="30" r="4" fill="${GOLD}"/><circle cx="${x - 10}" cy="28" r="4" fill="${GOLD}"/></g>`; }).join(''));
    // seismologist: a trace that keeps moving
    s += cell(10, 166, 'Seismologist', 'Earth science (and physics)', `<rect x="30" y="180" width="186" height="76" rx="6" fill="${SOFT}"/>` +
      `<path d="M30 218 h30 l6 -18 l8 36 l8 -40 l8 44 l8 -30 l6 16 h20 l6 -10 l6 14 l6 -6 h60" fill="none" stroke="${RED}" stroke-width="2.4" class="sa a-draw"/>`);
    // sound engineer: sound waves from a road are stopped by a wall before the school
    s += cell(244, 166, 'Sound engineer', 'physics', `<rect x="256" y="234" width="60" height="16" fill="#90A4AE"/>` + ICON.car(286, 222) +
      [0, 1, 2].map(i => `<path d="M${318 + i * 12} 196 q10 20 0 40" fill="none" stroke="${BLUE}" stroke-width="2.4" class="sa a-blink" style="animation-delay:${i * 0.4}s;--t:1.6s"/>`).join('') +
      `<rect x="362" y="180" width="12" height="70" fill="#8D6E63"/><path d="M396 250 V206 L420 190 L444 206 V250Z" fill="#FFE0B2" stroke="${INK}" stroke-width="2"/>` + T(420, 240, 'school', { size: 10 }));
    return { svg: W(s), a: {} };
  };

  // scientists build on each other's work: a timeline, each discovery leads to the next
  F.sciTimeline = () => {
    const P = [['about 1000 years ago', 'Ibn al-Haytham', 'light and seeing'], ['early 1900s', 'Marie Curie', 'radioactivity'], ['1950s', 'Rosalind Franklin', 'shape of DNA'], ['1970s', 'Tu Youyou', 'malaria medicine']];
    let s = `<line x1="30" y1="170" x2="452" y2="170" stroke="${INK}" stroke-width="4"/>` + arrow(440, 170, 466, 170, INK) + `<circle cx="30" cy="170" r="6" fill="${ORANGE}" class="sa a-rise" style="--dx:420px;--dy:0px;--t:6s"/>`;
    const pic = [
      (x, y) => `<ellipse cx="${x}" cy="${y}" rx="22" ry="12" fill="#fff" stroke="${INK}" stroke-width="2"/><circle cx="${x}" cy="${y}" r="7" fill="${BLUE}"/>` + `<path d="M${x - 46} ${y - 18} L${x - 24} ${y - 4}" stroke="${GOLD}" stroke-width="3" class="sa a-flow"/>`,
      (x, y) => `<circle cx="${x}" cy="${y}" r="6" fill="${RED}"/>` + [0, 60, 120].map(r => `<ellipse cx="${x}" cy="${y}" rx="24" ry="9" fill="none" stroke="${PURPLE}" stroke-width="2" transform="rotate(${r} ${x} ${y})"/>`).join('') + `<g class="sa a-spin" style="--o:${x}px ${y}px;--t:3s"><circle cx="${x + 24}" cy="${y}" r="3.5" fill="${BLUE}"/></g>`,
      (x, y) => { let d = ''; for (let i = 0; i < 6; i++) { const yy = y - 24 + i * 9; d += `<line x1="${x - 12 * Math.cos(i * 0.9)}" y1="${yy}" x2="${x + 12 * Math.cos(i * 0.9)}" y2="${yy}" stroke="${GREY}" stroke-width="2"/>`; }
        return `<g class="sa a-swing" style="--o:${x}px ${y}px">${d}<path d="M${x - 12} ${y - 24} C${x + 22} ${y - 10} ${x - 22} ${y + 6} ${x + 12} ${y + 22}" fill="none" stroke="${BLUE}" stroke-width="3"/><path d="M${x + 12} ${y - 24} C${x - 22} ${y - 10} ${x + 22} ${y + 6} ${x - 12} ${y + 22}" fill="none" stroke="${RED}" stroke-width="3"/></g>`; },
      (x, y) => ICON.leaf(x - 12, y) + ICON.pill(x + 16, y + 10)];
    P.forEach(([when, who, what], i) => { const x = 78 + i * 108, up = i % 2 === 0, y = up ? 96 : 244;
      s += `<circle cx="${x}" cy="170" r="9" fill="${GOLD}" stroke="${INK}" stroke-width="2"/><line x1="${x}" y1="${up ? 160 : 180}" x2="${x}" y2="${up ? 130 : 210}" stroke="${GREY}" stroke-width="2"/>`;
      s += `<circle cx="${x}" cy="${y}" r="34" fill="#fff" stroke="#C9D4E3" stroke-width="2"/>` + pic[i](x, y);
      const ty = up ? 18 : 291; s += T(x, ty, who, { size: 12, bold: true }) + T(x, ty + 13, when, { size: 10, fill: GREY }) + T(x, ty + 26, what, { size: 10, fill: BLUE }); });
    return { svg: W(s), a: {} };
  };

  // ideas change with evidence: the old Earth-centred model and the Sun-centred model, both turning
  F.sciModels = () => {
    const orbit = (cx, cy, r, c, body, t) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#C9D4E3" stroke-width="2" stroke-dasharray="4 4"/><g class="sa a-spin" style="--o:${cx}px ${cy}px;--t:${t}s">${body(cx + r, cy)}</g>`;
    const earth = (x, y, r = 14) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${BLUE}"/><path d="M${x - r * 0.6} ${y - 3} q${r * 0.4} -${r * 0.5} ${r * 0.9} 0 q-${r * 0.2} ${r * 0.6} -${r * 0.9} 0Z" fill="${GREEN}"/>`;
    const sun = (x, y) => `<circle cx="${x}" cy="${y}" r="16" fill="${GOLD}" stroke="${ORANGE}" stroke-width="3"/>`;
    let s = box(12, 16, 220, 262, '#FFF4F4', '#F3B6B6') + T(122, 44, 'Old idea', { size: 16, bold: true, fill: RED }) + earth(122, 150, 18) + orbit(122, 150, 80, '', sun, 8) + T(122, 264, 'the Sun moves around the Earth', { size: 12 });
    s += box(248, 16, 220, 262, '#F0FAF3', '#A5D6A7') + T(358, 44, 'Idea today', { size: 16, bold: true, fill: DGREEN }) + `<circle cx="358" cy="150" r="22" fill="${GOLD}" stroke="${ORANGE}" stroke-width="3"/>` + orbit(358, 150, 80, '', (x, y) => earth(x, y), 8) + T(358, 264, 'the Earth moves around the Sun', { size: 12 });
    s += T(240, 308, 'Careful observations of the planets changed the idea.', { size: 13, bold: true });
    return { svg: W(s), a: {} };
  };
  // ---------- more icons (about 50 px, centred on x, y) for the lesson layouts below ----------
  const ring = (x, y, r, c) => `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${c}" stroke-width="3"/>`;
  Object.assign(ICON, {
    magnifier: (x, y) => `<g class="sa a-swing" style="--o:${x}px ${y}px">${ring(x - 6, y - 6, 15, INK)}<line x1="${x + 5}" y1="${y + 5}" x2="${x + 20}" y2="${y + 20}" stroke="${INK}" stroke-width="6" stroke-linecap="round"/></g>`,
    mountain: (x, y) => `<path d="M${x - 26} ${y + 20} L${x - 4} ${y - 18} L${x + 6} ${y - 2} L${x + 12} ${y - 10} L${x + 26} ${y + 20}Z" fill="#B0BEC5" stroke="${INK}" stroke-width="2"/><path d="M${x - 4} ${y - 18} V${y - 30} L${x + 8} ${y - 26} L${x - 4} ${y - 22}" fill="${RED}" stroke="${INK}" stroke-width="1.5"/>`,
    ear: (x, y) => `<path d="M${x - 8} ${y + 18} C${x - 22} ${y + 6} ${x - 18} ${y - 22} ${x + 2} ${y - 22} C${x + 18} ${y - 22} ${x + 20} ${y - 2} ${x + 6} ${y + 6} C${x} ${y + 10} ${x + 4} ${y + 20} ${x - 8} ${y + 18}Z" fill="#FFD8B5" stroke="${INK}" stroke-width="2"/>` +
      [0, 1].map(i => `<path d="M${x + 16 + i * 8} ${y - 14} q8 10 0 20" fill="none" stroke="${BLUE}" stroke-width="2.4" class="sa a-blink" style="animation-delay:${i * 0.5}s"/>`).join(''),
    team: (x, y) => [-14, 14].map((d, i) => `<circle cx="${x + d}" cy="${y - 10}" r="9" fill="${i ? GOLD : '#90CAF9'}" stroke="${INK}" stroke-width="2"/><path d="M${x + d - 14} ${y + 20} q14 -26 28 0" fill="${i ? GOLD : '#90CAF9'}" stroke="${INK}" stroke-width="2"/>`).join('') + `<path d="M${x - 6} ${y + 8} h12" stroke="${INK}" stroke-width="3"/>`,
    flex: (x, y) => `<g class="sa a-spin" style="--o:${x}px ${y}px;--t:6s"><path d="M${x - 18} ${y} A18 18 0 0 1 ${x + 14} ${y - 11}" fill="none" stroke="${GREEN}" stroke-width="4"/><path d="M${x + 18} ${y} A18 18 0 0 1 ${x - 14} ${y + 11}" fill="none" stroke="${BLUE}" stroke-width="4"/><path d="M${x + 14} ${y - 21} l2 11 l-11 1" fill="none" stroke="${GREEN}" stroke-width="3"/><path d="M${x - 14} ${y + 21} l-2 -11 l11 -1" fill="none" stroke="${BLUE}" stroke-width="3"/></g>`,
    scales: (x, y) => `<line x1="${x}" y1="${y - 20}" x2="${x}" y2="${y + 20}" stroke="${INK}" stroke-width="3"/><path d="M${x - 14} ${y + 22} h28" stroke="${INK}" stroke-width="4"/><g class="sa a-swing" style="--o:${x}px ${y - 18}px"><line x1="${x - 24}" y1="${y - 18}" x2="${x + 24}" y2="${y - 18}" stroke="${INK}" stroke-width="3"/><path d="M${x - 32} ${y} h16 l-8 -18Z M${x + 16} ${y} h16 l-8 -18Z" fill="${GOLD}" stroke="${INK}" stroke-width="1.5"/></g>`,
    question: (x, y) => `<circle cx="${x}" cy="${y}" r="22" fill="#FFF6D6" stroke="${INK}" stroke-width="2"/><text x="${x}" y="${y + 10}" font-size="30" font-weight="700" fill="${INK}" text-anchor="middle" class="sa a-blink" style="--t:2s">?</text>`,
    tick: (x, y) => `<circle cx="${x}" cy="${y}" r="22" fill="#E3F4E6"/><path d="M${x - 11} ${y + 1} l7 8 l15 -17" fill="none" stroke="${DGREEN}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>`,
    cross: (x, y) => `<circle cx="${x}" cy="${y}" r="22" fill="#FDE2E2"/><path d="M${x - 9} ${y - 9} l18 18 M${x + 9} ${y - 9} l-18 18" stroke="${RED}" stroke-width="5" stroke-linecap="round"/>`,
    clock: (x, y) => `<circle cx="${x}" cy="${y}" r="22" fill="#fff" stroke="${INK}" stroke-width="2.5"/><line x1="${x}" y1="${y}" x2="${x}" y2="${y - 12}" stroke="${INK}" stroke-width="3"/><g class="sa a-spin" style="--o:${x}px ${y}px;--t:4s"><line x1="${x}" y1="${y}" x2="${x + 16}" y2="${y}" stroke="${RED}" stroke-width="2"/></g>`,
    thermo: (x, y) => `<rect x="${x - 6}" y="${y - 26}" width="12" height="42" rx="6" fill="#fff" stroke="${INK}" stroke-width="2"/><circle cx="${x}" cy="${y + 18}" r="9" fill="${RED}" stroke="${INK}" stroke-width="2"/><rect x="${x - 2.5}" y="${y - 14}" width="5" height="30" fill="${RED}" class="sa a-pulse" style="--o:${x}px ${y + 16}px"/>`,
    beaker: (x, y) => `<path d="M${x - 20} ${y - 24} V${y + 20} Q${x - 20} ${y + 24} ${x - 16} ${y + 24} H${x + 16} Q${x + 20} ${y + 24} ${x + 20} ${y + 20} V${y - 24}" fill="#fff" stroke="${INK}" stroke-width="2.4"/><rect x="${x - 18}" y="${y - 2}" width="36" height="24" fill="${SKY}"/>`,
    ruler: (x, y) => `<rect x="${x - 8}" y="${y - 26}" width="16" height="52" fill="${GOLD}" stroke="${INK}" stroke-width="2"/>` + Array.from({ length: 6 }, (_, i) => `<line x1="${x - 8}" y1="${y - 20 + i * 9}" x2="${x - (i % 2 ? 2 : -2)}" y2="${y - 20 + i * 9}" stroke="${INK}" stroke-width="1.5"/>`).join(''),
    plant: (x, y) => `<rect x="${x - 12}" y="${y + 8}" width="24" height="16" fill="#A1887F" stroke="${INK}" stroke-width="2"/><g class="sa a-swing" style="--o:${x}px ${y + 8}px"><path d="M${x} ${y + 8} V${y - 16}" stroke="${DGREEN}" stroke-width="3"/><path d="M${x} ${y - 4} q-16 -4 -16 -16 q14 0 16 12Z M${x} ${y - 12} q16 -4 16 -14 q-14 0 -16 12Z" fill="${GREEN}"/></g>`,
    sadplant: (x, y) => ICON.plant(x, y) + `<text x="${x + 22}" y="${y - 14}" font-size="22" font-weight="700" fill="${RED}">?</text>`,
    hairflame: (x, y) => `<circle cx="${x - 6}" cy="${y - 6}" r="13" fill="#FFD8B5" stroke="${INK}" stroke-width="2"/><path d="M${x - 19} ${y - 10} q-6 20 -2 34 M${x - 15} ${y - 14} q-4 22 0 36" stroke="#6D4C41" stroke-width="3" fill="none"/>` + ICON.flame(x + 16, y + 10),
    flame: (x, y) => `<g class="sa a-pulse" style="--o:${x}px ${y + 12}px"><path d="M${x} ${y - 18} C${x + 14} ${y - 2} ${x + 12} ${y + 12} ${x} ${y + 14} C${x - 12} ${y + 12} ${x - 14} ${y - 2} ${x} ${y - 18}Z" fill="${ORANGE}"/><path d="M${x} ${y - 4} C${x + 6} ${y + 4} ${x + 5} ${y + 10} ${x} ${y + 12} C${x - 5} ${y + 10} ${x - 6} ${y + 4} ${x} ${y - 4}Z" fill="${GOLD}"/></g>`,
    cup: (x, y) => `<path d="M${x - 14} ${y - 14} L${x - 10} ${y + 22} H${x + 10} L${x + 14} ${y - 14}Z" fill="#FFB74D" stroke="${INK}" stroke-width="2"/><line x1="${x + 4}" y1="${y - 14}" x2="${x + 10}" y2="${y - 30}" stroke="${RED}" stroke-width="3"/>`,
    tubeAt: (x, y) => `<g transform="rotate(-60 ${x} ${y})"><rect x="${x - 7}" y="${y - 24}" width="14" height="44" rx="7" fill="#fff" stroke="${INK}" stroke-width="2"/><rect x="${x - 5}" y="${y + 2}" width="10" height="16" rx="5" fill="${SKY}"/></g>` + ICON.flame(x - 6, y + 22) +
      [0, 1].map(i => `<circle cx="${x + 18}" cy="${y - 8}" r="3" fill="${BLUE}" class="sa a-rise" style="--dx:20px;--dy:-10px;--t:1.6s;animation-delay:${i * 0.8}s"/>`).join(''),
    nolabel: (x, y) => `<path d="M${x - 6} ${y - 26} H${x + 6} V${y - 16} L${x + 16} ${y - 6} V${y + 24} H${x - 16} V${y - 6} L${x - 6} ${y - 16}Z" fill="#E0E0E0" stroke="${INK}" stroke-width="2"/><rect x="${x - 12}" y="${y}" width="24" height="16" fill="#fff" stroke="${GREY}" stroke-dasharray="3 2"/><text x="${x}" y="${y + 13}" font-size="13" font-weight="700" fill="${RED}" text-anchor="middle">?</text>`,
    wheat: (x, y) => `<g class="sa a-swing" style="--o:${x}px ${y + 24}px"><path d="M${x} ${y + 24} V${y - 20}" stroke="#C49A3A" stroke-width="3"/>` + [0, 1, 2, 3].map(i => `<ellipse cx="${x - 6}" cy="${y - 16 + i * 8}" rx="6" ry="3.5" fill="${GOLD}" transform="rotate(-30 ${x - 6} ${y - 16 + i * 8})"/><ellipse cx="${x + 6}" cy="${y - 16 + i * 8}" rx="6" ry="3.5" fill="${GOLD}" transform="rotate(30 ${x + 6} ${y - 16 + i * 8})"/>`).join('') + `</g>`,
    phone: (x, y) => `<rect x="${x - 14}" y="${y - 24}" width="28" height="48" rx="5" fill="${INK}"/><rect x="${x - 11}" y="${y - 19}" width="22" height="34" fill="#90CAF9"/><path d="M${x - 6} ${y - 8} h12 v8 h-8 l-4 4Z" fill="#fff" class="sa a-blink"/>`,
    satellite: (x, y) => `<g class="sa a-swing" style="--o:${x}px ${y}px"><rect x="${x - 7}" y="${y - 7}" width="14" height="14" fill="${GREY}" stroke="${INK}" stroke-width="2"/><rect x="${x - 28}" y="${y - 5}" width="18" height="10" fill="${BLUE}"/><rect x="${x + 10}" y="${y - 5}" width="18" height="10" fill="${BLUE}"/></g>` + ICON.cloudrain(x, y + 18).replace(/r="10"/g, 'r="6"'),
    cloudrain: (x, y) => `<path d="M${x - 16} ${y} a8 8 0 0 1 4 -14 a11 11 0 0 1 21 -2 a8 8 0 0 1 7 16Z" fill="#CFD8DC"/>` + [0, 1, 2].map(i => `<line x1="${x - 8 + i * 8}" y1="${y + 4}" x2="${x - 11 + i * 8}" y2="${y + 11}" stroke="${BLUE}" stroke-width="2" class="sa a-rise" style="--dy:8px;--t:1s;animation-delay:${i * 0.3}s"/>`).join(''),
    scanner: (x, y) => `<rect x="${x - 26}" y="${y - 20}" width="52" height="34" rx="6" fill="#fff" stroke="${INK}" stroke-width="2"/><path d="M${x - 18} ${y - 3} h8 l4 -10 l6 20 l4 -10 h14" fill="none" stroke="${GREEN}" stroke-width="2.4" class="sa a-draw"/><rect x="${x - 6}" y="${y + 14}" width="12" height="10" fill="${GREY}"/>`,
    factory: (x, y) => `<path d="M${x - 26} ${y + 22} V${y - 2} L${x - 12} ${y + 6} V${y - 2} L${x + 2} ${y + 6} V${y - 20} H${x + 12} V${y + 22}Z" fill="#90A4AE" stroke="${INK}" stroke-width="2"/>` + ICON.smoke(x + 7, y - 24),
    turbine: (x, y) => `<line x1="${x}" y1="${y - 8}" x2="${x}" y2="${y + 26}" stroke="${INK}" stroke-width="3"/><g class="sa a-spin" style="--o:${x}px ${y - 8}px;--t:3s">${[0, 120, 240].map(r => `<path d="M${x} ${y - 8} L${x - 3} ${y - 32} L${x + 3} ${y - 32}Z" fill="#fff" stroke="${INK}" stroke-width="1.5" transform="rotate(${r} ${x} ${y - 8})"/>`).join('')}</g><circle cx="${x}" cy="${y - 8}" r="3" fill="${INK}"/>`,
    solar: (x, y) => `<path d="M${x - 24} ${y + 10} L${x - 14} ${y - 12} H${x + 24} L${x + 14} ${y + 10}Z" fill="${BLUE}" stroke="${INK}" stroke-width="2"/><path d="M${x - 19} ${y - 1} H${x + 19} M${x - 4} ${y - 12} L${x - 10} ${y + 10} M${x + 9} ${y - 12} L${x + 3} ${y + 10}" stroke="#90CAF9" stroke-width="1.5"/><line x1="${x}" y1="${y + 10}" x2="${x}" y2="${y + 24}" stroke="${INK}" stroke-width="3"/>`,
    report: (x, y) => `<rect x="${x - 18}" y="${y - 24}" width="36" height="48" rx="3" fill="#fff" stroke="${INK}" stroke-width="2"/>` + [0, 1, 2, 3].map(i => `<line x1="${x - 11}" y1="${y - 14 + i * 9}" x2="${x + 11}" y2="${y - 14 + i * 9}" stroke="#B0BEC5" stroke-width="2"/>`).join('') + `<path d="M${x - 8} ${y + 14} l18 -14" stroke="${GREEN}" stroke-width="3" class="sa a-draw"/>`,
    globe: (x, y) => `<circle cx="${x}" cy="${y}" r="22" fill="${SKY}" stroke="${INK}" stroke-width="2"/><g class="sa a-swing" style="--o:${x}px ${y}px"><path d="M${x - 12} ${y - 12} q8 4 4 12 q-8 2 -6 12 M${x + 6} ${y - 18} q6 8 12 6 M${x + 4} ${y + 6} q8 0 10 10" fill="none" stroke="${GREEN}" stroke-width="5" stroke-linecap="round"/></g>`,
    heart: (x, y) => `<g class="sa a-pulse" style="--o:${x}px ${y}px"><path d="M${x} ${y + 18} C${x - 30} ${y} ${x - 20} ${y - 24} ${x} ${y - 10} C${x + 20} ${y - 24} ${x + 30} ${y} ${x} ${y + 18}Z" fill="${RED}"/></g>`,
    megaphone: (x, y) => `<path d="M${x - 20} ${y - 6} L${x + 10} ${y - 20} V${y + 20} L${x - 20} ${y + 6}Z" fill="${GOLD}" stroke="${INK}" stroke-width="2"/><rect x="${x - 26}" y="${y - 6}" width="8" height="12" fill="${INK}"/>` + [0, 1].map(i => `<path d="M${x + 16 + i * 7} ${y - 10} q6 10 0 20" fill="none" stroke="${RED}" stroke-width="2.4" class="sa a-blink" style="animation-delay:${i * 0.4}s"/>`).join(''),
    goggles: (x, y) => `<rect x="${x - 26}" y="${y - 10}" width="52" height="22" rx="11" fill="#B3E5FC" stroke="${INK}" stroke-width="2.4"/><line x1="${x}" y1="${y - 10}" x2="${x}" y2="${y + 12}" stroke="${INK}" stroke-width="2"/><path d="M${x - 26} ${y} h-6 M${x + 26} ${y} h6" stroke="${INK}" stroke-width="3"/>`,
    hands: (x, y) => `<path d="M${x - 20} ${y + 16} V${y - 8} q0 -6 5 -6 q5 0 5 6 V${y + 2} V${y - 14} q0 -6 5 -6 q5 0 5 6 V${y + 2} V${y - 12} q0 -6 5 -6 q5 0 5 6 V${y + 16}Z" fill="#FFD8B5" stroke="${INK}" stroke-width="2"/>` + [0, 1, 2].map(i => `<circle cx="${x - 10 + i * 10}" cy="${y + 24}" r="3" fill="${BLUE}" class="sa a-rise" style="--dy:10px;--t:1.4s;animation-delay:${i * 0.4}s"/>`).join(''),
    book: (x, y) => `<path d="M${x - 24} ${y - 14} Q${x - 12} ${y - 20} ${x} ${y - 14} V${y + 18} Q${x - 12} ${y + 12} ${x - 24} ${y + 18}Z M${x + 24} ${y - 14} Q${x + 12} ${y - 20} ${x} ${y - 14} V${y + 18} Q${x + 12} ${y + 12} ${x + 24} ${y + 18}Z" fill="#fff" stroke="${INK}" stroke-width="2"/>`,
    dart: (x, y) => ring(x, y, 22, RED) + ring(x, y, 12, RED) + `<circle cx="${x}" cy="${y}" r="4" fill="${RED}"/>`,
    car2: (x, y) => ICON.car(x, y) + [0, 1].map(i => `<path d="M${x + 30 + i * 7} ${y - 8} q6 8 0 16" fill="none" stroke="${GREEN}" stroke-width="2.4" class="sa a-blink" style="animation-delay:${i * 0.4}s"/>`).join('')
  });
  const wrap = (t, n) => { const out = []; let line = ''; String(t).split(' ').forEach(w => { if ((line + ' ' + w).trim().length > n && line) { out.push(line); line = w; } else line = (line + ' ' + w).trim(); }); if (line) out.push(line); return out; };
  const lines = (x, y, t, n, o = {}) => wrap(t, n).map((l, i) => T(x, y + i * ((o.size || 12) + 3), l, o)).join('');

  // cards: o.title, o.cards = [{icon, t (title), d (short text), ok: true|false (tick or cross badge)}], o.cols (default: all in one row up to 4)

  /* Everyday objects for cards (Dec 2026), drawn round (0, 0) about ±26 like ICON; sciCards uses ICON, then OBJ, then a living thing (LIFE). */
  const OS = `stroke="${INK}" stroke-width="2" stroke-linejoin="round"`;
  const OBJ = {
    ice: () => `<path d="M-18 -6 L0 -16 L20 -8 L20 14 L2 24 L-18 14Z" fill="#D9F0FF" ${OS}/><path d="M-18 -6 L2 4 L20 -8 M2 4 V24" fill="none" stroke="${INK}" stroke-width="1.6"/><path d="M-10 -4 l6 3" stroke="#fff" stroke-width="3"/>`,
    nail: () => `<path d="M-4 -22 H4 V14 L0 26 L-4 14Z" fill="#9AA8B8" ${OS}/><rect x="-12" y="-26" width="24" height="6" rx="2" fill="#7A8796" ${OS}/>`,
    rustynail: () => `<path d="M-4 -22 H4 V14 L0 26 L-4 14Z" fill="#B5651D" ${OS}/><rect x="-12" y="-26" width="24" height="6" rx="2" fill="#8D4A17" ${OS}/><circle cx="2" cy="-6" r="3" fill="#7A3A10"/><circle cx="-2" cy="8" r="2.5" fill="#7A3A10"/>`,
    padlock: () => `<path d="M-12 -4 V-12 A12 12 0 0 1 12 -12 V-4" fill="none" stroke="${INK}" stroke-width="4"/><rect x="-18" y="-4" width="36" height="28" rx="4" fill="#B5651D" ${OS}/><circle cx="0" cy="8" r="3.5" fill="${INK}"/><path d="M0 8 v8" stroke="${INK}" stroke-width="3"/>`,
    paper: () => `<path d="M-16 -24 H10 L18 -16 V24 H-16Z" fill="#fff" ${OS}/><path d="M10 -24 V-16 H18" fill="none" stroke="${INK}" stroke-width="1.6"/><path d="M-10 -10 H10 M-10 -2 H12 M-10 6 H8 M-10 14 H12" stroke="#B0BEC5" stroke-width="2"/>`,
    bridge: () => `<path d="M-28 6 H28" stroke="${INK}" stroke-width="4"/><path d="M-24 6 Q0 -30 24 6" fill="none" stroke="#B5651D" stroke-width="4"/>${[-16, -8, 0, 8, 16].map(x => `<path d="M${x} 6 V${-14 + Math.abs(x) * 0.9}" stroke="#B5651D" stroke-width="2"/>`).join('')}<path d="M-24 6 V20 M24 6 V20" stroke="${INK}" stroke-width="4"/><path d="M-30 20 h60" stroke="#7FB3E8" stroke-width="3"/>`,
    ship: () => `<path d="M-28 4 H28 L20 18 H-22Z" fill="#5C7FA8" ${OS}/><rect x="-12" y="-10" width="22" height="14" fill="#fff" ${OS}/><rect x="0" y="-22" width="6" height="12" fill="#D64545" ${OS}/><path d="M-30 22 q8 -4 15 0 t15 0 t15 0 t15 0" fill="none" stroke="#7FB3E8" stroke-width="2.4"/>`,
    plane: () => `<path d="M-28 2 C-28 -4 20 -6 26 -2 C28 0 26 4 20 4 L-24 6Z" fill="#DCE8FB" ${OS}/><path d="M-6 -2 L-16 -22 H-8 L8 -2Z M-6 4 L-14 22 H-6 L8 4Z M-24 0 L-30 -12 H-24 L-16 -1Z" fill="#9AB3D6" ${OS}/>`,
    battery: () => `<rect x="-14" y="-20" width="28" height="44" rx="4" fill="#F3BF69" ${OS}/><rect x="-6" y="-26" width="12" height="6" rx="1" fill="#9AA8B8" ${OS}/><path d="M-6 -6 h12 M0 -12 v12 M-6 12 h12" stroke="${INK}" stroke-width="2.4"/>`,
    egg: () => `<path d="M0 -24 C16 -24 20 4 18 10 C16 22 -16 22 -18 10 C-20 4 -16 -24 0 -24Z" fill="#FFF4E0" ${OS}/>`,
    statue: () => `<rect x="-18" y="14" width="36" height="12" fill="#D7D2C8" ${OS}/><circle cx="0" cy="-18" r="7" fill="#ECE8E0" ${OS}/><path d="M-8 -10 H8 L10 14 H-10Z" fill="#ECE8E0" ${OS}/><path d="M-8 -6 L-16 6 M8 -6 L16 -14" stroke="${INK}" stroke-width="3" stroke-linecap="round"/>`,
    candle: () => `<rect x="-8" y="-8" width="16" height="32" rx="2" fill="#FFF4D6" ${OS}/><path d="M0 -8 v-4" stroke="${INK}" stroke-width="2"/><path d="M0 -28 C8 -18 6 -12 0 -12 C-6 -12 -8 -18 0 -28Z" fill="#F3BF69" stroke="#F08A4B" stroke-width="1.5"/>`,
    match: () => `<path d="M-20 22 L14 -12" stroke="#C9A66B" stroke-width="5" stroke-linecap="round"/><circle cx="16" cy="-14" r="5" fill="#D64545"/><path d="M18 -18 C30 -30 22 -36 20 -40 C14 -32 10 -26 18 -18Z" fill="#F3BF69" stroke="#F08A4B" stroke-width="1.5"/>`,
    pan: () => `<path d="M-26 -4 H14 V8 Q14 18 4 18 H-16 Q-26 18 -26 8Z" fill="#9AA8B8" ${OS}/><path d="M14 0 H30" stroke="#4A4A4A" stroke-width="6" stroke-linecap="round"/><path d="M-20 -10 q3 -6 0 -12 M-8 -10 q3 -6 0 -12 M4 -10 q3 -6 0 -12" fill="none" stroke="#B0BEC5" stroke-width="2"/>`,
    coin: () => `<circle cx="0" cy="0" r="20" fill="#D9A066" ${OS}/><circle cx="0" cy="0" r="14" fill="none" stroke="#9E6B32" stroke-width="2"/><path d="M-4 -6 h8 M0 -6 v12" stroke="#9E6B32" stroke-width="2.4"/>`,
    ring: () => `<circle cx="0" cy="6" r="18" fill="none" stroke="#F3BF69" stroke-width="6"/><circle cx="0" cy="6" r="18" fill="none" stroke="${INK}" stroke-width="1"/><path d="M-8 -14 L0 -24 L8 -14 L0 -8Z" fill="#BFE6FF" ${OS}/>`,
    spoon: () => `<ellipse cx="-10" cy="-12" rx="7" ry="11" fill="#CFD8DC" ${OS}/><path d="M-10 -1 V26" stroke="#90A4AE" stroke-width="4" stroke-linecap="round"/><path d="M8 -24 V26 M4 -24 V-12 Q8 -6 12 -12 V-24" fill="none" stroke="#90A4AE" stroke-width="3" stroke-linecap="round"/>`,
    can: () => `<rect x="-16" y="-20" width="32" height="42" fill="#CFD8DC" ${OS}/><ellipse cx="0" cy="-20" rx="16" ry="5" fill="#ECEFF1" ${OS}/><rect x="-16" y="-8" width="32" height="18" fill="#E57373"/><path d="M-6 -2 l10 10" stroke="#8D4A17" stroke-width="3"/>`,
    bike: () => `<circle cx="-16" cy="10" r="12" fill="none" stroke="${INK}" stroke-width="2.4"/><circle cx="18" cy="10" r="12" fill="none" stroke="${INK}" stroke-width="2.4"/><path d="M-16 10 L-4 -10 H14 L18 10 M-4 -10 L2 10 L14 -10 M-6 -16 H2 M14 -10 L12 -18 H20" fill="none" stroke="#D64545" stroke-width="3" stroke-linejoin="round"/>`,
    hammer: () => `<rect x="-22" y="-22" width="30" height="14" rx="2" fill="#9AA8B8" ${OS}/><path d="M-6 -8 L18 24" stroke="#8B5A2B" stroke-width="6" stroke-linecap="round"/>`,
    pencil: () => `<path d="M-24 18 L14 -20 L22 -12 L-16 26Z" fill="#F3BF69" ${OS}/><path d="M-24 18 L-28 30 L-16 26Z" fill="#FFE0B2" ${OS}/><path d="M-27 27 l-1 3 l3 -1Z" fill="#4A4A4A"/>`,
    bulb: () => `<path d="M0 -26 C16 -26 20 -8 10 2 C6 6 6 10 6 12 H-6 C-6 10 -6 6 -10 2 C-20 -8 -16 -26 0 -26Z" fill="#FFF3B0" ${OS}/><rect x="-7" y="12" width="14" height="12" fill="#9AA8B8" ${OS}/><path d="M-4 4 L-2 -8 L2 -2 L4 -12" fill="none" stroke="#F08A4B" stroke-width="1.8"/>`,
    soap: () => `<rect x="-22" y="-6" width="44" height="24" rx="10" fill="#C5E1F5" ${OS}/><circle cx="-12" cy="-14" r="6" fill="#fff" ${OS}/><circle cx="2" cy="-18" r="4" fill="#fff" ${OS}/><circle cx="14" cy="-12" r="5" fill="#fff" ${OS}/>`,
    lemon: () => `<path d="M-24 0 C-20 -18 20 -18 24 0 C20 18 -20 18 -24 0Z" fill="#F7E15A" ${OS}/><path d="M-24 0 l-5 0 M24 0 l5 0" stroke="${INK}" stroke-width="2"/><path d="M-10 -4 q10 -6 20 0" fill="none" stroke="#E3C93A" stroke-width="2"/>`,
    jug: () => `<path d="M-14 -22 H14 L18 22 H-18Z" fill="#E6F4FF" ${OS}/><path d="M-16 0 H16 L18 22 H-18Z" fill="#9BC5F2"/><path d="M-18 22 H18 L14 -22 H-14 L-18 22" fill="none" stroke="${INK}" stroke-width="2"/><path d="M16 -14 Q30 -10 18 8" fill="none" stroke="${INK}" stroke-width="2.4"/><path d="M-14 -22 L-20 -28" stroke="${INK}" stroke-width="2"/>`,
    track: () => `<rect x="-28" y="-16" width="56" height="32" rx="16" fill="#E57A5B" ${OS}/><rect x="-18" y="-7" width="36" height="14" rx="7" fill="#6CC070" ${OS}/><path d="M-26 0 a14 14 0 0 1 4 -10" fill="none" stroke="#fff" stroke-width="1.4"/>`,
    stomach: () => `<path d="M-6 -26 V-14 C-26 -12 -28 16 -6 22 C12 26 26 14 20 -4 C16 -14 6 -12 4 -20 V-26" fill="#F7A8A8" ${OS}/><path d="M4 22 q4 6 0 8" fill="none" stroke="${INK}" stroke-width="2"/>`,
    pylon: () => `<path d="M0 -28 L-14 26 M0 -28 L14 26 M-9 6 H9 M-6 -6 H6 M-12 -18 H12 M-14 26 L9 6 M14 26 L-9 6" fill="none" stroke="${INK}" stroke-width="2"/><path d="M-12 -18 Q-30 -10 -34 -12 M12 -18 Q30 -10 34 -12" fill="none" stroke="#7A8796" stroke-width="1.4"/>`,
    school: () => `<rect x="-26" y="-6" width="52" height="30" fill="#F2D49B" ${OS}/><path d="M-30 -6 L0 -24 L30 -6Z" fill="#D64545" ${OS}/><rect x="-6" y="8" width="12" height="16" fill="#8B5A2B" ${OS}/><rect x="-20" y="2" width="9" height="8" fill="#BFE6FF" ${OS}/><rect x="11" y="2" width="9" height="8" fill="#BFE6FF" ${OS}/><path d="M0 -24 V-34 H10 V-30 H0" fill="#3B7DD8" stroke="${INK}" stroke-width="1.4"/>`,
    house: () => `<rect x="-20" y="-4" width="40" height="28" fill="#FFF4D6" ${OS}/><path d="M-26 -2 L0 -24 L26 -2Z" fill="#B5651D" ${OS}/><rect x="-6" y="8" width="12" height="16" fill="#8B5A2B" ${OS}/><rect x="-16" y="2" width="8" height="8" fill="#BFE6FF" ${OS}/>`,
    bus: () => `<rect x="-28" y="-18" width="56" height="34" rx="6" fill="#F3BF69" ${OS}/><rect x="-22" y="-12" width="12" height="11" fill="#BFE6FF" ${OS}/><rect x="-6" y="-12" width="12" height="11" fill="#BFE6FF" ${OS}/><rect x="10" y="-12" width="12" height="11" fill="#BFE6FF" ${OS}/><circle cx="-16" cy="18" r="6" fill="${INK}"/><circle cx="16" cy="18" r="6" fill="${INK}"/>`,
    train: () => `<rect x="-28" y="-20" width="44" height="34" rx="4" fill="#3B7DD8" ${OS}/><path d="M16 -20 H22 Q30 -20 30 -8 V14 H16Z" fill="#3B7DD8" ${OS}/><rect x="-22" y="-14" width="14" height="10" fill="#BFE6FF" ${OS}/><rect x="-2" y="-14" width="14" height="10" fill="#BFE6FF" ${OS}/><circle cx="-16" cy="18" r="6" fill="${INK}"/><circle cx="12" cy="18" r="6" fill="${INK}"/><path d="M-32 26 H32" stroke="#7A8796" stroke-width="3"/>`,
    shirt: () => `<path d="M-10 -24 L-28 -14 L-22 0 L-14 -4 V24 H14 V-4 L22 0 L28 -14 L10 -24 Q0 -16 -10 -24Z" fill="#7FB3E8" ${OS}/>`,
    shoe: () => `<path d="M-28 12 V-4 Q-28 -10 -20 -10 L-6 -10 L4 2 Q20 4 28 10 V18 H-28Z" fill="#B5651D" ${OS}/><path d="M-28 18 H28" stroke="${INK}" stroke-width="4"/><path d="M-12 -6 l6 6 M-6 -8 l6 6" stroke="#fff" stroke-width="2"/>`,
    cake: () => `<rect x="-24" y="-2" width="48" height="24" rx="3" fill="#F7C6C6" ${OS}/><path d="M-24 4 q6 6 12 0 t12 0 t12 0 t12 0" fill="none" stroke="#fff" stroke-width="3"/>${[-12, 0, 12].map(x => `<rect x="${x - 2}" y="-16" width="4" height="14" fill="#7FB3E8" ${OS}/><path d="M${x} -26 C${x + 5} -20 ${x + 4} -17 ${x} -17 C${x - 4} -17 ${x - 5} -20 ${x} -26Z" fill="#F3BF69"/>`).join('')}`,
    gift: () => `<rect x="-22" y="-8" width="44" height="32" fill="#D64545" ${OS}/><rect x="-26" y="-16" width="52" height="10" fill="#E57373" ${OS}/><path d="M0 -16 V24" stroke="#F3BF69" stroke-width="6"/><path d="M0 -16 C-14 -32 -22 -18 0 -16 C14 -32 22 -18 0 -16" fill="none" stroke="#F3BF69" stroke-width="3"/>`,
    fireworks: () => [[-12, -8, '#D64545'], [14, -14, '#F3BF69'], [4, 12, '#3B7DD8']].map(([x, y, c]) => [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const a = i * Math.PI / 4; return `<path d="M${x + 4 * Math.cos(a)} ${y + 4 * Math.sin(a)} L${x + 13 * Math.cos(a)} ${y + 13 * Math.sin(a)}" stroke="${c}" stroke-width="2.4" stroke-linecap="round"/>`; }).join('')).join(''),
    football: () => `<circle cx="0" cy="0" r="22" fill="#fff" ${OS}/><path d="M0 -8 L8 -2 L5 8 L-5 8 L-8 -2Z" fill="${INK}"/><path d="M0 -8 V-22 M8 -2 L20 -8 M5 8 L12 18 M-5 8 L-12 18 M-8 -2 L-20 -8" stroke="${INK}" stroke-width="1.6"/>`,
    medal: () => `<path d="M-10 -28 L-4 -6 M10 -28 L4 -6" stroke="#3B7DD8" stroke-width="6"/><circle cx="0" cy="8" r="16" fill="#F3BF69" ${OS}/><path d="M0 0 l2.4 5 5.4 .6 -4 3.6 1.2 5.4 -5 -2.8 -5 2.8 1.2 -5.4 -4 -3.6 5.4 -.6Z" fill="#E0A445"/>`,
    laptop: () => `<rect x="-22" y="-20" width="44" height="30" rx="3" fill="#DCE8FB" ${OS}/><rect x="-18" y="-16" width="36" height="22" fill="#7FB3E8"/><path d="M-30 12 H30 L26 20 H-26Z" fill="#9AA8B8" ${OS}/>`,
    camera: () => `<rect x="-26" y="-14" width="52" height="34" rx="5" fill="#4A4A4A" ${OS}/><rect x="-10" y="-22" width="20" height="9" rx="2" fill="#4A4A4A" ${OS}/><circle cx="0" cy="3" r="12" fill="#7FB3E8" ${OS}/><circle cx="0" cy="3" r="5" fill="${INK}"/>`,
    newspaper: () => `<rect x="-24" y="-22" width="48" height="46" fill="#fff" ${OS}/><rect x="-18" y="-16" width="36" height="8" fill="#4A4A4A"/><rect x="-18" y="-4" width="16" height="14" fill="#B0BEC5"/><path d="M2 -2 H18 M2 4 H18 M2 10 H18 M-18 16 H18" stroke="#90A4AE" stroke-width="2"/>`,
    letter: () => `<rect x="-26" y="-16" width="52" height="34" fill="#fff" ${OS}/><path d="M-26 -16 L0 4 L26 -16" fill="none" stroke="${INK}" stroke-width="2"/><rect x="14" y="-12" width="8" height="8" fill="#D64545"/>`,
    robot: () => `<rect x="-16" y="-22" width="32" height="22" rx="4" fill="#B0BEC5" ${OS}/><circle cx="-7" cy="-12" r="4" fill="#3B7DD8"/><circle cx="7" cy="-12" r="4" fill="#3B7DD8"/><path d="M0 -22 V-30" stroke="${INK}" stroke-width="2"/><circle cx="0" cy="-31" r="3" fill="#D64545"/><rect x="-14" y="2" width="28" height="22" rx="3" fill="#90A4AE" ${OS}/><path d="M-14 8 H-24 M14 8 H24" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`,
    map: () => `<path d="M-28 -18 L-10 -24 L10 -18 L28 -24 V18 L10 24 L-10 18 L-28 24Z" fill="#E8F5E9" ${OS}/><path d="M-10 -24 V18 M10 -18 V24" stroke="${INK}" stroke-width="1.4"/><path d="M-20 8 Q-8 -8 2 2 T20 -10" fill="none" stroke="#D64545" stroke-width="2.4" stroke-dasharray="4 3"/>`,
    bin: () => `<path d="M-18 -14 H18 L14 24 H-14Z" fill="#4CAF50" ${OS}/><rect x="-22" y="-20" width="44" height="7" rx="2" fill="#388E3C" ${OS}/><path d="M-6 -2 l6 -8 l6 8 M6 -2 l-2 8 M-6 -2 l2 8 M-4 10 h8" fill="none" stroke="#fff" stroke-width="2"/>`,
    tent: () => `<path d="M-30 22 L0 -24 L30 22Z" fill="#F08A4B" ${OS}/><path d="M0 -24 L-8 22 H8Z" fill="#C0622B" ${OS}/><path d="M-34 22 H34" stroke="#5E8A33" stroke-width="3"/>`,
    flag: () => `<path d="M-18 -26 V26" stroke="${INK}" stroke-width="3"/><path d="M-18 -24 H22 L16 -12 L22 0 H-18Z" fill="#D64545" ${OS}/>`,
    family: () => [[-20, 0, 1], [0, -4, 1.15], [20, 6, 0.8]].map(([x, y, k]) => `<g transform="translate(${x} ${y}) scale(${k * 0.7})"><circle cx="0" cy="-26" r="10" fill="#FFD8B5" ${OS}/><path d="M-12 30 V-4 C-12 -14 12 -14 12 -4 V30" fill="${['#3B7DD8', '#D64545', '#4CAF50'][Math.round(x / 20) + 1]}" ${OS}/></g>`).join(''),
    guitar: () => `<path d="M-2 4 C-14 -6 -28 2 -24 14 C-28 24 -14 32 -6 24 C2 30 12 22 6 12 C12 6 8 -2 -2 4Z" fill="#D9A066" ${OS}/><circle cx="-10" cy="14" r="4" fill="${INK}"/><path d="M0 6 L24 -20" stroke="#8B5A2B" stroke-width="5"/><rect x="20" y="-28" width="10" height="10" rx="2" fill="#8B5A2B" ${OS}/>`,
    music: () => `<path d="M-14 16 V-18 L18 -26 V8" fill="none" stroke="${INK}" stroke-width="3"/><ellipse cx="-19" cy="17" rx="7" ry="5" fill="${INK}"/><ellipse cx="13" cy="9" rx="7" ry="5" fill="${INK}"/><path d="M-14 -10 L18 -18" stroke="${INK}" stroke-width="3"/>`,
    speech: () => `<path d="M-26 -20 H18 Q24 -20 24 -14 V4 Q24 10 18 10 H-4 L-14 22 V10 H-20 Q-26 10 -26 4Z" fill="#fff" ${OS}/><path d="M-16 -10 H14 M-16 -2 H6" stroke="#90A4AE" stroke-width="2.4"/><path d="M4 -4 H28 Q32 -4 32 0 V14 Q32 18 28 18 H24 V26 L16 18 H4 Q0 18 0 14 V0 Q0 -4 4 -4Z" fill="#DCE8FB" ${OS}/>`,
    city: () => `<rect x="-28" y="-6" width="14" height="30" fill="#9FB3CC" ${OS}/><rect x="-12" y="-24" width="16" height="48" fill="#7FB3E8" ${OS}/><rect x="6" y="-12" width="12" height="36" fill="#B0BEC5" ${OS}/><rect x="18" y="2" width="12" height="22" fill="#9FB3CC" ${OS}/>${[-18, -12, -6, 0, 6].map(y => `<path d="M-8 ${y} h8" stroke="#fff" stroke-width="2"/>`).join('')}`,
    palette: () => `<path d="M0 -24 C22 -24 30 -6 24 6 C20 14 10 10 8 16 C6 24 -4 26 -14 22 C-28 16 -30 -4 -20 -16 C-14 -22 -8 -24 0 -24Z" fill="#F2D49B" ${OS}/>${[[-12, -10, '#D64545'], [0, -14, '#3B7DD8'], [12, -8, '#F3BF69'], [-16, 4, '#4CAF50']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="4.5" fill="${c}"/>`).join('')}<circle cx="4" cy="8" r="4" fill="#fff" ${OS}/>`,
    river: () => `<path d="M-30 -20 C-10 -14 -20 0 0 4 C20 8 10 20 30 24" fill="none" stroke="#4F8FD8" stroke-width="12" stroke-linecap="round"/><path d="M-30 -20 C-10 -14 -20 0 0 4 C20 8 10 20 30 24" fill="none" stroke="#9BC5F2" stroke-width="4" stroke-dasharray="6 8"/>`,
    rice: () => `<path d="M-28 -2 H28 C26 18 14 26 0 26 C-14 26 -26 18 -28 -2Z" fill="#E3F2FD" ${OS}/><path d="M-26 -2 C-22 -16 22 -16 26 -2Z" fill="#fff" ${OS}/>${[-14, -6, 2, 10, -10, 6].map((x, i) => `<ellipse cx="${x}" cy="${-6 - (i % 2) * 4}" rx="2.4" ry="1.3" fill="#E0E0E0"/>`).join('')}`,
    potato: () => `<path d="M-24 4 C-26 -14 -4 -20 10 -16 C26 -12 30 4 20 14 C10 24 -20 22 -24 4Z" fill="#C9A66B" ${OS}/>${[[-10, -4], [4, -8], [12, 6], [-4, 10]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="1.8" fill="#8B6B3E"/>`).join('')}`,
    beans: () => [[-14, -6], [2, -10], [16, -2], [-6, 8], [10, 12], [-18, 12]].map(([x, y], i) => `<path d="M${x - 8} ${y} C${x - 8} ${y - 8} ${x + 8} ${y - 8} ${x + 8} ${y} C${x + 8} ${y + 4} ${x + 2} ${y + 2} ${x} ${y + 6} C${x - 2} ${y + 2} ${x - 8} ${y + 4} ${x - 8} ${y}Z" fill="${i % 2 ? '#8D4A2B' : '#A0522D'}" ${OS}/>`).join(''),
    meat: () => `<path d="M-6 -22 C16 -26 30 -10 24 6 C18 22 -4 22 -12 12 L-24 22 L-30 16 L-20 6 C-28 -6 -22 -18 -6 -22Z" fill="#C0604A" ${OS}/><path d="M-6 -10 C4 -14 14 -8 12 2" fill="none" stroke="#F4B5A8" stroke-width="3"/><circle cx="-27" cy="20" r="4" fill="#fff" ${OS}/>`,
    cheese: () => `<path d="M-28 16 V-2 L18 -20 L28 -8 V16Z" fill="#F7D35A" ${OS}/><path d="M-28 -2 L28 -8" stroke="${INK}" stroke-width="1.6"/><circle cx="-10" cy="6" r="4" fill="#E0B43A"/><circle cx="10" cy="10" r="3" fill="#E0B43A"/><circle cx="16" cy="0" r="2.5" fill="#E0B43A"/>`,
    milk: () => `<path d="M-14 -14 L-8 -24 H8 L14 -14 V26 H-14Z" fill="#fff" ${OS}/><path d="M-14 -14 H14" stroke="${INK}" stroke-width="1.6"/><rect x="-14" y="0" width="28" height="12" fill="#7FB3E8"/>`,
    carrot: () => `<path d="M-4 -16 L4 -16 L0 30Z" fill="#F08A4B" ${OS}/><path d="M-8 -16 C-6 -22 -10 -28 -14 -30 M0 -16 V-32 M6 -16 C8 -22 12 -26 16 -28" fill="none" stroke="#4CAF50" stroke-width="3" stroke-linecap="round"/><path d="M-2 -4 h4 M-1 6 h3" stroke="#C0622B" stroke-width="1.6"/>`,
    strawberry: () => `<path d="M0 26 C-20 12 -24 -8 -12 -12 C-6 -14 -2 -12 0 -10 C2 -12 6 -14 12 -12 C24 -8 20 12 0 26Z" fill="#E53935" ${OS}/><path d="M-12 -12 L-4 -18 L0 -24 L4 -18 L12 -12 L4 -12 L0 -16 L-4 -12Z" fill="#4CAF50" ${OS}/>${[[-8, -2], [4, -4], [-4, 8], [8, 6], [0, 16]].map(([x, y]) => `<ellipse cx="${x}" cy="${y}" rx="1.2" ry="2" fill="#FFE082"/>`).join('')}`,
    apple: () => `<path d="M0 -12 C-10 -20 -26 -14 -24 4 C-22 22 -8 28 0 22 C8 28 22 22 24 4 C26 -14 10 -20 0 -12Z" fill="#E53935" ${OS}/><path d="M0 -12 C0 -18 2 -22 6 -26" fill="none" stroke="#6D4C41" stroke-width="3"/><path d="M4 -20 C12 -26 18 -22 18 -18 C12 -16 8 -16 4 -20Z" fill="#4CAF50" ${OS}/>`,
    oil: () => `<path d="M-10 -26 H10 V-18 L16 -8 V26 H-16 V-8 L-10 -18Z" fill="#FFF3B0" ${OS}/><path d="M-16 4 H16 V26 H-16Z" fill="#F7D35A"/><path d="M-16 -8 H16 M-10 -18 H10" stroke="${INK}" stroke-width="1.4"/>`,
    cigarette: () => `<rect x="-28" y="4" width="44" height="8" fill="#fff" ${OS}/><rect x="16" y="4" width="10" height="8" fill="#F08A4B" ${OS}/><path d="M-28 6 h-4 v4 h4" fill="#D64545"/><path d="M-30 0 C-34 -8 -26 -12 -30 -20 C-34 -26 -28 -30 -30 -34" fill="none" stroke="#B0BEC5" stroke-width="2.4"/><path d="M-36 -24 L28 26 M28 -24 L-36 26" stroke="#D64545" stroke-width="0" />`,
    plate: () => `<circle cx="0" cy="0" r="26" fill="#fff" ${OS}/><path d="M0 0 V-22 A22 22 0 0 0 0 22Z" fill="#81C784"/><path d="M0 0 V-22 A22 22 0 0 1 22 0Z" fill="#F2D49B"/><path d="M0 0 H22 A22 22 0 0 1 0 22Z" fill="#E57373"/><circle cx="0" cy="0" r="22" fill="none" stroke="${INK}" stroke-width="1.4"/>`,
    bed: () => `<rect x="-28" y="0" width="56" height="12" fill="#7FB3E8" ${OS}/><rect x="-28" y="-10" width="16" height="10" rx="3" fill="#fff" ${OS}/><path d="M-30 -14 V24 M30 4 V24" stroke="${INK}" stroke-width="4"/><path d="M-8 -6 C4 -10 18 -8 26 -2 H-10Z" fill="#9FB3CC" ${OS}/>`,
    tablet: () => `<circle cx="0" cy="0" r="20" fill="#fff" ${OS}/><path d="M-14 0 H14" stroke="#B0BEC5" stroke-width="3"/>${[[-8, -10], [6, -12], [10, 8], [-10, 10]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="2" fill="#9BC5F2"/>`).join('')}`,
  };
  // vfig: a still from a Science 7–9 lesson video (tools/video_figs.py), fetched once and drawn inline so it uses the page font
  const VSRC = (typeof document !== 'undefined' && document.currentScript && document.currentScript.src) || '', VBASE = /figures6\.js/.test(VSRC) ? VSRC.replace(/figures6\.js.*$/, '') : '';   // the site root, also from /library/
  const VF = {}, VT = {}, vget = (f, n) => fetch(`${VBASE}library/vfig/${f}.svg`).then(r => r.ok ? r.text() : Promise.reject(r.status)).catch(() => n ? new Promise(ok => setTimeout(ok, 1500)).then(() => vget(f, n - 1)) : ''),
    vload = f => VF[f] = VF[f] || vget(f, 3).then(t => { if (t) VT[f] = t; else delete VF[f]; return t; }),   // a weak connection: asked again, and never kept as an empty box (FIG-RETRY-01)
    vfill = n => { const f = n.getAttribute('data-f'); n.removeAttribute('data-f'); if (!/^sc\d\/[0-9a-f]{12}$/.test(f || '')) return;
    vload(f).then(t => { if (t.startsWith('<svg')) { n.innerHTML = t; return; }   // still nothing: it waits 5 s, or until the network is back
      const again = () => { clearTimeout(w); removeEventListener('online', again); n.setAttribute('data-f', f); }, w = setTimeout(again, 5000); addEventListener('online', again); }); };
  // on a phone a drawing of 480 units is about 300 px wide and its words 7 to 9 px: words under 11 px grow towards 11.5, as far as they meet no word, line or edge; styles.css shows that on a narrow screen only, so print and a phone on its side keep the drawing (PHONE-WORDS-01)
  const PICS = '.fig:not(.graph):not(.camscene)>svg,.fig>.vfig>svg';   // a graph to plot and a moving scene have sizes of their own
  const fonts = () => Promise.all(['400 9px Figtree', '700 9px Figtree'].map(f => document.fonts.load(f).catch(() => 0))).then(() => document.fonts.ready);   // by name too: an older Safari says "ready" when a font has only just been asked for
  const laid = typeof ResizeObserver === 'function' && new ResizeObserver(es => { if (matchMedia('(max-width:640px)').matches) fonts().then(() => enlarge(es.filter(e => e.contentRect.width))); });
  function enlarge(es) {   // measured first, then set: one layout. Many pictures at once: a pause after 40 ms. A browser that cannot measure keeps the small words
    const t0 = Date.now(), big = []; while (es.length && Date.now() - t0 < 40) try { big.push(...grow(es.shift().target)); } catch (x) { }
    big.forEach(([t, m]) => t.style.setProperty('--big', m)); if (es.length) setTimeout(enlarge, 0, es);
  }
  const outline = e => { const n = a => e[a].baseVal.value, t = e.tagName, p = new Path2D(t === 'path' ? e.getAttribute('d') : e.points ? `M${e.getAttribute('points')}${t === 'polygon' ? 'Z' : ''}` : '');
    if (t === 'line') { p.moveTo(n('x1'), n('y1')); p.lineTo(n('x2'), n('y2')); } else if (t === 'rect') p.rect(n('x'), n('y'), n('width'), n('height')); else if (e.cx) p.ellipse(n('cx'), n('cy'), n(e.r ? 'r' : 'rx'), n(e.r ? 'r' : 'ry'), 0, 0, 7); return p; };
  const far = (B, x, y) => Math.max(B[0] - x, B[1] - y, x - B[2], y - B[3]);   // from a box [left, top, right, bottom] to a point outside it
  let pen;
  function grow(v) {
    const S = v.getScreenCTM(), k = S.a, q = v.viewBox.baseVal, wide = Math.ceil(q.width * k), high = Math.ceil(q.height * k), home = v.createSVGMatrix().scale(k).translate(-q.x, -q.y).multiply(S.inverse()), on = e => home.multiply(e.getScreenCTM());   // on: from the units of e to px of the picture
    const box = (m, x, y, w, h) => { const X = m.a * (x + w / 2) + m.c * (y + h / 2) + m.e, Y = m.b * (x + w / 2) + m.d * (y + h / 2) + m.f, W = (Math.abs(m.a) * w + Math.abs(m.c) * h) / 2, H = (Math.abs(m.b) * w + Math.abs(m.d) * h) / 2; return [X - W, Y - H, X + W, Y + H]; };
    const texts = [...v.querySelectorAll('text')].filter(t => t.textContent.trim() && !t.closest('defs,.lab')), words = []; texts.forEach(t => t.style.removeProperty('--big'));   // .lab: a label of the learner lies on the drawing and keeps its size
    pen = pen || document.createElement('canvas').getContext('2d', { willReadFrequently: true });
    texts.forEach(t => { const m = on(t), b = t.getBBox(), c = getComputedStyle(t), z = parseFloat(c.fontSize), px = z * Math.hypot(m.a, m.b), s = t.textContent; pen.font = `${c.fontStyle} ${c.fontWeight} 100px ${c.fontFamily}`;
      const g = pen.measureText(s), up = g.actualBoundingBoxAscent, B = box(m, b.x, b.y + (g.fontBoundingBoxAscent - up) * z / 100, b.width, (up + g.actualBoundingBoxDescent) * z / 100);   // the letters without the air over and under them
      const [x, y] = box(m, Math.max(b.x, Math.min(b.x + b.width, +t.getAttribute('x') || 0)), b.y + b.height / 2, 0, 0), u = words.find(u => !u.num && Math.abs(u.px - px) < .1 && Math.abs(u.x - x) < 1 && Math.abs(u.end - y) < 1.45 * px);   // u: the line above, when this is the next line of a sentence
      if (u) { u.T.push([t, m]); u.L.push(B); u.end = y; u.B = u.B.map((n, i) => i < 2 ? Math.min(n, B[i]) : Math.max(n, B[i])); }
      else words.push({ T: [[t, m]], L: [B], B, x, y, end: y, px, num: /[a-z\d]/i.test(s) && !/[a-z]{3}/i.test(s), art: t.closest('.art') }); });
    const small = words.filter(w => w.px < 11 && !w.art); if (!small.length) return [];   // the letters in a library drawing belong to the drawing
    pen.canvas.width = wide; pen.canvas.height = high;   // all outlines on one small canvas, each in a colour of its own: asking a curve for its points takes up to 50 times as long
    v.querySelectorAll('path,line,rect,circle,ellipse,polygon,polyline').forEach((e, i) => { if (e.closest('defs,clipPath,.scbg')) return; const c = getComputedStyle(e), m = on(e), w = c.stroke === 'none' ? 0 : parseFloat(c.strokeWidth);
      if (w < 1 && (c.fill === 'none' || c.fillOpacity < 1 || e.tagName === 'line')) return;   // the white ground of a word, a shadow, the hairlines of a grid
      const p = outline(e);
      [c.markerStart, c.markerEnd].forEach((k, i) => { if (/url/.test(k)) { const q = e.getPointAtLength(i * e.getTotalLength()); p.moveTo(q.x + 3 * w, q.y); p.arc(q.x, q.y, 3 * w, 0, 7); } });   // the head of an arrow is wider than its line
      pen.setTransform(m); pen.strokeStyle = `rgb(${i % 51 * 5},${Math.floor(i / 51) % 51 * 5},0)`; pen.lineWidth = Math.max(1 / Math.hypot(m.a, m.b), w); pen.stroke(p); });
    const ink = pen.getImageData(0, 0, wide, high).data;
    words.forEach(w => { const [l, t, r, b] = w.N = w.B; w.H = [(w.x - l) / (r - l), 0, 1]; w.mid = (w.y + w.end) / 2; w.V = [(w.mid - t) / (b - t), 0, 1]; });   // a word grows from its anchor and the middle of its lines; where that is shut, away from a side
    small.forEach(w => { const B = w.B, z = 11.5 / w.px - 1, a = z * (B[2] - B[0]) + 4, b = z * (B[3] - B[1]) + 4, o = w.T[0][0].viewportElement, own = new Set(); w.P = []; w.D = 0; w.G = [4, 3, 4, 3];
      for (let j = Math.max(0, Math.floor(B[1] - b)); j < Math.min(high, B[3] + b); j++) for (let i = Math.max(0, Math.floor(B[0] - a)); i < Math.min(wide, B[2] + a); i++) { const n = (j * wide + i) * 4; if (ink[n + 3] < 61) continue;
        const x = i + .5, y = j + .5, D = [B[0] - x, B[1] - y, x - B[2], y - B[3]], d = Math.max(...D), e = Math.round(ink[n] / 5) + 51 * Math.round(ink[n + 1] / 5); w.P.push([x, y, d, e]);
        if (w.L.some(l => far(l, x, y) < -.5)) { own.add(e); w.D = Math.max(w.D, -d); } else if (D.filter(n => n > 0).length < 2) { const side = D.indexOf(d); w.G[side] = Math.min(w.G[side], d); } }   // own, D: the lines that run through the word, and how deep; G: the room at each of its sides
      w.P.forEach(p => { p[3] = own.has(p[3]); });
      w.O = words.filter(o => o !== w).map(o => [o, Math.max(0, o.B[0] - B[2], B[0] - o.B[2]), Math.max(o.B[1] - B[3], B[1] - o.B[3]), o.num && w.num ? 2 : 5]);   // two words in a row stand further apart than two numbers
      w.E = (o === v ? [0, 0, wide, high] : box(on(o.parentNode), ...['x', 'y', 'width', 'height'].map(a => o[a].baseVal.value))).map((x, i) => i < 2 ? Math.min(x + 1, B[i]) - .01 : Math.max(x - 1, B[i]) + .01); });
    // g: the gap that stays, or the smaller one that was there. A line that runs through a word already may do so, but not deeper
    const free = (w, N, s, g) => { const G = N.map((n, i) => n + (i < 2 ? -1 : 1) * Math.min(i % 2 ? g : g + 1, w.G[i])); return Math.abs(N[0] + w.H[0] * (N[2] - N[0]) - w.x) < 12 && Math.abs(N[1] + w.V[0] * (N[3] - N[1]) - w.mid) < 12   // it stays within a letter of its place
      && N[0] >= w.E[0] && N[1] >= w.E[1] && N[2] <= w.E[2] && N[3] <= w.E[3]
      && !w.O.some(([o, x, y, e]) => { const X = Math.min(y < 0 ? g + e : g, x) - .01, Y = Math.max(0, Math.min(g, y)) - .01; return N[0] < o.N[2] + X && o.N[0] < N[2] + X && N[1] < o.N[3] + Y && o.N[1] < N[3] + Y; })
      && !w.P.some(([x, y, d, own]) => own ? far(N, x, y) < -s * w.D - .5 : far(G, x, y) < -.01 && far(N, x, y) < d - .01); };
    const place = (w, s, g) => { const [l, t, r, b] = w.N, x = s * (w.B[2] - w.B[0]), y = s * (w.B[3] - w.B[1]); return w.V.flatMap(k => w.H.map(f => [l - (x - r + l) * f, t - (y - b + t) * k])).map(([c, d]) => [c, d, c + x, d + y]).find(N => free(w, N, s, g)); };
    const sets = []; small.forEach(w => { const mine = sets.filter(f => f.some(o => Math.abs(o.px - w.px) < .1 && (o.num && w.num || Math.abs(o.y - w.y) < 1))); mine.forEach(f => sets.splice(sets.indexOf(f), 1)); sets.push([w].concat(...mine)); });   // the numbers of a picture, a row of words: one size, or some of them look special
    for (let p = 4; p < 12; p += .5) for (const f of sets) { const s = p / f[0].px, was = f.map(w => w.N); if (f.end || s <= 1) continue;   // all of them step by step, so neighbours share the room; the last px only where a wide gap stays
      if (f.every(w => w.N = place(w, s, p > 10.5 ? 3 : 1))) f.s = s; else { f.end = 1; f.forEach((w, i) => { w.N = was[i]; }); } }
    return sets.filter(f => f.s).flatMap(f => f.flatMap(w => w.T.map(([t, m]) => { const M = on(t.parentNode).inverse().translate(w.N[0] - f.s * w.B[0], w.N[1] - f.s * w.B[1]).scale(f.s).multiply(m); return [t, `matrix(${[M.a, M.b, M.c, M.d, M.e, M.f]})`]; })));
  }
  // the attribute is watched too: a picture that waited is asked for although nothing else on the page changes, and only while it is on the page (FIG-RETRY-02)
  if (typeof MutationObserver === 'function' && typeof document !== 'undefined') new MutationObserver(() => { document.querySelectorAll('.vfig[data-f]').forEach(vfill); if (laid) document.querySelectorAll(PICS).forEach(v => laid.observe(v)); }).observe(document.documentElement, { childList: true, subtree: true, attributeFilter: ['data-f'] });
  F.vfig = (o = {}) => { const f = String(o.f || '').replace(/[^\w/]/g, ''), t = VT[f] || '';   // already loaded: drawn at once, so a printed page can measure it
    return { svg: t.startsWith('<svg') ? `<div class="vfig">${t}</div>` : `<div class="vfig" data-f="${f}"></div>`, a: {} }; };
  F.vfig.load = f => /^sc\d\/[0-9a-f]{12}$/.test(f || '') ? vload(f) : Promise.resolve('');
  F.sciCards = (o = {}) => {
    const C = o.cards || [], n = C.length, cols = o.cols || Math.min(n, 4), rows = Math.ceil(n / cols), top = o.title ? 34 : 8;
    const cw = (464 - (cols - 1) * 8) / cols, ch0 = (312 - top - (rows - 1) * 8) / rows, ch = C.some(c => c.icon) ? ch0 : Math.min(ch0, 120), small = ch < 140;
    const off = 0, Hh = C.some(c => c.icon) ? 320 : Math.ceil(top + rows * ch + (rows - 1) * 8 + 8);   // text-only cards: a shorter picture
    let s = o.title ? T(240, 24, o.title, { size: 16, bold: true }) : '';
    const tw = Math.max(10, Math.floor(cw / 8)), dw = Math.max(12, Math.floor(cw / 6.4));
    C.forEach((c, i) => { const x = 8 + (i % cols) * (cw + 8), y = top + off + Math.floor(i / cols) * (ch + 8), cx = x + cw / 2;
      const k = c.icon ? Math.max(1, Math.min(2.6, Math.min(cw, ch) / 110)) : 1, tall = (c.icon ? 60 * k : 0) + wrap(c.t, tw).length * 16 + (c.d ? wrap(c.d, dw).length * 14 + 4 : 0), iy = y + Math.max(small ? 30 : 34 * k, (ch - tall) / 2 + 28 * k);   // k: icons grow in big cards
      s += `<rect x="${x}" y="${y}" width="${cw}" height="${ch}" rx="12" fill="${c.ok === false ? '#FFF4F4' : c.ok ? '#F0FAF3' : SOFT}" stroke="${c.ok === false ? '#F3B6B6' : c.ok ? '#A5D6A7' : '#C9D4E3'}" stroke-width="1.5"/>`;
      const ic = c.icon && (ICON[c.icon] ? ICON[c.icon](cx, iy) : OBJ[c.icon] ? `<g transform="translate(${cx} ${iy})">${OBJ[c.icon]()}</g>` : LIFE[c.icon] ? `<g transform="translate(${cx} ${iy}) scale(.5)">${LIFE[c.icon]()}</g>` : '');   // a library icon, an everyday object or a living thing
      if (ic) s += k > 1 ? `<g transform="translate(${cx} ${iy}) scale(${k.toFixed(2)}) translate(${-cx} ${-iy})">${ic}</g>` : ic;
      if (c.ok != null) s += `<g transform="translate(${x + cw - 22} ${y + 22}) scale(.55) translate(${-(x + cw - 22)} ${-(y + 22)})">${ICON[c.ok ? 'tick' : 'cross'](x + cw - 22, y + 22)}</g>`;
      const ty = c.icon ? iy + 46 * k : iy - 12; s += lines(cx, ty, c.t, tw, { size: 13, bold: true });
      if (c.d) s += lines(cx, ty + 16 * wrap(c.t, tw).length + 2, c.d, dw, { size: 11, fill: GREY }); });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${Hh}"`).replace('height="320" rx="10"', `height="${Hh}" rx="10"`), a: {} };
  };

  // a cycle of steps round a circle, with a dot going round: o.steps = [...], o.title, o.centre
  F.sciCycle = (o = {}) => {
    const P = o.steps || [], n = P.length, cx = 240, cy = o.title ? 174 : 162, r = 112, rx = n > 5 ? 172 : 140;   // an ellipse, so long labels do not touch
    let s = (o.title ? T(240, 22, o.title, { size: 16, bold: true }) : '') + `<ellipse cx="${cx}" cy="${cy}" rx="${rx}" ry="${r}" fill="none" stroke="${BLUE}" stroke-width="2.4" class="sa a-flow"/>`;
    s += `<g transform="translate(${cx} ${cy}) scale(${rx / r} 1) translate(${-cx} ${-cy})"><g class="sa a-spin" style="--o:${cx}px ${cy}px;--t:${n * 1.6}s"><circle cx="${cx}" cy="${cy - r}" r="6" fill="${ORANGE}"/></g></g>`;
    if (o.centre) s += lines(cx, cy - 4, o.centre, 16, { size: 13, bold: true, fill: BLUE });
    P.forEach((t, i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / n, x = cx + rx * Math.cos(a), y = cy + r * Math.sin(a), L = wrap(t, 14), w = Math.max(...L.map(l => l.length)) * 6.6 + 18, h = L.length * 14 + 10;
      s += `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="${Math.min(13, h / 2)}" fill="#fff" stroke="${BLUE}" stroke-width="2"/><circle cx="${x - w / 2 + 12}" cy="${y - h / 2 - 5}" r="7" fill="#fff"/>` + T(x - w / 2 + 9, y - h / 2 - 2, String(i + 1), { size: 10, fill: ORANGE, bold: true, anchor: 'start' }) + lines(x, y - h / 2 + 17, t, 14, { size: 11.5, bold: true }); });
    return { svg: W(s), a: {} };
  };

  // steps in a row with arrows and a dot moving along: o.steps = [{icon, t}], o.title
  F.sciFlow = (o = {}) => {
    const P = o.steps || [], n = P.length, gap = 464 / n, y = o.title ? 150 : 130;
    let s = (o.title ? T(240, 26, o.title, { size: 16, bold: true }) : '') + `<line x1="${8 + gap / 2}" y1="${y}" x2="${8 + gap * (n - 0.5)}" y2="${y}" stroke="#C9D4E3" stroke-width="3"/>` +
      `<circle cx="${8 + gap / 2}" cy="${y}" r="6" fill="${ORANGE}" class="sa a-rise" style="--dx:${gap * (n - 1)}px;--dy:0px;--t:${n * 1.4}s"/>`;
    P.forEach((p, i) => { const x = 8 + gap * (i + 0.5);
      s += `<circle cx="${x}" cy="${y}" r="38" fill="#fff" stroke="${INK}" stroke-width="2"/>` + (ICON[p.icon] ? ICON[p.icon](x, y) : T(x, y + 9, i + 1, { size: 26, bold: true, fill: BLUE })) + lines(x, y + 62, p.t, Math.max(10, Math.floor(gap / 7.5)), { size: 12, bold: true });
      if (p.d) s += lines(x, y + 62 + 15 * wrap(p.t, Math.max(10, Math.floor(gap / 7.5))).length, p.d, Math.max(12, Math.floor(gap / 6.2)), { size: 10.5, fill: GREY });
      if (i < n - 1) s += arrow(x + 42, y, x + gap - 44, y, GREY); });
    return { svg: W(s), a: {} };
  };

  // fair test variables: o.change, o.measure, o.same (list), icons o.ic = [change, measure]
  F.sciVars = (o = {}) => {
    const col = (x, head, c, icon, items) => box(x, 40, 148, 270, '#fff', c) + `<rect x="${x}" y="40" width="148" height="34" rx="12" fill="${c}"/>` + T(x + 74, 62, head, { size: 13, bold: true, fill: '#fff' }) + (icon ? ICON[icon](x + 74, 124) : '') +
      items.map((t, i) => lines(x + 74, 186 + i * 34, t, 20, { size: 12 })).join('');
    let s = T(240, 26, o.title || 'Planning a fair test', { size: 16, bold: true });
    s += col(8, 'I change', BLUE, o.ic && o.ic[0], [o.change || '', '(independent variable)']) + col(166, 'I measure', ORANGE, o.ic && o.ic[1], [o.measure || '', '(dependent variable)']) + col(324, 'I keep the same', DGREEN, 'scales', (o.same || []).concat(['(control variables)']));
    return { svg: W(s), a: {} };
  };

  // accurate and precise: four targets with darts
  F.sciTargets = () => {
    const sets = [['accurate and precise', [[0, 0], [4, -3], [-3, 3], [2, 4]], true], ['precise, not accurate', [[30, -26], [34, -22], [27, -21], [32, -29]], false], ['accurate, not precise', [[-22, 8], [18, -20], [8, 24], [-12, -18]], false], ['neither', [[-34, 26], [22, 32], [36, -6], [-30, -30]], false]];
    let s = '';
    sets.forEach(([t, hits, best], i) => { const x = 62 + i * 118, y = 140;
      s += [52, 38, 24, 10].map((r, k) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${k % 2 ? '#fff' : (k === 3 ? RED : '#FDE2E2')}" stroke="${RED}" stroke-width="1.5"/>`).join('');
      hits.forEach(([dx, dy], k) => { s += `<g class="sa a-rise" style="--dx:0px;--dy:0px;--t:${3 + k * 0.3}s"><circle cx="${x + dx}" cy="${y + dy}" r="5" fill="${INK}"/></g>`; });
      s += lines(x, 222, t, 13, { size: 12, bold: true, fill: best ? DGREEN : INK }); });
    s += T(240, 34, 'Four students each measure the same thing four times', { size: 14, bold: true }) + T(240, 290, 'accurate = close to the true value  ·  precise = close to each other', { size: 12, fill: GREY });
    return { svg: W(s), a: {} };
  };

  // hazard symbols (red diamonds); o.only = list of keys to show; o.blank = letters A, B … instead of the names
  const HZ = {
    toxic: ['Acutely toxic', (x, y) => `<circle cx="${x}" cy="${y - 6}" r="12" fill="${INK}"/><rect x="${x - 7}" y="${y + 2}" width="14" height="8" fill="${INK}"/><circle cx="${x - 5}" cy="${y - 7}" r="3.5" fill="#fff"/><circle cx="${x + 5}" cy="${y - 7}" r="3.5" fill="#fff"/><path d="M${x - 16} ${y + 12} L${x + 16} ${y + 22} M${x + 16} ${y + 12} L${x - 16} ${y + 22}" stroke="${INK}" stroke-width="4"/>`],
    harmful: ['Moderate hazard', (x, y) => `<rect x="${x - 4}" y="${y - 18}" width="8" height="24" rx="3" fill="${INK}"/><circle cx="${x}" cy="${y + 14}" r="5" fill="${INK}"/>`],
    flammable: ['Flammable', (x, y) => `<path d="M${x - 2} ${y + 13} C${x - 18} ${y + 11} ${x - 19} ${y - 4} ${x - 9} ${y - 14} C${x - 9} ${y - 6} ${x - 6} ${y - 3} ${x - 3} ${y - 2} C${x - 4} ${y - 12} ${x + 1} ${y - 20} ${x + 7} ${y - 25} C${x + 6} ${y - 15} ${x + 17} ${y - 8} ${x + 16} ${y + 2} C${x + 16} ${y + 9} ${x + 10} ${y + 13} ${x - 2} ${y + 13}Z" fill="${INK}"/><path d="M${x + 1} ${y + 12} C${x - 7} ${y + 10} ${x - 6} ${y + 2} ${x + 1} ${y - 4} C${x + 3} ${y + 2} ${x + 8} ${y + 5} ${x + 6} ${y + 10}Z" fill="#fff"/><rect x="${x - 18}" y="${y + 16}" width="36" height="5" fill="${INK}"/>`],   // a flame with two tongues over a line (GHS02)
    corrosive: ['Corrosive', (x, y) => `<rect x="${x - 18}" y="${y - 20}" width="10" height="14" fill="${INK}" transform="rotate(30 ${x - 13} ${y - 13})"/><rect x="${x + 6}" y="${y - 20}" width="10" height="14" fill="${INK}" transform="rotate(-30 ${x + 11} ${y - 13})"/><circle cx="${x - 9}" cy="${y - 2}" r="2.5" fill="${INK}" class="sa a-rise" style="--dy:10px;--t:1.5s"/><circle cx="${x + 9}" cy="${y - 2}" r="2.5" fill="${INK}" class="sa a-rise" style="--dy:10px;--t:1.5s;animation-delay:.7s"/><path d="M${x - 24} ${y + 16} h9 l3 -5 l3 5 h5" stroke="${INK}" stroke-width="4" fill="none"/><path d="M${x + 3} ${y + 9} h8 M${x + 2} ${y + 12.4} h9 M${x + 2} ${y + 15.8} h9 M${x + 4} ${y + 19} h7" stroke="${INK}" stroke-width="2.4" stroke-linecap="round"/><rect x="${x + 9}" y="${y + 7.4}" width="12" height="13" rx="3" fill="${INK}"/>`],
    environment: ['Hazard to the environment', (x, y) => `<path d="M${x - 10} ${y + 16} V${y - 8} M${x - 10} ${y - 4} l-8 -10 M${x - 10} ${y} l7 -12" stroke="${INK}" stroke-width="3" fill="none"/><path d="M${x + 2} ${y + 12} q8 -10 16 0 q-8 10 -16 0Z M${x + 18} ${y + 12} l5 -5 v10Z" fill="${INK}"/><path d="M${x - 20} ${y + 20} h40" stroke="${INK}" stroke-width="3"/>`],
    health: ['Health hazard', (x, y) => `<circle cx="${x}" cy="${y - 14}" r="6" fill="${INK}"/><path d="M${x - 10} ${y + 20} V${y - 2} q10 -8 20 0 V${y + 20}Z" fill="${INK}"/><path d="M${x} ${y} l3 6 l6 -2 l-3 6 l5 4 l-7 1 l0 6 l-4 -5 l-4 5 l0 -6 l-7 -1 l5 -4 l-3 -6 l6 2Z" fill="#fff"/>`]
  };
  F.sciHazards = (o = {}) => {
    const keys = o.only || Object.keys(HZ), n = keys.length, cols = Math.min(n, 3), rows = Math.ceil(n / cols), z = [0, 2, 1.7, 1.35][n] || 1;
    let s = '';
    keys.forEach((k, i) => { const cw = 480 / cols, x = cw * (i % cols) + cw / 2, y = rows > 1 ? 78 + Math.floor(i / cols) * 150 : n === 1 && o.blank ? 160 : 135;
      s += `<g transform="translate(${x} ${y}) scale(${z}) translate(${-x} ${-y})"><path d="M${x} ${y - 46} L${x + 46} ${y} L${x} ${y + 46} L${x - 46} ${y}Z" fill="#fff" stroke="${RED}" stroke-width="6" stroke-linejoin="round"/>` + HZ[k][1](x, y) + lines(x, y + 66, o.blank ? (n > 1 ? String.fromCharCode(65 + i) : '') : HZ[k][0], 16, { size: 12.5, bold: true }) + '</g>'; });   // o.blank: letters, not names
    return { svg: n > 3 ? W(s) : alone(s, keys[0]), a: {} };
  };

  // laboratory apparatus with names; the Bunsen flame flickers
  F.sciApparatus = () => {
    let s = '';
    const base = 250, lab = (x, t) => lines(x, base + 26, t, 12, { size: 12, bold: true });
    // test tube in a rack
    s += `<rect x="38" y="90" width="18" height="120" rx="9" fill="#fff" stroke="${INK}" stroke-width="2.4"/><rect x="40" y="160" width="14" height="48" rx="7" fill="${SKY}"/><rect x="20" y="196" width="54" height="10" fill="#C99A5B"/><rect x="24" y="206" width="6" height="44" fill="#C99A5B"/><rect x="64" y="206" width="6" height="44" fill="#C99A5B"/>` + lab(47, 'test tube');
    // measuring cylinder
    s += `<path d="M118 70 V244 H150 V70" fill="#fff" stroke="${INK}" stroke-width="2.4"/><rect x="106" y="244" width="56" height="6" fill="${INK}"/><rect x="120" y="150" width="28" height="94" fill="${SKY}"/>` + Array.from({ length: 9 }, (_, i) => `<line x1="118" y1="${84 + i * 18}" x2="${i % 2 ? 126 : 132}" y2="${84 + i * 18}" stroke="${INK}" stroke-width="1.5"/>`).join('') + lab(134, 'measuring cylinder');
    // beaker
    s += `<path d="M200 150 V240 Q200 250 210 250 H262 Q272 250 272 240 V150 L278 144" fill="#fff" stroke="${INK}" stroke-width="2.4"/><rect x="202" y="196" width="68" height="52" fill="${SKY}"/>` + lab(236, 'beaker');
    // conical flask
    s += `<path d="M320 130 V170 L296 248 H368 L344 170 V130" fill="#fff" stroke="${INK}" stroke-width="2.4"/><path d="M306 216 H358 L366 246 H298Z" fill="#B9E3C6"/>` + lab(332, 'conical flask');
    // Bunsen burner
    s += `<rect x="410" y="150" width="16" height="92" fill="${GREY}" stroke="${INK}" stroke-width="2"/><rect x="392" y="240" width="52" height="10" rx="3" fill="${INK}"/><rect x="426" y="226" width="20" height="6" fill="${GREY}"/>` +
      `<g class="sa a-pulse" style="--o:418px 150px"><path d="M418 86 C432 112 430 138 418 148 C406 138 404 112 418 86Z" fill="#64B5F6" opacity=".85"/><path d="M418 112 C424 126 423 140 418 146 C413 140 412 126 418 112Z" fill="${BLUE}"/></g>` + lab(418, 'Bunsen burner');
    return { svg: W(s), a: {} };
  };

  // choose the right size: 20 cm³ in a 50 cm³ measuring cylinder and in a 500 cm³ beaker
  F.sciChoose = () => {
    let s = T(240, 26, 'Measuring 20 cm³ of water', { size: 16, bold: true });
    s += `<path d="M120 50 V262 H156 V50" fill="#fff" stroke="${INK}" stroke-width="2.4"/><rect x="122" y="178" width="32" height="83" fill="${SKY}"/><rect x="108" y="262" width="60" height="6" fill="${INK}"/>`;
    for (let v = 0; v <= 50; v += 5) { const y = 258 - v * 4; s += `<line x1="120" y1="${y}" x2="${v % 10 ? 128 : 136}" y2="${y}" stroke="${INK}" stroke-width="1.5"/>` + (v % 10 ? '' : T(166, y + 4, v, { size: 10, anchor: 'start' })); }
    s += `<line x1="112" y1="178" x2="164" y2="178" stroke="${RED}" stroke-width="2" class="sa a-blink"/>` + T(138, 292, '50 cm³ cylinder', { size: 12, bold: true }) + ICON.tick(70, 90);
    s += `<path d="M290 120 V250 Q290 262 302 262 H418 Q430 262 430 250 V120 L438 112" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
    [100, 200, 300, 400].forEach((v, i) => { const y = 250 - (i + 1) * 30; s += `<line x1="290" y1="${y}" x2="302" y2="${y}" stroke="${INK}" stroke-width="1.5"/>` + T(306, y + 4, v, { size: 10, anchor: 'start' }); });
    s += `<path d="M291.2 244 V250 Q291.2 260.8 302 260.8 H418 Q428.8 260.8 428.8 250 V244Z" fill="${SKY}"/>` + T(360, 292, '500 cm³ beaker', { size: 12, bold: true }) + ICON.cross(300, 62);
    s += lines(70, 136, 'small steps: easy to read 20', 14, { size: 11, fill: DGREEN }) + lines(390, 58, 'big steps: 20 is hard to see', 18, { size: 11, fill: RED });
    return { svg: W(s), a: {} };
  };

  // electricity: burning fossil fuels or using the Sun and the wind
  F.sciEnergy = () => {
    let s = box(8, 12, 224, 296, '#FFF4F4', '#F3B6B6') + T(120, 40, 'burning fossil fuels', { size: 14, bold: true, fill: RED });
    s += `<rect x="40" y="170" width="140" height="90" fill="#90A4AE" stroke="${INK}" stroke-width="2"/><rect x="140" y="96" width="22" height="74" fill="#78909C" stroke="${INK}" stroke-width="2"/>` + ICON.smoke(150, 82) + ICON.smoke(156, 70) + T(120, 284, 'adds carbon dioxide to the air', { size: 12 });
    s += box(248, 12, 224, 296, '#F0FAF3', '#A5D6A7') + T(360, 40, 'using the Sun and the wind', { size: 14, bold: true, fill: DGREEN });
    s += ICON.sun(300, 82) + ICON.turbine(330, 196) + ICON.turbine(400, 186) + ICON.solar(320, 250) + ICON.solar(392, 250) + T(360, 296, 'much less carbon dioxide', { size: 12 });
    return { svg: W(s), a: {} };
  };
  /* ---------------- Stage 7 Unit 2 Measurements ---------------- */
  const eye = (x, y, c = INK) => `<path d="M${x - 16} ${y} Q${x} ${y - 12} ${x + 16} ${y} Q${x} ${y + 12} ${x - 16} ${y}Z" fill="#fff" stroke="${c}" stroke-width="2"/><circle cx="${x}" cy="${y}" r="5" fill="${c}"/>`;
  // reading a rule: eyes at A (left), B (straight above), C (right); o.cm = true length, o.obj label
  F.sciParallax = (o = {}) => {
    const x0 = 50, k = 17, y = 230, L = o.cm || 20;   // 1 cm = 17 px, scale 0–22
    let s = T(240, 24, o.title || 'Where should your eye be?', { size: 15, bold: true });
    s += `<rect x="${x0}" y="${y - 30}" width="${L * k}" height="22" rx="4" fill="${GOLD}" stroke="${INK}" stroke-width="1.5"/>` + T(x0 + L * k / 2, y - 14, o.obj || 'pencil', { size: 11, bold: true });
    s += `<rect x="${x0 - 14}" y="${y}" width="${22 * k + 18}" height="40" fill="#FFF8E1" stroke="${INK}" stroke-width="1.5"/>`;
    for (let i = 0; i <= 22 * 10; i++) { const x = x0 + i * k / 10, big = i % 10 === 0, mid = i % 5 === 0; s += `<line x1="${x}" y1="${y}" x2="${x}" y2="${y + (big ? 14 : mid ? 9 : 5)}" stroke="${INK}" stroke-width="${big ? 1.4 : 0.7}"/>` + (big && (i / 10) % 2 === 0 ? T(x, y + 30, i / 10, { size: 10 }) : ''); }
    const xe = x0 + L * k;
    [["A", xe - 60, RED], ['B', xe, DGREEN], ['C', xe + 70, RED]].forEach(([l, ex, c]) => { s += eye(ex, 78, c) + T(ex, 58, l, { size: 14, bold: true, fill: c }) + `<line x1="${ex}" y1="90" x2="${xe + (xe - ex) * 0.22}" y2="${y + 4}" stroke="${c}" stroke-width="1.6" stroke-dasharray="5 4"${l === 'B' ? ' class="sa a-flow"' : ''}/>`; });
    s += T(240, 306, o.note || 'Only eye B, straight above the mark, reads the true length', { size: 12, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // close-up of a measuring cylinder: meniscus, eye too high / level / too low; o.v reading at the bottom of the meniscus
  F.sciMeniscus = (o = {}) => {
    const v = o.v || 46, x = 190, w = 90, top = 40, bot = 290, lo = Math.floor(v) - 6, half = v % 1 ? 0.5 : 1, sc = (bot - top) / 12, Y = t => bot - (t - lo) * sc;
    let s = `<path d="M${x} ${top - 10} V${bot} M${x + w} ${top - 10} V${bot}" stroke="${INK}" stroke-width="2.6" fill="none"/>`;
    const yl = Y(v); s += `<path d="M${x + 1.5} ${yl - 12} Q${x + w / 2} ${yl + 12} ${x + w - 1.5} ${yl - 12} V${bot} H${x + 1.5}Z" fill="${SKY}"/><path d="M${x + 1.5} ${yl - 12} Q${x + w / 2} ${yl + 12} ${x + w - 1.5} ${yl - 12}" fill="none" stroke="${BLUE}" stroke-width="2.4"/>`;
    for (let t = lo; t <= lo + 12; t += half) { const y = Y(t), big = t % 5 === 0; s += `<line x1="${x}" y1="${y}" x2="${x + (big ? 26 : t % 1 ? 8 : 14)}" y2="${y}" stroke="${INK}" stroke-width="${big ? 1.8 : 1}"/>` + (big ? T(x - 8, y + 4, t, { size: 12, anchor: 'end' }) : ''); }
    s += `<line x1="${x + w / 2 - 30}" y1="${yl}" x2="${x + w + 70}" y2="${yl}" stroke="${DGREEN}" stroke-width="2" stroke-dasharray="5 4" class="sa a-flow"/>` + eye(x + w + 92, yl, DGREEN) + T(x + w + 92, yl + 30, 'eye level', { size: 12, bold: true, fill: DGREEN });
    s += eye(x + w + 92, yl - 70, RED) + T(x + w + 92, yl - 92, 'too high', { size: 12, fill: RED }) + eye(x + w + 92, yl + 74, RED) + T(x + w + 92, yl + 104, 'too low', { size: 12, fill: RED });
    s += lines(78, 120, 'meniscus: read the bottom of the curve', 14, { size: 12, bold: true, fill: BLUE }) + arrow(110, 150, x + w / 2 - 6, yl + 2, BLUE) + T(240, 24, `Reading: ${v} cm³`, { size: 15, bold: true });
    return { svg: W(s), a: {} };
  };
  // a leaf on 1 cm squared paper: full squares dark, more-than-half squares light; o.full/o.half counts shown
  F.sciLeafGrid = (o = {}) => {
    const n = 10, sz = 24, x0 = 40, y0 = 40, cx = 5, cy = 5, rx = 4.4, ry = 3.0;
    const cover = (i, j) => { let c = 0; for (let a = 0; a < 6; a++) for (let b = 0; b < 6; b++) { const px = i + (a + 0.5) / 6 - cx, py = j + (b + 0.5) / 6 - cy, u = (px * 0.8 + py * 0.6), w2 = (-px * 0.6 + py * 0.8); if ((u / rx) ** 2 + (w2 / ry) ** 2 <= 1) c++; } return c / 36; };
    let s = '', full = 0, half = 0;
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const c = cover(i, j), f = c > 0.97 ? GREEN : c > 0.5 ? '#C5E8B7' : '#fff'; if (c > 0.97) full++; else if (c > 0.5) half++;
      s += `<rect x="${x0 + i * sz}" y="${y0 + j * sz}" width="${sz}" height="${sz}" fill="${f}" stroke="#B0BEC5" stroke-width="0.8"/>`; }
    s += `<ellipse cx="${x0 + cx * sz}" cy="${y0 + cy * sz}" rx="${rx * sz}" ry="${ry * sz}" transform="rotate(${Math.atan2(0.6, 0.8) * 180 / Math.PI} ${x0 + cx * sz} ${y0 + cy * sz})" fill="none" stroke="${DGREEN}" stroke-width="3"/>`;
    s += `<line x1="${x0 + 8.5 * sz}" y1="${y0 + 7.62 * sz}" x2="${x0 + 9.7 * sz}" y2="${y0 + 8.52 * sz}" stroke="${DGREEN}" stroke-width="3"/>`;
    const tx = 320; s += box(tx - 20, 50, 176, 210, SOFT) + `<rect x="${tx}" y="70" width="20" height="20" fill="${GREEN}"/>` + T(tx + 30, 85, `full: ${full}`, { anchor: 'start', bold: true }) + `<rect x="${tx}" y="104" width="20" height="20" fill="#C5E8B7" stroke="#B0BEC5"/>` + T(tx + 30, 119, `over half: ${half}`, { anchor: 'start', bold: true });
    s += `<rect x="${tx}" y="138" width="20" height="20" fill="#fff" stroke="#B0BEC5"/>` + T(tx + 30, 153, 'under half: ignore', { anchor: 'start', size: 12 }) + T(tx + 70, 196, `area ≈ ${full} + ${half}`, { bold: true }) + T(tx + 70, 220, `≈ ${full + half} cm²`, { size: 16, bold: true, fill: BLUE }) + T(tx + 70, 246, 'each square = 1 cm²', { size: 11, fill: GREY });
    return { svg: W(s), a: { full, half } };
  };
  // electronic balance with tare: 1 empty beaker, 2 press tare → 0.0 g, 3 add sand → o.g g
  F.sciTare = (o = {}) => {
    const g = o.g == null ? 36.5 : o.g, beak = o.beaker == null ? 52.4 : o.beaker;
    const bal = (x, read, fill, lab, note) => `<rect x="${x - 62}" y="216" width="124" height="44" rx="8" fill="#ECEFF1" stroke="${INK}" stroke-width="2"/><rect x="${x - 70}" y="206" width="140" height="10" rx="3" fill="${GREY}"/>`
      + `<rect x="${x - 40}" y="226" width="56" height="24" rx="4" fill="${INK}"/>` + T(x - 12, 243, read, { size: 13, bold: true, fill: '#7CFC9A' }) + `<circle cx="${x + 38}" cy="238" r="10" fill="${note ? ORANGE : '#B0BEC5'}" stroke="${INK}" stroke-width="1.5"${note ? ' class="sa a-pulse" style="--o:' + (x + 38) + 'px 238px"' : ''}/>` + T(x + 38, 276, 'tare', { size: 12 })
      + `<path d="M${x - 28} 130 V200 Q${x - 28} 206 ${x - 22} 206 H${x + 22} Q${x + 28} 206 ${x + 28} 200 V130" fill="#fff" stroke="${INK}" stroke-width="2.2"/>` + (fill ? `<path d="M${x - 26} 176 Q${x} 166 ${x + 26} 176 V200 Q${x + 26} 204 ${x + 22} 204 H${x - 22} Q${x - 26} 204 ${x - 26} 200Z" fill="#E0C48A"/>` : '')
      + lines(x, 298, lab, 18, { size: 12, bold: true });
    let s = T(240, 30, 'Using the tare button', { size: 16, bold: true }) + bal(80, beak.toFixed(1) + ' g', false, '1 empty beaker') + bal(240, '0.0 g', false, '2 press tare', true) + bal(400, g.toFixed(1) + ' g', true, '3 add the sand: only its mass');
    s += arrow(150, 160, 170, 160, GREY) + arrow(310, 160, 330, 160, GREY);
    return { svg: W(s), a: {} };
  };

  // label any other figure: o.base = figure kind, o.bo = its options, o.s = scale (the picture shrinks to make room),
  // o.labels = [[x, y, text, side]] with x, y in the base picture's own coordinates; side 'l' or 'r' (default: nearest edge)
  F.sciLabel = (o = {}) => {
    const g = AF.get(o.base, o.bo || {}).svg || '', i = g.indexOf('>', g.indexOf('<svg')) + 1, inner = g.slice(i, g.lastIndexOf('</svg>'));
    const s = o.s || 0.6, dx = 240 - 240 * s, dy = (o.title ? 172 : 160) - 160 * s, P = (x, y) => [dx + x * s, dy + y * s];
    let out = (o.title ? T(240, 22, o.title, { size: 15, bold: true }) : '') + `<g transform="translate(${dx} ${dy}) scale(${s})">${inner}</g>`;
    const L = (o.labels || []).map(([x, y, t, side]) => { const [px, py] = P(x, y); return { px, py, t, left: side ? side === 'l' : px < 240, ty: py }; });
    [true, false].forEach(sd => { const g2 = L.filter(l => l.left === sd).sort((a, b) => a.py - b.py);   // spread the text so labels never overlap
      g2.forEach((l, k) => { const gap = 14 + 15 * (k ? wrap(g2[k - 1].t, 12).length : 0); if (k && l.ty < g2[k - 1].ty + gap) l.ty = g2[k - 1].ty + gap; }); const over = g2.length ? g2[g2.length - 1].ty - 300 : 0;
      if (over > 0) g2.forEach(l => { l.ty -= over; }); });
    L.forEach(l => { const tx = l.left ? dx - 6 : 480 - dx + 6, ex = l.left ? tx + 4 : tx - 4;
      out += `<path d="M${l.px} ${l.py} L${ex} ${l.ty}" fill="none" stroke="${INK}" stroke-width="1.2"/><circle cx="${l.px}" cy="${l.py}" r="2.5" fill="${INK}"/>`
        + lines(l.left ? tx - 2 : tx + 2, l.ty + 4, l.t, 12, { size: 12, bold: true, anchor: l.left ? 'end' : 'start' }); });
    return { svg: W(out), a: {} };
  };

  /* ---------------- Stage 7 Unit 6 Materials and their structure ---------------- */
  // states of matter and the changes between them: solid, liquid, gas boxes with labelled arrows
  F.sciStates = (o = {}) => {
    // one sample: the same 15 particles in every box, and none fades out on the screen
    const P = (cx, cy, st) => `<rect x="${cx - 52}" y="${cy - 44}" width="104" height="88" rx="8" fill="#fff" stroke="${INK}" stroke-width="2"/>` + AF.dots(st, 15, 104, 88, 12, 1).map(([x, y]) => `<circle cx="${(cx - 52 + x).toFixed(1)}" cy="${(cy - 44 + y).toFixed(1)}" r="5.5" fill="${BLUE}" stroke="${INK}" stroke-width="0.8"/>`).join('') + T(cx, cy + 64, st, { size: 14, bold: true });
    let s = P(80, 210, 'solid') + P(400, 210, 'liquid') + P(240, 72, 'gas');
    const A = (x1, y1, x2, y2, t, tx, ty, c) => arrow(x1, y1, x2, y2, c) + T(tx, ty, t, { size: 12, bold: true, fill: c });
    s += A(140, 196, 338, 196, 'melting', 240, 186, RED) + A(338, 228, 140, 228, 'freezing', 240, 246, BLUE);
    s += A(384, 160, 300, 98, 'evaporating / boiling', 404, 118, RED) + arrow(282, 114, 366, 172, BLUE) + T(300, 158, 'condensing', { size: 12, bold: true, fill: BLUE, anchor: 'end' });
    s += T(240, 306, o.note || 'heating: red arrows · cooling: blue arrows', { size: 11, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // particle diagrams: o.boxes = [{t: label, kind: 'atoms'|'mol'|'compound'|'mixture'|'mixel', a: colour, b: colour}]
  F.sciMatter = (o = {}) => {
    const bx = o.boxes || [{ t: 'element (atoms)', kind: 'atoms' }, { t: 'element (molecules)', kind: 'mol' }, { t: 'compound', kind: 'compound' }, { t: 'mixture', kind: 'mixture' }];
    const n = bx.length, gap = 472 / n, bw = Math.min(150, gap - 12), R = 9;
    const at = (x, y, c, rr) => `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${rr || R}" fill="${c}" stroke="${INK}" stroke-width="1"/>`, rn = q => ((Math.sin(q * 78.233) * 43758.5453) % 1 + 1) % 1;
    let s = '';
    bx.forEach((b, i) => { const x0 = 4 + gap * i + (gap - bw) / 2, y0 = 60, h = 180, ca = b.a || BLUE, cb = b.b || RED, cc = b.c || GOLD;
      s += `<rect x="${x0}" y="${y0}" width="${bw}" height="${h}" rx="8" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      const spots = []; for (let r = 0; r < 3; r++) for (let c = 0; c < 2; c++) spots.push([x0 + bw * (0.27 + c * 0.46) + (rn(i * 9 + r * 2 + c) - 0.5) * 14, y0 + 34 + r * 56 + (rn(i * 5 + r + c * 7) - 0.5) * 12]);
      ({ 3: [0, 3, 4], 4: [0, 1, 4, 5] }[b.n] || [0, 1, 2, 3, 4, 5].slice(0, b.n || 6)).map(j => spots[j]).forEach(([x, y], k) => {   // b.n: so many particles, spread over the whole box; kind 'list': b.spots says what each one is, 'aa' = a molecule of two a atoms, 'c' = one c atom
        if (b.kind === 'list') [...b.spots[k]].forEach((e, i, l) => { s += at(x + (i - (l.length - 1) / 2) * 16, y, { a: ca, b: cb, c: cc }[e]); });
        else if (b.kind === 'atoms') s += at(x, y, ca);
        else if (b.kind === 'mol') s += at(x - 8, y, ca) + at(x + 8, y, ca);
        else if (b.kind === 'compound') s += at(x - 9, y, cb) + at(x + 7, y - 7, ca, 7) + at(x + 7, y + 7, ca, 7);
        else if (b.kind === 'compound1') s += at(x - 8, y, cb) + at(x + 8, y, ca);
        else if (b.kind === 'mixel') s += k % 2 ? at(x, y, ca) : at(x, y, cc);
        else s += k % 3 === 0 ? at(x - 8, y, ca) + at(x + 8, y, ca) : k % 3 === 1 ? at(x - 9, y, cb) + at(x + 7, y - 7, ca, 7) + at(x + 7, y + 7, ca, 7) : at(x, y, cc); });
      s += lines(x0 + bw / 2, y0 + h + 24, b.t, 18, { size: 13, bold: true }); if (b.d) s += lines(x0 + bw / 2, y0 + h + 42, b.d, 22, { size: 11, fill: GREY }); });
    if (o.title) s += T(240, 34, o.title, { size: 15, bold: true });
    return { svg: W(s), a: {} };
  };
  // a simplified Periodic Table: metals / non-metals, o.mark = [symbol] highlighted, o.group / o.period highlighted; o.plain: one colour and no key (when the question asks about metals, groups or periods)
  const PT = ['H,,,,,,,,,,,,,,,,,He', 'Li,Be,,,,,,,,,,,B,C,N,O,F,Ne', 'Na,Mg,,,,,,,,,,,Al,Si,P,S,Cl,Ar', 'K,Ca,Sc,Ti,V,Cr,Mn,Fe,Co,Ni,Cu,Zn,Ga,Ge,As,Se,Br,Kr', 'Rb,Sr,Y,Zr,Nb,Mo,Tc,Ru,Rh,Pd,Ag,Cd,In,Sn,Sb,Te,I,Xe'].map(r => r.split(','));
  const NONMETAL = 'H,He,B,C,N,O,F,Ne,Si,P,S,Cl,Ar,Ge,As,Se,Br,Kr,Sb,Te,I,Xe'.split(',');
  F.sciPeriodic = (o = {}) => {
    const cw = 25.5, ch = 38, x0 = 11, y0 = 52, mark = o.mark || [];
    let s = T(240, 26, o.title || 'The Periodic Table (first five periods)', { size: 15, bold: true });
    PT.forEach((row, p) => row.forEach((e, g) => { if (!e) return; const x = x0 + g * cw, y = y0 + p * ch, nm = NONMETAL.includes(e), hi = mark.includes(e) || o.group === g + 1 || o.period === p + 1;
      s += `<rect x="${x}" y="${y}" width="${cw - 2}" height="${ch - 3}" rx="3" fill="${hi ? GOLD : nm && !o.plain ? '#E3F2E1' : '#DCE8FB'}" stroke="${hi ? ORANGE : '#9FB3CC'}" stroke-width="${hi ? 2 : 1}"/>` + T(x + cw / 2 - 1, y + ch / 2 + 3, e, { size: 11, bold: true }); }));
    for (let g = 1; g <= 18; g++) s += T(x0 + (g - 0.5) * cw - 1, y0 - 6, g, { size: 8, fill: GREY });
    for (let p = 1; p <= 5; p++) s += T(x0 - 4, y0 + (p - 0.5) * ch + 3, p, { size: 8, fill: GREY, anchor: 'end' });
    if (!o.plain) s += `<rect x="60" y="${y0 + 5 * ch + 14}" width="16" height="12" fill="#DCE8FB" stroke="#9FB3CC"/>` + T(82, y0 + 5 * ch + 24, 'metals', { size: 12, anchor: 'start' })
      + `<rect x="170" y="${y0 + 5 * ch + 14}" width="16" height="12" fill="#E3F2E1" stroke="#9FB3CC"/>` + T(192, y0 + 5 * ch + 24, 'non-metals', { size: 12, anchor: 'start' })
      + T(300, y0 + 5 * ch + 24, 'columns = groups · rows = periods', { size: 11, fill: GREY, anchor: 'start' });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 7 Properties of materials ---------------- */
  // three test tubes with iron nails: A air + water, B dry air (drying agent), C boiled water under oil; o.after shows rust in A
  F.sciRust = (o = {}) => {
    const tube = (x, lab, water, oil, dry, rust, note) => {
      let s = `<path d="M${x - 26} 50 V236 A26 26 0 0 0 ${x + 26} 236 V50" fill="#fff" stroke="${INK}" stroke-width="2.4"/>`;
      if (water) s += `<path d="M${x - 24} ${oil ? 150 : 170} V236 A24 24 0 0 0 ${x + 24} 236 V${oil ? 150 : 170}Z" fill="${SKY}"/>`;
      if (oil) s += `<rect x="${x - 24}" y="134" width="48" height="16" fill="#F6D365"/>` + T(x + 40, 146, 'oil', { size: 11, anchor: 'start' });
      if (dry) s += [0, 1, 2, 3, 4, 5].map(i => `<circle cx="${x - 14 + (i % 3) * 14}" cy="${250 - Math.floor(i / 3) * 12}" r="6" fill="#ECEFF1" stroke="${GREY}"/>`).join('') + T(x + 40, 254, 'drying agent', { size: 10, anchor: 'start' });
      s += `<rect x="${x - 3}" y="${dry ? 80 : oil ? 166 : 90}" width="6" height="${dry ? 140 : oil ? 76 : 150}" fill="${rust ? '#B5541C' : '#90A4AE'}" stroke="${INK}" stroke-width="1"/><rect x="${x - 9}" y="${dry ? 76 : oil ? 162 : 86}" width="18" height="6" fill="${rust ? '#B5541C' : '#90A4AE'}"/>`;
      if (rust) s += [0, 1, 2, 3, 4].map(i => `<circle cx="${x + (i % 2 ? 5 : -5)}" cy="${110 + i * 24}" r="4" fill="#8D3A12" class="sa a-blink" style="animation-delay:${i * 0.4}s"/>`).join('');
      return s + `<rect x="${x - 30}" y="40" width="60" height="12" rx="3" fill="#A1887F"/>` + T(x, 30, lab, { size: 15, bold: true }) + lines(x, 286, note, 16, { size: 11.5, bold: true, fill: rust ? RED : INK });
    };
    const A = o.after !== false;
    return { svg: W(tube(80, 'A', true, false, false, A, 'air + water') + tube(240, 'B', false, false, true, false, 'dry air, no water') + tube(400, 'C', true, true, false, false, 'water, no air (boiled, oil on top)')), a: {} };
  };
  // atoms in layers: pure metal (layers slide) and an alloy (bigger atoms stop the sliding)
  F.sciAlloy = () => {
    const at = (x, y, r, c) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" stroke="${INK}" stroke-width="1"/>`;
    let s = T(120, 28, 'pure metal', { size: 15, bold: true }) + T(360, 28, 'alloy', { size: 15, bold: true });
    for (let r = 0; r < 5; r++) { const shift = r < 2 ? '' : ' class="sa a-swing" style="--o:120px 400px"'; let row = ''; for (let c = 0; c < 7; c++) row += at(36 + c * 28, 80 + r * 28, 13, '#B0BEC5'); s += r === 2 ? `<g class="sa a-rise" style="--dx:14px;--dy:0px;--t:2.4s">${row}</g>` : `<g>${row}</g>`; }
    for (let r = 0; r < 5; r++) for (let c = 0; c < 7; c++) { const big = (r * 7 + c) % 5 === 2; s += at(276 + c * 28 + (big ? 2 : 0), 80 + r * 28 + (big ? -3 : 0), big ? 17 : 13, big ? GOLD : '#B0BEC5'); }
    s += arrow(30, 230, 210, 230, RED) + lines(120, 252, 'layers slide easily: soft, malleable', 26, { size: 12 }) + lines(360, 252, 'different-sized atoms stop the layers sliding: harder, stronger', 28, { size: 12 });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 10 Forces ---------------- */
  // force diagram: an object (o.obj label, o.shape 'box'|'ball'|'person') with arrows o.forces = [{dir:'up'|'down'|'left'|'right', t:'weight 20 N', n: relative size 1–5}]
  F.sciForce = (o = {}) => {
    const cx = 240, cy = o.title ? 172 : 160, w = 110, h = 70, C = { up: BLUE, down: RED, left: ORANGE, right: DGREEN }, bx = o.shape === 'ball' ? h / 2 : w / 2, k = Math.min(22, 92 / Math.max(1, ...(o.forces || []).map(f => f.n || 2)));   // k: the same step for every arrow, so that its length shows the size of the force
    let s = o.title ? T(240, 24, o.title, { size: 15, bold: true }) : '';
    if (o.ground) s += `<rect x="20" y="${cy + h / 2}" width="440" height="10" fill="#C8B79A"/>`;
    s += o.shape === 'ball' ? `<circle cx="${cx}" cy="${cy}" r="${h / 2}" fill="${SKY}" stroke="${INK}" stroke-width="2"/>` : `<rect x="${cx - w / 2}" y="${cy - h / 2}" width="${w}" height="${h}" rx="8" fill="${SKY}" stroke="${INK}" stroke-width="2"/>`;
    s += lines(cx, cy + 4, o.obj || '', 14, { size: 13, bold: true });
    (o.forces || []).forEach(f => { const L = (f.n || 2) * k, c = f.c || C[f.dir] || INK;
      if (f.dir === 'up') s += arrow(cx, cy - h / 2, cx, cy - h / 2 - L, c) + T(cx + 10, cy - h / 2 - L + 4, f.t, { size: 12.5, bold: true, fill: c, anchor: 'start' });
      if (f.dir === 'down') s += arrow(cx, cy + h / 2, cx, cy + h / 2 + L, c) + T(cx + 10, cy + h / 2 + L - 2, f.t, { size: 12.5, bold: true, fill: c, anchor: 'start' });
      if (f.dir === 'left') s += arrow(cx - bx, cy, cx - bx - L, cy, c) + lines(cx - bx - L - 6, cy + 4, f.t, 13, { size: 12.5, bold: true, fill: c, anchor: 'end' });
      if (f.dir === 'right') s += arrow(cx + bx, cy, cx + bx + L, cy, c) + lines(cx + bx + L + 6, cy + 4, f.t, 13, { size: 12.5, bold: true, fill: c, anchor: 'start' }); });
    if (o.note) s += T(240, 308, o.note, { size: 11, fill: GREY });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 11 Energy and sound ---------------- */
  // a sound wave: a vibrating loudspeaker and air particles bunched into compressions; o.medium label
  F.sciSound = (o = {}) => {
    let s = T(240, 26, o.title || 'Sound: vibrations passed from particle to particle', { size: 14, bold: true });
    s += `<g class="sa a-rise" style="--dx:6px;--dy:0px;--t:0.5s"><rect x="40" y="100" width="18" height="120" fill="${INK}"/><path d="M58 120 L84 92 V228 L58 200Z" fill="${GREY}" stroke="${INK}" stroke-width="2"/></g>`;
    for (let c = 0; c < 26; c++) { const x0 = 104 + c * 13.5, dx = 9 * Math.sin(c * 0.55); for (let r = 0; r < 8; r++) s += `<circle cx="${(x0 + dx).toFixed(1)}" cy="${104 + r * 16 + (c % 2) * 6}" r="3.6" fill="${BLUE}"/>`; }
    [0, 1].forEach(m => { const c = Math.PI * (2 * m + 1) / 0.55 - 0.5, x = 104 + c * 13.5; s += T(x, 258, 'compression', { size: 10.5, fill: GREY }) + T(x + 85, 258, 'rarefaction', { size: 10.5, fill: GREY }); });
    s += arrow(110, 286, 440, 286, DGREEN, true) + T(275, 306, o.medium || 'energy travels through the air to your ear', { size: 12, bold: true, fill: DGREEN });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Primary reasoning pictures ---------------- */
  // Stage 3 · 2.4: a cut-away filter with the paper magnified, and an empty cup (the learner says what will be in it)
  F.sciFilter = (o = {}) => {
    const grain = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#FFFDF5" stroke="${INK}" stroke-width="1.6"/>`;
    let s = `<path d="M66 84 H232 L163 164 H135Z" fill="#BFE3FF"/>` + grain(112, 108, 8) + grain(146, 118, 8) + grain(182, 106, 8) + grain(150, 148, 7);
    s += `<path d="M56 72 L134 164 M242 72 L164 164" stroke="${INK}" stroke-width="1.5" fill="none"/><path d="M70 78 L149 170 L228 78" fill="none" stroke="#B99A5B" stroke-width="4" stroke-dasharray="7 3"/><path d="M50 72 L130 166 V196 H168 V166 L248 72" fill="none" stroke="${INK}" stroke-width="3"/>`;
    s += `<path d="M104 214 L112 296 H186 L194 214" fill="#fff" stroke="${INK}" stroke-width="3"/>` + T(149, 262, '?', { size: 30, bold: true, fill: GREY });
    s += T(149, 40, 'chalk grains in blue water', { size: 13, bold: true }) + arrow(149, 48, 149, 78, INK) + T(214, 188, 'filter paper', { size: 12, anchor: 'start' }) + arrow(212, 182, 184, 142, INK) + T(206, 262, 'cup', { size: 12, anchor: 'start' });
    // magnified view: one grain on one hole
    s += `<circle cx="380" cy="150" r="72" fill="${SOFT}" stroke="${BLUE}" stroke-width="3"/><path d="M314 164 H366 V178 H317Z M394 164 H446 L443 178 H394Z" fill="#F1E6CF" stroke="#B99A5B" stroke-width="2"/>` + grain(380, 140, 26) + T(380, 144, 'grain', { size: 12 }) + T(380, 200, 'hole', { size: 12 }) + arrow(380, 188, 380, 174, INK) + T(380, 248, 'the paper, seen very close', { size: 12, bold: true, fill: BLUE });
    return { svg: W(s), a: {} };
  };
  // Stage 4 · 5.6: the same post at two times, each with its own Sun and shadow (o.panels: [{t, sun: [x, y], len: cm, dir: 1 | -1}])
  F.sciPost = (o = {}) => {
    const P = o.panels || [{ t: '9 o\'clock', sun: [40, 105], len: 28, dir: 1 }, { t: '12 o\'clock', sun: [64, 74], len: 9, dir: 1 }], n = P.length, w = 460 / n;
    let s = ''; P.forEach((p, i) => { const x0 = 10 + i * w, px = x0 + w * (p.dir < 0 ? 0.68 : 0.42), L = p.len * 3.6 * p.dir, sx = x0 + p.sun[0], sy = p.sun[1];
      s += `<rect x="${x0 + 4}" y="44" width="${w - 8}" height="232" rx="8" fill="${SKY}"/><rect x="${x0 + 4}" y="226" width="${w - 8}" height="50" rx="8" fill="#DDEFC8"/>` + T(x0 + w / 2, 32, p.t, { size: 15, bold: true });
      s += `<circle cx="${sx}" cy="${sy}" r="15" fill="#FFC83D" stroke="#B98A00" stroke-width="2"/>` + [0, 1, 2, 3, 4, 5, 6, 7].map(k => { const a = k * Math.PI / 4; return `<path d="M${(sx + Math.cos(a) * 19).toFixed(1)} ${(sy + Math.sin(a) * 19).toFixed(1)}L${(sx + Math.cos(a) * 26).toFixed(1)} ${(sy + Math.sin(a) * 26).toFixed(1)}" stroke="#E0A800" stroke-width="2.5"/>`; }).join('');
      s += `<path d="M${px} 226 h${L} l${4 * p.dir} 10 h${-L}z" fill="#3D4A5C" opacity=".75"/><rect x="${px - 5}" y="150" width="10" height="78" fill="#C98B2B" stroke="${INK}" stroke-width="1.5"/>`;
      s += `<path d="M${px} 246 v8 M${px + L} 246 v8 M${px} 250 h${L}" stroke="${INK}" stroke-width="1.4" fill="none"/>` + T(px + L / 2, 268, p.len + ' cm', { size: 13, bold: true }); });
    return { svg: W(s + T(240, 300, o.note || 'the same post, on the same day', { size: 12, fill: GREY })), a: {} };
  };

  /* ---------------- Stage 7 Unit 13 Earth ---------------- */
  // the layers of the Earth: a cut-away globe with labels
  // o.letters: A–D instead of the labels; o.names: the four names only (no properties)
  F.sciEarth = (o = {}) => {
    const cx = 170, cy = 165, R = [140, 120, 66, 30], col = ['#8D6E63', '#F4A259', '#E9573F', '#FDD835'], nm = o.letters ? ['A', 'B', 'C', 'D'] : o.names ? ['crust', 'mantle', 'outer core', 'inner core'] : ['crust (solid rock)', 'mantle (hot rock; upper part semi-molten)', 'outer core (liquid iron and nickel)', 'inner core (solid, hottest)'];
    let s = `<circle cx="${cx}" cy="${cy}" r="${R[0] + 4}" fill="#3A7BD5"/>` + R.map((r, i) => `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${col[i]}"/>`).join('');
    s += `<path d="M${cx} ${cy} L${cx + R[0] + 6} ${cy} A${R[0] + 6} ${R[0] + 6} 0 0 0 ${cx} ${cy - R[0] - 6}Z" fill="#fff" opacity="0"/>`;
    const ys = [42, 104, 186, 250], px = [cx + 100, cx + 96, cx + 42, cx + 10], py = [cy - 102, cy - 50, cy + 30, cy + 8];
    nm.forEach((t, i) => { s += `<path d="M${px[i]} ${py[i]} L330 ${ys[i]}" stroke="${INK}" stroke-width="1.2" fill="none"/><circle cx="${px[i]}" cy="${py[i]}" r="2.5" fill="${INK}"/>` + lines(334, ys[i] + 4, t, 20, { size: 12, bold: i === 3, anchor: 'start' }); });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 14 Earth and beyond ---------------- */
  // eclipses (not to scale): o.type 'solar' (Moon between Sun and Earth) or 'lunar' (Earth between Sun and Moon); o.plain: no title
  F.sciEclipse = (o = {}) => {
    const solar = (o.type || 'solar') === 'solar', sy = 160;
    let s = (o.plain ? '' : T(240, 26, solar ? 'Solar eclipse: the Moon blocks the Sun' : 'Lunar eclipse: the Moon is in the Earth’s shadow', { size: 15, bold: true }));
    s += `<circle cx="40" cy="${sy}" r="70" fill="${GOLD}"/>` + T(40, sy + 4, 'Sun', { size: 13, bold: true });
    const sm = solar ? [250, 28] : [260, 34], bg = solar ? [410, 40] : [420, 12];   // [x, r] of the small body in the middle and the body behind
    const [mx, mr] = sm, [ex, er] = bg;
    const X = 480, R0 = 70, k1 = (R0 - mr) / (mx - 40), k2 = (R0 + mr) / (mx - 40), tip = 40 + R0 / k1;
    s += `<path d="M${mx} ${sy - mr} L${X} ${sy - R0 + (X - 40) * k2} L${X} ${sy + R0 - (X - 40) * k2} L${mx} ${sy + mr}Z" fill="#90A4AE" opacity=".35"/>`;   // penumbra: partial shadow
    s += tip < X ? `<path d="M${mx} ${sy - mr} L${tip} ${sy} L${mx} ${sy + mr}Z" fill="#37474F" opacity=".8"/>` : `<path d="M${mx} ${sy - mr} L${X} ${sy - R0 + (X - 40) * k1} L${X} ${sy + R0 - (X - 40) * k1} L${mx} ${sy + mr}Z" fill="#37474F" opacity=".8"/>`;   // umbra
    s += `<circle cx="${mx}" cy="${sy}" r="${mr}" fill="${solar ? '#B0BEC5' : '#3A7BD5'}" stroke="${INK}"/>` + T(mx, sy - mr - 10, solar ? 'Moon' : 'Earth', { size: 13, bold: true });
    s += `<circle cx="${ex}" cy="${sy}" r="${er}" fill="${solar ? '#3A7BD5' : '#B5541C'}" stroke="${INK}"/>` + T(ex, sy - er - 10, solar ? 'Earth' : 'red Moon', { size: 13, bold: true });
    s += T(ex - 20, sy + (solar ? 70 : 60), 'umbra: total', { size: 11.5, fill: INK, anchor: 'end' }) + T(ex - 20, sy + (solar ? 92 : 82), 'penumbra: partial', { size: 11.5, fill: GREY, anchor: 'end' });
    return { svg: W(s + T(240, 308, 'not to scale', { size: 11, fill: GREY })), a: {} };
  };
  // tides: the Earth with two water bulges and the Moon; o.sun: 'line' (spring tides) or 'right' (neap tides)
  F.sciTides = (o = {}) => {
    const cx = 220, cy = 165, sun = o.sun;
    let s = T(240, 26, sun === 'line' ? 'Spring tides: Sun and Moon in line' : sun === 'right' ? 'Neap tides: Sun at a right angle' : 'The Moon pulls the oceans into two bulges', { size: 14, bold: true });
    s += `<ellipse cx="${cx}" cy="${cy}" rx="${sun === 'right' ? 78 : 92}" ry="${sun === 'right' ? 70 : 62}" fill="#90CAF9" opacity=".85"/><circle cx="${cx}" cy="${cy}" r="56" fill="#66BB6A" stroke="${DGREEN}"/>` + T(cx, cy + 4, 'Earth', { size: 13, bold: true, fill: '#fff' });
    s += `<circle cx="420" cy="${cy}" r="18" fill="#B0BEC5" stroke="${INK}"/>` + T(420, cy + 36, 'Moon', { size: 12, bold: true }) + arrow(320, cy, 396, cy, BLUE) + T(356, cy - 10, 'gravity', { size: 11, fill: BLUE });
    if (sun === 'line') s += ICON.sun(40, cy) + T(40, cy + 44, 'Sun', { size: 12, bold: true });
    if (sun === 'right') s += ICON.sun(cx, 270) + T(cx + 40, 276, 'Sun', { size: 12, bold: true, anchor: 'start' });
    s += T(cx + 120, cy + 70, 'high tide', { size: 11, fill: BLUE }) + T(cx - 118, cy + 70, 'high tide', { size: 11, fill: BLUE });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 8 Unit 2 Human body systems ---------------- */
  // an arm with the biceps and triceps; o.bent true: biceps contracted
  F.sciArm = (o = {}) => {
    const bent = o.bent !== false, sx = 120, sy = 70, ex = 200, ey = 220, a = bent ? -1.05 : 0.05, fx = ex + 170 * Math.cos(a), fy = ey + 170 * Math.sin(a);
    let s = T(240, 24, bent ? 'Bending the arm: the biceps contracts' : 'Straightening the arm: the triceps contracts', { size: 14, bold: true });
    s += `<line x1="${sx}" y1="${sy}" x2="${ex}" y2="${ey}" stroke="#ECEFF1" stroke-width="16" stroke-linecap="round"/><line x1="${sx}" y1="${sy}" x2="${ex}" y2="${ey}" stroke="${INK}" stroke-width="1.5"/>`;
    s += `<line x1="${ex}" y1="${ey}" x2="${fx}" y2="${fy}" stroke="#ECEFF1" stroke-width="14" stroke-linecap="round"/><line x1="${ex}" y1="${ey}" x2="${fx}" y2="${fy}" stroke="${INK}" stroke-width="1.5"/><circle cx="${ex}" cy="${ey}" r="10" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
    const bx = ex + 34 * Math.cos(a), by = ey + 34 * Math.sin(a);   // biceps: front of upper arm → just below the elbow on the forearm
    s += `<path d="M${sx + 18} ${sy + 18} Q${sx + 70 + (bent ? 40 : 14)} ${(sy + by) / 2 - 10} ${bx} ${by}" stroke="${bent ? RED : '#F3A0A0'}" stroke-width="${bent ? 22 : 12}" fill="none" stroke-linecap="round"/>`;
    s += `<path d="M${sx - 10} ${sy + 10} Q${sx - 10 - (bent ? 6 : 30)} ${(sy + ey) / 2 + 10} ${ex - 14} ${ey + 10}" stroke="${bent ? '#9FA8DA' : BLUE}" stroke-width="${bent ? 12 : 20}" fill="none" stroke-linecap="round"/>`;
    s += T(300, 80, bent ? 'biceps contracts' : 'biceps relaxes', { size: 13, bold: true, fill: RED, anchor: 'start' }) + T(300, 98, bent ? '(shorter and fatter)' : '(longer and thinner)', { size: 11, fill: RED, anchor: 'start' })
      + T(24, 276, bent ? 'triceps relaxes' : 'triceps contracts', { size: 13, bold: true, fill: BLUE, anchor: 'start' }) + T(ex, ey + 32, 'elbow (hinge joint)', { size: 11 });
    s += T(240, 306, 'muscles can only pull, so they work in antagonistic pairs', { size: 11.5, fill: GREY });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 8 Unit 4 Atoms ---------------- */
  // Rutherford's gold foil experiment: alpha particles from a source; most pass, a few deflect, a very few bounce back
  F.sciGoldFoil = () => {
    let s = T(240, 24, 'Firing alpha particles at thin gold foil', { size: 14, bold: true });
    s += `<rect x="20" y="122" width="56" height="76" rx="6" fill="#B0BEC5" stroke="${INK}"/>` + T(48, 216, 'source', { size: 11 }) + `<rect x="232" y="70" width="8" height="180" fill="${GOLD}" stroke="#B8860B"/>` + T(236, 266, 'gold foil', { size: 11, bold: true });
    s += `<path d="M380 40 A190 190 0 0 1 380 280" fill="none" stroke="${GREY}" stroke-width="3" stroke-dasharray="6 4"/>` + T(452, 160, 'screen', { size: 11, fill: GREY });
    [130, 145, 160, 175, 190].forEach((y, i) => { s += `<line x1="76" y1="${y}" x2="380" y2="${y}" stroke="${BLUE}" stroke-width="2" class="sa a-flow" style="animation-delay:${i * 0.2}s"/>`; });
    s += `<path d="M76 152 L236 152 L370 80" fill="none" stroke="${ORANGE}" stroke-width="2.2"/><path d="M76 168 L236 168 L360 250" fill="none" stroke="${ORANGE}" stroke-width="2.2"/><path d="M76 158 L234 158 L110 120" fill="none" stroke="${RED}" stroke-width="2.4"/>`;
    s += T(240, 282, 'blue: most go straight through', { size: 11, fill: INK }) + T(240, 297, 'orange: a few are deflected', { size: 11, fill: INK }) + T(240, 312, 'red: a very few bounce back', { size: 11, fill: RED });   // short lines: one long caption ran off the canvas when printed at 9 pt
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 8 Unit 6 Reactivity ---------------- */
  // the reactivity series as a ladder; o.metals, o.mark = [names] highlighted, o.carbon true adds carbon and hydrogen markers
  F.sciSeries = (o = {}) => {
    const M = o.metals || ['potassium K', 'sodium Na', 'calcium Ca', 'magnesium Mg', 'aluminium Al', 'zinc Zn', 'iron Fe', 'lead Pb', 'copper Cu', 'silver Ag', 'gold Au'], n = M.length, mark = o.mark || [];
    const top = 46, h = (276 - top) / n;
    let s = T(240, 24, o.title || 'The reactivity series', { size: 15, bold: true });
    M.forEach((m, i) => { const y = top + i * h, hi = mark.some(k => m.startsWith(k)), c = `rgb(${Math.round(214 - i * 14)},${Math.round(69 + i * 12)},${Math.round(69 + i * 9)})`;
      s += `<rect x="150" y="${y}" width="180" height="${h - 3}" rx="5" fill="${hi ? GOLD : '#F4F7FB'}" stroke="${hi ? ORANGE : '#C9D4E3'}" stroke-width="${hi ? 2 : 1}"/><rect x="150" y="${y}" width="8" height="${h - 3}" fill="${c}"/>` + T(240, y + h / 2 + 3, m, { size: 12, bold: hi }); });
    s += arrow(110, 276, 110, 52, RED) + T(96, 150, 'more reactive', { size: 12, bold: true, fill: RED, anchor: 'middle' }).replace('<text', `<text transform="rotate(-90 96 150)"`);
    if (!o.metals) [[0, 2, 'react with cold water'], [3, 7, 'react with dilute acids'], [8, 10, 'no reaction with dilute acids']].forEach(([a, b, t]) => { const y0 = top + a * h, y1 = top + (b + 1) * h - 3;
      s += `<path d="M338 ${y0} h8 V${y1} h-8" fill="none" stroke="${GREY}" stroke-width="1.5"/>` + lines(352, (y0 + y1) / 2, t, 16, { size: 11, fill: GREY, anchor: 'start' }); });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 8 Unit 9 Pressure and diffusion ---------------- */
  // a tall bottle of water with three holes: the jet from the lowest hole goes furthest
  F.sciJets = () => {
    let s = T(240, 24, 'Pressure increases with depth', { size: 15, bold: true });
    s += `<path d="M120 36 V156 H200 V36" fill="none" stroke="${INK}" stroke-width="2.5"/><rect x="122" y="46" width="76" height="108" fill="${SKY}"/><rect x="104" y="157" width="96" height="113" fill="#B0BEC5"/>` + `<rect x="40" y="270" width="420" height="8" fill="#C8B79A"/>`;
    [[70, 138], [106, 197], [142, 220]].forEach(([y, r], i) => { const ex = 200 + r; s += `<path d="M200 ${y} Q${200 + r * 0.6} ${y} ${ex} 268" fill="none" stroke="${BLUE}" stroke-width="${3 + i}" class="sa a-flow"/>` + `<circle cx="200" cy="${y}" r="3" fill="${INK}"/>`; });
    s += T(110, 74, 'shallow', { size: 11, anchor: 'end' }) + T(110, 146, 'deep', { size: 11, anchor: 'end' }) + T(240, 300, 'deepest hole: most water above, highest pressure', { size: 11.5, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // diffusion of a dye drop: still in the middle of the cold water (o.stage 0..1), almost even in the hot water
  F.sciDiffuse = (o = {}) => {
    const st = o.stage == null ? 0.6 : o.stage, rn = q => ((Math.sin(q * 91.7) * 43758.5453) % 1 + 1) % 1;
    const beaker = (cx, label, col, dots) => `<path d="M${cx - 70} 80 V260 Q${cx - 70} 272 ${cx - 58} 272 H${cx + 58} Q${cx + 70} 272 ${cx + 70} 260 V80" fill="${col}" stroke="${INK}" stroke-width="2.2"/>`
      + dots.map(([x, y]) => `<circle cx="${(cx + x).toFixed(1)}" cy="${y.toFixed(1)}" r="3.4" fill="#8E24AA"/>`).join('') + T(cx, 296, label, { size: 13, bold: true });
    const drop = Array.from({ length: 46 }, (_, k) => { const a = rn(k) * Math.PI * 2, r = Math.sqrt(rn(k + 77)) * (18 + st * 28); return [Math.cos(a) * r * 1.1, 180 + Math.sin(a) * r * 0.9]; });
    return { svg: W(T(240, 30, 'A drop of dye after a few minutes', { size: 15, bold: true }) + beaker(130, 'cold water', '#E3F2FD', drop) + beaker(350, 'hot water', '#FDECEA', AF.dots('gas', 46, 140, 192, 7, 1).map(([x, y]) => [x - 70, y + 80]))), a: {} };
  };

  /* ---------------- Stage 8 Unit 10 Light ---------------- */
  // additive colour mixing: red, green and blue spotlights overlapping on a dark screen
  F.sciColours = () => {
    let s = `<rect x="60" y="20" width="360" height="280" rx="12" fill="#111"/>` + `<g style="mix-blend-mode:screen">` +
      [[200, 130, '#FF0000'], [280, 130, '#00FF00'], [240, 200, '#0000FF']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="78" fill="${c}" style="mix-blend-mode:screen"/>`).join('') + '</g>';
    s += T(122, 62, 'red', { size: 13, bold: true, fill: '#fff' }) + T(364, 62, 'green', { size: 13, bold: true, fill: '#fff' }) + T(240, 292, 'blue', { size: 13, bold: true, fill: '#fff' });
    s += T(240, 112, 'yellow', { size: 11, bold: true, fill: '#111' }) + T(196, 196, 'magenta', { size: 11, bold: true, fill: '#111' }) + T(288, 196, 'cyan', { size: 11, bold: true, fill: '#111' }) + T(240, 160, 'white', { size: 11, bold: true, fill: '#111' });
    return { svg: W(s).replace(/rgb\(255,0,0\)|rgb\(0,255,0\)|rgb\(0,0,255\)/g, m => m), a: {} };
  };

  /* ---------------- Stage 8 Unit 11 Magnetism ---------------- */
  // magnetic field of a bar magnet with arrows from N to S; o.pair 'attract' | 'repel' shows two magnets
  F.sciField = (o = {}) => {
    const head = (x, y, dir) => `<path d="M${x + 6 * dir} ${y} L${x - 5 * dir} ${y - 5} L${x - 5 * dir} ${y + 5}Z" fill="${BLUE}"/>`;
    const mag = (x, flip) => `<rect x="${x}" y="148" width="60" height="28" fill="${flip ? BLUE : RED}"/><rect x="${x + 60}" y="148" width="60" height="28" fill="${flip ? RED : BLUE}"/>` + T(x + 30, 167, flip ? 'S' : 'N', { size: 14, bold: true, fill: '#fff' }) + T(x + 90, 167, flip ? 'N' : 'S', { size: 14, bold: true, fill: '#fff' });
    let s = '';
    if (!o.pair) {
      const x0 = 180, x1 = 300, cy = 162;
      [30, 60, 95, 130].forEach((h, i) => { [-1, 1].forEach(sg => { const y = cy + sg * 14, cpy = cy + sg * (h + 20);
        s += `<path d="M${x0} ${y} C${x0 - 40 - i * 20} ${cpy} ${x1 + 40 + i * 20} ${cpy} ${x1} ${y}" fill="none" stroke="${GREY}" stroke-width="1.6"/>` + head(240, cy + sg * (h * 0.75 + 15), 1); }); });
      s += `<line x1="40" y1="${cy}" x2="${x0}" y2="${cy}" stroke="${GREY}" stroke-width="1.6"/>` + head(110, cy, -1) + `<line x1="${x1}" y1="${cy}" x2="440" y2="${cy}" stroke="${GREY}" stroke-width="1.6"/>` + head(380, cy, -1);
      s += mag(x0, false) + T(240, 306, 'field lines go from N to S; closest together (strongest) at the poles', { size: 11.5, fill: GREY });
    } else if (o.pair === 'attract') {
      [-24, -8, 8, 24].forEach(d => { s += `<line x1="170" y1="${162 + d}" x2="310" y2="${162 + d}" stroke="${GREY}" stroke-width="1.6"/>` + head(240, 162 + d, -1); });
      s += mag(50, false).replace(/S<\/text>/, 'S</text>') + mag(310, false) + T(240, 60, 'unlike poles attract: the field lines join up', { size: 13, bold: true });
      s = s.replace(mag(310, false), '') + mag(310, false);
    } else {
      [-1, 1].forEach(sg => [20, 44].forEach(h => { s += `<path d="M170 ${162 + sg * 6} Q215 ${162 + sg * h} 222 ${162 + sg * (h + 60)}" fill="none" stroke="${GREY}" stroke-width="1.6"/><path d="M310 ${162 + sg * 6} Q265 ${162 + sg * h} 258 ${162 + sg * (h + 60)}" fill="none" stroke="${GREY}" stroke-width="1.6"/>`; }));
      s += mag(50, false) + mag(310, true) + T(240, 40, 'like poles repel: the field lines push apart', { size: 13, bold: true }) + T(240, 290, 'a neutral point between the magnets', { size: 11, fill: GREY });
    }
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 8 Unit 13 Climate ---------------- */
  // the same beam of sunlight on the Earth near the equator (small bright patch) and near a pole (spread out)
  F.sciSunAngle = () => {
    const cx = 300, cy = 170, R = 120;
    let s = T(240, 24, 'The same sunlight, spread over different areas', { size: 14, bold: true }) + `<circle cx="${cx}" cy="${cy}" r="${R}" fill="#66BB6A" stroke="${DGREEN}" stroke-width="2"/><line x1="${cx - R - 10}" y1="${cy}" x2="${cx + R + 10}" y2="${cy}" stroke="#fff" stroke-dasharray="5 4"/>`;
    s += T(cx + R + 14, cy + 4, 'equator', { size: 11, anchor: 'start' });
    const beam = (y, c) => `<path d="M30 ${y - 14} H${cx - Math.sqrt(R * R - (y - 14 - cy) ** 2)} L${cx - Math.sqrt(R * R - (y + 14 - cy) ** 2)} ${y + 14} H30Z" fill="${c}" opacity=".75"/>`;
    s += beam(cy, GOLD) + beam(cy - 96, GOLD);
    s += `<path d="M${cx - R + 2} ${cy - 14} A${R} ${R} 0 0 1 ${cx - R + 2} ${cy + 14}" stroke="${RED}" stroke-width="6" fill="none"/>`;
    const a1 = Math.asin((cy - 110 - cy) / R), a2 = Math.asin((cy - 82 - cy) / R);
    s += `<path d="M${cx - R * Math.cos(a1)} ${cy - 110} A${R} ${R} 0 0 1 ${cx - R * Math.cos(a2)} ${cy - 82}" stroke="${ORANGE}" stroke-width="6" fill="none"/>`;
    s += T(24, cy + 40, 'equator: small, hot patch', { size: 11.5, bold: true, fill: RED, anchor: 'start' }) + T(24, 52, 'pole: spread out, cooler', { size: 11.5, bold: true, fill: ORANGE, anchor: 'start' });
    return { svg: W(s), a: {} };
  };
  // the greenhouse effect: sunlight in, heat out, some heat trapped by greenhouse gases
  F.sciGreenhouse = () => {
    let s = `<rect x="0" y="230" width="480" height="90" fill="#8BC34A"/>` + T(240, 300, 'Earth', { size: 13, bold: true, fill: '#fff' });
    s += `<rect x="0" y="70" width="480" height="40" fill="#B3E5FC" opacity=".6"/>` + T(400, 94, 'greenhouse gases', { size: 11.5, bold: true, fill: BLUE });
    s += ICON.sun(50, 36) + arrow(80, 50, 170, 226, GOLD) + T(118, 150, 'sunlight passes in', { size: 11.5, bold: true, fill: '#B8860B', anchor: 'end' });
    s += arrow(230, 226, 290, 20, RED) + T(300, 30, 'some heat escapes', { size: 11.5, fill: RED, anchor: 'start' });
    s += `<path d="M330 226 L370 112 L410 226" fill="none" stroke="${RED}" stroke-width="2.4"/>` + arrow(390, 170, 410, 224, RED) + T(370, 256, 'some heat is trapped', { size: 11.5, bold: true, fill: '#fff' });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 9 Unit 10 Thermal energy ---------------- */
  // a convection current in a room heated by a radiator on one wall
  F.sciConvection = () => {
    let s = `<rect x="40" y="30" width="400" height="260" fill="#FBFCFE" stroke="${INK}" stroke-width="2.5"/>` + `<rect x="50" y="200" width="22" height="80" rx="4" fill="${RED}"/>` + T(61, 192, 'heater', { size: 11, bold: true, fill: RED });
    s += `<path d="M90 250 C90 120 90 60 180 60 H360 C420 60 420 120 420 180 C420 260 380 270 300 270 H120" fill="none" stroke="${GREY}" stroke-width="2" stroke-dasharray="8 8" class="sa a-flow"/>`;
    s += arrow(90, 160, 90, 110, RED) + arrow(260, 60, 320, 60, ORANGE) + arrow(420, 140, 420, 200, BLUE) + arrow(260, 270, 190, 270, BLUE);
    s += T(110, 130, 'warm air rises', { size: 12, bold: true, fill: RED, anchor: 'start' }) + T(240, 90, 'spreads out', { size: 12, fill: ORANGE }) + T(410, 120, 'cools, sinks', { size: 12, bold: true, fill: BLUE, anchor: 'end' }) + T(240, 255, 'cool air flows to the heater', { size: 12, fill: BLUE });
    s += T(240, 312, 'a convection current', { size: 12, fill: GREY });
    return { svg: W(s), a: {} };
  };

  // red blood cells: a disc seen from above (pale centre, no nucleus) and its biconcave side view; o.sickle adds a sickle-shaped cell; o.letters puts A, B (C) under them
  F.rbc = (o = {}) => {
    const disc = (x, y) => `<circle cx="${x}" cy="${y}" r="52" fill="#D64545" stroke="#8E1F1F" stroke-width="3"/><circle cx="${x}" cy="${y}" r="24" fill="#EE8F8F"/>`;
    const side = (x, y) => `<path d="M${x - 58} ${y} C${x - 58} ${y - 30} ${x - 34} ${y - 26} ${x} ${y - 12} C${x + 34} ${y - 26} ${x + 58} ${y - 30} ${x + 58} ${y} C${x + 58} ${y + 30} ${x + 34} ${y + 26} ${x} ${y + 12} C${x - 34} ${y + 26} ${x - 58} ${y + 30} ${x - 58} ${y}Z" fill="#D64545" stroke="#8E1F1F" stroke-width="3"/>`;
    const sickle = (x, y) => `<path d="M${x - 60} ${y + 18} C${x - 40} ${y - 46} ${x + 40} ${y - 46} ${x + 60} ${y + 18} C${x + 30} ${y - 12} ${x - 30} ${y - 12} ${x - 60} ${y + 18}Z" fill="#C43C3C" stroke="#8E1F1F" stroke-width="3"/>`;
    const xs = o.sickle ? [90, 240, 390] : [140, 340], lab = o.letters ? ['A', 'B', 'C'] : ['seen from above', 'seen from the side', 'sickle cell'];
    let s = disc(xs[0], 150) + side(xs[1], 150) + (o.sickle ? sickle(xs[2], 150) : '');
    xs.forEach((x, i) => { s += T(x, 250, lab[i], { size: 13, bold: true }); });
    return { svg: W(s), a: { centre: [xs[0], 150], edge: [xs[0] + 52, 150] } };
  };

  /* Living things for classification, keys and food chains (Dec 2026). Each is drawn round (0, 0) inside about ±55 × ±42.
     F.sciLife: o.items = [{a: name, t: caption}] (2–8, in a grid; o.cols), o.title. Names: see LIFE below. */
  const LO = `stroke="${INK}" stroke-width="2" stroke-linejoin="round"`, lEye = (x, y, r = 3) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${INK}"/>`;
  const lLegs = (pts) => pts.map(p => `<path d="${p}" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`).join('');
  const LIFE = {
    fish: () => `<path d="M-46 0 C-30 -26 22 -26 34 0 C22 26 -30 26 -46 0Z" fill="#7FB3E8" ${LO}/><path d="M32 0 L56 -20 L52 0 L56 20Z" fill="#5C93CF" ${LO}/><path d="M-6 -18 L6 -32 L14 -16Z" fill="#5C93CF" ${LO}/><path d="M-26 -6 q6 6 0 12" fill="none" stroke="${INK}" stroke-width="1.6"/>${lEye(-34, -4)}`,
    shark: () => `<path d="M-56 4 C-40 -16 20 -20 40 -2 L56 -22 L50 4 L56 26 L38 10 C14 22 -36 20 -56 4Z" fill="#9AA8B8" ${LO}/><path d="M-8 -14 L4 -40 L14 -16Z" fill="#9AA8B8" ${LO}/><path d="M-34 6 h10 M-30 10 h8" stroke="${INK}" stroke-width="1.4"/>${lEye(-44, -1, 2.5)}`,
    bird: () => `<ellipse cx="0" cy="6" rx="34" ry="22" fill="#F3BF69" ${LO}/><circle cx="-28" cy="-16" r="14" fill="#F3BF69" ${LO}/><path d="M-41 -18 L-56 -13 L-41 -10Z" fill="#F08A4B" ${LO}/><path d="M-6 -2 C10 -18 30 -14 40 0 C24 2 8 6 -6 -2Z" fill="#E0A445" ${LO}/><path d="M32 4 L54 -6 L50 10Z" fill="#E0A445" ${LO}/>${lLegs(['M-6 26 v14 l-6 4 M-6 40 l5 4', 'M8 26 v14 l-6 4 M8 40 l5 4'])}${lEye(-31, -19)}`,
    frog: () => `<path d="M-40 18 C-44 -10 -20 -24 0 -24 C20 -24 44 -10 40 18 C30 26 -30 26 -40 18Z" fill="#6CC070" ${LO}/><circle cx="-16" cy="-24" r="9" fill="#6CC070" ${LO}/><circle cx="16" cy="-24" r="9" fill="#6CC070" ${LO}/>${lEye(-16, -25, 3.5)}${lEye(16, -25, 3.5)}<path d="M-14 -6 q14 8 28 0" fill="none" stroke="${INK}" stroke-width="1.8"/><path d="M-40 16 C-54 20 -56 34 -44 36 h-10 M40 16 C54 20 56 34 44 36 h10 M-20 22 l-8 16 h-8 M20 22 l8 16 h8" fill="none" stroke="${INK}" stroke-width="2.2" stroke-linecap="round"/>`,
    lizard: () => `<path d="M-52 2 C-48 -8 -36 -10 -26 -8 C-6 -12 14 -10 26 -4 C40 2 50 10 58 22 C44 14 34 10 22 10 C6 14 -14 12 -26 8 C-36 10 -48 10 -52 2Z" fill="#9CCB6A" ${LO}/>${lLegs(['M-18 -9 l-6 -14 l-6 -2', 'M-16 10 l-8 14 l-6 2', 'M12 -9 l6 -14 l6 -2', 'M14 11 l8 14 l6 2'])}${lEye(-40, -2, 2.5)}<path d="M-10 -2 h4 M0 0 h4 M10 -1 h4" stroke="#5E8A33" stroke-width="2"/>`,
    snake: () => `<path d="M-54 10 C-40 -14 -22 -14 -12 6 C-2 26 16 26 26 4 C34 -12 46 -12 54 -4" fill="none" stroke="#8C9A3A" stroke-width="12" stroke-linecap="round"/><path d="M-54 10 C-40 -14 -22 -14 -12 6 C-2 26 16 26 26 4 C34 -12 46 -12 54 -4" fill="none" stroke="${INK}" stroke-width="1" stroke-dasharray="3 5"/>${lEye(50, -6, 2)}<path d="M58 -4 l6 -2 M58 -4 l6 2" stroke="#D64545" stroke-width="1.6"/>`,
    cat: () => `<ellipse cx="6" cy="6" rx="34" ry="18" fill="#F2B279" ${LO}/><circle cx="-32" cy="-12" r="15" fill="#F2B279" ${LO}/><path d="M-44 -22 L-42 -38 L-32 -26Z M-28 -26 L-20 -38 L-18 -22Z" fill="#F2B279" ${LO}/><path d="M38 0 C54 -6 56 -26 46 -34" fill="none" stroke="${INK}" stroke-width="6" stroke-linecap="round"/><path d="M38 0 C54 -6 56 -26 46 -34" fill="none" stroke="#F2B279" stroke-width="3.6" stroke-linecap="round"/>${lLegs(['M-16 20 v18', 'M-4 22 v16', 'M22 22 v16', 'M32 20 v18'])}${lEye(-37, -14, 2.4)}${lEye(-27, -14, 2.4)}<path d="M-32 -8 l-3 3 h6Z" fill="${INK}"/>`,
    rabbit: () => `<ellipse cx="8" cy="10" rx="30" ry="20" fill="#C9B8A6" ${LO}/><circle cx="-24" cy="-6" r="14" fill="#C9B8A6" ${LO}/><path d="M-30 -18 C-36 -44 -26 -48 -24 -20 M-20 -19 C-18 -46 -6 -44 -14 -18" fill="#C9B8A6" ${LO}/><circle cx="38" cy="4" r="7" fill="#fff" ${LO}/>${lLegs(['M-6 28 h-12', 'M22 28 h-10'])}${lEye(-28, -8, 2.4)}`,
    fox: () => `<ellipse cx="4" cy="6" rx="32" ry="16" fill="#E8813A" ${LO}/><path d="M-26 -4 L-54 4 L-30 14Z" fill="#E8813A" ${LO}/><path d="M-36 -2 L-34 -22 L-26 -8Z M-26 -6 L-18 -22 L-18 -4Z" fill="#E8813A" ${LO}/><path d="M34 2 C52 -2 58 14 50 24 C44 14 38 12 32 12Z" fill="#E8813A" ${LO}/><path d="M52 20 l4 6 l-8 -2Z" fill="#fff"/>${lLegs(['M-14 20 v16', 'M-2 21 v15', 'M18 21 v15', 'M28 20 v16'])}${lEye(-36, 2, 2.2)}<circle cx="-53" cy="4" r="2.4" fill="${INK}"/>`,
    whale: () => `<path d="M-56 4 C-52 -24 10 -28 25 -6 C31 0 36 -4 37 -14 C28 -16 22 -22 20 -30 C29 -31 36 -27 40 -21 C44 -27 50 -31 58 -30 C56 -22 51 -16 43 -14 C44 2 38 12 28 9 C12 24 -46 26 -56 4Z" fill="#5C7FA8" ${LO}/><path d="M-50 10 C-30 18 0 18 20 12" fill="none" stroke="#DCE6F2" stroke-width="5"/><path d="M-30 -24 q-4 -12 -12 -14 M-30 -24 q4 -12 12 -14" fill="none" stroke="#7FB3E8" stroke-width="2.4"/>${lEye(-40, -2, 2.4)}`,
    bat: () => `<path d="M0 -8 C-14 -26 -40 -30 -56 -16 C-46 -14 -44 -4 -48 4 C-38 -2 -30 0 -26 8 C-18 2 -8 4 -4 10Z M0 -8 C14 -26 40 -30 56 -16 C46 -14 44 -4 48 4 C38 -2 30 0 26 8 C18 2 8 4 4 10Z" fill="#6B5A7A" ${LO}/><ellipse cx="0" cy="2" rx="8" ry="14" fill="#6B5A7A" ${LO}/><path d="M-6 -10 l-2 -10 l6 6Z M6 -10 l2 -10 l-6 6Z" fill="#6B5A7A" ${LO}/>${lEye(-3, -6, 1.6)}${lEye(3, -6, 1.6)}`,
    insect: () => `<ellipse cx="-30" cy="0" rx="10" ry="9" fill="#5B4636" ${LO}/><ellipse cx="-10" cy="0" rx="12" ry="10" fill="#7A5C44" ${LO}/><ellipse cx="22" cy="0" rx="24" ry="14" fill="#7A5C44" ${LO}/>${lLegs(['M-12 8 l-8 18 l-6 4', 'M-8 9 l2 20 l-4 6', 'M-4 8 l12 18 l2 6', 'M-12 -8 l-8 -18 l-6 -4', 'M-8 -9 l2 -20 l-4 -6', 'M-4 -8 l12 -18 l2 -6', 'M-38 -4 l-12 -16', 'M-38 4 l-12 16'])}`,
    beetle: () => `<circle cx="-30" cy="0" r="9" fill="#2E3A2E" ${LO}/><path d="M-22 -16 C10 -22 40 -14 44 0 C40 14 10 22 -22 16Z" fill="#3C7A4A" ${LO}/><path d="M-22 0 H44" stroke="${INK}" stroke-width="2"/>${lLegs(['M-8 16 l-6 14', 'M8 17 l0 14', 'M24 15 l6 14', 'M-8 -16 l-6 -14', 'M8 -17 l0 -14', 'M24 -15 l6 -14', 'M-36 -4 l-12 -12', 'M-36 4 l-12 12'])}`,
    butterfly: () => `<path d="M0 0 C-10 -30 -50 -40 -50 -12 C-50 2 -24 6 0 0Z M0 0 C10 -30 50 -40 50 -12 C50 2 24 6 0 0Z" fill="#F3BF69" ${LO}/><path d="M0 2 C-8 22 -38 30 -34 10 C-32 4 -14 2 0 2Z M0 2 C8 22 38 30 34 10 C32 4 14 2 0 2Z" fill="#F08A4B" ${LO}/><circle cx="-30" cy="-16" r="5" fill="#fff" ${LO}/><circle cx="30" cy="-16" r="5" fill="#fff" ${LO}/><ellipse cx="0" cy="2" rx="4" ry="20" fill="${INK}"/><path d="M-1 -16 q-6 -14 -12 -16 M1 -16 q6 -14 12 -16" fill="none" stroke="${INK}" stroke-width="1.6"/>`,
    spider: () => `<circle cx="-12" cy="0" r="10" fill="#4A4A4A" ${LO}/><ellipse cx="14" cy="0" rx="18" ry="15" fill="#4A4A4A" ${LO}/>${lLegs(['M-10 -8 C-14 -24 -30 -30 -40 -22', 'M-6 -9 C-4 -28 -16 -38 -24 -40', 'M-6 9 C-4 28 -16 38 -24 40', 'M-10 8 C-14 24 -30 30 -40 22', 'M-14 -6 C-28 -12 -44 -8 -52 -2', 'M-14 6 C-28 12 -44 8 -52 2', 'M-4 -8 C4 -26 14 -34 22 -38', 'M-4 8 C4 26 14 34 22 38'])}${lEye(-18, -3, 1.8)}${lEye(-18, 3, 1.8)}`,
    crab: () => `<ellipse cx="0" cy="4" rx="30" ry="18" fill="#E2574C" ${LO}/><path d="M-26 -6 C-40 -18 -44 -30 -36 -36 C-30 -28 -28 -26 -22 -30 C-26 -20 -22 -14 -18 -10Z M26 -6 C40 -18 44 -30 36 -36 C30 -28 28 -26 22 -30 C26 -20 22 -14 18 -10Z" fill="#E2574C" ${LO}/>${lLegs(['M-28 4 l-20 4 l-8 10', 'M-24 12 l-18 10 l-6 10', 'M-18 18 l-12 14 l-2 8', 'M-10 21 l-6 14 l0 8', 'M28 4 l20 4 l8 10', 'M24 12 l18 10 l6 10', 'M18 18 l12 14 l2 8', 'M10 21 l6 14 l0 8'])}${lEye(-8, -16, 2.6)}${lEye(8, -16, 2.6)}<path d="M-8 -14 v-6 M8 -14 v-6" stroke="${INK}" stroke-width="2"/>`,
    snail: () => `<path d="M-52 24 C-50 14 -30 14 -10 16 H40 C50 16 54 24 50 26 H-48 C-52 26 -52 25 -52 24Z" fill="#D9C2A3" ${LO}/><path d="M-50 18 l-6 -18 M-44 16 l-2 -16" stroke="${INK}" stroke-width="2"/>${lEye(-56, 0, 2.4)}${lEye(-46, 0, 2.4)}<circle cx="12" cy="-4" r="26" fill="#C98B4B" ${LO}/><path d="M12 -4 a4 4 0 0 1 8 0 a8 8 0 0 1 -16 0 a12 12 0 0 1 24 0 a16 16 0 0 1 -32 0" fill="none" stroke="${INK}" stroke-width="2"/>`,
    worm: () => `<path d="M-54 6 C-40 -16 -20 -16 -6 2 C8 20 28 20 42 0 C46 -6 52 -8 56 -4" fill="none" stroke="#C97B84" stroke-width="13" stroke-linecap="round"/><path d="M-54 6 C-40 -16 -20 -16 -6 2 C8 20 28 20 42 0 C46 -6 52 -8 56 -4" fill="none" stroke="#9E5560" stroke-width="13" stroke-dasharray="1.6 6" stroke-linecap="butt"/>`,
    jellyfish: () => `<path d="M-36 0 C-36 -40 36 -40 36 0 Z" fill="#C7B2E8" ${LO}/><path d="M-36 0 H36" stroke="${INK}" stroke-width="2"/>${lLegs(['M-26 0 c-6 12 6 22 0 36', 'M-12 0 c-6 12 6 22 0 38', 'M2 0 c-6 12 6 22 0 40', 'M16 0 c-6 12 6 22 0 38', 'M28 0 c-6 12 6 22 0 34'])}`,
    mushroom: () => `<path d="M-44 -2 C-40 -40 40 -40 44 -2 Z" fill="#D64545" ${LO}/><circle cx="-18" cy="-20" r="5" fill="#fff"/><circle cx="10" cy="-26" r="6" fill="#fff"/><circle cx="26" cy="-12" r="4" fill="#fff"/><path d="M-12 -2 C-14 20 -14 34 -16 40 H16 C14 34 14 20 12 -2Z" fill="#F4ECDC" ${LO}/>`,
    bacterium: () => `<rect x="-40" y="-16" width="80" height="32" rx="16" fill="#9ED6A2" ${LO}/><path d="M-20 -4 c6 -8 12 8 18 0 c6 -8 12 8 18 0" fill="none" stroke="#2E7D32" stroke-width="2"/><path d="M40 0 c8 -8 12 8 20 0" fill="none" stroke="${INK}" stroke-width="1.6"/>`,
    virus: () => { let s = `<circle cx="0" cy="0" r="26" fill="#F7C6C6" ${LO}/><circle cx="0" cy="0" r="13" fill="none" stroke="#B03A3A" stroke-width="2" stroke-dasharray="4 3"/>`;
      for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, x = 26 * Math.cos(a), y = 26 * Math.sin(a); s += `<path d="M${x} ${y} L${x * 1.42} ${y * 1.42}" stroke="${INK}" stroke-width="2"/><circle cx="${x * 1.48}" cy="${y * 1.48}" r="4" fill="#D64545" ${LO}/>`; } return s; },
    grass: () => `<path d="M-40 34 H40" stroke="#8B6B3E" stroke-width="3"/>` + [-34, -22, -10, 2, 14, 26, 36].map((x, i) => `<path d="M${x} 34 C${x + (i % 2 ? 6 : -6)} 10 ${x + (i % 2 ? -4 : 8)} -10 ${x + (i % 2 ? 10 : -8)} ${-30 + (i % 3) * 8}" fill="none" stroke="#3FA34D" stroke-width="4" stroke-linecap="round"/>`).join(''),
    tree: () => `<rect x="-7" y="6" width="14" height="34" fill="#8B5A2B" ${LO}/><circle cx="-16" cy="-6" r="20" fill="#3FA34D" ${LO}/><circle cx="16" cy="-6" r="20" fill="#3FA34D" ${LO}/><circle cx="0" cy="-22" r="22" fill="#4CB35A" ${LO}/>`,
    conifer: () => `<rect x="-6" y="24" width="12" height="16" fill="#8B5A2B" ${LO}/><path d="M0 -40 L24 -10 H12 L32 12 H16 L38 28 H-38 L-16 12 H-32 L-12 -10 H-24Z" fill="#2E7D32" ${LO}/><ellipse cx="10" cy="4" rx="4" ry="6" fill="#8B5A2B"/>`,
    fern: () => `<path d="M0 40 C0 10 6 -20 20 -40" fill="none" stroke="#2E7D32" stroke-width="3"/>` + [0, 1, 2, 3, 4, 5, 6].map(i => { const y = 30 - i * 11, x = i * 2.6; return `<path d="M${x} ${y} q-16 -4 -${26 - i * 3} -${2 + i}" fill="none" stroke="#3FA34D" stroke-width="5" stroke-linecap="round"/><path d="M${x} ${y} q16 -6 ${26 - i * 3} -${8 + i}" fill="none" stroke="#3FA34D" stroke-width="5" stroke-linecap="round"/>`; }).join(''),
    moss: () => `<path d="M-46 34 C-40 14 40 14 46 34Z" fill="#5E8A33" ${LO}/>` + [-34, -22, -10, 2, 14, 26, 38].map((x, i) => `<path d="M${x} 24 V${4 - (i % 3) * 6}" stroke="#7BB341" stroke-width="3"/><path d="M${x} ${4 - (i % 3) * 6} q4 -6 0 -12" fill="none" stroke="#8B6B3E" stroke-width="2"/>`).join(''),
    flower: () => `<path d="M0 40 V-4" stroke="#3FA34D" stroke-width="4"/><path d="M0 22 C-20 14 -26 24 -26 30 C-14 30 -6 28 0 22Z M0 12 C20 4 26 14 26 20 C14 20 6 18 0 12Z" fill="#4CB35A" ${LO}/>` + [0, 1, 2, 3, 4, 5].map(i => { const a = i * Math.PI / 3; return `<ellipse cx="${12 * Math.cos(a)}" cy="${-16 + 12 * Math.sin(a)}" rx="9" ry="6" transform="rotate(${i * 60} ${12 * Math.cos(a)} ${-16 + 12 * Math.sin(a)})" fill="#F3BF69" ${LO}/>`; }).join('') + `<circle cx="0" cy="-16" r="7" fill="#F08A4B" ${LO}/>`,
    seaweed: () => `<path d="M-30 40 C-40 10 -20 -10 -30 -40 M0 40 C10 10 -10 -14 4 -42 M28 40 C20 12 38 -6 26 -36" fill="none" stroke="#2E8B57" stroke-width="7" stroke-linecap="round"/>`,
    algae: () => [[-24, -10], [0, 8], [22, -14], [-6, -26], [26, 16], [-28, 18]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="10" fill="#9ED6A2" ${LO}/><circle cx="${x + 2}" cy="${y - 2}" r="3" fill="#2E7D32"/>`).join(''),
    leafAsh: () => `<path d="M0 44 V-42" stroke="#5E8A33" stroke-width="3"/>` + [-30, -12, 6, 24].map(y => `<ellipse cx="-14" cy="${y}" rx="14" ry="6" transform="rotate(-20 -14 ${y})" fill="#6CC070" ${LO}/><ellipse cx="14" cy="${y}" rx="14" ry="6" transform="rotate(20 14 ${y})" fill="#6CC070" ${LO}/>`).join('') + `<ellipse cx="0" cy="-44" rx="6" ry="13" fill="#6CC070" ${LO}/>`,
    leafHolly: () => `<path d="M0 -42 L8 -30 L20 -32 L16 -18 L28 -12 L18 -2 L26 10 L14 14 L16 28 L4 24 L0 40 L-4 24 L-16 28 L-14 14 L-26 10 L-18 -2 L-28 -12 L-16 -18 L-20 -32 L-8 -30Z" fill="#2E7D32" ${LO}/><path d="M0 40 V-36" stroke="#9ED6A2" stroke-width="2"/>`,
    leafBeech: () => `<path d="M0 -42 C26 -30 30 10 0 40 C-30 10 -26 -30 0 -42Z" fill="#6CC070" ${LO}/><path d="M0 40 V-38 M0 -24 l14 -6 M0 -12 l16 -6 M0 0 l16 -6 M0 12 l14 -6 M0 -24 l-14 -6 M0 -12 l-16 -6 M0 0 l-16 -6 M0 12 l-14 -6" fill="none" stroke="#2E7D32" stroke-width="1.5"/>`,
    leafMaple: () => `<path d="M0 40 V10 M0 10 L-6 -2 L-28 4 L-22 -10 L-40 -20 L-24 -22 L-28 -38 L-12 -30 L0 -46 L12 -30 L28 -38 L24 -22 L40 -20 L22 -10 L28 4 L6 -2Z" fill="#E8813A" ${LO}/>`,
    yeast: () => [[-16, 0, 16], [12, -6, 13], [26, 10, 7], [-2, 20, 9]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#F4E3B5" ${LO}/><circle cx="${x}" cy="${y}" r="${r / 3}" fill="#C9A66B"/>`).join(''),
    turtle: () => `<ellipse cx="0" cy="0" rx="36" ry="24" fill="#6B8E4E" ${LO}/><path d="M-20 -14 L0 -20 L20 -14 L22 6 L0 14 L-22 6Z" fill="none" stroke="#3E5A2A" stroke-width="2"/><ellipse cx="-46" cy="-2" rx="12" ry="9" fill="#9CCB6A" ${LO}/><path d="M-22 18 C-34 30 -46 32 -50 26 C-40 22 -34 16 -30 12Z M22 18 C34 30 46 32 50 26 C40 22 34 16 30 12Z M-20 -20 C-30 -32 -40 -34 -44 -28 C-36 -24 -30 -20 -28 -16Z M20 -20 C30 -32 40 -34 44 -28 C36 -24 30 -20 28 -16Z" fill="#9CCB6A" ${LO}/>${lEye(-50, -4, 2)}`,
    shrimp: () => `<path d="M-40 6 C-36 -20 20 -26 40 -6 C30 -4 26 4 22 10 C8 4 -20 8 -40 6Z" fill="#F4A6A0" ${LO}/><path d="M40 -6 L54 -16 L52 0 L56 12 L40 4" fill="#F4A6A0" ${LO}/><path d="M-36 -2 q-14 -20 -20 -30 M-36 0 q-18 -10 -22 -14" fill="none" stroke="${INK}" stroke-width="1.4"/>${lLegs(['M-26 7 l-6 12', 'M-18 7 l-4 13', 'M-10 7 l-2 13', 'M-2 7 l0 13', 'M6 8 l2 12'])}${lEye(-30, -6, 2.2)}`,
    mouse: () => `<ellipse cx="6" cy="8" rx="30" ry="18" fill="#B0A39A" ${LO}/><path d="M-24 2 L-50 12 L-22 18Z" fill="#B0A39A" ${LO}/><circle cx="-22" cy="-8" r="9" fill="#D9C2B8" ${LO}/><path d="M36 12 C50 14 54 0 60 -6" fill="none" stroke="${INK}" stroke-width="2"/>${lLegs(['M-14 21 v11', 'M-5 25 v7', 'M17 25 v7', 'M26 21 v11'])}${lEye(-34, 6, 2.2)}<circle cx="-50" cy="12" r="2" fill="${INK}"/>`,
    caterpillar: () => [-40, -26, -12, 2, 16, 30].map((x, i) => `<circle cx="${x}" cy="${i % 2 ? 4 : 0}" r="11" fill="${i === 0 ? '#7CB342' : '#9CCC65'}" ${LO}/>`).join('') + `${lEye(-44, -3, 2)}<path d="M-44 -10 l-4 -10 M-38 -10 l2 -10" stroke="${INK}" stroke-width="1.8"/>` + lLegs(['M-26 12 v8', 'M-12 12 v8', 'M2 14 v8', 'M16 12 v8', 'M30 14 v8']),
    ladybird: () => `<circle cx="-32" cy="0" r="11" fill="${INK}"/><path d="M-24 -26 C10 -34 40 -18 40 0 C40 18 10 34 -24 26 C-30 12 -30 -12 -24 -26Z" fill="#D64545" ${LO}/><path d="M-26 0 H40" stroke="${INK}" stroke-width="2"/><circle cx="0" cy="-14" r="6" fill="${INK}"/><circle cx="20" cy="-10" r="5" fill="${INK}"/><circle cx="0" cy="14" r="6" fill="${INK}"/><circle cx="20" cy="10" r="5" fill="${INK}"/>${lLegs(['M-12 24 l-4 10', 'M6 26 l0 10', 'M24 20 l4 10', 'M-12 -24 l-4 -10', 'M6 -26 l0 -10', 'M24 -20 l4 -10'])}`,
    aphid: () => `<ellipse cx="4" cy="0" rx="30" ry="18" fill="#8BC34A" ${LO}/><circle cx="-30" cy="-2" r="10" fill="#8BC34A" ${LO}/>${lLegs(['M-10 14 l-8 14', 'M4 16 l0 14', 'M18 14 l8 14', 'M-10 -14 l-8 -14', 'M4 -16 l0 -14', 'M18 -14 l8 -14', 'M-36 -8 q-10 -16 -20 -20', 'M-36 -4 q-14 -6 -22 -4'])}${lEye(-34, -4, 2)}`,
    seeds: () => [[-24, 6], [-4, -6], [16, 8], [30, -10], [-14, 22], [6, 24]].map(([x, y], i) => `<ellipse cx="${x}" cy="${y}" rx="9" ry="6" transform="rotate(${i * 37} ${x} ${y})" fill="#C9A66B" ${LO}/>`).join(''),
    leaf: () => `<path d="M-40 30 C-46 -20 0 -38 42 -34 C40 10 4 38 -40 30Z" fill="#6CC070" ${LO}/><path d="M-40 30 L30 -26 M-14 8 l-2 -18 M4 -6 l0 -18 M-14 8 l18 2 M4 -6 l18 2" fill="none" stroke="#2E7D32" stroke-width="2"/>`,
    bread: () => `<path d="M-44 30 V-6 C-50 -36 50 -36 44 -6 V30Z" fill="#F2D49B" ${LO}/><path d="M-36 24 V-4 C-40 -26 40 -26 36 -4 V24Z" fill="#FBE8C4"/>` + [[-16, -6, 7], [8, 6, 9], [20, -12, 5], [-10, 14, 5]].map(([x, y, r]) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#7CA36B" opacity=".9"/>`).join(''),
    owl: () => `<ellipse cx="0" cy="6" rx="30" ry="36" fill="#A1887F" ${LO}/><path d="M-26 -22 L-30 -40 L-14 -30Z M26 -22 L30 -40 L14 -30Z" fill="#A1887F" ${LO}/><circle cx="-12" cy="-14" r="11" fill="#fff" ${LO}/><circle cx="12" cy="-14" r="11" fill="#fff" ${LO}/>${lEye(-12, -14, 5)}${lEye(12, -14, 5)}<path d="M-4 -4 L0 4 L4 -4Z" fill="#F3BF69" ${LO}/><path d="M-16 20 q16 8 32 0 M-14 30 q14 6 28 0" fill="none" stroke="#6D4C41" stroke-width="2"/>`,
    phyto: () => [[-28, -8], [-6, 10], [18, -14], [32, 10], [-20, 22], [4, -26]].map(([x, y], i) => i % 2 ? `<rect x="${x - 14}" y="${y - 5}" width="28" height="10" rx="5" fill="#9ED6A2" ${LO}/>` : `<circle cx="${x}" cy="${y}" r="9" fill="#9ED6A2" ${LO}/><path d="M${x - 5} ${y} h10 M${x} ${y - 5} v10" stroke="#2E7D32" stroke-width="1.4"/>`).join(''),
    horse: () => `<path d="M-30 -4 C-30 -16 10 -18 22 -10 L30 -30 L38 -26 L36 -8 C34 0 28 2 24 0 C20 10 16 14 10 14 H-24 C-32 12 -34 4 -30 -4Z" fill="#A1887F" ${LO}/><path d="M-30 -4 C-40 0 -44 12 -42 20" fill="none" stroke="#6D4C41" stroke-width="4"/>${lLegs(['M-22 12 V40', 'M-12 14 V40', 'M8 14 V40', 'M16 12 V40'])}<path d="M24 -14 L18 -26" stroke="#6D4C41" stroke-width="4"/>${lEye(30, -20, 2)}`,
    camel: () => `<path d="M-34 6 C-36 -8 -30 -13 -20 -12 C-14 -32 4 -32 10 -12 C14 -9 18 -8 22 -8 L34 -26 L42 -22 L36 -4 C30 6 20 10 10 10 H-26 C-32 10 -34 8 -34 6Z" fill="#D9B98A" ${LO}/>${lLegs(['M-24 10 V40', 'M-14 10 V40', 'M8 10 V40', 'M16 10 V40'])}${lEye(38, -21, 2)}`,
    dog: () => `<ellipse cx="0" cy="6" rx="30" ry="16" fill="#C9A66B" ${LO}/><circle cx="-30" cy="-10" r="13" fill="#C9A66B" ${LO}/><path d="M-38 -16 C-46 -14 -46 2 -40 4" fill="#8B5A2B" ${LO}/><path d="M-42 -8 h-6" stroke="${INK}" stroke-width="3"/><path d="M30 0 Q40 -10 42 -20" fill="none" stroke="${INK}" stroke-width="3"/>${lLegs(['M-16 20 v18', 'M-4 21 v17', 'M14 21 v17', 'M24 20 v18'])}${lEye(-32, -13, 2.2)}`,
    panda: () => `<ellipse cx="0" cy="10" rx="30" ry="24" fill="#fff" ${LO}/><circle cx="0" cy="-20" r="18" fill="#fff" ${LO}/><circle cx="-14" cy="-34" r="6" fill="${INK}"/><circle cx="14" cy="-34" r="6" fill="${INK}"/><ellipse cx="-7" cy="-21" rx="5" ry="7" fill="${INK}"/><ellipse cx="7" cy="-21" rx="5" ry="7" fill="${INK}"/><circle cx="-7" cy="-21" r="1.8" fill="#fff"/><circle cx="7" cy="-21" r="1.8" fill="#fff"/><path d="M-26 0 C-34 12 -32 26 -22 30 M26 0 C34 12 32 26 22 30" fill="none" stroke="${INK}" stroke-width="9" stroke-linecap="round"/>`,
    person: () => `<circle cx="0" cy="-28" r="12" fill="#FFD8B5" ${LO}/><path d="M-16 40 V0 C-16 -10 16 -10 16 0 V40" fill="#3B7DD8" ${LO}/><path d="M-16 -2 L-28 22 M16 -2 L28 22" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`,
  };
  F.sciLife = (o = {}) => {
    const it = o.items || [], n = it.length, cols = o.cols || (n <= 4 ? n : Math.ceil(n / 2)), rows = Math.ceil(n / cols), top = o.title ? 34 : 6;
    const cw = 480 / cols, ch = (314 - top) / rows, one = n === 1 && !o.title, k = Math.min(cw / 125, (ch - 26) / 92, one ? 2.6 : 2.1);
    let s = o.title ? T(240, 24, o.title, { size: 15, bold: true }) : '';
    it.forEach((x, i) => { const cx = cw * (i % cols) + cw / 2, cy = top + ch * Math.floor(i / cols) + (ch - 22) / 2; const d = LIFE[x.a];
      s += d ? `<g transform="translate(${cx} ${cy}) scale(${k.toFixed(2)})">${d()}</g>` : T(cx, cy, '?', { size: 30, bold: true });
      if (x.t) s += lines(cx, cy + 46 * k + (one ? 18 : 12), x.t, Math.max(10, Math.floor(cw / 7.5)), { size: one ? 20 : 13, bold: true }); });
    return { svg: one ? alone(s, it[0].a) : W(s), a: {} };
  };

  /* Food chains and webs with drawn organisms: o.nodes = [{a (LIFE name, optional), t (name), x, y}] with x, y from 0 to 1;
     o.edges = [[i, j]] arrows from food i to eater j (the way energy flows). o.chain = [{a, t}] lays the nodes out in a row. */
  F.sciWeb = (o = {}) => {
    let N = (o.chain || o.nodes || []).map((n, i, A) => o.chain ? Object.assign({}, n, { x: (i + 0.5) / A.length, y: 0.5 }) : n);
    const E = o.chain ? N.slice(1).map((_, i) => [i, i + 1]) : (o.edges || []), top = o.title ? 34 : 6, k = o.chain ? Math.min(0.62, 1.9 / N.length) : 0.5, R = o.chain ? k * 72 : 36;
    const P = n => [R + 8 + n.x * (464 - 2 * R), top + R + 2 + n.y * (320 - top - 2 * R - 22)];
    let s = o.title ? T(240, 24, o.title, { size: 15, bold: true }) : '', id = 'w' + Math.random().toString(36).slice(2, 7);
    s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${INK}"/></marker></defs>`;
    E.forEach(([a, b]) => { const [x1, y1] = P(N[a]), [x2, y2] = P(N[b]), d = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / d, uy = (y2 - y1) / d, r1 = R + 4, r2 = R + 10;
      s += `<line x1="${(x1 + ux * r1).toFixed(1)}" y1="${(y1 + uy * r1).toFixed(1)}" x2="${(x2 - ux * r2).toFixed(1)}" y2="${(y2 - uy * r2).toFixed(1)}" stroke="${INK}" stroke-width="2.2" marker-end="url(#${id})"/>`; });
    N.forEach(n => { const [x, y] = P(n), d = n.a && LIFE[n.a];
      s += `<circle cx="${x}" cy="${y}" r="${R}" fill="#fff" stroke="#C9D4E3" stroke-width="1.5"/>` + (d ? `<g transform="translate(${x} ${y}) scale(${k.toFixed(2)})">${d()}</g>` : T(x, y + 8, n.t === '?' ? '?' : '', { size: 26, bold: true, fill: BLUE }));
      if (n.t && !(n.t === '?' && !d)) s += T(x, y + R + 14, n.t, { size: 12.5, bold: true }); });
    return { svg: W(s), a: {} };
  };

  // a temperature scale (vertical) with labelled marks: o.min, o.max, o.marks = [[°C, text, colour?]]; o.step for the numbers; no states are shown
  F.sciTempScale = (o = {}) => {
    const mn = o.min, mx = o.max, y0 = 290, y1 = 30, Y = v => y0 - (v - mn) / (mx - mn) * (y0 - y1), st = o.step || (mx - mn) / 10;
    let s = `<rect x="150" y="${y1 - 10}" width="22" height="${y0 - y1 + 20}" rx="11" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
    for (let v = Math.ceil(mn / st) * st; v <= mx + 1e-9; v += st) s += `<path d="M150 ${Y(v)} h-10" stroke="${INK}" stroke-width="1.5"/>` + T(134, Y(v) + 4, String(Math.round(v)).replace('-', '−'), { size: 11, anchor: 'end', fill: GREY });
    const M = (o.marks || []).map(([v, t, c]) => ({ v, t, c, y: Y(v) })).sort((a, b) => b.y - a.y);
    M.forEach((m, i) => { if (i && m.y > M[i - 1].ty - 20) m.ty = M[i - 1].ty - 20; else m.ty = m.y; });
    M.forEach(m => { s += `<path d="M172 ${m.y} H196 L214 ${m.ty} H226" fill="none" stroke="${m.c || BLUE}" stroke-width="2"/><circle cx="172" cy="${m.y}" r="4" fill="${m.c || BLUE}"/>` + T(232, m.ty + 4, m.t.replace('-', '−'), { size: 13, bold: true, anchor: 'start', fill: m.c || INK }); });
    return { svg: W(s + T(161, 312, '°C', { size: 12, fill: GREY })), a: {} };
  };

  /* ---------------- Stage 7 Unit 8 Acids and alkalis (Dec 2026) ---------------- */
  // litmus papers dipped in a liquid: o.strips = [{from: 'red'|'blue', to: 'red'|'blue'|'?'}] (to omitted = unchanged); o.liquid caption
  F.sciLitmus = (o = {}) => {
    const col = { red: '#E0574F', blue: '#4F7FD9', '?': '#fff' }, S = o.strips || [{ from: 'blue', to: '?' }, { from: 'red', to: '?' }], n = S.length, gap = 220 / n;
    let s = `<path d="M70 150 v100 q0 16 16 16 h188 q16 0 16 -16 v-100" fill="#EAF4FF" stroke="${GREY}" stroke-width="3"/><path d="M72 170 h216" stroke="#9BC5F2" stroke-width="2"/>` + T(180, 290, o.liquid || 'the liquid', { size: 13, bold: true });
    S.forEach((p, i) => { const x = 70 + gap * i + gap / 2 - 18, to = p.to || p.from;
      s += `<rect x="${x}" y="40" width="36" height="120" rx="3" fill="${col[p.from]}" stroke="${INK}" stroke-width="1.5"/><rect x="${x}" y="160" width="36" height="70" fill="${col[to]}" stroke="${INK}" stroke-width="1.5"/>` + (to === '?' ? T(x + 18, 200, '?', { size: 22, bold: true }) : '') + T(x + 18, 30, `${p.from} litmus`, { size: 12, bold: true }); });
    s += T(400, 120, 'dry part:', { size: 12, fill: GREY }) + T(400, 136, 'the colour before', { size: 12, fill: GREY }) + T(400, 196, 'wet part:', { size: 12, fill: GREY }) + T(400, 212, 'the colour after', { size: 12, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // gas tests: o.test 'limewater' (gas bubbled through limewater; o.milky true/false/undefined = clear) | 'splint' (lighted splint at the mouth of a tube; o.pop shows 'pop!') | 'glowing' (glowing splint)
  F.sciGasTest = (o = {}) => {
    let s = `<path d="M60 70 v150 q0 18 18 18 q18 0 18 -18 v-150" fill="#fff" stroke="${GREY}" stroke-width="3"/><path d="M62 170 v50 q0 16 16 16 q16 0 16 -16 v-50Z" fill="#DCEBFA"/>` + [0, 1, 2].map(i => `<circle cx="${70 + i * 8}" cy="${190 + i * 12}" r="3" fill="#fff" stroke="${GREY}"/>`).join('');
    if (o.test === 'limewater') {
      s += `<rect x="66" y="56" width="24" height="16" fill="#8D6E63"/>`;
      s += `<path d="M270 110 v120 q0 18 18 18 h24 q18 0 18 -18 v-120" fill="#fff" stroke="${GREY}" stroke-width="3"/><path d="M272 160 v70 q0 16 16 16 h24 q16 0 16 -16 v-70Z" fill="${o.milky ? '#F2F2EE' : '#EAF6FF'}" stroke="${o.milky ? '#BDBDBD' : 'none'}"/><path d="M78 60 V40 H300 V222" fill="none" stroke="${GREY}" stroke-width="5"/>`;   // drawn last: its end stands in the limewater
      s += T(300, 280, 'limewater', { size: 13, bold: true }) + (o.milky == null ? '' : T(300, 300, o.milky ? 'turns milky' : 'stays clear', { size: 12, fill: GREY }));
    } else {
      const glow = o.test === 'glowing';
      s += `<path d="M110 30 L210 70" stroke="#C9A66B" stroke-width="6" stroke-linecap="round"/>` + (glow ? `<circle cx="104" cy="28" r="6" fill="#F08A4B"/>` : `<path d="M100 26 C92 8 112 4 108 -6 C122 8 120 24 104 32Z" fill="#F3BF69" stroke="#F08A4B" stroke-width="1.5" transform="translate(0 14)"/>`);
      s += T(250, 70, glow ? 'a glowing splint' : 'a lighted splint', { size: 13, bold: true, anchor: 'start' }) + (o.pop ? T(160, 120, 'pop!', { size: 20, bold: true, fill: RED }) : '');
    }
    s += T(78, 290, o.tube || 'gas from the reaction', { size: 12, bold: true });
    return { svg: W(s), a: {} };
  };
  // a burette over a conical flask (titration): o.reading (cm³ text), o.colour of the flask liquid, o.flask caption
  F.sciBurette = (o = {}) => {
    let s = `<rect x="120" y="290" width="240" height="10" fill="${GREY}"/><rect x="146" y="20" width="10" height="270" fill="${GREY}"/><path d="M151 80 H222" stroke="${GREY}" stroke-width="6"/>`;
    s += `<rect x="226" y="14" width="28" height="186" rx="3" fill="#F4FAFF" stroke="${INK}" stroke-width="2"/><rect x="228" y="40" width="24" height="158" fill="#DCEBFA"/>`;
    for (let i = 0; i <= 10; i++) s += `<path d="M226 ${30 + i * 16} h${i % 5 ? 8 : 14}" stroke="${INK}" stroke-width="1.2"/>`;
    s += `<path d="M234 200 h12 v14 h-12Z" fill="${GREY}"/><path d="M220 207 h40" stroke="${INK}" stroke-width="4"/><path d="M240 214 v22" stroke="${INK}" stroke-width="2"/>`;
    s += `<path d="M228 236 v14 L190 286 h100 L252 250 v-14" fill="#fff" stroke="${GREY}" stroke-width="3"/><path d="M200 274 L192 286 h96 L280 274Z" fill="${o.colour || '#CFE3F7'}"/>`;
    s += T(300, 60, 'burette', { size: 13, bold: true, anchor: 'start' }) + (o.reading ? T(300, 80, o.reading, { size: 12, anchor: 'start', fill: GREY }) : '') + T(300, 268, o.flask || 'conical flask', { size: 13, bold: true, anchor: 'start' });
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 10 Forces (Dec 2026) ---------------- */
  // an orbit: o.centre {t, r, c}, o.body {t, r, c}; o.pull true draws the pull of gravity towards the centre; o.path 'circle' (default)
  F.sciOrbit = (o = {}) => {
    const C0 = Object.assign({ t: 'Earth', r: 42, c: '#3A7BD5' }, o.centre || {}), B = Object.assign({ t: 'Moon', r: 14, c: '#B0BEC5' }, o.body || {}), cx = 200, cy = 160, R = 120, a = -0.6, bx = cx + R * Math.cos(a), by = cy + R * Math.sin(a);
    let s = `<ellipse cx="${cx}" cy="${cy}" rx="${R}" ry="${R}" fill="none" stroke="#9FB3CC" stroke-width="2" stroke-dasharray="6 6"/><circle cx="${cx}" cy="${cy}" r="${C0.r}" fill="${C0.c}" stroke="${INK}" stroke-width="2"/>` + T(cx, cy + C0.r + 18, C0.t, { size: 13, bold: true });
    s += `<circle cx="${bx}" cy="${by}" r="${B.r}" fill="${B.c}" stroke="${INK}" stroke-width="2"/>` + T(bx + B.r + 8, by - B.r - 4, B.t, { size: 13, bold: true, anchor: 'start' });
    const id = 'or' + Math.random().toString(36).slice(2, 6); s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${RED}"/></marker><marker id="${id}m" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${DGREEN}"/></marker></defs>`;
    if (o.pull) { const ux = (cx - bx) / R, uy = (cy - by) / R; s += `<line x1="${bx + ux * (B.r + 2)}" y1="${by + uy * (B.r + 2)}" x2="${bx + ux * 58}" y2="${by + uy * 58}" stroke="${RED}" stroke-width="3" marker-end="url(#${id})"/>` + T(bx + ux * 30 + uy * 16, by + uy * 30 - ux * 16 + 4, o.pull === true ? 'gravity' : o.pull, { size: 12, fill: RED, bold: true, anchor: uy > 0 ? 'start' : 'end' }); }
    if (o.move) { const tx = -Math.sin(a), ty = Math.cos(a); s += `<line x1="${bx}" y1="${by}" x2="${bx - tx * 70}" y2="${by - ty * 70}" stroke="${DGREEN}" stroke-width="3" marker-end="url(#${id}m)"/>`; }
    if (o.note) s += T(240, 306, o.note, { size: 12, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // a skydiver, parachute open or closed, with up and down force arrows: o.open, o.up {t, n}, o.down {t, n} (n: relative length 1–5)
  F.sciChute = (o = {}) => {
    const x = 240, y = o.open ? 190 : 150;
    let s = '';
    if (o.open) s += `<path d="M150 90 C150 20 330 20 330 90 Q300 80 285 90 Q262 80 240 90 Q218 80 195 90 Q180 80 150 90Z" fill="#F08A4B" stroke="${INK}" stroke-width="2"/><path d="M150 90 L232 170 M195 90 L236 170 M285 90 L244 170 M330 90 L248 170" stroke="${INK}" stroke-width="1.4"/>`;
    s += `<circle cx="${x}" cy="${y - 22}" r="10" fill="#FFD8B5" stroke="${INK}" stroke-width="2"/><rect x="${x - 10}" y="${y - 12}" width="20" height="30" rx="6" fill="#3B7DD8" stroke="${INK}" stroke-width="2"/>`;
    s += o.open ? `<path d="M${x - 6} ${y + 18} L${x - 10} ${y + 44} M${x + 6} ${y + 18} L${x + 10} ${y + 44} M${x - 10} ${y - 8} L${x - 22} ${y + 8} M${x + 10} ${y - 8} L${x + 22} ${y + 8}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`
      : `<path d="M${x - 6} ${y + 18} L${x - 24} ${y + 36} M${x + 6} ${y + 18} L${x + 24} ${y + 36} M${x - 10} ${y - 8} L${x - 36} ${y - 20} M${x + 10} ${y - 8} L${x + 36} ${y - 20}" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`;
    const id = 'ch' + Math.random().toString(36).slice(2, 6); s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="context-stroke"/></marker></defs>`;
    if (o.down) { const L = 20 + (o.down.n || 3) * 16; s += `<line x1="${x + 60}" y1="${y}" x2="${x + 60}" y2="${y + L}" stroke="${RED}" stroke-width="4" marker-end="url(#${id})"/>` + T(x + 72, y + L / 2 + 4, o.down.t || '', { size: 13, bold: true, anchor: 'start', fill: RED }); }
    if (o.up) { const L = 20 + (o.up.n || 3) * 16; s += `<line x1="${x - 60}" y1="${y}" x2="${x - 60}" y2="${y - L}" stroke="${BLUE}" stroke-width="4" marker-end="url(#${id})"/>` + T(x - 72, y - L / 2 + 4, o.up.t || '', { size: 13, bold: true, anchor: 'end', fill: BLUE }); }
    return { svg: alone(o.open || o.up || o.down ? s : `<g transform="translate(240 160) scale(2.4) translate(-240 -148)">${s}</g>`), a: {} };
  };

  /* ---------------- Stage 7 Unit 11 Energy (Dec 2026) ---------------- */
  // energy flow (Sankey) diagram: o.device, o.input {t, v}, o.useful {t, v}, o.waste {t, v}; v sets the width (text may be '?')
  F.sciSankey = (o = {}) => {
    const I = o.input || { t: 'energy in', v: 100 }, U = o.useful || { t: 'useful', v: 60 }, X = o.waste || { t: 'wasted', v: 40 }, tot = I.v || (U.v + X.v), k = 130 / tot;
    const wi = Math.max(8, tot * k), wu = Math.max(6, U.v * k), wx = Math.max(6, X.v * k), y0 = 50, bx0 = 170, bx1 = 290, cx = (bx0 + bx1) / 2;
    let s = `<rect x="20" y="${y0}" width="${bx0 - 20}" height="${wi}" fill="#DCE8FB" stroke="${INK}" stroke-width="1.6"/>`;
    s += `<path d="M${bx1} ${y0} H440 L462 ${y0 + wu / 2} L440 ${y0 + wu} H${bx1}Z" fill="#C8EBCF" stroke="${INK}" stroke-width="1.6"/>`;
    s += `<path d="M${cx - wx / 2} ${y0 + wi + 10} V270 L${cx} 294 L${cx + wx / 2} 270 V${y0 + wi + 10}Z" fill="#FCD9C8" stroke="${INK}" stroke-width="1.6"/>`;
    s += `<rect x="${bx0}" y="${y0 - 14}" width="${bx1 - bx0}" height="${wi + 28}" rx="10" fill="#fff" stroke="${INK}" stroke-width="2"/>` + lines(cx, y0 + wi / 2, o.device || 'device', 13, { size: 14, bold: true });
    s += lines(95, wi > 34 ? y0 + wi / 2 + 4 : y0 - 10, I.t, 16, { size: 13, bold: true });
    s += lines(370, wu > 34 ? y0 + wu / 2 + 4 : y0 + wu + 18, U.t, 16, { size: 13, bold: true, fill: DGREEN });
    s += lines(cx + wx / 2 + 12, 250, X.t, 16, { size: 13, bold: true, fill: RED, anchor: 'start' });
    return { svg: W(s), a: {} };
  };
  // echo: a source (o.src 'person' | 'ship' | 'bat') sends a sound to a reflector (o.to 'cliff' | 'seabed' | 'moth') and it comes back; o.d distance text
  F.sciEcho = (o = {}) => {
    const down = o.src === 'ship' || o.to === 'seabed';   // to: 'seabed' = the same; publish_science_figs writes its own src
    let s = '';
    if (down) {
      s += `<rect x="0" y="80" width="480" height="240" fill="#D6ECFF"/><path d="M150 70 H330 L310 96 H170Z" fill="#5C7FA8" stroke="${INK}" stroke-width="2"/><rect x="200" y="46" width="60" height="24" fill="#fff" stroke="${INK}" stroke-width="2"/>`;
      s += `<path d="M0 290 Q120 270 240 286 T480 284 V320 H0Z" fill="#C9A66B" stroke="${INK}" stroke-width="1.5"/>`;
      for (let i = 0; i < 4; i++) s += `<path d="M${215 - i * 2} ${120 + i * 40} q10 8 20 0" fill="none" stroke="${BLUE}" stroke-width="2.4"/><path d="M${255 + i * 2} ${250 - i * 40} q10 -8 20 0" fill="none" stroke="${ORANGE}" stroke-width="2.4"/>`;
      s += `<path d="M225 104 V270" stroke="${BLUE}" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M265 270 V104" stroke="${ORANGE}" stroke-width="1.5" stroke-dasharray="4 4"/>` + T(300, 190, o.d || 'depth ?', { size: 14, bold: true, anchor: 'start' }) + T(240, 312, 'seabed', { size: 12, bold: true });
    } else {
      s += `<path d="M400 40 L470 40 L470 300 L380 300 L392 220 L378 150 L396 90Z" fill="#A1887F" stroke="${INK}" stroke-width="2"/>` + T(430, 316, o.to || 'cliff', { size: 12, bold: true });
      s += `<circle cx="60" cy="180" r="12" fill="#FFD8B5" stroke="${INK}" stroke-width="2"/><path d="M60 192 V250 M60 250 L48 290 M60 250 L72 290 M60 210 L82 196" stroke="${INK}" stroke-width="4" stroke-linecap="round"/>`;
      for (let i = 0; i < 4; i++) s += `<path d="M${110 + i * 60} 160 q8 12 0 24" fill="none" stroke="${BLUE}" stroke-width="2.4"/><path d="M${360 - i * 60} 210 q-8 12 0 24" fill="none" stroke="${ORANGE}" stroke-width="2.4"/>`;
      s += `<path d="M96 172 H372" stroke="${BLUE}" stroke-width="1.5" stroke-dasharray="4 4"/><path d="M372 222 H96" stroke="${ORANGE}" stroke-width="1.5" stroke-dasharray="4 4"/>` + T(234, 140, o.d || '', { size: 14, bold: true });
    }
    return { svg: W(s), a: {} };
  };

  // liquid pressure: o.mode 'bottle' (tall bottle of water, holes A top … C bottom, no jets drawn), 'tanks' (tall narrow and wide
  // tank; water heights o.ha/o.hb px, default equal, depth texts o.da/o.db), or 'sea' (depth scale to o.max m, o.marks [{d, t}] at depths, o.dam draws a dam wall on the left)
  F.sciDepth = (o = {}) => {
    let s = '';
    if (o.mode === 'bottle') {
      s += `<path d="M200 60 h80 v20 q30 10 30 40 v170 h-140 v-170 q0 -30 30 -40z" fill="#fff" stroke="${INK}" stroke-width="2.5"/><path d="M172 120 h136 v170 h-136z" fill="#BFE3F7"/>`;
      ['A', 'B', 'C'].forEach((l, i) => { const y = 150 + i * 50; s += `<circle cx="310" cy="${y}" r="4" fill="${INK}"/>` + T(330, y + 5, l, { size: 15, bold: true, anchor: 'start' }); });
      s += `<rect x="20" y="290" width="290" height="10" fill="#E2C9A0"/>`;
    } else if (o.mode === 'tanks') {
      const ha = o.ha || 100, hb = o.hb || 100;
      s += `<rect x="90" y="${290 - ha}" width="60" height="${ha}" fill="#BFE3F7"/><rect x="90" y="60" width="60" height="230" fill="none" stroke="${INK}" stroke-width="2.5"/><rect x="230" y="${290 - hb}" width="200" height="${hb}" fill="#BFE3F7"/><path d="M230 150 V290 H430 V150" fill="none" stroke="${INK}" stroke-width="2.5"/>`;
      s += T(120, 312, o.a || 'tank A', { bold: true }) + T(330, 312, o.b || 'tank B', { bold: true }) + (ha === hb ? `<path d="M60 190 H460" stroke="${BLUE}" stroke-width="1.5" stroke-dasharray="5 4"/>` + T(190, 184, 'same depth', { size: 11 }) : T(166, 290 - ha / 2, o.da || '', { size: 12, bold: true, anchor: 'start' }) + T(330, 280 - hb, o.db || '', { size: 12, bold: true }));
    } else {
      const max = o.max || 40, y0 = 60, y1 = 290, Y = d => y0 + (y1 - y0) * d / max;
      s += `<rect x="0" y="${y0}" width="480" height="${y1 - y0}" fill="#D6ECFF"/><path d="M0 ${y0} q30 -8 60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0 t60 0" fill="none" stroke="${BLUE}" stroke-width="2"/>` + T(420, y0 - 12, 'water surface', { size: 12 });
      if (!o.dam) s += `<path d="M60 ${y0} V${y1}" stroke="${INK}" stroke-width="2"/>`;
      for (let d = 0; !o.dam && d <= max; d += (o.step || max / 4)) s += `<path d="M54 ${Y(d)} h12" stroke="${INK}" stroke-width="2"/>` + T(48, Y(d) + (d ? 4 : -9), `${d} m`, { size: 11, anchor: 'end' });
      if (o.dam) s += `<rect x="0" y="${y0 - 14}" width="120" height="${y1 - y0 + 14}" fill="#fff"/><path d="M90 ${y0 - 20} h30 L180 ${y1} H90Z" fill="#B0BEC5" stroke="${INK}" stroke-width="2"/>`;
      (o.marks || []).forEach((m, i) => { const y = Y(m.d), x = 260 + (i % 2) * 90; s += `<circle cx="${x}" cy="${y}" r="9" fill="${ORANGE}" stroke="${INK}" stroke-width="2"/><path d="M${x - 40} ${y} H${x - 12}" stroke="${INK}" stroke-dasharray="3 3"/>` + T(x + 16, y + 5, m.t || '', { size: 13, bold: true, anchor: 'start' }); });
    }
    return { svg: W(s), a: {} };
  };

  // space scenes: o.mode 'galaxies' (four shapes lettered A–D, no names: spiral, elliptical, irregular, lenticular),
  // 'comet' (Sun and a comet; o.tail false draws no tail), 'sky' (a night sky of stars), 'balloon' (dots on a balloon)
  F.sciSpace = (o = {}) => {
    let s = `<rect x="0" y="0" width="480" height="320" rx="10" fill="#0B1630"/>`;
    const star = (x, y, r) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#FFF6C8"/>`;
    for (let i = 0; i < 40; i++) s += star((i * 97) % 470 + 5, (i * 53) % 310 + 5, i % 5 ? 1 : 1.8);
    if (o.mode === 'galaxies') {
      const L = (x, l) => T(x, 300, l, { size: 16, bold: true, fill: '#fff' });
      let sp = ''; for (let a = 0; a < 2; a++) sp += `<path d="M60 150 ${[...Array(30)].map((_, k) => { const t = k / 4 + a * Math.PI, r = 4 + k * 1.4; return `L${(60 + r * Math.cos(t)).toFixed(1)} ${(150 + r * Math.sin(t) * 0.7).toFixed(1)}`; }).join(' ')}" fill="none" stroke="#C9D8FF" stroke-width="5" stroke-linecap="round" opacity=".85"/>`;
      s += sp + `<circle cx="60" cy="150" r="9" fill="#FFF1B8"/>` + L(60, 'A');
      s += `<ellipse cx="180" cy="150" rx="46" ry="30" fill="#E9DDB8" opacity=".9"/><ellipse cx="180" cy="150" rx="24" ry="16" fill="#FFF3CF"/>` + L(180, 'B');
      [[285, 130, 9], [300, 160, 12], [315, 140, 7], [292, 178, 6], [322, 170, 9], [276, 155, 5]].forEach(([x, y, r]) => { s += `<circle cx="${x}" cy="${y}" r="${r}" fill="#CFE0FF" opacity=".8"/>`; });
      s += L(300, 'C') + `<ellipse cx="420" cy="150" rx="50" ry="10" fill="#D9D2F2" opacity=".9"/><ellipse cx="420" cy="150" rx="16" ry="12" fill="#FFF3CF"/>` + L(420, 'D');
    } else if (o.mode === 'comet') {
      s += `<circle cx="70" cy="160" r="40" fill="#FFC93C"/>` + T(70, 225, 'Sun', { fill: '#fff', bold: true });
      if (o.tail !== false) s += `<path d="M330 150 L470 110 L470 190 Z" fill="#BFE3FF" opacity=".55"/>`;
      s += `<circle cx="330" cy="150" r="10" fill="#E8F1FF" stroke="#fff"/>` + T(330, 190, 'comet', { fill: '#fff', bold: true });
    } else if (o.mode === 'balloon') {
      s += `<ellipse cx="240" cy="140" rx="110" ry="120" fill="#E25B5B"/><path d="M232 258 l8 14 l8 -14z" fill="#B93E3E"/><path d="M240 272 q-10 20 6 40" fill="none" stroke="#ddd" stroke-width="2"/>`;
      [[190, 90], [280, 80], [230, 140], [170, 170], [300, 160], [250, 210]].forEach(([x, y]) => { s += `<circle cx="${x}" cy="${y}" r="7" fill="#fff"/>`; });
    }
    return { svg: W(s), a: {} };
  };

  /* ---------------- Stage 7 Unit 13 Earth processes (Dec 2026) ---------------- */
  // the water cycle as a landscape: sea, Sun, cloud, mountain, rain, river; arrows carry o.labels (default letters A–D: evaporation, condensation, precipitation, run-off)
  F.sciWater = (o = {}) => {
    const L = o.labels || ['A', 'B', 'C', 'D'];
    let s = `<rect x="0" y="0" width="480" height="320" fill="#EAF6FF"/><circle cx="60" cy="50" r="26" fill="#F3BF69" stroke="#F08A4B" stroke-width="2"/>`;
    s += `<path d="M0 250 Q80 240 200 252 V320 H0Z" fill="#4F8FD8"/><path d="M200 252 Q260 250 300 230 L380 110 L480 160 V320 H200Z" fill="#8DBF6A" stroke="#5E8A33" stroke-width="2"/><path d="M380 110 L398 140 L360 140Z" fill="#fff"/>`;
    s += `<path d="M450 200 C400 230 330 240 300 262 C260 282 220 270 200 262" fill="none" stroke="#4F8FD8" stroke-width="6" stroke-linecap="round"/>`;
    s += `<g fill="#fff" stroke="#9FB3CC" stroke-width="2"><circle cx="250" cy="70" r="24"/><circle cx="280" cy="58" r="28"/><circle cx="312" cy="72" r="22"/><rect x="240" y="70" width="84" height="24" rx="12" stroke="none"/></g>`;
    for (let i = 0; i < 6; i++) s += `<path d="M${256 + i * 13} ${102 + (i % 2) * 8} l-4 12" stroke="#4F8FD8" stroke-width="2.4"/>`;
    const id = 'wc' + Math.random().toString(36).slice(2, 6), A = (x1, y1, x2, y2) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${INK}" stroke-width="2.6" marker-end="url(#${id})"/>`;
    s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${INK}"/></marker></defs>`;
    s += A(110, 236, 200, 110) + A(196, 76, 232, 74) + A(286, 134, 286, 194) + A(280, 262, 230, 262);
    const tag = (x, y, t) => `<rect x="${x - 4 - t.length * 3.6}" y="${y - 12}" width="${8 + t.length * 7.2}" height="20" rx="6" fill="#fff" stroke="${INK}" stroke-width="1.4"/>` + T(x, y + 3, t, { size: 12, bold: true });
    s += tag(150, 160, L[0]) + tag(214, 50, L[1]) + tag(302 + L[2].length * 3.6, 162, L[2]) + tag(254, 292, L[3]) + T(100, 290, 'sea', { size: 12, fill: '#fff', bold: true });
    return { svg: W(s), a: {} };
  };
  // a plate boundary seen from above: two plates with arrows; o.type 'apart' | 'together' | 'past'; o.labels [left, right]
  F.sciBoundary = (o = {}) => {
    const t = o.type || 'apart', lb = o.labels || ['plate', 'plate'];
    let s = `<rect x="30" y="80" width="200" height="160" fill="#C9A66B" stroke="${INK}" stroke-width="2"/><rect x="250" y="80" width="200" height="160" fill="#B79363" stroke="${INK}" stroke-width="2"/>` + T(130, 166, lb[0], { size: 14, bold: true }) + T(350, 166, lb[1], { size: 14, bold: true });
    const id = 'pb' + Math.random().toString(36).slice(2, 6), A = (x1, y1, x2, y2) => `<line x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}" stroke="${RED}" stroke-width="5" marker-end="url(#${id})"/>`;
    s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${RED}"/></marker></defs>`;
    if (t === 'apart') s += A(190, 200, 90, 200) + A(290, 200, 390, 200);
    else if (t === 'together') s += A(90, 200, 190, 200) + A(390, 200, 290, 200);
    else s += A(208, 120, 208, 220) + A(272, 220, 272, 120);
    return { svg: W(s + T(240, 280, 'the boundary', { size: 12, fill: GREY }) + `<path d="M240 74 V246" stroke="${INK}" stroke-width="2" stroke-dasharray="6 4"/>`), a: {} };
  };

  /* ---------------- Stage 8 Unit 2 Human body systems (Dec 2026) ---------------- */
  // the heart from the front (its right side on our left): chambers A–D (right atrium, right ventricle, left atrium, left ventricle) unless o.names; o.flow draws blood arrows
  F.sciHeart = (o = {}) => {
    const lab = o.names ? ['right atrium', 'right ventricle', 'left atrium', 'left ventricle'] : ['A', 'B', 'C', 'D'];
    let s = `<path d="M240 300 C150 250 110 190 120 130 C128 80 170 70 200 92 C214 70 266 70 280 92 C310 70 352 80 360 130 C370 190 330 250 240 300Z" fill="#E57373" stroke="${INK}" stroke-width="2.4"/>`;
    s += `<path d="M240 100 V296" stroke="${INK}" stroke-width="3"/><path d="M128 160 H236 M244 160 H352" stroke="${INK}" stroke-width="2.4"/>`;
    s += `<path d="M150 160 h40 M290 160 h40" stroke="#fff" stroke-width="4"/>`;   // valves
    s += `<path d="M206 92 V30 M224 196 V40 C224 20 270 20 270 40 V60" fill="none" stroke="#3B7DD8" stroke-width="12"/><path d="M258 196 V24 C258 6 330 6 330 30" fill="none" stroke="#D64545" stroke-width="14"/>`;
    s += T(178, 130, lab[0], { size: 13, bold: true }) + T(o.names ? 192 : 180, 222, lab[1], { size: o.names ? 11 : 13, bold: true }) + T(302, 130, lab[2], { size: 13, bold: true }) + T(o.names ? 292 : 300, 222, lab[3], { size: o.names ? 11 : 13, bold: true });
    s += T(70, 300, 'person’s right', { size: 11, fill: GREY }) + T(410, 300, 'person’s left', { size: 11, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // one alveolus with a capillary: oxygen in, carbon dioxide out; o.letters labels the two gases X and Y instead of naming them
  F.sciAlveolus = (o = {}) => {
    let s = `<circle cx="200" cy="150" r="96" fill="#FDECEA" stroke="${INK}" stroke-width="2.4"/>` + T(200, 150, o.letters ? 'air sac' : 'alveolus (air sac)', { size: 13, bold: true });
    s += `<path d="M300 40 C330 90 330 210 300 270" fill="none" stroke="#D64545" stroke-width="26" stroke-linecap="round"/>` + T(392, 160, 'capillary', { size: 13, bold: true }) + T(392, 178, '(blood)', { size: 12, fill: GREY });
    const id = 'av' + Math.random().toString(36).slice(2, 6);
    s += `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10Z" fill="${INK}"/></marker></defs>`;
    s += `<line x1="240" y1="110" x2="306" y2="104" stroke="${BLUE}" stroke-width="3" marker-end="url(#${id})"/><line x1="306" y1="196" x2="240" y2="190" stroke="${ORANGE}" stroke-width="3" marker-end="url(#${id})"/>`;
    s += T(270, 96, o.letters ? 'X' : 'oxygen', { size: 12, bold: true, fill: BLUE, anchor: 'end' }) + T(262, 216, o.letters ? 'Y' : 'carbon dioxide', { size: 12, bold: true, fill: ORANGE, anchor: 'end' });
    return { svg: W(s), a: {} };
  };

})();
