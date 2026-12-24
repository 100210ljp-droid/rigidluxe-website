const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [];
  p.on('pageerror', e => errs.push(e.message));
  await p.goto('http://127.0.0.1:8765/quote.html?swatch=RL-GB-1200&product=Greyboard%201200%20gsm#rfq-form', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(300);
  console.log('swatch:', await p.inputValue('#swatch'));
  console.log('requirements:', (await p.inputValue('#requirements')).slice(0,60));
  // submit with required fields filled but no consent -> native validation should block (novalidate attribute is on form; JS checks [required])
  await p.fill('#name','Test Buyer'); await p.fill('#email','test@example.com');
  await p.fill('#whatsapp','+1 555 0100'); await p.fill('#country','United States'); await p.fill('#quantity','5000');
  await p.check('#consent');
  let posted = null;
  await p.route('**/api/quote', route => { posted = route.request().postData() ? 'FORM' : 'none'; route.fulfill({ status: 200, contentType: 'application/json', body: JSON.stringify({ ok: true, message: 'Inquiry sent. We will reply within 1 business day.' }) }); });
  await p.click("#rfq-form button[type=submit]");
  await p.waitForTimeout(600);
  console.log('status:', await p.innerText('#form-status'));
  console.log('posted:', posted);
  // swatch link from library
  await p.goto('http://127.0.0.1:8765/materials-library.html', { waitUntil: 'domcontentloaded' });
  const href = await p.getAttribute('.swatch-card .link', 'href');
  console.log('first swatch link:', href);
  // cbm -> quote link presence
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  console.log('cbm to quote link:', await p.locator('a[href*="cbm="]').count());
  console.log('pageerrors:', JSON.stringify(errs));
  await b.close();
})();
