const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await t.aller('claire', { v: 'dos', d: '0655', t: 'vach' });
  console.log(await page.evaluate(() => document.querySelector('main').innerText.replace(/\s+/g,' ').slice(0,300)));
  await t.clic('[data-a="cptm"][data-v="C"]');
  const n = await page.evaluate(() => document.querySelectorAll('.cpt-it').length);
  console.log('cartes', n);
  const html = await page.evaluate(() => document.querySelector('.cpt-card').outerHTML);
  fs.writeFileSync(__dirname + '/origine-rendu.html', html);
  await page.evaluate(() => document.querySelector('.cpt-card').scrollIntoView());
  await page.screenshot({ path: __dirname + '/origine.png' });
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
