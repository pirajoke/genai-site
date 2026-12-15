import { chromium } from 'playwright-core'; import path from 'path'; import { pathToFileURL } from 'url';
const root=path.resolve(import.meta.dirname,'../brand/21');
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
for(const [n,w,h] of [['desk',1440,900],['phone',390,844]]){
 const p=await b.newPage({viewport:{width:w,height:h}}); await p.goto(pathToFileURL(root+'/index.html').href,{waitUntil:'load'});
 for(const id of ['.scene','#pilot','#terms','#price','#faq']){ const e=await p.$(id); await e.scrollIntoViewIfNeeded(); await p.waitForTimeout(id==='#pilot'?4500:2200); await e.screenshot({path:`${root}/shots/x-${n}-${id.replace(/\W/g,'')}.jpg`,type:'jpeg',quality:80}); }
 await p.close(); }
process.exit(0)
