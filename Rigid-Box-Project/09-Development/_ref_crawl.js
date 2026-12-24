const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  try {
    await page.goto('https://jsbrandpacking.com/', { waitUntil: 'domcontentloaded', timeout: 45000 });
    await page.waitForTimeout(6000);
    const data = await page.evaluate(() => {
      const norm = (s) => (s || '').replace(/\s+/g, ' ').trim();
      const navLinks = [];
      document.querySelectorAll('header a, nav a').forEach(a => {
        const t = norm(a.textContent);
        const h = a.getAttribute('href');
        if (t && h && !navLinks.find(x => x.t === t && x.h === h)) navLinks.push({ t, h });
      });
      const h1 = norm(document.querySelector('h1')?.textContent);
      const h2 = [...document.querySelectorAll('h2')].map(x => norm(x.textContent)).filter(Boolean).slice(0, 40);
      return { title: document.title, h1, h2, navCount: navLinks.length, navLinks: navLinks.slice(0, 120) };
    });
    console.log(JSON.stringify(data, null, 1));
  } catch (e) {
    console.log('ERR', e.message);
  }
  await browser.close();
})();
