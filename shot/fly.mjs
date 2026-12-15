import { chromium } from 'playwright-core'; import path from 'path'; import { pathToFileURL } from 'url';
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
for(const [n,w,h] of [['d',1440,900],['w',1920,950],['m',1440,790],['p',390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto(pathToFileURL(path.resolve(import.meta.dirname,'../brand/21/index.html')).href);await p.waitForTimeout(1500);
for(let i=0;i<6;i++){await p.evaluate(i=>document.getAnimations().filter(a=>['fly','far'].includes(a.animationName)).forEach(a=>a.currentTime=(i+.45)/6*15000),i);await p.waitForTimeout(350);await p.screenshot({path:path.resolve(import.meta.dirname,`../brand/21/shots/fly-${n}${i}.jpg`),type:'jpeg',quality:80})}}
// album with the courier
const p=await b.newPage({viewport:{width:1440,height:900}});await p.goto(pathToFileURL(path.resolve(import.meta.dirname,'../brand/21/index.html')).href);await p.waitForTimeout(800);await p.evaluate(()=>scrollTo({top:document.querySelector('.album').offsetTop-20,behavior:'instant'}));
for(let i=0;i<6;i++){await p.waitForTimeout(i?520:900);await p.screenshot({path:path.resolve(import.meta.dirname,`../brand/21/shots/fly-x${i}.jpg`),type:'jpeg',quality:80})}
process.exit(0)
