#!/usr/bin/env node
// robots.txt and sitemap.xml. Search engines get one address: the home page (the app). The old plain course pages
// (/science/, /maths/, /english/ and /…/stage-N/) are gone and vercel.json sends them to the app with a 301,
// so Google replaces them with the home page. Runs in `npm run build`; SITE_URL sets the address (default https://camday.academy).
import fs from 'node:fs';
const W = new URL('../web/', import.meta.url).pathname;
const SITE = (process.env.SITE_URL || 'https://camday.academy').replace(/\/$/, '');
const today = new Date().toISOString().slice(0, 10);
fs.writeFileSync(W + 'sitemap.xml', `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>${SITE}/</loc><lastmod>${today}</lastmod></url>\n</urlset>\n`);
fs.writeFileSync(W + 'robots.txt', `User-agent: *\nAllow: /\n\nSitemap: ${SITE}/sitemap.xml\n`);
// the old course addresses Google already knows: each answers with a page that sends the visitor straight to the app,
// is marked noindex and names the home page as canonical, so Google drops it and keeps the home page
// (vercel.json also has 301 redirects for them; this covers hosts where those do not apply)
const stub = to => `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex,follow"><link rel="canonical" href="${SITE}/"><meta http-equiv="refresh" content="0; url=${to}"><title>Camday</title></head><body><p><a href="${to}">Camday</a></p></body></html>\n`;
for (const [slug, hash] of [['science', 'science'], ['maths', 'maths'], ['english', 'esl']])
  for (const sub of ['', ...Array.from({ length: 9 }, (_, i) => `stage-${i + 1}/`)]) {
    const dir = W + `${slug}/${sub}`; fs.mkdirSync(dir, { recursive: true }); fs.writeFileSync(dir + 'index.html', stub(`/#courses-${hash}`)); }
console.log(`seo: sitemap.xml (home page only), robots.txt (${SITE})`);
