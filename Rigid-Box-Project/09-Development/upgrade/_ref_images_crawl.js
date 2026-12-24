const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const allImgs = new Set();
  const pagesData = [];
  const seen = new Set();
  await page.goto('https://jsbrandpacking.com/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(5000);
  // collect internal links
  const links = await page.evaluate(() => Array.from(document.querySelectorAll('a[href]')).map(a => a.href).filter(h => h.startsWith('https://jsbrandpacking.com')));
  const uniq = [...new Set(links)];
  console.log('links', uniq.length);
  // collect imgs on home
  const homeImgs = await page.evaluate(() => Array.from(document.querySelectorAll('img')).map(i => ({src: i.currentSrc || i.src, dataSrc: i.getAttribute('data-src'), alt: i.alt})).filter(x => x.src));
  homeImgs.forEach(x => allImgs.add(JSON.stringify(x)));
  pagesData.push({url: page.url(), imgs: homeImgs.length});
  // visit up to 60 internal pages
  for (const u of uniq.slice(0, 80)) {
    if (seen.has(u)) continue; seen.add(u);
    try {
      await page.goto(u, { waitUntil: 'domcontentloaded', timeout: 40000 });
      await page.waitForTimeout(1200);
      const imgs = await page.evaluate(() => Array.from(document.querySelectorAll('img')).map(i => ({src: i.currentSrc || i.src, alt: i.alt})).filter(x => x.src));
      imgs.forEach(x => allImgs.add(JSON.stringify(x)));
      pagesData.push({url: u, imgs: imgs.length});
    } catch (e) { pagesData.push({url: u, err: e.message.slice(0,80)}); }
  }
  const out = { pages: pagesData, images: [...allImgs].map(s => JSON.parse(s)) };
  fs.writeFileSync('upgrade/_ref_images.json', JSON.stringify(out, null, 1));
  console.log('pages visited', pagesData.length, 'images', out.images.length);
  await browser.close();
})();
