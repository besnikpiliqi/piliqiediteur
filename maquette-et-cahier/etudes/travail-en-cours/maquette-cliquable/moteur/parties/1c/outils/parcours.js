const { chromium } = require('playwright');
const path = require('path');
const S = path.join(__dirname, '..', 'sortie');
(async () => {
  const b = await chromium.launch();
  const page = await (await b.newContext({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 1 })).newPage();
  const err = []; page.on('pageerror', e => err.push(String(e)));
  await page.goto('file://' + S + '/index.html');
  const log = async (t) => console.log(t, '->', (await page.title()), '|', page.url().split('/').pop());
  await page.getByText('Commencer').first().click(); await log('Commencer');
  const suivre = async (nom, exact) => { await page.locator('nav.side a', { hasText: nom }).first().click(); await log(nom); };
  await suivre('Comptabilité');
  await suivre('Grand livre');
  await suivre('Lettrage');
  await suivre('Clôture de l’exercice');
  await page.screenshot({ path: path.join(__dirname, 'p1.png') });
  await suivre('Tableau de bord');
  // un lien hors : grisé, sans navigation
  const hors = page.locator('nav.side [data-essai="hors"]').first();
  console.log('hors présents :', await page.locator('nav.side [data-essai="hors"]').count(), 'title =', await hors.getAttribute('title'));
  console.log('erreurs :', err.length);
  await b.close();
})();
