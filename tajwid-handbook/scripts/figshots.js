// Screenshot each figure of build/figsheet.html to build/fig/<name>.png
const { chromium } = require('playwright');
const fs = require('fs');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 900, height: 800 } });
  await p.goto('file://' + process.cwd() + '/build/figsheet.html');
  await p.evaluate(() => document.fonts.ready);
  fs.mkdirSync('build/fig', { recursive: true });
  for (const f of await p.$$('.f')) {
    const t = await f.$eval('h4', e => e.textContent);
    await f.screenshot({ path: 'build/fig/' + t + '.png' });
  }
  await b.close();
})();
