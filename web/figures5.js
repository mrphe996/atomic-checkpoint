/* Camday — mathematics figures, part 2 (SVG, viewBox 480×320): pie charts and more. Original Camday artwork drawn from parameters.
   Use in a question as fig: { kind: 'pie', labels: [...], values: [...] }. Each returns { svg, a } like figures.js. */
(function () {
  const AF = window.AtomicFig; if (!AF) return;
  const F = AF.F, INK = '#0B2545', GREY = '#8A94A6';
  const COLS = ['#0149AF', '#F3BF69', '#1E8E4E', '#C0392B', '#7A4BD1', '#2BB3C0', '#E67E22', '#8A94A6'];
  const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const W = inner => `<svg viewBox="0 0 480 320" xmlns="http://www.w3.org/2000/svg" role="img" font-family="Figtree, Arial, sans-serif">${inner}</svg>`;
  const T = (x, y, s, o = {}) => `<text x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" font-size="${o.size || 14}" fill="${o.fill || INK}" text-anchor="${o.anchor || 'middle'}" dominant-baseline="middle"${o.bold ? ' font-weight="700"' : ''}>${esc(s)}</text>`;
  // pie chart: o.labels, o.values (any positive numbers; angles are drawn in proportion); o.angles true → write each angle; o.hide [i…] → no label for slice i
  F.pie = (o) => {
    const lb = o.labels || [], v = o.values || [], tot = v.reduce((a, b) => a + b, 0) || 1, cx = 170, cy = 160, r = 120; let a0 = -Math.PI / 2, s = '', key = '';
    v.forEach((x, i) => {
      const a = x / tot * 2 * Math.PI, a1 = a0 + a, big = a > Math.PI ? 1 : 0;
      const p0 = [cx + r * Math.cos(a0), cy + r * Math.sin(a0)], p1 = [cx + r * Math.cos(a1), cy + r * Math.sin(a1)];
      const fc = o.shade ? (o.shade.includes(i) ? '#3B7DD8' : '#FFFFFF') : COLS[i % 8], sk = o.shade ? '#1F2A37' : '#fff';
      s += v.length === 1 ? `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${fc}" stroke="${sk}" stroke-width="2"/>`
        : `<path d="M${cx} ${cy} L${p0[0].toFixed(1)} ${p0[1].toFixed(1)} A${r} ${r} 0 ${big} 1 ${p1[0].toFixed(1)} ${p1[1].toFixed(1)} Z" fill="${fc}" stroke="${sk}" stroke-width="2"/>`;
      const m = a0 + a / 2;
      if (o.angles && !(o.hide || []).includes(i)) s += T(cx + r * 0.62 * Math.cos(m), cy + r * 0.62 * Math.sin(m), Math.round(x / tot * 360) + '°', { bold: true, fill: '#fff', size: 13 });
      if (o.angles && (o.hide || []).includes(i)) s += T(cx + r * 0.62 * Math.cos(m), cy + r * 0.62 * Math.sin(m), '?', { bold: true, fill: '#fff', size: 16 });
      if (!o.shade) key += `<rect x="320" y="${48 + i * 30}" width="18" height="18" rx="3" fill="${COLS[i % 8]}"/>` + T(346, 57 + i * 30, lb[i] || '', { anchor: 'start' });
      a0 = a1;
    });
    if (o.title) s += T(240, 306, o.title, { size: 13, fill: GREY });
    const wide = o.shade ? 480 : Math.ceil(Math.max(480, ...lb.map(t => 346 + 6.7 * String(t).length)));   // long names beside the circle were cut
    return { svg: W(o.shade ? `<g transform="translate(70 0)">${s}</g>` : s + key).replace('0 0 480 320', `0 0 ${wide} 320`), a: {} };
  };
  // 10 × 10 grid with n squares shaded (percentages)
  F.waffle = (o) => {
    const n = o.n || 0, sz = 26, x0 = 240 - 5 * sz, y0 = 30; let s = '';
    for (let i = 0; i < 100; i++) { const r = Math.floor(i / 10), c = i % 10; s += `<rect x="${x0 + c * sz}" y="${y0 + r * sz}" width="${sz}" height="${sz}" fill="${i < n ? '#3B7DD8' : '#FFFFFF'}" stroke="#1F2A37" stroke-width="1"/>`; }
    if (o.title) s += T(240, 306, o.title, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // angles on a straight line / around a point: o.angles [deg...] in order, o.labels [text...]; o.line draws the base line
  F.anglept = (o) => {
    const cx = 240, cy = o.line ? 230 : 160, R = 150, A = o.angles || [90, 90], lb = o.labels || [];
    let s = o.line ? `<line x1="${cx - 200}" y1="${cy}" x2="${cx + 200}" y2="${cy}" stroke="#1F2A37" stroke-width="3"/>` : '', a0 = o.line ? 0 : (o.start || 0);
    const ray = a => `<line x1="${cx}" y1="${cy}" x2="${(cx + R * Math.cos(a)).toFixed(1)}" y2="${(cy - R * Math.sin(a)).toFixed(1)}" stroke="#1F2A37" stroke-width="3"/>`;
    if (!o.line) s += ray(a0 * Math.PI / 180);
    A.forEach((d, i) => {
      const a1 = a0 + d, r0 = 34 + (i % 3) * 14, m = (a0 + d / 2) * Math.PI / 180, p = x => x * Math.PI / 180, blank = lb[i] === '';   // a label of '' draws the ray only
      if (!blank) s += `<path d="M${(cx + r0 * Math.cos(p(a0))).toFixed(1)} ${(cy - r0 * Math.sin(p(a0))).toFixed(1)} A${r0} ${r0} 0 ${d > 180 ? 1 : 0} 0 ${(cx + r0 * Math.cos(p(a1))).toFixed(1)} ${(cy - r0 * Math.sin(p(a1))).toFixed(1)}" fill="none" stroke="#3B7DD8" stroke-width="2.5"/>`;
      if (i < A.length - 1 || !o.line) s += ray(p(a1));
      if (!blank) s += T(cx + (r0 + 34) * Math.cos(m), cy - (r0 + 34) * Math.sin(m), lb[i] != null ? lb[i] : d + '°', { bold: true, size: 16, fill: '#3B7DD8' });
      a0 = a1;
    });
    s += `<circle cx="${cx}" cy="${cy}" r="4" fill="#1F2A37"/>`;
    if (o.note) s += T(240, 306, o.note, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // squares on a grid (nets, patterns): o.cells [[col,row]...], o.cols, o.rows, o.grid (faint background grid), o.mirror {x|y: line position}
  // Venn diagram: o.sets [labelA, labelB], o.a (only A), o.ab (both), o.b (only B), o.out (neither) – arrays of short strings
  F.venn = (o) => {
    const [la, lb] = o.sets || ['A', 'B'], put = (arr, cx) => (arr || []).map((t, i) => `<text x="${cx}" y="${150 + (i - ((arr || []).length - 1) / 2) * 22}" font-size="15" text-anchor="middle" fill="#1F2A37">${t}</text>`).join('');
    let s = `<rect x="20" y="20" width="440" height="270" fill="none" stroke="#1F2A37" stroke-width="2" rx="6"/>`;
    s += `<circle cx="185" cy="155" r="105" fill="#DCE8FB" fill-opacity="0.7" stroke="#1F4FA0" stroke-width="2.4"/><circle cx="295" cy="155" r="105" fill="#FDE2C8" fill-opacity="0.6" stroke="#C0661B" stroke-width="2.4"/>`;
    s += `<text x="130" y="42" font-size="15" font-weight="700" text-anchor="middle" fill="#1F4FA0">${la}</text><text x="350" y="42" font-size="15" font-weight="700" text-anchor="middle" fill="#C0661B">${lb}</text>`;
    s += put(o.a, 130) + put(o.ab, 240) + put(o.b, 350) + (o.out || []).map((t, i) => `<text x="${50 + i * 30}" y="278" font-size="14" text-anchor="middle" fill="#1F2A37">${t}</text>`).join('');
    return { svg: W(s), a: {} };
  };
  // dot plot: o.labels (values along the line), o.counts (dots above each), o.xlabel
  F.dotplot = (o) => {
    const lb = o.labels || [], c = o.counts || [], n = lb.length, x0 = 60, x1 = 420, y = 250, dx = n > 1 ? (x1 - x0) / (n - 1) : 0;
    let s = `<line x1="${x0 - 20}" y1="${y}" x2="${x1 + 20}" y2="${y}" stroke="#1F2A37" stroke-width="2"/>`;
    lb.forEach((l, i) => { const x = x0 + i * dx; s += `<line x1="${x}" y1="${y - 6}" x2="${x}" y2="${y + 6}" stroke="#1F2A37" stroke-width="1.5"/><text x="${x}" y="${y + 26}" font-size="14" text-anchor="middle" fill="#1F2A37">${l}</text>`;
      for (let k = 0; k < (c[i] || 0); k++) s += `<circle cx="${x}" cy="${y - 20 - k * 22}" r="8" fill="#1F4FA0"/>`; });
    if (o.xlabel) s += `<text x="240" y="305" font-size="14" font-weight="700" text-anchor="middle" fill="#1F2A37">${o.xlabel}</text>`;
    return { svg: W(s), a: {} };
  };
  F.cells = (o) => {
    const cs = o.cells || [], C = o.cols || Math.max(...cs.map(c => c[0]), 0) + 1, R = o.rows || Math.max(...cs.map(c => c[1]), 0) + 1;
    const sz = Math.min(400 / C, 280 / R, 60), x0 = 240 - C * sz / 2, y0 = 160 - R * sz / 2; let s = '';
    if (o.grid) for (let i = 0; i < C; i++) for (let j = 0; j < R; j++) s += `<rect x="${x0 + i * sz}" y="${y0 + j * sz}" width="${sz}" height="${sz}" fill="none" stroke="#C9D3E3" stroke-width="1"/>`;
    cs.forEach(([i, j, f, t]) => { s += `<rect x="${x0 + i * sz}" y="${y0 + j * sz}" width="${sz}" height="${sz}" fill="${f || '#DCE8FB'}" stroke="#1F2A37" stroke-width="2.4"/>` + (t ? `<text x="${x0 + (i + 0.5) * sz}" y="${y0 + (j + 0.5) * sz + 6}" font-size="17" font-weight="700" text-anchor="middle" fill="#1F2A37">${t}</text>` : ''); });
    if (o.mirror && o.mirror.x != null) s += `<line x1="${x0 + o.mirror.x * sz}" y1="${y0 - 10}" x2="${x0 + o.mirror.x * sz}" y2="${y0 + R * sz + 10}" stroke="#D62F4B" stroke-width="3" stroke-dasharray="8 5"/>`;
    if (o.mirror && o.mirror.y != null) s += `<line x1="${x0 - 10}" y1="${y0 + o.mirror.y * sz}" x2="${x0 + C * sz + 10}" y2="${y0 + o.mirror.y * sz}" stroke="#D62F4B" stroke-width="3" stroke-dasharray="8 5"/>`;
    return { svg: W(s), a: {} };
  };

  // algebra tiles: o.rows [[label, [[kind, count], …], …]]; kind 'x' | 'y' (long rods) or '1' (unit squares); groups joined by '+'
  const TILE = { x: ['#3B7DD8', 'x'], y: ['#1E8E4E', 'y'], '1': ['#F3BF69', '1'], n: ['#D64545', '−1'] };
  function tileRow(groups, x0, y0) {
    let s = '', x = x0;
    groups.forEach((g, gi) => {
      if (gi) { s += T(x + 10, y0 + 22, '+', { size: 22, bold: true }); x += 26; }
      g.forEach(([k, n]) => { const [c, l] = TILE[k] || TILE.x; for (let i = 0; i < n; i++) {
        if (k === 'x' || k === 'y') { s += `<rect x="${x}" y="${y0}" width="18" height="46" rx="3" fill="${c}" stroke="#1F2A37" stroke-width="1.5"/>` + T(x + 9, y0 + 23, l, { size: 13, bold: true, fill: '#fff' }); x += 22; }
        else { s += `<rect x="${x}" y="${y0 + 26}" width="18" height="18" rx="3" fill="${c}" stroke="#1F2A37" stroke-width="1.5"/>` + T(x + 9, y0 + 35, l, { size: 11, bold: true, fill: k === 'n' ? '#fff' : INK }); x += 22; } } });
    });
    return { s, x };
  }
  F.tiles = (o) => {
    const rows = o.rows || []; const h = 64; let s = '';
    rows.forEach(([lab, groups], i) => { const y = 10 + i * h; s += T(8, y + 23, lab, { anchor: 'start', bold: true, size: 15 }); s += tileRow(groups, 120, y).s; });
    const H = 20 + rows.length * h + (o.title ? 22 : 0);
    if (o.title) s += T(240, H - 10, o.title, { size: 13, fill: GREY });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${H}"`), a: {} };
  };
  // a balance for equations: o.left / o.right as tile groups; level beam
  F.balance = (o) => {
    let s = `<polygon points="240,290 222,316 258,316" fill="#8A94A6"/><line x1="240" y1="120" x2="240" y2="292" stroke="#5B6478" stroke-width="6"/>`;
    s += `<line x1="40" y1="120" x2="440" y2="120" stroke="#1F2A37" stroke-width="6" stroke-linecap="round"/><circle cx="240" cy="120" r="8" fill="#1F2A37"/>`;
    [['left', 120], ['right', 360]].forEach(([k, cx]) => { s += `<line x1="${cx - 70}" y1="120" x2="${cx - 90}" y2="230" stroke="#8A94A6" stroke-width="2"/><line x1="${cx + 70}" y1="120" x2="${cx + 90}" y2="230" stroke="#8A94A6" stroke-width="2"/><path d="M${cx - 100} 230 Q${cx} 270 ${cx + 100} 230 Z" fill="#DCE8FA" stroke="#1F2A37" stroke-width="2"/>`;
      const flat = []; (o[k] || []).forEach(([kk, n]) => { for (let i = 0; i < n; i++) flat.push(kk); }); if (flat.length > 8) flat.sort((a, b) => (a === 'x' || a === 'y') - (b === 'x' || b === 'y'));
      const rows = []; for (let i = 0; i < flat.length; i += 8) rows.push(flat.slice(i, i + 8));
      rows.forEach((row, ri) => { const g = []; row.forEach(kk => { const l = g[g.length - 1]; if (l && l[0] === kk) l[1]++; else g.push([kk, 1]); });
        const w = row.length * 22; s += tileRow([g], cx - w / 2, 178 - ri * 30).s; }); if (o[k + 'Label']) s += T(cx, 292, o[k + 'Label'], { bold: true, size: 15 }); });
    return { svg: W(s), a: {} };
  };

  // a small table for young learners (lists, tally tables, Carroll diagrams): o.cols [heading…], o.rows [[cell…]…];
  // a cell is text or a list of '@name' CamDay drawings; o.head false = no heading row
  F.ctable = (o) => {
    const rows = (o.cols ? [o.cols] : []).concat(o.rows || []), nc = Math.max(...rows.map(r => r.length)), cw = 440 / nc, rh = o.rh || 56; let s = '';
    // one size for all drawings of a table, and rows of unequal length start at the same edge: a strip of 9 cubes must look longer than a strip of 8
    const most = Math.max(1, ...rows.flat().map(c => Array.isArray(c) ? c.length : 1)), sz = Math.min(rh - 12, (cw - 10) / most - 4), uneven = ci => new Set(rows.map(r => r[ci]).filter(Array.isArray).map(c => c.length)).size > 1;
    rows.forEach((r, ri) => r.forEach((c, ci) => { if (typeof c === 'string' && /^@\w+$/.test(c)) c = [c]; const x = 20 + ci * cw, y = 14 + ri * rh, hd = (o.cols && ri === 0) || (o.side && ci === 0);
      s += `<rect x="${x.toFixed(1)}" y="${y}" width="${cw.toFixed(1)}" height="${rh}" fill="${hd ? '#FFF1B8' : '#fff'}" stroke="#1F2A37" stroke-width="2"/>`;
      if (Array.isArray(c)) { const x0 = uneven(ci) ? x + 8 : x + cw / 2 - c.length * (sz + 4) / 2 + 2; c.forEach((e, i) => { const ex = x0 + i * (sz + 4);
        s += typeof Art !== 'undefined' && e[0] === '@' && Art.has(e.slice(1)) ? (Art.thing || Art.svg)(e.slice(1), sz).replace('<svg ', `<svg x="${ex.toFixed(1)}" y="${(y + (rh - sz) / 2).toFixed(1)}" `) : T(ex + sz / 2, y + rh / 2 + 1, e, { size: 18 }); }); }
      else { const w = String(c), z = w.length > 12 ? 14 : 18, z1 = (cw - 6) / (w.length * .52), half = z1 < 12 ? w.lastIndexOf(' ', Math.ceil(w.length / 2) + 2) : -1;   // words wider than their cell: smaller, and if that is too small in two lines
        s += half > 0 ? T(x + cw / 2, y + rh / 2 - 8, w.slice(0, half), { size: 14, bold: hd }) + T(x + cw / 2, y + rh / 2 + 10, w.slice(half + 1), { size: 14, bold: hd }) : T(x + cw / 2, y + rh / 2 + 1, w, { size: +Math.min(z, Math.max(9, z1)).toFixed(1), bold: hd }); } }));
    const H = 28 + rows.length * rh;
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${H}"`), a: {} };
  };

  // picture counting for young learners: o.groups [[emoji, count], …] drawn in rows of up to o.per (default 5); o.ten → ten frames
  F.emojis = (o) => {
    const gs = o.groups || [], per = o.per || 5, sz = Math.max(o.size || 40, Math.min(84, Math.floor(440 / Math.max(1, ...gs.map(g => Math.min(g[1], per)))) - 8, Math.floor(230 / gs.reduce((a, g) => a + Math.ceil(g[1] / per), 0)) - 8)); let s = '', y = 20;   // few things are drawn large (EMPTY-PIC-01)
    gs.forEach(([e, n], gi) => {
      if (gi && o.plus) { s += T(240, y + 4, '+', { size: 28, bold: true }); y += 30; }
      for (let i = 0; i < n; i++) { const r = Math.floor(i / per), c = i % per, rowN = Math.min(per, n - r * per);
        const x0 = 240 - rowN * (sz + 8) / 2 + (sz + 8) / 2; const cx = x0 + c * (sz + 8), cy = y + r * (sz + 8) + sz / 2, A = typeof Art !== 'undefined' && e[0] === '@' && Art.has(e.slice(1));   // '@name' = a CamDay drawing
        s += A ? (Art.thing || Art.svg)(e.slice(1), sz).replace('<svg ', `<svg x="${(cx - sz / 2).toFixed(1)}" y="${(cy - sz / 2).toFixed(1)}" `) : `<text x="${cx.toFixed(1)}" y="${cy.toFixed(1)}" font-size="${sz}" text-anchor="middle" dominant-baseline="middle">${esc(e)}</text>`; }
      y += Math.ceil(n / per) * (sz + 8) + 10;
    });
    const H = Math.max(80, y + 10);
    return { svg: W(`<g class="scbg"><rect x="-480" y="${-H}" width="1440" height="${3 * H}" fill="${TINTS[tintOf((gs[0] || [''])[0])][0]}"/></g>` + s).replace('viewBox="0 0 480 320"', `class="sc" viewBox="0 0 480 ${H}"`), a: {} };
  };
  // the place a scene happens in (o.bg), 480 wide and h high, things stand on y = floor. A printed sheet leaves it out (.a4 .scbg), so nothing a question asks about may be drawn here
  const TINTS = [['#E1EFFF', '#F5FAFF'], ['#E0F4E6', '#F4FBF6'], ['#FFEFD8', '#FFFAF0'], ['#EFE8FF', '#FAF7FF'], ['#FFE8EA', '#FFF7F8'], ['#DDF4F4', '#F3FBFB']], tintOf = name => [...String(name)].reduce((a, c) => a + c.charCodeAt(0), 0) % TINTS.length;
  const PLACES = (() => {
    const R = (x, y, w, k, f, r) => `<rect x="${x}" y="${y}" width="${w}" height="${k}" fill="${f}"${r ? ` rx="${r}"` : ''}/>`, C = (x, y, r, f) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${f}"/>`, P = (d, f) => `<path d="${d}" fill="${f}"/>`, L = (d, c, w) => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
    const cloud = (x, y, k = 1, f = '#fff') => `<g fill="${f}"><ellipse cx="${x}" cy="${y}" rx="${34 * k}" ry="${13 * k}"/><circle cx="${x - 12 * k}" cy="${y - 9 * k}" r="${13 * k}"/><circle cx="${x + 9 * k}" cy="${y - 12 * k}" r="${16 * k}"/></g>`;
    const hills = (h, a, b) => P(`M0 ${h * .62}Q110 ${h * .46} 240 ${h * .6}T480 ${h * .54}V${h}H0Z`, a) + P(`M0 ${h * .76}Q150 ${h * .66} 300 ${h * .75}T480 ${h * .72}V${h}H0Z`, b);
    const town = (y, f) => [[0, 46, 60], [52, 38, 96], [96, 52, 72], [156, 34, 118], [200, 60, 84], [268, 40, 108], [314, 56, 66], [376, 36, 122], [418, 62, 80]].map(([x, w, k]) => R(x, y - k, w, k, f)).join(''), stars = (h, f) => [[40, .2], [96, .5], [150, .14], [214, .34], [286, .12], [338, .44], [396, .2], [446, .56], [66, .78], [420, .84]].map(([x, y], i) => C(x, y * h, i % 3 ? 2 : 3.2, f)).join('');
    const sky = (h, f = '#DDF0FE') => R(0, 0, 480, h, f);
    return {
      field: h => sky(h) + C(424, 44, 24, '#FFD769') + cloud(92, 46) + cloud(300, 34, .7) + hills(h, '#C8E8AE', '#AEDC8F'),
      farm: h => sky(h) + C(56, 44, 22, '#FFD769') + cloud(380, 42) + P(`M0 ${h * .6}H480V${h}H0Z`, '#D9B98C') + [0, 1, 2, 3, 4, 5, 6].map(i => L(`M${240 + (i - 3) * 26} ${h * .6}L${240 + (i - 3) * 110} ${h}`, '#C39F6E', 5)).join('') + R(0, h * .6 - 6, 480, 8, '#A9D98A'),
      forest: h => sky(h, '#E4F5E4') + [[30, 1], [100, .8], [172, 1.05], [318, .85], [392, 1.05], [454, .85]].map(([x, k]) => R(x - 5, h * .5, 10, h * .28, '#C2A27C') + P(`M${x} ${h * .72 - 150 * k}L${x + 40 * k} ${h * .68}H${x - 40 * k}Z`, '#B4DDA4')).join('') + P(`M0 ${h * .7}Q240 ${h * .62} 480 ${h * .7}V${h}H0Z`, '#A6D68C'),
      soil: h => sky(h) + cloud(90, 26, .7) + R(0, h * .26, 480, h, '#CDA277') + R(0, h * .26 - 5, 480, 13, '#9FD07F') + [[50, .5], [128, .86], [212, .94], [300, .9], [404, .62], [446, .88], [356, .4], [84, .7]].map(([x, y]) => `<ellipse cx="${x}" cy="${y * h}" rx="11" ry="7" fill="#B88B5F"/>`).join(''),
      rock: h => R(0, 0, 480, h, '#F2E6D2') + [['.34', '#E6D3B4'], ['.52', '#DABF98'], ['.72', '#CBAA7E']].map(([y, f], i) => P(`M0 ${h * y}Q120 ${h * y - 14 + i * 6} 240 ${h * y}T480 ${h * y - 4}V${h}H0Z`, f)).join(''),
      desert: h => sky(h, '#FFF1D2') + C(410, 46, 26, '#FFC94D') + P(`M0 ${h * .64}Q130 ${h * .46} 270 ${h * .64}T480 ${h * .56}V${h}H0Z`, '#F6DA9C') + P(`M0 ${h * .8}Q180 ${h * .66} 330 ${h * .78}T480 ${h * .74}V${h}H0Z`, '#EFC97E'),
      snow: h => sky(h, '#DCEBFA') + P(`M20 ${h * .7}L130 ${h * .24}L240 ${h * .7}Z`, '#C5DCF2') + P(`M210 ${h * .7}L350 ${h * .18}L480 ${h * .7}Z`, '#CFE3F6') + P(`M104 ${h * .35}L130 ${h * .24}L156 ${h * .35}L130 ${h * .4}ZM322 ${h * .28}L350 ${h * .18}L375 ${h * .28}L350 ${h * .34}Z`, '#fff') + P(`M0 ${h * .7}Q240 ${h * .6} 480 ${h * .7}V${h}H0Z`, '#FAFDFF'),
      sea: h => sky(h) + C(420, 40, 22, '#FFD769') + cloud(110, 40) + R(0, h * .46, 480, h, '#A9DCF2') + [.56, .66, .76].map((y, i) => L(`M${30 + i * 30} ${h * y}q14 -9 28 0t28 0M${250 + i * 40} ${h * y}q14 -9 28 0t28 0`, '#fff', 3)).join('') + P(`M0 ${h * .9}Q240 ${h * .8} 480 ${h * .9}V${h}H0Z`, '#F7E3B0'),
      under: h => sky(h, '#C9EAF7') + R(0, h * .5, 480, h, '#B4E0F2') + P(`M0 ${h * .88}Q200 ${h * .8} 480 ${h * .9}V${h}H0Z`, '#F3DFA9') + [[36, 1], [58, .7], [436, .9], [458, .6]].map(([x, k]) => L(`M${x} ${h * .92}q-12 -${22 * k} 0 -${44 * k}t0 -${44 * k}`, '#8CCB9B', 7)).join('') + [[90, .3, 7], [104, .2, 4], [396, .36, 6], [384, .24, 4], [250, .1, 5]].map(([x, y, r]) => `<circle cx="${x}" cy="${y * h}" r="${r}" fill="none" stroke="#fff" stroke-width="2.5"/>`).join(''),
      storm: h => sky(h, '#CBD5E3') + cloud(110, 48, 1.5, '#A7B4C8') + cloud(340, 42, 1.7, '#B4C0D2') + [40, 90, 140, 210, 280, 330, 390, 440].map((x, i) => L(`M${x} ${h * (.36 + i % 3 * .08)}l-9 24`, '#8FA6C4', 3)).join('') + P(`M0 ${h * .78}Q240 ${h * .7} 480 ${h * .78}V${h}H0Z`, '#A9C79A'),
      night: h => sky(h, '#A9B5E3') + stars(h * .7, '#FFF8D6') + P(`M0 ${h * .76}Q170 ${h * .64} 330 ${h * .76}T480 ${h * .72}V${h}H0Z`, '#8391CB'),
      space: h => sky(h, '#97A3D9') + `<circle cx="240" cy="${h / 2}" r="${h * .47}" fill="#AEB8E6"/>` + stars(h, '#FFF8D6'),
      road: h => sky(h) + cloud(80, 38, .8) + town(h * .62, '#C5D6E8') + R(0, h * .62, 480, h, '#BFD9A8') + R(0, h * .7, 480, h * .3, '#A3ADBA') + [20, 120, 220, 320, 420].map(x => R(x, h * .93, 50, 5, '#fff', 2)).join(''),
      city: h => sky(h, '#E6EEF8') + town(h * .8, '#C3D2E6') + town(h * .8 + 26, '#D5E0EE') + R(0, h * .8, 480, h, '#CBD3DC'),
      room: h => R(0, 0, 480, h, '#FFF3E0') + R(34, 30, 92, h * .34, '#CFE8FA', 6) + L(`M80 30v${h * .34}M34 ${30 + h * .17}h92`, '#fff', 5) + R(372, 34, 70, h * .24, '#F7D9B4', 6) + R(0, h * .76, 480, h, '#E9CDA1') + R(0, h * .76, 480, 5, '#D9B780'),
      kitchen: h => R(0, 0, 480, h, '#F1F8F3') + [1, 2, 3, 4, 5, 6, 7].map(i => L(`M${i * 60} 0V${h * .7}`, '#DDEBE2', 2)).join('') + [.2, .45].map(y => L(`M0 ${h * y}H480`, '#DDEBE2', 2)).join('') + R(0, h * .72, 480, h, '#E7C9A0') + R(0, h * .72, 480, 9, '#C99F6B'),
      lab: h => R(0, 0, 480, h, '#E3F2F6') + R(330, 62, 128, 7, '#A9C6D2', 3) + [[344, 26, '#BFE3C4'], [372, 32, '#F6D9A8'], [402, 22, '#C9D6F5'], [430, 34, '#F3C6CF']].map(([x, k, f]) => R(x, 62 - k, 18, k, f, 4)).join('') + R(22, 62, 98, 7, '#A9C6D2', 3) + [[34, 28, '#C9D6F5'], [62, 22, '#F6D9A8'], [90, 32, '#BFE3C4']].map(([x, k, f]) => R(x, 62 - k, 18, k, f, 4)).join('') + R(0, h * .78, 480, h, '#D3BC98') + R(0, h * .78, 480, 7, '#BDA077'),
      body: h => R(0, 0, 480, h, '#FFE7E0') + `<circle cx="240" cy="${h / 2}" r="${h * .47}" fill="#FFF4F0"/>` + [[46, .24, 12], [84, .74, 8], [410, .2, 9], [444, .66, 13]].map(([x, y, r]) => C(x, y * h, r, '#FFD6CB')).join(''),
      micro: h => R(0, 0, 480, h, '#DCE6F0') + `<circle cx="240" cy="${h / 2}" r="${h * .48}" fill="#FBFDF4" stroke="#B9C8D8" stroke-width="7"/>`,
      grid: h => R(0, 0, 480, h, '#F2F7FF') + Array.from({ length: 11 }, (_, i) => L(`M${40 + i * 40} 0V${h}`, '#DCE8F8', 1.5)).join('') + Array.from({ length: Math.floor(h / 40) }, (_, i) => L(`M0 ${40 + i * 40}H480`, '#DCE8F8', 1.5)).join(''),
      plain: (h, k) => R(0, 0, 480, h, TINTS[k][0]) + `<circle cx="240" cy="${h / 2}" r="${h * .55}" fill="${TINTS[k][1]}"/>` + [[52, .3, 9], [96, .76, 14], [392, .24, 13], [436, .7, 8]].map(([x, y, r]) => C(x, y * h, r, TINTS[k][1])).join(''),
    };
  })(), FLOAT = { space: 1, body: 1, micro: 1, under: 1, soil: 1, plain: 1, grid: 1, night: 1 };   // here a thing is in the middle of the picture, elsewhere it stands on the ground
  // a little scene of CamDay drawings, on a canvas 480 wide and o.h high (default 280). Short form: o.of ['@name', …] = one to three drawings side by side in the place o.bg ('@name<' looks the other way),
  // o.sign '→' or '+' between them. A single drawing with nothing around it gets a quiet coloured ground by itself. Long form, drawn in this order:
  // boxes [x, y, w, h, fill, line?], ovals [cx, cy, rx, ry, fill], lines [x1, y1, x2, y2, colour?, width?], art ['@name', cx, cy, size, 'flip'?], arrows [x1, y1, x2, y2, colour?],
  // text [words, x, y, size?], tags [letter, x, y, x2?, y2?] = a letter in a ring, with a line to the thing it means
  F.scene = (o) => {
    const of = o.of || [], h = o.h || (of.length ? 240 : 280), ink = '#222', cap = ' stroke-linecap="round" stroke-linejoin="round"', art = [...(o.art || [])], signs = [];
    const only = !of.length && art.length === 1 && !(o.lines || []).length && !(o.ovals || []).length && !(o.arrows || []).length && !(o.tags || []).length && (o.boxes || []).every(b => b[4] === '#F4F7FB'), bg = PLACES[o.bg] ? o.bg : of.length || only ? 'plain' : '';
    if (of.length) { const n = of.length, z = Math.min(h - 50, [0, 190, 164, 128][n]), gap = [0, 0, o.sign ? 230 : 196, 148][n], y = FLOAT[bg] ? h / 2 : h - 22 - z / 2;
      of.forEach((x, i) => { const cx = 240 + (i - (n - 1) / 2) * gap; art.push([x.replace('<', ''), cx, y, z, /<$/.test(x) ? 1 : 0]); if (o.sign && i) signs.push([cx - gap / 2, y]); }); }
    const tint = tintOf((art[0] || [''])[0]);
    let s = `<rect width="480" height="${h}" rx="8" fill="#fff"/>` + (bg ? `<g class="scbg">${PLACES[bg](h, tint)}${of.length && !FLOAT[bg] ? art.map(([, x, y, z]) => `<ellipse cx="${x}" cy="${y + z / 2 - 2}" rx="${z * .38}" ry="8" fill="#000" fill-opacity=".1"/>`).join('') : ''}</g>` : '');   // white ground of its own: the dark words stand on a dark reading page too
    signs.forEach(([x, y]) => { s += o.sign === '+' ? `<path d="M${x - 15} ${y}h30M${x} ${y - 15}v30" stroke="#E5484D" stroke-width="7"${cap}/>` : `<path d="M${x - 24} ${y}h44m-15 -14l16 14l-16 14" fill="none" stroke="#E5484D" stroke-width="7"${cap}/>`; });
    if (!only) (o.boxes || []).forEach(([x, y, w, k, f, l]) => { s += `<rect x="${x}" y="${y}" width="${w}" height="${k}" rx="4" fill="${f || '#fff'}"${l ? ` stroke="${l}" stroke-width="3"` : ''}/>`; });
    (o.ovals || []).forEach(([x, y, rx, ry, f]) => { s += `<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${f || '#777'}"/>`; });
    (o.lines || []).forEach(([x, y, u, v, c, w]) => { s += `<path d="M${x} ${y}L${u} ${v}" fill="none" stroke="${c || ink}" stroke-width="${w || 4}"${cap}/>`; });
    art.forEach(([n, x, y, z, flip]) => { const d = typeof Art !== 'undefined' && Art.has(String(n).slice(1)) ? (Art.thing || Art.svg)(n.slice(1), z).replace('class="art ', 'class="artstill art ').replace('<svg ', `<svg x="${-z / 2}" y="${-z / 2}" `) : T(0, 0, n, { size: 14 });
      s += `<g transform="translate(${x} ${y})${flip ? ' scale(-1 1)' : ''}">${d}</g>`; });
    (o.arrows || []).forEach(([x, y, u, v, c]) => { const a = Math.atan2(v - y, u - x), p = (d, e) => `${(u - 18 * Math.cos(a + d) * e).toFixed(1)} ${(v - 18 * Math.sin(a + d) * e).toFixed(1)}`; s += `<path d="M${x} ${y}L${u} ${v}M${p(.5, 1)}L${u} ${v}L${p(-.5, 1)}" fill="none" stroke="${c || '#E5484D'}" stroke-width="6"${cap}/>`; });
    (o.text || []).forEach(([t, x, y, z]) => { s += T(x, y, t, { size: z || 20, bold: true, fill: ink }); });
    (o.tags || []).forEach(([l, x, y, u, v]) => { s += (u == null ? '' : `<path d="M${x} ${y}L${u} ${v}" stroke="${ink}" stroke-width="2.5"/><circle cx="${u}" cy="${v}" r="4" fill="${ink}"/>`) + `<circle cx="${x}" cy="${y}" r="17" fill="#FFF1B8" stroke="${ink}" stroke-width="2.5"/>` + T(x, y + 1, l, { size: 20, bold: true, fill: ink }); });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `class="sc"${o.t ? ` aria-label="${esc(o.t).replace(/"/g, '&quot;')}"` : ''} viewBox="0 0 480 ${h}"`), a: {} };
  };
  F.scene.ground = (h, name = '') => `<g class="scbg">${PLACES.plain(h, tintOf(name))}</g>`;   // for a picture of one thing alone (figures6.js)
  F.tenframe = (o) => {
    const n = o.n || 0, frames = Math.max(1, Math.ceil((o.of || n) / 10)), cs = 40; let s = '';
    for (let f = 0; f < frames; f++) { const x0 = 240 - 5 * cs / 2 * 2 / 2 - 100 + 0, y0 = 14 + f * (2 * cs + 16);
      for (let i = 0; i < 10; i++) { const r = Math.floor(i / 5), c = i % 5, x = 140 + c * cs, y = y0 + r * cs, k = f * 10 + i;
        s += `<rect x="${x}" y="${y}" width="${cs}" height="${cs}" fill="#fff" stroke="#1F2A37" stroke-width="2"/>`;
        if (k < n) s += `<circle cx="${x + cs / 2}" cy="${y + cs / 2}" r="${cs * 0.33}" fill="${o.color || '#D64545'}"/>`; } }
    const H = 14 + frames * (2 * cs + 16);
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${H}"`), a: {} };
  };
  // analogue clock: o.h (0-23), o.m
  F.clock = (o) => {
    const cx = 240, cy = 160, r = 120, h = (o.h || 0) % 12, m = o.m || 0; let s = `<circle cx="${cx}" cy="${cy}" r="${r}" fill="#FFFFFF" stroke="#1F2A37" stroke-width="4"/>`;
    for (let i = 0; i < 60; i++) { const a = i / 60 * 2 * Math.PI, r0 = i % 5 ? r - 8 : r - 16; s += `<line x1="${cx + r0 * Math.sin(a)}" y1="${cy - r0 * Math.cos(a)}" x2="${cx + (r - 2) * Math.sin(a)}" y2="${cy - (r - 2) * Math.cos(a)}" stroke="#1F2A37" stroke-width="${i % 5 ? 1 : 3}"/>`; }
    for (let i = 1; i <= 12; i++) { const a = i / 12 * 2 * Math.PI; s += T(cx + (r - 34) * Math.sin(a), cy - (r - 34) * Math.cos(a), String(i), { size: 18, bold: true }); }
    const ah = (h + m / 60) / 12 * 2 * Math.PI, am = m / 60 * 2 * Math.PI;
    s += `<line x1="${cx}" y1="${cy}" x2="${cx + 60 * Math.sin(ah)}" y2="${cy - 60 * Math.cos(ah)}" stroke="#1F2A37" stroke-width="8" stroke-linecap="round"/>`;
    s += `<line x1="${cx}" y1="${cy}" x2="${cx + 78 * Math.sin(am)}" y2="${cy - 78 * Math.cos(am)}" stroke="#3B7DD8" stroke-width="5" stroke-linecap="round"/><circle cx="${cx}" cy="${cy}" r="7" fill="#1F2A37"/>`;
    return { svg: W(s), a: {} };
  };
  // mapping diagram: two number lines (input above, output below) and an arrow from each input to its output.
  // o.min, o.max (default 0–10); o.pairs [[in, out], …]
  F.mapping = (o) => {
    const mn = o.min != null ? o.min : 0, mx = o.max != null ? o.max : 10, x0 = 70, x1 = 450, sx = v => x0 + (v - mn) / (mx - mn) * (x1 - x0), y1 = 50, y2 = 170;
    let s = `<defs><marker id="mpa" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="#3B7DD8"/></marker></defs>`;
    [[y1, 'input'], [y2, 'output']].forEach(([y, lb]) => { s += `<line x1="${x0 - 8}" y1="${y}" x2="${x1 + 8}" y2="${y}" stroke="${INK}" stroke-width="2"/>` + T(34, y, lb, { size: 13, bold: true });
      for (let v = mn; v <= mx; v++) s += `<line x1="${sx(v)}" y1="${y - 6}" x2="${sx(v)}" y2="${y + 6}" stroke="${INK}" stroke-width="1.5"/>` + T(sx(v), y === y1 ? y - 18 : y + 20, v < 0 ? '−' + (-v) : v, { size: 12 }); });
    (o.pairs || []).forEach(([a, b]) => { s += `<line x1="${sx(a)}" y1="${y1 + 4}" x2="${sx(b)}" y2="${y2 - 6}" stroke="#3B7DD8" stroke-width="2.4" marker-end="url(#mpa)"/>`; });
    return { svg: W(s).replace('viewBox="0 0 480 320"', 'viewBox="0 0 480 210"'), a: {} };
  };
  // inequality on a number line: open circles at o.a (and o.b), a thick line to the right/left (o.dir) or between them
  F.ineq = (o) => {
    const mn = o.min != null ? o.min : -5, mx = o.max != null ? o.max : 5, x0 = 40, x1 = 440, sx = v => x0 + (v - mn) / (mx - mn) * (x1 - x0), y = 70;
    let s = `<defs><marker id="iqa" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#D62F4B"/></marker></defs>`;
    s += `<line x1="${x0 - 14}" y1="${y}" x2="${x1 + 14}" y2="${y}" stroke="${INK}" stroke-width="2"/>`;
    for (let v = mn; v <= mx; v++) s += `<line x1="${sx(v)}" y1="${y - 6}" x2="${sx(v)}" y2="${y + 6}" stroke="${INK}" stroke-width="1.5"/>` + T(sx(v), y + 24, v < 0 ? '−' + (-v) : v, { size: 12 });
    const ya = y - 22, a = o.a, b = o.b;
    if (b != null) s += `<line x1="${sx(a)}" y1="${ya}" x2="${sx(b)}" y2="${ya}" stroke="#D62F4B" stroke-width="5"/>`;
    else s += `<line x1="${sx(a)}" y1="${ya}" x2="${o.dir === 'left' ? x0 - 10 : x1 + 10}" y2="${ya}" stroke="#D62F4B" stroke-width="5" marker-end="url(#iqa)"/>`;
    // o.ca / o.cb: closed (filled) circle at a / b for ≤ and ≥
    [[a, o.ca], [b, o.cb]].filter(([v]) => v != null).forEach(([v, c]) => { s += `<circle cx="${sx(v)}" cy="${ya}" r="7" fill="${c ? '#D62F4B' : '#fff'}" stroke="#D62F4B" stroke-width="3"/>`; });
    return { svg: W(s).replace('viewBox="0 0 480 320"', 'viewBox="0 0 480 110"'), a: {} };
  };
  /* Dec 2026 – algebra pictures. Bar model: o.rows [{ segs: [{ t, w, fill }], total }] – each row is a bar of labelled parts
     (lengths w, same scale on every row) with an optional brace and total underneath. */
  // the words of a part, as large as its box allows (16 at most): on one line, on two lines, or turned when the box is narrow; '' when even that would be too small to read
  const inBox = (cx, cy, t, w, h) => { const wide = v => Math.max(1, v.length) * 0.6, one = Math.min(16, (w - 4) / wide(t)), Z = v => ({ size: +v.toFixed(1), bold: true });
    if (one >= 11) return T(cx, cy, t, Z(one));
    const cut = [...t.matchAll(/ /g)].map(m => m.index).sort((a, b) => Math.abs(a - t.length / 2) - Math.abs(b - t.length / 2))[0], up = Math.min(14, (h - 4) / wide(t), w * 0.8);
    const two = cut > 0 ? Math.min(14, (w - 4) / Math.max(wide(t.slice(0, cut)), wide(t.slice(cut + 1)))) : 0;
    if (Math.max(one, two, up) < 9.9) return '';
    if (two >= up && two > one) return T(cx, cy - two * 0.6, t.slice(0, cut), Z(two)) + T(cx, cy + two * 0.6, t.slice(cut + 1), Z(two));
    return up > one ? `<g transform="rotate(-90 ${cx.toFixed(1)} ${cy.toFixed(1)})">${T(cx, cy, t, Z(up))}</g>` : T(cx, cy, t, Z(one)); };
  F.bars = (o) => {
    const R = o.rows || [], max = Math.max(1, ...R.map(r => (r.segs || []).reduce((a, g) => a + (g.w || 1), 0))), x0 = 40, wid = 400, h = 46, gap = R.length > 2 ? 30 : 46;
    const top = Math.max(24, (300 - R.length * (h + gap)) / 2); const PAL = ['#DCE8FB', '#FDE2C8', '#DDF3E4', '#F3E3FA', '#FFF2C2'];
    let s = '', y = top; const byT = {};   // parts with the same label share a colour unless c is given
    // a row such as x³ = x, x, x is a product: × stands between its parts, or it reads as a sum (POWER-BAR-01)
    const power = r => { const S = r.segs || [], l = String(r.label || '').replace(/\s/g, ''); return S.length > 1 && S.every(g => g.t === S[0].t) && /[⁰¹²³⁴⁵⁶⁷⁸⁹]\)?$/.test(l) && !/\+/.test(l.replace(/\([^)]*\)/g, '')); };
    R.forEach((r, ri) => { let x = x0; const out = [];
      (r.segs || []).forEach((g, gi) => { const w = (g.w || 1) / max * wid; s += `<rect x="${x.toFixed(1)}" y="${y}" width="${w.toFixed(1)}" height="${h}" fill="${g.fill || PAL[(g.c != null ? g.c : (byT[g.t] = byT[g.t] != null ? byT[g.t] : Object.keys(byT).length)) % PAL.length]}" stroke="${INK}" stroke-width="2"/>` ; const word = String(g.t == null ? '' : g.t), into = word && inBox(x + w / 2, y + h / 2, word, w, h); s += into; if (word && !into) out.push([x + w / 2, word]); x += w; });
      if (power(r)) { const w = (x - x0) / r.segs.length, k = Math.min(10, w * 0.2); for (let j = 1; j < r.segs.length; j++) s += `<circle cx="${(x0 + j * w).toFixed(1)}" cy="${y + h / 2}" r="${k.toFixed(1)}" fill="#fff" stroke="${INK}" stroke-width="1.4"/>` + T(x0 + j * w, y + h / 2, '×', { size: +(k * 1.7).toFixed(1), bold: true }); }
      if (r.label) s += T(x0, y - (out.length ? 34 : 10), r.label, { size: 13, bold: true, anchor: 'start' });
      // a part too narrow for its words: they stand above the bar, joined to it by a line, side by side
      let at = 0; out.forEach(p => { const hw = p[1].length * 4.4 + 3; at = Math.max(p[0], at ? at + hw : 0); p.push(at, hw); at += hw; }); for (let k = out.length - 1, lim = 474; k >= 0; k--) { const p = out[k]; p[2] = Math.min(p[2], lim - p[3]); lim = p[2] - p[3]; }
      out.forEach(p => { s += `<path d="M${p[0].toFixed(1)} ${y + 4}V${y - 3}L${p[2].toFixed(1)} ${y - 8}" fill="none" stroke="${INK}" stroke-width="1.4"/>` + T(p[2], y - 17, p[1], { size: 15, bold: true }); });
      if (r.total != null) { const yb = y + h + 6; s += `<path d="M${x0} ${yb} q0 8 8 8 L${(x0 + x) / 2 - 6} ${yb + 8} q6 0 6 8 q0 -8 6 -8 L${x - 8} ${yb + 8} q8 0 8 -8" fill="none" stroke="${INK}" stroke-width="1.6"/>` + T((x0 + x) / 2, yb + 26, r.total, { size: 15, bold: true }); }
      y += h + gap + (r.total != null ? 18 : 0); });
    if (o.note) { const dn = R.length && R[R.length - 1].total != null ? 22 : 0; s += T(240, y - gap + 14 + dn, o.note, { size: 13, fill: GREY }); y += 20 + dn; }   // a short given fact under the bars (and under the total)
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${Math.max(120, Math.ceil(y + 4))}"`), a: {} };
  };
  // Area model for expanding brackets: o.top [labels across], o.side [labels down], o.cells [[text]] ('' = empty for the learner), o.tw / o.sw relative sizes
  F.areamodel = (o) => {
    const top = o.top || ['x', '4'], side = o.side || ['3'], tw = o.tw || top.map(() => 1), sw = o.sw || side.map(() => 1), cells = o.cells || [];
    const W0 = 330, H0 = Math.min(200, 70 * side.length + 40), x0 = 110, y0 = 60, sT = tw.reduce((a, b) => a + b, 0), sS = sw.reduce((a, b) => a + b, 0);
    let s = '', y = y0;
    side.forEach((sl, i) => { const hh = sw[i] / sS * H0; let x = x0; s += T(x0 - 18, y + hh / 2, sl, { size: 18, bold: true, anchor: 'end' });
      top.forEach((tl, j) => { const ww = tw[j] / sT * W0; s += `<rect x="${x.toFixed(1)}" y="${y.toFixed(1)}" width="${ww.toFixed(1)}" height="${hh.toFixed(1)}" fill="${['#DCE8FB', '#FDE2C8', '#DDF3E4'][j % 3]}" stroke="${INK}" stroke-width="2"/>`;
        if (i === 0) s += T(x + ww / 2, y0 - 20, tl, { size: 18, bold: true }); const c = (cells[i] || [])[j]; if (c) s += T(x + ww / 2, y + hh / 2, c, { size: 17 }); x += ww; }); y += hh; });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${Math.ceil(y + 20)}"`), a: {} };
  };
  // Function machine: o.inp → boxes o.ops → o.out
  F.machine = (o) => {
    const ops = o.ops || ['× 2'], n = ops.length + 2, bw = Math.min(110, 440 / n - 14), gap = (440 - n * bw) / (n - 1), y = 40, h = 52; let s = `<defs><marker id="mca" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="${INK}"/></marker></defs>`;
    [o.inp, ...ops, o.out].forEach((t, i) => { const x = 20 + i * (bw + gap), mid = i > 0 && i < n - 1;
      s += mid ? `<rect x="${x}" y="${y}" width="${bw}" height="${h}" rx="10" fill="#FFF2C2" stroke="${INK}" stroke-width="2.4"/>` : `<rect x="${x}" y="${y}" width="${bw}" height="${h}" rx="26" fill="#fff" stroke="${INK}" stroke-width="2" stroke-dasharray="${t === '?' ? '5 4' : ''}"/>`;
      s += T(x + bw / 2, y + h / 2, t, { size: 18, bold: true });
      if (i < n - 1) s += `<line x1="${x + bw + 4}" y1="${y + h / 2}" x2="${x + bw + gap - 4}" y2="${y + h / 2}" stroke="${INK}" stroke-width="2.4" marker-end="url(#mca)"/>`; });
    s += T(20 + bw / 2, y + h + 18, 'input', { size: 12, fill: '#6B7A90' }) + T(20 + (n - 1) * (bw + gap) + bw / 2, y + h + 18, 'output', { size: 12, fill: '#6B7A90' });
    return { svg: W(s).replace('viewBox="0 0 480 320"', 'viewBox="0 0 480 130"'), a: {} };
  };
  /* Place-value chart: o.cols column headings (a '.' column is the decimal point), o.rows [[digit per column]] (row labels in o.labels),
     o.move = { from, to, text }: an arrow from row from to row to with the reason (e.g. '× 100: 2 places left') */
  F.pvchart = (o) => {
    const cols = o.cols || ['Th', 'H', 'T', 'O', '.', 't', 'h', 'th'], rows = o.rows || [], lab = o.labels || [], lw = lab.length ? 70 : 0;
    const cw = (440 - lw) / cols.filter(c => c !== '.').length, x0 = 20 + lw, rh = 44, y0 = 40; let s = '', x = x0; const xs = [];
    cols.forEach(c => { if (c === '.') { xs.push(x); return; } xs.push(x + cw / 2); s += `<rect x="${x}" y="${y0 - 30}" width="${cw}" height="30" fill="#E8EEF7" stroke="${INK}" stroke-width="1.5"/>` + T(x + cw / 2, y0 - 15, c, { size: 14, bold: true }); x += cw; });
    rows.forEach((r, i) => { const y = y0 + i * rh; let xx = x0, dot = ''; cols.forEach((c, j) => { if (c === '.') { if (r.some((d, k) => k > j && d !== '' && d != null)) dot = `<circle cx="${xx}" cy="${y + rh / 2 + 8}" r="4" fill="${INK}"/>`; return; }
        s += `<rect x="${xx}" y="${y}" width="${cw}" height="${rh}" fill="#fff" stroke="${INK}" stroke-width="1.2"/>`; if (r[j] !== '' && r[j] != null) s += T(xx + cw / 2, y + rh / 2, r[j], { size: 20, bold: true, fill: r[j] === '?' ? '#D62F4B' : INK }); xx += cw; }); s += dot;   // last, or the next cell covers half of the point
      if (lab[i]) s += T(20 + lw - 8, y + rh / 2, lab[i], { size: 13, bold: true, anchor: 'end' }); });
    const yEnd = y0 + rows.length * rh;
    if (o.move && o.move.dir === 'none') s += T(240, yEnd + 22, o.move.text, { size: 15, bold: true, fill: '#3B7DD8' });
    else if (o.move) s += `<defs><marker id="pva" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#3B7DD8"/></marker></defs>` + T(240, yEnd + 22, o.move.text, { size: 15, bold: true, fill: '#3B7DD8' }) +
      `<line x1="${o.move.dir === 'right' ? 160 : 320}" y1="${yEnd + 42}" x2="${o.move.dir === 'right' ? 320 : 160}" y2="${yEnd + 42}" stroke="#3B7DD8" stroke-width="3" marker-end="url(#pva)"/>`;
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${yEnd + (o.move ? (o.move.dir === 'none' ? 36 : 60) : 16)}"`), a: {} };
  };
  // Population and sample: dots for people in a box (o.pop label), a ring around the sampled ones (o.sample label), o.n dots, o.k sampled
  F.popsample = (o) => {
    const n = o.n || 60, k = o.k || 8, cols = 12, dx = 30, dy = 30, x0 = 70, y0 = 70; let s = `<rect x="40" y="40" width="400" height="${Math.ceil(n / cols) * dy + 24}" rx="16" fill="#F6F9FD" stroke="${INK}" stroke-width="2"/>` + T(56, 26, o.pop || 'Population', { size: 15, bold: true, anchor: 'start' });
    const pick = new Set(); let seed = 7; while (pick.size < Math.min(k, n)) { seed = (seed * 9301 + 49297) % 233280; pick.add(Math.floor(seed / 233280 * n)); }
    for (let i = 0; i < n; i++) { const x = x0 + (i % cols) * dx, y = y0 + Math.floor(i / cols) * dy, on = pick.has(i);
      s += `<circle cx="${x}" cy="${y}" r="9" fill="${on ? '#E0663A' : '#B8C7DC'}"/>` + (on ? `<circle cx="${x}" cy="${y}" r="13" fill="none" stroke="#E0663A" stroke-width="2"/>` : ''); }
    const yb = y0 + Math.ceil(n / cols) * dy + 2; s += `<circle cx="60" cy="${yb + 16}" r="8" fill="#E0663A"/>` + T(76, yb + 17, o.sample || 'Sample', { size: 14, bold: true, anchor: 'start', fill: '#B4471F' });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${yb + 36}"`), a: {} };
  };
  // Fraction × fraction: a rectangle cut into o.c columns and o.r rows; o.a columns shaded blue (a/c), o.b rows hatched orange (b/r); the overlap shows the product
  F.fracgrid = (o) => {
    const C = o.c || 5, R = o.r || 3, A = o.a || 0, B = o.b || 0, w = 300, h = 200, x0 = 110, y0 = 40, cw = w / C, rh = h / R; let s = '';
    for (let i = 0; i < R; i++) for (let j = 0; j < C; j++) { const inA = j < A, inB = i < B; s += `<rect x="${x0 + j * cw}" y="${y0 + i * rh}" width="${cw}" height="${rh}" fill="${inA && inB ? '#9BB9EC' : inA ? '#DCE8FB' : inB ? '#FDE2C8' : '#fff'}" stroke="${INK}" stroke-width="1.3"/>`; }
    s += `<rect x="${x0}" y="${y0}" width="${w}" height="${h}" fill="none" stroke="${INK}" stroke-width="2.4"/>`;
    if (o.top) s += T(x0 + A * cw / 2, y0 - 14, o.top, { size: 15, bold: true, fill: '#2B5FB3' });
    if (o.side) s += T(x0 - 14, y0 + B * rh / 2, o.side, { size: 15, bold: true, fill: '#B4471F', anchor: 'end' });
    return { svg: W(s).replace('viewBox="0 0 480 320"', 'viewBox="0 0 480 260"'), a: {} };
  };
  // Several figures side by side: o.items [{ kind, ... }] (each drawn by its own kind and scaled into its slot), o.caps [captions],
  // o.h height (320 when not given); an item's own vb ('x y w h') shows only that part of its drawing, so a small drawing fills its slot
  F.row = (o) => {
    const it = o.items || [], n = it.length || 1, w = 480 / n, H = o.h || 320; let s = '';
    it.forEach((f, i) => { const g = F[f.kind] ? F[f.kind](Object.assign(n > 1 ? { big: true, words: Math.min(n, 2.2) } : {}, f)) : { svg: '' },   // big, words: the words are drawn larger in a row, so the parts leave room for them
        vb = f.vb || (g.svg.match(/viewBox="([^"]+)"/) || [, '0 0 480 320'])[1], k = f.vb ? 480 / f.vb.split(' ')[2] : 1, inner = g.svg.replace(/^<svg[^>]*>/, '').replace(/<\/svg>$/, '').replace(/font-size="([\d.]+)"/g, (m, v) => `font-size="${(v * Math.max(1, Math.min(n, 2.2) / k)).toFixed(1)}"`).replace(/stroke-width="([\d.]+)"/g, (m, v) => `stroke-width="${(v * Math.max(.8, Math.min(n, 2) * 0.8 / k)).toFixed(2)}"`);   // text and lines stay readable when the item is shrunk
      s += `<svg x="${i * w}" y="0" width="${w}" height="${o.caps ? H - 30 : H}" viewBox="${vb}" preserveAspectRatio="xMidYMid meet">${inner}</svg>`;
      if (o.caps && o.caps[i]) s += T(i * w + w / 2, H - 14, o.caps[i], { size: 15, bold: true }); });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${H}"`), a: {} };
  };
  // 3D solids in oblique view: o.shape 'prism' | 'pyramid' | 'cone' | 'sphere' | 'cylinder', o.n sides of the base; back edges dashed
  F.solid3 = (o) => {
    const k = o.shape || 'prism', n = o.n || 6, cx = 240, cy = 236, R = 120, sq = 0.34, H = 150; let s = '';
    const base = Array.from({ length: n }, (_, i) => { const t = Math.PI / 2 + Math.PI / n + 0.35 + i * 2 * Math.PI / n; return [cx + R * Math.cos(t), cy + R * sq * Math.sin(t), Math.sin(t)]; });
    const ln = (a, b, back) => `<line x1="${a[0].toFixed(1)}" y1="${a[1].toFixed(1)}" x2="${b[0].toFixed(1)}" y2="${b[1].toFixed(1)}" stroke="${back ? '#8A94A6' : INK}" stroke-width="${back ? 1.5 : 2.4}"${back ? ' stroke-dasharray="5 4"' : ''}/>`;
    const backEdge = i => base[i][2] + base[(i + 1) % n][2] < 0, hidV = i => backEdge(i) && backEdge((i + n - 1) % n);   // a side whose middle lies behind the centre is not seen; nor is an edge between two such sides (FIG-HIDDEN-01)
    if (k === 'sphere') s += `<circle cx="${cx}" cy="160" r="120" fill="#DCE8FB" stroke="${INK}" stroke-width="2.4"/><ellipse cx="${cx}" cy="160" rx="120" ry="36" fill="none" stroke="#8A94A6" stroke-width="1.5" stroke-dasharray="5 4"/>`;
    else if (k === 'cone' || k === 'cylinder') { const top = k === 'cone' ? `<path d="M${cx - R} ${cy} L${cx} ${cy - H - 40} L${cx + R} ${cy}" fill="#DCE8FB" stroke="${INK}" stroke-width="2.4"/>` : `<rect x="${cx - R}" y="${cy - H}" width="${2 * R}" height="${H}" fill="#DCE8FB" stroke="none"/><line x1="${cx - R}" y1="${cy - H}" x2="${cx - R}" y2="${cy}" stroke="${INK}" stroke-width="2.4"/><line x1="${cx + R}" y1="${cy - H}" x2="${cx + R}" y2="${cy}" stroke="${INK}" stroke-width="2.4"/><ellipse cx="${cx}" cy="${cy - H}" rx="${R}" ry="${R * sq}" fill="#C7D9F5" stroke="${INK}" stroke-width="2.4"/>`;
      s += top + `<path d="M${cx - R} ${cy} A${R} ${R * sq} 0 0 0 ${cx + R} ${cy}" fill="#DCE8FB" stroke="${INK}" stroke-width="2.4"/><path d="M${cx - R} ${cy} A${R} ${R * sq} 0 0 1 ${cx + R} ${cy}" fill="none" stroke="#8A94A6" stroke-width="1.5" stroke-dasharray="5 4"/>`; }
    else if (k === 'pyramid') { const ap = [cx, cy - H - 30]; s += `<polygon points="${base.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')} " fill="#DCE8FB" stroke="none"/>`;
      base.forEach((p, i) => { s += ln(p, base[(i + 1) % n], backEdge(i)) + ln(p, ap, hidV(i)); }); }
    else { const top = base.map(p => [p[0], p[1] - H, p[2]]); s += `<polygon points="${top.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ')}" fill="#C7D9F5" stroke="none"/>`;
      base.forEach((p, i) => { s += ln(p, base[(i + 1) % n], backEdge(i)) + ln(top[i], top[(i + 1) % n], false) + ln(p, top[i], hidV(i)); }); }
    if (o.label) s += T(240, 306, o.label, { size: 15, bold: true });
    return { svg: W(s), a: {} };
  };
  // Double number line (percentages, ratios, conversions): o.max length in units; o.top / o.bot [[position, label]]; o.names [top name, bottom name]
  F.dnl = (o) => {
    const mx = o.max || 100, x0 = Math.max(70, ...(o.names || []).map(n => (String(n).length > 8 ? String(n).length * 6.8 + 18 : 0))), x1 = 450, sx = v => x0 + v / mx * (x1 - x0), yt = 80, yb = 150; let s = '', low = yb + 26;   // long names push the lines to the right; low: the lowest label, the note stands under it (DNL-NOTE-LAYOUT-01)
    [[yt, o.top || []], [yb, o.bot || []]].forEach(([y, ls], k) => { s += `<line x1="${x0}" y1="${y}" x2="${x1}" y2="${y}" stroke="${INK}" stroke-width="2.4"/>`;
      let end = -99, far = false; ls.forEach(([v, t]) => { const hw = String(t).length * 4.6; far = sx(v) - hw < end + 5 && !far; if (!far) end = sx(v) + hw; else if (k) low = yb + 46;
        s += `<line x1="${sx(v)}" y1="${y - 9 - (!k && far ? 20 : 0)}" x2="${sx(v)}" y2="${y + 9 + (k && far ? 20 : 0)}" stroke="${INK}" stroke-width="2"/>` + T(sx(v), (k ? y + 26 : y - 22) + (far ? (k ? 20 : -20) : 0), t, { size: 15, bold: true, fill: t === '?' ? '#D62F4B' : INK }); }); });
    (o.names || []).forEach((n, k) => { s += T(x0 - 14, k ? yb : yt, n, { size: 13, anchor: 'end', fill: '#6B7A90' }); });
    if (o.note) s += T((x0 + x1) / 2, low + 30, o.note, { size: 13, fill: '#6B7A90' });   // "not drawn to scale"
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${o.note ? low + 46 : 212}"`), a: {} };
  };
  // A bag of counters: o.counts { colour name: number } (colour names red, blue, green, yellow, white, black, purple, orange); o.hide true shows '?' counters
  F.bag = (o) => {
    const PAL = { red: '#E0473E', blue: '#3B7DD8', green: '#2E9E5B', yellow: '#F2C230', white: '#FFFFFF', black: '#333A45', purple: '#8A5CD1', orange: '#F08A24' };
    const list = []; Object.entries(o.counts || {}).forEach(([c, n]) => { for (let i = 0; i < n; i++) list.push(c); });
    let seed = list.length * 7 + 3; const rnd = () => (seed = (seed * 9301 + 49297) % 233280) / 233280;
    for (let i = list.length - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [list[i], list[j]] = [list[j], list[i]]; }
    let s = `<path d="M150 70 Q110 70 100 130 L86 250 Q84 290 130 292 L350 292 Q396 290 394 250 L380 130 Q370 70 330 70 Z" fill="#F3E7D3" stroke="${INK}" stroke-width="2.6"/><path d="M150 70 Q240 40 330 70" fill="none" stroke="${INK}" stroke-width="2.6"/>`;
    const cols = Math.min(8, Math.ceil(Math.sqrt(list.length * 2))), r = Math.min(16, 120 / cols);
    list.forEach((c, i) => { const x = 150 + (i % cols) * (180 / Math.max(1, cols - 1)), y = 120 + Math.floor(i / cols) * (r * 2.3); s += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${r}" fill="${PAL[c] || '#ccc'}" stroke="${INK}" stroke-width="1.6"/>`; });
    const keys = Object.keys(o.counts || {}); s += keys.map((c, i) => `<circle cx="${30}" cy="${28 + i * 0}" r="0"/>`).join('');
    return { svg: W(s), a: {} };
  };
  // Dice faces: o.faces [1..6] drawn as dice with pips (o.hl: faces drawn highlighted)
  F.dice = (o) => {
    const F6 = o.faces || [1, 2, 3, 4, 5, 6], hl = new Set(o.hl || []), n = F6.length, sz = Math.min(64, 420 / n - 10), g = (440 - n * sz) / Math.max(1, n - 1);
    const P = { 1: [[0, 0]], 2: [[-1, -1], [1, 1]], 3: [[-1, -1], [0, 0], [1, 1]], 4: [[-1, -1], [1, -1], [-1, 1], [1, 1]], 5: [[-1, -1], [1, -1], [0, 0], [-1, 1], [1, 1]], 6: [[-1, -1], [1, -1], [-1, 0], [1, 0], [-1, 1], [1, 1]] };
    let s = ''; F6.forEach((f, i) => { const x = 20 + i * (sz + g), y = 40; s += `<rect x="${x}" y="${y}" width="${sz}" height="${sz}" rx="10" fill="${hl.has(f) ? '#FDE2C8' : '#fff'}" stroke="${INK}" stroke-width="2.4"/>`;
      (P[f] || []).forEach(([a, b]) => { s += `<circle cx="${(x + sz / 2 + a * sz * 0.26).toFixed(1)}" cy="${(y + sz / 2 + b * sz * 0.26).toFixed(1)}" r="${(sz * 0.08).toFixed(1)}" fill="${INK}"/>`; }); });
    return { svg: W(s).replace('viewBox="0 0 480 320"', `viewBox="0 0 480 ${60 + sz}"`), a: {} };
  };
})();
