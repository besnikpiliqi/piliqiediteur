// Finitions W26 : hauteur CSS de pages à 390 et 1280 (lecture seule). usage : node hauteurs.js fichier.html...
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const f of process.argv.slice(2)) {
    const r = [];
    for (const w of [390, 1280]) {
      const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1 });
      const p = await ctx.newPage();
      await p.goto('file://' + path.resolve(f)); await p.evaluate(() => document.fonts.ready);
      r.push(w + ':' + await p.evaluate(() => document.documentElement.scrollHeight));
      await ctx.close();
    }
    console.log(path.basename(f), r.join(' '));
  }
  await b.close();
})();
