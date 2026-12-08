const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + process.argv[2]);
  const r = await p.evaluate(() => ({ sc: TOUR.length, steps: TOUR.reduce((a, t) => a + t.steps.length, 0), titles: TOUR.map(t => t.ti), per: Object.keys(AUTEURS).length }));
  console.log(JSON.stringify(r, null, 1)); await b.close();
})();
