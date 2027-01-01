/* Word pictures of ESL and of Science 3–6. ESL word lists: where a CamDay drawing exists for a word (art1–3, art-terms*), show it instead of the word's emoji.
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
  // Science 3–6: words whose emoji stands for another thing (a filter was a cup of coffee, a sieve a cobweb): word → drawing, on word cards, "say the word" cards and picture answers.
  // By hand, not by name as in ESL: the library's own "conductor", "cell", "pitch" or "plates" is the word of an English lesson.
  const SCI = { grow: 'seedling', stem: 'flowerstem', iron: 'ironnail', down: 'arrowdown', pole: 'magnet', attract: 'magnetsattract', repel: 'magnetsrepel', spine: 'backbone', transfer: 'energytransfer', fan: 'deskfan',
    crust: 'earthcrust', mantle: 'earthmantle', core: 'earthcore', layers: 'layer', sediment: 'layer', sedimentaryrock: 'layer', crack: 'groundcrack', solarsystem: 'orbit', spin: 'earthspin', switch: 'switchon', nonfloweringplant: 'fern',
    petals: 'petal', stamen: 'partstamen', carpel: 'partcarpel', stigma: 'partstigma', ovary: 'partovary', shoot: 'seedling', evaporation: 'evaporate', stomach: 'gutstomach', smallintestine: 'gutsmall', largeintestine: 'gutlarge', oesophagus: 'gutoesophagus',
    nutrients: 'nutrient', balancedforces: 'forcesbalanced', balanced: 'forcesbalanced', unbalancedforces: 'forcesunbalanced', unbalanced: 'forcesunbalanced', northpole: 'magnet', southpole: 'magnet', axis: 'earthaxis', tilted: 'earthaxis',
    pulse: 'heartrate', windpipe: 'partwindpipe', diaphragm: 'partdiaphragm', respiratorysystem: 'respiratory', seriescircuit: 'circuitseries', parallelcircuit: 'circuitparallel', circuitdiagram: 'circuit', ray: 'symarrow', rusting: 'rustynail',
    light: 'bulb', organ: 'bodyorgans', metal: 'cogwheel', translucent: 'lamp', see: 'observe', aluminium: 'can', aluminiumdrinkscans: 'can', gap: 'circuitgap',   // these had the picture of another answer of the same question
    card: 'cardboard', thecard: 'cardboard', orangejuice: 'juice', cookingoil: 'oil', onlyoil: 'oil', acoffeefilter: 'filter', asieve: 'sieve', thesieve: 'sieve', sieves: 'sieve', agardensieve: 'sieve', useasieve: 'sieve', shakingoutpebbles: 'sieve',
    carpet: 'rug', aroughcarpet: 'rug', fridgemagnet: 'fridge', thefridgemagnet: 'fridge', cracks: 'groundcrack' };
  // the library drawing has the word's own name
  'root seed seeds healthy pale wilt sieve sugar sand filter muddy funnel material tadpole foodchain fossil extinct pull forcemeter gravity orbit shadow skeleton skull ribs backbone producer consumer particles layer circuit socket corner erupt ash earthquake lava muscle infection spores pollen nectar evaporate oxygen carbondioxide magneticfield bloodvessels artery vein sperm virus disease infectious foodweb herbivore sink erosion pesticide compost clay angle prism refraction container reflect pour vinegar oil juice clingfilm'
    .split(' ').forEach(w => { SCI[w] = w; });
  function sci(o) {
    if (Array.isArray(o)) return o.forEach(sci);
    if (!o || typeof o !== 'object') return;
    const w = o.w || o.word || o.t, f = typeof o.e === 'string' ? 'e' : typeof o.emoji === 'string' ? 'emoji' : '', n = f && typeof w === 'string' && SCI[key(w)];
    if (n && Art.has(n)) o[f] = '@' + n;
    Object.values(o).forEach(sci);
  }
  const f0 = window.fetch.bind(window);
  const some = d => { (d.words || []).forEach(w => w.subj === 'science' && w.stage > 2 && sci(w)); [3, 4, 5, 6].forEach(n => sci(d[n])); };   // the words of the games and of the home page: only those of Science 3–6
  // shortcut: one wrapper on fetch for the content files (ESL content/stage21…29*, Science 3–6 content/stage3…6-*, game-words, home-try) instead of a change at every place that prints v.emoji
  const swapFor = u => /content\/stage2[1-9][\w-]*\.json/.test(u) ? swap : /content\/stage[3-6]-[\w-]*\.json/.test(u) ? sci : /content\/(?:game-words|home-try)\.json/.test(u) ? some : null;
  window.fetch = (u, ...a) => f0(u, ...a).then(r => { const f = r.ok && swapFor(String(u && u.url || u));
    return !f ? r : r.clone().json().then(d => { f(d); return new Response(JSON.stringify(d), { status: r.status, statusText: r.statusText, headers: r.headers }); }, () => r); });
  window.CamVocabArt = { swap, key, sci, SCI };
})();
