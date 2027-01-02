// OLD-IPAD-01: Safari before iOS 16.4 cannot read a look-behind; one /(?<=…)/ in a script and the whole file does not load (a blank site on old iPads).
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const W = path.join(path.dirname(fileURLToPath(import.meta.url)), '../web/');
test('no look-behind in the scripts of the site', () => {
  for (const d of ['', 'shared/', 'library/']) for (const f of fs.readdirSync(W + d).filter(f => f.endsWith('.js'))) {
    const L = fs.readFileSync(W + d + f, 'utf8').split('\n').map((l, i) => [i + 1, l]).filter(([, l]) => /\(\?<[=!]/.test(l) && !/^\s*let NT = "/.test(l));   // NT is a string with a way out for old browsers
    assert.deepEqual(L.map(([i]) => `${d}${f}:${i}`), []);
  }
});
test('no ?. and no ?? in a script of the page: Safari before 13.1 cannot read them, and on the live site all scripts are one file (OLD-IPAD-02)', () => {
  const files = [...fs.readFileSync(W + 'index.html', 'utf8').matchAll(/<script src="(?!https?:|vendor\/)([^"]+)"/g)].map(m => m[1]), new20 = /[\w)\]]\?\.[A-Za-z_$([]|[^?]\?\?=? |\|\|=|&&=/; assert.ok(files.length > 50);
  for (const x of ['a?.b', 'a?.[0]', 'f()?.(1)', 'a ?? b', 'a ??= b', 'a ||= b']) assert.match(x, new20);
  assert.deepEqual(files.filter(f => f !== 'config.js').flatMap(f => fs.readFileSync(W + f, 'utf8').split('\n').flatMap((l, i) => new20.test(l) ? [`${f}:${i + 1}`] : [])), []);
});
test('a selector that an old Safari does not know stands in a rule of its own, or the whole rule is lost (FULL-OLD-IPHONE-01)', () => {
  const css = (fs.readFileSync(W + 'styles.css', 'utf8') + fs.readFileSync(W + 'home.css', 'utf8')).replace(/\/\*[\s\S]*?\*\//g, ''), bad = [...css.matchAll(/([^{}]+)\{/g)].map(m => m[1].trim()).filter(s => /:fullscreen|:has\(/.test(s) && s.split(/,(?![^(]*\))/).some(x => !/:fullscreen|:has\(/.test(x)));
  assert.deepEqual(bad, []);
});
test('the exam room never goes to full screen on an iPad, where a swipe down or its own warning would count as leaving (EXAM-IPAD-01)', () => {
  assert.match(fs.readFileSync(W + 'app.js', 'utf8'), /function fsOn\(\) \{[^\n]*if \(!IPAD && /);
});
test('what an older iPad or an iPhone does not have is asked for first: roundRect of a canvas, full screen of a part of the page (IOS-MENU-01)', () => {
  const app = fs.readFileSync(W + 'app.js', 'utf8'), n = r => (app.match(r) || []).length;
  assert.equal(n(/\.roundRect\(/g), n(/if \(g\.roundRect\)/g)); assert.equal(n(/: ov\.requestFullscreen\(\)/g), n(/ov\.requestFullscreen && el\(/g));
});
test('on a phone no box to write in or choose from has letters under 16 px: an iPhone enlarges the page when it is tapped (IOS-BOX-01)', () => {
  const css = fs.readFileSync(W + 'styles.css', 'utf8').replace(/\/\*[\s\S]*?\*\//g, ''), phone = css.match(/\{(input,select,textarea,[^{}]*)\{font-size:max\(16px,1em\)\}/)[1].split(',');
  const bad = [...css.matchAll(/([^{}]+)\{([^{}]*)\}/g)].filter(([, , b]) => /font:inherit/.test(b) || +(/font(?:-size)?:[^;]*?([\d.]+)px/.exec(b) || [, 16])[1] < 16).flatMap(m => m[1].trim().split(',')).map(x => x.trim()).filter(x => /(^|[\s>.\w\]])(input|select|textarea)(\[[^\]]*\])?$/.test(x) && !/^\.adrm /.test(x) && !phone.includes(x));
  assert.deepEqual(bad, []);
});
test('sheets of paper: drawn smaller on a phone without zoom, less than 297 mm high in print, whole questions in Safari (A4-ZOOM-01, A4-BLANK-01, PRINT-SAFARI-01)', () => {
  const css = fs.readFileSync(W + 'styles.css', 'utf8'), docs = fs.readFileSync(W + 'docs.js', 'utf8');
  assert.doesNotMatch(css, /\.a4\{[^}]*zoom:/); for (const t of [css, docs]) assert.match(t, /height:296\.8mm/); assert.match(css, /@supports \(hanging-punctuation:first\)\{@media print\{body\.pc-print \.pcsheet,[^}]*display:block/);
});
test('a handler keeps the pressed button before it waits: afterwards the browser has forgotten it, the message about a failure never comes and the button stays dead (START-FAIL-01)', () => {
  const late = s => { const out = []; for (const m of s.matchAll(/async\s*\(?(\w+)\)?\s*=>\s*\{/g)) { let i = m.index + m[0].length, d = 1; const a = i; for (; d && i < s.length; i++) d += (s[i] === '{') - (s[i] === '}');
    const body = s.slice(a, i), w = body.indexOf('await '); if (w >= 0 && new RegExp(`\\b${m[1]}\\.currentTarget`).test(body.slice(w))) out.push(s.slice(0, a).split('\n').length); } return out; };
  assert.equal(late("x = async ev => { ev.currentTarget.disabled = true; try { await f(); } catch (x) { ev.currentTarget.disabled = false; } }").length, 1); assert.equal(late("x = async ev => { const b = ev.currentTarget; try { await f(); } catch (x) { b.disabled = false; } }").length, 0);
  for (const f of fs.readdirSync(W).filter(f => f.endsWith('.js'))) assert.deepEqual(late(fs.readFileSync(W + f, 'utf8')), [], f);
});
