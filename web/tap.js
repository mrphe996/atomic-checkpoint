/* CamDay ESL Stage 1 practice room: listen, read and say, every answer one tap. Used by the app's Practice for Stage 1 (course 21).
   q.tap = {part: listen|read|speak|spell|gram, say, show, yes, pic, rule, ex}; listen items play the book recording (q.audio, cup:...) through Primary.play.
   Prompts are spoken in the Stage 1 guide voice (recorded clips in media/practice/s21/, one per line); pictures are Art ids only. */
(function () {
  let at = 0; const stageNow = () => at || (window.Core && Core.STAGE) || 0;   // the course of the room: the learner's, or the one the home page shows (o.stage)
  const clips = () => 'media/practice/s' + (stageNow() === 22 ? 22 : 21) + '/';   // each stage's guide has its own voice; asked for each time, because the learner can change course on the same page
  const silent = () => { const g = stageNow(); return g > 0 && g < 20; };   // shortcut: Maths and Science rooms have no recorded guide clips yet, so nothing is said by itself; record clips per prompt to upgrade
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
  const slug = t => t.toLowerCase().replace(/[‘’“”]/g, '').replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '');
  let now = null;
  const hush = () => { if (now) { const f = now.onpause; now.onpause = now.onended = null; now.pause(); now = null; if (f) f(); } if (window.Primary) Primary.stop(); };
  const say = (t, heard) => silent() ? Promise.resolve() : new Promise(res => {
    hush(); let done = false, aloud = false, began = null; const fin = () => { if (!done) { done = true; res(began); } };   // true: it was heard; false: neither the clip nor the device said it; null: cut short, or still on its way
    const lost = e => { if (e && e.name === 'NotAllowedError') return fin(); if (done || aloud) return; aloud = true; QE.speak(t).then(x => { began = x !== false; fin(); }); };   // the clip does not come: the voice of the device says it. Not allowed: the browser waits for a tap
    const a = now = Primary.voice(clips() + slug(t) + '.mp3'); a.onplaying = () => { began = true; if (heard) heard(true); }; a.onended = a.onpause = fin; a.onerror = () => lost();
    setTimeout(fin, 3000 + t.length * 200);   // a clip that never loads must not stall the turn
    a.play().catch(lost);
  });
  // silent rooms and their Unit Tests: the device reads the question when asked, then the answers that are words
  const voiceQ = q => QE.speak([String((q.tap || {}).show || q.prompt).replace(/@[a-z0-9]+/g, ' ')].concat((q.options || []).filter(x => !x.e).map(x => x.t)).join('. '));
  const pic = (e, size = 150) => (Art.thing || Art.svg)(String(e || '').replace(/^@/, ''), size);
  // the scene of a recording (who is talking, where): library pictures on a little stage above the answers; never the answer itself
  const scene = t => t.scene && t.scene.length ? `<div class="tp-scene" aria-hidden="true"><span class="tp-ear">${pic("headphones", 48)}</span><div class="tp-cast">${t.scene.map(n => pic(n, 110)).join('')}</div></div>` : '';
  const I = {   // drawn buttons (no emoji, no text symbols)
    spk: '<svg viewBox="0 0 48 48" width="44" height="44"><path d="M8 18h8l11-9v30l-11-9H8z" fill="#fff"/><path d="M32 16q6 8 0 16M37 11q11 13 0 26" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
    book: '<svg viewBox="0 0 48 48" width="44" height="44"><path d="M17 34V12l20-5v22" stroke="#fff" stroke-width="4" fill="none" stroke-linejoin="round"/><ellipse cx="12" cy="34" rx="6" ry="5" fill="#fff"/><ellipse cx="32" cy="29" rx="6" ry="5" fill="#fff"/></svg>',
    mic: '<svg viewBox="0 0 48 48" width="56" height="56"><rect x="17" y="6" width="14" height="24" rx="7" fill="#fff"/><path d="M11 23q0 12 13 12t13-12M24 35v7M17 42h14" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
    ear: '<svg viewBox="0 0 48 48" width="56" height="56"><path d="M8 18h8l11-9v30l-11-9H8z" fill="#fff"/><path d="M33 18q4 6 0 12" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg>',
    home: '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M8 24 24 9l16 15M13 20v19h22V20" stroke="#222" stroke-width="4" fill="none" stroke-linejoin="round" stroke-linecap="round"/></svg>',
    again: '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M37 24a13 13 0 1 1-4-9.4M34 6v9h-9" stroke="#E08A00" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    x: '<svg viewBox="0 0 48 48" width="34" height="34"><path d="M13 13l22 22M35 13 13 35" stroke="#222" stroke-width="6" stroke-linecap="round"/></svg>',
    hint: '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M24 5a14 14 0 0 0-8 25.5V35h16v-4.5A14 14 0 0 0 24 5z" fill="#FFC83D" stroke="#C79400" stroke-width="2.5"/><path d="M18 40h12M20 44h8" stroke="#8A6A00" stroke-width="4" stroke-linecap="round"/></svg>',
    musicOn: '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M6 18h7l9-8v28l-9-8H6z" fill="#2EAD6B"/><path d="M28 30v-6M34 33V19M40 36V14" stroke="#2EAD6B" stroke-width="4.5" stroke-linecap="round"/></svg>',
    musicOff: '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M6 18h7l9-8v28l-9-8H6z" fill="#B9AE98"/><path d="M29 18l12 12M41 18 29 30" stroke="#E5484D" stroke-width="4.5" stroke-linecap="round"/></svg>',
    tv: '<svg viewBox="0 0 48 48" width="44" height="44"><rect x="5" y="10" width="38" height="27" rx="6" fill="#fff"/><path d="M20 17v13l11-6.5z" fill="#E08A00"/><path d="M17 42h14" stroke="#fff" stroke-width="4" stroke-linecap="round"/></svg>',
    abc: '<svg viewBox="0 0 64 64" width="92" height="92"><rect x="4" y="18" width="24" height="24" rx="5" fill="#E5484D"/><rect x="20" y="30" width="24" height="24" rx="5" fill="#3E7BD6"/><rect x="36" y="10" width="24" height="24" rx="5" fill="#2EAD6B"/><path d="M11 36l5-12 5 12M13 32h6" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/><path d="M27 36v12h6a3 3 0 0 0 0-6h-6m0 0h5a3 3 0 0 0 0-6h-5" stroke="#fff" stroke-width="3" fill="none" stroke-linejoin="round"/><path d="M53 17a6 6 0 1 0 0 10" stroke="#fff" stroke-width="3" fill="none" stroke-linecap="round"/></svg>',
    star: '<svg viewBox="0 0 48 48" width="64" height="64"><path d="M24 3l6 14 15 1-11 10 3 15-13-8-13 8 3-15L3 18l15-1z" fill="#FFC83D" stroke="#C79400" stroke-width="2"/></svg>',
  };
  // the buttons show CamDay library drawings, at the size of the drawn button they replace
  for (const [k, n] of Object.entries({ spk: 'volume', book: 'music', mic: 'microphone', ear: 'volume', home: 'house', again: 'repeat', x: 'symcross', hint: 'bulb', musicOn: 'music', musicOff: 'mute', tv: 'tv', abc: 'abcblocks', star: 'star' })) {
    const a = window.CamEmoji && CamEmoji.el(n, (I[k].match(/width="(\d+)"/) || [0, 44])[1]); if (a) I[k] = a.outerHTML; }
  // the book recording of a question; when it does not start, the reason stands above the pictures
  const recording = (q, box) => Primary.play(q.audio).then(ok => { const was = box.querySelector('.nosound'); if (was && ok != null) was.remove(); if (ok === false) box.prepend(Primary.missed(q.audio)); });
  const gap = s => String(s).replace('___', '<b class="tp-gap">?</b>');
  // A, B, C, D on every answer (not on the grammar balloons)
  // … nor where the answers are the letters of the picture, P, Q, R (TWO-LETTERS-01)
  const ownLetters = root => { const b = [...root.querySelectorAll('.opts > .opt')], own = b.length && b.every(x => /^[A-Z]$/.test(x.textContent.trim())); if (own) b[0].parentNode.classList.add('own'); return own; };
  const letters = root => root.querySelectorAll('.opts > .opt:not(.balloon)').forEach((b, i) => { if (!b.querySelector('.optl')) b.insertAdjacentHTML('afterbegin', `<span class="optl" aria-hidden="true">${String.fromCharCode(65 + i)}</span>`); });
  const plain = s => String(s).replace(/^\* Advanced\.\s*/, '');
  // Science answers are ideas ("a closed, dark bag", "pulling a rope"), so the words stand under the picture; in Maths and English the name of the picture would be the answer
  const cap = x => (at ? at < 10 : window.Core && Core.C && Core.C.unit.subject === 'science') ? `<span class="optw">${x.t}</span>` : '';
  const btn = (cls, label, svg) => `<button class="${cls}" type="button" aria-label="${label}">${svg}</button>`;

  // host: element to fill; items: the lesson's questions; o: {rec(q), save(), back(), music?: {on, toggle()}}; on the home page also stage (the course shown) and start: false (no start screen)
  function run(host, items, o) {
    at = o.stage || 0;
    let qi = 0, tries = 0, hinted = false, clued = false, busy = false, turn = 0, hand = null, list = items.map((_, i) => i), firstRound = true;
    if (window.Sfx) Sfx.warm(['dung', 'sai', 'sua-dung', 'xong-practice']);
    const H = s => { hush(); dropHand(); host.innerHTML = s; if (!ownLetters(host)) letters(host); tools.querySelector('.tp-hint').hidden = !host.querySelector('.tp-q');
      // the read-aloud button(s) sit in the top row beside hint and music; ‹ question numbers › go along the bottom
      const slot = tools.querySelector('.tp-slot'), bar = host.querySelector('.bar'); slot.replaceChildren(); nav.replaceChildren();
      if (bar) { slot.append(...bar.querySelectorAll('.spk')); const d = bar.querySelector('.dots'); if (d) { nav.innerHTML = d.innerHTML; nav.querySelectorAll('[data-q]').forEach(b => b.onclick = () => goQ(+b.dataset.q)); const on = nav.querySelector('.qn.on'); if (on) on.scrollIntoView({ block: 'nearest', inline: 'center' }); } bar.remove(); }
      nav.hidden = !nav.childElementCount; };
    const goQ = k => { if (k < 0 || k >= list.length || k === qi) return; turn++; if (window.Sfx) Sfx.cancel(); qi = k; show(); };   // look back at a question, or skip ahead
    const room = () => host.parentNode;
    // the room's own buttons, always in the same place: X (leave), hint, music on/off
    const tools = document.createElement('div'); tools.className = 'tp-tools';
    tools.innerHTML = btn('tp-x', 'Leave the lesson', I.x) + '<span></span><span class="tp-slot"></span>' + btn('tp-hint', 'Help me', I.hint) + (o.music ? btn('tp-music', window.Sfx ? 'Music and sound effects on or off' : 'Music on or off', '') : window.Sfx ? btn('tp-sfx', 'Sound effects on or off', '') : '');   // one sound button: the top row keeps its size on a phone
    host.before(tools);
    const nav = document.createElement('nav'); nav.className = 'tp-nav'; nav.setAttribute('aria-label', 'List of questions'); nav.hidden = true; host.after(nav);
    tools.querySelector('.tp-x').onclick = () => { stop(); o.back(); };
    tools.querySelector('.tp-hint').onclick = () => giveHint();
    const mb = tools.querySelector('.tp-music');
    const drawMusic = () => { if (!mb) return; mb.innerHTML = o.music.on ? I.musicOn : I.musicOff; mb.setAttribute('aria-pressed', String(o.music.on)); mb.classList.toggle('on', o.music.on); };
    if (mb) { mb.onclick = () => { o.music.toggle(); if (window.Sfx) Sfx.set(o.music.on); drawMusic(); }; drawMusic(); }   // with music: the same button switches the effects (the words and the voice always play)
    // sound effects (right/wrong/stars) on or off – the words and the voice always play
    const sb = tools.querySelector('.tp-sfx'), SFX_ON = '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M20 6l4.4 9 9.9 1.4-7.2 7 1.7 9.9L20 28.6l-8.8 4.7 1.7-9.9-7.2-7 9.9-1.4z" fill="#F5B83D"/><path d="M37 18a8 8 0 0 1 0 12M41 14a14 14 0 0 1 0 20" stroke="#2EAD6B" stroke-width="3.5" fill="none" stroke-linecap="round"/></svg>',
      SFX_OFF = '<svg viewBox="0 0 48 48" width="40" height="40"><path d="M20 6l4.4 9 9.9 1.4-7.2 7 1.7 9.9L20 28.6l-8.8 4.7 1.7-9.9-7.2-7 9.9-1.4z" fill="#D9D2C3"/><path d="M35 18l9 9M44 18l-9 9" stroke="#E5484D" stroke-width="3.5" stroke-linecap="round"/></svg>';
    const drawSfx = () => { if (!sb) return; const on = Sfx.enabled(); sb.innerHTML = on ? SFX_ON : SFX_OFF; sb.setAttribute('aria-pressed', String(on)); sb.classList.toggle('on', on); };
    if (sb) { sb.onclick = () => { Sfx.set(!Sfx.enabled()); drawSfx(); }; drawSfx(); }
    const intro = { listen: 'Listen, and tap the picture.', read: 'Read, and tap the picture.', speak: 'Listen, and say it.', spell: 'Listen, and spell the word.', gram: 'Look, and tap the word.', look: 'Look, and tap.' };
    const Q = () => items[list[qi]];
    const dots = () => `<button type="button" class="qnav" data-q="${qi - 1}" aria-label="Previous question"${qi ? '' : ' disabled'}>‹</button><span class="qnums">` + list.map((n, i) => `<button type="button" class="qn${((o.seen && o.seen(items[n])) || {}).done ? ' done' : ''}${i === qi ? ' on' : ''}" data-q="${i}" aria-label="Question ${i + 1}"${i === qi ? ' aria-current="step"' : ''}>${i + 1}</button>`).join('') + `</span><button type="button" class="qnav" data-q="${qi + 1}" aria-label="Next question"${qi < list.length - 1 ? '' : ' disabled'}>›</button>`;
    H(`<div class="tp-start${o.gram ? ' gstart' : ''}">${o.gram ? `<div class="gvid"></div>${o.gram.rule ? `<div class="tp-rule" data-notr><b>${o.gram.rule}</b>${o.gram.ex ? `<span>${o.gram.ex}</span>` : ''}</div>` : ''}` : ''}<div class="tp-startbtns">${btn('tp-play', o.gram ? 'Play the grammar game' : 'Start', (window.CamEmoji && CamEmoji.el('play', 150) || { outerHTML: '<svg viewBox="0 0 48 48" width="120" height="120"><path d="M16 9v30l24-15z" fill="#fff"/></svg>' }).outerHTML)}${o.toGram ? btn('tp-gbtn', 'Grammar game', I.abc + '<span>Grammar</span>') : ''}</div></div>`);
    if (o.gram && o.gram.video) host.querySelector('.gvid').append(o.gram.video());
    if (o.gram) (o.gram.cards || []).forEach(c => { host.querySelector('.gvid').append(c()); host.querySelector('.tp-start').classList.add('cards'); });
    host.querySelector('.tp-play').onclick = () => { if (o.music && o.music.auto) { o.music.auto(); drawMusic(); } show(true); };
    const gb = host.querySelector('.tp-gbtn'); if (gb) gb.onclick = () => { stop(); tools.remove(); nav.remove(); o.toGram(); };

    function show(first) {
      const q = Q(), t = q.tap || {}; tries = 0; hinted = clued = false; busy = ear = false; deaf = 0; if (window.Primary) Primary.hearStop('abort');
      const top = `<div class="bar"><div class="dots">${dots()}</div>${o.gram && o.gram.video ? btn('spk tv', 'Watch the grammar video', I.tv) : ''}${btn('spk', 'Listen again', I.spk)}${q.audio ? btn('spk bk', 'Play the recording', I.book) : ''}</div>`;
      if (t.part === 'speak') {
        H(`<div class="tp-q speak">${top}<div class="tp-say"><div class="tp-big">${pic(t.pic, 220)}</div><p class="tp-words${t.show.length > 22 ? ' long' : ''}">${t.show.split(/\s+/).map((w, i) => `<span data-w="${i}">${w}</span>`).join(' ')}</p>
          <div class="tp-acts">${btn('tp-mic', 'Say it', I.mic)}${btn('tp-me', 'Hear me', I.ear)}${btn('tp-star', 'I said it', I.star)}</div><p class="tp-state" role="status"></p></div></div>`);
        host.querySelector('.tp-mic').onclick = () => checks ? readAloud() : record(); host.querySelector('.tp-me').onclick = () => mine && (hush(), (now = new Audio(mine)).play());
        host.querySelector('.tp-star').onclick = () => right(host.querySelector('.tp-star'));
        host.querySelector('.tp-me').hidden = true; host.querySelector('.tp-star').hidden = !!navigator.mediaDevices && !noMic;   // no microphone: say it, then tap the star
        host.querySelector('.tp-star').dataset.self = '1';   // the child's own word, until the checker has heard the sentence (readAloud)
      } else if (t.part === 'spell') {   // Stage 2: tap the letters in order to spell the word under its picture
        const word = t.show.toLowerCase(), need = [...word].filter(c => c !== ' '), extra = 'aeiourstnlm'.split('').filter(c => !need.includes(c));
        const tiles = need.concat(extra.sort(() => Math.random() - .5).slice(0, 2)).sort(() => Math.random() - .5);
        H(`<div class="tp-q spell">${top}<div class="tp-say"><div class="tp-big">${pic(t.pic, 200)}</div>
          <div class="tp-slots">${[...word].map(c => c === ' ' ? '<b class="gap"></b>' : '<i></i>').join('')}</div>
          <div class="tp-tiles">${tiles.map((c, i) => `<button class="tile" type="button" data-c="${c}" data-i="${i}">${c}</button>`).join('')}</div></div></div>`);
        host.querySelectorAll('.tile').forEach(b => b.onclick = () => spellTap(b));
      } else if (t.part === 'gram' && o.gram) {   // the grammar game: the sentence is a little train, the gap is an empty wagon, the words are balloons
        const cars = t.show.split(/\s+/).map(w => `<span class="car${w.includes('___') ? ' gapcar' : ''}">${gap(w)}</span>`).join('');
        const opts = q.options.map((x, i) => `<button class="opt balloon b${i % 4}" type="button" data-i="${i}">${x.t}</button>`).join('');
        H(`<div class="tp-q gram gplay">${top}<div class="gtrain" data-notr><span class="engine">${pic('train', 110)}</span>${cars}</div><div class="opts" style="--n:${q.options.length}">${opts}</div></div>`);
        host.querySelectorAll('.opt').forEach(b => b.onclick = () => tap(+b.dataset.i, b));
      } else if (t.part === 'gram') {   // grammar (Use of English): the rule and an example above, then the sentence with a gap and word buttons
        const opts = q.options.map((x, i) => `<button class="opt word${q.options.some(y => /\w{10}/.test(y.t)) ? ' long' : ''}" type="button" data-i="${i}">${x.t}</button>`).join('');
        H(`<div class="tp-q gram">${top}<div class="tp-rule" data-notr><b>${t.rule}</b>${t.ex ? `<span>${t.ex}</span>` : ''}</div><p class="tp-words" data-notr>${gap(t.show)}</p><div class="opts" style="--n:${q.options.length}">${opts}</div></div>`);
        host.querySelectorAll('.opt').forEach(b => b.onclick = () => tap(+b.dataset.i, b));
      } else if (t.part === 'look') {   // Maths and Science: the question in words, its figure or picture, then picture cards or word buttons
        const allPic = q.options.every(x => x.e);
        const opts = q.options.map((x, i) => allPic ? `<button class="opt${cap(x) ? ' cap' : ''}" type="button" data-i="${i}" aria-label="${x.t}">${pic(x.e)}${cap(x)}</button>` : `<button class="opt word${q.options.some(y => y.t.length > 14 || /\w{10}/.test(y.t)) ? ' long' : ''}" type="button" data-i="${i}">${x.t}</button>`).join('');
        H(`<div class="tp-q look">${top}<p class="tp-words" data-notr>${plain(t.show)}</p><div class="tp-fig"></div><div class="opts" style="--n:${q.options.length}">${opts}</div></div>`);
        const fb = host.querySelector('.tp-fig');
        if (q.fig && window.QE && QE.figure) { fb.append(QE.figure(q.fig)); fit(fb); } else if (q.pic) { fb.innerHTML = `<div class="tp-big">${pic(q.pic, 180)}</div>`; keep(fb); } else fb.remove();
        host.querySelectorAll('.opt').forEach(b => b.onclick = () => tap(+b.dataset.i, b));
      } else {
        const opts = q.options.map((x, i) => `<button class="opt" type="button" data-i="${i}" aria-label="picture ${i + 1}">${pic(x.e)}</button>`).join('');
        H(`<div class="tp-q ${t.part}">${top}${t.part === 'read' ? `<p class="tp-words" data-notr>${t.show}</p>` : scene(t)}<div class="opts" style="--n:${q.options.length}">${opts}</div></div>`);
        host.querySelectorAll('.opt').forEach(b => b.onclick = () => tap(+b.dataset.i, b));
      }
      room().querySelector('.spk:not(.tv)').onclick = () => { if (busy) return; if (silent()) voiceQ(q); else prompt(['read', 'gram', 'look'].includes(t.part)); };   // these three say only what to do: without it the button was mute from the second question on (SPEAKER-MUTE-01)
      const tv = room().querySelector('.spk.tv'); if (tv) tv.onclick = () => watch();
      const bk = room().querySelector('.bk'); if (bk) bk.onclick = () => { cut(); recording(q, host.querySelector('.tp-q')); };
      mine = null; prompt(first);
    }
    let mine = null, recr = null;
    async function prompt(first) {
      const my = ++turn, q = Q(), t = q.tap || {};
      if (first || qi === 0 || (items[list[qi - 1]].tap || {}).part !== t.part) { await say(intro[t.part] || intro.listen); if (my !== turn) return; }
      if (t.part === 'read' || t.part === 'gram' || t.part === 'look') return;   // reading: the child reads the word; it is said only as a hint
      await say(t.part === 'speak' ? t.show : t.say); if (my !== turn) return;
      if (q.audio && t.part === 'listen') recording(q, host.querySelector('.tp-q'));
      if (t.part === 'speak' && !navigator.mediaDevices) host.querySelector('.tp-star').hidden = false;
    }
    // Reading aloud is checked: the browser's speech recogniser hears the child, each word turns green (heard) or red (not yet),
    // and the child reads again until every word is right. Browsers without a recogniser fall back to listen-back and the self star.
    // A phone or a tablet gives the microphone to one listener at a time: with the recorder for "Hear me" beside it the recogniser heard nothing, however well the child read (MIC-TWO-01)
    let noRecorder = /iP(hone|ad|od)|Android/.test(navigator.userAgent) || /Mac/.test(navigator.platform) && navigator.maxTouchPoints > 1, deaf = 0, ear = false;
    let checks = !!SR, noMic = false;   // of this room: no service here, or a no to the microphone. The next room tries again, and a no can be taken back at every card (MIC-ASK-01)
    // whatever takes the card away while the room listens gives it back ready for the next try (MIC-CUT-01)
    const cut = () => { turn++; hush(); if (!ear) return; ear = busy = false; Primary.hearStop('abort'); const b = host.querySelector('.tp-mic'); if (b) b.classList.remove('on'); state(); };
    const STOP = new Set(['a', 'an', 'the', 'is', 'it', 'to', 'in', 'on', 'at', 'my', 'and', 'of']);
    const clean = w => w.replace(/[^A-Za-z']/g, '').toLowerCase();
    // the words that were heard, in the order of the sentence and all in one reading (web/say.js)
    function reading(words, alts) { const best = alts.map(said => ({ said, k: CamSay.clear(words, said, false, true) })).reduce((a, b) => (b.k.length > a.k.length ? b : a)); return { said: best.said, ok: words.map((w, i) => !/[a-z\d]/i.test(w) || best.k.includes(i)) }; }
    const state = (...x) => { const p = host.querySelector('.tp-state'); if (p) p.replaceChildren(...x); };
    const heardLine = t => { const q = document.createElement('span'); q.lang = 'en'; q.dataset.notr = '1'; q.textContent = `“${t.trim()}”`; return ['I heard: ', q]; };
    // why nothing is checked, and the star of the child's own word, so that no lesson ends here
    const NO_EAR = { 'not-allowed': 'The microphone is switched off for this site.', 'audio-capture': 'No microphone was found.', network: 'Speech checking needs the internet.', timeout: 'Speech checking does not answer.' };
    const ownWord = why => { state(why, ' ', 'Say it aloud, then tap the star.'); host.querySelector('.tp-star').hidden = false; };
    async function readAloud() {
      if (ear) { Primary.hearStop(); state('Checking…'); return; }   // the second tap: what was said so far counts
      if (busy) return; busy = ear = true; const b = host.querySelector('.tp-mic'), q = Q(), t = q.tap || {}, words = t.show.split(/\s+/), my = ++turn; hush(); state('Get ready');   // the browser may ask about the microphone first, and starts to listen a moment after the tap
      const yes = await CamMic.ask(); if (my !== turn) return; noMic = !yes;
      let stream = null, own = null, chunks = [];
      if (yes && !noRecorder) try { stream = await navigator.mediaDevices.getUserMedia({ audio: true }); own = recr = new MediaRecorder(stream); own.ondataavailable = e => chunks.push(e.data); own.start(); } catch (e) { stream = null; }
      const h = !yes ? { alts: [], err: 'not-allowed' } : await Primary.hear(Math.max(4000, words.length * 900 + 2500), on => { if (!ear || my !== turn) return; b.classList.toggle('on', on); state(on ? 'Listening… say it, then tap again.' : 'Checking…'); });
      if (stream) { if (own.state === 'recording') own.stop(); await new Promise(r => setTimeout(r, 150)); stream.getTracks().forEach(x => x.stop()); }
      if (my !== turn) return; ear = busy = false; b.classList.remove('on'); if (chunks.length) mine = URL.createObjectURL(new Blob(chunks, { type: own.mimeType }));
      const me = host.querySelector('.tp-me'); if (me && mine) me.hidden = false;
      if (!h.alts.length) {
        if (stream) noRecorder = true;   // perhaps this device cannot record and listen at once either
        if (h.err === 'not-allowed') noMic = true; if (['service-not-allowed', 'start'].includes(h.err)) checks = false;   // no checking here: the next sentences have the star at once, or the recorder and the star
        if (!h.err || h.err === 'no-speech' || h.err === 'aborted') {   // silence, or a word that did not arrive: after the second time the child may go on
          if (++deaf > 1) ownWord('I can’t hear you.'); else state('I can’t hear you. Tap the microphone and say it again.');
          await say("I can't hear you. Tap the microphone, and say it."); return; }
        ownWord(NO_EAR[h.err] || 'Speech checking is not available here.'); return;
      }
      deaf = 0; const { ok, said } = reading(words, h.alts), spans = host.querySelectorAll('.tp-words span'), miss = words.filter((w, i) => !ok[i]).map(clean);
      spans.forEach((sp, i) => { sp.classList.toggle('ok', ok[i]); sp.classList.toggle('miss', !ok[i]); }); state(...heardLine(said));
      if (!miss.length || miss.length === 1 && words.length > 1 && (/^(an?|the)$/.test(miss[0]) || words.length >= 4 && STOP.has(miss[0]))) { const sb = host.querySelector('.tp-star'); sb.hidden = false; delete sb.dataset.self; return right(sb); }
      tries++; rec(q).tries = tries; o.save();
      await say('Listen, and say it again.'); if (my !== turn) return; await say(t.show);
    }
    async function record() {
      if (busy) return; const b = host.querySelector('.tp-mic');
      try {
        hush(); const stream = await navigator.mediaDevices.getUserMedia({ audio: true }); const chunks = [];
        recr = new MediaRecorder(stream); recr.ondataavailable = e => chunks.push(e.data);
        recr.onstop = () => { stream.getTracks().forEach(x => x.stop()); b.classList.remove('on'); mine = URL.createObjectURL(new Blob(chunks, { type: recr.mimeType }));
          const me = host.querySelector('.tp-me'), s = host.querySelector('.tp-star'); if (!me) return; me.hidden = false; s.hidden = false;
          (now = new Audio(mine)).play().catch(() => { }); };
        b.classList.add('on'); recr.start(); setTimeout(() => recr.state === 'recording' && recr.stop(), 4000);   // short phrases: 4 s is enough
      } catch (e) { noMic = true; host.querySelector('.tp-star').hidden = false; }   // microphone blocked: saying it aloud still counts
    }
    function rec(q) { const r = o.rec(q); r.tries = r.tries || 0; return r; }
    // Maths and Science: after a wrong tap the explanation written for the question stands under it (first why this answer is wrong or the hint, then why the right one is right)
    function why(x) {
      const w = host.querySelector('.tp-q.look .tp-words'); if (!x || !w) return 0; let s = w.querySelector('.tp-why');
      if (!s) { s = document.createElement('span'); s.className = 'tp-why'; s.setAttribute('role', 'status'); w.append(s); } s.textContent = x;
      const fb = host.querySelector('.tp-fig'), nav = room().querySelector('.tp-nav'), cards = [...host.querySelectorAll('.opt:not(.word)')]; if (fb) keep(fb);
      const over = nav && cards.length ? host.querySelector('.opts').getBoundingClientRect().bottom + 8 - nav.getBoundingClientRect().top : 0;
      if (over > 0) { const rows = new Set(cards.map(b => b.offsetTop)).size, h = Math.max(92, cards[0].offsetHeight - Math.ceil(over / rows)); cards.forEach(b => { b.style.height = h + 'px'; }); }
      return x.length;
    }
    async function right(el) {
      if (busy) return; busy = true; const my = ++turn, q = Q(), t = q.tap || {}; hush(); dropHand(); el.classList.add('yes');
      if (t.part === 'gram') { const g = host.querySelector('.tp-gap'); if (g) { g.textContent = q.options.find(x => x.ok).t; g.classList.add('on'); } const tr = host.querySelector('.gtrain'); if (tr) tr.classList.add('go'); }
      const r = rec(q); if (t.part === 'speak') r.self = !!el.dataset.self && r.self !== false;   // true: on the child's own word only; false: the checker has heard it once (SELF-SAID-01)
      if (!r.done) { r.tries = tries + 1; r.done = true; r.ok = true; r.score = tries === 0 && !hinted ? 1 : 0.5; r.hint = hinted; o.save(); }
      if (o.answered) o.answered(q, tries + (hinted ? 2 : 1));
      if (window.Sfx) { await Sfx.cue(tries ? 'sua-dung' : 'dung'); if (my !== turn) return; }   // a different sound when the child put it right after a wrong try
      await say(t.part === 'speak' ? 'Well done!' : o.gram && t.full ? t.full : t.yes || 'Yes!'); if (my !== turn) return;
      const n = tries || hinted ? why(q.reason) : 0;   // put right after a mistake: time to read why
      await new Promise(x => setTimeout(x, n ? 1200 + 45 * n : 400)); if (my !== turn) return;
      if (qi < list.length - 1) { qi++; show(); } else end();
    }
    async function tap(i, el) {
      if (busy) return; const q = Q();
      if (q.options[i].ok) return right(el);
      busy = true; const my = ++turn; hush(); tries++; rec(q).tries = tries; el.classList.remove('no'); void el.getBoundingClientRect(); el.classList.add('no');
      const x = q.options[i].fb; why(tries > 1 ? q.reason : x && x !== q.reason ? x : q.hint);
      if (window.Sfx) { await Sfx.cue('sai'); if (my !== turn) return; }
      await say(['read', 'gram', 'look'].includes(q.tap.part) ? 'Try again.' : 'Listen again.'); if (my !== turn) return;
      if (tries >= 2 && !hinted) { hinted = true; const k = q.options.findIndex(x => x.ok); const g = host.querySelectorAll('.opt')[k]; g.classList.add('hint'); pointAt(g); }
      busy = false;
      if (q.tap.part === 'gram' || q.tap.part === 'look') return;
      if (q.tap.part === 'read') { if (hinted) say(q.tap.show); } else prompt();
    }
    function nextTile() { const q = Q(), need = [...q.tap.show.toLowerCase()].filter(c => c !== ' '), k = host.querySelectorAll('.tp-slots i.on').length;
      return [...host.querySelectorAll('.tile:not([disabled])')].find(b => b.dataset.c === need[k]); }
    async function spellTap(b) {
      if (busy) return; const q = Q(), need = [...q.tap.show.toLowerCase()].filter(c => c !== ' '), slots = host.querySelectorAll('.tp-slots i'), k = host.querySelectorAll('.tp-slots i.on').length;
      if (b.dataset.c === need[k]) { dropHand(); b.disabled = true; b.classList.add('used'); slots[k].textContent = b.dataset.c; slots[k].classList.add('on');
        host.querySelectorAll('.tile.hint').forEach(x => x.classList.remove('hint'));
        if (k + 1 === need.length) { host.querySelector('.tp-slots').classList.add('yes'); return right(host.querySelector('.tp-slots')); } return; }
      busy = true; const my = ++turn; tries++; rec(q).tries = tries; b.classList.remove('no'); void b.getBoundingClientRect(); b.classList.add('no');
      if (window.Sfx) await Sfx.cue('sai');
      await say('Try again.'); busy = false; if (my !== turn) return;
      if (tries >= 2) { hinted = true; const g = nextTile(); if (g) { g.classList.add('hint'); pointAt(g); } }
    }
    // Hint button: say it again and show the right picture (the star turns pale, as after two wrong taps); speaking: hear the words again
    async function giveHint() {
      const q = Q(), t = q.tap || {}; if (busy || !q) return;
      if (t.part === 'speak') { const my = ++turn; await say(t.show); return my; }
      if (t.part === 'spell') { const g = nextTile(); if (!g) return; hinted = true; g.classList.add('hint'); pointAt(g); say(t.say); return; }
      // Maths and Science: the first press helps without telling: the written clue, and one wrong answer of three or more is taken away; the star stays. Only the next press shows the answer (TAP-CLUE-01)
      if (t.part === 'look' && silent() && !clued && (q.hint || q.options.length > 2)) { clued = true; const clue = q.hint || 'One wrong answer is gone. Look again, then choose.';
        const all = [...host.querySelectorAll('.opt')], out = q.options.length > 2 && all.filter((b, i) => !q.options[i].ok && !b.classList.contains('no')).pop(); if (out) { out.disabled = true; out.style.opacity = '.25'; }
        why(clue); if (window.QE && QE.speak) QE.speak(clue); return; }
      const k = q.options.findIndex(x => x.ok), g = host.querySelectorAll('.opt')[k]; if (!g) return;
      hinted = true; g.classList.add('hint'); pointAt(g);
      if (t.part === 'read') say(t.show); else if (t.part !== 'gram') prompt();
    }
    function watch() {
      stop(); const ov = document.createElement('div'); ov.className = 'tp-ov'; ov.setAttribute('role', 'dialog'); ov.setAttribute('aria-label', 'Grammar video');
      ov.innerHTML = btn('tp-x', 'Close the video', I.x); const v = o.gram.video(); ov.append(v); host.closest('.tp-room').append(ov);
      ov.querySelector('.tp-x').onclick = () => { const vid = ov.querySelector('video'); if (vid) vid.pause(); ov.remove(); };
      const vid = ov.querySelector('video'); if (vid) vid.play().catch(() => { });
    }
    function pointAt(el) {
      dropHand(); const r = el.getBoundingClientRect(), s = room().querySelector('.spk').getBoundingClientRect();
      hand = document.createElement('div'); hand.className = 'tp-hand'; hand.innerHTML = pic('pointhand', 96); document.body.append(hand);
      const at = (x, y) => hand.style.transform = `translate(${x - 48 + scrollX}px,${y - 11 + scrollY}px)`;
      at(s.left + s.width / 2, s.bottom); requestAnimationFrame(() => requestAnimationFrame(() => { hand.classList.add('go'); at(r.left + r.width / 2, r.top + r.height / 2); }));
    }
    function dropHand() { if (hand) hand.remove(); hand = null; }
    async function end() {
      const r = items.map(q => o.rec(q)), help = items.map((q, i) => i).filter(i => r[i].score !== 1 && items[i].tap.part !== 'speak');
      H(`<div class="tp-end">${pic('chestopen', 220)}<div class="stars">${r.map(x => `<i class="st ${x.score === 1 ? '' : x.hint ? 'hint' : 'retry'}"></i>`).join('')}</div>
        <div class="tp-endbtns">${help.length && firstRound ? btn('tp-again', 'Play the hard ones again', I.again + help.map(i => pic((items[i].tap || {}).pic, 56)).join('')) : ''}${btn('tp-home', 'Back to the lesson', I.home)}</div></div>`);
      const a = host.querySelector('.tp-again'); if (a) a.onclick = () => { firstRound = false; list = help; qi = 0; show(); };
      host.querySelector('.tp-home').onclick = () => { hush(); o.back(); };
      if (window.Sfx) await Sfx.cue('xong-practice');
      await say(help.length && firstRound ? 'Well done! You did it! Let\'s play these again.' : 'Super! You found them all!');
      if (o.finished && host.querySelector('.tp-end')) setTimeout(() => host.querySelector('.tp-end') && o.finished(), 1200);   // a finished lesson: on to the map
    }
    function stop() { cut(); dropHand(); at = 0; if (recr && recr.state === 'recording') recr.stop(); }
    if (o.start === false) show();
    return { stop };
  }
  // a figure drawn small on a wide canvas (a number line, a thermometer) is cropped to its drawing, and its words and numbers get at least 13 px, so a young child can read it
  // a low screen (a tablet on its side): the picture gives way, so that every answer stays in view
  const keep = fb => { const v = fb.querySelector('svg'), room = fb.closest('.tp-room'), nav = room && room.querySelector('.tp-nav'), over = v && nav ? room.querySelector('.opts').getBoundingClientRect().bottom + 8 - nav.getBoundingClientRect().top : 0;
    if (over > 0) v.style.maxHeight = Math.max(innerHeight * .2, v.getBoundingClientRect().height - over) + 'px'; return over > 0; };
  const fit = fb => { const v = fb.querySelector('svg'); if (!v || !v.getBBox) return;
    // a library drawing counts as the square it is drawn in: getBBox would add the sky and ground cut away around it, and leave the picture small in an empty frame
    const arts = [...v.querySelectorAll('svg.art')], off = [...arts, ...v.querySelectorAll('.scbg')], box = () => { off.forEach(x => { x.style.display = 'none'; }); const b = v.getBBox(); off.forEach(x => { x.style.display = ''; });
      const M = v.getScreenCTM(), P = b.width && b.height ? [[b.x, b.y], [b.x + b.width, b.y + b.height]] : [];
      if (M) arts.forEach(x => { const m = M.inverse().multiply(x.parentNode.getScreenCTM()), g = k => x[k].baseVal.value; for (const [i, j] of [[0, 0], [1, 1]]) { const X = g('x') + i * g('width'), Y = g('y') + j * g('height'); P.push([m.a * X + m.c * Y + m.e, m.b * X + m.d * Y + m.f]); } });
      const X = P.map(p => p[0]), Y = P.map(p => p[1]), x = Math.min(...X), y = Math.min(...Y); return P.length ? { x, y, width: Math.max(...X) - x, height: Math.max(...Y) - y } : b; };
    const crop = () => { const b = box(); if (b.width && b.height) v.setAttribute('viewBox', `${b.x - 12} ${b.y - 12} ${b.width + 24} ${b.height + 24}`); return b; };
    const text = () => { v.querySelectorAll('text').forEach(t => { const m = t.closest('.art') ? null : t.getScreenCTM(), k = m && Math.hypot(m.a, m.b), z = parseFloat(getComputedStyle(t).fontSize); if (k && z * k < 13) t.style.fontSize = 13 / k + 'px'; });
      const R = {}; v.querySelectorAll('text').forEach(t => { if (t.closest('.art')) return; const y = t.dataset.y = t.dataset.y || t.getAttribute('y'); t.setAttribute('y', y); (R[y] = R[y] || []).push(t); });   // a long number line: the numbers stand in two rows when they would touch
      for (const [y, r] of Object.entries(R)) { if (r.length < 10) continue; r.sort((a, b) => a.getAttribute('x') - b.getAttribute('x')); const B = r.map(t => t.getBoundingClientRect());
        if (B.some((b, i) => i && b.left < B[i - 1].right + 2)) r.forEach((t, i) => { if (i % 2) t.setAttribute('y', +y + 1.15 * parseFloat(getComputedStyle(t).fontSize)); }); }
      crop(); };
    const b = crop(); if (b.height > 1.5 * b.width) v.style.maxHeight = innerWidth <= 600 ? '32vh' : fb.closest('.tp-test') ? '36vh' : '46vh';   // a tall figure (a thermometer) gets more height
    text();
    if (keep(fb)) text(); };
  // One Unit Test question for Stage 1, in the same look as the practice room (no marking here: the choice is saved and the paper is marked on the server).
  // q.tap.part: listen (book recording), hear (the guide says a word), read (read the words, tap the picture), look (look at the picture, tap the word)
  const TEST_SAY = { listen: 'Listen, and tap the picture.', hear: 'Listen, and tap the picture.', read: 'Read, and tap the picture.', look: 'Look, and tap the word.', gram: 'Look, and tap the word.' };
  // heard(x): what became of the word to hear – 'wait': asked for, not there yet; true; false: it did not come, and the card says so
  function testCard(q, resp, pick, heard = () => { }) {
    const t = q.tap || {}, box = document.createElement('div'); box.className = 'tp-room tp-test';
    const top = `<div class="bar">${btn('spk', 'Listen again', I.spk)}${q.audio ? btn('spk bk', 'Play the recording', I.book) : ''}</div>`;
    const words = (t.part === 'read' || t.part === 'gram' || t.part === 'look' && t.show !== q.prompt) && t.show ? `<p class="tp-words" data-notr>${t.part === 'gram' ? gap(t.show) : plain(t.show)}</p>` : '';
    const big = t.part === 'look' && q.pic ? `<div class="tp-big">${pic(q.pic, 220)}</div>` : t.part === 'gram' && t.scene ? `<div class="tp-big two">${t.scene.map(n => pic(n, 130)).join('')}</div>` : '';   // what the sentence is about
    const long = q.options.some(x => !x.e && x.t.length > (q.options.length > 3 ? 5 : 7)) ? ' long' : '';   // longer answers one under the other
    const opts = q.options.map((x, i) => x.e ? `<button class="opt${resp === i ? ' sel' : ''}${cap(x) ? ' cap' : ''}" type="button" data-i="${i}" aria-label="${cap(x) ? x.t : `picture ${i + 1}`}">${pic(x.e)}${cap(x)}</button>`
      : `<button class="opt word${long}${resp === i ? ' sel' : ''}" type="button" data-i="${i}">${x.t}</button>`).join('');
    box.innerHTML = `${top}${words}${big}${t.part === 'listen' ? scene(t) : ''}<div class="opts" style="--n:${q.options.length}">${opts}</div>`;
    letters(box);
    if (q.fig && window.QE && QE.figure) { const fb = document.createElement('div'); fb.className = 'tp-fig'; fb.append(QE.figure(q.fig)); box.querySelector('.opts').before(fb); queueMicrotask(() => fit(fb)); }   // measured once the page holds the card
    let turn = 0;   // a guide who is cut short (the next question, the book button, a second tap) says nothing more
    const speak = async () => { if (silent()) return voiceQ(q); const my = ++turn, on = () => my === turn && box.isConnected, word = t.say && /^(hear|listen)$/.test(t.part), got = v => { heard(v); const m = box.querySelector('.nosound'); if (v === false && !m) box.prepend(Primary.missed('')); else if (v === true && m) m.remove(); };
      if (word) got('wait');
      if (on()) { const ok = await say(TEST_SAY[t.part] || TEST_SAY.hear); if (word && ok === false && on()) got(false); }
      if (on() && word) { const ok = await say(t.say, got); if (ok) got(true); else if (on()) got(false); }
      if (on() && t.say && t.part === 'listen' && q.audio) recording(q, box); };
    box.querySelector('.spk').onclick = speak;
    const bk = box.querySelector('.bk'); if (bk) bk.onclick = () => { turn++; hush(); recording(q, box); };
    box.querySelectorAll('.opt').forEach(b => b.onclick = () => { box.querySelectorAll('.opt').forEach(x => x.classList.toggle('sel', x === b)); pick(+b.dataset.i); });
    if (!silent()) setTimeout(speak, 300);
    return box;
  }
  // the quiz of the sign-up shows the cards of a course that nobody has opened: visit(its Stage), and visit(0) at the end. The guide says a word in the tap that starts it, so an iPhone lets the next ones sound (IOS-VOICE-01)
  const visit = stage => { const same = at === stage; hush(); at = stage; if (!same && (at === 21 || at === 22)) say('Hello.'); };
  const ask = q => (/^(listen|hear|read|gram)$/.test(q.tap.part) ? TEST_SAY[q.tap.part] : '');   // what to do; the sentence itself is spoken
  window.CamTap = { run, say, hush, testCard, visit, ask };
})();
