import { chromium } from 'playwright-core'; import path from 'path'; import { pathToFileURL } from 'url';
const root=path.resolve(import.meta.dirname,'../brand/21');
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
for(const w of [390,820,1440]){const p=await b.newPage({viewport:{width:w,height:844}}); await p.goto(pathToFileURL(root+'/index.html').href,{waitUntil:'load'});
console.log(w,JSON.stringify(await p.evaluate(()=>[...document.querySelectorAll('.tl:not(.e)')].filter(t=>getComputedStyle(t).display!=='none').map(t=>{const r=document.createRange();r.selectNodeContents(t);const a=r.getBoundingClientRect(),q=t.getBoundingClientRect();return [t.textContent.slice(0,10),Math.round(q.width),Math.round(a.width),getComputedStyle(t).fontSize]}).filter(x=>x[2]>x[1]-18))));}
process.exit(0)
