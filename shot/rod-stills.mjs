// Неподвижные картинки карты (для браузера без JS и на случай сбоя загрузки) и превью ссылок на пример сайта.
// Запуск: node shot/rod-stills.mjs http://127.0.0.1:8798/ <папка для png>, затем сжать: rod/map-*.webp, rod/og-*.jpg
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright-core');
const [B, OUT] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', headless: true, args: ['--use-angle=metal', '--enable-gpu'] });
for (const [l, u] of [['ru', 'voroniny/'], ['en', 'en/voronin/']]) {
  const p = await b.newPage({ viewport: { width: 1488, height: 900 } }); await p.goto(B + u, { waitUntil: 'load' }); await p.keyboard.press('Enter'); await p.waitForTimeout(700);
  await p.locator('.rm').scrollIntoViewIfNeeded(); await p.waitForSelector('.rm canvas'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  await p.addStyleTag({ content: '.rm-t{visibility:hidden}.rm{border-radius:0!important}' }); await p.evaluate(() => document.querySelector('.rm').rmSet(1)); await p.waitForTimeout(1200); await p.locator('.rm').screenshot({ path: `${OUT}/map-${l}.png` });
  await p.setViewportSize({ width: 1200, height: 630 }); await p.addStyleTag({ content: '.demo,.bar nav,.lock,.hero p{display:none!important}.vil{bottom:-70px!important}.hero{padding-bottom:300px!important}' }); await p.evaluate(() => scrollTo(0, 0)); await p.waitForTimeout(700); await p.screenshot({ path: `${OUT}/og-${l}.png` }); await p.close();
}
await b.close();
