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
  const SOUND = 'to two too|for four|one won|eight ate|by bye buy|see sea|sun son|hear here|right write|blue blew|red read|bee be b|see c|you u|are r|i eye|no know|their there|meet meat|flower flour|hi high|grey gray|its itis'.split('|').map(x => x.split(' '));   // the browser hears a sound and picks one spelling
  // a phone writes a date and a time its own way: "3 June", "June 3rd" for the third of June, "3:00" for three o'clock
  const MON = '(January|February|March|April|May|June|July|August|September|October|November|December)';
  const phone = t => t.replace(new RegExp(`\\b(\\d{1,2})(?:st|nd|rd|th)?(?: of)? ${MON}\\b`, 'gi'), (_, d, m) => `the ${nth(+d)} of ${m}`).replace(new RegExp(`\\b${MON} (\\d{1,2})(?:st|nd|rd|th)?\\b`, 'gi'), (_, m, d) => `the ${nth(+d)} of ${m}`).replace(/\b(\d{1,2}):00\b/g, "$1 o'clock");
  // a browser writes "10" for "ten" and "I would" for "I'd", so the sentence and what was heard are both written out the long way: "I'd" → i, would
  const plain = w => digits(GradeCore.expand(w.replace(/\blet[’']s\b/i, 'let us')).replace(/'/g, '')).split(/[^a-z]+/).filter(Boolean);
  /* The words that stand in what was heard, in the order of the sentence: [number of the word, place in what was heard, how many pieces of it]. The letters have to be the same, also when the browser writes two words as one ("sandhills") or one as two;
     a small slip is forgiven only in a word of eight letters or more, because in a short word one letter makes another word: light, right.
     soft (the tap room of Stages 1–2): a missing or extra s and one letter in a word of five or more are forgiven too.
     shortcut: words that only sound the same (whose, who's) count as different; add pairs to SOUND when learners meet one */
  function match(words, heard, typed, soft) {
    if (!typed) heard = phone(soft ? heard.replace(/\d{3,}/g, d => [...d].join(' ')) : heard);   // soft: "2468" is two, four, six, eight
    const H = heard.split(/\s+/).flatMap(plain), W = words.map(w => [plain(w).join(''), bare(w).toLowerCase().replace(/[^a-z]/g, '')]), memo = {};   // "it's": itis, or its
    const same = (w, h) => w === h || !typed && (w.length > 7 || soft) && Primary.heardOk(w, [h]) || soft && SOUND.some(p => p.includes(w) && p.includes(h));
    const best = (i, j) => {
      if (i === W.length || j >= H.length) return []; const k = i + ' ' + j; if (memo[k]) return memo[k];
      const all = [best(i + 1, j), best(i, j + 1)];
      for (const like of [(w, h) => w === h, same]) for (const n of [1, 2, 3, 4]) if (W[i].some(w => like(w, H.slice(j, j + n).join('')))) all.push([[i, j, n], ...best(i + 1, j + n)]);   // the very word before one that is only like it: "it is" for "it's", not "it" alone
      if (W[i + 1] && W[i][0] + W[i + 1][0] === H[j]) all.push([[i, j, 1], [i + 1, j, 0], ...best(i + 2, j + 1)]);
      return memo[k] = all.reduce((a, b) => (b.length > a.length ? b : a));
    };
    return { H, hits: best(0, 0) };
  }
  const clear = (...a) => match(...a).hits.map(h => h[0]);
  /* The rule of the tap rooms. ok: each word of the sentence, heard or not; fits: this was the sentence. One little word may be swallowed, but another word in its place, or one word more, makes another sentence:
     "under" for "on", "can't" for "can" (WORD-SWAP-01). When no word is missing, a word said again or an article too many changes nothing; "um" never does */
  const ARTICLE = /^(an?|the)$/, LITTLE = /^(is|it|to|in|on|at|my|and|of)$/, HUM = /^(u[mh]+|erm?|[ao]h|h?mm+)$/;
  function read(words, said) {
    const { H, hits } = match(words, said, false, true), ok = words.map((w, i) => !/[a-z\d]/i.test(w) || hits.some(h => h[0] === i)), miss = words.filter((w, i) => !ok[i]).map(w => bare(w).toLowerCase());
    const taken = H.map((_, j) => hits.some(([, at, n]) => j >= at && j < at + n)); let j = 0; const again = (_, k) => !taken.slice(j, j + k + 1).includes(true) && H.slice(j, j + k + 1).join() === H.slice(j + k + 1, j + 2 * k + 2).join();
    while (j < H.length) { const n = taken[j] || HUM.test(H[j]) || !miss.length && ARTICLE.test(H[j]) ? 1 : !miss.length && H.findIndex(again) + 1; if (!n) break; j += n; }
    const more = j < H.length; if (more && !miss.length) ok[(hits.filter(h => h[1] < j).pop() || hits[0])[0]] = false;   // the word before the one too many is to be read again
    return { ok, fits: !more && (!miss.length || miss.length === 1 && words.length > 1 && (ARTICLE.test(miss[0]) || words.length > 3 && LITTLE.test(miss[0]))) };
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
      hush(); it = items[at]; step = 1; tries = 0; open = !typing; words = it.text.split(/\s+(?=\S*[\p{L}\p{N}])/u);   // a dash between two words belongs to the first one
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
  window.CamSay = { mount, clear, read };
})();
