const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  // intercept navigation
  await p.evaluate(() => { window.__lastHref = null; const orig = Object.getOwnPropertyDescriptor(Location.prototype, 'href'); });
  await p.evaluate(() => { document.getElementById('cbm-to-quote').addEventListener('click', e => { e.preventDefault(); window.__prevented = true; }, {capture:true}); });
  await p.click('#cbm-to-quote');
  await p.waitForTimeout(200);
  console.log('url now:', p.url());
  await b.close();
})();
