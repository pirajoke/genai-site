import { chromium } from 'playwright-core';
import fs from 'fs'; import path from 'path'; import { pathToFileURL } from 'url';
const root = path.resolve(import.meta.dirname, '../brand');
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true });
for (const n of process.argv.slice(2)) {
  const f = path.join(root, n, 'index.html'), out = path.join(root, n, 'shots'); fs.mkdirSync(out, { recursive: true });
  for (const [name, w, h, full] of [['hero',1440,900,false],['full',1440,900,true],['tablet',768,1024,true],['phone',390,844,true]]) {
    const p = await b.newPage({ viewport: { width: w, height: h } }); const errs = [];
    p.on('console', m => m.type() === 'error' && errs.push(m.text())); p.on('pageerror', e => errs.push(String(e)));
    p.on('requestfailed', r => errs.push('failed ' + r.url()));
    await p.goto(pathToFileURL(f).href, { waitUntil: 'load' }); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(4500);
    const r = await p.evaluate(() => ({ over: document.documentElement.scrollWidth - innerWidth, bad: [...document.fonts].filter(x => x.status === 'error').map(x => x.family), fonts: [...new Set([...document.fonts].filter(x => x.status === 'loaded').map(x => x.family))], imgs: [...document.images].filter(i => !i.naturalWidth).map(i => i.src), h: document.documentElement.scrollHeight }));
    await p.screenshot({ path: path.join(out, name + '.jpg'), type: 'jpeg', quality: 82, fullPage: full });
    console.log(n, name, `overflow=${r.over} height=${r.h} fonts=${r.fonts}`, r.bad.length ? 'BADFONTS ' + r.bad : '', r.imgs.length ? 'BADIMG ' + r.imgs : '', errs.length ? 'ERRORS ' + errs.join(' | ') : 'ok');
    await p.close();
  }
}
await b.close();
