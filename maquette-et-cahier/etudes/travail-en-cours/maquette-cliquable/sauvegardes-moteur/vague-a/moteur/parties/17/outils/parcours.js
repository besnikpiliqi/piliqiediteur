const { chromium } = require('playwright');
const path = require('path');
const base = '/tmp/claude-0/s/776445562285/scratchpad/maquette-cliquable/moteur/parties/17/';
const sortie = base + 'sortie/';
const cap = base + 'controle/parcours/';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const erreurs = [];
  page.on('pageerror', (e) => erreurs.push(String(e)));
  await page.goto('file://' + sortie + 'index.html');
  const nom = () => path.basename(page.url(), '.html');
  // Commencer
  await page.getByRole('link', { name: /Commencer/ }).first().click();
  console.log('0 Commencer ->', nom());
  const etapes = [
    ['link', 'Préparer la déclaration', 'R17.1-tva-preparee'],
    ['link', 'Valider et envoyer au client', 'R17.1-tva-envoyee-pour-accord'],
    ['link', 'Mission', 'R17.4-mission-chef-de-mission'],
    ['link', 'Conseil et IS', 'N17.2-liasse-preparee'],
    ['link', 'Noter le dépôt', 'N17.2-noter-le-depot-de-la-liasse'],
    ['link', 'Fermer', 'N17.2-liasse-preparee'],
  ];
  let k = 0;
  for (const [role, nomBtn, attendu] of etapes) {
    const loc = page.getByRole(role, { name: nomBtn, exact: true }).first();
    if (await loc.count() === 0) { console.log('ABSENT', nomBtn, 'sur', nom()); break; }
    await loc.click();
    await page.waitForLoadState('load');
    k++;
    const n = nom();
    console.log(k, nomBtn, '->', n, n === attendu ? 'OK' : 'ATTENDU ' + attendu);
    if (k === 2 || k === 4 || k === 5) await page.screenshot({ path: cap + k + '-' + n + '.png', fullPage: false });
  }
  // retour : Précédent du navigateur trois fois
  for (let i = 0; i < 3; i++) await page.goBack();
  console.log('retour ->', nom());
  console.log('erreurs de page :', erreurs.length);
  await b.close();
})();
