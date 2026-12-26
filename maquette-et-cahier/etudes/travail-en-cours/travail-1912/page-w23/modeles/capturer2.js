const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const zone = require(__dirname + '/zone.js');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  for (const [tab, nom] of [['charges', 'charges'], ['tva', 'tva']]) {
    await t.aller('claire', { v: 'dos', d: '0633', t: tab });
    await page.waitForTimeout(300);
    await page.screenshot({ path: __dirname + '/modele-' + nom + '.png', fullPage: true, clip: await zone(page, '__aucun__') });
    console.log(nom, await page.evaluate(() => document.querySelector('main').innerText.slice(0, 120).replace(/\s+/g, ' ')));
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
