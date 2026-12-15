import { chromium } from 'playwright-core'; import path from 'path';
const S=path.resolve(import.meta.dirname,'..');
const src=(await import('fs')).readFileSync(S+'/shot/shot.mjs','utf8'); const opt=src.match(/launch\((\{.*?\})\)/s);
const b=await chromium.launch(opt?eval('('+opt[1]+')'):{channel:'chrome'});
const p=await b.newPage({viewport:{width:800,height:400}}); await p.goto('file://'+S+'/old/pull.html'); await p.screenshot({path:S+'/old/pull.jpg',type:'jpeg'}); console.log('done'); process.exit(0)
