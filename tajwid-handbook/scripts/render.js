// Render a built HTML book to PDF with Chromium (Playwright).
// usage: node render.js in.html out.pdf "Title" layout.json
// - numbers pages, fills running heads and TOC page numbers
// - detects overflowing page bodies / elements outside the frame
// - writes a tagged PDF with bookmarks (outline from h1/h2; titles fixed by outline.py)
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const [, , inp, out, title, layoutOut] = process.argv;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + path.resolve(inp), { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const report = await page.evaluate(() => {
    const pages = [...document.querySelectorAll('.page')];
    const idToPage = {};
    pages.forEach((p, i) => {
      const n = i + 1;
      p.dataset.n = n;
      if (p.id) idToPage[p.id] = n;
      p.querySelectorAll('[id]').forEach(e => { idToPage[e.id] = n; });
      const pn = p.querySelector('.folio .pn');
      if (pn) pn.textContent = String(n).padStart(2, '0');
    });
    const missing = [];
    document.querySelectorAll('[data-target]').forEach(el => {
      const t = el.dataset.target;
      if (idToPage[t]) el.textContent = idToPage[t]; else { el.textContent = '??'; missing.push(t); }
    });
    // broken internal links
    document.querySelectorAll('a[href^="#"]').forEach(a => {
      const id = a.getAttribute('href').slice(1);
      if (!document.getElementById(id)) missing.push('link:' + id);
    });
    const overflow = [];
    pages.forEach((p, i) => {
      const body = p.querySelector('.page-body');
      if (!body) return;
      const over = body.scrollHeight - body.clientHeight;
      const wover = body.scrollWidth - body.clientWidth;
      const br = body.getBoundingClientRect();
      let lowest = 0;
      body.querySelectorAll('*').forEach(e => {
        const r = e.getBoundingClientRect();
        if (r.height > 0) lowest = Math.max(lowest, r.bottom);
      });
      const fill = (lowest - br.top) / br.height;
      if (over > 1 || wover > 1) overflow.push({ page: i + 1, id: p.id, title: p.dataset.title, over, wover });
      p.dataset.fill = fill.toFixed(2);
    });
    const fills = pages.map((p, i) => ({ page: i + 1, title: p.dataset.title || '', fill: +p.dataset.fill || 0 }));
    // Chromium builds bookmark titles from the laid-out lines and drops the space at a line
    // break ("Starting andSpecial"); scripts/outline.py restores the titles from these texts.
    const headings = [...document.querySelectorAll('h1, h2')].map(h => h.textContent.replace(/\s+/g, ' ').trim());
    return { pages: pages.length, overflow, missing, fills, headings };
  });
  await page.pdf({ path: out, width: '210mm', height: '297mm', printBackground: true, preferCSSPageSize: true,
                   outline: true, tagged: true });
  await browser.close();
  if (layoutOut) fs.writeFileSync(layoutOut, JSON.stringify(report, null, 1));
  console.log(`${path.basename(out)}: ${report.pages} pages; overflow on ${report.overflow.length}; missing refs ${report.missing.length}`);
  report.overflow.forEach(o => console.log('  OVERFLOW p' + o.page + ' ' + (o.title || o.id) + ' +' + o.over + 'px h, +' + o.wover + 'px w'));
  report.missing.forEach(m => console.log('  MISSING ' + m));
})();
