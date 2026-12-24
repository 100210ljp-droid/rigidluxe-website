const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  await p.click('#cbm-to-quote');
  await p.waitForLoadState('load');
  await p.waitForTimeout(800);
  console.log('url:', decodeURIComponent(p.url()));
  console.log('req:', (await p.inputValue('#requirements')).replace(/\n/g,' | '));
  console.log('qty:', await p.inputValue('#quantity'));
  await b.close();
})();
