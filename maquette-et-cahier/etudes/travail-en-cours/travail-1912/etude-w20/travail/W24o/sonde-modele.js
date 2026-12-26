const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  for (const [nom, route] of [['equipe', { v: 'team' }], ['telecharger', { v: 'c', t: 'dl' }]]) {
    await t.aller('claire', route);
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log('=====', nom); console.log((await t.texte('main')).slice(0, 4000));
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
