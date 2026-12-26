const { chromium } = require('playwright');
(async () => {
  const [f, sel] = process.argv.slice(2);
  const b = await chromium.launch();
  const p = await (await b.newContext({ viewport: { width: 390, height: 900 } })).newPage();
  await p.goto('file://' + f);
  console.log(JSON.stringify(await p.evaluate((sel) => [...document.querySelectorAll(sel)].map(e => ({ sw: e.scrollWidth, cw: e.clientWidth, tw: (e.querySelector('table') || {}).offsetWidth })), sel)));
  await b.close();
})();
