const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: '0633', t: 'vach' });
  await page.click('[data-a="cptm"][data-v="A"]');
  for (const [nom, j] of [['ventes','ventes'],['achats','achats'],['enc','enc'],['z','z']]) {
    const b = await page.$('[data-a="cptf"][data-k="j"][data-v="' + j + '"]');
    if (b) await b.click();
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, html.length);
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
