/* Camday — mathematics figure library (SVG, viewBox 480×320). Original Camday artwork drawn from parameters.
   Use in a question as fig: { kind: 'shape', ... }. Each returns { svg, a } like figures.js. */
(function () {
  const AF = window.AtomicFig; if (!AF) return;
  const F = AF.F, INK = '#0B2545', BLUE = '#0149AF', RED = '#C0392B', FILL = '#EAF2FF', GOLD = '#F3BF69', GREY = '#8A94A6';
  let uid = 0;
  const esc = s => String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  const W = inner => `<svg viewBox="0 0 480 320" xmlns="http://www.w3.org/2000/svg" role="img" font-family="Figtree, Arial, sans-serif">${inner}</svg>`;
  const T = (x, y, s, o = {}) => `<text x="${(+x).toFixed(1)}" y="${(+y).toFixed(1)}" font-size="${o.size || 15}" fill="${o.fill || INK}" text-anchor="${o.anchor || 'middle'}" dominant-baseline="middle" ${o.bold ? 'font-weight="700"' : ''} ${o.italic ? 'font-style="italic"' : ''}>${esc(s)}</text>`;
  const L = (x1, y1, x2, y2, o = {}) => `<line x1="${(+x1).toFixed(1)}" y1="${(+y1).toFixed(1)}" x2="${(+x2).toFixed(1)}" y2="${(+y2).toFixed(1)}" stroke="${o.c || INK}" stroke-width="${o.w || 2}" ${o.dash ? `stroke-dasharray="${o.dash}"` : ''} ${o.m ? `marker-end="url(#${o.m})"` : ''}/>`;
  const arrow = (id, col) => `<defs><marker id="${id}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="${col || INK}"/></marker></defs>`;
  // fit a list of points [x,y] (any units, y up) into a box, returning a mapper
  function fit(pts, box = [50, 30, 430, 290]) {
    const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]); const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const sc = Math.min((box[2] - box[0]) / ((x1 - x0) || 1), (box[3] - box[1]) / ((y1 - y0) || 1));
    const ox = box[0] + ((box[2] - box[0]) - (x1 - x0) * sc) / 2, oy = box[3] - ((box[3] - box[1]) - (y1 - y0) * sc) / 2;
    return p => [ox + (p[0] - x0) * sc, oy - (p[1] - y0) * sc];
  }
  const angleArc = (P, A, B, r, lab, right, col, near) => {   // near: the angle names drawn before in the same shape; a name that would touch one goes lower
    // arc at P between rays to A and B
    const a1 = Math.atan2(A[1] - P[1], A[0] - P[0]), a2 = Math.atan2(B[1] - P[1], B[0] - P[0]);
    let d = a2 - a1; while (d <= -Math.PI) d += 2 * Math.PI; while (d > Math.PI) d -= 2 * Math.PI;
    if (right) { const u = [Math.cos(a1), Math.sin(a1)], v = [Math.cos(a2), Math.sin(a2)], k = 14;
      return `<path d="M${P[0] + u[0] * k} ${P[1] + u[1] * k} L${P[0] + (u[0] + v[0]) * k} ${P[1] + (u[1] + v[1]) * k} L${P[0] + v[0] * k} ${P[1] + v[1] * k}" fill="none" stroke="${INK}" stroke-width="1.5"/>`; }
    const s = [P[0] + r * Math.cos(a1), P[1] + r * Math.sin(a1)], e = [P[0] + r * Math.cos(a1 + d), P[1] + r * Math.sin(a1 + d)], mid = a1 + d / 2;
    return `<path d="M${s[0].toFixed(1)} ${s[1].toFixed(1)} A${r} ${r} 0 0 ${d > 0 ? 1 : 0} ${e[0].toFixed(1)} ${e[1].toFixed(1)}" fill="none" stroke="${col || BLUE}" stroke-width="${col ? 3.2 : 1.8}"/>` + (lab ? (() => { const hw = String(lab).length * 4.1, dd = r + 9 + hw * Math.abs(Math.cos(mid)) + 8 * Math.abs(Math.sin(mid)), x = P[0] + dd * Math.cos(mid); let y = P[1] + dd * Math.sin(mid); while (near && near.some(q => Math.abs(q[0] - x) < hw + q[2] && Math.abs(q[1] - y) < 15)) y += 8; if (near) near.push([x, y, hw]); return T(x, y, lab, { size: 14, fill: col || BLUE, bold: true }); })() : '');
  };

  // polygon from points (y up); o.v vertex labels, o.s side labels (side i joins point i and i+1), o.ang angle labels, o.right [i…] right angles, o.fill
  F.shape = (o) => {
    // o.ext = { side: [i, j], v: 'D', ang: 'x' }: side i→j carried on past j to a point D, with the exterior angle at j marked outside the shape
    // o.hl = vertex index: that angle drawn thick in red (to show which angle a learner has found)
    const pts = o.pts || [[0, 0], [4, 0], [0, 3]], n = pts.length, wd = o.words || 1;   // wd: how much larger the words are drawn (F.row)
    const ex = o.ext && (() => { const [i, j] = o.ext.side, a = pts[i], b = pts[j], k = o.ext.k != null ? o.ext.k : [(j + 1) % n, (j + n - 1) % n].find(t => t !== i); return { j, k, d: [b[0] + (b[0] - a[0]) * 0.55, b[1] + (b[1] - a[1]) * 0.55] }; })();
    const map = fit(ex ? pts.concat([ex.d]) : pts, o.box || (o.note ? [70, 36, 410, 252] : wd > 1 && (o.s || []).some(Boolean) ? [104, 52, 376, 268] : [70, 40, 410, 280])), P = pts.map(map);
    const cx = P.reduce((a, p) => a + p[0], 0) / n, cy = P.reduce((a, p) => a + p[1], 0) / n;
    const inside = q => { let c = false; for (let i = 0, j = n - 1; i < n; j = i++) { const [xi, yi] = P[i], [xj, yj] = P[j]; if ((yi > q[1]) !== (yj > q[1]) && q[0] < (xj - xi) * (q[1] - yi) / (yj - yi) + xi) c = !c; } return c; };
    let s = `<polygon points="${P.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ')}" fill="${o.fill || FILL}" stroke="${INK}" stroke-width="2.4"/>`;
    (o.s || []).forEach((lab, i) => { if (!lab) return; const a = P[i], b = P[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2; let nx = -(b[1] - a[1]), ny = b[0] - a[0]; const nl = Math.hypot(nx, ny) || 1; nx /= nl; ny /= nl; if (inside([mx + nx * 6, my + ny * 6])) { nx = -nx; ny = -ny; } const hw = String(lab).length * 4.4 * wd, off = 10 + hw * Math.abs(nx) + 9 * wd * Math.abs(ny); s += T(Math.min(476 - hw, Math.max(4 + hw, mx + nx * off)), Math.min(312, Math.max(10, my + ny * off)), lab, { size: 15, bold: true }); });
    if (ex) { const D = map(ex.d); s += L(P[ex.j][0], P[ex.j][1], D[0], D[1], { w: 2.4 }); s += angleArc(P[ex.j], D, P[ex.k], 30, o.ext.ang || ''); if (o.ext.v) { const dx = D[0] - P[ex.j][0], dy = D[1] - P[ex.j][1], dl = Math.hypot(dx, dy) || 1; s += T(D[0] + dx / dl * 16, D[1] + dy / dl * 16, o.ext.v, { bold: true, italic: true, size: 16 }); } }
    const near = []; (o.ang || []).forEach((lab, i) => { if (!lab && !(o.right || []).includes(i) && o.hl !== i) return; s += angleArc(P[i], P[(i + n - 1) % n], P[(i + 1) % n], 26, lab, (o.right || []).includes(i), o.hl === i ? RED : null, near); });
    (o.right || []).forEach(i => { if (!(o.ang || [])[i]) s += angleArc(P[i], P[(i + n - 1) % n], P[(i + 1) % n], 26, '', true); });
    (o.v || []).forEach((lab, i) => { if (!lab) return; let dx = P[i][0] - cx, dy = P[i][1] - cy; const d = Math.hypot(dx, dy) || 1;
      if (ex && i === ex.j) { const D = map(ex.d), ux = D[0] - P[i][0], uy = D[1] - P[i][1], k = (dx * ux + dy * uy) / (ux * ux + uy * uy); dx -= k * ux; dy -= k * uy; const l = Math.hypot(dx, dy) || 1; dx *= d / l; dy *= d / l; }   // a side goes on past this corner: its letter stands square to that line, not on it
      s += T(P[i][0] + dx / d * 18, P[i][1] + dy / d * 18, lab, { bold: true, italic: true, size: 16 }); });
    (o.ticks || []).forEach((k, i) => { if (!k) return; const a = P[i], b = P[(i + 1) % n], mx = (a[0] + b[0]) / 2, my = (a[1] + b[1]) / 2, ang = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2; for (let j = 0; j < k; j++) { const off = (j - (k - 1) / 2) * 6, ux = Math.cos(ang - Math.PI / 2) * off, uy = Math.sin(ang - Math.PI / 2) * off; s += L(mx + ux - Math.cos(ang) * 7, my + uy - Math.sin(ang) * 7, mx + ux + Math.cos(ang) * 7, my + uy + Math.sin(ang) * 7, { w: 1.6 }); } });
    // o.alt = { v: vertex index, t: label }: dashed height from that vertex square to side 0 (base extended when the foot falls outside)
    if (o.alt) { const V = P[o.alt.v], A = P[0], B = P[1], dx = B[0] - A[0], dy = B[1] - A[1], u = ((V[0] - A[0]) * dx + (V[1] - A[1]) * dy) / (dx * dx + dy * dy), F2 = [A[0] + u * dx, A[1] + u * dy], dl = Math.hypot(dx, dy), ex = dx / dl, ey = dy / dl, hx = V[0] - F2[0], hy = V[1] - F2[1], hl = Math.hypot(hx, hy) || 1, nx = hx / hl * 10, ny = hy / hl * 10;
      if (u < 0 || u > 1) s += L(u < 0 ? A[0] : B[0], u < 0 ? A[1] : B[1], F2[0], F2[1], { w: 1.6, dash: '5 4' });
      s += L(V[0], V[1], F2[0], F2[1], { w: 2, dash: '6 4', c: RED }) + `<path d="M${F2[0] + ex * 10} ${F2[1] + ey * 10} l${nx} ${ny} l${-ex * 10} ${-ey * 10}" fill="none" stroke="${RED}" stroke-width="1.6"/>`;
      if (o.alt.t) { const mx = (V[0] + F2[0]) / 2, sd = cx < mx ? -1 : 1; s += T(mx + sd * (12 + String(o.alt.t).length * 3.5), (V[1] + F2[1]) / 2, o.alt.t, { bold: true, fill: RED }); } }
    if (o.note) s += T(240, 306, o.note, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // two parallel lines cut by a transversal; o.labels: {a..h: text} at the 8 angle positions (a,b,c,d at top crossing clockwise from top-left)
  // a, c, e, g are the angles under 90°. A number that says otherwise ("134°" at e) turns the crossing line the other way, so no obtuse angle is drawn as an acute one (FIG-ANGLE-01); o.slope below 0 does the same
  F.parallel = (o) => {
    const lab = o.labels || {}, num = c => parseFloat(/^\d+(\.\d+)?(?=\s*°$)/.exec(lab[c] || '')), turn = !o.slope && 'abcdefgh'.split('').some(c => 'aceg'.includes(c) ? num(c) > 90 : num(c) < 90);
    const id = 'pa' + (++uid), y1 = 110, y2 = 220, sl = turn ? -1.4 : o.slope || 1.4, x1 = sl < 0 ? 300 : 210, x2 = x1 + (y2 - y1) / sl, hx = 80 / sl;
    let s = arrow(id) + L(40, y1, 440, y1, { w: 2.4 }) + L(40, y2, 440, y2, { w: 2.4 }) + L(x1 - hx, y1 - 80, x2 + hx, y2 + 80, { w: 2.4 });
    s += `<path d="M120 ${y1 - 5} l8 5 l-8 5 M126 ${y1 - 5} l8 5 l-8 5 M120 ${y2 - 5} l8 5 l-8 5 M126 ${y2 - 5} l8 5 l-8 5" fill="none" stroke="${INK}" stroke-width="2"/>`;
    // each label is anchored away from the transversal (end on its left, start on its right), measured where the line comes closest to the text,
    // so long labels ("x + 40", "3a − 10") never sit on the line; y is the text's middle (dominant-baseline), ±10 units leaves room for print enlargement
    const pos = (X, Y, k) => { const yb = k < 2 ? Y - 16 : Y + 17, top = yb - 10, bot = yb + 10, at = [top, bot].map(y => X + (y - Y) / sl);
      return k % 3 ? [Math.max(...at) + 6, yb, 'start'] : [Math.min(...at) - 6, yb, 'end']; };
    'abcdefgh'.split('').forEach((c, i) => { if (!lab[c]) return; const [X, Y] = i < 4 ? [x1, y1] : [x2, y2]; const p = pos(X, Y, i % 4); s += T(p[0], p[1], lab[c], { bold: true, fill: BLUE, anchor: p[2] }); });
    return { svg: W(s), a: {} };
  };
  // circle / semicircle / quarter circle / sector with radius or diameter labelled
  F.circle = (o) => {
    const cx = 240, cy = 165, r = 115, part = o.part || 'full', ang = o.angle || 360; let s = '';
    if (part === 'full') s += `<circle cx="${cx}" cy="${cy}" r="${r}" fill="${FILL}" stroke="${INK}" stroke-width="2.4"/>`;
    else { const a = part === 'semi' ? 180 : part === 'quarter' ? 90 : ang, e = a * Math.PI / 180; const ex = cx + r * Math.cos(-e), ey = cy + r * Math.sin(-e);
      s += `<path d="M${cx} ${cy} L${cx + r} ${cy} A${r} ${r} 0 ${a > 180 ? 1 : 0} 0 ${ex.toFixed(1)} ${ey.toFixed(1)} Z" fill="${FILL}" stroke="${INK}" stroke-width="2.4"/>`;
      if (part === 'sector' && o.showAngle !== false) s += angleArc([cx, cy], [cx + r, cy], [ex, ey], 30, a + '°'); }
    s += `<circle cx="${cx}" cy="${cy}" r="3.5" fill="${INK}"/>`;
    if (o.d) s += L(cx - r, cy, cx + r, cy, { c: RED, w: 2 }) + T(cx, cy + 18, o.d, { bold: true, fill: RED });
    else if (o.r) s += L(cx, cy, cx + r, cy, { c: RED, w: 2 }) + T(cx + r / 2, cy + 18, o.r, { bold: true, fill: RED });
    if (o.label) s += T(cx, 306, o.label, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // coordinate grid; o.x=[min,max], o.y=[min,max]; o.lines=[{m,c,label}|{x:k}|{y:k}]; o.points=[{x,y,l}]; o.polys=[{pts,l,c}]; o.segs=[[x1,y1,x2,y2]]
  F.coord = (o) => {
    const X0 = o.x || [-5, 5], Y0 = o.y || [-5, 5], X = [Math.min(X0[0], 0), Math.max(X0[1], 0)], Y = [Math.min(Y0[0], 0), Math.max(Y0[1], 0)], b = [50, 20, 450, 300];
    const form = (o.polys || []).length, even = form && Math.ceil(Math.max(X[1] - X[0], Y[1] - Y[0]) / 16);
    if (form) { const k = 400 / (X[1] - X[0]) / (280 / (Y[1] - Y[0])), w = 200 / Math.max(1, k), h = 140 * Math.min(1, k); b.splice(0, 4, 250 - w, 160 - h, 250 + w, 160 + h); }   // a shape on the grid keeps its form: one across is as long as one up, so a square is square and a quarter turn looks like one; the lines of the grid make squares too (FIG-SQUARE-01)
    const sx = v => b[0] + (v - X[0]) / (X[1] - X[0]) * (b[2] - b[0]), sy = v => b[3] - (v - Y[0]) / (Y[1] - Y[0]) * (b[3] - b[1]);
    const stepX = o.sx || even || Math.max(1, Math.ceil((X[1] - X[0]) / 16)), stepY = o.sy || even || Math.max(1, Math.ceil((Y[1] - Y[0]) / 12));
    const long = t => String(t || '').length > 3;   // "time (h)": under the numbers of the axis, not past the edge of the picture
    let s = ''; const shut = new Set(), taken = [], free = b0 => !taken.some(q => b0[0] < q[2] && q[0] < b0[2] && b0[1] < q[3] && q[1] < b0[3]), take = b0 => { taken.push(b0); return ''; };   // boxes of the words already drawn: [left, top, right, bottom]
    for (let v = Math.ceil(X[0] / stepX) * stepX; v <= X[1]; v += stepX) if (v !== 0 || Y[0] >= 0) { const h = String(v).length * 3.4, yy = Math.min(b[3], Math.max(b[1], sy(Y[0] > 0 ? Y[0] : 0))) + 13; take([sx(v) - h, yy - 6, sx(v) + h, yy + 6]); }
    for (let v = Math.ceil(Y[0] / stepY) * stepY; v <= Y[1]; v += stepY) if (v !== 0 || X[0] >= 0) { const xx = Math.min(b[2], Math.max(b[0], sx(X[0] > 0 ? X[0] : 0))) - 10, l = xx - String(v).length * 6.8; if (free([l, sy(v) - 4, xx, sy(v) + 4])) take([l, sy(v) - 6, xx, sy(v) + 6]); else shut.add(v); }   // small squares: the first number below the corner would lie on the one to its left
    (o.points || []).forEach(p => take([sx(p.x) - 5, sy(p.y) - 5, sx(p.x) + 5, sy(p.y) + 5]));
    for (let v = Math.ceil(X[0] / stepX) * stepX; v <= X[1]; v += stepX) s += L(sx(v), b[1], sx(v), b[3], { w: 0.7, c: '#D6E0EE' }) + (v !== 0 || Y[0] >= 0 ? T(sx(v), Math.min(b[3], Math.max(b[1], sy(Y[0] > 0 ? Y[0] : 0))) + 13, v, { size: 11, fill: GREY }) : '');
    for (let v = Math.ceil(Y[0] / stepY) * stepY; v <= Y[1]; v += stepY) s += L(b[0], sy(v), b[2], sy(v), { w: 0.7, c: '#D6E0EE' }) + ((v !== 0 || X[0] >= 0) && !shut.has(v) ? T(Math.min(b[2], Math.max(b[0], sx(X[0] > 0 ? X[0] : 0))) - 10, sy(v), v, { size: 11, fill: GREY, anchor: 'end' }) : '');
    const ax = Math.min(Math.max(0, X[0]), X[1]), ay = Math.min(Math.max(0, Y[0]), Y[1]);
    s += L(b[0], sy(ay), b[2], sy(ay), { w: 1.8 }) + L(sx(ax), b[1], sx(ax), b[3], { w: 1.8 }) + (long(o.xl) ? T(b[2], 332, o.xl, { italic: true, anchor: 'end' }) : T(b[2] + 10, sy(ay), o.xl || 'x', { italic: true, anchor: 'start' })) + (long(o.yl) ? T(sx(ax) - 6, b[1] - 10, o.yl, { italic: true, anchor: 'start' }) : T(sx(ax), b[1] - 10, o.yl || 'y', { italic: true }));
    const cols = [BLUE, RED, '#1E8E4E', '#7A4BD1'], polyAt = [];
    (o.polys || []).forEach((p, i) => { const c = p.c || cols[i % 4]; s += `<polygon points="${p.pts.map(q => sx(q[0]).toFixed(1) + ',' + sy(q[1]).toFixed(1)).join(' ')}" fill="${c}" fill-opacity=".18" stroke="${c}" stroke-width="2.2"/>`; if (p.l) { const q = p.pts[0], w = String(p.l).length * 5, mid = [0, 1].map(k => p.pts.reduce((a, e) => a + e[k], 0) / p.pts.length);
        const spot = c => !polyAt.some(e => Math.abs(e[0] - c[0]) < 2 * w && Math.abs(e[1] - c[1]) < 15) && free([c[0] - w, c[1] - 7, c[0] + w, c[1] + 7]), M = [sx(mid[0]), sy(mid[1])], at = [[sx(q[0]) - 10, sy(q[1]) - 10], M, [sx(q[0]) - 24, sy(q[1]) - 4], [M[0] - 12, M[1]], [M[0] + 12, M[1]], [M[0], M[1] + 12], [sx(q[0]) - 10, sy(q[1]) + 10], [sx(q[0]) + 10, sy(q[1]) + 12]].find(spot) || M;   // beside its first corner; when a number or another letter stands there, inside the shape or next to it
        polyAt.push(at); take([at[0] - w, at[1] - 8, at[0] + w, at[1] + 8]); s += T(at[0], at[1], p.l, { bold: true, fill: c }); } });
    const used = [];
    (o.lines || []).forEach((ln, i) => { const c = ln.col || cols[i % 4]; let a, z;
      if (ln.x != null) { a = [ln.x, Y[0]]; z = [ln.x, Y[1]]; } else if (ln.y != null) { a = [X[0], ln.y]; z = [X[1], ln.y]; }
      else { const f = x => ln.m * x + ln.c; const xs = [X[0], X[1]]; a = [xs[0], f(xs[0])]; z = [xs[1], f(xs[1])];
        const clip = (p, q) => { if (p[1] > Y[1]) return [(Y[1] - ln.c) / ln.m, Y[1]]; if (p[1] < Y[0]) return [(Y[0] - ln.c) / ln.m, Y[0]]; return p; }; a = clip(a, z); z = clip(z, a); }
      s += L(sx(a[0]), sy(a[1]), sx(z[0]), sy(z[1]), { c, w: 2.6, dash: ln.dash ? '7 5' : '' }); if (ln.label) { let lx = Math.max(b[0] + 70, sx(z[0]) - 8), ly = sy(z[1]) + (z[1] >= Y[1] - 0.01 ? 14 : -12); ly = Math.min(b[3] - 8, Math.max(b[1] + 8, ly)); while (used.some(u => Math.abs(u[1] - ly) < 17 && Math.abs(u[0] - lx) < 120)) ly += 18;
        const lw = ln.label.length * 7.6, lb = d => [lx - lw + d, ly - 8, lx + d, ly + 8], side = ln.x != null && !free(lb(0)) ? lw + 16 : 0; lx += side; if (!side) { const y0 = ly; ly = [0, -9, 9, -18, 18, -27, 27].map(d => y0 + d).find(v => (ly = v) > b[1] && v < b[3] && free(lb(0))) || y0; }   // a name of the y-axis goes to its other side, away from the numbers
        used.push([lx, ly]); take(lb(0)); s += `<rect x="${(lx - ln.label.length * 7.6 - 3).toFixed(1)}" y="${(ly - 10).toFixed(1)}" width="${(ln.label.length * 7.6 + 6).toFixed(1)}" height="20" rx="4" fill="#fff" fill-opacity=".85"/>` + T(lx, ly, ln.label, { bold: true, fill: c, anchor: 'end', size: 14 }); } });
    (o.segs || []).forEach(g => { s += L(sx(g[0]), sy(g[1]), sx(g[2]), sy(g[3]), { c: INK, w: 2.4 }); });
    // the name of a point: above right; when words stand there, above left, below right or below left
    (o.points || []).forEach(p => { s += `<circle cx="${sx(p.x)}" cy="${sy(p.y)}" r="4.5" fill="${p.c || RED}"/>`; if (!p.l) return; const w = String(p.l).length * 8 + 6, X1 = sx(p.x), Y1 = sy(p.y);
      const [dx, dy] = [[7, -22], [-7 - w, -22], [7, 4], [-7 - w, 4]].find(([a, c]) => X1 + a > 2 && X1 + a + w < 478 && free([X1 + a, Y1 + c + 2, X1 + a + w - 6, Y1 + c + 18])) || [7, -22];
      take([X1 + dx, Y1 + dy, X1 + dx + w, Y1 + dy + 20]); s += `<rect x="${(X1 + dx).toFixed(1)}" y="${(Y1 + dy).toFixed(1)}" width="${w.toFixed(1)}" height="20" rx="4" fill="#fff" fill-opacity=".85"/>` + T(X1 + dx + (dx < 0 ? w - 3 : 3), Y1 + dy + 10, p.l, { bold: true, anchor: dx < 0 ? 'end' : 'start', size: 14 }); });
    return { svg: long(o.xl) ? W(s).replace('viewBox="0 0 480 320"', 'viewBox="0 0 480 344"') : W(s), a: {} };
  };
  // number line with an inequality: o.min,o.max; o.from {v, closed}, o.to {v, closed} (omit for an arrow to infinity)
  F.numline = (o) => {
    const mn = o.min != null ? o.min : -5, mx = o.max != null ? o.max : 5, x0 = 50, x1 = 430, y = 170, sx = v => x0 + (v - mn) / (mx - mn) * (x1 - x0), id = 'nl' + (++uid);
    // o.bare: only the ticks given in o.ticks are numbered; o.step: number every step (long lines); o.hops: [{ from, by, n, label }] jumps drawn as arcs from a start dot – no dot where they end,
    // so the picture shows the move but the learner still works out where it lands
    const st = o.step || 1, minorT = (mx - mn) / st <= 40, num = v => (v < 0 ? '−' + (-v) : String(v)), kf = o.words || 1, half = t => (String(t).length * 7 * kf + 2) / 2;
    // words never run into each other: a long line numbers every 2nd, 5th, 10th … step, and a label that would touch a neighbour goes one row lower (the marked value last).
    // ticks that rename a whole number (1 → 100) replace the numbers of the line. o.words: how much larger F.row draws them
    const bare = o.bare || (o.ticks || []).some(([v, lb]) => lb !== '' && Number.isInteger(v) && v >= mn && v <= mx && ![num(v), String(v)].includes(String(lb)));
    const wide = 2 * Math.max(half(num(mn)), half(num(mx))), ev = st * ([1, 2, 5, 10, 20, 50].find(k => k * st / (mx - mn) * (x1 - x0) >= wide) || 100), rows = [];
    const put = (x, t) => { const h = half(t); let k = 0; while ((rows[k] = rows[k] || []).some(([a, b]) => x - h < b && x + h > a)) k++; rows[k].push([x - h, x + h]);
      return (k ? L(x, y + 8, x, y + 24 + k * 20 * kf - 10 * kf, { w: 1, c: GREY }) : '') + T(x, y + 24 + k * 20 * kf, t, { size: 13 }); };
    let s = arrow(id) + L(x0 - 20, y, x1 + 20, y, { w: 2 }); for (let v = mn; v <= mx; v++) { const lab = !bare && v % ev === 0; if (lab || !bare && v % st === 0 || minorT && (mx - mn) <= 60) s += L(sx(v), y - (lab ? 7 : 4), sx(v), y + (lab ? 7 : 4), { w: lab ? 1.5 : 1 }) + (lab ? put(sx(v), num(v)) : ''); }
    const hopAt = [];
    (o.hops || []).forEach((h, k) => { let p0 = h.from; const n = h.n || 1, hid = id + 'h' + k, x00 = sx(p0), x11 = sx(p0 + h.by * n); s += `<defs><marker id="${hid}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="3.6" markerHeight="3.6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="${BLUE}"/></marker></defs>` + `<circle cx="${sx(p0)}" cy="${y}" r="6" fill="${BLUE}"/>`;
      for (let i = 0; i < n; i++) { const p1 = p0 + h.by, xa = sx(p0), xb = sx(p1), hgt = Math.min(70, 18 + Math.abs(xb - xa) * 0.35);
        s += `<path d="M${xa.toFixed(1)} ${y - 8} Q${((xa + xb) / 2).toFixed(1)} ${(y - 8 - hgt * 2).toFixed(1)} ${xb.toFixed(1)} ${y - 8}" fill="none" stroke="${BLUE}" stroke-width="2.6" marker-end="url(#${hid})"/>`;
        if (h.label && n === 1) { const xm = (xa + xb) / 2; let ym = y - 16 - hgt; while (hopAt.some(q => Math.abs(q[0] - xm) < 9 * h.label.length && Math.abs(q[1] - ym) < 16)) ym -= 17; hopAt.push([xm, ym]); s += T(xm, ym, h.label, { size: 15, bold: true, fill: BLUE }); } p0 = p1; }
      if (h.label && n > 1) s += T((x00 + x11) / 2, y - 92, h.label, { size: 15, bold: true, fill: BLUE }); });
    // o.minor: equal divisions between whole numbers (10 = tenths); o.ticks: [[value, label]] extra labelled ticks; o.mark: value to point at
    const mi = o.minor || (mx - mn <= 2 && !o.ticks ? 10 : 0);
    if (mi > 1) for (let v = mn; v < mx; v++) for (let k = 1; k < mi; k++) s += L(sx(v + k / mi), y - 4, sx(v + k / mi), y + 4, { w: 1 });
    const mk = new Set(o.marks || []), given = (o.ticks || []).filter(([v, lb]) => bare || !(v % ev === 0 && [num(v), String(v)].includes(String(lb))));
    given.filter(([v]) => !mk.has(v)).concat(given.filter(([v]) => mk.has(v))).forEach(([v, lb]) => { s += L(sx(v), y - 7, sx(v), y + 7, { w: 1.5 }) + (lb === '' ? '' : put(sx(v), lb)); });
    (o.hops || []).forEach(h => { if (!bare && h.from % ev && h.from % st === 0 && h.from >= mn && h.from <= mx) s += put(sx(h.from), num(h.from)); });
    (o.marks || []).forEach(v => { s += `<circle cx="${sx(v)}" cy="${y}" r="7" fill="${BLUE}"/>`; });
    // o.thing 'pencil' | 'crayon' | 'leaf' | 'ribbon': what is measured, drawn above the line from its start to o.mark (the question spoke of a pencil that nobody saw: THING-DRAWN-01)
    if (o.thing) { const b = sx(o.mark), t = y - 48, m = y - 34, q = y - 20, mid = (x0 + b) / 2, P = (d, f) => `<path d="${d}" fill="${f}" stroke="#222" stroke-width="2.5" stroke-linejoin="round"/>`;
      s += { pencil: P(`M${x0 + 12} ${t}H${b - 24}V${q}H${x0 + 12}z`, '#FFC83D') + P(`M${x0} ${t}h12v28h-12z`, '#F48FB1') + P(`M${b - 24} ${t}L${b} ${m}L${b - 24} ${q}z`, '#F3D9B1') + P(`M${b - 9} ${m - 5}L${b} ${m}L${b - 9} ${m + 5}z`, '#222'),
        crayon: P(`M${x0} ${t}H${b - 16}V${q}H${x0}z`, '#E5484D') + P(`M${x0 + 9} ${t}h9v28h-9z`, '#fff') + P(`M${b - 16} ${t + 5}L${b} ${m}L${b - 16} ${q - 5}z`, '#E5484D'),
        leaf: P(`M${x0} ${m}Q${mid} ${t - 14} ${b} ${m}Q${mid} ${q + 14} ${x0} ${m}z`, '#5CBB63') + P(`M${x0} ${m}H${b}`, 'none'),
        ribbon: P(`M${x0} ${t}H${b}L${b - 12} ${m}L${b} ${q}H${x0}z`, '#F06AB0') }[o.thing]; }
    if (o.mark != null) { const xm = sx(o.mark), idm = id + 'm'; s += arrow(idm, BLUE) + L(xm, y - 70, xm, y - 10, { c: BLUE, w: 3, m: idm }); }
    const a = o.from, b = o.to, yy = y - 34;
    if (a || b) { const xa = a ? sx(a.v) : x0 - 20, xb = b ? sx(b.v) : x1 + 20; s += L(xa, yy, xb, yy, { c: BLUE, w: 4 }) + (!a ? `<path d="M${x0 - 14} ${yy - 6} l-10 6 l10 6" fill="${BLUE}"/>` : '') + (!b ? `<path d="M${x1 + 14} ${yy - 6} l10 6 l-10 6" fill="${BLUE}"/>` : '');
      [a, b].forEach(p => { if (!p) return; s += `<circle cx="${sx(p.v)}" cy="${yy}" r="7" fill="${p.closed ? BLUE : '#fff'}" stroke="${BLUE}" stroke-width="3"/>`; }); }
    return { svg: W(s), a: {} };
  };
  // 3D solids: o.solid 'cuboid' | 'triprism' | 'cylinder' | 'pyramid' | 'cone'; o.labels {a,b,c,h,r,l}
  F.solid = (o) => {
    const k = o.solid || 'cuboid', lb = Object.assign({}, o, o.labels || {}); let s = '';
    const face = (pts, f) => `<polygon points="${pts.map(p => p.join(',')).join(' ')}" fill="${f}" stroke="${INK}" stroke-width="2.2" stroke-linejoin="round"/>`;
    const hid = (a, b) => L(a[0], a[1], b[0], b[1], { w: 1.5, dash: '5 4', c: GREY });
    const lab = (x, y, t, o2 = {}) => t ? T(x, y, t, Object.assign({ bold: true, size: 15 }, o2)) : '';
    if (k === 'cuboid') { const [l, r, t, dx, dy] = lb.a && lb.a === lb.b && lb.b === lb.c ? [140, 280, 120, 60, 50] : [110, 310, 140, 70, 60];   // three equal edges: a cube
      s += hid([l, 260], [l + dx, 260 - dy]) + hid([l + dx, 260 - dy], [r + dx, 260 - dy]) + hid([l + dx, 260 - dy], [l + dx, t - dy]) + face([[l, 260], [r, 260], [r, t], [l, t]], '#DCE8FB') + face([[l, t], [l + dx, t - dy], [r + dx, t - dy], [r, t]], '#EEF4FF') + face([[r, 260], [r + dx, 260 - dy], [r + dx, t - dy], [r, t]], '#C7D9F5');
      s += lab((l + r) / 2, 282, lb.a) + lab(r + 42, 244, lb.b, { anchor: 'start' }) + lab(l - 12, (260 + t) / 2, lb.c, { anchor: 'end' }); }
    else if (k === 'triprism') {
      const h = lb.h || lb.b, len = lb.l || lb.c;
      if (o.right) { // right angle at the bottom-left corner of the front face
        s += hid([90, 260], [190, 180]) + hid([190, 180], [370, 180]) + hid([190, 180], [190, 60]) + face([[90, 260], [270, 260], [90, 140]], '#DCE8FB') + face([[270, 260], [370, 180], [190, 60], [90, 140]], '#C7D9F5');
        s += `<path d="M90 246 h14 v14" fill="none" stroke="${INK}" stroke-width="1.5"/>` + lab(180, 282, lb.a) + lab(78, 200, h, { anchor: 'end' }) + lab(335, 236, len, { anchor: 'start' });
      } else {
        s += hid([90, 260], [190, 180]) + hid([190, 180], [370, 180]) + face([[90, 260], [270, 260], [180, 120]], '#DCE8FB') + face([[270, 260], [370, 180], [280, 40], [180, 120]], '#C7D9F5');
        if (h) s += L(180, 120, 180, 260, { dash: '4 3', w: 1.5, c: RED }) + `<path d="M180 246 h12 v14" fill="none" stroke="${RED}" stroke-width="1.3"/>` + lab(172, 205, h, { fill: RED, anchor: 'end' });
        s += lab(180, 282, lb.a) + lab(335, 236, len, { anchor: 'start' });
      } }
    else if (k === 'cylinder') { s += `<path d="M150 80 v170 a90 28 0 0 0 180 0 v-170" fill="#DCE8FB" stroke="${INK}" stroke-width="2.2"/><ellipse cx="240" cy="80" rx="90" ry="28" fill="#EEF4FF" stroke="${INK}" stroke-width="2.2"/><path d="M150 250 a90 28 0 0 1 180 0" fill="none" stroke="${GREY}" stroke-width="1.5" stroke-dasharray="5 4"/><circle cx="240" cy="80" r="3" fill="${INK}"/>`;
      if (lb.d) s += L(150, 80, 330, 80, { c: RED }) + lab(240, 66, lb.d, { fill: RED });
      else if (lb.r) s += L(240, 80, 330, 80, { c: RED }) + lab(285, 66, lb.r, { fill: RED });
      if (lb.h) s += L(356, 80, 356, 250, { w: 1.2 }) + L(350, 80, 362, 80, { w: 1.2 }) + L(350, 250, 362, 250, { w: 1.2 }) + lab(368, 165, lb.h, { anchor: 'start' }); }
    else if (k === 'pyramid') { s += hid([110, 260], [190, 205]) + hid([190, 205], [360, 205]) + hid([190, 205], [235, 45]) + face([[110, 260], [280, 260], [235, 45]], '#DCE8FB') + face([[280, 260], [360, 205], [235, 45]], '#C7D9F5');
      if (lb.h) s += L(235, 45, 235, 232, { dash: '4 3', w: 1.5, c: RED }) + lab(243, 175, lb.h, { fill: RED, anchor: 'start' });
      if (lb.l) s += L(235, 45, 195, 260, { dash: '4 3', w: 1.5, c: RED }) + `<path d="M195 246 l13 2 l-2 12" fill="none" stroke="${RED}" stroke-width="1.3"/>` + lab(219, 196, lb.l, { fill: RED, anchor: 'start', size: 14 });
      s += lab(195, 282, lb.a) + lab(330, 246, lb.b, { anchor: 'start' }); }
    else if (k === 'cone') { s += `<path d="M150 240 L240 50 L330 240" fill="#DCE8FB" stroke="${INK}" stroke-width="2.2"/><ellipse cx="240" cy="240" rx="90" ry="26" fill="#EEF4FF" stroke="${INK}" stroke-width="2.2"/>` + (lb.h ? L(240, 50, 240, 240, { dash: '4 3', w: 1.5, c: RED }) + lab(250, 150, lb.h, { fill: RED, anchor: 'start' }) : '') + (lb.r ? L(240, 240, 330, 240, { c: RED }) + lab(285, 256, lb.r, { fill: RED }) : ''); }
    if (o.note) s += T(240, 306, o.note, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
  // bearings: o.from {l}, o.to {l}, o.bearing (deg), o.dist label
  F.bearing = (o) => {
    const b = (o.bearing || 60) * Math.PI / 180, A = [240, 168], R = 112, B = [A[0] + R * Math.sin(b), A[1] - R * Math.cos(b)], id = 'br' + (++uid);
    let s = arrow(id) + L(A[0], A[1] + 30, A[0], A[1] - 138, { w: 1.6, m: id }) + T(A[0], A[1] - 150, 'N', { bold: true });
    s += L(A[0], A[1], B[0], B[1], { w: 2.6, c: BLUE }) + `<circle cx="${A[0]}" cy="${A[1]}" r="5" fill="${INK}"/><circle cx="${B[0]}" cy="${B[1]}" r="5" fill="${INK}"/>` + T(A[0] - 14, A[1] + 14, o.from || 'A', { bold: true }) + T(B[0] + 18 * Math.sin(b), B[1] - 18 * Math.cos(b), o.to || 'B', { bold: true });
    if (o.showAngle !== false) { const r = 40, e = [A[0] + r * Math.sin(b), A[1] - r * Math.cos(b)]; s += `<path d="M${A[0]} ${A[1] - r} A${r} ${r} 0 ${b > Math.PI ? 1 : 0} 1 ${e[0].toFixed(1)} ${e[1].toFixed(1)}" fill="none" stroke="${RED}" stroke-width="2"/>` + T(A[0] + 56 * Math.sin(b / 2) + (b < 0.7 ? 16 : 0), A[1] - 56 * Math.cos(b / 2), o.angleLabel || (o.bearing + '°'), { bold: true, fill: RED, anchor: b < 0.7 ? 'start' : 'middle' }); }
    if (o.dist) s += T((A[0] + B[0]) / 2 + 18, (A[1] + B[1]) / 2 + 10, o.dist, { size: 14, anchor: 'start' });
    return { svg: W(s), a: {} };
  };
  // spinner with equal sectors: o.labels ['1','2','3',…], o.colours
  F.spinner = (o) => {
    const lb = o.labels || ['A', 'B', 'C', 'D'], n = lb.length, cx = 240, cy = 160, r = 120, cols = o.colours || ['#DCE8FB', '#FFF1CF', '#DFF3E6', '#F6DDE0', '#EADFF8', '#E3EEF3', '#FCE6D3', '#E8E8E8'];
    let s = ''; lb.forEach((t, i) => { const a1 = (i / n) * 2 * Math.PI - Math.PI / 2, a2 = ((i + 1) / n) * 2 * Math.PI - Math.PI / 2, m = (a1 + a2) / 2;
      s += `<path d="M${cx} ${cy} L${(cx + r * Math.cos(a1)).toFixed(1)} ${(cy + r * Math.sin(a1)).toFixed(1)} A${r} ${r} 0 ${n === 1 ? 1 : 0} 1 ${(cx + r * Math.cos(a2)).toFixed(1)} ${(cy + r * Math.sin(a2)).toFixed(1)} Z" fill="${cols[i % cols.length]}" stroke="${INK}" stroke-width="2"/>` + T(cx + r * 0.65 * Math.cos(m), cy + r * 0.65 * Math.sin(m), t, { bold: true, size: 18 }); });
    s += `<path d="M${cx} ${cy} L${cx + 9} ${cy - 46} L${cx - 3} ${cy - 43} z" fill="${INK}"/><circle cx="${cx}" cy="${cy}" r="8" fill="${GOLD}" stroke="${INK}" stroke-width="2"/>`;
    return { svg: W(s), a: {} };
  };
  // probability tree with two stages: o.a [[label, p], …] first branches; o.b [[label, p], …] second branches (same after each)
  F.tree = (o) => {
    const A = o.a || [['H', '1/2'], ['T', '1/2']], Bb = o.b || A, wide = l => Math.max(...l.map(z => String(z[0]).length)) * 8.5; let s = ''; const x0 = 40, x1 = 190, x3 = x1 + Math.max(30, wide(A) + 12), x2 = Math.max(360, x3 + 90);   // the second branches begin behind the longest name
    A.forEach((a, i) => { const ya = 160 + (i - (A.length - 1) / 2) * (280 / A.length), down = ya > 161; s += L(x0, 160, x1, ya, { w: 2 }) + T((x0 + x1) / 2 - 6, (160 + ya) / 2 + (down ? 14 : -10), a[1], { size: 13, fill: BLUE, bold: true }) + T((x1 + x3) / 2, ya, a[0], { bold: true });   // a number stands on the outer side of its branch
      Bb.forEach((b, j) => { const yb = ya + (j - (Bb.length - 1) / 2) * (280 / A.length / Bb.length) * 0.95; s += L(x3, ya, x2, yb, { w: 1.6 }) + T((x3 + x2) / 2, (ya + yb) / 2 + (yb > ya + 1 ? 13 : -9), b[1], { size: 12, fill: BLUE, bold: true }) + T(x2 + 6, yb, b[0], { bold: true, anchor: 'start' }) + (o.outcomes ? T(x2 + 14 + wide(Bb), yb, a[0] + b[0], { size: 12, fill: GREY, anchor: 'start' }) : ''); }); });
    return { svg: W(s), a: {} };
  };
  // stem-and-leaf (back-to-back if o.left given): o.stems [..], o.right [[leaves]], o.left [[leaves]], o.key text
  F.stemleaf = (o) => {
    const st = o.stems || [1, 2, 3], R = o.right || [], Lf = o.left, rowH = Math.min(36, 230 / st.length), x = Lf ? 240 : 150; let s = '';
    st.forEach((v, i) => { const y = 50 + i * rowH; s += T(x, y, v, { bold: true }) + (R[i] ? T(x + 30, y, R[i].join('  '), { anchor: 'start' }) : '') + (Lf && Lf[i] ? T(x - 30, y, Lf[i].slice().reverse().join('  '), { anchor: 'end' }) : ''); });
    s += L(x + 18, 30, x + 18, 50 + st.length * rowH - 16, { w: 2 }) + (Lf ? L(x - 18, 30, x - 18, 50 + st.length * rowH - 16, { w: 2 }) : '');
    if (o.titles) s += T(Lf ? x - 100 : x - 40, 16, o.titles[0] || '', { bold: true, size: 13 }) + T(x + 100, 16, o.titles[1] || '', { bold: true, size: 13 });
    if (o.key) s += T(240, 306, o.key, { size: 13, fill: GREY });
    return { svg: W(s), a: {} };
  };
})();
