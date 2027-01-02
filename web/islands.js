/* Camday — "Science Explorers: The Discovery Islands" (experiment, Science Stage 4 only).
   Stage = a world of islands, Unit = a cluster, Lesson = an island with up to 3 stars, Unit Test = the expedition at the end of a cluster.
   Islands with a mission (5.2, 5.3, 5.6) earn stars by Discover / Investigate / Apply tasks; the other islands earn them from the lesson that already exists
   (lesson + its questions, Core practice, challenge questions). Pictures are drawn around (0,0); motion is CSS (.is-*) and stops under prefers-reduced-motion. */
window.Islands = (function () {
  const I = 'stroke="#222" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"', I2 = 'stroke="#222" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"';
  const esc = t => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;');
  /* ---------- island shapes: four bases so islands differ in outline, not only in what stands on them ---------- */
  const BASE = {
    round: `<ellipse cx="0" cy="30" rx="100" ry="24" fill="#BDEBF5"/><path ${I} fill="#F6DFA6" d="M-86 28C-82 2-44-10 0-10C46-10 84 2 88 28C60 44-60 44-86 28z"/><path ${I} fill="#8CCB5E" d="M-66 12C-58-4-30-12 0-12C30-12 60-4 68 12C40 22-40 22-66 12z"/>`,
    long: `<ellipse cx="0" cy="30" rx="108" ry="20" fill="#BDEBF5"/><path ${I} fill="#F6DFA6" d="M-98 26C-90 8-50 0 0 0C50 0 92 8 98 26C66 38-66 38-98 26z"/><path ${I} fill="#8CCB5E" d="M-74 14C-60 4-30 0 0 0C34 0 62 4 76 14C44 22-44 22-74 14z"/>`,
    rock: `<ellipse cx="0" cy="30" rx="96" ry="24" fill="#BDEBF5"/><path ${I} fill="#B9B2A6" d="M-84 30L-70-6L-36-18L10-14L52-24L82 2L86 30C50 42-50 42-84 30z"/><path ${I} fill="#8CCB5E" d="M-60 4L-34-10L8-8L50-16L66 0C30 10-30 12-60 4z"/>`,
    twin: `<ellipse cx="0" cy="30" rx="108" ry="24" fill="#BDEBF5"/><path ${I} fill="#F6DFA6" d="M-98 28C-96 6-74-4-50-4C-30-4-18 6-12 16C-4 4 14-4 40-4C70-4 96 8 98 28C60 42-60 42-98 28z"/><path ${I} fill="#8CCB5E" d="M-82 16C-76 4-62-2-50-2C-34-2-24 6-20 14C-40 20-64 20-82 16zM-2 14C6 4 22-2 40-2C62-2 78 6 84 16C56 22 20 22-2 14z"/>`,
  };
  const palm = (x, s = 1) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="none" d="M0 6C-2-20 4-44 12-62"/><path ${I} fill="#3FA34D" d="M12-62C-4-72-24-66-30-54C-14-60 0-58 12-62zM12-62C24-76 44-74 52-62C36-64 24-62 12-62zM12-62C8-80 18-94 30-96C24-84 18-74 12-62z"/></g>`;
  const tree = (x, s = 1) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="#8A5A3B" d="M-4 4v-30h8v30z"/><circle ${I} fill="#3FA34D" cx="0" cy="-42" r="22"/></g>`;
  const spark = (x, y, cls = '') => `<g class="is-twinkle ${cls}"><path fill="#FFE555" ${I2} d="M${x} ${y - 9}l3 6 6 3-6 3-3 6-3-6-6-3 6-3z"/></g>`;
  /* ---------- one scene per lesson (what the lesson is about, visible from the map) ---------- */
  const ART = {
    '1.1': ['rock', `<g transform="translate(-6 -10)"><path ${I} fill="#FFFBEF" d="M-50 0C-48-32-22-54 12-54C38-54 52-40 56-26"/><path ${I} fill="none" d="M-32-8C-32-28-24-38-14-42M-12-4C-12-28-4-40 6-46M8-2C8-26 16-38 24-44M28-4C28-22 34-32 42-36"/><path ${I} fill="#FFFBEF" d="M50-34C60-48 80-48 86-36C90-26 82-16 70-18L56-20z"/><circle cx="74" cy="-34" r="3" fill="#222"/></g><path ${I} fill="#C99A5A" d="M-78 4l10-18h8l4 18z"/>`],
    '1.2': ['round', `<path ${I} fill="#E5484D" d="M-44 6L0-62L44 6z"/><path ${I} fill="none" d="M0-62V6M-44 6L0-62L44 6"/><path ${I} fill="#FFE555" d="M-10 6L0-20L10 6z"/>${palm(66, .55)}`],
    '1.3': ['long', `<g transform="translate(-4 -6)"><path ${I} fill="#F2C3A0" d="M-60-4C-60-20-46-30-30-30H6L12-62C14-72 30-72 30-62L26-24C24-10 14-4 0-4z"/><path ${I} fill="#E5484D" class="is-pulse-o" style="transform-origin:-12px -22px" d="M-36-30C-30-44 0-46 4-30z"/><circle ${I} fill="#F2C3A0" cx="22" cy="-70" r="10"/></g>`],
    '1.4': ['round', `<g transform="translate(-30 -6)"><path ${I} fill="#F4A259" d="M-26 0C-30-30 10-38 16-14C20 0 6 4-4 0z"/><path ${I} fill="none" d="M-14-8C-16-20-4-24 2-16"/><path ${I} fill="none" d="M16-4C22-8 26-18 22-26M14-12C18-22 14-30 10-32"/></g><g transform="translate(36 -4)"><ellipse ${I} fill="#E5484D" cx="0" cy="-10" rx="22" ry="14"/><path ${I} fill="none" d="M-20-4l-10 8M-16 0l-6 10M20-4l10 8M16 0l6 10M-12-22l-8-12M12-22l8-12"/><circle cx="-6" cy="-14" r="2.5" fill="#222"/><circle cx="6" cy="-14" r="2.5" fill="#222"/></g>`],
    '1.5': ['long', `<path ${I} fill="#FFFFFF" d="M-44 4V-40H44V4z"/><path ${I} fill="#5B8DEF" d="M-52-40L0-72L52-40z"/><path fill="#E5484D" d="M-8-30h16v10h10v16H8V6H-8V-4h-10v-16h10z" transform="translate(0 4) scale(.8)"/><path ${I} fill="none" d="M-8-26h16v10h10v16H8v10H-8V0h-10v-16h10z" transform="translate(0 3) scale(.8)"/>`],
    '2.1': ['round', `<circle class="is-glow" cx="-56" cy="-72" r="18" fill="#FFE555" ${I}/><path ${I} fill="#FFFFFF" d="M8 6L14-78h10l6 84z"/><g transform="translate(19 -80)"><g class="is-spin"><path ${I} fill="#FFFFFF" d="M0 0L-6-46L6-46z"/><path ${I} fill="#FFFFFF" d="M0 0L-6-46L6-46z" transform="rotate(120)"/><path ${I} fill="#FFFFFF" d="M0 0L-6-46L6-46z" transform="rotate(240)"/></g><circle r="6" fill="#FFE555" ${I}/></g>`],
    '2.2': ['round', `<path ${I} fill="#8A5A3B" d="M-34 4l34-10 34 10M-30-6l30 12 30-12"/><path class="is-flicker" ${I} fill="#F4A259" d="M-18-4C-24-24-6-30-4-46C6-34 22-26 14-4z"/><path ${I} fill="#FFE555" d="M-8-6C-10-16 0-20 0-28C6-20 10-14 6-6z"/><path ${I} fill="#7C8796" d="M-30-56h60v-6h-60zM-26-62C-26-82 26-82 26-62"/><g class="is-smoke"><circle cx="0" cy="-94" r="7" fill="#E6E6E6" ${I2}/></g>`],
    '2.3': ['twin', `<g transform="translate(-48 -8)"><rect ${I} fill="#5B8DEF" x="-14" y="-40" width="28" height="44" rx="4"/><rect ${I} fill="#FFE555" x="-6" y="-48" width="12" height="8"/><path ${I} fill="none" d="M14-20C40-20 40-52 64-52"/></g><g transform="translate(40 -14)"><circle class="is-glow" ${I} fill="#FFF3A6" cx="0" cy="-48" r="18"/><path ${I} fill="none" d="M-6-30v14h12v-14M-5-44l5 6 5-6"/><path ${I} fill="none" d="M0-16v30"/></g>`],
    '2.4': ['round', `${tree(-40, 1.1)}<circle ${I} fill="#E5484D" cx="-50" cy="-44" r="5"/><circle ${I} fill="#E5484D" cx="-30" cy="-52" r="5"/><g transform="translate(36 -4)" class="is-hop"><ellipse ${I} fill="#FFFFFF" cx="0" cy="-12" rx="18" ry="13"/><circle ${I} fill="#FFFFFF" cx="16" cy="-26" r="9"/><path ${I} fill="#FFFFFF" d="M14-34l-2-16 6 2 2 14M22-32l4-14 4 4-4 12"/><circle cx="19" cy="-27" r="2" fill="#222"/></g>`],
    '3.1': ['rock', `<g transform="translate(0 -44)">${[[-30, -16], [0, -16], [30, -16], [-30, 14], [0, 14], [30, 14]].map(([x, y], k) => `<circle class="is-jiggle d${k % 3}" ${I} fill="${k % 2 ? '#5B8DEF' : '#B7A6F0'}" cx="${x}" cy="${y}" r="13"/>`).join('')}</g><path ${I} fill="none" d="M-52-8h104"/>`],
    '3.2': ['rock', `<path ${I} fill="#9C9488" d="M-70 6V-60L-30-66V6z"/><path class="is-fall" fill="#7FD0F0" ${I} d="M-30-62C-14-60-10-40-10-20V6H-28z"/><ellipse ${I} fill="#7FD0F0" cx="20" cy="2" rx="40" ry="10"/><path ${I} fill="#C9D1DC" d="M30-30l14-22 14 22z"/>`],
    '3.3': ['round', `<g transform="translate(-34 -6)"><path ${I} fill="#BFE8FF" d="M-24 2V-38H24V2z"/><path fill="#fff" d="M-16-32h8v18h-8z" opacity=".7"/><path class="is-drip" ${I} fill="#7FD0F0" d="M20 2c4 6 8 8 4 12c-4 2-8-2-4-12z"/></g><circle class="is-glow" cx="48" cy="-70" r="18" fill="#FFE555" ${I}/><path ${I} fill="#E5A86B" d="M30 4L44-30L58 4z"/><path ${I} fill="#F3A6C8" d="M34-30C30-44 58-44 54-30z"/>`],
    '3.4': ['round', `<path ${I} fill="#5B4A3A" d="M-36-30H36L28 4H-28z"/><path ${I} fill="#7ED957" d="M-36-30C-30-36 30-36 36-30C30-24-30-24-36-30z"/><g class="is-bubbles"><circle cx="-12" cy="-44" r="6" fill="#7ED957" ${I2}/><circle cx="10" cy="-54" r="8" fill="#7ED957" ${I2}/><circle cx="-2" cy="-70" r="5" fill="#7ED957" ${I2}/></g>${spark(-56, -50)}${spark(58, -40, 'd2')}`],
    '4.1': ['rock', `<path ${I} fill="#5B8DEF" d="M-54 4A54 54 0 0 1 54 4z"/><path ${I} fill="#A0714F" d="M-42 4A42 42 0 0 1 42 4z"/><path ${I} fill="#F4A259" d="M-28 4A28 28 0 0 1 28 4z"/><path ${I} fill="#E5484D" d="M-14 4A14 14 0 0 1 14 4z"/>`],
    '4.2': ['rock', `<path ${I} fill="#A0714F" d="M-62 8L-18-70H16L60 8z"/><path ${I} fill="#E8590C" d="M-18-70H16L8-56L0-64L-8-54z"/><path fill="#E8590C" ${I} d="M-6-60C-12-38-2-28-12-12C-2-20 4-34 2-48z"/><g class="is-smoke"><circle cx="-2" cy="-88" r="11" fill="#E6E6E6" ${I}/></g><g class="is-smoke d2"><circle cx="10" cy="-96" r="8" fill="#E6E6E6" ${I}/></g>`],
    '4.3': ['twin', `<path ${I} fill="none" d="M-14-4L-4-14L-10-24L2-34"/><g class="is-shake"><path ${I} fill="#FFFFFF" d="M20-4V-46H74V-4z"/><path ${I} fill="#E5484D" d="M14-46L47-70L80-46z"/><rect ${I} fill="#7FD0F0" x="30" y="-36" width="14" height="14"/><rect ${I} fill="#7FD0F0" x="52" y="-36" width="14" height="14"/></g><path ${I} fill="none" d="M-80-40h14l6-16 8 30 8-40 8 34 6-8h14"/>`],
    '4.4': ['long', `<ellipse ${I} fill="#7FD0F0" cx="-10" cy="4" rx="46" ry="12"/><path ${I} fill="none" d="M44 4V-40M54 4V-32M62 4V-44"/><path ${I} fill="#8A5A3B" d="M42-48h4v10h-4zM60-52h4v10h-4z"/><g class="is-hop"><ellipse ${I} fill="#7ED957" cx="-14" cy="-6" rx="14" ry="9"/><circle ${I} fill="#7ED957" cx="-20" cy="-14" r="5"/><circle ${I} fill="#7ED957" cx="-8" cy="-14" r="5"/><circle cx="-20" cy="-14" r="2" fill="#222"/><circle cx="-8" cy="-14" r="2" fill="#222"/></g><path ${I} fill="#3FA34D" d="M-72 0c-4-20 6-30 10-40c2 14-4 28-10 40z"/>`],
    '5.1': ['round', `<path ${I} fill="#FFFFFF" d="M-40 6V-40H40V6z"/><path ${I} fill="#5B8DEF" d="M-46-40A46 34 0 0 1 46-40z"/><g transform="rotate(-24 0 -58)"><rect ${I} fill="#FFE555" x="-6" y="-84" width="36" height="14" rx="3"/></g><path ${I} fill="#FFFFFF" d="M-20-16C-10-28 10-28 20-16C10-4-10-4-20-16z"/><circle ${I} fill="#5B8DEF" cx="0" cy="-16" r="6"/>${spark(58, -78)}`],
    '5.2': ['rock', `<path ${I} fill="#FFFFFF" d="M-56 4V-56H-36V4z"/><path ${I} fill="#E5484D" d="M-62-56L-46-74L-30-56z"/><rect ${I} fill="#FFE555" x="-52" y="-52" width="12" height="10"/><g class="isd-cards">${[-6, 18, 42].map(x => `<rect ${I} fill="#F6F0E2" x="${x}" y="-46" width="8" height="46"/><rect x="${x}" y="-30" width="8" height="8" fill="#222"/>`).join('')}</g><g class="isd-on"><path class="is-beam-h" d="M-40-26H90" stroke="#FFE555" stroke-width="7" stroke-linecap="round" opacity=".9"/></g>`],
    '5.3': ['twin', `<path ${I} fill="#6E6A63" d="M20 4C16-30 40-56 64-50C84-46 90-20 86 4z"/><path ${I} fill="#222" d="M42 4C42-16 52-28 62-28C72-28 76-14 76 4z"/><g class="isd-on"><circle class="is-glow" cx="60" cy="-12" r="10" fill="#FFE555" ${I2}/></g><g transform="translate(-42 -24) rotate(-30)"><rect ${I} fill="#C9E8FF" x="-24" y="-6" width="48" height="12" rx="3"/><path fill="none" stroke="#fff" stroke-width="3" d="M-14-2h10"/></g><path ${I} fill="none" d="M-42-24V4"/>`],
    '5.4': ['round', `<circle class="is-glow" ${I} fill="#FFE555" cx="-42" cy="-48" r="22"/><g class="is-orbit" style="transform-origin:-42px -48px"><circle ${I} fill="#5B8DEF" cx="22" cy="-48" r="12"/></g><path ${I} fill="none" stroke-dasharray="4 8" d="M22-48A64 22 0 1 1-106-48"/><circle ${I} fill="#D6D6D6" cx="54" cy="-74" r="7"/>`],
    '5.5': ['round', `<path ${I} fill="#2C3E72" d="M0-90A44 44 0 0 1 0-2z"/><path ${I} fill="#7FD0F0" d="M0-90A44 44 0 0 0 0-2z"/><circle ${I} fill="none" cx="0" cy="-46" r="44"/><path ${I} fill="#8CCB5E" d="M-30-60c10-6 22 2 22 10s-12 10-18 18c-8-6-12-20-4-28zM8-26c6-8 20-6 22 4c-6 8-16 10-22-4z"/><circle fill="#FFFFFF" cx="26" cy="-70" r="2"/><circle fill="#FFFFFF" cx="34" cy="-50" r="2"/>`],
    '5.6': ['long', `<circle class="is-glow" cx="66" cy="-78" r="16" fill="#FFE555" ${I}/><ellipse ${I} fill="#E6DCC6" cx="-10" cy="-4" rx="40" ry="12"/><path ${I} fill="#7C8796" d="M-10-4L-10-40L4-4z"/><path class="isd-shadow" fill="#3C3C3C" opacity=".5" d="M-12-2L-48-2L-40 2z"/><g class="isd-on"><path ${I} fill="none" d="M-70 4V-60"/><path ${I} fill="#FFE555" d="M-70-60l26 8-26 8z"/></g>`],
    '6.1': ['rock', `<g transform="translate(-30 -8)"><path ${I} fill="#C9D1DC" d="M-14 6L0-60L14 6z"/><path ${I} fill="none" d="M-10-10h20M-6-30h12M-20-48h40"/></g><g transform="translate(40 -4)"><rect ${I} fill="#F4A259" x="-16" y="-24" width="12" height="28"/><rect ${I} fill="#C9D1DC" x="4" y="-24" width="12" height="28"/></g><path class="is-flash" ${I} fill="#FFE555" d="M50-78l-12 22h10l-8 18 20-26H50l8-14z"/>`],
    '6.2': ['round', `<path ${I} fill="#7FD0F0" d="M-30 4V-40H30V4z"/><path ${I} fill="#C9D1DC" d="M-36-40h72v-10h-72z"/><path ${I} fill="none" d="M-30-50L-30-70M30-50L30-70M-30-70H30"/><path ${I} fill="#FFE555" d="M4-30L-8-10H2L-6 2L12-18H2l8-12z"/><g class="is-drip"><path ${I} fill="#7FD0F0" d="M44-10c4 6 8 8 4 12c-4 2-8-2-4-12z"/></g>`],
    '6.3': ['long', `<circle ${I} fill="#E5484D" cx="-34" cy="-24" r="26"/><circle ${I} fill="#222" cx="-34" cy="-24" r="8"/><path ${I} fill="none" d="M-34-50C0-50 10-20 40-20H70"/><path ${I} fill="none" stroke-width="7" d="M40-20H70"/><path stroke="#E08A3C" stroke-width="3" d="M70-20h14"/>`],
    '6.4': ['round', `<rect ${I} fill="#C9D1DC" x="-46" y="-30" width="52" height="30" rx="4"/><g class="is-lever" style="transform-origin:-20px -30px"><path ${I} fill="none" stroke-width="5" d="M-20-30L4-62"/><circle ${I} fill="#E5484D" cx="4" cy="-62" r="7"/></g><g transform="translate(46 -30)"><circle class="isd-bulb" ${I} fill="#FFF3A6" r="18"/><path ${I} fill="none" d="M-6 18v10h12v-10M-5 4l5 6 5-6"/></g>`],
    '6.5': ['long', `<path ${I} fill="none" d="M-80-60C-40-30 0-30 40-60S80-80 90-60"/>${[[-60, -46], [-30, -38], [0, -40], [30, -50], [62, -64]].map(([x, y], k) => `<circle class="is-glow d${k % 3}" ${I2} fill="${['#FFE555', '#F3A6C8', '#7FD0F0', '#7ED957', '#F4A259'][k]}" cx="${x}" cy="${y + 12}" r="8"/>`).join('')}<path ${I} fill="none" d="M-80-60V4M90-60V4"/>`],
  };
  /* short label on the map, the island's own name, and a question to wonder about (official lesson titles come from the course) */
  const META = {
    '1.1': ['Skeletons', 'Fossil Bay', 'What would you look like without any bones?'], '1.2': ['Why skeletons', 'Tent Peak', 'Why does a tent fall down when you take the poles out?'],
    '1.3': ['Muscles', 'Strongarm Isle', 'Bones cannot move on their own – so what pulls them?'], '1.4': ['Kinds of skeletons', 'Shell Shore', 'Where is a crab\'s skeleton – inside or outside?'],
    '1.5': ['Medicines', 'Clinic Cay', 'How can tiny germs make a big person ill?'], '2.1': ['Energy around us', 'Windmill Isle', 'Where does the energy in the wind come from?'],
    '2.2': ['Energy transfers', 'Campfire Key', 'How does the heat get from the fire into the pot?'], '2.3': ['Energy changes', 'Battery Bluff', 'What does a battery turn into when a lamp lights up?'],
    '2.4': ['Energy for life', 'Orchard Isle', 'Where does a rabbit get its energy from?'], '3.1': ['Particles', 'Bead Rock', 'What is everything made of, if you look really closely?'],
    '3.2': ['Solids and liquids', 'Waterfall Rock', 'Why can water flow but a rock cannot?'], '3.3': ['Melting', 'Thaw Island', 'Why does an ice lolly drip on a hot day?'],
    '3.4': ['Reactions', 'Fizz Cove', 'Can you ever un-bake a cake?'], '4.1': ['Inside the Earth', 'Layer Dome', 'What would you find if you dug to the centre of the Earth?'],
    '4.2': ['Volcanoes', 'Volcano Peak', 'Where does the red-hot lava come from?'], '4.3': ['Earthquakes', 'Rumble Isle', 'Why does the ground suddenly shake?'],
    '4.4': ['Habitats', 'Marsh Isle', 'Why can a frog live here but a camel cannot?'], '5.1': ['How we see', 'Eye Observatory', 'Can you see anything in a room with no light at all?'],
    '5.2': ['Straight lines', 'Beacon Rock', 'Can light bend round a corner to reach a boat?'], '5.3': ['Reflection', 'Mirror Cove', 'How can you send light into a cave that the Sun never reaches?'],
    '5.4': ['Solar system', 'Orbit Isle', 'Why does the Moon shine if it makes no light?'], '5.5': ['Day and night', 'Twilight Isle', 'Where does the Sun go at night?'],
    '5.6': ['Shadows', 'Sundial Shore', 'Why is your shadow long in the morning but short at midday?'], '6.1': ['Conductors', 'Pylon Point', 'Which things let electricity flow through them?'],
    '6.2': ['Water and electricity', 'Water Tower Isle', 'Why must you never touch a switch with wet hands?'], '6.3': ['Insulators', 'Cable Cay', 'Why is a wire covered in plastic?'],
    '6.4': ['Switches', 'Switch Isle', 'How does a switch turn a lamp off without unplugging it?'], '6.5': ['More components', 'Fairy-light Isle', 'What happens to the lamps when you add more of them?'],
  };
  /* what each island teaches, in one sentence the learner keeps in the Explorer's notebook */
  const RULE = {
    '1.1': 'Bones join together to make a skeleton.', '1.2': 'A skeleton holds the body up, protects organs and helps us move.', '1.3': 'Muscles pull on bones to move them; muscles work in pairs.',
    '1.4': 'Some animals have a skeleton inside, some have a hard skeleton outside, some have none.', '1.5': 'Germs can make us ill; medicines help some illnesses but must be used safely.',
    '2.1': 'Energy is all around us: in light, heat, sound, movement and food.', '2.2': 'Energy moves from one place to another – heat moves from hot things to colder things.',
    '2.3': 'Energy changes from one type to another, like stored energy in a battery into light.', '2.4': 'Living things get their energy from food; plants get theirs from sunlight.',
    '3.1': 'Everything is made of tiny particles.', '3.2': 'Solids keep their shape; liquids flow and take the shape of their container.',
    '3.3': 'Heating melts a solid into a liquid; cooling turns it back into a solid.', '3.4': 'Some changes make new materials and cannot be undone, like burning or baking.',
    '4.1': 'The Earth has layers: crust, mantle, outer core and inner core.', '4.2': 'Volcanoes form where hot melted rock from inside the Earth comes up through the crust.',
    '4.3': 'Earthquakes happen when big pieces of the Earth\'s crust move suddenly.', '4.4': 'Each habitat gives its animals and plants what they need to live.',
    '5.1': 'We see things when light from them goes into our eyes.', '5.2': 'Light travels in straight lines, so it cannot bend round corners.',
    '5.3': 'Light bounces (reflects) off surfaces; shiny, smooth surfaces reflect the most.', '5.4': 'The Sun makes light; the Moon and planets only reflect sunlight.',
    '5.5': 'The Earth spins, so the side facing the Sun has day and the other side has night.', '5.6': 'A shadow forms where light is blocked; a high Sun makes a short shadow.',
    '6.1': 'Metals let electricity flow through them – they are conductors.', '6.2': 'Water can conduct electricity, so wet hands and electricity are dangerous.',
    '6.3': 'Insulators like plastic stop electricity; they keep wires safe to touch.', '6.4': 'A switch opens or closes the gap in a circuit to turn it off or on.',
    '6.5': 'Adding more lamps to a circuit makes each one dimmer; adding cells makes them brighter.',
  };
  // the wrong-but-tempting rules a learner might write instead (only for mission islands)
  const NOT_RULE = { '5.2': ['Light can bend round a wall if it is bright enough.', 'Light only travels in straight lines when you use a torch.'],
    '5.3': ['Only mirrors can reflect light.', 'Dark, dull things reflect the most light.'], '5.6': ['Shadows are longest at midday.', 'Shadows come from the object giving out dark light.'] };
  /* gentle sea music made in the browser (no audio files): soft waves plus a slow pentatonic marimba. Off until the learner turns it on. */
  /* generated music, one style per world: the instrument, scale, speed and background sound change with the place */
  const Music = (function () {
    let ctx = null, master = null, timer = null, on = false, key = 4, built = 0, amb = [], bar = 0, beat = 0.42, delay = null;
    const hz = m => 440 * Math.pow(2, (m - 69) / 12);
    const STYLE = {
      1: { beat: 0.46, wave: 'triangle', vib: 5, notes: [67, 69, 71, 74, 76, 79], bass: [43, 48, 50, 45], amb: 'rustle', extra: 'bird', dens: 0.5, vol: 0.09 },   // forest: flute and birdsong
      2: { beat: 0.56, wave: 'sine', notes: [62, 64, 65, 69, 71, 74], bass: [38, 41, 43, 36], amb: 'deep', extra: 'bubble', dens: 0.4, dur: 2.4, echo: 0.42 },   // reef: slow, echoing, bubbles
      3: { beat: 0.34, wave: 'triangle', notes: [69, 72, 74, 76, 79, 81], bass: [45, 45, 43, 40], amb: 'wind', drone: 52, dens: 0.6, dur: 0.6 },   // mountains: plucked folk tune over a drone, wind
      4: { beat: 0.42, wave: 'sine', notes: [72, 74, 76, 79, 81, 84], bass: [48, 53, 55, 50], amb: 'waves', dens: 0.55 },   // islands: the sea music as before
      5: { beat: 0.44, wave: 'sine', notes: [72, 74, 76, 79, 81, 84], bass: [48, 45, 41, 43], amb: 'pad', extra: 'blip', dens: 0.45, vol: 0.05, dur: 2.2, echo: 0.44 },   // galaxy: a calm music box among the stars (major pentatonic, soft pad)
      6: { beat: 0.26, wave: 'square', notes: [60, 64, 67, 69, 72, 76], bass: [36, 41, 43, 38], amb: null, extra: 'drums', dens: 0.6, vol: 0.04, dur: 0.3 },   // city: bouncy synth with a beat
    };
    const st = () => STYLE[key] || STYLE[4];
    function noise(sec) { const len = ctx.sampleRate * sec, buf = ctx.createBuffer(1, len, ctx.sampleRate), d = buf.getChannelData(0); let last = 0;
      for (let i = 0; i < len; i++) { last = (last + 0.02 * (Math.random() * 2 - 1)) / 1.02; d[i] = last * 3.5; } return buf; }
    function whiteBuf(sec) { const len = ctx.sampleRate * sec, buf = ctx.createBuffer(1, len, ctx.sampleRate), d = buf.getChannelData(0); for (let i = 0; i < len; i++) d[i] = Math.random() * 2 - 1; return buf; }
    // the background sound of the world: sea waves, leaves, deep water, wind or a space pad
    function ambience(kind) { amb.forEach(n => { try { n.stop(); } catch (e) { } }); amb = []; if (!kind) return;
      const g = ctx.createGain(); g.connect(master);
      if (kind === 'pad') { g.gain.value = 0.035; const f = ctx.createBiquadFilter(); f.type = 'lowpass'; f.frequency.value = 500; f.connect(g);
        [48, 55, 64].forEach(m => { const o = ctx.createOscillator(); o.type = 'triangle'; o.frequency.value = hz(m); o.connect(f); o.start(); amb.push(o); }); return; }
      const src = ctx.createBufferSource(); src.buffer = kind === 'rustle' ? whiteBuf(3) : noise(4); src.loop = true; const f = ctx.createBiquadFilter();
      const set = { waves: ['lowpass', 700, 0.18], rustle: ['highpass', 3000, 0.012], deep: ['lowpass', 260, 0.16], wind: ['bandpass', 500, 0.35] }[kind];
      f.type = set[0]; f.frequency.value = set[1]; g.gain.value = set[2];
      const lfo = ctx.createOscillator(), lg = ctx.createGain(); lfo.frequency.value = kind === 'wind' ? 0.08 : 0.12;
      if (kind === 'wind') { lg.gain.value = 350; lfo.connect(lg); lg.connect(f.frequency); } else { lg.gain.value = set[2] * 0.65; lfo.connect(lg); lg.connect(g.gain); }
      lfo.start(); src.connect(f); f.connect(g); src.start(); amb.push(src, lfo); }
    function out() { return delay || master; }
    function note(freq, t, vol, dur, wave, vib) { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = wave; o.frequency.value = freq;
      if (vib) { const l = ctx.createOscillator(), lg = ctx.createGain(); l.frequency.value = vib; lg.gain.value = freq * 0.012; l.connect(lg); lg.connect(o.frequency); l.start(t); l.stop(t + dur + 0.05); }
      g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.02); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); o.connect(g); g.connect(out()); o.start(t); o.stop(t + dur + 0.05); }
    function sweep(f0, f1, t, dur, vol, wave = 'sine') { const o = ctx.createOscillator(), g = ctx.createGain(); o.type = wave; o.frequency.setValueAtTime(f0, t); o.frequency.exponentialRampToValueAtTime(f1, t + dur);
      g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + dur); o.connect(g); g.connect(master); o.start(t); o.stop(t + dur + 0.02); }
    function hat(t) { const s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain(); s.buffer = whiteBuf(0.05); f.type = 'highpass'; f.frequency.value = 7000; g.gain.value = 0.05; s.connect(f); f.connect(g); g.connect(master); s.start(t); }
    function build() { const S = st(); ambience(S.amb); if (delay) { delay.disconnect(); delay = null; }
      if (S.echo) { delay = ctx.createGain(); const d = ctx.createDelay(1), fb = ctx.createGain(); d.delayTime.value = S.echo; fb.gain.value = 0.35; delay.connect(master); delay.connect(d); d.connect(fb); fb.connect(d); d.connect(master); }
      built = key; }
    function tick() { const S = st(), t0 = ctx.currentTime + 0.05, vol = S.vol || 0.05;
      note(hz(S.bass[bar % 4]), t0, S.wave === 'square' ? 0.04 : 0.06, beat * 7, S.wave === 'square' ? 'triangle' : 'sine');
      if (S.drone) note(hz(S.drone), t0, 0.025, beat * 8, 'sawtooth');
      for (let i = 0; i < 8; i++) { const t = t0 + i * beat;
        if (S.arp) note(hz(S.notes[(i * 2 + bar) % S.notes.length]), t, vol, beat * 1.6, S.wave);
        else if (Math.random() < S.dens) note(hz(S.notes[Math.floor(Math.random() * S.notes.length)]) * (Math.random() < .2 ? .5 : 1), t, vol, S.dur || 1.4, S.wave, S.vib);
        if (S.extra === 'drums') { if (i % 4 === 0) sweep(140, 45, t, 0.25, 0.35); if (i % 2) hat(t); if (i % 4 === 2) sweep(220, 120, t, 0.12, 0.12, 'triangle'); } }
      if (S.extra === 'bird' && Math.random() < 0.6) { const t = t0 + Math.random() * beat * 6; for (let j = 0; j < 3; j++) sweep(2400 + Math.random() * 900, 3600, t + j * 0.09, 0.07, 0.03); }
      if (S.extra === 'bubble') for (let j = 0; j < 3; j++) if (Math.random() < 0.6) sweep(300 + Math.random() * 300, 1200, t0 + Math.random() * beat * 7, 0.12, 0.05);
      if (S.extra === 'blip' && Math.random() < 0.5) note(hz([88, 91, 96][Math.floor(Math.random() * 3)]), t0 + Math.random() * beat * 7, 0.012, 0.6, 'sine');   // a faint twinkle
      bar++; }
    function start(mode) { beat = st().beat * (mode === 'happy' ? 0.7 : 1); clearInterval(timer); if (!ctx) { const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return false; ctx = new AC(); master = ctx.createGain(); master.gain.value = 0.7; master.connect(ctx.destination); }
      if (built !== key) build(); ctx.resume(); tick(); timer = setInterval(tick, beat * 8000); on = true; return true; }
    function stop() { clearInterval(timer); timer = null; if (ctx) ctx.suspend(); on = false; }
    // switch to another world's music; restarts at once if music is playing
    function use(k) { if (!STYLE[k] || k === key) return; key = k; if (on) start(); }
    document.addEventListener('visibilitychange', () => { if (!ctx || !on) return; if (document.hidden) ctx.suspend(); else ctx.resume(); });
    // music only on a world map, its story and its mission pages: a stage without a world (Stage 7–9, IGCSE …) is silent
    window.addEventListener('hashchange', () => { const m = location.hash.match(/^#stage-(\d+)/); if (on && !(location.hash.startsWith('#isle-') || (m && world(+m[1])))) stop(); });
    const duck = d => { if (master && ctx) master.gain.setTargetAtTime(d ? 0.18 : 0.7, ctx.currentTime, 0.2); };   // quieter while the guide speaks
    return { start, stop, duck, use, get on() { return on; }, get key() { return key; } };
  })();
  /* a specimen for the display cabinet, won with the island's 3rd star */
  const SPECIMEN = { '1.1': ['🦴', 'Fossil bone'], '1.2': ['⛺', 'Tent pole'], '1.3': ['💪', 'Muscle model'], '1.4': ['🐚', 'Sea shell'], '1.5': ['🧼', 'Soap bar'],
    '2.1': ['🌬️', 'Wind vane'], '2.2': ['🫖', 'Copper kettle'], '2.3': ['🔋', 'Old battery'], '2.4': ['🍎', 'Golden apple'],
    '3.1': ['🔮', 'Particle bead'], '3.2': ['💧', 'Waterfall drop'], '3.3': ['🧊', 'Ice crystal'], '3.4': ['🧪', 'Fizz bottle'],
    '4.1': ['🌍', 'Layer globe'], '4.2': ['🌋', 'Lava rock'], '4.3': ['📈', 'Quake chart'], '4.4': ['🐸', 'Frog statue'],
    '5.1': ['👁️', 'Eye lens'], '5.2': ['🔦', 'Beacon lamp'], '5.3': ['🪞', 'Pocket mirror'], '5.4': ['🌙', 'Moon stone'], '5.5': ['🌗', 'Day-night globe'], '5.6': ['🕰️', 'Mini sundial'],
    '6.1': ['🔩', 'Copper bolt'], '6.2': ['🚰', 'Water tap'], '6.3': ['🧵', 'Cable reel'], '6.4': ['🎚️', 'Golden switch'], '6.5': ['💡', 'Fairy light'] };
  /* five minutes at home with things every family has (always safe; an adult helps where it says so) */
  const HOME = {
    '1.1': 'Gently feel the bones in your hand. How many can you count?', '1.2': 'Build a tent from a blanket and two chairs. What happens if you take a chair away?',
    '1.3': 'Bend and straighten your arm with your other hand on the top of it. Which muscle gets fat and hard?', '1.4': 'Find a picture of a snail, a crab and a fish. Which ones have a skeleton outside?',
    '1.5': 'Wash your hands for 20 seconds while singing Happy Birthday twice.', '2.1': 'Walk round your home and list 5 things that use energy.',
    '2.2': 'With an adult, hold a metal spoon and a wooden spoon in a cup of warm water. Which one gets warm first?', '2.3': 'Find 3 things at home that use batteries. What does each one turn the energy into?',
    '2.4': 'Write down what you ate today. Where did each food get its energy from?', '3.1': 'Put a drop of food colouring in a glass of water and watch the particles spread.',
    '3.2': 'Pour water and then rice into a cup. Which one takes the shape of the cup?', '3.3': 'Put an ice cube on a plate in the sun and one in the shade. Which melts first?',
    '3.4': 'With an adult, mix a spoon of baking soda with a little vinegar. What new thing appears?', '4.1': 'Cut a peach or an egg in half (ask an adult). How is it like the layers of the Earth?',
    '4.2': 'Draw a volcano and label the crater, the lava and the magma inside.', '4.3': 'Shake a table gently with blocks on top. Which tower falls first: tall or wide?',
    '4.4': 'Look out of a window or in a park. Name one animal and say what it needs from its habitat.', '5.1': 'Sit in a dark room for one minute. What can you see? Then open the curtain a little.',
    '5.2': 'Shine a torch through a straight drinking straw, then through a bent one. Which lets the light through?', '5.3': 'Shine a torch on foil, paper and a jumper. Which looks brightest?',
    '5.4': 'Look at the Moon tonight (never at the Sun). Draw its shape and look again next week.', '5.5': 'With an adult, shine a torch on a ball and turn it slowly. Where is day and where is night?',
    '5.6': 'Stand a pen in play dough by a window. Mark its shadow in the morning and at lunchtime.', '6.1': 'Find 5 metal things and 5 plastic things at home. Which group would let electricity through?',
    '6.2': 'Make a poster: “Dry hands only!” for the light switch in your bathroom.', '6.3': 'Look at a phone charger cable (unplugged). What covers the metal wires, and why?',
    '6.4': 'Count the switches in one room. What does each one turn on?', '6.5': 'Look at a string of fairy lights (with an adult). What happens if one bulb is loose?',
  };
  /* Captain Shelly the sea turtle: tells the story and introduces each island group */
  const TALK = { 1: 'Ahoy! These islands are full of bones and muscles. Let\'s find out what holds your body up!',
    2: 'Feel that breeze? Energy is everywhere here. Follow it from the Sun to your lunch!', 3: 'Everything here is made of tiny particles. Some melt, some flow, some change for ever!',
    4: 'Hold on tight – the ground rumbles here! Let\'s dig to the centre of the Earth.', 5: 'It\'s getting dark… We need light! Help me light the beacon and fix the sundial.',
    6: 'Zap! The last group. Switch on the circuits, and the treasure is just ahead!' };
  const turtle = (s = 1) => `<g transform="scale(${s})"><ellipse cx="0" cy="6" rx="34" ry="8" fill="#5FB6CE" opacity=".6"/>
    <path ${I} fill="#7ED957" d="M-30 0c-8-4-14 0-14 6M30 0c8-4 14 0 14 6M-20 10l-10 10M20 10l10 10"/><ellipse ${I} fill="#3FA34D" cx="0" cy="-6" rx="30" ry="20"/>
    <path ${I2} fill="none" d="M-14-20l6 14-6 12M14-20l-6 14 6 12M-8-6h16"/><circle ${I} fill="#7ED957" cx="36" cy="-16" r="13"/><g class="g-eye"><circle cx="40" cy="-19" r="3" fill="#222"/></g><ellipse class="g-mouth" cx="39" cy="-10" rx="5" ry="3.5" fill="#7A2E2E"/>
    <path ${I} fill="#E5484D" d="M24-28l18-8 2 6-18 6z"/><path ${I} fill="#FFFFFF" d="M28-30h14v-6h-14z"/></g>`;
  // the guide of each world, drawn the same size as the turtle around (0,0)
  const GUIDES = {
    owl: `<ellipse cx="0" cy="8" rx="28" ry="6" fill="#000" opacity=".12"/><path ${I2} fill="none" d="M-10 4l-3 7M-5 4v8M5 4v8M10 4l3 7"/><path ${I} fill="#8A5A3B" d="M-24-34l-6-14 14 8zM24-34l6-14-14 8z"/><path ${I} fill="#8A5A3B" d="M-26 4C-30-20-22-40 0-40C22-40 30-20 26 4z"/>
      <path ${I} fill="#F6DFA6" d="M-14 2C-16-12-10-18 0-18C10-18 16-12 14 2z"/><path ${I} fill="#6E4630" class="g-flap" d="M-24-18c-12 4-14 16-6 22c3-8 6-14 6-22z"/><path ${I} fill="#6E4630" class="g-flap r" d="M24-18c12 4 14 16 6 22c-3-8-6-14-6-22z"/>
      <circle ${I} fill="#FFFFFF" cx="-10" cy="-27" r="9"/><circle ${I} fill="#FFFFFF" cx="10" cy="-27" r="9"/><g class="g-eye"><circle fill="#222" cx="-9" cy="-26" r="4"/><circle fill="#222" cx="11" cy="-26" r="4"/></g>
      <ellipse class="g-mouth" cx="0" cy="-15" rx="4" ry="4" fill="#7A2E2E"/><path ${I2} fill="#F4A259" d="M-4-21h8l-4 6z"/><path ${I2} fill="#3FA34D" d="M-20-8h40l-4 6h-32z"/>`,
    octopus: `<ellipse cx="0" cy="10" rx="34" ry="6" fill="#000" opacity=".12"/><g class="g-wiggle"><path ${I} fill="#B07CE0" d="M-24-8c-6 10-14 14-20 12c6-6 6-12 4-16zM-14-2c-2 10-6 14-12 16c4-6 2-12 0-16z"/></g><g class="g-wiggle r"><path ${I} fill="#B07CE0" d="M24-8c6 10 14 14 20 12c-6-6-6-12-4-16zM14-2c2 10 6 14 12 16c-4-6-2-12 0-16z"/></g>
      <ellipse ${I} fill="#C08AF0" cx="0" cy="-16" rx="26" ry="22"/><circle fill="#E1C6FF" cx="-14" cy="-26" r="4"/><circle fill="#E1C6FF" cx="16" cy="-10" r="3"/><circle ${I2} fill="#FFFFFF" cx="-8" cy="-16" r="6"/><circle ${I2} fill="#FFFFFF" cx="8" cy="-16" r="6"/><g class="g-eye"><circle fill="#222" cx="-7" cy="-15" r="3"/><circle fill="#222" cx="9" cy="-15" r="3"/></g>
      <ellipse class="g-mouth" ${I2} cx="0" cy="-5" rx="6" ry="4" fill="#7A2E2E"/><path ${I2} fill="#FFFFFF" d="M-16-36h32l-4-8h-24z"/><path ${I2} fill="#222" d="M-18-36h36v4h-36z"/>`,
    goat: `<ellipse cx="2" cy="10" rx="32" ry="6" fill="#000" opacity=".12"/><path ${I} fill="none" d="M-18 0v10M-8 2v8M10 2v8M18 0v10"/><ellipse ${I} fill="#FFFFFF" cx="-2" cy="-8" rx="26" ry="14"/><path ${I} fill="#FFFFFF" class="g-wag" d="M-27-14c-6-6-6-12-2-14c2 4 3 8 2 14z"/><path ${I} fill="#E5484D" d="M14-18l12 8 6-6"/>
      <g class="g-nod"><ellipse ${I} fill="#FFFFFF" cx="28" cy="-24" rx="12" ry="10"/><path ${I} fill="none" d="M24-32c-4-6-1-12 5-12M32-32c2-6 7-8 11-6"/><path ${I2} fill="#FFFFFF" class="g-flap" d="M17-28l-9-4 4 8z"/><g class="g-eye"><circle fill="#222" cx="32" cy="-26" r="2.5"/></g>
      <ellipse class="g-mouth" cx="35" cy="-18" rx="3.5" ry="3" fill="#7A2E2E"/><path ${I2} fill="#FFFFFF" d="M29-14l2 7 3-7z"/></g>`,
    robot: `<ellipse cx="0" cy="18" rx="28" ry="5" fill="#000" opacity=".12"/><path ${I} fill="none" d="M-8 10v6M8 10v6M-18-6l-12 8"/><path ${I} fill="none" class="g-wave" d="M18-6l12-10"/><rect ${I} fill="#E6EAF0" x="-18" y="-14" width="36" height="24" rx="6"/><rect ${I2} fill="#5B8DEF" x="-8" y="-8" width="16" height="10" rx="2"/>
      <path ${I2} fill="none" d="M0-46v-4"/><circle ${I2} fill="#E5484D" class="g-blink" cx="0" cy="-52" r="3"/><circle ${I} fill="#BFE8FF" cx="0" cy="-30" r="17"/><rect fill="#2C3E72" x="-11" y="-40" width="22" height="18" rx="6"/><g class="g-eye"><circle fill="#7FF5C8" cx="-5" cy="-34" r="3"/><circle fill="#7FF5C8" cx="5" cy="-34" r="3"/></g>
      <rect class="g-mouth" fill="#7FF5C8" x="-5" y="-28" width="10" height="4" rx="2"/>`,
    fox: `<ellipse cx="0" cy="12" rx="30" ry="5" fill="#000" opacity=".12"/><g class="g-wag"><path ${I} fill="#F4A259" d="M-12 2C-40 4-46-22-32-30C-32-18-24-8-10-8z"/><path ${I2} fill="#FFFFFF" d="M-38-24c-4-4-2-8 6-6c-2 4-3 5-6 6z"/></g><path ${I2} fill="none" d="M-6 6v6M6 6v6"/>
      <ellipse ${I} fill="#F4A259" cx="0" cy="-4" rx="15" ry="12"/><ellipse fill="#FFFFFF" cx="2" cy="-1" rx="7" ry="7"/><path ${I} fill="#F4A259" d="M-12-32l-4-12 12 7zM12-32l4-12-12 7z"/><path ${I} fill="#F4A259" d="M-14-20C-16-32-8-38 0-38C8-38 16-32 14-20C10-12-10-12-14-20z"/>
      <g class="g-eye"><circle fill="#222" cx="-6" cy="-26" r="2.5"/><circle fill="#222" cx="6" cy="-26" r="2.5"/></g><circle fill="#222" cx="0" cy="-21" r="2.5"/><ellipse class="g-mouth" cx="0" cy="-15" rx="3.5" ry="3" fill="#7A2E2E"/><path fill="none" stroke="#5B8DEF" stroke-width="4" stroke-linecap="round" d="M-15-26C-15-44 15-44 15-26"/><rect ${I2} fill="#5B8DEF" x="-19" y="-30" width="7" height="10" rx="3"/><rect ${I2} fill="#5B8DEF" x="12" y="-30" width="7" height="10" rx="3"/>`,
    hedgehog: `<ellipse cx="2" cy="10" rx="30" ry="5" fill="#000" opacity=".12"/><path ${I2} fill="none" d="M-16 2v8M-4 4v7M8 4v7"/>
      <g class="g-breathe"><path ${I} fill="#8A5A3B" d="M-34 4L-42-6L-34-10L-42-22L-30-24L-32-38L-20-34L-14-46L-4-36L6-44L10-30L20-26L20 4Z"/></g>
      <g class="g-nod"><ellipse ${I} fill="#F2C3A0" cx="22" cy="-10" rx="16" ry="13"/><circle fill="#222" cx="37" cy="-12" r="3.5"/><g class="g-eye"><circle fill="#222" cx="24" cy="-15" r="3"/></g><ellipse class="g-mouth" cx="29" cy="-3" rx="4" ry="3" fill="#7A2E2E"/><circle fill="#F3A6C8" cx="16" cy="-6" r="3"/></g>`,
    crab: `<ellipse cx="0" cy="12" rx="34" ry="5" fill="#000" opacity=".12"/><path ${I} fill="none" d="M-22 0l-12 10M-16 4l-8 10M22 0l12 10M16 4l8 10M-8-24v-10M8-24v-10"/>
      <g class="g-wave l"><path ${I} fill="none" d="M-24-16l-12-12"/><circle ${I} fill="#E5484D" cx="-40" cy="-34" r="9"/><path ${I2} fill="#FFFFFF" d="M-46-40l8 5 1-9z"/></g>
      <g class="g-wave"><path ${I} fill="none" d="M24-16l12-12"/><circle ${I} fill="#E5484D" cx="40" cy="-34" r="9"/><path ${I2} fill="#FFFFFF" d="M46-40l-8 5-1-9z"/></g>
      <ellipse ${I} fill="#E5484D" cx="0" cy="-10" rx="28" ry="16"/><circle ${I2} fill="#FFFFFF" cx="-8" cy="-36" r="6"/><circle ${I2} fill="#FFFFFF" cx="8" cy="-36" r="6"/><g class="g-eye"><circle fill="#222" cx="-7" cy="-36" r="3"/><circle fill="#222" cx="9" cy="-36" r="3"/></g>
      <ellipse class="g-mouth" cx="0" cy="-6" rx="6" ry="4" fill="#7A2E2E"/>`,
    penguin: `<ellipse cx="0" cy="12" rx="26" ry="5" fill="#000" opacity=".12"/><path ${I2} fill="#F4A259" d="M-12 10h10l-5-5zM2 10h10l-5-5z"/>
      <path ${I} fill="#2C3E50" class="g-flap" d="M-20-24c-12 6-14 18-9 22c4-6 9-12 9-22z"/><path ${I} fill="#2C3E50" class="g-flap r" d="M20-24c12 6 14 18 9 22c-4-6-9-12-9-22z"/>
      <ellipse ${I} fill="#2C3E50" cx="0" cy="-16" rx="21" ry="27"/><ellipse fill="#FFFFFF" cx="0" cy="-8" rx="14" ry="18"/><circle fill="#FFFFFF" cx="-7" cy="-30" r="5"/><circle fill="#FFFFFF" cx="7" cy="-30" r="5"/>
      <g class="g-eye"><circle fill="#222" cx="-6" cy="-30" r="2.5"/><circle fill="#222" cx="8" cy="-30" r="2.5"/></g><ellipse class="g-mouth" cx="0" cy="-19" rx="4" ry="3" fill="#E5484D"/><path ${I2} fill="#F4A259" d="M-5-25h10l-5 5z"/>
      <path ${I2} fill="#E5484D" d="M-14-14h28v5h-28z"/>`,
    parrot: `<ellipse cx="0" cy="14" rx="24" ry="5" fill="#000" opacity=".12"/><path ${I} fill="#5B8DEF" class="g-wag" d="M-6 12l-10 16 8-2 4 6z"/><path ${I2} fill="none" d="M-6 14v-2M6 14v-2"/>
      <ellipse ${I} fill="#3FA34D" cx="0" cy="-6" rx="17" ry="22"/><path ${I} fill="#5B8DEF" class="g-flap r" d="M-6-18c-14 4-18 22-10 30c4-10 10-18 10-30z"/>
      <circle ${I} fill="#E5484D" cx="4" cy="-30" r="14"/><circle ${I2} fill="#FFFFFF" cx="7" cy="-34" r="5"/><g class="g-eye"><circle fill="#222" cx="8" cy="-34" r="2.5"/></g>
      <ellipse class="g-mouth" cx="16" cy="-22" rx="3.5" ry="3" fill="#7A2E2E"/><path ${I} fill="#FFE555" d="M15-34c10 0 12 9 4 13c0-6-2-9-4-9z"/><path ${I2} fill="#FFE555" d="M-2-44l4-8 4 8z"/>`,
    alien: `<ellipse cx="0" cy="12" rx="28" ry="5" fill="#000" opacity=".12"/><g class="g-wiggle"><path ${I} fill="none" d="M-8-40l-8-10M8-40l8-10"/><circle ${I2} fill="#FFE555" cx="-17" cy="-51" r="4"/><circle ${I2} fill="#FFE555" cx="17" cy="-51" r="4"/></g>
      <path ${I} fill="none" d="M-22-8l-12 8"/><path ${I} fill="none" class="g-wave" d="M22-8l12-12"/><path ${I2} fill="none" d="M-10 8v6M10 8v6"/>
      <path ${I} fill="#7ED957" d="M-24 8C-30-18-18-42 0-42C18-42 30-18 24 8z"/><circle fill="#5FB84A" cx="-14" cy="-4" r="3"/><circle fill="#5FB84A" cx="16" cy="-10" r="2.5"/>
      <circle ${I} fill="#FFFFFF" cx="0" cy="-22" r="10"/><g class="g-eye"><circle fill="#2C3E72" cx="0" cy="-22" r="5"/></g><ellipse class="g-mouth" ${I2} cx="0" cy="-4" rx="8" ry="5" fill="#7A2E2E"/>`,
    cat: `<ellipse cx="0" cy="12" rx="28" ry="5" fill="#000" opacity=".12"/><path ${I} fill="none" class="g-wag" d="M-16 2c-16-2-20-16-12-26"/><path ${I2} fill="none" d="M-6 8v4M6 8v4"/>
      <ellipse ${I} fill="#9C8FD0" cx="0" cy="-2" rx="16" ry="12"/><path ${I} fill="#9C8FD0" d="M-13-34l-3-14 11 8zM13-34l3-14-11 8z"/><circle ${I} fill="#9C8FD0" cx="0" cy="-24" r="15"/>
      <circle ${I2} fill="#FFE555" cx="-6" cy="-36" r="4"/><circle ${I2} fill="#FFE555" cx="6" cy="-36" r="4"/><g class="g-eye"><circle fill="#2F7D4A" cx="-6" cy="-25" r="3"/><circle fill="#2F7D4A" cx="6" cy="-25" r="3"/></g>
      <path fill="#F3A6C8" d="M-3-20h6l-3 3z"/><ellipse class="g-mouth" cx="0" cy="-14" rx="3.5" ry="3" fill="#7A2E2E"/><path ${I2} fill="none" d="M-8-18h-12M8-18h12M-8-15l-11 3M8-15l11 3"/>`,
    whale: `<ellipse cx="0" cy="14" rx="36" ry="5" fill="#000" opacity=".12"/><g class="g-blink"><path ${I2} fill="none" d="M2-34c-4-8 4-8 0-14M2-34c6-6 10-2 12-8M2-34c-6-6-10-2-12-8"/></g>
      <path ${I} fill="#5B8DEF" class="g-wag" d="M-36-10l-12-14 3 12-8 8 14-2z"/><path ${I} fill="#5B8DEF" d="M-38-8C-38-32 30-36 36-10C40 6 20 10 0 10C-20 10-38 6-38-8z"/>
      <path fill="#BFE8FF" d="M-30 2C-10 10 20 10 32-2C20 6-10 8-30 2z"/><path ${I} fill="#3B6FD0" class="g-flap" d="M-4 2c-4 8-12 10-16 8c4-2 8-6 10-10z"/>
      <circle fill="#FFFFFF" cx="16" cy="-14" r="5"/><g class="g-eye"><circle fill="#222" cx="17" cy="-14" r="2.5"/></g><ellipse class="g-mouth" cx="28" cy="-1" rx="5" ry="3" fill="#7A2E2E"/>`,
    rabbit: `<ellipse cx="0" cy="12" rx="26" ry="5" fill="#000" opacity=".12"/><g class="g-nod"><path ${I} fill="#FFFFFF" d="M-6-34c-6-10-5-18 0-20c4 2 4 12 2 20z"/><path fill="#F3A6C8" d="M-4-36c-3-6-2-12 0-14c2 2 2 8 1 14z"/></g>
      <g class="g-flap r"><path ${I} fill="#FFFFFF" d="M8-34c4-10 10-16 14-14c0 4-4 12-10 16z"/></g><path ${I2} fill="none" d="M-6 8v4M6 8v4"/><circle ${I} fill="#FFFFFF" class="g-wag" cx="-16" cy="2" r="5"/>
      <ellipse ${I} fill="#FFFFFF" cx="0" cy="-2" rx="15" ry="12"/><circle ${I} fill="#FFFFFF" cx="2" cy="-22" r="13"/><g class="g-eye"><circle fill="#222" cx="-3" cy="-24" r="2.5"/><circle fill="#222" cx="8" cy="-24" r="2.5"/></g>
      <path fill="#F3A6C8" d="M0-19h5l-2.5 3z"/><ellipse class="g-mouth" cx="2.5" cy="-13" rx="3.5" ry="3" fill="#7A2E2E"/><circle fill="#F3A6C8" cx="-6" cy="-17" r="2.5"/><circle fill="#F3A6C8" cx="12" cy="-17" r="2.5"/>`,
    monkey: `<ellipse cx="0" cy="12" rx="28" ry="5" fill="#000" opacity=".12"/><path ${I} fill="none" class="g-wag" d="M10 4c14 0 18-14 8-18c-6-2-8 4-4 6"/><path ${I2} fill="none" d="M-6 8v4M6 8v4"/>
      <ellipse ${I} fill="#8A5A3B" cx="0" cy="-2" rx="13" ry="11"/><path ${I} fill="none" class="g-wave" d="M12-6l12-14"/><path ${I} fill="#FFE555" class="g-wave" d="M22-22c4-6 10-6 12-2c-4 0-8 2-10 6z"/>
      <circle ${I} fill="#8A5A3B" cx="-16" cy="-24" r="6"/><circle ${I} fill="#8A5A3B" cx="16" cy="-24" r="6"/><circle ${I} fill="#8A5A3B" cx="0" cy="-24" r="15"/><ellipse fill="#F2C3A0" cx="0" cy="-20" rx="11" ry="10"/>
      <g class="g-eye"><circle fill="#222" cx="-5" cy="-26" r="2.5"/><circle fill="#222" cx="5" cy="-26" r="2.5"/></g><ellipse class="g-mouth" cx="0" cy="-15" rx="4" ry="3" fill="#7A2E2E"/>`,
    star: `<ellipse cx="0" cy="12" rx="24" ry="5" fill="#000" opacity=".12"/><g class="g-blink"><path fill="#FFE555" d="M-34-40l2 5 5 2-5 2-2 5-2-5-5-2 5-2zM34-6l2 4 4 2-4 2-2 4-2-4-4-2 4-2z"/></g>
      <g class="g-breathe"><path ${I} fill="#FFE555" d="M0-44l10 20 22 3-16 15 4 22-20-11-20 11 4-22-16-15 22-3z"/></g>
      <g class="g-eye"><circle fill="#222" cx="-6" cy="-18" r="2.5"/><circle fill="#222" cx="6" cy="-18" r="2.5"/></g><circle fill="#F3A6C8" cx="-11" cy="-11" r="3"/><circle fill="#F3A6C8" cx="11" cy="-11" r="3"/><ellipse class="g-mouth" cx="0" cy="-9" rx="4" ry="3" fill="#7A2E2E"/>`,
    panda: `<ellipse cx="0" cy="12" rx="28" ry="5" fill="#000" opacity=".12"/><path ${I2} fill="#222" d="M-10 6h7v6h-7zM3 6h7v6h-7z"/><path ${I} fill="#222" d="M-16-8c-8 2-10 10-6 14l6-4z"/><path ${I} fill="#222" class="g-wave" d="M16-8l14-12"/>
      <ellipse ${I} fill="#FFFFFF" cx="0" cy="-2" rx="17" ry="13"/><circle fill="#222" cx="-12" cy="-38" r="6"/><circle fill="#222" cx="12" cy="-38" r="6"/><circle ${I} fill="#FFFFFF" cx="0" cy="-25" r="15"/>
      <ellipse fill="#222" cx="-6" cy="-27" rx="4.5" ry="5.5" transform="rotate(-20 -6 -27)"/><ellipse fill="#222" cx="6" cy="-27" rx="4.5" ry="5.5" transform="rotate(20 6 -27)"/>
      <g class="g-eye"><circle fill="#FFFFFF" cx="-6" cy="-27" r="1.8"/><circle fill="#FFFFFF" cx="6" cy="-27" r="1.8"/></g><ellipse fill="#222" cx="0" cy="-20" rx="3" ry="2"/><ellipse class="g-mouth" cx="0" cy="-14" rx="3.5" ry="3" fill="#7A2E2E"/>`,
    duckling: `<ellipse cx="0" cy="12" rx="26" ry="5" fill="#000" opacity=".12"/><path ${I2} fill="none" stroke="#F28C28" d="M-6 6v6h-4M6 6v6h4"/>
      <path ${I} fill="#FFD84D" class="g-wag" d="M-22-6l-10-8 2 12z"/><ellipse ${I} fill="#FFD84D" cx="-2" cy="-2" rx="19" ry="13"/><path ${I} fill="#F7C531" class="g-flap" d="M-10-6c-2 10 8 12 14 6c-4-2-8-6-14-6z"/>
      <circle ${I} fill="#FFD84D" cx="6" cy="-24" r="14"/><path ${I2} fill="none" d="M4-38c0-6 4-8 6-4"/><path ${I} fill="#F28C28" class="g-mouth" d="M16-24l12 3-12 4z"/>
      <g class="g-eye"><circle fill="#222" cx="3" cy="-27" r="2.5"/><circle fill="#222" cx="12" cy="-28" r="2.5"/></g><circle fill="#F3A6C8" cx="0" cy="-20" r="2.5"/>`,
  };
  const GUIDE_OF = { owl: 'owl', octopus: 'octopus', 'mountain goat': 'goat', 'robot astronaut': 'robot', 'city fox': 'fox', hedgehog: 'hedgehog', 'hermit crab': 'crab', penguin: 'penguin', parrot: 'parrot', 'space alien': 'alien', 'city cat': 'cat', whale: 'whale', rabbit: 'rabbit', monkey: 'monkey', 'shooting star': 'star', panda: 'panda', duckling: 'duckling' };
  // colours as rgb(): the site theme turns #hex orange into lemon and blue into grey, and the guides must keep theirs (as in figures6.js)
  const rgb = t => t.replace(/#([0-9a-fA-F]{6})\b/g, (m, h) => `rgb(${parseInt(h.slice(0, 2), 16)},${parseInt(h.slice(2, 4), 16)},${parseInt(h.slice(4), 16)})`);
  const guide = (T, s = 1) => GUIDE_OF[T.kind] ? rgb(`<g transform="scale(${s})"><g transform="translate(0 4) scale(.88)">${GUIDES[GUIDE_OF[T.kind]]}</g></g>`) : turtle(s);
  // the expedition vehicle of each world (the ship on the island map)
  const VEHICLES = {
    trees: `<path ${I} fill="#F4A259" d="M-46 20L0-50L46 20z"/><path ${I} fill="#8A5A3B" d="M-12 20L0-14L12 20z"/><path ${I} fill="none" d="M0-50v-20"/><path ${I} fill="#E5484D" d="M0-70l18 6-18 6z"/>`,
    bubbles: `<path ${I} fill="#C9D1DC" d="M-46-8l-12-8v32l12-8z"/><path ${I} fill="#FFE555" d="M-46 0C-46-20-26-28 0-28C30-28 46-16 46 0C46 14 30 20 0 20C-26 20-46 14-46 0z"/><rect ${I} fill="#FFE555" x="-10" y="-44" width="24" height="18" rx="4"/><path ${I} fill="none" d="M6-44v-14h10"/>${[-24, 0, 24].map(x => `<circle ${I2} fill="#7FD0F0" cx="${x}" cy="-2" r="7"/>`).join('')}`,
    peaks: `<circle ${I} fill="#E5484D" cx="0" cy="-46" r="30"/><path ${I2} fill="#FFE555" d="M-10-74C-20-56-20-36-8-18h16C20-36 20-56 10-74z"/><path ${I2} fill="none" d="M-14-20l-6 18M14-20l6 18"/><rect ${I} fill="#C99A5A" x="-22" y="-2" width="44" height="22" rx="4"/>`,
    stars: `<g class="is-glow"><path ${I2} fill="#FFE555" d="M-10 10c0 14 6 20 10 24c4-4 10-10 10-24z"/></g><path ${I} fill="#E5484D" d="M-16-10l-16 26h16zM16-10l16 26h-16z"/><path ${I} fill="#FFFFFF" d="M-16 10V-40C-16-60 0-76 0-76C0-76 16-60 16-40V10z"/><path ${I} fill="#E5484D" d="M-10-60C-6-68 0-76 0-76C0-76 6-68 10-60z"/><circle ${I} fill="#7FD0F0" cx="0" cy="-34" r="8"/>`,
    city: `<g class="is-glow"><path stroke="#7FF5C8" stroke-width="6" stroke-linecap="round" d="M-40 16h80"/></g><rect ${I} fill="#5B8DEF" x="-50" y="-36" width="100" height="40" rx="18"/>${[-34, -9, 16].map(x => `<rect ${I2} fill="#BFE8FF" x="${x}" y="-28" width="18" height="14" rx="3"/>`).join('')}`,
  };
  const vehicle = T => VEHICLES[T.pat] ? rgb(`<g class="is-bob">${VEHICLES[T.pat]}</g>`) : ship;
  const marker = T => VEHICLES[T.pat] ? rgb(`<g class="is-boat"><g transform="scale(.48)">${VEHICLES[T.pat]}</g></g>`) : boat;
  const reporter = (w) => `<svg viewBox="-130 -118 290 178" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><g class="rp-bob">${guide(themeOf(w), 2.6)}</g>
    </svg>`;
  // every subject and stage has its own guide and its own recording of every line
const voice = (world, kind, i) => `media/isles/s${world.key}/${kind}-${i}.mp3`;
  // the professor who hid the treasure, and what the notebook collects, differ by subject so every journey has its own words
  const PROF = { science: ['a scientist called Professor Lumen', 'Professor Lumen', 'teaches a rule', 'a specimen'], maths: ['a mathematician called Professor Abacus', 'Professor Abacus', 'teaches a maths trick', 'a number gem'], esl: ['a storyteller called Professor Quill', 'Professor Quill', 'teaches new words', 'a word gem'] };
  const profOf = w => PROF[(w && w.subject) || 'science'];
  const subjName = w => (w.subject === 'maths' ? 'Maths' : w.subject === 'esl' ? 'English' : 'Science');
  const placeName = w => w.title.replace(/^\w+ Explorers: /, '');
  const story = (world, units) => { const T = themeOf(world), P = T.place, pr = profOf(world), sub = world.subject;
    return [
    ['sea', sub ? `Hello, explorer! I'm ${T.guide}, the ${T.kind}. Welcome to the ${sub === 'maths' ? 'maths' : 'English'} journey through ${placeName(world)}!` : `Hello, explorer! I'm ${T.guide}, the ${T.kind}. Welcome to ${placeName(world)}!`],
    ['map', `Long ago, ${pr[0]} hid a treasure at the very end of ${T.end}.`],
    ['groups', `To reach it, we ${T.go} through ${units.length} ${T.groups}: ${units.length > 8 ? `starting with ${units[0].title} and ending with ${units[units.length - 1].title.replace(/[.!?]$/, '')}` : units.map(u => u.title).join(', ').replace(/, ([^,]*)$/, ' and $1')}.`],
    ['stars', `${sub ? T.hi + ' ' : ''}You can visit any ${P} you like. Tap ${T.a} ${P}'s name and I will tell you all about it, or tap its picture to start. Each ${P} has up to 3 stars: Discover, Investigate and Apply.`],
    ['notebook', `Every ${P} ${pr[2]}. Write ${sub === 'esl' ? 'them' : 'it'} in your Explorer's notebook and collect ${pr[3]} for your cabinet!`],
    ['chest', `At the end of each group, an expedition (the Unit Test) is waiting. Finish all ${units.length} expeditions to win the ${subjName(world)} Stage ${world.level || world.key} badge and ${pr[1]}'s treasure. Let's ${T.letsGo}!`],
  ]; };
  const finaleText = world => `This is the last expedition of ${placeName(world)}, explorer! Pass every Unit Test, and let's get ${profOf(world)[1]}'s treasure together and bring it home!`;
  const winText = world => `Hooray! You found ${profOf(world)[1]}'s treasure in ${placeName(world)}! I've put it in your profile, with your ${subjName(world)} Stage ${world.level || world.key} badge and your certificate. Next stop: Stage ${(world.level || world.key) + 1}!`;
  // the guide's short review of one lesson (1.1, 1.2 …): what it is about, the rule to remember and the words to listen for
  const lc = t => t ? t.charAt(0).toLowerCase() + t.slice(1) : '';
  function review(world, L, rule) {
    const obj = (L.objs && L.objs[0]) || L.obj || '', words = (L.vocab || []).map(v => v.w).filter(Boolean).slice(0, 3);
    return `Lesson ${L.id}: ${L.title}${/[.!?]$/.test(L.title) ? '' : '.'} ${obj ? 'In this lesson you will ' + lc(obj).replace(/\.?$/, '.') : ''}${rule && rule !== obj ? ' Remember: ' + rule.replace(/\.?$/, '.') : ''}${words.length ? ' Listen for the words ' + words.join(', ').replace(/, ([^,]*)$/, ' and $1') + '.' : ''}`.replace(/\s+/g, ' ').trim();
  }
  function storyScene(k, world, units) {
    const T = themeOf(world), turtle = s => guide(T, s), bg = backdrop(T, 600, 300); Music.use(world.level || world.key);
    const S = {
      sea: `<circle class="is-glow" cx="500" cy="70" r="36" fill="#FFE555" ${I}/><g class="st-swim" transform="translate(300 190)">${turtle(2.2)}</g>`,
      map: `<g transform="translate(300 150) rotate(-4)"><rect ${I} fill="#F6E7C1" x="-170" y="-100" width="340" height="200" rx="10"/><path ${I2} fill="none" stroke-dasharray="6 8" d="M-130 60C-80 0-40 70 0 20S80-50 120-40"/><path ${I} fill="#E5484D" d="M110-52l20 20M130-52l-20 20"/>
        ${[[-130, 60], [-60, 36], [0, 20], [60, -20]].map(([x, y]) => `<ellipse ${I2} fill="#8CCB5E" cx="${x}" cy="${y}" rx="18" ry="8"/>`).join('')}</g><g transform="translate(110 250)">${turtle(1.2)}</g>`,
      groups: `${units.slice(0, 9).map((u, i, a9) => { const a = info(world, u.lessons[0]).art, sp = 460 / Math.max(1, a9.length - 1); return `<g transform="translate(${70 + i * sp} ${i % 2 ? 190 : 130}) scale(${a9.length > 6 ? .32 : .42})"><g class="st-pop d${i % 3}">${base(T, a[0])}${a[1]}</g></g>`; }).join('')}`,
      stars: `<g transform="translate(300 170) scale(1.1)">${base(T, 'round')}${info(world, units[0].lessons[0]).art[1]}</g>${[-60, 0, 60].map((x, i) => `<g class="st-pop d${i}" transform="translate(${300 + x} 70) scale(2.2)"><path d="M0-12l3.5 7.3 8 1.1-5.8 5.6 1.4 8L0 6.1l-7.1 3.9 1.4-8-5.8-5.6 8-1.1z" fill="#FFE555" ${I2}/></g>`).join('')}`,
      notebook: `<g transform="translate(200 160)"><rect ${I} fill="#FFFFFF" x="-80" y="-90" width="160" height="180" rx="8"/><path ${I2} d="M-60-50h120M-60-20h120M-60 10h90M-60 40h110"/><rect ${I} fill="#5B8DEF" x="-90" y="-90" width="20" height="180"/></g>
        <g class="st-pop" transform="translate(420 140)"><rect ${I} fill="#C99A5A" x="-80" y="-70" width="160" height="140" rx="8"/><text x="-40" y="-14" font-size="40">🦴</text><text x="10" y="-14" font-size="40">🔮</text><text x="-40" y="48" font-size="40">🪞</text><text x="10" y="48" font-size="40">💡</text></g>`,
      chest: `<g transform="translate(160 200)">${vehicle(T)}</g><g class="st-pop" transform="translate(420 190) scale(.9)">${treasureArt(true, T)}</g>`,
    };
    return `<svg viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Story picture">${bg}${S[k] || ''}${k !== 'sea' && k !== 'map' ? `<g transform="translate(70 262)">${turtle(.9)}</g>` : ''}</svg>`;
  }
  /* other Primary stages: the picture comes from what the lesson title is about */
  const MOTIF = [[/solids, liquids|three states|properties of water|gases$/i, 'states'], [/separating mixture|sieve/i, 'sieve'], [/dissolv|solution|reversible/i, 'dissolve'], [/filter/i, 'filter'],
    [/transparent|translucent|opaque/i, 'window'], [/gravity|mass and weight/i, 'gravity'], [/friction|resistance/i, 'friction'], [/fossil|sediment/i, 'fossil'], [/phase|the moon$/i, 'moonphase'],
    [/life cycle|young and adult|animal groups/i, 'lifecycle'], [/float|sink/i, 'boat'], [/plant|seed|flower|germinat|pollinat/i, 'plant'], [/magnet/i, 'magnet'], [/sound|loud|quiet|volume|pitch/i, 'sound'], [/electric|circuit|conductor/i, 'electric'], [/shadow|light|transparent|opaque|translucent|reflect|refract|dark/i, 'light'],
    [/moon|sun|earth, the|solar|satellite|day and night|planet|earth moving/i, 'space'], [/weather|season/i, 'weather'], [/rock|soil|fossil|igneous|sediment|metamorph/i, 'rocks'],
    [/food chain|food web|animal groups and food/i, 'food'], [/push|pull|force|faster|gravity|friction|mass|weight|float|sink|upthrust/i, 'forces'],
    [/solid|liquid|gas|water|evapor|condens|dissolv|solution|mixture|filter|separat/i, 'water'], [/chemical|reversible|changing shape|change/i, 'change'],
    [/material|made of|sorting|substance|properties/i, 'materials'], [/heart|circulat|blood/i, 'heart'], [/respirat|lung|breath/i, 'lungs'], [/digest|diet|teeth|food we eat/i, 'digest'], [/disease|germ|healthy|medicine/i, 'health'], [/growing|young|adult|reproduct|life cycle of/i, 'growing'], [/sense|eye|see/i, 'senses'],
    [/body|organ|skeleton|muscle/i, 'body'],
    [/habitat|adapt|predator|prey|animal|alive|living|life cycle/i, 'animal'], [/plant|seed|flower|germinat|pollinat/i, 'plant']];
  const MOTIF_ART = {
    plant: ['round', `<path ${I} fill="none" d="M0 6V-50"/><path ${I} fill="#7ED957" d="M0-24c-20-2-30-14-26-28c16 2 26 12 26 28zM0-34c18-4 26-18 22-30c-16 4-24 16-22 30z"/><g class="is-glow"><circle ${I} fill="#F3A6C8" cx="0" cy="-62" r="14"/><circle ${I} fill="#FFE555" cx="0" cy="-62" r="6"/></g>${tree(-64, .6)}`],
    animal: ['long', ART['4.4'][1]], body: ['round', ART['1.3'][1]], materials: ['rock', ART['3.1'][1]], water: ['rock', ART['3.2'][1]], change: ['round', ART['3.4'][1]],
    forces: ['long', `<rect ${I} fill="#E5484D" x="-34" y="-30" width="56" height="26" rx="4"/><circle ${I} fill="#222" cx="-20" cy="0" r="7"/><circle ${I} fill="#222" cx="10" cy="0" r="7"/><g class="is-bob"><path ${I} fill="#FFE555" d="M30-24h28v-10l18 18-18 18v-10H30z"/></g><path ${I} fill="none" d="M-34-26c-10-10-26-6-30 4"/>`],
    magnet: ['round', `<path ${I} fill="#E5484D" d="M-30-70v40a30 30 0 0 0 60 0v-40h-18v40a12 12 0 0 1-24 0v-40z"/><path fill="#C9D1DC" d="M-30-70h18v14h-18zM12-70h18v14H12z"/><path ${I} fill="none" d="M-30-70v40a30 30 0 0 0 60 0v-40h-18v40a12 12 0 0 1-24 0v-40z"/>${[-40, 0, 40].map((x, i) => `<g class="is-jiggle d${i}"><path ${I2} fill="#C9D1DC" d="M${x - 6} -4h12v6h-12z"/></g>`).join('')}`],
    sound: ['twin', `<g transform="translate(-36 -10)"><ellipse ${I} fill="#F4A259" cx="0" cy="-10" rx="26" ry="10"/><path ${I} fill="#F4A259" d="M-26-10v20a26 10 0 0 0 52 0v-20"/><path ${I} fill="none" d="M-16-34l12 16M18-36l-10 18"/></g><g class="is-glow"><path ${I} fill="none" d="M20-40c10 8 10 22 0 30M32-50c16 14 16 36 0 50M44-60c22 20 22 50 0 70"/></g>`],
    states: ['round', `<rect ${I} fill="#B7A6F0" x="-62" y="-30" width="30" height="30" rx="3"/><path ${I} fill="#7FD0F0" d="M-16-40h28l-4 40h-20z"/><path ${I} fill="#FFFFFF" d="M-16-40h28"/><g class="is-bob"><ellipse ${I} fill="#F3A6C8" cx="46" cy="-56" rx="16" ry="20"/><path ${I} fill="none" d="M46-36c-4 10 4 18 0 30"/></g>`],
    sieve: ['long', `<path ${I} fill="#C9D1DC" d="M-40-40h80l-14 28h-52z"/><path ${I2} fill="none" d="M-30-34h60M-26-26h52M-20-18h40"/><path ${I} fill="none" d="M40-40l26-14"/><g class="is-drip"><circle ${I2} fill="#E8D9A8" cx="-6" cy="-4" r="3"/><circle ${I2} fill="#E8D9A8" cx="8" cy="-2" r="3"/></g><path ${I} fill="#FFFFFF" d="M-30 6h60l-6-12h-48z"/>`],
    dissolve: ['round', `<path ${I} fill="#BFE8FF" d="M-30-56h60l-6 56h-48z"/><path fill="#7FD0F0" d="M-27-30h54l-3 30h-48z"/><path ${I} fill="none" d="M-30-56h60l-6 56h-48z"/><g class="is-bob"><path ${I} fill="#C9D1DC" d="M10-84l-24 60"/><ellipse ${I} fill="#C9D1DC" cx="10" cy="-86" rx="8" ry="5"/></g><g class="is-twinkle"><rect ${I2} fill="#FFFFFF" x="-10" y="-20" width="8" height="8"/></g>`],
    filter: ['rock', `<path ${I} fill="#FFFFFF" d="M-30-70h60L4-30v20h-8v-20z"/><path ${I2} fill="#A0714F" d="M-24-66h48L4-36h-8z" opacity=".7"/><path ${I} fill="#BFE8FF" d="M-20-8h40v14h-40z"/><g class="is-drip"><path ${I2} fill="#7FD0F0" d="M0-10c3 4 5 6 3 8c-3 1-5-2-3-8z"/></g>`],
    window: ['long', `<rect ${I} fill="#BFE8FF" x="-60" y="-60" width="40" height="50" rx="3"/><path ${I2} fill="none" d="M-40-60v50M-60-35h40"/><rect ${I} fill="#E6E6E6" x="-6" y="-60" width="40" height="50" rx="3" opacity=".8"/><rect ${I} fill="#8A5A3B" x="48" y="-60" width="36" height="50" rx="3"/><circle cx="78" cy="-34" r="3" fill="#FFE555"/><g class="is-glow"><circle ${I2} fill="#FFE555" cx="-40" cy="-80" r="10"/></g>`],
    gravity: ['round', `${tree(-30, 1.1)}<g class="is-drip"><circle ${I} fill="#E5484D" cx="10" cy="-30" r="9"/></g><path ${I} fill="none" d="M10-14v14M4-6l6 6 6-6"/><circle ${I} fill="#E5484D" cx="-44" cy="-52" r="6"/>`],
    friction: ['long', `<path ${I} fill="#C99A5A" d="M-80 4L60-60V4z"/><g class="is-bob"><rect ${I} fill="#5B8DEF" x="-10" y="-40" width="30" height="16" rx="3" transform="rotate(-24 5 -32)"/></g><path ${I2} fill="none" d="M-60-8l8-3M-40-17l8-3M-20-26l8-3"/>`],
    fossil: ['rock', `<ellipse ${I} fill="#D9C7A5" cx="0" cy="-26" rx="44" ry="26"/><path ${I2} fill="none" d="M-20-26c0-12 20-12 20 0s-12 12-14 4c0-6 8-6 8-1"/><path ${I2} fill="none" d="M-36-40l10 4M24-46l12 6M30-14l10-2"/>`],
    moonphase: ['round', `${[-48, -16, 16, 48].map((x, i) => `<g transform="translate(${x} -46)"><circle ${I2} fill="#2C3E72" r="13"/><path fill="#F6F0E2" d="${['M0-13a13 13 0 0 1 0 26a6 13 0 0 0 0-26z', 'M0-13a13 13 0 0 1 0 26z', 'M0-13a13 13 0 0 1 0 26a6 13 0 0 1 0-26z', 'M0-13a13 13 0 1 1 0 26a13 13 0 1 1 0-26z'][i]}"/></g>`).join('')}`],
    lifecycle: ['round', `<ellipse ${I} fill="#FFFFFF" cx="-50" cy="-12" rx="12" ry="15"/><path ${I} fill="none" d="M-34-14h12M14-14h12"/><ellipse ${I} fill="#FFE555" cx="-6" cy="-14" rx="12" ry="10"/><path ${I2} fill="#F4A259" d="M4-16l8 2-8 3z"/><g class="is-hop"><ellipse ${I} fill="#FFFFFF" cx="50" cy="-22" rx="16" ry="14"/><path ${I} fill="#E5484D" d="M52-38l4-8 4 8z"/><path ${I2} fill="#F4A259" d="M64-24l8 2-8 3z"/></g>`],
    boat: ['long', `<g class="is-bob"><path ${I} fill="#8A5A3B" d="M-40-14H40L28 4H-28z"/><path ${I} fill="none" d="M0-14V-64"/><path ${I} fill="#FFFFFF" d="M2-62L32-20H2z"/></g><path ${I} fill="#7FD0F0" d="M-70 0h140v8h-140z" opacity=".6"/>`],
    heart: ['round', `<g class="is-glow"><path ${I} fill="#E5484D" d="M0 0C-40-26-40-64-18-70C-8-72 0-64 0-56C0-64 8-72 18-70C40-64 40-26 0 0z"/></g><path ${I} fill="none" stroke="#5B8DEF" d="M-60-10h20l6-14 8 26 8-20 6 8h52"/>`],
    lungs: ['long', `<path ${I} fill="none" d="M0-80V-40M0-50l-12 10M0-50l12 10"/><g class="is-glow"><path ${I} fill="#F3A6C8" d="M-10-40C-34-46-44-20-40 0H-12zM10-40C34-46 44-20 40 0H12z"/></g><path ${I} fill="#C9E8FF" d="M50-70c10-4 20 0 22 8c-8 2-16 0-22-8z"/>`],
    digest: ['round', `<path ${I} fill="#F2C3A0" d="M-30-70a30 24 0 0 1 60 0v8h-60z"/><path ${I} fill="#FFFFFF" d="M-24-62h48v8h-48z"/><path ${I} fill="#E5484D" d="M-20-46c20 10 40 0 40-14"/><circle ${I} fill="#7ED957" cx="40" cy="-10" r="10"/><circle ${I} fill="#E5484D" cx="-40" cy="-8" r="10"/><path ${I} fill="#F4A259" d="M-6-14l18-10 4 6-18 10z"/>`],
    health: ['long', ART['1.5'][1]], senses: ['round', ART['5.1'][1]],
    growing: ['round', `<circle ${I} fill="#F2C3A0" cx="-40" cy="-30" r="9"/><path ${I} fill="#5B8DEF" d="M-48-20h16v18h-16z"/><circle ${I} fill="#F2C3A0" cx="0" cy="-50" r="11"/><path ${I} fill="#7ED957" d="M-10-38h20v34h-20z"/><circle ${I} fill="#F2C3A0" cx="44" cy="-70" r="12"/><path ${I} fill="#F4A259" d="M32-56h24v52H32z"/><path ${I} fill="none" stroke-dasharray="4 6" d="M-56 6L60 6"/>`],
    light: ['rock', ART['5.6'][1]], electric: ['round', ART['6.4'][1]], space: ['round', ART['5.4'][1]], rocks: ['rock', ART['4.1'][1]], food: ['round', ART['2.4'][1]],
    weather: ['long', `<g class="is-bob"><path ${I} fill="#FFFFFF" d="M-46-56C-58-56-64-66-58-76C-54-86-40-86-36-80C-32-94-8-98 2-86C14-94 34-86 32-72C44-72 48-56 36-56z"/></g><path ${I} fill="none" stroke="#5B8DEF" d="M-30-46l-6 12M-10-46l-6 12M10-46l-6 12"/><path fill="none" stroke-width="6" stroke="#E5484D" d="M40 0a40 40 0 0 1 80 0" transform="translate(-60 0)"/><path fill="none" stroke-width="6" stroke="#FFE555" d="M48 0a32 32 0 0 1 64 0" transform="translate(-60 0)"/><path fill="none" stroke-width="6" stroke="#5B8DEF" d="M56 0a24 24 0 0 1 48 0" transform="translate(-60 0)"/>`],
  };
  const MOTIF_NAME = { states: ['Three States', '🎈', 'Balloon'], sieve: ['Sieve', '🥣', 'Sieve'], dissolve: ['Sugar', '🍬', 'Sugar cube'], filter: ['Filter', '☕', 'Filter paper'], window: ['Window', '🪟', 'Window glass'], gravity: ['Apple Drop', '🍎', 'Golden apple'], friction: ['Slide', '🛝', 'Slide'], fossil: ['Fossil', '🦕', 'Fossil'], moonphase: ['Phase', '🌓', 'Moon chart'], lifecycle: ['Hatchling', '🐣', 'Egg'], boat: ['Boat Yard', '⛵', 'Toy boat'], heart: ['Heartbeat', '❤️', 'Heart model'], lungs: ['Breeze', '🫁', 'Lung model'], digest: ['Munchy', '🦷', 'Tooth model'], health: ['Clinic', '🧼', 'Soap bar'], growing: ['Growing', '📏', 'Height chart'], senses: ['Lookout', '👀', 'Magnifying glass'], plant: ['Sprout', '🌱', 'Seed packet'], animal: ['Critter', '🐾', 'Footprint cast'], body: ['Heartbeat', '❤️', 'Body model'], materials: ['Toolbox', '🧰', 'Material sample'],
    water: ['Splash', '💧', 'Water drop'], change: ['Fizz', '🧪', 'Test tube'], forces: ['Push-Pull', '🛒', 'Toy cart'], magnet: ['Magnet', '🧲', 'Horseshoe magnet'], sound: ['Echo', '🥁', 'Little drum'],
    light: ['Shadow', '🔦', 'Torch'], electric: ['Spark', '💡', 'Light bulb'], space: ['Moonbeam', '🌙', 'Moon rock'], rocks: ['Pebble', '🪨', 'Crystal rock'], food: ['Munch', '🍎', 'Apple'], weather: ['Rainbow', '🌈', 'Rain gauge'] };
  /* Maths and English worlds: the same six worlds as Science (one per stage level); pictures, names, specimens and home tasks come from what the lesson is about */
  const SUBJ = {
    maths: [[/fraction|halves|percent|decimal|ratio|proportion|equivalen/i, 'frac'], [/divi|sharing|grouping/i, 'div'], [/multipl|equal groups|tables|multiples|factors|connecting|×/i, 'mult'],
      [/subtract|taking away/i, 'sub'], [/add|bonds|doubles|complements|how many more/i, 'add'], [/money/i, 'money'], [/o'clock|time|days|months|timetable|quarter past/i, 'time'],
      [/likelihood|chance|probab|experiment/i, 'chance'], [/angle|turns|acute/i, 'angle'], [/symmetr|reflect|pattern/i, 'sym'], [/coordinat|position|direction|movement|translation|rotation/i, 'grid'],
      [/3d|nets|faces|cube/i, 'shape3d'], [/2d|shape|triangle|quadrilateral|circle|rectangle|tessellat/i, 'shape2d'],
      [/long|tall|short|centimetre|measur|mass|capacity|heavy|volume|temperature|perimeter|area/i, 'measure'],
      [/pictogram|tall(y|ies)|chart|graph|data|sorting|venn|mode|median|mean|average|frequency|dot plot/i, 'data'], [/symbol|missing|letters|order of operations|laws|odd and even/i, 'algebra'], [/./, 'count']],
    esl: [[/family|rooms|home/i, 'home'], [/classroom|school/i, 'school'], [/healthy|how often/i, 'health'], [/feel|friend/i, 'friends'], [/town|get there|city/i, 'town'],
      [/pets|animal|bigger|goat/i, 'animal'], [/food|market|fruit|taste/i, 'food'], [/weather|wearing/i, 'weather'], [/toys|game|play!/i, 'play'],
      [/play script|feeling/i, 'stage'], [/news|headline|read all about|questions|fact or opinion/i, 'news'], [/rhyme|sound|poem|haiku|bright as|hungry dog/i, 'poem'],
      [/solar|mars|extreme|volcano|2150/i, 'planet'], [/park|plastic/i, 'eco'], [/invent|how does it work|made and used|science/i, 'invent'], [/letter|persuade|should/i, 'letter'], [/./, 'story']],
  };
  const t = (x, y, s, c = '#222') => `<text x="${x}" y="${y}" font-size="${s}" font-weight="800" text-anchor="middle" fill="${c}" font-family="Outfit,sans-serif">`;
  // [base, picture, name word, specimen emoji, specimen, home task]
  const SUBJ_ART = {
    count: ['round', `${[-56, -40, -24].map(x => `<rect ${I2} fill="#5B8DEF" x="${x}" y="-72" width="12" height="70" rx="2"/>`).join('')}${[0, 14].map(x => `<rect ${I2} fill="#FFE555" x="${x}" y="-14" width="12" height="12" rx="2"/>`).join('')}<g class="is-bob">${t(44, -40, 30)}123</text></g>`, 'Number', '🔢', 'Number cards', 'Find five numbers around your home (on a clock, a door, a packet). Read them aloud and put them in order.'],
    add: ['long', `<rect ${I} fill="#7ED957" x="-62" y="-48" width="32" height="32" rx="5"/><g class="is-glow"><path ${I} fill="#FFE555" d="M-8-46h12v12h12v12h-12v12h-12v-12h-12v-12h12z"/></g><rect ${I} fill="#F3A6C8" x="30" y="-48" width="32" height="32" rx="5"/>`, 'Plus', '➕', 'Counting beans', 'Put two small groups of spoons or socks on a table. Count them, push them together and count again.'],
    sub: ['rock', `<rect ${I} fill="#7ED957" x="-62" y="-48" width="32" height="32" rx="5"/><path ${I} fill="#FFE555" d="M-16-38h32v12h-32z"/><g class="is-hop"><rect ${I} fill="#F3A6C8" x="30" y="-62" width="32" height="32" rx="5"/></g>`, 'Take-Away', '➖', 'Cookie jar', 'Put 10 grapes or raisins on a plate, eat some, and work out how many are left before you count.'],
    mult: ['twin', `${[0, 1, 2].map(r => [0, 1, 2, 3].map(c => `<circle ${I2} fill="#E5484D" cx="${-62 + c * 16}" cy="${-62 + r * 16}" r="6"/>`).join('')).join('')}<g class="is-glow"><path ${I} fill="none" d="M24-58l26 26M50-58l-26 26"/></g>`, 'Times', '✖️', 'Egg box', 'Look at an egg box or a muffin tray: how many rows and how many in each row? Write the multiplication.'],
    div: ['round', `<circle ${I} fill="#F4A259" cx="-14" cy="-40" r="32"/><path ${I} fill="none" d="M-14-72v64M-46-40h64"/>${[[-28, -54], [0, -54], [-28, -26], [0, -26]].map(([x, y]) => `<circle fill="#E5484D" cx="${x}" cy="${y}" r="5"/>`).join('')}<g class="is-bob"><path ${I} fill="#F4A259" d="M36-40v-30a30 30 0 0 1 30 30z"/></g>`, 'Share', '🍕', 'Pizza slice', 'Share 12 pieces of pasta fairly between 2, then 3, then 4 toys. Is anything left over?'],
    frac: ['long', `<circle ${I} fill="#FFFFFF" cx="-26" cy="-40" r="28"/><path ${I} fill="#5B8DEF" d="M-26-40v-28a28 28 0 1 1 -28 28z"/><g class="is-bob">${t(36, -28, 40)}¾</text></g>`, 'Fraction', '🥧', 'Fraction pie', 'Fold a piece of paper into halves, then quarters. Colour three quarters.'],
    shape2d: ['rock', `<path ${I} fill="#FFE555" d="M-66-6l24-46l24 46z"/><rect ${I} fill="#5B8DEF" x="-10" y="-50" width="40" height="40" rx="2"/><g class="is-bob"><circle ${I} fill="#E5484D" cx="56" cy="-30" r="20"/></g>`, 'Shape', '🔷', 'Shape tiles', 'Go on a shape hunt at home: find a circle, a square, a triangle and a rectangle.'],
    shape3d: ['round', `<path ${I} fill="#7FD0F0" d="M-62-50l20-12h36l-20 12z"/><rect ${I} fill="#5B8DEF" x="-62" y="-50" width="36" height="40"/><path ${I} fill="#3B6FD0" d="M-26-50l20-12v40l-20 12z"/><path ${I} fill="#F4A259" d="M20-6l22-60l22 60z"/><ellipse ${I} fill="#F4A259" cx="42" cy="-6" rx="22" ry="7"/>`, 'Solid', '🧊', 'Cube', 'Find a cube, a cylinder and a sphere in your kitchen. Count the faces of the cube.'],
    sym: ['twin', `<g class="is-glow"><path ${I} fill="#F3A6C8" d="M0-40C-20-80-60-70-50-40C-60-10-20-10 0-30z"/><path ${I} fill="#F3A6C8" d="M0-40C20-80 60-70 50-40C60-10 20-10 0-30z"/></g><path ${I2} fill="none" stroke-dasharray="5 5" d="M0-86V0"/>`, 'Mirror', '🦋', 'Paper butterfly', 'Fold a paper in half, put paint on one side, press, and open: is your picture symmetrical?'],
    grid: ['long', `${[0, 1, 2, 3].map(i => `<path ${I2} fill="none" d="M${-60 + i * 30}-72v66M-60 ${-72 + i * 22}h90"/>`).join('')}<g class="is-bob"><circle ${I} fill="#E5484D" cx="0" cy="-50" r="7"/></g><path ${I} fill="#FFE555" d="M40-40h20v-8l14 14-14 14v-8h-20z"/>`, 'Compass', '🧭', 'Treasure map', 'Draw a grid map of your room and give someone directions: 2 steps forward, turn right…'],
    measure: ['rock', `<rect ${I} fill="#FFE555" x="-70" y="-26" width="80" height="18" rx="2"/><path ${I2} fill="none" d="M-60-26v8M-50-26v5M-40-26v8M-30-26v5M-20-26v8M-10-26v5M0-26v8"/><path ${I} fill="none" d="M40-6v-60M20-66h40"/><g class="is-bob"><path ${I} fill="#C9D1DC" d="M14-66l-6 16h24z"/><path ${I} fill="#C9D1DC" d="M54-66l-6 16h24z"/></g>`, 'Measure', '📏', 'Ruler', 'Measure your shoe, a spoon and a book with a ruler. Which is longest?'],
    time: ['round', `<circle ${I} fill="#FFFFFF" cx="0" cy="-44" r="34"/>${[0, 90, 180, 270].map(a => `<path ${I2} fill="none" transform="rotate(${a} 0 -44)" d="M0-74v6"/>`).join('')}<path ${I} fill="none" d="M0-44v-22"/><g class="is-spin"><path ${I} fill="none" d="M0-44h16"/></g><circle fill="#222" cx="0" cy="-44" r="3"/>`, 'Clock', '⏰', 'Pocket watch', 'Read the clock at home three times today and write the times down.'],
    money: ['long', `${[0, 1, 2].map(i => `<ellipse ${I2} fill="#FFE555" cx="-30" cy="${-14 - i * 10}" rx="22" ry="7"/>`).join('')}<g class="is-glow"><circle ${I} fill="#FFE555" cx="30" cy="-40" r="20"/>${t(30, -32, 20)}$</text></g>`, 'Coin', '🪙', 'Gold coin', 'Play shop: price five toys and pay for two of them with coins. How much change?'],
    data: ['rock', `<path ${I} fill="none" d="M-66-80V-6h120"/>${[[-54, 30, '#5B8DEF'], [-30, 52, '#E5484D'], [-6, 20, '#7ED957'], [18, 62, '#FFE555']].map(([x, h, c]) => `<rect ${I2} fill="${c}" x="${x}" y="${-6 - h}" width="18" height="${h}"/>`).join('')}`, 'Chart', '📊', 'Bar chart', 'Ask your family their favourite fruit and make a tally chart.'],
    chance: ['twin', `<g class="is-hop"><rect ${I} fill="#FFFFFF" x="-60" y="-54" width="40" height="40" rx="8"/>${[[-50, -44], [-30, -24], [-40, -34]].map(([x, y]) => `<circle fill="#222" cx="${x}" cy="${y}" r="4"/>`).join('')}</g><rect ${I} fill="#E5484D" x="8" y="-46" width="40" height="40" rx="8" transform="rotate(14 28 -26)"/><circle fill="#FFFFFF" cx="22" cy="-32" r="4"/><circle fill="#FFFFFF" cx="34" cy="-20" r="4"/>`, 'Lucky', '🎲', 'Dice', 'Flip a coin 20 times. Do you get about the same number of heads and tails?'],
    angle: ['long', `<path ${I} fill="none" d="M-60-6h110M-60-6l80-60"/><path ${I} fill="none" stroke-dasharray="4 4" d="M-20-6a40 40 0 0 0 -8 -24"/><g class="is-glow">${t(-2, -16, 18)}45°</text></g>`, 'Angle', '📐', 'Protractor', 'Open a door a little, then more: find a right angle, an acute angle and an obtuse angle at home.'],
    algebra: ['round', `<rect ${I} fill="#FFFFFF" x="-62" y="-56" width="40" height="40" rx="4"/>${t(-42, -26, 28, '#E5484D')}?</text>${t(4, -28, 26)}+3=</text><g class="is-bob">${t(52, -28, 26)}7</text></g>`, 'Puzzle', '🧩', 'Puzzle box', 'Make up a missing-number puzzle (… + 4 = 9) for someone at home to solve.'],
    home: ['round', `<path ${I} fill="#E5484D" d="M-40-46l40-30l40 30z"/><rect ${I} fill="#FFE555" x="-32" y="-46" width="64" height="40"/><rect ${I} fill="#8A5A3B" x="-8" y="-30" width="16" height="24"/><rect ${I2} fill="#BFE8FF" x="-26" y="-40" width="12" height="10"/><rect ${I2} fill="#BFE8FF" x="14" y="-40" width="12" height="10"/>`, 'Home', '🏠', 'Toy house', 'Walk round your home and name every room in English.'],
    school: ['long', `<rect ${I} fill="#2F6B4F" x="-56" y="-66" width="90" height="54" rx="4"/>${t(-11, -32, 22, '#FFFFFF')}ABC</text><path ${I} fill="none" d="M-46-12v12M24-12v12"/><g class="is-bob"><path ${I} fill="#FFE555" d="M48-60l20 6-14 30z"/></g>`, 'School', '✏️', 'Pencil', 'Tell someone at home about your school day in five English sentences.'],
    friends: ['round', `<circle ${I} fill="#FFE555" cx="-24" cy="-40" r="22"/><circle ${I} fill="#F3A6C8" cx="24" cy="-40" r="22"/>${[-32, -16, 16, 32].map(x => `<circle fill="#222" cx="${x}" cy="-46" r="3"/>`).join('')}<path ${I2} fill="none" d="M-34-32c6 6 14 6 20 0M14-32c6 6 14 6 20 0"/><g class="is-glow"><path ${I2} fill="#E5484D" d="M0-78c-4-6-12-2-8 4l8 8l8-8c4-6-4-10-8-4z"/></g>`, 'Friendly', '😊', 'Feelings card', 'Ask three people at home "How do you feel today?" in English.'],
    town: ['rock', `<rect ${I} fill="#C9D1DC" x="-64" y="-70" width="34" height="64"/><rect ${I} fill="#F4A259" x="-24" y="-50" width="30" height="44"/>${[-58, -44].map(x => `<rect fill="#BFE8FF" x="${x}" y="-60" width="8" height="8"/>`).join('')}<path ${I} fill="none" d="M40-6v-56"/><path ${I} fill="#FFFFFF" d="M20-62h44l8 8-8 8h-44z"/>`, 'Town', '🏙️', 'Bus ticket', 'Draw a map of your street and label three places in English.'],
    play: ['long', `<g class="is-hop"><circle ${I} fill="#E5484D" cx="-34" cy="-28" r="20"/><path ${I2} fill="none" d="M-54-28h40M-34-48v40"/></g><rect ${I} fill="#5B8DEF" x="10" y="-30" width="24" height="24"/><rect ${I} fill="#FFE555" x="34" y="-30" width="24" height="24"/><rect ${I} fill="#7ED957" x="22" y="-54" width="24" height="24"/>`, 'Playground', '🧸', 'Teddy bear', 'Teach someone at home a game and explain the rules in English.'],
    story: ['round', `<path ${I} fill="#FFFFFF" d="M-60-60c20-8 40-8 60 4c20-12 40-12 60-4v54c-20-8-40-8-60 4c-20-12-40-12-60-4z"/><path ${I} fill="none" d="M0-56v54"/><path ${I2} fill="none" d="M-48-44h36M-48-34h36M-48-24h28M12-44h36M12-34h36"/><g class="is-glow">${spark(40, -76)}</g>`, 'Story', '📖', 'Story book', 'Read a short story with someone at home and retell it in five sentences.'],
    poem: ['twin', `<path ${I} fill="#FFFFFF" d="M-56-70h60v64h-60z"/><path ${I2} fill="none" d="M-46-56h40M-46-44h32M-46-32h40M-46-20h24"/><g class="is-bob"><path ${I} fill="#7FD0F0" d="M30-80c20 10 26 40 6 60l-6-4c10-20 8-40 0-56z"/></g><g class="is-glow">${t(56, -40, 24)}♪</text></g>`, 'Rhyme', '🪶', 'Feather pen', 'Find three pairs of rhyming words at home (cat – hat…) and make a little poem.'],
    news: ['long', `<rect ${I} fill="#FFFFFF" x="-62" y="-70" width="100" height="64" rx="3"/>${t(-12, -52, 14)}NEWS</text><rect fill="#C9D1DC" x="-54" y="-44" width="36" height="28"/><path ${I2} fill="none" d="M-10-40h40M-10-30h40M-10-20h30"/><g class="is-bob"><path ${I} fill="#222" d="M50-30v-22l10 6z"/></g>`, 'Headline', '📰', 'Newspaper', 'Write a headline about something that happened at home today.'],
    stage: ['round', `<path ${I} fill="#FFE555" d="M-56-66h40v24c0 16-40 16-40 0z"/><path ${I2} fill="none" d="M-48-40c6 6 18 6 24 0"/><path ${I} fill="#7FD0F0" d="M10-58h40v24c0 16-40 16-40 0z"/><path ${I2} fill="none" d="M18-28c6-6 18-6 24 0"/><path ${I} fill="#E5484D" d="M-70-80h140v8h-140z"/>`, 'Stage', '🎭', 'Theatre mask', 'Act out a short scene with someone at home – say one line happily, then sadly.'],
    planet: ['rock', `<g class="is-glow"><circle ${I} fill="#F4A259" cx="0" cy="-42" r="26"/></g><ellipse ${I} fill="none" cx="0" cy="-42" rx="44" ry="10"/><path ${I} fill="#8A5A3B" d="M40-6l14-30l14 30z"/><path ${I2} fill="#E5484D" d="M50-30l4-6l4 6z"/>`, 'Explorer', '🪐', 'Star chart', 'Look at the sky tonight and tell someone in English what you can see.'],
    eco: ['round', `${tree(-30, 1)}<g class="is-spin"><path ${I} fill="none" stroke-width="4" d="M24-56a20 20 0 1 1 -2 2"/></g><path ${I2} fill="#7ED957" d="M20-62l8 2-6 6z"/>`, 'Green', '♻️', 'Recycling bin', 'Sort your rubbish today: paper, plastic and food. Say each word in English.'],
    invent: ['long', `<g class="is-glow"><circle ${I} fill="#FFE555" cx="-20" cy="-50" r="22"/></g><rect ${I} fill="#C9D1DC" x="-30" y="-30" width="20" height="16"/><g class="is-spin"><circle ${I} fill="#C9D1DC" cx="40" cy="-34" r="18"/><circle ${I} fill="#FFFFFF" cx="40" cy="-34" r="6"/></g>`, 'Invention', '💡', 'Light bulb', 'Choose one machine at home and explain in English how it helps you.'],
    letter: ['rock', `<rect ${I} fill="#FFFFFF" x="-50" y="-62" width="90" height="56" rx="4"/><path ${I} fill="none" d="M-50-62l45 32l45-32"/><g class="is-bob"><circle ${I} fill="#E5484D" cx="-5" cy="-24" r="8"/></g>`, 'Letter', '✉️', 'Envelope', 'Write a short letter to someone in your family asking them for something – give two reasons.'],
  };
  const SUBJ_HOME = { animal: 'Choose an animal and tell someone at home three facts about it in English.', food: 'Help in the kitchen and name every food you touch in English.', weather: 'Look outside: say what the weather is like and what you should wear.', health: 'Keep a healthy-habit chart for three days: sleep, water, fruit and exercise.' };
  const subjOf = w => w && w.subject;
  function subjInfo(world, L) {
    const kind = (SUBJ[world.subject].find(([re]) => re.test(L.title)) || [0, 'count'])[1];
    const a = SUBJ_ART[kind] || [MOTIF_ART[kind][0], MOTIF_ART[kind][1], MOTIF_NAME[kind][0], MOTIF_NAME[kind][1], MOTIF_NAME[kind][2], SUBJ_HOME[kind] || ''];
    return { kind, art: [a[0], a[1]], word: a[2], specimen: [a[3], a[4]], home: a[5] };
  }
  const motifOf = t => (MOTIF.find(([re]) => re.test(t)) || [0, 'plant'])[1];
  const shortT = t => { let x = String(t).replace(/\?$/, '').replace(/^(the|parts of the)\s+/i, ''); x = x.charAt(0).toUpperCase() + x.slice(1); return x.split(/,| and (?=[a-z])/)[0]; };
  // everything the map and the island pages show about one lesson, for any world
  const ADJ = ['Sunny', 'Hidden', 'Golden', 'Tiny', 'Giant', 'Secret', 'Lucky', 'Misty', 'Happy', 'Silver'];
  function info(world, L) {
    if (world.key === 4) { const m = META[L.id] || [L.title, L.title, L.q || ''];
      return { art: ART[L.id] || ['round', ''], label: m[0], name: m[1], q: m[2], rule: RULE[L.id] || L.obj || '', specimen: SPECIMEN[L.id] || ['❔', L.title], home: HOME[L.id] || '' }; }
    const sj = subjOf(world) && subjInfo(world, L), k = sj ? sj.kind : motifOf(L.title), nm = sj ? [sj.word, ...sj.specimen] : MOTIF_NAME[k], bases = ['round', 'long', 'rock', 'twin'], [b, art] = sj ? sj.art : MOTIF_ART[k], d = sj ? null : ((window.IslandData || {})[world.key] || {})[L.id];
    // the lesson's own picture word stands on a signpost, so two islands about the same topic still look different
    const em = (L.vocab || []).map(v => v.emoji).find(Boolean) || (d && d[2]) || (sj && sj.specimen[0]) || '';
    const pic = em[0] === '@' ? Art.svg(em.slice(1), 26).replace('class="', 'x="-13" y="-62" class="artstill ') : `<text x="0" y="-41" text-anchor="middle" font-size="22">${em}</text>`;   // a word with a library drawing ('@plant'): art1.js puts HTML there, which a picture does not show (ISLE-SIGN-01)
    const sign = em ? `<g transform="translate(-74 -6)"><path ${I2} fill="none" d="M0 8V-34"/><rect ${I2} fill="#FFFFFF" x="-20" y="-66" width="40" height="34" rx="6"/>${pic}</g>` : '';
    const T = themeOf(world), props = [prop(T, 74, .5), T.pat === 'waves' ? tree(76, .55) : prop(T, 76, .4), `<path ${I2} fill="#9C9488" d="M60 6l8-14 10 4 6 10z"/><path ${I2} fill="#B9B2A6" d="M78 6l6-8 8 8z"/>`, `<g transform="translate(70 0)"><path ${I2} fill="none" d="M0 4v-14M8 4v-10"/><circle ${I2} fill="#F3A6C8" cx="0" cy="-14" r="5"/><circle ${I2} fill="#FFE555" cx="8" cy="-12" r="4"/></g>`, ''];
    return { art: [L.idx % 3 ? bases[(L.idx + bases.indexOf(b)) % 4] : b, art + props[L.idx % 5] + sign], label: shortT(L.title), name: d ? d[0].replace(/ (Isle|Island|Bay|Key|Cove|Point|Shore|Atoll|Lagoon|Cay|Harbour|Heights|Falls|Cliffs)$/, ' ' + T.sfx[L.idx % 6]) : `${sj ? ADJ[L.idx % ADJ.length] + ' ' : ''}${nm[0]} ${T.sfx[L.idx % 6]}`,
      q: L.q || `What will you find out about ${L.title.toLowerCase()}?`, rule: d ? d[1] : L.obj || '', specimen: d ? [d[2], d[3]] : [nm[1], nm[2]], home: d ? d[4] : sj ? sj.home : '' };
  }
  /* ---------- one world per stage: words, colours, guide, vehicle ---------- */
  const THEMES = {
    1: { title: 'Science Explorers: The Whispering Forest', place: 'clearing', places: 'clearings', a: 'a', go: 'hike', letsGo: 'start hiking', groups: 'parts of the forest', end: 'this forest', hi: 'Hoo-hoo!',
      guide: 'Ranger Hoot', kind: 'owl', placeEm: '🌳', vehEm: '⛺', bg: '#BEE3A5', pat: 'trees', ground: ['#9FCB86', '#A87A52', '#6CC04A', '#9C8B78'], sfx: ['Glade', 'Grove', 'Hollow', 'Clearing', 'Thicket', 'Den'] },
    2: { title: 'Science Explorers: The Deep Blue Reef', place: 'reef', places: 'reefs', a: 'a', go: 'dive', letsGo: 'dive in', groups: 'reef zones', end: 'this ocean', hi: 'Splash!',
      guide: 'Captain Pearl', kind: 'octopus', placeEm: '🪸', vehEm: '🤿', bg: '#5DB4D8', pat: 'bubbles', ground: ['#4C9CC0', '#F3D9A0', '#F3A6C8', '#A99FB5'], sfx: ['Reef', 'Lagoon', 'Grotto', 'Trench', 'Shoal', 'Kelp Bed'] },
    3: { title: 'Science Explorers: The Crystal Mountains', place: 'cave', places: 'caves', a: 'a', go: 'climb', letsGo: 'start climbing', groups: 'mountain trails', end: 'these mountains', hi: 'Hello up here!',
      guide: 'Kiko', kind: 'mountain goat', placeEm: '⛰', vehEm: '🎈', bg: '#CFE2F3', pat: 'peaks', ground: ['#AFC4D6', '#B9B2A6', '#FFFFFF', '#8F8A84'], sfx: ['Cave', 'Peak', 'Ridge', 'Cavern', 'Pass', 'Crag'] },
    4: { title: 'Science Explorers: The Discovery Islands', place: 'island', places: 'islands', a: 'an', go: 'sail', letsGo: 'set sail', groups: 'groups of islands', end: 'these islands', hi: 'Ahoy!',
      guide: 'Captain Shelly', kind: 'sea turtle', placeEm: '🏝', vehEm: '⛵', bg: '#8ED8EC', pat: 'waves', ground: null, sfx: ['Isle', 'Island', 'Cove', 'Key', 'Bay', 'Point'] },
    5: { title: 'Science Explorers: The Star Galaxy', place: 'planet', places: 'planets', a: 'a', go: 'fly', letsGo: 'blast off', groups: 'star systems', end: 'this galaxy', hi: 'Beep boop!',
      guide: 'Astro', kind: 'robot astronaut', placeEm: '🪐', vehEm: '🚀', bg: '#263569', pat: 'stars', ground: ['#4A5B95', '#B7A6F0', '#E1D6FF', '#9A8CD0'], sfx: ['Planet', 'Moon', 'Station', 'Comet', 'Nebula', 'Star'] },
    6: { title: 'Science Explorers: The Future City', place: 'zone', places: 'zones', a: 'a', go: 'zoom', letsGo: 'zoom away', groups: 'city districts', end: 'this city', hi: 'Zoom zoom!',
      guide: 'Pip', kind: 'city fox', placeEm: '🏙', vehEm: '🚝', bg: '#CFE9F2', pat: 'city', ground: ['#A9C3D1', '#C9D1DC', '#8CCB5E', '#AEB7C2'], sfx: ['Lab', 'Tower', 'Plaza', 'Dome', 'Hub', 'Park'] },
  };
  const themeOf = w => (w && w.theme) || THEMES[(w && (w.level || w.key)) || 4] || THEMES[4];
  // island bases recoloured into forest floor, sea bed, rock and snow, planet or pavement
  const recolor = (T, s) => !T.ground ? s : s.replace(/#BDEBF5/g, T.ground[0]).replace(/#F6DFA6/g, T.ground[1]).replace(/#8CCB5E/g, T.ground[2]).replace(/#B9B2A6/g, T.ground[3]);
  const base = (T, b) => recolor(T, BASE[b]);
  const PROP = { trees: (x, s) => tree(x, s), bubbles: (x, s) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="#3FA34D" d="M-6 6C-16-14 4-26-6-48C10-30-4-14 6 6z"/><path ${I} fill="#7ED957" d="M6 6C0-10 16-20 10-36C22-22 12-8 14 6z"/></g>`,
    peaks: (x, s) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="#2F7D4A" d="M0-64L18-30H8L22-6H-22L-8-30H-18z"/><path ${I} fill="#8A5A3B" d="M-4-6h8v10h-8z"/></g>`,
    stars: (x, s) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="#7FF5C8" d="M-10 4L-14-24L0-44L12-24L8 4z"/><path ${I2} fill="#BFE8FF" d="M10 4L16-12L24 4z"/></g>`,
    city: (x, s) => `<g transform="translate(${x} 0) scale(${s})"><path ${I} fill="none" d="M0 6V-54M0-54h12"/><circle ${I2} fill="#FFE555" cx="14" cy="-48" r="6"/></g>`, waves: (x, s) => palm(x, s) };
  const prop = (T, x, s) => PROP[T.pat](x, s);
  // the backdrop behind the map and the story pictures: waves, trees, bubbles, mountains, stars or buildings
  function backdrop(T, W, H) {
    let s = `<rect width="${W}" height="${H}" fill="${T.bg}"/>`; const n = (i, m) => (i * 7919) % m;
    if (T.pat === 'waves') { for (let y = 30; y < H; y += 64) s += `<path class="is-wave" d="M${(y * 7) % 90 - 90} ${y}${' q15 -7 30 0 t30 0'.repeat(Math.ceil(W / 60) + 3)}" fill="none" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="3" stroke-linecap="round"/>`; return s; }
    const count = Math.ceil(W * H / 9000);
    for (let i = 1; i <= count; i++) { const x = n(i, W), y = n(i * 13, H), k = i % 3;
      s += T.pat === 'trees' ? `<g opacity=".3" transform="translate(${x} ${y}) scale(${.7 + k * .3})"><path fill="#4E8F3E" d="M0-50L16-24H-16zM0-34L20 0H-20z"/></g>`
        : T.pat === 'bubbles' ? `<circle cx="${x}" cy="${y}" r="${3 + k * 3}" fill="none" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="2"/>`
        : T.pat === 'peaks' ? (i % 4 ? '' : `<g opacity=".5" transform="translate(${x} ${y}) scale(${.8 + k * .4})"><path fill="#B3C8DD" d="M-60 0L0-70L60 0z"/><path fill="#FFFFFF" d="M-16-52L0-70L16-52L6-48L0-54L-6-48z"/></g>`)
        : T.pat === 'stars' ? `<circle cx="${x}" cy="${y}" r="${1 + k * .8}" fill="#FFFFFF" opacity="${.5 + k * .2}"/>${i % 9 ? '' : spark(x, y)}`
        : (i % 3 ? '' : `<rect x="${x}" y="${y - 30 - k * 24}" width="${24 + k * 10}" height="${30 + k * 24}" rx="3" fill="#B6D6E3" opacity=".6"/>`); }
    return s;
  }
  const TITLES = Object.fromEntries([1, 2, 3, 5, 6].map(k => [k, THEMES[k].title]));
  const talkOf = (world, u) => world.key === 4 ? TALK[u.n] : `${themeOf(world).hi} ${/^welcome /i.test(u.title) ? '' : 'Welcome to '}${u.title}${/[.!?]$/.test(u.title) ? '' : '.'} ${u.blurb || ''}`;
  const WORLDS = { 4: { key: 4, title: THEMES[4].title, missions: ['5.2', '5.3', '5.6'] } };
  // Maths 11–16 and English 22–26 use the world of their stage level (Stage 3 Maths = the Crystal Mountains), with their own title, treasure and voice clips
  // Maths and English have their own guides (Science keeps the owl, octopus, goat, turtle, robot and fox)
  const GUIDE_FOR = {
    11: { guide: 'Spike', kind: 'hedgehog', hi: 'Sniff sniff!' }, 12: { guide: 'Clawdia', kind: 'hermit crab', hi: 'Click click!' }, 13: { guide: 'Waddles', kind: 'penguin', hi: 'Brrr, hello!' },
    14: { guide: 'Polly', kind: 'parrot', hi: 'Squawk, hello!' }, 15: { guide: 'Zib', kind: 'space alien', hi: 'Zib zab!' }, 16: { guide: 'Turbo', kind: 'city cat', hi: 'Purr-fect!' },
    21: { guide: 'Puddle', kind: 'duckling', hi: 'Quack, hello!' }, 22: { guide: 'Wally', kind: 'whale', hi: 'Hello from the deep!' }, 23: { guide: 'Hop', kind: 'rabbit', hi: 'Hop hop!' }, 24: { guide: 'Mango', kind: 'monkey', hi: 'Ooh ooh!' },
    25: { guide: 'Comet', kind: 'shooting star', hi: 'Twinkle twinkle!' }, 26: { guide: 'Bao', kind: 'panda', hi: 'Hi there, friend!' } };
  const SUBJECT_OF = k => (k >= 11 && k <= 16 ? 'maths' : k >= 21 && k <= 26 ? 'esl' : null);
  const world = k => { const sb = SUBJECT_OF(k), lv = sb ? k % 10 : k;
    const w = sb ? { key: k, level: lv, subject: sb, auto: true, title: THEMES[lv].title.replace('Science', sb === 'maths' ? 'Maths' : 'English'), missions: [] } : WORLDS[k] || (TITLES[k] ? { key: k, level: k, auto: true, title: TITLES[k], missions: [] } : null);
    if (w) w.theme = Object.assign({}, THEMES[lv], GUIDE_FOR[k] || {}); return w; };
  const STAR_NAMES = ['Discover', 'Investigate', 'Apply'];
  const star = (x, on) => `<path transform="translate(${x} 58)" d="M0-12l3.5 7.3 8 1.1-5.8 5.6 1.4 8L0 6.1l-7.1 3.9 1.4-8-5.8-5.6 8-1.1z" fill="${on ? '#FFE555' : '#FFFFFF'}" ${I2}/>`;
  const boat = `<g class="is-boat"><path ${I} fill="#E5484D" d="M-22 0H22L14 14H-14z"/><path ${I} fill="none" d="M0 0V-36"/><path ${I} fill="#FFFFFF" d="M2-34L24-6H2z"/></g>`;
  const ship = `<g class="is-bob"><path ${I} fill="#8A5A3B" d="M-46 0H46L32 24H-32z"/><path ${I} fill="none" d="M-10 0V-70M20 0V-56"/><path ${I} fill="#FFFFFF" d="M-8-68C14-60 14-30-8-22z"/><path ${I} fill="#FFFFFF" d="M22-54C38-48 38-26 22-20z"/><path ${I} fill="#E5484D" d="M-10-70l-18 6 18 6z"/></g>`;
  const fog = `<g class="is-fog" opacity=".8"><ellipse cx="0" cy="-20" rx="92" ry="48" fill="#EAF6FA"/><circle cx="-40" cy="-46" r="26" fill="#EAF6FA"/><circle cx="20" cy="-56" r="32" fill="#EAF6FA"/><path ${I} fill="#FFFFFF" d="M-12-20v-8a12 12 0 0 1 24 0v8"/><rect ${I} fill="#FFE555" x="-18" y="-20" width="36" height="26" rx="4"/></g>`;
  /* ---------- the map: clusters left to right, islands in a zigzag, the expedition ship after each cluster ---------- */
  const treasureArt = (claimed, T = THEMES[4]) => recolor(T, `<ellipse cx="0" cy="34" rx="150" ry="34" fill="#BDEBF5"/><path ${I} fill="#F6DFA6" d="M-130 32C-124-4-70-22 0-22C70-22 124-4 130 32C90 52-90 52-130 32z"/>
    ${prop(T, -96, .9)}${prop(T, 100, .75)}<path ${I} fill="#8CCB5E" d="M-90 10C-70-6-36-14 0-14C38-14 70-6 92 10C50 20-50 20-90 10z"/>
    ${claimed ? `<g class="is-glow"><circle cx="0" cy="-46" r="70" fill="#FFE555" opacity=".35"/></g>` : ''}
    <g transform="translate(0 -8)"><rect ${I} fill="#B8742A" x="-46" y="-56" width="92" height="56" rx="6"/>
      ${claimed ? `<path ${I} fill="#D99A3D" d="M-46-56L-40-100H40L46-56z"/>${[[-26, -62], [-6, -70], [16, -64], [30, -58], [-14, -58]].map(([x, y]) => `<circle ${I2} fill="#FFE555" cx="${x}" cy="${y}" r="9"/>`).join('')}<path ${I2} fill="#7FD0F0" d="M2-80l8 10-8 10-8-10z"/><path ${I2} fill="#E5484D" d="M-30-78l6 8-6 8-6-8z"/>`
        : `<path ${I} fill="#D99A3D" d="M-46-56C-46-90 46-90 46-56z"/><rect ${I} fill="#FFE555" x="-10" y="-48" width="20" height="20" rx="3"/>`}</g>
    ${spark(-60, -86)}${spark(66, -96, 'd2')}`);
  const wrap = (t, n) => { const out = []; let line = ''; String(t).split(/\s+/).forEach(w => { if ((line + ' ' + w).trim().length > n) { out.push(line.trim()); line = w; } else line += ' ' + w; }); if (line.trim()) out.push(line.trim()); return out; };
  // the name on the sign of an island, in full: one line, two, or three for the very long ones (one name in four was cut inside a word, ISLE-NAME-02)
  const nameOf = (id, name) => { const t = `${id} ${name}`, two = wrap(t, 18); return two.length < 3 ? two : wrap(t, 23); };
  /* the map runs top to bottom; the treasure waits at the end.
     per = 0: one long way, each group opens with the card of its guide (the landing page shows its beginning).
     per = 2, 4 or 6 islands to a row: the course page. The rows of a group turn like a snake, the expedition ship is the last stop, and win holds the part of the picture with that group, [top, height]: the page looks at one group at a time (MAP-LONG-01) */
  function geometry(units, narrow, intro, per, more) {   // more: the room that signs of two or three lines need
    const X = narrow ? [120, 340] : [190, 450, 710, 450], STEP = narrow ? 190 : 170, ROW = 222 + more, DIP = 36, W = per ? 235 * per : narrow ? 460 : 900, isl = [], exp = [], clusters = [], win = {}; let y = 40, k = 0;
    units.forEach(u => {
      const y0 = y, n = u.lessons.length, top = y + (per ? 130 : 222 + intro(u).length * 22), rows = per ? Math.ceil((n + 1) / per) : 0, cols = per && Math.ceil((n + 1) / rows), off = (per - cols) / 2;   // the first island with its flag stands clear of the card above it (MAP-COVER-01); rows of one length, in the middle
      const stop = j => { const r = Math.floor(j / cols), c = j % cols, col = r % 2 ? cols - 1 - c : c; return { x: W / per * (col + off + .5), y: top + r * ROW + (col % 2 ? DIP : 0) }; };
      u.lessons.forEach((l, j) => isl.push({ ...l, unit: u.n, ...(per ? stop(j) : { x: X[k++ % X.length], y: top + j * STEP }) })); exp.push({ unit: u.n, ...(per ? stop(n) : { x: W / 2, y: top + n * STEP + 40 }) });
      y = per ? top + (rows - 1) * ROW + DIP + 126 + more : top + n * STEP + 180; win[u.n] = [top - 120, y - top + 120]; clusters.push({ n: u.n, y0, y1: y - 30 }); y += 30; });
    win.end = [y - 20, 270]; return { W, isl, exp, clusters, win, tr: { x: W / 2, y: y + 90 }, H: y + 270 };
  }
  // units: [{n, title, blurb, lessons:[{id, title, idx, stars, mission, done, here, q, obj}], testDone}]; treasure: {claimed}
  function map(world, units, narrow, treasure = {}, tr = t => t, per = 0) {   // tr: the words of the page in the language of the visitor; names of units and lessons stay English
    const chars = narrow ? 34 : 62, intro = u => wrap(talkOf(world, u), chars);
    const EXP = per ? 76 : 38, half = per ? 108 : 128, G = geometry(units, narrow, intro, per, 17 * Math.max(0, ...units.flatMap(u => u.lessons.map(l => nameOf(l.id, info(world, l).label).length - 1)))), W = G.W, H = G.H, T = themeOf(world); Music.use(world.level || world.key);
    let s = `<svg class="isle-map" viewBox="0 0 ${W} ${H}" data-win='${JSON.stringify(G.win)}' xmlns="http://www.w3.org/2000/svg" role="group" aria-label="${esc(world.title)}">${backdrop(per ? { ...T, bg: 'none' } : T, W, H)}`, cards = '';
    if (!per) G.clusters.forEach((c, i) => { const u = units.find(x => x.n === c.n), lines = intro(u), got = u.lessons.reduce((a, l) => a + l.stars, 0), bw = W - 80, bh = 78 + lines.length * 22;
      s += `<rect x="16" y="${c.y0}" width="${W - 32}" height="${c.y1 - c.y0}" rx="40" fill="#FFFFFF" opacity="${i % 2 ? .14 : .22}"/>`;
      cards += `<g id="clu-${c.n}" class="clu" data-unit="${c.n}" tabindex="0" role="button" aria-label="Hear ${esc(T.guide)} introduce Unit ${c.n} ${esc(u.title)}" transform="translate(40 ${c.y0 + 18})"><rect width="${bw}" height="${bh}" rx="18" fill="#FFFFFF" ${I2}/><text class="isle-sub" x="${bw - 18}" y="${bh - 14}" text-anchor="end">🔊 ${esc(tr('Tap to listen'))}</text>
        <text class="isle-clu" x="${narrow ? 18 : 120}" y="32">Unit ${c.n} · ${esc(u.title)}</text><text class="isle-sub" x="${bw - 18}" y="32" text-anchor="end">★ ${got}/${u.lessons.length * 3}</text>
        ${lines.map((t, k) => `<text class="isle-talk" x="${narrow ? 18 : 120}" y="${58 + k * 22}">${k === 0 ? '“' : ''}${esc(t)}${k === lines.length - 1 ? '”' : ''}</text>`).join('')}
        ${narrow ? '' : `<g transform="translate(58 ${bh / 2 + 6})"><g class="is-bob">${guide(T, 1)}</g></g>`}</g>`; });
    const pts = []; G.isl.forEach(p => { pts.push([p.x, p.y + 34]); const last = G.isl.filter(q => q.unit === p.unit).slice(-1)[0] === p; if (last) { const e = G.exp.find(x => x.unit === p.unit); pts.push([e.x, e.y + 30]); } });
    pts.push([G.tr.x, G.tr.y]);
    let d = `M${pts[0][0]} ${pts[0][1]}`; for (let i = 1; i < pts.length; i++) { const [x0, y0] = pts[i - 1], [x1, y1] = pts[i]; d += ` C${x0} ${(y0 + y1) / 2} ${x1} ${(y0 + y1) / 2} ${x1} ${y1}`; }
    s += `<path d="${d}" fill="none" stroke="#FFFFFF" stroke-width="5" stroke-dasharray="2 14" stroke-linecap="round"/>${cards}`;   // the cards lie on the path, so it runs through no text
    // the clear box behind a picture takes the finger between its parts: in Safari the middle of two islands was the sea (ISLE-TAP-01)
    G.isl.forEach(p => { const f = info(world, p), [bs, art] = f.art, nm = nameOf(p.id, f.label);
      s += `<g class="isle${p.stars >= 3 ? ' won' : ''}${p.mission && p.done ? ' on' : ''}" id="isle-${p.id.replace('.', '-')}" transform="translate(${p.x} ${p.y})">
        <g class="isle-pic" data-sid="${p.id}" tabindex="0" role="button" aria-label="Start lesson ${p.id} ${esc(p.title)}, ${p.stars} of 3 stars"><title>${esc(p.id + ' ' + p.title + ' – ' + f.q)}</title><rect x="-84" y="-58" width="168" height="126" fill="transparent"/>
        <g class="isle-body">${base(T, bs)}${art}${p.stars >= 3 && !p.mission ? `<g transform="translate(70 -8)"><path ${I} fill="none" d="M0 10V-36"/><path ${I} fill="#FFE555" d="M0-36l22 7-22 7z"/></g>` : ''}</g>
        ${(p.free || '').trim() || p.mission ? `<g transform="translate(-86 -96)"><rect x="-4" y="-14" width="74" height="22" rx="11" fill="#222"/><text class="isle-tag" x="33" y="2" text-anchor="middle">${esc(tr((p.free || '').trim() || 'Mission'))}</text></g>` : ''}
        ${star(-26, p.stars > 0)}${star(0, p.stars > 1)}${star(26, p.stars > 2)}</g>
        <g class="isle-peek" data-peek="${p.id}" tabindex="0" role="button" aria-label="Peek inside lesson ${p.id}: summary and words"><rect class="isle-hit" x="-100" y="72" width="200" height="${Math.max(54, 22 + 17 * nm.length)}"/><rect x="-96" y="76" width="192" height="${13 + 17 * nm.length}" rx="8" fill="#FFFFFF" ${I2}/>
          ${nm.map((t, i) => `<text x="-8" y="${96 + i * 17}" text-anchor="middle" class="isle-name"${t.length > 18 ? ' textLength="146" lengthAdjust="spacingAndGlyphs"' : ''}>${esc(t)}</text>`).join('')}<circle cx="80" cy="${82.5 + 8.5 * nm.length}" r="10" fill="#FFE555" ${I2}/><text x="80" y="${87.5 + 8.5 * nm.length}" text-anchor="middle" class="isle-i">i</text></g>
        ${p.here ? `<g class="herechar" transform="translate(0 -40)"><g class="is-bob">${guide(T, 1.25)}</g></g>` : ''}</g>`; });
    G.exp.forEach(e => { const u = units.find(x => x.n === e.unit), t = `${u.testDone ? '✓ ' : ''}${tr(`Unit ${e.unit} expedition · Unit Test`)}`;
      s += `<g class="isle exp" id="exp-${e.unit}" data-test="${e.unit}" tabindex="0" role="button" aria-label="Unit ${e.unit} expedition: Unit Test${u.testDone ? ', done' : ''}" transform="translate(${e.x} ${e.y})">${vehicle(T)}
        <rect x="${-half}" y="${EXP}" width="${half * 2}" height="30" rx="8" fill="${u.testDone ? '#FFE555' : '#FFFFFF'}" ${I2}/><text x="0" y="${EXP + 20}" text-anchor="middle" class="isle-name">${esc(t)}</text></g>`; });
    const got = units.filter(u => u.testDone).length;
    s += `<g class="isle treasure${treasure.claimed ? ' claimed' : ''}" id="treasure" data-treasure="1" tabindex="0" role="button" aria-label="The treasure: ${treasure.claimed ? 'found' : 'pass every Unit Test to claim it'}" transform="translate(${G.tr.x} ${G.tr.y})">${treasureArt(treasure.claimed, T)}
      <rect x="-150" y="70" width="300" height="56" rx="12" fill="#FFE555" ${I2}/><text x="0" y="94" text-anchor="middle" class="isle-name">${esc(tr(treasure.claimed ? 'Treasure found!' : profOf(world)[1] + '\'s Treasure'))}</text>
      <text x="0" y="116" text-anchor="middle" class="isle-sub">${esc(tr(`${got} of ${units.length} expeditions done`))}</text></g>`;
    return s + '</svg>';
  }
  /* ---------- one guide at home, 220 × 130: the picture at the head of every page of a learner. cast: the guide of a course of Stages 7–9 (a library drawing, 96 px); the squared paper is the page's ---------- */
  function scene(k, cast = '') {
    const w = world(k), T = w ? themeOf(w) : PAPER;
    return `<svg viewBox="0 0 220 130" preserveAspectRatio="xMidY${w ? 'Mid slice' : 'Max meet'}" xmlns="http://www.w3.org/2000/svg">${w ? backdrop(T, 220, 130) + `<g transform="translate(110 86)">${base(T, 'long')}${prop(T, -76, .42)}${prop(T, 78, .36)}</g>` : `<ellipse cx="110" cy="116" rx="74" ry="9" fill="rgb(201,215,246)"/>`}<g transform="translate(110 ${w ? 74 : 116})"><g class="is-bob">${w ? guide(T, 1.3) : `<g transform="scale(1.2) translate(-48 -88)">${cast}</g>`}</g></g></svg>`;
  }
  /* ---------- the way into Camday (log in, sign up): five places of one world joined by the path of the map, the guide stands at the step on the screen ---------- */
  // lv 1–6: the world of that stage, 7–9: squared paper, the way is a curve with its points. at: the place of the guide (1–5), 0 = no steps, the three guides together.
  // W, H: the box in pixels (over 320 high = the tall picture with a name under each place). cast: the guides of Stages 7–9 (library drawings, 96 px). The guides of the subjects come in the order Science, Maths, English
  const PAPER = { bg: '#EAF0FF', pat: 'paper' }, paper = (W, H) => `<rect width="${W}" height="${H}" fill="${PAPER.bg}"/><path d="${Array.from({ length: Math.ceil(W / 24) }, (_, i) => `M${i * 24 + 12} 0V${H}`).join('')}${Array.from({ length: Math.ceil(H / 24) }, (_, i) => `M0 ${i * 24 + 12}H${W}`).join('')}" stroke="rgb(201,215,246)" stroke-width="1.5"/>`;
  function way({ lv = 4, at = 0, W, H, cast, names = [], who = [0, 1, 2] }) {
    const w = world(lv), T = w ? themeOf(w) : PAPER, tall = H > 320, dark = T.pat === 'stars', line = w ? '#FFFFFF' : 'rgb(59,111,208)';
    const man = (i, s) => w ? guide(themeOf(world(lv + i * 10)), s) : `<g transform="scale(${s * .8}) translate(-48 -86)">${(cast || [])[i] || ''}</g>`;
    let bg = w ? backdrop(T, W, H) : paper(W, H);
    const sun = (x, y, r) => (dark || !w ? '' : `<circle ${I} fill="rgb(255,229,85)" cx="${x}" cy="${y}" r="${r}"/>`), put = (x, y, s, g) => `<g transform="translate(${x} ${y}) scale(${s})">${g}</g>`;
    const land = (x, y, s, b, more = '') => put(x, y, s, w ? base(T, b) + more : `<ellipse cx="0" cy="24" rx="104" ry="14" fill="rgb(201,215,246)"/>`);
    let g = '';
    if (!at) {   // log in: the guides of the three subjects wait on one shore
      const s = tall ? Math.min(W / 460, H / 460, 1.9) : Math.min(W / 330, H / 120) * .92, x = W / 2, y = tall ? H * .56 : H - 30 * s;
      g += sun(W - 60 * s, 46 * s, 22 * s) + land(x, y, s * 1.55, 'long', prop(T.pat === 'paper' ? THEMES[6] : T, -78, .42) + prop(T.pat === 'paper' ? THEMES[6] : T, 80, .36));
      if (tall && w) g += put(W * .2, H * .86, s * .8, vehicle(T)) + put(W * .8, H * .24, s * .5, base(T, 'round') + prop(T, 0, .7));
      [[-88, 0, 1], [88, 0, 2], [0, 8, 0]].forEach(([dx, dy, i]) => { g += put(x + dx * s, y + dy * s, s, `<g class="is-bob">${man(i, i ? 1.05 : 1.2)}</g>`); });
    } else {
      const low = H - 84, high = 190, k = tall ? Math.min(W / 560, (low - high) / 400, 1.5) : 1, L = Math.min(W - 100, 560), P = tall   // the tall picture keeps its upper edge free for the words
        ? (w ? [150, 412, 160, 418, 292] : [56, 148, 240, 332, 424]).map((x, i) => [W / 2 + (x - 280) * k, low - (low - high) * (w ? i / 4 : [.02, .2, .46, .72, .94][i])])
        : [0, 1, 2, 3, 4].map(i => [(W - L) / 2 + L * i / 4, (H - 14) * (i % 2 ? .62 : .84)]);
      const d = P.slice(1).reduce((a, [x1, y1], i) => { const [x0, y0] = P[i]; return a + (!w ? ` L${x1} ${y1}` : tall ? ` C${x0} ${(y0 + y1) / 2} ${x1} ${(y0 + y1) / 2} ${x1} ${y1}` : ` C${(x0 + x1) / 2} ${y0} ${(x0 + x1) / 2} ${y1} ${x1} ${y1}`); }, `M${P[0][0]} ${P[0][1]}`);
      if (tall) g += sun(W - 70, 74, 32) + (w ? put(W / 2 + 206 * k, H - 40, .66 * k, vehicle(T)) : `<path d="M${W / 2 - 244 * k} ${high - 10}V${low + 44}H${W / 2 + 244 * k}" fill="none" ${I}/>`);
      g += `<path d="${d}" fill="none" stroke="${line}" stroke-width="${tall ? 6 : 4}" stroke-dasharray="${w ? (tall ? '2 15' : '1 10') : 'none'}" stroke-linecap="round"/>`;
      const kinds = ['round', 'rock', 'long', 'twin', 'round'], s = tall ? .72 * k : .25;
      P.forEach(([x, y], i) => { const n = i + 1, done = n < at, here = n === at;
        g += w ? land(x, y, s, kinds[i], tall ? prop(T, 74, .5) + (done ? `<path ${I} fill="none" d="M-52 6V-44"/><path ${I} fill="rgb(255,229,85)" d="M-52-44l26 8-26 8z"/>` : '') : '') : tall ? `<circle cx="${x}" cy="${y}" r="9" fill="${done || here ? 'rgb(255,229,85)' : '#FFFFFF'}" ${I}/>` : '';
        if (!tall && !here) g += `<circle cx="${x}" cy="${y - 7}" r="11" fill="${done ? 'rgb(255,229,85)' : '#FFFFFF'}" ${I2}/>` + (done ? `<path d="M${x - 5} ${y - 7}l4 4 7-8" fill="none" ${I2}/>` : `<text class="way-n" x="${x}" y="${y - 2.5}" text-anchor="middle">${n}</text>`);
        if (tall && names[i]) { const tw = names[i].length * 9.4 + 58; g += `<g transform="translate(${w ? x : x + tw / 2 + 8} ${w ? y + 40 * k : y + 14})"><rect x="${-tw / 2}" y="0" width="${tw}" height="32" rx="6" fill="${here ? 'rgb(255,229,85)' : '#FFFFFF'}" ${I2}/><circle cx="${-tw / 2 + 18}" cy="16" r="10" fill="${done || here ? '#222222' : '#FFFFFF'}" stroke="#222222" stroke-width="2"/>${done ? `<path d="M${-tw / 2 + 13.5} 16l3.5 3.5 6-7" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>` : `<text class="way-n${here ? ' on' : ''}" x="${-tw / 2 + 18}" y="20.5" text-anchor="middle">${n}</text>`}<text class="way-t" x="${-tw / 2 + 36}" y="21">${esc(names[i])}</text></g>`; }
      });
      const [x, y] = P[at - 1], team = tall ? who : who.slice(0, 1), n = team.length;   // the strip has room for one of them
      team.forEach((i, j) => { g += put(x + (j - (n - 1) / 2) * 74 * k, y - (tall ? 4 * k : 6), 1, `<g class="is-bob">${man(i, tall ? (n > 1 ? 1.15 : 1.6) * k : Math.min(.82, (H - 14) / 88))}</g>`); });
    }
    return `<svg class="way" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${bg}${g}</svg>`;
  }
  /* ---------- the way through one unit, on the home page of a learner: its lessons are places of the world (Stages 7–9: pictures pinned on squared paper), the Unit Test waits at the end, the guide stands at the lesson on hand ---------- */
  const sea = (k, W, H) => { const w = world(k); return w ? `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="xMidYMid slice" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${backdrop(themeOf(w), W, H)}</svg>` : ''; };
  // list: [{id, name, href, say, state: 'done' | 'here' | 'open' | 'shut', L: the lesson for info(), pic: its drawing, or img: the still of its film}], the last one {test: true, sub}. W: the room in pixels, so that the words keep their size on every screen
  function trail(k, list, { W, cast = '', ticket = '' }) {
    const w = world(k), T = w ? themeOf(w) : PAPER, small = W < 480, n = list.length, fit = Math.max(1, Math.floor(W / (small ? 64 : 116))), rows = Math.ceil(n / fit), cols = Math.ceil(n / rows);
    const cw = Math.min(W / cols, small ? 104 : 236), max = Math.floor((cw - 28) / 6.9), names = list.map(o => (o.test ? small || o.name.length * 7.2 < cw - 25 ? [o.name, o.sub] : wrap(o.name, max) : wrap(`${o.id} ${o.name}`, max))), tall = Math.max(2, ...names.map(l => l.length));   // the name of a lesson in full, in two lines or more beside its number; a long name of the Unit Test (Vietnamese; the letters of Arabic are narrow) takes the line of its minutes (TICKET-LONG-01)
    const k1 = cw / 226, top = w ? 12 + 134 * k1 : small ? 44 : 74, RH = small ? 92 : 130 + 17 * tall, dip = small ? 10 : rows > 1 ? 18 : 40, pw = cw - (small ? 12 : 26), ph = pw * .5625, foot = (w ? 40 * k1 : ph / 2) + 4, bh = small ? 24 : 10 + 17 * tall, H = Math.ceil(top + (rows - 1) * RH + dip + foot + bh + 3), x0 = (W - cw * cols) / 2;
    const P = list.map((_, i) => { const r = Math.floor(i / cols), c = i % cols, col = r % 2 ? cols - 1 - c : c; return [x0 + cw * (col + .5), top + r * RH + (col % 2 ? dip : 0)]; });
    const line = P.slice(1).reduce((d, [x, y], i) => { const [a, b] = P[i], m = (a + x) / 2, side = a > W / 2 ? cw * .55 : -cw * .55; return d + (Math.abs(b - y) < RH / 2 ? ` C${m} ${b + 8} ${m} ${y + 8} ${x} ${y + 8}` : ` C${a + side} ${b + 8} ${x + side} ${y + 8} ${x} ${y + 8}`); }, `M${P[0][0]} ${P[0][1] + 8}`);
    let g = `<path d="${line}" fill="none" stroke="${w ? '#FFFFFF' : 'rgb(59,111,208)'}" stroke-width="${small ? 4 : 5}" stroke-dasharray="${w ? '1 11' : 'none'}" stroke-linecap="round"/>`;
    list.forEach((o, i) => { const [x, y] = P[i], shut = o.state === 'shut', here = o.state === 'here', by = y + foot;
      let pic = w ? (o.test ? `<g transform="scale(${k1 * 1.15})">${vehicle(T)}</g>` : `<g transform="scale(${k1})">${(f => base(T, f[0]) + f[1])(info(w, o.L).art)}</g>`)
        : o.test ? `<g transform="scale(${ph / 88}) translate(-48 -52)">${ticket}</g>` : `<g transform="rotate(${[-2.2, 1.8, -1.2, 2.4][i % 4]})"><rect x="${-pw / 2}" y="${-ph / 2}" width="${pw}" height="${ph}" rx="4" fill="#FFFFFF" ${I}/>${(at => o.pic ? o.pic.replace('<svg ', `<svg ${at} `) : `<image href="${esc(o.img || '')}" ${at}/>`)(`x="${-pw / 2 + 5}" y="${-ph / 2 + 5}" width="${pw - 10}" height="${ph - 10}" preserveAspectRatio="xMidYMid ${o.pic && !/class="sc"/.test(o.pic) ? 'meet' : 'slice'}"`)}<circle cx="0" cy="${-ph / 2}" r="${small ? 4 : 6}" fill="#E5484D" ${I2}/></g>`;
      if (here) pic += w ? `<g transform="scale(${k1}) translate(0 -36)"><g class="is-bob">${guide(T, small ? 1.5 : 1.3)}</g></g>` : `<g transform="translate(${-pw / 2 - (small ? 2 : 8)} ${ph / 2 + 2}) scale(${small ? .42 : .7}) translate(-34 -92)"><g class="is-bob">${cast}</g></g>`;
      const bw = small ? (o.test ? 40 : 44) : cw - 12, ink = w && o.test && !here ? '#FFFFFF' : '#222222';   // Stages 7–9: white boxes, the one on hand has the ink line; yellow is the main button beside them
      const mark = (mx, my) => o.state === 'done' ? `<circle cx="${mx}" cy="${my}" r="9" fill="rgb(40,124,52)" stroke="#222222" stroke-width="1.5"/><path d="M${mx - 4} ${my}l3 3 5.5-6" fill="none" stroke="#FFFFFF" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>` : shut ? `<g transform="translate(${mx - 6} ${my - 8})"><path d="M2 7V4.500a4 4 0 0 1 8 0V7" fill="none" stroke="${ink}" stroke-width="2"/><rect y="7" width="12" height="9" rx="2" fill="${ink}"/></g>` : '';
      g += `<a class="tr-stop ${o.state}${o.test ? ' test' : ''}" href="${esc(o.href)}" aria-label="${esc(o.say)}"><title>${esc(o.say)}</title><g class="tr-pic" transform="translate(${x} ${y})">${pic}</g>
        <g transform="translate(${x} ${by})"><rect class="tr-box" x="${-bw / 2}" y="0" width="${bw}" height="${bh}" rx="${w ? 7 : 4}" ${w ? `fill="${here ? 'rgb(255,229,85)' : o.test ? '#222222' : '#FFFFFF'}" ${I2}` : `fill="#FFFFFF" stroke="${here ? '#222222' : 'rgb(128,128,128)'}" stroke-width="${here ? 3 : 1}"`}/>${small
        ? (o.test ? (o.state === 'done' ? '' : `<path d="M-5 5v15M-5 6h12l-4 4 4 4h-12" fill="none" stroke="${ink}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round"/>`) : `<text class="tr-n" x="0" y="17" text-anchor="middle" fill="${ink}">${esc(o.id)}</text>`) + mark(o.test && o.state === 'done' ? 0 : bw / 2, o.test && o.state === 'done' ? 12 : 1)
        : names[i].map((t, j) => `<text class="tr-t" x="${-bw / 2 + 9}" y="${18 + 17 * j}" fill="${ink}">${j ? esc(t) : `<tspan class="tr-n">${esc(o.test ? t : o.id)}</tspan>${esc(o.test ? '' : t.slice(o.id.length))}`}</text>`).join('') + mark(bw / 2 - 4, 2)}</g></a>`; });
    return `<svg class="trail" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" role="group">${g}</svg>`;
  }
  /* ---------- the stage badge: one per subject and stage, won with every Unit Test of the journey ---------- */
  const burst = (r, n, k) => { let d = ''; for (let i = 0; i < n * 2; i++) { const a = Math.PI * i / n - Math.PI / 2, rr = i % 2 ? r * k : r; d += (i ? 'L' : 'M') + (Math.cos(a) * rr).toFixed(1) + ' ' + (Math.sin(a) * rr).toFixed(1); } return d + 'Z'; };
  function journeyBadge(w, earned) {
    const T = themeOf(w), col = { science: '#3FA34D', maths: '#7A4BD1', esl: '#E5484D' }[w.subject || 'science'];
    return rgb(`<svg viewBox="-80 -80 160 175" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(`${subjName(w)} Stage ${w.level || w.key} badge${earned ? '' : ' (not earned yet)'}`)}">
      <path ${I2} fill="${earned ? '#E5484D' : '#E6E9EE'}" d="M-34 30l-16 58 18-10 12 16 10-56z"/><path ${I2} fill="${earned ? '#5B8DEF' : '#E6E9EE'}" d="M34 30l16 58-18-10-12 16-10-56z"/>
      <path ${I} fill="${earned ? '#FFE555' : '#D5DAE1'}" d="${burst(66, 16, .86)}"/><circle cx="0" cy="-4" r="52" fill="${earned ? col : '#E6E9EE'}"/><circle cx="0" cy="-4" r="46" fill="${earned ? T.bg : '#F2F4F7'}" ${I}/>
      <g transform="translate(0 14)" opacity="${earned ? 1 : .35}">${guide(T, 1)}</g>
      <rect x="-66" y="40" width="132" height="22" rx="6" fill="#FFFFFF" ${I2}/><text x="0" y="55" text-anchor="middle" font-size="10.5" font-weight="800" fill="#222" font-family="Outfit,sans-serif">${esc(`${subjName(w)} · Stage ${w.level || w.key}`.toUpperCase())}</text></svg>`);
  }
  /* ---------- missions ---------- */
  const h = (tag, attrs, ...kids) => { const e = document.createElement(tag); for (const [k, v] of Object.entries(attrs || {})) { if (v == null || v === false) continue; if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'html') e.innerHTML = v; else e.setAttribute(k, v === true ? '' : v); }
    kids.flat().forEach(k => { if (k != null && k !== false) e.append(k.nodeType ? k : document.createTextNode(k)); }); return e; };
  const svgEl = (vb, inner, label) => h('div', { class: 'msvg', html: `<svg viewBox="${vb}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="${esc(label)}">${inner}</svg>` });
  // a choice that explains what to look at again when it is wrong; nothing is lost, the learner just tries again
  function choose(prompt, opts, onRight, opts2 = {}) {
    const fb = h('p', { class: 'mfb', 'aria-live': 'polite' }), box = h('div', { class: 'mq' }, h('p', { class: 'mprompt' }, prompt));
    const row = h('div', { class: 'mopts' + (opts2.cols ? ' cols' : '') }); let picked = null;
    opts.forEach(o => row.append(h('button', { type: 'button', class: 'mopt', onclick: ev => { row.querySelectorAll('.mopt').forEach(b => b.classList.remove('sel', 'bad')); picked = o; ev.currentTarget.classList.add('sel');
      if (!opts2.check) answer(ev.currentTarget); } }, o.t)));
    const answer = btn => { if (picked.ok) { btn.classList.add('good'); fb.className = 'mfb ok'; fb.textContent = picked.fb || 'Yes! ' ; row.querySelectorAll('.mopt').forEach(b => { b.disabled = true; }); onRight && onRight(); }
      else { btn.classList.add('bad'); fb.className = 'mfb no'; fb.textContent = picked.fb; } };
    box.append(row, fb); return box;
  }
  const tasks = h;   // alias for readability below
  // pick one item from each column (conclusion + evidence), then check together
  function pairs(prompt, cols, isRight, hint, onRight) {
    const sel = cols.map(() => null), fb = h('p', { class: 'mfb', 'aria-live': 'polite' }), box = h('div', { class: 'mq' }, h('p', { class: 'mprompt' }, prompt));
    const grid = h('div', { class: 'mpairs' });
    cols.forEach((c, ci) => { const col = h('div', { class: 'mcol' }, h('b', {}, c.title)); c.opts.forEach((t, oi) => col.append(h('button', { type: 'button', class: 'mopt', 'aria-pressed': 'false', onclick: ev => { col.querySelectorAll('.mopt').forEach(b => { b.classList.remove('sel'); b.setAttribute('aria-pressed', 'false'); }); ev.currentTarget.classList.add('sel'); ev.currentTarget.setAttribute('aria-pressed', 'true'); sel[ci] = oi; } }, t))); grid.append(col); });
    const go = h('button', { type: 'button', class: 'btn primary small', onclick: () => { if (sel.some(v => v == null)) { fb.className = 'mfb no'; fb.textContent = 'Choose one from each list first.'; return; }
      const r = isRight(sel); if (r === true) { fb.className = 'mfb ok'; fb.textContent = 'That matches the evidence. Well reasoned!'; go.disabled = true; onRight(); } else { fb.className = 'mfb no'; fb.textContent = r || hint; } } }, 'Check my answer');
    box.append(grid, go, fb); return box;
  }
  const done = (txt) => h('p', { class: 'mfb ok' }, txt);
  const MISSIONS = {
    /* 5.2 Light travels in straight lines — Beacon Rock: get the beacon's light through three cards to the boat */
    '5.2': {
      intro: 'The lighthouse keeper needs to signal a boat. Her light must pass through the holes in three cards.',
      steps: [
        (g, ok) => { // Discover: watch the beam, then explain why it stopped
          let moved = false; const draw = () => { const hy = [130, moved ? 80 : 130, 130]; let end = 560;
            for (let i = 0; i < 3; i++) if (hy[i] !== 130) { end = [180, 300, 420][i]; break; }
            return `<rect width="600" height="260" fill="#14284B"/><path ${I} fill="#C9D1DC" d="M20 112h34v36H20z"/><path fill="#FFE555" d="M54 116l14-8v44l-14-8z"/>
              <path class="m-beam" d="M70 130H${end}" stroke="#FFE555" stroke-width="10" stroke-linecap="round" opacity=".9"/>
              ${[180, 300, 420].map((x, i) => `<g class="m-card"${i === 1 ? ' style="transition:transform .8s"' : ''} transform="translate(0 ${hy[i] - 130})"><rect ${I2} fill="#F6F0E2" x="${x - 7}" y="30" width="14" height="200"/><rect x="${x - 7}" y="123" width="14" height="14" fill="#14284B"/></g>`).join('')}
              <g transform="translate(560 130)"><path ${I} fill="#E5484D" d="M-24 6H24L16 20H-16z"/><path ${I} fill="none" d="M0 6V-30"/><path ${I} fill="${end === 560 ? '#FFE555' : '#FFFFFF'}" d="M2-28L22-2H2z"/></g>`; };
          const pic = svgEl('0 0 600 260', draw(), 'A torch shining through three cards with holes towards a boat');
          const btn = h('button', { type: 'button', class: 'btn small', onclick: () => { moved = !moved; pic.querySelector('svg').innerHTML = draw(); btn.textContent = moved ? '↺ Put the card back' : 'Move the middle card'; if (moved && !q.isConnected) wrap.append(q); } }, 'Move the middle card');
          const q = choose('Why can\'t the light reach the boat now?', [
            { t: 'Light travels in straight lines, so the card is in the way.', ok: true, fb: 'Yes! The beam goes straight and stops at the card.' },
            { t: 'The light bends round the card but gets too tired.', fb: 'Watch the beam again. Does it go round the card, or stop at it?' },
            { t: 'The torch switched itself off.', fb: 'Look at the torch – it is still shining. Where does the beam end?' }], ok);
          const wrap = h('div', {}, pic, h('div', { class: 'mrow' }, btn, h('span', { class: 'muted' }, 'Watch where the beam stops.'))); return wrap; },
        (g, ok) => { // Investigate: line the holes up yourself
          const hy = g.d.cards || [70, 190, 110]; let shone = false;   // each card is a whole number of 20-px steps from the beam (y = 130)
          const draw = () => { let end = 560, block = -1; if (shone) for (let i = 0; i < 3; i++) if (hy[i] !== 130) { end = [180, 300, 420][i]; block = i; break; }
            return `<rect width="600" height="260" fill="#14284B"/><path ${I} fill="#C9D1DC" d="M20 112h34v36H20z"/><path fill="#FFE555" d="M54 116l14-8v44l-14-8z"/>
              ${shone ? `<path d="M70 130H${end}" stroke="#FFE555" stroke-width="10" stroke-linecap="round" opacity=".9"/>` : ''}
              ${[180, 300, 420].map((x, i) => `<g transform="translate(0 ${hy[i] - 130})"><rect ${I2} fill="${block === i ? '#FDE3E3' : '#F6F0E2'}" x="${x - 7}" y="30" width="14" height="200"/><rect x="${x - 7}" y="123" width="14" height="14" fill="#14284B"/></g><text x="${x}" y="252" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">Card ${i + 1}</text>`).join('')}
              <g transform="translate(560 130)"><path ${I} fill="#E5484D" d="M-24 6H24L16 20H-16z"/><path ${I} fill="none" d="M0 6V-30"/><path ${I} fill="${shone && end === 560 ? '#FFE555' : '#FFFFFF'}" d="M2-28L22-2H2z"/></g>`; };
          const pic = svgEl('0 0 600 260', draw(), 'Three cards you can move up and down between a torch and a boat');
          const redraw = () => { pic.querySelector('svg').innerHTML = draw(); };
          const fb = h('p', { class: 'mfb', 'aria-live': 'polite' });
          const ctl = h('div', { class: 'mcards' }, ...[0, 1, 2].map(i => h('div', { class: 'mcardctl' }, h('b', {}, `Card ${i + 1}`),
            h('button', { type: 'button', class: 'btn small', 'aria-label': `Move card ${i + 1} up`, onclick: () => { hy[i] = Math.max(70, hy[i] - 20); shone = false; g.d.cards = hy; redraw(); } }, '▲'),
            h('button', { type: 'button', class: 'btn small', 'aria-label': `Move card ${i + 1} down`, onclick: () => { hy[i] = Math.min(190, hy[i] + 20); shone = false; g.d.cards = hy; redraw(); } }, '▼'))));
          const q = choose('What did you have to do to get the light through?', [
            { t: 'Put all the holes in one straight line with the torch.', ok: true, fb: 'Exactly – light only travels in straight lines.' },
            { t: 'Make the holes bigger.', fb: 'You did not change the size of the holes. What did you change about where they are?' },
            { t: 'Move the torch closer to the boat.', fb: 'The torch stayed still. Which things did you move, and where did they end up?' }], ok);
          const shine = h('button', { type: 'button', class: 'btn primary small', onclick: () => { shone = true; redraw(); const b = hy.findIndex(v => v !== 130);
            if (b < 0) { fb.className = 'mfb ok'; fb.textContent = 'The light reached the boat!'; if (!q.isConnected) wrap.append(q); }
            else { fb.className = 'mfb no'; fb.textContent = `Look at card ${b + 1}. Is its hole in line with the torch?`; } } }, '🔦 Shine the torch');
          const wrap = h('div', {}, pic, ctl, h('div', { class: 'mrow' }, shine), fb); return wrap; },
        (g, ok) => { // Apply: who can the lantern light reach?
          const kids = { A: [190, 150], B: [440, 160], C: [430, 40] }, picked = new Set(g.d.kids || []); let lines = false;
          const draw = () => `<rect width="600" height="240" fill="#1E2F55"/><circle cx="50" cy="150" r="18" fill="#FFE555" ${I}/><path ${I} fill="none" d="M50 132v-14"/>
            <rect ${I} fill="#A0714F" x="300" y="90" width="26" height="140"/><text x="313" y="84" text-anchor="middle" fill="#fff" font-size="14">wall</text>
            ${lines ? Object.values(kids).map(([x, y]) => `<path d="M50 150L${x} ${y}" stroke="#FFE555" stroke-width="2" stroke-dasharray="6 6"/>`).join('') : ''}
            ${Object.entries(kids).map(([k, [x, y]]) => `<g class="m-kid${picked.has(k) ? ' sel' : ''}" transform="translate(${x} ${y})"><circle r="22" fill="${picked.has(k) ? '#FFE555' : '#FFFFFF'}" ${I}/><text y="7" text-anchor="middle" font-size="20" font-weight="800">${k}</text></g>`).join('')}`;
          const pic = svgEl('0 0 600 240', draw(), 'A lantern, a wall and three children A, B and C');
          const redraw = () => { pic.querySelector('svg').innerHTML = draw(); };
          const fb = h('p', { class: 'mfb', 'aria-live': 'polite' });
          const kidBtns = h('div', { class: 'mrow' }, ...Object.keys(kids).map(k => h('button', { type: 'button', class: 'mopt' + (picked.has(k) ? ' sel' : ''), 'aria-pressed': String(picked.has(k)), onclick: ev => { picked.has(k) ? picked.delete(k) : picked.add(k); g.d.kids = [...picked]; ev.currentTarget.classList.toggle('sel'); ev.currentTarget.setAttribute('aria-pressed', String(picked.has(k))); redraw(); } }, `Child ${k}`)));
          const sentence = pairs('Finish the sentence: B stays in the dark because light travels in ___ lines and cannot ___ round the wall.', [{ title: 'Light travels in…', opts: ['curved lines', 'straight lines', 'zig-zag lines'] }, { title: 'It cannot…', opts: ['bend', 'shine', 'stop'] }],
            s => s[0] === 1 && s[1] === 0 ? true : s[0] !== 1 ? 'Think back to the cards: what shape is the path of light?' : 'The light is shining – what is it unable to do at the edge of the wall?', '', ok);
          const check = h('button', { type: 'button', class: 'btn primary small', onclick: () => { const want = ['A', 'C'];
            if (picked.has('B')) { fb.className = 'mfb no'; fb.textContent = 'Imagine a straight line from the lantern to B. Does it hit the wall? Tap “Show straight lines” to check.'; }
            else if (want.some(k => !picked.has(k))) { fb.className = 'mfb no'; fb.textContent = `Try a straight line from the lantern to ${want.find(k => !picked.has(k))}. Is anything in the way?`; }
            else { fb.className = 'mfb ok'; fb.textContent = 'Right: A and C are in a straight, clear line from the lantern.'; if (!sentence.isConnected) wrap.append(sentence); } } }, 'Check');
          const wrap = h('div', {}, h('p', { class: 'mprompt' }, 'Tap every child the lantern\'s light can reach.'), pic, kidBtns,
            h('div', { class: 'mrow' }, check, h('button', { type: 'button', class: 'btn small', onclick: () => { lines = !lines; redraw(); } }, 'Show straight lines')), fb); return wrap; },
      ],
      win: 'The beacon shines straight out to sea. Look at Beacon Rock on the map!',
    },
    /* 5.3 Light reflects off surfaces — Mirror Cove: send light into a dark cave */
    '5.3': {
      intro: 'A cave on Mirror Cove is too dark to explore. You can only use a torch and the things on the beach.',
      steps: [
        (g, ok) => { // Discover: shine test
          const S = [['foil', 9, '#D9DEE5'], ['white paper', 6, '#FFFFFF'], ['black wool', 1, '#333333']], seen = new Set(g.d.seen || []);
          const draw = () => `<rect width="600" height="230" fill="#1E2F55"/>${S.map(([n, v, c], i) => { const x = 110 + i * 190, on = seen.has(i);
            return `<g transform="translate(${x} 0)"><rect ${I} fill="${c}" x="-40" y="40" width="80" height="80" rx="6"/>${on ? `<circle class="is-glow" cx="0" cy="80" r="${v * 4}" fill="#FFE555" opacity="${.1 + v * .07}"/>` : ''}
              <rect x="-14" y="${210 - (on ? v * 8 : 0)}" width="28" height="${on ? v * 8 : 0}" fill="#FFE555" ${I2}/><path d="M-30 210h60" stroke="#fff" stroke-width="2"/><text y="140" text-anchor="middle" fill="#fff" font-size="15" font-weight="700">${n}</text></g>`; }).join('')}`;
          const pic = svgEl('0 0 600 230', draw(), 'Foil, white paper and black wool with brightness bars');
          const q = choose('Which surface reflected the most light?', [
            { t: 'Foil', ok: true, fb: 'Yes – shiny, smooth surfaces reflect the most light.' },
            { t: 'White paper', fb: 'Compare the bars. Is the paper\'s bar the tallest?' },
            { t: 'Black wool', fb: 'Look at the wool\'s bar – it is the shortest. Dull, rough things reflect little light.' }], ok);
          const btns = h('div', { class: 'mrow' }, ...S.map(([n], i) => h('button', { type: 'button', class: 'btn small', onclick: () => { seen.add(i); g.d.seen = [...seen]; pic.querySelector('svg').innerHTML = draw(); if (seen.size === 3 && !q.isConnected) wrap.append(q); } }, `🔦 Shine on ${n}`)));
          const wrap = h('div', {}, h('p', { class: 'mprompt' }, 'Shine the torch on each material and watch the brightness bar.'), pic, btns); if (seen.size === 3) wrap.append(q); return wrap; },
        (g, ok) => { // Investigate: turn the mirror until the light goes into the cave
          let a = g.d.angle == null ? 0 : g.d.angle; const M = [300, 190], T = [300, 40];
          const ray = () => { const r = a * Math.PI / 180, m = [Math.cos(r), -Math.sin(r)], dm = m[0]; const out = [2 * dm * m[0] - 1, 2 * dm * m[1]];
            const len = 400, end = [M[0] + out[0] * len, M[1] + out[1] * len]; const hit = Math.abs(out[0]) < 0.08 && out[1] < 0; return { end, hit }; };
          const draw = () => { const { end, hit } = ray(), r = a * Math.PI / 180, dx = Math.cos(r) * 46, dy = -Math.sin(r) * 46;
            return `<rect width="600" height="260" fill="#1E2F55"/><path ${I} fill="#6E6A63" d="M230 70C230 20 370 20 370 70z"/><path fill="#111" d="M262 70C262 44 338 44 338 70z"/>
              <circle cx="${T[0]}" cy="${T[1] + 18}" r="12" fill="${hit ? '#FFE555' : '#555'}" ${I2}/>${hit ? `<circle class="is-glow" cx="${T[0]}" cy="${T[1] + 18}" r="28" fill="#FFE555" opacity=".35"/>` : ''}
              <path ${I} fill="#C9D1DC" d="M10 172h40v36H10z"/><path fill="#FFE555" d="M50 176l14-8v44l-14-8z"/><path d="M66 190H${M[0]}" stroke="#FFE555" stroke-width="8" stroke-linecap="round" opacity=".9"/>
              <path d="M${M[0]} ${M[1]}L${end[0].toFixed(1)} ${end[1].toFixed(1)}" stroke="#FFE555" stroke-width="8" stroke-linecap="round" opacity=".9"/>
              <path d="M${M[0] - dx} ${M[1] - dy}L${M[0] + dx} ${M[1] + dy}" stroke="#C9E8FF" stroke-width="10" stroke-linecap="round"/><path d="M${M[0] - dx} ${M[1] - dy}L${M[0] + dx} ${M[1] + dy}" stroke="#222" stroke-width="2" fill="none"/>
              <text x="300" y="250" text-anchor="middle" fill="#fff" font-size="14">mirror</text><text x="300" y="98" text-anchor="middle" fill="#fff" font-size="14">cave</text>`; };
          const pic = svgEl('0 0 600 260', draw(), 'A torch, a mirror you can turn and a dark cave');
          const fb = h('p', { class: 'mfb', 'aria-live': 'polite' });
          const q = choose('What happened to the light when it reached the mirror?', [
            { t: 'It bounced off the mirror – it was reflected.', ok: true, fb: 'Yes! The mirror reflected the light into the cave.' },
            { t: 'It went through the mirror.', fb: 'Look behind the mirror. Is there any light there?' },
            { t: 'The mirror soaked it up.', fb: 'If the mirror soaked up the light, would the cave light up?' }], ok);
          const turn = d => { a = (a + d + 180) % 180; g.d.angle = a; pic.querySelector('svg').innerHTML = draw(); const { hit } = ray();
            if (hit) { fb.className = 'mfb ok'; fb.textContent = 'The cave is lit!'; if (!q.isConnected) wrap.append(q); } else { fb.className = 'mfb'; fb.textContent = 'Follow the light from the torch to the mirror. Which way does it go next?'; } };
          const wrap = h('div', {}, h('p', { class: 'mprompt' }, 'Turn the mirror until the torch light goes into the cave.'), pic,
            h('div', { class: 'mrow' }, h('button', { type: 'button', class: 'btn small', onclick: () => turn(15) }, '⟲ Turn left'), h('button', { type: 'button', class: 'btn small', onclick: () => turn(-15) }, '⟳ Turn right')), fb);
          if (ray().hit) wrap.append(q); return wrap; },
        (g, ok) => pairs('Dev rides home from Mirror Cove at night. Car lights shine on the road. Which jacket keeps Dev safest, and why?', [
          { title: 'Jacket', opts: ['a black woolly jacket', 'a jacket with shiny reflective strips', 'a dark green raincoat'] },
          { title: 'Because…', opts: ['shiny strips make their own light', 'shiny strips reflect the car\'s light back to the driver', 'dark colours keep you warm'] }],
          s => s[0] === 1 && s[1] === 1 ? true : s[0] !== 1 ? 'Remember your shine test: which surface looked brightest when the torch shone on it?' : s[1] === 0 ? 'Would the strips glow in a dark room with no car? They are not light sources – think about what they do with light.' : 'Being warm does not help the driver see Dev. What does the driver need?', '', ok),
      ],
      win: 'The cave lamp now glows on Mirror Cove. Go and look at the map!',
    },
    /* 5.6 Investigating shadows — Sundial Shore */
    '5.6': {
      intro: 'The sundial on Sundial Shore has stopped working. To fix it, find out how shadows are made and how they change during the day.',
      steps: [
        (g, ok) => { // Discover: make a shadow
          let toy = !!g.d.toy; const draw = () => `<rect width="600" height="230" fill="#F2E9D8"/><rect ${I} fill="#FFFFFF" x="500" y="20" width="30" height="190"/>
            <path ${I} fill="#C9D1DC" d="M20 100h40v36H20z"/><path fill="#FFE555" d="M60 104l14-8v44l-14-8z"/><path d="M76 118L500 40V200z" fill="#FFE555" opacity=".35"/>
            ${toy ? `<g transform="translate(280 130)"><ellipse ${I} fill="#FFFFFF" cx="0" cy="0" rx="22" ry="16"/><circle ${I} fill="#FFFFFF" cx="16" cy="-16" r="10"/><path ${I} fill="#FFFFFF" d="M12-24l-2-18 6 2 2 16M20-22l6-14 4 4-4 12"/></g>
              <path d="M300 116L500 76V172L300 146z" fill="#F2E9D8"/><g transform="translate(515 120) scale(1.4)"><ellipse fill="#3C3C3C" cx="0" cy="0" rx="10" ry="12" opacity=".75"/></g>` : ''}`;
          const pic = svgEl('0 0 600 230', draw(), 'A torch shining on a wall, with a toy rabbit you can put in the light');
          const q = choose('How is the shadow made?', [
            { t: 'The rabbit blocks the light, so a dark patch forms behind it.', ok: true, fb: 'Yes! A shadow is where light cannot reach.' },
            { t: 'The rabbit gives out dark light.', fb: 'Look between the rabbit and the wall. Is light getting there?' },
            { t: 'The wall makes a shadow by itself.', fb: 'Take the rabbit away. Is the shadow still there?' }], ok);
          const btn = h('button', { type: 'button', class: 'btn small', onclick: () => { toy = !toy; g.d.toy = toy; pic.querySelector('svg').innerHTML = draw(); btn.textContent = toy ? 'Take the rabbit away' : 'Put the rabbit in the light'; if (toy && !q.isConnected) wrap.append(q); } }, toy ? 'Take the rabbit away' : 'Put the rabbit in the light');
          const wrap = h('div', {}, pic, h('div', { class: 'mrow' }, btn)); if (toy) wrap.append(q); return wrap; },
        (g, ok) => { // Investigate: measure a stick's shadow at 9, 12 and 3 o'clock
          let t = g.d.t || 9; const rec = g.d.rec || {};
          const elev = tt => 15 + 55 * Math.sin(Math.PI * (tt - 6) / 12), len = tt => Math.round(20 / Math.tan(elev(tt) * Math.PI / 180));
          const label = tt => tt === 12 ? '12 o\'clock' : tt < 12 ? `${tt} o'clock` : `${tt - 12} o'clock`;
          const draw = () => { const e = elev(t) * Math.PI / 180, sx = 300 + (t < 12 ? 1 : -1) * Math.cos(e) * 200 * (t === 12 ? 0 : 1), sy = 200 - Math.sin(e) * 170, L = len(t) * 6, dir = t < 12 ? -1 : 1;
            return `<rect width="600" height="240" fill="#BFE8FF"/><rect y="200" width="600" height="40" fill="#E6DCC6"/><circle class="is-glow" cx="${t === 12 ? 300 : sx}" cy="${sy}" r="20" fill="#FFE555" ${I}/>
              <path d="M300 200H${300 + dir * L}" stroke="#3C3C3C" stroke-width="10" opacity=".55"/><path ${I} fill="none" stroke-width="5" d="M300 200V80"/>
              ${[0, 5, 10, 15, 20].map(cm => `<path d="M${300 + dir * cm * 6} 212v8" stroke="#222" stroke-width="2"/><text x="${300 + dir * cm * 6}" y="234" text-anchor="middle" font-size="12">${cm}</text>`).join('')}
              <text x="20" y="28" font-size="17" font-weight="800">${label(t)}</text>`; };
          const pic = svgEl('0 0 600 240', draw(), 'A stick and its shadow; the Sun moves across the sky');
          const table = h('table', { class: 'mtable' }); const drawT = () => { table.innerHTML = '<tr><th>Time</th><th>Shadow length</th></tr>' + [9, 12, 15].map(tt => `<tr><td>${label(tt)}</td><td>${rec[tt] != null ? rec[tt] + ' cm' : '—'}</td></tr>`).join(''); }; drawT();
          const fb = h('p', { class: 'mfb', 'aria-live': 'polite' });
          const slider = h('input', { type: 'range', min: '8', max: '16', step: '1', value: String(t), 'aria-label': 'Time of day', class: 'mrange', oninput: ev => { t = +ev.target.value; g.d.t = t; pic.querySelector('svg').innerHTML = draw(); } });
          const q = choose('When was the shadow shortest, and why?', [
            { t: '12 o\'clock – the Sun was highest in the sky.', ok: true, fb: 'Yes! A high Sun makes a short shadow.' },
            { t: '9 o\'clock – the Sun was low in the sky.', fb: 'Check your table. Which length is the smallest number?' },
            { t: '3 o\'clock – the Sun was hottest.', fb: 'Look at your table, then at how high the Sun is at that time.' }], ok);
          const recBtn = h('button', { type: 'button', class: 'btn primary small', onclick: () => { if (![9, 12, 15].includes(t)) { fb.className = 'mfb no'; fb.textContent = 'Move the slider to 9, 12 or 3 o\'clock, then record.'; return; }
            rec[t] = len(t); g.d.rec = rec; drawT(); const left = [9, 12, 15].filter(tt => rec[tt] == null);
            fb.className = 'mfb'; fb.textContent = left.length ? `Recorded ${rec[t]} cm. Now measure at ${left.map(label).join(' and ')}.` : 'Table complete!'; if (!left.length && !q.isConnected) wrap.append(q); } }, '📏 Measure and record');
          const wrap = h('div', {}, h('p', { class: 'mprompt' }, 'Move the Sun with the slider. Measure the shadow at 9, 12 and 3 o\'clock.'), pic, h('div', { class: 'mrow' }, h('span', {}, 'Time:'), slider, recBtn), table, fb);
          if ([9, 12, 15].every(tt => rec[tt] != null)) wrap.append(q); return wrap; },
        (g, ok) => { // Apply: put three photos of the flagpole in order
          const P = { a: -1.6, b: 0.4, c: 1.3 }, slots = g.d.slots || {}; let pick = null;   // a: long, pointing west (morning); b: short (midday); c: long, pointing east (afternoon)
          const photo = k => `<svg viewBox="0 0 160 100" role="img" aria-label="Photo ${k.toUpperCase()}"><rect width="160" height="100" fill="#BFE8FF"/><rect y="80" width="160" height="20" fill="#E6DCC6"/><path d="M80 80H${80 + P[k] * 40}" stroke="#3C3C3C" stroke-width="7" opacity=".6"/><path d="M80 80V22" stroke="#222" stroke-width="4"/><path d="M80 22l20 6-20 6z" fill="#E5484D"/><text x="8" y="18" font-size="13" font-weight="800">${k.toUpperCase()}</text><text x="152" y="18" font-size="10" text-anchor="end">east →</text></svg>`;
          const fb = h('p', { class: 'mfb', 'aria-live': 'polite' }), board = h('div', { class: 'mslots' }), tray = h('div', { class: 'mtray' });
          const sentence = pairs('Finish the sentence: the midday shadow is the shortest because the Sun is ___ in the sky.', [{ title: 'The Sun is…', opts: ['low', 'high', 'behind a cloud'] }],
            s => s[0] === 1 ? true : 'Look at photo for midday and think back to your shadow table: where was the Sun when the shadow was short?', '', ok);
          const drawAll = () => { tray.innerHTML = ''; board.innerHTML = '';
            Object.keys(P).filter(k => !Object.values(slots).includes(k)).forEach(k => tray.append(h('button', { type: 'button', class: 'mphoto' + (pick === k ? ' sel' : ''), 'aria-pressed': String(pick === k), onclick: () => { pick = k; drawAll(); }, html: photo(k) })));
            [['m', 'Morning'], ['d', 'Midday'], ['e', 'Afternoon']].forEach(([s, t]) => board.append(h('button', { type: 'button', class: 'mslot', onclick: () => { if (pick) { slots[s] = pick; pick = null; } else if (slots[s]) delete slots[s]; g.d.slots = slots; drawAll(); } },
              h('b', {}, t), slots[s] ? h('span', { html: photo(slots[s]) }) : h('span', { class: 'muted' }, pick ? 'Tap to place here' : 'Choose a photo first')))); };
          drawAll();
          const check = h('button', { type: 'button', class: 'btn primary small', onclick: () => { if (Object.keys(slots).length < 3) { fb.className = 'mfb no'; fb.textContent = 'Place all three photos first.'; return; }
            if (slots.d !== 'b') { fb.className = 'mfb no'; fb.textContent = 'At midday the Sun is highest. Which photo has the shortest shadow?'; return; }
            if (slots.m !== 'a') { fb.className = 'mfb no'; fb.textContent = 'In the morning the Sun is in the east. A shadow points away from the Sun – which way would it point?'; return; }
            fb.className = 'mfb ok'; fb.textContent = 'The photos are in the right order.'; if (!sentence.isConnected) wrap.append(sentence); } }, 'Check the order');
          const wrap = h('div', {}, h('p', { class: 'mprompt' }, 'These photos of the flagpole were taken at different times. Tap a photo, then tap the time it belongs to.'), tray, board, h('div', { class: 'mrow' }, check), fb); return wrap; },
      ],
      win: 'The sundial works again and the flag flies on Sundial Shore. Check the map!',
    },
  };
  // after the third star: the learner says in one sentence what the island taught them; it goes into the Explorer's notebook
  function notebookStep(sid, g, save) {
    if (g.note) return h('p', { class: 'mrule' }, h('b', {}, '📓 In your notebook: '), RULE[sid]);
    const opts = [RULE[sid], ...(NOT_RULE[sid] || [])].map((t, i) => ({ t, i })).sort((a, b) => ((a.t.length * 7 + a.i) % 5) - ((b.t.length * 7 + b.i) % 5));
    const box = h('div', { class: 'mq' }); box.append(choose('📓 What did you discover on this island? Choose the rule to write in your Explorer\'s notebook.', opts.map(o => ({ t: o.t, ok: o.i === 0,
      fb: o.i === 0 ? 'Written in your notebook!' : 'Think about what happened in your investigation. Does that match this sentence?' })), () => { g.note = 1; save(); }));
    return box;
  }
  // runs a mission in host; g = saved game state {s:[0,0,0], step, d:{}}; save() persists it
  function mission(sid, host, g, save, onExit) {
    const M = MISSIONS[sid]; if (!M) return false;
    g.s = g.s || [0, 0, 0]; g.d = g.d || {}; if (g.step == null) g.step = g.s.indexOf(0) < 0 ? 0 : g.s.indexOf(0);
    const draw = () => { host.innerHTML = '';
      const track = h('ol', { class: 'mtrack' }, ...STAR_NAMES.map((n, i) => h('li', { class: (g.s[i] ? 'got' : '') + (g.step === i ? ' cur' : '') },
        h('button', { type: 'button', disabled: i > 0 && !g.s[i - 1] && !g.s[i], 'aria-current': g.step === i ? 'step' : null, onclick: () => { g.step = i; save(); draw(); } }, h('span', { class: 'mstar', 'aria-hidden': 'true' }, g.s[i] ? '★' : '☆'), ` ${n}`))));
      const body = h('div', { class: 'mbody' });
      const ok = () => { if (!g.s[g.step]) { g.s[g.step] = 1; save(); } const n = g.s.filter(Boolean).length;
        const next = g.s.indexOf(0); body.append(h('div', { class: 'mwin' }, h('b', {}, `★ ${STAR_NAMES[g.step]} star earned! You have ${n} of 3.`),
          n === 3 ? h('p', {}, M.win) : null, n === 3 ? notebookStep(sid, g, save) : null,
          h('div', { class: 'mrow' }, next >= 0 ? h('button', { type: 'button', class: 'btn gold', onclick: () => { g.step = next; save(); draw(); } }, `Go for the ${STAR_NAMES[next]} star`) : null,
            h('button', { type: 'button', class: next >= 0 ? 'btn' : 'btn gold', onclick: onExit }, 'Back to the map')))); };
      body.append(M.steps[g.step](g, ok));
      host.append(track, h('p', { class: 'mintro' }, M.intro), body); };
    draw(); return true;
  }
  return { prof: w => profOf(w)[1], world, map, way, trail, sea, scene, mission, reporter, voice, journeyBadge, subjName, review, finaleText, winText, placeName, treasure: (claimed, k) => treasureArt(claimed, themeOf(world(k))), theme: themeOf, info, talk: talkOf, story, storyScene, turtle: (s, w) => guide(themeOf(w), s), music: Music, STAR_NAMES, thumb: (w, L, px) => { const a = info(w, L).art; return `<svg viewBox="-110 -110 220 160" width="${px || 120}" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${base(themeOf(w), a[0])}${a[1]}</svg>`; } };
})();
