// usage: node shot.js <page.html> <out-prefix> [theme]
const { chromium } = require('playwright');
(async () => {
  const [f, out, theme] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const w of [1280, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    if (theme === 'sombre') await p.emulateMedia({ colorScheme: 'dark' });
    await p.goto('file://' + f);
    await p.waitForTimeout(300);
    await p.screenshot({ path: out + '-' + w + '.png', fullPage: true });
    const r = await p.evaluate(() => ({ sw: document.documentElement.scrollWidth, cw: document.documentElement.clientWidth }));
    console.log(w, JSON.stringify(r));
    await p.close();
  }
  await b.close();
})();
