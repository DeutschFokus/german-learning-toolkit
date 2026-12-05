// Report text nodes containing Arabic that are not set in Amiri (fallback fonts). Prints JSON.
const { chromium } = require('playwright');
(async () => {
  const file = process.argv[2];
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto('file://' + file, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);
  const client = await page.context().newCDPSession(page);
  await client.send('DOM.enable'); await client.send('CSS.enable');
  const { root } = await client.send('DOM.getDocument', { depth: -1, pierce: true });
  const out = [];
  const AR = /[؀-ۿﭐ-﷿ﹰ-﻿]/;
  const walk = async (n, pageTitle) => {
    if (n.nodeName === 'SECTION' && n.attributes) {
      const i = n.attributes.indexOf('data-title'); if (i >= 0) pageTitle = n.attributes[i + 1];
    }
    if (n.children) {
      const hasArText = n.children.some(c => c.nodeType === 3 && AR.test(c.nodeValue));
      if (hasArText) {
        try {
          const r = await client.send('CSS.getPlatformFontsForNode', { nodeId: n.nodeId });
          const ALLOWED = /^(Amiri|Amiri Quran|Inter|Source Serif( 4| Lead| Subhead| Display| Op\d+)?)$/;  // static instances: scripts/fonts.py
          const amiri = r.fonts.filter(f => /Amiri/.test(f.familyName)).reduce((a, f) => a + f.glyphCount, 0);
          const fallback = r.fonts.filter(f => !ALLOWED.test(f.familyName) && f.glyphCount > 0);
          if (fallback.length || amiri === 0) {
            const txt = n.children.filter(c => c.nodeType === 3).map(c => c.nodeValue).join('').trim().slice(0, 70);
            out.push({ page: pageTitle, tag: n.nodeName.toLowerCase(), text: txt, fonts: r.fonts.map(f => f.familyName + ':' + f.glyphCount) });
          }
        } catch (e) {}
      }
      for (const c of n.children) await walk(c, pageTitle);
    }
  };
  await walk(root, '');
  console.log(JSON.stringify(out));
  await browser.close();
})();
