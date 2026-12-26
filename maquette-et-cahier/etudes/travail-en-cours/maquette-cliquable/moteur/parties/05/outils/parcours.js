const { chromium } = require('playwright');
const path = require('path');
const S = path.resolve(__dirname, '..', 'sortie');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const nom = () => decodeURIComponent(p.url()).split('/').pop();
  await p.goto('file://' + S + '/E5.1-liste-produits.html');
  console.log('0', nom());
  const etapes = [
    ['link', /^Voir Carte microSD/],
    ['link', /^Modifier$/],
    ['link', /^Annuler$/],
    ['link', /^Avoirs fournisseur$/],
    ['link', /^Nouvel avoir fournisseur$/],
    ['link', /^Fermer$/],
  ];
  let i = 1;
  for (const [role, nomRe] of etapes) {
    let loc = p.getByRole(role, { name: nomRe });
    const n = await loc.count();
    if (n === 0) { console.log(i, 'AUCUN lien', String(nomRe)); break; }
    await Promise.all([p.waitForURL(u => true).catch(()=>{}), loc.first().click()]);
    await p.waitForLoadState('load');
    console.log(i, String(nomRe), '->', nom(), '(' + n + ' liens)');
    i++;
  }
  // retour : Produits dans le menu
  await p.getByRole('link', { name: /^Produits$/ }).first().click();
  await p.waitForLoadState('load');
  console.log('retour ->', nom());
  await b.close();
})();
