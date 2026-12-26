// Parcours cliqué de la partie 2 : Commencer -> inscription -> connexion -> mot de passe oublié, et retour.
const { chromium } = require('playwright');
const path = require('path');
const R = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/2/';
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
  await clic('link', 'Commencer', 'A1-inscription-type-choisi');
  await clic('link', 'Continuer', 'A2-inscription-siren');
  await clic('link', 'Continuer', 'A3-inscription-proprietaire');
  await clic('link', 'Recevoir le lien d’inscription', 'A4-inscription-envoyee');
  await clic('link', 'Se connecter', 'C1-connexion');
  await clic('link', 'Mot de passe oublié ?', 'M1-mot-de-passe-oublie');
  await clic('link', 'Envoyer le lien', 'M1-lien-envoye');
  await page.screenshot({ path: R + 'controle/parcours-1.png' });
  await page.goBack(); await page.goBack();
  etapes.push('retour x2 -> ' + nom() + (nom() === 'C1-connexion' ? ' ✓' : ' ✗'));
  await clic('link', 'Inscrire ma société', 'A1-inscription-type');
  console.log(etapes.join('\n'));
  console.log('erreurs de page :', erreurs.length ? erreurs : 'aucune');
  await b.close();
})();
