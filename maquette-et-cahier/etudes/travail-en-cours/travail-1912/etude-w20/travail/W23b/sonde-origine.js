const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: '0702', t: 'vach' });
  console.log(await page.evaluate(() => document.querySelector('main').innerText.replace(/\s+/g,' ').slice(0,300)));
  const zone = () => page.evaluate(() => (document.querySelector('.cpt') || document.querySelector('main')).outerHTML);
  // A
  await t.clic('[data-a="cptm"][data-v="A"]');
  fs.writeFileSync(__dirname + '/origine-journaux.html', await zone());
  await page.evaluate(() => document.querySelector('.cpt').scrollIntoView());
  await page.screenshot({ path: __dirname + '/origine-journaux.png', fullPage: false });
  // B
  await t.clic('[data-a="cptm"][data-v="B"]');
  fs.writeFileSync(__dirname + '/origine-mois.html', await zone());
  await page.evaluate(() => document.querySelector('.cpt').scrollIntoView());
  await page.screenshot({ path: __dirname + '/origine-mois.png', fullPage: false });
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
