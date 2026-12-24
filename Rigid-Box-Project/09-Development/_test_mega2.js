const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  console.log('js loaded:', await m.evaluate(() => document.querySelectorAll('script[src]').length));
  await m.evaluate(() => console.log('SITEJS', !!window.__sitejs));
  await m.locator('.menu-toggle').click(); await m.waitForTimeout(300);
  const info = await m.evaluate(() => {
    const item = document.querySelector('.nav-item.has-mega');
    const mega = item.querySelector('.mega');
    const link = item.querySelector('.nav-link');
    return { itemClass: item.className, megaDisplay: getComputedStyle(mega).display, megaHeight: mega.getBoundingClientRect().height, linkHref: link.getAttribute('href'), text: link.innerText, navClass: document.getElementById('primary-nav').className, bodyClass: document.body.className };
  });
  console.log(JSON.stringify(info, null, 1));
  // click the link directly
  await m.locator('.nav-item.has-mega > .nav-link').first().click();
  await m.waitForTimeout(300);
  console.log('after click item class:', await m.evaluate(() => document.querySelector('.nav-item.has-mega').className));
  console.log('after click mega display:', await m.evaluate(() => getComputedStyle(document.querySelector('.nav-item.has-mega .mega')).display));
  await b.close();
})();
