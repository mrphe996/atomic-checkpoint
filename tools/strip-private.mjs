#!/usr/bin/env node
// On Vercel only: drop the lesson books, reading packs and experiment media from the site before it is uploaded. They are served from the
// private bucket `lesson-docs` through the media gate (supabase/functions/media), so the public site must not carry its own copies.
// The list is tools/private-files.txt (web/media/... lines); the index files (books/index.json, read/index.json, xp/print.json) stay.
import fs from 'node:fs';
if (!process.env.VERCEL) { console.log('strip-private: not on Vercel, files kept'); process.exit(0); }
const files = fs.readFileSync(new URL('./private-files.txt', import.meta.url), 'utf8').split('\n').filter(f => /^web\/media\/(books|read|xp)\/.+\.(pdf|webp|jpg|mp4)$/.test(f));
let n = 0; for (const f of files) { try { fs.rmSync(new URL('../' + f, import.meta.url)); n++; } catch (e) { } }
console.log(`strip-private: ${n} of ${files.length} files removed from the site`);
