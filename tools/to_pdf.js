const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [src, out] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(src));
  await page.evaluate(() => {
    const h = document.querySelector('header h1, h1.title');
    if (h) h.classList.add('title');
    const toc = document.querySelector('#TOC');
    if (toc) { const t = document.createElement('div'); t.className = 'toc-title'; t.textContent = 'Contents'; toc.prepend(t); }
  });
  await page.pdf({ path: out, preferCSSPageSize: true, printBackground: true, outline: true, tagged: true,
    displayHeaderFooter: true, headerTemplate: '<span></span>',
    footerTemplate: '<div style="width:100%;font-size:8px;color:#888;text-align:center;font-family:sans-serif"><span class="pageNumber"></span> / <span class="totalPages"></span></div>' });
  await browser.close();
})();
