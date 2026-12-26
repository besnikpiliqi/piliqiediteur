// Parcours réel depuis « Commencer » : clics sur les liens de la partie 18, captures en nombre limité.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const sortie = path.join(__dirname, '..', 'sortie');
const out = path.join(__dirname, '..', 'controle');
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 });
  const page = await ctx.newPage();
  const erreurs = [];
  page.on('pageerror', (e) => erreurs.push(String(e)));
  await page.goto('file://' + path.join(sortie, 'index.html'));
  const nom = () => path.basename(page.url());
  const trace = [];
  async function clic(sel, texte, capture) {
    const loc = page.locator(sel).filter({ hasText: texte }).first();
    if (!(await loc.count())) { trace.push('ABSENT ' + sel + ' ' + texte + ' sur ' + nom()); return false; }
    await loc.click();
    await page.waitForLoadState('load');
    trace.push(texte + ' -> ' + nom());
    if (capture) await page.screenshot({ path: path.join(out, 'parcours-' + capture + '.png') });
    return true;
  }
  trace.push('index -> ' + nom());
  await clic('a', /Commencer/, null);
  await clic('a', /Remettre au client/, '1');
  await clic('a', /CACabinet Exemple/, '2');
  await clic('a', /^Ouvrir$/, '3');
  await clic('a', /Noter le dépôt de la DSN/, '4');
  await clic('a', /Fermer|Annuler/, '5');
  await clic('a', /Déposer les pièces de paie/, '6');
  await page.goBack(); trace.push('retour -> ' + nom());
  await page.goBack(); trace.push('retour -> ' + nom());
  console.log(trace.join('\n'));
  console.log('erreurs JS:', erreurs.length ? erreurs : 'aucune');
  await b.close();
})();
