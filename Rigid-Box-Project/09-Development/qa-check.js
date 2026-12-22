#!/usr/bin/env node
/** QA checks for homepage and quote page. Run: node qa-check.js */
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const BASE = 'http://127.0.0.1:8765';
const OUT = path.join(__dirname, 'qa', 'screenshots');
if (!fs.existsSync(OUT)) fs.mkdirSync(OUT, { recursive: true });

async function check(page, name, viewport) {
  await page.evaluate(async () => {
    await new Promise(resolve => {
      const step = () => {
        window.scrollBy(0, 400);
        if ((window.innerHeight + window.scrollY) >= document.documentElement.scrollHeight - 200) resolve();
        else setTimeout(step, 80);
      };
      step();
    });
  });
  await page.waitForTimeout(600);
  const broken = await page.evaluate(() =>
    Array.from(document.images)
      .filter(i => !i.complete || i.naturalWidth === 0)
      .map(i => ({ src: i.src, alt: i.alt }))
  );
  const h1 = await page.locator('h1').count();
  const ctas = await page.locator('[data-cta-event]').count();
  const title = await page.title();
  const width = await page.evaluate(() => document.documentElement.scrollWidth);
  const overflow = width > viewport.width;
  const shell = await page.evaluate(() => ({
    hasHeader: document.querySelectorAll('.site-header').length,
    hasFooter: document.querySelectorAll('.site-footer').length,
    hasFooterQr: document.querySelectorAll('footer img[alt*="QR"]').length,
    hasFloatingContact: document.querySelectorAll('.floating-contact').length,
    hasMobileCta: document.querySelectorAll('.mobile-cta-bar').length
  }));
  const report = { name, viewport, title, h1, ctas, brokenImages: broken, overflow, width, ...shell };
  console.log(JSON.stringify(report, null, 2));
  return report;
}

(async () => {
  const browser = await chromium.launch({ headless: true });
  const results = [];
  for (const [name, w, h] of [
    ['desktop', 1440, 1200],
    ['mobile', 390, 844],
    ['tablet', 768, 1024]
  ]) {
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });

    await page.goto(`${BASE}/index.html?v=qa`, { waitUntil: 'networkidle' });
    await page.screenshot({ path: path.join(OUT, `homepage-${name}.png`), fullPage: true });
    const home = await check(page, `homepage-${name}`, { width: w, height: h });
    const sections = ['hero', 'products', 'solutions', 'materials', 'capabilities', 'process', 'quality', 'industries', 'why', 'faq', 'quote-cta'];
    home.missingSections = [];
    for (const id of sections) if (!(await page.locator(`#${id}`).count())) home.missingSections.push(id);
    results.push(home);

    await page.goto(`${BASE}/quote.html?v=qa`, { waitUntil: 'networkidle' });
    await page.screenshot({ path: path.join(OUT, `quote-${name}.png`), fullPage: true });
    const quote = await check(page, `quote-${name}`, { width: w, height: h });
    quote.missingFields = [];
    for (const f of ['name', 'email', 'whatsapp', 'country', 'quantity', 'file']) {
      if (!(await page.locator(`#rfq-form [name="${f}"]`).count())) quote.missingFields.push(f);
    }
    quote.hasFileUpload = await page.locator('#rfq-form input[type="file"]').count();
    quote.hasWhatsAppField = await page.locator('#rfq-form [name="whatsapp"]').count();
    quote.hasSidebarContact = await page.locator('.sidebar-card').count();
    results.push(quote);
    await page.close();
  }
  await browser.close();

  const summary = {
    timestamp: new Date().toISOString(),
    results,
    passed: results.every(r =>
      r.h1 === 1 &&
      r.brokenImages.length === 0 &&
      !r.overflow &&
      (r.missingSections ? r.missingSections.length === 0 : true) &&
      (r.missingFields ? r.missingFields.length === 0 : true) &&
      r.hasHeader >= 1 && r.hasFooter >= 1 && r.hasFooterQr === 2 &&
      r.hasFloatingContact >= 1 && r.hasMobileCta >= 1
    )
  };
  fs.writeFileSync(path.join(__dirname, 'qa', 'qa-report.json'), JSON.stringify(summary, null, 2));
  console.log('\n=== QA Summary ===');
  console.log('Passed:', summary.passed);
  process.exit(summary.passed ? 0 : 1);
})();
