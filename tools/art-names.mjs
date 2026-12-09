// prints the name of every CamDay drawing the app loads (web/index.html), one per line: content builds check '@name' pictures against it
import fs from 'fs'; import vm from 'vm';
const W = new URL('../web/', import.meta.url).pathname; globalThis.window = globalThis;
for (const f of fs.readFileSync(W + 'index.html', 'utf8').match(/src="(art[^"]+\.js)"/g).map(s => s.slice(5, -1))) vm.runInThisContext(fs.readFileSync(W + f, 'utf8'));
console.log(Art.names().join('\n'));
