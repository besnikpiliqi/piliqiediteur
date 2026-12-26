const { chromium } = require('playwright');
const path = require('path');
const base = path.resolve(__dirname, '..', 'sortie');
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const erreurs = []; pg.on('pageerror', e => erreurs.push(String(e)));
  const nom = () => pg.url().split('/').pop();
  await pg.goto('file://' + base + '/index.html');
  await pg.getByText('Commencer').first().click();
  console.log('1 commencer ->', nom());
  // « Voir » de la carte « 1 facture d'achat à valider »
  const voirs = pg.locator('a[href*="F22.1-liste"]');
  console.log('liens vers la liste d\'achats :', await voirs.count());
  await voirs.first().click();
  console.log('2 voir achats ->', nom());
  await pg.locator('a[aria-label="Voir ACH-MTR-2027-000089"]').first().click();
  console.log('3 voir 000089 ->', nom());
  await pg.locator('a', { hasText: /^Factures d’achat$/ }).last().click();
  console.log('4 fil d\'Ariane ->', nom());
  await pg.locator('a[aria-label="Voir ACH-MTR-2027-000087"]').first().click();
  console.log('5 voir 000087 ->', nom());
  await pg.goBack(); await pg.goBack();
  console.log('6 retour ->', nom());
  // un geste hors : ne navigue pas
  await pg.goto('file://' + base + '/E22.9-tableau-de-bord-d-un-etablissement-a-faire.html');
  const hors = pg.locator('[data-essai="lien-hors"], [title="Hors de cette partie"]').first();
  console.log('hors présents :', await pg.locator('[title="Hors de cette partie"]').count());
  await pg.locator('[title="Hors de cette partie"]').first().click({ force: true }).catch(() => {});
  console.log('après clic hors ->', nom(), 'erreurs :', erreurs.length);
  await b.close();
})();
