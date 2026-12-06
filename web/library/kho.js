/* CamDay Visual Library – the store of variants (Kho hình).
   A family is one CamDay drawing whose parameters change what the learner must see, work out or do: a measuring cylinder at
   a given capacity, scale and level; a town map with its landmarks and a destination; a circuit with its parts.
   Each family lists every meaningful parameter set (space), draws one from its parameters (draw), says what it is for
   (purpose), and – when it can be used in an interactive task – what the learner may do and how the answer is checked
   (interact: Perseus-style: objects, allowed actions, scoring data). A variant's id is family@v:key.
   tools/library_render.py renders every variant once in Chromium, hashes the pixels, drops exact duplicates and writes
   library/kho/<family>.json; only rendered, non-duplicate variants are counted. */
(function () {
  const FAM = {}, PARTS = {};
  const INK = '#222', FONT = "Lexend, Arial, sans-serif";
  const K = (c = INK, w = 2) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const T = (x, y, s, o = {}) => `<text x="${x}" y="${y}" font-family="${FONT}" font-size="${o.size || 11}" font-weight="${o.w || 600}" text-anchor="${o.a || 'middle'}" fill="${o.fill || INK}"${o.layer ? ` data-layer="${o.layer}"` : ''}>${String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;')}</text>`;
  const num = v => { const r = Math.round(v * 1000) / 1000; return (r < 0 ? '−' : '') + String(Math.abs(r)); };
  // the parts a family is drawn from (hình gốc): counted and shown on their own
  const part = (id, def) => { PARTS[id] = def; };
  function family(def) { FAM[def.id] = def; def.v = def.v || 1; return def; }
  const list = id => { const f = FAM[id]; if (!f._all) f._all = [...f.space()]; return f._all; };
  const vid = (f, p) => `${f.id}@${f.v}:${f.key(p)}`;
  // one variant as a whole <svg>; mode 'student' hides the answer layer, 'teacher' shows it
  function svg(id, p, mode = 'teacher', size) {
    const f = FAM[id], W = f.w || 320, Hh = f.h || 240;
    let body = f.draw(p, { K, T, num, INK, FONT }, mode);
    if (mode === 'student') body = body.replace(/<g data-layer="answer"[\s\S]*?<\/g><!--\/answer-->/g, '');
    return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${Hh}"${size ? ` width="${size}" height="${Math.round(size * Hh / W)}"` : ''} role="img" aria-label="${(f.alt ? f.alt(p) : f.title.en).replace(/"/g, '&quot;')}"><rect width="${W}" height="${Hh}" fill="#FFFDF6"/>${body}</svg>`;
  }
  // the answer layer must be wrapped exactly like this so student mode can drop it from the page
  const ANS = inner => `<g data-layer="answer">${inner}</g><!--/answer-->`;
  window.CamKho = { family, part, FAM, PARTS, list, vid, svg, ANS, K, T, num };
})();
