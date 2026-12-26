const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const p = await (await b.newContext({ viewport: { width: 1280, height: 900 } })).newPage();
    await p.goto('file://' + path.resolve(f));
    const r = await p.evaluate(() => [...document.querySelectorAll('small')].filter(e => { const cs = getComputedStyle(e); return e.scrollWidth > e.clientWidth + 1 && (cs.overflowX === 'hidden' || cs.textOverflow === 'ellipsis') && e.clientWidth > 0; }).map(e => e.textContent.trim().slice(0, 90) + ' [' + e.scrollWidth + '>' + e.clientWidth + ']'));
    console.log(path.basename(f), JSON.stringify(r));
  }
  await b.close();
})();
