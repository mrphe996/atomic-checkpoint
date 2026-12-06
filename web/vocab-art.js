/* ESL word lists: where a CamDay drawing exists for a word (art1–3, art-terms*), show it instead of the word's emoji.
   The lesson files keep their emoji because the lesson videos are built from them; the app swaps when it loads the content.
   '@word' is then drawn by art1.js's observer, wherever the emoji used to be printed (word cards, games, search, word bank). */
(function () {
  if (typeof window === 'undefined' || !window.Art || !window.fetch) return;
  const key = w => String(w).toLowerCase().replace(/[^a-z]/g, '');
  function swap(o) {
    if (Array.isArray(o)) return o.forEach(swap);
    if (!o || typeof o !== 'object') return;
    if (typeof o.w === 'string' && typeof o.emoji === 'string' && o.emoji[0] !== '@') { const k = key(o.w); if (k && Art.has(k)) o.emoji = '@' + k; }
    Object.values(o).forEach(swap);
  }
  const f0 = window.fetch.bind(window);
  // shortcut: one wrapper on fetch for ESL content files (content/stage21…29*) instead of a change at every place that prints v.emoji
  window.fetch = (u, ...a) => f0(u, ...a).then(r => (!r.ok || !/content\/stage2[1-9][\w-]*\.json/.test(String(u && u.url || u))) ? r
    : r.clone().json().then(d => { swap(d); return new Response(JSON.stringify(d), { status: r.status, statusText: r.statusText, headers: r.headers }); }, () => r));
  window.CamVocabArt = { swap, key };
})();
