const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 900 } });
  const errs = [];
  p.on('console', m => { if (m.type() === 'error') errs.push(m.text()); });
  p.on('pageerror', e => errs.push('PAGEERROR ' + e.message));
  await p.goto('http://127.0.0.1:8765/packaging-shipping-tools.html', { waitUntil: 'domcontentloaded' });
  await p.waitForTimeout(300);
  await p.fill('#cbm-qty', '1001'); await p.fill('#cbm-per', '20');
  await p.fill('#cbm-l', '600'); await p.fill('#cbm-w', '400'); await p.fill('#cbm-h', '300');
  await p.selectOption('#cbm-unit', 'mm');
  await p.click('#cbm-calc');
  await p.waitForTimeout(150);
  console.log('MM RESULT:', await p.innerText('#cbm-result'));
  // back to cm
  await p.fill('#cbm-l', '60'); await p.fill('#cbm-w', '40'); await p.fill('#cbm-h', '30');
  await p.selectOption('#cbm-unit', 'cm');
  await p.click('#cbm-calc');
  await p.waitForTimeout(150);
  console.log('CM RESULT:', await p.innerText('#cbm-result'));
  // invalid unit check via JS value hack
  await p.evaluate(() => { const s=document.getElementById('cbm-unit'); s.value='inch'; });
  await p.click('#cbm-calc');
  await p.waitForTimeout(100);
  console.log('BAD UNIT:', await p.innerText('#cbm-result'));
  console.log('ERRORS:', JSON.stringify(errs));
  await b.close();
})();
