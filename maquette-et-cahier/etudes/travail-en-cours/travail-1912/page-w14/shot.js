const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  for (const [w, n] of [[1280, 'vue-large.png'], [400, 'vue-tel.png']]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    await p.goto('file://' + __dirname + '/ecrans-w14.html');
    await p.waitForTimeout(800);
    const sw = await p.evaluate(() => document.documentElement.scrollWidth);
    console.log(w, 'scrollWidth', sw);
    await p.screenshot({ path: __dirname + '/' + n });
    await p.close();
  }
  await b.close();
})();
