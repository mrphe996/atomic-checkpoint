#!/usr/bin/env node
// Addresses Google can list under "Camday" (sitelinks): /science/, /maths/, /english/, /pricing/, /schools/, /refund/, /contact/, /signin/,
// plus /progress-check/ and one page per Progress Check paper, and /checkpoint/.
// Each is a copy of the home page (the real app, not a separate site) with its own title, description, canonical and
// crawlable heading; web/route.js turns it into the app at that section. Plus sitemap.xml and robots.txt.
// The old stage pages (/maths/stage-7/ …) are sent to their subject by vercel.json (301).
// Runs in `npm run build` after build-bundle, so the copies load the bundled app. SITE_URL sets the address.
import fs from 'node:fs';
const W = new URL('../web/', import.meta.url).pathname;
const SITE = (process.env.SITE_URL || 'https://camday.academy').replace(/\/$/, '');
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
// [address, route, title, description, more words for the page itself]. Search results show about 160 letters of a description
const PAGES = [
  ['science', 'courses-science', 'Cambridge Science online, Stages 1 to 9 – Camday', 'Science for Cambridge Stages 1 to 9: films that ask questions, experiments, practice, Unit Tests, Progress Check and Checkpoint papers. Units 1 and 3 are free.'],
  ['maths', 'courses-maths', 'Cambridge Mathematics online, Stages 1 to 9 – Camday', 'Mathematics for Cambridge Stages 1 to 9: lesson films, practice with worked steps, Unit Tests, Progress Check and Checkpoint papers. Units 1 and 3 are free.'],
  ['english', 'courses-esl', 'Cambridge English (ESL) online, Stages 1 to 9 – Camday', 'English for Cambridge Stages 1 to 9: listening, speaking, reading, writing and grammar, Progress Check and Checkpoint papers. Units 1 and 3 are free.'],
  ['pricing', 'pricing', 'Prices and plans – Camday', 'Camday plans: one, two or three subjects of a stage, for 6 months or 1 year. One payment, nothing renews by itself. Units 1 and 3 are free with an account.'],
  ['schools', 'schools', 'Camday for schools and centres', 'Camday for schools, centres and teachers with 50 students or more: classes, homework, class tests and progress for every student.'],
  ['refund', 'refund', 'Refund and after-sales policy – Camday', 'When Camday refunds a payment, how plans are activated, and the support every learner gets after buying a plan.'],
  ['contact', 'contact', 'Contact Camday', 'Contact Camday, made by Atomic Education: hotline 0333 373 106, support@camday.academy, billing@camday.academy.',
    'Atomic Education Training and Technology Company Limited. Complaints: legal@camday.academy. Personal data: privacy@camday.academy.'],
  ['signin', 'signin', 'Log in – Camday', 'Log in to Camday to continue your lessons, practice and Unit Tests.'],
];
// Progress Check: a hub page and one page per paper (web/content/pc-papers.json, written by tools/import-paper.mjs), so a search
// such as "stage 7 science end of year paper 1" can find the paper. Each opens the paper list of its course (route pc-<course>: Science 1–9, Maths 11–19, English 21–29).
const PCP = fs.existsSync(W + 'content/pc-papers.json') ? JSON.parse(fs.readFileSync(W + 'content/pc-papers.json', 'utf8')) : [];
const LEVEL = s => (s <= 6 ? 'Primary' : 'Lower Secondary');
PAGES.push(['progress-check', 'pc', 'End-of-year Progress Check practice papers, Cambridge Stages 1 to 9 – Camday',
  'Science, Mathematics and English papers for the end of the year, Cambridge Stages 1 to 9, normal and harder. The first two sets or papers are free with an account.',
  'The papers have the length and the marks of the end-of-year test. They are timed, and marked when you hand in; then you see the mark scheme and your best score. Science and Mathematics Stages 1 and 2 are papers to print, with an answer key.']);
