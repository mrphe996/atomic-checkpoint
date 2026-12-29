// Unit Test questions whose picture does not fit their key (one-off function `pack-repair`, do=scan, 29 Dec 2026): the keys stay on the server, only the ids come back.
// scan(q with its key, G) → short names of the faults: BAR (the ? of a bar picture is another number), BAR-EMPTY, BAR-MANY, PV (place value chart), LIST (4.0 for 4 refused), TELLS (the picture prints the answer)
(function (root) {
  const U = { '½': 1 / 2, '⅓': 1 / 3, '⅔': 2 / 3, '¼': 1 / 4, '¾': 3 / 4, '⅕': 1 / 5, '⅖': 2 / 5, '⅗': 3 / 5, '⅘': 4 / 5, '⅙': 1 / 6, '⅛': 1 / 8, '⅜': 3 / 8, '⅝': 5 / 8, '⅞': 7 / 8, '⅒': 1 / 10 };
  const num = (t) => {   // 12, 1.5, $4.50, 3/4, 1 1/2, 2½, 6 cm, −4; NaN when it is a word
    t = String(t ?? '').trim().replace(/−/g, '-').replace(/,/g, '').replace(/(\d)[ \u00a0](?=\d{3}(?!\d))/g, '$1'); let m;
    if (t in U) return U[t];
    if ((m = t.match(/^[$£€]?\s*(-?\d+(?:\.\d+)?)\s*(?:°C|°|%|[a-zA-Z²³µ]+\.?)?$/))) return +m[1];
    if ((m = t.match(/^(?:(\d+) )?(\d+)\/(\d+)(?:\s*[a-zA-Z]+)?$/)) && +m[3]) return +(m[1] || 0) + m[2] / m[3];
    return (m = t.match(/^(\d+)\s*([½⅓⅔¼¾⅕⅖⅗⅘⅙⅛⅜⅝⅞⅒])$/)) ? +m[1] + U[m[2]] : NaN; };
  const eq = (a, b) => Math.abs(a - b) < 1e-9, sum = (a) => a.reduce((x, y) => x + y, 0);
  const right = (q) => (['num', 'scale', 'steps'].includes(q.type) ? [q.answer, ...(q.accept || []).filter((x) => typeof x === 'number')] : q.type === 'short' ? (q.accept || []).filter((a) => a[0] !== '/') : q.type === 'mcq' ? (q.options || []).filter((o) => o.ok).map((o) => o.t) : []);
  const strs = (o, k) => typeof o === 'string' ? (/^(kind|src|icon|art|color|colour|fill|shape|dir|id)$/.test(k) || /^(#[0-9a-f]{3,8}|@.*)$/i.test(o) ? [] : [o]) : typeof o === 'number' ? [] : o && typeof o === 'object' ? Object.entries(o).flatMap(([a, v]) => strs(v, Array.isArray(o) ? k : a)) : [];
  const norm = (s) => ' ' + String(s).toLowerCase().replace(/[−–]/g, '-').replace(/(\d)[ \u00a0,](?=\d{3}(?!\d))/g, '$1').replace(/\s+/g, ' ').trim() + ' ';
  const has = (text, v) => /^-?\d+(\.\d+)?$/.test(v) ? new RegExp('(^|[^\\d.])' + v.replace('.', '\\.') + '(?!\\.?\\d)').test(text) : text.includes(v);
  root.utScan = (q, G) => {
    const F = q.fig, out = [], A = right(q).map(num).filter((x) => !Number.isNaN(x));
    const list = q.type === 'short' ? String((q.accept || [])[0]).split(', ') : [];
    if (list.length > 2 && list.every((x) => /^-?\d+(\.\d+)?$/.test(x)) && list.some((x) => x.includes('.')) && !list.every((x) => x.includes('.')) && !G.grade(q, list.map((x) => x.includes('.') ? x : x + '.0').join(', ')).ok) out.push('LIST');
    if (!F || typeof F !== 'object') return out;
    if (F.kind === 'pvchart') {
      const v = '0' + F.rows[0].join('').replace(/\.$/, ''), said = norm(q.prompt).match(/\d+(\.\d+)?/g) || [], w = ((F.move || {}).text || '').match(/\bleft\b|\bright\b|\bstay\b/), p = F.cols.indexOf('.'), a = String(q.answer).split('.');
      if (/[1-9]/.test(v) && !said.some((x) => +x === +v) && !(v.match(/[1-9]/g).every((x) => said.includes(x))) || w && (F.move.dir || 'right') !== (w[0] === 'stay' ? 'none' : w[0])
        || q.type === 'num' && p > 0 && F.rows.length > 1 && !q.prompt.includes('☐') && !(a[0].length <= p && (a[1] || '').length < F.cols.length - p)) out.push('PV'); }
    if (F.kind === 'bars') { const seen = []; let un = false;
      for (const r of F.rows) { const t = r.segs.map((x) => String(x.t ?? '')), asked = t.filter((x) => x.includes('?')).length, known = sum(t.filter((x) => !x.includes('?')).map(num)), total = String(r.total ?? '');
        if (t.length > 1 && t[t.length - 1] === '?' && t[t.length - 2] === '' && r.label === 'sequence') out.push('BAR-EMPTY'); if (total && asked > 1 && t.includes('') && !/shared into/.test(r.label)) out.push('BAR-MANY');
        const v = total.includes('?') && !asked ? known : asked && total ? (num(total) - known) / asked : NaN; if (asked || total.includes('?')) { if (Number.isNaN(v)) un = true; else seen.push(v); } }
      if (seen.length && !un && A.length && !seen.some((v) => A.some((a) => eq(v, a)))) out.push('BAR'); }
    const pic = strs(F, '').map(norm), text = norm([q.prompt, q.ctx || '', JSON.stringify(q.data || q.table || '')].join(' ')), R = right(q).map((x) => norm(x).trim()).filter((x) => x.length > 2 || /^-?\d+$/.test(x));
    const wrong = q.type === 'mcq' ? q.options.filter((o) => !o.ok).map((o) => norm(o.t).trim()) : [];
    if (R.some((r) => pic.some((s) => has(s, r)) && !has(text, r)) && !wrong.some((w) => w && pic.some((s) => has(s, w)))) out.push('TELLS ' + F.kind);
    return out; };
})(globalThis);
