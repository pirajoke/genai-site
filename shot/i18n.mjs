import assert from 'node:assert/strict';
import { chromium } from 'playwright-core';
import { fileURLToPath } from 'node:url';
import { mkdir } from 'node:fs/promises';

const root = new URL('../site/', import.meta.url);
const origin = 'https://genmetrika.com';
const pictures = process.argv[2];
if (pictures) await mkdir(pictures, {recursive:true});
const browser = await chromium.launch({executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const problems = [];
try {
  const page = await browser.newPage({locale:'en-US', reducedMotion:'reduce'});
  page.setDefaultTimeout(7500);
  page.on('pageerror', e => problems.push(e.message));
  // Intercept the whole origin, including navigations. No site or analytics server is required.
  await page.route('**/*', async route => {
    const url = new URL(route.request().url());
    if (url.origin === origin) {
      let name = url.pathname.slice(1);
      if (!name || name.endsWith('/')) name += 'index.html';
      const asset = new URL('./'+name, root);
      assert(asset.href.startsWith(root.href));
      try { await route.fulfill({path:fileURLToPath(asset)}); }
      catch { problems.push(name); await route.abort(); }
    } else if (['fonts.googleapis.com','fonts.gstatic.com'].includes(url.hostname)) {
      await route.continue();
    } else {
      problems.push(url.hostname);
      await route.abort();
    }
  });
  const locale = async (lang, path) => {
    await page.waitForURL(origin+path);
    assert.equal(await page.locator('html').getAttribute('lang'),lang);
    assert.equal(await page.locator('link[rel=canonical]').getAttribute('href'),origin+path);
    assert.equal(await page.locator('link[hreflang=x-default]').getAttribute('href'),origin+path.replace('/en/','/'));
    await page.evaluate(()=>document.fonts.ready);
  };
  const measure = async (lang, type) => {
    for (const [width,height] of [[320,680],[360,780],[390,844],[768,960],[901,740],[1024,768],[1280,720],[1440,900]]) {
      await page.setViewportSize({width,height});
      await page.evaluate(()=>new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r))));
      await page.evaluate(()=>document.fonts.ready);
      const layout = await page.evaluate(()=>{
        const bar = document.querySelector('.bar').getBoundingClientRect();
        const header = [...document.querySelector('.bar').children].map(a=>a.getBoundingClientRect()).filter(b=>b.width);
        const letter = document.querySelector('.address')?.getBoundingClientRect();
        const overflow = (letter && (letter.x<0 || letter.right>innerWidth)) || document.documentElement.scrollWidth>innerWidth ||
          header.some((b,i)=>b.x<0 || b.right>innerWidth+0.5 || b.bottom>bar.bottom+1 || (i&&b.x<header[i-1].right-0.5));
        const clipped = [...document.querySelectorAll('.bar a,.stp b,.tg-band,.address .actions a,.cl-pick,.fq-tab,.cs-nm,.wordmark,.stamp b,.ck button')]
          .filter(e=>e.clientWidth>0 && e.scrollWidth>e.clientWidth+3).map(e=>e.innerText.slice(0,32));
        return {overflow,clipped};
      });
      if(layout.overflow || layout.clipped.length) problems.push({lang,type,width,...layout});
      if (pictures && [320,390,1440].includes(width)) {
        await page.screenshot({path:pictures+'/'+lang+'-'+type+'-'+width+'.jpg',quality:77});
      }
    }
  };
  await page.goto(origin+'/');
  await locale('ru','/');
  for (const lang of ['ru','en']) {
    const path = lang==='ru'?'/':'/en/';
    if(lang==='en') await page.locator('.locale').click();
    await locale(lang,path);
    const studio = 'https://t.me/aistudio_max';
    const telegram = page.locator('a[href^="https://t.me/"]');
    assert.deepEqual(await telegram.evaluateAll(links => links.map(a => a.href)), Array(4).fill(studio));
    await measure(lang,'home');
    assert.equal(await page.locator('#cw5 .sl').count(),25);
    await page.locator('#cw5 .sl').nth(8).click();
    const tg = new URL(await page.locator('#bk-tg').getAttribute('href'));
    assert.equal(tg.origin + tg.pathname, studio);
    assert.match(tg.searchParams.get('text'),lang==='ru'?/Здравствуйте.*МСК/:/Hello.*MSK/);
    await page.locator('#fqt3').click();
    assert.equal(await page.locator('#fqt3').getAttribute('aria-selected'),'true');
    await page.evaluate(()=>Promise.all([...document.images].map(img=>{img.loading='eager';return img.decode()})));
    assert.deepEqual(await page.evaluate(()=>[...document.images].filter(el=>!el.naturalWidth).map(el=>el.src)),[]);
    assert.deepEqual(await page.evaluate(()=>[...document.querySelectorAll('a[href^="#"]')].map(a=>a.hash.slice(1)).filter(id=>id&&!document.getElementById(id))),[]);
    if(pictures&&lang==='en') {
      for(const id of ['pilot','sources','case','system','price','call']) {
        await page.locator('#'+id).scrollIntoViewIfNeeded();
        await page.waitForTimeout(140);
        await page.screenshot({path:pictures+'/'+id+'.jpg',quality:70});
      }
    }
    await page.locator('.fb a[href="privacy.html"]').click();
    await locale(lang,path+'privacy.html');
    assert.equal(await telegram.getAttribute('href'), studio);
    assert.equal(await telegram.innerText(), 'AI STUDIO (@aistudio_max)');
    await measure(lang,'privacy');
    await page.locator('.back').click();
    await locale(lang,path);
  }
  await page.locator('.locale').click();
  await locale('ru','/');
  assert.deepEqual(problems,[]);
  console.log('PASS RU default in English browser, RU/EN links, privacy, calendar, Telegram, FAQ, images, anchors, 32 layout checks');
} finally { await browser.close(); }
