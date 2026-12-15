#!/usr/bin/env node
// Builds the public pages search engines can read: /science/, /maths/, /english/ and one page per course
// (/maths/stage-6/ …), all plain HTML with their content in the file, plus robots.txt and sitemap.xml.
// The app itself stays at /#… (hash routes are one URL to Google). Data: web/content/stageN.json and stats.json.
// Runs in `npm run build`; SITE_URL sets the absolute address (default https://camday.academy).
import fs from 'node:fs';
const W = new URL('../web/', import.meta.url).pathname;
const SITE = (process.env.SITE_URL || 'https://camday.academy').replace(/\/$/, '');
const stats = JSON.parse(fs.readFileSync(W + 'content/stats.json', 'utf8')).courses;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const nf = n => Number(n).toLocaleString('vi-VN');

const SUBJ = {
  science: { name: 'Science', vi: 'Khoa học', base: 0, en: 'Cambridge Science',
    blurb: 'Học sinh quan sát, làm thí nghiệm ảo và giải thích hiện tượng bằng tiếng Anh, theo đúng các mạch của chương trình Cambridge: sinh học, hoá học, vật lý, Trái Đất và vũ trụ, cùng kỹ năng khoa học.' },
  maths: { name: 'Maths', vi: 'Toán', base: 10, en: 'Cambridge Mathematics',
    blurb: 'Học sinh luyện số học, hình học, đo lường và thống kê bằng tiếng Anh, có câu hỏi yêu cầu trình bày các bước làm như bài thi Cambridge.' },
  english: { name: 'English', vi: 'Tiếng Anh', base: 20, en: 'Cambridge English as a Second Language',
    blurb: 'Học sinh nghe, nói, đọc và viết tiếng Anh theo từng chủ đề, có phòng luyện nói với gia sư và bài nghe theo giáo trình.' },
};
const level = n => (n <= 6 ? 'Primary' : 'Lower Secondary');
const courseOf = (slug, n) => SUBJ[slug].base + n;

