const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 2200 });
  await t.aller('claire', { v: 'c', t: 'clients' });
  await page.getByText('Nouveau client', { exact: false }).first().click();
  await page.waitForTimeout(500);
  await page.screenshot({ path: __dirname + '/modele-nouveau-client-haut.png' });
  const h = await page.evaluate(() => document.querySelector('.mod.wide').outerHTML);
  fs.writeFileSync(__dirname + '/modele-nouveau-client.html', h);
  await t.fermer();
})();
