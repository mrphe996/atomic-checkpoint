/* CamDay ESL Stage 1 practice: "listen and tap the picture". No reading, no typing: every answer is one tap on a picture.
   Pictures are Art ids (art1/art3/art-s1). Scenes are composed here from object ids, never drawn as one picture. */
(function () {
  const STAGE = 'Stage 1';
  const UNIT_OF = id => UNITS[id.split('.')[0]];
  const UNITS = { 1: 'Unit 1: Hello, School!', 2: 'Unit 2: My Family', 3: "Unit 3: Let's Play", 4: 'Unit 4: Colours and Clothes', 5: 'Unit 5: On the Farm', 6: 'Unit 6: Me and My Senses' };
  const P = (say, opts, a, yes) => ({ kind: 'pick', say, opts, a, yes });
  // pos: same objects in every option, only the position changes; icon = picture for the replay button, ans = report text
  const POS = (say, opts, a, yes, icon, ans) => ({ kind: 'pos', say, opts, a, yes, icon, ans });
  const SC = (say, bg, a, yes, scene) => ({ kind: 'scene', say, bg, a, yes, scene });
  const duckIn = [['toyduck', 124, 120, 110], ['box', 90, 120, 180]], duckOnBox = [['box', 90, 120, 180], ['toyduck', 124, 82, 110]];
  const duckOnTable = [['table', 60, 70, 240], ['toyduck', 196, 120, 96]], duckUnder = [['table', 60, 70, 240], ['toyduck', 196, 228, 96]];
  // kind: pick (cards) | act (same boy, two actions) | pos (same objects, only the position changes) | scene (tap inside one picture)
  const LESSONS = {
    '1.1': { name: 'Lesson 1.1: Hello, friends!', pic: 'hello', q: [
      P('Find the girl.', ['girl', 'boy'], 0, 'Yes! A girl.'),
      P('Find the boy.', ['girl', 'boy'], 1, 'Yes! A boy.'),
      P('Find the teacher.', ['teacher', 'boy'], 0, 'Yes! The teacher.'),
      { kind: 'act', say: 'Who is saying hello?', opts: ['benjump', 'benwave'], a: 1, yes: 'Yes! Hello!' },
      P('Find the friends.', ['boy', 'friend', 'teacher'], 1, 'Yes! Friends.'),
      P('Hello! I am a girl. Find me!', ['boy', 'teacher', 'girl'], 2, 'Yes! A girl.'),
      SC('Where is the teacher?', 'class', 'teacher', 'Yes! The teacher.', [['teacher', 186, 110, 170], ['boy', 4, 160, 140], ['girl', 104, 164, 136]]),
    ] },
    '1.2': { name: 'Lesson 1.2: My classroom', pic: 'pencil', q: [
      P('Find the book.', ['book', 'pencil'], 0, 'Yes! A book.'),
      P('Find the pencil.', ['ruler', 'pencil'], 1, 'Yes! A pencil.'),
      P('Find the bag.', ['bag', 'chair'], 0, 'Yes! A bag.'),
      P('I can see a crayon. Find the crayon.', ['pencil', 'crayon', 'ruler'], 1, 'Yes! A crayon.'),
      POS('The bag is under the chair.', [[['chair', 50, 0, 260], ['bag', 118, 21, 125]], [['chair', 50, 0, 260], ['bag', 136, 158, 92]]], 1, 'Yes! Under the chair.', 'bag', 'bag under the chair'),
      { kind: 'act', say: 'Who is drawing with a crayon?', opts: ['benread', 'bendraw'], a: 1, yes: 'Yes! He is drawing.' },
      SC('Where is the bag?', 'class', 'bag', 'Yes! The bag.', [['table', 116, 150, 170], ['book', 132, 132, 70], ['ruler', 222, 180, 60], ['chair', -4, 150, 150], ['bag', 268, 236, 96]]),
    ] },
    '2.1': { name: 'Lesson 2.1: My family', pic: 'mother', q: [
      P('Find the baby.', ['baby', 'father'], 0, 'Yes! The baby.'),
      P('Find the mother.', ['father', 'mother'], 1, 'Yes! The mother.'),
      P('Find the grandma.', ['grandma', 'sister'], 0, 'Yes! The grandma.'),
      P('This is my brother. Find my brother.', ['sister', 'baby', 'brother'], 2, 'Yes! My brother.'),
      P('Find the father.', ['father', 'grandma', 'mother'], 0, 'Yes! The father.'),
      P('This is my sister. Find my sister.', ['brother', 'sister', 'mother'], 1, 'Yes! My sister.'),
      SC('Where is the baby?', 'home', 'baby', 'Yes! The baby.', [['mother', 0, 118, 150], ['father', 96, 104, 164], ['grandma', 208, 118, 150], ['baby', 196, 262, 96]]),
    ] },
    '2.2': { name: 'Lesson 2.2: Food at home', pic: 'apple', q: [
      P('Find the apple.', ['apple', 'egg'], 0, 'Yes! An apple.'),
      P('Find the banana.', ['bread', 'banana'], 1, 'Yes! A banana.'),
      P('Find the milk.', ['milk', 'rice'], 0, 'Yes! Milk.'),
      P('I like eggs. Find the egg.', ['apple', 'bread', 'egg'], 2, 'Yes! An egg.'),
      P('Find the rice.', ['rice', 'milk', 'banana'], 0, 'Yes! Rice.'),
      P('I like bread. Find the bread.', ['banana', 'bread', 'apple'], 1, 'Yes! Bread.'),
      SC('Where is the banana?', 'home', 'banana', 'Yes! The banana.', [['table', 30, 120, 300], ['bread', 20, 232, 84], ['milk', 92, 236, 66], ['apple', 222, 252, 56], ['banana', 262, 236, 84]]),
    ] },
    '3.1': { name: 'Lesson 3.1: My toys', pic: 'ball', q: [
      P('Find the ball.', ['ball', 'car'], 0, 'Yes! A ball.'),
      P('Find the kite.', ['doll', 'kite'], 1, 'Yes! A kite.'),
      P('Find the teddy.', ['teddy', 'blocks'], 0, 'Yes! A teddy.'),
      P('Is it a car? Find the car.', ['ball', 'kite', 'car'], 2, 'Yes! It is a car.'),
      P('Find the doll.', ['teddy', 'doll', 'blocks'], 1, 'Yes! A doll.'),
      P('Find the blocks.', ['blocks', 'car', 'ball'], 0, 'Yes! Blocks.'),
      SC('Where is the kite?', 'home', 'kite', 'Yes! The kite.', [['kite', 24, 30, 120], ['bed', 190, 190, 170], ['teddy', 230, 168, 80], ['ball', 20, 270, 76], ['car', 96, 276, 90]]),
    ] },
    '3.2': { name: 'Lesson 3.2: Where is the duck?', pic: 'toyduck', q: [
      P('Find the box.', ['box', 'bed'], 0, 'Yes! A box.'),
      P('Find the bed.', ['table', 'bed'], 1, 'Yes! A bed.'),
      POS('The duck is in the box.', [duckIn, duckOnBox], 0, 'Yes! In the box.', 'box', 'duck in the box'),
      POS('The duck is under the table.', [duckOnTable, duckUnder], 1, 'Yes! Under the table.', 'table', 'duck under the table'),
      P('Find the table.', ['bed', 'box', 'table'], 2, 'Yes! A table.'),
      POS('The duck is on the box.', [duckIn, duckOnBox], 1, 'Yes! On the box.', 'box', 'duck on the box'),
      SC('Where is the duck?', 'home', 'toyduck', 'Yes! Under the table.', [['box', 0, 236, 110], ['table', 96, 150, 180], ['toyduck', 150, 282, 70], ['bed', 248, 220, 112]]),
    ] },
    '4.1': { name: 'Lesson 4.1: Colours', pic: 'red', q: [
      P('Find red.', ['red', 'blue'], 0, 'Yes! Red.'),
      P('Find yellow.', ['green', 'yellow'], 1, 'Yes! Yellow.'),
      P('Find blue.', ['blue', 'pink'], 0, 'Yes! Blue.'),
      P('It is green. Find green.', ['orange', 'green', 'red'], 1, 'Yes! Green.'),
      P('Find pink.', ['yellow', 'blue', 'pink'], 2, 'Yes! Pink.'),
      P('Find orange.', ['orange', 'pink', 'red'], 0, 'Yes! Orange.'),
      SC('Where is the green balloon?', 'park', 'green', 'Yes! Green.', [['red', 6, 70, 110], ['blue', 94, 30, 110], ['green', 176, 80, 110], ['yellow', 256, 34, 104]]),
    ] },
    '4.2': { name: 'Lesson 4.2: My clothes', pic: 'hat', q: [
      P('Find the hat.', ['hat', 'socks'], 0, 'Yes! A hat.'),
      P('Find the shoes.', ['coat', 'shoes'], 1, 'Yes! Shoes.'),
      P('Find the dress.', ['dress', 'tshirt'], 0, 'Yes! A dress.'),
      P('I am wearing a T-shirt. Find the T-shirt.', ['hat', 'socks', 'tshirt'], 2, 'Yes! A T-shirt.'),
      P('Find the socks.', ['coat', 'socks', 'shoes'], 1, 'Yes! Socks.'),
      P('Find the coat.', ['coat', 'dress', 'hat'], 0, 'Yes! A coat.'),
      SC('Where is the hat?', 'home', 'hat', 'Yes! The hat.', [['coat', 14, 60, 130], ['bed', 190, 190, 170], ['hat', 236, 210, 84], ['shoes', 30, 272, 90], ['socks', 120, 262, 80]]),
    ] },
    '5.1': { name: 'Lesson 5.1: Farm animals', pic: 'cow', q: [
      P('Find the cow.', ['cow', 'pig'], 0, 'Yes! A cow.'),
      P('Find the hen.', ['duck', 'hen'], 1, 'Yes! A hen.'),
      P('Find the sheep.', ['sheep', 'horse'], 0, 'Yes! A sheep.'),
      P("What is it? It's a pig. Find the pig.", ['horse', 'cow', 'pig'], 2, "Yes! It's a pig."),
      P('Find the horse.', ['sheep', 'horse', 'hen'], 1, 'Yes! A horse.'),
      P('Who says quack? Find the duck.', ['duck', 'hen', 'sheep'], 0, 'Yes! The duck.'),
      SC('Where is the sheep?', 'farm', 'sheep', 'Yes! The sheep.', [['cow', 0, 150, 140], ['hen', 136, 196, 80], ['sheep', 222, 150, 130], ['pig', 110, 256, 104]]),
    ] },
    '5.2': { name: 'Lesson 5.2: Animals can…', pic: 'swim', q: [
      P('Who is swimming?', ['swim', 'sleep'], 0, 'Yes! Swimming.'),
      P('Who is running?', ['eat', 'run'], 1, 'Yes! Running.'),
      P('Who is flying?', ['fly', 'jump'], 0, 'Yes! Flying.'),
      P('Who is sleeping?', ['eat', 'swim', 'sleep'], 2, 'Yes! Sleeping.'),
      P('Who is eating?', ['run', 'eat', 'fly'], 1, 'Yes! Eating.'),
      P('Who is jumping?', ['jump', 'swim', 'run'], 0, 'Yes! Jumping.'),
      SC('A duck can swim. Where is the duck?', 'farm', 'duck', 'Yes! The duck.', [['hen', 10, 180, 100], ['pig', 110, 170, 120], ['duck', 236, 250, 104]]),
    ] },
    '6.1': { name: 'Lesson 6.1: My body', pic: 'eyes', q: [
      P('Find the eyes.', ['eyes', 'feet'], 0, 'Yes! Eyes.'),
      P('Find the nose.', ['hands', 'nose'], 1, 'Yes! A nose.'),
      P('Find the ears.', ['ears', 'mouth'], 0, 'Yes! Ears.'),
      P('Clap your hands! Find the hands.', ['feet', 'nose', 'hands'], 2, 'Yes! Hands.'),
      P('Find the feet.', ['ears', 'feet', 'eyes'], 1, 'Yes! Feet.'),
      P('I eat with my mouth. Find the mouth.', ['mouth', 'nose', 'eyes'], 0, 'Yes! A mouth.'),
      P('I hear with my ears. Find the ears.', ['nose', 'hands', 'ears'], 2, 'Yes! Ears.'),
    ] },
    '6.2': { name: 'Lesson 6.2: Big and small', pic: 'big', q: [
      P('Which one is big?', ['big', 'small'], 0, 'Yes! Big.'),
      P('Which one is small?', ['big', 'small'], 1, 'Yes! Small.'),
      P('Which one is hot?', ['hot', 'cold'], 0, 'Yes! Hot.'),
      P('Which one is cold?', ['loud', 'hot', 'cold'], 2, 'Yes! Cold.'),
      P('Which one is loud?', ['quiet', 'loud', 'small'], 1, 'Yes! Loud.'),
      P('Which one is quiet?', ['quiet', 'big', 'loud'], 0, 'Yes! Quiet.'),
      SC('The elephant is big. Where is the elephant?', 'park', 'big', 'Yes! The elephant is big.', [['hot', 250, 20, 100], ['big', 10, 120, 190], ['small', 220, 250, 90]]),
    ] },
  };
  const main = document.getElementById('pp'), store = 'camday.s1.practice';
  const VIDEO = ((window.ATOMIC_CONFIG || {}).videoBase || '../media/mv/') + 'e1/';   // same lesson-videos bucket as the app

  /* ---------- voice: recorded clips in the Stage 1 guide voice (same voice as the Stage 1 videos), one file per line ---------- */
  const clip = t => '../media/practice/s21/' + t.toLowerCase().replace(/[^a-z]+/g, '-').replace(/^-|-$/g, '') + '.mp3';
  let now = null;
  const hush = () => { if (now) { now.pause(); now.onended = null; now = null; } };
  const say = t => new Promise(res => {
    hush(); let done = false; const fin = () => { if (!done) { done = true; res(); } };
    const a = now = new Audio(clip(t)); a.onended = a.onerror = fin;
    a.addEventListener('pause', fin);   // a newer line or a tap stopped this one
    setTimeout(fin, 3000 + t.length * 200);   // guard: a clip that never loads must not stall the turn
    a.play().catch(fin);
  });

  /* ---------- pictures ---------- */
  const pic = (id, size = 150) => Art.svg(id, size);
  // one square picture so it stays big in portrait and landscape; bg = classroom wall, floor, board and window
  const BG = {
    class: '<rect width="360" height="268" fill="#FFF1D6"/><rect y="264" width="360" height="96" fill="#E9D3AE"/><rect x="18" y="22" width="150" height="80" rx="6" fill="#2F6B4F" stroke="#222" stroke-width="3"/><rect x="250" y="26" width="84" height="64" rx="4" fill="#BFE3FF" stroke="#222" stroke-width="3"/><path d="M292 26v64M250 58h84" stroke="#222" stroke-width="3"/>',
    home: '<rect width="360" height="268" fill="#FDEBDD"/><rect y="264" width="360" height="96" fill="#D9B98F"/><rect x="250" y="26" width="84" height="64" rx="4" fill="#BFE3FF" stroke="#222" stroke-width="3"/><path d="M292 26v64M250 58h84" stroke="#222" stroke-width="3"/>',
    farm: '<rect width="360" height="210" fill="#CFEAFF"/><rect y="206" width="360" height="154" fill="#9BD47A"/><path d="M0 196h360M0 176h360M30 166v40M110 166v40M190 166v40M270 166v40M350 166v40" stroke="#8A5A3B" stroke-width="5"/>',
    park: '<rect width="360" height="250" fill="#CFEAFF"/><rect y="246" width="360" height="114" fill="#9BD47A"/>',
  };
  // one square picture so it stays big in portrait and landscape
  const scene = (items, bg, tappable) => `<svg class="pp-scene" viewBox="0 0 360 360" role="img" aria-label="picture">${bg ? BG[bg] || BG.class
    : '<rect width="360" height="360" fill="#fff"/><rect y="236" width="360" height="124" fill="#F1ECE2"/>'}`
    + items.map(([id, x, y, s]) => `<g class="pp-it" data-k="${id}"${tappable ? ` role="button" tabindex="0" aria-label="${id}"` : ''}><rect x="${x}" y="${y}" width="${s}" height="${s}" fill="transparent"/>${pic(id, s).replace('<svg ', `<svg x="${x}" y="${y}" `)}</g>`).join('') + '</svg>';

  /* ---------- report ---------- */
  const load = () => { try { return JSON.parse(localStorage.getItem(store)) || {}; } catch (e) { return {}; } };
  const save = (id, items) => { try { const all = load(); all[id] = { at: new Date().toISOString(), items }; localStorage.setItem(store, JSON.stringify(all)); } catch (e) { /* private mode: report stays on screen only */ } };

  /* ---------- screens ---------- */
  const h = s => { hush(); main.innerHTML = s; window.scrollTo(0, 0); };
  function home() {
    h(`<div class="pp-home"><p class="pp-meta">${STAGE} English</p>` + Object.entries(UNITS).map(([u, U]) => `<h2 class="pp-unit">${U}</h2>` + Object.entries(LESSONS).filter(([id]) => id.split('.')[0] === u).map(([id, L]) =>
      `<a class="pp-lesson" href="#${id}">${pic(L.pic, 96)}<span>${L.name}</span></a>`).join('')).join('') + '<a class="pp-link" href="#report">Teacher report</a></div>');
  }

  // a lesson = 1. Puddle's video, 2. the listen-and-tap practice (the video's end opens the practice)
  function steps(id) {
    const L = LESSONS[id], v = id.replace('.', '-');
    h(`<div class="pp-steps"><p class="pp-meta">${STAGE} · ${UNIT_OF(id)} · ${L.name}</p>
      <a class="pp-step" href="#${id}/video" aria-label="1. Watch the video"><b>1</b><img src="../media/mv/e1/${v}_poster.jpg" alt=""><i>▶</i></a>
      <a class="pp-step" href="#${id}/practice" aria-label="2. Listen and tap"><b>2</b>${pic(L.q[1].opts[L.q[1].a], 130)}${pic('pointhand', 90)}</a>
      <a class="pp-home-btn" href="#" aria-label="All lessons">⌂</a></div>`);
  }
  function video(id) {
    const v = id.replace('.', '-');
    h(`<div class="pp-video"><video controls playsinline autoplay preload="auto" poster="../media/mv/e1/${v}_poster.jpg" src="${VIDEO}${v}.mp4?v=${(window.ATOMIC_CONFIG || {}).release || 1}"></video>
      <div class="pp-endbtns"><a class="pp-home-btn" href="#${id}" aria-label="Back">←</a><a class="pp-next" href="#${id}/practice" aria-label="Practice">${pic('pointhand', 60)}</a></div></div>`);
    main.querySelector('video').onended = () => { location.hash = id + '/practice'; };
  }

  function lesson(id) {
    const L = LESSONS[id]; let qi = -1, tries = 0, hinted = false, busy = true, turn = 0, rec = [], redo = null, hand = null;
    h(`<div class="pp-start"><p class="pp-meta">${STAGE} · ${UNIT_OF(id)} · ${L.name}</p><button class="pp-play" type="button" aria-label="Start">▶</button></div>`);
    main.querySelector('.pp-play').onclick = async () => { const my = ++turn; show(); await say('Listen, and tap the picture.'); if (my === turn) prompt(); };

    const q = () => L.q[qi + 1], scored = () => qi >= 0;   // L.q[0] is the guided demo
    const list = () => redo || [...Array(L.q.length - 1).keys()];
    function show() {
      const Q = q(); tries = 0; hinted = false; busy = false; dropHand();
      const pos = list().indexOf(qi), dots = list().map((n, i) => `<i class="dot${i < pos ? ' done' : i === pos ? ' on' : ''}"></i>`).join('');
      const body = Q.kind === 'scene' ? `<div class="opts one">${scene(Q.scene, Q.bg, true)}</div>`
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
        if (scored() && !redo) { rec.push({ n: qi + 1, prompt: Q.say, answer: Q.kind === 'pos' ? Q.ans : Q.kind === 'scene' ? Q.a : Q.opts[Q.a], got: tries === 0 ? 'first' : hinted ? 'hint' : 'retry', tries: tries + 1 }); save(id, rec); }
        await say(Q.yes); if (my !== turn) return;
        await new Promise(r => setTimeout(r, 500)); if (my !== turn) return;
        return next();
      }
      tries++; el.classList.remove('no'); void el.getBoundingClientRect(); el.classList.add('no');
      await say('Listen again.'); if (my !== turn) return;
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
        <div class="pp-endbtns">${help.length ? `<button class="pp-again" type="button" aria-label="Play the hard ones again">${help.map(r => pic(L.q[r.n].kind === 'scene' ? L.q[r.n].a : L.q[r.n].kind === 'pos' ? L.q[r.n].icon : L.q[r.n].opts[L.q[r.n].a], 64)).join('')}<b>↻</b></button>` : ''}
        <a class="pp-home-btn" href="#" aria-label="All lessons">⌂</a></div></div>`;
      const b = main.querySelector('.pp-again'); if (b) b.onclick = () => { redo = help.map(r => r.n - 1); qi = redo[0]; show(); prompt(); };
      await say(help.length ? 'Well done! You did it! Let\'s play these again.' : 'Super! You found them all!');
    }
  }

  function report() {
    const all = load(), col = { first: 'Correct first try', retry: 'Correct after another try', hint: 'Finished with a hint' };
    h(`<div class="pp-report"><h1>Teacher report</h1><p class="pp-meta">${STAGE} English · Listen and tap the picture (saved on this device)</p>` + Object.entries(LESSONS).map(([id, L]) => {
      const r = all[id];
      if (!r) return `<section><h2>${L.name}</h2><p>Not played yet.</p></section>`;
      return `<section><h2>${UNIT_OF(id)} · ${L.name}</h2><p class="pp-meta">Last played ${new Date(r.at).toLocaleString('en-GB')} · ${r.items.length}/6 answered</p><div class="cols">` + Object.entries(col).map(([k, t]) => {
        const it = r.items.filter(x => x.got === k);
        return `<div class="col ${k}"><h3>${t} (${it.length})</h3><ul>${it.map(x => `<li>Q${x.n}. ${x.prompt} <small>→ ${x.answer}${x.tries > 1 ? `, ${x.tries} taps` : ''}</small></li>`).join('') || '<li class="none">—</li>'}</ul></div>`;
      }).join('') + '</div></section>';
    }).join('') + '<p><a class="pp-link" href="#">Back</a></p></div>');
  }

  const route = () => { const [k, part] = decodeURIComponent(location.hash.slice(1)).split('/');
    if (!LESSONS[k]) return k === 'report' ? report() : home();
    part === 'practice' ? lesson(k) : part === 'video' ? video(k) : steps(k); };
  window.addEventListener('hashchange', route); route();
  window.CamPractice = { LESSONS, scene };
})();
