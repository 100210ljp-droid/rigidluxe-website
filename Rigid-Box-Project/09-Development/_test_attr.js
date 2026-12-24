const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('http://127.0.0.1:8765/index.html?utm_source=chatgpt.com&utm_medium=ai&utm_campaign=launch', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(300);
  console.log('attr:', await p.evaluate(() => sessionStorage.getItem('rl_attr')));
  // then go to quote and submit; capture formData
  let body = null;
  await p.route('**/api/quote', async route => {
    body = route.request().postData();
    await route.fulfill({status:200, contentType:'application/json', body: JSON.stringify({ok:true, message:'ok'})});
  });
  await p.goto('http://127.0.0.1:8765/quote.html', { waitUntil: 'domcontentloaded' });
  await p.fill('#name','A'); await p.fill('#email','a@b.com'); await p.fill('#whatsapp','1'); await p.fill('#country','US'); await p.fill('#quantity','5000'); await p.check('#consent');
  await p.click('#rfq-form button[type=submit]');
  await p.waitForTimeout(600);
  const has = body ? ['attr_utm_source','attr_utm_medium','attr_utm_campaign','landing_page','page_url'].filter(k => body.includes(k)) : [];
  console.log('attribution fields posted:', has);
  await b.close();
})();
