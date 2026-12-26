const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 } });
  for (const f of process.argv.slice(2)) {
    await p.goto('file://' + f);
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    console.log(h, f.split('/').slice(-1)[0]);
  }
  await b.close();
})();
