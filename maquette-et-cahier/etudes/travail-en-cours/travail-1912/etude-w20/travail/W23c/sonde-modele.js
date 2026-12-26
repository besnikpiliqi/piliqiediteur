const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  const cas = [
    ['charges-cabinet', 'claire', { v: 'dos', d: '0633', t: 'charges' }],
    ['charges-societe', 'nlebrun', { v: 'fin', t: 'charges' }],
    ['tva-cabinet', 'claire', { v: 'dos', d: '0427', t: 'tva' }],
    ['tva-societe', 'jmorel', { v: 'fin', t: 'tva' }],
    ['tva-cabinet-0633', 'claire', { v: 'dos', d: '0633', t: 'tva' }],
    ['tva-societe-0633', 'nlebrun', { v: 'fin', t: 'tva' }],
  ];
  for (const [nom, cle, route] of cas) {
    await t.aller(cle, route);
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    await page.evaluate(() => { const m = document.querySelector('main'); m.scrollTop = 0; });
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, (await t.texte('main')).slice(0, 300));
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
