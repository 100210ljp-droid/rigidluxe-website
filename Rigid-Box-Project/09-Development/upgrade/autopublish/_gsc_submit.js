// Submit a list of URLs to Google Search Console "Request Indexing" via URL Inspection tool.
// Usage: node upgrade/autopublish/_gsc_submit.js '["https://rigidluxe.com/slug1.html",...]' [state-file]
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const urls = JSON.parse(process.argv[2] || '[]');
if (!urls.length) { console.error('No URLs provided'); process.exit(1); }
const stateFile = process.argv[3] || path.join(__dirname, '..', '..', '.workbuddy-secrets', 'gsc-state.json');
const base = 'https://search.google.com/search-console';

(async () => {
  if (!fs.existsSync(stateFile)) {
    console.error('GSC state file not found:', stateFile);
    console.error('Please run login flow first.');
    process.exit(1);
  }
  const state = JSON.parse(fs.readFileSync(stateFile, 'utf-8'));
  const browser = await chromium.launch({ headless: true });
  const ctx = await browser.newContext({ storageState: state, viewport: { width: 1440, height: 900 } });
  const results = [];
  for (const url of urls) {
    const page = await ctx.newPage();
    try {
      await page.goto(`${base}/inspect?resource_id=sc-domain%3Arigidluxe.com&id=${encodeURIComponent(url)}`, { waitUntil: 'domcontentloaded', timeout: 30000 });
      await page.waitForTimeout(3000);
      const html = await page.content();
      if (html.includes('Request indexing') || await page.locator('button:has-text("Request indexing")').count()) {
        await page.click('button:has-text("Request indexing")');
        await page.waitForTimeout(2000);
        results.push({ url, status: 'requested' });
      } else if (html.includes('URL is not on Google') || html.includes('not on Google')) {
        results.push({ url, status: 'not_on_google_yet' });
      } else if (html.includes('URL is on Google')) {
        results.push({ url, status: 'already_indexed' });
      } else {
        results.push({ url, status: 'unknown', snippet: html.slice(0, 200) });
      }
    } catch (e) {
      results.push({ url, status: 'error', message: e.message });
    }
    await page.close();
  }
  await browser.close();
  console.log(JSON.stringify(results, null, 1));
})();
