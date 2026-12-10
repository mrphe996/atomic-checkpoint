/* CamDay sound effects – one player for every screen. Files: media/sfx/<name>.mp3 (made by tools/build-sfx.py).
   Sfx.play('dung') picks the version for the learner's age (…-nho Stages 1–3, …-lon Stages 7–9) and:
   - never plays while learning audio is on (a lesson video, a Listening track, a word, the story voice, speech) – it waits for it to end;
   - never plays while the microphone is recording;
   - drops a sound whose page or question has changed before it could play (Sfx.cancel() on every move);
   - lets a bigger moment win (journey > island > stars > summary > right/wrong);
   - is silent when the learner switched "Sound effects" off. Learning audio is never affected by that switch.
   Files load only when first needed and are cached; a file that has not loaded yet is simply skipped. */
window.Sfx = (function () {
  'use strict';
  // the library: name, situation, filter group, stages, default volume (0–1)
  const LIST = [
    ['dung', 'Right answer', 'Right/Wrong', '4–6', 0.8], ['dung-nho', 'Right answer', 'Right/Wrong', '1–3', 0.8], ['dung-lon', 'Right answer', 'Right/Wrong', '7–9', 0.6],
    ['sai', 'Wrong answer (a soft knock)', 'Right/Wrong', '4–6', 0.6], ['sai-nho', 'Wrong answer (a soft knock)', 'Right/Wrong', '1–3', 0.6], ['sai-lon', 'Wrong answer (a soft knock)', 'Right/Wrong', '7–9', 0.45],
    ['sua-dung', 'Right after a wrong try', 'Right/Wrong', '4–6', 0.8], ['sua-dung-nho', 'Right after a wrong try', 'Right/Wrong', '1–3', 0.8], ['sua-dung-lon', 'Right after a wrong try', 'Right/Wrong', '7–9', 0.6],
    ['buoc-giai', 'A maths working step is right', 'Steps', 'all', 0.5],
    ['ghep', 'A pair matched (word, picture, term)', 'Matching', 'all', 0.6], ['ghep-xong', 'The last pair – matching done', 'Matching', 'all', 0.7],
    ['xong-practice', 'Practice finished (summary)', 'Done', '1–6', 0.7], ['xong-practice-lon', 'Practice finished (summary)', 'Done', '7–9', 0.5],
    ['da-nop', 'Test or placement quiz saved', 'Done', 'all', 0.6], ['xong-unit-lon', 'Unit finished', 'Done', '7–9', 0.5],
    ['sao-1', '1 star', 'Stars', '1–6', 0.7], ['sao-2', '2 stars', 'Stars', '1–6', 0.7], ['sao-3', '3 stars', 'Stars', '1–6', 0.7],
    ['xong-dao-1', 'Island done – Whispering Forest', 'Journey', '1', 0.8], ['xong-dao-2', 'Island done – Deep Blue Reef', 'Journey', '2', 0.8], ['xong-dao-3', 'Island done – Crystal Mountains', 'Journey', '3', 0.8],
    ['xong-dao-4', 'Island done – Discovery Islands', 'Journey', '4', 0.8], ['xong-dao-5', 'Island done – Star Galaxy', 'Journey', '5', 0.8], ['xong-dao-6', 'Island done – Future City', 'Journey', '6', 0.8],
    ['xong-hanh-trinh', 'Whole journey finished (applause)', 'Journey', '1–6', 0.9], ['sao-hanh-trinh', 'Last stars + journey finished, mixed as one', 'Journey', '1–6', 0.9]
  ].map(([k, use, group, stages, vol]) => ({ k, use, group, stages, vol }));
  const BY = Object.fromEntries(LIST.map(x => [x.k, x]));
  const RANK = k => /hanh-trinh/.test(k) ? 5 : /^xong-dao/.test(k) ? 4 : /^sao-/.test(k) ? 3 : /^(xong|ghep-xong)/.test(k) ? 2 : 1;
  const log = [];   // every request and what became of it (the tests read this)

  /* ---------- the switch (per account on this device) ---------- */
  const who = () => { try { return (window.Core && Core.S && Core.S.me && Core.S.me.user.id) || 'guest'; } catch (e) { return 'guest'; } };
  const KEY = () => 'camday.sfx.' + who();
  // shortcut: remembered on this device per account, not in the database; move to the profile if learners switch devices often
  function enabled() { try { return localStorage.getItem(KEY()) !== 'off'; } catch (e) { return true; } }
  function set(on) { try { localStorage.setItem(KEY(), on ? 'on' : 'off'); } catch (e) { } if (!on) stop(); document.dispatchEvent(new CustomEvent('sfx-switch', { detail: on })); }

  /* ---------- is learning audio playing or the microphone on? ---------- */
  const media = new Set(), streams = new Set();
  try {   // every <audio>/<video> and new Audio() that plays is learning audio (the effects use Web Audio, not media elements)
    const P = HTMLMediaElement.prototype, play0 = P.play;
    P.play = function () { const m = this; media.add(m); const off = () => media.delete(m); m.addEventListener('pause', off, { once: true }); m.addEventListener('ended', off, { once: true }); m.addEventListener('error', off, { once: true }); return play0.apply(this, arguments); };
    const md = navigator.mediaDevices; if (md && md.getUserMedia) { const gum = md.getUserMedia.bind(md); md.getUserMedia = c => gum(c).then(s => { if (c && c.audio) streams.add(s); return s; }); }
  } catch (e) { }
  const micOn = () => { for (const s of streams) { if (s.getAudioTracks().some(t => t.readyState === 'live' && t.enabled)) return true; streams.delete(s); } return false; };
  const learning = () => { for (const m of media) if (m.paused || m.ended) media.delete(m); return [...media].some(m => !m.muted && m.volume > 0) || !!(window.speechSynthesis && speechSynthesis.speaking); };

  /* ---------- playing ---------- */
  let ac = null, epoch = 0, cur = null;   // cur = { src, k, gain }
  const ctx = () => { if (!ac) { const AC = window.AudioContext || window.webkitAudioContext; if (AC) ac = new AC(); } if (ac && ac.state === 'suspended') ac.resume().catch(() => { }); return ac; };
  const buf = {};
  function load(k) { if (!buf[k]) { const a = ctx(); if (!a) return Promise.reject(new Error('no audio')); buf[k] = fetch('media/sfx/' + k + '.mp3').then(r => { if (!r.ok) throw new Error('sfx ' + r.status); return r.arrayBuffer(); }).then(b => new Promise((res, rej) => a.decodeAudioData(b, res, rej))).catch(e => { delete buf[k]; throw e; }); } return buf[k]; }
  function level() { try { return Core.levelOf(Core.STAGE); } catch (e) { return 4; } }
  function pick(k, lv) { const age = lv <= 3 ? '-nho' : lv >= 7 ? '-lon' : ''; return age && BY[k + age] ? k + age : k; }
  function stop() { if (cur) { try { cur.src.stop(); } catch (e) { } cur = null; } }
  function cancel() { epoch++; }   // a page or question change: anything not yet started is dropped
  // play(name, { level, wait }) → a promise of 'played' | 'off' | 'dropped' | 'busy' | 'missing'
  function play(name, o) {
    o = o || {}; const k = o.exact ? name : pick(name, o.level || level()), e = epoch, rec = { k, at: Date.now(), out: 'waiting' }; log.push(rec); if (log.length > 200) log.shift();
    const done = out => { rec.out = out; return out; };
    if (!BY[k]) return Promise.resolve(done('missing'));
    if (!enabled() && !o.force) return Promise.resolve(done('off'));   // force: the admin library's preview
    if (cur && RANK(cur.k) > RANK(k)) return Promise.resolve(done('busy'));
    const a = ctx(); if (!a) return Promise.resolve(done('missing'));
    const t0 = Date.now(), wait = o.wait == null ? 4000 : o.wait;
    return load(k).then(b => new Promise(res => {
      const go = () => {
        if (e !== epoch && !o.keep) return res(done('dropped'));   // keep: a sound that belongs to the next page (a test saved, then its result)
        if (!enabled() && !o.force) return res(done('off'));
        if (micOn() || learning()) { if (Date.now() - t0 > wait) return res(done('dropped')); return setTimeout(go, 150); }
        if (cur && RANK(cur.k) > RANK(k)) return res(done('busy'));
        stop(); const src = a.createBufferSource(), g = a.createGain(); g.gain.value = BY[k].vol; src.buffer = b; src.connect(g); g.connect(a.destination);
        const me = { src, k }; cur = me; src.onended = () => { if (cur === me) cur = null; }; src.start(); rec.dur = b.duration; res(done('played'));
      };
      go();
    }), () => done('missing'));
  }
  // play and wait until it has finished, so a voice that follows does not talk over it
  const cue = (name, o) => { const n = log.length; return play(name, o).then(out => out === 'played' ? new Promise(r => setTimeout(() => r(out), Math.round(((log[log.length - 1] || {}).dur || 0) * 1000) + 60)) : out); };
  // play once per key, also across reloads (a test saved, a journey finished)
  function once(name, key, o) {
    const id = 'camday.sfx.once.' + who() + '.' + key; let seen = false; try { seen = !!localStorage.getItem(id); localStorage.setItem(id, '1'); } catch (e) { }
    if (seen) { log.push({ k: name, at: Date.now(), out: 'repeat' }); return Promise.resolve('repeat'); }
    return play(name, o);
  }
  // load the files a screen will need, while the learner works
  function warm(names) { if (!enabled()) return; names.forEach(n => load(pick(n, level())).catch(() => { })); }
  window.addEventListener('hashchange', cancel);   // a sound already playing may finish; nothing waiting plays on the new page
  return { LIST, play, cue, once, cancel, stop, warm, enabled, set, pick, log, busy: () => micOn() || learning(), playing: () => cur && cur.k };
})();
