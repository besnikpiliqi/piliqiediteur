const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, n] of [[1280, 'c1280'], [390, 'c390']]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto('file://' + process.argv[2]);
    await p.waitForTimeout(800);
    await p.screenshot({ path: process.argv[3] + '-' + n + '.png' });
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(n, 'scrollWidth', sw);
    await p.close();
  }
  await b.close();
})();
