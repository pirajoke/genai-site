import { chromium } from 'playwright-core'; import path from 'path'; import { pathToFileURL } from 'url';
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto(pathToFileURL(path.resolve(import.meta.dirname,'../brand/21/index.html')).href);
for(let i=0;i<4;i++){await p.waitForTimeout(2500);console.log(JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.berry')].map(e=>{const c=getComputedStyle(e),r=e.getBoundingClientRect();return [c.animationName,c.animationDuration,c.opacity,Math.round(r.y),Math.round(r.x)]}))))}
const t0=await p.evaluate(()=>new Promise(r=>{let n=0,s=performance.now();(function f(){n++;performance.now()-s<3000?requestAnimationFrame(f):r(n/3)})()}));console.log('fps',Math.round(t0));process.exit(0)
