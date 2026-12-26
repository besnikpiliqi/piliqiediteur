// Capture des sept réponses ouvertes, en clair à 1280 px et en sombre à 390 px.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [largeur, theme, nom] of [[1280, 'light', 'clair'], [390, 'dark', 'sombre'], [390, 'light', 'clair']]) {
    const p = await b.newPage({ viewport: { width: largeur, height: 800 }, deviceScaleFactor: 1, colorScheme: theme });
    await p.goto('file://' + path.resolve(__dirname, '..', 'SP17-abonnement-des-cabinets.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.addStyleTag({ content: '.entete{position:static}' });
    await p.$$eval('.fq details', (d) => d.forEach((e) => { e.open = true; }));
    await p.locator('#questions').screenshot({ path: path.resolve(__dirname, '..', 'images', 'SP17-questions-ouvertes-' + nom + '-' + largeur + '.png') });
    if (largeur === 390 && theme === 'light') {
      await p.locator('#paie').screenshot({ path: path.resolve(__dirname, 'vues', 'paie-390.png') });
      await p.locator('.ex-defil').screenshot({ path: path.resolve(__dirname, 'vues', 'exemples-390.png') });
      await p.locator('#commencer').screenshot({ path: path.resolve(__dirname, 'vues', 'commencer-390.png') });
    }
    if (largeur === 390) {
      await p.locator('#paie').screenshot({ path: path.resolve(__dirname, 'vues', 'paie-' + nom + '-390.png') });
      await p.locator('.ex-defil').screenshot({ path: path.resolve(__dirname, 'vues', 'exemples-' + nom + '-390.png') });
    }
    await p.close();
  }
  await b.close();
})();
