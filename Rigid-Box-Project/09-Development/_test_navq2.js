const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('request', r => { if (r.isNavigationRequest()) console.log('REQ:', decodeURIComponent(r.url())); });
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html');
  await p.waitForTimeout(300);
  await p.evaluate(() => { const a=document.getElementById('cbm-to-quote'); a.addEventListener('click', e => { console.log('HANDLER url', location.href); }); });
  p.on('console', m => console.log('CONSOLE:', m.text()));
  await p.click('#cbm-to-quote');
  await p.waitForTimeout(1000);
  console.log('final:', decodeURIComponent(p.url()));
  await b.close();
})();
