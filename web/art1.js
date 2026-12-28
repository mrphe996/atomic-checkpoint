/* Camday drawn pictures for young learners (ESL Stage 1): our own flat drawings, thick dark outline, each with a small animation
   that acts out the word (the pencil writes, the book opens, mum waves). Art.svg(name, size) → <svg> markup; Art.has(name).
   Every picture is drawn in a 120×120 box. Animations stop for learners who ask for reduced motion. */
(function () {
  const K = (c = '#222', w = 3) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`, O = K(), o = K('#222', 2);
  const SKIN = ['#F6CFA8', '#D9A06E', '#9A6440'], HAIR = ['#3B2416', '#1F1A17', '#C98B2B', '#9C9C9C'];
  const CSS = `
.art{overflow:visible}.art *{transform-box:fill-box}.art :has(>animateTransform){transform-box:view-box}
@media (prefers-reduced-motion:reduce){.art *{animation:none!important}}
@keyframes artWave{0%,100%{transform:rotate(0)}25%{transform:rotate(-28deg)}75%{transform:rotate(12deg)}}
@keyframes artNod{0%,100%{transform:rotate(0)}50%{transform:rotate(6deg)}}
@keyframes artHop{0%,100%{transform:translateY(0)}40%{transform:translateY(-12px)}55%{transform:translateY(-12px)}}
@keyframes artRock{0%,100%{transform:rotate(-7deg)}50%{transform:rotate(7deg)}}
@keyframes artKnit{0%,100%{transform:rotate(-10deg)}50%{transform:rotate(14deg)}}
@keyframes artKick{0%,30%,100%{transform:rotate(0)}15%{transform:rotate(-30deg)}}
@keyframes artRoll{0%{transform:translateX(0) rotate(0)}35%{transform:translateX(26px) rotate(260deg)}70%,100%{transform:translateX(0) rotate(0)}}
@keyframes artWrite{0%{stroke-dashoffset:120}60%,100%{stroke-dashoffset:0}}
@keyframes artPen{0%{transform:translate(-88px,0)}60%,100%{transform:translate(0,0)}}
@keyframes artCray{0%{transform:translate(-60px,0)}60%,100%{transform:translate(0,0)}}
@keyframes artPage{0%,15%{transform:scaleX(1)}45%,70%{transform:scaleX(-1)}100%{transform:scaleX(1)}}
@keyframes artBounce{0%,100%{transform:translateY(0) scaleY(1)}30%{transform:translateY(-10px) scaleY(1.03)}60%{transform:translateY(0) scaleY(.94)}}
@keyframes artSwing{0%,100%{transform:rotate(-8deg)}50%{transform:rotate(8deg)}}
@keyframes artGrow{0%{transform:scaleX(0)}60%,100%{transform:scaleX(1)}}
@keyframes artZz{0%{opacity:0;transform:translate(0,0)}30%{opacity:1}100%{opacity:0;transform:translate(10px,-16px)}}
@keyframes artFloat{0%,100%{transform:translateY(0)}50%{transform:translateY(-10px)}}
@keyframes artBall{0%,100%{transform:translateY(0)}45%{transform:translateY(-46px)}90%{transform:translateY(0) scaleY(.85)}}
@keyframes artShadow{0%,100%{transform:scaleX(1)}45%{transform:scaleX(.55)}}
@keyframes artDrive{0%,100%{transform:translateX(-14px)}50%{transform:translateX(14px)}}
@keyframes artSpin{to{transform:rotate(360deg)}}
@keyframes artDrop{0%,20%{transform:translateY(-60px);opacity:0}45%,100%{transform:translateY(0);opacity:1}}
@keyframes artFill{0%,10%{transform:scaleY(.05)}60%,100%{transform:scaleY(1)}}
@keyframes artSteam{0%{transform:translateY(6px);opacity:0}40%{opacity:.9}100%{transform:translateY(-14px);opacity:0}}
@keyframes artWobble{0%,100%{transform:rotate(-6deg)}50%{transform:rotate(6deg)}}
@keyframes artPeck{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(28deg)}}
@keyframes artFlap{0%,100%{transform:scaleY(1)}50%{transform:scaleY(-.6)}}
@keyframes artClapL{0%,100%{transform:translateX(-10px) rotate(-10deg)}50%{transform:translateX(4px) rotate(0)}}
@keyframes artClapR{0%,100%{transform:translateX(10px) rotate(10deg)}50%{transform:translateX(-4px) rotate(0)}}
@keyframes artStepA{0%,100%{transform:translateY(0)}25%{transform:translateY(-12px)}50%{transform:translateY(0)}}
@keyframes artPeek{0%,30%,100%{transform:translateY(14px)}50%,80%{transform:translateY(0)}}
@keyframes artGrowBig{0%,100%{transform:scale(.75)}50%{transform:scale(1.05)}}
@keyframes artShrink{0%,100%{transform:scale(1)}50%{transform:scale(.7)}}
@keyframes artWave2{0%,100%{transform:translateX(0)}50%{transform:translateX(-10px)}}
@keyframes artFall{0%{transform:translateY(-20px);opacity:0}20%{opacity:1}100%{transform:translateY(60px);opacity:0}}
@keyframes artHit{0%,40%,100%{transform:rotate(0)}20%{transform:rotate(-26deg)}}
@keyframes artBoom{0%,15%{transform:scale(.6);opacity:0}25%{transform:scale(1);opacity:1}60%,100%{transform:scale(1.2);opacity:0}}
@keyframes artShine{0%,100%{opacity:.2}50%{opacity:1}}
@keyframes artRun{0%,100%{transform:rotate(-24deg)}50%{transform:rotate(24deg)}}
@keyframes artSlide{0%{transform:translateX(-30px)}100%{transform:translateX(30px)}}
@keyframes artTip{0%,60%,100%{transform:rotate(0)}75%{transform:rotate(-18deg)}}
@keyframes artChew{0%,100%{transform:scaleY(1)}50%{transform:scaleY(.4)}}
@keyframes artSpoon{0%,100%{transform:translate(0,0) rotate(0)}50%{transform:translate(-14px,-22px) rotate(-20deg)}}
@keyframes artBlink{0%,92%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}`;
  if (typeof document !== 'undefined' && !document.getElementById('artCss')) { const s = document.createElement('style'); s.id = 'artCss'; s.textContent = CSS; document.head.append(s); }
  const A = (name, dur, origin = '50% 50%', delay = 0, ease = 'ease-in-out') => `style="animation:${name} ${dur}s ${ease} ${delay}s infinite;transform-origin:${origin}"`;
  const an = (name, dur, extra = '') => `style="animation:${name} ${dur}s ease-in-out infinite${extra}"`;

  // a person: x = centre, h = height of the figure (feet at y 112); look = {skin, hair, style, top, bottom, dress}
  function person(p) {
    const s = p.h / 100, cx = 60, foot = 112, headR = 13 * s + 3, headY = foot - p.h + headR, bodyTop = headY + headR - 1, bodyH = 40 * s, legH = foot - bodyTop - bodyH;
    const skin = SKIN[p.skin || 0], hair = HAIR[p.hair || 0], top = p.top || '#4C8DF6', w = 26 * s + 6;
    const hairArt = {
      short: `<path ${O} fill="${hair}" d="M${cx - headR} ${headY}a${headR} ${headR} 0 0 1 ${2 * headR} 0c-6-4-12-5-${headR} -3c-${headR - 6} -2-12 0-${headR} 3z"/>`,
      long: `<path ${O} fill="${hair}" d="M${cx - headR - 3} ${headY + headR + 6}V${headY}a${headR + 3} ${headR + 3} 0 0 1 ${2 * headR + 6} 0V${headY + headR + 6}h-6V${headY + 2}c-8-6-${2 * headR - 14} -6-${2 * headR - 6} 0V${headY + headR + 6}z"/>`,
      bun: `<circle ${O} fill="${hair}" cx="${cx}" cy="${headY - headR - 3}" r="7"/><path ${O} fill="${hair}" d="M${cx - headR} ${headY}a${headR} ${headR} 0 0 1 ${2 * headR} 0c-8-5-${2 * headR - 8} -5-${2 * headR} 0z"/>`,
      tuft: `<path ${O} fill="${hair}" d="M${cx - 3} ${headY - headR + 1}q3-9 7-2"/>`,
      bunches: `<circle ${O} fill="${hair}" cx="${cx - headR - 2}" cy="${headY - 2}" r="6"/><circle ${O} fill="${hair}" cx="${cx + headR + 2}" cy="${headY - 2}" r="6"/><path ${O} fill="${hair}" d="M${cx - headR} ${headY}a${headR} ${headR} 0 0 1 ${2 * headR} 0c-8-5-${2 * headR - 8} -5-${2 * headR} 0z"/>`,
    }[p.style || 'short'];
    const face = `<g style="animation:artBlink 4s infinite;transform-origin:center"><circle fill="#222" cx="${cx - 4.5 * s - 1}" cy="${headY - 1}" r="1.8"/><circle fill="#222" cx="${cx + 4.5 * s + 1}" cy="${headY - 1}" r="1.8"/></g>
      <path ${o} fill="none" d="M${cx - 4} ${headY + 5}q4 3.5 8 0"/>${p.glasses ? `<g ${o} fill="none"><circle cx="${cx - 5}" cy="${headY - 1}" r="4"/><circle cx="${cx + 5}" cy="${headY - 1}" r="4"/><path d="M${cx - 1} ${headY - 1}h2"/></g>` : ''}`;
    const body = p.dress ? `<path ${O} fill="${top}" d="M${cx - w / 2 + 2} ${bodyTop}h${w - 4}l${6 * s + 2} ${bodyH + 4}h-${w + 12 * s}z"/>`
      : `<rect ${O} fill="${top}" x="${cx - w / 2}" y="${bodyTop}" width="${w}" height="${bodyH}" rx="6"/>`;
    const legs = `<path ${K(p.bottom || '#2F3B57', 6 * s + 2)} fill="none" d="M${cx - 6 * s} ${bodyTop + bodyH}V${foot - 3}M${cx + 6 * s} ${bodyTop + bodyH}V${foot - 3}"/>
      <path ${K('#222', 5)} fill="none" d="M${cx - 6 * s - 6} ${foot - 1}h9M${cx + 6 * s - 3} ${foot - 1}h9"/>`;
    const limb = d => `<path ${K('#222', 5 * s + 7)} fill="none" d="${d}"/><path ${K(skin, 5 * s + 2)} fill="none" d="${d}"/>`;
    const armL = limb(`M${cx - w / 2 + 3} ${bodyTop + 6}l-${8 * s + 3} ${bodyH * .7}`);
    const up = p.act === 'wave', dR = up ? `M${cx + w / 2 - 3} ${bodyTop + 6}l${9 * s + 4} -${bodyH * .6}` : `M${cx + w / 2 - 3} ${bodyTop + 6}l${8 * s + 3} ${bodyH * .7}`;
    const armR = `<g ${up ? `style="animation:artWave 1.4s ease-in-out infinite;transform-origin:0% 100%"` : ''}>${limb(dR)}</g>`;
    const head = `<g><circle ${O} fill="${skin}" cx="${cx}" cy="${headY}" r="${headR}"/>${hairArt}${face}</g>`;
    return `<g ${p.act === 'hop' ? an('artHop', 1.2) : ''}>${legs}${armL}${body}${armR}${head}${p.extra || ''}</g>`;
  }

  // a little duck: centre x, bottom y, scale k
  const duck = (x, y, k = 1) => `<g transform="translate(${x} ${y}) scale(${k})"><path ${K('#222', 3 / k)} fill="#FFD84D" d="M-22-14c0 14 10 14 22 14s24-2 24-14c-10 4-18 0-22-6-8 2-16 2-24 6z"/>
    <circle ${K('#222', 3 / k)} fill="#FFD84D" cx="10" cy="-26" r="10"/><path ${K('#222', 2 / k)} fill="#F28C28" d="M18-26l10 3-10 4z"/><circle fill="#222" cx="12" cy="-28" r="2"/><path ${K('#222', 2 / k)} fill="#F7C531" d="M-8-12c4 6 12 6 16 0z"/></g>`;
  const ART = {
    mother: () => person({ h: 96, skin: 1, hair: 0, style: 'long', top: '#E5484D', dress: true, act: 'wave' }),
    father: () => person({ h: 100, skin: 1, hair: 1, style: 'short', top: '#3E7BD6', bottom: '#4A4A4A', act: 'wave' }),
    sister: () => person({ h: 74, skin: 1, hair: 0, style: 'bunches', top: '#B26BD9', dress: true, act: 'hop' }),
    brother: () => `<g ${an('artNod', 1)}>${person({ h: 76, skin: 1, hair: 1, style: 'short', top: '#2EAD6B', bottom: '#2F3B57' })}</g>
      <g style="animation:artRoll 2.4s ease-in-out infinite"><circle ${O} fill="#fff" cx="86" cy="104" r="8"/><path ${o} fill="none" d="M80 99l6 5 6-5M86 104v8"/></g>`,
    grandma: () => person({ h: 88, skin: 1, hair: 3, style: 'bun', top: '#7C9C6B', dress: true, glasses: true,
      extra: `<circle ${O} fill="#F2A541" cx="60" cy="74" r="8"/><g style="animation:artKnit .9s ease-in-out infinite;transform-origin:50% 100%"><path ${K('#8A5A3B', 3)} d="M56 72l-12-16"/></g><g style="animation:artKnit .9s ease-in-out .45s infinite;transform-origin:50% 100%"><path ${K('#8A5A3B', 3)} d="M64 72l12-16"/></g>` }),
    baby: () => `<g style="animation:artRock 2.6s ease-in-out infinite;transform-origin:50% 100%"><path ${O} fill="#F6DFA6" d="M18 70h84q0 34-42 34T18 70z"/>
      <path ${O} fill="none" d="M30 104l-6 8M90 104l6 8"/><circle ${O} fill="${SKIN[1]}" cx="46" cy="62" r="12"/><path ${O} fill="#9FD3F2" d="M54 60h40q4 0 4 6v6H54z"/>
      <path ${o} fill="none" d="M41 62q2 2 4 0M48 62q2 2 4 0M44 67q2 1 4 0"/></g>
      <text x="74" y="40" font-family="sans-serif" font-weight="800" font-size="16" fill="#3E7BD6" style="animation:artZz 2s linear infinite">z</text>
      <text x="84" y="28" font-family="sans-serif" font-weight="800" font-size="12" fill="#3E7BD6" style="animation:artZz 2s linear .9s infinite">z</text>`,

    pencil: () => `<path ${K('#3E7BD6', 4)} fill="none" stroke-dasharray="130" d="M14 96q11-14 22 0t22 0 22 0 22 0" style="animation:artWrite 2.6s ease-in-out infinite"/>
      <g style="animation:artPen 2.6s ease-in-out infinite;transform-box:view-box"><g transform="translate(102 96) rotate(30)"><path ${O} fill="#F6DFA6" d="M0 0l-7-16h14z"/><path fill="#222" d="M0 0l-2.5-6h5z"/>
      <rect ${O} fill="#FFD84D" x="-7" y="-78" width="14" height="62"/><rect ${O} fill="#F49AC1" x="-7" y="-88" width="14" height="10" rx="3"/></g></g>`,
    book: () => `<path ${O} fill="#E5484D" d="M60 30L20 24v68l40 6z"/><path ${O} fill="#fff" d="M60 30l38-8v68l-38 8z"/>
      <path ${o} fill="none" d="M68 42l22-4M68 52l22-4M68 62l18-3"/>
      <path ${O} fill="#3E7BD6" d="M60 30l38-8v68l-38 8z" style="animation:artPage 3s ease-in-out infinite;transform-origin:0% 50%"/>`,
    bag: () => `<g style="animation:artBounce 1.6s ease-in-out infinite;transform-origin:50% 100%"><path ${O} fill="none" d="M42 40q0-20 18-20t18 20"/>
      <rect ${O} fill="#2EAD6B" x="28" y="38" width="64" height="66" rx="14"/><rect ${O} fill="#7FD3A4" x="38" y="66" width="44" height="26" rx="6"/>
      <path ${o} fill="none" d="M38 74h44"/><circle ${O} fill="#FFD84D" cx="60" cy="54" r="4"/></g>`,
    crayon: () => `<path ${K('#E5484D', 6)} fill="none" stroke-dasharray="160" d="M14 90l14-14 6 12 12-16 8 14 12-16 8 12" style="animation:artWrite 2.4s ease-in-out infinite"/>
      <g style="animation:artCray 2.4s ease-in-out infinite;transform-box:view-box"><g transform="translate(74 76) rotate(30)"><path ${O} fill="#E5484D" d="M0 0l-8-14h16z"/>
      <rect ${O} fill="#E5484D" x="-8" y="-68" width="16" height="54" rx="2"/><rect ${o} fill="#fff" x="-8" y="-52" width="16" height="16"/></g></g>`,
    ruler: () => `<rect ${O} fill="#FFD84D" x="12" y="54" width="96" height="24" rx="3"/>
      <path ${o} d="M22 54v10M32 54v6M42 54v10M52 54v6M62 54v10M72 54v6M82 54v10M92 54v6M102 54v10"/>
      <path ${K('#3E7BD6', 4)} fill="none" d="M14 40H106" style="animation:artGrow 2.4s ease-in-out infinite;transform-origin:0% 50%"/>`,
    // ---------- Unit 1: hello, people
    hello: () => person({ h: 84, skin: 1, hair: 0, style: 'bunches', top: '#F2A541', dress: true, act: 'wave' }) + `<g ${A('artFloat', 1.6)}><path ${O} fill="#fff" d="M74 14h38a6 6 0 0 1 6 6v18a6 6 0 0 1-6 6H92l-8 9v-9h-10a6 6 0 0 1-6-6V20a6 6 0 0 1 6-6z"/><text x="93" y="36" text-anchor="middle" font-family="sans-serif" font-weight="800" font-size="15" fill="#222">Hi!</text></g>`,
    goodbye: () => `<g ${A('artSlide', 3, '50% 50%', 0, 'linear')}>${person({ h: 80, skin: 2, hair: 1, style: 'short', top: '#3E7BD6', act: 'wave' })}<rect ${O} fill="#E5484D" x="36" y="56" width="14" height="22" rx="4"/></g><path ${o} fill="none" d="M8 114h104"/>`,
    boy: () => person({ h: 82, skin: 2, hair: 1, style: 'short', top: '#2EAD6B', bottom: '#3E7BD6', act: 'hop' }),
    girl: () => person({ h: 80, skin: 0, hair: 2, style: 'long', top: '#F49AC1', dress: true, act: 'hop' }),
    friend: () => `<g transform="translate(-24 0)" ${A('artWobble', 1.6, '50% 100%')}>${person({ h: 74, skin: 1, hair: 0, style: 'bunches', top: '#B26BD9', dress: true })}</g>
      <g transform="translate(24 0)" ${A('artWobble', 1.6, '50% 100%', .8)}>${person({ h: 76, skin: 2, hair: 1, style: 'short', top: '#F2A541' })}</g><path fill="#E5484D" d="M60 26c-4-6-12-2-8 4l8 7 8-7c4-6-4-10-8-4z"/>`,
    teacher: () => `<rect ${O} fill="#2E5E4E" x="4" y="14" width="56" height="40" rx="3"/><path ${K('#fff', 2)} fill="none" d="M12 28h20M12 38h30M12 46h14"/>
      <g transform="translate(20 0)">${person({ h: 96, skin: 0, hair: 2, style: 'bun', top: '#3E7BD6', dress: true, glasses: true, act: 'wave' })}</g>`,

    // ---------- Unit 2: food
    apple: () => `<g ${A('artBounce', 1.8, '50% 100%')}><path ${O} fill="#E5484D" d="M60 40c-10-8-38-8-38 24 0 26 18 42 38 32 20 10 38-6 38-32 0-32-28-32-38-24z"/>
      <path ${O} fill="none" d="M60 40c0-8 2-14 6-18"/><path ${O} fill="#2EAD6B" d="M66 26c8-8 18-6 20-2-6 6-14 6-20 2z"/><path fill="#fff" opacity=".7" ${A('artShine', 1.8)} d="M36 56c2-8 8-12 14-12-6 4-10 8-12 14z"/></g>`,
    banana: () => `<g ${A('artWobble', 1.6, '50% 80%')}><path ${O} fill="#FFD84D" d="M18 38c6 40 52 62 90 34-8 18-40 36-66 24C20 86 10 60 18 38z"/><path ${O} fill="#8A5A3B" d="M14 34l6-4 4 8-6 2z"/><path ${o} fill="none" d="M30 60c12 18 34 26 56 20"/></g>`,
    bread: () => `<path ${O} fill="#E0A85A" d="M16 64c0-30 88-30 88 0v34H16z"/><path ${O} fill="#F6DFA6" d="M24 70h72v26H24z"/><path ${o} fill="none" d="M40 52l6-8M58 50l6-8M76 52l6-8"/>
      ${[40, 60, 80].map((x, i) => `<path ${K('#9C9C9C', 3)} fill="none" d="M${x} 30q-5-7 0-14" ${A('artSteam', 2, '50% 50%', i * .6)}/>`).join('')}`,
    milk: () => `<path ${O} fill="#fff" d="M38 22h44l-6 82H44z"/><g ${A('artFill', 3, '50% 100%')}><path fill="#EAF4FF" d="M41 50h38l-4 52H45z"/></g><path ${O} fill="none" d="M38 22h44l-6 82H44z"/>
      <path ${K('#3E7BD6', 3)} fill="none" d="M84 30q14 0 16 12"/>`,
    egg: () => `<path ${O} fill="#F6DFA6" d="M30 108h60l-6-14H36z"/><g ${A('artWobble', 1.2, '50% 100%')}><ellipse ${O} fill="#FFF7EA" cx="60" cy="62" rx="24" ry="32"/><path fill="#fff" d="M48 46c4-8 10-10 14-10-6 4-10 8-12 14z"/></g>`,
    rice: () => `<path ${O} fill="#fff" d="M30 60c4-14 56-14 60 0z"/>${[40, 52, 64, 76, 46, 58, 70].map((x, i) => `<ellipse fill="#F2EBDD" stroke="#222" stroke-width="1" cx="${x}" cy="${i < 4 ? 54 : 48}" rx="5" ry="3"/>`).join('')}
      <path ${O} fill="#3E7BD6" d="M18 60h84q-4 34-42 34T18 60z"/><path ${K('#fff', 2)} fill="none" d="M30 72h60"/>
      <g ${A('artSpoon', 2, '80% 80%')}><path ${K('#8A5A3B', 4)} d="M84 46l26-26M90 50l26-24"/></g>${[44, 64].map((x, i) => `<path ${K('#9C9C9C', 3)} fill="none" d="M${x} 36q-5-7 0-14" ${A('artSteam', 2, '50% 50%', i * .9)}/>`).join('')}`,

    // ---------- Unit 3: toys, in / on / under
    ball: () => `<ellipse fill="#000" opacity=".15" cx="60" cy="108" rx="22" ry="5" ${A('artShadow', 1.2, '50% 50%', 0, 'cubic-bezier(.4,0,.6,1)')}/>
      <g ${A('artBall', 1.2, '50% 100%', 0, 'cubic-bezier(.4,0,.6,1)')}><circle ${O} fill="#E5484D" cx="60" cy="82" r="24"/><path ${O} fill="#FFD84D" d="M36 82a24 24 0 0 0 48 0z"/><path ${O} fill="none" d="M60 58v48"/></g>`,
    kite: () => `<g ${A('artWobble', 2, '50% 100%')}><path ${O} fill="#E5484D" d="M70 8l26 26-26 34-26-34z"/><path ${O} fill="#FFD84D" d="M70 8v60M44 34h52"/>
      <path ${o} fill="none" d="M70 68q-6 14 4 22t-2 20"/><path fill="#3E7BD6" d="M66 84l8 2-6 4zM70 96l8 2-6 4z"/></g><path ${K('#888', 2)} fill="none" d="M70 68Q40 90 18 112"/><circle ${O} fill="${SKIN[1]}" cx="16" cy="112" r="5"/>`,
    doll: () => `<g ${A('artWobble', 1.8, '50% 100%')}>${person({ h: 80, skin: 0, hair: 2, style: 'bunches', top: '#F49AC1', dress: true, act: 'wave' })}</g>`,
    car: () => `<g ${A('artDrive', 2.4)}><path ${O} fill="#3E7BD6" d="M14 82V66l12-4 12-18h40l14 18 14 4v16z"/><path ${O} fill="#BFE8FF" d="M44 48h14v14H34zM64 48h12l10 14H64z"/>
      ${[36, 86].map(x => `<g ${A('artSpin', .8, '50% 50%', 0, 'linear')}><circle ${O} fill="#333" cx="${x}" cy="84" r="11"/><circle fill="#ccc" cx="${x}" cy="84" r="4"/><path ${K('#ccc', 2)} d="M${x} 75v18"/></g>`).join('')}</g>
      <path ${o} fill="none" d="M6 98h108"/>`,
    teddy: () => `<circle ${O} fill="#C98B2B" cx="38" cy="26" r="10"/><circle ${O} fill="#C98B2B" cx="82" cy="26" r="10"/><ellipse ${O} fill="#C98B2B" cx="60" cy="86" rx="28" ry="26"/>
      <circle ${O} fill="#C98B2B" cx="60" cy="44" r="24"/><ellipse fill="#F6DFA6" cx="60" cy="52" rx="10" ry="8"/><circle fill="#222" cx="60" cy="48" r="3"/><circle fill="#222" cx="51" cy="40" r="2.5"/><circle fill="#222" cx="69" cy="40" r="2.5"/>
      <g ${A('artWave', 1.4, '0% 100%')}><path ${O} fill="#C98B2B" d="M87 78A8 14 30 1 1 101 54A8 14 30 1 1 87 78z"/></g><ellipse ${O} fill="#C98B2B" cx="28" cy="80" rx="8" ry="14"/><ellipse fill="#F6DFA6" cx="60" cy="90" rx="14" ry="12"/>`,
    blocks: () => `<rect ${O} fill="#E5484D" x="18" y="82" width="28" height="28"/><rect ${O} fill="#3E7BD6" x="46" y="82" width="28" height="28"/><rect ${O} fill="#2EAD6B" x="74" y="82" width="28" height="28"/>
      <rect ${O} fill="#FFD84D" x="32" y="54" width="28" height="28"/><rect ${O} fill="#F49AC1" x="60" y="54" width="28" height="28"/><g ${A('artDrop', 2.4)}><rect ${O} fill="#B26BD9" x="46" y="26" width="28" height="28"/></g>
      <text x="32" y="102" font-family="sans-serif" font-weight="800" font-size="16" fill="#fff">A</text><text x="60" y="102" font-family="sans-serif" font-weight="800" font-size="16" fill="#fff">B</text><text x="88" y="102" font-family="sans-serif" font-weight="800" font-size="16" fill="#fff">C</text>`,
    box: () => `<path ${O} fill="#E0A85A" d="M24 54h72v52H24z"/><path ${O} fill="#C98B2B" d="M24 54l-12-14h72l12 14z"/><g ${A('artTip', 2.4, '100% 100%')}><path ${O} fill="#F2C58A" d="M96 54l12-18H40l-16 18z" opacity=".001"/><path ${O} fill="#F2C58A" d="M96 54l14-16-14-10-14 26z"/></g>
      <path ${o} fill="none" d="M44 72h32"/>`,
    in: () => `<g ${A('artPeek', 2.4)}>${duck(60, 62, .9)}</g><path ${O} fill="#E0A85A" d="M24 64h72v44H24z"/><path ${O} fill="#C98B2B" d="M24 64l-10-12h92l-10 12z"/>`,
    on: () => `<path ${O} fill="#E0A85A" d="M24 70h72v40H24z"/><g ${A('artBounce', 1.4, '50% 100%')}>${duck(60, 69, .9)}</g>`,
    under: () => `<path ${O} fill="#C98B2B" d="M10 46h100v10H10z"/><path ${O} fill="none" d="M20 56v54M100 56v54"/><g ${A('artWave2', 2)}>${duck(60, 96, .8)}</g>`,
    bed: () => `<path ${O} fill="#8A5A3B" d="M10 50v56M110 70v36M10 90h100"/><path ${O} fill="#fff" d="M16 62h22v18H16z"/><g ${A('artChew', 3, '50% 100%')}><path ${O} fill="#3E7BD6" d="M38 72h66v18H38z"/></g>
      <circle ${O} fill="${SKIN[1]}" cx="30" cy="66" r="9"/><text x="44" y="46" font-family="sans-serif" font-weight="800" font-size="16" fill="#3E7BD6" style="animation:artZz 2s linear infinite">z</text>`,
    table: () => `<path ${O} fill="#C98B2B" d="M10 58h100v10H10z"/><path ${O} fill="none" d="M20 68v42M100 68v42"/><path ${O} fill="#fff" d="M48 40h20v18H48z"/><path ${O} fill="none" d="M68 44q8 0 8 6t-8 6"/>
      ${[52, 62].map((x, i) => `<path ${K('#9C9C9C', 3)} fill="none" d="M${x} 32q-4-6 0-12" ${A('artSteam', 2, '50% 50%', i * .8)}/>`).join('')}`,

    // ---------- Unit 4: colours (a balloon of the colour, with a paint splash) and clothes
    ...Object.fromEntries([['red', '#E5484D'], ['blue', '#3E7BD6'], ['yellow', '#FFD84D'], ['green', '#2EAD6B'], ['pink', '#F49AC1']].map(([n, c]) => [n, () =>
      `<path ${o} fill="none" d="M60 74q-6 14 2 22t-4 18"/><g ${A('artFloat', 2)}><path ${O} fill="${c}" d="M60 8c20 0 30 16 30 32 0 20-16 34-30 34S30 60 30 40C30 24 40 8 60 8z"/><path ${O} fill="${c}" d="M56 74h8l-4 6z"/>
       <path fill="#fff" opacity=".6" d="M42 30c2-8 8-12 14-12-6 4-10 8-12 14z"/></g><g ${A('artGrowBig', 2)}><path ${O} fill="${c}" d="M78 96c4-8 14-8 18-2 6-2 12 4 8 10 4 6-4 12-10 8-6 6-16 2-14-6-6-2-6-10-2-10z"/></g>`])),
    hat: () => `<g ${A('artTip', 2.2, '30% 100%')}><path ${O} fill="#E5484D" d="M30 70c0-36 60-36 60 0z"/><path ${O} fill="#FFD84D" d="M30 64h60v8H30z"/><path ${O} fill="#E5484D" d="M14 76h92q0 8-46 8T14 76z"/></g>`,
    shoes: () => `<g ${A('artStepA', 1.2, '50% 100%')}><path ${O} fill="#E5484D" d="M10 92V70h18q4 12 24 14v8z"/><path ${K('#fff', 2)} fill="none" d="M20 74l6 4M22 70l6 4"/></g>
      <g ${A('artStepA', 1.2, '50% 100%', .6)}><path ${O} fill="#E5484D" d="M62 106V84h18q4 12 24 14v8z"/><path ${K('#fff', 2)} fill="none" d="M72 88l6 4M74 84l6 4"/></g>`,
    dress: () => `<g ${A('artWobble', 1.8, '50% 0%')}><path ${O} fill="#B26BD9" d="M44 16l6 10h20l6-10 8 6-8 24 22 60H22l22-60-8-24z"/><path ${K('#F49AC1', 4)} fill="none" d="M34 88h52"/><circle fill="#fff" cx="60" cy="40" r="3"/></g>`,
    tshirt: () => `<path ${o} fill="none" d="M4 18h112"/><g ${A('artWobble', 1.6, '50% 0%')}><path ${O} fill="#2EAD6B" d="M42 20l8 8h20l8-8 22 12-8 16-10-4v58H38V44l-10 4-8-16z"/><path ${K('#fff', 3)} fill="none" d="M48 62h24"/></g>`,
    socks: () => `<path ${o} fill="none" d="M4 18h112"/>${[[38, '#3E7BD6', 0], [82, '#E5484D', .5]].map(([x, c, d]) => `<g ${A('artWobble', 1.4, '50% 0%', d)}><path ${O} fill="${c}" d="M${x - 10} 18h20v54l14 12q6 10-6 16-6 2-12-4l-16-16z"/><path ${K('#fff', 3)} fill="none" d="M${x - 10} 30h20"/></g>`).join('')}`,
    coat: () => `<g ${A('artWobble', 2, '50% 0%')}><path ${O} fill="#8A5A3B" d="M40 14l20 14 20-14 18 10 6 76H82l-4-30v44H42V70l-4 30H16l6-76z"/><path ${O} fill="none" d="M60 28v86"/>${[48, 64, 80].map(y => `<circle fill="#FFD84D" stroke="#222" stroke-width="1.5" cx="66" cy="${y}" r="3.5"/>`).join('')}</g>
      ${[0, 1, 2].map(i => `<path fill="#9FD3F2" d="M${20 + i * 40} 6l3 6-6 0z" ${A('artFall', 2.4, '50% 50%', i * .7, 'linear')}/>`).join('')}`,

    // ---------- Unit 5: farm animals and what they can do
    cow: () => `<path ${O} fill="#fff" d="M22 50h62v34H22z"/><path fill="#222" d="M34 54c8 0 10 10 2 14-6 2-10-6-2-14zM62 66c6 0 8 8 2 10-6 0-8-8-2-10z"/><path ${O} fill="none" d="M28 84v20M42 84v20M66 84v20M80 84v20"/>
      <g ${A('artWobble', 1.2, '0% 0%')}><path ${O} fill="none" d="M22 54q-14 6-10 26"/></g><g ${A('artNod', 1.6, '0% 100%')}><path ${O} fill="#fff" d="M84 40h20q10 0 10 14v10q0 10-12 10H86z"/>
      <ellipse ${O} fill="#F49AC1" cx="102" cy="68" rx="12" ry="8"/><circle fill="#222" cx="96" cy="50" r="2.5"/><path ${O} fill="#F6DFA6" d="M86 40l-6-10M104 40l4-10"/></g>`,
    hen: () => `<path ${K('#F28C28', 3)} fill="none" d="M52 92v16M66 92v16"/><path ${O} fill="#fff" d="M30 70c0-24 40-30 50-6 4 14-8 30-26 30-14 0-24-10-24-24z"/><path ${O} fill="#E5E5E5" d="M40 70q12-12 28-2q-2 16-18 15q-9-2-10-13z"/><path ${O} fill="#E5E5E5" d="M28 62c-10-6-12-16-8-22 6 6 10 14 8 22z"/>
      <g ${A('artPeck', 1.4, '20% 100%')}><circle ${O} fill="#fff" cx="82" cy="46" r="14"/><path ${O} fill="#E5484D" d="M76 34q4-10 8-2 4-8 8 2z"/><path ${O} fill="#F2A541" d="M96 44l10 4-10 4z"/><circle fill="#222" cx="86" cy="44" r="2.5"/><path fill="#E5484D" d="M94 54q2 8-4 8z"/></g>`,
    duck: () => `<path ${K('#3E7BD6', 3)} fill="none" d="M8 100q12-8 24 0t24 0 24 0 24 0" ${A('artWave2', 2)}/><g ${A('artFloat', 1.8)}>${duck(60, 80, 1.3)}</g>`,
    sheep: () => `<g ${A('artHop', 1.4)}><path ${O} fill="none" d="M40 86v18M52 88v16M70 88v16M82 86v18"/>${[[40, 60], [56, 52], [72, 56], [84, 66], [70, 76], [52, 78], [38, 72]].map(([x, y]) => `<circle ${O} fill="#fff" cx="${x}" cy="${y}" r="14"/>`).join('')}
      <ellipse fill="#fff" cx="60" cy="66" rx="26" ry="14"/><ellipse ${O} fill="#555" cx="98" cy="56" rx="11" ry="14"/><circle fill="#fff" cx="102" cy="52" r="2.5"/><path ${O} fill="#555" d="M90 48l-8-6"/></g>`,
    pig: () => `<path ${O} fill="none" d="M38 86v18M52 88v16M70 88v16M84 86v18"/><ellipse ${O} fill="#F49AC1" cx="60" cy="70" rx="34" ry="22"/><g ${A('artWobble', .8, '100% 50%')}><path ${O} fill="none" d="M26 66c-10-2-10-12-2-12s4 10-4 6"/></g>
      <g ${A('artNod', 1.2, '0% 50%')}><circle ${O} fill="#F49AC1" cx="94" cy="58" r="16"/><ellipse ${O} fill="#F7B6D3" cx="106" cy="62" rx="7" ry="6"/><circle fill="#222" cx="104" cy="61" r="1.5"/><circle fill="#222" cx="108" cy="61" r="1.5"/><circle fill="#222" cx="92" cy="52" r="2.5"/><path ${O} fill="#F49AC1" d="M84 44l-2-10 10 6z"/></g>`,
    horse: () => `<g ${A('artHop', .9)}><path ${O} fill="#8A5A3B" d="M20 54h60v28H20z"/><g ${A('artRun', .9, '50% 0%')}><path ${K('#222', 9)} d="M28 82v24"/><path ${K('#8A5A3B', 5)} d="M28 82v24"/></g><g ${A('artRun', .9, '50% 0%', .45)}><path ${K('#222', 9)} d="M72 82v24"/><path ${K('#8A5A3B', 5)} d="M72 82v24"/></g>
      <path ${O} fill="#8A5A3B" d="M72 56l14-30h14l8 14-6 6-10-4-8 22z"/><path ${O} fill="#3B2416" d="M84 26l-10 26 6 0 10-24zM20 58q-14 4-12 24"/><circle fill="#222" cx="98" cy="32" r="2.5"/></g>`,
    run: () => `<g ${A('artDrive', 1)}><circle ${O} fill="${SKIN[1]}" cx="64" cy="24" r="12"/><path ${O} fill="${HAIR[1]}" d="M52 22a12 12 0 0 1 24 0c-8-4-16-4-24 0z"/><rect ${O} fill="#E5484D" x="52" y="36" width="22" height="30" rx="6" transform="rotate(10 63 51)"/>
      <g ${A('artRun', .5, '50% 0%')}><path ${K('#222', 9)} d="M60 64l-10 22-10 6"/><path ${K('#2F3B57', 5)} d="M60 64l-10 22-10 6"/></g><g ${A('artRun', .5, '50% 0%', .25)}><path ${K('#222', 9)} d="M64 64l12 18 12 0"/><path ${K('#2F3B57', 5)} d="M64 64l12 18 12 0"/></g>
      <g ${A('artRun', .5, '50% 0%', .25)}><path ${K('#222', 8)} d="M54 42l-14 12"/><path ${K(SKIN[1], 4)} d="M54 42l-14 12"/></g><g ${A('artRun', .5, '50% 0%')}><path ${K('#222', 8)} d="M70 44l14 8"/><path ${K(SKIN[1], 4)} d="M70 44l14 8"/></g></g>
      <path ${K('#9C9C9C', 3)} fill="none" d="M10 50h18M14 62h14M8 74h16"/>`,
    jump: () => `<ellipse fill="#000" opacity=".15" cx="60" cy="110" rx="20" ry="4" ${A('artShadow', 1.2)}/><g ${A('artBall', 1.2, '50% 100%')}>${person({ h: 70, skin: 1, hair: 2, style: 'bunches', top: '#2EAD6B', dress: true, act: 'wave' })}</g>`,
    swim: () => `<g ${A('artDrive', 2.4)}><circle ${O} fill="${SKIN[1]}" cx="70" cy="62" r="11"/><path ${O} fill="#E5484D" d="M58 58a12 12 0 0 1 24 0z"/><g ${A('artRun', .8, '100% 50%')}><path ${K('#222', 8)} d="M60 70l-22-8"/><path ${K(SKIN[1], 4)} d="M60 70l-22-8"/></g></g>
      <path ${O} fill="#7FC8F8" d="M0 72q10-8 20 0t20 0 20 0 20 0 20 0 20 0v48H0z"/><path ${K('#fff', 3)} fill="none" d="M10 90q8-6 16 0M60 98q8-6 16 0" ${A('artWave2', 2)}/>`,
    fly: () => `<g ${A('artFloat', 1.2)}><ellipse ${O} fill="#3E7BD6" cx="60" cy="64" rx="24" ry="16"/><circle ${O} fill="#3E7BD6" cx="84" cy="52" r="11"/><path ${O} fill="#FFD84D" d="M94 50l10 3-10 4z"/><circle fill="#fff" cx="86" cy="50" r="3"/><circle fill="#222" cx="87" cy="50" r="1.5"/>
      <path ${O} fill="#3E7BD6" d="M38 62l-16-6 4 12z"/><g ${A('artFlap', .5, '50% 100%')}><path ${O} fill="#7FB0F2" d="M50 60c-6-24 10-38 22-40-2 16-8 30-12 40z"/></g></g>
      <path ${K('#fff', 3)} fill="#EAF4FF" d="M10 100q4-10 14-6 4-8 14-2 10-2 10 8H10z" ${A('artDrive', 4)}/>`,
    eat: () => `${person({ h: 92, skin: 1, hair: 0, style: 'short', top: '#F2A541' })}<g ${A('artSpoon', 1.4, '100% 100%')}><path ${K('#9C9C9C', 4)} d="M78 66l14 20"/><ellipse ${O} fill="#ccc" cx="76" cy="62" rx="6" ry="4"/></g>
      <path ${O} fill="#fff" d="M78 96h34q-2 14-17 14T78 96z"/>`,
    sleep: () => `<path ${O} fill="#8A5A3B" d="M10 56v54M110 76v34M10 96h100"/><path ${O} fill="#fff" d="M16 66h24v18H16z"/><circle ${O} fill="${SKIN[0]}" cx="32" cy="70" r="11"/><path ${o} fill="none" d="M27 70q2 2 4 0M34 70q2 2 4 0"/>
      <g ${A('artChew', 3, '50% 100%')}><path ${O} fill="#B26BD9" d="M40 76h66v20H40z"/></g><path ${O} fill="#FFD84D" d="M90 14a14 14 0 1 0 12 22a12 12 0 0 1-12-22z"/>
      <text x="48" y="54" font-family="sans-serif" font-weight="800" font-size="18" fill="#3E7BD6" style="animation:artZz 2s linear infinite">z</text><text x="58" y="42" font-family="sans-serif" font-weight="800" font-size="13" fill="#3E7BD6" style="animation:artZz 2s linear .9s infinite">z</text>`,

    // ---------- Unit 6: my body and describing words
    eyes: () => `<circle ${O} fill="${SKIN[1]}" cx="60" cy="60" r="48"/>${[40, 80].map(x => `<g ${A('artBlink', 2.4)}><ellipse ${O} fill="#fff" cx="${x}" cy="56" rx="14" ry="16"/><g ${A('artWave2', 2.4)}><circle fill="#3B2416" cx="${x}" cy="58" r="7"/><circle fill="#fff" cx="${x + 2}" cy="55" r="2.5"/></g></g>`).join('')}
      <path ${O} fill="none" d="M44 86q16 12 32 0"/>`,
    ears: () => `<circle ${O} fill="${SKIN[1]}" cx="54" cy="60" r="38"/><path ${O} fill="${SKIN[1]}" d="M88 44q16-4 16 16t-16 16z"/><path ${o} fill="none" d="M92 52q6 2 4 10"/><circle fill="#222" cx="44" cy="52" r="3"/><circle fill="#222" cx="64" cy="52" r="3"/><path ${o} fill="none" d="M46 74q8 6 16 0"/>
      ${[0, 1, 2].map(i => `<path ${K('#3E7BD6', 3)} fill="none" d="M${108 + i * 6} ${48 - i * 4}q8 12 0 24" ${A('artShine', 1.2, '50% 50%', i * .25)}/>`).join('')}`,
    nose: () => `<circle ${O} fill="${SKIN[1]}" cx="60" cy="60" r="46"/><circle fill="#222" cx="44" cy="44" r="3.5"/><circle fill="#222" cx="76" cy="44" r="3.5"/><g ${A('artGrowBig', 1.2)}><path ${O} fill="#E8A77A" d="M60 46q-12 22-6 30q6 4 12 0q6-8-6-30z"/></g>
      <path ${o} fill="none" d="M46 90q14 8 28 0"/>${[0, 1].map(i => `<path ${K('#2EAD6B', 3)} fill="none" d="M${12 + i * 10} 110q-6-8 0-14t0-14" ${A('artSteam', 1.8, '50% 50%', i * .6)}/>`).join('')}`,
    mouth: () => `<circle ${O} fill="${SKIN[1]}" cx="60" cy="60" r="48"/><circle fill="#222" cx="44" cy="44" r="3.5"/><circle fill="#222" cx="76" cy="44" r="3.5"/>
      <g ${A('artChew', .8, '50% 30%')}><path ${O} fill="#7A2E2E" d="M38 70q22 30 44 0z"/><path fill="#E5484D" d="M48 82q12 8 24 0q-12-6-24 0z"/></g>`,
    hands: () => `${[['L', 36], ['R', 84]].map(([d, x]) => `<g ${A('artClap' + d, .6)}><path ${O} fill="${SKIN[1]}" d="M${x - 14} 104V62q0-6 5-6t5 6V40q0-6 5-6t5 6v-6q0-6 5-6t5 6v28q4-8 8-6t0 10l-8 20v14z"/></g>`).join('')}
      ${[0, 1].map(i => `<path ${K('#FFD84D', 4)} fill="none" d="M${54 + i * 12} 20v-12" ${A('artShine', .6, '50% 50%', i * .3)}/>`).join('')}`,
    feet: () => `${[[40, 0], [80, .5]].map(([x, d]) => `<g ${A('artStepA', 1, '50% 100%', d)}><path ${O} fill="${SKIN[1]}" d="M${x - 14} 106q-4-30 8-46 14-8 18 6 4 20-6 40z"/>${[0, 1, 2, 3, 4].map(k => `<circle ${o} fill="${SKIN[1]}" cx="${x - 8 + k * 5}" cy="${56 - (k === 0 ? 4 : 0)}" r="${k === 0 ? 4.5 : 3}"/>`).join('')}</g>`).join('')}`,
    big: () => `<g ${A('artGrowBig', 2.4, '50% 100%')}><ellipse ${O} fill="#9C9C9C" cx="56" cy="64" rx="38" ry="28"/><path ${O} fill="none" stroke-width="10" stroke="#222" d="M30 86v20M48 88v18M68 88v18M84 86v20"/><path ${K('#9C9C9C', 6)} d="M30 86v20M48 88v18M68 88v18M84 86v20"/>
      <circle ${O} fill="#9C9C9C" cx="92" cy="50" r="20"/><path ${O} fill="none" stroke-width="10" d="M106 58q8 20-4 34"/><path ${K('#9C9C9C', 6)} fill="none" d="M106 58q8 20-4 34"/><ellipse ${O} fill="#B5B5B5" cx="80" cy="48" rx="10" ry="16"/><circle fill="#222" cx="96" cy="44" r="2.5"/></g>`,
    small: () => `<g ${A('artShrink', 2.4, '50% 100%')}><ellipse ${O} fill="#B5B5B5" cx="58" cy="90" rx="22" ry="14"/><circle ${O} fill="#B5B5B5" cx="80" cy="80" r="11"/><circle ${O} fill="#F49AC1" cx="74" cy="68" r="6"/><circle fill="#222" cx="84" cy="78" r="2"/><circle fill="#F49AC1" cx="92" cy="82" r="2.5"/>
      <path ${O} fill="none" d="M36 92q-16 6-20-6"/></g>`,
    hot: () => `<g ${A('artSpin', 8, '50% 50%', 0, 'linear')}>${[...Array(8)].map((_, i) => { const a = i * Math.PI / 4, c = Math.cos(a), n = Math.sin(a); return `<path ${K('#F28C28', 5)} d="M${(60 + 30 * c).toFixed(1)} ${(54 + 30 * n).toFixed(1)}L${(60 + 42 * c).toFixed(1)} ${(54 + 42 * n).toFixed(1)}"/>`; }).join('')}</g><circle ${O} fill="#FFD84D" cx="60" cy="54" r="22"/>
      <circle fill="#222" cx="52" cy="50" r="2.5"/><circle fill="#222" cx="68" cy="50" r="2.5"/><path ${o} fill="none" d="M52 60q8 6 16 0"/><path ${O} fill="#fff" d="M18 108h84v8H18z"/><path ${K('#E5484D', 3)} fill="none" d="M30 104q-4-6 0-12M60 104q-4-6 0-12M90 104q-4-6 0-12" ${A('artSteam', 1.6)}/>`,
    cold: () => `<circle ${O} fill="#fff" cx="60" cy="88" r="22"/><circle ${O} fill="#fff" cx="60" cy="48" r="16"/><circle fill="#222" cx="54" cy="46" r="2"/><circle fill="#222" cx="66" cy="46" r="2"/><path ${O} fill="#F28C28" d="M60 52l10 3-10 3z"/>
      <path ${O} fill="#E5484D" d="M46 60h28v6H46z"/><path ${O} fill="#3E7BD6" d="M44 36h32v-6l-6-10H50l-6 10z"/>${[16, 40, 84, 104, 28].map((x, i) => `<g ${A('artFall', 3, '50% 50%', i * .55, 'linear')}><path ${K('#7FB0F2', 2)} d="M${x} 10v10M${x - 5} 15h10"/></g>`).join('')}`,
    loud: () => `<path ${O} fill="#E5484D" d="M30 60v34q30 14 60 0V60z"/><ellipse ${O} fill="#FFF7EA" cx="60" cy="60" rx="30" ry="10"/><path ${K('#FFD84D', 3)} fill="none" d="M30 70l12 22M48 72l12 22M66 72l12 22M84 70l6 12"/>
      <g ${A('artHit', .7, '100% 100%')}><path ${K('#8A5A3B', 5)} d="M64 56l30-30"/><circle ${O} fill="#fff" cx="96" cy="24" r="6"/></g><g ${A('artBoom', .7)}><path ${K('#F28C28', 4)} fill="none" d="M20 40l-10-8M24 28l-6-12M100 56l12-4M104 70l12 4"/></g>`,
    quiet: () => `<g ${A('artStepA', 1.6, '50% 100%')}><ellipse ${O} fill="#B5B5B5" cx="54" cy="84" rx="26" ry="16"/><circle ${O} fill="#B5B5B5" cx="80" cy="66" r="14"/><circle ${O} fill="#F49AC1" cx="72" cy="52" r="7"/><circle fill="#222" cx="84" cy="64" r="2"/>
      <path ${K('#222', 3)} fill="none" d="M88 72v-14"/><path ${O} fill="none" d="M28 86q-14 8-20-4"/></g><text x="96" y="40" font-family="sans-serif" font-weight="800" font-size="16" fill="#3E7BD6" ${A('artShine', 1.6)}>shh</text>`,
    chair: () => `<g style="animation:artSwing 2.4s ease-in-out infinite;transform-origin:50% 100%"><path ${O} fill="#C98B2B" d="M36 20h48v44H36z"/>
      <path ${O} fill="#E0A85A" d="M28 62h64v12H28z"/><path ${O} fill="none" d="M34 74v34M86 74v34M40 30h40"/></g>`,
  };
  // colours as rgb(): the site theme recolours #hex orange and blue (as islands.js and figures6.js do)
  const rgb = t => t.replace(/#([0-9a-fA-F]{6})\b/g, (m, h) => `rgb(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4), 16)})`);
  const svg = (name, size = 96, label) => ART[name] ? `<svg class="art art-${name}" viewBox="0 0 120 120" width="${size}" height="${size}" role="img" aria-label="${label || name}">${rgb(ART[name]())}</svg>` : '';
  const api = { svg, has: n => !!ART[n], names: () => Object.keys(ART), CSS, add: (n, f) => { ART[n] = f; } };   // add: more CamDay drawings (art2.js …)
  if (typeof window !== 'undefined') window.Art = api;
  // anywhere in the app a word's picture is '@name' (word cards, games, search), show the drawing instead, sized like the emoji it replaces
  // shortcut: one observer for every screen instead of changing each place that prints v.emoji; upgrade if it ever shows in a profile
  if (typeof document !== 'undefined' && typeof MutationObserver !== 'undefined') {
    const fix = root => { const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); const hits = [];
      for (let n = w.nextNode(); n; n = w.nextNode()) if (/@[a-z]+/.test(n.nodeValue) && n.parentNode && !n.parentNode.closest('textarea,input,script,style,.capbar')) hits.push(n);
      for (const n of hits) { const parts = n.nodeValue.split(/(@[a-z]+)/), pic = (x, i) => i % 2 && ART[x.slice(1)] && !/[\w.]$/.test(parts[i - 1]);   // text, picture, text …; the @ of an e-mail address is not a picture
        if (!parts.some(pic)) continue;
        const f = document.createDocumentFragment();
        parts.forEach((x, i) => { if (pic(x, i)) { const sp = document.createElement('span'); sp.className = 'artinl'; sp.innerHTML = svg(x.slice(1), 96, x.slice(1)).replace(/width="96" height="96"/, 'width="1.6em" height="1.6em"'); f.append(sp); } else if (x) f.append(x); });
        f.normalize(); n.parentNode.replaceChild(f, n); } };
    const go = () => { fix(document.body); new MutationObserver(ms => ms.forEach(m => m.addedNodes.forEach(x => x.nodeType === 1 ? fix(x) : x.nodeType === 3 && x.parentNode && fix(x.parentNode)))).observe(document.body, { childList: true, subtree: true }); };
    if (document.body) go(); else document.addEventListener('DOMContentLoaded', go);
  }
  if (typeof module !== 'undefined') module.exports = api;
})();
