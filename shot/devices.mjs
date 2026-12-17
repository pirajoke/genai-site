import assert from 'node:assert/strict';
import {chromium} from 'playwright-core';

const browser = await chromium.launch({executablePath:process.env.CHROME || '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'});
const root = new URL('../site/', import.meta.url);
const errors = [];

async function visit(locale, touch) {
  const page = await browser.newPage({
    viewport: touch ? {width:390,height:844} : {width:1440,height:900},
    hasTouch:touch, isMobile:touch, reducedMotion:'no-preference'
  });
  page.setDefaultTimeout(5000);
  page.on('pageerror', e => errors.push(e.message));
  await page.route(/^https?:/, route => route.abort());
  await page.goto(new URL(locale+'index.html#system',root).href);
  await page.locator('#sys').evaluate(el => el.scrollIntoView({block:'center',behavior:'instant'}));
  await page.waitForFunction(() => document.querySelectorAll('#ties path').length === 4);
  return page;
}

async function aligned(page) {
  const distances = await page.evaluate(() => {
    const svg = document.querySelector('#ties'), matrix = svg.getScreenCTM();
    return [...document.querySelectorAll('[data-tie]')].map((tag, i) => {
      const pin = document.getElementById(tag.dataset.tie).getBoundingClientRect();
      const path = svg.children[i];
      const end = path.getPointAtLength(path.getTotalLength()).matrixTransform(matrix);
      return Math.hypot(pin.left+pin.width/2-end.x,pin.top+pin.height/2-end.y);
    });
  });
  assert(distances.every(d => d < 1), 'pin distances '+distances);
}

async function still(page) {
  await page.waitForFunction(() => [...document.querySelectorAll('.ph-dev,.lap-dev')].every(el => !el.style.transform));
}

try {
  for (const locale of ['', 'en/']) {
    const page = await visit(locale, false);
    await page.waitForFunction(() => getComputedStyle(document.getElementById('ties')).opacity === '1');
    await aligned(page);
    for (const selector of ['.ph-dev','.lap-dev']) {
      const device = page.locator(selector);
      const box = await device.boundingBox();
      const y = box.y+box.height*0.4;
      for (const sign of [-1,1]) {
        await page.mouse.move(box.x+box.width*(0.5+sign*0.34),y);
        await page.waitForFunction(([selector, sign]) =>
          new DOMMatrix(getComputedStyle(document.querySelector(selector)).transform).m31 * sign > 0.01,
          [selector,sign]);
        await aligned(page);
      }
      const matrix = () => device.evaluate(el => new DOMMatrix(getComputedStyle(el).transform).toJSON());
      await page.mouse.down();
      await page.waitForFunction(sel => new DOMMatrix(getComputedStyle(document.querySelector(sel)).transform).m43 < -3,selector);
      const m = await matrix();
      if (selector === '.lap-dev') assert(m.m41 > 0 && m.m41 < 9);
      await aligned(page);
      if (process.env.SHOTS && selector === '.ph-dev') await page.screenshot({path:process.env.SHOTS+'/press-'+(locale?'en':'ru')+'.png'});
      await page.mouse.up();
      await page.mouse.move(8,8);
      await still(page);
      await aligned(page);
    }
    await page.locator('.ph-dev').hover({position:{x:50,y:50}});
    await page.emulateMedia({reducedMotion:'reduce'});
    await still(page);
    await page.locator('.lap-dev').click({position:{x:40,y:40}});
    await still(page);
    await page.close();

    const mobile = await visit(locale, true);
    for (const sel of ['.ph-dev','.lap-dev']) {
      await mobile.locator(sel).tap({position:{x:60,y:70}});
      await mobile.waitForFunction(s => new DOMMatrix(getComputedStyle(document.querySelector(s)).transform).m43 < -2,sel);
      assert(await mobile.evaluate(() => document.documentElement.scrollWidth <= innerWidth));
      await still(mobile);
      assert.match(await mobile.locator(sel).evaluate(el => getComputedStyle(el.parentElement).touchAction),/pan-y/);
    }
    await mobile.close();
    console.log('PASS',locale || 'ru/', 'hover, press, return, pins, reduced motion and touch');
  }
  assert.deepEqual(errors,[]);
} finally { await browser.close(); }
