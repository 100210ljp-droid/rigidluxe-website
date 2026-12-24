const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  await p.fill('#cbm-extra', '500, 10, 50, 40, 30, cm');
  await p.click('#cbm-calc'); await p.waitForTimeout(150);
  console.log('MIXED:', (await p.innerText('#cbm-result')).replace(/\n/g,' | '));
  // negative / zero
  await p.fill('#cbm-qty','-5'); await p.click('#cbm-calc'); await p.waitForTimeout(100);
  console.log('NEG:', (await p.innerText('#cbm-result')).replace(/\n/g,' | '));
  await p.fill('#cbm-qty','1001'); await p.fill('#cbm-per','0'); await p.click('#cbm-calc'); await p.waitForTimeout(100);
  console.log('ZERO:', (await p.innerText('#cbm-result')).replace(/\n/g,' | '));
  // mobile nav
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  console.log('menu-toggle count:', await m.locator('.menu-toggle').count(), 'visible:', await m.locator('.menu-toggle').isVisible());
  await m.locator('.menu-toggle').click(); await m.waitForTimeout(300);
  console.log('nav class:', await m.evaluate(() => document.getElementById('primary-nav').className));
  const firstGroup = m.locator('.nav-item.has-mega > .nav-link').first();
  await firstGroup.click(); await m.waitForTimeout(250);
  console.log('group open:', await m.evaluate(() => document.querySelector('.nav-item.has-mega')?.className));
  console.log('mega visible:', await m.locator('.nav-item.has-mega.open > .mega').first().isVisible().catch(()=>false));
  await m.screenshot({ path: 'upgrade/_shots_mobile_nav.png' });
  // search overlay via toggle
  const d = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await d.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  await d.locator('.search-toggle').click(); await d.waitForTimeout(200);
  console.log('search panel hidden:', await d.evaluate(() => document.querySelector('.site-search')?.hidden));
  await d.keyboard.press('Escape'); await d.waitForTimeout(150);
  console.log('after Escape hidden:', await d.evaluate(() => document.querySelector('.site-search')?.hidden));
  await b.close();
})();
