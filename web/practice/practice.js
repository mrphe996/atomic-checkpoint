/* CamDay ESL Stage 1 practice: "listen and tap the picture". No reading, no typing: every answer is one tap on a picture.
   Pictures are Art ids (art1/art3/art-s1). Scenes are composed here from object ids, never drawn as one picture. */
(function () {
  const STAGE = 'Stage 1', UNIT = 'Unit 1: Hello, School!';
  // kind: pick (cards) | act (same boy, two actions) | pos (same objects, only the position changes) | scene (tap inside one picture)
  const LESSONS = {
    '1.1': { name: 'Lesson 1.1: Hello, friends!', pic: 'hello', q: [
      { kind: 'pick', say: 'Find the girl.', opts: ['girl', 'boy'], a: 0, yes: 'Yes! A girl.' },
      { kind: 'pick', say: 'Find the boy.', opts: ['girl', 'boy'], a: 1, yes: 'Yes! A boy.' },
      { kind: 'pick', say: 'Find the teacher.', opts: ['teacher', 'boy'], a: 0, yes: 'Yes! The teacher.' },
      { kind: 'act', say: 'Who is saying hello?', opts: ['benjump', 'benwave'], a: 1, yes: 'Yes! Hello!' },
      { kind: 'pick', say: 'Find the friends.', opts: ['boy', 'friend', 'teacher'], a: 1, yes: 'Yes! Friends.' },
      { kind: 'pick', say: 'Hello! I am a girl. Find me!', opts: ['boy', 'teacher', 'girl'], a: 2, yes: 'Yes! A girl.' },
      { kind: 'scene', say: 'Where is the teacher?', yes: 'Yes! The teacher.', a: 'teacher', scene: [['teacher', 186, 110, 170], ['boy', 4, 160, 140], ['girl', 104, 164, 136]] },
    ] },
    '1.2': { name: 'Lesson 1.2: My classroom', pic: 'pencil', q: [
      { kind: 'pick', say: 'Find the book.', opts: ['book', 'pencil'], a: 0, yes: 'Yes! A book.' },
      { kind: 'pick', say: 'Find the pencil.', opts: ['ruler', 'pencil'], a: 1, yes: 'Yes! A pencil.' },
      { kind: 'pick', say: 'Find the bag.', opts: ['bag', 'chair'], a: 0, yes: 'Yes! A bag.' },
      { kind: 'pick', say: 'I can see a crayon. Find the crayon.', opts: ['pencil', 'crayon', 'ruler'], a: 1, yes: 'Yes! A crayon.' },
      { kind: 'pos', say: 'The bag is under the chair.', a: 1, yes: 'Yes! Under the chair.', opts: [
        [['chair', 50, 0, 260], ['bag', 118, 21, 125]], [['chair', 50, 0, 260], ['bag', 136, 158, 92]]] },
      { kind: 'act', say: 'Who is drawing with a crayon?', opts: ['benread', 'bendraw'], a: 1, yes: 'Yes! He is drawing.' },
      { kind: 'scene', say: 'Where is the bag?', yes: 'Yes! The bag.', a: 'bag', scene: [['table', 116, 150, 170], ['book', 132, 132, 70], ['ruler', 222, 180, 60], ['chair', -4, 150, 150], ['bag', 268, 236, 96]] },
    ] },
  };
  const main = document.getElementById('pp'), store = 'camday.s1.practice';

  /* ---------- voice ---------- */
  const synth = window.speechSynthesis; let voice = null;
  const pick = () => { const v = synth.getVoices(); voice = v.find(x => /en-GB/i.test(x.lang) && /female|Libby|Sonia|Serena|Kate|Martha|UK English Female/i.test(x.name)) || v.find(x => /en-GB/i.test(x.lang)) || v.find(x => /^en/i.test(x.lang)) || null; };
  if (synth) { pick(); synth.addEventListener && synth.addEventListener('voiceschanged', pick); }
  // shortcut: browser speech (en-GB, slow) for this review build; swap for recorded Stage 1 voice clips once the prompts are approved
  const say = (t, rate = .75) => new Promise(res => {
    let done = false; const fin = () => { if (!done) { done = true; res(); } };
    setTimeout(fin, 1200 + t.length * 110);   // guard: some browsers never fire onend
    if (!synth) return;
    const u = new SpeechSynthesisUtterance(t); u.lang = 'en-GB'; if (voice) u.voice = voice; u.rate = rate; u.pitch = 1.05; u.onend = u.onerror = fin; synth.speak(u);
  });
  const hush = () => synth && synth.cancel();

  /* ---------- pictures ---------- */
  const pic = (id, size = 150) => Art.svg(id, size);
  // one square picture so it stays big in portrait and landscape; bg = classroom wall, floor, board and window
  const scene = (items, bg, tappable) => `<svg class="pp-scene" viewBox="0 0 360 360" role="img" aria-label="picture">${bg
    ? '<rect width="360" height="268" fill="#FFF1D6"/><rect y="264" width="360" height="96" fill="#E9D3AE"/><rect x="18" y="22" width="150" height="80" rx="6" fill="#2F6B4F" stroke="#222" stroke-width="3"/><rect x="250" y="26" width="84" height="64" rx="4" fill="#BFE3FF" stroke="#222" stroke-width="3"/><path d="M292 26v64M250 58h84" stroke="#222" stroke-width="3"/>'
    : '<rect width="360" height="360" fill="#fff"/><rect y="236" width="360" height="124" fill="#F1ECE2"/>'}`
    + items.map(([id, x, y, s]) => `<g class="pp-it" data-k="${id}"${tappable ? ` role="button" tabindex="0" aria-label="${id}"` : ''}><rect x="${x}" y="${y}" width="${s}" height="${s}" fill="transparent"/>${pic(id, s).replace('<svg ', `<svg x="${x}" y="${y}" `)}</g>`).join('') + '</svg>';

  /* ---------- report ---------- */
  const load = () => { try { return JSON.parse(localStorage.getItem(store)) || {}; } catch (e) { return {}; } };
  const save = (id, items) => { try { const all = load(); all[id] = { at: new Date().toISOString(), items }; localStorage.setItem(store, JSON.stringify(all)); } catch (e) { /* private mode: report stays on screen only */ } };

  /* ---------- screens ---------- */
  const h = s => { hush(); main.innerHTML = s; window.scrollTo(0, 0); };
  function home() {
    h(`<div class="pp-home"><p class="pp-meta">${STAGE} · ${UNIT}</p>` + Object.entries(LESSONS).map(([id, L]) =>
      `<a class="pp-lesson" href="#${id}">${pic(L.pic, 120)}<span>${L.name}</span></a>`).join('') + '<a class="pp-link" href="#report">Teacher report</a></div>');
  }

  function lesson(id) {
    const L = LESSONS[id]; let qi = -1, tries = 0, hinted = false, busy = true, turn = 0, rec = [], redo = null, hand = null;
    h(`<div class="pp-start"><p class="pp-meta">${STAGE} · ${UNIT} · ${L.name}</p><button class="pp-play" type="button" aria-label="Start">▶</button></div>`);
    main.querySelector('.pp-play').onclick = async () => { const my = ++turn; show(); await say('Listen, and tap the picture.'); if (my === turn) prompt(); };

    const q = () => L.q[qi + 1], scored = () => qi >= 0;   // L.q[0] is the guided demo
    const list = () => redo || [...Array(L.q.length - 1).keys()];
    function show() {
      const Q = q(); tries = 0; hinted = false; busy = false; dropHand();
      const pos = list().indexOf(qi), dots = list().map((n, i) => `<i class="dot${i < pos ? ' done' : i === pos ? ' on' : ''}"></i>`).join('');
      const body = Q.kind === 'scene' ? `<div class="opts one">${scene(Q.scene, true, true)}</div>`
        : `<div class="opts" style="--n:${Q.opts.length}">` + Q.opts.map((o, i) => `<button class="opt" type="button" data-i="${i}" aria-label="picture ${i + 1}">${Q.kind === 'pos' ? scene(o) : pic(o)}</button>`).join('') + '</div>';
      main.innerHTML = `<div class="pp-q ${Q.kind}"><div class="bar"><div class="dots" aria-label="progress">${scored() ? dots : '<i class="dot demo"></i>'}</div>
        <button class="spk" type="button" aria-label="Listen again"><svg viewBox="0 0 48 48" width="46" height="46"><path d="M8 18h8l11-9v30l-11-9H8z" fill="#fff"/><path d="M32 16q6 8 0 16M37 11q11 13 0 26" stroke="#fff" stroke-width="4" fill="none" stroke-linecap="round"/></svg></button></div>${body}</div>`;
      main.querySelector('.spk').onclick = () => { if (!busy) { hush(); prompt(); } };
      main.querySelectorAll('.opt').forEach(b => b.onclick = () => tap(+b.dataset.i, b));
      main.querySelectorAll('.opts.one .pp-it').forEach(g => { g.onclick = () => tap(g.dataset.k, g); g.onkeydown = e => (e.key === 'Enter' || e.key === ' ') && tap(g.dataset.k, g); });
      if (Q.kind === 'act') main.querySelectorAll('.opt svg.art').forEach(s => s.pauseAnimations && (s.setCurrentTime(0), s.pauseAnimations()));
    }
    const target = () => { const Q = q(); return Q.kind === 'scene' ? main.querySelector(`.pp-it[data-k="${Q.a}"]`) : main.querySelectorAll('.opt')[Q.a]; };
    async function prompt() {
      const my = ++turn, Q = q();
      if (Q.kind === 'act') main.querySelectorAll('.opt svg.art').forEach(s => { if (!s.pauseAnimations) return; s.setCurrentTime(0); s.unpauseAnimations(); setTimeout(() => s.pauseAnimations(), 3200); });
      await say(Q.say);
      if (my === turn && (!scored() || hinted)) pointAt(target());
    }
    function pointAt(el) {
      dropHand(); if (!el) return;
      const r = el.getBoundingClientRect(), s = main.querySelector('.spk').getBoundingClientRect();
      hand = document.createElement('div'); hand.className = 'pp-hand'; hand.innerHTML = pic('pointhand', 96); document.body.append(hand);
      const at = (x, y) => hand.style.transform = `translate(${x - 48 + scrollX}px,${y - 11 + scrollY}px)`;
      at(s.left + s.width / 2, s.bottom); requestAnimationFrame(() => requestAnimationFrame(() => { hand.classList.add('go'); at(r.left + r.width / 2, r.top + r.height / 2); }));
    }
    function dropHand() { if (hand) hand.remove(); hand = null; }

    async function tap(i, el) {
      if (busy) return;   // one answer per tap: double taps and taps during feedback are ignored
      busy = true; const my = ++turn, Q = q(); hush(); dropHand();
      if (i === Q.a) {
        el.classList.add('yes'); target().classList.remove('hint');
        if (scored() && !redo) { rec.push({ n: qi + 1, prompt: Q.say, answer: Q.kind === 'pos' ? 'bag under the chair' : Q.kind === 'scene' ? Q.a : Q.opts[Q.a], got: tries === 0 ? 'first' : hinted ? 'hint' : 'retry', tries: tries + 1 }); save(id, rec); }
        await say(Q.yes, .8); if (my !== turn) return;
        await new Promise(r => setTimeout(r, 500)); if (my !== turn) return;
        return next();
      }
      tries++; el.classList.remove('no'); void el.getBoundingClientRect(); el.classList.add('no');
      await say('Listen again.', .8); if (my !== turn) return;
      if (tries >= 2 && !hinted) { hinted = true; target().classList.add('hint'); }
      busy = false; prompt();
    }
    function next() {
      const l = list(), at = l.indexOf(qi);
      if (qi < 0) { qi = l[0]; return show(), prompt(); }
      if (at < l.length - 1) { qi = l[at + 1]; return show(), prompt(); }
      end();
    }
    async function end() {
      const help = rec.filter(r => r.got !== 'first');
      main.innerHTML = `<div class="pp-end">${pic('chestopen', 220)}<div class="stars">${rec.map(r => `<i class="st ${r.got}"></i>`).join('')}</div>
        <div class="pp-endbtns">${help.length ? `<button class="pp-again" type="button" aria-label="Play the hard ones again">${help.map(r => pic(L.q[r.n].kind === 'scene' ? L.q[r.n].a : L.q[r.n].kind === 'pos' ? 'bag' : L.q[r.n].opts[L.q[r.n].a], 64)).join('')}<b>↻</b></button>` : ''}
        <a class="pp-home-btn" href="#" aria-label="All lessons">⌂</a></div></div>`;
      const b = main.querySelector('.pp-again'); if (b) b.onclick = () => { redo = help.map(r => r.n - 1); qi = redo[0]; show(); prompt(); };
      await say(help.length ? 'Well done! You did it! Let\'s play these again.' : 'Super! You found them all!', .8);
    }
  }

  function report() {
    const all = load(), col = { first: 'Correct first try', retry: 'Correct after another try', hint: 'Finished with a hint' };
    h(`<div class="pp-report"><h1>Teacher report</h1><p class="pp-meta">${STAGE} · ${UNIT} · Listen and tap the picture (saved on this device)</p>` + Object.entries(LESSONS).map(([id, L]) => {
      const r = all[id];
      if (!r) return `<section><h2>${L.name}</h2><p>Not played yet.</p></section>`;
      return `<section><h2>${L.name}</h2><p class="pp-meta">Last played ${new Date(r.at).toLocaleString('en-GB')} · ${r.items.length}/6 answered</p><div class="cols">` + Object.entries(col).map(([k, t]) => {
        const it = r.items.filter(x => x.got === k);
        return `<div class="col ${k}"><h3>${t} (${it.length})</h3><ul>${it.map(x => `<li>Q${x.n}. ${x.prompt} <small>→ ${x.answer}${x.tries > 1 ? `, ${x.tries} taps` : ''}</small></li>`).join('') || '<li class="none">—</li>'}</ul></div>`;
      }).join('') + '</div></section>';
    }).join('') + '<p><a class="pp-link" href="#">Back</a></p></div>');
  }

  const route = () => { const k = decodeURIComponent(location.hash.slice(1)); if (LESSONS[k]) lesson(k); else if (k === 'report') report(); else home(); };
  window.addEventListener('hashchange', route); route();
  window.CamPractice = { LESSONS };
})();
