const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch({ headless: true });
  const results = [];
  const viewports = [
    { name: 'desktop', width: 1280, height: 900 },
    { name: 'mobile', width: 390, height: 844 },
  ];
  for (const vp of viewports) {
    const context = await browser.newContext({ viewport: vp });
    const page = await context.newPage();
    await page.goto('http://127.0.0.1:8765/top-10-wine-box-manufacturers.html', { waitUntil: 'networkidle' });
    const title = await page.title();
    const h1 = await page.locator('h1').count();
    const details = await page.locator('details').count();
    const imgs = await page.locator('img').evaluateAll(els => els.map(e => ({ src: e.getAttribute('src'), alt: e.getAttribute('alt'), complete: e.complete, naturalWidth: e.naturalWidth })));
    const broken = imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
    const bodyWidth = await page.evaluate(() => document.body.scrollWidth);
    const overflow = bodyWidth > vp.width + 1;
    const canonical = await page.locator('link[rel="canonical"]').getAttribute('href').catch(() => null);
    const robots = await page.locator('meta[name="robots"]').getAttribute('content').catch(() => null);
    const ogType = await page.locator('meta[property="og:type"]').getAttribute('content').catch(() => null);
    const desc = await page.locator('meta[name="description"]').getAttribute('content').catch(() => null);
    const wordCount = await page.evaluate(() => document.body.innerText.split(/\s+/).length);
    results.push({ name: vp.name, title, titleLen: title.length, descLen: desc ? desc.length : 0, h1, details, broken, overflow, bodyWidth, canonical, robots, ogType, wordCount });
    await context.close();
  }
  console.log(JSON.stringify(results, null, 2));
  await browser.close();
})();
