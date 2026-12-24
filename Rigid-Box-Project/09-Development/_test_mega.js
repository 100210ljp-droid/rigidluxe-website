const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  await m.locator('.menu-toggle').click(); await m.waitForTimeout(200);
  const sel = '.nav-item.has-mega.open > .mega';
  console.log('count:', await m.locator(sel).count());
  console.log('display:', await m.evaluate(() => { const e=document.querySelector('.nav-item.has-mega.open > .mega'); if(!e) return 'none-el'; const cs=getComputedStyle(e); return cs.display+' | h='+e.getBoundingClientRect().height; }));
  await m.screenshot({ path: 'upgrade/_shots_mobile_nav.png', fullPage: false });
  await b.close();
})();
