const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await p.goto('http://127.0.0.1:8765/materials-library.html', { waitUntil: 'domcontentloaded' });
  const cards = await p.locator('.swatch-card').count();
  const notes = await p.locator('text=Concept rendering').count();
  const firstImg = await p.locator('.swatch-card .swatch-thumb img').first().getAttribute('src');
  const firstHref = await p.locator('.swatch-card .link').first().getAttribute('href');
  console.log({cards, notes, firstImg, firstHref});
  await b.close();
})();
