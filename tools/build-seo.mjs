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
console.log(`seo: sitemap.xml (home page only), robots.txt (${SITE})`);
