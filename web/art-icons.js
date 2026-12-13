/* CamDay drawings that replace the emoji and interface icons of the site (web/emoji-art.js says which drawing stands for which emoji).
   Same style as the rest of the library: flat colours, #222 outline, 120×120 box. Names: lower-case letters only (the '@name' rule). */
(function () {
  if (typeof window === 'undefined' || !window.Art) return;
  const O = 'stroke="#222" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"';
  const L = (c = '#222', w = 4) => `stroke="${c}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
  const padlock = (shackle, body, lit, foot) => `<path d="${shackle}" fill="none" ${L('#222', 15)}/><path d="${shackle}" fill="none" ${L('#C9CED6', 7)}/><path d="${shackle}" fill="none" ${L('#F4F6F9', 2)} transform="translate(-1.5 -1.5)"/>` +
    `<rect x="22" y="54" width="76" height="56" rx="13" fill="${body}" ${O}/><path d="M32 62h56" ${L(lit, 6)}/><path d="M30 101h60" ${L(foot, 6)}/>` +
    `<circle cx="60" cy="80" r="13" fill="#FFF6DA" ${L('#222', 3)}/><circle cx="60" cy="77" r="4.6" fill="#222"/><path d="M58 79l-2.4 9h8.8l-2.4-9z" fill="#222"/>`;
  const SK = '#F6C9A0', SK2 = '#C98B5E', HAIR = '#3B2416';
  const D = {};
  const arrow = a => () => `<path d="M18 60h76M68 32l28 28-28 28" fill="none" ${L('#222', 13)} transform="rotate(${a} 60 60)"/>`;
  const sq = c => () => `<rect x="18" y="18" width="84" height="84" rx="8" fill="${c}" ${O}/>`;
  const head = (x, y, r = 22, hair = HAIR) => `<circle cx="${x}" cy="${y}" r="${r}" fill="${SK}" ${O}/><path d="M${x - r} ${y - 2}q0-${r + 2} ${r} -${r}q${r} 0 ${r} ${r}q-${r * .6}-${r * .5}-${r * 2} 0z" fill="${hair}" ${O}/>`;
  const face = (mouth, eyes = 'M44 52h0M76 52h0', extra = '') => `<circle cx="60" cy="60" r="46" fill="#FFD84D" ${O}/><path d="${eyes}" ${L('#222', 9)}/><path d="${mouth}" fill="none" ${L('#222', 5)}/>${extra}`;
  const person = (body, extra = '') => `${head(60, 34)}<path d="M34 112V78q0-18 26-18t26 18v34z" fill="${body}" ${O}/>${extra}`;
  const flag = inner => () => `<clipPath id="fc"><rect x="10" y="26" width="100" height="68" rx="4"/></clipPath><g clip-path="url(#fc)">${inner}</g><rect x="10" y="26" width="100" height="68" rx="4" fill="none" ${O}/>`;
  const star5 = (cx, cy, r, c) => { let p = ''; for (let i = 0; i < 10; i++) { const a = Math.PI / 2 + i * Math.PI / 5, rr = i % 2 ? r * .45 : r; p += (i ? 'L' : 'M') + (cx + rr * Math.cos(a)).toFixed(1) + ' ' + (cy - rr * Math.sin(a)).toFixed(1); } return `<path d="${p}z" fill="${c}"/>`; };

  // ---------- arrows, signs and marks
  Object.assign(D, {
    arrowleft: arrow(180), arrowup: arrow(-90), arrowdown: arrow(90),
    download: () => `<path d="M60 16v62M36 54l24 24 24-24" fill="none" ${L('#3E7BD6', 12)}/><path d="M18 84v18h84V84" fill="none" ${L('#222', 9)}/>`,
    play: () => `<circle cx="60" cy="60" r="48" fill="#2EAD6B" ${O}/><path d="M48 36v48l38-24z" fill="#fff" ${O}/>`,
    plus: () => `<path d="M60 20v80M20 60h80" ${L('#2EAD6B', 16)}/>`, minus: () => `<path d="M20 60h80" ${L('#E5484D', 16)}/>`,
    divide: () => `<path d="M20 60h80" ${L('#3E7BD6', 14)}/><circle cx="60" cy="30" r="10" fill="#3E7BD6"/><circle cx="60" cy="90" r="10" fill="#3E7BD6"/>`,
    equals: () => `<path d="M22 44h76M22 76h76" ${L('#8E5BD0', 14)}/>`,
    exclaim: () => `<circle cx="60" cy="60" r="48" fill="#F28C28" ${O}/><path d="M60 30v36" ${L('#fff', 13)}/><circle cx="60" cy="88" r="7" fill="#fff"/>`,
    warning: () => `<path d="M60 14l50 88H10z" fill="#FFD84D" ${O}/><path d="M60 46v28" ${L('#222', 10)}/><circle cx="60" cy="88" r="6" fill="#222"/>`,
    ban: () => `<circle cx="60" cy="60" r="44" fill="#fff" stroke="#E5484D" stroke-width="12"/><path d="M29 29l62 62" stroke="#E5484D" stroke-width="12"/>`,
    nophone: () => `<rect x="40" y="18" width="40" height="84" rx="8" fill="#2B2F38" ${O}/><rect x="46" y="28" width="28" height="56" fill="#7FB0F2"/><circle cx="60" cy="60" r="48" fill="none" stroke="#E5484D" stroke-width="10"/><path d="M26 26l68 68" stroke="#E5484D" stroke-width="10"/>`,
    hundred: () => `<text x="60" y="76" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="50" fill="#E5484D">100</text><path d="M14 88h92M20 98h80" ${L('#E5484D', 6)}/>`,
    newsign: () => `<rect x="8" y="30" width="104" height="60" rx="12" fill="#3E7BD6" ${O}/><text x="60" y="71" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="30" fill="#fff">NEW</text>`,
    versus: () => `<rect x="14" y="30" width="92" height="60" rx="12" fill="#F28C28" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="34" fill="#fff">VS</text>`,
    sos: () => `<rect x="8" y="30" width="104" height="60" rx="12" fill="#E5484D" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="32" fill="#fff">SOS</text>`,
    endsign: () => `<rect x="10" y="30" width="100" height="60" rx="12" fill="#2B2F38" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="32" fill="#fff">END</text>`,
    beginner: () => `<path d="M30 16h60v60L60 104 30 76z" fill="#2EAD6B" ${O}/><path d="M60 16v88L30 76V16z" fill="#FFD84D" ${O}/>`,
    numbers: () => `<rect x="10" y="22" width="100" height="76" rx="12" fill="#3E7BD6" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="34" fill="#fff">123</text>`,
    letters: () => `<rect x="10" y="22" width="100" height="76" rx="12" fill="#2EAD6B" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="34" fill="#fff">abc</text>`,
    symbols: () => `<rect x="10" y="22" width="100" height="76" rx="12" fill="#8E5BD0" ${O}/><text x="60" y="72" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="32" fill="#fff">+ % =</text>`,
    menubars: () => `<path d="M22 34h76M22 60h76M22 86h76" ${L('#222', 12)}/>`,
    fullscreen: () => `<path d="M20 44V20h24M76 20h24v24M100 76v24H76M44 100H20V76" fill="none" ${L('#222', 11)}/>`,
    hide: () => `<path d="M10 60q50-56 100 0q-50 56-100 0z" fill="#fff" ${O}/><circle cx="60" cy="60" r="18" fill="#3E7BD6" ${O}/><path d="M20 100l80-80" ${L('#E5484D', 10)}/>`,
    move: () => `<path d="M60 14v92M14 60h92M60 14l-14 16M60 14l14 16M60 106l-14-16M60 106l14-16M14 60l16-14M14 60l16 14M106 60l-16-14M106 60l-16 14" fill="none" ${L('#222', 8)}/>`,
    flag: () => `<path d="M28 108V14" ${L('#222', 7)}/><path d="M30 18h62l-14 20 14 20H30z" fill="#E5484D" ${O}/>`,
    percent: () => `<path d="M30 92l60-64" ${L('#222', 10)}/><circle cx="36" cy="36" r="14" fill="#F28C28" ${O}/><circle cx="84" cy="84" r="14" fill="#F28C28" ${O}/>`,
    angle: () => `<path d="M20 98h84M20 98L84 26" fill="none" ${L('#222', 8)}/><path d="M52 98a32 32 0 0 0-10-24" fill="none" ${L('#E5484D', 6)}/>`,
    graph: () => `<path d="M16 104V16M16 104h88" ${L('#222', 6)}/><path d="M18 96q30-6 44-36t42-44" fill="none" ${L('#3E7BD6', 7)}/>`,
    chartup: () => `<path d="M16 104V16M16 104h88" ${L('#222', 6)}/><path d="M24 90l24-24 18 14 34-40" fill="none" ${L('#2EAD6B', 9)}/><path d="M84 40h16v16" fill="none" ${L('#2EAD6B', 9)}/>`,
    chartdown: () => `<path d="M16 104V16M16 104h88" ${L('#222', 6)}/><path d="M24 30l24 24 18-14 34 40" fill="none" ${L('#E5484D', 9)}/><path d="M84 80h16V64" fill="none" ${L('#E5484D', 9)}/>`,
    presentation: () => `<rect x="12" y="16" width="96" height="64" rx="6" fill="#fff" ${O}/><path d="M28 66l20-20 14 12 26-24" fill="none" ${L('#2EAD6B', 7)}/><path d="M60 80v14M40 108l20-14 20 14" fill="none" ${O}/>`,
    network: () => `<path d="M60 26L24 88M60 26l36 62M24 88h72M60 26v34M24 88l36-28 36 28" fill="none" ${L('#222', 5)}/>${[[60, 26], [24, 88], [96, 88], [60, 60]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="12" fill="#3E7BD6" ${O}/>`).join('')}`,
    gauge: () => `<path d="M14 84a46 46 0 0 1 92 0z" fill="#fff" ${O}/><path d="M24 84a36 36 0 0 1 20-32" fill="none" ${L('#2EAD6B', 8)}/><path d="M60 84l22-30" ${L('#E5484D', 7)}/><circle cx="60" cy="84" r="7" fill="#222"/>`,
  });

  // ---------- shapes and colours
  Object.assign(D, {
    sqblack: sq('#2B2F38'), sqwhite: sq('#FFFFFF'), sqyellow: sq('#FFD84D'), sqorange: sq('#F28C28'), sqpurple: sq('#8E5BD0'),
    dotbrown: () => `<circle cx="60" cy="60" r="44" fill="#8A5A3B" ${O}/><path d="M38 44q10-14 26-12" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity=".6"/>`,
    ring: () => `<circle cx="60" cy="60" r="40" fill="none" stroke="#E5484D" stroke-width="14"/>`,
    heartempty: () => `<path d="M60 104L18 60q-16-20 0-38q20-18 42 4q22-22 42-4q16 18 0 38z" fill="#F2F2F2" ${L('#B9C2CF', 6)}/>`,   // a heart lost (games)
  });

  // ---------- school, office, media
  Object.assign(D, {
    books: () => `<rect x="14" y="30" width="24" height="76" rx="3" fill="#E5484D" ${O}/><rect x="38" y="22" width="24" height="84" rx="3" fill="#3E7BD6" ${O}/><rect x="62" y="36" width="22" height="70" rx="3" fill="#2EAD6B" ${O}/><path d="M86 40l14-4 12 68-14 4z" fill="#FFD84D" ${O}/>`,
    clipboard: () => `<rect x="22" y="20" width="76" height="90" rx="8" fill="#C98B2B" ${O}/><rect x="30" y="30" width="60" height="72" fill="#fff" ${O}/><rect x="44" y="12" width="32" height="16" rx="4" fill="#9C9C9C" ${O}/><path d="M40 52h40M40 66h40M40 80h26" ${L('#9C9C9C', 5)}/>`,
    folder: () => `<path d="M12 32h34l8 10h54v62H12z" fill="#F5C542" ${O}/><path d="M12 50h96" ${O}/>`,
    card: () => `<rect x="10" y="26" width="100" height="68" rx="8" fill="#fff" ${O}/><circle cx="36" cy="54" r="12" fill="${SK}" ${O}/><path d="M24 80q12-14 24 0" fill="none" ${O}/><path d="M60 48h36M60 62h36M60 76h24" ${L('#9C9C9C', 5)}/>`,
    idcard: () => `<rect x="10" y="26" width="100" height="68" rx="8" fill="#DDE6F2" ${O}/><rect x="20" y="38" width="30" height="36" rx="4" fill="#fff" ${O}/><circle cx="35" cy="52" r="7" fill="${SK}" ${O}/><path d="M60 46h38M60 60h38M60 74h24" ${L('#3E7BD6', 5)}/>`,
    bookmark: () => `<path d="M34 12h52v96L60 86l-26 22z" fill="#E5484D" ${O}/>`,
    pushpin: () => `<path d="M50 16h28l-4 10 14 24H40l14-24z" fill="#E5484D" ${O}/><path d="M64 50v58" ${L('#9C9C9C', 6)}/>`,
    pin: () => `<path d="M60 108q-34-40-34-62a34 34 0 0 1 68 0q0 22-34 62z" fill="#E5484D" ${O}/><circle cx="60" cy="46" r="12" fill="#fff" ${O}/>`,
    abacus: () => `<rect x="12" y="14" width="96" height="92" rx="6" fill="none" ${L('#8A5A3B', 8)}/>${[36, 60, 84].map(y => `<path d="M16 ${y}h88" ${L('#8A5A3B', 4)}/>` + [0, 1, 2, 3].map(i => `<circle cx="${26 + i * 14 + (y === 60 ? 22 : 0)}" cy="${y}" r="7" fill="${['#E5484D', '#3E7BD6', '#2EAD6B'][(y - 36) / 24]}" ${L('#222', 3)}/>`).join('')).join('')}`,
    receipt: () => `<path d="M28 10h64v100l-8-6-8 6-8-6-8 6-8-6-8 6-8-6-8 6z" fill="#fff" ${O}/><path d="M40 30h40M40 46h40M40 62h24M66 84h14" ${L('#9C9C9C', 5)}/>`,
    briefcase: () => `<rect x="12" y="36" width="96" height="66" rx="8" fill="#8A5A3B" ${O}/><path d="M42 36V24h36v12M12 62h96" fill="none" ${O}/><rect x="52" y="56" width="16" height="12" rx="2" fill="#F5C542" ${O}/>`,
    painting: () => `<rect x="12" y="18" width="96" height="84" rx="4" fill="#C98B2B" ${O}/><rect x="22" y="28" width="76" height="64" fill="#BFE3FF"/><path d="M22 92l24-30 18 20 14-12 20 22z" fill="#2EAD6B"/><circle cx="80" cy="44" r="9" fill="#FFD84D"/>`,
    camera: () => `<rect x="12" y="34" width="96" height="66" rx="10" fill="#2B2F38" ${O}/><path d="M38 34l8-14h28l8 14" fill="#2B2F38" ${O}/><circle cx="60" cy="67" r="22" fill="#7FB0F2" ${O}/><circle cx="60" cy="67" r="9" fill="#222"/><circle cx="94" cy="46" r="4" fill="#FFD84D"/>`,
    moviecamera: () => `<rect x="10" y="46" width="70" height="52" rx="8" fill="#2B2F38" ${O}/><path d="M80 62l30-16v52L80 82z" fill="#2B2F38" ${O}/><circle cx="28" cy="30" r="16" fill="#9C9C9C" ${O}/><circle cx="62" cy="30" r="16" fill="#9C9C9C" ${O}/>`,
    clapper: () => `<rect x="12" y="46" width="96" height="60" rx="4" fill="#2B2F38" ${O}/><path d="M12 46l6-26 92 0-6 26z" fill="#fff" ${O}/><path d="M30 22l-10 22M56 22l-10 22M82 22l-10 22" ${L('#222', 9)}/>`,
    cassette: () => `<rect x="10" y="26" width="100" height="68" rx="8" fill="#2B2F38" ${O}/><rect x="24" y="38" width="72" height="30" rx="4" fill="#F5C542"/><circle cx="42" cy="53" r="8" fill="#fff" ${O}/><circle cx="78" cy="53" r="8" fill="#fff" ${O}/>`,
    keyboard: () => `<rect x="8" y="32" width="104" height="56" rx="8" fill="#DDE6F2" ${O}/>${[0, 1, 2].map(r => [0, 1, 2, 3, 4, 5].map(c => `<rect x="${17 + c * 15}" y="${41 + r * 13}" width="11" height="9" rx="2" fill="#fff" stroke="#222" stroke-width="2"/>`).join('')).join('')}`,
    microphone: () => `<rect x="42" y="10" width="36" height="58" rx="18" fill="#9C9C9C" ${O}/><path d="M48 26h24M48 38h24M48 50h24" ${L('#5E5E5E', 3)}/><path d="M28 56q0 32 32 32t32-32M60 88v20M40 110h40" fill="none" ${L('#222', 7)}/>`,
    mute: () => `<path d="M14 46h18l26-22v72L32 74H14z" fill="#9C9C9C" ${O}/><path d="M74 44l32 32M106 44L74 76" ${L('#E5484D', 9)}/>`,
    horn: () => `<path d="M12 50h20l60-30v80L32 70H12z" fill="#F5C542" ${O}/><path d="M32 70l6 30h12l-4-28" fill="#F5C542" ${O}/>`,
    antenna: () => `<path d="M60 56l-22 52M60 56l22 52M44 92h32" fill="none" ${L('#222', 6)}/><circle cx="60" cy="52" r="8" fill="#E5484D" ${O}/><path d="M38 30a30 30 0 0 1 44 0M28 18a44 44 0 0 1 64 0" fill="none" ${L('#3E7BD6', 6)}/>`,
    satellite: () => `<rect x="44" y="44" width="32" height="32" rx="4" fill="#9C9C9C" ${O}/><rect x="6" y="48" width="34" height="24" fill="#3E7BD6" ${O}/><rect x="80" y="48" width="34" height="24" fill="#3E7BD6" ${O}/><path d="M23 48v24M97 48v24M60 44V26" ${L('#222', 3)}/><circle cx="60" cy="22" r="6" fill="#E5484D" ${O}/>`,
    bright: () => `<circle cx="60" cy="60" r="22" fill="#FFD84D" ${O}/>${[...Array(8)].map((_, i) => { const a = i * Math.PI / 4; return `<path d="M${60 + 32 * Math.cos(a)} ${60 + 32 * Math.sin(a)}L${60 + 48 * Math.cos(a)} ${60 + 48 * Math.sin(a)}" ${L('#F28C28', 7)}/>`; }).join('')}`,
    dim: () => `<circle cx="60" cy="60" r="20" fill="#FFF1B3" ${O}/>${[...Array(8)].map((_, i) => { const a = i * Math.PI / 4; return `<circle cx="${(60 + 36 * Math.cos(a)).toFixed(1)}" cy="${(60 + 36 * Math.sin(a)).toFixed(1)}" r="4" fill="#F5C542"/>`; }).join('')}`,
    hourglass: () => `<path d="M30 12h60M30 108h60" ${L('#8A5A3B', 8)}/><path d="M36 14h48q0 30-24 46q24 16 24 46H36q0-30 24-46Q36 44 36 14z" fill="#DDE6F2" ${O}/><path d="M46 104h28q-4-16-14-20q-10 4-14 20zM48 34h24q-4 14-12 18q-8-4-12-18z" fill="#F5C542"/>`,
    calculator: () => `<rect x="24" y="10" width="72" height="100" rx="10" fill="#2B2F38" ${O}/><rect x="34" y="20" width="52" height="22" rx="3" fill="#BFE3FF"/>${[0, 1, 2].map(r => [0, 1, 2].map(c => `<rect x="${35 + c * 18}" y="${52 + r * 18}" width="13" height="12" rx="3" fill="${c === 2 ? '#F28C28' : '#fff'}"/>`).join('')).join('')}`,
    toy: () => `<rect x="20" y="56" width="80" height="34" rx="6" fill="#E5484D" ${O}/><rect x="40" y="32" width="40" height="26" rx="4" fill="#3E7BD6" ${O}/><circle cx="38" cy="94" r="12" fill="#2B2F38" ${O}/><circle cx="82" cy="94" r="12" fill="#2B2F38" ${O}/>`,
  });

  // ---------- science, health, tools
  Object.assign(D, {
    microscope: () => `<path d="M20 106h80" ${L('#222', 8)}/><path d="M46 102q-20-6-20-30" fill="none" ${L('#222', 7)}/><rect x="50" y="18" width="18" height="56" rx="4" fill="#3E7BD6" ${O} transform="rotate(-20 59 46)"/><path d="M58 76h36v12H58z" fill="#9C9C9C" ${O}/><path d="M70 88v14" ${L('#222', 7)}/>`,
    testtube: () => `<path d="M44 12h32M50 12v76a10 10 0 0 0 20 0V12" fill="#fff" ${O}/><path d="M50 56h20v32a10 10 0 0 1-20 0z" fill="#2EAD6B"/><path d="M50 12v76a10 10 0 0 0 20 0V12" fill="none" ${O}/><circle cx="58" cy="72" r="3" fill="#fff"/><circle cx="63" cy="82" r="2.5" fill="#fff"/>`,
    atom: () => `<ellipse cx="60" cy="60" rx="48" ry="18" fill="none" ${L('#3E7BD6', 5)}/><ellipse cx="60" cy="60" rx="48" ry="18" fill="none" ${L('#3E7BD6', 5)} transform="rotate(60 60 60)"/><ellipse cx="60" cy="60" rx="48" ry="18" fill="none" ${L('#3E7BD6', 5)} transform="rotate(-60 60 60)"/><circle cx="60" cy="60" r="10" fill="#E5484D" ${O}/>`,
    thermometer: () => `<rect x="48" y="10" width="24" height="76" rx="12" fill="#fff" ${O}/><circle cx="60" cy="92" r="18" fill="#E5484D" ${O}/><rect x="55" y="40" width="10" height="50" fill="#E5484D"/><path d="M76 26h10M76 42h10M76 58h10" ${L('#222', 4)}/>`,
    stethoscope: () => `<path d="M34 14v30a22 22 0 0 0 44 0V14" fill="none" ${L('#2B2F38', 7)}/><path d="M56 66v14a20 20 0 0 0 40 0V64" fill="none" ${L('#2B2F38', 7)}/><circle cx="96" cy="56" r="12" fill="#9C9C9C" ${O}/>`,
    pill: () => `<rect x="14" y="40" width="92" height="40" rx="20" fill="#fff" ${O} transform="rotate(-35 60 60)"/><path d="M60 40a20 20 0 0 0 0 40h26a20 20 0 0 0 0-40z" fill="#E5484D" transform="rotate(-35 60 60)" ${O}/>`,
    plaster: () => `<rect x="10" y="44" width="100" height="32" rx="16" fill="#E8B48A" ${O} transform="rotate(-30 60 60)"/><rect x="44" y="44" width="32" height="32" fill="#F6D9BE" ${O} transform="rotate(-30 60 60)"/>`,
    blood: () => `<path d="M60 12q34 44 34 64a34 34 0 0 1-68 0q0-20 34-64z" fill="#E5484D" ${O}/><path d="M44 76q2 12 12 16" fill="none" ${L('#fff', 5)}/>`,
    xray: () => `<rect x="16" y="10" width="88" height="100" rx="8" fill="#2B2F38" ${O}/><path d="M60 22v76M44 36h32M40 50h40M42 64h36M46 78h28" ${L('#DDE6F2', 6)}/>`,
    lungs: () => `<path d="M60 14v38M60 40l-12 10M60 40l12 10" fill="none" ${L('#222', 6)}/><path d="M48 46q-30 0-34 44q0 18 18 14q16-4 16-24z" fill="#F49AC1" ${O}/><path d="M72 46q30 0 34 44q0 18-18 14q-16-4-16-24z" fill="#F49AC1" ${O}/>`,
    body: () => `${head(60, 22, 14)}<path d="M40 40h40l-4 36H44zM44 76l-4 34M76 76l4 34M40 42l-16 30M80 42l16 30" fill="${SK}" ${O}/>`,
    wrench: () => `<path d="M26 98l44-44a22 22 0 0 1 30-30l-14 14 4 12 12 4 14-14a22 22 0 0 1-30 30l-44 44a10 10 0 0 1-16-16z" fill="#9C9C9C" ${O}/>`,
    hammer: () => `<rect x="54" y="40" width="14" height="72" rx="4" fill="#C98B2B" ${O}/><path d="M24 20h60l14 10v16l-14 6H24z" fill="#5E5E5E" ${O}/>`,
    axe: () => `<rect x="54" y="20" width="12" height="90" rx="4" fill="#C98B2B" ${O}/><path d="M66 22q36 4 38 30q-20-2-38 4z" fill="#9C9C9C" ${O}/>`,
    toolbox: () => `<rect x="12" y="44" width="96" height="60" rx="6" fill="#E5484D" ${O}/><path d="M40 44V30h40v14M12 66h96" fill="none" ${O}/><rect x="50" y="60" width="20" height="12" rx="2" fill="#F5C542" ${O}/>`,
    hook: () => `<path d="M60 10v58a20 20 0 1 1-34-14" fill="none" ${L('#5E5E5E', 10)}/><circle cx="60" cy="12" r="8" fill="#9C9C9C" ${O}/>`,
    chain: () => `${[0, 1, 2].map(i => `<rect x="${12 + i * 32}" y="44" width="42" height="28" rx="14" fill="none" ${L('#5E5E5E', 8)} transform="rotate(${i % 2 ? 0 : 0} 60 60)"/>`).join('')}`,
    thread: () => `<rect x="38" y="16" width="44" height="12" rx="3" fill="#C98B2B" ${O}/><rect x="38" y="92" width="44" height="12" rx="3" fill="#C98B2B" ${O}/><rect x="44" y="28" width="32" height="64" fill="#E5484D" ${O}/><path d="M44 40l32 8M44 56l32 8M44 72l32 8M76 84q20 10 30 26" fill="none" ${L('#A8262C', 3)}/>`,
    needle: () => `<path d="M24 100L96 20" ${L('#9C9C9C', 8)}/><ellipse cx="90" cy="27" rx="7" ry="3" fill="#fff" stroke="#222" stroke-width="2" transform="rotate(-48 90 27)"/><path d="M90 26q18 30-30 60" fill="none" ${L('#E5484D', 3)}/>`,
    knife: () => `<path d="M14 92L82 24q20 4 12 24L38 104z" fill="#DDE6F2" ${O}/><path d="M38 104l-12 12-14-14 12-10z" fill="#2B2F38" ${O}/>`,
    swords: () => `<path d="M20 20l70 70M100 20L30 90" ${L('#9C9C9C', 9)}/><path d="M78 98l20-20M22 78l20 20" ${L('#8A5A3B', 10)}/>`,
    shield: () => `<path d="M60 10l44 16v32q0 36-44 54q-44-18-44-54V26z" fill="#3E7BD6" ${O}/><path d="M60 22l32 12v24q0 26-32 40z" fill="#7FB0F2"/>`,
    // padlock: steel shackle drawn as a tube, a brass body with a lit top edge and a shaded foot, a keyhole plate
    lock: () => padlock('M41 60V41a19 19 0 0 1 38 0v19', '#F2B92E', '#FAD566', '#D2941A'),
    unlock: () => padlock('M41 60V37a19 19 0 0 1 37-6', '#2EAD6B', '#6FD19B', '#1F8A52'),
    bucket: () => `<path d="M22 40h76l-10 66H32z" fill="#3E7BD6" ${O}/><ellipse cx="60" cy="40" rx="38" ry="10" fill="#7FB0F2" ${O}/><path d="M22 40q38-48 76 0" fill="none" ${L('#222', 4)}/>`,
    broom: () => `<path d="M88 12L56 64" ${L('#C98B2B', 8)}/><path d="M48 56l20 14-10 40q-30-4-44-26z" fill="#F5C542" ${O}/><path d="M38 76l-10 18M50 80l-10 24M60 82l-6 24" ${L('#C98B2B', 3)}/>`,
    soap: () => `<rect x="18" y="46" width="84" height="50" rx="18" fill="#F49AC1" ${O}/><circle cx="34" cy="30" r="10" fill="#DDF2FF" ${O}/><circle cx="58" cy="22" r="7" fill="#DDF2FF" ${O}/><circle cx="82" cy="32" r="12" fill="#DDF2FF" ${O}/>`,
    salt: () => `<path d="M36 44h48v60a6 6 0 0 1-6 6H42a6 6 0 0 1-6-6z" fill="#fff" ${O}/><path d="M38 44q2-30 22-30t22 30z" fill="#9C9C9C" ${O}/><circle cx="52" cy="28" r="2.5" fill="#222"/><circle cx="60" cy="24" r="2.5" fill="#222"/><circle cx="68" cy="28" r="2.5" fill="#222"/>`,
    jar: () => `<rect x="30" y="14" width="60" height="14" rx="4" fill="#C98B2B" ${O}/><path d="M34 28h52q8 8 8 20v50a10 10 0 0 1-10 10H36a10 10 0 0 1-10-10V48q0-12 8-20z" fill="#DDF2FF" ${O}/><path d="M28 70h64v28a10 10 0 0 1-10 10H38a10 10 0 0 1-10-10z" fill="#F5C542"/>`,
    can: () => `<rect x="30" y="20" width="60" height="84" rx="6" fill="#9C9C9C" ${O}/><rect x="30" y="38" width="60" height="48" fill="#E5484D" ${O}/><ellipse cx="60" cy="20" rx="30" ry="6" fill="#DDE6F2" ${O}/>`,
    teapot: () => `<path d="M30 52h60q6 46-30 50q-36-4-30-50z" fill="#3E7BD6" ${O}/><path d="M30 62q-22-6-20 18q4 10 16 8M90 60l22-14-6 30-14 8" fill="none" ${O}/><path d="M40 52q20-16 40 0" fill="#7FB0F2" ${O}/><circle cx="60" cy="38" r="5" fill="#222"/>`,
    plate: () => `<ellipse cx="60" cy="66" rx="46" ry="26" fill="#fff" ${O}/><ellipse cx="60" cy="64" rx="28" ry="14" fill="#F0F0F0" ${O}/><path d="M14 30v24M8 30v12a6 6 0 0 0 12 0V30M106 26v44" fill="none" ${L('#5E5E5E', 4)}/>`,
    cutlery: () => `<path d="M42 14v30a8 8 0 0 1-16 0V14M34 14v30M34 52v54" fill="none" ${L('#5E5E5E', 6)}/><path d="M86 14q-14 10-14 40h14z" fill="#9C9C9C" ${O}/><path d="M86 54v52" ${L('#5E5E5E', 7)}/>`,
    chopsticks: () => `<path d="M30 12l40 96M58 12l22 96" ${L('#C98B2B', 7)}/>`,
    trap: null,
    passport: () => `<rect x="26" y="12" width="68" height="96" rx="6" fill="#1F5FA8" ${O}/><circle cx="60" cy="54" r="18" fill="none" ${L('#F5C542', 4)}/><path d="M42 54h36M60 36v36" ${L('#F5C542', 3)}/><path d="M44 88h32" ${L('#F5C542', 5)}/>`,
    suitcase: () => `<rect x="20" y="34" width="80" height="70" rx="10" fill="#F28C28" ${O}/><path d="M46 34V22h28v12" fill="none" ${O}/><path d="M44 46v46M76 46v46" ${L('#222', 5)}/>`,
    moneybag: () => `<path d="M42 30q-32 30-24 60q8 20 42 20t42-20q8-30-24-60z" fill="#C98B2B" ${O}/><path d="M44 30l-6-18h44l-6 18z" fill="#C98B2B" ${O}/><text x="60" y="88" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="34" fill="#FFD84D">$</text>`,
    fuel: () => `<rect x="20" y="20" width="56" height="88" rx="6" fill="#E5484D" ${O}/><rect x="30" y="30" width="36" height="24" fill="#DDF2FF" ${O}/><path d="M76 44h12l8 10v40a6 6 0 0 1-12 0V70h-8" fill="none" ${O}/>`,
  });
  delete D.trap;

  // ---------- nature, weather, space, places outdoors
  Object.assign(D, {
    seedling: () => `<path d="M14 96h92" ${L('#8A5A3B', 8)}/><path d="M60 94V54" ${L('#2EAD6B', 7)}/><path d="M60 60q-34 4-36-26q30-4 36 26zM60 54q28-2 34-30q-30-2-34 30z" fill="#57C26B" ${O}/>`,
    palm: () => `<path d="M58 108q-4-40 6-68" fill="none" ${L('#8A5A3B', 10)}/><path d="M64 40q-30-20-52 4q26-10 52-4zM64 40q30-20 52 4q-26-10-52-4zM64 40q-10-30-38-30q24 6 38 30zM64 40q14-28 40-26q-26 8-40 26z" fill="#2EAD6B" ${O}/>`,
    bamboo: null,
    mushroom: () => `<path d="M46 66h28v34a6 6 0 0 1-6 6H52a6 6 0 0 1-6-6z" fill="#FFF7EA" ${O}/><path d="M14 66q4-50 46-50t46 50z" fill="#E5484D" ${O}/><circle cx="40" cy="44" r="7" fill="#fff"/><circle cx="74" cy="36" r="8" fill="#fff"/><circle cx="84" cy="56" r="5" fill="#fff"/>`,
    bouquet: () => `<path d="M40 64l20 46 20-46z" fill="#2EAD6B" ${O}/>${[[40, 46, '#E5484D'], [60, 34, '#F49AC1'], [80, 46, '#FFD84D'], [52, 58, '#8E5BD0'], [70, 58, '#F28C28']].map(([x, y, c]) => `<circle cx="${x}" cy="${y}" r="13" fill="${c}" ${O}/>`).join('')}`,
    coral: () => `<path d="M60 108V60M60 76L36 52V30M60 70l24-24V24M36 52L20 40M84 46l14-12M60 60V36" fill="none" ${L('#F27A6B', 12)}/>`,
    shell: () => `<path d="M60 104L14 56q8-40 46-42q38 2 46 42z" fill="#F6C9A0" ${O}/><path d="M60 104L30 26M60 104V16M60 104l30-78M60 104L16 52M60 104l44-52" fill="none" ${L('#C98B5E', 3)}/>`,
    sunset: () => `<path d="M8 76h104" ${L('#222', 5)}/><path d="M24 76a36 36 0 0 1 72 0z" fill="#F28C28" ${O}/><path d="M8 92h104M26 106h68" ${L('#F28C28', 6)}/>`,
    beach: () => `<path d="M0 84q30-10 60 0t60 0v36H0z" fill="#F6D88A"/><path d="M0 80q30-12 60-2t60-4" fill="none" ${L('#3E7BD6', 6)}/><path d="M60 92V30" ${L('#8A5A3B', 5)}/><path d="M20 40q40-36 80 0z" fill="#E5484D" ${O}/><circle cx="20" cy="18" r="10" fill="#FFD84D"/>`,
    hole: () => `<ellipse cx="60" cy="66" rx="48" ry="24" fill="#8A5A3B" ${O}/><ellipse cx="60" cy="68" rx="34" ry="14" fill="#2B2F38"/>`,
    comet: () => `<path d="M20 100L74 46" ${L('#FFD84D', 14)}/><path d="M28 104L80 52" ${L('#F28C28', 6)}/><circle cx="82" cy="38" r="18" fill="#FFD84D" ${O}/>`,
    ufo: () => `<ellipse cx="60" cy="66" rx="50" ry="16" fill="#9C9C9C" ${O}/><path d="M34 60q4-30 26-30t26 30z" fill="#7FB0F2" ${O}/>${[30, 60, 90].map(x => `<circle cx="${x}" cy="70" r="5" fill="#FFD84D"/>`).join('')}`,
    bubbles: () => `<circle cx="44" cy="70" r="26" fill="#DDF2FF" ${O}/><circle cx="82" cy="40" r="18" fill="#DDF2FF" ${O}/><circle cx="88" cy="88" r="10" fill="#DDF2FF" ${O}/><path d="M32 60q4-10 14-12M76 34q4-6 10-6" fill="none" ${L('#fff', 4)}/>`,
    splash: () => `<path d="M60 26q14 22 14 34a14 14 0 0 1-28 0q0-12 14-34z" fill="#3E7BD6" ${O}/><path d="M24 64q8 12 8 18a8 8 0 0 1-16 0q0-6 8-18zM96 64q8 12 8 18a8 8 0 0 1-16 0q0-6 8-18z" fill="#7FB0F2" ${O}/>`,
    fountain: () => `<path d="M14 96h92v12H14z" fill="#9C9C9C" ${O}/><path d="M30 96q0-20 30-20t30 20z" fill="#7FB0F2" ${O}/><path d="M60 76V32M60 32q-24 4-30 40M60 32q24 4 30 40" fill="none" ${L('#3E7BD6', 5)}/>`,
  });
  delete D.bamboo;

  // ---------- food
  const fruit = (c, leaf = true) => `<circle cx="60" cy="66" r="40" fill="${c}" ${O}/>` + (leaf ? `<path d="M60 26q10-14 26-10q-8 16-26 10z" fill="#2EAD6B" ${O}/>` : '');
  Object.assign(D, {
    blueberries: () => [[42, 54], [74, 50], [58, 80], [34, 84], [84, 82]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="18" fill="#4A5BC9" ${O}/><path d="M${x - 4} ${y - 6}l8 0M${x} ${y - 10}v8" ${L('#222', 3)}/>`).join(''),
    peach: () => fruit('#F7A27A') + `<path d="M60 30q-14 30 0 76" fill="none" ${L('#E5484D', 3)}/>`,
    pineapple: () => `<ellipse cx="60" cy="76" rx="30" ry="36" fill="#F5C542" ${O}/><path d="M36 58l48 40M84 58L36 98M32 78l40-36M88 78L48 42" ${L('#C98B2B', 3)}/><path d="M60 40l-16-30 16 12 16-12z" fill="#2EAD6B" ${O}/>`,
    coconut: () => `<circle cx="60" cy="64" r="44" fill="#8A5A3B" ${O}/><circle cx="48" cy="50" r="5" fill="#3B2416"/><circle cx="66" cy="46" r="5" fill="#3B2416"/><circle cx="58" cy="62" r="5" fill="#3B2416"/>`,
    avocado: () => `<path d="M60 10q-36 40-36 66a36 36 0 0 0 72 0q0-26-36-66z" fill="#4C8A3A" ${O}/><path d="M60 30q-24 30-24 48a24 24 0 0 0 48 0q0-18-24-48z" fill="#DDEB8A"/><circle cx="60" cy="80" r="14" fill="#8A5A3B" ${O}/>`,
    olive: () => `<ellipse cx="48" cy="70" rx="22" ry="30" fill="#6B8E23" ${O} transform="rotate(-20 48 70)"/><ellipse cx="80" cy="62" rx="20" ry="28" fill="#2B2F38" ${O} transform="rotate(20 80 62)"/><path d="M60 14q-8 20-12 26M60 14q12 14 18 20" fill="none" ${L('#2EAD6B', 4)}/>`,
    broccoli: () => `<path d="M50 70l-6 38h32l-6-38z" fill="#9BD06A" ${O}/>${[[38, 54], [60, 40], [82, 54], [50, 30], [72, 30]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="18" fill="#2E8B3A" ${O}/>`).join('')}`,
    lettuce: () => `<circle cx="60" cy="66" r="42" fill="#9BD06A" ${O}/><path d="M60 26v80M60 60l-26-20M60 76l28-24M60 92l-24-14" fill="none" ${L('#4C8A3A', 4)}/>`,
    cucumber: () => `<rect x="14" y="44" width="92" height="34" rx="17" fill="#4C8A3A" ${O} transform="rotate(-25 60 61)"/><path d="M36 64l4-2M58 52l4-2M80 42l4-2M46 74l4-2M70 62l4-2" ${L('#9BD06A', 4)}/>`,
    corn: () => `<ellipse cx="60" cy="56" rx="22" ry="42" fill="#FFD84D" ${O}/><path d="M42 46h36M40 60h40M42 74h36M60 16v80" ${L('#E0A800', 3)}/><path d="M38 70q-16 30 22 40q-14-20-22-40zM82 70q16 30-22 40q14-20 22-40z" fill="#57C26B" ${O}/>`,
    butter: () => `<path d="M16 78l26-30h62L78 78z" fill="#FFE68A" ${O}/><path d="M16 78v16h62l26-30V48" fill="#FFD84D" ${O}/><path d="M78 78v16" ${O}/>`,
    cooking: () => `<circle cx="52" cy="66" r="38" fill="#2B2F38" ${O}/><path d="M86 70h28" ${L('#2B2F38', 10)}/><ellipse cx="52" cy="66" rx="22" ry="18" fill="#fff"/><circle cx="54" cy="66" r="9" fill="#FFB400"/>`,
    meat: () => `<path d="M24 40q30-30 66-10q24 20 4 54q-26 34-62 18q-26-18-8-62z" fill="#C0392B" ${O}/><path d="M40 52q20-12 40 0" fill="none" ${L('#FFF0E0', 6)}/><circle cx="66" cy="74" r="8" fill="#FFF0E0" ${O}/>`,
    pizza: () => `<path d="M60 110L12 26q48-24 96 0z" fill="#F5C542" ${O}/><path d="M16 32q44-20 88 0" fill="none" ${L('#C98B2B', 10)}/><circle cx="50" cy="52" r="8" fill="#E5484D"/><circle cx="72" cy="50" r="8" fill="#E5484D"/><circle cx="60" cy="76" r="7" fill="#E5484D"/>`,
    sandwich: () => `<path d="M14 86l46-60 46 60z" fill="#F6D88A" ${O}/><path d="M24 76l36-46 36 46" fill="none" ${L('#57C26B', 6)}/><path d="M14 86l46-60 46 60v12H14z" fill="none" ${O}/><path d="M14 86h92v12H14z" fill="#F6D88A" ${O}/>`,
    salad: () => `<path d="M12 60h96q-4 44-48 44T12 60z" fill="#fff" ${O}/><circle cx="40" cy="56" r="12" fill="#57C26B" ${O}/><circle cx="62" cy="50" r="12" fill="#9BD06A" ${O}/><circle cx="82" cy="56" r="10" fill="#E5484D" ${O}/>`,
    dumpling: () => `<path d="M12 80q0-44 48-44t48 44z" fill="#FFF7EA" ${O}/><path d="M28 50q4 10 0 20M44 40q4 12 0 24M60 36v26M76 40q-4 12 0 24M92 50q-4 10 0 20" fill="none" ${L('#C9B79A', 3)}/>`,
    shrimp: () => `<path d="M90 34q-60-16-70 34q-4 30 26 40l6-12q-20-8-16-26q8-28 50-20z" fill="#F7957A" ${O}/><path d="M90 34l16-14M90 34l18-2" ${L('#222', 3)}/><circle cx="84" cy="40" r="3" fill="#222"/>`,
    pie: () => `<path d="M10 70h100l-10 28H20z" fill="#C98B2B" ${O}/><path d="M10 70q50-40 100 0z" fill="#E8B04B" ${O}/><path d="M36 56l8 8M60 50v10M84 56l-8 8" ${L('#8A5A3B', 4)}/>`,
    chocolate: () => `<rect x="22" y="14" width="76" height="92" rx="6" fill="#5A3A22" ${O}/>${[0, 1, 2].map(r => [0, 1].map(c => `<rect x="${30 + c * 32}" y="${22 + r * 28}" width="26" height="22" rx="3" fill="#7A4E2D"/>`).join('')).join('')}`,
    popcorn: () => `<path d="M28 48h64l-10 60H38z" fill="#fff" ${O}/><path d="M40 48l4 60M60 48v60M80 48l-4 60" ${L('#E5484D', 6)}/>${[[34, 40], [52, 30], [70, 32], [86, 42], [60, 44], [44, 46]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="11" fill="#FFF3C4" ${O}/>`).join('')}`,
  });

  // ---------- animals
  const eye = (x, y, r = 4) => `<circle cx="${x}" cy="${y}" r="${r}" fill="#222"/>`;
  Object.assign(D, {
    panda: () => `<circle cx="32" cy="30" r="14" fill="#222"/><circle cx="88" cy="30" r="14" fill="#222"/><circle cx="60" cy="64" r="42" fill="#fff" ${O}/><ellipse cx="44" cy="58" rx="10" ry="13" fill="#222" transform="rotate(25 44 58)"/><ellipse cx="76" cy="58" rx="10" ry="13" fill="#222" transform="rotate(-25 76 58)"/>${eye(46, 58, 3).replace('#222', '#fff')}${eye(74, 58, 3).replace('#222', '#fff')}<ellipse cx="60" cy="78" rx="7" ry="5" fill="#222"/>`,
    zebra: () => `<path d="M30 30l-6-20 16 12zM90 30l6-20-16 12z" fill="#fff" ${O}/><path d="M30 30q30-20 60 0q10 40-10 70q-20 14-40 0q-20-30-10-70z" fill="#fff" ${O}/><path d="M34 44h14M32 58h16M74 44h12M72 58h16M40 72h40" ${L('#222', 6)}/><ellipse cx="60" cy="92" rx="18" ry="12" fill="#5E5E5E" ${O}/>${eye(46, 50)}${eye(74, 50)}`,
    giraffe: () => `<path d="M58 110V48q0-26 18-32l16 4-8 12-12-2v80z" fill="#F5C542" ${O}/><path d="M76 16l2-10M86 18l4-10" ${L('#8A5A3B', 4)}/>${[[64, 60], [66, 82], [64, 100], [72, 40]].map(([x, y]) => `<rect x="${x - 4}" y="${y - 6}" width="9" height="10" rx="3" fill="#C98B2B"/>`).join('')}${eye(80, 24, 3)}`,
    deer: () => `<path d="M40 40q-6-20-16-26M40 34l-10-4M80 40q6-20 16-26M80 34l10-4" fill="none" ${L('#8A5A3B', 5)}/><path d="M38 44q22-14 44 0q8 34-22 60q-30-26-22-60z" fill="#C98B5E" ${O}/>${eye(48, 58)}${eye(72, 58)}<circle cx="60" cy="90" r="6" fill="#222"/>`,
    wolf: () => `<path d="M24 20l20 26M96 20L76 46" ${L('#222', 4)}/><path d="M24 20l20 18 16-6 16 6 20-18-4 44q-14 40-32 46q-18-6-32-46z" fill="#9CA3AF" ${O}/><path d="M44 74q16 30 32 0z" fill="#E5E7EB"/>${eye(46, 56)}${eye(74, 56)}<circle cx="60" cy="88" r="6" fill="#222"/>`,
    rhino: () => `<path d="M10 70q4-34 40-34h34q24 0 26 30l-4 30H18z" fill="#9CA3AF" ${O}/><path d="M96 46l14-22 2 30z" fill="#E5E7EB" ${O}/><path d="M28 96v14M46 96v14M74 96v14M90 96v14" ${L('#222', 8)}/>${eye(86, 56)}`,
    hippo: () => `<path d="M10 76q2-40 44-40h28q28 6 28 36v24H14z" fill="#B19CD9" ${O}/><ellipse cx="88" cy="70" rx="22" ry="18" fill="#C9B6EC" ${O}/>${eye(78, 46)}<circle cx="84" cy="66" r="3" fill="#222"/><circle cx="96" cy="66" r="3" fill="#222"/><path d="M24 96v14M44 96v14M72 96v14" ${L('#222', 8)}/>`,
    unicorn: () => `<path d="M36 50q0-30 28-34l30 10 6 26-22 10v44H40z" fill="#fff" ${O}/><path d="M74 20l10-18 2 22z" fill="#FFD84D" ${O}/><path d="M36 50q-16 10-16 30t10 30" fill="none" ${L('#E86FA8', 8)}/>${eye(80, 40)}`,
    dove: () => `<path d="M18 70q30-32 70-20l24-6-14 14q-4 30-40 34q-30 2-40-22z" fill="#fff" ${O}/><path d="M50 58q16-36 46-40q-10 28-30 44z" fill="#DDE6F2" ${O}/>${eye(92, 58, 3)}<path d="M28 74l-18 14 22-4" fill="#fff" ${O}/>`,
    eagle: () => `<path d="M60 44q-30-24-54-10q20 2 26 16q-14 0-22 12q30-2 50 0zM60 44q30-24 54-10q-20 2-26 16q14 0 22 12q-30-2-50 0z" fill="#8A5A3B" ${O}/><circle cx="60" cy="40" r="14" fill="#fff" ${O}/><path d="M62 42l12 6-12 4z" fill="#F5C542" ${O}/>${eye(58, 38, 3)}<path d="M50 62h20l-4 36H54z" fill="#8A5A3B" ${O}/>`,
    owl: () => `<path d="M24 28l14 10M96 28l-14 10" ${L('#222', 5)}/><path d="M26 40q34-30 68 0q10 50-34 70q-44-20-34-70z" fill="#A9764B" ${O}/><circle cx="46" cy="56" r="14" fill="#fff" ${O}/><circle cx="74" cy="56" r="14" fill="#fff" ${O}/>${eye(46, 56, 6)}${eye(74, 56, 6)}<path d="M54 70l6 10 6-10z" fill="#F5C542" ${O}/>`,
    swan: () => `<path d="M22 80q20 26 60 20q22-6 24-26q-30 10-50-4z" fill="#fff" ${O}/><path d="M60 78q-14-24 6-52q12-14 22-2" fill="none" ${L('#222', 14)}/><path d="M60 78q-14-24 6-52q12-14 22-2" fill="none" ${L('#fff', 7)}/><path d="M86 24l14 6-14 4z" fill="#F28C28" ${O}/>`,
    parrot: () => `<path d="M50 30q30-10 40 20q6 30-12 60H50q-20-40 0-80z" fill="#2EAD6B" ${O}/><path d="M50 30q-12-6-22 4q8 12 22 6" fill="#F28C28" ${O}/><circle cx="58" cy="38" r="6" fill="#fff" ${O}/><path d="M58 110l-6 8M70 110l4 8" ${L('#222', 4)}/><path d="M60 60q20 0 26 30" fill="none" ${L('#E5484D', 6)}/>`,
    peacock: () => `${[...Array(7)].map((_, i) => { const a = Math.PI * (0.1 + i * 0.133); return `<ellipse cx="${(60 - 40 * Math.cos(a)).toFixed(1)}" cy="${(70 - 40 * Math.sin(a)).toFixed(1)}" rx="12" ry="20" fill="#2EAD6B" ${O} transform="rotate(${(-90 + a * 180 / Math.PI).toFixed(0)} ${(60 - 40 * Math.cos(a)).toFixed(1)} ${(70 - 40 * Math.sin(a)).toFixed(1)})"/><circle cx="${(60 - 42 * Math.cos(a)).toFixed(1)}" cy="${(70 - 42 * Math.sin(a)).toFixed(1)}" r="5" fill="#1F5FA8"/>`; }).join('')}<path d="M54 110V60q0-14 8-14t6 14v50z" fill="#1F5FA8" ${O}/>`,
    bat: () => `<path d="M60 50q-20-20-54-10q14 8 12 20q12-4 16 8q12-8 26 0q14-8 26 0q4-12 16-8q-2-12 12-20q-34-10-54 10z" fill="#2B2F38" ${O}/><path d="M52 44l-2-10 10 6 10-6-2 10" fill="#2B2F38" ${O}/>`,
    hedgehog: () => `<path d="M14 84q0-46 46-50q36 2 46 50z" fill="#8A5A3B" ${O}/><path d="M24 50l-8-10M40 40l-4-14M58 34V20M76 38l6-14M92 48l10-10" ${L('#5A3A22', 5)}/><path d="M86 84q14-2 20-20q-14 0-20 10z" fill="${SK}" ${O}/>${eye(96, 70, 3)}`,
    squirrel: () => `<path d="M70 104q40-10 34-60q-6-30-30-20q20 10 10 40" fill="#C98B2B" ${O}/><path d="M30 104q-4-40 20-56q-6-20 10-26q14 6 8 26q16 20 6 56z" fill="#D9A05B" ${O}/>${eye(56, 36, 3)}`,
    shark: () => `<path d="M8 70q40-30 90-8l14-18v52L98 82q-50 18-90-12z" fill="#7F8EA3" ${O}/><path d="M50 46l12-26 10 30z" fill="#7F8EA3" ${O}/><path d="M20 76q30 10 70 2" fill="none" ${L('#fff', 5)}/>${eye(28, 64, 3)}`,
    jellyfish: () => `<path d="M18 60q0-42 42-42t42 42z" fill="#E86FA8" ${O}/><path d="M30 60q-4 20 4 46M48 60q4 22-4 48M66 60q-4 22 4 46M84 60q4 20-4 44" fill="none" ${L('#E86FA8', 5)}/>${eye(46, 44, 3)}${eye(74, 44, 3)}`,
    crab: () => `<ellipse cx="60" cy="70" rx="36" ry="24" fill="#E5484D" ${O}/><path d="M26 66l-14-24M94 66l14-24M30 84l-14 14M90 84l14 14M36 90l-8 18M84 90l8 18" ${L('#222', 4)}/><circle cx="12" cy="36" r="10" fill="#E5484D" ${O}/><circle cx="108" cy="36" r="10" fill="#E5484D" ${O}/>${eye(50, 58)}${eye(70, 58)}`,
    lobster: () => `<path d="M60 26q14 0 14 20v44l8 18H38l8-18V46q0-20 14-20z" fill="#C0392B" ${O}/><path d="M46 40L24 18M74 40l22-22" ${L('#222', 4)}/><ellipse cx="22" cy="16" rx="10" ry="8" fill="#C0392B" ${O}/><ellipse cx="98" cy="16" rx="10" ry="8" fill="#C0392B" ${O}/><path d="M46 60h28M46 74h28" ${L('#8E2018', 3)}/>`,
    scorpion: () => `<ellipse cx="54" cy="78" rx="26" ry="14" fill="#C98B2B" ${O}/><path d="M78 76q26-6 24-30q-2-20-18-16l6 8" fill="none" ${L('#C98B2B', 9)}/><path d="M28 70L12 54M28 86L12 100M36 90l-6 16M44 92l-2 14" ${L('#222', 4)}/><circle cx="10" cy="50" r="7" fill="#C98B2B" ${O}/>`,
    mosquito: () => `<path d="M30 70l60-20" ${L('#2B2F38', 8)}/><path d="M50 62q-10-30 10-46q6 26-4 44zM62 58q10-30 34-34q-12 24-30 34z" fill="#DDF2FF" ${O}/><path d="M30 70l-20 8M40 70l-4 30M56 64l4 32M70 60l14 30" ${L('#222', 3)}/>`,
    beetle: () => `<ellipse cx="60" cy="68" rx="32" ry="38" fill="#2E7D5B" ${O}/><path d="M60 30v76" ${L('#222', 3)}/><circle cx="60" cy="26" r="12" fill="#2B2F38" ${O}/><path d="M28 56L12 46M28 72H10M30 88l-14 10M92 56l16-10M92 72h18M90 88l14 10" ${L('#222', 4)}/>`,
  });

  // ---------- people, feelings, hands
  const hand = (rot = 0, extra = '') => `<g transform="rotate(${rot} 60 60)"><path d="M38 112V64q0-8 7-8t7 8V30q0-8 7-8t7 8v26V24q0-8 7-8t7 8v34-26q0-8 7-8t7 8v54q0 30-26 30z" fill="${SK}" ${O}/>${extra}</g>`;
  Object.assign(D, {
    person: () => person('#3E7BD6'),
    builder: () => person('#F28C28', `<path d="M36 26q0-22 24-22t24 22z" fill="#FFD84D" ${O}/><path d="M32 26h56" ${L('#222', 5)}/>`),
    scientist: () => person('#fff', `<path d="M48 62v50M72 62v50" ${L('#9C9C9C', 3)}/><rect x="40" y="28" width="40" height="12" rx="6" fill="none" ${L('#222', 3)}/>`),
    family: () => `${head(30, 46, 16)}<path d="M12 112V82q0-14 18-14t18 14v30z" fill="#3E7BD6" ${O}/>${head(90, 46, 16, '#8A5A3B')}<path d="M72 112V82q0-14 18-14t18 14v30z" fill="#E5484D" ${O}/>${head(60, 70, 12)}<path d="M46 112V96q0-10 14-10t14 10v16z" fill="#FFD84D" ${O}/>`,
    pregnant: () => `${head(54, 26, 18)}<path d="M36 110V58q0-14 18-14q14 0 18 12q22 10 18 30q-2 14-18 16v8z" fill="#E86FA8" ${O}/>`,
    kneel: () => `${head(56, 24, 18)}<path d="M40 46h32v34H40zM40 80h30l4 28H54l-2-14H40z" fill="#3E7BD6" ${O}/><path d="M40 108h34" ${L('#222', 5)}/>`,
    raisehand: () => person('#2EAD6B', `<path d="M84 74q6-20 10-44" fill="none" ${L(SK2, 10)}/><circle cx="95" cy="24" r="9" fill="${SK}" ${O}/>`),
    shrug: () => person('#8E5BD0', `<path d="M34 80L16 66l-4-14M86 80l18-14 4-14" fill="none" ${L('#222', 6)}/><path d="M50 40q10 6 20 0" fill="none" ${L('#222', 3)}/>`),
    fairy: () => person('#E86FA8', `<path d="M34 74q-30-30-24 0q4 20 24 10zM86 74q30-30 24 0q-4 20-24 10z" fill="#DDF2FF" ${O}/><path d="M94 46l10-14" ${L('#C98B2B', 4)}/><path d="M104 22l3 7 7 1-5 5 1 7-6-3-6 3 1-7-5-5 7-1z" fill="#FFD84D"/>`),
    ghost: () => `<path d="M24 108V52q0-40 36-40t36 40v56l-12-10-12 10-12-10-12 10-12-10z" fill="#fff" ${O}/>${eye(48, 52, 6)}${eye(72, 52, 6)}<ellipse cx="60" cy="74" rx="6" ry="8" fill="#222"/>`,
    skull: () => `<path d="M60 12q42 0 42 42q0 18-14 26v20H32V80Q18 72 18 54q0-42 42-42z" fill="#fff" ${O}/><circle cx="44" cy="54" r="11" fill="#222"/><circle cx="76" cy="54" r="11" fill="#222"/><path d="M60 68l-6 10h12zM46 92v10M60 92v10M74 92v10" ${L('#222', 4)}/>`,
    neutral: () => face('M44 82h32'),
    confused: () => face('M42 84q10-8 18 0t18 0', 'M44 50h0M76 54h0', `<path d="M92 20q10-8 16 0t-8 14v6" fill="none" ${L('#3E7BD6', 5)}/>`),
    tired: () => face('M48 84q12-6 24 0', '', `<path d="M36 52q8 6 16 0M68 52q8 6 16 0" fill="none" ${L('#222', 5)}/><text x="88" y="34" font-family="sans-serif" font-weight="800" font-size="20" fill="#3E7BD6">z</text>`),
    dizzy: () => face('M48 84q12 8 24 0', '', `<path d="M36 44l14 14M50 44L36 58M70 44l14 14M84 44L70 58" ${L('#222', 5)}/>`),
    ill: () => `<circle cx="60" cy="60" r="46" fill="#B8E28C" ${O}/><path d="M36 52q8 6 16 0M68 52q8 6 16 0M46 86q14-10 28 0" fill="none" ${L('#222', 5)}/>`,
    sneeze: () => face('M50 84q10-6 20 0', '', `<path d="M36 50l16 6M84 50l-16 6" ${L('#222', 5)}/><path d="M74 74h30l-6 22H78z" fill="#fff" ${O}/>`),
    mask: () => face('', 'M44 48h0M76 48h0', `<path d="M24 64q36-10 72 0v18q-36 18-72 0z" fill="#DDF2FF" ${O}/><path d="M24 66L14 56M96 66l10-10" ${L('#222', 3)}/>`),
    fist: () => `<path d="M30 52q0-12 12-12h40q14 0 14 14v24q0 30-28 30H52q-22 0-22-24z" fill="${SK}" ${O}/><path d="M44 40v24M60 40v24M76 40v24M30 64h40q8 0 8 10" fill="none" ${L('#222', 3)}/>`,
    okhand: () => hand(0, `<circle cx="66" cy="54" r="10" fill="#fff" ${O}/>`),
    pinch: () => `<path d="M30 110V62q0-20 20-24l14-20q8-4 10 6l-8 22h4l26-14q8 0 6 8L80 60q0 10-6 16l-14 34z" fill="${SK}" ${O}/>`,
    push: () => `<path d="M14 66h44M14 50h44" ${L(SK2, 12)}/>${hand(90)}<path d="M96 30v60" ${L('#3E7BD6', 8)}/>`,
    pull: () => `<path d="M20 60h80" ${L('#C98B2B', 8)}/><path d="M40 44q-16 0-16 16t16 16h20q8 0 8-8V52q0-8-8-8z" fill="${SK}" ${O}/><path d="M96 48l14 12-14 12" fill="none" ${L('#222', 6)}/>`,
    speak: () => `${head(40, 50, 26)}<path d="M18 110q0-30 22-30t22 30z" fill="#3E7BD6" ${O}/><path d="M76 40q10 10 0 22M88 30q18 20 0 42M100 20q26 30 0 62" fill="none" ${L('#E5484D', 5)}/>`,
    crutch: () => `<path d="M48 12h24M52 14l6 46M68 14l-6 46M58 60l-4 52M50 40h22" fill="none" ${L('#9C9C9C', 6)}/><path d="M42 112h24" ${L('#222', 6)}/>`,
  });

  // ---------- clothes, sport, music
  Object.assign(D, {
    scarf: () => `<path d="M24 34q36 22 72 0v18q-36 22-72 0z" fill="#E5484D" ${O}/><path d="M70 50l6 58h-20l-4-50z" fill="#E5484D" ${O}/><path d="M58 92h18M56 100h20" ${L('#fff', 4)}/>`,
    sandal: () => `<path d="M30 20q30-8 34 30l-2 56q-10 8-26 0l-10-56q-4-24 4-30z" fill="#C98B2B" ${O}/><path d="M28 54q18-20 36 0" fill="none" ${L('#3E7BD6', 8)}/>`,
    trophy: () => `<path d="M34 14h52v30a26 26 0 0 1-52 0z" fill="#F5C542" ${O}/><path d="M34 22H16q0 26 22 30M86 22h18q0 26-22 30" fill="none" ${O}/><path d="M54 70h12v16H54z" fill="#F5C542" ${O}/><rect x="36" y="86" width="48" height="20" rx="3" fill="#8A5A3B" ${O}/>`,
    iceskate: () => `<path d="M30 20h30v40l40 14q8 4 6 14H30z" fill="#fff" ${O}/><path d="M22 104h84" ${L('#9C9C9C', 6)}/><path d="M40 88v14M90 88v14" ${L('#222', 4)}/>`,
    ski: () => `${head(66, 20, 12)}<path d="M58 34l-10 30 22 10-8 30M48 64l-16 8" fill="none" ${L('#E5484D', 9)}/><path d="M10 104l100-16" ${L('#3E7BD6', 6)}/><path d="M24 40l-6 64M92 40l6 52" ${L('#222', 3)}/>`,
    snowboard: () => `${head(58, 20, 12)}<path d="M54 34l-6 30 24 6-4 26M48 64L26 56M70 46l22-6" fill="none" ${L('#3E7BD6', 9)}/><rect x="16" y="98" width="88" height="12" rx="6" fill="#F28C28" ${O} transform="rotate(-10 60 104)"/>`,
    surf: () => `<path d="M0 96q30-20 60 0t60 0v24H0z" fill="#3E7BD6"/>${head(62, 22, 12)}<path d="M60 36l-4 26 20 12M56 62l-20 10M60 44l24-6" fill="none" ${L('#E5484D', 8)}/><ellipse cx="60" cy="88" rx="46" ry="8" fill="#FFD84D" ${O}/>`,
    scooter: () => `<path d="M84 18l8 70M76 18h18M30 88h62" fill="none" ${L('#222', 7)}/><circle cx="28" cy="94" r="12" fill="#2B2F38" ${O}/><circle cx="94" cy="94" r="12" fill="#2B2F38" ${O}/>`,
    trumpet: () => `<path d="M14 54h56v12H14z" fill="#F5C542" ${O}/><path d="M70 52l34-22v60L70 68z" fill="#F5C542" ${O}/><path d="M34 54V40h8v14M48 54V40h8v14" fill="#F5C542" ${O}/><path d="M24 66v14h40V66" fill="none" ${L('#C99B10', 5)}/>`,
    basket: () => `<path d="M14 52h92l-10 54H24z" fill="#D9A05B" ${O}/><path d="M28 52q0-36 32-36t32 36" fill="none" ${L('#8A5A3B', 6)}/><path d="M18 70h84M22 88h76M40 52l4 54M60 52v54M80 52l-4 54" ${L('#8A5A3B', 3)}/>`,
  });

  // ---------- buildings, transport, home
  Object.assign(D, {
    church: () => `<path d="M30 110V60l30-26 30 26v50z" fill="#fff" ${O}/><path d="M60 34V10M50 20h20" ${L('#222', 5)}/><path d="M52 110V84q8-10 16 0v26" fill="#8A5A3B" ${O}/><circle cx="60" cy="62" r="8" fill="#7FB0F2" ${O}/>`,
    hotel: () => `<rect x="20" y="20" width="80" height="90" fill="#E8B48A" ${O}/><rect x="30" y="8" width="60" height="16" rx="3" fill="#E5484D" ${O}/><text x="60" y="21" text-anchor="middle" font-family="sans-serif" font-weight="900" font-size="12" fill="#fff">HOTEL</text>${[0, 1, 2].map(r => [0, 1, 2].map(c => `<rect x="${30 + c * 22}" y="${32 + r * 20}" width="14" height="12" fill="#7FB0F2" stroke="#222" stroke-width="2"/>`).join('')).join('')}<rect x="52" y="92" width="16" height="18" fill="#8A5A3B" ${O}/>`,
    hut: () => `<path d="M10 62L60 18l50 44z" fill="#D9A05B" ${O}/><rect x="24" y="62" width="72" height="46" fill="#C98B2B" ${O}/><rect x="52" y="78" width="16" height="30" fill="#5A3A22" ${O}/>`,
    construction: () => `<path d="M20 110V20h10v90M20 26h82M30 26l24 22M96 26v40" fill="none" ${L('#F5C542', 7)}/><rect x="86" y="66" width="20" height="16" fill="#9C9C9C" ${O}/><rect x="40" y="70" width="40" height="40" fill="#E8B48A" ${O}/>`,
    roadworks: () => `<path d="M60 12l40 82H20z" fill="#F28C28" ${O}/><path d="M38 66h44M48 44h24" ${L('#fff', 8)}/><path d="M12 100h96" ${L('#222', 10)}/>`,
    ambulance: () => `<path d="M8 40h64v50H8zM72 54h24l16 18v18H72z" fill="#fff" ${O}/><path d="M40 52v26M27 65h26" ${L('#E5484D', 8)}/><path d="M8 76h104" ${L('#E5484D', 4)}/><circle cx="30" cy="94" r="10" fill="#2B2F38" ${O}/><circle cx="90" cy="94" r="10" fill="#2B2F38" ${O}/><rect x="30" y="30" width="16" height="10" fill="#3E7BD6" ${O}/>`,
    anchor: () => `<circle cx="60" cy="20" r="10" fill="none" ${L('#5E5E5E', 7)}/><path d="M60 30v76M40 46h40M18 72q4 34 42 34t42-34" fill="none" ${L('#5E5E5E', 8)}/>`,
    bath: () => `<path d="M10 54h100v14q0 32-30 32H40q-30 0-30-32z" fill="#fff" ${O}/><path d="M26 54V22q0-10 10-10t10 10" fill="none" ${L('#9C9C9C', 6)}/>${[[40, 46], [60, 40], [80, 46]].map(([x, y]) => `<circle cx="${x}" cy="${y}" r="9" fill="#DDF2FF" ${O}/>`).join('')}<path d="M30 100l-4 12M90 100l4 12" ${L('#222', 6)}/>`,
    shower: () => `<path d="M30 110V22q0-10 10-10h30v14" fill="none" ${L('#9C9C9C', 7)}/><path d="M52 26h36l-6 12H58z" fill="#9C9C9C" ${O}/>${[56, 64, 72, 80, 88].map((x, i) => `<path d="M${x - 2} ${48 + (i % 2) * 8}v14" ${L('#3E7BD6', 4)}/>`).join('')}`,
    sofa: () => `<rect x="20" y="34" width="80" height="40" rx="10" fill="#3E7BD6" ${O}/><rect x="8" y="56" width="104" height="36" rx="10" fill="#5B8DEF" ${O}/><path d="M18 92v12M102 92v12" ${L('#222', 6)}/>`,
  });

  // ---------- flags (simplified, for the countries in the English lessons)
  Object.assign(D, {
    flagcolombia: flag(`<rect x="10" y="26" width="100" height="34" fill="#FCD116"/><rect x="10" y="60" width="100" height="17" fill="#003893"/><rect x="10" y="77" width="100" height="17" fill="#CE1126"/>`),
    flagindia: flag(`<rect x="10" y="26" width="100" height="23" fill="#FF9933"/><rect x="10" y="49" width="100" height="23" fill="#fff"/><rect x="10" y="72" width="100" height="22" fill="#138808"/><circle cx="60" cy="60" r="8" fill="none" stroke="#000080" stroke-width="2.5"/>`),
    flagspain: flag(`<rect x="10" y="26" width="100" height="68" fill="#AA151B"/><rect x="10" y="43" width="100" height="34" fill="#F1BF00"/>`),
    flagaustralia: flag(`<rect x="10" y="26" width="100" height="68" fill="#00247D"/><path d="M10 26l46 34M56 26L10 60" stroke="#fff" stroke-width="6"/><path d="M33 26v34M10 43h46" stroke="#fff" stroke-width="10"/><path d="M33 26v34M10 43h46" stroke="#CF142B" stroke-width="5"/>${star5(33, 78, 7, '#fff')}${star5(88, 44, 5, '#fff')}${star5(80, 70, 5, '#fff')}${star5(96, 62, 4, '#fff')}`),
    flagnewzealand: flag(`<rect x="10" y="26" width="100" height="68" fill="#00247D"/><path d="M10 26l46 34M56 26L10 60" stroke="#fff" stroke-width="6"/><path d="M33 26v34M10 43h46" stroke="#fff" stroke-width="10"/><path d="M33 26v34M10 43h46" stroke="#CC142B" stroke-width="5"/>${star5(86, 42, 6, '#CC142B')}${star5(78, 62, 6, '#CC142B')}${star5(96, 58, 5, '#CC142B')}${star5(86, 80, 6, '#CC142B')}`),
    flagmorocco: flag(`<rect x="10" y="26" width="100" height="68" fill="#C1272D"/><path d="M60 44l9 27-23-17h28l-23 17z" fill="none" stroke="#006233" stroke-width="3"/>`),
    flagcuba: flag(`${[0, 1, 2, 3, 4].map(i => `<rect x="10" y="${26 + i * 13.6}" width="100" height="13.6" fill="${i % 2 ? '#fff' : '#002A8F'}"/>`).join('')}<path d="M10 26l50 34-50 34z" fill="#CF142B"/>${star5(26, 60, 8, '#fff')}`),
    flagchina: flag(`<rect x="10" y="26" width="100" height="68" fill="#DE2910"/>${star5(28, 44, 10, '#FFDE00')}${star5(46, 32, 3.5, '#FFDE00')}${star5(52, 40, 3.5, '#FFDE00')}${star5(52, 50, 3.5, '#FFDE00')}${star5(46, 58, 3.5, '#FFDE00')}`),
    flagmalaysia: flag(`${[...Array(14)].map((_, i) => `<rect x="10" y="${26 + i * 4.86}" width="100" height="4.86" fill="${i % 2 ? '#fff' : '#CC0001'}"/>`).join('')}<rect x="10" y="26" width="52" height="39" fill="#010066"/><circle cx="32" cy="45" r="12" fill="#FFCC00"/><circle cx="36" cy="45" r="10" fill="#010066"/>${star5(52, 45, 7, '#FFCC00')}`),
    flagmexico: flag(`<rect x="10" y="26" width="34" height="68" fill="#006847"/><rect x="44" y="26" width="33" height="68" fill="#fff"/><rect x="77" y="26" width="33" height="68" fill="#CE1126"/><circle cx="60" cy="60" r="8" fill="#8A5A3B"/>`),
    flagcanada: flag(`<rect x="10" y="26" width="25" height="68" fill="#D52B1E"/><rect x="35" y="26" width="50" height="68" fill="#fff"/><rect x="85" y="26" width="25" height="68" fill="#D52B1E"/><path d="M60 38l5 10 6-3-2 14 8-6 2 5 7-1-3 8 3 2-12 8 1 5-12-2v12h-6V78l-12 2 1-5-12-8 3-2-3-8 7 1 2-5 8 6-2-14 6 3z" fill="#D52B1E"/>`),
    flagthailand: flag(`<rect x="10" y="26" width="100" height="68" fill="#A51931"/><rect x="10" y="37" width="100" height="46" fill="#F4F5F8"/><rect x="10" y="48" width="100" height="24" fill="#2D2A4A"/>`),
    flagpng: flag(`<path d="M10 26h100L10 94z" fill="#000"/><path d="M110 26v68H10z" fill="#CE1126"/>${star5(30, 66, 4, '#fff')}${star5(40, 76, 4, '#fff')}${star5(24, 80, 3, '#fff')}<path d="M80 40q12 2 18 12q-10-2-18 4z" fill="#FCD116"/>`),
  });

  // the library styles every part with transform-box:fill-box (for its animations): rotations here turn about the 120×120 box
  const vb = f => () => f().replace(/ transform="/g, ' style="transform-box:view-box" transform="');
  for (const [n, f] of Object.entries(D)) if (f && !Art.has(n)) Art.add(n, vb(f));
})();
