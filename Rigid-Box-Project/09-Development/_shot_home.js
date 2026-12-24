const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, tag] of [['1440','desk'], ['390','mob']]) {
    const ctx = await b.newContext({ viewport: { width: +w, height: tag==='mob'?844:1000 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'networkidle' });
    // scroll through the page to trigger lazy images
    await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 600) { window.scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } window.scrollTo(0, 0); });
    await p.waitForTimeout(800);
    await p.screenshot({ path: 'upgrade/_shots/home-' + tag + '.png', fullPage: tag==='mob' });
    const h = await p.evaluate(() => document.body.scrollHeight);
    const ov = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
    const imgs = await p.evaluate(() => Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).length);
    console.log(tag, w, 'height', h, 'overflow', ov, 'broken', imgs);
    await ctx.close();
  }
  await b.close();
})();
