const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [name, vp, dsf] of [['desktop', {width:1440,height:900}, 1], ['mobile', {width:390,height:844}, 3]]) {
    const ctx = await b.newContext({ viewport: vp, deviceScaleFactor: dsf, isMobile: name==='mobile' });
    const p = await ctx.newPage();
    const t0 = Date.now();
    await p.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'networkidle' });
    const perf = await p.evaluate(() => {
      const nav = performance.getEntriesByType('navigation')[0];
      const paints = performance.getEntriesByType('paint').map(x => [x.name, Math.round(x.startTime)]);
      const res = performance.getEntriesByType('resource');
      const total = res.reduce((s, r) => s + (r.transferSize || 0), 0);
      const imgs = res.filter(r => /\.(webp|jpg|png|svg)/.test(r.name)).map(r => [r.name.split('/').pop(), Math.round(r.duration)]);
      return { domContentLoaded: Math.round(nav.domContentLoadedEventEnd), loadEvent: Math.round(nav.loadEventEnd), paints, transferKB: Math.round(total/1024), resources: res.length, slowestImgs: imgs.sort((a,b)=>b[1]-a[1]).slice(0,5) };
    });
    console.log(name, JSON.stringify(perf));
    await ctx.close();
  }
  await b.close();
})();
