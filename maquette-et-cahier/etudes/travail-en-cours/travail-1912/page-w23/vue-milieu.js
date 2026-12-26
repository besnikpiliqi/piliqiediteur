const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 1100 } });
  await p.goto('file://' + __dirname + '/ecrans-w23.html');
  await p.waitForTimeout(800);
  await p.evaluate(() => document.querySelector('.trio').scrollIntoView());
  await p.screenshot({ path: __dirname + '/vue-milieu.png' });
  await b.close();
})();
