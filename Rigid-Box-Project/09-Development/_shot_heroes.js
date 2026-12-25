const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const pages = [
    'magnetic-closure-rigid-boxes.html',
    'two-piece-rigid-boxes.html',
    'drawer-rigid-boxes.html',
    'book-style-rigid-boxes.html',
    'collapsible-rigid-boxes.html',
    'shoulder-neck-rigid-boxes.html',
    'hinged-lid-rigid-boxes.html',
    'round-rigid-boxes.html',
    'rigid-gift-boxes.html',
    'custom-shaped-boxes.html'
  ];
  for (const slug of pages) {
    const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    await p.goto('http://127.0.0.1:8765/' + slug, { waitUntil: 'networkidle' });
    await p.waitForTimeout(600);
    await p.screenshot({ path: 'upgrade/_shots/hero-' + slug.replace('.html','') + '.png' });
    const h = await p.evaluate(() => document.body.scrollHeight);
    const ov = await p.evaluate(() => document.documentElement.scrollWidth > window.innerWidth + 2);
    const heroSrc = await p.evaluate(() => {
      const img = document.querySelector('.page-hero.split .page-visual img, .page-hero-grid .page-visual img, .aida-hero img');
      return img ? img.getAttribute('src') : 'NOT FOUND';
    });
    console.log(slug, 'hero:', heroSrc, 'height:', h, 'overflow:', ov);
    await ctx.close();
  }
  await b.close();
})();
