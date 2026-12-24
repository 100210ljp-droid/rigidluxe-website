const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto('https://jsbrandpacking.com/', { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForTimeout(8000);
  const data = await page.evaluate(() => {
    const norm = (s) => (s || '').replace(/\s+/g, ' ').trim();
    const domNav = [];
    document.querySelectorAll('ul.menu > li, .menu-item-has-children').forEach(li => {
      const a = li.querySelector(':scope > a');
      if (!a) return;
      const kids = [...li.querySelectorAll(':scope > ul a, :scope > .sub-menu a')].map(x => ({ t: norm(x.textContent), h: x.href }));
      domNav.push({ t: norm(a.textContent), h: a.href, kids });
    });
    const all = [...document.querySelectorAll('a')].map(a => ({ t: norm(a.textContent), h: a.getAttribute('href') }))
      .filter(x => x.t && x.h && x.h.includes('jsbrandpacking.com'));
    return { domNav, all };
  });
  fs.writeFileSync('Rigid-Box-Project/09-Development/_ref_nav.json', JSON.stringify(data, null, 1));
  console.log('menu items:', data.domNav.length, 'all links:', data.all.length);
  data.domNav.forEach(x => console.log('-', x.t, '|', x.kids.map(k => k.t).join(' / ')));
  await browser.close();
})();
