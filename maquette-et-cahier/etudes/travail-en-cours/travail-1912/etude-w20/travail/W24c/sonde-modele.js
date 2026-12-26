const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  const cas = [
    ['charges-0633', 'paul', { v: 'dos', d: '0633', t: 'charges' }],
    ['charges-0641', 'paul', { v: 'dos', d: '0641', t: 'charges' }],
    ['charges-0427', 'paul', { v: 'dos', d: '0427', t: 'charges' }],
    ['charges-0702', 'paul', { v: 'dos', d: '0702', t: 'charges' }],
    ['charges-societe', 'shaddad', { v: 'fin', t: 'charges' }],
  ];
  for (const [nom, cle, route] of cas) {
    await t.aller(cle, route);
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, html.length);
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
