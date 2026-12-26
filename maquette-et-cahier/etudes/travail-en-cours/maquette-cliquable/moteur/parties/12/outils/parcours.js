const { chromium } = require('playwright');
const path = require('path');
const base = path.join(__dirname, '..', 'sortie');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const erreurs = [];
  page.on('pageerror', (e) => erreurs.push(String(e)));
  const cur = () => path.basename(page.url()).replace('.html', '');
  await page.goto('file://' + path.join(base, 'index.html'));
  await page.getByText('Commencer', { exact: false }).first().click();
  await page.waitForLoadState('load');
  console.log('1 Commencer ->', cur());
  const etapes = [
    ['Nouveau rachat', 'E12.1-nouveau-rachat-achat', 'a[data-essai]'],
    ['Inscrire le rachat', 'E12.1-fin-inscription'],
    ['Fermer', 'E12.1-livre'],
    ['MTR-085', 'E12.1-fiche-rachat'],
    ['Ajouter une mention', 'E12.1-mention-correction'],
    ['Annuler', 'E12.1-livre'],
  ];
  let shots = 0;
  for (const [lib, attendu] of etapes) {
    const loc = page.locator('a[data-essai="lien"], a[data-essai="lien-exemple"]').filter({ hasText: lib }).first();
    const n = await loc.count();
    if (!n) { console.log('ABSENT', lib, 'sur', cur()); break; }
    await loc.click();
    await page.waitForLoadState('load');
    console.log('clic « ' + lib + ' » ->', cur(), cur() === attendu ? 'OK' : 'ATTENDU ' + attendu);
    if (shots < 2 && (lib === 'Inscrire le rachat' || lib === 'Ajouter une mention')) {
      await page.screenshot({ path: path.join(__dirname, '..', 'controle', 'parcours-' + (++shots) + '.png') });
    }
  }
  // retour arrière du navigateur
  await page.goBack();
  console.log('retour arrière ->', cur());
  console.log('erreurs de page :', erreurs.length);
  await b.close();
})();
