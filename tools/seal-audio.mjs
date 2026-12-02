// Seal licensed audio (web/media/esl/cup/**/*.mp3, git-ignored) for the edge function: AES-256-GCM with the same key as the answer keys.
// Output: supabase/sealed/audio/<path>.enc = iv (12 bytes) + ciphertext. Only the ciphertext is committed; the api route `audio`
// decrypts it for signed-in learners (edge/index.ts). Usage: node tools/seal-audio.mjs
import fs from 'node:fs'; import path from 'node:path'; import { webcrypto as C } from 'node:crypto';
const SRC = 'web/media/esl/cup', OUT = 'supabase/sealed/audio', kf = 'content/private/edge-key.txt';
const key = await C.subtle.importKey('raw', Buffer.from(fs.readFileSync(kf, 'utf8').trim(), 'base64'), 'AES-GCM', false, ['encrypt']);
const walk = d => fs.readdirSync(d, { withFileTypes: true }).flatMap(e => e.isDirectory() ? walk(path.join(d, e.name)) : /\.mp3$/.test(e.name) ? [path.join(d, e.name)] : []);
let n = 0;
for (const f of walk(SRC)) {
  const rel = path.relative(SRC, f).replace(/\.mp3$/, ''), out = path.join(OUT, rel + '.enc'), iv = C.getRandomValues(new Uint8Array(12));
  if (fs.existsSync(out) && fs.statSync(out).mtimeMs >= fs.statSync(f).mtimeMs) continue;   // already sealed: keep the committed ciphertext
  const ct = new Uint8Array(await C.subtle.encrypt({ name: 'AES-GCM', iv }, key, fs.readFileSync(f)));
  fs.mkdirSync(path.dirname(path.join(OUT, rel)), { recursive: true }); fs.writeFileSync(path.join(OUT, rel + '.enc'), Buffer.concat([Buffer.from(iv), Buffer.from(ct)])); n++;
}
console.log('sealed', n, 'audio files');
