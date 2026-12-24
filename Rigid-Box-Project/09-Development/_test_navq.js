const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('framenavigated', f => { if (f === p.mainFrame()) console.log('NAV:', decodeURIComponent(f.url())); });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  await p.click('#cbm-to-quote');
  await p.waitForTimeout(1200);
  console.log('final:', decodeURIComponent(p.url()));
  await b.close();
})();
