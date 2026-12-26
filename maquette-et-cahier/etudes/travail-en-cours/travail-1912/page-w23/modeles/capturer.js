const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const zone = require(__dirname + '/zone.js');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: process.argv[2] || '0633', t: 'vach' });
  for (const [v, nom] of [['A', 'journaux'], ['B', 'mois'], ['C', 'suivi']]) {
    await t.clic('[data-a="cptm"][data-v="' + v + '"]');
    await page.waitForTimeout(300);
    await page.screenshot({ path: __dirname + '/modele-' + nom + '.png', fullPage: true, clip: await zone(page) });
    console.log(nom, await page.evaluate(() => document.documentElement.scrollHeight));
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
