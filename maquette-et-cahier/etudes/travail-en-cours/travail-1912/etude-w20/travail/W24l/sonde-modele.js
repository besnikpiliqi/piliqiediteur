const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  const cas = [
    ['accueil-209', 'claire', { v: 'c', t: 'dash' }],
    ['accueil-110', 'claire', { v: 'home' }],
  ];
  for (const [nom, cle, route] of cas) {
    await t.aller(cle, route);
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, (await t.texte('main')).slice(0, 300));
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
