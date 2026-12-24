const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const shots = [
    ['magnetic-closure-rigid-boxes.html','1440','desk'],
    ['round-rigid-boxes.html','1440','desk'],
    ['rigid-gift-boxes.html','1440','desk'],
    ['gallery.html','1440','desk'],
    ['magnetic-closure-rigid-boxes.html','390','mob'],
  ];
  for (const [slug,w,tag] of shots) {
    const ctx = await b.newContext({ viewport: { width: +w, height: tag==='mob'?844:1000 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8765/'+slug, { waitUntil: 'networkidle' });
    await p.waitForTimeout(600);
    const name = 'upgrade/_shots/' + slug.replace('.html','') + '-' + tag + '.png';
    await p.screenshot({ path: name, fullPage: tag==='mob' });
    const h = await p.evaluate(() => document.body.scrollHeight);
    const ov = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
    console.log(slug, w, 'height', h, 'overflow', ov);
    await ctx.close();
  }
  await b.close();
})();