PAGES.push(['checkpoint', 'checkpoint', 'Checkpoint practice papers, Cambridge Stage 6 and Stage 9 – Camday',
  'Practice papers in the format of the Checkpoint tests of Stage 6 and Stage 9: Mathematics, Science and English. Sets A and B are free with an account.',
  'The papers are timed like the test and marked when you hand in, with the answers step by step.']);
for (const p of PCP) {
  const hard = p.level === 'hard' ? 'Hard' : 'Normal', eng = /^English/.test(p.subject), no = eng ? p.set.charCodeAt(0) - 64 : p.number;   // English: every paper has all skills, so a set is one paper (Set A is Paper 1, Set J Paper 10)
  PAGES.push([`progress-check/stage-${p.stage}-${eng ? 'english' : `${String(p.subject).toLowerCase()}-set-${String(p.set).toLowerCase()}`}-paper-${no}`, `pc-${p.stage + (eng ? 20 : /^Math/.test(p.subject) ? 10 : 0)}`,
    `Stage ${p.stage} ${p.subject} end-of-year Progress Check – Paper ${no}${eng ? '' : `, Set ${p.set}`} (${hard}) – Camday`,
    `End-of-year practice paper, Stage ${p.stage} ${p.subject}: Paper ${no}${eng ? '' : `, Set ${p.set}`}, ${hard.toLowerCase()} level. ${p.questions} questions, ${p.max} marks, ${p.minutes} minutes, marked online.`,
    `Cambridge ${LEVEL(p.stage)}${eng ? ': listening, reading, Use of English and writing' : ''}. Written answers are marked with the mark scheme. When five learners have sat the paper, you also see the average and the leaderboard.`]);
}
const home = fs.readFileSync(W + 'index.html', 'utf8');
const put = (h, re, to) => { if (!re.test(h)) throw new Error('build-seo: index.html no longer has ' + re); return h.replace(re, to); };
for (const [slug, route, title, desc, more] of PAGES) {
  const url = `${SITE}/${slug}/`;
  let h = put(home, /<meta charset="utf-8">/, `<meta charset="utf-8">\n<meta name="camday-route" content="${route}">\n<script src="/route.js"></script>`);
  h = put(h, /<title>[^<]*<\/title>/, `<title>${esc(title)}</title>`);
  h = put(h, /<link rel="canonical" href="[^"]*">/, `<link rel="canonical" href="${url}">`);
  h = put(h, /<meta property="og:title" content="[^"]*">/, `<meta property="og:title" content="${esc(title)}">`);
  h = put(h, /<meta property="og:description" content="[^"]*">/, `<meta property="og:description" content="${esc(desc)}">`);
  h = put(h, /<meta property="og:url" content="[^"]*">/, `<meta property="og:url" content="${url}">`);
  h = put(h, /<meta name="description" content="[^"]*">/, `<meta name="description" content="${esc(desc)}">`);
  h = put(h, /<h1>[^<]*<\/h1>\n<p>[^<]*<\/p>/, `<h1>${esc(title)}</h1>\n<p>${esc([desc, more].filter(Boolean).join(' '))}</p>`);
  h = h.replace(/(src|href)="(?!https?:|\/|#|data:|mailto:)/g, '$1="/');   // the page sits at /slug/: its files must load from the site root
  if (!slug.includes('/')) fs.rmSync(W + slug, { recursive: true, force: true }); fs.mkdirSync(W + slug, { recursive: true }); fs.writeFileSync(W + slug + '/index.html', h);
}
const today = new Date().toISOString().slice(0, 10);
fs.writeFileSync(W + 'sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${['', ...PAGES.map(p => p[0] + '/')].map(p => `  <url><loc>${SITE}/${p}</loc><lastmod>${today}</lastmod></url>`).join('\n')}\n</urlset>\n`);
fs.writeFileSync(W + 'robots.txt', `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`);
console.log(`seo: ${PAGES.length} section pages, sitemap.xml, robots.txt (${SITE})`);
