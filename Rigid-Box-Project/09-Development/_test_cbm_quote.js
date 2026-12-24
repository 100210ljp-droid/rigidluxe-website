const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  await p.click('#cbm-calc'); await p.waitForTimeout(150);
  const href = await p.getAttribute('#cbm-to-quote', 'href');
  await p.click('#cbm-to-quote'); await p.waitForTimeout(600);
  console.log('url:', decodeURIComponent(p.url()));
  console.log('requirements:', await p.inputValue('#requirements'));
  console.log('qty:', await p.inputValue('#quantity'));
  await b.close();
})();
