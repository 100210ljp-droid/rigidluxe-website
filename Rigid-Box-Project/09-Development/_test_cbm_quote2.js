const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  p.on('pageerror', e => console.log('PAGEERR:', e.message));
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  console.log('cbmTotal:', await p.evaluate(() => window.__cbmTotal));
  await p.click('#cbm-to-quote');
  await p.waitForTimeout(500);
  console.log('navigated url:', decodeURIComponent(p.url()));
  await b.close();
})();
