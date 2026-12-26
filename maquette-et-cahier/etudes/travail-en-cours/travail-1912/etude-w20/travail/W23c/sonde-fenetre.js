const M = '/tmp/claude-0/s/776445562285/scratchpad/maquette/maquette-et-cahier/maquette';
const { ouvrir } = require(M + '/tests/m1-outils');
const fs = require('fs');
(async () => {
  const t = await ouvrir(M + '/piliqi-demo.html');
  const { page } = t;
  await page.setViewportSize({ width: 1280, height: 1000 });
  const cas = [
    ['fenetre-case', 'claire', { v: 'dos', d: '0633', t: 'charges' }, 'electricite', '2027-05', 'cab', '0633'],
    ['fenetre-case-transport', 'claire', { v: 'dos', d: '0633', t: 'charges' }, 'transport_marchandises', '2027-11', 'cab', '0633'],
    ['fenetre-case-societe', 'shaddad', { v: 'fin', t: 'charges' }, 'loyer', '2027-11', 'soc', '0641'],
  ];
  for (const [nom, cle, route, ty, ym, m, d] of cas) {
    await t.aller(cle, route);
    const sel = `[data-a="chcase"][data-ty="${ty}"][data-ym="${ym}"]`;
    if (!(await t.existe(sel))) { console.log(nom, 'absent', await page.evaluate(() => [...new Set([...document.querySelectorAll('[data-a="chcase"]')].map(b => b.dataset.ty))].join(','))); continue; }
    await t.clic(sel);
    fs.writeFileSync(__dirname + '/modele-' + nom + '.html', await page.evaluate(() => document.querySelector('#modal').innerHTML));
    await page.screenshot({ path: __dirname + '/modele-' + nom + '.png' });
    console.log(nom, await t.texte('#modal'));
    await t.clic('[data-a="chcasefin"]');
  }
  console.log(t.erreurs.join('\n'));
  await t.fermer();
})();
