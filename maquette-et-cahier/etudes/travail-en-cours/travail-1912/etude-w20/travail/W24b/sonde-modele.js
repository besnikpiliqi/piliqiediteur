const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 900 });
  await t.aller('claire', { v: 'dos', d: '0633', t: 'vach' });
  const sauve = async (nom) => {
    const html = await page.evaluate(() => document.querySelector('main').outerHTML);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', html);
    const el = await page.$('main');
    await el.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, html.length);
  };
  // mois (état d'arrivée)
  await page.click('[data-a="cptm"][data-v="A"]');
  await sauve('ventes');
  await page.click('[data-a="cptm"][data-v="B"]');
  await sauve('mois');
  const bs = await page.evaluate(() => [...document.querySelectorAll('main [data-a]')].map(e => e.dataset.a + '|' + (e.dataset.k||'') + '|' + (e.dataset.v||'') + '|' + e.textContent.trim().slice(0,30)).join('\n'));
  console.log(bs);
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
