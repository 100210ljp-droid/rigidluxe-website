const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 1000 } });
  const p = await ctx.newPage();
  await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'networkidle' });
  await p.evaluate(async () => { window.scrollTo(0, document.body.scrollHeight); await new Promise(r => setTimeout(r, 1500)); });
  await p.waitForTimeout(800);
  const bad = await p.evaluate(() => Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')));
  console.log(JSON.stringify(bad, null, 1));
  await b.close();
})();
