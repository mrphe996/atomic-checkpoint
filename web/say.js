/* The speaking try-out of the home page: one real sentence at a time. Hear it, say it and see which words the browser heard; then a question about the sentence.
   CamSay.mount(host, items) → { stop() }; items: [{ text, audio, pic: '@name', ask, accept, hint, why }], only text is needed. (read() is for the tap rooms, web/tap.js; clear() is open for the test.)
   Camday records, sends and keeps nothing here: the browser's own speech recogniser (Primary.hear) turns the voice into text, and only after the yes that window.CamMic (web/family.js) wants.
   Whoever cannot or does not want to speak hears the sentence and types it, in the same card. */
(function () {
  const { el } = QE, art = (n, size) => (window.CamEmoji && CamEmoji.el(n, size)) || '', mark = n => AtomicIcons.ic(n, { plain: true });
  const button = (cls, text, onclick, icon) => el('button', { type: 'button', class: cls, onclick }, icon || '', text), english = { lang: 'en', 'data-notr': '1' };   // the sentences stay English on a translated page
  const bare = w => w.replace(/^[^\p{L}\p{N}]+|[^\p{L}\p{N}]+$/gu, ''), once = ws => [...new Map(ws.map(w => [bare(w).toLowerCase(), bare(w)])).values()];   // "hat." is said "hat"; The and the are one word to practise

  /* ---------- which words were heard ---------- */
  const ONES = 'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen'.split(' '), TENS = 'twenty thirty forty fifty sixty seventy eighty ninety'.split(' ');
  // 1920 is a year, nineteen twenty. shortcut: no thousands; add them when a sentence has one
  const spell = n => n < 20 ? ONES[n] : n < 100 ? TENS[Math.floor(n / 10) - 2] + (n % 10 ? ' ' + ONES[n % 10] : '') : n < 1000 ? ONES[Math.floor(n / 100)] + ' hundred' + (n % 100 ? ' and ' + spell(n % 100) : '') : spell(Math.floor(n / 100)) + ' ' + spell(n % 100);
  const NTH = { one: 'first', two: 'second', three: 'third', five: 'fifth', eight: 'eighth', nine: 'ninth', twelve: 'twelfth' }, nth = n => spell(n).replace(/[a-z]+$/, w => NTH[w] || w.replace(/y$/, 'ie') + 'th');   // 3rd is third, 21st is twenty first
  const digits = t => t.replace(/(\d+)(?:st|nd|rd|th)\b/gi, (_, d) => ` ${nth(+d)} `).replace(/\d+/g, d => ` ${spell(+d)} `);
  // Words that sound the same: the browser hears a sound and picks one spelling. The list goes through every word of the sentences and the Science words, checked against a pronouncing dictionary (British English)
  const SOUND = 'to two too|for four fore|one won|eight ate|by bye buy|see sea c|sun son|hear here|right write|blue blew|red read|read reed|be bee b|you u|are r|i eye|oh owe o|or ore oar awe|no know|their there theyare|meet meat|flower flour|hi high|its itis|air heir|ant aunt|aunts arent|band banned|bear bare|been bin|berry bury|board bored|born borne|brake break|bread bred|build billed|but butt|ceiling sealing|cell sell|cells sells|cent sent scent|claws clause|close clothes|cocoa coco|dear deer|died dyed|draw drawer|fair fare|father farther|feet feat|find fined|finish finnish|flew flu|floor flaw|fourth forth|guest guessed|gym jim|hair hare|hall haul|heard herd|heart hart|higher hire|him hymn|hole whole|hour our|hours ours|in inn|key quay|knight night|knights nights|knot not|knew new|least leased|lesson lessen|lie lye|light lite|lock loch|made maid|mail male|mind mined|missed mist|morning mourning|mum mom|nil zero|nose knows|packed pact|pair pear|pairs pears|passed past|paws pause pores|peace piece|plain plane|please pleas|pole poll|poles polls|poor pour pore paw|prey pray|queue cue|rain reign rein|raining reigning|rains reigns reins|raise rays|real reel|reeds reads|road rode rowed|rock roc|role roll|root route|roots routes|sail sale|saw sore soar|scene seen|seek sikh|side sighed|sink sync|so sew sow|socks sox|some sum|source sauce|stairs stares|steal steel|story storey|straight strait|sunny sonny|sweet suite|sweets suites|tail tale|talk torque|tea tee t|threw through thru|tide tied|toe tow|vein vain vane|wait weight|waited weighted|waits weights|war wore|waste waist|waved waived|way weigh|ways weighs|weak week|wear where ware|weather whether|whales wales|which witch|whose whois|wood would|wrap rap|your youare'.split('|').map(x => x.split(' '));
  const us = w => w.length < 5 ? w : w.replace(/our(?=s?$|ed$|ful|ite|hood|ing)/, 'or').replace(/is(?=(e[ds]?|ing|ations?)$)/, 'iz').replace(/^(trave|cance|jewe)ll/, '$1l').replace(/([bt])re(?=s?$)/, '$1er').replace(/practic/, 'practis').replace(/^oe/, 'e').replace(/^gray/, 'grey');   // colour and color, travelled and traveled
  // a phone writes a date and a time its own way: "3 June", "June 3rd" for the third of June, "3:00" for three o'clock
  const MON = '(January|February|March|April|May|June|July|August|September|October|November|December)';
  const phone = t => t.replace(/\b(g)onna\b/gi, '$1oing to').replace(/\b(w)anna\b/gi, '$1ant to').replace(/\b(g)otta\b/gi, '$1ot to').replace(/(\d) ?(km|kg|m|g)\b/g, (_, d, u) => d + { km: ' kilometres', kg: ' kilos', m: ' metres', g: ' grams' }[u]).replace(new RegExp(`\\b(\\d{1,2})(?:st|nd|rd|th)?(?: of)? ${MON}\\b`, 'gi'), (_, d, m) => `the ${nth(+d)} of ${m}`).replace(new RegExp(`\\b${MON} (\\d{1,2})(?:st|nd|rd|th)?\\b`, 'gi'), (_, m, d) => `the ${nth(+d)} of ${m}`).replace(/\b(\d{1,2}):00\b/g, "$1 o'clock").replace(/(\d) ?[-–] ?0\b/g, '$1 nil');
  // what stands for two things is tried both ways, and the one that fits the sentence better is taken: "2468" is a number or two, four, six, eight; "he's" is he is or he has, "I'd" I would or I had; 2:30 two thirty or half past two; 100 one or a hundred
  const WAYS = [t => t, t => t.replace(/\d{3,}/g, d => [...d].join(' ')), t => t.replace(/[’']s\b/g, ' has').replace(/[’']d\b/g, ' had'), t => t.replace(/[’']d\b/, ' had'), t => t.replace(/\b(\d{1,2}):30\b/g, 'half past $1').replace(/\b100\b/g, 'a hundred')];
  // a browser writes "10" for "ten" and "I would" for "I'd", so the sentence and what was heard are both written out the long way: "I'd" → i, would
  const plain = w => digits(GradeCore.expand(w.replace(/\blet[’']s\b/i, 'let us')).replace(/%/g, ' per cent').replace(/'/g, '')).split(/[^a-z]+/).filter(Boolean);
  // no browser knows these names, so any word that is heard in the place of one is right. A test finds a name of the sentences that is not here
  const NAME = /^(ali|ben|da|ellie|eva|huy|kim|lan|lat|leo|liz|lucy|mai|marco|marcus|minh|nam|nour|omar|quito|raj|sara|taupo|tom)$/;
  /* The words that stand in what was heard, in the order of the sentence: [number of the word, place in what was heard, how many pieces of it]. Right is the same word or one that sounds the same (whole, hole), also when the browser writes two words as one ("sandhills")
     or one as two; one letter more or less is another word: light, right. typed: only the same word (SAY-90-01).
     had: the numbers of the words that were right in an earlier try. Then a few words are the red ones said again, and are looked for among them */
  function fit(words, heard, typed) {
    const T = heard.split(/\s+/).filter(Boolean), P = T.map(plain), H = P.flat(), W = words.map((w, i) => [plain(w).join(''), bare(w).toLowerCase().replace(/[^a-z]/g, ''), plain(w + ' ' + (words[i + 1] || '')).join('')].map((x, k) => (k < 2 ? x : x.slice(0, x.length - plain(words[i + 1] || '').join('').length)))), memo = {};   // "it's": itis, or its; "who's been": whohas
    const name = words.map(w => !typed && NAME.test(bare(w).toLowerCase().replace(/[’']s$/, ''))), same = (w, h) => w === h || us(w) === us(h) || !typed && SOUND.some(p => p.includes(w) && p.includes(h));
    const best = (i, j) => {
      if (i === W.length || j >= H.length) return []; const k = i + ' ' + j; if (memo[k]) return memo[k];
      const all = [best(i + 1, j), best(i, j + 1)];
      for (const like of [(w, h) => w === h, same]) for (const n of [1, 2, 3, 4]) if (W[i].some(w => like(w, H.slice(j, j + n).join('')))) all.push([[i, j, n], ...best(i + 1, j + n)]);   // the very word before one that is only like it: "it is" for "it's", not "it" alone
      if (name[i]) all.push([[i, j, 1], ...best(i + 1, j + 1)]);
      if (W[i + 1] && (W[i][0] + W[i + 1][0] === H[j] || name[i] && name[i + 1])) all.push([[i, j, 1], [i + 1, j, 0], ...best(i + 2, j + 1)]);
      return memo[k] = all.reduce((a, b) => (b.length > a.length ? b : a));
    };
    return { H, hits: best(0, 0), T, P };
  }
  function match(words, heard, typed, had) {
    const ways = typed ? [heard] : [...new Set(WAYS.map(f => f(phone(heard))))], look = list => ways.map(t => fit(list, t, typed)).reduce((a, b) => (b.hits.length > a.hits.length ? b : a)), all = look(words);
    const red = [...words.keys()].filter(i => !had || !had.has(i)); if (red.length === words.length || all.H.length > red.length + 1) return all;
    const few = look(red.map(i => words[i])); return { ...few, hits: few.hits.map(([i, ...at]) => [red[i], ...at]) };
  }
  const clear = (...a) => match(...a).hits.map(h => h[0]);
  const enough = (right, all) => right * 10 >= all * 9;   // nine words in ten let the learner go on (SAY-90-01)
  const keep = (had, ok) => { if (ok.filter(Boolean).length * 2 >= ok.length) ok.forEach((x, i) => x && had.add(i)); };   // what was right stays right, when it was this sentence: half of it at least. One word that fits by chance is not kept
  /* The rule of the tap rooms and of "Say the word". ok: each word, heard now or in an earlier try (had), or not; fits: nine in ten were. Another word in the place of one, or one word more, makes another sentence:
     "under" for "on", "can't" for "can" (WORD-SWAP-01). When no word is missing, a word said again or an article too many changes nothing; "um" never does */
  const ARTICLE = /^(an?|the)$/, HUM = /^(u[mh]+|erm?|[ao]h|h?mm+)$/;
  const tooMany = (H, hits) => { const taken = H.map((_, j) => hits.some(([, at, n]) => j >= at && j < at + n)), out = []; let j = 0; const again = (_, k) => !taken.slice(j, j + k + 1).includes(true) && H.slice(j, j + k + 1).join() === H.slice(j + k + 1, j + 2 * k + 2).join();
    while (j < H.length) { const n = taken[j] || HUM.test(H[j]) || ARTICLE.test(H[j]) ? 1 : H.findIndex(again) + 1; if (!n) out.push(j); j += n || 1; } return out; };   // the places of the words too many
  const before = (hits, j) => (hits.filter(h => h[1] < j).pop() || hits[0])[0];   // the word before a word too many is to be read again
  function read(words, said, had = new Set()) {
    const { H, hits } = match(words, said, false, had), ok = words.map((w, i) => !/[a-z\d]/i.test(w) || hits.some(h => h[0] === i)), more = ok.includes(false) ? [] : tooMany(H, hits);
    if (more.length) ok[before(hits, more[0])] = false;
    const now = ok.map((x, i) => x || had.has(i)); return { ok: now, fits: enough(now.filter(Boolean).length, now.length) };
  }

  /* ---------- the parts of a word: el·e·phant, walk·ing ---------- */
  // checked against a pronouncing dictionary for all 1,886 words of the sentences that are read aloud; these are the ones the rules below do not get (tests/voice.test.mjs)
  const ODD = Object.fromEntries(`aren't weren't brace·let bril·liant busi·ness care·ful care·ful·ly choco·late en·thu·si·a·sm eve·ning ev·ery ev·ery·bo·dy ev·ery·bo·dy's ev·ery·one ev·ery·thing a·ny·thing some·thing some·times some·one some·bo·dy ex·treme·ly feb·ru·a·ry fire·figh·ter fire·works fore·ground for·tu·nate·ly un·for·tu·nate·ly grate·ful home·work hun·dred i·de·a i·de·as ko·a·las le·o life·guard light·house love·ly may·be me·tres mil·lion mu·se·um nine·teen nine·ty note·book o·pin·ion qui·et qui·et·er qui·et·est qui·et·ly rhy·thm skate·board skate·board·ing there·fore use·ful vi·et vi·et·nam re·quest sur·pris·ing·ly with·out tod·dler al·rea·dy`.split(' ').map(x => [x.replace(/·/g, ''), x.split('·').map(p => p.length)]));
  function parts(word) {
    const w = word.toLowerCase().replace(/’/g, "'"); if (ODD[w]) { let i = 0; return ODD[w].map(n => word.slice(i, i += n)); }
    // the groups of vowels first: a silent e at the end makes none, and some pairs are two sounds (pi·a·no, ear·li·er, go·ing)
    const s = w.replace(/qu/g, 'q_').replace(/^y/, '_'), G = [], LE = /[^aeiouy]l$/;
    for (const m of s.matchAll(/[aeiou]+y?|y/g)) { const a = m.index, t = m[0], b = a + t.length, before = s.slice(0, a), ing = /ing$/.test(s) && b === s.length - 2 && t.length > 1;
      const two = ing ? t.length - 1 : t.length > 1 && (/^i(er|ers|est)$/.test(s.slice(a)) || /^i[aou]/.test(t) && !/[ctsxg]$/.test(before)) ? 1 : 0; if (two) G.push([a, a + two]); G.push([a + two, b]); }
    const not = /[dst]n't$/.test(w), [a, b] = G[G.length - 1] || [], end = s.slice(a), le = LE.test(s.slice(0, a));
    if (not) G.push([w.length - 3, w.length - 3]);   // is·n't
    else if (G.length > 1 && s[a] === 'e' && b === a + 1 && (!le && /^e('s)?$/.test(end) || !le && end === 'es' && !/(s|x|z|ch|sh|c|g)$/.test(s.slice(0, a)) || end === 'ed' && !/[td]$/.test(s.slice(0, a)))) G.pop();
    if (G.length < 2) return [word];
    // then the letters between two groups: one goes on to the next part, two are shared, two that make one sound stay together
    const cuts = G.slice(1).map(([to], k) => { const from = G[k][1], c = s.slice(from, to), tail = s.slice(to), n = c.length;
      if (!n || tail === "n't") return to;
      if (/^(e|es|ed|ing)$/.test(tail) && /[^aeiouyl]l$/.test(c)) return to - 2;   // ta·ble, bot·tles, cy·cling
      if (/^(ing|est)$/.test(tail) && c[n - 1] !== c[n - 2] || c === 'ck' || c === 'x' || /w$/.test(s.slice(0, to)) && /^(er|ers|el)$/.test(tail)) return to;   // walk·ing but run·ning; tick·et, flow·er
      return to - (n > 2 && /s[ckpt]r$/.test(c) ? 3 : n > 2 && /s[kpt]$/.test(c) || /(ch|sh|th|ph|gh|wh|[tdbcfgp]r|[bcfgps]l)$/.test(c) ? 2 : 1); });
    return [0, ...cuts].map((x, i) => word.slice(x, i < cuts.length ? cuts[i] : word.length));
  }

  /* ---------- the sentence beside what was said ---------- */
  // words: each word of the sentence, ok or not, by: the word that was said in its place, parts: its parts, ok or not; said: each word that was heard, ok when it belongs to the sentence (READ-CHECK-01)
  function compare(words, heard, typed, had) {
    const { H, hits, T, P } = match(words, heard, typed, had), used = H.map((_, j) => hits.some(([, at, n]) => j >= at && j < at + n)), free = used.map(x => !x), low = w => bare(w).toLowerCase().replace(/[^a-z]/g, '');
    const like = (a, b) => { const M = Array.from({ length: a.length + 1 }, () => new Array(b.length + 1).fill(0)), keep = new Set(); for (let i = a.length - 1; i >= 0; i--) for (let j = b.length - 1; j >= 0; j--) M[i][j] = a[i] === b[j] ? M[i + 1][j + 1] + 1 : Math.max(M[i + 1][j], M[i][j + 1]);
      for (let i = 0, j = 0; i < a.length && j < b.length;) if (a[i] === b[j]) { keep.add(i); i++; j++; } else if (M[i + 1][j] >= M[i][j + 1]) i++; else j++; return keep; };   // the letters of a that stand in b, in their order
    const not = hits.length ? tooMany(H, hits).filter(j => H[j] === 'not').map(j => before(hits, j)) : [];   // "he is not" for "he is": other words too many are only shown
    const out = words.map((w, i) => ({ w, ok: hits.some(h => h[0] === i) && !not.includes(i) || !!had && had.has(i) })), gap = i => [Math.max(0, ...hits.filter(h => h[0] < i).map(h => h[1] + h[2])), Math.min(H.length, ...hits.filter(h => h[0] > i).map(h => h[1]))];
    out.forEach((x, i) => { const t = low(x.w); let keep = new Set();
      if (!x.ok) { const [from, to] = gap(i), there = H.map((_, j) => j).filter(j => j >= from && j < to && free[j]), alone = there.length === 1 && out.filter((y, k) => !y.ok && gap(k)[0] === from).length === 1;
        const [j, k] = there.map(j => [j, like(t, H[j])]).sort((a, b) => b[1].size - a[1].size)[0] || []; if (j != null && (alone || k.size * 2 >= Math.max(t.length, H[j].length))) { free[j] = false; x.by = H[j]; keep = k; } }
      let at = 0; x.parts = parts(bare(x.w)).map(p => { const L = [...low(p)].map(() => at++); return { t: p, near: x.ok ? 1 : L.filter(l => keep.has(l)).length / (L.length || 1) }; });
      const need = [2 / 3, 0.99, 2].find(n => x.ok || !x.parts.every(p => p.near > n)); x.parts.forEach(p => { p.ok = x.ok || p.near > need; }); });   // a part counts with most of its letters. When every part would, the ones with a wrong letter do not; and when there is none, it was another word all the same: "bandana" for "banana"
    let j = 0; return { words: out, said: T.map((t, i) => ({ t, ok: P[i].map(() => used[j++]).every(Boolean) })) };
  }

  /* ---------- the card ---------- */
  const canHear = () => !!(window.SpeechRecognition || window.webkitSpeechRecognition);
  const NO_EAR = 'This browser cannot listen to speech (try Chrome, Edge or Safari).';   // the words of "Say the word" (web/primary.js), so one translation serves both
  const WHY = { 'not-allowed': 'The microphone is switched off for this site.', 'service-not-allowed': 'The microphone is switched off for this site.', 'audio-capture': 'No microphone was found.', network: 'Speech checking needs the internet.' };

  function mount(host, items) {
    const root = el('section', { class: 'card sy notex', 'aria-label': 'Say the sentence' });
    let at = 0, score = [], step, tries, open, it, words, line, talk, out, ask, foot, hearB, showB, micB;   // step 1: the sentence, step 2: the question; open: the words may be seen (someone who types hears them first)
    let typing = !canHear(), on = false, turn = 0;

    const hush = () => { turn++; Primary.stop(); if (on) { on = false; drawMic(); } };
    const play = async rate => { hush(); const my = turn; if (!(it.audio && await Primary.play(it.audio, rate)) && my === turn) QE.speak(it.text); };   // no recording: the voice of the device
    const hearWord = (cls, w) => el('button', { type: 'button', class: cls, 'aria-label': `${bare(w)}: hear this word slowly`, 'data-tr': '', onclick: () => { hush(); QE.speak(bare(w)); } }, el('span', english, w));
    const heard = t => el('p', {}, 'Your browser heard: ', el('span', english, `“${t.trim()}”`));
    const main = (text, f) => foot.replaceChildren(button('btn gold', text, f));
    const next = () => { at++; if (at < items.length) { show(); (typing ? hearB : line).focus({ preventScroll: true }); root.firstChild.scrollIntoView({ block: 'nearest' }); } else end(); };
    const goOn = () => main(at < items.length - 1 ? 'Next sentence' : 'See the result', next);
    const done = () => { talk.replaceChildren(); micB = null; goOn(); foot.firstChild.focus({ preventScroll: true }); foot.scrollIntoView({ block: 'nearest' }); };   // the button that was pressed is gone: the keys go on to the next one

    function show() {
      hush(); it = items[at]; step = 1; tries = 0; open = !typing; words = sentence(it.text);
      const pic = it.pic && Art.has(it.pic.slice(1));
      line = el('p', { class: 'sy-text', tabindex: '-1', ...english }); talk = el('div', { class: 'sy-talk' }); out = el('div', { class: 'sy-out', role: 'status' }); ask = el('div', { class: 'sy-ask', hidden: true }); foot = el('div', { class: 'sy-foot' });
      hearB = button('btn', 'Hear it', () => play(1), art('volume', 24)); showB = button('btn', 'Show the words', () => { open = true; hide(); line.focus({ preventScroll: true }); });
      root.replaceChildren(el('div', { class: 'sy-top' + (pic ? ' pic' : '') }, el('b', {}, `${at + 1} of ${items.length}`), pic ? el('span', { 'aria-hidden': 'true', html: Art.svg(it.pic.slice(1), 120) }) : ''), line,
        el('div', { class: 'sy-hear' }, hearB, button('btn', 'Slowly', () => play(0.75), art('tortoise', 24)), showB), talk, out, ask, foot);
      line.append(...words.flatMap((w, i) => [i ? ' ' : '', el('span', {}, w)])); drawTalk(!at && !canHear() && NO_EAR);
    }
    const hide = () => { const h = step === 1 && !open; showB.hidden = !h; line.classList.toggle('hid', h); line.setAttribute('aria-hidden', String(h)); };

    /* the microphone or the keyboard, for the sentence and for the question */
    const drawMic = () => { if (!micB) return; micB.classList.toggle('on', on); micB.lastChild.textContent = on ? 'Listening…' : tries ? 'Say it again' : step === 2 ? 'Tap and say your answer' : 'Tap and say it'; };
    function drawTalk(note) {
      hide(); micB = null;
      if (typing) {
        const inp = el('input', { type: 'text', maxlength: 200, autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false' });
        talk.replaceChildren(note ? el('p', { role: 'alert' }, note) : '', el('form', { onsubmit: e => { e.preventDefault(); if (!inp.value.trim()) return inp.focus(); if (matchMedia('(pointer: coarse)').matches) inp.blur(); got([inp.value]); } },   // a phone: the keys go away, the words can be seen
          el('label', {}, step === 2 ? 'Type your answer' : 'Hear it, then type the sentence', inp), el('button', { class: 'btn primary' }, 'Check')),
          canHear() ? button('sy-swap', 'Use the microphone', () => { typing = false; open = true; drawTalk(); micB.focus(); }) : '');
      } else {
        micB = el('button', { type: 'button', class: 'sy-mic', onclick: listen }, el('span', { class: 'sy-dot' }, art('microphone', 50)), el('b', {}, '')); drawMic();
        talk.replaceChildren(micB, button('sy-swap', 'Type instead', () => type()));
      }
    }
    function type(note) { hush(); typing = true; if (!tries) open = false; drawTalk(note); (note && step === 1 ? hearB : talk.querySelector('input')).focus(); }
    // a visitor without an account: asked once a visit, before the browser asks. Nothing is chosen in advance, and typing costs nothing
    function agree() {
      const h = el('h3', { tabindex: '-1' }, 'Before the microphone opens'); micB = null;
      talk.replaceChildren(el('div', { class: 'sy-agree' }, h, el('p', {}, 'Your browser turns the voice into text, so Google, Apple or Microsoft may receive the sound. Camday does not record or keep it. Under 16, ask a parent first.'),
        button('btn primary', 'A parent says yes, or I am 16 or over', () => { CamMic.yes(); if (!CamMic.ok()) return type(); drawTalk(); micB.focus({ preventScroll: true }); listen(); }), button('btn', 'Type instead', () => type())));
      talk.style.pointerEvents = 'none'; setTimeout(() => { talk.style.pointerEvents = ''; }, 400);   // the question stands where the microphone was: a second quick tap is no yes (MIC-TAP-01)
      h.focus({ preventScroll: true }); talk.scrollIntoView({ block: 'nearest' });
    }
    async function listen() {
      if (on) return Primary.hearStop();   // the second tap: what was said so far counts
      if (!CamMic.ok()) { if (!Core.S.me) return agree(); AtomicApp.family.micOff(); return type(); }   // in an account the family decides, not the yes of a visitor
      hush(); const my = turn; on = true; drawMic();
      const h = await Primary.hear(12000);   // a turn ends by itself when the learner stops speaking
      if (my !== turn) return; on = false; drawMic(); if (h.err === 'cut') return;   // the tab was hidden: ready for the next try
      if (h.alts.length) got(h.alts);
      else if (!h.err || ['no-speech', 'aborted', 'timeout'].includes(h.err)) out.replaceChildren(el('p', {}, 'No words were heard. Tap the microphone and say it again, or type.'));
      else type(WHY[h.err] || 'Speech checking is not available here.');
    }
    const got = alts => { hush(); tries++; if (step === 2) answer(alts); else check(alts); drawMic(); };

    /* step 1: each word of the sentence, clear or not yet */
    function check(alts) {
      const all = alts.map(a => clear(words, a, typing)), k = all.reduce((b, x, i) => (x.length > all[b].length ? i : b), 0), ok = all[k], miss = words.filter((w, i) => !ok.includes(i));   // the reading nearest to the sentence is marked and shown
      if (tries === 1) score[at] = { ok: ok.length, all: words.length, miss };
      open = true; hide(); line.replaceChildren(...words.flatMap((w, i) => { const b = ok.includes(i) ? el('span', { class: 'ok' }, w) : hearWord('no', w); b.append(mark(ok.includes(i) ? 'check' : 'x')); return [i ? ' ' : '', b]; }));
      out.replaceChildren(el('b', { class: miss.length ? '' : 'good' }, `${ok.length} of ${words.length} words ${typing ? 'right' : 'clear'}`), typing ? '' : heard(alts[k]),
        miss.length ? el('p', {}, 'Words to practise: ', el('b', english, once(miss).join(', ')), '. ', 'Tap a red word to hear it slowly.') : '');
      const asks = it.ask && it.accept; if (!miss.length) { if (asks) question(); else done(); return; }
      if (tries > 2) { if (asks) main('Go on', question); else goOn(); } out.scrollIntoView({ block: 'nearest' });
    }

    /* step 2: the question about the sentence, two tries */
    function question() {
      hush(); step = 2; tries = 0; out = el('div', { class: 'sy-out', role: 'status' }); foot.replaceChildren(); const h = el('h3', { tabindex: '-1' }, 'Now answer the question');
      ask.replaceChildren(h, el('p', english, it.ask), talk, out); ask.hidden = false; drawTalk(); h.focus({ preventScroll: true }); ask.scrollIntoView({ block: 'nearest' });
    }
    function answer(alts) {
      const fits = a => [a, digits(a)].some(t => GradeCore.typedOk(t, it.accept, true)), good = alts.find(fits), said = typing ? '' : heard(good || alts[0]);
      if (!good && tries < 2) { out.replaceChildren(el('b', {}, 'Not yet. One more try.'), said, it.hint ? el('p', english, it.hint) : ''); out.scrollIntoView({ block: 'nearest' }); return; }
      out.replaceChildren(el('b', { class: good ? 'good' : '' }, good ? 'Right.' : 'Not quite.'), said, good ? '' : el('p', {}, 'One good answer: ', el('b', english, it.accept.find(a => a[0] !== '/'))),
        it.why ? el('div', { class: 'sy-why' }, el('h3', {}, 'Sentence structure'), el('p', english, it.why)) : '');
      done();
    }

    function end() {
      hush(); const sum = k => score.reduce((a, s) => a + s[k], 0), miss = once(score.flatMap(s => s.miss)), h = el('h3', { tabindex: '-1' }, `${items.length} sentences done`);
      root.replaceChildren(h, el('p', {}, el('b', {}, `${sum('ok')} of ${sum('all')} words ${typing ? 'right' : 'clear'} at the first try`)),
        miss.length ? el('div', { class: 'sy-out' }, el('p', {}, 'Words to practise:'), el('div', { class: 'sy-words', ...english }, ...miss.map(w => hearWord('btn', w))), el('p', {}, 'Tap a word to hear it slowly.')) : '',
        button('btn gold', 'Start again', () => { at = -1; score = []; next(); }));
      h.focus({ preventScroll: true }); h.scrollIntoView({ block: 'nearest' });
    }

    if (items.length) { host.replaceChildren(root); show(); addEventListener('hashchange', hush, { once: true }); }
    return { stop: hush };
  }
  /* ---------- a sentence read aloud: in the entry quiz and in "Listen and repeat" ---------- */
  const sentence = text => text.split(/\s+(?=\S*[\p{L}\p{N}])/u);   // its words; a dash between two words belongs to the first one
  // both lines: the words of the sentence with a tick or a cross, and the words that were heard. done: the turn is over, so what is not green is red
  const above = (c, done) => c.words.flatMap((x, i) => [i ? ' ' : '', el('span', x.ok ? { class: 'ok' } : done ? { class: 'no' } : {}, x.w, x.ok || done ? mark(x.ok ? 'check' : 'x') : '')]);
  const below = (c, done) => c.said.flatMap((x, i) => [i ? ' ' : '', done && !x.ok ? el('mark', {}, x.t) : x.t]);
  const right = c => c.words.filter(x => x.ok).length, SKIP = 'You can go on without this part.';
  // what was read, for the page of the result: rows of { text, said }
  const report = rows => el('ul', { class: 'ra-list' }, ...rows.map(r => { const c = compare(sentence(r.text), r.said); return el('li', {}, el('p', { class: 'sy-text', ...english }, ...above(c, true)), el('p', { class: 'ra-heard' }, 'You said', ': ', el('span', english, ...below(c, true)))); }));
  /* The sentence always stands at the top. While the learner reads, the words that are heard are written under it, and each word of the sentence turns green as soon as it was said. Then both lines are compared: a word that is missing, or was another word, is red, and shows which of its parts was heard.
     Three tries, the best one counts. was: the best reading so far, when the learner comes back; change(best) tells the quiz a better one: { ok, all, said } (READ-CHECK-01)
     pass(how): a lesson, where nine words in ten have to be right before the learner goes on. A word that was right stays green, so the red ones may be said alone. After three tries, or where nobody can listen, the sentence may be typed: nine words in ten, too. how: 'ok' (said) or 'typed' (SAY-90-01) */
  function reading(host, it, was, change, pass) {
    const words = sentence(it.text), line = el('p', { class: 'sy-text', ...english }), said = el('p', { class: 'ra-said' }), you = el('b', {}, 'You said'), out = el('div', { class: 'sy-out', role: 'status' }), foot = el('div', { class: 'sy-talk' }), had = new Set();
    let turn = 0, on = false, ended = false, tries = 0, best = was, over = false, mic = true;
    const look = (text, typed) => compare(words, text, typed, pass && !typed ? had : null);
    const micB = el('button', { type: 'button', class: 'sy-mic', ...(pass ? {} : { id: 'raMic' }), onclick: () => listen() }, el('span', { class: 'sy-dot' }, art('microphone', 50)), el('b', {}, ''));
    const drawMic = () => { micB.classList.toggle('on', on); micB.lastChild.textContent = on ? 'Listening… tap to finish' : pass ? (tries ? 'Say it again' : 'Tap and say it') : best ? 'Read it again' : 'Tap and read'; };
    const hush = () => { turn++; on = false; Primary.stop(); drawMic(); };
    const model = () => { hush(); return it.audio ? Primary.play(it.audio, 1, it.text) : CamTap.say(it.text); };   // Stages 1 and 2: the guide has a clip of every sentence
    const inp = el('input', { type: 'text', class: 'tin', maxlength: 200, autocomplete: 'off', autocapitalize: 'off', autocorrect: 'off', spellcheck: 'false', lang: 'en' });
    const keys = el('form', { class: 'ra-keys', onsubmit: e => { e.preventDefault(); if (!inp.value.trim()) return inp.focus(); hush(); result(inp.value, true); } }, el('label', {}, 'Or type the sentence', inp), el('button', { class: 'btn' }, 'Check'));
    function paint(text, done, typed) {
      const c = look(text, typed); line.replaceChildren(...above(c, done)); you.textContent = typed ? 'You typed' : 'You said';
      said.replaceChildren(c.said.length ? el('span', english, ...below(c, done)) : el('span', { class: 'muted' }, on ? 'Listening…' : 'Your words appear here while you read.')); return c;
    }
    const tell = (...t) => { paint('', false); out.replaceChildren(el('p', {}, ...t)); };
    const hearB = button('btn', 'Hear the sentence', model, art('volume', 24));
    const lay = (...list) => { const held = foot.contains(document.activeElement) && document.activeElement; foot.replaceChildren(...list); const to = held && (held.isConnected ? held : foot.querySelector('button')); if (to) to.focus({ preventScroll: true }); };
    const noEar = why => { mic = false; tell(why, ' ', pass ? 'Type the sentence here instead.' : SKIP); lay(...(pass ? [hearB, keys] : [])); };
    function result(text, typed) {
      const c = paint(text, true, typed), n = right(c), miss = [...new Map(c.words.filter(x => !x.ok).map(x => [bare(x.w).toLowerCase(), x])).values()], good = pass ? enough(n, words.length) : !miss.length;
      if (pass && !typed) keep(had, c.words.map(x => x.ok));
      out.replaceChildren(el('b', { class: good ? 'good' : '' }, `${n} of ${words.length} words right` + (pass ? ` · ${Math.floor(100 * n / words.length)}%` : '')), pass && !good ? el('p', {}, 'You need 90% to go on. ', typed ? 'Look at the red words and type them again.' : `Say the red words again, or ${tries > 2 ? 'type the sentence below' : 'the whole sentence'}.`) : '',
        miss.length ? el('div', { class: 'ra-miss' }, ...miss.map(x => el('button', { type: 'button', class: 'btn', 'aria-label': `${bare(x.w)}: hear this word slowly`, 'data-tr': '', onclick: () => { hush(); QE.speak(bare(x.w)); } },
          art('volume', 22), el('span', english, ...x.parts.flatMap((p, i) => [i ? '·' : '', el('span', { class: p.ok ? 'ok' : 'no' }, p.t)]))))) : '');
      lay(mic && (pass ? !good : tries < 3 && miss.length) ? micB : '', hearB, pass && !good && (!mic || tries > 2) ? keys : '');
      if (pass && good && !over) { over = true; pass(typed ? 'typed' : 'ok'); }
    }
    async function listen() {
      if (on) { ended = true; return Primary.hearStop(); }   // the second tap: what was said so far counts
      hush(); const my = turn, till = Date.now() + 25000; on = true; ended = false; let got = '', h; drawMic(); out.replaceChildren(); paint('', false);
      const all = t => (got + ' ' + t).trim();
      // A slow reader pauses, and the browser takes a pause for the end: it listens on, seven seconds at a time, until the last word was said or about as many words as stand there. A tap ends it, and so does the moment when every word is green
      const live = alts => { if (my === turn && paint(all(alts[0]), false).words.every(x => x.ok)) { ended = true; Primary.hearStop(); } };
      for (let more = true; more;) {
        h = await Primary.hear(!got ? 15000 : had.size ? 4000 : 7000, undefined, null, live); if (my !== turn) return;
        if (h.alts.length) got = h.alts.map(all).reduce((a, b) => (right(look(b)) > right(look(a)) ? b : a));   // of up to five readings the one nearest to the sentence
        const c = look(got); more = h.alts.length && !h.err && !ended && (had.size ? c.words.some(x => !x.ok) : !c.words[words.length - 1].ok) && c.said.length < words.length - 1 && Date.now() < till;
      }
      on = false; drawMic(); if (h.err === 'cut') return best ? result(best.said) : paint('', false);   // the tab was hidden: ready for the next try
      if (!got && h.err && !['no-speech', 'aborted', 'timeout'].includes(h.err)) return noEar(WHY[h.err] || 'Speech checking is not available here.');
      if (!got) { if (pass) { tries++; drawMic(); lay(micB, hearB, tries > 2 ? keys : ''); } return tell(pass ? 'No words were heard. Tap the microphone and say it again.' : 'No words were heard. Tap the microphone and read it again.'); }   // a microphone that hears nothing: after the third time the sentence may be typed
      tries++; const ok = right(look(got)); if (!best || ok >= best.ok) change(best = { ok, all: words.length, said: got }); drawMic(); result(got); out.scrollIntoView({ block: 'nearest' });
    }
    host.replaceChildren(el('div', { class: 'ra-box std' }, el('b', {}, pass ? 'Say this aloud' : 'Read this aloud'), line), el('div', { class: 'ra-box' }, you, said), out, foot);
    if (best) result(best.said); else if (canHear()) { paint('', false); lay(micB); drawMic(); } else noEar(NO_EAR);
    return { stop: hush };
  }
  window.CamSay = { mount, reading, report, canHear, clear, read, compare, enough, keep, parts, NAME };
})();
