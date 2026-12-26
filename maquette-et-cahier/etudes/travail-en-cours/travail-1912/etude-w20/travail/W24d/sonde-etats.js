const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  const route = { v: 'dos', d: '0427', t: 'tva' };
  async function saisir(nom) {
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-etat-' + nom + '.html', html);
    await page.evaluate(() => { document.querySelector('main').scrollTop = 0; });
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-etat-' + nom + '.png' });
    console.log(nom, (await t.texte('main')).slice(0, 150));
  }
  await t.aller('paul', route);
  await t.clic('[data-a="tvaprep"]');
  await saisir('prep');
  await t.clic('[data-a="tvasend"]');
  await saisir('sent');
  console.log(await page.evaluate(() => Object.keys(S.tva['0427']['2027-11'])));
  await page.evaluate(() => { const T = S.tva['0427']['2027-11']; T.st = 'okc'; T.okAt = stamp(); T.okBy = 'jmorel'; render(); });
  await saisir('okc');
  await page.evaluate(() => { const T = S.tva['0427']['2027-11']; T.st = 'acc'; T.acc = 'TVA-0427-1127-4100'; T.ediAt = stamp(); T.ediBy = 'paul'; render(); });
  await saisir('acc');
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
