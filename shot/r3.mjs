import { chromium } from 'playwright-core'; import { pathToFileURL } from 'url';
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const out=process.cwd()+'/brand/21/shots/';
for(const [n,w,h] of [['d',1440,900],['p',390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto(pathToFileURL(process.cwd()+'/brand/21/index.html').href);await p.waitForTimeout(2200);
await p.screenshot({path:out+`r3-${n}-hero.jpg`,type:'jpeg',quality:80});
const top=await p.evaluate(()=>document.getElementById('arch').getBoundingClientRect().top+scrollY);
for(const [k,f] of [[0,1.0],[1,.8],[2,.6],[3,.35]]){await p.evaluate(v=>scrollTo({top:v,behavior:'instant'}),top-h*f);await p.waitForTimeout(400);
 const pp=await p.evaluate(()=>getComputedStyle(document.getElementById('arch')).getPropertyValue('--p'));
 await p.screenshot({path:out+`r3-${n}-arch${k}.jpg`,type:'jpeg',quality:70});console.log(n,k,pp)}
await p.evaluate(()=>scrollTo({top:document.body.scrollHeight,behavior:'instant'}));await p.waitForTimeout(1500);
await p.mouse.move(w*.3,h-60);await p.waitForTimeout(500);
await p.screenshot({path:out+`r3-${n}-foot.jpg`,type:'jpeg',quality:80});await p.close()}
process.exit(0)
