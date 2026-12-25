const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

(async () => {
  const slugs = JSON.parse(process.argv[2] || '["rigid-boxes-vs-folding-cartons.html"]');
  const base = 'http://127.0.0.1:8765';
  const out = path.join(__dirname, '..', '_shots');
  if (!fs.existsSync(out)) fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const results = [];
  for (const slug of slugs) {
    for (const [name, vw, vh] of [['desk', 1440, 900], ['mob', 390, 844]]) {
      const ctx = await browser.newContext({ viewport: { width: vw, height: vh } });
      const p = await ctx.newPage();
      await p.goto(`${base}/${slug}?v=qa`, { waitUntil: 'networkidle' });
      await p.evaluate(async () => { await new Promise(r => { const s = () => { window.scrollBy(0, 600); if (window.scrollY >= document.documentElement.scrollHeight - 1500) r(); else setTimeout(s, 50); }; s(); }); });
      await p.waitForTimeout(500);
      const info = await p.evaluate(() => ({
        overflow: document.documentElement.scrollWidth > window.innerWidth + 2,
        broken: Array.from(document.images).filter(i => !i.complete || i.naturalWidth === 0).map(i => i.currentSrc || i.src),
        h1: document.querySelectorAll('h1').length,
        title: document.title,
        desc: document.querySelector('meta[name="description"]')?.content || '',
      }));
      await p.screenshot({ path: path.join(out, `article-${slug.replace('.html','')}-${name}.png`), fullPage: false });
      results.push({ slug, viewport: name, ...info });
      await ctx.close();
    }
  }
  await browser.close();
  const failed = results.filter(r => r.overflow || r.broken.length > 0 || r.h1 !== 1);
  console.log(JSON.stringify({ passed: failed.length === 0, results, failed }, null, 2));
  process.exit(failed.length ? 1 : 0);
})();
