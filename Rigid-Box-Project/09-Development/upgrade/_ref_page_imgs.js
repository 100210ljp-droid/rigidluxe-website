const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  const slugs = ['paper-box','folding-boxes','book-type-magnetic-boxes','drawer-boxes','lid-and-bottom-boxes','flip-top-boxes','wine-boxes','perfume-boxes','cosmetic-boxes','beauty-skincare-boxes','chocolate-coffee-boxes','gift-box','shoe-boxes','jewelry-boxes','watch-boxes','corrugated-box','paper-bag','christmas-boxes','clothing-boxes','health-boxes'];
  const out = {};
  for (const s of slugs) {
    try {
      await page.goto('https://jsbrandpacking.com/' + s + '/', { waitUntil: 'domcontentloaded', timeout: 60000 });
      await page.waitForTimeout(3000);
      const data = await page.evaluate(() => {
        const norm = x => (x || '').replace(/\s+/g, ' ').trim();
        const imgs = Array.from(document.querySelectorAll('img')).map(i => ({ src: i.currentSrc || i.src, alt: i.alt })).filter(x => x.src && x.src.startsWith('http'));
        const h1 = norm(document.querySelector('h1')?.textContent);
        const h2 = Array.from(document.querySelectorAll('h2')).map(x => norm(x.textContent)).filter(Boolean).slice(0, 20);
        return { title: document.title, h1, h2, imgs };
      });
      out[s] = data;
      console.log(s, 'imgs', data.imgs.length, 'h1', data.h1.slice(0, 50));
    } catch (e) { out[s] = { err: e.message.slice(0, 80) }; console.log(s, 'ERR'); }
  }
  fs.writeFileSync('upgrade/_ref_page_imgs.json', JSON.stringify(out, null, 1));
  await browser.close();
})();
