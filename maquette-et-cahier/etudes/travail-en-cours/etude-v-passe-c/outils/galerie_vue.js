// Essai de la passe C : vue d'une galerie (index.html, trop haute pour une capture de page entière : 360 000 px et plus),
// 1 280 × 900 px en haut de la page, en clair et en sombre ; usage : node galerie_vue.js <page.html> <dossier-images>
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const [page, out] = process.argv.slice(2);
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  for (const scheme of ['light', 'dark']) {
    const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1, colorScheme: scheme });
    const p = await ctx.newPage();
    await p.goto('file://' + path.resolve(page));
    await p.screenshot({ path: path.join(out, 'index-' + (scheme === 'light' ? 'clair' : 'sombre') + '-1280-haut.png') });
    await ctx.close();
  }
  await b.close();
})();
