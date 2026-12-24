const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, tag] of [['1440','desk'], ['1200','laptop'], ['390','mob']]) {
    const ctx = await b.newContext({ viewport: { width: +w, height: tag==='mob'?844:500 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'networkidle' });
    await p.waitForTimeout(400);
    await p.screenshot({ path: 'upgrade/_shots/header-' + tag + '.png' });
    const ov = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
    console.log(tag, w, 'overflow', ov);
    await ctx.close();
  }
  await b.close();
})();