function page({ path, title, desc, h1, body, crumbs, ld }) {
  const url = SITE + path;
  const bc = { '@context': 'https://schema.org', '@type': 'BreadcrumbList', itemListElement: crumbs.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c[0], item: SITE + c[1] })) };
  return `<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title>
<meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Camday">
<meta property="og:title" content="${esc(title)}">
<meta property="og:description" content="${esc(desc)}">
<meta property="og:url" content="${url}">
<meta property="og:image" content="${SITE}/camday_icon.png">
<meta name="twitter:card" content="summary">
<link rel="icon" type="image/svg+xml" href="/camday_icon.svg">
<script type="application/ld+json">${JSON.stringify(bc)}</script>
${ld ? `<script type="application/ld+json">${JSON.stringify(ld)}</script>\n` : ''}<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&display=swap">
<style>
/* Camday design system: Lexend, ink #222, yellow #FFE555, mint, cream */
body{margin:0;font:17px/1.6 Lexend,system-ui,-apple-system,Segoe UI,Arial,sans-serif;color:#222;background:#fff}
header,main,footer{max-width:1000px;margin:0 auto;padding:16px 20px}
header{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap;border-bottom:1px solid #E4E4E4;max-width:none;padding:14px max(20px,calc((100% - 1000px)/2))}
header img{height:34px;width:auto;display:block}
nav{display:flex;flex-wrap:wrap;gap:6px}
nav a{color:#222;text-decoration:none;font-weight:500;font-size:15px;padding:8px 12px;border-radius:999px}nav a:hover{background:#FFF7CC}
nav a.go{background:#222;color:#fff}nav a.go:hover{background:#000}
.crumbs{font-size:14px;color:#6b6b6b;margin:18px 0 0}.crumbs a{color:#6b6b6b}
h1{font-size:clamp(28px,5vw,44px);line-height:1.15;margin:10px 0 14px;font-weight:700;letter-spacing:-.01em}
h2{font-size:22px;margin:34px 0 12px;font-weight:600}
main>p{max-width:720px}
.facts{display:flex;flex-wrap:wrap;gap:10px;padding:0;list-style:none}.facts li{background:#E8F9E8;border:1px solid #BEF2BD;border-radius:999px;padding:6px 14px;font-weight:500;font-size:15px}
.cta{display:inline-block;background:#FFE555;color:#222;border:2px solid #222;padding:12px 22px;border-radius:12px;text-decoration:none;font-weight:600;margin:10px 12px 8px 0;box-shadow:0 3px 0 #222}
.cta:hover{transform:translateY(1px);box-shadow:0 2px 0 #222}
.cta.alt{background:#fff}
.units{padding-left:22px}.units li{margin:10px 0}.units small{color:#6b6b6b}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px;padding:0;list-style:none}
.grid a{display:block;border:1.5px solid #E4E4E4;border-radius:16px;padding:16px;text-decoration:none;color:#222;background:#fff;transition:border-color .15s,background .15s}
.grid a:hover{border-color:#222;background:#FFF7CC}.grid b{font-size:19px}.grid small{color:#6b6b6b}
a:focus-visible{outline:3px solid #287C34;outline-offset:2px}
footer{font-size:14px;color:#6b6b6b;border-top:1px solid #E4E4E4;margin-top:48px}footer a{color:#222;margin-right:14px}
@media (max-width:560px){nav a{padding:6px 9px;font-size:14px}.grid{grid-template-columns:1fr 1fr}.grid a{padding:12px}}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
</style>
</head>
<body>
<header><a href="/"><img src="/camday_logo.svg" alt="Camday" width="145" height="34"></a>
<nav><a href="/science/">Science</a><a href="/maths/">Maths</a><a href="/english/">English</a><a href="/#pricing">Học phí</a><a class="go" href="/#signin">Đăng nhập</a></nav></header>
<main>
<p class="crumbs">${crumbs.map((c, i) => (i < crumbs.length - 1 ? `<a href="${c[1]}">${esc(c[0])}</a> › ` : esc(c[0]))).join('')}</p>
<h1>${esc(h1)}</h1>
${body}
</main>
<footer><p><a href="/"><b>Camday</b></a> – học Cambridge Science, Maths và English Stage 1–9 trực tuyến.</p><p><a href="/">Trang chủ Camday</a><a href="/#help">Trợ giúp</a><a href="/#terms">Điều khoản</a><a href="/#privacy">Quyền riêng tư</a></p><p>Công ty TNHH Công nghệ và Đào tạo Giáo dục Atomic · MST 0110603466</p></footer>
</body>
</html>
`;
}

