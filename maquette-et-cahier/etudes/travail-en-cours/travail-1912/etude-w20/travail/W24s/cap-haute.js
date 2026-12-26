// capture à 390 d'une page plus haute que 8 190 px : PNG pleine page en DPR 2, réduit ensuite pour tenir dans 16 383 px
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const [f, out] = process.argv.slice(2);
  const b = await chromium.launch();
  for (const scheme of ['light', 'dark']) {
    const ctx = await b.newContext({ viewport: { width: 390, height: 900 }, deviceScaleFactor: 2, colorScheme: scheme });
    const p = await ctx.newPage();
    await p.goto('file://' + path.resolve(f)); await p.evaluate(() => document.fonts.ready);
    const h = await p.evaluate(() => document.documentElement.scrollHeight);
    await p.screenshot({ path: path.join(out, (scheme === 'light' ? 'clair' : 'sombre') + '-390.png'), fullPage: true });
    console.log(scheme, h); await ctx.close();
  }
  await b.close();
})();
