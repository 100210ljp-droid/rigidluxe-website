const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  await m.locator('.menu-toggle').click(); await m.waitForTimeout(150);
  const link = m.locator('.nav-item.has-mega > .nav-link').first();
  await link.click(); await m.waitForTimeout(250);
  console.log('open1:', await m.evaluate(() => document.querySelector('.nav-item.has-mega').className), '| display:', await m.evaluate(() => getComputedStyle(document.querySelector('.nav-item.has-mega .mega')).display));
  await m.screenshot({ path: 'upgrade/_shots_mobile_nav.png' });
  // second click toggles closed
  await link.click(); await m.waitForTimeout(200);
  console.log('open2:', await m.evaluate(() => document.querySelector('.nav-item.has-mega').className));
  // desktop hover: mega works with href=# ?
  const d = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await d.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  await d.hover('.nav-item.has-mega > .nav-link'); await d.waitForTimeout(250);
  console.log('desktop mega display:', await d.evaluate(() => getComputedStyle(document.querySelector('.nav-item.has-mega .mega')).display));
  await d.screenshot({ path: 'upgrade/_shots_desktop_mega.png' });
  console.log('desktop url:', d.url());
  await b.close();
})();