const pages = [], write = (path, html) => { const f = W + path.replace(/^\//, '') + 'index.html'; fs.mkdirSync(f.replace(/index\.html$/, ''), { recursive: true }); fs.writeFileSync(f, html); pages.push(path); };

for (const [slug, S] of Object.entries(SUBJ)) {
  const live = [];
  for (let n = 1; n <= 9; n++) {
    const g = courseOf(slug, n), st = stats[String(g)], fn = W + `content/stage${g}.json`;
    if (!st || !fs.existsSync(fn)) continue;
    const idx = JSON.parse(fs.readFileSync(fn, 'utf8')), units = idx.units.filter(u => u.ready);
    if (!units.length) continue;
    live.push({ n, g, st });
    const strands = [...new Set(units.map(u => u.strand).filter(Boolean))];
    const path = `/${slug}/stage-${n}/`, name = `Cambridge ${level(n)} ${S.name} Stage ${n}`;
    const title = `Luyện ${name} online – Camday`;
    const desc = `${S.vi} Cambridge Stage ${n} bằng tiếng Anh: ${units.length} unit (${units.slice(0, 3).map(u => u.t).join(', ')}…), ${nf(st.lessons)} bài học, ${nf(st.questions)} câu luyện tập và ${st.tests} Unit Test. Học thử miễn phí.`;
    const body = `<p>${esc(S.blurb)} Khoá Stage ${n} gồm các unit dưới đây${strands.length ? `, ${slug === 'english' ? 'với các chủ đề' : 'thuộc các mạch'}: ${esc(strands.join(', '))}` : ''}.</p>
<ul class="facts"><li>${units.length} unit</li><li>${nf(st.lessons)} bài học</li><li>${nf(st.questions)} câu luyện tập</li><li>${st.tests} Unit Test</li>${st.cp ? `<li>${st.cp} đề Checkpoint</li>` : ''}</ul>
<p><a class="cta" href="/#stage-${g}">Học thử miễn phí</a><a class="cta alt" href="/#pricing">Xem học phí</a></p>
<h2>Nội dung Stage ${n}</h2>
<ol class="units">${units.map(u => `<li><b>${esc(u.t)}</b>${u.strand ? ` <small>(${esc(u.strand)})</small>` : ''}${u.sections && u.sections.length ? `<br><small>${u.sections.map(s => esc(`${s.id} ${s.t}`)).join(' · ')}</small>` : ''}</li>`).join('')}</ol>
<h2>Học trên Camday như thế nào</h2>
<p>Mỗi bài có video hỏi đáp, sau đó là bài luyện ba mức: Core, Practice và Challenge. Học xong một unit, học sinh làm Unit Test có giờ; phụ huynh xem điểm, thời gian học và chủ đề còn yếu ngay trong tài khoản.</p>
<p>Các Stage khác của ${S.name}: ${Array.from({ length: 9 }, (_, i) => i + 1).filter(k => k !== n).map(k => `<a href="/${slug}/stage-${k}/">Stage ${k}</a>`).join(' · ')}</p>`;
    const ld = { '@context': 'https://schema.org', '@type': 'Course', name, description: desc, inLanguage: 'en', educationalLevel: `Cambridge ${level(n)} Stage ${n}`,
      provider: { '@type': 'Organization', name: 'Camday', url: SITE } };
    write(path, page({ path, title, desc, h1: `${name}: học và luyện tập online`, body, ld,
      crumbs: [['Camday', '/'], [S.name, `/${slug}/`], [`Stage ${n}`, path]] }));
  }
  const path = `/${slug}/`;
  write(path, page({ path, title: `${S.en} Stage 1–9 online – Camday`,
    desc: `${S.vi} Cambridge Stage 1–9 bằng tiếng Anh cho học sinh Primary và Lower Secondary: bài học video, bài luyện cho từng chủ đề và Unit Test. Chọn Stage để xem nội dung.`,
    h1: `${S.en}: Stage 1 đến 9`,
    body: `<p>${esc(S.blurb)}</p>
<p><a class="cta" href="/#courses-${slug === 'english' ? 'esl' : slug}">Học thử miễn phí trên Camday</a></p>
<h2>Chọn Stage</h2>
<ul class="grid">${live.map(c => `<li><a href="/${slug}/stage-${c.n}/"><b>Stage ${c.n}</b><br><small>${level(c.n)} · ${nf(c.st.lessons)} bài học</small></a></li>`).join('')}</ul>
<p><a class="cta alt" href="/">Trang chủ Camday</a></p>`,
    crumbs: [['Camday', '/'], [S.name, path]] }));
}

const today = new Date().toISOString().slice(0, 10);
fs.writeFileSync(W + 'sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${['/'].concat(pages).map(p => `  <url><loc>${SITE}${p}</loc><lastmod>${today}</lastmod></url>`).join('\n')}\n</urlset>\n`);
fs.writeFileSync(W + 'robots.txt', `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`);
console.log(`seo: ${pages.length} pages, sitemap.xml, robots.txt (${SITE})`);
