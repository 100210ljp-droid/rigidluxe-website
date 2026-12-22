import { chromium } from 'playwright';
const browser = await chromium.launch({headless:true});
for (const [name,width,height] of [['desktop',1440,1000],['mobile',390,844]]) {
  const page = await browser.newPage({viewport:{width,height},deviceScaleFactor:1});
  const errors=[]; page.on('console',m=>{if(m.type()==='error') errors.push(m.text())});
  await page.goto('http://127.0.0.1:8765/index.html',{waitUntil:'networkidle'});
  await page.screenshot({path:`Rigid-Box-Project/09-Development/qa/screenshots/homepage-${name}.png`,fullPage:true});
  const info=await page.evaluate(()=>({title:document.title,h1:document.querySelectorAll('h1').length,overflow:document.documentElement.scrollWidth>window.innerWidth,cta:document.querySelectorAll('[data-cta-event]').length,img:Array.from(document.images).filter(i=>!i.complete||i.naturalWidth===0).length,height:document.documentElement.scrollHeight}));
  console.log(name,JSON.stringify(info),'consoleErrors',errors.length);
  await page.close();
}
await browser.close();
