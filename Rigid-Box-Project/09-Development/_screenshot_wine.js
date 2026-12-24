const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const browser = await chromium.launch({ headless: true });
  const outDir = process.env.TEMP || process.env.TMP || '/tmp';
  const pages = [
    { url: 'http://127.0.0.1:8765/top-10-wine-box-manufacturers.html', name: 'wine-desktop', width: 1280, height: 900, fullPage: true },
    { url: 'http://127.0.0.1:8765/top-10-wine-box-manufacturers.html', name: 'wine-mobile', width: 390, height: 844, fullPage: true },
    { url: 'http://127.0.0.1:8765/blog.html', name: 'blog-desktop', width: 1280, height: 900, fullPage: true },
  ];
  for (const p of pages) {
    const context = await browser.newContext({ viewport: { width: p.width, height: p.height } });
    const page = await context.newPage();
    await page.goto(p.url, { waitUntil: 'networkidle' });
    await page.screenshot({ path: path.join(outDir, p.name + '.png'), fullPage: p.fullPage });
    console.log('saved', path.join(outDir, p.name + '.png'));
    await context.close();
  }
  await browser.close();
})();
