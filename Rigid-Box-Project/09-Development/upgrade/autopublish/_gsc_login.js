// Open a visible browser and let user log in to GSC, then save storage state.
// Usage: node upgrade/autopublish/_gsc_login.js [proxy server e.g. http://127.0.0.1:7890]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const stateFile = path.join(__dirname, '..', '..', '.workbuddy-secrets', 'gsc-state.json');
const proxyServer = process.argv[2];
fs.mkdirSync(path.dirname(stateFile), { recursive: true });

(async () => {
  const launchOpts = { headless: false };
  if (proxyServer) launchOpts.proxy = { server: proxyServer };
  const browser = await chromium.launch(launchOpts);
  const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
  const page = await ctx.newPage();
  await page.goto('https://search.google.com/search-console/welcome', { waitUntil: 'domcontentloaded' });
  console.log('请在打开的浏览器窗口登录 Google Search Console，并选择 rigidluxe.com 资源。');
  console.log('登录完成后回到本终端按回车保存状态。');
  process.stdin.resume();
  await new Promise(r => process.stdin.once('data', r));
  await ctx.storageState({ path: stateFile });
  console.log('Saved state to', stateFile);
  await browser.close();
  process.exit(0);
})();
