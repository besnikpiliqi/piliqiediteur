const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, n] of [[1280, 'large'], [400, 'tel']]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto('file://' + process.argv[2]);
    await p.waitForTimeout(800);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(n, 'scrollWidth', sw);
    await p.screenshot({ path: process.argv[3] + '-' + n + '.png' });
    if (n === 'large') { await p.click('.opt[data-q="S138"][data-l="b"]'); console.log(await p.textContent('#resume-texte'), '|', await p.textContent('[data-tetat="S138"]')); }
  }
  await b.close();
})();
