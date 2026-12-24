const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const base = 'http://127.0.0.1:8765/';
  const out = {};

  // --- CBM calculator acceptance ---
  await p.goto(base + 'packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  const fill = async (qty, per, l, w, h, unit) => {
    await p.evaluate(({qty, per, l, w, h}) => {
      const set = (id, v) => { const el = document.querySelector(`[name="${id}"], #${id}`); if (el) { el.value = v; el.dispatchEvent(new Event('input', {bubbles:true})); el.dispatchEvent(new Event('change', {bubbles:true})); } };
      set('cbm-qty', qty); set('cbm-per-carton', per); set('cbm-l', l); set('cbm-w', w); set('cbm-h', h);
    }, {qty, per, l, w, h});
    await p.evaluate(() => { const btn = document.querySelector('.cbm-actions button, .cbm-tool button'); if (btn) btn.click(); });
    await p.waitForTimeout(120);
    return p.evaluate(() => { const r = document.querySelector('#cbm-result, .cbm-result'); return r ? r.innerText.replace(/\s+/g,' ').slice(0,220) : 'NO RESULT EL'; });
  };
  const ids = await p.evaluate(() => Array.from(document.querySelectorAll('.cbm-tool input, .cbm-tool select')).map(e => ({id:e.id, name:e.name, type:e.type, value:e.value})));
  out.cbm_fields = ids;

  out.cbm_case1 = await fill('1001','20','60','40','30');
  out.cbm_case2 = await fill('1001','20','600','400','300');

  // invalid: empty
  await p.evaluate(() => { document.querySelectorAll('.cbm-tool input').forEach(e => { if (e.type !== 'hidden') e.value = ''; }); const btn = document.querySelector('.cbm-actions button, .cbm-tool button'); if (btn) btn.click(); });
  await p.waitForTimeout(120);
  out.cbm_empty = await p.evaluate(() => { const r = document.querySelector('#cbm-result, .cbm-result'); return r ? r.innerText.replace(/\s+/g,' ').slice(0,200) : 'NO RESULT'; });

  await p.screenshot({ path: 'upgrade/_shots_tools.png', fullPage: false });

  // --- navigation / search ---
  await p.goto(base + 'index.html', { waitUntil: 'domcontentloaded' });
  out.home_title = await p.title();
  out.h1 = await p.evaluate(() => document.querySelector('h1')?.innerText);
  out.hero_actions = await p.evaluate(() => Array.from(document.querySelectorAll('.hero-actions a')).map(a => a.innerText.trim()));
  out.nav_count = await p.evaluate(() => document.querySelectorAll('.nav-list > .nav-item').length);

  await p.goto(base + 'search.html?q=zzzzzz', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(400);
  out.search_empty = await p.evaluate(() => document.body.innerText.includes('No results') || document.body.innerText.includes('no results'));

  await p.goto(base + 'search.html?q=magnet', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(500);
  out.search_hits = await p.evaluate(() => document.querySelectorAll('.search-item, .search-results li, .search-list a').length);

  // mobile nav accordion
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto(base + 'index.html', { waitUntil: 'domcontentloaded' });
  const toggle = m.locator('[data-nav-toggle], .nav-toggle').first();
  out.mobile_toggle = await toggle.count();
  if (await toggle.count()) {
    await toggle.click();
    await m.waitForTimeout(200);
    out.mobile_open = await m.evaluate(() => document.querySelector('.site-nav, .nav-list')?.className || '');
  }
  await m.screenshot({ path: 'upgrade/_shots_mobile_nav.png' });

  await b.close();
  console.log(JSON.stringify(out, null, 1));
})();
