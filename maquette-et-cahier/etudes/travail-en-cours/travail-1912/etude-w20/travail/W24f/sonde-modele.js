const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('paul', { v: 'dos', d: '0427', t: 'fiche' });
  const html = await page.evaluate(() => document.querySelector('main').outerHTML);
  fs.writeFileSync(__dirname + '/modele-fiche.html', html);
  await page.evaluate(() => { const m = document.querySelector('main'); m.scrollTop = 0; });
  const el = await page.$('main');
  await el.screenshot({ path: __dirname + '/modele-fiche.png' });
  console.log((await t.texte('main')).slice(0, 400));
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
