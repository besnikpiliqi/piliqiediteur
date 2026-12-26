// Parcours cliqué de la partie 2b : Commencer -> connexion du propriétaire -> code -> code de secours -> plus de code -> aide, et retour.
const { chromium } = require('playwright');
const path = require('path');
const R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/2b/';
(async () => {
  const b = await chromium.launch();
  const page = await (await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 })).newPage();
  const erreurs = [];
  page.on('pageerror', (e) => erreurs.push(String(e)));
  const nom = () => path.basename(page.url()).replace('.html', '');
  await page.goto('file://' + R + 'sortie/index.html');
  const etapes = [];
  async function clic(role, name, attendu) {
    await page.getByRole(role, { name, exact: true }).first().click();
    await page.waitForLoadState('load');
    const n = nom();
    etapes.push(`${name} -> ${n}` + (n === attendu ? ' ✓' : ' ✗ attendu ' + attendu));
  }
  await clic('link', 'Commencer', 'C1-connexion-proprietaire-v2');
  await clic('link', 'Se connecter', 'D1-2fa-code-v2');
  await clic('link', 'Utiliser un code de secours', 'D3-2fa-secours-v2');
  await clic('link', 'Je n’ai plus de code', 'D6-2fa-plus-de-code-proprietaire');
  await clic('link', 'Écrire à l’éditeur', 'N13-aide-et-contact-recuperation');
  await page.screenshot({ path: R + 'controle/parcours-1.png' });
  await page.goBack(); await page.goBack();
  etapes.push('retour x2 -> ' + nom() + (nom() === 'D3-2fa-secours-v2' ? ' ✓' : ' ✗'));
  await clic('link', 'Revenir au code de l’application', 'D1-2fa-code-v2');
  await clic('link', 'Annuler la connexion', 'C1-connexion-v2');
  console.log(etapes.join('\n'));
  console.log('erreurs de page :', erreurs.length ? erreurs : 'aucune');
  await b.close();
})();
