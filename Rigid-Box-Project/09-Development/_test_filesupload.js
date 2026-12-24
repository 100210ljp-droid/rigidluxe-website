const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('http://127.0.0.1:8765/quote.html', { waitUntil: 'domcontentloaded' });
  console.log('accept:', await p.getAttribute('#file','accept'));
  console.log('has size hint:', await p.locator('.file-hint').innerText());
  await p.setInputFiles('#file', { name: 'big.pdf', mimeType: 'application/pdf', buffer: Buffer.alloc(16*1024*1024) });
  await p.fill('#name','A'); await p.fill('#email','a@b.com'); await p.fill('#whatsapp','1'); await p.fill('#country','US'); await p.fill('#quantity','5000'); await p.check('#consent');
  let sent = false;
  await p.route('**/api/quote', r => { sent = true; r.fulfill({status:200, contentType:'application/json', body: JSON.stringify({ok:true,message:'ok'})}); });
  await p.click('#rfq-form button[type=submit]');
  await p.waitForTimeout(500);
  console.log('status after 16MB:', await p.innerText('#form-status'));
  console.log('sent?', sent);
  await b.close();
})();
