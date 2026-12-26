// Compare au pixel des pages d'origine et des pages construites (repos, clair, 390 et 1280 px, facteur 1).
// Usage : node controle_pixels.js <NN> <page> [<page> ...]      (écrit parties/NN/controle/*.png)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const nn = process.argv[2];
const pages = process.argv.slice(3);
const inv = JSON.parse(fs.readFileSync(path.join(__dirname, 'parties', nn, 'sources.json')));
const sortie = path.join(__dirname, 'parties', nn, 'sortie');
const out = path.join(__dirname, 'parties', nn, 'controle');
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const theme of ['light', 'dark']) {
    for (const w of [1280, 390]) {
      const ctx = await b.newContext({ viewport: { width: w, height: 900 }, deviceScaleFactor: 1, colorScheme: theme });
      const page = await ctx.newPage();
      const erreurs = [];
      page.on('pageerror', (e) => erreurs.push(String(e)));
      for (const n of pages) {
        for (const v of ['orig', 'new']) {
          const url = 'file://' + (v === 'orig' ? inv[n] : path.join(sortie, n + '.html'));
          await page.goto(url, { waitUntil: 'load' });
          await page.addStyleTag({ content: 'aside.annotation,#essai-pied{display:none!important}' });
          if (v === 'new') await page.evaluate(() => { const m = document.getElementById('essai-marques'); if (m) m.remove(); });
          await page.waitForTimeout(30);
          const sw = await page.evaluate(() => document.documentElement.scrollWidth);
          if (sw > w) erreurs.push(n + ' ' + v + ' défilement horizontal ' + sw + ' > ' + w);
          await page.screenshot({ path: path.join(out, `${n}__${w}__${theme}__${v}.png`), fullPage: true });
        }
      }
      if (erreurs.length) console.log('ALERTES', w, theme, erreurs);
      await ctx.close();
    }
  }
  await b.close();
})();
