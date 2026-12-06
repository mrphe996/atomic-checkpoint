// Export Visual Library (Kho) drawings as Art names: node tools/kho-export.cjs web/library name:family:word ... >> web/art-kho1.js (before the closing line)
global.window=global; const fs=require('fs'); const d=process.argv[2];
for (const f of ['kho.js','fam/rig.js','fam/animals.js','fam/objects.js','fam/people.js']) eval(fs.readFileSync(d+'/'+f,'utf8'));
const out=[];
for (const a of process.argv.slice(3)) { const [name,fam,word]=a.split(':');
  const p=CamKho.FAM[fam].match(word); if(!p) throw new Error('no '+word);
  const s=CamKho.svg(fam,p,'teacher',120); const vb=s.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/); const W=+vb[1],H=+vb[2], k=(120/Math.max(W,H)).toFixed(4);
  const inner=s.replace(/^<svg[^>]*>/,'').replace(/<\/svg>\s*$/,'');
  out.push(`  if (!Art.has(${JSON.stringify(name)})) Art.add(${JSON.stringify(name)}, () => ${JSON.stringify(`<g transform="scale(${k}) translate(-0.0 -0.0)">${inner}</g>`)});`);
}
console.log(out.join('\n'));
