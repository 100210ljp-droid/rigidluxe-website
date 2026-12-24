const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const m = await b.newPage({ viewport: { width: 390, height: 844 } });
  await m.goto('http://127.0.0.1:8765/index.html', { waitUntil: 'domcontentloaded' });
  await m.locator('.menu-toggle').click(); await m.waitForTimeout(200);
  const link = m.locator('.nav-item.has-mega > .nav-link').first();
  const box = await link.boundingBox();
  console.log('box:', JSON.stringify(box));
  console.log('elFromPoint:', await m.evaluate(({x,y}) => { const e=document.elementFromPoint(x,y); return e ? e.tagName+'.'+e.className+' '+(e.innerText||'').slice(0,30) : 'null'; }, {x: box.x+box.width/2, y: box.y+box.height/2}));
  await link.click({ timeout: 3000 }).catch(e => console.log('CLICKERR:', e.message.slice(0,300)));
  await m.waitForTimeout(250);
  console.log('class after:', await m.evaluate(() => document.querySelector('.nav-item.has-mega').className));
  console.log('url:', m.url());
  await b.close();
})();
