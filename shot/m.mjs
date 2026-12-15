import { chromium } from 'playwright-core'; import { pathToFileURL } from 'url';
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
for(const [w,h] of [[831,583],[1440,900],[1000,800],[390,844]]){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto(pathToFileURL(process.cwd()+'/brand/21/index.html').href);await p.waitForTimeout(1500);
console.log(w,await p.evaluate(()=>{const i=document.querySelector('.village');const r=i.getBoundingClientRect();return [r.width.toFixed(0),r.height.toFixed(0),(r.width/r.height).toFixed(3),i.naturalWidth/i.naturalHeight,getComputedStyle(i).height]}));await p.close()}
process.exit(0)
