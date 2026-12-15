import { chromium } from 'playwright-core'; import path from 'path'; import fs from 'fs'; import { pathToFileURL } from 'url';
const root=path.resolve(import.meta.dirname,'../brand/21'), out=root+'/shots'; fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({executablePath:'/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',headless:true});
const calm=process.argv.includes('calm'); const only=process.argv[2];
for(const [n,w,h] of [['desk',1440,900],['tab',820,1100],['phone',390,844]]){ if(only&&only!=='all'&&only!==n)continue;
 const p=await b.newPage({viewport:{width:w,height:h},reducedMotion:calm?'reduce':'no-preference'}); const er=[]; p.on('console',m=>m.type()==='error'&&er.push(m.text())); p.on('pageerror',e=>er.push(String(e))); p.on('requestfailed',r=>er.push('failed '+r.url()));
 await p.goto(pathToFileURL(root+'/index.html').href,{waitUntil:'load'}); await p.waitForTimeout(2600);
 const k=n+(calm?'-calm':'');
 for(let i=0;i<(calm?1:5);i++){ await p.evaluate(i=>document.querySelectorAll('#years button')[i].click(),calm?2:i); await p.waitForTimeout(1900); await p.screenshot({path:`${out}/${k}-h${i}.jpg`,type:'jpeg',quality:80}); }
 const secs=await p.$$('main > section'); let i=0;
 for(const s of secs){ const [hh,top]=await s.evaluate(e=>[e.offsetHeight,e.getBoundingClientRect().top+scrollY]);
  const n=Math.max(1,Math.ceil((hh-60)/(h*.92)));
  for(let j=0;j<n;j++){ await p.evaluate(v=>window.scrollTo({top:v,behavior:'instant'}),top+Math.min(j*h*.92,Math.max(0,hh-h))); await p.waitForTimeout(calm?300:i===2?5600:1900); await p.screenshot({path:`${out}/${k}-s${i}${j}.jpg`,type:'jpeg',quality:80}); }
  i++; }
 console.log(n,JSON.stringify(await p.evaluate(()=>({over:document.documentElement.scrollWidth-innerWidth,h:document.documentElement.scrollHeight,fonts:[...new Set([...document.fonts].filter(x=>x.status==='loaded').map(x=>x.family))].join(),bad:[...document.images].filter(i=>!i.naturalWidth).length}))),er.length?er:'ok');
 await p.close(); }
process.exit(0)
